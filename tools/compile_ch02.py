#!/usr/bin/env python3
"""
compile_ch02.py - Compile Chapter02 XeLaTeX booklets (color and grayscale).
"""

import os
import sys
import subprocess

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CH_DIR = os.path.join(REPO_ROOT, "chapters", "yusupov_fundamentals_1", "Chapter02_Mating_motifs_2")
TEMPLATES_DIR = os.path.join(REPO_ROOT, "templates")

def compile_tex(tex_name):
    env = os.environ.copy()
    env["TEXINPUTS"] = f"{TEMPLATES_DIR};{env.get('TEXINPUTS', '')}"

    print(f"--- Compiling {tex_name} (Pass 1) ---")
    res1 = subprocess.run(
        ["xelatex", "-interaction=nonstopmode", tex_name],
        cwd=CH_DIR,
        env=env,
        capture_output=True,
        text=True
    )
    if res1.returncode != 0:
        print(f"Error on Pass 1 for {tex_name}:")
        print(res1.stdout[-1500:])
        return False

    print(f"--- Compiling {tex_name} (Pass 2 for TOC) ---")
    res2 = subprocess.run(
        ["xelatex", "-interaction=nonstopmode", tex_name],
        cwd=CH_DIR,
        env=env,
        capture_output=True,
        text=True
    )
    if res2.returncode != 0:
        print(f"Error on Pass 2 for {tex_name}:")
        print(res2.stdout[-1500:])
        return False

    print(f"PASS: {tex_name} compiled successfully!")
    return True

def main():
    ok1 = compile_tex("Chapter02_Mating_motifs_2.tex")
    ok2 = compile_tex("Chapter02_Mating_motifs_2_grayscale.tex")
    if not (ok1 and ok2):
        sys.exit(1)
    print("\nAll Chapter02 editions compiled successfully!")

if __name__ == "__main__":
    main()
