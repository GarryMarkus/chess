#!/usr/bin/env python3
"""
sync_ch01.py - Synchronize Chapter 01 master and modular PGN databases.

Architectural Boundaries:
- `chapters/`: Exclusively for TeX, PDF, diagrams.json, and board images (ZERO PGN files).
- `My Courses PGN Database/`: Exclusively for PGN files (ZERO PDF or non-PGN files).
"""

import os
import shutil
import chess.pgn

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ch01_dir = os.path.join(REPO_ROOT, "chapters", "yusupov_fundamentals_1", "Chapter01_Mating_motifs")
pgn_db_dir = os.path.join(REPO_ROOT, "My Courses PGN Database", "yusupov_fundamentals_1")
modules_dir = os.path.join(pgn_db_dir, "modules")
os.makedirs(modules_dir, exist_ok=True)

# 1. Master PGN location
master_pgn = os.path.join(pgn_db_dir, "Chapter01_Mating_motifs.pgn")
if not os.path.exists(master_pgn):
    # Check if generator can build it
    gen_script = os.path.join(REPO_ROOT, "tools", "generate_ch01_pgn.py")
    if os.path.exists(gen_script):
        print("Master PGN missing; executing generate_ch01_pgn.py...")
        os.system(f'python "{gen_script}"')
    else:
        raise FileNotFoundError(f"Master PGN not found at {master_pgn}")

# Ensure NO PGN file exists in chapters/
chapter_pgn = os.path.join(ch01_dir, "Chapter01_Mating_motifs.pgn")
if os.path.exists(chapter_pgn):
    os.remove(chapter_pgn)
    print(f"Purged improper PGN file from chapters: {chapter_pgn}")

# 2. Partition and generate modular PGNs
theory_games = []
exercise_games = []

with open(master_pgn, "r", encoding="utf-8") as f:
    while True:
        game = chess.pgn.read_game(f)
        if not game:
            break
        sec = game.headers.get("Section", "")
        if sec == "Theory":
            theory_games.append(game)
        else:
            game.headers["Section"] = "Book Exercises"
            exercise_games.append(game)

theory_out = os.path.join(modules_dir, "Chapter01_Theory.pgn")
with open(theory_out, "w", encoding="utf-8") as f:
    exporter = chess.pgn.FileExporter(f)
    for g in theory_games:
        g.accept(exporter)
        f.write("\n\n")
print(f"Wrote {len(theory_games)} games to {theory_out}")

ex_out = os.path.join(modules_dir, "Chapter01_Book_Exercises.pgn")
with open(ex_out, "w", encoding="utf-8") as f:
    exporter = chess.pgn.FileExporter(f)
    for g in exercise_games:
        g.accept(exporter)
        f.write("\n\n")
print(f"Wrote {len(exercise_games)} games to {ex_out}")

# Remove obsolete Chapter01_Lichess_Exercises.pgn if present
lichess_ex = os.path.join(modules_dir, "Chapter01_Lichess_Exercises.pgn")
if os.path.exists(lichess_ex):
    os.remove(lichess_ex)
    print(f"Removed obsolete {lichess_ex}")

# 3. Clean any PDFs or non-PGN files from PGN Database (must contain strictly PGNs + README)
for item in os.listdir(pgn_db_dir):
    full_item = os.path.join(pgn_db_dir, item)
    if os.path.isfile(full_item):
        if not item.endswith(".pgn") and not item.endswith(".md"):
            os.remove(full_item)
            print(f"Purged non-PGN file from PGN Database: {item}")

print("Sync completed successfully.")
