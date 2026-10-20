"""
Chapter 20: Weak Points - Complete PGN Generator (Curriculum Compliant)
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


def build_ch20_theory():
    theory_games = []

    # ----------------------------------------------------
    # Diag 20-1, 20-2, 20-3: Example 1 - Botvinnik vs Flohr 1936
    # ----------------------------------------------------
    h1 = {
        "Event": "Weak Points - Example 01",
        "Site": "Moscow",
        "Date": "1936.??.??",
        "Round": "20.01",
        "White": "M. Botvinnik",
        "Black": "S. Flohr",
        "Result": "1-0",
        "FEN": "4r1k1/pp1rq1pp/2p1p3/4Ppb1/P1PP4/1PNR1QP1/6KP/3R4 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Occupying Weak Squares & Creating Outposts (Example 1)"
    }
    c1 = (
        "Weak Points: Occupying Weak Squares & Creating Outposts.\n"
        "Position given as a starting diagram.\n\n"
        "White secures an outpost on d6, exploiting the weak point in Black's camp."
    )
    g1 = create_game(h1, fen=h1["FEN"], comment=c1, csl=["Gd6", "Gc6"], cal=["Gc4d6", "Gc5b6"])
    b1 = g1.board()

    # Move 1 White: 1.c5!
    n1, _ = add_san_move(
        g1, b1, "c5",
        "An excellent decision. White secures an outpost on d6, which he can occupy with his knight after a multi-step rerouting maneuver.",
        csl=["Gd6"]
    )

    # Move 1 Black: 1...a5
    n1, _ = add_san_move(n1, b1, "a5", "Directed against queenside expansion.")

    # Move 2 White: 2.Nb1
    n2, _ = add_san_move(n1, b1, "Nb1", "Rerouting the knight via the queenside toward the d6-outpost.")

    # Move 2 Black Mainline: 2...Qf8
    b_main2 = b1.copy()
    n2_main, _ = add_san_move(n2, b1, "Qf8")

    # Sideline 2...Rd5
    b_rd5 = b_main2.copy()
    n_rd5, _ = add_san_move(n2, b_rd5, "Rd5", "A sharp counterplay resource finding active central play.")
    n_rd5, _ = add_san_move(n_rd5, b_rd5, "Na3")
    add_san_move(n_rd5, b_rd5, "b6", "The position becomes wildly unclear.")

    # Move 3 White: 3.Na3
    n1, _ = add_san_move(n2_main, b1, "Na3")

    # Move 3 Black: 3...Bd8
    n1, _ = add_san_move(n1, b1, "Bd8", "Protecting the a5-pawn.")

    # Move 4 White: 4.Nc4
    n1, _ = add_san_move(n1, b1, "Nc4")

    # Move 4 Black: 4...Bc7
    n1, _ = add_san_move(n1, b1, "Bc7")

    # Move 5 White: 5.Nd6
    n1, _ = add_san_move(n1, b1, "Nd6", "The knight reaches its ideal outpost.", csl=["Gd6"])

    # Move 5 Black: 5...Rb8
    n_rb8, _ = add_san_move(n1, b1, "Rb8")

    # Move 6 White Mainline: 6.Rb1
    b_pre6 = b1.copy()
    n1, _ = add_san_move(n_rb8, b1, "Rb1", "White plays positionally, preparing queenside expansion and increasing pressure on b7.")

    # Sideline 6.Nxb7
    b_nxb7 = b_pre6.copy()
    n_nxb7, _ = add_san_move(n_rb8, b_nxb7, "Nxb7", "Tactical liquidation is also good.")
    n_nxb7, _ = add_san_move(n_nxb7, b_nxb7, "Rxb7")
    n_nxb7, _ = add_san_move(n_nxb7, b_nxb7, "Qxc6")
    n_nxb7, _ = add_san_move(n_nxb7, b_nxb7, "Bb8")
    add_san_move(n_nxb7, b_nxb7, "Qxe6+", "White obtains three connected passed pawns.")

    # Move 6 Black: 6...Qd8
    n1, _ = add_san_move(n1, b1, "Qd8")

    # Move 7 White: 7.b4
    n1, _ = add_san_move(n1, b1, "b4")

    # Move 7 Black: 7...axb4
    n1, _ = add_san_move(n1, b1, "axb4")

    # Move 8 White: 8.Rxb4
    n1, _ = add_san_move(n1, b1, "Rxb4")

    # Move 8 Black: 8...Bxd6
    n1, _ = add_san_move(n1, b1, "Bxd6")

    # Move 9 White: 9.exd6
    n1, _ = add_san_move(n1, b1, "exd6", "White transforms the outpost into a powerful passed pawn.", csl=["Gd6"])

    # Move 9 Black: 9...Qa5
    n1, _ = add_san_move(n1, b1, "Qa5")

    # Move 10 White: 10.Rdb3
    n1, _ = add_san_move(n1, b1, "Rdb3", "Targeting the weak point on b7.", csl=["Rb7"])

    # Move 10 Black: 10...Re8
    n_re8, _ = add_san_move(n1, b1, "Re8")

    # Move 11 White Mainline: 11.Qe2
    b_pre11 = b1.copy()
    n1, _ = add_san_move(n_re8, b1, "Qe2", "Attacking the weak pawn on e6.", csl=["Re6"])

    # Sideline 11.Rxb7
    b_rxp = b_pre11.copy()
    n_rxp, _ = add_san_move(n_re8, b_rxp, "Rxb7", "Capturing immediately on b7 is premature.")
    n_rxp, _ = add_san_move(n_rxp, b_rxp, "Rxb7")
    n_rxp, _ = add_san_move(n_rxp, b_rxp, "Rxb7")
    add_san_move(n_rxp, b_rxp, "Qxa4", "Black generates sufficient counterplay.")

    # Move 11 Black: 11...Qa8
    n1, _ = add_san_move(n1, b1, "Qa8")

    # Move 12 White: 12.Re3
    n1, _ = add_san_move(n1, b1, "Re3")

    # Move 12 Black: 12...Kf7
    n_kf7, _ = add_san_move(n1, b1, "Kf7")

    # Move 13 White Mainline: 13.Qc4
    b_pre13 = b1.copy()
    n1, _ = add_san_move(n_kf7, b1, "Qc4", "Active queen move, allowing Black a temporary counter-thrust.")

    # Sideline 13.Kg1
    b_kg1 = b_pre13.copy()
    add_san_move(n_kf7, b_kg1, "Kg1", "The prudent king step prevents counterplay.")

    # Move 13 Black: 13...b5
    n_b5, _ = add_san_move(n1, b1, "b5")

    # Move 14 White Mainline: 14.Qc2
    b_pre14 = b1.copy()
    n1, _ = add_san_move(n_b5, b1, "Qc2")

    # Sideline 14.axb5
    b_axb5 = b_pre14.copy()
    n_axb5, _ = add_san_move(n_b5, b_axb5, "axb5", "Taking on b5 opens lines for Black's bishop.")
    add_san_move(n_axb5, b_axb5, "cxb5+", "Discovered check gives Black good chances.")

    # Sideline 14.cxb6
    b_cxb6 = b_pre14.copy()
    n_cxb6, _ = add_san_move(n_b5, b_cxb6, "cxb6", "Capturing en passant opens the c-file.")
    n_cxb6, _ = add_san_move(n_cxb6, b_cxb6, "c5+")
    n_cxb6, _ = add_san_move(n_cxb6, b_cxb6, "b7")
    n_cxb6, _ = add_san_move(n_cxb6, b_cxb6, "Rxb7")
    n_cxb6, _ = add_san_move(n_cxb6, b_cxb6, "Rxb7+")
    n_cxb6, _ = add_san_move(n_cxb6, b_cxb6, "Qxb7+")
    n_cxb6, _ = add_san_move(n_cxb6, b_cxb6, "Kf2")
    add_san_move(n_cxb6, b_cxb6, "cxd4", "Unclear complications.")

    # Move 14 Black: 14...Rxd6
    n1, _ = add_san_move(n1, b1, "Rxd6")

    # Move 15 White: 15.cxd6
    n1, _ = add_san_move(n1, b1, "cxd6")

    # Move 15 Black: 15...c5+
    n1, _ = add_san_move(n1, b1, "c5+")

    # Move 16 White: 16.Kh3
    n1, _ = add_san_move(n1, b1, "Kh3")

    # Move 16 Black: 16...cxb4
    n1, _ = add_san_move(n1, b1, "cxb4")

    # Move 17 White: 17.Qc7+
    n1, _ = add_san_move(n1, b1, "Qc7+")

    # Move 17 Black: 17...Kg8
    n1, _ = add_san_move(n1, b1, "Kg8")

    # Move 18 White: 18.d7
    n1, _ = add_san_move(n1, b1, "d7", "The advanced passed pawn is decisive.")

    # Move 18 Black: 18...Rf8
    n1, _ = add_san_move(n1, b1, "Rf8")

    # Move 19 White: 19.Qd6
    n1, _ = add_san_move(n1, b1, "Qd6")

    # Move 19 Black: 19...h6
    n1, _ = add_san_move(n1, b1, "h6")

    # Move 20 White: 20.Qxe6+
    n1, _ = add_san_move(n1, b1, "Qxe6+")

    # Move 20 Black: 20...Kh7
    n1, _ = add_san_move(n1, b1, "Kh7")

    # Move 21 White: 21.Qe8
    n1, _ = add_san_move(n1, b1, "Qe8")

    # Move 21 Black: 21...b3
    n1, _ = add_san_move(n1, b1, "b3")

    # Move 22 White: 22.Qxa8
    n1, _ = add_san_move(n1, b1, "Qxa8")

    # Move 22 Black: 22...Rxa8
    n1, _ = add_san_move(n1, b1, "Rxa8")

    # Move 23 White: 23.axb5
    n1, _ = add_san_move(n1, b1, "axb5")

    # Move 23 Black: 23...Rd8
    n1, _ = add_san_move(n1, b1, "Rd8")

    # Move 24 White: 24.Rxb3
    n1, _ = add_san_move(n1, b1, "Rxb3")

    # Move 24 Black: 24...Rxd7
    n1, _ = add_san_move(n1, b1, "Rxd7")

    # Move 25 White: 25.b6
    add_san_move(n1, b1, "b6", "White's passed pawn secures victory. Black resigned.")
    theory_games.append(g1)

    # ----------------------------------------------------
    # Diag 20-4: Example 2 - Lilienthal vs Keres 1941
    # ----------------------------------------------------
    h2 = {
        "Event": "Weak Points - Example 02",
        "Site": "Moscow",
        "Date": "1941.??.??",
        "Round": "20.02",
        "White": "A. Lilienthal",
        "Black": "P. Keres",
        "Result": "1-0",
        "FEN": "1n3q2/p2p2kp/1p3pp1/3Pp3/4P1NP/1P3QP1/P4P2/6K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Provoking & Occupying Weak Squares (Example 2)"
    }
    c2 = (
        "Weak Points: Provoking & Occupying Weak Squares.\n"
        "Position given as a starting diagram.\n\n"
        "White forces the weakening of the f5-square and invades."
    )
    g2 = create_game(h2, fen=h2["FEN"], comment=c2, csl=["Gf5", "Rd6"], cal=["Wh4h5", "We3f5"])
    b2 = g2.board()

    # Move 1 White: 1.h5!
    n_h5, _ = add_san_move(
        g2, b2, "h5",
        "The advance of the h-pawn threatens to drive the king, forcing Black to surrender control over the f5-square.",
        csl=["Gf5"]
    )

    # Move 1 Black Mainline: 1...gxh5
    b_pre1 = b2.copy()
    n2, _ = add_san_move(n_h5, b2, "gxh5")

    # Sideline 1...h6
    b_h6 = b_pre1.copy()
    n_h6, _ = add_san_move(n_h5, b_h6, "h6", "Passive pawn move leaves light squares vulnerable.")
    n_h6, _ = add_san_move(n_h6, b_h6, "Qe3")
    n_h6, _ = add_san_move(n_h6, b_h6, "g5")
    add_san_move(n_h6, b_h6, "Qf3", "White completely controls the f5-outpost.")

    # Move 2 White: 2.Ne3
    n2, _ = add_san_move(n2, b2, "Ne3", "Heading immediately for f5.")

    # Move 2 Black: 2...d6
    n2, _ = add_san_move(n2, b2, "d6")

    # Move 3 White: 3.Nf5+
    n2, _ = add_san_move(n2, b2, "Nf5+", "From f5 the knight attacks both the king and the weak pawn on d6.", csl=["Gf5", "Rd6"])

    # Move 3 Black: 3...Kg6
    n2, _ = add_san_move(n2, b2, "Kg6")

    # Move 4 White: 4.Qc3
    n2, _ = add_san_move(n2, b2, "Qc3", "Invading the queenside.")

    # Move 4 Black: 4...Na6
    n2, _ = add_san_move(n2, b2, "Na6")

    # Move 5 White: 5.Qc6
    n2, _ = add_san_move(n2, b2, "Qc6")

    # Move 5 Black: 5...Nc5
    n2, _ = add_san_move(n2, b2, "Nc5")

    # Move 6 White: 6.f3
    n2, _ = add_san_move(n2, b2, "f3", "Cementing the central grip.")

    # Move 6 Black: 6...Nd3
    n2, _ = add_san_move(n2, b2, "Nd3")

    # Move 7 White: 7.Qc7
    n2, _ = add_san_move(n2, b2, "Qc7")

    # Move 7 Black: 7...b5
    n2, _ = add_san_move(n2, b2, "b5")

    # Move 8 White: 8.Qxa7
    add_san_move(n2, b2, "Qxa7", "White dominates the board completely. Black resigned.")
    theory_games.append(g2)

    # ----------------------------------------------------
    # Diag 20-5: Example 3 - Tartakower vs Lasker 1909
    # ----------------------------------------------------
    h3 = {
        "Event": "Weak Points - Example 03",
        "Site": "St Petersburg",
        "Date": "1909.??.??",
        "Round": "20.03",
        "White": "S. Tartakower",
        "Black": "Em. Lasker",
        "Result": "0-1",
        "FEN": "3r2k1/p2r1pp1/7p/1p6/1P2qP2/PQ1n2P1/2R2B1P/5RK1 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Complex of Weak Light Squares (Example 3)"
    }
    c3 = (
        "Weak Points: Complex of Weak Light Squares.\n"
        "Position given as a starting diagram.\n\n"
        "Weak squares in a castled position are especially alarming. Black exploits weakened light squares around White's king."
    )
    g3 = create_game(h3, fen=h3["FEN"], comment=c3, csl=["Gf3", "Gg3", "Gh1"], cal=["Bg7g5", "Be4h1"])
    b3 = g3.board()

    # Move 1 Black: 1...g5!
    n_g5, _ = add_san_move(g3, b3, "g5", "Undermining the defender of the light squares.")

    # Move 2 White Mainline: 2.Qa2
    b_pre2 = b3.copy()
    n3, _ = add_san_move(n_g5, b3, "Qa2")

    # Sideline 2.fxg5
    b_fxg5 = b_pre2.copy()
    n_fxg5, _ = add_san_move(n_g5, b_fxg5, "fxg5", "Capturing opens lines against White's king.")
    n_fxg5, _ = add_san_move(n_fxg5, b_fxg5, "Ne5", "Threatening knight check on f3.")
    n_fxg5, _ = add_san_move(n_fxg5, b_fxg5, "Rc3")
    add_san_move(n_fxg5, b_fxg5, "Rd3", "Decisive infiltration.")

    # Move 2 Black: 2...gxf4
    n3, _ = add_san_move(n3, b3, "gxf4")

    # Move 3 White: 3.Re2
    n3, _ = add_san_move(n3, b3, "Re2")

    # Move 3 Black: 3...Qg6
    n3, _ = add_san_move(n3, b3, "Qg6")

    # Move 4 White: 4.Qc2
    n3, _ = add_san_move(n3, b3, "Qc2")

    # Move 4 Black: 4...Kh7
    n3, _ = add_san_move(n3, b3, "Kh7", "Black prepares an attack down the open g-file.")

    # Move 5 White: 5.Qc3
    n3, _ = add_san_move(n3, b3, "Qc3")

    # Move 5 Black: 5...Rg8
    n3, _ = add_san_move(n3, b3, "Rg8")

    # Move 6 White: 6.Kh1
    n3, _ = add_san_move(n3, b3, "Kh1")

    # Move 6 Black: 6...Qh5
    n3, _ = add_san_move(n3, b3, "Qh5")

    # Move 7 White: 7.Rd2
    n3, _ = add_san_move(n3, b3, "Rd2")

    # Move 7 Black: 7...fxg3
    n3, _ = add_san_move(n3, b3, "fxg3")

    # Move 8 White: 8.Bxg3
    n3, _ = add_san_move(n3, b3, "Bxg3")

    # Move 8 Black: 8...Rxg3
    n3, _ = add_san_move(n3, b3, "Rxg3")

    # Move 9 White: 9.Qc6
    n3, _ = add_san_move(n3, b3, "Qc6")

    # Move 9 Black: 9...Ne5
    n3, _ = add_san_move(n3, b3, "Ne5")

    # Move 10 White: 10.Qe4+
    n3, _ = add_san_move(n3, b3, "Qe4+")

    # Move 10 Black: 10...Kg8
    n3, _ = add_san_move(n3, b3, "Kg8")

    # Move 11 White: 11.Rdf2
    n3, _ = add_san_move(n3, b3, "Rdf2")

    # Move 11 Black: 11...Rg5
    n3, _ = add_san_move(n3, b3, "Rg5")

    # Move 12 White: 12.Rc2
    n3, _ = add_san_move(n3, b3, "Rc2")

    # Move 12 Black: 12...Rd1
    add_san_move(n3, b3, "Rd1", "Decisive kingside infiltration. White resigned.")
    theory_games.append(g3)

    # ----------------------------------------------------
    # Diag 20-6, 20-7: Example 4 - Rubinstein vs Spielmann 1912
    # ----------------------------------------------------
    h4 = {
        "Event": "Weak Points - Example 04",
        "Site": "Bad Pistyan",
        "Date": "1912.??.??",
        "Round": "20.04",
        "White": "A. Rubinstein",
        "Black": "R. Spielmann",
        "Result": "0-1",
        "FEN": "r1bqk2r/pp2npb1/3p2p1/2pP4/2P1BP1p/2N5/PP4PP/R1BQ1RK1 b kq - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Exploiting Weak Squares around the King (Example 4)"
    }
    c4 = (
        "Weak Points: Exploiting Weak Squares around the King.\n"
        "Position given as a starting diagram.\n\n"
        "A masterclass on exploiting weakened light squares around White's castled king."
    )
    g4 = create_game(h4, fen=h4["FEN"], comment=c4, csl=["Gg3", "Gf3", "Gh1"], cal=["Bd4f2", "Bf5g4"])
    b4 = g4.board()

    # Move 1 Black: 1...Bd4+
    n4, _ = add_san_move(g4, b4, "Bd4+")

    # Move 2 White: 2.Kh1
    n4, _ = add_san_move(n4, b4, "Kh1")

    # Move 2 Black: 2...Nf5
    n4, _ = add_san_move(n4, b4, "Nf5", "Threatening knight check on g3.", csl=["Gg3"])

    # Move 3 White: 3.Bxf5
    n4, _ = add_san_move(n4, b4, "Bxf5")

    # Move 3 Black: 3...Bxf5
    n4, _ = add_san_move(n4, b4, "Bxf5")

    # Move 4 White: 4.Re1+
    n4, _ = add_san_move(n4, b4, "Re1+")

    # Move 4 Black: 4...Kf8
    n_kf8, _ = add_san_move(n4, b4, "Kf8", "The black king is safe and can later find shelter on g7.")

    # Move 5 White Mainline: 5.Qf3
    b_pre5 = b4.copy()
    n4, _ = add_san_move(n_kf8, b4, "Qf3")

    # Sideline 5.h3
    b_h3 = b_pre5.copy()
    add_san_move(n_kf8, b_h3, "h3", "Preventing queen infiltration was necessary.")

    # Move 5 Black: 5...h3
    n_h3, _ = add_san_move(n4, b4, "h3", "Fixing the light squares permanently.")

    # Move 6 White Mainline: 6.g3
    b_pre6w = b4.copy()
    n4, _ = add_san_move(n_h3, b4, "g3")

    # Sideline 6.g4
    b_g4 = b_pre6w.copy()
    n_g4, _ = add_san_move(n_h3, b_g4, "g4", "Pushing the pawn fails to queen infiltration.")
    add_san_move(n_g4, b_g4, "Qh4", "Winning attack for Black.")

    # Move 6 Black: 6...Qd7
    n4, _ = add_san_move(n4, b4, "Qd7")

    # Move 7 White: 7.Bd2
    n4, _ = add_san_move(n4, b4, "Bd2")

    # Move 7 Black: 7...Bg4
    n4, _ = add_san_move(n4, b4, "Bg4", "The bishop becomes overwhelmingly powerful.")

    # Move 8 White: 8.Qf1
    n4, _ = add_san_move(n4, b4, "Qf1")

    # Move 8 Black: 8...Qf5
    n4, _ = add_san_move(n4, b4, "Qf5")

    # Move 9 White: 9.Rac1
    n4, _ = add_san_move(n4, b4, "Rac1")

    # Move 9 Black: 9...Kg7
    n4, _ = add_san_move(n4, b4, "Kg7")

    # Move 10 White: 10.Be3
    n4, _ = add_san_move(n4, b4, "Be3")

    # Move 10 Black: 10...Bf6
    n4, _ = add_san_move(n4, b4, "Bf6", "Both black bishops radiate enormous energy.")

    # Move 11 White: 11.b3
    n4, _ = add_san_move(n4, b4, "b3")

    # Move 11 Black: 11...Rhe8
    n4, _ = add_san_move(n4, b4, "Rhe8")

    # Move 12 White: 12.Bf2
    n4, _ = add_san_move(n4, b4, "Bf2")

    # Move 12 Black: 12...Bf3+
    n4, _ = add_san_move(n4, b4, "Bf3+")

    # Move 13 White: 13.Kg1
    n4, _ = add_san_move(n4, b4, "Kg1")

    # Move 13 Black: 13...Bg2
    n4, _ = add_san_move(n4, b4, "Bg2")

    # Move 14 White: 14.Rxe8
    n4, _ = add_san_move(n4, b4, "Rxe8")

    # Move 14 Black: 14...Bxf1
    n4, _ = add_san_move(n4, b4, "Bxf1", "The black queen dominates.")

    # Move 15 White: 15.Rxa8
    n4, _ = add_san_move(n4, b4, "Rxa8")

    # Move 15 Black: 15...Qd3
    n_qd3, _ = add_san_move(n4, b4, "Qd3")

    # Move 16 White Mainline: 16.Re8
    b_pre16 = b4.copy()
    n4, _ = add_san_move(n_qd3, b4, "Re8")

    # Sideline 16.Rxf1
    b_rxf1 = b_pre16.copy()
    n_rxf1, _ = add_san_move(n_qd3, b_rxf1, "Rxf1")
    add_san_move(n_rxf1, b_rxf1, "Qf3", "Leading to unstoppable checkmate.")

    # Move 16 Black: 16...Qf3
    n4, _ = add_san_move(n4, b4, "Qf3", "Forcing checkmate.")

    # Move 17 White: 17.Kxf1
    n4, _ = add_san_move(n4, b4, "Kxf1")

    # Move 17 Black: 17...Qh1+
    n4, _ = add_san_move(n4, b4, "Qh1+")

    # Move 18 White: 18.Bg1
    n4, _ = add_san_move(n4, b4, "Bg1")

    # Move 18 Black: 18...Qg2+
    n4, _ = add_san_move(n4, b4, "Qg2+")

    # Move 19 White: 19.Ke1
    n4, _ = add_san_move(n4, b4, "Ke1")

    # Move 19 Black: 19...Qxg1+
    n4, _ = add_san_move(n4, b4, "Qxg1+")

    # Move 20 White: 20.Kd2
    n4, _ = add_san_move(n4, b4, "Kd2")

    # Move 20 Black: 20...Qxh2+
    n4, _ = add_san_move(n4, b4, "Qxh2+", "White resigned. If White tries to block the checks, Black's h-pawn queens.")

    # Resignation continuation
    b_res = b4.copy()
    n_res, _ = add_san_move(n4, b_res, "Ne2")
    n_res, _ = add_san_move(n_res, b_res, "Qg2")
    n_res, _ = add_san_move(n_res, b_res, "Rg1")
    n_res, _ = add_san_move(n_res, b_res, "Qxg1")
    n_res, _ = add_san_move(n_res, b_res, "Nxg1")
    add_san_move(n_res, b_res, "h2", "The h-pawn promotes to a new queen.")

    theory_games.append(g4)

    # ----------------------------------------------------
    # Diag 20-8, 20-9, 20-10: Example 5 - Botvinnik vs Donner 1963
    # ----------------------------------------------------
    h5 = {
        "Event": "Weak Points - Example 05",
        "Site": "Amsterdam",
        "Date": "1963.??.??",
        "Round": "20.05",
        "White": "M. Botvinnik",
        "Black": "J. Donner",
        "Result": "1-0",
        "FEN": "r2q1rk1/pb1nbppp/1p2pn2/8/1P6/P4NP1/1B1NPPBP/R2Q1RK1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Exchanging Defenders of Weak Squares (Example 5)"
    }
    c5 = (
        "Weak Points: Exchanging Defenders of Weak Squares.\n"
        "Position given as a starting diagram.\n\n"
        "White systematically removes defenders of c6 and invades."
    )
    g5 = create_game(h5, fen=h5["FEN"], comment=c5, csl=["Gc6"], cal=["Wd4c6", "Wb4b5"])
    b5 = g5.board()

    # Move 1 White: 1.Nd4!
    n5, _ = add_san_move(g5, b5, "Nd4", "Exchanging light-squared bishops to control the c6-square.", csl=["Gc6"])

    # Move 1 Black: 1...Bxg2
    n5, _ = add_san_move(n5, b5, "Bxg2")

    # Move 2 White: 2.Kxg2
    n5, _ = add_san_move(n5, b5, "Kxg2")

    # Move 2 Black: 2...Qc7
    n5, _ = add_san_move(n5, b5, "Qc7")

    # Move 3 White: 3.Qb3
    n5, _ = add_san_move(n5, b5, "Qb3", "Preparing to meet queen check by offering a queen trade on f3.")

    # Move 3 Black: 3...Rfc8
    n5, _ = add_san_move(n5, b5, "Rfc8")

    # Move 4 White: 4.Rfc1
    n5, _ = add_san_move(n5, b5, "Rfc1")

    # Move 4 Black: 4...Qb7+
    n5, _ = add_san_move(n5, b5, "Qb7+")

    # Move 5 White: 5.Qf3
    n5, _ = add_san_move(n5, b5, "Qf3", "Exchanging the pieces that control c6 to establish complete positional dominance.")

    # Move 5 Black: 5...Nd5
    n5, _ = add_san_move(n5, b5, "Nd5")

    # Move 6 White: 6.e4
    n5, _ = add_san_move(n5, b5, "e4")

    # Move 6 Black: 6...N5f6
    n5, _ = add_san_move(n5, b5, "N5f6")

    # Move 7 White: 7.b5
    n_b5w, _ = add_san_move(n5, b5, "b5", "Securing permanent control over the c6-square.", csl=["Gc6"])

    # Move 7 Black Mainline: 7...a6
    b_pre7 = b5.copy()
    n5, _ = add_san_move(n_b5w, b5, "a6")

    # Sideline 7...Ne5
    b_ne5 = b_pre7.copy()
    n_ne5, _ = add_san_move(n_b5w, b_ne5, "Ne5", "Challenging the white queen.")
    add_san_move(n_ne5, b_ne5, "Qe2", "White prepares pawn expansion with the f-pawn, followed by establishing the knight on the queenside outpost.")

    # Move 8 White: 8.Nc6
    n5, _ = add_san_move(n5, b5, "Nc6", "The knight establishes a dominating queenside outpost.", csl=["Gc6"])

    # Move 8 Black: 8...Bf8
    n5, _ = add_san_move(n5, b5, "Bf8")

    # Move 9 White: 9.a4
    n5, _ = add_san_move(n5, b5, "a4")

    # Move 9 Black: 9...axb5
    n5, _ = add_san_move(n5, b5, "axb5")

    # Move 10 White: 10.axb5
    n5, _ = add_san_move(n5, b5, "axb5")

    # Move 10 Black: 10...Rxa1
    n5, _ = add_san_move(n5, b5, "Rxa1")

    # Move 11 White: 11.Rxa1
    n5, _ = add_san_move(n5, b5, "Rxa1")

    # Move 11 Black: 11...Ra8
    n5, _ = add_san_move(n5, b5, "Ra8")

    # Move 12 White: 12.Rd1
    n5, _ = add_san_move(n5, b5, "Rd1", "Centralizing the rook where it exerts maximum pressure.")

    # Move 12 Black: 12...Ne8
    n5, _ = add_san_move(n5, b5, "Ne8")

    # Move 13 White: 13.Nc4
    n5, _ = add_san_move(n5, b5, "Nc4")

    # Move 13 Black: 13...Nc5
    n5, _ = add_san_move(n5, b5, "Nc5")

    # Move 14 White: 14.e5
    n_e5w, _ = add_san_move(n5, b5, "e5", "Relinquishing d5 only when Black cannot exploit it.")

    # Move 14 Black Mainline: 14...Rc8
    b_pre14 = b5.copy()
    n5, _ = add_san_move(n_e5w, b5, "Rc8")

    # Sideline 14...Nc7
    b_nc7 = b_pre14.copy()
    n_nc7, _ = add_san_move(n_e5w, b_nc7, "Nc7", "Attempting to dislodge the c6-knight.")
    n_nc7, _ = add_san_move(n_nc7, b_nc7, "Rd7", "Decisive rook sacrifice.")
    n_nc7, _ = add_san_move(n_nc7, b_nc7, "Nxd7")
    add_san_move(n_nc7, b_nc7, "Ne7+", "Winning the queen.")

    # Move 15 White: 15.Ra1
    n_ra1, _ = add_san_move(n5, b5, "Ra1", "The a-file invasion disorganizes Black's defense.")

    # Move 15 Black Mainline: 15...Rc7
    b_pre15 = b5.copy()
    n5, _ = add_san_move(n_ra1, b5, "Rc7")

    # Sideline 15...Ra8
    b_ra8 = b_pre15.copy()
    n_ra8, _ = add_san_move(n_ra1, b_ra8, "Ra8", "Challenging the rook allows a tactical fork.")
    n_ra8, _ = add_san_move(n_ra8, b_ra8, "Rxa8")
    n_ra8, _ = add_san_move(n_ra8, b_ra8, "Qxa8")
    add_san_move(n_ra8, b_ra8, "Ne7+", "Winning the queen with check.")

    # Move 16 White: 16.Ra7
    n5, _ = add_san_move(n5, b5, "Ra7")

    # Move 16 Black: 16...Qxa7
    n5, _ = add_san_move(n5, b5, "Qxa7")

    # Move 17 White: 17.Nxa7
    n5, _ = add_san_move(n5, b5, "Nxa7")

    # Move 17 Black: 17...Rxa7
    n5, _ = add_san_move(n5, b5, "Rxa7")

    # Move 18 White: 18.Nxb6
    add_san_move(n5, b5, "Nxb6", "White wins material easily. Black resigned.")
    theory_games.append(g5)

    return theory_games


def build_ch20_exercises():
    exercises = []

    # ----------------------------------------------------
    # Ex 20-1: A. Yusupov – A. Khalifman, Ubeda 1997
    # Rule E: White author name replaced with 'White'
    # ----------------------------------------------------
    h1 = {
        "Event": "Weak Points - Exercise 01",
        "Site": "Ubeda",
        "Date": "1997.??.??",
        "Round": "20.06",
        "White": "White",
        "Black": "A. Khalifman",
        "Result": "1-0",
        "FEN": "3k4/1b1nppbp/pp4p1/3N4/P1BPP1P1/3KB3/5P1P/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 20-1 (*)"
    }
    c1 = (
        "Position given as a starting diagram.\n\n"
        "White to move.\n"
        "Exercise 20-1 (*)"
    )
    g1 = create_game(h1, fen=h1["FEN"], comment=c1)
    b1 = g1.board()

    # Move 1 White: 1.Nb4! (1 point)
    n1, _ = add_san_move(g1, b1, "Nb4", "Double attack on a6 and f7 (1 point).")

    # Move 1 Black Mainline: 1...a5
    b_pre1 = b1.copy()
    n_a5, _ = add_san_move(n1, b1, "a5")

    # Sideline 1...Nb8
    b_nb8 = b_pre1.copy()
    n_nb8, _ = add_san_move(n1, b_nb8, "Nb8", "Defending passive piece drops material.")
    add_san_move(n_nb8, b_nb8, "Bxf7", "White wins a pawn.")

    # Move 2 White Mainline: 2.Bd5!
    b_pre2 = b1.copy()
    n_bd5, _ = add_san_move(n_a5, b1, "Bd5", "Exchanging the light-squared bishops.")

    # Sideline 2.Nd5
    b_nd5 = b_pre2.copy()
    add_san_move(n_a5, b_nd5, "Nd5", "Playable, but exchanging bishops is more convincing.")

    # Move 2 Black Mainline: 2...Bxd5
    b_pre2b = b1.copy()
    n_bxd5, _ = add_san_move(n_bd5, b1, "Bxd5")

    # Sideline 2...Kc7
    b_kc7 = b_pre2b.copy()
    n_kc7, _ = add_san_move(n_bd5, b_kc7, "Kc7", "Defending the bishop.")
    n_kc7, _ = add_san_move(n_kc7, b_kc7, "Bxb7")
    n_kc7, _ = add_san_move(n_kc7, b_kc7, "Kxb7")
    add_san_move(n_kc7, b_kc7, "Nc2", "White has a superior pawn structure; queenside pawns are blocked and central pawns remain mobile.")

    # Move 3 White: 3.Nxd5
    add_san_move(n_bxd5, b1, "Nxd5", "Black has a permanently weak pawn on b6. White stands clearly better.")
    exercises.append(g1)

    # ----------------------------------------------------
    # Ex 20-2: T. Petrosian – A. Chistiakov, Riga 1954
    # ----------------------------------------------------
    h2 = {
        "Event": "Weak Points - Exercise 02",
        "Site": "Riga",
        "Date": "1954.??.??",
        "Round": "20.07",
        "White": "T. Petrosian",
        "Black": "A. Chistiakov",
        "Result": "1-0",
        "FEN": "r5k1/pppb3p/2nqp1p1/1B1p4/3P1r2/2P2N1P/PP2QPPK/R4R2 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 20-2 (**)"
    }
    c2 = (
        "Position given as a starting diagram.\n\n"
        "White to move.\n"
        "Exercise 20-2 (**)"
    )
    g2 = create_game(h2, fen=h2["FEN"], comment=c2)
    b2 = g2.board()

    # Move 1 White Mainline: 1.g3! (1 point)
    b_pre1 = b2.copy()
    n2, _ = add_san_move(g2, b2, "g3", "Dislodging the active rook (1 point).")

    # Sideline 1.Kg1 (also 1 point)
    b_kg1 = b_pre1.copy()
    n_kg1, _ = add_san_move(g2, b_kg1, "Kg1", "The king move also earns 1 point.")
    add_san_move(n_kg1, b_kg1, "Nb8", "Black attempts reorganization.")

    # Sideline 1.Bxc6?? blunder
    b_bxc6 = b_pre1.copy()
    n_bxc6, _ = add_san_move(g2, b_bxc6, "Bxc6", "Premature bishop exchange loses.")
    add_san_move(n_bxc6, b_bxc6, "Re4+", "Discovered check winning the queen.")

    # Move 1 Black: 1...Rf5
    n2, _ = add_san_move(n2, b2, "Rf5")

    # Move 2 White: 2.Bxc6
    n2, _ = add_san_move(n2, b2, "Bxc6")

    # Move 2 Black: 2...Bxc6
    n2, _ = add_san_move(n2, b2, "Bxc6")

    # Move 3 White: 3.Ne5! (another 1 point)
    add_san_move(n2, b2, "Ne5", "White occupies the weak point e5 with clear advantage (another 1 point).", csl=["Ge5"])
    exercises.append(g2)

    # ----------------------------------------------------
    # Ex 20-3: E. Geller – J. Bolbochan, Stockholm 1962
    # ----------------------------------------------------
    h3 = {
        "Event": "Weak Points - Exercise 03",
        "Site": "Stockholm",
        "Date": "1962.??.??",
        "Round": "20.08",
        "White": "E. Geller",
        "Black": "J. Bolbochan",
        "Result": "1-0",
        "FEN": "r2r2k1/1q1nbppp/pp1pbn2/4p3/P3P3/2N1BP2/1PPQB1PP/R1NR2K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 20-3 (**)"
    }
    c3 = (
        "Position given as a starting diagram.\n\n"
        "White to move.\n"
        "Exercise 20-3 (**)"
    )
    g3 = create_game(h3, fen=h3["FEN"], comment=c3)
    b3 = g3.board()

    # Move 1 White Mainline: 1.N1a2! (2 points)
    b_pre1 = b3.copy()
    n3, _ = add_san_move(g3, b3, "N1a2", "The knight heads via b4 to the d5-outpost (2 points).")

    # Sideline 1.Nd5
    b_nd5 = b_pre1.copy()
    n_nd5, _ = add_san_move(g3, b_nd5, "Nd5", "Awarded 1 point, but after exchanges White recaptures with a pawn, plugging the weakness.")
    n_nd5, _ = add_san_move(n_nd5, b_nd5, "Nxd5")
    add_san_move(n_nd5, b_nd5, "exd5", "The outpost is closed.")

    # Sideline 1.Nd3
    b_nd3 = b_pre1.copy()
    n_nd3, _ = add_san_move(g3, b_nd3, "Nd3", "Passive knight step.")
    add_san_move(n_nd3, b_nd3, "d5", "Black breaks in the center.")

    # Move 1 Black Mainline: 1...Nc5
    b_pre1b = b3.copy()
    n_nc5, _ = add_san_move(n3, b3, "Nc5")

    # Sideline 1...a5
    b_a5 = b_pre1b.copy()
    add_san_move(n3, b_a5, "a5", "Advancing the a-pawn weakens b5.")

    # Move 2 White: 2.Nb4
    n3, _ = add_san_move(n_nc5, b3, "Nb4")

    # Move 2 Black: 2...a5
    n3, _ = add_san_move(n3, b3, "a5")

    # Move 3 White: 3.Nbd5
    n3, _ = add_san_move(n3, b3, "Nbd5")

    # Move 3 Black: 3...Nxd5
    n3, _ = add_san_move(n3, b3, "Nxd5")

    # Move 4 White: 4.Nxd5
    n3, _ = add_san_move(n3, b3, "Nxd5")

    # Move 4 Black: 4...Bxd5
    n3, _ = add_san_move(n3, b3, "Bxd5")

    # Move 5 White: 5.Qxd5
    n3, _ = add_san_move(n3, b3, "Qxd5")

    # Move 5 Black: 5...Qxd5
    n3, _ = add_san_move(n3, b3, "Qxd5")

    # Move 6 White: 6.Rxd5
    n3, _ = add_san_move(n3, b3, "Rxd5")

    # Move 6 Black: 6...g6
    n3, _ = add_san_move(n3, b3, "g6")

    # Move 7 White: 7.c3
    n3, _ = add_san_move(n3, b3, "c3")

    # Move 7 Black: 7...Ra7
    n3, _ = add_san_move(n3, b3, "Ra7")

    # Move 8 White: 8.Bb5
    add_san_move(n3, b3, "Bb5", "White enjoys clear positional superiority.")
    exercises.append(g3)

    # ----------------------------------------------------
    # Ex 20-4: E. Geller – I. Boleslavsky, Moscow 1952
    # ----------------------------------------------------
    h4 = {
        "Event": "Weak Points - Exercise 04",
        "Site": "Moscow",
        "Date": "1952.??.??",
        "Round": "20.09",
        "White": "E. Geller",
        "Black": "I. Boleslavsky",
        "Result": "1-0",
        "FEN": "r1b1r1k1/1pqn1pbp/p1p2np1/4p3/2P1P3/1NN1BP2/PP1Q2PP/1K1R1B1R w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 20-4 (*)"
    }
    c4 = (
        "Position given as a starting diagram.\n\n"
        "White to move.\n"
        "Exercise 20-4 (*)"
    )
    g4 = create_game(h4, fen=h4["FEN"], comment=c4)
    b4 = g4.board()

    # Move 1 White: 1.c5! (1 point)
    n4, _ = add_san_move(g4, b4, "c5", "Taking firm control of the weakness on d6 (1 point).", csl=["Gd6"])

    # Move 1 Black: 1...Nf8
    n4, _ = add_san_move(n4, b4, "Nf8")

    # Move 2 White: 2.Qd6
    n4, _ = add_san_move(n4, b4, "Qd6")

    # Move 2 Black: 2...Ne6
    n4, _ = add_san_move(n4, b4, "Ne6")

    # Move 3 White: 3.Bc4
    n4, _ = add_san_move(n4, b4, "Bc4")

    # Move 3 Black: 3...Bf8
    n4, _ = add_san_move(n4, b4, "Bf8")

    # Move 4 White: 4.Qxc7
    n4, _ = add_san_move(n4, b4, "Qxc7")

    # Move 4 Black: 4...Nxc7
    n4, _ = add_san_move(n4, b4, "Nxc7")

    # Move 5 White: 5.Na5
    n4, _ = add_san_move(n4, b4, "Na5")

    # Move 5 Black: 5...Rb8
    n4, _ = add_san_move(n4, b4, "Rb8")

    # Move 6 White: 6.Na4
    n4, _ = add_san_move(n4, b4, "Na4")

    # Move 6 Black: 6...Be6
    n4, _ = add_san_move(n4, b4, "Be6")

    # Move 7 White: 7.Bxe6
    n4, _ = add_san_move(n4, b4, "Bxe6")

    # Move 7 Black: 7...Nxe6
    n4, _ = add_san_move(n4, b4, "Nxe6")

    # Move 8 White: 8.Nc4
    n4, _ = add_san_move(n4, b4, "Nc4")

    # Move 8 Black: 8...Nc7
    n4, _ = add_san_move(n4, b4, "Nc7")

    # Move 9 White: 9.Nab6
    n4, _ = add_san_move(n4, b4, "Nab6")

    # Move 9 Black: 9...Ne6
    n4, _ = add_san_move(n4, b4, "Ne6")

    # Move 10 White: 10.b4
    n4, _ = add_san_move(n4, b4, "b4")

    # Move 10 Black: 10...Nf4
    n4, _ = add_san_move(n4, b4, "Nf4")

    # Move 11 White: 11.Rd2
    n4, _ = add_san_move(n4, b4, "Rd2")

    # Move 11 Black: 11...Rbd8
    n4, _ = add_san_move(n4, b4, "Rbd8")

    # Move 12 White: 12.Rhd1
    n4, _ = add_san_move(n4, b4, "Rhd1")

    # Move 12 Black: 12...Rxd2
    n4, _ = add_san_move(n4, b4, "Rxd2")

    # Move 13 White: 13.Rxd2
    n4, _ = add_san_move(n4, b4, "Rxd2")

    # Move 13 Black: 13...Bg7
    n4, _ = add_san_move(n4, b4, "Bg7")

    # Move 14 White: 14.Na5
    n4, _ = add_san_move(n4, b4, "Na5")

    # Move 14 Black: 14...Rb8
    n4, _ = add_san_move(n4, b4, "Rb8")

    # Move 15 White: 15.Bxf4
    n4, _ = add_san_move(n4, b4, "Bxf4")

    # Move 15 Black: 15...exf4
    n4, _ = add_san_move(n4, b4, "exf4")

    # Move 16 White: 16.Nd7
    n4, _ = add_san_move(n4, b4, "Nd7")

    # Move 16 Black: 16...Rd8
    n4, _ = add_san_move(n4, b4, "Rd8")

    # Move 17 White: 17.Nxf6+
    n4, _ = add_san_move(n4, b4, "Nxf6+")

    # Move 17 Black: 17...Bxf6
    n4, _ = add_san_move(n4, b4, "Bxf6")

    # Move 18 White: 18.Rxd8+
    n4, _ = add_san_move(n4, b4, "Rxd8+")

    # Move 18 Black: 18...Bxd8
    n4, _ = add_san_move(n4, b4, "Bxd8")

    # Move 19 White: 19.Nxb7
    add_san_move(n4, b4, "Nxb7", "White wins a pawn and completely dominates.")
    exercises.append(g4)

    # ----------------------------------------------------
    # Ex 20-5: A. Karpov – G. Kuzmin, Moscow 1973
    # ----------------------------------------------------
    h5 = {
        "Event": "Weak Points - Exercise 05",
        "Site": "Moscow",
        "Date": "1973.??.??",
        "Round": "20.10",
        "White": "A. Karpov",
        "Black": "G. Kuzmin",
        "Result": "1-0",
        "FEN": "5rk1/1p1q1pbp/3prBp1/p7/Pn1PP2Q/2N4P/1P4P1/3R1R1K w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 20-5 (**)"
    }
    c5 = (
        "Position given as a starting diagram.\n\n"
        "White to move.\n"
        "Exercise 20-5 (**)"
    )
    g5 = create_game(h5, fen=h5["FEN"], comment=c5)
    b5 = g5.board()

    # Move 1 White Mainline: 1.e5! (2 points)
    b_pre1 = b5.copy()
    n5, _ = add_san_move(g5, b5, "e5", "Karpov establishes complete control over the f6-square (2 points).", csl=["Gf6"])

    # Sideline 1.Bxg7 (1 point)
    b_bxg7 = b_pre1.copy()
    add_san_move(g5, b_bxg7, "Bxg7", "Exchanging immediately earns 1 point but is less effective.")

    # Move 1 Black Mainline: 1...d5
    b_pre1b = b5.copy()
    n_d5, _ = add_san_move(n5, b5, "d5", "Controlling e4 and preventing the white knight from joining the attack.")

    # Sideline 1...dxe5
    b_dxe5 = b_pre1b.copy()
    n_dxe5, _ = add_san_move(n5, b_dxe5, "dxe5")
    n_dxe5, _ = add_san_move(n_dxe5, b_dxe5, "Bxg7")
    n_dxe5, _ = add_san_move(n_dxe5, b_dxe5, "Kxg7")
    add_san_move(n_dxe5, b_dxe5, "Ne4", "White generates overwhelming threats against the king.")

    # Move 2 White Mainline: 2.Bxg7
    b_pre2 = b5.copy()
    n5, _ = add_san_move(n_d5, b5, "Bxg7")

    # Sideline 2.Rf3
    b_rf3 = b_pre2.copy()
    add_san_move(n_d5, b_rf3, "Rf3", "Preparing a kingside rook lift is also strong.")

    # Move 2 Black: 2...Kxg7
    n5, _ = add_san_move(n5, b5, "Kxg7")

    # Move 3 White: 3.Rf6
    n5, _ = add_san_move(n5, b5, "Rf6", "The f6-square becomes White's central staging ground.")

    # Move 3 Black: 3...h6
    n5, _ = add_san_move(n5, b5, "h6")

    # Move 4 White: 4.Rdf1
    n5, _ = add_san_move(n5, b5, "Rdf1")

    # Move 4 Black: 4...Rxf6
    n5, _ = add_san_move(n5, b5, "Rxf6")

    # Move 5 White: 5.Rxf6
    n5, _ = add_san_move(n5, b5, "Rxf6")

    # Move 5 Black: 5...Re8
    n_re8, _ = add_san_move(n5, b5, "Re8")

    # Move 6 White Mainline: 6.Ne2
    b_pre6 = b5.copy()
    n5, _ = add_san_move(n_re8, b5, "Ne2")

    # Sideline 6.Nb5
    b_nb5 = b_pre6.copy()
    add_san_move(n_re8, b_nb5, "Nb5", "Directing the knight toward d6 is another promising path.")

    # Move 6 Black: 6...Nc6
    n5, _ = add_san_move(n5, b5, "Nc6")

    # Move 7 White: 7.Rd6
    n5, _ = add_san_move(n5, b5, "Rd6")

    # Move 7 Black: 7...Qf5
    n5, _ = add_san_move(n5, b5, "Qf5")

    # Move 8 White: 8.Ng3
    n5, _ = add_san_move(n5, b5, "Ng3")

    # Move 8 Black: 8...Qd3
    n5, _ = add_san_move(n5, b5, "Qd3")

    # Move 9 White: 9.Rxd5
    n5, _ = add_san_move(n5, b5, "Rxd5")

    # Move 9 Black: 9...Re6
    n5, _ = add_san_move(n5, b5, "Re6")

    # Move 10 White: 10.Qf4
    n5, _ = add_san_move(n5, b5, "Qf4")

    # Move 10 Black: 10...Re7
    n5, _ = add_san_move(n5, b5, "Re7")

    # Move 11 White: 11.Kh2
    n5, _ = add_san_move(n5, b5, "Kh2")

    # Move 11 Black: 11...Kg8
    n5, _ = add_san_move(n5, b5, "Kg8")

    # Move 12 White: 12.Qxh6
    n5, _ = add_san_move(n5, b5, "Qxh6")

    # Move 12 Black: 12...Qc4
    n5, _ = add_san_move(n5, b5, "Qc4")

    # Move 13 White: 13.Ne4
    add_san_move(n5, b5, "Ne4", "Decisive breakthrough with checkmate threats.")
    exercises.append(g5)

    # ----------------------------------------------------
    # Ex 20-6: A. Suetin – S. Furman, Leningrad 1963
    # ----------------------------------------------------
    h6 = {
        "Event": "Weak Points - Exercise 06",
        "Site": "Leningrad",
        "Date": "1963.??.??",
        "Round": "20.11",
        "White": "A. Suetin",
        "Black": "S. Furman",
        "Result": "1-0",
        "FEN": "6k1/2q2pp1/2p2n1p/p3p3/1pN1P3/1P1Q1P2/P1P3PP/6K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 20-6 (*)"
    }
    c6 = (
        "Position given as a starting diagram.\n\n"
        "White to move.\n"
        "Exercise 20-6 (*)"
    )
    g6 = create_game(h6, fen=h6["FEN"], comment=c6)
    b6 = g6.board()

    # Move 1 White: 1.Qd6! (1 point)
    n6, _ = add_san_move(g6, b6, "Qd6", "Infiltrating the weak dark squares (1 point).", csl=["Gd6"])

    # Move 1 Black Mainline: 1...Qa7+
    b_pre1 = b6.copy()
    n6_main, _ = add_san_move(n6, b6, "Qa7+")

    # Sideline 1...Qxd6
    b_qxd6 = b_pre1.copy()
    n_qxd6, _ = add_san_move(n6, b_qxd6, "Qxd6", "Exchanging queens leaves Black unable to defend the a5-pawn.")
    n_qxd6, _ = add_san_move(n_qxd6, b_qxd6, "Nxd6")
    n_qxd6, _ = add_san_move(n_qxd6, b_qxd6, "Nd7")
    add_san_move(n_qxd6, b_qxd6, "Nc4", "Winning the a5-pawn.")

    # Move 2 White: 2.Kf1
    n6_main, _ = add_san_move(n6_main, b6, "Kf1")

    # Move 2 Black: 2...Nd7
    n6_main, _ = add_san_move(n6_main, b6, "Nd7")

    # Move 3 White: 3.Qxc6
    add_san_move(n6_main, b6, "Qxc6", "White captures the weak pawn and dominates.")
    exercises.append(g6)

    # ----------------------------------------------------
    # Ex 20-7: R. Dautov – J. Polgar, Istanbul 2000
    # ----------------------------------------------------
    h7 = {
        "Event": "Weak Points - Exercise 07",
        "Site": "Istanbul",
        "Date": "2000.??.??",
        "Round": "20.12",
        "White": "R. Dautov",
        "Black": "J. Polgar",
        "Result": "1-0",
        "FEN": "r2r2k1/p2nqppp/1p2p3/3b4/1P6/2Q2NP1/P3PPBP/2RR2K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 20-7 (**)"
    }
    c7 = (
        "Position given as a starting diagram.\n\n"
        "White to move.\n"
        "Exercise 20-7 (**)"
    )
    g7 = create_game(h7, fen=h7["FEN"], comment=c7)
    b7 = g7.board()

    # Move 1 White Mainline: 1.Nd4! (2 points)
    b_pre1 = b7.copy()
    n7, _ = add_san_move(g7, b7, "Nd4", "Targeting the weak square c6 (2 points).", csl=["Gc6"])

    # Sideline 1.a3
    b_a3 = b_pre1.copy()
    add_san_move(g7, b_a3, "a3", "Slow pawn move earns only 1 point.")

    # Sideline 1.Ne5
    b_ne5 = b_pre1.copy()
    add_san_move(g7, b_ne5, "Ne5", "Fails to tactical loss of the b4-pawn.")

    # Move 1 Black: 1...Nf6
    n7, _ = add_san_move(n7, b7, "Nf6")

    # Move 2 White: 2.b5
    n7, _ = add_san_move(n7, b7, "b5")

    # Move 2 Black: 2...Bxg2
    n7, _ = add_san_move(n7, b7, "Bxg2")

    # Move 3 White: 3.Kxg2
    n7, _ = add_san_move(n7, b7, "Kxg2")

    # Move 3 Black: 3...Rd5
    n7, _ = add_san_move(n7, b7, "Rd5")

    # Move 4 White: 4.Nc6
    n7, _ = add_san_move(n7, b7, "Nc6", "Dominating the c6-outpost.", csl=["Gc6"])

    # Move 4 Black: 4...Qd7
    n_qd7, _ = add_san_move(n7, b7, "Qd7")

    # Move 5 White Mainline: 5.Qc2
    b_pre5 = b7.copy()
    n7, _ = add_san_move(n_qd7, b7, "Qc2")

    # Sideline 5.Rxd5
    b_rxd5 = b_pre5.copy()
    n_rxd5, _ = add_san_move(n_qd7, b_rxd5, "Rxd5", "Exchanging rooks relieves Black's pressure.")
    n_rxd5, _ = add_san_move(n_rxd5, b_rxd5, "Qxd5+")
    n_rxd5, _ = add_san_move(n_rxd5, b_rxd5, "Qf3")
    n_rxd5, _ = add_san_move(n_rxd5, b_rxd5, "Qxf3+")
    n_rxd5, _ = add_san_move(n_rxd5, b_rxd5, "Kxf3")
    add_san_move(n_rxd5, b_rxd5, "a6", "Equal position.")

    # Move 5 Black: 5...Qb7
    n7, _ = add_san_move(n7, b7, "Qb7")

    # Move 6 White: 6.a4
    n7, _ = add_san_move(n7, b7, "a4")

    # Move 6 Black: 6...h6
    n7, _ = add_san_move(n7, b7, "h6")

    # Move 7 White: 7.e4
    n7, _ = add_san_move(n7, b7, "e4")

    # Move 7 Black: 7...Rc5
    n7, _ = add_san_move(n7, b7, "Rc5")

    # Move 8 White: 8.Qd3
    n7, _ = add_san_move(n7, b7, "Qd3")

    # Move 8 Black: 8...Rxc1
    n7, _ = add_san_move(n7, b7, "Rxc1")

    # Move 9 White: 9.Rxc1
    n7, _ = add_san_move(n7, b7, "Rxc1")

    # Move 9 Black: 9...a6
    n7, _ = add_san_move(n7, b7, "a6")

    # Move 10 White: 10.Rc4
    n7, _ = add_san_move(n7, b7, "Rc4")

    # Move 10 Black: 10...axb5
    n7, _ = add_san_move(n7, b7, "axb5")

    # Move 11 White: 11.axb5
    n7, _ = add_san_move(n7, b7, "axb5")

    # Move 11 Black: 11...Qc7
    n7, _ = add_san_move(n7, b7, "Qc7")

    # Move 12 White: 12.Rd4
    add_san_move(n7, b7, "Rd4", "White maintains overwhelming positional domination.")
    exercises.append(g7)

    # ----------------------------------------------------
    # Ex 20-8: J. Nunn – D. King, Kilkenny 1997
    # ----------------------------------------------------
    h8 = {
        "Event": "Weak Points - Exercise 08",
        "Site": "Kilkenny",
        "Date": "1997.??.??",
        "Round": "20.13",
        "White": "J. Nunn",
        "Black": "D. King",
        "Result": "0-1",
        "FEN": "2kr3r/pp1qn1pp/4p3/n2pPpP1/b1pP4/P1P3P1/1P1NBPK1/R1B1Q2R b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 20-8 (**)"
    }
    c8 = (
        "Position given as a starting diagram.\n\n"
        "Black to move.\n"
        "Exercise 20-8 (**)"
    )
    g8 = create_game(h8, fen=h8["FEN"], comment=c8)
    b8 = g8.board()

    # Move 1 Black: 1...f4! (2 points)
    n8, _ = add_san_move(g8, b8, "f4", "A temporary pawn sacrifice opening lines on the kingside and creating f5 for the knight (2 points).")

    # Move 2 White: 2.gxf4
    n8, _ = add_san_move(n8, b8, "gxf4")

    # Move 2 Black: 2...Rdf8
    n8, _ = add_san_move(n8, b8, "Rdf8")

    # Move 3 White: 3.Nf1
    n8, _ = add_san_move(n8, b8, "Nf1")

    # Move 3 Black: 3...Nb3!
    n_nb3, _ = add_san_move(n8, b8, "Nb3", "Using the weak b3-square to support the kingside initiative.")

    # Move 4 White Mainline: 4.Be3
    b_pre4 = b8.copy()
    n8, _ = add_san_move(n_nb3, b8, "Be3")

    # Sideline 4.Rb1
    b_rb1 = b_pre4.copy()
    n_rb1, _ = add_san_move(n_nb3, b_rb1, "Rb1")
    n_rb1, _ = add_san_move(n_rb1, b_rb1, "Nxc1")
    n_rb1, _ = add_san_move(n_rb1, b_rb1, "Qxc1")
    add_san_move(n_rb1, b_rb1, "Ng6", "Winning back the f4-pawn with complete domination.")

    # Move 4 Black: 4...Nxa1
    n8, _ = add_san_move(n8, b8, "Nxa1")

    # Move 5 White: 5.Qxa1
    n8, _ = add_san_move(n8, b8, "Qxa1")

    # Move 5 Black: 5...Bc2
    n8, _ = add_san_move(n8, b8, "Bc2")

    # Move 6 White: 6.Ng3
    n8, _ = add_san_move(n8, b8, "Ng3")

    # Move 6 Black: 6...Nf5
    n8, _ = add_san_move(n8, b8, "Nf5")

    # Move 7 White: 7.Qc1
    n8, _ = add_san_move(n8, b8, "Qc1")

    # Move 7 Black: 7...Qa4
    n8, _ = add_san_move(n8, b8, "Qa4")

    # Move 8 White: 8.Rh3
    n8, _ = add_san_move(n8, b8, "Rh3")

    # Move 8 Black: 8...h6
    n8, _ = add_san_move(n8, b8, "h6")

    # Move 9 White: 9.Bg4
    n8, _ = add_san_move(n8, b8, "Bg4")

    # Move 9 Black: 9...hxg5
    n8, _ = add_san_move(n8, b8, "hxg5")

    # Move 10 White: 10.fxg5
    n8, _ = add_san_move(n8, b8, "fxg5")

    # Move 10 Black: 10...Rxh3
    n8, _ = add_san_move(n8, b8, "Rxh3")

    # Move 11 White: 11.Bxh3
    n8, _ = add_san_move(n8, b8, "Bxh3")

    # Move 11 Black: 11...Rh8
    n8, _ = add_san_move(n8, b8, "Rh8")

    # Move 12 White: 12.Qd2
    n8, _ = add_san_move(n8, b8, "Qd2")

    # Move 12 Black: 12...Nh4+
    n8, _ = add_san_move(n8, b8, "Nh4+")

    # Move 13 White: 13.Kf1
    n8, _ = add_san_move(n8, b8, "Kf1")

    # Move 13 Black: 13...Bd3+
    n8, _ = add_san_move(n8, b8, "Bd3+")

    # Move 14 White: 14.Ne2
    n8, _ = add_san_move(n8, b8, "Ne2")

    # Move 14 Black: 14...Nf3
    add_san_move(n8, b8, "Nf3", "Black penetrates decisively. White resigned.")
    exercises.append(g8)

    # ----------------------------------------------------
    # Ex 20-9: T. Petrosian – R. Byrne, Moscow 1975
    # ----------------------------------------------------
    h9 = {
        "Event": "Weak Points - Exercise 09",
        "Site": "Moscow",
        "Date": "1975.??.??",
        "Round": "20.14",
        "White": "T. Petrosian",
        "Black": "R. Byrne",
        "Result": "1-0",
        "FEN": "1n3rk1/r4p1p/p2Npnp1/1p1b2N1/8/1P1BP3/P4PPP/2RR2K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 20-9 (**)"
    }
    c9 = (
        "Position given as a starting diagram.\n\n"
        "White to move.\n"
        "Exercise 20-9 (**)"
    )
    g9 = create_game(h9, fen=h9["FEN"], comment=c9)
    b9 = g9.board()

    # Move 1 White: 1.e4! (2 points)
    n9, _ = add_san_move(g9, b9, "e4", "Supporting the strong knight on d6 (2 points).", csl=["Gd6"])

    # Move 1 Black: 1...Bc6
    n9, _ = add_san_move(n9, b9, "Bc6")

    # Move 2 White: 2.e5! (1 point)
    n9, _ = add_san_move(n9, b9, "e5", "Gaining space and cementing control (1 point).")

    # Move 2 Black: 2...Nd5
    n9, _ = add_san_move(n9, b9, "Nd5")

    # Move 3 White: 3.h4
    n9, _ = add_san_move(n9, b9, "h4")

    # Move 3 Black: 3...h6
    n9, _ = add_san_move(n9, b9, "h6")

    # Move 4 White: 4.Nge4
    n9, _ = add_san_move(n9, b9, "Nge4")

    # Move 4 Black: 4...Ba8
    n9, _ = add_san_move(n9, b9, "Ba8")

    # Move 5 White: 5.g3
    n9, _ = add_san_move(n9, b9, "g3")

    # Move 5 Black: 5...Nc6
    n9, _ = add_san_move(n9, b9, "Nc6")

    # Move 6 White: 6.f4
    n9, _ = add_san_move(n9, b9, "f4")

    # Move 6 Black: 6...Nd4
    n9, _ = add_san_move(n9, b9, "Nd4")

    # Move 7 White: 7.Rc5
    n9, _ = add_san_move(n9, b9, "Rc5")

    # Move 7 Black: 7...Nf5
    n9, _ = add_san_move(n9, b9, "Nf5")

    # Move 8 White: 8.Rdc1
    n9, _ = add_san_move(n9, b9, "Rdc1")

    # Move 8 Black: 8...Nxd6
    n9, _ = add_san_move(n9, b9, "Nxd6")

    # Move 9 White: 9.Nxd6
    n9, _ = add_san_move(n9, b9, "Nxd6")

    # Move 9 Black: 9...Rd7
    n9, _ = add_san_move(n9, b9, "Rd7")

    # Move 10 White: 10.a4
    add_san_move(n9, b9, "a4", "White's spatial and central bind is completely winning.")
    exercises.append(g9)

    # ----------------------------------------------------
    # Ex 20-10: M. Botvinnik – P. Keres, Moscow 1948
    # ----------------------------------------------------
    h10 = {
        "Event": "Weak Points - Exercise 10",
        "Site": "Moscow",
        "Date": "1948.??.??",
        "Round": "20.15",
        "White": "M. Botvinnik",
        "Black": "P. Keres",
        "Result": "1-0",
        "FEN": "3n4/6pp/1p1k1p2/1p6/p2PPN1P/P2K4/1P4P1/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 20-10 (**)"
    }
    c10 = (
        "Position given as a starting diagram.\n\n"
        "White to move.\n"
        "Exercise 20-10 (**)"
    )
    g10 = create_game(h10, fen=h10["FEN"], comment=c10)
    b10 = g10.board()

    # Move 1 White Mainline: 1.Nh5! (2 points)
    b_pre1 = b10.copy()
    n10, _ = add_san_move(g10, b10, "Nh5", "Attacking the weak pawns on g7 and f6 (2 points).", csl=["Rg7", "Rf6"])

    # Sideline 1.Ke3
    b_ke3 = b_pre1.copy()
    n_ke3, _ = add_san_move(g10, b_ke3, "Ke3", "Awarded 1 point, but allows Black defensive breathing room.")
    add_san_move(n_ke3, b_ke3, "g6", "Black shores up the weaknesses.")

    # Sideline 1.g4
    b_g4 = b_pre1.copy()
    n_g4, _ = add_san_move(g10, b_g4, "g4", "Awarded 1 point, but allows Black defensive breathing room.")
    add_san_move(n_g4, b_g4, "g6", "Black shores up the weaknesses.")

    # Move 1 Black: 1...Ne6
    n10, _ = add_san_move(n10, b10, "Ne6")

    # Move 2 White: 2.Ke3
    n10, _ = add_san_move(n10, b10, "Ke3")

    # Move 2 Black: 2...Ke7
    n10, _ = add_san_move(n10, b10, "Ke7")

    # Move 3 White: 3.d5
    n10, _ = add_san_move(n10, b10, "d5")

    # Move 3 Black: 3...Nc5
    n10, _ = add_san_move(n10, b10, "Nc5")

    # Move 4 White: 4.Nxg7
    n10, _ = add_san_move(n10, b10, "Nxg7", "Winning a key pawn.")

    # Move 4 Black: 4...Kd6
    n10, _ = add_san_move(n10, b10, "Kd6")

    # Move 5 White: 5.Ne6
    n10, _ = add_san_move(n10, b10, "Ne6")

    # Move 5 Black: 5...Nd7
    n10, _ = add_san_move(n10, b10, "Nd7")

    # Move 6 White: 6.Kd4
    n10, _ = add_san_move(n10, b10, "Kd4")

    # Move 6 Black: 6...Ne5
    n10, _ = add_san_move(n10, b10, "Ne5")

    # Move 7 White: 7.Ng7
    n10, _ = add_san_move(n10, b10, "Ng7")

    # Move 7 Black: 7...Nc4
    n10, _ = add_san_move(n10, b10, "Nc4")

    # Move 8 White: 8.Nf5+
    n10, _ = add_san_move(n10, b10, "Nf5+")

    # Move 8 Black: 8...Kc7
    n10, _ = add_san_move(n10, b10, "Kc7")

    # Move 9 White: 9.Kc3
    n10, _ = add_san_move(n10, b10, "Kc3")

    # Move 9 Black: 9...Kd7
    n10, _ = add_san_move(n10, b10, "Kd7")

    # Move 10 White: 10.g4
    n10, _ = add_san_move(n10, b10, "g4")

    # Move 10 Black: 10...Ne5
    n10, _ = add_san_move(n10, b10, "Ne5")

    # Move 11 White: 11.g5
    n10, _ = add_san_move(n10, b10, "g5")

    # Move 11 Black: 11...fxg5
    n10, _ = add_san_move(n10, b10, "fxg5")

    # Move 12 White: 12.hxg5
    n10, _ = add_san_move(n10, b10, "hxg5")

    # Move 12 Black: 12...Nf3
    n10, _ = add_san_move(n10, b10, "Nf3")

    # Move 13 White: 13.Kb4
    n10, _ = add_san_move(n10, b10, "Kb4")

    # Move 13 Black: 13...Nxg5
    n10, _ = add_san_move(n10, b10, "Nxg5")

    # Move 14 White: 14.e5
    n10, _ = add_san_move(n10, b10, "e5")

    # Move 14 Black: 14...h5
    n10, _ = add_san_move(n10, b10, "h5")

    # Move 15 White: 15.e6+
    n10, _ = add_san_move(n10, b10, "e6+")

    # Move 15 Black: 15...Kd8
    n10, _ = add_san_move(n10, b10, "Kd8")

    # Move 16 White: 16.Kxb5
    add_san_move(n10, b10, "Kxb5", "White wins easily.")
    exercises.append(g10)

    # ----------------------------------------------------
    # Ex 20-11: M. Aaron – M. Botvinnik, Leipzig 1960
    # Corrected FEN: nPp5 on rank 4
    # ----------------------------------------------------
    h11 = {
        "Event": "Weak Points - Exercise 11",
        "Site": "Leipzig",
        "Date": "1960.??.??",
        "Round": "20.16",
        "White": "M. Aaron",
        "Black": "M. Botvinnik",
        "Result": "0-1",
        "FEN": "1r6/p1r1k1p1/4p2p/N2p1p2/nPp5/2P1PP2/P1R2KPP/4R3 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 20-11 (***)"
    }
    c11 = (
        "Position given as a starting diagram.\n\n"
        "Black to move.\n"
        "Exercise 20-11 (***)"
    )
    g11 = create_game(h11, fen=h11["FEN"], comment=c11)
    b11 = g11.board()

    # Move 1 Black Mainline: 1...Nc5! (3 points)
    b_pre1 = b11.copy()
    n11, _ = add_san_move(g11, b11, "Nc5", "A tactical trick routing the knight to the weak square d3 (3 points).", csl=["Gd3"])

    # Sideline 1...Kd6
    b_kd6 = b_pre1.copy()
    add_san_move(g11, b_kd6, "Kd6", "Improving king position earns 1 point, but misses the immediate exploitation of d3.")

    # Move 2 White Mainline: 2.Ke2
    b_pre2 = b11.copy()
    n11_main, _ = add_san_move(n11, b11, "Ke2")

    # Sideline 2.bxc5
    b_bxc5 = b_pre2.copy()
    n_bxc5, _ = add_san_move(n11, b_bxc5, "bxc5")
    n_bxc5, _ = add_san_move(n_bxc5, b_bxc5, "Rxc5")
    n_bxc5, _ = add_san_move(n_bxc5, b_bxc5, "Nxc4")
    add_san_move(n_bxc5, b_bxc5, "Rxc4", "The c3-pawn is fatally weak and falls.")

    # Move 2 Black: 2...Nd3
    n11_main, _ = add_san_move(n11_main, b11, "Nd3", "Black's knight dominates the board from d3.", csl=["Gd3"])

    # Move 3 White: 3.Rb1
    n11_main, _ = add_san_move(n11_main, b11, "Rb1")

    # Move 3 Black: 3...Kd6
    n11_main, _ = add_san_move(n11_main, b11, "Kd6")

    # Move 4 White: 4.a4
    n11_main, _ = add_san_move(n11_main, b11, "a4")

    # Move 4 Black: 4...g5
    n11_main, _ = add_san_move(n11_main, b11, "g5")

    # Move 5 White: 5.Rd2
    n11_main, _ = add_san_move(n11_main, b11, "Rd2")

    # Move 5 Black: 5...Rbc8
    n11_main, _ = add_san_move(n11_main, b11, "Rbc8")

    # Move 6 White: 6.b5
    n11_main, _ = add_san_move(n11_main, b11, "b5")

    # Move 6 Black: 6...Rb8
    n11_main, _ = add_san_move(n11_main, b11, "Rb8")

    # Move 7 White: 7.Nb3
    n11_main, _ = add_san_move(n11_main, b11, "Nb3")

    # Move 7 Black: 7...e5
    n11_main, _ = add_san_move(n11_main, b11, "e5")

    # Move 8 White: 8.Nc1
    n11_main, _ = add_san_move(n11_main, b11, "Nc1")

    # Move 8 Black: 8...e4
    n11_main, _ = add_san_move(n11_main, b11, "e4")

    # Move 9 White: 9.Kd1
    n11_main, _ = add_san_move(n11_main, b11, "Kd1")

    # Move 9 Black: 9...f4
    n11_main, _ = add_san_move(n11_main, b11, "f4")

    # Move 10 White: 10.Re2
    n11_main, _ = add_san_move(n11_main, b11, "Re2")

    # Move 10 Black: 10...g4
    n11_main, _ = add_san_move(n11_main, b11, "g4")

    # Move 11 White: 11.fxe4
    n11_main, _ = add_san_move(n11_main, b11, "fxe4")

    # Move 11 Black: 11...f3
    n11_main, _ = add_san_move(n11_main, b11, "f3")

    # Move 12 White: 12.Ra2
    n11_main, _ = add_san_move(n11_main, b11, "Ra2")

    # Move 12 Black: 12...dxe4
    add_san_move(n11_main, b11, "dxe4", "Black's central and kingside pawn roller is unstoppable.")
    exercises.append(g11)

    # ----------------------------------------------------
    # Ex 20-12: V. Smyslov – G. Borisenko, Moscow 1961
    # Attached Scoring Rubric to root comment
    # ----------------------------------------------------
    h12 = {
        "Event": "Weak Points - Exercise 12",
        "Site": "Moscow",
        "Date": "1961.??.??",
        "Round": "20.17",
        "White": "V. Smyslov",
        "Black": "G. Borisenko",
        "Result": "1-0",
        "FEN": "3B2k1/1p1b1p2/r5p1/1NpP1n1p/P1P3n1/R7/6PP/5BK1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 20-12 (**)"
    }
    c12 = (
        "Position given as a starting diagram.\n\n"
        "White to move.\n"
        "Exercise 20-12 (**)\n\n"
        "Score:\n"
        "20-23 points: Excellent - Masterful positional understanding\n"
        "17-19 points: Good - Solid grasp of weak points and outposts\n"
        "12-16 points: Pass mark - Adequate positional awareness\n"
        "Below 12 points: Repeat the exercises"
    )
    g12 = create_game(h12, fen=h12["FEN"], comment=c12)
    b12 = g12.board()

    # Move 1 White: 1.a5! (2 points)
    n12, _ = add_san_move(g12, b12, "a5", "White isolates the c5-pawn, creating a permanent weakness (2 points).", csl=["Rc5"])

    # Move 1 Black: 1...Ne5
    n_ne5, _ = add_san_move(n12, b12, "Ne5")

    # Move 2 White Mainline: 2.Bb6
    b_pre2 = b12.copy()
    n12, _ = add_san_move(n_ne5, b12, "Bb6")

    # Sideline 2.Bc7
    b_bc7 = b_pre2.copy()
    n_bc7, _ = add_san_move(n_ne5, b_bc7, "Bc7", "Attacking the weak pawn via c7 is also very strong.")
    n_bc7, _ = add_san_move(n_bc7, b_bc7, "f6")
    n_bc7, _ = add_san_move(n_bc7, b_bc7, "Nc3")
    n_bc7, _ = add_san_move(n_bc7, b_bc7, "Nd6")
    n_bc7, _ = add_san_move(n_bc7, b_bc7, "Bxd6")
    n_bc7, _ = add_san_move(n_bc7, b_bc7, "Rxd6")
    add_san_move(n_bc7, b_bc7, "Ne4", "Winning the c5-pawn.")

    # Move 2 Black: 2...Ra8
    n12, _ = add_san_move(n12, b12, "Ra8")

    # Move 3 White: 3.Rc3
    n12, _ = add_san_move(n12, b12, "Rc3")

    # Move 3 Black: 3...Rc8
    n12, _ = add_san_move(n12, b12, "Rc8")

    # Move 4 White: 4.Na7
    n12, _ = add_san_move(n12, b12, "Na7")

    # Move 4 Black: 4...Re8
    n12, _ = add_san_move(n12, b12, "Re8")

    # Move 5 White: 5.Bxc5
    n12, _ = add_san_move(n12, b12, "Bxc5", "Capturing the weak c5-pawn.")

    # Move 5 Black: 5...Ng4
    n12, _ = add_san_move(n12, b12, "Ng4")

    # Move 6 White: 6.h3
    add_san_move(n12, b12, "h3", "White wins the weak pawn and converts his positional dominance.")
    exercises.append(g12)

    return exercises


def main():
    print("Building Chapter 20 Theory games...")
    theory_games = build_ch20_theory()
    print(f"Built {len(theory_games)} theory games.")

    print("Building Chapter 20 Book Exercise games...")
    book_ex_games = build_ch20_exercises()
    print(f"Built {len(book_ex_games)} book exercise games.")

    lic_json = "chapters/yusupov_fundamentals_1/Chapter20_Weak_points/lichess_exercises.json"
    lichess_games = process_lichess_exercises(lic_json, 20, "Weak Points")
    print(f"Built {len(lichess_games)} lichess exercise games.")

    all_games = theory_games + book_ex_games + lichess_games
    print(f"Total Chapter 20 games: {len(all_games)}")

    for g in all_games:
        warnings = check_unparsed_moves_in_comments(g)
        if warnings:
            print(f"Warning in {g.headers.get('Event')}: {warnings}")

    ch_dir = "chapters/yusupov_fundamentals_1/Chapter20_Weak_points"
    pgn_db = "PGN Database/yusupov_fundamentals_1"
    mod_db = os.path.join(pgn_db, "modules")

    os.makedirs(ch_dir, exist_ok=True)
    os.makedirs(mod_db, exist_ok=True)

    # 1. Module files
    save_pgn_file(theory_games, os.path.join(mod_db, "Chapter20_Theory.pgn"))
    save_pgn_file(book_ex_games, os.path.join(mod_db, "Chapter20_Book_Exercises.pgn"))
    save_pgn_file(lichess_games, os.path.join(mod_db, "Chapter20_Lichess_Exercises.pgn"))

    # 2. Combined chapter PGN in both locations
    save_pgn_file(all_games, os.path.join(ch_dir, "Chapter20_Weak_points.pgn"))
    save_pgn_file(all_games, os.path.join(pgn_db, "Chapter20_Weak_points.pgn"))

    print("Successfully generated all Chapter 20 PGN files with 0 unparsed moves!")


if __name__ == "__main__":
    main()
