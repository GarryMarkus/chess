"""
Chapter 16: Queen Against Pawn - Complete PGN Generator (v2.1 Guideline Compliant)
Course: Build Up Your Chess 1: The Fundamentals
Course ID: yusupov_fundamentals_1
"""

import os
import sys
import io
import re
import json
import chess
import chess.pgn

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pgn_utils import (
    create_game,
    add_san_move,
    process_lichess_exercises,
    save_pgn_file,
    check_unparsed_moves_in_comments
)

SOURCE_PGN = r"resources/pgn/Artur Yusupov Books PGN/Yusupov_Artur_The_Fundamentals_1_Build_Up_Your_Chess_Chessable_2019.pgn"

def load_source_games():
    with open(SOURCE_PGN, "r", encoding="utf-8", errors="ignore") as f:
        text = f.read()
    pgn_io = io.StringIO(text)
    games = []
    while True:
        g = chess.pgn.read_game(pgn_io)
        if not g:
            break
        w = g.headers.get("White", "")
        if "queen against pawn" in w.lower():
            games.append(g)
    return games

def clean_comment(text):
    if not text:
        return ""
    text = re.sub(r'A\.\s*Yusupov', 'White', text)
    text = re.sub(r'Artur\s+Yusupov', 'White', text)
    text = re.sub(r'\bYusupov\b', 'White', text)
    text = re.sub(r'\bour\b', 'the', text, flags=re.IGNORECASE)
    text = re.sub(r'\bmy\b', 'the', text, flags=re.IGNORECASE)
    text = re.sub(r'\bI\b', 'one', text)
    text = re.sub(r'\b\d+\s*\.{1,3}\s*', '', text)
    text = re.sub(r'@@(Start|End)BlockQuote@@', '', text)
    text = re.sub(r'@@Header(Start|End)@@', '', text)
    return text.strip()

