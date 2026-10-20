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
    n5, _ = add_san_move(n5, b5, "f4", "Preparing the decisive central pawn fork.")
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
    c6 = "White prepares the central pawn advance to fork the bishop and knight."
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

def build_ch12_exercises(source_games=None):
    exercises = []

    # 12.E01: Ex 12-1 (1 point)
    fen1 = "4B1k1/5p1p/5pp1/p2Pn3/3QP3/7P/5PPK/1q6 b - - 0 1"
    h1 = {
        "Event": "Exercise 12-1: A. Chernin -- I. Stohl",
        "Site": "Hungarian Team Ch 1997", "Date": "2008.??.??", "Round": "12.E01",
        "White": "A. Chernin -- I. Stohl", "Black": "Exercise (1 point)",
        "Result": "0-1", "FEN": fen1, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "12", "Section": "Book Exercises", "Topic": "Exercise 12-1"
    }
    c1 = "Exercise 12-1 (1 point). Black to move. Find the double attack threat!"
    g1 = create_game(h1, fen=fen1, comment=c1)
    b1 = g1.board()
    add_san_move(g1, b1, "Qb8", "1 point. Black creates decisive threats of discovered checks (-+).")
    exercises.append((g1, "ex12-1", "Exercise 12-1", "A. Chernin -- I. Stohl", fen1, r"\(\star\)"))

    # 12.E02: Ex 12-2 (1 point)
    fen2 = "8/B3kppp/4p3/3nP3/4RPK1/P1r5/7P/8 b - - 0 1"
    h2 = {
        "Event": "Exercise 12-2: E. Hansen -- A. Nimzowitsch",
        "Site": "Copenhagen 1928", "Date": "2008.??.??", "Round": "12.E02",
        "White": "E. Hansen -- A. Nimzowitsch", "Black": "Exercise (1 point)",
        "Result": "0-1", "FEN": fen2, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "12", "Section": "Book Exercises", "Topic": "Exercise 12-2"
    }
    c2 = "Exercise 12-2 (1 point). Black to move. Win material with a double attack!"
    g2 = create_game(h2, fen=fen2, comment=c2)
    b2 = g2.board()
    n2, _ = add_san_move(g2, b2, "f5+")
    n2, _ = add_san_move(n2, b2, "exf6+")
    add_san_move(n2, b2, "Nxf6+", "1 point. The knight fork wins the rook on e4 (-+).")
    exercises.append((g2, "ex12-2", "Exercise 12-2", "E. Hansen -- A. Nimzowitsch", fen2, r"\(\star\)"))

    # 12.E03: Ex 12-3 (1 point)
    fen3 = "6k1/p4p2/1p1bq1p1/2p5/4n3/2BQ2PP/PP1N1PK1/8 b - - 0 1"
    h3 = {
        "Event": "Exercise 12-3: M. Gurevich -- A. Yusupov",
        "Site": "Moscow 1988", "Date": "2008.??.??", "Round": "12.E03",
        "White": "M. Gurevich -- A. Yusupov", "Black": "Exercise (1 point)",
        "Result": "0-1", "FEN": fen3, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "12", "Section": "Book Exercises", "Topic": "Exercise 12-3"
    }
    c3 = "Exercise 12-3 (1 point). Black to move. Spot the tactical blow!"
    g3 = create_game(h3, fen=fen3, comment=c3)
    b3 = g3.board()
    n3, _ = add_san_move(g3, b3, "Qxh3+", "1 point. A brilliant queen sacrifice exploiting a subsequent knight fork.")

    # Resignation refutation 2.Kxh3
    b_kxh3 = b3.copy()
    n_kxh3, _ = add_san_move(n3, b_kxh3, "Kxh3")
    add_san_move(n_kxh3, b_kxh3, "Nxf2+", "The knight fork recovers the queen with an extra piece (-+).")

    # Mainline
    n3, _ = add_san_move(n3, b3, "Kf3")
    n3, _ = add_san_move(n3, b3, "Qf5+")
    n3, _ = add_san_move(n3, b3, "Ke3")
    n3, _ = add_san_move(n3, b3, "Nxc3")
    n3, _ = add_san_move(n3, b3, "bxc3")
    add_san_move(n3, b3, "Qe6+", "Black remains a healthy pawn ahead with a dominating queen (-+).")
    exercises.append((g3, "ex12-3", "Exercise 12-3", "M. Gurevich -- A. Yusupov", fen3, r"\(\star\)"))

    # 12.E04: Ex 12-4 (1 point)
    fen4 = "1n1q2k1/5p1p/1p4p1/1B1PN3/2QP1r2/r7/P4PP1/5RK1 w - - 0 1"
    h4 = {
        "Event": "Exercise 12-4: M. Wahls -- E. Rozentalis",
        "Site": "Bundesliga 1992", "Date": "2008.??.??", "Round": "12.E04",
        "White": "M. Wahls -- E. Rozentalis", "Black": "Exercise (1 point)",
        "Result": "1-0", "FEN": fen4, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "12", "Section": "Book Exercises", "Topic": "Exercise 12-4"
    }
    c4 = "Exercise 12-4 (1 point). White to move. Double attack the loose pieces!"
    g4 = create_game(h4, fen=fen4, comment=c4)
    b4 = g4.board()
    add_san_move(g4, b4, "Qc1", "1 point. White initiates a decisive double attack against both undefended rooks (+-).")
    exercises.append((g4, "ex12-4", "Exercise 12-4", "M. Wahls -- E. Rozentalis", fen4, r"\(\star\)"))

    # 12.E05: Ex 12-5 (1 point)
    fen5 = "r1b1r1k1/pp2qppp/2n2n2/4p1B1/2Pp4/P3PN2/1PQ1BPPP/3RK2R b K - 0 1"
    h5 = {
        "Event": "Exercise 12-5: J. Pinter -- H. Hurme",
        "Site": "Helsinki 1983", "Date": "2008.??.??", "Round": "12.E05",
        "White": "J. Pinter -- H. Hurme", "Black": "Exercise (1 point)",
        "Result": "0-1", "FEN": fen5, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "12", "Section": "Book Exercises", "Topic": "Exercise 12-5"
    }
    c5 = "Exercise 12-5 (1 point). Black to move. Create a pawn fork!"
    g5 = create_game(h5, fen=fen5, comment=c5)
    b5 = g5.board()
    n5, _ = add_san_move(g5, b5, "d3")
    n5, _ = add_san_move(n5, b5, "Bxd3")
    n5, _ = add_san_move(n5, b5, "e4", "1 point. The pawn fork wins a minor piece.")

    # Sideline 3.Bxf6
    b_bxf6 = b5.copy()
    n_bxf6, _ = add_san_move(n5, b_bxf6, "Bxf6")
    add_san_move(n_bxf6, b_bxf6, "exd3", "Eliminating the queen first before retaking on f6 (-+).")

    # Mainline 3.Be2
    n5, _ = add_san_move(n5, b5, "Be2")
    n5, _ = add_san_move(n5, b5, "exf3")
    n5, _ = add_san_move(n5, b5, "gxf3")
    n5, _ = add_san_move(n5, b5, "Qe5")
    n5, _ = add_san_move(n5, b5, "f4")
    add_san_move(n5, b5, "Qa5+", "Black maintains a decisive material advantage (-+).")
    exercises.append((g5, "ex12-5", "Exercise 12-5", "J. Pinter -- H. Hurme", fen5, r"\(\star\)"))

    # 12.E06: Ex 12-6 (2 points)
    fen6 = "5rk1/6pp/8/p1qp1N2/1p4n1/1P4P1/P3P2P/3Q1R1K w - - 0 1"
    h6 = {
        "Event": "Exercise 12-6: B. Jansson -- K. Pytel",
        "Site": "Stockholm 1975", "Date": "2008.??.??", "Round": "12.E06",
        "White": "B. Jansson -- K. Pytel", "Black": "Exercise (2 points)",
        "Result": "1-0", "FEN": fen6, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "12", "Section": "Book Exercises", "Topic": "Exercise 12-6"
    }
    c6 = "Exercise 12-6 (2 points). White to move. Find the geometric triple attack!"
    g6 = create_game(h6, fen=fen6, comment=c6)
    b6 = g6.board()
    n6, _ = add_san_move(g6, b6, "Qd4", "2 points. A lethal triple attack creating simultaneous threats against the queen, the knight, and the opposing king.")

    # Resignation branch 1: 1...Qxd4
    b_qxd4 = b6.copy()
    n_qxd4, _ = add_san_move(n6, b_qxd4, "Qxd4")
    n_qxd4, _ = add_san_move(n_qxd4, b_qxd4, "Ne7+")
    n_qxd4, _ = add_san_move(n_qxd4, b_qxd4, "Kh8")
    add_san_move(n_qxd4, b_qxd4, "Rxf8#", "Checkmate on the back rank!")

    # Resignation branch 2: 1...Rxf5
    b_rxf5 = b6.copy()
    n_rxf5, _ = add_san_move(n6, b_rxf5, "Rxf5")
    n_rxf5, _ = add_san_move(n_rxf5, b_rxf5, "Qxc5")
    n_rxf5, _ = add_san_move(n_rxf5, b_rxf5, "Rxf1+")
    n_rxf5, _ = add_san_move(n_rxf5, b_rxf5, "Kg2")
    n_rxf5, _ = add_san_move(n_rxf5, b_rxf5, "Rf2+")
    add_san_move(n_rxf5, b_rxf5, "Kg1", "White emerges with a decisive material advantage (+-).")

    # Candidate blunder 1.Qxd5+??
    b_can1 = g6.board().copy()
    n_can1, _ = add_san_move(g6, b_can1, "Qxd5+", "Blunder! White exposes their own king to check.")
    add_san_move(n_can1, b_can1, "Qxd5+", "Black wins the queen with check (-+).")

    # Candidate error 1.e4?
    b_can2 = g6.board().copy()
    n_can2, _ = add_san_move(g6, b_can2, "e4", "Inaccurate move.")
    add_san_move(n_can2, b_can2, "Nf2+", "Black forks king and queen (-+).")
    exercises.append((g6, "ex12-6", "Exercise 12-6", "B. Jansson -- K. Pytel", fen6, r"\(\star\star\)"))

    # 12.E07: Ex 12-7 (1 point)
    fen7 = "1rb1k1nr/p1qp1p1p/2p1p1p1/4b3/2B1NB2/8/PPP1QPPP/R4RK1 w k - 0 1"
    h7 = {
        "Event": "Exercise 12-7: G. Szamoskozi -- K. Nagyroczei",
        "Site": "Budapest 2001", "Date": "2008.??.??", "Round": "12.E07",
        "White": "G. Szamoskozi -- K. Nagyroczei", "Black": "Exercise (1 point)",
        "Result": "1-0", "FEN": fen7, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "12", "Section": "Book Exercises", "Topic": "Exercise 12-7"
    }
    c7 = "Exercise 12-7 (1 point). White to move. Unleash tactical double threats!"
    g7 = create_game(h7, fen=fen7, comment=c7)
    b7 = g7.board()
    n7, _ = add_san_move(g7, b7, "Nf6+")

    # Sideline 1...Bxf6
    b_bxf6 = b7.copy()
    n_bxf6, _ = add_san_move(n7, b_bxf6, "Bxf6")
    add_san_move(n_bxf6, b_bxf6, "Bxc7", "Winning the black queen (+-).")

    # Mainline
    n7, _ = add_san_move(n7, b7, "Nxf6")
    n7, _ = add_san_move(n7, b7, "Bxe5", "1 point. Double attack against queen and rook.")

    # Sideline 2...Qd8
    b_qd8 = b7.copy()
    n_qd8, _ = add_san_move(n7, b_qd8, "Qd8")
    add_san_move(n_qd8, b_qd8, "Bxb8", "Nets White a rook (+-).")

    # Mainline
    n7, _ = add_san_move(n7, b7, "d6")
    add_san_move(n7, b7, "Bxf6", "White wins a full piece (+-).")
    exercises.append((g7, "ex12-7", "Exercise 12-7", "G. Szamoskozi -- K. Nagyroczei", fen7, r"\(\star\)"))

    # 12.E08: Ex 12-8 (2 points)
    fen8 = "3R4/pp3pkp/2p1rpq1/5b2/8/2Q3N1/PPP3PP/6K1 w - - 0 1"
    h8 = {
        "Event": "Exercise 12-8: M. Chigorin -- D. Janowski",
        "Site": "Paris 1900", "Date": "2008.??.??", "Round": "12.E08",
        "White": "M. Chigorin -- D. Janowski", "Black": "Exercise (2 points)",
        "Result": "1-0", "FEN": fen8, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "12", "Section": "Book Exercises", "Topic": "Exercise 12-8"
    }
    c8 = "Exercise 12-8 (2 points). White to move. Find the decisive double attack!"
    g8 = create_game(h8, fen=fen8, comment=c8)
    b8 = g8.board()
    add_san_move(g8, b8, "Qc5", "2 points. A decisive double attack threatening both the bishop and checkmate on the back rank (+-).")

    # Candidate variation 1.Qb4
    b_qb4 = g8.board().copy()
    add_san_move(g8, b_qb4, "Qb4", "1 point. Attacking the queenside pawn rather than the bishop, though less direct.")

    # Candidate variation 1.Qa3
    b_qa3 = g8.board().copy()
    add_san_move(g8, b_qa3, "Qa3", "1 point. Attacking the a-pawn, but targeting stronger enemy pieces directly is superior.")
    exercises.append((g8, "ex12-8", "Exercise 12-8", "M. Chigorin -- D. Janowski", fen8, r"\(\star\star\)"))

    # 12.E09: Ex 12-9 (2 points)
    fen9 = "6k1/1b4pp/1B3p2/4p3/1Pr5/5P2/5QPP/r4BK1 w - - 0 1"
    h9 = {
        "Event": "Exercise 12-9: T. Paehtz -- Fernandez",
        "Site": "Albena 1989", "Date": "2008.??.??", "Round": "12.E09",
        "White": "T. Paehtz -- Fernandez", "Black": "Exercise (2 points)",
        "Result": "1-0", "FEN": fen9, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "12", "Section": "Book Exercises", "Topic": "Exercise 12-9"
    }
    c9 = "Exercise 12-9 (2 points). White to move. Defend the back rank with a pin and fork!"
    g9 = create_game(h9, fen=fen9, comment=c9)
    b9 = g9.board()
    n9, _ = add_san_move(g9, b9, "Qa2", "2 points. Pinning the rook along the diagonal to neutralize back-rank threats.")

    # Sideline 1...Rac1
    b_rac1 = b9.copy()
    n_rac1, _ = add_san_move(n9, b_rac1, "Rac1")
    add_san_move(n_rac1, b_rac1, "Qxc4+", "White trades into a completely winning endgame (+-).")

    # Mainline
    n9, _ = add_san_move(n9, b9, "Rxa2")
    add_san_move(n9, b9, "Bxc4+", "White wins the rook with a decisive bishop fork (+-).")

    # Candidate variation 1.Qd2
    b_qd2 = g9.board().copy()
    add_san_move(g9, b_qd2, "Qd2", "1 point. Intending queen penetration, but allowing defensive counterplay.")
    exercises.append((g9, "ex12-9", "Exercise 12-9", "T. Paehtz -- Fernandez", fen9, r"\(\star\star\)"))

    # 12.E10: Ex 12-10 (2 points)
    fen10 = "1n6/2qb1kp1/1p2pp1p/1P1p4/1Q1P1N2/4P1PB/5P1P/6K1 w - - 0 1"
    h10 = {
        "Event": "Exercise 12-10: Y. Seirawan -- B. Kogan",
        "Site": "Philadelphia 1986", "Date": "2008.??.??", "Round": "12.E10",
        "White": "Y. Seirawan -- B. Kogan", "Black": "Exercise (2 points)",
        "Result": "1-0", "FEN": fen10, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "12", "Section": "Book Exercises", "Topic": "Exercise 12-10"
    }
    c10 = "Exercise 12-10 (2 points). White to move. Break through with a combination!"
    g10 = create_game(h10, fen=fen10, comment=c10)
    b10 = g10.board()
    n10, _ = add_san_move(g10, b10, "Bxe6+", "2 points. Shattering Black's defense.")
    n10, _ = add_san_move(n10, b10, "Bxe6")
    n10, _ = add_san_move(n10, b10, "Qf8+")
    n10, _ = add_san_move(n10, b10, "Kxf8")
    n10, _ = add_san_move(n10, b10, "Nxe6+")
    n10, _ = add_san_move(n10, b10, "Ke7")
    n10, _ = add_san_move(n10, b10, "Nxc7")
    n10, _ = add_san_move(n10, b10, "Kd6")
    n10, _ = add_san_move(n10, b10, "Ne8+")
    n10, _ = add_san_move(n10, b10, "Ke7")
    add_san_move(n10, b10, "Nxg7", "White emerges two pawns ahead in a completely winning endgame (+-).")
    exercises.append((g10, "ex12-10", "Exercise 12-10", "Y. Seirawan -- B. Kogan", fen10, r"\(\star\star\)"))

    # 12.E11: Ex 12-11 (2 points)
    fen11 = "r1bq1rk1/p1p1bppp/1p2pn2/6B1/3P4/3B1N2/PPP1QPPP/R3K2R w KQ - 0 1"
    h11 = {
        "Event": "Exercise 12-11: French Defence Combination",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "12.E11",
        "White": "French Defence Combination", "Black": "Exercise (2 points)",
        "Result": "1-0", "FEN": fen11, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "12", "Section": "Book Exercises", "Topic": "Exercise 12-11"
    }
    c11 = "Exercise 12-11 (2 points). White to move. Launch the double attack!"
    g11 = create_game(h11, fen=fen11, comment=c11)
    b11 = g11.board()
    n11, _ = add_san_move(g11, b11, "Bxf6")
    n11, _ = add_san_move(n11, b11, "Bxf6")
    b_bxh7 = b11.copy()
    n11_qe4, _ = add_san_move(n11, b11, "Qe4", "2 points. A decisive double attack creating dual threats against h7 and the rook on a8 (+-).")

    # Candidate variation 2.Bxh7+
    n_bxh7, _ = add_san_move(n11, b_bxh7, "Bxh7+", "1 point.")
    n_bxh7, _ = add_san_move(n_bxh7, b_bxh7, "Kxh7")
    n_bxh7, _ = add_san_move(n_bxh7, b_bxh7, "Qe4+")
    n_bxh7, _ = add_san_move(n_bxh7, b_bxh7, "Kg8")
    add_san_move(n_bxh7, b_bxh7, "Qxa8", "White wins an exchange, though the main line wins more decisively.")
    exercises.append((g11, "ex12-11", "Exercise 12-11", "French Defence Combination", fen11, r"\(\star\star\)"))

    # 12.E12: Ex 12-12 (1 point)
    fen12 = "6k1/5r1p/p2N4/nppP2q1/2P5/1P2N3/PQ5P/7K w - - 0 1"
    h12 = {
        "Event": "Exercise 12-12: T. Petrosian -- B. Spassky",
        "Site": "World Ch, Moscow 1966", "Date": "2008.??.??", "Round": "12.E12",
        "White": "T. Petrosian -- B. Spassky", "Black": "Exercise (1 point)",
        "Result": "1-0", "FEN": fen12, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "12", "Section": "Book Exercises", "Topic": "Exercise 12-12"
    }
    c12 = "Exercise 12-12 (1 point). White to move. Deflect the king into a fork!"
    g12 = create_game(h12, fen=fen12, comment=c12)
    b12 = g12.board()
    n12, _ = add_san_move(g12, b12, "Qh8+", "1 point. A stunning queen sacrifice deflecting the black king onto the fork square.")

    # Resignation refutation 1...Kxh8
    b_kxh8 = b12.copy()
    n_kxh8, _ = add_san_move(n12, b_kxh8, "Kxh8")
    n_kxh8, _ = add_san_move(n_kxh8, b_kxh8, "Nxf7+")
    n_kxh8, _ = add_san_move(n_kxh8, b_kxh8, "Kg7")
    add_san_move(n_kxh8, b_kxh8, "Nxg5", "White wins a full knight and easily converts the endgame (+-).")
    exercises.append((g12, "ex12-12", "Exercise 12-12", "T. Petrosian -- B. Spassky", fen12, r"\(\star\)"))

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
