"""
Chapter 12: The Double Attack - Complete PGN Generator (v2.1 Guideline Compliant)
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
        if "double attack" in w.lower():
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
    return text.strip()

def build_ch12_theory(source_games):
    theory_games = []

    # 12.01: Petrosian -- Simagin (12-1)
    h1 = {
        "Event": "Chapter 12: The Double Attack - Three Consecutive Double Attacks (Part 1)",
        "Site": "Moscow 1956", "Date": "2008.??.??", "Round": "12.01",
        "White": "T. Petrosian -- V. Simagin", "Black": "Theory Example", "Result": "1-0",
        "FEN": "5k2/p4r1p/3q4/2p1p1N1/P1P5/8/6QB/7K w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "12", "Section": "Theory",
        "Topic": "Three Consecutive Double Attacks (Part 1)"
    }
    c1 = "T. Petrosian – V. Simagin, Moscow 1956. The start of a combination with three double attacks."
    g1 = create_game(h1, fen=h1["FEN"], comment=c1)
    b1 = g1.board()
    n1, _ = add_san_move(g1, b1, "Qa8+", "The queen checks the king and attacks the undefended rook along the rank.")
    n1, _ = add_san_move(n1, b1, "Kg7")
    n1, _ = add_san_move(n1, b1, "Bxe5+", "A fork by the bishop against king and queen!")
    n1, _ = add_san_move(n1, b1, "Qxe5")
    n1, _ = add_san_move(n1, b1, "Qh8+", "A skewer by the queen forcing the king onto the f7 fork square.")
    n1, _ = add_san_move(n1, b1, "Kxh8")
    n1, _ = add_san_move(n1, b1, "Nxf7+", "The final decisive knight fork winning the queen back with interest!")
    theory_games.append(g1)

    # 12.02: Petrosian -- Simagin (12-2)
    h2 = {
        "Event": "Chapter 12: The Double Attack - Three Consecutive Double Attacks (Part 2)",
        "Site": "Moscow 1956", "Date": "2008.??.??", "Round": "12.02",
        "White": "T. Petrosian -- V. Simagin", "Black": "Theory Example", "Result": "1-0",
        "FEN": "7Q/p4rkp/3q4/2p1q1N1/P1P5/8/8/7K b - - 1 3", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "12", "Section": "Theory",
        "Topic": "Three Consecutive Double Attacks (Part 2)"
    }
    c2 = "This position illustrates the queen skewer setting up the final knight fork."
    g2 = create_game(h2, fen=h2["FEN"], comment=c2)
    b2 = g2.board()
    n2, _ = add_san_move(g2, b2, "Kxh8")
    n2, _ = add_san_move(n2, b2, "Nxf7+", "The knight delivers a lethal royal fork.")
    n2, _ = add_san_move(n2, b2, "Kg7")
    n2, _ = add_san_move(n2, b2, "Nxe5", "White emerges a knight ahead in a winning endgame.")
    theory_games.append(g2)

    # 12.03: H. Rinck 1903 (12-3)
    h3 = {
        "Event": "Chapter 12: The Double Attack - Geometric Attacks Against the Queen",
        "Site": "Study 1903", "Date": "2008.??.??", "Round": "12.03",
        "White": "H. Rinck", "Black": "Theory Example", "Result": "1-0",
        "FEN": "6q1/6p1/2k4p/R6B/p7/8/2P3P1/2K5 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "12", "Section": "Theory",
        "Topic": "Geometric Attacks Against the Queen"
    }
    c3 = "H. Rinck, 1903. White wins the opposing queen by a startling array of double attacks and skewers."
    g3 = create_game(h3, fen=h3["FEN"], comment=c3)
    b3 = g3.board()
    n3, _ = add_san_move(g3, b3, "Ra8")
    # Subvariation 1: 1...Qxa8 2.Bf3+
    b3_var1 = b3.copy()
    var1_node, _ = add_san_move(n3, b3_var1, "Qxa8")
    add_san_move(var1_node, b3_var1, "Bf3+", "Skewers the king and queen.")
    # Mainline
    n3, _ = add_san_move(n3, b3, "Qa2")
    n3, _ = add_san_move(n3, b3, "Rxa4")
    # Subvariation 2: 2...Qxa4 3.Be8+
    b3_var2 = b3.copy()
    var2_node, _ = add_san_move(n3, b3_var2, "Qxa4")
    add_san_move(var2_node, b3_var2, "Be8+", "Again skewers the king and queen.")
    # Mainline
    n3, _ = add_san_move(n3, b3, "Qg8")
    n3, _ = add_san_move(n3, b3, "Ra8")
    n3, _ = add_san_move(n3, b3, "Qh7")
    n3, _ = add_san_move(n3, b3, "Bg6", "A brilliant decoy double attack.")
    n3, _ = add_san_move(n3, b3, "Qxg6")
    n3, _ = add_san_move(n3, b3, "Ra6+", "The final skewer wins the black queen!")
    theory_games.append(g3)

    # 12.04: Theoretical study (12-4)
    h4 = {
        "Event": "Chapter 12: The Double Attack - King Double Attack Defense",
        "Site": "Theoretical Study", "Date": "2008.??.??", "Round": "12.04",
        "White": "Theoretical Study", "Black": "Theory Example", "Result": "1/2-1/2",
        "FEN": "8/8/2k5/8/6K1/8/6pP/4b3 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "12", "Section": "Theory",
        "Topic": "King Double Attack Defense"
    }
    c4 = "White to move secures a draw through king activity and double attack."
    g4 = create_game(h4, fen=h4["FEN"], comment=c4)
    b4 = g4.board()
    n4, _ = add_san_move(g4, b4, "Kh3")
    # Subvariation: 1...g1=Q stalemate
    b4_var = b4.copy()
    add_san_move(n4, b4_var, "g1=Q", "Stalemate!")
    # Mainline
    n4, _ = add_san_move(n4, b4, "g1=N+", "Underpromotion to knight is the only try to avoid stalemate.")
    n4, _ = add_san_move(n4, b4, "Kg2")
    n4, _ = add_san_move(n4, b4, "Ne2")
    n4, _ = add_san_move(n4, b4, "Kf1", "A double attack by the king on both minor pieces forces a draw.")
    theory_games.append(g4)

    # 12.05: Yusupov -- Holzhauer (12-5)
    h5 = {
        "Event": "Chapter 12: The Double Attack - Attack on the Castled King (Part 1)",
        "Site": "Altenkirchen 1999", "Date": "2008.??.??", "Round": "12.05",
        "White": "A. Yusupov -- M. Holzhauer", "Black": "Theory Example", "Result": "1-0",
        "FEN": "r4rk1/1p1qnpp1/p2bbn1p/3p4/3P4/P1N1B1NP/1PBQ1PP1/R4RK1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "12", "Section": "Theory",
        "Topic": "Attack on the Castled King (Part 1)"
    }
    c5 = "A double attack often forms part of a combination to rip open the opponent's castled position."
    g5 = create_game(h5, fen=h5["FEN"], comment=c5)
    b5 = g5.board()
    n5, _ = add_san_move(g5, b5, "Bxh6", "A standard sacrifice to shatter Black's kingside pawns.")
    n5, _ = add_san_move(n5, b5, "gxh6")
    n5, _ = add_san_move(n5, b5, "Qxh6")
    n5, _ = add_san_move(n5, b5, "Ng6")
    n5, _ = add_san_move(n5, b5, "f4", "Preparing the decisive pawn fork f4-f5.")
    theory_games.append(g5)

    # 12.06: Yusupov -- Holzhauer (12-6)
    h6 = {
        "Event": "Chapter 12: The Double Attack - Attack on the Castled King (Part 2)",
        "Site": "Altenkirchen 1999", "Date": "2008.??.??", "Round": "12.06",
        "White": "A. Yusupov -- M. Holzhauer", "Black": "Theory Example", "Result": "1-0",
        "FEN": "r4rk1/1p1q1p2/p2bbn1Q/3p4/3P1P2/P1N1B1NP/1PB3P1/R4RK1 b - - 0 3", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "12", "Section": "Theory",
        "Topic": "Attack on the Castled King (Part 2)"
    }
    c6 = "White prepares the advance f4-f5 to fork the bishop on e6 and the knight on g6."
    g6 = create_game(h6, fen=h6["FEN"], comment=c6)
    b6 = g6.board()
    n6, _ = add_san_move(g6, b6, "Qc7")
    n6, _ = add_san_move(n6, b6, "Nge2", "Preventing Black's counter-resource ...Bf4.")
    n6, _ = add_san_move(n6, b6, "Rfe8")
    n6, _ = add_san_move(n6, b6, "f5", "The pawn fork arrives with crushing force!")
    theory_games.append(g6)

    # 12.07: Yusupov -- Holzhauer (12-7)
    h7 = {
        "Event": "Chapter 12: The Double Attack - Attack on the Castled King (Part 3)",
        "Site": "Altenkirchen 1999", "Date": "2008.??.??", "Round": "12.07",
        "White": "A. Yusupov -- M. Holzhauer", "Black": "Theory Example", "Result": "1-0",
        "FEN": "r3r1k1/1pq2p2/p2bbnnQ/3p1P2/3P4/P1N4P/1PB1N1P1/R4RK1 b - - 0 5", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "12", "Section": "Theory",
        "Topic": "Attack on the Castled King (Part 3)"
    }
    c7 = "The fork on f5 breaks all resistance."
    g7 = create_game(h7, fen=h7["FEN"], comment=c7)
    b7 = g7.board()
    n7, _ = add_san_move(g7, b7, "Bf8")
    n7, _ = add_san_move(n7, b7, "Qg5")
    n7, _ = add_san_move(n7, b7, "Nh7")
    n7, _ = add_san_move(n7, b7, "Qd2")
    n7, _ = add_san_move(n7, b7, "Nh4")
    n7, _ = add_san_move(n7, b7, "fxe6", "White wins a full piece and the game.")
    theory_games.append(g7)

    # 12.08: L. Kubbel 1909 (12-8)
    h8 = {
        "Event": "Chapter 12: The Double Attack - Trapping with Double Attacks",
        "Site": "Study 1909", "Date": "2008.??.??", "Round": "12.08",
        "White": "L. Kubbel", "Black": "Theory Example", "Result": "1-0",
        "FEN": "8/1p6/1k1P4/8/3N4/1P6/8/1b1K4 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "12", "Section": "Theory",
        "Topic": "Trapping with Double Attacks"
    }
    c8 = "A double attack is particularly effective if one target is the king."
    g8 = create_game(h8, fen=h8["FEN"], comment=c8)
    b8 = g8.board()
    n8, _ = add_san_move(g8, b8, "Kc1")
    n8, _ = add_san_move(n8, b8, "Bd3")
    n8, _ = add_san_move(n8, b8, "d7")
    n8, _ = add_san_move(n8, b8, "Kc7")
    n8, _ = add_san_move(n8, b8, "Ne6+")
    n8, _ = add_san_move(n8, b8, "Kxd7")
    n8, _ = add_san_move(n8, b8, "Nc5+", "The knight fork captures the bishop on d3.")
    theory_games.append(g8)

    # 12.09: V. Bagirov -- A. Yusupov 1975 (12-9)
    h9 = {
        "Event": "Chapter 12: The Double Attack - Tactical Counter-Tricks",
        "Site": "Leningrad 1975", "Date": "2008.??.??", "Round": "12.09",
        "White": "V. Bagirov -- A. Yusupov", "Black": "Theory Example", "Result": "0-1",
        "FEN": "3r2k1/p1b2ppp/bp3q2/3pN3/P2P1P2/1Q6/1P3RPP/1B4K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "12", "Section": "Theory",
        "Topic": "Tactical Counter-Tricks"
    }
    c9 = "Double attacks are dangerous, but tactical resources can neutralize them."
    g9 = create_game(h9, fen=h9["FEN"], comment=c9)
    b9 = g9.board()
    n9, _ = add_san_move(g9, b9, "Qc2", "White attacks the bishop on c7 and pawn on h7.")
    n9, _ = add_san_move(n9, b9, "g6", "Black parries the mate and prepares a back-rank tactical counter-strike.")
    n9, _ = add_san_move(n9, b9, "Qxc7")
    n9, _ = add_san_move(n9, b9, "Rc8", "Attacking the queen and threatening Rc1#.")
    n9, _ = add_san_move(n9, b9, "Qxa7")
    n9, _ = add_san_move(n9, b9, "Rc1+", "White loses the rook and the game.")
    theory_games.append(g9)

    return theory_games

def build_ch12_exercises(source_games):
    exercise_meta = [
        ("12.E01", "ex12-1", "Exercise 12-1", "A. Chernin -- I. Stohl", "Hungarian Team Ch 1997", "4B1k1/5p1p/5pp1/p2Pn3/3QP3/7P/5PPK/1q6 b - - 0 1", "0-1", "1 point", r"\(\star\)"),
        ("12.E02", "ex12-2", "Exercise 12-2", "E. Hansen -- A. Nimzowitsch", "Copenhagen 1928", "8/B3kppp/4p3/3nP3/4RPK1/P1r5/7P/8 b - - 0 1", "0-1", "1 point", r"\(\star\)"),
        ("12.E03", "ex12-3", "Exercise 12-3", "M. Gurevich -- A. Yusupov", "Moscow 1988", "6k1/p4p2/1p1bq1p1/2p5/4n3/2BQ2PP/PP1N1PK1/8 b - - 0 1", "0-1", "1 point", r"\(\star\)"),
        ("12.E04", "ex12-4", "Exercise 12-4", "M. Wahls -- E. Rozentalis", "Bundesliga 1992", "1n1q2k1/5p1p/1p4p1/1B1PN3/2QP1r2/r7/P4PP1/5RK1 w - - 0 1", "1-0", "1 point", r"\(\star\)"),
        ("12.E05", "ex12-5", "Exercise 12-5", "J. Pinter -- H. Hurme", "Helsinki 1983", "r1b1r1k1/pp2qppp/2n2n2/4p1B1/2Pp4/P3PN2/1PQ1BPPP/3RK2R b K - 0 1", "0-1", "1 point", r"\(\star\)"),
        ("12.E06", "ex12-6", "Exercise 12-6", "B. Jansson -- K. Pytel", "Stockholm 1975", "5rk1/6pp/8/p1qp1N2/1p4n1/1P4P1/P3P2P/3Q1R1K w - - 0 1", "1-0", "2 points", r"\(\star\star\)"),
        ("12.E07", "ex12-7", "Exercise 12-7", "G. Szamoskozi -- K. Nagyroczei", "Budapest 2001", "1rb1k1nr/p1qp1p1p/2p1p1p1/4b3/2B1NB2/8/PPP1QPPP/R4RK1 w k - 0 1", "1-0", "1 point", r"\(\star\)"),
        ("12.E08", "ex12-8", "Exercise 12-8", "M. Chigorin -- D. Janowski", "Paris 1900", "3R4/pp3pkp/2p1rpq1/5b2/8/2Q3N1/PPP3PP/6K1 w - - 0 1", "1-0", "2 points", r"\(\star\star\)"),
        ("12.E09", "ex12-9", "Exercise 12-9", "T. Paehtz -- Fernandez", "Albena 1989", "6k1/1b4pp/1B3p2/4p3/1Pr5/5P2/5QPP/r4BK1 w - - 0 1", "1-0", "2 points", r"\(\star\star\)"),
        ("12.E10", "ex12-10", "Exercise 12-10", "Y. Seirawan -- B. Kogan", "Philadelphia 1986", "1n6/2qb1kp1/1p2pp1p/1P1p4/1Q1P1N2/4P1PB/5P1P/6K1 w - - 0 1", "1-0", "2 points", r"\(\star\star\)"),
        ("12.E11", "ex12-11", "Exercise 12-11", "French Defence Combination", "Analysis", "r1bq1rk1/p1p1bppp/1p2pn2/6B1/3P4/3B1N2/PPP1QPPP/R3K2R w KQ - 0 1", "1-0", "2 points", r"\(\star\star\)"),
        ("12.E12", "ex12-12", "Exercise 12-12", "T. Petrosian -- B. Spassky", "World Ch, Moscow 1966", "6k1/5r1p/p2N4/nppP2q1/2P5/1P2N3/PQ5P/7K w - - 0 1", "1-0", "1 point", r"\(\star\)"),
    ]

    exercises = []
    for idx, (rnd, diag_id, title, white_hdr, site_hdr, fen, res, pts, stars) in enumerate(exercise_meta, 7):
        src_g = source_games[idx]
        headers = {
            "Event": f"{title}: {white_hdr}",
            "Site": site_hdr,
            "Date": "2008.??.??",
            "Round": rnd,
            "White": white_hdr,
            "Black": f"Exercise ({pts})",
            "Result": res,
            "FEN": fen,
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Chapter": "12",
            "Section": "Book Exercises",
            "Topic": title
        }
        g = create_game(headers, fen=fen, comment=clean_comment(src_g.comment))
        b = g.board()
        n = g
        src_node = src_g
        while src_node.variations:
            nxt = src_node.variation(0)
            san = src_node.board().san(nxt.move)
            cmt = clean_comment(nxt.comment)
            n, _ = add_san_move(n, b, san, cmt)
            src_node = nxt
        exercises.append((g, diag_id, title, white_hdr, fen, stars))
    return exercises

def main():
    print("Loading source games for Chapter 12...")
    source_games = load_source_games()
    print(f"Found {len(source_games)} source games.")

    theory_games = build_ch12_theory(source_games)
    print(f"Built {len(theory_games)} theory games.")

    book_ex_tuples = build_ch12_exercises(source_games)
    book_ex_games = [t[0] for t in book_ex_tuples]
    print(f"Built {len(book_ex_games)} book exercise games.")

    lic_json = "chapters/yusupov_fundamentals_1/Chapter12_The_double_attack/lichess_exercises.json"
    lichess_games = process_lichess_exercises(lic_json, 12, "The Double Attack")
    print(f"Built {len(lichess_games)} lichess exercise games.")

    all_games = theory_games + book_ex_games + lichess_games
    print(f"Total Chapter 12 games: {len(all_games)}")

    for g in all_games:
        warnings = check_unparsed_moves_in_comments(g)
        if warnings:
            print(f"Warning in {g.headers.get('Event')}: {warnings}")

    ch_dir = "chapters/yusupov_fundamentals_1/Chapter12_The_double_attack"
    pgn_db = "PGN Database/yusupov_fundamentals_1"
    mod_db = os.path.join(pgn_db, "modules")

    os.makedirs(ch_dir, exist_ok=True)
    os.makedirs(mod_db, exist_ok=True)

    ch_pgn_path = os.path.join(ch_dir, "Chapter12_The_double_attack.pgn")
    save_pgn_file(all_games, ch_pgn_path)
    print(f"Saved: {ch_pgn_path}")

    db_pgn_path = os.path.join(pgn_db, "Chapter12_The_double_attack.pgn")
    save_pgn_file(all_games, db_pgn_path)
    print(f"Saved: {db_pgn_path}")

    th_path = os.path.join(mod_db, "Chapter12_Theory.pgn")
    save_pgn_file(theory_games, th_path)
    print(f"Saved: {th_path}")

    bk_path = os.path.join(mod_db, "Chapter12_Book_Exercises.pgn")
    save_pgn_file(book_ex_games, bk_path)
    print(f"Saved: {bk_path}")

    lic_path = os.path.join(mod_db, "Chapter12_Lichess_Exercises.pgn")
    save_pgn_file(lichess_games, lic_path)
    print(f"Saved: {lic_path}")

    ini_path = os.path.join(pgn_db, "Chapter12_The_double_attack.ini")
    with open(ini_path, "w", encoding="utf-8") as f:
        f.write("[InternetShortcut]\n")
        f.write(f"URL=file:///{os.path.abspath(db_pgn_path).replace(os.sep, '/')}\n")
    print(f"Saved: {ini_path}")

    diagrams = {}
    theory_diagrams_meta = [
        ("12-1", "Chapter 12: The Double Attack - Three Consecutive Double Attacks (Part 1)", "5k2/p4r1p/3q4/2p1p1N1/P1P5/8/6QB/7K w - - 0 1", "White", "T. Petrosian -- V. Simagin", "Three Consecutive Double Attacks (Part 1)"),
        ("12-2", "Chapter 12: The Double Attack - Three Consecutive Double Attacks (Part 2)", "7Q/p4rkp/3q4/2p1q1N1/P1P5/8/8/7K b - - 1 3", "Black", "T. Petrosian -- V. Simagin", "Three Consecutive Double Attacks (Part 2)"),
        ("12-3", "Chapter 12: The Double Attack - Geometric Attacks Against the Queen", "6q1/6p1/2k4p/R6B/p7/8/2P3P1/2K5 w - - 0 1", "White", "H. Rinck", "Geometric Attacks Against the Queen"),
        ("12-4", "Chapter 12: The Double Attack - King Double Attack Defense", "8/8/2k5/8/6K1/8/6pP/4b3 w - - 0 1", "White", "Theoretical Study", "King Double Attack Defense"),
        ("12-5", "Chapter 12: The Double Attack - Attack on the Castled King (Part 1)", "r4rk1/1p1qnpp1/p2bbn1p/3p4/3P4/P1N1B1NP/1PBQ1PP1/R4RK1 w - - 0 1", "White", "A. Yusupov -- M. Holzhauer", "Attack on the Castled King (Part 1)"),
        ("12-6", "Chapter 12: The Double Attack - Attack on the Castled King (Part 2)", "r4rk1/1p1q1p2/p2bbn1Q/3p4/3P1P2/P1N1B1NP/1PB3P1/R4RK1 b - - 0 3", "Black", "A. Yusupov -- M. Holzhauer", "Attack on the Castled King (Part 2)"),
        ("12-7", "Chapter 12: The Double Attack - Attack on the Castled King (Part 3)", "r3r1k1/1pq2p2/p2bbnnQ/3p1P2/3P4/P1N4P/1PB1N1P1/R4RK1 b - - 0 5", "Black", "A. Yusupov -- M. Holzhauer", "Attack on the Castled King (Part 3)"),
        ("12-8", "Chapter 12: The Double Attack - Trapping with Double Attacks", "8/1p6/1k1P4/8/3N4/1P6/8/1b1K4 w - - 0 1", "White", "L. Kubbel", "Trapping with Double Attacks"),
        ("12-9", "Chapter 12: The Double Attack - Tactical Counter-Tricks", "3r2k1/p1b2ppp/bp3q2/3pN3/P2P1P2/1Q6/1P3RPP/1B4K1 w - - 0 1", "White", "V. Bagirov -- A. Yusupov", "Tactical Counter-Tricks"),
    ]
    for diag_id, title, fen, to_move, src, cap in theory_diagrams_meta:
        diagrams[diag_id] = {
            "title": title,
            "fen": fen,
            "to_move": to_move,
            "source": src,
            "caption": cap
        }

    for g, diag_id, title, white_hdr, fen, stars in book_ex_tuples:
        board = chess.Board(fen)
        to_move = "White" if board.turn == chess.WHITE else "Black"
        diagrams[diag_id] = {
            "title": f"Chapter 12: The Double Attack - {title}",
            "fen": fen,
            "to_move": to_move,
            "source": white_hdr,
            "caption": title
        }

    with open(lic_json, "r", encoding="utf-8") as f:
        lic_data = json.load(f)
    for idx, p in enumerate(lic_data, 1):
        diagrams[f"lic-{idx}"] = {
            "title": f"Chapter 12: The Double Attack - Lichess Exercise {idx:02d}",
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
