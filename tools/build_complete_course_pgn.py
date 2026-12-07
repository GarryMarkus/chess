"""
Merge all completed chapter/module PGNs for a course into a single consolidated PGN file.
Reads course configuration and directories dynamically from courses.json.
"""

import argparse
import io
import json
import os
import sys
import chess.pgn

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def collect_course_pgns(course_id: str, repo_root: str = REPO_ROOT) -> tuple[list[str], str]:
    """Return ordered per-chapter PGN paths and the output consolidated PGN path."""
    courses_file = os.path.join(repo_root, "courses.json")
    with open(courses_file, "r", encoding="utf-8") as f:
        catalog = json.load(f).get("courses", {})

    if course_id not in catalog:
        raise KeyError(f"Course '{course_id}' not found in courses.json")

    course_cfg = catalog[course_id]
    db_dir = os.path.join(repo_root, course_cfg.get("pgn_dir", f"My Courses PGN Database/{course_id}"))
    chapters_dir = os.path.join(repo_root, course_cfg.get("chapters_dir", f"chapters/{course_id}"))

    pgn_files = []
    if os.path.isdir(chapters_dir):
        for entry in sorted(os.listdir(chapters_dir)):
            if not os.path.isdir(os.path.join(chapters_dir, entry)):
                continue
            direct = os.path.join(db_dir, f"{entry}.pgn")
            mod = os.path.join(db_dir, "modules", f"{entry}.pgn")
            if os.path.exists(direct):
                pgn_files.append(direct)
            elif os.path.exists(mod):
                pgn_files.append(mod)

    out_path = os.path.join(db_dir, "Complete_Course_All_Chapters.pgn")
    return pgn_files, out_path


def main():
    parser = argparse.ArgumentParser(description="Merge all chapter PGNs for a course into Complete_Course_All_Chapters.pgn.")
    parser.add_argument("--course", default="yusupov_fundamentals_1", help="Course ID from courses.json")
    args = parser.parse_args()

    pgn_files, out_path = collect_course_pgns(args.course)
    if not pgn_files:
        print(f"No chapter PGN files found for course '{args.course}'.")
        sys.exit(1)

    all_games = []
    for p in pgn_files:
        with open(p, "r", encoding="utf-8", errors="ignore") as f:
            text = f.read()
        pgn_io = io.StringIO(text)
        ch_count = 0
        while True:
            g = chess.pgn.read_game(pgn_io)
            if not g:
                break
            all_games.append(g)
            ch_count += 1
        print(f"Loaded {ch_count:2d} games from {os.path.basename(p)}")

    print(f"Total combined games: {len(all_games)}")

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        exporter = chess.pgn.FileExporter(f)
        for g in all_games:
            g.accept(exporter)
            f.write("\n\n")

    print(f"Saved: {out_path}")

    readback_count = 0
    with open(out_path, "r", encoding="utf-8", errors="ignore") as f:
        while True:
            g = chess.pgn.read_game(f)
            if not g:
                break
            readback_count += 1

    print(f"Verification: successfully read back {readback_count} games from {out_path}")
    assert readback_count == len(all_games)


if __name__ == "__main__":
    main()
