"""
Chapter 18: Forced Variations - Complete PGN Generator (v2.1 Guideline Compliant)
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

def build_ch18_theory():
    theory_games = []

    # 18.01: N. Grigoriev 1930 (18-1 & 18-2)
    # FEN: 8/p2p4/8/8/8/k7/5P1P/7K w - - 0 1
    h1 = {
        "Event": "Chapter 18: Forced Variations - Passed Pawn Race (Example 1)",
        "Site": "Analysis", "Date": "1930.??.??", "Round": "18.01",
        "White": "N. Grigoriev", "Black": "Study", "Result": "1-0",
        "FEN": "8/p2p4/8/8/8/k7/5P1P/7K w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "18", "Section": "Theory",
        "Topic": "Forced Passed Pawn Race (Example 1)"
    }
    c1 = "White has more dangerous passed pawns and forces a decisive win."
    g1 = create_game(h1, fen=h1["FEN"], comment=c1)
    b1 = g1.board()
    n1, _ = add_san_move(g1, b1, "f4!", "Advancing the passed pawn.")

    # Sideline 1...d5
    b_d5 = b1.copy()
    nd5, _ = add_san_move(n1, b_d5, "d5")
    nd5, _ = add_san_move(nd5, b_d5, "f5")
    nd5, _ = add_san_move(nd5, b_d5, "d4")
    nd5, _ = add_san_move(nd5, b_d5, "f6")
    nd5, _ = add_san_move(nd5, b_d5, "d3")
    nd5, _ = add_san_move(nd5, b_d5, "f7")
    nd5, _ = add_san_move(nd5, b_d5, "d2")
    nd5, _ = add_san_move(nd5, b_d5, "f8=Q+", "White promotes with check and wins easily.")

    # Mainline 1...Kb4 2.h4
    n1, _ = add_san_move(n1, b1, "Kb4", "Black enters the square of the f-pawn.")
    n1, _ = add_san_move(n1, b1, "h4!", "Launching the second passed pawn.")

    # Sideline 2...a5
    b_a5 = b1.copy()
    na5, _ = add_san_move(n1, b_a5, "a5")
    na5, _ = add_san_move(na5, b_a5, "h5")
    na5, _ = add_san_move(na5, b_a5, "a4")
    na5, _ = add_san_move(na5, b_a5, "h6")
    na5, _ = add_san_move(na5, b_a5, "a3")
    na5, _ = add_san_move(na5, b_a5, "h7")
    na5, _ = add_san_move(na5, b_a5, "a2")
    na5, _ = add_san_move(na5, b_a5, "h8=Q+", "The queen controls the queening square a1.")

    # Mainline 2...d5 3.f5!
    n1, _ = add_san_move(n1, b1, "d5")
    # Subvariation 3.h5? d4=
    b_h5 = b1.copy()
    nh5, _ = add_san_move(n1, b_h5, "h5?")
    nh5, _ = add_san_move(nh5, b_h5, "d4")

    n1, _ = add_san_move(n1, b1, "f5!")
    n1, _ = add_san_move(n1, b1, "Kc5")
    n1, _ = add_san_move(n1, b1, "h5!")
    n1, _ = add_san_move(n1, b1, "d4")

    # Diagram 18-2 position reached!
    # Alternative solution 5.Kg2
    b_kg2 = b1.copy()
    nkg2, _ = add_san_move(n1, b_kg2, "Kg2")
    nkg2, _ = add_san_move(nkg2, b_kg2, "Kc4")
    nkg2, _ = add_san_move(nkg2, b_kg2, "Kf2")
    nkg2, _ = add_san_move(nkg2, b_kg2, "Kb3")
    nkg2, _ = add_san_move(nkg2, b_kg2, "f6")
    nkg2, _ = add_san_move(nkg2, b_kg2, "d3")
    nkg2, _ = add_san_move(nkg2, b_kg2, "f7")
    nkg2, _ = add_san_move(nkg2, b_kg2, "d2")
    nkg2, _ = add_san_move(nkg2, b_kg2, "f8=Q")
    nkg2, _ = add_san_move(nkg2, b_kg2, "d1=Q")
    nkg2, _ = add_san_move(nkg2, b_kg2, "Qf3+")
    nkg2, _ = add_san_move(nkg2, b_kg2, "Qxf3+")
    nkg2, _ = add_san_move(nkg2, b_kg2, "Kxf3")
    nkg2, _ = add_san_move(nkg2, b_kg2, "a5")
    nkg2, _ = add_san_move(nkg2, b_kg2, "h6")
    nkg2, _ = add_san_move(nkg2, b_kg2, "a4")
    nkg2, _ = add_san_move(nkg2, b_kg2, "h7")
    nkg2, _ = add_san_move(nkg2, b_kg2, "a3")
    nkg2, _ = add_san_move(nkg2, b_kg2, "h8=Q")
    nkg2, _ = add_san_move(nkg2, b_kg2, "a2")
    nkg2, _ = add_san_move(nkg2, b_kg2, "Qa1+")

    # Mainline 5.f6!
    n1, _ = add_san_move(n1, b1, "f6!", "The more elegant and direct breakthrough.")
    n1, _ = add_san_move(n1, b1, "Kd6")
    n1, _ = add_san_move(n1, b1, "h6!")
    n1, _ = add_san_move(n1, b1, "d3")
    n1, _ = add_san_move(n1, b1, "f7!")
    n1, _ = add_san_move(n1, b1, "Ke7")
    n1, _ = add_san_move(n1, b1, "h7!")
    n1, _ = add_san_move(n1, b1, "d2")
    n1, _ = add_san_move(n1, b1, "f8=Q+!", "Enticing the king to the 8th rank so the h-pawn promotes with check!")
    n1, _ = add_san_move(n1, b1, "Kxf8")
    n1, _ = add_san_move(n1, b1, "h8=Q+", "White promotes with decisive check.")
    theory_games.append(g1)

    # 18.02: J. Capablanca -- F. Yates, New York 1924 (18-3)
    # FEN: 8/3b2kp/4p1p1/pr1n4/N1N4P/1P4P1/1K3P2/3R4 w - - 0 1
    h2 = {
        "Event": "Chapter 18: Forced Variations - Capablanca vs Yates 1924 (Example 2)",
        "Site": "New York", "Date": "1924.??.??", "Round": "18.02",
        "White": "J. Capablanca", "Black": "F. Yates", "Result": "1-0",
        "FEN": "8/3b2kp/4p1p1/pr1n4/N1N4P/1P4P1/1K3P2/3R4 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "18", "Section": "Theory",
        "Topic": "Forced Attack on a5-Pawn (Example 2)"
    }
    c2 = "Capablanca finds a way to win the a5-pawn by force."
    g2 = create_game(h2, fen=h2["FEN"], comment=c2)
    b2 = g2.board()
    n2, _ = add_san_move(g2, b2, "Nc3!", "Attacking the rook.")
    n2, _ = add_san_move(n2, b2, "Rc5")
    n2, _ = add_san_move(n2, b2, "Ne4!", "Threatening the rook and fork.")
    n2, _ = add_san_move(n2, b2, "Rb5")

    # Sideline 3.Ra1 Nb6 4.Nxb6 Rxb6 5.Rxa5
    b_ra1 = b2.copy()
    nra1, _ = add_san_move(n2, b_ra1, "Ra1")
    nra1, _ = add_san_move(nra1, b_ra1, "Nb6")
    nra1, _ = add_san_move(nra1, b_ra1, "Nxb6")
    nra1, _ = add_san_move(nra1, b_ra1, "Rxb6")
    nra1, _ = add_san_move(nra1, b_ra1, "Rxa5")
    nra1, _ = add_san_move(nra1, b_ra1, "Bc6")

    # Mainline 3.Ned6!
    n2, _ = add_san_move(n2, b2, "Ned6!", "Even stronger than Ra1.")
    n2, _ = add_san_move(n2, b2, "Rc5")
    n2, _ = add_san_move(n2, b2, "Nb7!", "A decisive double attack on rook and a5.")
    n2, _ = add_san_move(n2, b2, "Rc7")
    n2, _ = add_san_move(n2, b2, "Nbxa5", "White wins the key pawn.")
    theory_games.append(g2)

    # 18.03: M. Euwe -- A. Alekhine, Zürich 1934 (18-4)
    # FEN: r1b2rk1/2p1nppp/pp1q1n2/3p4/3P4/P1NBP3/1PQ1NPPP/R3K2R w KQ - 0 1
    h3 = {
        "Event": "Chapter 18: Forced Variations - Euwe vs Alekhine 1934 (Example 3)",
        "Site": "Zürich", "Date": "1934.??.??", "Round": "18.03",
        "White": "M. Euwe", "Black": "A. Alekhine", "Result": "1-0",
        "FEN": "r1b2rk1/2p1nppp/pp1q1n2/3p4/3P4/P1NBP3/1PQ1NPPP/R3K2R w KQ - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "18", "Section": "Theory",
        "Topic": "Forcing Central Pawn Break (Example 3)"
    }
    c3 = "White could have won a pawn with an energetic central breakthrough."
    g3 = create_game(h3, fen=h3["FEN"], comment=c3)
    b3 = g3.board()
    n3, _ = add_san_move(g3, b3, "e4!", "Threatening the double attack e4-e5.")

    # Sideline 1...Qd8 2.e5
    b_qd8 = b3.copy()
    nqd8, _ = add_san_move(n3, b_qd8, "Qd8")
    nqd8, _ = add_san_move(nqd8, b_qd8, "e5")

    # Sideline 1...Nh5!?
    b_nh5 = b3.copy()
    nnh5, _ = add_san_move(n3, b_nh5, "Nh5!?")

    # Mainline 1...dxe4 2.Nxe4! Nxe4 3.Bxe4!
    n3, _ = add_san_move(n3, b3, "dxe4")
    n3, _ = add_san_move(n3, b3, "Nxe4!")
    n3, _ = add_san_move(n3, b3, "Nxe4")
    n3, _ = add_san_move(n3, b3, "Bxe4!", "Forking the rook on a8 and pawn on h7.")
    n3, _ = add_san_move(n3, b3, "Nd5")
    n3, _ = add_san_move(n3, b3, "Bxh7+", "White wins a clean pawn.")
    theory_games.append(g3)

    # 18.04: S. Larsen -- Model Game, Copenhagen 2003 (18-5)
    # FEN: 3rr1k1/5p1p/1p4p1/8/1Pbp4/5BP1/4PP2/3RR1K1 b - - 0 1
    h4 = {
        "Event": "Chapter 18: Forced Variations - Larsen vs Model Game 2003 (Example 4)",
        "Site": "Copenhagen", "Date": "2003.??.??", "Round": "18.04",
        "White": "S. Larsen", "Black": "Model Game", "Result": "0-1",
        "FEN": "3rr1k1/5p1p/1p4p1/8/1Pbp4/5BP1/4PP2/3RR1K1 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "18", "Section": "Theory",
        "Topic": "Forced Liquidation to Won Endgame (Example 4)"
    }
    c4 = "Black calculates a precise forcing variation to achieve a won endgame."
    g4 = create_game(h4, fen=h4["FEN"], comment=c4)
    b4 = g4.board()
    n4, _ = add_san_move(g4, b4, "Kg7!", "Prepares the king for subsequent exchanges.")
    n4, _ = add_san_move(n4, b4, "Rd2")
    n4, _ = add_san_move(n4, b4, "d3!", "Depriving White of counterplay against the d-pawn.")

    # Sideline 3.e3
    b_e3 = b4.copy()
    ne3, _ = add_san_move(n4, b_e3, "e3", "Positionally good for Black.")

    # Mainline 3.Red1 dxe2 4.Rxd8 e1=Q+!
    n4, _ = add_san_move(n4, b4, "Red1")
    n4, _ = add_san_move(n4, b4, "dxe2")
    n4, _ = add_san_move(n4, b4, "Rxd8")

    # Sideline 4...Rxd8 5.Bxe2
    b_rxd8 = b4.copy()
    nrxd, _ = add_san_move(n4, b_rxd8, "Rxd8")
    nrxd, _ = add_san_move(nrxd, b_rxd8, "Bxe2")

    # Mainline 4...e1=Q+! 5.Rxe1 Rxe1+ 6.Kh2 Rb1
    n4, _ = add_san_move(n4, b4, "e1=Q+!")
    n4, _ = add_san_move(n4, b4, "Rxe1")
    n4, _ = add_san_move(n4, b4, "Rxe1+")
    n4, _ = add_san_move(n4, b4, "Kh2")
    n4, _ = add_san_move(n4, b4, "Rb1", "Black wins a second pawn.")
    n4, _ = add_san_move(n4, b4, "Rd4")
    n4, _ = add_san_move(n4, b4, "b5")
    n4, _ = add_san_move(n4, b4, "Bd5")
    n4, _ = add_san_move(n4, b4, "Rxb4")
    n4, _ = add_san_move(n4, b4, "Bxc4")
    n4, _ = add_san_move(n4, b4, "Rxc4")
    n4, _ = add_san_move(n4, b4, "Rd6")
    n4, _ = add_san_move(n4, b4, "h5")
    n4, _ = add_san_move(n4, b4, "Rb6")
    n4, _ = add_san_move(n4, b4, "b4")
    n4, _ = add_san_move(n4, b4, "Kg2")
    n4, _ = add_san_move(n4, b4, "g5")
    n4, _ = add_san_move(n4, b4, "Kh2")
    n4, _ = add_san_move(n4, b4, "h4")
    n4, _ = add_san_move(n4, b4, "Kh3")
    n4, _ = add_san_move(n4, b4, "hxg3")
    n4, _ = add_san_move(n4, b4, "fxg3")
    n4, _ = add_san_move(n4, b4, "Kf8")
    n4, _ = add_san_move(n4, b4, "Rb5")
    n4, _ = add_san_move(n4, b4, "f6")
    n4, _ = add_san_move(n4, b4, "Rb7")
    n4, _ = add_san_move(n4, b4, "Ke8")
    n4, _ = add_san_move(n4, b4, "Ra7")
    n4, _ = add_san_move(n4, b4, "b3")
    n4, _ = add_san_move(n4, b4, "Rb7")
    n4, _ = add_san_move(n4, b4, "Rc3")
    n4, _ = add_san_move(n4, b4, "Kg4")
    n4, _ = add_san_move(n4, b4, "Kd8")
    n4, _ = add_san_move(n4, b4, "Kf5")
    n4, _ = add_san_move(n4, b4, "Kc8")
    n4, _ = add_san_move(n4, b4, "Rb4")
    n4, _ = add_san_move(n4, b4, "Rxg3")
    n4, _ = add_san_move(n4, b4, "Kxf6")
    n4, _ = add_san_move(n4, b4, "Kd7")
    n4, _ = add_san_move(n4, b4, "Ke5")
    n4, _ = add_san_move(n4, b4, "Kc6")
    n4, _ = add_san_move(n4, b4, "Rb8")
    n4, _ = add_san_move(n4, b4, "Kc5", "White resigned.")
    theory_games.append(g4)

    # 18.05: R. Hansen -- Model Game, Copenhagen 2003 (18-6)
    # FEN: 6k1/6p1/1p2q2p/4P3/P2Qp3/1P2r2P/6P1/1KR5 b - - 0 1
    h5 = {
        "Event": "Chapter 18: Forced Variations - Hansen vs Model Game 2003 (Example 5)",
        "Site": "Copenhagen", "Date": "2003.??.??", "Round": "18.05",
        "White": "R. Hansen", "Black": "Model Game", "Result": "0-1",
        "FEN": "6k1/6p1/1p2q2p/4P3/P2Qp3/1P2r2P/6P1/1KR5 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "18", "Section": "Theory",
        "Topic": "Forcing King Hunt & Mating Net (Example 5)"
    }
    c5 = "Black wins by force with energetic attacking moves."
    g5 = create_game(h5, fen=h5["FEN"], comment=c5)
    b5 = g5.board()
    n5, _ = add_san_move(g5, b5, "Rxb3+!", "Shattering White's king position.")

    # Sideline 2.Ka1 Ra3+ 3.Kb1 Qxb3#
    b_ka1 = b5.copy()
    nka1, _ = add_san_move(n5, b_ka1, "Ka1")
    nka1, _ = add_san_move(nka1, b_ka1, "Ra3+")
    nka1, _ = add_san_move(nka1, b_ka1, "Kb1")
    nka1, _ = add_san_move(nka1, b_ka1, "Qxb3#")

    # Mainline 2.Kc2 Rd3!
    n5, _ = add_san_move(n5, b5, "Kc2")
    n5, _ = add_san_move(n5, b5, "Rd3!", "Attacking the queen and threatening mate on b3.")

    # Sideline 3.Qb4 Qa2+ 4.Qb2 Rd2+-+
    b_qb4 = b5.copy()
    nqb4, _ = add_san_move(n5, b_qb4, "Qb4")
    nqb4, _ = add_san_move(nqb4, b_qb4, "Qa2+")
    nqb4, _ = add_san_move(nqb4, b_qb4, "Qb2")
    nqb4, _ = add_san_move(nqb4, b_qb4, "Rd2+")

    # Mainline 3.Qb2 Qd5!
    n5, _ = add_san_move(n5, b5, "Qb2")
    n5, _ = add_san_move(n5, b5, "Qd5!", "Renewing the threat of ...Rd2+.")

    # Sideline 4.Qxb6 Qa2+-+
    b_qxb6 = b5.copy()
    nqxb6, _ = add_san_move(n5, b_qxb6, "Qxb6")
    nqxb6, _ = add_san_move(nqxb6, b_qxb6, "Qa2+")

    # Mainline 4.Qb4 Qa2+
    n5, _ = add_san_move(n5, b5, "Qb4")
    n5, _ = add_san_move(n5, b5, "Qa2+", "White resigned.")
    theory_games.append(g5)

    # 18.06: Chaplinsky -- Ustinov, Leningrad 1951 (18-7)
    # FEN: 1r3k2/2q2b1p/5Qp1/1p2n3/p3P3/8/PPP3PP/1K1R1R2 w - - 0 1
    h6 = {
        "Event": "Chapter 18: Forced Variations - Chaplinsky vs Ustinov 1951 (Example 6)",
        "Site": "Leningrad", "Date": "1951.??.??", "Round": "18.06",
        "White": "Chaplinsky", "Black": "Ustinov", "Result": "1-0",
        "FEN": "1r3k2/2q2b1p/5Qp1/1p2n3/p3P3/8/PPP3PP/1K1R1R2 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "18", "Section": "Theory",
        "Topic": "Intermediate Check & Deflection (Example 6)"
    }
    c6 = "White forces the game with an intermediate check and deflection."
    g6 = create_game(h6, fen=h6["FEN"], comment=c6)
    b6 = g6.board()

    # Sideline 1.Rd5!+-
    b_rd5 = b6.copy()
    nrd5, _ = add_san_move(g6, b_rd5, "Rd5")

    # Mainline 1.Rd7! Qxd7 2.Qh8+!
    n6, _ = add_san_move(g6, b6, "Rd7!", "Decisive sacrifice.")
    n6, _ = add_san_move(n6, b6, "Qxd7")
    n6, _ = add_san_move(n6, b6, "Qh8+!")
    n6, _ = add_san_move(n6, b6, "Ke7")
    n6, _ = add_san_move(n6, b6, "Qxe5+!")
    n6, _ = add_san_move(n6, b6, "Qe6")

    # Sideline 4.Qxb8? Qxa2+ 5.Kc1 Qa1+ 6.Kd2 Qxf1
    b_qxb = b6.copy()
    nqxb, _ = add_san_move(n6, b_qxb, "Qxb8?")
    nqxb, _ = add_san_move(nqxb, b_qxb, "Qxa2+")
    nqxb, _ = add_san_move(nqxb, b_qxb, "Kc1")
    nqxb, _ = add_san_move(nqxb, b_qxb, "Qa1+")
    nqxb, _ = add_san_move(nqxb, b_qxb, "Kd2")
    nqxb, _ = add_san_move(nqxb, b_qxb, "Qxf1")

    # Mainline 4.Qc7+!
    n6, _ = add_san_move(n6, b6, "Qc7+!", "An essential intermediate check.")

    # Sideline 4...Qd7 5.Rxf7+!+-
    b_qd7 = b6.copy()
    nqd7, _ = add_san_move(n6, b_qd7, "Qd7")
    nqd7, _ = add_san_move(nqd7, b_qd7, "Rxf7+!")

    # Mainline 4...Kf8 5.Qxb8+
    n6, _ = add_san_move(n6, b6, "Kf8")
    n6, _ = add_san_move(n6, b6, "Qxb8+", "Black resigned.")
    theory_games.append(g6)

    # 18.07: E. Bogoljubow -- R. Spielmann, Magdeburg 1927 (18-8)
    # FEN: 5r1k/pp4pp/5r2/2b5/3qp3/1B4Q1/P3RPPP/5RK1 b - - 0 1
    h7 = {
        "Event": "Chapter 18: Forced Variations - Bogoljubow vs Spielmann 1927 (Example 7)",
        "Site": "Magdeburg", "Date": "1927.??.??", "Round": "18.07",
        "White": "E. Bogoljubow", "Black": "R. Spielmann", "Result": "0-1",
        "FEN": "5r1k/pp4pp/5r2/2b5/3qp3/1B4Q1/P3RPPP/5RK1 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "18", "Section": "Theory",
        "Topic": "Decisive Forcing Rook Sacrifice (Example 7)"
    }
    c7 = "Black finds a forced win on the f2-square."
    g7 = create_game(h7, fen=h7["FEN"], comment=c7)
    b7 = g7.board()
    n7, _ = add_san_move(g7, b7, "Rxf2!", "Striking at the pinned point.")

    # Sideline 2.Rfxf2 Qa1+-+
    b_rfxf = b7.copy()
    nrf, _ = add_san_move(n7, b_rfxf, "Rfxf2")
    nrf, _ = add_san_move(nrf, b_rfxf, "Qa1+")

    # Mainline 2.Rexf2 Rxf2!
    n7, _ = add_san_move(n7, b7, "Rexf2")
    n7, _ = add_san_move(n7, b7, "Rxf2!")

    # Sidelines under 3
    b_qb8 = b7.copy()
    nqb8, _ = add_san_move(n7, b_qb8, "Qb8+")
    nqb8, _ = add_san_move(nqb8, b_qb8, "Rf8+")

    b_rxf = b7.copy()
    nrxf, _ = add_san_move(n7, b_rxf, "Rxf2")
    nrxf, _ = add_san_move(nrxf, b_rxf, "Qa1+")

    # Mainline 3.Qxf2 Qe5!
    n7, _ = add_san_move(n7, b7, "Qxf2")
    n7, _ = add_san_move(n7, b7, "Qe5!", "Pinning and winning the queen.")
    theory_games.append(g7)

    # 18.08: R. Spielmann -- E. Grünfeld, Karlsbad 1929 (18-9)
    # FEN: r4rk1/1q3ppp/p1b1p1n1/1p6/3BP2P/1BP1Q1P1/P4P2/R2R2K1 w - - 0 1
    h8 = {
        "Event": "Chapter 18: Forced Variations - Spielmann vs Grünfeld 1929 (Example 8)",
        "Site": "Karlsbad", "Date": "1929.??.??", "Round": "18.08",
        "White": "R. Spielmann", "Black": "E. Grünfeld", "Result": "1-0",
        "FEN": "r4rk1/1q3ppp/p1b1p1n1/1p6/3BP2P/1BP1Q1P1/P4P2/R2R2K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "18", "Section": "Theory",
        "Topic": "Pawn Storm & Decisive Bishop Sacrifice (Example 8)"
    }
    c8 = "White attacks forcefully and wins the game."
    g8 = create_game(h8, fen=h8["FEN"], comment=c8)
    b8 = g8.board()
    n8, _ = add_san_move(g8, b8, "h5!", "Driving the defender.")

    # Sideline 1...e5 2.hxg6 exd4 3.gxf7+ Kh8 4.Rxd4
    b_e5 = b8.copy()
    ne5, _ = add_san_move(n8, b_e5, "e5")
    ne5, _ = add_san_move(ne5, b_e5, "hxg6")
    ne5, _ = add_san_move(ne5, b_e5, "exd4")
    ne5, _ = add_san_move(ne5, b_e5, "gxf7+")
    ne5, _ = add_san_move(ne5, b_e5, "Kh8")
    ne5, _ = add_san_move(ne5, b_e5, "Rxd4")

    # Mainline 1...Ne7 2.Bxg7!
    n8, _ = add_san_move(n8, b8, "Ne7")

    # Sideline 2.Qg5 f6 3.Bxe6+ Kh8 4.h6!+-
    b_qg5 = b8.copy()
    nqg5, _ = add_san_move(n8, b_qg5, "Qg5")
    nqg5, _ = add_san_move(nqg5, b_qg5, "f6")
    nqg5, _ = add_san_move(nqg5, b_qg5, "Bxe6+")
    nqg5, _ = add_san_move(nqg5, b_qg5, "Kh8")
    nqg5, _ = add_san_move(nqg5, b_qg5, "h6!")

    # Mainline 2.Bxg7! Kxg7
    n8, _ = add_san_move(n8, b8, "Bxg7!", "Demolishing Black's king shelter.")
    n8, _ = add_san_move(n8, b8, "Kxg7")
    n8, _ = add_san_move(n8, b8, "Qg5+!")
    n8, _ = add_san_move(n8, b8, "Ng6")
    n8, _ = add_san_move(n8, b8, "h6+!", "Black has no defense against Qf6 followed by mate on g7.")
    theory_games.append(g8)

    return theory_games


def build_ch18_book_exercises():
    exercises = []

    # Ex 18-1: Spielmann -- Tartakower 1925
    h1 = {
        "Event": "Chapter 18: Exercise 18-1", "Site": "Marienbad", "Date": "1925.??.??", "Round": "18.10",
        "White": "R. Spielmann", "Black": "S. Tartakower", "Result": "1-0",
        "FEN": "5rk1/1b3p1p/pp3p2/3n1N2/1P6/P1qB1PP1/3Q3P/4R1K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "18", "Section": "Exercises",
        "Topic": "Exercise 18-1 [*]"
    }
    g1 = create_game(h1, fen=h1["FEN"], comment="White to move and win [*]. 1 point.")
    b = g1.board()
    n, _ = add_san_move(g1, b, "Qh6!")
    n, _ = add_san_move(n, b, "Qxe1+")

    # Subvariation 2.Kg2 Ne3+ 3.Kh3+-
    b_kg2 = b.copy()
    nkg2, _ = add_san_move(n, b_kg2, "Kg2")
    nkg2, _ = add_san_move(nkg2, b_kg2, "Ne3+")
    nkg2, _ = add_san_move(nkg2, b_kg2, "Kh3")

    n, _ = add_san_move(n, b, "Bf1!", "1 point. Safe retreat shutting down all checks.")

    # Subvariation 2...Qe3+ 3.Nxe3+-
    b_qe3 = b.copy()
    nqe3, _ = add_san_move(n, b_qe3, "Qe3+")
    nqe3, _ = add_san_move(nqe3, b_qe3, "Nxe3")

    n, _ = add_san_move(n, b, "Re8")
    n, _ = add_san_move(n, b, "Qg7#", "Checkmate!")
    exercises.append(g1)

    # Ex 18-2: Spielmann -- Gerlinger 1929
    h2 = {
        "Event": "Chapter 18: Exercise 18-2", "Site": "Vienna", "Date": "1929.??.??", "Round": "18.11",
        "White": "R. Spielmann", "Black": "Gerlinger", "Result": "1-0",
        "FEN": "2r1nrk1/p4p1p/1p2p1pQ/nPqbRN2/8/P2B4/1BP2PPP/6K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "18", "Section": "Exercises",
        "Topic": "Exercise 18-2 [**]"
    }
    g2 = create_game(h2, fen=h2["FEN"], comment="White to move and win [**]. Maximum 2 points.")
    b = g2.board()
    n, _ = add_san_move(g2, b, "Ne7+!", "Forcing check to deflect.")
    n, _ = add_san_move(n, b, "Qxe7")

    # Refutation 2.Rh5? f5-+
    b_rh5 = b.copy()
    nrh, _ = add_san_move(n, b_rh5, "Rh5?")
    nrh, _ = add_san_move(nrh, b_rh5, "f5")

    n, _ = add_san_move(n, b, "Qxh7+!", "1 point. Queen sacrifice.")
    n, _ = add_san_move(n, b, "Kxh7")
    n, _ = add_san_move(n, b, "Rh5+!")
    n, _ = add_san_move(n, b, "Kg8")
    n, _ = add_san_move(n, b, "Rh8#", "1 point. Checkmate!")
    exercises.append(g2)

    # Ex 18-3: Based on Paul Morphy
    h3 = {
        "Event": "Chapter 18: Exercise 18-3", "Site": "Quality Chess", "Date": "2008.??.??", "Round": "18.12",
        "White": "Paul Morphy", "Black": "Exercise 18-3", "Result": "1-0",
        "FEN": "1k1q1Q1r/1pp1n1pp/1P6/4p3/3p4/7P/6P1/R4RK1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "18", "Section": "Exercises",
        "Topic": "Exercise 18-3 [***]"
    }
    g3 = create_game(h3, fen=h3["FEN"], comment="White to move and win [***]. Maximum 3 points.")
    b = g3.board()

    # Subvariation 1.bxc7+ Kxc7 2.Qxg7+- (1 point)
    b_bxc = b.copy()
    nbxc, _ = add_san_move(g3, b_bxc, "bxc7+")
    nbxc, _ = add_san_move(nbxc, b_bxc, "Kxc7")
    nbxc, _ = add_san_move(nbxc, b_bxc, "Qxg7")

    # Mainline 1.Ra8+!
    n, _ = add_san_move(g3, b, "Ra8+!", "2 points. Brilliant clearance sacrifice.")
    n, _ = add_san_move(n, b, "Kxa8")

    # Subvariation 2.Qxd8+ Rxd8 3.bxc7 Rd6
    b_qxd = b.copy()
    nqxd, _ = add_san_move(n, b_qxd, "Qxd8+?")
    nqxd, _ = add_san_move(nqxd, b_qxd, "Rxd8")
    nqxd, _ = add_san_move(nqxd, b_qxd, "bxc7")
    nqxd, _ = add_san_move(nqxd, b_qxd, "Rd6")

    # Mainline 2.bxc7!
    n, _ = add_san_move(n, b, "bxc7!", "1 point. Decisive pawn fork.")
    n, _ = add_san_move(n, b, "Qxf8")
    n, _ = add_san_move(n, b, "Ra1#", "Checkmate!")
    exercises.append(g3)

    # Ex 18-4: W. Steinitz -- M. Chigorin 1892
    h4 = {
        "Event": "Chapter 18: Exercise 18-4", "Site": "Havana", "Date": "1892.??.??", "Round": "18.13",
        "White": "W. Steinitz", "Black": "M. Chigorin", "Result": "1-0",
        "FEN": "4rr2/1ppb2k1/2q3p1/p7/3n4/1BP1B3/PP3PP1/2K4Q w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "18", "Section": "Exercises",
        "Topic": "Exercise 18-4 [**]"
    }
    g4 = create_game(h4, fen=h4["FEN"], comment="White to move and win [**]. Maximum 2 points.")
    b = g4.board()

    # Subvariation 1.Qh6+ Kf6 2.Qh4++-
    b_qh6 = b.copy()
    nqh6, _ = add_san_move(g4, b_qh6, "Qh6+")
    nqh6, _ = add_san_move(nqh6, b_qh6, "Kf6")
    nqh6, _ = add_san_move(nqh6, b_qh6, "Qh4+")

    # Mainline 1.Bh6+!
    n, _ = add_san_move(g4, b, "Bh6+!", "1 point.")

    # Subvariation 1...Kh7 2.Bxf8#
    b_kh7 = b.copy()
    nkh7, _ = add_san_move(n, b_kh7, "Kh7")
    nkh7, _ = add_san_move(nkh7, b_kh7, "Bxf8#", "Checkmate!")

    n, _ = add_san_move(n, b, "Kf6")
    n, _ = add_san_move(n, b, "Qh4+!")
    n, _ = add_san_move(n, b, "Ke5")
    n, _ = add_san_move(n, b, "Qxd4+!", "1 point.")
    n, _ = add_san_move(n, b, "Kf5")
    n, _ = add_san_move(n, b, "Qf4#", "Checkmate!")
    exercises.append(g4)

    # Ex 18-5: E. Vasiukov -- H. Pfleger 1965
    h5 = {
        "Event": "Chapter 18: Exercise 18-5", "Site": "Hastings", "Date": "1965.??.??", "Round": "18.14",
        "White": "E. Vasiukov", "Black": "H. Pfleger", "Result": "1-0",
        "FEN": "r3r1kb/5p1p/p1q3pB/1p1bP3/4N2Q/5N1P/PP3PP1/3R2K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "18", "Section": "Exercises",
        "Topic": "Exercise 18-5 [*]"
    }
    g5 = create_game(h5, fen=h5["FEN"], comment="White to move and win [*]. 1 point.")
    b = g5.board()
    n, _ = add_san_move(g5, b, "Rxd5!", "1 point. Eliminating the key defender; Black resigned.")
    n, _ = add_san_move(n, b, "Qxd5")
    n, _ = add_san_move(n, b, "Nf6+!")
    n, _ = add_san_move(n, b, "Bxf6")
    n, _ = add_san_move(n, b, "Qxf6!")
    n, _ = add_san_move(n, b, "Qd1+")
    n, _ = add_san_move(n, b, "Kh2", "Mate on g7 cannot be prevented.")
    exercises.append(g5)

    # Ex 18-6: S. Winawer -- M. Chigorin 1882
    h6 = {
        "Event": "Chapter 18: Exercise 18-6", "Site": "Warsaw", "Date": "1882.??.??", "Round": "18.15",
        "White": "S. Winawer", "Black": "M. Chigorin", "Result": "0-1",
        "FEN": "r5k1/pppb1rpp/3p4/3P3q/3QN3/5P2/PB3P1P/R5RK b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "18", "Section": "Exercises",
        "Topic": "Exercise 18-6 [*]"
    }
    g6 = create_game(h6, fen=h6["FEN"], comment="Black to move and win [*]. 1 point.")
    b = g6.board()
    n, _ = add_san_move(g6, b, "Qxf3+!")
    n, _ = add_san_move(n, b, "Rg2")
    n, _ = add_san_move(n, b, "Bh3!")
    n, _ = add_san_move(n, b, "Rg1")
    n, _ = add_san_move(n, b, "Re8!", "1 point.")

    # Sideline 4.Ng3
    b_ng3 = b.copy()
    nng3, _ = add_san_move(n, b_ng3, "Ng3")
    nng3, _ = add_san_move(nng3, b_ng3, "Bxg2+")
    nng3, _ = add_san_move(nng3, b_ng3, "Rxg2")
    nng3, _ = add_san_move(nng3, b_ng3, "Re1+")

    # Sideline 4.Qe3
    b_qe3 = b.copy()
    nqe3, _ = add_san_move(n, b_qe3, "Qe3")
    nqe3, _ = add_san_move(nqe3, b_qe3, "Bxg2+")
    nqe3, _ = add_san_move(nqe3, b_qe3, "Rxg2")
    nqe3, _ = add_san_move(nqe3, b_qe3, "Qxe4")

    # Mainline 4.Qc3
    n, _ = add_san_move(n, b, "Qc3")
    n, _ = add_san_move(n, b, "Bxg2+")
    n, _ = add_san_move(n, b, "Rxg2")
    n, _ = add_san_move(n, b, "Rxe4", "Black wins decisive material.")
    exercises.append(g6)

    # Ex 18-7: Pavelchak -- N.N. 1951
    h7 = {
        "Event": "Chapter 18: Exercise 18-7", "Site": "Berlin", "Date": "1951.??.??", "Round": "18.16",
        "White": "Pavelchak", "Black": "N.N.", "Result": "1-0",
        "FEN": "1q4r1/p5pk/1p2r2p/3pNp1P/P2P4/1P4Q1/2P5/K5R1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "18", "Section": "Exercises",
        "Topic": "Exercise 18-7 [*]"
    }
    g7 = create_game(h7, fen=h7["FEN"], comment="White to move and win [*]. 1 point.")
    b = g7.board()
    n, _ = add_san_move(g7, b, "Qg6+!", "Queen sacrifice.")
    n, _ = add_san_move(n, b, "Rxg6")
    n, _ = add_san_move(n, b, "hxg6+!")
    n, _ = add_san_move(n, b, "Kh8")
    n, _ = add_san_move(n, b, "Nf7#", "1 point. Checkmate!")
    exercises.append(g7)

    # Ex 18-8: H. Rinck 1904
    h8 = {
        "Event": "Chapter 18: Exercise 18-8", "Site": "Quality Chess", "Date": "1904.??.??", "Round": "18.17",
        "White": "H. Rinck", "Black": "Exercise 18-8", "Result": "1/2-1/2",
        "FEN": "8/5k2/4N3/8/8/2p2p1p/7P/7K w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "18", "Section": "Exercises",
        "Topic": "Exercise 18-8 [***]"
    }
    g8 = create_game(h8, fen=h8["FEN"], comment="White to move and draw [***]. Maximum 3 points.")
    b = g8.board()
    n, _ = add_san_move(g8, b, "Ng5+!", "1 point.")
    n, _ = add_san_move(n, b, "Kf6")

    # Refutation 2.Ne4+? Ke5 3.Nxc3 f2-+
    b_ne4 = b.copy()
    nne4, _ = add_san_move(n, b_ne4, "Ne4+?")
    nne4, _ = add_san_move(nne4, b_ne4, "Ke5")
    nne4, _ = add_san_move(nne4, b_ne4, "Nxc3")
    nne4, _ = add_san_move(nne4, b_ne4, "f2")

    # Mainline 2.Nxf3! c2 3.Ng1!
    n, _ = add_san_move(n, b, "Nxf3!", "1 point.")
    n, _ = add_san_move(n, b, "c2")
    n, _ = add_san_move(n, b, "Ng1!", "1 point. White stops the pawn via Ne2 if Black does not promote.")
    n, _ = add_san_move(n, b, "c1=Q", "Stalemate.")
    exercises.append(g8)

    # Ex 18-9: A. Selesniev 1927
    h9 = {
        "Event": "Chapter 18: Exercise 18-9", "Site": "Quality Chess", "Date": "1927.??.??", "Round": "18.18",
        "White": "A. Selesniev", "Black": "Exercise 18-9", "Result": "1-0",
        "FEN": "8/8/8/p2Pkp2/2K5/8/8/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "18", "Section": "Exercises",
        "Topic": "Exercise 18-9 [***]"
    }
    g9 = create_game(h9, fen=h9["FEN"], comment="White to move and win [***]. Maximum 3 points.")
    b = g9.board()
    n, _ = add_san_move(g9, b, "Kc5!", "1 point.")

    # Sideline 1...a4 2.d6 Ke6 3.Kc6 a3 4.d7 a2 5.d8=Q a1=Q 6.Qe8+ Kf6 7.Qh8++- (1 point)
    b_a4 = b.copy()
    na4, _ = add_san_move(n, b_a4, "a4")
    na4, _ = add_san_move(na4, b_a4, "d6")
    na4, _ = add_san_move(na4, b_a4, "Ke6")
    na4, _ = add_san_move(na4, b_a4, "Kc6")
    na4, _ = add_san_move(na4, b_a4, "a3")
    na4, _ = add_san_move(na4, b_a4, "d7")
    na4, _ = add_san_move(na4, b_a4, "a2")
    na4, _ = add_san_move(na4, b_a4, "d8=Q")
    na4, _ = add_san_move(na4, b_a4, "a1=Q")
    na4, _ = add_san_move(na4, b_a4, "Qe8+")
    na4, _ = add_san_move(na4, b_a4, "Kf6")
    na4, _ = add_san_move(na4, b_a4, "Qh8+")

    # Mainline 1...f4 2.d6!
    n, _ = add_san_move(n, b, "f4")
    n, _ = add_san_move(n, b, "d6!")

    # Sideline 2...Ke6 3.Kc6 f3 4.d7 f2 5.d8=Q f1=Q 6.Qe8+ Kf6 7.Qf8++-
    b_ke6 = b.copy()
    nke6, _ = add_san_move(n, b_ke6, "Ke6")
    nke6, _ = add_san_move(nke6, b_ke6, "Kc6")
    nke6, _ = add_san_move(nke6, b_ke6, "f3")
    nke6, _ = add_san_move(nke6, b_ke6, "d7")
    nke6, _ = add_san_move(nke6, b_ke6, "f2")
    nke6, _ = add_san_move(nke6, b_ke6, "d8=Q")
    nke6, _ = add_san_move(nke6, b_ke6, "f1=Q")
    nke6, _ = add_san_move(nke6, b_ke6, "Qe8+")
    nke6, _ = add_san_move(nke6, b_ke6, "Kf6")
    nke6, _ = add_san_move(nke6, b_ke6, "Qf8+")

    # Mainline 2...f3 3.d7 f2 4.d8=Q f1=Q 5.Qe8+ Kf4 6.Qf8+
    n, _ = add_san_move(n, b, "f3")
    n, _ = add_san_move(n, b, "d7")
    n, _ = add_san_move(n, b, "f2")
    n, _ = add_san_move(n, b, "d8=Q")
    n, _ = add_san_move(n, b, "f1=Q")
    n, _ = add_san_move(n, b, "Qe8+")
    n, _ = add_san_move(n, b, "Kf4")
    n, _ = add_san_move(n, b, "Qf8+!", "1 point. Skewering the king and queen.")
    exercises.append(g9)

    # Ex 18-10: Kruta -- Basl 1962
    h10 = {
        "Event": "Chapter 18: Exercise 18-10", "Site": "Prague", "Date": "1962.??.??", "Round": "18.19",
        "White": "Kruta", "Black": "Basl", "Result": "1-0",
        "FEN": "r1b1Q3/1p4pk/p3pr1p/8/P3pPB1/2b4R/1qP4P/6RK w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "18", "Section": "Exercises",
        "Topic": "Exercise 18-10 [**]"
    }
    g10 = create_game(h10, fen=h10["FEN"], comment="White to move and win [**]. Maximum 2 points.")
    b = g10.board()
    n, _ = add_san_move(g10, b, "Bf5+!")

    # Sideline 1...Rxf5 2.Rxh6+! gxh6 (2...Kxh6 3.Qg6#) 3.Qg8#
    b_rxf = b.copy()
    nrxf, _ = add_san_move(n, b_rxf, "Rxf5")
    nrxf, _ = add_san_move(nrxf, b_rxf, "Rxh6+!")
    b_kxh = b_rxf.copy()
    nkxh, _ = add_san_move(nrxf, b_kxh, "Kxh6")
    nkxh, _ = add_san_move(nkxh, b_kxh, "Qg6#")
    nrxf, _ = add_san_move(nrxf, b_rxf, "gxh6")
    nrxf, _ = add_san_move(nrxf, b_rxf, "Qg8#")

    # Mainline 1...exf5 2.Rxg7+!
    n, _ = add_san_move(n, b, "exf5")
    n, _ = add_san_move(n, b, "Rxg7+!")
    n, _ = add_san_move(n, b, "Kxg7")
    n, _ = add_san_move(n, b, "Rg3+!")
    n, _ = add_san_move(n, b, "Rg6")
    n, _ = add_san_move(n, b, "Rxg6+!")
    n, _ = add_san_move(n, b, "Kh7")
    n, _ = add_san_move(n, b, "Qg8#", "1 point. Checkmate!")
    exercises.append(g10)

    # Ex 18-11: Forintos -- Tomovic 1957
    h11 = {
        "Event": "Chapter 18: Exercise 18-11", "Site": "Budapest", "Date": "1957.??.??", "Round": "18.20",
        "White": "Forintos", "Black": "Tomovic", "Result": "1-0",
        "FEN": "7k/1p3p2/1p4pp/r3P3/PQ4P1/3B1b1K/1P5P/6q1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "18", "Section": "Exercises",
        "Topic": "Exercise 18-11 [**]"
    }
    g11 = create_game(h11, fen=h11["FEN"], comment="White to move and win [**]. Maximum 2 points.")
    b = g11.board()
    n, _ = add_san_move(g11, b, "Qf8+!")
    n, _ = add_san_move(n, b, "Kh7")

    # Refutation 2.Bxg6+? fxg6=
    b_bxg = b.copy()
    nbxg, _ = add_san_move(n, b_bxg, "Bxg6+?")
    nbxg, _ = add_san_move(nbxg, b_bxg, "fxg6")

    # Mainline 2.Qxf7+! Kh8 3.Qf8+! Kh7 4.Bxg6+!
    n, _ = add_san_move(n, b, "Qxf7+!", "1 point.")
    n, _ = add_san_move(n, b, "Kh8")
    n, _ = add_san_move(n, b, "Qf8+!")
    n, _ = add_san_move(n, b, "Kh7")
    n, _ = add_san_move(n, b, "Bxg6+!")
    n, _ = add_san_move(n, b, "Kxg6")
    n, _ = add_san_move(n, b, "Qg8#", "1 point. Checkmate!")
    exercises.append(g11)

    # Ex 18-12: A. Yusupov -- A. Suetin 1980
    h12 = {
        "Event": "Chapter 18: Exercise 18-12", "Site": "Moscow", "Date": "1980.??.??", "Round": "18.21",
        "White": "A. Yusupov", "Black": "A. Suetin", "Result": "1-0",
        "FEN": "1n1r1r1k/4qp1p/p3p1pb/2p1Pn2/2P3NN/2B3P1/P1Q2PBP/4R1K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "18", "Section": "Exercises",
        "Topic": "Exercise 18-12 [**]"
    }
    g12 = create_game(h12, fen=h12["FEN"], comment="White to move and win [**]. Maximum 2 points.")
    b = g12.board()
    n, _ = add_san_move(g12, b, "Nxf5!")
    n, _ = add_san_move(n, b, "gxf5")
    n, _ = add_san_move(n, b, "Nxh6!", "1 point.")

    # Sideline 2...Kg7 3.Bd2+-
    b_kg7 = b.copy()
    nkg7, _ = add_san_move(n, b_kg7, "Kg7")
    nkg7, _ = add_san_move(nkg7, b_kg7, "Bd2")

    # Mainline 2...Qg5 3.Nxf5!
    n, _ = add_san_move(n, b, "Qg5")
    n, _ = add_san_move(n, b, "Nxf5!", "1 point. Black resigned.")

    # Resignation refutation 3...Qxf5 4.Qxf5 exf5 5.e6+ Kg8 6.e7+-
    b_qxf5 = b.copy()
    nqxf, _ = add_san_move(n, b_qxf5, "Qxf5")
    nqxf, _ = add_san_move(nqxf, b_qxf5, "Qxf5")
    nqxf, _ = add_san_move(nqxf, b_qxf5, "exf5")
    nqxf, _ = add_san_move(nqxf, b_qxf5, "e6+")
    nqxf, _ = add_san_move(nqxf, b_qxf5, "Kg8")
    nqxf, _ = add_san_move(nqxf, b_qxf5, "e7")
    exercises.append(g12)

    return exercises


def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    pgn_mod_dir = os.path.join(base_dir, "PGN Database", "yusupov_fundamentals_1", "modules")
    pgn_root_dir = os.path.join(base_dir, "PGN Database", "yusupov_fundamentals_1")
    ch_dir = os.path.join(base_dir, "chapters", "yusupov_fundamentals_1", "Chapter18_Forced_variations")
    os.makedirs(pgn_mod_dir, exist_ok=True)
    os.makedirs(ch_dir, exist_ok=True)

    print("Building Chapter 18 Theory PGN...")
    theory_games = build_ch18_theory()
    save_pgn_file(theory_games, os.path.join(pgn_mod_dir, "Chapter18_Theory.pgn"))

    print("Building Chapter 18 Book Exercises PGN...")
    book_exercises = build_ch18_book_exercises()
    save_pgn_file(book_exercises, os.path.join(pgn_mod_dir, "Chapter18_Book_Exercises.pgn"))

    print("Processing Chapter 18 Lichess Exercises PGN...")
    lic_json = os.path.join(ch_dir, "lichess_exercises.json")
    lichess_games = process_lichess_exercises(
        lic_json,
        chapter_num=18,
        chapter_title="Forced Variations"
    )
    save_pgn_file(lichess_games, os.path.join(pgn_mod_dir, "Chapter18_Lichess_Exercises.pgn"))

    print("Building combined Chapter 18 PGN...")
    all_games = theory_games + book_exercises + lichess_games
    master_pgn = os.path.join(pgn_root_dir, "Chapter18_Forced_variations.pgn")
    ch_pgn = os.path.join(ch_dir, "Chapter18_Forced_variations.pgn")
    save_pgn_file(all_games, master_pgn)
    save_pgn_file(all_games, ch_pgn)

    print(f"Chapter 18 PGN generation complete: {len(all_games)} total games/positions.")

if __name__ == "__main__":
    main()
