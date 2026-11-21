"""
GameCollectionBuilder for annotated master game collection courses (chernev_logical_chess).
Handles complete annotated games, modular game partitions, and standardized clean cover pages.

Formatting & Anonymity Standard (Part01_00_Intro..Part03_Game33):
- Cover page must stay clean using templates/game_booklet.tex or templates/section_intro_booklet.tex:
  Part/Game (or Part/Intro) title, player matchup (or topic subtitle), metadata, and "Garry Markus" only.
- Module folders & filenames use zero-padded sortable hierarchy:
  PartXX_00_Intro_<Topic> (section essays) and PartXX_GameYY_<Matchup> (games).
- Zero mentions of the source book title ("Logical Chess: Move By Move") or source author
  ("Irving Chernev" / "Chernev") in cover pages, prose, footers, or PGN headers/comments.
- PGN [Annotator] header tag is strictly "Chess Analysis".
"""

import os
import re
from typing import List, Dict, Optional, Tuple
import chess.pgn

from builders.base import BaseBuilder


class GameCollectionBuilder(BaseBuilder):
    """
    Builder archetype for game collection courses (e.g. chernev_logical_chess).
    """

    AUTHOR_CREDIT = "Garry Markus"
    ANNOTATOR_TAG = "Chess Analysis"
    COVER_TEMPLATE = "templates/game_booklet.tex"

    FORBIDDEN_BRAND_PATTERNS = [
        (r"\bChernev\b", "Source author name 'Chernev'"),
        (r"\bIrving\b", "Source author name 'Irving'"),
        (r"\bLogical\s+Chess\b", "Source book title 'Logical Chess'"),
        (r"\bCurriculum\s+Edition\b", "Extraneous series subtitle 'Curriculum Edition'"),
        (r"\bGarryMarkus\b", "Spaceless 'GarryMarkus' (must be 'Garry Markus')"),
    ]

    @classmethod
    def render_cover_page(cls, chapter_title: str, matchup: str, metadata: str) -> str:
        """
        Render the standard clean cover page for Logical Chess game modules.
        Matches templates/game_booklet.tex with game details and "Garry Markus" only.
        """
        return (
            "\\begin{titlepage}\n"
            "    \\centering\n"
            "    \\vspace*{7.2cm}\n"
            f"    {{\\huge \\textbf{{{chapter_title}}}\\par}}\n"
            "    \\vspace{0.7cm}\n"
            f"    {{\\LARGE \\textbf{{{matchup}}}\\par}}\n"
            "    \\vspace{0.4cm}\n"
            f"    {{\\large {metadata}\\par}}\n"
            "    \\vspace{1.5cm}\n"
            f"    {{\\Large {cls.AUTHOR_CREDIT}\\par}}\n"
            "    \\vfill\n"
            "\\end{titlepage}"
        )

    @classmethod
    def check_clean_branding(cls, text: str, label: str = "file") -> List[str]:
        """Scan text for forbidden book titles, author names, or non-standard credits."""
        violations: List[str] = []
        for pat, desc in cls.FORBIDDEN_BRAND_PATTERNS:
            matches = re.findall(pat, text, flags=re.IGNORECASE)
            if matches:
                violations.append(f"{label}: forbidden {desc} found ({matches[:3]})")
        return violations

    def verify_tex_branding(self, tex_path: Optional[str] = None) -> Tuple[bool, str]:
        """
        Verify clean cover page and branding compliance on a LaTeX module file:
        - Zero source book/author references.
        - Title page credits exclusively 'Garry Markus'.
        """
        target = tex_path or self.base_tex_file
        if not os.path.exists(target):
            return False, f"Missing LaTeX source file: {target}"

        with open(target, "r", encoding="utf-8") as f:
            content = f.read()

        violations = self.check_clean_branding(content, label=os.path.basename(target))

        tp_match = re.search(r"\\begin\{titlepage\}(.*?)\\end\{titlepage\}", content, flags=re.DOTALL)
        if not tp_match:
            violations.append(f"{os.path.basename(target)}: missing \\begin{{titlepage}}...\\end{{titlepage}} block.")
        else:
            titlepage = tp_match.group(1)
            if self.AUTHOR_CREDIT not in titlepage:
                violations.append(
                    f"{os.path.basename(target)}: cover page must credit '{self.AUTHOR_CREDIT}'."
                )

        if violations:
            msg = "TeX Branding Gate FAILED:\n" + "\n".join(f"  * {v}" for v in violations)
            return False, msg

        return True, f"[PASS] Clean Cover & Branding Gate ({os.path.basename(target)}): verified."

    def verify_source_fidelity(self, games: List[chess.pgn.Game]) -> Tuple[bool, str]:
        """
        Verify PGN headers, source citations in diagrams.json, and absence of book/author names.
        """
        violations: List[str] = []

        if os.path.exists(self.diagrams_json):
            import json
            with open(self.diagrams_json, "r", encoding="utf-8") as f:
                raw_json = f.read()
            violations.extend(self.check_clean_branding(raw_json, label="diagrams.json"))
            diags = json.loads(raw_json)
            for k, v in diags.items():
                if k in ("scoring", "meta", "metadata") or not isinstance(v, dict):
                    continue
                src = v.get("source") or v.get("game")
                if not src or not str(src).strip():
                    violations.append(f"Diagram '{k}' lacks source citation.")

        for idx, g in enumerate(games, start=1):
            annotator = g.headers.get("Annotator", "")
            if annotator != self.ANNOTATOR_TAG:
                violations.append(
                    f"Game {idx}: [Annotator] must be '{self.ANNOTATOR_TAG}', found '{annotator}'."
                )
            for tag_key, tag_val in g.headers.items():
                violations.extend(self.check_clean_branding(str(tag_val), label=f"Game {idx} [{tag_key}]"))

        if violations:
            msg = f"Source Fidelity Gate FAILED with {len(violations)} violation(s):\n" + "\n".join(f"  * {v}" for v in violations)
            return False, msg

        return True, "[PASS] Source Fidelity & Branding Gate: verified across diagrams and PGNs."

    def build_tex(self) -> bool:
        """
        Validate clean cover page & branding before running LaTeX compilation and layout check.
        """
        ok, report = self.verify_tex_branding(self.base_tex_file)
        print(report)
        if not ok:
            return False

        built = super().build_tex()
        if built and self.grayscale:
            gs_ok, gs_report = self.verify_tex_branding(self.tex_file)
            print(gs_report)
            return gs_ok
        return built

    def partition_games(self, games: List[chess.pgn.Game]) -> Dict[str, List[chess.pgn.Game]]:
        """
        Partition games into balanced modules.
        If a module contains a single game, preserves descriptive <Matchup> suffix.
        If multiple games, partitions into chunks of up to 4 games.
        """
        n = len(games)
        parts: Dict[str, List[chess.pgn.Game]] = {}
        if n == 1:
            m = re.match(r"^(?:Part\d+_)?(?:Game\d+|00_Intro|Chapter\d+_Game_\d+|Chapter\d+)_(.+)$", self.chapter_dir_name)
            mod_key = m.group(1) if m else f"Game_{self.chapter_num:02d}"
            parts[mod_key] = games
            return parts

        chunk_size = 4
        part_idx = 1
        for i in range(0, n, chunk_size):
            chunk = games[i : i + chunk_size]
            start_num = i + 1
            end_num = min(i + chunk_size, n)
            part_name = f"Part{part_idx}_Games_{start_num:02d}_to_{end_num:02d}"
            parts[part_name] = chunk
            part_idx += 1

        return parts

    def sync_pgn_artifacts(self, games: List[chess.pgn.Game], partitioned: Dict[str, List[chess.pgn.Game]]) -> List[str]:
        """
        Consolidate & sync GameCollection PGN artifacts:
        1. Writes modular single-game PGN to My Courses PGN Database/<course_id>/modules/
        2. Automatically updates master consolidated PGN in My Courses PGN Database/<course_id>/Logical_Chess_Move_by_Move.pgn
        Does not pollute the course root directory with loose 1-game files.
        """
        written_files = []
        os.makedirs(self.db_modules_dir, exist_ok=True)

        # 1. Write modular PGN
        mod_filename = f"{self.chapter_dir_name}.pgn"
        mod_path = os.path.join(self.db_modules_dir, mod_filename)
        consolidated_game = self.consolidate_games(games, respect_sections=True, label=mod_filename)
        try:
            self.export_games(consolidated_game, mod_path)
        except PermissionError:
            print(f"[INFO] {mod_filename} is currently open in an external viewer. Existing file retained.")
        written_files.append(mod_path)

        # 2. Re-compile master consolidated database across all completed games in modules/
        master_db_path = os.path.join(self.db_course_dir, "Logical_Chess_Move_by_Move.pgn")
        all_module_files = sorted(
            [f for f in os.listdir(self.db_modules_dir) if f.endswith(".pgn")]
        )
        all_games = []
        for mf in all_module_files:
            mp = os.path.join(self.db_modules_dir, mf)
            with open(mp, "r", encoding="utf-8", errors="replace") as f:
                while True:
                    g = chess.pgn.read_game(f)
                    if g is None:
                        break
                    all_games.append(g)

        try:
            with open(master_db_path, "w", encoding="utf-8") as out:
                for g in all_games:
                    exporter = chess.pgn.FileExporter(out)
                    g.accept(exporter)
                    out.write("\n\n")
            written_files.append(master_db_path)
            print(f"[MASTER DATABASE SYNC] Updated {os.path.basename(master_db_path)} with {len(all_games)} games.")
        except PermissionError:
            print(f"[INFO] {os.path.basename(master_db_path)} is currently open in an external viewer. Existing master file retained.")

        return written_files

