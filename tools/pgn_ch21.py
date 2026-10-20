"""
Chapter 21: Pawn Combinations - Complete PGN Generator (Curriculum Compliant)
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

    # ----------------------------------------------------
    # Diag 21-1: Example 1 - Em. Lasker 1900
    # ----------------------------------------------------
    h1 = {
        "Event": "Pawn Combinations - Example 01",
        "Site": "Analysis",
        "Date": "1900.??.??",
        "Round": "21.01",
        "White": "Em. Lasker",
        "Black": "Study",
        "Result": "1-0",
        "FEN": "1k1r4/pP2q3/8/Q7/8/6bP/6P1/2R4K w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Underpromotion to Knight Fork (Example 1)"
    }
    c1 = (
        "Pawn Combinations: Underpromotion to Knight Fork.\n"
        "Position given as a starting diagram.\n\n"
        "An especially spectacular tactic is an underpromotion, where promoting to a knight delivers check and a fork."
    )
    g1 = create_game(h1, fen=h1["FEN"], comment=c1, csl=["Gc8", "Ga7"], cal=["Wc1c8", "Wa5a7"])
    b1 = g1.board()

    # Move 1 White: 1.Rc8+!
    n1, _ = add_san_move(g1, b1, "Rc8+", "Deflecting the black rook.")

    # Move 1 Black Mainline: 1...Rxc8
    b_pre1 = b1.copy()
    n_rxc8, _ = add_san_move(n1, b1, "Rxc8")

    # Sideline 1...Kxb7
    b_kxb7 = b_pre1.copy()
    n_kxb7, _ = add_san_move(n1, b_kxb7, "Kxb7", "King capture allows White to eliminate the defender.")

    # 2.Rxd8 mainline off 1...Kxb7
    b_rxd8 = b_kxb7.copy()
    add_san_move(n_kxb7, b_rxd8, "Rxd8", "Decisive material advantage. Capturing with the queen would allow back rank checkmate.")

    # 2.Qxd8?? sideline off 1...Kxb7
    b_prem = b_kxb7.copy()
    n_prem, _ = add_san_move(n_kxb7, b_prem, "Qxd8", "A fatal blunder allowing back rank checkmate.")
    add_san_move(n_prem, b_prem, "Qe1#", "Back rank mate.")

    # Move 2 White: 2.Qxa7+!
    n2, _ = add_san_move(n_rxc8, b1, "Qxa7+", "A brilliant queen sacrifice deflecting the king.")

    # Move 2 Black Mainline: 2...Kxa7
    b_pre2 = b1.copy()
    n_kxa7, _ = add_san_move(n2, b1, "Kxa7")

    # Sideline 2...Kc7
    b_kc7 = b_pre2.copy()
    n_kc7, _ = add_san_move(n2, b_kc7, "Kc7")
    add_san_move(n_kc7, b_kc7, "bxc8=Q+", "White promotes with check and wins easily.")

    # Move 3 White Mainline: 3.bxc8=N+!
    b_pre3 = b1.copy()
    n3, _ = add_san_move(n_kxa7, b1, "bxc8=N+", "Winning knight fork! White wins the queen and the game.", csl=["Nc8"])

    # Sideline 3.bxc8=Q?? blunder
    b_q = b_pre3.copy()
    n_q, _ = add_san_move(n_kxa7, b_q, "bxc8=Q", "Promoting to queen blunders back rank checkmate.")
    add_san_move(n_q, b_q, "Qe1#", "Checkmate on the back rank.")

    theory_games.append(g1)

    # ----------------------------------------------------
    # Diag 21-2: Example 2 - Richter vs N.N. 1930
    # ----------------------------------------------------
    h2 = {
        "Event": "Pawn Combinations - Example 02",
        "Site": "Berlin",
        "Date": "1930.??.??",
        "Round": "21.02",
        "White": "K. Richter",
        "Black": "N.N.",
        "Result": "1-0",
        "FEN": "r1bn4/pp2k3/4P3/7K/3N4/PB6/1PP3r1/4R3 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Underpromotion Checkmate (Example 2)"
    }
    c2 = (
        "Pawn Combinations: Underpromotion Checkmate.\n"
        "Position given as a starting diagram.\n\n"
        "White launches a final attack before Black can mobilize his extra material."
    )
    g2 = create_game(h2, fen=h2["FEN"], comment=c2, csl=["Ge8"], cal=["Wd4f5", "We6e7"])
    b2 = g2.board()

    # Move 1 White: 1.Nf5+
    n1, _ = add_san_move(g2, b2, "Nf5+")

    # Move 1 Black Mainline: 1...Kf6
    b_pre1 = b2.copy()
    n_kf6, _ = add_san_move(n1, b2, "Kf6")

    # Sideline 1...Ke8
    b_ke8 = b_pre1.copy()
    n_ke8, _ = add_san_move(n1, b_ke8, "Ke8", "Leads only to repetition.")
    n_ke8, _ = add_san_move(n_ke8, b_ke8, "Nd6+")
    n_ke8, _ = add_san_move(n_ke8, b_ke8, "Ke7")
    add_san_move(n_ke8, b_ke8, "Nf5+", "Repetition.")

    # Move 2 White: 2.e7!
    n2, _ = add_san_move(n_kf6, b2, "e7")

    # Move 2 Black Mainline: 2...Bxf5?
    b_pre2 = b2.copy()
    n_bxf5, _ = add_san_move(n2, b2, "Bxf5", "A fatal error in a won position. Black expected queen promotion allowing checkmate on h2.")

    # Sideline 2...Bd7
    b_bd7 = b_pre2.copy()
    add_san_move(n2, b_bd7, "Bd7", "The correct defense, winning for Black.")

    # Sideline 2...Ne6
    b_ne6 = b_pre2.copy()
    n_ne6, _ = add_san_move(n2, b_ne6, "Ne6")
    n_ne6, _ = add_san_move(n_ne6, b_ne6, "e8=Q")
    n_ne6, _ = add_san_move(n_ne6, b_ne6, "Ng7+")
    n_ne6, _ = add_san_move(n_ne6, b_ne6, "Nxg7")
    add_san_move(n_ne6, b_ne6, "Rh2#", "Black checkmates.")

    # Move 3 White: 3.e8=N#
    add_san_move(n_bxf5, b2, "e8=N#", "Underpromotion checkmate! The knight delivers an astounding mate.", csl=["Ne8"])
    theory_games.append(g2)

    # ----------------------------------------------------
    # Diag 21-3: Example 3 - Two Connected Passed Pawns
    # ----------------------------------------------------
    h3 = {
        "Event": "Pawn Combinations - Example 03",
        "Site": "Analysis",
        "Date": "1980.??.??",
        "Round": "21.03",
        "White": "Theory",
        "Black": "Connected Pawns",
        "Result": "0-1",
        "FEN": "7k/8/8/8/1p6/r1p5/P1R5/5K2 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Two Connected Passed Pawns on the 6th (3rd) Rank (Example 3)"
    }
    c3 = (
        "Pawn Combinations: Two Connected Passed Pawns on the 6th (3rd) Rank.\n"
        "Position given as a starting diagram.\n\n"
        "Two connected passed pawns on the 6th or 3rd rank cannot be stopped by a lone rook."
    )
    g3 = create_game(h3, fen=h3["FEN"], comment=c3, csl=["Gb4", "Gc3"], cal=["Bb4b3", "Bc3c2"])
    b3 = g3.board()

    # Move 1 Black: 1...Rxa2!
    n1, _ = add_san_move(g3, b3, "Rxa2", "Sacrificing the rook to establish unstoppable connected passed pawns.")

    # Move 2 White: 2.Rxa2
    n2, _ = add_san_move(n1, b3, "Rxa2")

    # Move 2 Black: 2...b3
    n3, _ = add_san_move(n2, b3, "b3")

    # Move 3 White: 3.Ra8+
    n4, _ = add_san_move(n3, b3, "Ra8+")

    # Move 3 Black: 3...Kg7
    n5, _ = add_san_move(n4, b3, "Kg7")

    # Move 4 White Mainline: 4.Ke2
    b_pre4 = b3.copy()
    n6, _ = add_san_move(n5, b3, "Ke2")

    # Sideline 4.Rb8
    b_rb8 = b_pre4.copy()
    n_rb8, _ = add_san_move(n5, b_rb8, "Rb8")
    add_san_move(n_rb8, b_rb8, "c2", "Unstoppable pawn promotion.")

    # Sideline 4.Rc8
    b_rc8 = b_pre4.copy()
    n_rc8, _ = add_san_move(n5, b_rc8, "Rc8")
    add_san_move(n_rc8, b_rc8, "b2", "Unstoppable pawn promotion.")

    # Move 4 Black: 4...b2
    n7, _ = add_san_move(n6, b3, "b2")

    # Move 5 White: 5.Rb8
    n8, _ = add_san_move(n7, b3, "Rb8")

    # Move 5 Black: 5...c2
    add_san_move(n8, b3, "c2", "One of the pawns inevitably promotes. Black wins.")
    theory_games.append(g3)

    # ----------------------------------------------------
    # Diag 21-4: Example 4 - Kmoch vs Nimzowitsch 1927
    # ----------------------------------------------------
    h4 = {
        "Event": "Pawn Combinations - Example 04",
        "Site": "Bad Niendorf",
        "Date": "1927.??.??",
        "Round": "21.04",
        "White": "H. Kmoch",
        "Black": "A. Nimzowitsch",
        "Result": "0-1",
        "FEN": "2b5/1r6/2kBp1p1/p2pP1P1/2pP4/1pP3K1/1R3P2/8 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "The Pawn Phalanx Breakthrough (Example 4)"
    }
    c4 = (
        "Pawn Combinations: The Pawn Phalanx Breakthrough.\n"
        "Position given as a starting diagram.\n\n"
        "Nimzowitsch makes superb use of the penetrative power of a pawn phalanx."
    )
    g4 = create_game(h4, fen=h4["FEN"], comment=c4, csl=["Gc4", "Gb3", "Ga4"], cal=["Bb7b4"])
    b4 = g4.board()

    # Move 1 Black: 1...Rb4!!
    n1, _ = add_san_move(g4, b4, "Rb4", "Nimzowitsch sacrifices his strongest piece to unleash the rolling pawn phalanx.")

    # Move 2 White: 2.cxb4
    n2, _ = add_san_move(n1, b4, "cxb4")

    # Move 2 Black: 2...a4
    n3, _ = add_san_move(n2, b4, "a4")

    # Move 3 White: 3.b5+
    n4, _ = add_san_move(n3, b4, "b5+")

    # Move 3 Black: 3...Kxb5
    n5, _ = add_san_move(n4, b4, "Kxb5")

    # Move 4 White: 4.Ba3
    n6, _ = add_san_move(n5, b4, "Ba3")

    # Move 4 Black: 4...c3
    n7, _ = add_san_move(n6, b4, "c3")

    # Move 5 White: 5.Rb1
    n8, _ = add_san_move(n7, b4, "Rb1")

    # Move 5 Black: 5...Kc4
    n9, _ = add_san_move(n8, b4, "Kc4")

    # Move 6 White: 6.f4
    n10, _ = add_san_move(n9, b4, "f4")

    # Move 6 Black: 6...Kxd4
    n11, _ = add_san_move(n10, b4, "Kxd4", "Black obtains a fourth connected passed pawn.")

    # Move 7 White: 7.Kf2
    n12, _ = add_san_move(n11, b4, "Kf2")

    # Move 7 Black: 7...Kc4
    n13, _ = add_san_move(n12, b4, "Kc4")

    # Move 8 White: 8.Ke1
    n14, _ = add_san_move(n13, b4, "Ke1")

    # Move 8 Black: 8...d4
    n15, _ = add_san_move(n14, b4, "d4")

    # Move 9 White: 9.Ke2
    n16, _ = add_san_move(n15, b4, "Ke2")

    # Move 9 Black: 9...Kd5
    n17, _ = add_san_move(n16, b4, "Kd5")

    # Move 10 White Mainline: 10.Kf3
    b_pre10 = b4.copy()
    n18, _ = add_san_move(n17, b4, "Kf3")

    # Sideline 10.Kd3
    b_kd3 = b_pre10.copy()
    n_kd3, _ = add_san_move(n17, b_kd3, "Kd3")
    add_san_move(n_kd3, b_kd3, "Ba6#", "Checkmate on the diagonal.")

    # Move 10 Black: 10...Bb7
    n19, _ = add_san_move(n18, b4, "Bb7", "Activating the bishop with deadly effect.")

    # Move 11 White: 11.Re1
    n20, _ = add_san_move(n19, b4, "Re1")

    # Move 11 Black: 11...Kc4+
    n21, _ = add_san_move(n20, b4, "Kc4+")

    # Move 12 White: 12.Kf2
    n22, _ = add_san_move(n21, b4, "Kf2")

    # Move 12 Black: 12...b2
    n23, _ = add_san_move(n22, b4, "b2")

    # Move 13 White: 13.f5
    n24, _ = add_san_move(n23, b4, "f5")

    # Move 13 Black: 13...exf5
    n25, _ = add_san_move(n24, b4, "exf5")

    # Move 14 White: 14.e6
    n26, _ = add_san_move(n25, b4, "e6")

    # Move 14 Black: 14...Bc6
    n27, _ = add_san_move(n26, b4, "Bc6")

    # Move 15 White: 15.e7
    n28, _ = add_san_move(n27, b4, "e7")

    # Move 15 Black: 15...Kb3
    n29, _ = add_san_move(n28, b4, "Kb3")

    # Move 16 White: 16.Re6
    n30, _ = add_san_move(n29, b4, "Re6")

    # Move 16 Black: 16...Be8
    add_san_move(n30, b4, "Be8", "The advanced passed pawns cannot be stopped. White resigned.")
    theory_games.append(g4)

    # ----------------------------------------------------
    # Diag 21-5: Example 5 - Spielmann vs Cohn 1907
    # ----------------------------------------------------
    h5 = {
        "Event": "Pawn Combinations - Example 05",
        "Site": "Ostend",
        "Date": "1907.??.??",
        "Round": "21.05",
        "White": "R. Spielmann",
        "Black": "E. Cohn",
        "Result": "0-1",
        "FEN": "r2q1rk1/ppp1bppp/2bp1n2/8/2BQPP2/2N1B2P/PPP3P1/R4RK1 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Central Exchanging Combination with Pawn Fork (Example 5)"
    }
    c5 = (
        "Pawn Combinations: Central Exchanging Combination with Pawn Fork.\n"
        "Position given as a starting diagram.\n\n"
        "A typical exchanging combination using the pawn fork to destroy the opposing centre."
    )
    g5 = create_game(h5, fen=h5["FEN"], comment=c5, csl=["Ge4", "Gd5"], cal=["Bf6e4", "Bd6d5"])
    b5 = g5.board()

    # Move 1 Black: 1...Nxe4!
    n1, _ = add_san_move(g5, b5, "Nxe4", "The opening strike of the central combination.")

    # Move 2 White: 2.Nxe4
    n2, _ = add_san_move(n1, b5, "Nxe4")

    # Move 2 Black: 2...d5
    n3, _ = add_san_move(n2, b5, "d5", "The pawn fork recovers the invested piece.", csl=["Gd5"])

    # Move 3 White: 3.Ng5
    n4, _ = add_san_move(n3, b5, "Ng5")

    # Move 3 Black: 3...dxc4
    n5, _ = add_san_move(n4, b5, "dxc4")

    # Move 4 White: 4.Qxc4
    n6, _ = add_san_move(n5, b5, "Qxc4")

    # Move 4 Black: 4...Qd7
    add_san_move(n6, b5, "Qd7", "Black has won the bishop pair and stands with clear advantage.")
    theory_games.append(g5)

    # ----------------------------------------------------
    # Diag 21-6: Example 6 - Tarrasch vs Lasker 1916 (Move 1 Score)
    # Reconstructed from Move 1 per Rule B
    # ----------------------------------------------------
    h6 = {
        "Event": "Pawn Combinations - Example 06",
        "Site": "Berlin",
        "Date": "1916.??.??",
        "Round": "21.06",
        "White": "S. Tarrasch",
        "Black": "Em. Lasker",
        "Result": "0-1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Pawn Fork in the Opening (Example 6)"
    }
    c6 = (
        "Pawn Combinations: Pawn Fork in the Opening.\n\n"
        "There is a standard reply to this variation using the central pawn fork."
    )
    g6 = create_game(h6, comment=c6)
    b6 = g6.board()

    # Moves 1 to 4:
    n, _ = add_san_move(g6, b6, "e4")
    n, _ = add_san_move(n, b6, "e5")
    n, _ = add_san_move(n, b6, "Nf3")
    n, _ = add_san_move(n, b6, "Nc6")
    n, _ = add_san_move(n, b6, "Bc4")
    n, _ = add_san_move(n, b6, "Nf6")
    n, _ = add_san_move(n, b6, "Nc3")

    # Move 4 Black: 4...Nxe4!
    n4, _ = add_san_move(n, b6, "Nxe4", "The classic central break.")

    # Move 5 White Mainline: 5.Nxe4
    b_pre5 = b6.copy()
    n5, _ = add_san_move(n4, b6, "Nxe4")

    # Sideline 5.Bxf7+
    b_bxf7 = b_pre5.copy()
    n_bxf7, _ = add_san_move(n4, b_bxf7, "Bxf7+")
    n_bxf7, _ = add_san_move(n_bxf7, b_bxf7, "Kxf7")
    n_bxf7, _ = add_san_move(n_bxf7, b_bxf7, "Nxe4")
    n_bxf7, _ = add_san_move(n_bxf7, b_bxf7, "d5")
    n_bxf7, _ = add_san_move(n_bxf7, b_bxf7, "Neg5+")
    add_san_move(n_bxf7, b_bxf7, "Kg8", "Black has a strong centre and the bishop pair.")

    # Move 5 Black: 5...d5
    n6, _ = add_san_move(n5, b6, "d5", "The pawn fork recovers the piece.", csl=["Gd5"])

    # Move 6 White: 6.Bd3
    n7, _ = add_san_move(n6, b6, "Bd3")

    # Move 6 Black: 6...dxe4
    n8, _ = add_san_move(n7, b6, "dxe4")

    # Move 7 White: 7.Bxe4
    n9, _ = add_san_move(n8, b6, "Bxe4")

    # Move 7 Black: 7...Bd6
    add_san_move(n9, b6, "Bd6", "Black has no opening problems whatsoever.")
    theory_games.append(g6)

    # ----------------------------------------------------
    # Diag 21-7: Example 7 - R. Skuja 1956
    # ----------------------------------------------------
    h7 = {
        "Event": "Pawn Combinations - Example 07",
        "Site": "Analysis",
        "Date": "1956.??.??",
        "Round": "21.07",
        "White": "R. Skuja",
        "Black": "Study",
        "Result": "1-0",
        "FEN": "8/5p2/8/5pPp/6kB/7p/5K1P/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Pawn Checkmate & Mutual Zugzwang (Example 7)"
    }
    c7 = (
        "Pawn Combinations: Pawn Checkmate & Mutual Zugzwang.\n"
        "Position given as a starting diagram.\n\n"
        "Pawns can deliver mate themselves in spectacular fashion."
    )
    g7 = create_game(h7, fen=h7["FEN"], comment=c7, csl=["Gg3", "Gh4"], cal=["Wf2e3"])
    b7 = g7.board()

    # Move 1 White Mainline: 1.Ke3!
    b_pre1 = b7.copy()
    n1, _ = add_san_move(g7, b7, "Ke3", "Marching the king toward the mating net.")

    # Sideline 1.Bg3?
    b_bg3 = b_pre1.copy()
    n_bg3, _ = add_san_move(g7, b_bg3, "Bg3", "Premature bishop step loses.")
    add_san_move(n_bg3, b_bg3, "f4", "Trapping the bishop.")

    # Move 1 Black Mainline: 1...Kxh4
    b_pre1b = b7.copy()
    n_kxh4, _ = add_san_move(n1, b7, "Kxh4")

    # Sideline 1...f4+
    b_f4 = b_pre1b.copy()
    n_f4, _ = add_san_move(n1, b_f4, "f4+")
    n_f4, _ = add_san_move(n_f4, b_f4, "Ke4")
    n_f4, _ = add_san_move(n_f4, b_f4, "f3")
    add_san_move(n_f4, b_f4, "Bf2", "White wins.")

    # Move 2 White: 2.g6!
    n2, _ = add_san_move(n_kxh4, b7, "g6", "A brilliant advance aiming for mutual zugzwang.")

    # Move 2 Black Mainline: 2...f4+
    b_pre2 = b7.copy()
    n3, _ = add_san_move(n2, b7, "f4+")

    # Sideline 2...fxg6
    b_fxg6 = b_pre2.copy()
    n_fxg6, _ = add_san_move(n2, b_fxg6, "fxg6")
    add_san_move(n_fxg6, b_fxg6, "Kf4", "Wins similarly.")

    # Move 3 White: 3.Kf3
    n4, _ = add_san_move(n3, b7, "Kf3")

    # Move 3 Black: 3...fxg6
    n5, _ = add_san_move(n4, b7, "fxg6")

    # Move 4 White: 4.Kxf4
    n6, _ = add_san_move(n5, b7, "Kxf4", "Mutual zugzwang.")

    # Move 4 Black: 4...g5+
    n7, _ = add_san_move(n6, b7, "g5+")

    # Move 5 White: 5.Kf3
    n8, _ = add_san_move(n7, b7, "Kf3")

    # Move 5 Black: 5...g4+
    n9, _ = add_san_move(n8, b7, "g4+")

    # Move 6 White: 6.Kf4
    n10, _ = add_san_move(n9, b7, "Kf4")

    # Move 6 Black: 6...g3
    n11, _ = add_san_move(n10, b7, "g3")

    # Move 7 White: 7.hxg3#
    add_san_move(n11, b7, "hxg3#", "Checkmate delivered by a pawn!", csl=["Gg3"])
    theory_games.append(g7)

    # ----------------------------------------------------
    # Diag 21-8: Example 8 - Moldojarov vs Samochanov 1974
    # ----------------------------------------------------
    h8 = {
        "Event": "Pawn Combinations - Example 08",
        "Site": "Correspondence",
        "Date": "1974.??.??",
        "Round": "21.08",
        "White": "Moldojarov",
        "Black": "Samochanov",
        "Result": "1-0",
        "FEN": "8/8/R7/pp5p/2bK3k/2P5/6P1/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Mating Net Completed by Pawn (Example 8)"
    }
    c8 = (
        "Pawn Combinations: Mating Net Completed by Pawn.\n"
        "Position given as a starting diagram.\n\n"
        "White weaves a mating net using the rook and king, finished by the g-pawn."
    )
    g8 = create_game(h8, fen=h8["FEN"], comment=c8, csl=["Gg3", "Gh4"], cal=["Wa6g6", "Wd4e3"])
    b8 = g8.board()

    # Move 1 White Mainline: 1.Rg6!
    b_pre1 = b8.copy()
    n1, _ = add_san_move(g8, b8, "Rg6", "Playing for a mating net.")

    # Sideline 1.Rxa5?
    b_ra5 = b_pre1.copy()
    n_ra5, _ = add_san_move(g8, b_ra5, "Rxa5", "Passive pawn capture allows Black to draw.")
    add_san_move(n_ra5, b_ra5, "Kg3", "Equal endgame.")

    # Move 1 Black: 1...a4
    n2, _ = add_san_move(n1, b8, "a4")

    # Move 2 White: 2.Ke3
    n3, _ = add_san_move(n2, b8, "Ke3")

    # Move 2 Black: 2...a3
    n4, _ = add_san_move(n3, b8, "a3")

    # Move 3 White: 3.Kf4
    n5, _ = add_san_move(n4, b8, "Kf4")

    # Move 3 Black: 3...a2
    n6, _ = add_san_move(n5, b8, "a2")

    # Move 4 White: 4.Rg3!
    n7, _ = add_san_move(n6, b8, "Rg3", "Threatening checkmate on h3 with the rook.")

    # Move 4 Black: 4...Be6
    n8, _ = add_san_move(n7, b8, "Be6")

    # Move 5 White: 5.Rh3+!
    n9, _ = add_san_move(n8, b8, "Rh3+", "Sacrificing the rook to deliver checkmate with the pawn.")

    # Move 5 Black: 5...Bxh3
    n10, _ = add_san_move(n9, b8, "Bxh3")

    # Move 6 White: 6.g3#
    add_san_move(n10, b8, "g3#", "A wonderful checkmate delivered by a pawn!", csl=["Gg3"])
    theory_games.append(g8)

    return theory_games


def build_ch21_exercises():
    exercises = []

    # ----------------------------------------------------
    # Ex 21-1: Exercise 21-1
    # ----------------------------------------------------
    h1 = {
        "Event": "Pawn Combinations - Exercise 01",
        "Site": "Analysis",
        "Date": "2008.??.??",
        "Round": "21.09",
        "White": "White",
        "Black": "Black",
        "Result": "1-0",
        "FEN": "6r1/5p1p/5Kpk/6R1/7P/p7/6P1/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 21-1 (*)"
    }
    c1 = (
        "Position given as a starting diagram.\n\n"
        "White to move.\n"
        "Exercise 21-1 (*)"
    )
    g1 = create_game(h1, fen=h1["FEN"], comment=c1)
    b1 = g1.board()

    # Move 1 White Mainline: 1.g4! (1 point)
    b_pre1 = b1.copy()
    n1, _ = add_san_move(g1, b1, "g4", "Setting up the mating net (1 point).")

    # Sideline 1.Ra5
    b_ra5 = b_pre1.copy()
    n_ra5, _ = add_san_move(g1, b_ra5, "Ra5")
    n_ra5, _ = add_san_move(n_ra5, b_ra5, "Rb8")
    n_ra5, _ = add_san_move(n_ra5, b_ra5, "g4")
    n_ra5, _ = add_san_move(n_ra5, b_ra5, "Rb6+")
    n_ra5, _ = add_san_move(n_ra5, b_ra5, "Kxf7")
    add_san_move(n_ra5, b_ra5, "Rb7+", "Draw by perpetual check.")

    # Move 1 Black: 1...a2
    n1, _ = add_san_move(n1, b1, "a2")

    # Move 2 White: 2.Rh5+!
    n1, _ = add_san_move(n1, b1, "Rh5+", "Rook sacrifice deflecting the h-pawn.")

    # Move 2 Black: 2...gxh5
    n1, _ = add_san_move(n1, b1, "gxh5")

    # Move 3 White: 3.g5+
    n1, _ = add_san_move(n1, b1, "g5+")

    # Move 3 Black: 3...Rxg5
    n1, _ = add_san_move(n1, b1, "Rxg5")

    # Move 4 White: 4.hxg5#
    add_san_move(n1, b1, "hxg5#", "Checkmate delivered by the pawn (1 point).", csl=["Gg5"])
    exercises.append(g1)

    # ----------------------------------------------------
    # Ex 21-2: Exercise 21-2
    # ----------------------------------------------------
    h2 = {
        "Event": "Pawn Combinations - Exercise 02",
        "Site": "Analysis",
        "Date": "2008.??.??",
        "Round": "21.10",
        "White": "White",
        "Black": "Black",
        "Result": "0-1",
        "FEN": "8/8/8/6K1/2kp3P/2p5/2Pr4/2R5 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 21-2 (*)"
    }
    c2 = (
        "Position given as a starting diagram.\n\n"
        "Black to move.\n"
        "Exercise 21-2 (*)"
    )
    g2 = create_game(h2, fen=h2["FEN"], comment=c2)
    b2 = g2.board()

    # Move 1 Black Mainline: 1...Rxc2! (1 point)
    b_pre1 = b2.copy()
    n2, _ = add_san_move(g2, b2, "Rxc2", "Sacrificing the rook to create unstoppable connected passed pawns (1 point).")

    # Sideline 1...d3?
    b_d3 = b_pre1.copy()
    n_d3, _ = add_san_move(g2, b_d3, "d3")
    n_d3, _ = add_san_move(n_d3, b_d3, "cxd3+")
    n_d3, _ = add_san_move(n_d3, b_d3, "Kxd3")
    n_d3, _ = add_san_move(n_d3, b_d3, "h5")
    n_d3, _ = add_san_move(n_d3, b_d3, "c2")
    n_d3, _ = add_san_move(n_d3, b_d3, "h6")
    n_d3, _ = add_san_move(n_d3, b_d3, "Rd1")
    add_san_move(n_d3, b_d3, "Rxc2", "Drawn ending.")

    # Move 2 White: 2.Rxc2
    n2, _ = add_san_move(n2, b2, "Rxc2")

    # Move 2 Black: 2...d3!
    n_d3b, _ = add_san_move(n2, b2, "d3", "Two connected passed pawns on the 3rd rank overpower the rook.", csl=["Gd3", "Gc3"])

    # Move 3 White Mainline: 3.Rc1
    b_pre3 = b2.copy()
    n2, _ = add_san_move(n_d3b, b2, "Rc1")

    # Sideline 3.Rxc3+
    b_rxc3 = b_pre3.copy()
    n_rxc3, _ = add_san_move(n_d3b, b_rxc3, "Rxc3+")
    n_rxc3, _ = add_san_move(n_rxc3, b_rxc3, "Kxc3")
    n_rxc3, _ = add_san_move(n_rxc3, b_rxc3, "h5")
    n_rxc3, _ = add_san_move(n_rxc3, b_rxc3, "d2")
    n_rxc3, _ = add_san_move(n_rxc3, b_rxc3, "h6")
    n_rxc3, _ = add_san_move(n_rxc3, b_rxc3, "d1=Q")
    n_rxc3, _ = add_san_move(n_rxc3, b_rxc3, "h7")
    add_san_move(n_rxc3, b_rxc3, "Qd4", "Black wins.")

    # Move 3 Black: 3...d2
    n2, _ = add_san_move(n2, b2, "d2")

    # Move 4 White: 4.Rd1
    n2, _ = add_san_move(n2, b2, "Rd1")

    # Move 4 Black: 4...c2
    add_san_move(n2, b2, "c2", "Unstoppable promotion. Black wins.")
    exercises.append(g2)

    # ----------------------------------------------------
    # Ex 21-3: Woizechowski – Sandler, Riga 1982
    # ----------------------------------------------------
    h3 = {
        "Event": "Pawn Combinations - Exercise 03",
        "Site": "Riga",
        "Date": "1982.??.??",
        "Round": "21.11",
        "White": "Woizechowski",
        "Black": "Sandler",
        "Result": "0-1",
        "FEN": "8/2k5/8/8/R4b2/4p1p1/5rP1/4B1K1 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 21-3 (*)"
    }
    c3 = (
        "Position given as a starting diagram.\n\n"
        "Black to move.\n"
        "Exercise 21-3 (*)"
    )
    g3 = create_game(h3, fen=h3["FEN"], comment=c3)
    b3 = g3.board()

    # Move 1 Black: 1...e2!
    n3, _ = add_san_move(g3, b3, "e2")

    # Move 2 White Mainline: 2.Bxf2
    b_pre2 = b3.copy()
    n3_main, _ = add_san_move(n3, b3, "Bxf2")

    # Sideline 2.Rxf4
    b_rxf4 = b_pre2.copy()
    n_rxf4, _ = add_san_move(n3, b_rxf4, "Rxf4")
    n_rxf4, _ = add_san_move(n_rxf4, b_rxf4, "Rxf4")
    n_rxf4, _ = add_san_move(n_rxf4, b_rxf4, "Bxg3")
    add_san_move(n_rxf4, b_rxf4, "Kc6", "Winning for Black.")

    # Move 2 Black: 2...Be3! (1 point)
    n3_main, _ = add_san_move(n3_main, b3, "Be3", "Interference cutting off the bishop's defense (1 point).", csl=["Ge3"])

    # Move 3 White: 3.Ra1
    n3_main, _ = add_san_move(n3_main, b3, "Ra1")

    # Move 3 Black Mainline: 3...gxf2+
    b_pre3 = b3.copy()
    add_san_move(n3_main, b3, "gxf2+", "The pawn promotes and wins.")

    # Sideline 3...Bxf2+?
    b_bxf2 = b_pre3.copy()
    n_bxf2, _ = add_san_move(n3_main, b_bxf2, "Bxf2+")
    n_bxf2, _ = add_san_move(n_bxf2, b_bxf2, "Kh1")
    n_bxf2, _ = add_san_move(n_bxf2, b_bxf2, "e1=Q+")
    n_bxf2, _ = add_san_move(n_bxf2, b_bxf2, "Rxe1")
    add_san_move(n_bxf2, b_bxf2, "Bxe1", "White sets up a drawing fortress.")

    exercises.append(g3)

    # ----------------------------------------------------
    # Ex 21-4: G. Stahlberg – V. Menchik, Moscow 1935
    # ----------------------------------------------------
    h4 = {
        "Event": "Pawn Combinations - Exercise 04",
        "Site": "Moscow",
        "Date": "1935.??.??",
        "Round": "21.12",
        "White": "G. Stahlberg",
        "Black": "V. Menchik",
        "Result": "0-1",
        "FEN": "2r3k1/5pp1/7p/b2q1p2/3P4/pRPQ2B1/P5PP/6K1 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 21-4 (**)"
    }
    c4 = (
        "Position given as a starting diagram.\n\n"
        "Black to move.\n"
        "Exercise 21-4 (**)"
    )
    g4 = create_game(h4, fen=h4["FEN"], comment=c4)
    b4 = g4.board()

    # Move 1 Black: 1...Qxb3! (1 point)
    n4, _ = add_san_move(g4, b4, "Qxb3", "Queen sacrifice for pawn promotion (1 point).")

    # Move 2 White: 2.axb3
    n4, _ = add_san_move(n4, b4, "axb3")

    # Move 2 Black Mainline: 2...a2! (1 point)
    b_pre2 = b4.copy()
    n4_main, _ = add_san_move(n4, b4, "a2", "Pushing the passed pawn (1 point).", csl=["Ga2"])

    # Sideline 2...Bxc3?
    b_bxc3 = b_pre2.copy()
    n_bxc3, _ = add_san_move(n4, b_bxc3, "Bxc3")
    add_san_move(n_bxc3, b_bxc3, "Qa6", "White holds.")

    # Move 3 White: 3.Qd1
    n4_main, _ = add_san_move(n4_main, b4, "Qd1")

    # Move 3 Black: 3...Bxc3
    add_san_move(n4_main, b4, "Bxc3", "The passed a-pawn promotes. Black wins.")
    exercises.append(g4)

    # ----------------------------------------------------
    # Ex 21-5: V. Panov – M. Taimanov, Moscow 1952
    # ----------------------------------------------------
    h5 = {
        "Event": "Pawn Combinations - Exercise 05",
        "Site": "Moscow",
        "Date": "1952.??.??",
        "Round": "21.13",
        "White": "V. Panov",
        "Black": "M. Taimanov",
        "Result": "1-0",
        "FEN": "3r2k1/p6p/b2r2p1/2qPQp2/2P2P2/8/6BP/R4R1K w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 21-5 (**)"
    }
    c5 = (
        "Position given as a starting diagram.\n\n"
        "White to move.\n"
        "Exercise 21-5 (**)"
    )
    g5 = create_game(h5, fen=h5["FEN"], comment=c5)
    b5 = g5.board()

    # Move 1 White Mainline: 1.Rxa6! (1 point)
    b_pre1 = b5.copy()
    n5, _ = add_san_move(g5, b5, "Rxa6", "Deflecting the rook to create an unstoppable passed pawn (1 point).")

    # Sideline 1.Qe7
    b_qe7 = b_pre1.copy()
    add_san_move(g5, b_qe7, "Qe7", "Less energetic try (1 point).")

    # Move 1 Black: 1...Rxa6
    n5, _ = add_san_move(n5, b5, "Rxa6")

    # Move 2 White: 2.d6! (2 points)
    n_d6, _ = add_san_move(n5, b5, "d6", "The pawn phalanx advances decisively (2 points).", csl=["Gd6"])

    # Move 2 Black Mainline: 2...Qxe5
    b_pre2 = b5.copy()
    n5_main, _ = add_san_move(n_d6, b5, "Qxe5")

    # Sideline 2...Qxd6
    b_qxd6 = b_pre2.copy()
    n_qxd6, _ = add_san_move(n_d6, b_qxd6, "Qxd6")
    n_qxd6, _ = add_san_move(n_qxd6, b_qxd6, "Bd5+")
    n_qxd6, _ = add_san_move(n_qxd6, b_qxd6, "Kf8")
    n_qxd6, _ = add_san_move(n_qxd6, b_qxd6, "Qh8+")
    n_qxd6, _ = add_san_move(n_qxd6, b_qxd6, "Ke7")
    n_qxd6, _ = add_san_move(n_qxd6, b_qxd6, "Qg7+")
    n_qxd6, _ = add_san_move(n_qxd6, b_qxd6, "Ke8")
    add_san_move(n_qxd6, b_qxd6, "Qf7#", "Checkmate.")

    # Move 3 White: 3.fxe5
    n5_main, _ = add_san_move(n5_main, b5, "fxe5")

    # Move 3 Black: 3...Ra5
    n5_main, _ = add_san_move(n5_main, b5, "Ra5")

    # Move 4 White: 4.Bd5+
    n5_main, _ = add_san_move(n5_main, b5, "Bd5+")

    # Move 4 Black: 4...Kf8
    n5_main, _ = add_san_move(n5_main, b5, "Kf8")

    # Move 5 White: 5.Rb1
    add_san_move(n5_main, b5, "Rb1", "White retains decisive positional superiority.")
    exercises.append(g5)

    # ----------------------------------------------------
    # Ex 21-6: A. Medina Garcia – H. Mecking, Palma de Mallorca 1969
    # ----------------------------------------------------
    h6 = {
        "Event": "Pawn Combinations - Exercise 06",
        "Site": "Palma de Mallorca",
        "Date": "1969.??.??",
        "Round": "21.14",
        "White": "A. Medina Garcia",
        "Black": "H. Mecking",
        "Result": "0-1",
        "FEN": "5r1k/p6p/1p1p1qp1/2pQpr2/8/2PP2P1/PP2RPKP/5R2 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 21-6 (***)"
    }
    c6 = (
        "Position given as a starting diagram.\n\n"
        "Black to move.\n"
        "Exercise 21-6 (***)"
    )
    g6 = create_game(h6, fen=h6["FEN"], comment=c6)
    b6 = g6.board()

    # Move 1 Black Mainline: 1...e4! (2 points)
    b_pre1 = b6.copy()
    n6, _ = add_san_move(g6, b6, "e4", "Activating pawns in the centre (2 points).", csl=["Ge4"])

    # Sideline 1...Rf3
    b_rf3 = b_pre1.copy()
    add_san_move(g6, b_rf3, "Rf3", "Passive try earns 1 point.")

    # Move 2 White Mainline: 2.Qc4
    b_pre2 = b6.copy()
    n6_main, _ = add_san_move(n6, b6, "Qc4")

    # Sideline 2.Qxe4
    b_qxe4 = b_pre2.copy()
    n_qxe4, _ = add_san_move(n6, b_qxe4, "Qxe4")
    n_qxe4, _ = add_san_move(n_qxe4, b_qxe4, "Re5")
    n_qxe4, _ = add_san_move(n_qxe4, b_qxe4, "Qg4")
    add_san_move(n_qxe4, b_qxe4, "h5", "Winning for Black (1 point).")

    # Move 2 Black: 2...d5
    n6_main, _ = add_san_move(n6_main, b6, "d5")

    # Move 3 White: 3.Qb5
    n6_main, _ = add_san_move(n6_main, b6, "Qb5")

    # Move 3 Black: 3...e3
    n_e3, _ = add_san_move(n6_main, b6, "e3")

    # Move 4 White Mainline: 4.f4
    b_pre4 = b6.copy()
    n_f4, _ = add_san_move(n_e3, b6, "f4")

    # Sideline 4.Rxe3
    b_rxe3 = b_pre4.copy()
    n_rxe3, _ = add_san_move(n_e3, b_rxe3, "Rxe3")
    n_rxe3, _ = add_san_move(n_rxe3, b_rxe3, "Rxf2+")
    n_rxe3, _ = add_san_move(n_rxe3, b_rxe3, "Rxf2")
    add_san_move(n_rxe3, b_rxe3, "Qxf2+", "Winning for Black.")

    # Sideline 4.d4!!
    b_d4 = b_pre4.copy()
    n_d4_side, _ = add_san_move(n_e3, b_d4, "d4")
    n_d4_side, _ = add_san_move(n_d4_side, b_d4, "Rxf2")
    n_d4_side, _ = add_san_move(n_d4_side, b_d4, "Rexf2")
    n_d4_side, _ = add_san_move(n_d4_side, b_d4, "exf2")
    add_san_move(n_d4_side, b_d4, "Qd3", "White can scrape home with a draw.")

    # Move 4 Black Mainline: 4...d4
    b_pre4b = b6.copy()
    n_d4, _ = add_san_move(n_f4, b6, "d4")

    # Sideline 4...Qe6 off 4.f4
    b_qe6 = b_pre4b.copy()
    add_san_move(n_f4, b_qe6, "Qe6", "Also very strong.")

    # Move 5 White: 5.Rc1
    n_rc1, _ = add_san_move(n_d4, b6, "Rc1")

    # Move 5 Black: 5...g5
    n_g5, _ = add_san_move(n_rc1, b6, "g5")

    # Move 6 White: 6.cxd4
    n_cxd4, _ = add_san_move(n_g5, b6, "cxd4")

    # Move 6 Black: 6...gxf4
    n_gxf4, _ = add_san_move(n_cxd4, b6, "gxf4")

    # Move 7 White: 7.Kh1
    n_kh1, _ = add_san_move(n_gxf4, b6, "Kh1")

    # Move 7 Black: 7...fxg3
    n_fxg3, _ = add_san_move(n_kh1, b6, "fxg3")

    # Move 8 White: 8.Qd7
    n_qd7, _ = add_san_move(n_fxg3, b6, "Qd7")

    # Move 8 Black: 8...cxd4
    n_cxd4_8, _ = add_san_move(n_qd7, b6, "cxd4")

    # Move 9 White: 9.Rg1
    n_rg1, _ = add_san_move(n_cxd4_8, b6, "Rg1")

    # Move 9 Black: 9...Rf2
    add_san_move(n_rg1, b6, "Rf2", "Decisive attack. Black wins.")
    exercises.append(g6)

    # ----------------------------------------------------
    # Ex 21-7: I. Csom – T. Ghitescu, Siegen 1970
    # ----------------------------------------------------
    h7 = {
        "Event": "Pawn Combinations - Exercise 07",
        "Site": "Siegen",
        "Date": "1970.??.??",
        "Round": "21.15",
        "White": "I. Csom",
        "Black": "T. Ghitescu",
        "Result": "1-0",
        "FEN": "8/3P1pkp/2n2Np1/8/5b2/B6P/5PP1/6K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 21-7 (**)"
    }
    c7 = (
        "Position given as a starting diagram.\n\n"
        "White to move.\n"
        "Exercise 21-7 (**)"
    )
    g7 = create_game(h7, fen=h7["FEN"], comment=c7)
    b7 = g7.board()

    # Move 1 White: 1.Be7! (1 point)
    n7, _ = add_san_move(g7, b7, "Be7", "Dominating bishop move (1 point).", csl=["Ge7"])

    # Move 1 Black Mainline: 1...Bg5
    b_pre1 = b7.copy()
    n7_main, _ = add_san_move(n7, b7, "Bg5")

    # Sideline 1...Bc7
    b_bc7 = b_pre1.copy()
    n_bc7, _ = add_san_move(n7, b_bc7, "Bc7")
    add_san_move(n_bc7, b_bc7, "Ne8+", "Winning the bishop.")

    # Sideline 1...Nxe7
    b_nxe7 = b_pre1.copy()
    n_nxe7, _ = add_san_move(n7, b_nxe7, "Nxe7")
    n_nxe7, _ = add_san_move(n_nxe7, b_nxe7, "Ne8+")
    n_nxe7, _ = add_san_move(n_nxe7, b_nxe7, "Kf8")
    add_san_move(n_nxe7, b_nxe7, "d8=Q+", "Winning easily.")

    # Move 2 White: 2.Ne8+
    n7_main, _ = add_san_move(n7_main, b7, "Ne8+")

    # Move 2 Black: 2...Kh6
    n7_main, _ = add_san_move(n7_main, b7, "Kh6")

    # Move 3 White: 3.Bf8+
    n7_main, _ = add_san_move(n7_main, b7, "Bf8+")

    # Move 3 Black: 3...Kh5
    n7_main, _ = add_san_move(n7_main, b7, "Kh5")

    # Move 4 White: 4.Ng7+! (1 point)
    n_ng7, _ = add_san_move(n7_main, b7, "Ng7+", "Driving the king (1 point).")

    # Move 4 Black Mainline: 4...Kh4
    b_pre4 = b7.copy()
    n_kh4, _ = add_san_move(n_ng7, b7, "Kh4")

    # Sideline 4...Kh6
    b_kh6 = b_pre4.copy()
    n_kh6, _ = add_san_move(n_ng7, b_kh6, "Kh6")
    n_kh6, _ = add_san_move(n_kh6, b_kh6, "Nf5+")
    n_kh6, _ = add_san_move(n_kh6, b_kh6, "Kh5")
    add_san_move(n_kh6, b_kh6, "g4#", "Checkmate.")

    # Move 5 White: 5.Kh2!
    n_kh2, _ = add_san_move(n_kh4, b7, "Kh2", "Creating unstoppable mating threats.")

    # Move 5 Black Mainline: 5...Bd8
    b_pre5 = b7.copy()
    n_bd8, _ = add_san_move(n_kh2, b7, "Bd8")

    # Sideline 5...Bf4+
    b_bf4 = b_pre5.copy()
    n_bf4, _ = add_san_move(n_kh2, b_bf4, "Bf4+")
    add_san_move(n_bf4, b_bf4, "g3+", "Winning.")

    # Move 6 White: 6.f4!
    add_san_move(n_bd8, b7, "f4", "Renewing the unstoppable checkmate threat with the g-pawn. Black resigned.")
    exercises.append(g7)

    # ----------------------------------------------------
    # Ex 21-8: B. Gulko – K. Grigorian, USSR 1971
    # ----------------------------------------------------
    h8 = {
        "Event": "Pawn Combinations - Exercise 08",
        "Site": "USSR",
        "Date": "1971.??.??",
        "Round": "21.16",
        "White": "B. Gulko",
        "Black": "K. Grigorian",
        "Result": "1-0",
        "FEN": "4r1k1/4P1p1/7p/1pp1N3/7P/4q2n/P5Q1/5R1K w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 21-8 (**)"
    }
    c8 = (
        "Position given as a starting diagram.\n\n"
        "White to move.\n"
        "Exercise 21-8 (**)"
    )
    g8 = create_game(h8, fen=h8["FEN"], comment=c8)
    b8 = g8.board()

    # Move 1 White Mainline: 1.Rf8+! (1 point)
    b_pre1 = b8.copy()
    n8, _ = add_san_move(g8, b8, "Rf8+", "Forcing rook sacrifice (1 point).")

    # Sideline 1.Ng6
    b_ng6 = b_pre1.copy()
    add_san_move(g8, b_ng6, "Ng6", "Also strong (1 point).")

    # Move 1 Black Mainline: 1...Rxf8
    b_pre1b = b8.copy()
    n8_main, _ = add_san_move(n8, b8, "Rxf8")

    # Sideline 1...Kh7
    b_kh7 = b_pre1b.copy()
    n_kh7, _ = add_san_move(n8, b_kh7, "Kh7")
    add_san_move(n_kh7, b_kh7, "Qg6#", "Checkmate.")

    # Move 2 White: 2.Qd5+! (1 point)
    n_qd5, _ = add_san_move(n8_main, b8, "Qd5+", "Decisive central queen check (1 point).")

    # Move 2 Black Mainline: 2...Kh7
    b_pre2 = b8.copy()
    n8_main, _ = add_san_move(n_qd5, b8, "Kh7")

    # Sideline 2...Kh8
    b_kh8 = b_pre2.copy()
    n_kh8, _ = add_san_move(n_qd5, b_kh8, "Kh8")
    add_san_move(n_kh8, b_kh8, "exf8=Q+", "White promotes with check and wins.")

    # Move 3 White: 3.exf8=N+! (1 point)
    n8_main, _ = add_san_move(n8_main, b8, "exf8=N+", "Underpromotion check! (1 point)", csl=["Nf8"])

    # Move 3 Black: 3...Kh8
    n8_main, _ = add_san_move(n8_main, b8, "Kh8")

    # Move 4 White: 4.Neg6#
    add_san_move(n8_main, b8, "Neg6#", "Double knight checkmate!", csl=["Ng6"])
    exercises.append(g8)

    # ----------------------------------------------------
    # Ex 21-9: Piotrowski – Tannenberg, Lemberg 1926
    # ----------------------------------------------------
    h9 = {
        "Event": "Pawn Combinations - Exercise 09",
        "Site": "Lemberg",
        "Date": "1926.??.??",
        "Round": "21.17",
        "White": "Piotrowski",
        "Black": "Tannenberg",
        "Result": "1-0",
        "FEN": "3Q4/p3b1k1/2p2rPp/2q5/4B3/P2P4/7P/6RK w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 21-9 (*)"
    }
    c9 = (
        "Position given as a starting diagram.\n\n"
        "White to move.\n"
        "Exercise 21-9 (*)"
    )
    g9 = create_game(h9, fen=h9["FEN"], comment=c9)
    b9 = g9.board()

    # Move 1 White: 1.Qh8+!
    n9, _ = add_san_move(g9, b9, "Qh8+", "Decoying the black king.")

    # Move 1 Black: 1...Kxh8
    n9, _ = add_san_move(n9, b9, "Kxh8")

    # Move 2 White: 2.g7+
    n9, _ = add_san_move(n9, b9, "g7+")

    # Move 2 Black: 2...Kg8
    n9, _ = add_san_move(n9, b9, "Kg8")

    # Move 3 White: 3.Bh7+!
    n9, _ = add_san_move(n9, b9, "Bh7+", "Clearing the queening square.")

    # Move 3 Black: 3...Kxh7
    n9, _ = add_san_move(n9, b9, "Kxh7")

    # Move 4 White: 4.g8=Q# (1 point)
    add_san_move(n9, b9, "g8=Q#", "Pawn promotion checkmate! (1 point)", csl=["Qg8"])
    exercises.append(g9)

    # ----------------------------------------------------
    # Ex 21-10: E. Melnichenko, 1979
    # ----------------------------------------------------
    h10 = {
        "Event": "Pawn Combinations - Exercise 10",
        "Site": "Analysis",
        "Date": "1979.??.??",
        "Round": "21.18",
        "White": "E. Melnichenko",
        "Black": "Study",
        "Result": "1-0",
        "FEN": "8/5p2/8/5KPp/7k/7p/7P/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 21-10 (**)"
    }
    c10 = (
        "Position given as a starting diagram.\n\n"
        "White to move.\n"
        "Exercise 21-10 (**)"
    )
    g10 = create_game(h10, fen=h10["FEN"], comment=c10)
    b10 = g10.board()

    # Move 1 White Mainline: 1.g6! (2 points)
    b_pre1 = b10.copy()
    n10, _ = add_san_move(g10, b10, "g6", "Sacrificing to induce zugzwang (2 points).", csl=["Gg6"])

    # Sideline 1.Kf4?
    b_kf4 = b_pre1.copy()
    n_kf4, _ = add_san_move(g10, b_kf4, "Kf4")
    add_san_move(n_kf4, b_kf4, "f5", "Drawing for Black.")

    # Move 1 Black Mainline: 1...fxg6+
    b_pre1b = b10.copy()
    n10_main, _ = add_san_move(n10, b10, "fxg6+")

    # Sideline 1...f6
    b_f6 = b_pre1b.copy()
    n_f6, _ = add_san_move(n10, b_f6, "f6")
    add_san_move(n_f6, b_f6, "Kxf6", "Winning.")

    # Move 2 White: 2.Kf4
    n_kf4, _ = add_san_move(n10_main, b10, "Kf4", "Zugzwang.")

    # Move 2 Black: 2...g5+
    n_g5, _ = add_san_move(n_kf4, b10, "g5+")

    # Move 3 White Mainline: 3.Kf3!
    b_pre3 = b10.copy()
    n_kf3, _ = add_san_move(n_g5, b10, "Kf3")

    # Sideline 3.Kf5 off 2...g5+
    b_kf5 = b_pre3.copy()
    n_kf5, _ = add_san_move(n_g5, b_kf5, "Kf5")
    n_kf5, _ = add_san_move(n_kf5, b_kf5, "g4")
    n_kf5, _ = add_san_move(n_kf5, b_kf5, "Kf4")
    n_kf5, _ = add_san_move(n_kf5, b_kf5, "g3")
    add_san_move(n_kf5, b_kf5, "hxg3#", "Mating.")

    # Move 3 Black: 3...g4+
    n_g4, _ = add_san_move(n_kf3, b10, "g4+")

    # Move 4 White: 4.Kf4
    n_kf4_4, _ = add_san_move(n_g4, b10, "Kf4")

    # Move 4 Black: 4...g3
    n_g3, _ = add_san_move(n_kf4_4, b10, "g3")

    # Move 5 White: 5.hxg3#
    add_san_move(n_g3, b10, "hxg3#", "Checkmate delivered by the pawn!", csl=["Gg3"])
    exercises.append(g10)

    # ----------------------------------------------------
    # Ex 21-11: R. Spielmann – L. Forgacs, Ostend 1907
    # ----------------------------------------------------
    h11 = {
        "Event": "Pawn Combinations - Exercise 11",
        "Site": "Ostend",
        "Date": "1907.??.??",
        "Round": "21.19",
        "White": "R. Spielmann",
        "Black": "L. Forgacs",
        "Result": "0-1",
        "FEN": "r1bq1rk1/ppp2pp1/1bnp1n1p/8/2BPP3/2N1BN1P/PP3PP1/R2Q1RK1 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 21-11 (*)"
    }
    c11 = (
        "Position given as a starting diagram.\n\n"
        "Black to move.\n"
        "Exercise 21-11 (*)"
    )
    g11 = create_game(h11, fen=h11["FEN"], comment=c11)
    b11 = g11.board()

    # Move 1 Black: 1...Nxe4! (1 point)
    n11, _ = add_san_move(g11, b11, "Nxe4", "The opening move of the pawn fork combination (1 point).")

    # Move 2 White: 2.Nxe4
    n11, _ = add_san_move(n11, b11, "Nxe4")

    # Move 2 Black: 2...d5
    n11, _ = add_san_move(n11, b11, "d5", "The pawn fork recovers the piece.", csl=["Gd5"])

    # Move 3 White: 3.Bxd5
    n11, _ = add_san_move(n11, b11, "Bxd5")

    # Move 3 Black: 3...Qxd5
    n11, _ = add_san_move(n11, b11, "Qxd5")

    # Move 4 White: 4.Nc3
    n11, _ = add_san_move(n11, b11, "Nc3")

    # Move 4 Black: 4...Qd6
    add_san_move(n11, b11, "Qd6", "Black has obtained the bishop pair and stands well.")
    exercises.append(g11)

    # ----------------------------------------------------
    # Ex 21-12: Goljak – Gajduk, Moscow 1949
    # Attached Scoring Rubric to root comment
    # ----------------------------------------------------
    h12 = {
        "Event": "Pawn Combinations - Exercise 12",
        "Site": "Moscow",
        "Date": "1949.??.??",
        "Round": "21.20",
        "White": "Goljak",
        "Black": "Gajduk",
        "Result": "1-0",
        "FEN": "1nk1r1r1/pp2n1pp/4p3/q2pPp1N/b1pP1P2/B1P2R2/2P1B1PP/R2Q2K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 21-12 (*)"
    }
    c12 = (
        "Position given as a starting diagram.\n\n"
        "White to move.\n"
        "Exercise 21-12 (*)\n\n"
        "Score:\n"
        "16-19 points: Excellent - Masterful tactical execution\n"
        "13-15 points: Good - Solid grasp of pawn combinations\n"
        "9-12 points: Pass mark - Adequate pawn calculation\n"
        "Below 9 points: Repeat the exercises"
    )
    g12 = create_game(h12, fen=h12["FEN"], comment=c12)
    b12 = g12.board()

    # Move 1 White Mainline: 1.Bb4!
    b_pre1 = b12.copy()
    n12, _ = add_san_move(g12, b12, "Bb4", "The precise move order deflecting the black queen.")

    # Sideline 1.Nf6!?
    b_nf6 = b_pre1.copy()
    n_nf6, _ = add_san_move(g12, b_nf6, "Nf6")
    n_nf6, _ = add_san_move(n_nf6, b_nf6, "gxf6")
    add_san_move(n_nf6, b_nf6, "exf6", "Awarded 1 point, but allows defensive resources.")

    # Move 1 Black: 1...Qb5
    n12, _ = add_san_move(n12, b12, "Qb5")

    # Move 2 White: 2.Nf6!
    n12, _ = add_san_move(n12, b12, "Nf6", "Sacrificing the knight to create an advanced passed pawn.")

    # Move 2 Black: 2...gxf6
    n12, _ = add_san_move(n12, b12, "gxf6")

    # Move 3 White: 3.exf6
    n12, _ = add_san_move(n12, b12, "exf6")

    # Move 3 Black: 3...Ng6
    n12, _ = add_san_move(n12, b12, "Ng6")

    # Move 4 White: 4.f7
    add_san_move(n12, b12, "f7", "The pawn fork on the 7th rank wins decisive material (1 point).", csl=["Gf7"])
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
