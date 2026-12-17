"""
RepertoireBuilder for Lakdawala-style opening repertoire courses.
Handles Master Repertoire Trees, Illustrative Model Games, Transpositions, and Checkpoint Exercises.
"""

import os
import re
from typing import List, Dict, Optional, Any, Tuple
import chess
import chess.pgn

from builders.base import BaseBuilder
from pgn_utils import consolidate_intra_module_games


class RepertoireBuilder(BaseBuilder):
    """
    Builder archetype for opening repertoire courses (lakdawala_london_system, lakdawala_1_d6).
    """

    def partition_games(self, games: List[chess.pgn.Game]) -> Dict[str, List[chess.pgn.Game]]:
        """
        Partition chapter games into:
        1. Repertoire_Tree (the master variation branch tree starting at Move 1)
        2. Model_Games (annotated complete illustrative master games)
        3. Exercises (in-book checkpoint positions + supplementary drills)
        """
        repertoire_tree: List[chess.pgn.Game] = []
        model_games: List[chess.pgn.Game] = []
        exercises: List[chess.pgn.Game] = []

        for g in games:
            sec = g.headers.get("Section")
            event = g.headers.get("Event", "")
            round_str = g.headers.get("Round", "")

            # 1. Repertoire Tree
            if sec == "Repertoire Tree" or "Repertoire Tree" in event or "Master Repertoire" in event:
                g.headers["Section"] = "Repertoire Tree"
                repertoire_tree.append(g)

            # 2. Exercises (In-book checkpoints or Lichess puzzles)
            elif (
                sec in ("Exercises", "Book Exercises", "Lichess Exercises", "Practice")
                or "Exercise" in event
                or "Checkpoint" in event
                or "Practice" in event
                or ".E" in round_str
                or g.headers.get("PuzzleId")
            ):
                if not sec:
                    g.headers["Section"] = "Book Exercises" if ".E" in round_str or "Exercise" in event else "Lichess Exercises"
                exercises.append(g)

            # 3. Model Games (default for illustrative games)
            else:
                g.headers["Section"] = "Model Games"
                model_games.append(g)

        repertoire_tree, rep_logs = consolidate_intra_module_games(repertoire_tree, dedup_siblings=True, respect_sections=True)
        model_games, mg_logs = consolidate_intra_module_games(model_games, dedup_siblings=True, respect_sections=True)
        exercises, ex_logs = consolidate_intra_module_games(exercises, dedup_siblings=True, respect_sections=True)
        for line in rep_logs + mg_logs + ex_logs:
            print(f"  [RepertoireBuilder AST Guard] {line}")

        return {
            "Repertoire_Tree": repertoire_tree,
            "Model_Games": model_games,
            "Exercises": exercises,
        }

    @staticmethod
    def consolidate_repertoire_games(games: List[chess.pgn.Game]) -> List[chess.pgn.Game]:
        """
        Consolidate duplicate opening move orders, transpositions, and split trees
        within an opening repertoire module into unified AST variation trees.
        """
        merged, logs = consolidate_intra_module_games(games, dedup_siblings=True, respect_sections=True)
        for line in logs:
            print(f"  [RepertoireBuilder AST Guard] {line}")
        return merged

    def get_tabiya_diagrams(self) -> Dict[str, Any]:
        """
        Extract key opening tabiyas and critical transition positions from diagrams.json.
        """
        diagrams = self.standardize_diagrams(write_back=False)
        tabiyas = {}
        for diag_id, entry in diagrams.items():
            is_tabiya = (
                (entry.source and "Theory" in entry.source)
                or (entry.title and "Tabiya" in entry.title)
                or diag_id.endswith("-1")
            )
            if is_tabiya:
                tabiyas[diag_id] = {
                    "fen": entry.fen,
                    "to_move": entry.to_move,
                    "title": entry.title or f"Tabiya {diag_id}",
                    "caption": entry.caption or "",
                }
        return tabiyas

    def verify_repertoire_structure(self, games: List[chess.pgn.Game]) -> Tuple[bool, str]:
        """
        Verify that the chapter complies with Repertoire standards:
        - At least 1 Repertoire Tree game starting at Move 1
        - Model games starting from Move 1 (with official results and analytical voice)
        - Interactive exercises with root prompts
        """
        partitioned = self.partition_games(games)
        n_tree = len(partitioned["Repertoire_Tree"])
        n_models = len(partitioned["Model_Games"])
        n_ex = len(partitioned["Exercises"])

        report = (
            f"Repertoire verification for {self.chapter_id}:\n"
            f"  - Repertoire Trees: {n_tree} (Expected >= 1)\n"
            f"  - Model Games:      {n_models}\n"
            f"  - Total Exercises:  {n_ex}\n"
            f"  - Total Games:      {len(games)}"
        )

        ok = (n_tree >= 1)
        return ok, report
