import os
import sys
import tempfile
import unittest
import chess
import chess.pgn

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TOOLS_DIR = os.path.join(REPO_ROOT, "latex", "tools")
DOCS_DIR = os.path.join(REPO_ROOT, "latex", "docs")
for p in (TOOLS_DIR, DOCS_DIR):
    if p not in sys.path:
        sys.path.insert(0, p)

import pgn_utils
from validate_pgn import validate_single_pgn


class TestPgnAndValidation(unittest.TestCase):
    def test_check_unparsed_moves_detects_leaks_and_ignores_directives(self):
        g = chess.pgn.Game()
        board = g.board()
        n1, _ = pgn_utils.add_san_move(
            g, board, "e4", comment="Central control. [%csl Ge4][%cal Ge2e4]"
        )
        pgn_utils.add_san_move(
            n1, board, "e5", comment="Better is 2.Nf3 Nc6 with strong initiative."
        )
        warnings = pgn_utils.check_unparsed_moves_in_comments(g)
        self.assertTrue(any(w["type"] == "NUMBERED_MOVE_IN_COMMENT" for w in warnings))

        g_clean = chess.pgn.Game()
        b2 = g_clean.board()
        pgn_utils.add_san_move(
            g_clean, b2, "e4", comment="Controls the d5 square. [%csl Gd5][%cal Ge2e4]"
        )
        self.assertEqual(pgn_utils.check_unparsed_moves_in_comments(g_clean), [])

    def test_consolidate_merges_matching_roots(self):
        g1 = chess.pgn.Game()
        b1 = g1.board()
        n1 = g1.add_variation(b1.parse_san("e4"))
        n1.comment = "Opening central space."

        g2 = chess.pgn.Game()
        b2 = g2.board()
        n2 = g2.add_variation(b2.parse_san("e4"))
        b2.push(n2.move)
        n2.add_variation(b2.parse_san("c5")).comment = "Sicilian defense."

        merged, _ = pgn_utils.consolidate_intra_module_games([g1, g2], dedup_siblings=True)
        self.assertEqual(len(merged), 1)
        root_e4 = merged[0].variation(0)
        self.assertIn("Opening central space.", root_e4.comment)
        self.assertEqual(len(root_e4.variations), 1)

    def test_validate_single_pgn_passes_clean_and_flags_violations(self):
        with tempfile.TemporaryDirectory() as tmp:
            clean_path = os.path.join(tmp, "clean.pgn")
            g = chess.pgn.Game()
            g.headers["Event"] = "Mating Pattern"
            g.headers["White"] = "White"
            g.headers["Black"] = "Black"
            g.headers["Annotator"] = "Chess Analysis"
            b = g.board()
            g.add_variation(b.parse_san("e4")).comment = "Controls key central squares."
            pgn_utils.save_pgn_file([g], clean_path, lint=False)
            self.assertEqual(validate_single_pgn(clean_path), [])

            bad_path = os.path.join(tmp, "bad.pgn")
            g_bad = chess.pgn.Game()
            g_bad.headers["Event"] = "Chapter 1: Ramesh Test"
            g_bad.headers["Annotator"] = "R.B. Ramesh"
            g_bad.comment = "GarryMarkus note: see page 3 and 1.e4."
            pgn_utils.save_pgn_file([g_bad], bad_path, lint=False)
            issues = validate_single_pgn(bad_path)
            self.assertGreaterEqual(len(issues), 4)


if __name__ == "__main__":
    unittest.main()
