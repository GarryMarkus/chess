"""
Base builder for chess curriculum modules.
Defines shared workspace paths, PGN synchronization, AST linting, and LaTeX compilation.
"""

import os
import sys
import re
import glob
import json
import io
import subprocess
from typing import List, Dict, Optional, Any, Tuple, Union
import chess.pgn

# Add repo root and latex tools/docs to path for imports
REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
LATEX_ROOT = os.path.join(REPO_ROOT, "latex")
sys.path.insert(0, REPO_ROOT)
sys.path.insert(0, LATEX_ROOT)
sys.path.insert(0, os.path.join(LATEX_ROOT, "tools"))
sys.path.insert(0, os.path.join(LATEX_ROOT, "docs"))

from validate_pgn import validate_single_pgn
from check_layout import check_layout
from pgn_utils import consolidate_intra_module_games
from builders.schema import load_and_standardize_diagrams, DiagramEntry


class BaseBuilder:
    """
    Abstract base builder for course chapters.
    Subclasses implement archetype-specific game partitioning and data extraction.
    """

    def __init__(
        self,
        course_id: str,
        chapter_num: Union[int, str],
        repo_root: Optional[str] = None,
        grayscale: bool = False,
        part_num: Optional[int] = None,
    ):
        self.repo_root = repo_root or REPO_ROOT
        self.latex_root = os.path.join(self.repo_root, "latex") if os.path.isdir(os.path.join(self.repo_root, "latex")) else self.repo_root
        self.course_id = course_id
        self.grayscale = grayscale
        self.part_num, self.chapter_num, self._explicit_dir_prefix = self._parse_chapter_spec(chapter_num, part_num)

        # Load courses catalog
        courses_file = os.path.join(self.repo_root, "courses.json")
        if not os.path.exists(courses_file):
            raise FileNotFoundError(f"Missing courses.json at {courses_file}")

        with open(courses_file, "r", encoding="utf-8") as f:
            catalog = json.load(f).get("courses", {})

        if self.course_id not in catalog:
            raise KeyError(f"Course '{self.course_id}' not found in courses.json. Available: {list(catalog.keys())}")

        self.course_config = catalog[self.course_id]
        self.course_type = self.course_config.get("type", "fundamentals")

        # Resolve chapter directory (supports ChapterXX_*, PartXX_00_Intro_*, PartXX_GameYY_*, and legacy PartXX_ChapterYY_*)
        chapters_cfg = self.course_config.get("chapters_dir", f"latex/chapters/{self.course_id}")
        chapters_base = os.path.join(self.repo_root, chapters_cfg)
        if not os.path.exists(chapters_base) and chapters_cfg.startswith("latex/"):
            chapters_base = os.path.join(self.repo_root, chapters_cfg[len("latex/"):])
        all_dirs = [d for d in sorted(os.listdir(chapters_base)) if os.path.isdir(os.path.join(chapters_base, d))] if os.path.exists(chapters_base) else []

        matches: List[str] = []
        if self._explicit_dir_prefix:
            matches = [d for d in all_dirs if d == self._explicit_dir_prefix or d.startswith(self._explicit_dir_prefix + "_")]
        if not matches and self.part_num is not None:
            if self.chapter_num == 0:
                prefixes = [f"Part{self.part_num:02d}_00_Intro_", f"Part{self.part_num:02d}_Chapter00_"]
            else:
                prefixes = [f"Part{self.part_num:02d}_Game{self.chapter_num:02d}_", f"Part{self.part_num:02d}_Chapter{self.chapter_num:02d}_"]
            for pref in prefixes:
                matches = [d for d in all_dirs if d.startswith(pref)]
                if matches:
                    break
        elif not matches:
            legacy_prefix = f"Chapter{self.chapter_num:02d}_"
            matches = [d for d in all_dirs if d.startswith(legacy_prefix)]
            if not matches:
                if self.chapter_num == 0:
                    hier_pat = re.compile(r"^Part(\d+)_(?:00_Intro|Chapter00)_")
                else:
                    hier_pat = re.compile(rf"^Part(\d+)_(?:Game{self.chapter_num:02d}|Chapter{self.chapter_num:02d})_")
                matches = [d for d in all_dirs if hier_pat.match(d)]

        if not matches and len(all_dirs) == 1 and self.chapter_num == 1 and self.course_config.get("total_chapters") == 1:
            matches = [all_dirs[0]]
        if len(matches) > 1 and self.part_num is None:
            raise ValueError(
                f"Ambiguous module {self.chapter_num:02d} in {chapters_base}: matched {matches}. Specify --part <N>."
            )
        if not matches:
            target_desc = (
                f"Part{self.part_num:02d}_{'00_Intro' if self.chapter_num == 0 else f'Game{self.chapter_num:02d}'}_*"
                if self.part_num is not None
                else f"Chapter{self.chapter_num:02d}_* or Part*_{'00_Intro' if self.chapter_num == 0 else f'Game{self.chapter_num:02d}'}_*"
            )
            raise FileNotFoundError(f"No chapter folder matching '{target_desc}' in {chapters_base}")

        self.chapter_dir_name = matches[0]
        self._module_kind = "chapter"
        intro_match = re.match(r"^Part(\d+)_00_Intro_", self.chapter_dir_name)
        game_match = re.match(r"^Part(\d+)_Game(\d+)_", self.chapter_dir_name)
        part_match = re.match(r"^Part(\d+)_Chapter(\d+)_", self.chapter_dir_name)
        if intro_match:
            self.part_num = int(intro_match.group(1))
            self.chapter_num = 0
            self._module_kind = "intro"
        elif game_match:
            self.part_num = int(game_match.group(1))
            self.chapter_num = int(game_match.group(2))
            self._module_kind = "game"
        elif part_match:
            self.part_num = int(part_match.group(1))
            self.chapter_num = int(part_match.group(2))
        self.chapter_dir = os.path.join(chapters_base, self.chapter_dir_name)
        self.chapter_id = self.chapter_dir_name

        # Standard file paths
        self.base_tex_file = os.path.join(self.chapter_dir, f"{self.chapter_dir_name}.tex")
        if self.grayscale:
            self.tex_file = os.path.join(self.chapter_dir, f"{self.chapter_dir_name}_grayscale.tex")
            self.pdf_file = os.path.join(self.chapter_dir, f"{self.chapter_dir_name}_grayscale.pdf")
            self.log_file = os.path.join(self.chapter_dir, f"{self.chapter_dir_name}_grayscale.log")
            self.diagrams_dir = os.path.join(self.chapter_dir, "build", "diagrams_grayscale")
        else:
            self.tex_file = self.base_tex_file
            self.pdf_file = os.path.join(self.chapter_dir, f"{self.chapter_dir_name}.pdf")
            self.log_file = os.path.join(self.chapter_dir, f"{self.chapter_dir_name}.log")
            self.diagrams_dir = os.path.join(self.chapter_dir, "build", "diagrams")

        self.chapter_pgn = None
        self.diagrams_json = os.path.join(self.chapter_dir, "diagrams.json")
        self.lichess_json = os.path.join(self.chapter_dir, "lichess_exercises.json")

        # Master database sync paths (all PGN files reside strictly in My Courses PGN Database)
        db_base = os.path.join(self.repo_root, "My Courses PGN Database", self.course_id)
        self.db_course_dir = db_base
        self.db_chapter_pgn = os.path.join(self.db_course_dir, f"{self.chapter_dir_name}.pgn")
        self.db_modules_dir = os.path.join(self.db_course_dir, "modules")

    @staticmethod
    def _parse_chapter_spec(chapter_spec: Union[int, str], part_num: Optional[int]) -> Tuple[Optional[int], int, Optional[str]]:
        """Parse integer chapter or hierarchical spec ('Part01_00_Intro', 'Part01_Game01', '1.00', etc.)."""
        if isinstance(chapter_spec, int):
            return (int(part_num) if part_num is not None else None), chapter_spec, None
        s = str(chapter_spec).strip()
        m_intro = re.match(r"^Part(\d+)_00_Intro(?:_.*)?$", s)
        if m_intro:
            p = int(part_num) if part_num is not None else int(m_intro.group(1))
            return p, 0, s
        m_game = re.match(r"^Part(\d+)_Game(\d+)(?:_.*)?$", s)
        if m_game:
            p = int(part_num) if part_num is not None else int(m_game.group(1))
            return p, int(m_game.group(2)), s
        m_full = re.match(r"^Part(\d+)_Chapter(\d+)(?:_.*)?$", s)
        if m_full:
            p = int(part_num) if part_num is not None else int(m_full.group(1))
            return p, int(m_full.group(2)), s
        m_dot = re.match(r"^(\d+)\.(\d+)$", s)
        if m_dot:
            p = int(part_num) if part_num is not None else int(m_dot.group(1))
            return p, int(m_dot.group(2)), None
        m_ch = re.match(r"^Chapter(\d+)(?:_.*)?$", s)
        if m_ch:
            return (int(part_num) if part_num is not None else None), int(m_ch.group(1)), s
        return (int(part_num) if part_num is not None else None), int(s), None

    @property
    def module_prefix(self) -> str:
        """Sortable canonical prefix (e.g. 'Part01_00_Intro', 'Part01_Game01', or 'Chapter01')."""
        if self.part_num is not None:
            if self._module_kind == "intro":
                return f"Part{self.part_num:02d}_00_Intro"
            if self._module_kind == "game":
                return f"Part{self.part_num:02d}_Game{self.chapter_num:02d}"
            return f"Part{self.part_num:02d}_Chapter{self.chapter_num:02d}"
        return f"Chapter{self.chapter_num:02d}"

    @property
    def chapter_label(self) -> str:
        """Human-readable label (e.g. 'Part 01 - 00 Intro', 'Part 01 - Game 01', or 'Chapter 01')."""
        if self.part_num is not None:
            if self._module_kind == "intro":
                return f"Part {self.part_num:02d} - 00 Intro"
            if self._module_kind == "game":
                return f"Part {self.part_num:02d} - Game {self.chapter_num:02d}"
            return f"Part {self.part_num:02d} - Chapter {self.chapter_num:02d}"
        return f"Chapter {self.chapter_num:02d}"

    def is_section_intro(self) -> bool:
        """Return True if diagrams.json declares a conceptual section overview without games."""
        if not os.path.exists(self.diagrams_json):
            return False
        try:
            with open(self.diagrams_json, "r", encoding="utf-8") as f:
                data = json.load(f)
            meta = data.get("meta", {})
            return isinstance(meta, dict) and meta.get("module_type") == "section_intro"
        except Exception:
            return False

    def standardize_diagrams(self, write_back: bool = True) -> Dict[str, DiagramEntry]:
        """Standardize diagrams.json schema and optionally overwrite in place."""
        if os.path.exists(self.diagrams_json):
            return load_and_standardize_diagrams(self.diagrams_json, write_back=write_back)
        return {}

    def load_games_from_pgn(self, pgn_path: Optional[str] = None) -> List[chess.pgn.Game]:
        """Load all chess.pgn.Game objects from a PGN file."""
        target = pgn_path or self.db_chapter_pgn
        if not os.path.exists(target):
            mod_fallback = os.path.join(self.db_modules_dir, f"{self.chapter_dir_name}.pgn")
            if os.path.exists(mod_fallback):
                target = mod_fallback
            else:
                chapter_fallback = os.path.join(self.chapter_dir, f"{self.chapter_dir_name}.pgn")
                if os.path.exists(chapter_fallback):
                    target = chapter_fallback
                else:
                    raise FileNotFoundError(f"Cannot find source PGN at {target}")

        games: List[chess.pgn.Game] = []
        with open(target, "r", encoding="utf-8", errors="replace") as f:
            while True:
                g = chess.pgn.read_game(f)
                if g is None:
                    break
                games.append(g)
        return games

    def export_games(self, games: List[chess.pgn.Game], output_path: str) -> None:
        """Write games list to a clean UTF-8 encoded PGN file."""
        os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            exporter = chess.pgn.FileExporter(f)
            for g in games:
                g.accept(exporter)
                f.write("\n\n")

    def partition_games(self, games: List[chess.pgn.Game]) -> Dict[str, List[chess.pgn.Game]]:
        """
        Archetype-specific partitioning of chapter games into modular sub-PGN collections.
        Must be implemented by subclasses.
        """
        raise NotImplementedError("Subclasses must implement partition_games")

    def consolidate_games(
        self,
        games: List[chess.pgn.Game],
        respect_sections: bool = True,
        label: str = "module",
    ) -> List[chess.pgn.Game]:
        """
        Single-Tree Intra-Module Consolidation Guard:
        Merges identical starting positions, continuation fragments, and intra-module
        transpositions within the same section/module into unified AST trees.
        """
        merged, logs = consolidate_intra_module_games(
            games,
            dedup_siblings=True,
            respect_sections=respect_sections,
        )
        if logs:
            print(f"[AST CONSOLIDATION] ({label}): {len(games)} -> {len(merged)} game(s)")
            for line in logs:
                print(f"  * {line}")
        return merged

    def sync_pgn_artifacts(self, games: List[chess.pgn.Game], partitioned: Dict[str, List[chess.pgn.Game]]) -> List[str]:
        """
        Centralized output synchronization:
        1. Consolidates & syncs master PGN to My Courses PGN Database/<course_id>/
        2. Consolidates & writes modular sub-PGNs to My Courses PGN Database/<course_id>/modules/
        Note: chapters/ never contains PGN files.
        Returns list of all written file paths.
        """
        written_files = []

        consolidated_master = self.consolidate_games(games, respect_sections=True, label=os.path.basename(self.db_chapter_pgn))

        # 1. Database master PGN
        try:
            self.export_games(consolidated_master, self.db_chapter_pgn)
        except PermissionError:
            print(f"[INFO] {os.path.basename(self.db_chapter_pgn)} is currently open in an external viewer (e.g. ChessBase). Existing master file retained.")
        written_files.append(self.db_chapter_pgn)

        # 2. Modular PGNs
        os.makedirs(self.db_modules_dir, exist_ok=True)
        for module_name, mod_games in partitioned.items():
            if not mod_games:
                continue
            filename = f"{self.module_prefix}_{module_name}.pgn"
            mod_path = os.path.join(self.db_modules_dir, filename)
            consolidated_mod = self.consolidate_games(mod_games, respect_sections=True, label=filename)
            try:
                self.export_games(consolidated_mod, mod_path)
            except PermissionError:
                print(f"[INFO] {filename} is currently open in an external viewer (e.g. ChessBase). Existing file retained.")
            written_files.append(mod_path)

        return written_files

    def validate_pgn_artifacts(self, file_paths: List[str]) -> bool:
        """
        Run automated AST validation on all written PGN files using docs/validate_pgn.py.
        Returns True if all files pass with 0 errors.
        """
        all_passed = True
        print(f"\n--- Running Automated PGN AST Validation ({len(file_paths)} files) ---")
        for fp in file_paths:
            issues = validate_single_pgn(fp)
            if issues:
                all_passed = False
                print(f"[FAIL] {os.path.basename(fp)}: {len(issues)} issue(s) detected:")
                for iss in issues:
                    print(f"       * {iss}")
            else:
                print(f"[PASS] {os.path.basename(fp)}: 0 errors.")

        return all_passed

    def ensure_diagrams(self) -> None:
        """
        Ensure diagrams are rendered and up-to-date in self.diagrams_dir.
        Renders automatically if any diagram PNG is missing or older than diagrams.json / lichess_exercises.json.
        """
        from render_all_diagrams import render_chapter_diagrams, resolve_chapter_fens
        config_path = os.path.join(self.latex_root, "templates", "config.json")
        with open(config_path, "r", encoding="utf-8") as f:
            config = json.load(f)

        needs_render = False
        if not os.path.exists(self.diagrams_dir) or not os.listdir(self.diagrams_dir):
            needs_render = True
        else:
            src_mtimes = [
                os.path.getmtime(p)
                for p in (self.diagrams_json, self.lichess_json)
                if os.path.exists(p)
            ]
            latest_src = max(src_mtimes, default=0.0)
            expected_ids = list(resolve_chapter_fens(self.chapter_dir).keys())
            for diag_id in expected_ids:
                png_path = os.path.join(self.diagrams_dir, f"{diag_id}.png")
                if not os.path.exists(png_path) or (latest_src > 0 and os.path.getmtime(png_path) < latest_src):
                    needs_render = True
                    break

        if needs_render:
            mode_str = "grayscale" if self.grayscale else "color"
            print(f"--- Rendering {mode_str} diagrams for {self.chapter_dir_name} ---")
            n = render_chapter_diagrams(self.chapter_dir, config, out_dir=self.diagrams_dir, grayscale=self.grayscale)
            print(f"Rendered {n} {mode_str} diagrams in {os.path.basename(self.diagrams_dir)}")

    def compile_tex(self) -> bool:
        """
        Compile LaTeX booklet into PDF using XeLaTeX twice with templates/ on TEXINPUTS.
        In grayscale mode, generates <chapter_name>_grayscale.tex pointing to build/diagrams_grayscale/.
        """
        self.ensure_diagrams()

        if self.grayscale:
            if not os.path.exists(self.base_tex_file):
                print(f"[ERROR] Base LaTeX file not found: {self.base_tex_file}")
                return False
            with open(self.base_tex_file, "r", encoding="utf-8") as f:
                content = f.read()
            # Replace diagram paths with grayscale directory
            grayscale_content = content.replace("build/diagrams/", "build/diagrams_grayscale/")
            with open(self.tex_file, "w", encoding="utf-8") as f:
                f.write(grayscale_content)

        if not os.path.exists(self.tex_file):
            print(f"[ERROR] LaTeX file not found: {self.tex_file}")
            return False

        print(f"\n--- Compiling LaTeX Booklet with XeLaTeX: {os.path.basename(self.tex_file)} ---")
        env = os.environ.copy()
        templates_dir = os.path.join(self.latex_root, "templates")
        texinputs = env.get("TEXINPUTS", "")
        env["TEXINPUTS"] = f".;{templates_dir};{texinputs}"

        tex_filename = os.path.basename(self.tex_file)

        for run in range(1, 3):
            print(f"  XeLaTeX Pass {run}/2...")
            res = subprocess.run(
                ["xelatex", "-interaction=nonstopmode", tex_filename],
                cwd=self.chapter_dir,
                env=env,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            if res.returncode != 0:
                print(f"[WARNING] XeLaTeX exited with code {res.returncode}. Checking resulting PDF/LOG.")

        if not os.path.exists(self.pdf_file):
            print(f"[ERROR] PDF generation failed: {self.pdf_file} does not exist.")
            return False

        print(f"[OK] Generated {self.pdf_file}")
        return True

    def validate_layout(self) -> bool:
        """
        Run layout verification via check_layout.py (fill ratio >= 0.58, overfull/underfull boxes).
        """
        if not os.path.exists(self.pdf_file) or not os.path.exists(self.log_file):
            print("[ERROR] PDF or LOG file missing for layout check.")
            return False

        print(f"\n--- Running Layout Verification Gate: {os.path.basename(self.pdf_file)} ---")
        passed = check_layout(self.pdf_file, self.log_file)
        if passed:
            print("[PASS] Layout verification passed.")
        else:
            print("[FAIL] Layout verification reported warnings/errors.")
        return passed

    def build_pgn(self) -> bool:
        """
        Build and synchronize PGN artifacts, followed by regression AST validation.
        """
        print(f"\n=======================================================")
        print(f"BUILDING PGN: {self.course_id} - {self.chapter_label}")
        print(f"=======================================================")

        # Normalize schema first
        self.standardize_diagrams(write_back=True)

        # Handle conceptual section_intro modules (prose + illustrative diagram, 0 full games)
        if self.is_section_intro() and not os.path.exists(self.db_chapter_pgn):
            print("Module type: conceptual section overview (0 playable games).")
            if hasattr(self, "verify_source_fidelity"):
                ok, report = self.verify_source_fidelity([])
                print(report)
                if not ok:
                    return False
            return True

        games = self.load_games_from_pgn()
        print(f"Loaded {len(games)} games from source PGN.")
        games = self.consolidate_games(games, respect_sections=True, label=self.chapter_dir_name)

        # Source Fidelity Quality Gate: Zero extraneous moves or speculative branches
        if hasattr(self, "verify_source_fidelity"):
            ok, report = self.verify_source_fidelity(games)
            print(report)
            if not ok:
                return False

        partitioned = self.partition_games(games)
        for section_name, sec_games in partitioned.items():
            print(f"  * {section_name}: {len(sec_games)} games")

        written_paths = self.sync_pgn_artifacts(games, partitioned)
        print(f"Synchronized {len(written_paths)} PGN files.")

        valid = self.validate_pgn_artifacts(written_paths)
        return valid

    def build_tex(self) -> bool:
        """
        Compile LaTeX booklet and run layout quality gates.
        """
        print(f"\n=======================================================")
        print(f"BUILDING TEX: {self.course_id} - {self.chapter_label}")
        print(f"=======================================================")

        compiled = self.compile_tex()
        if not compiled:
            return False

        layout_valid = self.validate_layout()
        return layout_valid

    def build_all(self) -> bool:
        """Run complete build: PGN synthesis + validation, then LaTeX + layout check."""
        pgn_ok = self.build_pgn()
        tex_ok = self.build_tex()
        return pgn_ok and tex_ok
