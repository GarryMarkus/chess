#!/usr/bin/env python3
"""
render_basic_endings_diagrams.py - Render all 176 boards for Basic Endings (color and grayscale).
Uses brown ChessBase-style bordered board with border_offset_px: 70.
Optimizes color board resolution to 900x900 (300 DPI print standard) to fit within XeLaTeX memory pool.
"""

import os
import sys
import json
from PIL import Image

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)

from tools.render_boards import create_board

CH_DIR = os.path.join(REPO_ROOT, "chapters", "basic_endings", "Basic_Endings_For_Beginners")
DIAG_FILE = os.path.join(CH_DIR, "diagrams.json")


def main():
    with open(os.path.join(REPO_ROOT, "templates", "config.json"), "r", encoding="utf-8") as f:
        base_config = json.load(f)

    with open(DIAG_FILE, "r", encoding="utf-8") as f:
        diags = json.load(f)

    color_dir = os.path.join(CH_DIR, "build", "diagrams")
    gray_dir = os.path.join(CH_DIR, "build", "diagrams_grayscale")

    os.makedirs(color_dir, exist_ok=True)
    os.makedirs(gray_dir, exist_ok=True)

    color_config = dict(base_config)
    color_config["board_image"] = "resources/boards/board_dark_bordered.png"
    color_config["border_offset_px"] = 70
    color_config["grayscale"] = False

    gray_config = dict(base_config)
    gray_config["board_image"] = "resources/boards/board_grayscale_bordered.png"
    gray_config["border_offset_px"] = 70
    gray_config["grayscale"] = True

    count = 0
    total = len(diags)
    print(f"Rendering {total} diagram boards in color and grayscale...")

    for diag_id in range(1, total + 1):
        s_id = str(diag_id)
        if s_id not in diags:
            continue
        data = diags[s_id]
        fen = data["fen"]

        # Render color board and resize to 900x900 for print optimization
        color_out = os.path.join(color_dir, f"{diag_id}.png")
        create_board(fen, color_out, color_config)
        with Image.open(color_out) as im:
            im_resized = im.resize((900, 900), Image.Resampling.LANCZOS)
            im_resized.save(color_out, optimize=True)

        # Render grayscale board (already compact)
        gray_out = os.path.join(gray_dir, f"{diag_id}.png")
        create_board(fen, gray_out, gray_config)

        count += 1
        if count % 25 == 0 or count == total:
            print(f"  Rendered {count}/{total} boards...")

    print(f"Successfully rendered {count} boards to {color_dir} and {gray_dir}")


if __name__ == "__main__":
    main()
