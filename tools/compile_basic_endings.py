#!/usr/bin/env python3
"""
compile_basic_endings.py - Compile Basic Endings XeLaTeX booklets (color and grayscale).
"""

import os
import sys
import subprocess

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CH_DIR = os.path.join(REPO_ROOT, "chapters", "basic_endings", "Basic_Endings_For_Beginners")
TEMPLATES_DIR = os.path.join(REPO_ROOT, "templates")


def compile_tex(tex_name: str) -> bool:
    env = os.environ.copy()
    env["TEXINPUTS"] = f"{TEMPLATES_DIR};{env.get('TEXINPUTS', '')}"

    print(f"--- Compiling {tex_name} (Pass 1) ---")
    res1 = subprocess.run(
        ["xelatex", "-interaction=nonstopmode", tex_name],
        cwd=CH_DIR,
        env=env,
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True
    )
    if res1.returncode != 0:
        print(f"Error on Pass 1 for {tex_name}:")
        for line in res1.stdout.split("\n"):
            if "!" in line or "Error" in line:
                print(" ", line)
        print("\nLast 1500 chars of stdout:")
        print(res1.stdout[-1500:])
        return False

    print(f"--- Compiling {tex_name} (Pass 2 for TOC) ---")
    res2 = subprocess.run(
        ["xelatex", "-interaction=nonstopmode", tex_name],
        cwd=CH_DIR,
        env=env,
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True
    )
    if res2.returncode != 0:
        print(f"Error on Pass 2 for {tex_name}:")
        for line in res2.stdout.split("\n"):
            if "!" in line or "Error" in line:
                print(" ", line)
        return False

    print(f"PASS: {tex_name} compiled successfully!")
    return True


def main():
    ok1 = compile_tex("Basic_Endings_For_Beginners.tex")
    ok2 = compile_tex("Basic_Endings_For_Beginners_grayscale.tex")
    if not (ok1 and ok2):
        sys.exit(1)
    print("\nAll Basic Endings booklets compiled successfully!")


if __name__ == "__main__":
    main()