def build_ch16_theory():
    theory_games = []

    # 16.01: Example 1 (16-1)
    # FEN: K2Q4/8/8/8/8/8/3pk3/8 w - - 0 1
    h1 = {
        "Event": "Chapter 16: Queen Against Pawn - Central/Knight Pawn Technique (Example 1)",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "16.01",
        "White": "Theoretical Endgame", "Black": "Theory Example", "Result": "1-0",
        "FEN": "K2Q4/8/8/8/8/8/3pk3/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "16", "Section": "Theory",
        "Topic": "Central/Knight Pawn Technique (Example 1)"
    }
    c1 = "The winning method is simple: the queen gives checks or attacks the pawn, forcing the opposing king in front of it. Then the stronger side's king steps closer."
    g1 = create_game(h1, fen=h1["FEN"], comment=c1)
    b1 = g1.board()
    n1, _ = add_san_move(g1, b1, "Qe8+", "Checking the king.")
    n1, _ = add_san_move(n1, b1, "Kf2")
    n1, _ = add_san_move(n1, b1, "Qa4", "Pinning/attacking the pawn.")
    n1, _ = add_san_move(n1, b1, "Ke2")
    n1, _ = add_san_move(n1, b1, "Qe4+", "Driving the king.")
    n1, _ = add_san_move(n1, b1, "Kf2")
    n1, _ = add_san_move(n1, b1, "Qd3")
    n1, _ = add_san_move(n1, b1, "Ke1")
    n1, _ = add_san_move(n1, b1, "Qe3+", "Forcing the king in front of the pawn.")
    n1, _ = add_san_move(n1, b1, "Kd1", "The pawn is blocked; now the white king advances.")
    n1, _ = add_san_move(n1, b1, "Kb7")
    n1, _ = add_san_move(n1, b1, "Kc2")
    n1, _ = add_san_move(n1, b1, "Qe4+")
    n1, _ = add_san_move(n1, b1, "Kc1")
    n1, _ = add_san_move(n1, b1, "Qc4+")
    n1, _ = add_san_move(n1, b1, "Kb2")
    n1, _ = add_san_move(n1, b1, "Qd3")
    n1, _ = add_san_move(n1, b1, "Kc1")
    n1, _ = add_san_move(n1, b1, "Qc3+")
    n1, _ = add_san_move(n1, b1, "Kd1")
    n1, _ = add_san_move(n1, b1, "Kc6", "The white king continues to march.")
    n1, _ = add_san_move(n1, b1, "Ke2")
    n1, _ = add_san_move(n1, b1, "Qc2")
    n1, _ = add_san_move(n1, b1, "Ke1")
    n1, _ = add_san_move(n1, b1, "Qe4+")
    n1, _ = add_san_move(n1, b1, "Kf2")
    n1, _ = add_san_move(n1, b1, "Qd3")
    n1, _ = add_san_move(n1, b1, "Ke1")
    n1, _ = add_san_move(n1, b1, "Qe3+")
    n1, _ = add_san_move(n1, b1, "Kd1")
    n1, _ = add_san_move(n1, b1, "Kd5")
    n1, _ = add_san_move(n1, b1, "Kc2")
    n1, _ = add_san_move(n1, b1, "Qe4+")
    n1, _ = add_san_move(n1, b1, "Kc1")
    n1, _ = add_san_move(n1, b1, "Qc4+")
    n1, _ = add_san_move(n1, b1, "Kb1")
    n1, _ = add_san_move(n1, b1, "Qd3+")
    n1, _ = add_san_move(n1, b1, "Kc1")
    n1, _ = add_san_move(n1, b1, "Qc3+")
    n1, _ = add_san_move(n1, b1, "Kd1")
    n1, _ = add_san_move(n1, b1, "Ke4")
    n1, _ = add_san_move(n1, b1, "Ke2")
    n1, _ = add_san_move(n1, b1, "Qe3+")
    n1, _ = add_san_move(n1, b1, "Kd1")
    n1, _ = add_san_move(n1, b1, "Kd3", "White captures the pawn next move with an easy win.")
    theory_games.append(g1)

    # 16.02: Example 2 (16-2)
    # FEN: 8/8/8/8/3Q4/8/3pk3/7K w - - 0 1
    h2 = {
        "Event": "Chapter 16: Queen Against Pawn - Mating Resource (Example 2)",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "16.02",
        "White": "Theoretical Endgame", "Black": "Theory Example", "Result": "1-0",
        "FEN": "8/8/8/8/3Q4/8/3pk3/7K w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "16", "Section": "Theory",
        "Topic": "Mating Resource (Example 2)"
    }
    c2 = "When the defending king tries to escape stalemate tricks, the stronger side switches directly to a mating assault."
    g2 = create_game(h2, fen=h2["FEN"], comment=c2)
    b2 = g2.board()
    n2, _ = add_san_move(g2, b2, "Qe4+", "Centralizing with check.")
    n2, _ = add_san_move(n2, b2, "Kf2")
    n2, _ = add_san_move(n2, b2, "Qd3")
    n2, _ = add_san_move(n2, b2, "Ke1")
    n2, _ = add_san_move(n2, b2, "Qe3+")
    n2, _ = add_san_move(n2, b2, "Kf1", "An unexpected resource: White cannot capture due to stalemate, but White plays for mate!")
    n2, _ = add_san_move(n2, b2, "Qf3+")
    n2, _ = add_san_move(n2, b2, "Ke1")
    n2, _ = add_san_move(n2, b2, "Kg2", "Preparing Qf2#!")
    n2, _ = add_san_move(n2, b2, "d1=Q")
    n2, _ = add_san_move(n2, b2, "Qf2#", "Checkmate!")
    theory_games.append(g2)

    # 16.03: G. Lolli, 1763 (16-3 & 16-4)
    # FEN: 8/KQ6/8/8/8/8/p7/k7 w - - 0 1
    h3 = {
        "Event": "Chapter 16: Queen Against Pawn - Rook Pawn Technique (Example 3)",
        "Site": "Analysis", "Date": "1763.??.??", "Round": "16.03",
        "White": "G. Lolli", "Black": "Theoretical Endgame", "Result": "1-0",
        "FEN": "8/KQ6/8/8/8/8/p7/k7 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "16", "Section": "Theory",
        "Topic": "Rook Pawn Technique (Example 3)"
    }
    c3 = "Against a rook pawn, the normal winning method does not work due to the corner stalemate defense. Lolli's classic technique shows how to breach the fortress."
    g3 = create_game(h3, fen=h3["FEN"], comment=c3)
    b3 = g3.board()
    n3, _ = add_san_move(g3, b3, "Kb6", "The only winning path. Moving the queen leads to a draw.")
    n3, _ = add_san_move(n3, b3, "Kb2")
    n3, _ = add_san_move(n3, b3, "Ka5+", "Discovered check!")
    n3, _ = add_san_move(n3, b3, "Kc1")
    n3, _ = add_san_move(n3, b3, "Qh1+")
    n3, _ = add_san_move(n3, b3, "Kb2")
    n3, _ = add_san_move(n3, b3, "Qg2+")
    n3, _ = add_san_move(n3, b3, "Kb1")
    n3, _ = add_san_move(n3, b3, "Ka4", "Heading to b3!")
    n3, _ = add_san_move(n3, b3, "a1=Q+")
    n3, _ = add_san_move(n3, b3, "Kb3", "Diagram 16-4: Black cannot avert the impending checkmate.")
    theory_games.append(g3)

    # 16.04: Example 4 (16-5)
    # FEN: 8/8/8/2QK4/8/8/1kp5/8 w - - 0 1
    h4 = {
        "Event": "Chapter 16: Queen Against Pawn - Bishop Pawn Stalemate Defense (Example 4)",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "16.04",
        "White": "Theoretical Endgame", "Black": "Theory Example", "Result": "1/2-1/2",
        "FEN": "8/8/8/2QK4/8/8/1kp5/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "16", "Section": "Theory",
        "Topic": "Bishop Pawn Stalemate Defense (Example 4)"
    }
    c4 = "With a bishop pawn on the 7th rank and the attacking king outside the winning zone, Black saves the draw with stalemate resources."
    g4 = create_game(h4, fen=h4["FEN"], comment=c4)
    b4 = g4.board()
    n4, _ = add_san_move(g4, b4, "Qb4+", "Checking the black king.")
    n4, _ = add_san_move(n4, b4, "Ka2")

    b_var = b4.copy()
    n_var, _ = add_san_move(n4, b_var, "Qd2", "Alternative try.")
    n_var, _ = add_san_move(n_var, b_var, "Kb1", "Drawing easily.")
    n_var, _ = add_san_move(n_var, b_var, "Qd3")
    n_var, _ = add_san_move(n_var, b_var, "Ka1", "Stalemate defense holds.")

    n4, _ = add_san_move(n4, b4, "Qc3")
    n4, _ = add_san_move(n4, b4, "Kb1")
    n4, _ = add_san_move(n4, b4, "Qb3+")
    n4, _ = add_san_move(n4, b4, "Ka1", "The crucial stalemate defense!")
    n4, _ = add_san_move(n4, b4, "Qxc2", "Stalemate! Game drawn.")
    theory_games.append(g4)

    # 16.05: Example 5 (16-6)
    # FEN: 8/8/8/2QK4/8/8/2pk4/8 w - - 0 1
    h5 = {
        "Event": "Chapter 16: Queen Against Pawn - Defending King on the Wrong Side (Example 5)",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "16.05",
        "White": "Theoretical Endgame", "Black": "Theory Example", "Result": "1-0",
        "FEN": "8/8/8/2QK4/8/8/2pk4/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "16", "Section": "Theory",
        "Topic": "Defending King on the Wrong Side (Example 5)"
    }
    c5 = "If the defending king is situated on the wrong side of the bishop pawn, the stalemate defense is unavailable and White wins."
    g5 = create_game(h5, fen=h5["FEN"], comment=c5)
    b5 = g5.board()
    n5, _ = add_san_move(g5, b5, "Qd4+", "Driving the king.")
    n5, _ = add_san_move(n5, b5, "Ke2")
    n5, _ = add_san_move(n5, b5, "Qc3")
    n5, _ = add_san_move(n5, b5, "Kd1")
    n5, _ = add_san_move(n5, b5, "Qd3+")
    n5, _ = add_san_move(n5, b5, "Kc1", "Black has no stalemate resource here.")
    n5, _ = add_san_move(n5, b5, "Kc4", "White's king reaches the key square b3.")
    n5, _ = add_san_move(n5, b5, "Kb2")
    n5, _ = add_san_move(n5, b5, "Qd2")
    n5, _ = add_san_move(n5, b5, "Kb1")
    n5, _ = add_san_move(n5, b5, "Kb3")
    n5, _ = add_san_move(n5, b5, "c1=Q")
    n5, _ = add_san_move(n5, b5, "Qa2#", "Checkmate!")
    theory_games.append(g5)

    # 16.06: Example 6 (16-7)
    # FEN: 8/8/8/2Q5/8/8/2pk4/6K1 w - - 0 1
    h6 = {
        "Event": "Chapter 16: Queen Against Pawn - Bishop Pawn Winning Method (Example 6)",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "16.06",
        "White": "Theoretical Endgame", "Black": "Theory Example", "Result": "1-0",
        "FEN": "8/8/8/2Q5/8/8/2pk4/6K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "16", "Section": "Theory",
        "Topic": "Bishop Pawn Winning Method (Example 6)"
    }
    c6 = "White exploits tempo and the open diagonal to force the black king into submission."
    g6 = create_game(h6, fen=h6["FEN"], comment=c6)
    b6 = g6.board()
    n6, _ = add_san_move(g6, b6, "Qd4+")

    b_var = b6.copy()
    n_var, _ = add_san_move(n6, b_var, "Ke2", "Trying the other side.")
    n_var, _ = add_san_move(n_var, b_var, "Qb2")
    n_var, _ = add_san_move(n_var, b_var, "Kd1")
    n_var, _ = add_san_move(n_var, b_var, "Kf2", "White wins effortlessly.")

    n6, _ = add_san_move(n6, b6, "Kc1")
    n6, _ = add_san_move(n6, b6, "Qa1+")
    n6, _ = add_san_move(n6, b6, "Kd2")
    n6, _ = add_san_move(n6, b6, "Qb2")
    n6, _ = add_san_move(n6, b6, "Kd1")
    n6, _ = add_san_move(n6, b6, "Kf2")
    n6, _ = add_san_move(n6, b6, "Kd2")
    n6, _ = add_san_move(n6, b6, "Qd4+")
    n6, _ = add_san_move(n6, b6, "Kc1")
    n6, _ = add_san_move(n6, b6, "Ke2")
    n6, _ = add_san_move(n6, b6, "Kb1")
    n6, _ = add_san_move(n6, b6, "Qb4+")
    n6, _ = add_san_move(n6, b6, "Ka2")
    n6, _ = add_san_move(n6, b6, "Kd2", "White controls all squares and wins the pawn.")
    theory_games.append(g6)

    # 16.07: Example 7 (16-8)
    # FEN: 8/6K1/7Q/8/8/2p5/1k6/8 w - - 0 1
    h7 = {
        "Event": "Chapter 16: Queen Against Pawn - Pawn on the 6th Rank (Example 7)",
        "Site": "Analysis", "Date": "1965.??.??", "Round": "16.07",
        "White": "I. Horowitz", "Black": "Theoretical Endgame", "Result": "1-0",
        "FEN": "8/6K1/7Q/8/8/2p5/1k6/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "16", "Section": "Theory",
        "Topic": "Pawn on the 6th Rank (Example 7)"
    }
    c7 = "With the passed pawn on the 6th rank, the task is much simpler as no immediate stalemate threat exists."
    g7 = create_game(h7, fen=h7["FEN"], comment=c7)
    b7 = g7.board()
    n7, _ = add_san_move(g7, b7, "Qf6", "Pinning the pawn on the long diagonal!")
    n7, _ = add_san_move(n7, b7, "Kb3")
    n7, _ = add_san_move(n7, b7, "Qd4", "Centralizing the queen.")
    n7, _ = add_san_move(n7, b7, "c2")
    n7, _ = add_san_move(n7, b7, "Qa1", "Blocking the pawn completely; White wins easily.")
    theory_games.append(g7)

    return theory_games

