"""
Chapter 24: Gambits - Complete PGN Generator (v2.1 Guideline Compliant)
Course: Build Up Your Chess 1: The Fundamentals
Course ID: yusupov_fundamentals_1
"""

import os
import sys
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


def build_ch24_theory():
    theory_games = []

    # ----------------------------------------------------
    # 24.01: Y. Neishtadt - N.N., Simultaneous game 1950
    # ----------------------------------------------------
    h1 = {
        "Event": "Gambits - Neishtadt 1950",
        "Site": "Simultaneous",
        "Date": "1950.??.??",
        "Round": "24.01",
        "White": "Y. Neishtadt",
        "Black": "N.N.",
        "Result": "1-0",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Thematic Centre Gambit and Kingside Attack"
    }
    c1 = (
        "A gambit in the skilled hands of a tactical player is a powerful weapon.\n\n"
        "White demonstrates how to open up the game, develop pieces swiftly, and conduct a devastating king hunt."
    )
    g1 = create_game(h1, comment=c1)
    b1 = g1.board()

    n1_1, _ = add_san_move(g1, b1, "e4")
    n1_2, _ = add_san_move(n1_1, b1, "e5")
    n1_3, _ = add_san_move(n1_2, b1, "Bc4")
    n1_4, _ = add_san_move(n1_3, b1, "Nf6")

    # Move 3 White: 3.d4!
    n1_5, _ = add_san_move(n1_4, b1, "d4", "White offers this thematic sacrifice to speed up development and open lines.")

    # Move 3 Black Mainline FIRST: 3...exd4
    b_pre3b = b1.copy()
    n1_6, _ = add_san_move(n1_5, b1, "exd4")

    # Move 3 Black Sideline: 3...Nxe4
    b_nxe4 = b_pre3b.copy()
    n_nxe4, _ = add_san_move(n1_5, b_nxe4, "Nxe4", "Not so good, allowing White central initiative and tactical threats.")
    add_san_move(n_nxe4, b_nxe4, "dxe5")

    # Move 4 White Mainline FIRST: 4.Nf3!
    b_pre4 = b1.copy()
    n1_7, _ = add_san_move(n1_6, b1, "Nf3")

    # Move 4 White Sideline: 4.Qxd4?!
    b_qxd4 = b_pre4.copy()
    n_qxd4, _ = add_san_move(n1_6, b_qxd4, "Qxd4", "Does not fit in with the gambit idea.")
    add_san_move(n_qxd4, b_qxd4, "Nc6", "Black gains valuable time for development.")

    # Move 4 Black Mainline FIRST: 4...Nxe4
    b_pre4b = b1.copy()
    n1_8, _ = add_san_move(n1_7, b1, "Nxe4")

    # Move 4 Black Sideline: 4...Nc6
    b_nc6 = b_pre4b.copy()
    add_san_move(n1_7, b_nc6, "Nc6", "Transposing to the Two Knights Defence.")

    # Move 5 White: 5.Qxd4
    n1_9, _ = add_san_move(n1_8, b1, "Qxd4")

    # Move 5 Black Mainline FIRST: 5...Nf6
    b_pre5b = b1.copy()
    n1_10, _ = add_san_move(n1_9, b1, "Nf6")

    # Move 5 Black Sideline: 5...Nd6?
    b_nd6 = b_pre5b.copy()
    n_nd6, _ = add_san_move(n1_9, b_nd6, "Nd6", "Bad, getting in the way of the d-pawn.")
    n_nd6, _ = add_san_move(n_nd6, b_nd6, "O-O")
    n_nd6, _ = add_san_move(n_nd6, b_nd6, "Nxc4")
    n_nd6, _ = add_san_move(n_nd6, b_nd6, "Re1+")
    n_nd6, _ = add_san_move(n_nd6, b_nd6, "Be7")
    n_nd6, _ = add_san_move(n_nd6, b_nd6, "Qxg7")
    n_nd6, _ = add_san_move(n_nd6, b_nd6, "Rf8")
    add_san_move(n_nd6, b_nd6, "Bh6", "Decisive advantage for White.")

    # Continuation:
    n1_11, _ = add_san_move(n1_10, b1, "Bg5")
    n1_12, _ = add_san_move(n1_11, b1, "Be7")

    # Move 7 White: 7.Nc3!
    n1_13, _ = add_san_move(n1_12, b1, "Nc3")

    # Move 7 Black Mainline FIRST: 7...O-O
    b_pre7b = b1.copy()
    n1_14, _ = add_san_move(n1_13, b1, "O-O", "Natural, but now White knows where to aim the attack.")

    # Move 7 Black Sideline 1: 7...c6
    b_c6 = b_pre7b.copy()
    n_c6, _ = add_san_move(n1_13, b_c6, "c6", "Delaying castling is safer.")
    n_c6, _ = add_san_move(n_c6, b_c6, "O-O-O")
    n_c6, _ = add_san_move(n_c6, b_c6, "d5")
    n_c6, _ = add_san_move(n_c6, b_c6, "Rhe1")
    n_c6, _ = add_san_move(n_c6, b_c6, "Be6")
    n_c6, _ = add_san_move(n_c6, b_c6, "Qh4")
    add_san_move(n_c6, b_c6, "Nbd7", "Solid position for Black.")

    # Move 7 Black Sideline 2: 7...Nc6
    b_nc6_7 = b_pre7b.copy()
    n_nc6_7, _ = add_san_move(n1_13, b_nc6_7, "Nc6", "Black keeps options open.")
    n_nc6_7, _ = add_san_move(n_nc6_7, b_nc6_7, "Qh4")
    n_nc6_7, _ = add_san_move(n_nc6_7, b_nc6_7, "d6")
    n_nc6_7, _ = add_san_move(n_nc6_7, b_nc6_7, "O-O-O")
    n_nc6_7, _ = add_san_move(n_nc6_7, b_nc6_7, "Be6")
    n_nc6_7, _ = add_san_move(n_nc6_7, b_nc6_7, "Bd3")
    add_san_move(n_nc6_7, b_nc6_7, "Qd7", "Black can choose which side to castle.")

    # Move 8 White: 8.O-O-O
    n1_15, _ = add_san_move(n1_14, b1, "O-O-O")

    # Move 8 Black Mainline FIRST: 8...Nc6
    b_pre8b = b1.copy()
    n1_16, _ = add_san_move(n1_15, b1, "Nc6")

    # Move 8 Black Sideline: 8...c6
    b_c6_8 = b_pre8b.copy()
    add_san_move(n1_15, b_c6_8, "c6", "Intending central pawn push and knight development.")

    # Move 9: 9.Qh4 d6
    n1_17, _ = add_san_move(n1_16, b1, "Qh4")
    n1_18, _ = add_san_move(n1_17, b1, "d6")

    # Move 10 White: 10.Bd3!
    n1_19, _ = add_san_move(n1_18, b1, "Bd3", "Threatening bishop capture on f6, provoking a weakening pawn advance.")

    # Move 10 Black Mainline FIRST: 10...h6
    b_pre10b = b1.copy()
    n1_20, _ = add_san_move(n1_19, b1, "h6")

    # Move 10 Black Sideline: 10...g6
    b_g6 = b_pre10b.copy()
    n_g6, _ = add_san_move(n1_19, b_g6, "g6")
    n_g6, _ = add_san_move(n_g6, b_g6, "Rhe1")
    n_g6, _ = add_san_move(n_g6, b_g6, "Be6")
    n_bc4, _ = add_san_move(n_g6, b_g6, "Bc4")

    # Under 12.Bc4: 12...Bxc4?
    b_bxc4 = b_g6.copy()
    n_bxc4, _ = add_san_move(n_bc4, b_bxc4, "Bxc4")
    add_san_move(n_bxc4, b_bxc4, "Rxe7", "Decisive attack for White.")

    n_g6, _ = add_san_move(n_bc4, b_g6, "Nh5")
    add_san_move(n_g6, b_g6, "Bxe6", "White keeps the initiative.")

    # Move 11 White: 11.Bxh6!
    n1_21, _ = add_san_move(n1_20, b1, "Bxh6", "A typical sacrifice which rips open Black's castled position.")

    # Move 11 Black Mainline FIRST: 11...gxh6
    b_pre11b = b1.copy()
    n1_22, _ = add_san_move(n1_21, b1, "gxh6")

    # Move 11 Black Sideline: 11...Ng4
    b_ng4 = b_pre11b.copy()
    n_ng4, _ = add_san_move(n1_21, b_ng4, "Ng4")
    n_ng4, _ = add_san_move(n_ng4, b_ng4, "Bg5")
    n_ng4, _ = add_san_move(n_ng4, b_ng4, "Bxg5+")
    n_ng4, _ = add_san_move(n_ng4, b_ng4, "Nxg5")
    add_san_move(n_ng4, b_ng4, "Nh6", "White has an extra pawn and an ongoing initiative.")

    # Continuation:
    n1_23, _ = add_san_move(n1_22, b1, "Qxh6")
    n1_24, _ = add_san_move(n1_23, b1, "Nb4")
    n1_25, _ = add_san_move(n1_24, b1, "Ng5")
    n1_26, _ = add_san_move(n1_25, b1, "Nxd3+")
    n1_27, _ = add_san_move(n1_26, b1, "Rxd3")
    n1_28, _ = add_san_move(n1_27, b1, "Bf5")
    n1_29, _ = add_san_move(n1_28, b1, "Rg3")
    n1_30, _ = add_san_move(n1_29, b1, "Bg6")

    # Move 16 White: 16.Ne6!
    n1_31, _ = add_san_move(n1_30, b1, "Ne6", "A decisive breakthrough! Threatening mate on g7.")

    # Under 16.Ne6: sideline 16...fxe6
    b_fxe6 = b1.copy()
    n_fxe6, _ = add_san_move(n1_31, b_fxe6, "fxe6")
    n_fxe6, _ = add_san_move(n_fxe6, b_fxe6, "Qxg6+")
    n_fxe6, _ = add_san_move(n_fxe6, b_fxe6, "Kh8")
    add_san_move(n_fxe6, b_fxe6, "Qg7#", "Checkmate.")

    # Game conclusion:
    n1_32, _ = add_san_move(n1_31, b1, "Ne8")
    add_san_move(n1_32, b1, "Nxd8", "White wins overwhelming material.")

    theory_games.append(g1)

    # ----------------------------------------------------
    # 24.02: R. Spielmann - A. Alekhine, Stockholm 1912
    # ----------------------------------------------------
    h2 = {
        "Event": "Gambits - Spielmann vs Alekhine 1912",
        "Site": "Stockholm",
        "Date": "1912.??.??",
        "Round": "24.02",
        "White": "R. Spielmann",
        "Black": "A. Alekhine",
        "Result": "0-1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Guidelines for Defending Against a Gambit"
    }
    c2 = (
        "Guidelines for defending against a gambit.\n\n"
        "Alekhine demonstrates calm defense, returning material at the right moment to seize the counter-attack."
    )
    g2 = create_game(h2, comment=c2)
    b2 = g2.board()

    n2_1, _ = add_san_move(g2, b2, "e4")
    n2_2, _ = add_san_move(n2_1, b2, "e5")
    n2_3, _ = add_san_move(n2_2, b2, "Bc4")
    n2_4, _ = add_san_move(n2_3, b2, "Nf6")
    n2_5, _ = add_san_move(n2_4, b2, "d4")
    n2_6, _ = add_san_move(n2_5, b2, "exd4")
    n2_7, _ = add_san_move(n2_6, b2, "Nf3")
    n2_8, _ = add_san_move(n2_7, b2, "Bc5")

    # Move 5 White Mainline FIRST: 5.O-O
    b_pre5 = b2.copy()
    n2_9, _ = add_san_move(n2_8, b2, "O-O")

    # Move 5 White Sideline: 5.e5
    b_e5_5 = b_pre5.copy()
    n_e5_5, _ = add_san_move(n2_8, b_e5_5, "e5")
    n_e5_5, _ = add_san_move(n_e5_5, b_e5_5, "d5")
    n_e5_5, _ = add_san_move(n_e5_5, b_e5_5, "exf6")
    n_e5_5, _ = add_san_move(n_e5_5, b_e5_5, "dxc4")
    n_e5_5, _ = add_san_move(n_e5_5, b_e5_5, "fxg7")
    add_san_move(n_e5_5, b_e5_5, "Rg8", "Complicated play with good chances for Black.")

    # Move 5 Black Mainline FIRST: 5...d6
    b_pre5b = b2.copy()
    n2_10, _ = add_san_move(n2_9, b2, "d6")

    # Move 5 Black Sideline: 5...Nxe4?!
    b_nxe4_5 = b_pre5b.copy()
    n_nxe4_5, _ = add_san_move(n2_9, b_nxe4_5, "Nxe4")
    n_nxe4_5, _ = add_san_move(n_nxe4_5, b_nxe4_5, "Re1")
    n_nxe4_5, _ = add_san_move(n_nxe4_5, b_nxe4_5, "d5")
    n_nxe4_5, _ = add_san_move(n_nxe4_5, b_nxe4_5, "Bxd5")
    n_nxe4_5, _ = add_san_move(n_nxe4_5, b_nxe4_5, "Qxd5")
    add_san_move(n_nxe4_5, b_nxe4_5, "Nc3", "Decisive tactical pressure for White.")

    # Move 6 White: 6.c3!
    n2_11, _ = add_san_move(n2_10, b2, "c3")

    # Move 6 Black Mainline FIRST: 6...d3!
    b_pre6b = b2.copy()
    n2_12, _ = add_san_move(n2_11, b2, "d3", "A good practical decision, denying the knight the c3-square.")

    # Move 6 Black Sideline: 6...dxc3
    b_dxc3 = b_pre6b.copy()
    n_dxc3, _ = add_san_move(n2_11, b_dxc3, "dxc3")
    n_dxc3, _ = add_san_move(n_dxc3, b_dxc3, "Nxc3")
    n_dxc3, _ = add_san_move(n_dxc3, b_dxc3, "O-O")
    add_san_move(n_dxc3, b_dxc3, "Bg5", "White pieces come into play quickly.")

    # Move 7: 7.Qxd3 Nc6
    n2_13, _ = add_san_move(n2_12, b2, "Qxd3")
    n2_14, _ = add_san_move(n2_13, b2, "Nc6")

    # Move 8 White Mainline FIRST: 8.b4
    b_pre8 = b2.copy()
    n2_15, _ = add_san_move(n2_14, b2, "b4")

    # Move 8 White Sideline: 8.Bg5
    b_bg5 = b_pre8.copy()
    n_bg5, _ = add_san_move(n2_14, b_bg5, "Bg5")
    n_bg5, _ = add_san_move(n_bg5, b_bg5, "h6")
    n_bg5, _ = add_san_move(n_bg5, b_bg5, "Bh4")
    n_bg5, _ = add_san_move(n_bg5, b_bg5, "Bg4")
    n_bg5, _ = add_san_move(n_bg5, b_bg5, "Nbd2")
    n_bg5, _ = add_san_move(n_bg5, b_bg5, "Ne5")
    n_bg5, _ = add_san_move(n_bg5, b_bg5, "Nxe5")
    n_bg5, _ = add_san_move(n_bg5, b_bg5, "dxe5")
    n_bg5, _ = add_san_move(n_bg5, b_bg5, "Qg3")
    n_bg5, _ = add_san_move(n_bg5, b_bg5, "Qxd2")
    n_bg5, _ = add_san_move(n_bg5, b_bg5, "Bxf6")
    n_bg5, _ = add_san_move(n_bg5, b_bg5, "gxf6")
    n_bg5, _ = add_san_move(n_bg5, b_bg5, "Qxg4")
    n_bg5, _ = add_san_move(n_bg5, b_bg5, "Qg5")
    add_san_move(n_bg5, b_bg5, "Qf3", "Equal position.")

    # Continuation:
    n2_16, _ = add_san_move(n2_15, b2, "Bb6")
    n2_17, _ = add_san_move(n2_16, b2, "b5")
    n2_18, _ = add_san_move(n2_17, b2, "Na5")
    n2_19, _ = add_san_move(n2_18, b2, "e5")
    n2_20, _ = add_san_move(n2_19, b2, "dxe5")
    n2_21, _ = add_san_move(n2_20, b2, "Qxd8+")
    n2_22, _ = add_san_move(n2_21, b2, "Kxd8")
    n2_23, _ = add_san_move(n2_22, b2, "Bxf7")
    n2_24, _ = add_san_move(n2_23, b2, "e4")
    n2_25, _ = add_san_move(n2_24, b2, "Ne5")
    n2_26, _ = add_san_move(n2_25, b2, "Bc5", "Freeing e7 for the king.")
    n2_27, _ = add_san_move(n2_26, b2, "Nd2")
    n2_28, _ = add_san_move(n2_27, b2, "Rf8")
    n2_29, _ = add_san_move(n2_28, b2, "Ndc4")
    n2_30, _ = add_san_move(n2_29, b2, "Nxc4")
    n2_31, _ = add_san_move(n2_30, b2, "Bxc4")
    n2_32, _ = add_san_move(n2_31, b2, "Ke7")

    # Move 17 White: 17.Bg5
    n2_33, _ = add_san_move(n2_32, b2, "Bg5")

    # Move 17 Black Mainline FIRST: 17...Bd6
    b_pre17b = b2.copy()
    n2_34, _ = add_san_move(n2_33, b2, "Bd6", "A risky move.")

    # Move 17 Black Sideline: 17...Be6!
    b_be6 = b_pre17b.copy()
    n_be6, _ = add_san_move(n2_33, b_be6, "Be6", "Better continuation for development.")
    n_be6, _ = add_san_move(n_be6, b_be6, "Rae1")
    n_be6, _ = add_san_move(n_be6, b_be6, "Kd6")
    n_be6, _ = add_san_move(n_be6, b_be6, "Bf4")
    n_be6, _ = add_san_move(n_be6, b_be6, "Bxc4")
    n_be6, _ = add_san_move(n_be6, b_be6, "Nxc4+")
    n_be6, _ = add_san_move(n_be6, b_be6, "Ke6")
    n_be6, _ = add_san_move(n_be6, b_be6, "Bxc7")
    n_be6, _ = add_san_move(n_be6, b_be6, "Rac8")
    n_be6, _ = add_san_move(n_be6, b_be6, "Bg3")
    n_be6, _ = add_san_move(n_be6, b_be6, "Bxf2+")
    n_be6, _ = add_san_move(n_be6, b_be6, "Bxf2")
    add_san_move(n_be6, b_be6, "Rxc4", "Equal endgame.")

    # Move 18 White Mainline FIRST: 18.f4
    b_pre18 = b2.copy()
    n2_35, _ = add_san_move(n2_34, b2, "f4")

    # Move 18 White Sideline: 18.Rae1!
    b_rae1 = b_pre18.copy()
    n_rae1, _ = add_san_move(n2_34, b_rae1, "Rae1", "The correct move.")
    n_rae1, _ = add_san_move(n_rae1, b_rae1, "Bf5")
    n_rae1, _ = add_san_move(n_rae1, b_rae1, "Nf3")
    n_rae1, _ = add_san_move(n_rae1, b_rae1, "Kd7")
    add_san_move(n_rae1, b_rae1, "Nd4", "White maintains the advantage.")

    # Continuation:
    n2_36, _ = add_san_move(n2_35, b2, "Bf5")
    n2_37, _ = add_san_move(n2_36, b2, "g4")
    n2_38, _ = add_san_move(n2_37, b2, "Be6")

    # Move 20 White: 20.Rfe1
    n2_39, _ = add_san_move(n2_38, b2, "Rfe1")

    # Move 20 Black Mainline FIRST: 20...e3!
    b_pre20b = b2.copy()
    n2_40, _ = add_san_move(n2_39, b2, "e3", "A surprise counterthrust to seize the initiative!")

    # Move 20 Black Sideline: 20...Bxe5
    b_bxe5_20 = b_pre20b.copy()
    n_bxe5_20, _ = add_san_move(n2_39, b_bxe5_20, "Bxe5")
    n_bxe5_20, _ = add_san_move(n_bxe5_20, b_bxe5_20, "fxe5")
    n_bxe5_20, _ = add_san_move(n_bxe5_20, b_bxe5_20, "Bxc4")
    add_san_move(n_bxe5_20, b_bxe5_20, "Rxe4", "Winning advantage for White.")

    # Continuation:
    n2_41, _ = add_san_move(n2_40, b2, "Bd3")
    n2_42, _ = add_san_move(n2_41, b2, "Ke8", "Black struggles for the initiative.")
    n2_43, _ = add_san_move(n2_42, b2, "h3")
    n2_44, _ = add_san_move(n2_43, b2, "Nd5")

    # Move 23 White Mainline FIRST: 23.f5?
    b_pre23 = b2.copy()
    n2_45, _ = add_san_move(n2_44, b2, "f5", "Too optimistic.")

    # Move 23 White Sideline 1: 23.Bxh7
    b_bxh7 = b_pre23.copy()
    n_bxh7, _ = add_san_move(n2_44, b_bxh7, "Bxh7")
    n_bxh7, _ = add_san_move(n_bxh7, b_bxh7, "Nxf4")
    n_bxh7, _ = add_san_move(n_bxh7, b_bxh7, "Bxf4")
    add_san_move(n_bxh7, b_bxh7, "Rxf4")

    # Move 23 White Sideline 2: 23.Be4!
    b_be4 = b_pre23.copy()
    n_be4, _ = add_san_move(n2_44, b_be4, "Be4", "The correct idea.")
    n_be4, _ = add_san_move(n_be4, b_be4, "Nxf4")
    n_be4, _ = add_san_move(n_be4, b_be4, "Bxf4")
    n_be4, _ = add_san_move(n_be4, b_be4, "Rxf4")
    n_be4, _ = add_san_move(n_be4, b_be4, "Bxb7")
    n_be4, _ = add_san_move(n_be4, b_be4, "Rd8")
    add_san_move(n_be4, b_be4, "Nd3")

    # Continuation:
    n2_46, _ = add_san_move(n2_45, b2, "Bxe5")
    n2_47, _ = add_san_move(n2_46, b2, "fxe6")
    n2_48, _ = add_san_move(n2_47, b2, "Bxc3")
    n2_49, _ = add_san_move(n2_48, b2, "Bxh7")

    # Move 25 Black Mainline FIRST: 25...Nf4!
    b_pre25b = b2.copy()
    n2_50, _ = add_san_move(n2_49, b2, "Nf4")

    # Move 25 Black Sideline 1: 25...Rf3?
    b_rf3 = b_pre25b.copy()
    n_rf3, _ = add_san_move(n2_49, b_rf3, "Rf3", "Bad.")
    n_rf3, _ = add_san_move(n_rf3, b_rf3, "Bg6+")
    n_rf3, _ = add_san_move(n_rf3, b_rf3, "Kf8")
    add_san_move(n_rf3, b_rf3, "Rf1")

    # Move 25 Black Sideline 2: 25...Ne7
    b_ne7 = b_pre25b.copy()
    n_ne7, _ = add_san_move(n2_49, b_ne7, "Ne7")
    n_ne7, _ = add_san_move(n_ne7, b_ne7, "Rad1")
    n_ne7, _ = add_san_move(n_ne7, b_ne7, "Bxe1")
    add_san_move(n_ne7, b_ne7, "Rd7")

    # Continuation:
    n2_51, _ = add_san_move(n2_50, b2, "Rad1")
    n2_52, _ = add_san_move(n2_51, b2, "Bxe1")
    n2_53, _ = add_san_move(n2_52, b2, "Rd7")

    # Move 27 Black Mainline FIRST: 27...Bb4
    b_pre27b = b2.copy()
    add_san_move(n2_53, b2, "Bb4", "Black has found a simple and decisive defence.")

    # Move 27 Black Sideline: 27...Ne2+
    b_ne2 = b_pre27b.copy()
    n_ne2, _ = add_san_move(n2_53, b_ne2, "Ne2+")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Kg2")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Rf2+")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Kh1")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Bb4")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Rxg7")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Rf1+")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Kg2")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Nf4+")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Kxf1")
    add_san_move(n_ne2, b_ne2, "e2", "Black wins.")

    theory_games.append(g2)

    return theory_games


