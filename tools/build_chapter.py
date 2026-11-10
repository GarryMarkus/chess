#!/usr/bin/env python3
"""
tools/build_chapter.py - Unified Declarative CLI Builder for Chess Course Chapters.

Usage:
    python tools/build_chapter.py --course <course_id> [--part <part_num>] --chapter <chapter_spec> [--pgn-only | --tex-only | --all]

Examples:
    python tools/build_chapter.py --course yusupov_fundamentals_1 --chapter 1 --all
    python tools/build_chapter.py --course chernev_logical_chess --part 1 --chapter 0 --all
    python tools/build_chapter.py --course chernev_logical_chess --part 1 --chapter 4 --all
    python tools/build_chapter.py --course chernev_logical_chess --chapter Part01_00_Intro --all
    python tools/build_chapter.py --course lakdawala_london_system --chapter 1 --pgn-only
"""

import argparse
import os
import sys
import time

# Ensure tools directory is in sys.path
TOOLS_DIR = os.path.dirname(os.path.abspath(__file__))
if TOOLS_DIR not in sys.path:
    sys.path.insert(0, TOOLS_DIR)

from builders import get_builder


def parse_args():
    parser = argparse.ArgumentParser(
        description="Unified declarative CLI builder for chess course chapters."
    )
    parser.add_argument(
        "--course",
        required=True,
        help="Course ID as defined in courses.json (e.g. yusupov_fundamentals_1, lakdawala_london_system)",
    )
    parser.add_argument(
        "--part",
        type=int,
        default=None,
        help="Optional Part/Section number for multi-part books (e.g. 1 for Part01_00_Intro or Part01_Game01)",
    )
    parser.add_argument(
        "--chapter",
        required=True,
        help="Chapter/Game number (e.g. 1, 2, 0) or hierarchical module spec (e.g. Part01_00_Intro, Part01_Game01)",
    )

    action_group = parser.add_mutually_exclusive_group()
    action_group.add_argument(
        "--pgn-only",
        action="store_true",
        help="Only build, synchronize, and AST-validate PGN artifacts",
    )
    action_group.add_argument(
        "--tex-only",
        action="store_true",
        help="Only compile LaTeX booklet and verify visual layout",
    )
    action_group.add_argument(
        "--all",
        action="store_true",
        default=True,
        help="Build and validate both PGN and TeX/PDF artifacts (default)",
    )
    parser.add_argument(
        "--grayscale",
        action="store_true",
        help="Build high-contrast grayscale diagrams and booklet PDF alongside color version",
    )

    return parser.parse_args()


def main():
    args = parse_args()
    start_time = time.time()

    print("=" * 70)
    print("CHESS CURRICULUM DECLARATIVE BUILDER")
    print(f"Course:    {args.course}")
    if args.part is not None:
        print(f"Part:      {args.part:02d}")
    print(f"Chapter:   {args.chapter}")
    print(f"Grayscale: {args.grayscale}")
    print("=" * 70)

    try:
        ch_spec = int(args.chapter) if str(args.chapter).isdigit() else args.chapter
        builder = get_builder(args.course, ch_spec, grayscale=args.grayscale, part_num=args.part)
    except Exception as e:
        print(f"[ERROR] Failed to initialize builder: {e}")
        sys.exit(1)

    print(f"Archetype: {builder.__class__.__name__}")
    print(f"Directory: {builder.chapter_dir}")

    success = True

    # Determine execution mode
    if args.pgn_only:
        print("\nMode: PGN Generation & AST Validation Only")
        success = builder.build_pgn()
    elif args.tex_only:
        print("\nMode: LaTeX Compilation & Layout Verification Only")
        success = builder.build_tex()
    else:  # --all or default
        print("\nMode: Full Build (PGN Synchronization + LaTeX Compilation + Quality Gates)")
        success = builder.build_all()

    elapsed = time.time() - start_time
    print("\n" + "=" * 70)
    if success:
        print(f"BUILD SUCCESSFUL in {elapsed:.2f}s")
        print("All quality gates and regression checks passed.")
        print("=" * 70)
        sys.exit(0)
    else:
        print(f"BUILD FAILED in {elapsed:.2f}s")
        print("One or more quality gates reported errors.")
        print("=" * 70)
        sys.exit(1)


if __name__ == "__main__":
    main()
