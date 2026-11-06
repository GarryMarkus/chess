import os
import shutil
import chess.pgn

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ch01_dir = os.path.join(REPO_ROOT, "chapters", "yusupov_fundamentals_1", "Chapter01_Mating_motifs")
pgn_db_dir = os.path.join(REPO_ROOT, "My Courses PGN Database", "yusupov_fundamentals_1")
modules_dir = os.path.join(pgn_db_dir, "modules")

# 1. Master PGN
src_pgn = os.path.join(ch01_dir, "Chapter01_Mating_motifs.pgn")
dst_pgn = os.path.join(pgn_db_dir, "Chapter01_Mating_motifs.pgn")
shutil.copy2(src_pgn, dst_pgn)
print(f"Copied master PGN to {dst_pgn}")

# 2. Modular PGNs
theory_games = []
exercise_games = []

with open(src_pgn, "r", encoding="utf-8") as f:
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

# Remove obsolete Chapter01_Lichess_Exercises.pgn
lichess_ex = os.path.join(modules_dir, "Chapter01_Lichess_Exercises.pgn")
if os.path.exists(lichess_ex):
    os.remove(lichess_ex)
    print(f"Removed obsolete {lichess_ex}")

# 3. Copy PDFs
for pdf_name in ["Chapter01_Mating_motifs.pdf", "Chapter01_Mating_motifs_grayscale.pdf"]:
    src_pdf = os.path.join(ch01_dir, pdf_name)
    dst_pdf = os.path.join(pgn_db_dir, pdf_name)
    if os.path.exists(src_pdf):
        shutil.copy2(src_pdf, dst_pdf)
        print(f"Copied {pdf_name} to {dst_pdf}")

print("Sync completed successfully.")
