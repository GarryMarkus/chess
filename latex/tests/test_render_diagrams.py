import json
import os
import sys
import tempfile
import unittest
from unittest.mock import patch

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TOOLS_DIR = os.path.join(REPO_ROOT, "latex", "tools")
if TOOLS_DIR not in sys.path:
    sys.path.insert(0, TOOLS_DIR)

import render_all_diagrams


class TestRenderAllDiagrams(unittest.TestCase):
    def test_render_chapter_diagrams_forwards_csl_and_cal(self):
        with tempfile.TemporaryDirectory() as ch_dir:
            diag_data = {
                "d01": {
                    "fen": "6k1/5ppp/8/8/8/8/5PPP/4R1K1 w - - 0 1",
                    "to_move": "White",
                    "source": "Example 1",
                    "csl": ["Rg8"],
                    "cal": ["Ge1e8"],
                }
            }
            with open(os.path.join(ch_dir, "diagrams.json"), "w", encoding="utf-8") as f:
                json.dump(diag_data, f)

            resolved = render_all_diagrams.resolve_chapter_diagrams(ch_dir)
            self.assertEqual(resolved["d01"]["csl"], ["Rg8"])
            self.assertEqual(resolved["d01"]["cal"], ["Ge1e8"])

            out_dir = os.path.join(ch_dir, "build", "diagrams")
            with patch("render_all_diagrams.create_board") as mock_create:
                count = render_all_diagrams.render_chapter_diagrams(ch_dir, {}, out_dir=out_dir)
                self.assertEqual(count, 1)
                mock_create.assert_called_once()
                _, kwargs = mock_create.call_args
                self.assertEqual(kwargs["csl"], ["Rg8"])
                self.assertEqual(kwargs["cal"], ["Ge1e8"])


if __name__ == "__main__":
    unittest.main()
