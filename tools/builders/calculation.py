"""
CalculationBuilder for calculation training courses (ramesh_improve_your_chess).
Handles level-tagged Theory positions, calculation exercises, and module-level PGN sync.
"""

import os
from typing import Dict, List, Tuple
import chess.pgn

from builders.base import BaseBuilder
from pgn_utils import consolidate_intra_module_games


class CalculationBuilder(BaseBuilder):
    """
    Builder archetype for calculation courses (e.g. ramesh_improve_your_chess).
    """

    ANNOTATOR_TAG = "Chess Analysis"

    def partition_games(self, games: List[chess.pgn.Game]) -> Dict[str, List[chess.pgn.Game]]:
        """
        Partition chapter games into Theory and Exercises.
        Defaults to Theory unless Section/Event explicitly indicates Exercises.
        """
        theory_games: List[chess.pgn.Game] = []
        exercise_games: List[chess.pgn.Game] = []

        for g in games:
            sec = g.headers.get("Section", "")
            event = g.headers.get("Event", "")
            if sec in ("Exercises", "Book Exercises", "Practice") or "Exercise" in event:
                g.headers["Section"] = "Book Exercises"
                exercise_games.append(g)
            else:
                g.headers["Section"] = "Theory"
                theory_games.append(g)

        theory_games, t_logs = consolidate_intra_module_games(theory_games, dedup_siblings=True, respect_sections=True)
        exercise_games, e_logs = consolidate_intra_module_games(exercise_games, dedup_siblings=True, respect_sections=True)
        for line in t_logs + e_logs:
            print(f"  [CalculationBuilder AST Guard] {line}")

        result: Dict[str, List[chess.pgn.Game]] = {}
        if theory_games:
            result["Theory"] = theory_games
        if exercise_games:
            result["Book_Exercises"] = exercise_games
        return result

    def verify_source_fidelity(self, games: List[chess.pgn.Game]) -> Tuple[bool, str]:
        """Verify source citations in diagrams.json and standardized [Annotator] headers."""
        violations: List[str] = []

        if os.path.exists(self.diagrams_json):
            import json
            with open(self.diagrams_json, "r", encoding="utf-8") as f:
                diags = json.load(f)
            for k, v in diags.items():
                if k in ("scoring", "meta", "metadata") or not isinstance(v, dict):
                    continue
                src = v.get("source") or v.get("game")
                if not src or not str(src).strip():
                    violations.append(f"Diagram '{k}' lacks source citation.")

        for idx, g in enumerate(games, start=1):
            annotator = g.headers.get("Annotator", "")
            if annotator and annotator != self.ANNOTATOR_TAG:
                violations.append(
                    f"Game {idx}: [Annotator] must be '{self.ANNOTATOR_TAG}', found '{annotator}'."
                )

        if violations:
            msg = f"Calculation Fidelity Gate FAILED with {len(violations)} violation(s):\n" + "\n".join(
                f"  * {v}" for v in violations
            )
            return False, msg

        return True, "[PASS] Calculation Fidelity Gate: verified across diagrams and PGNs."

    def sync_pgn_artifacts(
        self, games: List[chess.pgn.Game], partitioned: Dict[str, List[chess.pgn.Game]]
    ) -> List[str]:
        """
        Sync chapter PGN cleanly to My Courses PGN Database/<course_id>/modules/<chapter_dir_name>.pgn
        without polluting the course root directory.
        """
        os.makedirs(self.db_modules_dir, exist_ok=True)
        mod_filename = f"{self.chapter_dir_name}.pgn"
        mod_path = os.path.join(self.db_modules_dir, mod_filename)
        consolidated = self.consolidate_games(games, respect_sections=True, label=mod_filename)
        try:
            self.export_games(consolidated, mod_path)
        except PermissionError:
            print(f"[INFO] {mod_filename} is currently open in an external viewer. Existing file retained.")
        return [mod_path]
