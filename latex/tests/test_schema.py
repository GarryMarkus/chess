import os
import sys
import unittest

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TOOLS_DIR = os.path.join(REPO_ROOT, "latex", "tools")
if TOOLS_DIR not in sys.path:
    sys.path.insert(0, TOOLS_DIR)

from builders.schema import DiagramEntry, normalize_diagram_dict


class TestDiagramSchema(unittest.TestCase):
    VALID_FEN = "6k1/5ppp/8/8/8/8/5PPP/4R1K1 w - - 0 1"

    def test_valid_diagram_normalization(self):
        entry = normalize_diagram_dict(
            "d1",
            {
                "fen": self.VALID_FEN,
                "side_to_move": "white",
                "game": "Sample -- Opponent, 2024",
                "lines": [["Re8#"]],
            },
        )
        self.assertIsInstance(entry, DiagramEntry)
        self.assertEqual(entry.to_move, "White")
        self.assertEqual(entry.source, "Sample -- Opponent, 2024")

    def test_invalid_fen_raises(self):
        with self.assertRaises(ValueError):
            normalize_diagram_dict("bad", {"fen": "invalid_fen", "to_move": "White", "source": "Test"})

    def test_missing_source_raises(self):
        with self.assertRaises(ValueError):
            normalize_diagram_dict("nosrc", {"fen": self.VALID_FEN, "to_move": "White"})

    def test_to_move_mismatch_raises(self):
        with self.assertRaises(ValueError):
            normalize_diagram_dict(
                "mismatch",
                {"fen": self.VALID_FEN, "to_move": "Black", "source": "Test"},
            )

    def test_illegal_move_line_raises(self):
        with self.assertRaises(ValueError):
            normalize_diagram_dict(
                "illegal",
                {
                    "fen": self.VALID_FEN,
                    "to_move": "White",
                    "source": "Test",
                    "lines": [["Qh5"]],
                },
            )


if __name__ == "__main__":
    unittest.main()
