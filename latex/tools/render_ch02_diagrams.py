#!/usr/bin/env python3
"""
render_ch02_diagrams.py - Render exact 27 boards for Chapter 02 (color and grayscale).
"""

import os
import sys
import json
import shutil

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)

from tools.render_boards import create_board
CH_DIR = os.path.join(REPO_ROOT, "chapters", "yusupov_fundamentals_1", "Chapter02_Mating_motifs_2")
DIAG_FILE = os.path.join(CH_DIR, "diagrams.json")

def main():
    with open(os.path.join(REPO_ROOT, "templates", "config.json"), "r", encoding="utf-8") as f:
        base_config = json.load(f)

    with open(DIAG_FILE, "r", encoding="utf-8") as f:
        diags = json.load(f)

    # Clean existing directories
    color_dir = os.path.join(CH_DIR, "build", "diagrams")
    gray_dir = os.path.join(CH_DIR, "build", "diagrams_grayscale")

    shutil.rmtree(color_dir, ignore_errors=True)
    shutil.rmtree(gray_dir, ignore_errors=True)
    os.makedirs(color_dir, exist_ok=True)
    os.makedirs(gray_dir, exist_ok=True)

    color_config = dict(base_config)
    color_config["board_image"] = "resources/boards/board_dark_bordered.png"
    color_config["border_offset_px"] = int(base_config.get("border_offset_px", 35))
    color_config["grayscale"] = False

    gray_config = dict(base_config)
    gray_config["board_image"] = "resources/boards/board_grayscale_bordered.png"
    gray_config["border_offset_px"] = int(base_config.get("border_offset_px", 35))
    gray_config["grayscale"] = True

    count = 0
    for diag_id, data in diags.items():
        if diag_id == "scoring" or not isinstance(data, dict) or "fen" not in data:
            continue
        fen = data["fen"]
        # Render color
        create_board(fen, os.path.join(color_dir, f"{diag_id}.png"), color_config)
        # Render grayscale
        create_board(fen, os.path.join(gray_dir, f"{diag_id}.png"), gray_config)
        count += 1

    print(f"Rendered {count} boards to {color_dir} and {gray_dir}")

if __name__ == "__main__":
    main()
