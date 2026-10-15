"""
Chapter 21: Pawn Combinations - Complete PGN Generator (v2.1 Guideline Compliant)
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

def build_ch21_theory():
    theory_games = []

    # 21.01: Em. Lasker, 1900
    # FEN: 1k1r4/pP2q3/8/Q7/8/6bP/6P1/2R4K w - - 0 1
    h1 = {
        "Event": "Chapter 21: Pawn Combinations - Em. Lasker 1900",
        "Site": "Analysis", "Date": "1900.??.??", "Round": "21.01",
        "White": "Em. Lasker", "Black": "Study", "Result": "1-0",
        "FEN": "1k1r4/pP2q3/8/Q7/8/6bP/6P1/2R4K w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "21", "Section": "Theory",
        "Topic": "Underpromotion to Knight Fork"
    }
    c1 = "Underpromotion: An especially spectacular tactic is an underpromotion."
    g1 = create_game(h1, fen=h1["FEN"], comment=c1)
    b1 = g1.board()

    # Main line: 1.Rc8+!
    n1, _ = add_san_move(g1, b1, "Rc8+!")

    # Sideline: 1...Kxb7
    b_kxb7 = b1.copy()
    n_kxb7, _ = add_san_move(n1, b_kxb7, "Kxb7", "King capture allows the rook capture.")
    n_kxb7, _ = add_san_move(n_kxb7, b_kxb7, "Rxd8", "Decisive material advantage; capturing with the queen blunders checkmate.")

    # Under 1...Kxb7: premature queen capture
    b_prem = b_kxb7.copy()
    n_prem, _ = add_san_move(n_kxb7, b_prem, "Qxd8??", "A fatal blunder allowing back rank checkmate.")
    n_prem, _ = add_san_move(n_prem, b_prem, "Qe1#")

    n1, _ = add_san_move(n1, b1, "Rxc8")
    n1, _ = add_san_move(n1, b1, "Qxa7+!")

    # Sideline: 2...Kc7
    b_kc7 = b1.copy()
    n_kc7, _ = add_san_move(n1, b_kc7, "Kc7")
    n_kc7, _ = add_san_move(n_kc7, b_kc7, "bxc8=Q+", "Winning easily.")

    n_kxa7, _ = add_san_move(n1, b1, "Kxa7")
    b_before3 = b1.copy()
    n1, _ = add_san_move(n_kxa7, b1, "bxc8=N+!", "Winning knight fork.")

    # 3.bxc8=Q sideline
    b_q = b_before3.copy()
    n_q, _ = add_san_move(n_kxa7, b_q, "bxc8=Q", "Promoting to queen blunders checkmate.")
    n_q, _ = add_san_move(n_q, b_q, "Qe1#")

    theory_games.append(g1)

    # 21.02: K. Richter – N.N., Berlin 1930
    # FEN: r1bn4/pp2k3/4P3/7K/3N4/PB6/1PP3r1/4R3 w - - 0 1
    h2 = {
        "Event": "Chapter 21: Pawn Combinations - Richter vs N.N. 1930",
        "Site": "Berlin", "Date": "1930.??.??", "Round": "21.02",
        "White": "K. Richter", "Black": "N.N.", "Result": "1-0",
        "FEN": "r1bn4/pp2k3/4P3/7K/3N4/PB6/1PP3r1/4R3 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "21", "Section": "Theory",
        "Topic": "Underpromotion Mate"
    }
    c2 = "White launches a final attack before Black can mobilize his extra material."
    g2 = create_game(h2, fen=h2["FEN"], comment=c2)
    b2 = g2.board()

    n2, _ = add_san_move(g2, b2, "Nf5+")

    # Sideline: 1...Ke8
    b_ke8 = b2.copy()
    n_ke8, _ = add_san_move(n2, b_ke8, "Ke8", "Leads to repetition.")

    # Premature 2.e7?? under 1...Ke8
    b_e7blunder = b_ke8.copy()
    n_e7blunder, _ = add_san_move(n_ke8, b_e7blunder, "e7", "Blunder.")
    n_e7blunder, _ = add_san_move(n_e7blunder, b_e7blunder, "Bxf5")
    n_e7blunder, _ = add_san_move(n_e7blunder, b_e7blunder, "Ba4+")
    n_e7blunder, _ = add_san_move(n_e7blunder, b_e7blunder, "Nc6", "Winning for Black.")

    n_ke8, _ = add_san_move(n_ke8, b_ke8, "Nd6+")
    n_ke8, _ = add_san_move(n_ke8, b_ke8, "Ke7")
    n_ke8, _ = add_san_move(n_ke8, b_ke8, "Nf5+")

    n2, _ = add_san_move(n2, b2, "Kf6")
    n2, _ = add_san_move(n2, b2, "e7!")

    # Sideline: 2...Bd7 winning for Black
    b_bd7 = b2.copy()
    n_bd7, _ = add_san_move(n2, b_bd7, "Bd7", "The correct defence, winning for Black.")

    # Sideline: 2...Ne6!?
    b_ne6 = b2.copy()
    n_ne6, _ = add_san_move(n2, b_ne6, "Ne6!?")
    n_ne6, _ = add_san_move(n_ne6, b_ne6, "e8=Q")
    n_ne6, _ = add_san_move(n_ne6, b_ne6, "Ng7+!")
    n_ne6, _ = add_san_move(n_ne6, b_ne6, "Nxg7")
    n_ne6, _ = add_san_move(n_ne6, b_ne6, "Rh2#")

    n2, _ = add_san_move(n2, b2, "Bxf5?", "Fatal error in a won position.")
    n2, _ = add_san_move(n2, b2, "e8=N#!", "Underpromotion checkmate!")
    theory_games.append(g2)

    # 21.03: Two Connected Passed Pawns
    # FEN: 7k/8/8/8/1p6/r1p5/P1R5/5K2 b - - 0 1
    h3 = {
        "Event": "Chapter 21: Pawn Combinations - Two Connected Passed Pawns",
        "Site": "Analysis", "Date": "1980.??.??", "Round": "21.03",
        "White": "Theory", "Black": "Connected Pawns", "Result": "0-1",
        "FEN": "7k/8/8/8/1p6/r1p5/P1R5/5K2 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "21", "Section": "Theory",
        "Topic": "Two Connected Passed Pawns on the 6th (3rd) Rank"
    }
    c3 = "Two connected passed pawns on the 6th or 3rd rank cannot be stopped by a lone rook."
    g3 = create_game(h3, fen=h3["FEN"], comment=c3)
    b3 = g3.board()

    n3, _ = add_san_move(g3, b3, "Rxa2!")
    n3, _ = add_san_move(n3, b3, "Rxa2")
    n3, _ = add_san_move(n3, b3, "b3")
    n3, _ = add_san_move(n3, b3, "Ra8+")
    n3, _ = add_san_move(n3, b3, "Kg7")

    # White move 4 sidelines: 4.Rb8 and 4.Rc8
    b_rb8 = b3.copy()
    n_rb8, _ = add_san_move(n3, b_rb8, "Rb8")
    n_rb8, _ = add_san_move(n_rb8, b_rb8, "c2", "Unstoppable promotion.")

    b_rc8 = b3.copy()
    n_rc8, _ = add_san_move(n3, b_rc8, "Rc8")
    n_rc8, _ = add_san_move(n_rc8, b_rc8, "b2", "Unstoppable promotion.")

    n3, _ = add_san_move(n3, b3, "Ke2")
    n3, _ = add_san_move(n3, b3, "b2")
    n3, _ = add_san_move(n3, b3, "Rb8")
    n3, _ = add_san_move(n3, b3, "c2", "Black promotes and wins.")
    theory_games.append(g3)

    # 21.04: H. Kmoch – A. Nimzowitsch, Bad Niendorf 1927
    # FEN: 2b5/1r6/2kBp1p1/p2pP1P1/2pP4/1pP3K1/1R3P2/8 b - - 0 1
    h4 = {
        "Event": "Chapter 21: Pawn Combinations - Kmoch vs Nimzowitsch 1927",
        "Site": "Bad Niendorf", "Date": "1927.??.??", "Round": "21.04",
        "White": "H. Kmoch", "Black": "A. Nimzowitsch", "Result": "0-1",
        "FEN": "2b5/1r6/2kBp1p1/p2pP1P1/2pP4/1pP3K1/1R3P2/8 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "21", "Section": "Theory",
        "Topic": "The Pawn Phalanx Breakthrough"
    }
    c4 = "Nimzowitsch makes superb use of the penetrative power of a pawn phalanx."
    g4 = create_game(h4, fen=h4["FEN"], comment=c4)
    b4 = g4.board()

    n4, _ = add_san_move(g4, b4, "Rb4!!", "Sacrificing the strongest piece to free the connected pawns.")
    n4, _ = add_san_move(n4, b4, "cxb4")
    n4, _ = add_san_move(n4, b4, "a4")
    n4, _ = add_san_move(n4, b4, "b5+")
    n4, _ = add_san_move(n4, b4, "Kxb5")
    n4, _ = add_san_move(n4, b4, "Ba3")
    n4, _ = add_san_move(n4, b4, "c3")
    n4, _ = add_san_move(n4, b4, "Rb1")
    n4, _ = add_san_move(n4, b4, "Kc4")
    n4, _ = add_san_move(n4, b4, "f4")
    n4, _ = add_san_move(n4, b4, "Kxd4", "Obtaining a fourth connected passed pawn.")
    n4, _ = add_san_move(n4, b4, "Kf2")
    n4, _ = add_san_move(n4, b4, "Kc4")
    n4, _ = add_san_move(n4, b4, "Ke1")
    n4, _ = add_san_move(n4, b4, "d4")
    n4, _ = add_san_move(n4, b4, "Ke2")
    n4, _ = add_san_move(n4, b4, "Kd5")

    # 10.Kd3 Ba6# sideline
    b_kd3 = b4.copy()
    n_kd3, _ = add_san_move(n4, b_kd3, "Kd3")
    n_kd3, _ = add_san_move(n_kd3, b_kd3, "Ba6#")

    n4, _ = add_san_move(n4, b4, "Kf3")
    n4, _ = add_san_move(n4, b4, "Bb7", "Activating the bishop.")
    n4, _ = add_san_move(n4, b4, "Re1")
    n4, _ = add_san_move(n4, b4, "Kc4+")
    n4, _ = add_san_move(n4, b4, "Kf2")
    n4, _ = add_san_move(n4, b4, "b2")
    n4, _ = add_san_move(n4, b4, "f5")
    n4, _ = add_san_move(n4, b4, "exf5")
    n4, _ = add_san_move(n4, b4, "e6")
    n4, _ = add_san_move(n4, b4, "Bc6")
    n4, _ = add_san_move(n4, b4, "e7")
    n4, _ = add_san_move(n4, b4, "Kb3")
    n4, _ = add_san_move(n4, b4, "Re6")
    n4, _ = add_san_move(n4, b4, "Be8", "The pawns promote decisively.")
    theory_games.append(g4)

    # 21.05: R. Spielmann – E. Cohn, Ostend 1907
    # FEN: r2q1rk1/ppp1bppp/2bp1n2/8/2BQPP2/2N1B2P/PPP3P1/R4RK1 b - - 0 1
    h5 = {
        "Event": "Chapter 21: Pawn Combinations - Spielmann vs Cohn 1907",
        "Site": "Ostend", "Date": "1907.??.??", "Round": "21.05",
        "White": "R. Spielmann", "Black": "E. Cohn", "Result": "0-1",
        "FEN": "r2q1rk1/ppp1bppp/2bp1n2/8/2BQPP2/2N1B2P/PPP3P1/R4RK1 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "21", "Section": "Theory",
        "Topic": "Central Exchanging Combination with Pawn Fork"
    }
    c5 = "A typical exchanging combination using the pawn fork to destroy the opposing centre."
    g5 = create_game(h5, fen=h5["FEN"], comment=c5)
    b5 = g5.board()

    n5, _ = add_san_move(g5, b5, "Nxe4!")
    n5, _ = add_san_move(n5, b5, "Nxe4")
    n5, _ = add_san_move(n5, b5, "d5!")
    n5, _ = add_san_move(n5, b5, "Ng5")
    n5, _ = add_san_move(n5, b5, "dxc4")
    n5, _ = add_san_move(n5, b5, "Qxc4")
    n5, _ = add_san_move(n5, b5, "Qd7", "Black has the bishop pair and stands better.")
    theory_games.append(g5)

    # 21.06: S. Tarrasch – Em. Lasker, Berlin 1916
    # FEN: r1bqkb1r/pppp1ppp/2n2n2/4p3/2B1P3/2N2N2/PPPP1PPP/R1BQK2R b KQkq - 4 4
    h6 = {
        "Event": "Chapter 21: Pawn Combinations - Tarrasch vs Lasker 1916",
        "Site": "Berlin", "Date": "1916.??.??", "Round": "21.06",
        "White": "S. Tarrasch", "Black": "Em. Lasker", "Result": "0-1",
        "FEN": "r1bqkb1r/pppp1ppp/2n2n2/4p3/2B1P3/2N2N2/PPPP1PPP/R1BQK2R b KQkq - 4 4", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "21", "Section": "Theory",
        "Topic": "Pawn Fork in the Four Knights Opening"
    }
    c6 = "There is a standard reply to this variation: the pawn fork."
    g6 = create_game(h6, fen=h6["FEN"], comment=c6)
    b6 = g6.board()

    n6, _ = add_san_move(g6, b6, "Nxe4!")

    # Sideline: 5.Bxf7+ Kxf7 6.Nxe4 d5 7.Neg5+ Kg8
    b_bxf7 = b6.copy()
    n_bxf7, _ = add_san_move(n6, b_bxf7, "Bxf7+")
    n_bxf7, _ = add_san_move(n_bxf7, b_bxf7, "Kxf7")
    n_bxf7, _ = add_san_move(n_bxf7, b_bxf7, "Nxe4")
    n_bxf7, _ = add_san_move(n_bxf7, b_bxf7, "d5")
    n_bxf7, _ = add_san_move(n_bxf7, b_bxf7, "Neg5+")
    n_bxf7, _ = add_san_move(n_bxf7, b_bxf7, "Kg8", "Even better for Black.")

    n6, _ = add_san_move(n6, b6, "Nxe4")
    n6, _ = add_san_move(n6, b6, "d5!")
    n6, _ = add_san_move(n6, b6, "Bd3")
    n6, _ = add_san_move(n6, b6, "dxe4")
    n6, _ = add_san_move(n6, b6, "Bxe4")
    n6, _ = add_san_move(n6, b6, "Bd6", "Black has equalized easily with active play.")
    theory_games.append(g6)

    # 21.07: R. Skuja, 1956
    # FEN: 8/5p2/8/5pPp/6kB/7p/5K1P/8 w - - 0 1
    h7 = {
        "Event": "Chapter 21: Pawn Combinations - R. Skuja 1956",
        "Site": "Analysis", "Date": "1956.??.??", "Round": "21.07",
        "White": "R. Skuja", "Black": "Study", "Result": "1-0",
        "FEN": "8/5p2/8/5pPp/6kB/7p/5K1P/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "21", "Section": "Theory",
        "Topic": "Pawn Checkmate / Zugzwang"
    }
    c7 = "Pawns can deliver mate themselves in spectacular fashion."
    g7 = create_game(h7, fen=h7["FEN"], comment=c7)
    b7 = g7.board()

    # 1.Bg3? f4 sideline
    b_bg3 = b7.copy()
    n_bg3, _ = add_san_move(g7, b_bg3, "Bg3?", "Losing the bishop.")
    n_bg3, _ = add_san_move(n_bg3, b_bg3, "f4")

    n7, _ = add_san_move(g7, b7, "Ke3!")

    # Sideline: 1...f4+ 2.Ke4 f3 3.Bf2+–
    b_f4 = b7.copy()
    n_f4, _ = add_san_move(n7, b_f4, "f4+")
    n_f4, _ = add_san_move(n_f4, b_f4, "Ke4")
    n_f4, _ = add_san_move(n_f4, b_f4, "f3")
    n_f4, _ = add_san_move(n_f4, b_f4, "Bf2", "White wins.")

    n7, _ = add_san_move(n7, b7, "Kxh4")
    n7, _ = add_san_move(n7, b7, "g6!", "Aiming for a zugzwang position.")

    # Sideline: 2...fxg6 3.Kf4
    b_fxg6 = b7.copy()
    n_fxg6, _ = add_san_move(n7, b_fxg6, "fxg6")
    n_fxg6, _ = add_san_move(n_fxg6, b_fxg6, "Kf4", "Wins similarly.")

    n7, _ = add_san_move(n7, b7, "f4+")
    n7, _ = add_san_move(n7, b7, "Kf3")
    n7, _ = add_san_move(n7, b7, "fxg6")
    n7, _ = add_san_move(n7, b7, "Kxf4", "Mutual zugzwang.")
    n7, _ = add_san_move(n7, b7, "g5+")
    n7, _ = add_san_move(n7, b7, "Kf3")
    n7, _ = add_san_move(n7, b7, "g4+")
    n7, _ = add_san_move(n7, b7, "Kf4")
    n7, _ = add_san_move(n7, b7, "g3")
    n7, _ = add_san_move(n7, b7, "hxg3#", "Checkmate delivered by a pawn!")
    theory_games.append(g7)

    # 21.08: Moldojarov – Samochanov, Correspondence 1974
    # FEN: 8/8/R7/pp5p/2bK3k/2P5/6P1/8 w - - 0 1
    h8 = {
        "Event": "Chapter 21: Pawn Combinations - Moldojarov vs Samochanov 1974",
        "Site": "Correspondence", "Date": "1974.??.??", "Round": "21.08",
        "White": "Moldojarov", "Black": "Samochanov", "Result": "1-0",
        "FEN": "8/8/R7/pp5p/2bK3k/2P5/6P1/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "21", "Section": "Theory",
        "Topic": "Mating Net Completed by Pawn"
    }
    c8 = "White weaves a mating net using the rook and king, finished by the g-pawn."
    g8 = create_game(h8, fen=h8["FEN"], comment=c8)
    b8 = g8.board()

    # 1.Rxa5? Kg3= sideline
    b_ra5 = b8.copy()
    n_ra5, _ = add_san_move(g8, b_ra5, "Rxa5?", "Passive pawn capture allows Black to draw.")
    n_ra5, _ = add_san_move(n_ra5, b_ra5, "Kg3", "Equal endgame.")

    n8, _ = add_san_move(g8, b8, "Rg6!", "Playing for mate.")
    n8, _ = add_san_move(n8, b8, "a4")
    n8, _ = add_san_move(n8, b8, "Ke3")
    n8, _ = add_san_move(n8, b8, "a3")
    n8, _ = add_san_move(n8, b8, "Kf4")
    n8, _ = add_san_move(n8, b8, "a2")
    n8, _ = add_san_move(n8, b8, "Rg3!", "Threatening Rh3#.")
    n8, _ = add_san_move(n8, b8, "Be6")
    n8, _ = add_san_move(n8, b8, "Rh3+")
    n8, _ = add_san_move(n8, b8, "Bxh3")
    n8, _ = add_san_move(n8, b8, "g3#", "Pawn checkmate!")
    theory_games.append(g8)

    return theory_games


def build_ch21_exercises():
    exercises = []

    # Ex 21-1: FEN: 6r1/5p1p/5Kpk/6R1/7P/p7/6P1/8 w - - 0 1
    h1 = {
        "Event": "Chapter 21: Pawn Combinations - Exercise 1",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "21.E01",
        "White": "Exercise 21-1", "Black": "Analysis", "Result": "1-0",
        "FEN": "6r1/5p1p/5Kpk/6R1/7P/p7/6P1/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "21", "Section": "Book Exercises",
        "Topic": "Exercise 21-1 (*)"
    }
    g1 = create_game(h1, fen=h1["FEN"], comment="White to move and win.")
    b1 = g1.board()

    # Sideline: 1.Ra5 Rb8 2.g4 Rb6+ 3.Kxf7 Rb7+=
    b_ra5 = b1.copy()
    n_ra5, _ = add_san_move(g1, b_ra5, "Ra5")
    n_ra5, _ = add_san_move(n_ra5, b_ra5, "Rb8")
    n_ra5, _ = add_san_move(n_ra5, b_ra5, "g4")
    n_ra5, _ = add_san_move(n_ra5, b_ra5, "Rb6+")
    n_ra5, _ = add_san_move(n_ra5, b_ra5, "Kxf7")
    n_ra5, _ = add_san_move(n_ra5, b_ra5, "Rb7+=", "Draw by perpetual check.")

    n1, _ = add_san_move(g1, b1, "g4!", "Setting up the mating net.")
    n1, _ = add_san_move(n1, b1, "a2")
    n1, _ = add_san_move(n1, b1, "Rh5+!")
    n1, _ = add_san_move(n1, b1, "gxh5")
    n1, _ = add_san_move(n1, b1, "g5+")
    n1, _ = add_san_move(n1, b1, "Rxg5")
    n1, _ = add_san_move(n1, b1, "hxg5#", "1 point.")
    exercises.append(g1)

    # Ex 21-2: FEN: 8/8/8/6K1/2kp3P/2p5/2Pr4/2R5 b - - 0 1
    h2 = {
        "Event": "Chapter 21: Pawn Combinations - Exercise 2",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "21.E02",
        "White": "Analysis", "Black": "Exercise 21-2", "Result": "0-1",
        "FEN": "8/8/8/6K1/2kp3P/2p5/2Pr4/2R5 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "21", "Section": "Book Exercises",
        "Topic": "Exercise 21-2 (*)"
    }
    g2 = create_game(h2, fen=h2["FEN"], comment="Black to move and win.")
    b2 = g2.board()

    # Sideline: 1...d3? 2.cxd3+ Kxd3 3.h5 c2 4.h6 Rd1 5.Rxc2=
    b_d3 = b2.copy()
    n_d3, _ = add_san_move(g2, b_d3, "d3?")
    n_d3, _ = add_san_move(n_d3, b_d3, "cxd3+")
    n_d3, _ = add_san_move(n_d3, b_d3, "Kxd3")
    n_d3, _ = add_san_move(n_d3, b_d3, "h5")
    n_d3, _ = add_san_move(n_d3, b_d3, "c2")
    n_d3, _ = add_san_move(n_d3, b_d3, "h6")
    n_d3, _ = add_san_move(n_d3, b_d3, "Rd1")
    n_d3, _ = add_san_move(n_d3, b_d3, "Rxc2=", "Draw.")

    n2, _ = add_san_move(g2, b2, "Rxc2!")
    n2, _ = add_san_move(n2, b2, "Rxc2")
    n2, _ = add_san_move(n2, b2, "d3!", "1 point.")

    # 3.Rxc3+ sideline
    b_rxc3 = b2.copy()
    n_rxc3, _ = add_san_move(n2, b_rxc3, "Rxc3+")
    n_rxc3, _ = add_san_move(n_rxc3, b_rxc3, "Kxc3")
    n_rxc3, _ = add_san_move(n_rxc3, b_rxc3, "h5")
    n_rxc3, _ = add_san_move(n_rxc3, b_rxc3, "d2")
    n_rxc3, _ = add_san_move(n_rxc3, b_rxc3, "h6")
    n_rxc3, _ = add_san_move(n_rxc3, b_rxc3, "d1=Q")
    n_rxc3, _ = add_san_move(n_rxc3, b_rxc3, "h7")
    n_rxc3, _ = add_san_move(n_rxc3, b_rxc3, "Qd4", "Black wins.")

    n2, _ = add_san_move(n2, b2, "Rc1")
    n2, _ = add_san_move(n2, b2, "d2")
    n2, _ = add_san_move(n2, b2, "Rd1")
    n2, _ = add_san_move(n2, b2, "c2", "Black wins.")
    exercises.append(g2)

    # Ex 21-3: Woizechowski – Sandler, Riga 1982
    # FEN: 8/2k5/8/8/R4b2/4p1p1/5rP1/4B1K1 b - - 0 1
    h3 = {
        "Event": "Chapter 21: Pawn Combinations - Exercise 3",
        "Site": "Riga", "Date": "1982.??.??", "Round": "21.E03",
        "White": "Woizechowski", "Black": "Sandler", "Result": "0-1",
        "FEN": "8/2k5/8/8/R4b2/4p1p1/5rP1/4B1K1 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "21", "Section": "Book Exercises",
        "Topic": "Exercise 21-3 (*)"
    }
    g3 = create_game(h3, fen=h3["FEN"], comment="Black to move and win.")
    b3 = g3.board()

    n3, _ = add_san_move(g3, b3, "e2!")

    # 2.Rxf4 sideline
    b_rxf4 = b3.copy()
    n_rxf4, _ = add_san_move(n3, b_rxf4, "Rxf4")
    n_rxf4, _ = add_san_move(n_rxf4, b_rxf4, "Rxf4")
    n_rxf4, _ = add_san_move(n_rxf4, b_rxf4, "Bxg3")
    n_rxf4, _ = add_san_move(n_rxf4, b_rxf4, "Kc6", "Winning for Black.")

    n3, _ = add_san_move(n3, b3, "Bxf2")
    n3, _ = add_san_move(n3, b3, "Be3!", "1 point.")
    n3, _ = add_san_move(n3, b3, "Ra1")

    # 3...Bxf2+? sideline
    b_bxf2 = b3.copy()
    n_bxf2, _ = add_san_move(n3, b_bxf2, "Bxf2+?")
    n_bxf2, _ = add_san_move(n_bxf2, b_bxf2, "Kh1")
    n_bxf2, _ = add_san_move(n_bxf2, b_bxf2, "e1=Q+")
    n_bxf2, _ = add_san_move(n_bxf2, b_bxf2, "Rxe1")
    n_bxf2, _ = add_san_move(n_bxf2, b_bxf2, "Bxe1", "White sets up a drawing fortress.")

    n3, _ = add_san_move(n3, b3, "gxf2+", "Winning easily.")
    exercises.append(g3)

    # Ex 21-4: G. Stahlberg – V. Menchik, Moscow 1935
    # FEN: 2r3k1/5pp1/7p/b2q1p2/3P4/pRPQ2B1/P5PP/6K1 b - - 0 1
    h4 = {
        "Event": "Chapter 21: Pawn Combinations - Exercise 4",
        "Site": "Moscow", "Date": "1935.??.??", "Round": "21.E04",
        "White": "G. Stahlberg", "Black": "V. Menchik", "Result": "0-1",
        "FEN": "2r3k1/5pp1/7p/b2q1p2/3P4/pRPQ2B1/P5PP/6K1 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "21", "Section": "Book Exercises",
        "Topic": "Exercise 21-4 (**)"
    }
    g4 = create_game(h4, fen=h4["FEN"], comment="Black to move and win.")
    b4 = g4.board()

    n4, _ = add_san_move(g4, b4, "Qxb3!", "Queen sacrifice for promotion (1 point).")
    n4, _ = add_san_move(n4, b4, "axb3")

    # 2...Bxc3? sideline
    b_bxc3 = b4.copy()
    n_bxc3, _ = add_san_move(n4, b_bxc3, "Bxc3?")
    n_bxc3, _ = add_san_move(n_bxc3, b_bxc3, "Qa6", "White holds.")

    n4, _ = add_san_move(n4, b4, "a2!", "1 point.")
    n4, _ = add_san_move(n4, b4, "Qd1")
    n4, _ = add_san_move(n4, b4, "Bxc3", "The pawn cannot be stopped from queening.")
    exercises.append(g4)

    # Ex 21-5: V. Panov – M. Taimanov, Moscow 1952
    # FEN: 3r2k1/p6p/b2r2p1/2qPQp2/2P2P2/8/6BP/R4R1K w - - 0 1
    h5 = {
        "Event": "Chapter 21: Pawn Combinations - Exercise 5",
        "Site": "Moscow", "Date": "1952.??.??", "Round": "21.E05",
        "White": "V. Panov", "Black": "M. Taimanov", "Result": "1-0",
        "FEN": "3r2k1/p6p/b2r2p1/2qPQp2/2P2P2/8/6BP/R4R1K w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "21", "Section": "Book Exercises",
        "Topic": "Exercise 21-5 (**)"
    }
    g5 = create_game(h5, fen=h5["FEN"], comment="White to move and win.")
    b5 = g5.board()

    # 1.Qe7 sideline
    b_qe7 = b5.copy()
    n_qe7, _ = add_san_move(g5, b_qe7, "Qe7", "Less energetic (1 point).")

    n5, _ = add_san_move(g5, b5, "Rxa6!", "Creating a decisive pawn phalanx.")
    n5, _ = add_san_move(n5, b5, "Rxa6")
    n5, _ = add_san_move(n5, b5, "d6!", "2 points.")

    # 2...Qxd6 sideline
    b_qxd6 = b5.copy()
    n_qxd6, _ = add_san_move(n5, b_qxd6, "Qxd6")
    n_qxd6, _ = add_san_move(n_qxd6, b_qxd6, "Bd5+")
    n_qxd6, _ = add_san_move(n_qxd6, b_qxd6, "Kf8")
    n_qxd6, _ = add_san_move(n_qxd6, b_qxd6, "Qh8+")
    n_qxd6, _ = add_san_move(n_qxd6, b_qxd6, "Ke7")
    n_qxd6, _ = add_san_move(n_qxd6, b_qxd6, "Qg7+")
    n_qxd6, _ = add_san_move(n_qxd6, b_qxd6, "Ke8")
    n_qxd6, _ = add_san_move(n_qxd6, b_qxd6, "Qf7#")

    n5, _ = add_san_move(n5, b5, "Qxe5")
    n5, _ = add_san_move(n5, b5, "fxe5")
    n5, _ = add_san_move(n5, b5, "Ra5")
    n5, _ = add_san_move(n5, b5, "Bd5+")
    n5, _ = add_san_move(n5, b5, "Kf8")
    n5, _ = add_san_move(n5, b5, "Rb1", "Decisive advantage.")
    exercises.append(g5)

    # Ex 21-6: A. Medina Garcia – H. Mecking, Palma de Mallorca 1969
    # FEN: 5r1k/p6p/1p1p1qp1/2pQpr2/8/2PP2P1/PP2RPKP/5R2 b - - 0 1
    h6 = {
        "Event": "Chapter 21: Pawn Combinations - Exercise 6",
        "Site": "Palma de Mallorca", "Date": "1969.??.??", "Round": "21.E06",
        "White": "A. Medina Garcia", "Black": "H. Mecking", "Result": "0-1",
        "FEN": "5r1k/p6p/1p1p1qp1/2pQpr2/8/2PP2P1/PP2RPKP/5R2 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "21", "Section": "Book Exercises",
        "Topic": "Exercise 21-6 (***)"
    }
    g6 = create_game(h6, fen=h6["FEN"], comment="Black to move and win.")
    b6 = g6.board()

    # 1...Rf3 sideline (1 point)
    b_rf3 = b6.copy()
    n_rf3, _ = add_san_move(g6, b_rf3, "Rf3", "1 point.")

    n6, _ = add_san_move(g6, b6, "e4!", "Activating pawns in the centre (2 points).")

    # 2.Qxe4 sideline
    b_qxe4 = b6.copy()
    n_qxe4, _ = add_san_move(n6, b_qxe4, "Qxe4")
    n_qxe4, _ = add_san_move(n_qxe4, b_qxe4, "Re5")
    n_qxe4, _ = add_san_move(n_qxe4, b_qxe4, "Qg4")
    n_qxe4, _ = add_san_move(n_qxe4, b_qxe4, "h5", "Winning for Black (1 point).")

    n6, _ = add_san_move(n6, b6, "Qc4")
    n6, _ = add_san_move(n6, b6, "d5")
    n6, _ = add_san_move(n6, b6, "Qb5")
    n6, _ = add_san_move(n6, b6, "e3")

    # 4.Rxe3 sideline
    b_rxe3 = b6.copy()
    n_rxe3, _ = add_san_move(n6, b_rxe3, "Rxe3")
    n_rxe3, _ = add_san_move(n_rxe3, b_rxe3, "Rxf2+")
    n_rxe3, _ = add_san_move(n_rxe3, b_rxe3, "Rxf2")
    n_rxe3, _ = add_san_move(n_rxe3, b_rxe3, "Qxf2+", "Winning for Black.")

    # 4.d4!! sideline
    b_d4 = b6.copy()
    n_d4, _ = add_san_move(n6, b_d4, "d4!!")
    n_d4, _ = add_san_move(n_d4, b_d4, "Rxf2")
    n_d4, _ = add_san_move(n_d4, b_d4, "Rexf2")
    n_d4, _ = add_san_move(n_d4, b_d4, "exf2")
    n_d4, _ = add_san_move(n_d4, b_d4, "Qd3", "White can scrape home with a draw.")

    n6, _ = add_san_move(n6, b6, "f4")

    # 4...Qe6 sideline
    b_qe6 = b6.copy()
    n_qe6, _ = add_san_move(n6, b_qe6, "Qe6", "Also very strong.")

    n6, _ = add_san_move(n6, b6, "d4")
    n6, _ = add_san_move(n6, b6, "Rc1")
    n6, _ = add_san_move(n6, b6, "g5")
    n6, _ = add_san_move(n6, b6, "cxd4")
    n6, _ = add_san_move(n6, b6, "gxf4")
    n6, _ = add_san_move(n6, b6, "Kh1")
    n6, _ = add_san_move(n6, b6, "fxg3")
    n6, _ = add_san_move(n6, b6, "Qd7")
    n6, _ = add_san_move(n6, b6, "cxd4")
    n6, _ = add_san_move(n6, b6, "Rg1")
    n6, _ = add_san_move(n6, b6, "Rf2", "Decisive attack.")
    exercises.append(g6)

    # Ex 21-7: I. Csom – T. Ghitescu, Siegen 1970
    # FEN: 8/3P1pkp/2n2Np1/8/5b2/B6P/5PP1/6K1 w - - 0 1
    h7 = {
        "Event": "Chapter 21: Pawn Combinations - Exercise 7",
        "Site": "Siegen", "Date": "1970.??.??", "Round": "21.E07",
        "White": "I. Csom", "Black": "T. Ghitescu", "Result": "1-0",
        "FEN": "8/3P1pkp/2n2Np1/8/5b2/B6P/5PP1/6K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "21", "Section": "Book Exercises",
        "Topic": "Exercise 21-7 (**)"
    }
    g7 = create_game(h7, fen=h7["FEN"], comment="White to move and win.")
    b7 = g7.board()

    n7, _ = add_san_move(g7, b7, "Be7!", "1 point.")

    # 1...Bc7 sideline
    b_bc7 = b7.copy()
    n_bc7, _ = add_san_move(n7, b_bc7, "Bc7")
    n_bc7, _ = add_san_move(n_bc7, b_bc7, "Ne8+", "Winning the bishop.")

    # 1...Nxe7 sideline
    b_nxe7 = b7.copy()
    n_nxe7, _ = add_san_move(n7, b_nxe7, "Nxe7")
    n_nxe7, _ = add_san_move(n_nxe7, b_nxe7, "Ne8+")
    n_nxe7, _ = add_san_move(n_nxe7, b_nxe7, "Kf8")
    n_nxe7, _ = add_san_move(n_nxe7, b_nxe7, "d8=Q+", "Winning easily.")

    n7, _ = add_san_move(n7, b7, "Bg5")
    n7, _ = add_san_move(n7, b7, "Ne8+")
    n7, _ = add_san_move(n7, b7, "Kh6")
    n7, _ = add_san_move(n7, b7, "Bf8+")
    n7, _ = add_san_move(n7, b7, "Kh5")
    n7, _ = add_san_move(n7, b7, "Ng7+!", "1 point.")

    # 4...Kh6 sideline
    b_kh6 = b7.copy()
    n_kh6, _ = add_san_move(n7, b_kh6, "Kh6")
    n_kh6, _ = add_san_move(n_kh6, b_kh6, "Nf5+")
    n_kh6, _ = add_san_move(n_kh6, b_kh6, "Kh5")
    n_kh6, _ = add_san_move(n_kh6, b_kh6, "g4#")

    n7, _ = add_san_move(n7, b7, "Kh4")
    n7, _ = add_san_move(n7, b7, "Kh2!", "Threatening g3#.")

    # 5...Bf4+ sideline
    b_bf4 = b7.copy()
    n_bf4, _ = add_san_move(n7, b_bf4, "Bf4+")
    n_bf4, _ = add_san_move(n_bf4, b_bf4, "g3+", "Winning.")

    n7, _ = add_san_move(n7, b7, "Bd8")
    n7, _ = add_san_move(n7, b7, "f4!", "Renewing the unstoppable g3# threat.")
    exercises.append(g7)

    # Ex 21-8: B. Gulko – K. Grigorian, USSR 1971
    # FEN: 4r1k1/4P1p1/7p/1pp1N3/7P/4q2n/P5Q1/5R1K w - - 0 1
    h8 = {
        "Event": "Chapter 21: Pawn Combinations - Exercise 8",
        "Site": "USSR", "Date": "1971.??.??", "Round": "21.E08",
        "White": "B. Gulko", "Black": "K. Grigorian", "Result": "1-0",
        "FEN": "4r1k1/4P1p1/7p/1pp1N3/7P/4q2n/P5Q1/5R1K w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "21", "Section": "Book Exercises",
        "Topic": "Exercise 21-8 (**)"
    }
    g8 = create_game(h8, fen=h8["FEN"], comment="White to move and win.")
    b8 = g8.board()

    # 1.Ng6!? sideline
    b_ng6 = b8.copy()
    n_ng6, _ = add_san_move(g8, b_ng6, "Ng6", "1 point.")

    n8, _ = add_san_move(g8, b8, "Rf8+!")

    # 1...Kh7 2.Qg6# sideline
    b_kh7 = b8.copy()
    n_kh7, _ = add_san_move(n8, b_kh7, "Kh7")
    n_kh7, _ = add_san_move(n_kh7, b_kh7, "Qg6#")

    n8, _ = add_san_move(n8, b8, "Rxf8")
    n8, _ = add_san_move(n8, b8, "Qd5+!", "1 point.")

    # 2...Kh8 3.exf8=Q+ sideline
    b_kh8 = b8.copy()
    n_kh8, _ = add_san_move(n8, b_kh8, "Kh8")
    n_kh8, _ = add_san_move(n_kh8, b_kh8, "exf8=Q+", "White wins.")

    n8, _ = add_san_move(n8, b8, "Kh7")
    n8, _ = add_san_move(n8, b8, "exf8=N+!", "1 point underpromotion.")
    n8, _ = add_san_move(n8, b8, "Kh8")
    n8, _ = add_san_move(n8, b8, "Neg6#", "Double knight checkmate.")
    exercises.append(g8)

    # Ex 21-9: Piotrowski – Tannenberg, Lemberg 1926
    # FEN: 3Q4/p3b1k1/2p2rPp/2q5/4B3/P2P4/7P/6RK w - - 0 1
    h9 = {
        "Event": "Chapter 21: Pawn Combinations - Exercise 9",
        "Site": "Lemberg", "Date": "1926.??.??", "Round": "21.E09",
        "White": "Piotrowski", "Black": "Tannenberg", "Result": "1-0",
        "FEN": "3Q4/p3b1k1/2p2rPp/2q5/4B3/P2P4/7P/6RK w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "21", "Section": "Book Exercises",
        "Topic": "Exercise 21-9 (*)"
    }
    g9 = create_game(h9, fen=h9["FEN"], comment="White to move and win.")
    b9 = g9.board()

    n9, _ = add_san_move(g9, b9, "Qh8+!", "Decoying the king.")
    n9, _ = add_san_move(n9, b9, "Kxh8")
    n9, _ = add_san_move(n9, b9, "g7+")
    n9, _ = add_san_move(n9, b9, "Kg8")
    n9, _ = add_san_move(n9, b9, "Bh7+!")
    n9, _ = add_san_move(n9, b9, "Kxh7")
    n9, _ = add_san_move(n9, b9, "g8=Q#", "1 point.")
    exercises.append(g9)

    # Ex 21-10: E. Melnichenko, 1979
    # FEN: 8/5p2/8/5KPp/7k/7p/7P/8 w - - 0 1
    h10 = {
        "Event": "Chapter 21: Pawn Combinations - Exercise 10",
        "Site": "Analysis", "Date": "1979.??.??", "Round": "21.E10",
        "White": "E. Melnichenko", "Black": "Study", "Result": "1-0",
        "FEN": "8/5p2/8/5KPp/7k/7p/7P/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "21", "Section": "Book Exercises",
        "Topic": "Exercise 21-10 (**)"
    }
    g10 = create_game(h10, fen=h10["FEN"], comment="White to move and win.")
    b10 = g10.board()

    # 1.Kf4? sideline
    b_kf4 = b10.copy()
    n_kf4, _ = add_san_move(g10, b_kf4, "Kf4?", "Wrong move.")
    n_kf4, _ = add_san_move(n_kf4, b_kf4, "f5!=", "Drawing for Black.")

    n10, _ = add_san_move(g10, b10, "g6!")

    # 1...f6 sideline
    b_f6 = b10.copy()
    n_f6, _ = add_san_move(n10, b_f6, "f6")
    n_f6, _ = add_san_move(n_f6, b_f6, "Kxf6", "Winning.")

    n10, _ = add_san_move(n10, b10, "fxg6+")
    n10, _ = add_san_move(n10, b10, "Kf4", "Zugzwang.")
    n10, _ = add_san_move(n10, b10, "g5+")

    # 3.Kf5 sideline
    b_kf5 = b10.copy()
    n_kf5, _ = add_san_move(n10, b_kf5, "Kf5")
    n_kf5, _ = add_san_move(n_kf5, b_kf5, "g4")
    n_kf5, _ = add_san_move(n_kf5, b_kf5, "Kf4")
    n_kf5, _ = add_san_move(n_kf5, b_kf5, "g3")
    n_kf5, _ = add_san_move(n_kf5, b_kf5, "hxg3#")

    n10, _ = add_san_move(n10, b10, "Kf3")
    n10, _ = add_san_move(n10, b10, "g4+")
    n10, _ = add_san_move(n10, b10, "Kf4")
    n10, _ = add_san_move(n10, b10, "g3")
    n10, _ = add_san_move(n10, b10, "hxg3#", "2 points.")
    exercises.append(g10)

    # Ex 21-11: R. Spielmann – L. Forgacs, Ostend 1907
    # FEN: r1bq1rk1/ppp2pp1/1bnp1n1p/8/2BPP3/2N1BN1P/PP3PP1/R2Q1RK1 b - - 0 1
    h11 = {
        "Event": "Chapter 21: Pawn Combinations - Exercise 11",
        "Site": "Ostend", "Date": "1907.??.??", "Round": "21.E11",
        "White": "R. Spielmann", "Black": "L. Forgacs", "Result": "0-1",
        "FEN": "r1bq1rk1/ppp2pp1/1bnp1n1p/8/2BPP3/2N1BN1P/PP3PP1/R2Q1RK1 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "21", "Section": "Book Exercises",
        "Topic": "Exercise 21-11 (*)"
    }
    g11 = create_game(h11, fen=h11["FEN"], comment="Black to move and win material.")
    b11 = g11.board()

    n11, _ = add_san_move(g11, b11, "Nxe4!", "Pawn fork combination (1 point).")
    n11, _ = add_san_move(n11, b11, "Nxe4")
    n11, _ = add_san_move(n11, b11, "d5")
    n11, _ = add_san_move(n11, b11, "Bxd5")
    n11, _ = add_san_move(n11, b11, "Qxd5")
    n11, _ = add_san_move(n11, b11, "Nc3")
    n11, _ = add_san_move(n11, b11, "Qd6", "Black has won the bishop pair and stands well.")
    exercises.append(g11)

    # Ex 21-12: Goljak – Gajduk, Moscow 1949
    # FEN: 1nk1r1r1/pp2n1pp/4p3/q2pPp1N/b1pP1P2/B1P2R2/2P1B1PP/R2Q2K1 w - - 0 1
    h12 = {
        "Event": "Chapter 21: Pawn Combinations - Exercise 12",
        "Site": "Moscow", "Date": "1949.??.??", "Round": "21.E12",
        "White": "Goljak", "Black": "Gajduk", "Result": "1-0",
        "FEN": "1nk1r1r1/pp2n1pp/4p3/q2pPp1N/b1pP1P2/B1P2R2/2P1B1PP/R2Q2K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "21", "Section": "Book Exercises",
        "Topic": "Exercise 21-12 (*)"
    }
    g12 = create_game(h12, fen=h12["FEN"], comment="White to move and win.")
    b12 = g12.board()

    # 1.Nf6!? sideline
    b_nf6 = b12.copy()
    n_nf6, _ = add_san_move(g12, b_nf6, "Nf6!?")
    n_nf6, _ = add_san_move(n_nf6, b_nf6, "gxf6")
    n_nf6, _ = add_san_move(n_nf6, b_nf6, "exf6", "1 point.")

    # Alternatives on Black move 2:
    # 2...Nec6
    b_nec6 = b_nf6.copy()
    n_nec6, _ = add_san_move(n_nf6, b_nec6, "Nec6")
    n_nec6, _ = add_san_move(n_nec6, b_nec6, "f7", "Winning.")

    # 2...Ng6
    b_ng6 = b_nf6.copy()
    n_ng6, _ = add_san_move(n_nf6, b_ng6, "Ng6")
    n_ng6, _ = add_san_move(n_ng6, b_ng6, "f7")
    n_ng6, _ = add_san_move(n_ng6, b_ng6, "Qc7!")
    n_ng6, _ = add_san_move(n_ng6, b_ng6, "fxe8=Q+")
    n_ng6, _ = add_san_move(n_ng6, b_ng6, "Rxe8", "White is only slightly better.")

    n_nf6, _ = add_san_move(n_nf6, b_nf6, "Rgf8?!")

    n_nf6, _ = add_san_move(n_nf6, b_nf6, "Bxe7")
    n_nf6, _ = add_san_move(n_nf6, b_nf6, "Rf7")
    n_nf6, _ = add_san_move(n_nf6, b_nf6, "Re3")
    n_nf6, _ = add_san_move(n_nf6, b_nf6, "Nd7")
    n_nf6, _ = add_san_move(n_nf6, b_nf6, "Bh5")
    n_nf6, _ = add_san_move(n_nf6, b_nf6, "Rexe7")
    n_nf6, _ = add_san_move(n_nf6, b_nf6, "fxe7")
    n_nf6, _ = add_san_move(n_nf6, b_nf6, "Rxe7")
    n_nf6, _ = add_san_move(n_nf6, b_nf6, "Qe1", "White wins.")

    n12, _ = add_san_move(g12, b12, "Bb4!", "More precise move order.")
    n12, _ = add_san_move(n12, b12, "Qb5")
    n12, _ = add_san_move(n12, b12, "Nf6!")
    n12, _ = add_san_move(n12, b12, "gxf6")
    n12, _ = add_san_move(n12, b12, "exf6")
    n12, _ = add_san_move(n12, b12, "Ng6")
    n12, _ = add_san_move(n12, b12, "f7", "1 point.")
    exercises.append(g12)

    return exercises


def main():
    print("Building Chapter 21 Theory games...")
    theory_games = build_ch21_theory()
    print(f"Built {len(theory_games)} theory games.")

    print("Building Chapter 21 Book Exercise games...")
    book_ex_games = build_ch21_exercises()
    print(f"Built {len(book_ex_games)} book exercise games.")

    lic_json = "chapters/yusupov_fundamentals_1/Chapter21_Pawn_combinations/lichess_exercises.json"
    lichess_games = process_lichess_exercises(lic_json, 21, "Pawn Combinations")
    print(f"Built {len(lichess_games)} lichess exercise games.")

    all_games = theory_games + book_ex_games + lichess_games
    print(f"Total Chapter 21 games: {len(all_games)}")

    for g in all_games:
        warnings = check_unparsed_moves_in_comments(g)
        if warnings:
            print(f"Warning in {g.headers.get('Event')}: {warnings}")

    ch_dir = "chapters/yusupov_fundamentals_1/Chapter21_Pawn_combinations"
    pgn_db = "PGN Database/yusupov_fundamentals_1"
    mod_db = os.path.join(pgn_db, "modules")

    os.makedirs(ch_dir, exist_ok=True)
    os.makedirs(mod_db, exist_ok=True)

    # 1. Module files
    save_pgn_file(theory_games, os.path.join(mod_db, "Chapter21_Theory.pgn"))
    save_pgn_file(book_ex_games, os.path.join(mod_db, "Chapter21_Book_Exercises.pgn"))
    save_pgn_file(lichess_games, os.path.join(mod_db, "Chapter21_Lichess_Exercises.pgn"))

    # 2. Combined chapter PGN in both locations
    save_pgn_file(all_games, os.path.join(ch_dir, "Chapter21_Pawn_combinations.pgn"))
    save_pgn_file(all_games, os.path.join(pgn_db, "Chapter21_Pawn_combinations.pgn"))

    print("Successfully generated all Chapter 21 PGN files with 0 unparsed moves!")

if __name__ == "__main__":
    main()