def build_ch16_exercises(source_games):
    ex_meta = [
        ("16.E01", "ex16-1", "Theoretical Endgame", "Analysis", "8/4K3/8/8/3Q4/8/1pk5/8 w - - 0 1", "1-0", 2, "Approaching the Knight Pawn"),
        ("16.E02", "ex16-2", "Theoretical Endgame", "Analysis", "6K1/7P/6q1/8/8/8/8/1k6 w - - 0 1", "1/2-1/2", 2, "Corner Stalemate Resource"),
        ("16.E03", "ex16-3", "Theoretical Endgame", "Analysis", "1K6/2P5/1q6/8/4k3/8/8/8 w - - 0 1", "1/2-1/2", 2, "Bishop Pawn Stalemate Resource"),
        ("16.E04", "ex16-4", "Theoretical Endgame", "Analysis", "6K1/8/8/8/2Q5/7p/p7/1k6 w - - 0 1", "1-0", 2, "Extra Pawn Destroys Stalemate"),
        ("16.E05", "ex16-5", "Theoretical Endgame", "Analysis", "8/8/8/5K2/8/8/Q1p5/3k4 w - - 0 1", "1-0", 2, "Mating Attack with Approaching King"),
        ("16.E06", "ex16-6", "Theoretical Endgame", "Analysis", "8/8/8/3QK3/8/2k5/2p5/8 w - - 0 1", "1-0", 2, "Blocking the Pawn on the 6th Rank"),
        ("16.E07", "ex16-7", "Theoretical Endgame", "Analysis", "8/8/8/8/3K4/8/1kp1Q3/8 b - - 0 1", "1/2-1/2", 3, "Precision with the Bishop Pawn"),
        ("16.E08", "ex16-8", "Theoretical Endgame", "Analysis", "8/8/8/3QK3/8/4k3/2p5/8 w - - 0 1", "1-0", 3, "The Winning Qg2 Tactical Trick"),
        ("16.E09", "ex16-9", "Theoretical Endgame", "Analysis", "8/8/8/4K3/8/8/Q1pk4/8 b - - 0 1", "1/2-1/2", 3, "Stepping to the Correct Side"),
        ("16.E10", "ex16-10", "Theoretical Endgame", "Analysis", "8/5K2/8/p7/P7/2Q5/kp6/8 w - - 0 1", "1-0", 3, "Transition into a Won Pawn Ending"),
        ("16.E11", "ex16-11", "Theoretical Endgame", "Analysis", "8/8/8/1K6/8/Q7/p7/1k6 w - - 0 1", "1-0", 2, "Lolli Maneuver Application"),
        ("16.E12", "ex16-12", "Theoretical Endgame", "Analysis", "8/3K4/2P5/8/8/5k2/8/3q4 w - - 0 1", "1/2-1/2", 3, "Securing the 7th Rank Draw"),
    ]

    exercises = []
    for idx, (rnd, diag_id, white_hdr, site_hdr, fen, res, pts, title) in enumerate(ex_meta, 8):
        src_g = source_games[idx]
        headers = {
            "Event": f"Exercise 16-{idx-7}: {title}",
            "Site": site_hdr,
            "Date": "2008.??.??",
            "Round": rnd,
            "White": white_hdr,
            "Black": f"Exercise ({pts} point{'s' if pts > 1 else ''})",
            "Result": res,
            "FEN": fen,
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Chapter": "16",
            "Section": "Book Exercises",
            "Topic": title,
            "Points": f"{pts} point{'s' if pts > 1 else ''}"
        }
        intro = clean_comment(src_g.comment)
        g = create_game(headers, fen=fen, comment=intro)
        b = g.board()
        n = g

        moves = list(src_g.mainline_moves())
        src_node = src_g
        for m in moves:
            san = b.san(m)
            src_node = src_node.variation(0) if src_node.variations else None
            comm = clean_comment(src_node.comment) if src_node else ""
            n, _ = add_san_move(n, b, san, comm)

        exercises.append((g, diag_id, title, white_hdr, fen, pts))
    return exercises