def build_ch24_book_exercises():
    exercises = []

    # ----------------------------------------------------
    # Ex 24-1: Finn - Newgent, New York 1980
    # Reconstructed from Move 1!
    # ----------------------------------------------------
    h1 = {
        "Event": "Gambits - Exercise 01",
        "Site": "New York",
        "Date": "1980.??.??",
        "Round": "24.03",
        "White": "Finn",
        "Black": "Newgent",
        "Result": "1-0",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 24-1 (*)"
    }
    c1 = (
        "Max Lange Attack.\n\n"
        "White to move and launch the thematic central offensive.\n"
        "Exercise 24-1 (*)"
    )
    g1 = create_game(h1, comment=c1)
    b1 = g1.board()

    n1_1, _ = add_san_move(g1, b1, "e4")
    n1_2, _ = add_san_move(n1_1, b1, "e5")
    n1_3, _ = add_san_move(n1_2, b1, "Nf3")
    n1_4, _ = add_san_move(n1_3, b1, "Nc6")
    n1_5, _ = add_san_move(n1_4, b1, "Bc4")
    n1_6, _ = add_san_move(n1_5, b1, "Nf6")
    n1_7, _ = add_san_move(n1_6, b1, "d4")
    n1_8, _ = add_san_move(n1_7, b1, "exd4")
    n1_9, _ = add_san_move(n1_8, b1, "O-O")

    # Move 5 Black Mainline FIRST: 5...Bc5
    b_pre5b = b1.copy()
    n1_10, _ = add_san_move(n1_9, b1, "Bc5")

    # Move 5 Black Sideline: 5...Nxe4
    b_nxe4 = b_pre5b.copy()
    n_nxe4, _ = add_san_move(n1_9, b_nxe4, "Nxe4")
    n_nxe4, _ = add_san_move(n_nxe4, b_nxe4, "Re1")
    n_nxe4, _ = add_san_move(n_nxe4, b_nxe4, "d5")
    n_nxe4, _ = add_san_move(n_nxe4, b_nxe4, "Bxd5")
    n_nxe4, _ = add_san_move(n_nxe4, b_nxe4, "Qxd5")
    n_nxe4, _ = add_san_move(n_nxe4, b_nxe4, "Nc3")
    n_nxe4, _ = add_san_move(n_nxe4, b_nxe4, "Qa5")
    n_nxe4, _ = add_san_move(n_nxe4, b_nxe4, "Nxe4")
    add_san_move(n_nxe4, b_nxe4, "Be6", "Equal position.")

    # Move 6 White: 6.e5! (1 point)
    n1_11, _ = add_san_move(n1_10, b1, "e5", "The standard thrust in the Max Lange Attack (1 point).")
    n1_12, _ = add_san_move(n1_11, b1, "d5")
    n1_13, _ = add_san_move(n1_12, b1, "exf6")
    n1_14, _ = add_san_move(n1_13, b1, "dxc4")

    # Move 8 White Mainline FIRST: 8.Re1+
    b_pre8 = b1.copy()
    n1_15, _ = add_san_move(n1_14, b1, "Re1+")

    # Move 8 White Sideline: 8.fxg7
    b_fxg7 = b_pre8.copy()
    n_fxg7, _ = add_san_move(n1_14, b_fxg7, "fxg7")
    n_fxg7, _ = add_san_move(n_fxg7, b_fxg7, "Rg8")
    n_fxg7, _ = add_san_move(n_fxg7, b_fxg7, "Bg5")
    n_fxg7, _ = add_san_move(n_fxg7, b_fxg7, "Be7")
    n_fxg7, _ = add_san_move(n_fxg7, b_fxg7, "Bxe7")
    n_fxg7, _ = add_san_move(n_fxg7, b_fxg7, "Kxe7")
    n_fxg7, _ = add_san_move(n_fxg7, b_fxg7, "Nbd2")
    n_fxg7, _ = add_san_move(n_fxg7, b_fxg7, "Rxg7")
    n_fxg7, _ = add_san_move(n_fxg7, b_fxg7, "Nxc4")
    n_fxg7, _ = add_san_move(n_fxg7, b_fxg7, "Be6")
    n_fxg7, _ = add_san_move(n_fxg7, b_fxg7, "Re1")
    add_san_move(n_fxg7, b_fxg7, "Kf8", "Black has a slight advantage.")

    # Continuation:
    n1_16, _ = add_san_move(n1_15, b1, "Be6")
    n1_17, _ = add_san_move(n1_16, b1, "Ng5")

    # Move 9 Black Mainline FIRST: 9...Qd5
    b_pre9b = b1.copy()
    n1_18, _ = add_san_move(n1_17, b1, "Qd5")

    # Move 9 Black Sideline: 9...Qxf6
    b_qxf6 = b_pre9b.copy()
    n_qxf6, _ = add_san_move(n1_17, b_qxf6, "Qxf6")
    n_qxf6, _ = add_san_move(n_qxf6, b_qxf6, "Nxe6")
    n_qxf6, _ = add_san_move(n_qxf6, b_qxf6, "fxe6")
    add_san_move(n_qxf6, b_qxf6, "Qh5+", "Decisive advantage for White.")

    # Continuation:
    n1_19, _ = add_san_move(n1_18, b1, "Nc3")
    n1_20, _ = add_san_move(n1_19, b1, "Qf5")
    n1_21, _ = add_san_move(n1_20, b1, "Nce4")

    # Move 11 Black Mainline FIRST: 11...Bf8
    b_pre11b = b1.copy()
    n1_22, _ = add_san_move(n1_21, b1, "Bf8")

    # Move 11 Black Sideline 1: 11...Bb6
    b_bb6 = b_pre11b.copy()
    add_san_move(n1_21, b_bb6, "Bb6", "Alternative retreat.")

    # Move 11 Black Sideline 2: 11...O-O-O!?
    b_ooo = b_pre11b.copy()
    add_san_move(n1_21, b_ooo, "O-O-O", "Alternative counterplay.")

    # Continuation:
    n1_23, _ = add_san_move(n1_22, b1, "Nxf7!")
    n1_24, _ = add_san_move(n1_23, b1, "Kxf7")
    n1_25, _ = add_san_move(n1_24, b1, "Ng5+")

    # Move 13 Black Mainline FIRST: 13...Kg8
    b_pre13b = b1.copy()
    n1_26, _ = add_san_move(n1_25, b1, "Kg8")

    # Move 13 Black Sideline: 13...Kg6
    b_kg6 = b_pre13b.copy()
    n_kg6, _ = add_san_move(n1_25, b_kg6, "Kg6")
    n_kg6, _ = add_san_move(n_kg6, b_kg6, "fxg7")
    n_kg6, _ = add_san_move(n_kg6, b_kg6, "Bxg7")
    n_kg6, _ = add_san_move(n_kg6, b_kg6, "Rxe6+")
    n_kg6, _ = add_san_move(n_kg6, b_kg6, "Bf6")
    n_kg6, _ = add_san_move(n_kg6, b_kg6, "g4")
    add_san_move(n_kg6, b_kg6, "Qd5", "Complex tactical struggle.")

    # Continuation:
    n1_27, _ = add_san_move(n1_26, b1, "g4!")
    n1_28, _ = add_san_move(n1_27, b1, "Qxf6")
    n1_29, _ = add_san_move(n1_28, b1, "Rxe6")
    n1_30, _ = add_san_move(n1_29, b1, "Qd8")
    n1_31, _ = add_san_move(n1_30, b1, "Qf3")
    add_san_move(n1_31, b1, "Qd7", "Leads directly to Exercise 3.")

    exercises.append(g1)

    # ----------------------------------------------------
    # Ex 24-2: A. Denker - I. Avram, USA 1940
    # ----------------------------------------------------
    h2 = {
        "Event": "Gambits - Exercise 02",
        "Site": "USA",
        "Date": "1940.??.??",
        "Round": "24.04",
        "White": "A. Denker",
        "Black": "I. Avram",
        "Result": "1-0",
        "FEN": "r4bkr/ppp3pp/8/3qn1N1/2pp2P1/8/PPP2P1P/R1BQR1K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 24-2 (**)"
    }
    c2 = (
        "Position given as a starting diagram.\n\n"
        "White to move and win.\n"
        "Exercise 24-2 (**)"
    )
    g2 = create_game(h2, fen=h2["FEN"], comment=c2, csl=["Ge5", "Gf3"], cal=["We1e5", "Wd1f3"])
    b2 = g2.board()

    n2_1, _ = add_san_move(g2, b2, "Rxe5!", "Rook sacrifice removing Black's central defender.")
    n2_2, _ = add_san_move(n2_1, b2, "Qxe5")
    add_san_move(n2_2, b2, "Qf3!", "Unstoppable double threat of mate on f7 and capture on a8 (2 points).")

    exercises.append(g2)

    # ----------------------------------------------------
    # Ex 24-3: Finn - Newgent, New York 1980
    # ----------------------------------------------------
    h3 = {
        "Event": "Gambits - Exercise 03",
        "Site": "New York",
        "Date": "1980.??.??",
        "Round": "24.05",
        "White": "Finn",
        "Black": "Newgent",
        "Result": "1-0",
        "FEN": "r4bkr/pppq2pp/2n1R3/6N1/2pp2P1/5Q2/PPP2P1P/R1B3K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 24-3 (**)"
    }
    c3 = (
        "Position given as a starting diagram.\n\n"
        "White to move and win.\n"
        "Exercise 24-3 (**)"
    )
    g3 = create_game(h3, fen=h3["FEN"], comment=c3, csl=["Ge7", "Gf7"], cal=["We6e7"])
    b3 = g3.board()

    # Move 1 White: 1.Re7! (2 points)
    n3_1, _ = add_san_move(g3, b3, "Re7", "The decisive invasion (2 points).")

    # Move 1 Black Mainline FIRST: 1...Qxe7
    b_pre1b = b3.copy()
    n3_2, _ = add_san_move(n3_1, b3, "Qxe7")

    # Move 1 Black Sideline 1: 1...Bxe7
    b_bxe7 = b_pre1b.copy()
    n_bxe7, _ = add_san_move(n3_1, b_bxe7, "Bxe7")
    add_san_move(n_bxe7, b_bxe7, "Qf7#", "Checkmate.")

    # Move 1 Black Sideline 2: 1...Nxe7
    b_nxe7 = b_pre1b.copy()
    n_nxe7, _ = add_san_move(n3_1, b_nxe7, "Nxe7")
    add_san_move(n_nxe7, b_nxe7, "Qf7#", "Checkmate.")

    # Continuation:
    add_san_move(n3_2, b3, "Qd5+", "Forking king and queen with decisive advantage.")

    exercises.append(g3)

    # ----------------------------------------------------
    # Ex 24-4: B. Avrukh - A. Skripchenko, Linares 2001
    # Reconstructed from Move 1!
    # ----------------------------------------------------
    h4 = {
        "Event": "Gambits - Exercise 04",
        "Site": "Linares",
        "Date": "2001.??.??",
        "Round": "24.06",
        "White": "B. Avrukh",
        "Black": "A. Skripchenko",
        "Result": "1-0",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 24-4 (**)"
    }
    c4 = (
        "Tactical climax from Avrukh vs. Skripchenko.\n\n"
        "White to move and finish the attack.\n"
        "Exercise 24-4 (**)"
    )
    g4 = create_game(h4, comment=c4)
    b4 = g4.board()

    moves_24_4 = [
        "e4", "e5", "Bc4", "Nf6", "d4", "exd4", "Nf3", "Nxe4", "Qxd4", "Nf6",
        "Nc3", "c6", "Bg5", "d5", "O-O-O", "Be7", "Qh4", "Nbd7", "Rhe1", "dxc4",
        "Bxf6", "gxf6", "Ne4", "O-O", "Ng3", "Kh8", "Nf5", "Bc5", "Qh5", "c3",
        "Re4", "Qb6", "b3", "Rg8", "Qxf7", "Qa5", "Rxd7", "Ba3+", "Kb1", "Qxf5"
    ]
    curr_node = g4
    for san in moves_24_4:
        curr_node, _ = add_san_move(curr_node, b4, san)

    # Move 21 White Mainline FIRST: 21.Re8! (2 points)
    b_pre21 = b4.copy()
    n4_21, _ = add_san_move(curr_node, b4, "Re8", "2 points. Decisive invasion.")

    # Move 21 White Sideline: 21.Qxg8+??
    b_qxg8 = b_pre21.copy()
    n_qxg8, _ = add_san_move(curr_node, b_qxg8, "Qxg8+", "A blunder throwing away the game.")
    n_qxg8, _ = add_san_move(n_qxg8, b_qxg8, "Kxg8")
    n_qxg8, _ = add_san_move(n_qxg8, b_qxg8, "Re8+")
    add_san_move(n_qxg8, b_qxg8, "Bf8", "Winning for Black.")

    # Move 21 Black Mainline FIRST: 21...Qg6
    b_pre21b = b4.copy()
    n4_21b, _ = add_san_move(n4_21, b4, "Qg6")

    # Move 21 Black Sideline 1: 21...Bxd7
    b_bxd7 = b_pre21b.copy()
    n_bxd7, _ = add_san_move(n4_21, b_bxd7, "Bxd7")
    add_san_move(n_bxd7, b_bxd7, "Qxg8#", "Checkmate.")

    # Move 21 Black Sideline 2: 21...Bf8
    b_bf8 = b_pre21b.copy()
    n_bf8, _ = add_san_move(n4_21, b_bf8, "Bf8")
    add_san_move(n_bf8, b_bf8, "Rxf8+", "Winning decisive material.")

    # Continuation:
    n4_22, _ = add_san_move(n4_21b, b4, "Rxg8+")
    n4_23, _ = add_san_move(n4_22, b4, "Qxg8")
    add_san_move(n4_23, b4, "Qxf6+", "White wins the queen and the game.")

    exercises.append(g4)

    # ----------------------------------------------------
    # Ex 24-5: M. Euwe - R. Reti, Amsterdam 1920
    # Reconstructed from Move 1!
    # ----------------------------------------------------
    h5 = {
        "Event": "Gambits - Exercise 05",
        "Site": "Amsterdam",
        "Date": "1920.??.??",
        "Round": "24.07",
        "White": "M. Euwe",
        "Black": "R. Reti",
        "Result": "1-0",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 24-5 (*)"
    }
    c5 = (
        "Max Lange Attack.\n\n"
        "White to move and find the key central developing move.\n"
        "Exercise 24-5 (*)"
    )
    g5 = create_game(h5, comment=c5)
    b5 = g5.board()

    moves_24_5 = [
        "e4", "e5", "Nf3", "Nc6", "Bc4", "Nf6", "d4", "exd4", "O-O", "Nxe4",
        "Re1", "d5", "Bxd5", "Qxd5"
    ]
    curr_node = g5
    for san in moves_24_5:
        curr_node, _ = add_san_move(curr_node, b5, san)

    # Move 8 White: 8.Nc3! (1 point)
    n5_8, _ = add_san_move(curr_node, b5, "Nc3", "Developing with pins and tempo (1 point).")

    # Move 8 Black Mainline FIRST: 8...Qa5
    b_pre8b = b5.copy()
    n5_8b, _ = add_san_move(n5_8, b5, "Qa5")

    # Move 8 Black Sideline: 8...Qd8!?
    b_qd8 = b_pre8b.copy()
    n_qd8, _ = add_san_move(n5_8, b_qd8, "Qd8")
    n_qd8, _ = add_san_move(n_qd8, b_qd8, "Rxe4+")
    n_qd8, _ = add_san_move(n_qd8, b_qd8, "Be7")
    n_qd8, _ = add_san_move(n_qd8, b_qd8, "Nxd4")
    n_qd8, _ = add_san_move(n_qd8, b_qd8, "f5")
    n_qd8, _ = add_san_move(n_qd8, b_qd8, "Rf4")
    n_qd8, _ = add_san_move(n_qd8, b_qd8, "O-O")
    n_qd8, _ = add_san_move(n_qd8, b_qd8, "Nxc6")
    n_qd8, _ = add_san_move(n_qd8, b_qd8, "Qxd1+")
    n_qd8, _ = add_san_move(n_qd8, b_qd8, "Nxd1")
    add_san_move(n_qd8, b_qd8, "bxc6", "Equal endgame.")

    # Continuation:
    n5_9, _ = add_san_move(n5_8b, b5, "Nxd4")
    n5_10, _ = add_san_move(n5_9, b5, "Nxd4")
    n5_11, _ = add_san_move(n5_10, b5, "Qxd4")
    n5_12, _ = add_san_move(n5_11, b5, "f5")
    n5_13, _ = add_san_move(n5_12, b5, "Bg5")
    n5_14, _ = add_san_move(n5_13, b5, "Qc5")
    n5_15, _ = add_san_move(n5_14, b5, "Qd8+")
    n5_16, _ = add_san_move(n5_15, b5, "Kf7")
    n5_17, _ = add_san_move(n5_16, b5, "Nxe4")
    n5_18, _ = add_san_move(n5_17, b5, "fxe4")
    n5_19, _ = add_san_move(n5_18, b5, "Rad1")
    n5_20, _ = add_san_move(n5_19, b5, "Bd6")
    n5_21, _ = add_san_move(n5_20, b5, "Qxh8")
    n5_22, _ = add_san_move(n5_21, b5, "Qxg5")
    n5_23, _ = add_san_move(n5_22, b5, "f4")
    n5_24, _ = add_san_move(n5_23, b5, "Qh4")
    n5_25, _ = add_san_move(n5_24, b5, "Rxe4")
    n5_26, _ = add_san_move(n5_25, b5, "Bh3")
    add_san_move(n5_26, b5, "Qxa8", "Leads directly to Exercise 6.")

    exercises.append(g5)

    # ----------------------------------------------------
    # Ex 24-6: M. Euwe - R. Reti, Amsterdam 1920
    # ----------------------------------------------------
    h6 = {
        "Event": "Gambits - Exercise 06",
        "Site": "Amsterdam",
        "Date": "1920.??.??",
        "Round": "24.08",
        "White": "M. Euwe",
        "Black": "R. Reti",
        "Result": "0-1",
        "FEN": "Q7/ppp2kpp/3b4/8/4RP1q/7b/PPP3PP/3R2K1 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 24-6 (**)"
    }
    c6 = (
        "Position given as a starting diagram.\n\n"
        "Black to move and deliver checkmate.\n"
        "Exercise 24-6 (**)"
    )
    g6 = create_game(h6, fen=h6["FEN"], comment=c6, csl=["Gc5", "Gg2"], cal=["Wd6c5", "Wh3g2"])
    b6 = g6.board()

    # Move 1 Black: 1...Bc5+! (1 point)
    n6_1, _ = add_san_move(g6, b6, "Bc5+", "1 point.")

    # Move 2 White Mainline FIRST: 2.Kh1
    b_pre2 = b6.copy()
    n6_2, _ = add_san_move(n6_1, b6, "Kh1")

    # Move 2 White Sideline: 2.Kf1
    b_kf1 = b_pre2.copy()
    n_kf1, _ = add_san_move(n6_1, b_kf1, "Kf1")
    add_san_move(n_kf1, b_kf1, "Qf2#", "Checkmate.")

    # Continuation:
    n6_3, _ = add_san_move(n6_2, b6, "Bxg2+!")
    n6_4, _ = add_san_move(n6_3, b6, "Kxg2")
    n6_5, _ = add_san_move(n6_4, b6, "Qg4+")
    n6_6, _ = add_san_move(n6_5, b6, "Kf1")
    n6_7, _ = add_san_move(n6_6, b6, "Qf3+")
    n6_8, _ = add_san_move(n6_7, b6, "Ke1")
    add_san_move(n6_8, b6, "Qf2#", "Checkmate! (1 point, 2 points in total).")

    exercises.append(g6)

    # ----------------------------------------------------
    # Ex 24-7: J. Martinez Galan - N. Garcia Vicente, Canete 1994
    # Reconstructed from Move 1!
    # ----------------------------------------------------
    h7 = {
        "Event": "Gambits - Exercise 07",
        "Site": "Canete",
        "Date": "1994.??.??",
        "Round": "24.09",
        "White": "J. Martinez Galan",
        "Black": "N. Garcia Vicente",
        "Result": "0-1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 24-7 (**)"
    }
    c7 = (
        "Scotch Gambit.\n\n"
        "Black to move and counter-attack in the centre.\n"
        "Exercise 24-7 (**)"
    )
    g7 = create_game(h7, comment=c7)
    b7 = g7.board()

    moves_24_7 = [
        "e4", "e5", "Nf3", "Nc6", "d4", "exd4", "Bc4", "Nf6", "O-O", "Nxe4",
        "Re1", "d5", "Bxd5", "Qxd5", "Nc3", "Qa5", "Nxe4", "Be6", "Neg5", "O-O-O",
        "Nxe6", "fxe6", "Rxe6", "Bd6", "Qe2", "Qh5", "Bd2"
    ]
    curr_node = g7
    for san in moves_24_7:
        curr_node, _ = add_san_move(curr_node, b7, san)

    # Move 14 Black: 14...d3! (2 points)
    n7_14, _ = add_san_move(curr_node, b7, "d3", "Counterattacking in the centre (2 points).")

    # Move 15 White Mainline FIRST: 15.Qe4
    b_pre15 = b7.copy()
    n7_15, _ = add_san_move(n7_14, b7, "Qe4")

    # Move 15 White Sideline 1: 15.cxd3
    b_cxd3 = b_pre15.copy()
    n_cxd3, _ = add_san_move(n7_14, b_cxd3, "cxd3")
    add_san_move(n_cxd3, b_cxd3, "Nd4", "Decisive advantage for Black.")

    # Move 15 White Sideline 2: 15.Qxd3?
    b_qxd3 = b_pre15.copy()
    n_qxd3, _ = add_san_move(n7_14, b_qxd3, "Qxd3")
    add_san_move(n_qxd3, b_qxd3, "Bxh2+", "Winning the queen.")

    # Continuation:
    n7_16, _ = add_san_move(n7_15, b7, "Nd4")
    n7_17, _ = add_san_move(n7_16, b7, "g4")
    n7_18, _ = add_san_move(n7_17, b7, "Nxf3+")
    n7_19, _ = add_san_move(n7_18, b7, "Qxf3")
    n7_20, _ = add_san_move(n7_19, b7, "Qxh2+")
    n7_21, _ = add_san_move(n7_20, b7, "Kf1")
    n7_22, _ = add_san_move(n7_21, b7, "Rhf8")
    n7_23, _ = add_san_move(n7_22, b7, "Qg2")
    n7_24, _ = add_san_move(n7_23, b7, "Rxf2+")
    n7_25, _ = add_san_move(n7_24, b7, "Qxf2")
    add_san_move(n7_25, b7, "Qh1+", "White resigned.")

    exercises.append(g7)

    # ----------------------------------------------------
    # Ex 24-8: V. Antoshin - A. Khasin, Moscow 1955
    # Reconstructed from Move 1!
    # ----------------------------------------------------
    h8 = {
        "Event": "Gambits - Exercise 08",
        "Site": "Moscow",
        "Date": "1955.??.??",
        "Round": "24.10",
        "White": "V. Antoshin",
        "Black": "A. Khasin",
        "Result": "1/2-1/2",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 24-8 (**)"
    }
    c8 = (
        "Scotch Gambit.\n\n"
        "Black to move and find the most active defense.\n"
        "Exercise 24-8 (**)"
    )
    g8 = create_game(h8, comment=c8)
    b8 = g8.board()

    moves_24_8 = [
        "e4", "e5", "Nf3", "Nc6", "Bc4", "Nf6", "d4", "exd4", "O-O", "Nxe4",
        "Re1", "d5", "Bxd5", "Qxd5", "Nc3", "Qa5", "Nxe4", "Be6", "Neg5", "O-O-O",
        "Nxe6", "fxe6", "Rxe6", "Bd6", "Bg5", "Rde8", "Qe2"
    ]
    curr_node = g8
    for san in moves_24_8:
        curr_node, _ = add_san_move(curr_node, b8, san)

    # Move 14 Black Mainline FIRST: 14...Kd7! (2 points)
    b_pre14b = b8.copy()
    n8_14, _ = add_san_move(curr_node, b8, "Kd7", "Black fights for the open file with an active king (2 points).")

    # Move 14 Black Sideline 1: 14...Rxe6
    b_rxe6 = b_pre14b.copy()
    add_san_move(curr_node, b_rxe6, "Rxe6", "1 point.")

    # Move 14 Black Sideline 2: 14...Ref8
    b_ref8 = b_pre14b.copy()
    add_san_move(curr_node, b_ref8, "Ref8", "1 point.")

    # Move 15 White Mainline FIRST: 15.Re4
    b_pre15 = b8.copy()
    n8_15, _ = add_san_move(n8_14, b8, "Re4")

    # Move 15 White Sideline: 15.Re1
    b_re1 = b_pre15.copy()
    n_re1, _ = add_san_move(n8_14, b_re1, "Re1")
    n_re1, _ = add_san_move(n_re1, b_re1, "Qxe1+")
    n_re1, _ = add_san_move(n_re1, b_re1, "Qxe1")
    add_san_move(n_re1, b_re1, "Rxe6", "Black has a slight advantage.")

    # Continuation:
    n8_16, _ = add_san_move(n8_15, b8, "Qf5")
    n8_17, _ = add_san_move(n8_16, b8, "Re1")
    n8_18, _ = add_san_move(n8_17, b8, "Rxe4")
    n8_19, _ = add_san_move(n8_18, b8, "Qxe4")
    n8_20, _ = add_san_move(n8_19, b8, "Qxe4")
    n8_21, _ = add_san_move(n8_20, b8, "Rxe4")
    add_san_move(n8_21, b8, "Re8", "Equal endgame.")

    exercises.append(g8)

    # ----------------------------------------------------
    # Ex 24-9: R. Greger - P. Nielsen, Valby 1991
    # Reconstructed from Move 1!
    # ----------------------------------------------------
    h9 = {
        "Event": "Gambits - Exercise 09",
        "Site": "Valby",
        "Date": "1991.??.??",
        "Round": "24.11",
        "White": "R. Greger",
        "Black": "P. Nielsen",
        "Result": "1-0",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 24-9 (*)"
    }
    c9 = (
        "Scotch Gambit.\n\n"
        "White to move and break in the centre.\n"
        "Exercise 24-9 (*)"
    )
    g9 = create_game(h9, comment=c9)
    b9 = g9.board()

    moves_24_9 = [
        "e4", "e5", "Bc4", "Nf6", "d4", "exd4", "Nf3", "Nc6", "O-O", "Nxe4",
        "Re1", "d5", "Bxd5", "Qxd5", "Nc3", "Qa5", "Nxe4", "Be6", "Bd2", "Bb4",
        "Nxd4", "Nxd4", "c3", "Be7", "cxd4", "Qd5", "Bf4", "c6", "Nc3", "Qd7",
        "Qa4", "O-O"
    ]
    curr_node = g9
    for san in moves_24_9:
        curr_node, _ = add_san_move(curr_node, b9, san)

    # Move 17 White: 17.d5! (1 point)
    n9_17, _ = add_san_move(curr_node, b9, "d5", "1 point. The only way for White to get an advantage.")

    # Move 17 Black Mainline FIRST: 17...Bf5
    b_pre17b = b9.copy()
    n9_17b, _ = add_san_move(n9_17, b9, "Bf5")

    # Move 17 Black Sideline 1: 17...cxd5?
    b_cxd5 = b_pre17b.copy()
    n_cxd5, _ = add_san_move(n9_17, b_cxd5, "cxd5")
    add_san_move(n_cxd5, b_cxd5, "Qxd7", "Winning the queen.")

    # Move 17 Black Sideline 2: 17...Bxd5?
    b_bxd5 = b_pre17b.copy()
    n_bxd5, _ = add_san_move(n9_17, b_bxd5, "Bxd5")
    add_san_move(n_bxd5, b_bxd5, "Nxd5", "Winning material.")

    # Move 18 White Mainline FIRST: 18.dxc6
    b_pre18 = b9.copy()
    n9_18, _ = add_san_move(n9_17b, b9, "dxc6")

    # Move 18 White Sideline: 18.d6
    b_d6 = b_pre18.copy()
    n_d6, _ = add_san_move(n9_17b, b_d6, "d6")
    n_d6, _ = add_san_move(n_d6, b_d6, "Bf6")
    add_san_move(n_d6, b_d6, "Rad1", "Slight advantage for White.")

    # Continuation:
    n9_19, _ = add_san_move(n9_18, b9, "bxc6")
    add_san_move(n9_19, b9, "Rad1", "White has clear pressure.")

    exercises.append(g9)

    # ----------------------------------------------------
    # Ex 24-10: P. Romanovsky - A. Rabinovich, Moscow 1920
    # Reconstructed from Move 1!
    # ----------------------------------------------------
    h10 = {
        "Event": "Gambits - Exercise 10",
        "Site": "Moscow",
        "Date": "1920.??.??",
        "Round": "24.12",
        "White": "P. Romanovsky",
        "Black": "A. Rabinovich",
        "Result": "1-0",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 24-10 (**)"
    }
    c10 = (
        "Max Lange Attack.\n\n"
        "White to move and find the crushing knight leap.\n"
        "Exercise 24-10 (**)"
    )
    g10 = create_game(h10, comment=c10)
    b10 = g10.board()

    moves_24_10 = [
        "e4", "e5", "Nf3", "Nc6", "Bc4", "Nf6", "d4", "exd4", "O-O", "Nxe4",
        "Re1", "d5", "Bxd5", "Qxd5", "Nc3", "Qc4", "Nxe4", "Be6", "Bg5", "Bb4",
        "b3", "Qa6", "Nxd4", "Bxe1"
    ]
    curr_node = g10
    for san in moves_24_10:
        curr_node, _ = add_san_move(curr_node, b10, san)

    # Move 13 White Mainline FIRST: 13.Nc5! (2 points)
    b_pre13 = b10.copy()
    n10_13, _ = add_san_move(curr_node, b10, "Nc5", "2 points.")

    # Move 13 White Sideline: 13.Nxe6
    b_nxe6 = b_pre13.copy()
    n_nxe6, _ = add_san_move(curr_node, b_nxe6, "Nxe6", "Consolation variation (1 point).")
    n_nxe6, _ = add_san_move(n_nxe6, b_nxe6, "Bxf2+")
    n_nxe6, _ = add_san_move(n_nxe6, b_nxe6, "Kxf2")
    n_nxe6, _ = add_san_move(n_nxe6, b_nxe6, "fxe6")
    n_nxe6, _ = add_san_move(n_nxe6, b_nxe6, "Nc5")
    add_san_move(n_nxe6, b_nxe6, "O-O+", "Winning for Black.")

    # Move 13 Black: 13...Qb6
    n10_14, _ = add_san_move(n10_13, b10, "Qb6")
    n10_15, _ = add_san_move(n10_14, b10, "Ndxe6!")
    n10_16, _ = add_san_move(n10_15, b10, "Bxf2+")
    n10_17, _ = add_san_move(n10_16, b10, "Kxf2")
    n10_18, _ = add_san_move(n10_17, b10, "fxe6")
    n10_19, _ = add_san_move(n10_18, b10, "Qd7+")
    n10_20, _ = add_san_move(n10_19, b10, "Kf8")
    n10_21, _ = add_san_move(n10_20, b10, "Kg3")

    # Move 17 Black Mainline FIRST: 17...Qxc5
    b_pre17b = b10.copy()
    n10_22, _ = add_san_move(n10_21, b10, "Qxc5")

    # Move 17 Black Sideline: 17...Ne5
    b_ne5_10 = b_pre17b.copy()
    n_ne5_10, _ = add_san_move(n10_21, b_ne5_10, "Ne5")
    n_ne5_10, _ = add_san_move(n_ne5_10, b_ne5_10, "Nxe6+")
    n_ne5_10, _ = add_san_move(n_ne5_10, b_ne5_10, "Kg8")
    add_san_move(n_ne5_10, b_ne5_10, "Qxg7#", "Checkmate.")

    # Continuation:
    n10_23, _ = add_san_move(n10_22, b10, "Rf1+")
    n10_24, _ = add_san_move(n10_23, b10, "Qf5")
    n10_25, _ = add_san_move(n10_24, b10, "Rxf5+")
    n10_26, _ = add_san_move(n10_25, b10, "exf5")
    n10_27, _ = add_san_move(n10_26, b10, "Qxf5+")
    n10_28, _ = add_san_move(n10_27, b10, "Ke8")
    n10_29, _ = add_san_move(n10_28, b10, "Qe6+")
    add_san_move(n10_29, b10, "Kf8", "Leads directly to Exercise 11.")

    exercises.append(g10)

    # ----------------------------------------------------
    # Ex 24-11: P. Romanovsky - A. Rabinovich, Moscow 1920
    # ----------------------------------------------------
    h11 = {
        "Event": "Gambits - Exercise 11",
        "Site": "Moscow",
        "Date": "1920.??.??",
        "Round": "24.13",
        "White": "P. Romanovsky",
        "Black": "A. Rabinovich",
        "Result": "1-0",
        "FEN": "r4k1r/ppp3pp/2n1Q3/6B1/8/1P4K1/P1P3PP/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 24-11 (**)"
    }
    c11 = (
        "Position given as a starting diagram.\n\n"
        "White to move and activate the dark-squared bishop.\n"
        "Exercise 24-11 (**)"
    )
    g11 = create_game(h11, fen=h11["FEN"], comment=c11, csl=["Gc1", "Ga3"], cal=["Wg5c1", "Wc1a3"])
    b11 = g11.board()

    # Move 1 White Mainline FIRST: 1.Bc1! (2 points)
    b_pre1 = b11.copy()
    n11_1, _ = add_san_move(g11, b11, "Bc1", "The activation of the bishop decides immediately (2 points).")

    # Move 1 White Sideline 1: 1.Be3!
    b_be3 = b_pre1.copy()
    add_san_move(g11, b_be3, "Be3", "Equally good (2 points).")

    # Move 1 White Sideline 2: 1.Qd7
    b_qd7 = b_pre1.copy()
    add_san_move(g11, b_qd7, "Qd7", "Not bad, but slower (1 point).")

    # Move 1 Black Mainline FIRST: 1...Re8
    b_pre1b = b11.copy()
    n11_2, _ = add_san_move(n11_1, b11, "Re8")

    # Move 1 Black Sideline: 1...a5
    b_a5 = b_pre1b.copy()
    n_a5, _ = add_san_move(n11_1, b_a5, "a5")
    n_a5, _ = add_san_move(n_a5, b_a5, "Ba3+")
    n_a5, _ = add_san_move(n_a5, b_a5, "Nb4")
    add_san_move(n_a5, b_a5, "c3", "White wins.")

    # Continuation:
    n11_3, _ = add_san_move(n11_2, b11, "Ba3+")
    n11_4, _ = add_san_move(n11_3, b11, "Ne7")
    n11_5, _ = add_san_move(n11_4, b11, "Bxe7+")
    add_san_move(n11_5, b11, "Rxe7", "Leads directly to Exercise 12.")

    exercises.append(g11)

    # ----------------------------------------------------
    # Ex 24-12: P. Romanovsky - A. Rabinovich, Moscow 1920
    # ----------------------------------------------------
    h12 = {
        "Event": "Gambits - Exercise 12",
        "Site": "Moscow",
        "Date": "1920.??.??",
        "Round": "24.14",
        "White": "P. Romanovsky",
        "Black": "A. Rabinovich",
        "Result": "1-0",
        "FEN": "5k1r/ppp1r1pp/4Q3/8/8/1P4K1/P1P3PP/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 24-12 (**)"
    }
    c12 = (
        "Position given as a starting diagram.\n\n"
        "White to move and win.\n"
        "Exercise 24-12 (**)\n\n"
        "SCORING RUBRIC:\n"
        "Total Maximum: 21 points\n"
        "- 18 to 21 points: Excellent (Masterful play in gambit positions)\n"
        "- 15 to 17 points: Good (Solid understanding of development dynamics)\n"
        "- 11 to 14 points: Pass mark (Adequate basic tactical vision)\n"
        "Below 11 points: Repeat the chapter and exercises."
    )
    g12 = create_game(h12, fen=h12["FEN"], comment=c12, csl=["Gf5", "Gc8"], cal=["We6f5"])
    b12 = g12.board()

    # Move 1 White Mainline FIRST: 1.Qf5+! (2 points)
    b_pre1 = b12.copy()
    n12_1, _ = add_san_move(g12, b12, "Qf5+", "2 points.")

    # Move 1 White Sideline: 1.Qc8+
    b_qc8 = b_pre1.copy()
    add_san_move(g12, b_qc8, "Qc8+", "Only 1 point.")

    # Move 1 Black Mainline FIRST: 1...Kg8
    b_pre1b = b12.copy()
    n12_2, _ = add_san_move(n12_1, b12, "Kg8")

    # Move 1 Black Sideline 1: 1...Ke8
    b_ke8 = b_pre1b.copy()
    n_ke8, _ = add_san_move(n12_1, b_ke8, "Ke8")
    n_ke8, _ = add_san_move(n_ke8, b_ke8, "Qc8+")
    n_ke8, _ = add_san_move(n_ke8, b_ke8, "Kf7")
    add_san_move(n_ke8, b_ke8, "Qxh8", "Winning the rook.")

    # Move 1 Black Sideline 2: 1...Rf7
    b_rf7 = b_pre1b.copy()
    n_rf7, _ = add_san_move(n12_1, b_rf7, "Rf7")
    n_rf7, _ = add_san_move(n_rf7, b_rf7, "Qc8+")
    n_rf7, _ = add_san_move(n_rf7, b_rf7, "Ke7")
    add_san_move(n_rf7, b_rf7, "Qxh8", "Winning the rook.")

    # Continuation:
    n12_3, _ = add_san_move(n12_2, b12, "Qc8+")
    n12_4, _ = add_san_move(n12_3, b12, "Kf7")
    add_san_move(n12_4, b12, "Qxh8", "Winning the rook and the game.")

    exercises.append(g12)

    return exercises


