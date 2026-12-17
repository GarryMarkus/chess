import json
import os
import sys
import tempfile
import unittest
import chess.pgn

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TOOLS_DIR = os.path.join(REPO_ROOT, "latex", "tools")
if TOOLS_DIR not in sys.path:
    sys.path.insert(0, TOOLS_DIR)

from builders import (
    CalculationBuilder,
    EndgameBuilder,
    GameCollectionBuilder,
    RepertoireBuilder,
    WorkbookBuilder,
    get_builder,
)


class TestBuilders(unittest.TestCase):
    def test_factory_routes_existing_courses(self):
        self.assertIsInstance(get_builder("yusupov_fundamentals_1", 1, repo_root=REPO_ROOT), WorkbookBuilder)
        self.assertIsInstance(get_builder("chernev_logical_chess", "Part01_Game01", repo_root=REPO_ROOT), GameCollectionBuilder)
        self.assertIsInstance(get_builder("ramesh_improve_your_chess", 1, repo_root=REPO_ROOT), CalculationBuilder)
        self.assertIsInstance(get_builder("basic_endings", 1, repo_root=REPO_ROOT), EndgameBuilder)

    def test_factory_rejects_unknown_course_type(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.makedirs(os.path.join(tmp, "chapters", "demo", "Chapter01_Demo"))
            with open(os.path.join(tmp, "courses.json"), "w", encoding="utf-8") as f:
                json.dump(
                    {
                        "courses": {
                            "demo": {
                                "id": "demo",
                                "type": "unknown_type",
                                "chapters_dir": "chapters/demo",
                            }
                        }
                    },
                    f,
                )
            with self.assertRaises(ValueError):
                get_builder("demo", 1, repo_root=tmp)

    def test_factory_routes_repertoire_type(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.makedirs(os.path.join(tmp, "chapters", "rep", "Chapter01_Intro"))
            with open(os.path.join(tmp, "courses.json"), "w", encoding="utf-8") as f:
                json.dump(
                    {
                        "courses": {
                            "rep": {
                                "id": "rep",
                                "type": "opening_repertoire",
                                "chapters_dir": "chapters/rep",
                            }
                        }
                    },
                    f,
                )
            builder = get_builder("rep", 1, repo_root=tmp)
            self.assertIsInstance(builder, RepertoireBuilder)

    def test_workbook_partition_handles_non_numeric_round(self):
        builder = get_builder("yusupov_fundamentals_1", 1, repo_root=REPO_ROOT)
        g_theory = chess.pgn.Game()
        g_theory.headers["Event"] = "Mating Idea"
        g_theory.headers["Round"] = "1.E1"
        g_ex = chess.pgn.Game()
        g_ex.headers["Section"] = "Book Exercises"
        g_ex.headers["Round"] = "1.01"
        parts = builder.partition_games([g_theory, g_ex])
        self.assertEqual(len(parts["Theory"]), 1)
        self.assertEqual(len(parts["Book_Exercises"]), 1)

    def test_endgame_partition_groups_by_section(self):
        builder = get_builder("basic_endings", 1, repo_root=REPO_ROOT)
        g1 = chess.pgn.Game()
        g1.headers["Section"] = "Pawn Endgames"
        g2 = chess.pgn.Game()
        g2.headers["Section"] = "Rook Endgames"
        parts = builder.partition_games([g1, g2])
        self.assertIn("02_Pawn_Endgames", parts)
        self.assertIn("05_Rook_Endgames", parts)

    def test_calculation_partition_splits_theory_and_exercises(self):
        builder = get_builder("ramesh_improve_your_chess", 1, repo_root=REPO_ROOT)
        g1 = chess.pgn.Game()
        g1.headers["Event"] = "Dynamic Positions - Game 01"
        g2 = chess.pgn.Game()
        g2.headers["Section"] = "Book Exercises"
        parts = builder.partition_games([g1, g2])
        self.assertEqual(len(parts["Theory"]), 1)
        self.assertEqual(len(parts["Book_Exercises"]), 1)


if __name__ == "__main__":
    unittest.main()