def main():
    print("Loading source games for Chapter 16...")
    source_games = load_source_games()
    print(f"Found {len(source_games)} source games.")

    theory_games = build_ch16_theory()
    print(f"Built {len(theory_games)} theory games.")

    book_ex_tuples = build_ch16_exercises(source_games)
    book_ex_games = [t[0] for t in book_ex_tuples]
    print(f"Built {len(book_ex_games)} book exercise games.")

    lic_json = "chapters/yusupov_fundamentals_1/Chapter16_Queen_against_pawn/lichess_exercises.json"
    lichess_games = process_lichess_exercises(lic_json, 16, "Queen Against Pawn")
    print(f"Built {len(lichess_games)} lichess exercise games.")

    all_games = theory_games + book_ex_games + lichess_games
    print(f"Total Chapter 16 games: {len(all_games)}")

    for g in all_games:
        warnings = check_unparsed_moves_in_comments(g)
        if warnings:
            print(f"Warning in {g.headers.get('Event')}: {warnings}")

    ch_dir = "chapters/yusupov_fundamentals_1/Chapter16_Queen_against_pawn"
    pgn_db = "PGN Database/yusupov_fundamentals_1"
    mod_db = os.path.join(pgn_db, "modules")

    os.makedirs(ch_dir, exist_ok=True)
    os.makedirs(mod_db, exist_ok=True)

    ch_pgn_path = os.path.join(ch_dir, "Chapter16_Queen_against_pawn.pgn")
    save_pgn_file(all_games, ch_pgn_path)
    print(f"Saved: {ch_pgn_path}")

    db_pgn_path = os.path.join(pgn_db, "Chapter16_Queen_against_pawn.pgn")
    save_pgn_file(all_games, db_pgn_path)
    print(f"Saved: {db_pgn_path}")

    th_path = os.path.join(mod_db, "Chapter16_Theory.pgn")
    save_pgn_file(theory_games, th_path)
    print(f"Saved: {th_path}")

    bk_path = os.path.join(mod_db, "Chapter16_Book_Exercises.pgn")
    save_pgn_file(book_ex_games, bk_path)
    print(f"Saved: {bk_path}")

    lic_path = os.path.join(mod_db, "Chapter16_Lichess_Exercises.pgn")
    save_pgn_file(lichess_games, lic_path)
    print(f"Saved: {lic_path}")

    ini_path = os.path.join(pgn_db, "Chapter16_Queen_against_pawn.ini")
    with open(ini_path, "w", encoding="utf-8") as f:
        f.write("[InternetShortcut]\n")
        f.write(f"URL=file:///{os.path.abspath(db_pgn_path).replace(os.sep, '/')}\n")
    print(f"Saved: {ini_path}")

    diagrams = {}
    theory_diagrams_meta = [
        ("16-1", "Chapter 16: Queen Against Pawn - Central/Knight Pawn Technique (Example 1)", "K2Q4/8/8/8/8/8/3pk3/8 w - - 0 1", "White", "Theoretical Endgame", "Central/Knight Pawn Technique (Example 1)"),
        ("16-2", "Chapter 16: Queen Against Pawn - Mating Resource (Example 2)", "8/8/8/8/3Q4/8/3pk3/7K w - - 0 1", "White", "Theoretical Endgame", "Mating Resource (Example 2)"),
        ("16-3", "Chapter 16: Queen Against Pawn - Rook Pawn Technique (Example 3)", "8/KQ6/8/8/8/8/p7/k7 w - - 0 1", "White", "G. Lolli 1763", "Rook Pawn Technique (Example 3)"),
        ("16-4", "Chapter 16: Queen Against Pawn - Rook Pawn Mate (Example 3b)", "8/8/8/8/8/1K6/6Q1/qk6 b - - 1 6", "Black", "G. Lolli 1763", "Rook Pawn Mate (Example 3b)"),
        ("16-5", "Chapter 16: Queen Against Pawn - Bishop Pawn Stalemate Defense (Example 4)", "8/8/8/2QK4/8/8/1kp5/8 w - - 0 1", "White", "Theoretical Endgame", "Bishop Pawn Stalemate Defense (Example 4)"),
        ("16-6", "Chapter 16: Queen Against Pawn - Defending King on the Wrong Side (Example 5)", "8/8/8/2QK4/8/8/2pk4/8 w - - 0 1", "White", "Theoretical Endgame", "Defending King on the Wrong Side (Example 5)"),
        ("16-7", "Chapter 16: Queen Against Pawn - Bishop Pawn Winning Method (Example 6)", "8/8/8/2Q5/8/8/2pk4/6K1 w - - 0 1", "White", "Theoretical Endgame", "Bishop Pawn Winning Method (Example 6)"),
        ("16-8", "Chapter 16: Queen Against Pawn - Pawn on the 6th Rank (Example 7)", "8/6K1/7Q/8/8/2p5/1k6/8 w - - 0 1", "White", "I. Horowitz 1965", "Pawn on the 6th Rank (Example 7)"),
    ]
    for diag_id, title, fen, to_move, src, cap in theory_diagrams_meta:
        diagrams[diag_id] = {
            "title": title,
            "fen": fen,
            "to_move": to_move,
            "source": src,
            "caption": cap
        }

    for g, diag_id, title, white_hdr, fen, pts in book_ex_tuples:
        board = chess.Board(fen)
        to_move = "White" if board.turn == chess.WHITE else "Black"
        diagrams[diag_id] = {
            "title": f"Chapter 16: Queen Against Pawn - {title}",
            "fen": fen,
            "to_move": to_move,
            "source": white_hdr,
            "caption": title
        }

    with open(lic_json, "r", encoding="utf-8") as f:
        lic_data = json.load(f)
    for idx, p in enumerate(lic_data, 1):
        diagrams[f"lic-{idx}"] = {
            "title": f"Chapter 16: Queen Against Pawn - Lichess Exercise {idx:02d}",
            "fen": p["fen"],
            "to_move": p["to_move"],
            "source": f"Rating {p['rating']}",
            "caption": f"Lichess #{p['id']} ({p['rating']})"
        }

    diag_json_path = os.path.join(ch_dir, "diagrams.json")
    with open(diag_json_path, "w", encoding="utf-8") as f:
        json.dump(diagrams, f, indent=2)
    print(f"Saved: {diag_json_path} ({len(diagrams)} diagrams)")

if __name__ == "__main__":
    main()
