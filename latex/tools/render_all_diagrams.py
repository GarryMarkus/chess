"""
tools/render_all_diagrams.py - Re-render all chess board diagrams across all curriculum chapters.
Uses the unified render_boards engine with the active board and piece assets from config.json.
"""

import os
import sys
import glob
import json
import time
from typing import Dict, Optional, List

LATEX_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
REPO_ROOT = os.path.abspath(os.path.join(LATEX_ROOT, ".."))
sys.path.insert(0, os.path.join(LATEX_ROOT, "tools"))

from render_boards import create_board


def resolve_chapter_diagrams(ch_dir: str) -> Dict[str, dict]:
    """
    Resolve all diagram IDs to metadata dicts {"fen": str, "csl": list|None, "cal": list|None}.
    Sources: diagrams.json, lichess_exercises.json, build/temp_fens1.json, build/temp_fens2.json.
    """
    b_dir = os.path.join(ch_dir, "build", "diagrams")
    png_files = sorted([f for f in os.listdir(b_dir) if f.endswith(".png")]) if os.path.exists(b_dir) else []

    diag_file = os.path.join(ch_dir, "diagrams.json")
    diag = {}
    if os.path.exists(diag_file):
        with open(diag_file, "r", encoding="utf-8") as f:
            diag = json.load(f)

    if not png_files:
        if diag:
            entries = {}
            for k, v in diag.items():
                if k in ("scoring", "meta", "metadata") or (isinstance(v, dict) and "fen" not in v):
                    continue
                if isinstance(v, dict):
                    entries[k] = {"fen": v["fen"], "csl": v.get("csl"), "cal": v.get("cal")}
                else:
                    entries[k] = {"fen": v, "csl": None, "cal": None}
            return entries
        return {}

    lic_file = os.path.join(ch_dir, "lichess_exercises.json")
    lic = []
    if os.path.exists(lic_file):
        with open(lic_file, "r", encoding="utf-8") as f:
            lic = json.load(f)

    temp_fens = {}
    for tf in ["temp_fens1.json", "temp_fens2.json"]:
        p = os.path.join(ch_dir, "build", tf)
        if os.path.exists(p):
            with open(p, "r", encoding="utf-8") as f:
                temp_fens.update(json.load(f))

    entries: Dict[str, dict] = {}
    for pf in png_files:
        name = os.path.splitext(pf)[0]
        fen = None
        csl = None
        cal = None
        if name in diag:
            if isinstance(diag[name], dict):
                fen = diag[name]["fen"]
                csl = diag[name].get("csl")
                cal = diag[name].get("cal")
            else:
                fen = diag[name]
        elif name in temp_fens:
            fen = temp_fens[name]
        elif name.startswith("lic-") or name.startswith("ex2-"):
            idx = int(name.split("-")[1]) - 1
            if 0 <= idx < len(lic):
                fen = lic[idx]["fen"]
        elif name.startswith("lichess_"):
            idx = int(name.split("_")[1]) - 1
            if 0 <= idx < len(lic):
                fen = lic[idx]["fen"]

        if not fen:
            raise ValueError(f"Unable to resolve FEN for diagram '{name}' in '{ch_dir}'")
        entries[name] = {"fen": fen, "csl": csl, "cal": cal}

    return entries


def resolve_chapter_fens(ch_dir: str) -> Dict[str, str]:
    """
    Resolve all diagram IDs to their respective FEN strings for a chapter.
    Sources: diagrams.json, lichess_exercises.json, build/temp_fens1.json, build/temp_fens2.json.
    """
    return {diag_id: meta["fen"] for diag_id, meta in resolve_chapter_diagrams(ch_dir).items()}


def render_chapter_diagrams(ch_dir: str, config: dict, out_dir: Optional[str] = None, grayscale: bool = False) -> int:
    """Render all diagrams for a given chapter directory."""
    diagrams = resolve_chapter_diagrams(ch_dir)
    if not diagrams:
        return 0

    if out_dir is None:
        out_dir = os.path.join(ch_dir, "build", "diagrams_grayscale" if grayscale else "diagrams")
    os.makedirs(out_dir, exist_ok=True)

    active_config = dict(config)
    if grayscale:
        active_config["grayscale"] = True
        active_config["board_image"] = "resources/boards/board_grayscale_bordered.png"
        active_config["border_offset_px"] = int(config.get("border_offset_px", 35))

    for diag_id, meta in diagrams.items():
        out_path = os.path.join(out_dir, f"{diag_id}.png")
        create_board(meta["fen"], out_path, active_config, csl=meta.get("csl"), cal=meta.get("cal"))

    return len(diagrams)


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Re-render chess diagrams across curriculum chapters.")
    parser.add_argument("course", nargs="?", default=None, help="Target course ID")
    parser.add_argument("chapter", nargs="?", default=None, help="Target chapter number")
    parser.add_argument("--grayscale", action="store_true", help="Render calibrated high-contrast grayscale diagrams")
    args = parser.parse_args()

    config_file = os.path.join(LATEX_ROOT, "templates", "config.json")
    with open(config_file, "r", encoding="utf-8") as f:
        config = json.load(f)

    if args.grayscale:
        config["grayscale"] = True
        config["board_image"] = "resources/boards/board_grayscale_bordered.png"
        config["border_offset_px"] = int(config.get("border_offset_px", 35))

    print("=======================================================")
    print("RE-RENDERING CHESS DIAGRAMS WITH ACTIVE ASSETS")
    print(f"Board image: {config.get('board_image')}")
    print(f"Pieces dir:  {config.get('pieces_dir')}")
    print(f"Grayscale:   {args.grayscale}")
    print("=======================================================")

    target_course = args.course
    target_chapter = args.chapter

    chapter_pattern = os.path.join(LATEX_ROOT, "chapters", "*", "*")
    chapter_dirs = sorted([d for d in glob.glob(chapter_pattern) if os.path.isdir(d)])

    total_rendered = 0
    total_chapters = 0
    t0 = time.time()

    for ch_dir in chapter_dirs:
        course_name = os.path.basename(os.path.dirname(ch_dir))
        ch_name = os.path.basename(ch_dir)

        if target_course and target_course != course_name:
            continue
        if target_chapter:
            import re as _re
            if str(target_chapter).isdigit():
                num = int(target_chapter)
                suffix = "00_Intro" if num == 0 else f"Game{num:02d}"
                ch_pat = _re.compile(rf"^(?:Chapter{num:02d}_|Part\d+_(?:{suffix}|Chapter{num:02d})_)")
                if not ch_pat.match(ch_name):
                    continue
            else:
                tok = str(target_chapter)
                if not (ch_name == tok or ch_name.startswith(tok) or tok in ch_name):
                    continue

        n = render_chapter_diagrams(ch_dir, config, grayscale=args.grayscale)
        if n > 0:
            total_rendered += n
            total_chapters += 1
            print(f"  [{course_name}] {ch_name}: rendered {n} diagrams.")

    elapsed = time.time() - t0
    print("=======================================================")
    print(f"COMPLETE: Rendered {total_rendered} diagrams across {total_chapters} chapters in {elapsed:.2f}s.")
    print("=======================================================")


if __name__ == "__main__":
    main()
