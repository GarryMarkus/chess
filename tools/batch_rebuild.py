"""
tools/batch_rebuild.py - Run full build (PGN synchronization + AST validation + XeLaTeX compilation + Layout check)
across all completed chapters for a given course or the entire curriculum.
"""

import os
import sys
import re
import json
import time
import argparse

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(REPO_ROOT, "tools"))

from builders import get_builder


def _match_chapters(completed: list, chapters: list) -> list:
    matched = []
    for req in chapters:
        req_str = str(req).strip()
        req_int = int(req_str) if (isinstance(req, int) or req_str.isdigit()) else None
        for c in completed:
            if c in matched:
                continue
            if c == req or str(c) == req_str:
                matched.append(c)
            elif isinstance(c, str):
                if req_str and not req_str.isdigit() and c.startswith(req_str):
                    matched.append(c)
                elif req_int is not None:
                    if req_int == 0 and ("_00_Intro_" in c or "_Chapter00_" in c):
                        matched.append(c)
                    else:
                        m = re.match(r"^(?:Part\d+_(?:Game|Chapter)|Chapter)(\d+)_", c)
                        if m and int(m.group(1)) == req_int:
                            matched.append(c)
    return matched


def build_course(course_id: str, chapters: list = None) -> bool:
    courses_file = os.path.join(REPO_ROOT, "courses.json")
    with open(courses_file, "r", encoding="utf-8") as f:
        catalog = json.load(f).get("courses", {})

    if course_id not in catalog:
        print(f"[ERROR] Course {course_id} not found in courses.json")
        return False

    completed = catalog[course_id].get("completed_modules") or catalog[course_id].get("completed_chapters", [])
    if chapters is None:
        target_chapters = completed
    else:
        target_chapters = _match_chapters(completed, chapters)

    print("=" * 70)
    print(f"BATCH REBUILDING COURSE: {course_id}")
    print(f"Chapters to build: {target_chapters}")
    print("=" * 70)

    overall_success = True
    start_total = time.time()

    for ch_spec in target_chapters:
        ch_start = time.time()
        label = f"Chapter {ch_spec:02d}" if isinstance(ch_spec, int) else str(ch_spec)
        print(f"\n>>> Starting {label} for {course_id}...")
        try:
            builder = get_builder(course_id, ch_spec, repo_root=REPO_ROOT)
            ok = builder.build_all()
            ch_elapsed = time.time() - ch_start
            if ok:
                print(f"[OK] {label} completed in {ch_elapsed:.2f}s")
            else:
                print(f"[FAIL] {label} reported errors in {ch_elapsed:.2f}s")
                overall_success = False
        except Exception as e:
            print(f"[EXCEPTION] {label}: {e}")
            overall_success = False

    total_elapsed = time.time() - start_total
    print("\n" + "=" * 70)
    print(f"FINISHED COURSE: {course_id} in {total_elapsed:.2f}s (Success: {overall_success})")
    print("=" * 70)
    return overall_success


def main():
    parser = argparse.ArgumentParser(description="Batch rebuild courses and chapters")
    parser.add_argument("--course", help="Course ID to rebuild")
    parser.add_argument("--chapters", nargs="+", help="Specific chapter numbers or module prefixes to rebuild")
    parser.add_argument("--all", action="store_true", help="Rebuild all completed courses")
    args = parser.parse_args()

    courses_file = os.path.join(REPO_ROOT, "courses.json")
    with open(courses_file, "r", encoding="utf-8") as f:
        catalog = json.load(f).get("courses", {})

    if args.course:
        success = build_course(args.course, args.chapters)
        sys.exit(0 if success else 1)
    elif args.all:
        all_ok = True
        for cid in catalog.keys():
            ok = build_course(cid)
            if not ok:
                all_ok = False
        sys.exit(0 if all_ok else 1)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
