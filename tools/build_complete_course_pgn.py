import os
import io
import chess.pgn

chapters = [
    "Chapter01_Mating_motifs.pgn",
    "Chapter02_Mating_motifs_2.pgn",
    "Chapter03_Basic_opening_principles.pgn",
    "Chapter04_Simple_pawn_endings.pgn",
    "Chapter05_Double_check.pgn",
    "Chapter06_The_value_of_the_pieces.pgn",
    "Chapter07_The_discovered_attack.pgn",
    "Chapter08_Centralizing_the_pieces.pgn",
    "Chapter09_Mate_in_two_moves.pgn",
    "Chapter10_The_opposition.pgn",
    "Chapter11_The_pin.pgn",
    "Chapter12_The_double_attack.pgn",
    "Chapter13_Realizing_a_material_advantage.pgn",
    "Chapter14_Open_files_and_outposts.pgn",
    "Chapter15_Combinations.pgn",
    "Chapter16_Queen_against_pawn.pgn",
    "Chapter17_Stalemate_motifs.pgn",
    "Chapter18_Forced_variations.pgn",
    "Chapter19_Combinations_involving_promotion.pgn",
    "Chapter20_Weak_points.pgn",
    "Chapter21_Pawn_combinations.pgn",
    "Chapter22_The_wrong_bishop.pgn",
    "Chapter23_Smothered_mate.pgn",
    "Chapter24_Gambits.pgn"
]

db_dir = "My Courses PGN Database/yusupov_fundamentals_1" if os.path.exists("My Courses PGN Database/yusupov_fundamentals_1") else "PGN Database/yusupov_fundamentals_1"
out_path = os.path.join(db_dir, "Complete_Course_All_Chapters.pgn")

all_games = []
for ch_file in chapters:
    p = os.path.join(db_dir, ch_file)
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
    print(f"Loaded {ch_count:2d} games from {ch_file}")

print(f"Total combined games: {len(all_games)}")

with open(out_path, "w", encoding="utf-8") as f:
    exporter = chess.pgn.FileExporter(f)
    for g in all_games:
        g.accept(exporter)
        f.write("\n\n")

print(f"Saved: {out_path}")

# Verify readback
readback_count = 0
with open(out_path, "r", encoding="utf-8", errors="ignore") as f:
    while True:
        g = chess.pgn.read_game(f)
        if not g:
            break
        readback_count += 1

print(f"Verification: successfully read back {readback_count} games from {out_path}")
assert readback_count == len(all_games)
