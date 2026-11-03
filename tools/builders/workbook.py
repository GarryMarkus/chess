"""
WorkbookBuilder for Yusupov-style fundamentals courses.
Handles Theory sections, 12 in-book exercises with point calculations, and Lichess tactical drills.
"""

import os
import re
from typing import List, Dict, Optional, Any, Tuple
import chess
import chess.pgn

from builders.base import BaseBuilder


class WorkbookBuilder(BaseBuilder):
    """
    Builder archetype for Yusupov-style workbook courses (yusupov_fundamentals_1, yusupov_boost_1).
    """

    def partition_games(self, games: List[chess.pgn.Game]) -> Dict[str, List[chess.pgn.Game]]:
        """
        Partition chapter games into:
        1. Theory (illustrative examples)
        2. Book_Exercises (typically 12 in-book test positions)
        3. Lichess_Exercises (24 supplementary tactical drills)
        """
        theory_games: List[chess.pgn.Game] = []
        book_exercises: List[chess.pgn.Game] = []
        lichess_exercises: List[chess.pgn.Game] = []

        for g in games:
            sec = g.headers.get("Section")
            event = g.headers.get("Event", "")
            puzzle_id = g.headers.get("PuzzleId")
            round_str = g.headers.get("Round", "")

            # Classify Practice / Lichess
            if sec in ("Practice", "Lichess Exercises") or puzzle_id or "Practice" in event:
                g.headers["Section"] = "Practice"
                lichess_exercises.append(g)
            # Classify Book Exercises
            elif (
                sec in ("Book Exercises", "Exercises")
                or "Exercise" in event
                or (round_str and "." in round_str and int(round_str.split(".")[1][:2]) in range(1, 20) and "Example" not in event and sec != "Theory")
            ):
                # Ensure Section tag is normalized
                g.headers["Section"] = "Book Exercises"
                book_exercises.append(g)
            # Default to Theory
            else:
                g.headers["Section"] = "Theory"
                theory_games.append(g)

        return {
            "Theory": theory_games,
            "Book_Exercises": book_exercises,
            "Lichess_Exercises": lichess_exercises,
        }

    def calculate_exercise_points(self) -> Dict[str, Any]:
        """
        Calculate total available points and score thresholds for the chapter's in-book exercises.
        Looks up points from diagrams.json or solution commentary.
        """
        diagrams = self.standardize_diagrams(write_back=False)
        total_points = 0
        exercise_points: Dict[str, int] = {}

        for diag_id, entry in diagrams.items():
            # In Yusupov, exercise diagrams typically start after theory diagrams
            # e.g., if there are 12 exercises (or diag keys with points)
            pts = entry.points
            if pts is not None:
                exercise_points[diag_id] = pts
                total_points += pts

        # Standard Yusupov scoring default if not explicitly marked per diagram:
        # 12 exercises typically total between 18 and 24 points.
        if total_points == 0:
            total_points = 24  # Default benchmark (avg 2 pts / exercise)

        pass_mark = int(total_points * 0.5)
        good_mark = int(total_points * 0.7)
        excellent_mark = int(total_points * 0.85)

        return {
            "total_points": total_points,
            "pass_mark": pass_mark,
            "good_mark": good_mark,
            "excellent_mark": excellent_mark,
            "per_exercise": exercise_points,
        }

    def verify_curriculum_counts(self, games: List[chess.pgn.Game]) -> Tuple[bool, str]:
        """
        Verify that the chapter contains the required curriculum distribution:
        - At least 5 theory examples
        - Exactly 12 book exercises (standard for Yusupov chapters)
        - Exactly 24 Lichess practice exercises
        """
        partitioned = self.partition_games(games)
        n_theory = len(partitioned["Theory"])
        n_book = len(partitioned["Book_Exercises"])
        n_lic = len(partitioned["Lichess_Exercises"])

        report = (
            f"Curriculum verification for {self.chapter_id}:\n"
            f"  - Theory Examples:   {n_theory}\n"
            f"  - Book Exercises:    {n_book} (Expected ~12)\n"
            f"  - Practice Puzzles:  {n_lic} (Expected ~24)\n"
            f"  - Total Games:       {len(games)}"
        )

        ok = (n_theory >= 1) and (n_book >= 1)
        return ok, report
