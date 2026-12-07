"""
tools/batch_rollout.py - Phased rollout utility to re-render diagrams, compile XeLaTeX booklets,
verify layout quality gates, and commit artifacts per chapter.
"""

import os
import sys
import json
import time
import subprocess
import argparse
from typing import List, Dict, Any

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, REPO_ROOT)
sys.path.insert(0, os.path.join(REPO_ROOT, "tools"))

from render_all_diagrams import render_chapter_diagrams
from builders import get_builder


def process_chapter(
    course_id: str,
    chapter_spec,
    config: dict,
    grayscale: bool = False,
    commit: bool = True,
    dry_run: bool = False,
) -> Dict[str, Any]:
    t0 = time.time()
    mode_str = "Grayscale" if grayscale else "Standard"
    label = f"Chapter {chapter_spec:02d}" if isinstance(chapter_spec, int) else str(chapter_spec)
    print("\n" + "=" * 70)
    print(f"PROCESSING CHAPTER ({mode_str}): {course_id} - {label}")
    print("=" * 70)

    builder = get_builder(course_id, chapter_spec, grayscale=grayscale)
    ch_dir = builder.chapter_dir

    if dry_run:
        print(f"[DRY RUN] Would render diagrams and build TeX in {ch_dir} (commit={commit}).")
        return {
            "course": course_id,
            "chapter": label,
            "chapter_dir": os.path.basename(ch_dir),
            "diagrams": 0,
            "layout_ok": True,
            "committed": False,
            "elapsed": time.time() - t0,
        }

    # 1. Re-render diagrams
    print(f"--- Rendering {'grayscale ' if grayscale else ''}Diagrams for {os.path.basename(ch_dir)} ---")
    diag_count = render_chapter_diagrams(ch_dir, config, out_dir=builder.diagrams_dir, grayscale=grayscale)
    print(f"Rendered {diag_count} diagrams in {os.path.basename(builder.diagrams_dir)}.")

    # 2. Recompile booklet and verify layout
    tex_ok = builder.build_tex()
    if not tex_ok:
        raise RuntimeError(f"Layout or compilation check failed for {course_id} {label}!")

    # 3. Git commit (optional)
    committed = False
    if commit:
        rel_ch_dir = os.path.relpath(ch_dir, REPO_ROOT)
        subprocess.run(["git", "add", rel_ch_dir], cwd=REPO_ROOT, check=True)

        status_res = subprocess.run(
            ["git", "status", "--porcelain", rel_ch_dir],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            check=True
        )

        action_word = "generate grayscale diagrams and pdf" if grayscale else "update diagrams and recompile pdf"
        commit_msg = f"{action_word} for {course_id} {os.path.basename(ch_dir)}"
        if status_res.stdout.strip():
            subprocess.run(["git", "commit", "-m", commit_msg], cwd=REPO_ROOT, check=True)
            committed = True
            print(f"[GIT COMMIT] {commit_msg}")
        else:
            print("[GIT] No changes to commit (already up to date).")

    elapsed = time.time() - t0
    return {
        "course": course_id,
        "chapter": label,
        "chapter_dir": os.path.basename(ch_dir),
        "diagrams": diag_count,
        "layout_ok": tex_ok,
        "committed": committed,
        "elapsed": elapsed,
    }


def main():
    parser = argparse.ArgumentParser(description="Batch propagate bordered board assets to course chapters.")
    parser.add_argument("--course", required=True, help="Course ID")
    parser.add_argument("--chapters", nargs="+", default=None, help="Specific chapter numbers or module prefixes (e.g. 1 2 or Part01_Game01)")
    parser.add_argument("--grayscale", action="store_true", help="Generate high-contrast grayscale diagrams and booklets")
    parser.add_argument("--no-commit", action="store_true", help="Skip git add/commit after rebuilding")
    parser.add_argument("--dry-run", action="store_true", help="Print planned targets without modifying files or committing")
    args = parser.parse_args()

    config_path = os.path.join(REPO_ROOT, "templates", "config.json")
    with open(config_path, "r", encoding="utf-8") as f:
        config = json.load(f)

    courses_path = os.path.join(REPO_ROOT, "courses.json")
    with open(courses_path, "r", encoding="utf-8") as f:
        catalog = json.load(f).get("courses", {})

    if args.course not in catalog:
        print(f"Error: course '{args.course}' not found in courses.json")
        sys.exit(1)

    completed = catalog[args.course].get("completed_modules") or catalog[args.course].get("completed_chapters", [])
    if args.chapters is not None:
        chapters = [int(c) if str(c).isdigit() else c for c in args.chapters]
    else:
        chapters = completed

    print("=" * 70)
    print(f"BATCH ROLLOUT: Course '{args.course}' (Grayscale: {args.grayscale})")
    print(f"Chapters to process: {chapters}")
    print("=" * 70)

    results = []
    t_start = time.time()

    for ch_spec in chapters:
        res = process_chapter(
            args.course,
            ch_spec,
            config,
            grayscale=args.grayscale,
            commit=not args.no_commit,
            dry_run=args.dry_run,
        )
        results.append(res)

    total_time = time.time() - t_start

    print("\n" + "=" * 70)
    print(f"SUMMARY FOR COURSE: {args.course}")
    print("=" * 70)
    print(f"{'Chapter':<10} | {'Folder':<35} | {'Diags':<6} | {'Layout':<8} | {'Time':<6}")
    print("-" * 75)
    for r in results:
        status = "PASS" if r["layout_ok"] else "FAIL"
        print(f"{r['chapter']:<10} | {r['chapter_dir']:<35} | {r['diagrams']:<6} | {status:<8} | {r['elapsed']:.1f}s")
    print("-" * 75)
    print(f"Total time: {total_time:.1f}s")
    print("=" * 70)


if __name__ == "__main__":
    main()