def build_ch24_lichess_exercises():
    lic_json = "chapters/yusupov_fundamentals_1/Chapter24_Gambits/lichess_exercises.json"
    return process_lichess_exercises(lic_json, 24, "Gambits")


def main():
    print("Building Chapter 24 PGNs...")
    theory = build_ch24_theory()
    print(f"Theory games built: {len(theory)}")
    book_ex = build_ch24_book_exercises()
    print(f"Book exercises built: {len(book_ex)}")
    lic_ex = build_ch24_lichess_exercises()
    print(f"Lichess exercises built: {len(lic_ex)}")

    all_games = theory + book_ex + lic_ex
    print(f"Total games for Chapter 24: {len(all_games)}")

    # Check for unparsed moves in comments
    warnings_total = 0
    for g in all_games:
        w = check_unparsed_moves_in_comments(g)
        warnings_total += len(w)
        for warn in w:
            print(f"[PGN LINTER WARNING] {g.headers.get('Event')}: {warn}")

    print(f"Total linter warnings: {warnings_total}")

    # Output paths
    db_modules = "PGN Database/yusupov_fundamentals_1/modules"
    db_dir = "PGN Database/yusupov_fundamentals_1"
    ch_dir = "chapters/yusupov_fundamentals_1/Chapter24_Gambits"

    os.makedirs(db_modules, exist_ok=True)
    os.makedirs(ch_dir, exist_ok=True)

    save_pgn_file(theory, os.path.join(db_modules, "Chapter24_Theory.pgn"))
    save_pgn_file(book_ex, os.path.join(db_modules, "Chapter24_Book_Exercises.pgn"))
    save_pgn_file(lic_ex, os.path.join(db_modules, "Chapter24_Lichess_Exercises.pgn"))
    save_pgn_file(all_games, os.path.join(db_dir, "Chapter24_Gambits.pgn"))
    save_pgn_file(all_games, os.path.join(ch_dir, "Chapter24_Gambits.pgn"))

    print("Chapter 24 PGN files saved successfully!")


if __name__ == "__main__":
    main()
