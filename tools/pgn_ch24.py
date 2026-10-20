"""
Chapter 24: Gambits - Complete PGN Generator (v2.1 Guideline Compliant)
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

def build_ch24_theory():
    theory_games = []

    # 24.01: Y. Neishtadt - N.N., Simultaneous game 1950
    h1 = {
        "Event": "Chapter 24: Gambits - Neishtadt 1950",
        "Site": "Simultaneous", "Date": "1950.??.??", "Round": "24.01",
        "White": "Y. Neishtadt", "Black": "N.N.", "Result": "1-0",
        "Annotator": "Chess Analysis", "Chapter": "24", "Section": "Theory",
        "Topic": "Thematic Centre Gambit and Kingside Attack"
    }
    c1 = "A gambit in the skilled hands of a tactical player is a powerful weapon. He ought to open up the game, develop his pieces swiftly, and prepare an attack against the opposing king."
    g1 = create_game(h1, comment=c1)
    b1 = g1.board()

    n1, _ = add_san_move(g1, b1, "e4")
    n1, _ = add_san_move(n1, b1, "e5")
    n1, _ = add_san_move(n1, b1, "Bc4")
    n1, _ = add_san_move(n1, b1, "Nf6")
    n1, _ = add_san_move(n1, b1, "d4!", "White offers this thematic sacrifice to speed up development and open diagonals and files.")

    # Sideline 3...Nxe4
    b_nxe4 = b1.copy()
    n_nxe4, _ = add_san_move(n1, b_nxe4, "Nxe4", "Not so good, allowing White central initiative and tactical threats.")
    n_nxe4, _ = add_san_move(n_nxe4, b_nxe4, "dxe5")

    n1, _ = add_san_move(n1, b1, "exd4")

    # Sideline 4.Qxd4?!
    b_qxd4 = b1.copy()
    n_qxd4, _ = add_san_move(n1, b_qxd4, "Qxd4?!", "Does not fit in with the gambit idea.")
    n_qxd4, _ = add_san_move(n_qxd4, b_qxd4, "Nc6", "Black gains valuable time for development.")

    n1, _ = add_san_move(n1, b1, "Nf3!")

    # Sideline 4...Nc6
    b_nc6 = b1.copy()
    n_nc6, _ = add_san_move(n1, b_nc6, "Nc6", "Transposing to the Two Knights Defence.")

    n1, _ = add_san_move(n1, b1, "Nxe4")
    n1, _ = add_san_move(n1, b1, "Qxd4")

    # Sideline 5...Nd6?
    b_nd6 = b1.copy()
    n_nd6, _ = add_san_move(n1, b_nd6, "Nd6?", "Bad, getting in the way of its own d-pawn.")
    n_nd6, _ = add_san_move(n_nd6, b_nd6, "O-O!")
    n_nd6, _ = add_san_move(n_nd6, b_nd6, "Nxc4")
    n_nd6, _ = add_san_move(n_nd6, b_nd6, "Re1+!")
    n_nd6, _ = add_san_move(n_nd6, b_nd6, "Be7")
    n_nd6, _ = add_san_move(n_nd6, b_nd6, "Qxg7")
    n_nd6, _ = add_san_move(n_nd6, b_nd6, "Rf8")
    n_nd6, _ = add_san_move(n_nd6, b_nd6, "Bh6!+-")

    n1, _ = add_san_move(n1, b1, "Nf6")
    n1, _ = add_san_move(n1, b1, "Bg5")
    n1, _ = add_san_move(n1, b1, "Be7")
    n1, _ = add_san_move(n1, b1, "Nc3!")

    # Sidelines under 7.Nc3: 7...c6 and 7...Nc6
    b_c6 = b1.copy()
    n_c6, _ = add_san_move(n1, b_c6, "c6", "Delaying castling is safer.")
    n_c6, _ = add_san_move(n_c6, b_c6, "O-O-O")
    n_c6, _ = add_san_move(n_c6, b_c6, "d5")
    n_c6, _ = add_san_move(n_c6, b_c6, "Rhe1")
    n_c6, _ = add_san_move(n_c6, b_c6, "Be6")
    n_c6, _ = add_san_move(n_c6, b_c6, "Qh4")
    n_c6, _ = add_san_move(n_c6, b_c6, "Nbd7=")

    b_nc6_7 = b1.copy()
    n_nc6_7, _ = add_san_move(n1, b_nc6_7, "Nc6", "Black keeps options open.")
    n_nc6_7, _ = add_san_move(n_nc6_7, b_nc6_7, "Qh4")
    n_nc6_7, _ = add_san_move(n_nc6_7, b_nc6_7, "d6")
    n_nc6_7, _ = add_san_move(n_nc6_7, b_nc6_7, "O-O-O")
    n_nc6_7, _ = add_san_move(n_nc6_7, b_nc6_7, "Be6")
    n_nc6_7, _ = add_san_move(n_nc6_7, b_nc6_7, "Bd3")
    n_nc6_7, _ = add_san_move(n_nc6_7, b_nc6_7, "Qd7", "Black can choose which side to castle.")

    n1, _ = add_san_move(n1, b1, "O-O", "Natural, but now White knows where to aim the attack.")
    n1, _ = add_san_move(n1, b1, "O-O-O")

    # Sideline 8...c6
    b_c6_8 = b1.copy()
    n_c6_8, _ = add_san_move(n1, b_c6_8, "c6", "Intending d5 and Nd7.")

    n1, _ = add_san_move(n1, b1, "Nc6")
    n1, _ = add_san_move(n1, b1, "Qh4")
    n1, _ = add_san_move(n1, b1, "d6")
    n1, _ = add_san_move(n1, b1, "Bd3!", "Threatening Bxf6, provoking a weakening pawn advance.")

    # Sideline 10...g6
    b_g6 = b1.copy()
    n_g6, _ = add_san_move(n1, b_g6, "g6")
    n_g6, _ = add_san_move(n_g6, b_g6, "Rhe1")
    n_g6, _ = add_san_move(n_g6, b_g6, "Be6")
    n_g6, _ = add_san_move(n_g6, b_g6, "Bc4!")
    # Under 12.Bc4: 12...Bxc4?
    b_bxc4 = b_g6.copy()
    n_bxc4, _ = add_san_move(n_g6, b_bxc4, "Bxc4?")
    n_bxc4, _ = add_san_move(n_bxc4, b_bxc4, "Rxe7!")
    n_bxc4, _ = add_san_move(n_bxc4, b_bxc4, "Nxe7")
    n_bxc4, _ = add_san_move(n_bxc4, b_bxc4, "Bxf6+-")

    n_g6, _ = add_san_move(n_g6, b_g6, "Nh5!", "Black can still defend.")

    n1, _ = add_san_move(n1, b1, "h6")
    n1, _ = add_san_move(n1, b1, "Bxh6!", "A typical sacrifice opening up the castled position.")

    # Sideline 11...Ng4
    b_ng4 = b1.copy()
    n_ng4, _ = add_san_move(n1, b_ng4, "Ng4", "A more stubborn defence.")
    n_ng4, _ = add_san_move(n_ng4, b_ng4, "Bg5")
    n_ng4, _ = add_san_move(n_ng4, b_ng4, "Bxg5+")
    n_ng4, _ = add_san_move(n_ng4, b_ng4, "Nxg5")
    n_ng4, _ = add_san_move(n_ng4, b_ng4, "Nh6+-")

    n1, _ = add_san_move(n1, b1, "gxh6")
    n1, _ = add_san_move(n1, b1, "Qxh6")

    # Sideline 12...Ne5
    b_ne5 = b1.copy()
    n_ne5, _ = add_san_move(n1, b_ne5, "Ne5")
    n_ne5, _ = add_san_move(n_ne5, b_ne5, "Nxe5")
    n_ne5, _ = add_san_move(n_ne5, b_ne5, "dxe5")
    # Under 13...dxe5: premature bishop check
    b_prem_b = b_ne5.copy()
    n_prem_b, _ = add_san_move(n_ne5, b_prem_b, "Bh7+?")
    n_prem_b, _ = add_san_move(n_prem_b, b_prem_b, "Nxh7")
    n_prem_b, _ = add_san_move(n_prem_b, b_prem_b, "Rxd8")
    n_prem_b, _ = add_san_move(n_prem_b, b_prem_b, "Bg5+!-+")

    # Under 13...dxe5: 14.Qg5+
    b_qg5 = b_ne5.copy()
    n_qg5, _ = add_san_move(n_ne5, b_qg5, "Qg5+!?")
    n_qg5, _ = add_san_move(n_qg5, b_qg5, "Kh8")
    n_qg5, _ = add_san_move(n_qg5, b_qg5, "Bf5")
    n_qg5, _ = add_san_move(n_qg5, b_qg5, "Nh7")
    n_qg5, _ = add_san_move(n_qg5, b_qg5, "Qh5")
    n_qg5, _ = add_san_move(n_qg5, b_qg5, "Bg5+")
    n_qg5, _ = add_san_move(n_qg5, b_qg5, "f4")
    n_qg5, _ = add_san_move(n_qg5, b_qg5, "Bxf4+")
    n_qg5, _ = add_san_move(n_qg5, b_qg5, "Kb1")
    n_qg5, _ = add_san_move(n_qg5, b_qg5, "Bxf5")
    n_qg5, _ = add_san_move(n_qg5, b_qg5, "Rxd8")
    n_qg5, _ = add_san_move(n_qg5, b_qg5, "Bxc2+")
    n_qg5, _ = add_san_move(n_qg5, b_qg5, "Kxc2")
    n_qg5, _ = add_san_move(n_qg5, b_qg5, "Raxd8+-")

    n_ne5, _ = add_san_move(n_ne5, b_ne5, "Rhe1!", "Threatens central capture or a decisive rook lift to the kingside.")

    n1, _ = add_san_move(n1, b1, "Nb4")

    # Sideline 13.Qg5+
    b_qg5_13 = b1.copy()
    n_qg5_13, _ = add_san_move(n1, b_qg5_13, "Qg5+", "Also very good and simpler.")
    n_qg5_13, _ = add_san_move(n_qg5_13, b_qg5_13, "Kh8")
    n_qg5_13, _ = add_san_move(n_qg5_13, b_qg5_13, "Qh4+")
    n_qg5_13, _ = add_san_move(n_qg5_13, b_qg5_13, "Kg8")
    n_qg5_13, _ = add_san_move(n_qg5_13, b_qg5_13, "Qxb4+-")

    n1, _ = add_san_move(n1, b1, "Ng5!", "White aims for immediate checkmate.")

    # Sideline 13...Bd7
    b_bd7 = b1.copy()
    n_bd7, _ = add_san_move(n1, b_bd7, "Bd7")
    n_bd7, _ = add_san_move(n_bd7, b_bd7, "Bh7+")
    n_bd7, _ = add_san_move(n_bd7, b_bd7, "Kh8")
    n_bd7, _ = add_san_move(n_bd7, b_bd7, "Rd4+-")

    n1, _ = add_san_move(n1, b1, "Nxd3+")
    n1, _ = add_san_move(n1, b1, "Rxd3")
    n1, _ = add_san_move(n1, b1, "Bf5")
    n1, _ = add_san_move(n1, b1, "Rg3")
    n1, _ = add_san_move(n1, b1, "Bg6")
    n1, _ = add_san_move(n1, b1, "Ne6!", "Decisive breakthrough.")

    # Sideline 16...fxe6
    b_fxe6 = b1.copy()
    n_fxe6, _ = add_san_move(n1, b_fxe6, "fxe6")
    n_fxe6, _ = add_san_move(n_fxe6, b_fxe6, "Qxg6+")
    n_fxe6, _ = add_san_move(n_fxe6, b_fxe6, "Kh8")
    n_fxe6, _ = add_san_move(n_fxe6, b_fxe6, "Qg7#")

    n1, _ = add_san_move(n1, b1, "Ne8", "Black must surrender the queen to delay checkmate.")
    theory_games.append(g1)

    # 24.02: R. Spielmann - A. Alekhine, Stockholm 1912
    h2 = {
        "Event": "Chapter 24: Gambits - Spielmann vs Alekhine 1912",
        "Site": "Stockholm", "Date": "1912.??.??", "Round": "24.02",
        "White": "R. Spielmann", "Black": "A. Alekhine", "Result": "0-1",
        "Annotator": "Chess Analysis", "Chapter": "24", "Section": "Theory",
        "Topic": "Defending Against a Gambit"
    }
    c2 = "Guidelines for defending against a gambit: (1) Be prepared to return material to complete development. (2) Capablanca's rule: do not win a pawn if it costs more than two tempi. (3) Accepting central pawns is usually best. (4) Bring pieces out rapidly and protect king safety. (5) Seek counterattacks."
    g2 = create_game(h2, comment=c2)
    b2 = g2.board()

    n2, _ = add_san_move(g2, b2, "e4")
    n2, _ = add_san_move(n2, b2, "e5")
    n2, _ = add_san_move(n2, b2, "Bc4")
    n2, _ = add_san_move(n2, b2, "Nf6")
    n2, _ = add_san_move(n2, b2, "d4")
    n2, _ = add_san_move(n2, b2, "exd4")
    n2, _ = add_san_move(n2, b2, "Nf3")

    # Sidelines 4...d5 and 4...Nxe4
    b_d5_4 = b2.copy()
    n_d5_4, _ = add_san_move(n2, b_d5_4, "d5!?")
    n_d5_4, _ = add_san_move(n_d5_4, b_d5_4, "exd5")
    n_d5_4, _ = add_san_move(n_d5_4, b_d5_4, "Bb4+")
    n_d5_4, _ = add_san_move(n_d5_4, b_d5_4, "c3")
    n_d5_4, _ = add_san_move(n_d5_4, b_d5_4, "Qe7+")

    n2, _ = add_san_move(n2, b2, "Bc5!", "Solid play striving for rapid piece development.")

    # Sideline 5.e5
    b_e5_5 = b2.copy()
    n_e5_5, _ = add_san_move(n2, b_e5_5, "e5")
    n_e5_5, _ = add_san_move(n_e5_5, b_e5_5, "d5!", "Standard reply in such cases.")
    # Under 5.e5 d5: 6.Bb5+
    b_bb5 = b_e5_5.copy()
    n_bb5, _ = add_san_move(n_e5_5, b_bb5, "Bb5+")
    n_bb5, _ = add_san_move(n_bb5, b_bb5, "Nfd7")
    n_bb5, _ = add_san_move(n_bb5, b_bb5, "Bg5")
    n_bb5, _ = add_san_move(n_bb5, b_bb5, "Be7")

    n_e5_5, _ = add_san_move(n_e5_5, b_e5_5, "exf6")
    n_e5_5, _ = add_san_move(n_e5_5, b_e5_5, "dxc4")
    n_e5_5, _ = add_san_move(n_e5_5, b_e5_5, "fxg7")
    n_e5_5, _ = add_san_move(n_e5_5, b_e5_5, "Rg8", "Complicated play with good chances for Black.")

    n2, _ = add_san_move(n2, b2, "O-O")

    # Sideline 5...Nxe4?!
    b_nxe4_5 = b2.copy()
    n_nxe4_5, _ = add_san_move(n2, b_nxe4_5, "Nxe4?!")
    n_nxe4_5, _ = add_san_move(n_nxe4_5, b_nxe4_5, "Re1")
    n_nxe4_5, _ = add_san_move(n_nxe4_5, b_nxe4_5, "d5")
    n_nxe4_5, _ = add_san_move(n_nxe4_5, b_nxe4_5, "Bxd5!")
    n_nxe4_5, _ = add_san_move(n_nxe4_5, b_nxe4_5, "Qxd5")
    n_nxe4_5, _ = add_san_move(n_nxe4_5, b_nxe4_5, "Nc3!+-")

    n2, _ = add_san_move(n2, b2, "d6")
    n2, _ = add_san_move(n2, b2, "c3!")

    # Sideline 6...dxc3
    b_dxc3 = b2.copy()
    n_dxc3, _ = add_san_move(n2, b_dxc3, "dxc3")
    n_dxc3, _ = add_san_move(n_dxc3, b_dxc3, "Nxc3")
    n_dxc3, _ = add_san_move(n_dxc3, b_dxc3, "O-O")
    n_dxc3, _ = add_san_move(n_dxc3, b_dxc3, "Bg5", "White pieces come into play quickly.")

    n2, _ = add_san_move(n2, b2, "d3!", "A good practical decision, denying the knight the c3-square.")
    n2, _ = add_san_move(n2, b2, "Qxd3")
    n2, _ = add_san_move(n2, b2, "Nc6")

    # Sideline 8.Bg5
    b_bg5 = b2.copy()
    n_bg5, _ = add_san_move(n2, b_bg5, "Bg5")
    n_bg5, _ = add_san_move(n_bg5, b_bg5, "h6")
    n_bg5, _ = add_san_move(n_bg5, b_bg5, "Bh4")
    n_bg5, _ = add_san_move(n_bg5, b_bg5, "Bg4")
    n_bg5, _ = add_san_move(n_bg5, b_bg5, "Nbd2")
    n_bg5, _ = add_san_move(n_bg5, b_bg5, "Ne5")
    n_bg5, _ = add_san_move(n_bg5, b_bg5, "Nxe5")
    n_bg5, _ = add_san_move(n_bg5, b_bg5, "dxe5")
    n_bg5, _ = add_san_move(n_bg5, b_bg5, "Qg3!")
    n_bg5, _ = add_san_move(n_bg5, b_bg5, "Qxd2")
    n_bg5, _ = add_san_move(n_bg5, b_bg5, "Bxf6")
    n_bg5, _ = add_san_move(n_bg5, b_bg5, "gxf6")
    n_bg5, _ = add_san_move(n_bg5, b_bg5, "Qxg4")
    n_bg5, _ = add_san_move(n_bg5, b_bg5, "Qg5")
    n_bg5, _ = add_san_move(n_bg5, b_bg5, "Qf3=")

    n2, _ = add_san_move(n2, b2, "b4")
    n2, _ = add_san_move(n2, b2, "Bb6")
    n2, _ = add_san_move(n2, b2, "b5")
    n2, _ = add_san_move(n2, b2, "Na5")
    n2, _ = add_san_move(n2, b2, "e5")
    n2, _ = add_san_move(n2, b2, "dxe5")
    n2, _ = add_san_move(n2, b2, "Qxd8+")
    n2, _ = add_san_move(n2, b2, "Kxd8")
    n2, _ = add_san_move(n2, b2, "Bxf7")
    n2, _ = add_san_move(n2, b2, "e4")
    n2, _ = add_san_move(n2, b2, "Ne5")
    n2, _ = add_san_move(n2, b2, "Bc5", "Freeing e7 for the king.")
    n2, _ = add_san_move(n2, b2, "Nd2")
    n2, _ = add_san_move(n2, b2, "Rf8")
    n2, _ = add_san_move(n2, b2, "Ndc4")
    n2, _ = add_san_move(n2, b2, "Nxc4")
    n2, _ = add_san_move(n2, b2, "Bxc4")
    n2, _ = add_san_move(n2, b2, "Ke7")
    n2, _ = add_san_move(n2, b2, "Bg5")

    # Sideline 17...Be6!
    b_be6 = b2.copy()
    n_be6, _ = add_san_move(n2, b_be6, "Be6!", "Better continuation for development.")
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
    n_be6, _ = add_san_move(n_be6, b_be6, "Rxc4=")

    n2, _ = add_san_move(n2, b2, "Bd6", "A risky move.")

    # Sideline 18.Rae1!
    b_rae1 = b2.copy()
    n_rae1, _ = add_san_move(n2, b_rae1, "Rae1!", "The correct move.")

    # Under 18.Rae1: alternative 18...Bxe5
    b_bxe5 = b_rae1.copy()
    n_bxe5, _ = add_san_move(n_rae1, b_bxe5, "Bxe5")
    n_bxe5, _ = add_san_move(n_bxe5, b_bxe5, "Rxe4")

    n_rae1, _ = add_san_move(n_rae1, b_rae1, "Bf5")
    n_rae1, _ = add_san_move(n_rae1, b_rae1, "Nf3")
    n_rae1, _ = add_san_move(n_rae1, b_rae1, "Kd7")
    n_rae1, _ = add_san_move(n_rae1, b_rae1, "Nd4+-")

    n2, _ = add_san_move(n2, b2, "f4")
    n2, _ = add_san_move(n2, b2, "Bf5")
    n2, _ = add_san_move(n2, b2, "g4")
    n2, _ = add_san_move(n2, b2, "Be6")
    n2, _ = add_san_move(n2, b2, "Rfe1")
    n2, _ = add_san_move(n2, b2, "e3!", "A surprise counterthrust.")

    # Sidelines 21.Kg2, 21.f5, 21.Bxe6
    b_kg2 = b2.copy()
    n_kg2, _ = add_san_move(n2, b_kg2, "Kg2")
    n_kg2, _ = add_san_move(n_kg2, b_kg2, "Bxe5")
    n_kg2, _ = add_san_move(n_kg2, b_kg2, "fxe5")
    n_kg2, _ = add_san_move(n_kg2, b_kg2, "Bxc4")
    n_kg2, _ = add_san_move(n_kg2, b_kg2, "Rxe3")
    n_kg2, _ = add_san_move(n_kg2, b_kg2, "Kf7")
    n_kg2, _ = add_san_move(n_kg2, b_kg2, "exf6")
    n_kg2, _ = add_san_move(n_kg2, b_kg2, "gxf6=+")

    b_f5 = b2.copy()
    n_f5, _ = add_san_move(n2, b_f5, "f5")
    n_f5, _ = add_san_move(n_f5, b_f5, "Bxe5")
    n_f5, _ = add_san_move(n_f5, b_f5, "Bxe6")
    n_f5, _ = add_san_move(n_f5, b_f5, "Bxc3")
    n_f5, _ = add_san_move(n_f5, b_f5, "Bxe3")
    n_f5, _ = add_san_move(n_f5, b_f5, "Nxg4=+")

    b_bxe6 = b2.copy()
    n_bxe6, _ = add_san_move(n2, b_bxe6, "Bxe6")
    n_bxe6, _ = add_san_move(n_bxe6, b_bxe6, "Kxe6")
    n_bxe6, _ = add_san_move(n_bxe6, b_bxe6, "Rxe3")
    n_bxe6, _ = add_san_move(n_bxe6, b_bxe6, "Bc5")
    n_bxe6, _ = add_san_move(n_bxe6, b_bxe6, "f5+")
    n_bxe6, _ = add_san_move(n_bxe6, b_bxe6, "Ke7")
    n_bxe6, _ = add_san_move(n_bxe6, b_bxe6, "Bxf6+")
    n_bxe6, _ = add_san_move(n_bxe6, b_bxe6, "gxf6")
    n_bxe6, _ = add_san_move(n_bxe6, b_bxe6, "Nc6+!")
    n_bxe6, _ = add_san_move(n_bxe6, b_bxe6, "Kf7")
    n_bxe6, _ = add_san_move(n_bxe6, b_bxe6, "Nd4")
    n_bxe6, _ = add_san_move(n_bxe6, b_bxe6, "Rg8")
    n_bxe6, _ = add_san_move(n_bxe6, b_bxe6, "Rg3")
    n_bxe6, _ = add_san_move(n_bxe6, b_bxe6, "a6")
    n_bxe6, _ = add_san_move(n_bxe6, b_bxe6, "bxa6")
    n_bxe6, _ = add_san_move(n_bxe6, b_bxe6, "Rxa6=")

    n2, _ = add_san_move(n2, b2, "Bd3")
    n2, _ = add_san_move(n2, b2, "Ke8", "Black struggles for the initiative.")

    # Sideline 22.Rxe3
    b_rxe3 = b2.copy()
    n_rxe3, _ = add_san_move(n2, b_rxe3, "Rxe3")
    n_rxe3, _ = add_san_move(n_rxe3, b_rxe3, "Bc5")

    n2, _ = add_san_move(n2, b2, "h3")
    n2, _ = add_san_move(n2, b2, "Nd5")

    # Sideline 23.Bxh7 and 23.Be4!
    b_bxh7 = b2.copy()
    n_bxh7, _ = add_san_move(n2, b_bxh7, "Bxh7")
    n_bxh7, _ = add_san_move(n_bxh7, b_bxh7, "Nxf4")
    n_bxh7, _ = add_san_move(n_bxh7, b_bxh7, "Bxf4")
    n_bxh7, _ = add_san_move(n_bxh7, b_bxh7, "Rxf4")

    b_be4 = b2.copy()
    n_be4, _ = add_san_move(n2, b_be4, "Be4!", "The correct idea.")
    n_be4, _ = add_san_move(n_be4, b_be4, "Nxf4")
    n_be4, _ = add_san_move(n_be4, b_be4, "Bxf4")
    n_be4, _ = add_san_move(n_be4, b_be4, "Rxf4")
    n_be4, _ = add_san_move(n_be4, b_be4, "Bxb7")
    n_be4, _ = add_san_move(n_be4, b_be4, "Rd8")
    n_be4, _ = add_san_move(n_be4, b_be4, "Nd3")

    n2, _ = add_san_move(n2, b2, "f5", "Too optimistic.")
    n2, _ = add_san_move(n2, b2, "Bxe5")
    n2, _ = add_san_move(n2, b2, "fxe6")
    n2, _ = add_san_move(n2, b2, "Bxc3")
    n2, _ = add_san_move(n2, b2, "Bxh7")

    # Sidelines 25...Rf3? and 25...Ne7
    b_rf3 = b2.copy()
    n_rf3, _ = add_san_move(n2, b_rf3, "Rf3?", "Bad.")
    n_rf3, _ = add_san_move(n_rf3, b_rf3, "Bg6+")
    n_rf3, _ = add_san_move(n_rf3, b_rf3, "Kf8")
    n_rf3, _ = add_san_move(n_rf3, b_rf3, "Rf1")

    b_ne7 = b2.copy()
    n_ne7, _ = add_san_move(n2, b_ne7, "Ne7")
    n_ne7, _ = add_san_move(n_ne7, b_ne7, "Rad1")
    n_ne7, _ = add_san_move(n_ne7, b_ne7, "Bxe1")
    n_ne7, _ = add_san_move(n_ne7, b_ne7, "Rd7")
    # Under 27.Rd7: 27...Rf6!
    b_rf6 = b_ne7.copy()
    n_rf6, _ = add_san_move(n_ne7, b_rf6, "Rf6!")

    n_ne7, _ = add_san_move(n_ne7, b_ne7, "Bb4")
    n_ne7, _ = add_san_move(n_ne7, b_ne7, "Bxe7")
    n_ne7, _ = add_san_move(n_ne7, b_ne7, "Bxe7")
    n_ne7, _ = add_san_move(n_ne7, b_ne7, "Bg6++-")

    n2, _ = add_san_move(n2, b2, "Nf4!")
    n2, _ = add_san_move(n2, b2, "Rad1")
    n2, _ = add_san_move(n2, b2, "Bxe1")
    n2, _ = add_san_move(n2, b2, "Rd7")

    # Sideline 27...Ne2+
    b_ne2 = b2.copy()
    n_ne2, _ = add_san_move(n2, b_ne2, "Ne2+")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Kg2")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Rf2+")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Kh1")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Bb4")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Rxg7")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Rf1+")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Kg2")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Nf4+!")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Kxf1")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "e2+-+")

    n2, _ = add_san_move(n2, b2, "Bb4", "Black has found a simple and decisive defence.")
    theory_games.append(g2)

    return theory_games

def build_ch24_book_exercises():
    exercises = []

    # Ex 24.01: Finn - Newgent 1980
    h1 = {
        "Event": "Chapter 24: Gambits - Exercise 24.01",
        "Site": "New York", "Date": "1980.??.??", "Round": "24.E01",
        "White": "Finn", "Black": "Newgent", "Result": "1-0",
        "Annotator": "Chess Analysis", "Chapter": "24", "Section": "Exercises",
        "Award": "1 point"
    }
    g1 = create_game(h1)
    b1 = g1.board()
    n1, _ = add_san_move(g1, b1, "e4")
    n1, _ = add_san_move(n1, b1, "e5")
    n1, _ = add_san_move(n1, b1, "Nf3")
    n1, _ = add_san_move(n1, b1, "Nc6")
    n1, _ = add_san_move(n1, b1, "Bc4")
    n1, _ = add_san_move(n1, b1, "Nf6")
    n1, _ = add_san_move(n1, b1, "d4")
    n1, _ = add_san_move(n1, b1, "exd4")
    n1, _ = add_san_move(n1, b1, "O-O")

    # Sideline 5...Nxe4
    b_nxe4 = b1.copy()
    n_nxe4, _ = add_san_move(n1, b_nxe4, "Nxe4")
    n_nxe4, _ = add_san_move(n_nxe4, b_nxe4, "Re1")
    n_nxe4, _ = add_san_move(n_nxe4, b_nxe4, "d5")
    n_nxe4, _ = add_san_move(n_nxe4, b_nxe4, "Bxd5")
    n_nxe4, _ = add_san_move(n_nxe4, b_nxe4, "Qxd5")
    n_nxe4, _ = add_san_move(n_nxe4, b_nxe4, "Nc3")
    n_nxe4, _ = add_san_move(n_nxe4, b_nxe4, "Qa5")
    n_nxe4, _ = add_san_move(n_nxe4, b_nxe4, "Nxe4")
    n_nxe4, _ = add_san_move(n_nxe4, b_nxe4, "Be6=")

    n1, _ = add_san_move(n1, b1, "Bc5")
    n1, _ = add_san_move(n1, b1, "e5!", "1 point. The standard thrust in the Max Lange Attack.")
    n1, _ = add_san_move(n1, b1, "d5")
    n1, _ = add_san_move(n1, b1, "exf6")
    n1, _ = add_san_move(n1, b1, "dxc4")

    # Sideline 8.fxg7
    b_fxg7 = b1.copy()
    n_fxg7, _ = add_san_move(n1, b_fxg7, "fxg7")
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
    n_fxg7, _ = add_san_move(n_fxg7, b_fxg7, "Kf8=+")

    n1, _ = add_san_move(n1, b1, "Re1+")
    n1, _ = add_san_move(n1, b1, "Be6")
    n1, _ = add_san_move(n1, b1, "Ng5")

    # Sideline 9...Qxf6
    b_qxf6 = b1.copy()
    n_qxf6, _ = add_san_move(n1, b_qxf6, "Qxf6")
    n_qxf6, _ = add_san_move(n_qxf6, b_qxf6, "Nxe6")
    n_qxf6, _ = add_san_move(n_qxf6, b_qxf6, "fxe6")
    n_qxf6, _ = add_san_move(n_qxf6, b_qxf6, "Qh5++-")

    n1, _ = add_san_move(n1, b1, "Qd5")
    n1, _ = add_san_move(n1, b1, "Nc3")
    n1, _ = add_san_move(n1, b1, "Qf5")
    n1, _ = add_san_move(n1, b1, "Nce4")

    # Sidelines 11...Bb6 and 11...O-O-O!?
    b_bb6 = b1.copy()
    n_bb6, _ = add_san_move(n1, b_bb6, "Bb6", "Alternative.")
    b_ooo = b1.copy()
    n_ooo, _ = add_san_move(n1, b_ooo, "O-O-O!?", "Alternative.")

    n1, _ = add_san_move(n1, b1, "Bf8")
    n1, _ = add_san_move(n1, b1, "Nxf7!")
    n1, _ = add_san_move(n1, b1, "Kxf7")
    n1, _ = add_san_move(n1, b1, "Ng5+")

    # Sideline 13...Kg6
    b_kg6 = b1.copy()
    n_kg6, _ = add_san_move(n1, b_kg6, "Kg6")
    n_kg6, _ = add_san_move(n_kg6, b_kg6, "fxg7")
    n_kg6, _ = add_san_move(n_kg6, b_kg6, "Bxg7")
    n_kg6, _ = add_san_move(n_kg6, b_kg6, "Rxe6+")
    n_kg6, _ = add_san_move(n_kg6, b_kg6, "Bf6")
    n_kg6, _ = add_san_move(n_kg6, b_kg6, "g4")
    n_kg6, _ = add_san_move(n_kg6, b_kg6, "Qd5")
    n_kg6, _ = add_san_move(n_kg6, b_kg6, "Nh3")
    n_kg6, _ = add_san_move(n_kg6, b_kg6, "Kf7")
    n_kg6, _ = add_san_move(n_kg6, b_kg6, "Nf4")
    n_kg6, _ = add_san_move(n_kg6, b_kg6, "Qc5")
    n_kg6, _ = add_san_move(n_kg6, b_kg6, "Qf3")
    n_kg6, _ = add_san_move(n_kg6, b_kg6, "Rhf8")
    n_kg6, _ = add_san_move(n_kg6, b_kg6, "b4!")
    n_kg6, _ = add_san_move(n_kg6, b_kg6, "Nxb4")
    n_kg6, _ = add_san_move(n_kg6, b_kg6, "Qe4")
    n_kg6, _ = add_san_move(n_kg6, b_kg6, "Kg8")
    n_kg6, _ = add_san_move(n_kg6, b_kg6, "Nh5")
    n_kg6, _ = add_san_move(n_kg6, b_kg6, "Qd5!")

    n1, _ = add_san_move(n1, b1, "Kg8")
    n1, _ = add_san_move(n1, b1, "g4!")
    n1, _ = add_san_move(n1, b1, "Qxf6")
    n1, _ = add_san_move(n1, b1, "Rxe6")
    n1, _ = add_san_move(n1, b1, "Qd8")
    n1, _ = add_san_move(n1, b1, "Qf3")
    n1, _ = add_san_move(n1, b1, "Qd7")
    exercises.append(g1)

    # Ex 24.02: A. Denker - I. Avram 1940
    h2 = {
        "Event": "Chapter 24: Gambits - Exercise 24.02",
        "Site": "USA", "Date": "1940.??.??", "Round": "24.E02",
        "White": "A. Denker", "Black": "I. Avram", "Result": "1-0",
        "FEN": "r4bkr/ppp3pp/8/3qn1N1/2pp2P1/8/PPP2P1P/R1BQR1K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "24", "Section": "Exercises",
        "Award": "2 points"
    }
    g2 = create_game(h2, fen=h2["FEN"])
    b2 = g2.board()
    n2, _ = add_san_move(g2, b2, "Rxe5!")
    n2, _ = add_san_move(n2, b2, "Qxe5")
    n2, _ = add_san_move(n2, b2, "Qf3!", "2 points. Unstoppable mating threat.")
    exercises.append(g2)

    # Ex 24.03: Finn - Newgent 1980
    h3 = {
        "Event": "Chapter 24: Gambits - Exercise 24.03",
        "Site": "New York", "Date": "1980.??.??", "Round": "24.E03",
        "White": "Finn", "Black": "Newgent", "Result": "1-0",
        "FEN": "r4bkr/pppq2pp/2n1R3/6N1/2pp2P1/5Q2/PPP2P1P/R1B3K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "24", "Section": "Exercises",
        "Award": "2 points"
    }
    g3 = create_game(h3, fen=h3["FEN"])
    b3 = g3.board()
    n3, _ = add_san_move(g3, b3, "Re7!", "2 points. Black resigned.")
    # Sidelines under 1.Re7
    b_bxe7 = b3.copy()
    n_bxe7, _ = add_san_move(n3, b_bxe7, "Bxe7")
    n_bxe7, _ = add_san_move(n_bxe7, b_bxe7, "Qf7#")

    b_nxe7 = b3.copy()
    n_nxe7, _ = add_san_move(n3, b_nxe7, "Nxe7")
    n_nxe7, _ = add_san_move(n_nxe7, b_nxe7, "Qf7#")

    n3, _ = add_san_move(n3, b3, "Qxe7")
    n3, _ = add_san_move(n3, b3, "Qd5+")
    exercises.append(g3)

    # Ex 24.04: B. Avrukh - A. Skripchenko, Linares 2001
    h4 = {
        "Event": "Chapter 24: Gambits - Exercise 24.04",
        "Site": "Linares", "Date": "2001.??.??", "Round": "24.E04",
        "White": "B. Avrukh", "Black": "A. Skripchenko", "Result": "1-0",
        "Annotator": "Chess Analysis", "Chapter": "24", "Section": "Exercises",
        "Award": "2 points"
    }
    g4 = create_game(h4)
    b4 = g4.board()
    n4, _ = add_san_move(g4, b4, "e4")
    n4, _ = add_san_move(n4, b4, "e5")
    n4, _ = add_san_move(n4, b4, "Bc4")
    n4, _ = add_san_move(n4, b4, "Nf6")
    n4, _ = add_san_move(n4, b4, "d4")
    n4, _ = add_san_move(n4, b4, "exd4")
    n4, _ = add_san_move(n4, b4, "Nf3")
    n4, _ = add_san_move(n4, b4, "Nxe4")
    n4, _ = add_san_move(n4, b4, "Qxd4")
    n4, _ = add_san_move(n4, b4, "Nf6")
    n4, _ = add_san_move(n4, b4, "Nc3")
    n4, _ = add_san_move(n4, b4, "c6")
    n4, _ = add_san_move(n4, b4, "Bg5")
    n4, _ = add_san_move(n4, b4, "d5")
    n4, _ = add_san_move(n4, b4, "O-O-O")
    n4, _ = add_san_move(n4, b4, "Be7")
    n4, _ = add_san_move(n4, b4, "Qh4")
    n4, _ = add_san_move(n4, b4, "Nbd7")
    n4, _ = add_san_move(n4, b4, "Rhe1")
    n4, _ = add_san_move(n4, b4, "dxc4")
    n4, _ = add_san_move(n4, b4, "Bxf6")
    n4, _ = add_san_move(n4, b4, "gxf6")
    n4, _ = add_san_move(n4, b4, "Ne4")
    n4, _ = add_san_move(n4, b4, "O-O")
    n4, _ = add_san_move(n4, b4, "Ng3")
    n4, _ = add_san_move(n4, b4, "Kh8")
    n4, _ = add_san_move(n4, b4, "Nf5")
    n4, _ = add_san_move(n4, b4, "Bc5")
    n4, _ = add_san_move(n4, b4, "Qh5")
    n4, _ = add_san_move(n4, b4, "c3")
    n4, _ = add_san_move(n4, b4, "Re4")
    n4, _ = add_san_move(n4, b4, "Qb6")
    n4, _ = add_san_move(n4, b4, "b3")
    n4, _ = add_san_move(n4, b4, "Rg8")
    n4, _ = add_san_move(n4, b4, "Qxf7")
    n4, _ = add_san_move(n4, b4, "Qa5")
    n4, _ = add_san_move(n4, b4, "Rxd7")
    n4, _ = add_san_move(n4, b4, "Ba3+")
    n4, _ = add_san_move(n4, b4, "Kb1")
    n4, _ = add_san_move(n4, b4, "Qxf5")

    # Sideline 21.Qxg8+??
    b_qxg8 = b4.copy()
    n_qxg8, _ = add_san_move(n4, b_qxg8, "Qxg8+??", "A blunder.")
    n_qxg8, _ = add_san_move(n_qxg8, b_qxg8, "Kxg8")
    n_qxg8, _ = add_san_move(n_qxg8, b_qxg8, "Re8+")
    n_qxg8, _ = add_san_move(n_qxg8, b_qxg8, "Bf8-+")

    n4, _ = add_san_move(n4, b4, "Re8!", "2 points. Decisive invasion.")
    # Sidelines under 21.Re8
    b_qg6 = b4.copy()
    n_qg6, _ = add_san_move(n4, b_qg6, "Qg6")
    n_qg6, _ = add_san_move(n_qg6, b_qg6, "Rxg8+")
    n_qg6, _ = add_san_move(n_qg6, b_qg6, "Qxg8")
    n_qg6, _ = add_san_move(n_qg6, b_qg6, "Qxf6++-")

    b_bxd7 = b4.copy()
    n_bxd7, _ = add_san_move(n4, b_bxd7, "Bxd7")
    n_bxd7, _ = add_san_move(n_bxd7, b_bxd7, "Qxg8#")

    b_bf8 = b4.copy()
    n_bf8, _ = add_san_move(n4, b_bf8, "Bf8")
    n_bf8, _ = add_san_move(n_bf8, b_bf8, "Rxf8+-")
    exercises.append(g4)

    # Ex 24.05: M. Euwe - R. Reti, Amsterdam 1920
    h5 = {
        "Event": "Chapter 24: Gambits - Exercise 24.05",
        "Site": "Amsterdam", "Date": "1920.??.??", "Round": "24.E05",
        "White": "M. Euwe", "Black": "R. Reti", "Result": "1-0",
        "Annotator": "Chess Analysis", "Chapter": "24", "Section": "Exercises",
        "Award": "1 point"
    }
    g5 = create_game(h5)
    b5 = g5.board()
    n5, _ = add_san_move(g5, b5, "e4")
    n5, _ = add_san_move(n5, b5, "e5")
    n5, _ = add_san_move(n5, b5, "Nf3")
    n5, _ = add_san_move(n5, b5, "Nc6")
    n5, _ = add_san_move(n5, b5, "Bc4")
    n5, _ = add_san_move(n5, b5, "Nf6")
    n5, _ = add_san_move(n5, b5, "d4")
    n5, _ = add_san_move(n5, b5, "exd4")
    n5, _ = add_san_move(n5, b5, "O-O")
    n5, _ = add_san_move(n5, b5, "Nxe4")
    n5, _ = add_san_move(n5, b5, "Re1")
    n5, _ = add_san_move(n5, b5, "d5")
    n5, _ = add_san_move(n5, b5, "Bxd5")
    n5, _ = add_san_move(n5, b5, "Qxd5")
    n5, _ = add_san_move(n5, b5, "Nc3!", "1 point. Developing with pins and tempo.")

    # Sideline 8...Qd8!?
    b_qd8 = b5.copy()
    n_qd8, _ = add_san_move(n5, b_qd8, "Qd8!?")
    n_qd8, _ = add_san_move(n_qd8, b_qd8, "Rxe4+")
    n_qd8, _ = add_san_move(n_qd8, b_qd8, "Be7")
    n_qd8, _ = add_san_move(n_qd8, b_qd8, "Nxd4")
    n_qd8, _ = add_san_move(n_qd8, b_qd8, "f5")
    n_qd8, _ = add_san_move(n_qd8, b_qd8, "Rf4")
    n_qd8, _ = add_san_move(n_qd8, b_qd8, "O-O")
    n_qd8, _ = add_san_move(n_qd8, b_qd8, "Nxc6")
    n_qd8, _ = add_san_move(n_qd8, b_qd8, "Qxd1+")
    n_qd8, _ = add_san_move(n_qd8, b_qd8, "Nxd1")
    n_qd8, _ = add_san_move(n_qd8, b_qd8, "bxc6=")

    n5, _ = add_san_move(n5, b5, "Qa5")
    n5, _ = add_san_move(n5, b5, "Nxd4")
    n5, _ = add_san_move(n5, b5, "Nxd4")
    n5, _ = add_san_move(n5, b5, "Qxd4")
    n5, _ = add_san_move(n5, b5, "f5")
    n5, _ = add_san_move(n5, b5, "Bg5")
    n5, _ = add_san_move(n5, b5, "Qc5")
    n5, _ = add_san_move(n5, b5, "Qd8+")
    n5, _ = add_san_move(n5, b5, "Kf7")
    n5, _ = add_san_move(n5, b5, "Nxe4")
    n5, _ = add_san_move(n5, b5, "fxe4")
    n5, _ = add_san_move(n5, b5, "Rad1")
    n5, _ = add_san_move(n5, b5, "Bd6")
    n5, _ = add_san_move(n5, b5, "Qxh8")
    n5, _ = add_san_move(n5, b5, "Qxg5")
    n5, _ = add_san_move(n5, b5, "f4")
    n5, _ = add_san_move(n5, b5, "Qh4")
    n5, _ = add_san_move(n5, b5, "Rxe4")
    n5, _ = add_san_move(n5, b5, "Bh3")
    n5, _ = add_san_move(n5, b5, "Qxa8")
    exercises.append(g5)

    # Ex 24.06: M. Euwe - R. Reti, Amsterdam 1920
    h6 = {
        "Event": "Chapter 24: Gambits - Exercise 24.06",
        "Site": "Amsterdam", "Date": "1920.??.??", "Round": "24.E06",
        "White": "M. Euwe", "Black": "R. Reti", "Result": "0-1",
        "FEN": "Q7/ppp2kpp/3b4/8/4RP1q/7b/PPP3PP/3R2K1 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "24", "Section": "Exercises",
        "Award": "2 points"
    }
    g6 = create_game(h6, fen=h6["FEN"])
    b6 = g6.board()
    n6, _ = add_san_move(g6, b6, "Bc5+!", "1 point.")
    # Sideline 19.Kf1
    b_kf1 = b6.copy()
    n_kf1, _ = add_san_move(n6, b_kf1, "Kf1")
    n_kf1, _ = add_san_move(n_kf1, b_kf1, "Qf2#")

    n6, _ = add_san_move(n6, b6, "Kh1")
    n6, _ = add_san_move(n6, b6, "Bxg2+!")
    n6, _ = add_san_move(n6, b6, "Kxg2")
    n6, _ = add_san_move(n6, b6, "Qg4+")
    n6, _ = add_san_move(n6, b6, "Kf1")
    n6, _ = add_san_move(n6, b6, "Qf3+")
    n6, _ = add_san_move(n6, b6, "Ke1")
    n6, _ = add_san_move(n6, b6, "Qf2#", "1 point (2 points in total).")
    exercises.append(g6)

    # Ex 24.07: J. Martinez Galan - N. Garcia Vicente, Canete 1994
    h7 = {
        "Event": "Chapter 24: Gambits - Exercise 24.07",
        "Site": "Canete", "Date": "1994.??.??", "Round": "24.E07",
        "White": "J. Martinez Galan", "Black": "N. Garcia Vicente", "Result": "0-1",
        "Annotator": "Chess Analysis", "Chapter": "24", "Section": "Exercises",
        "Award": "2 points"
    }
    g7 = create_game(h7)
    b7 = g7.board()
    n7, _ = add_san_move(g7, b7, "e4")
    n7, _ = add_san_move(n7, b7, "e5")
    n7, _ = add_san_move(n7, b7, "Nf3")
    n7, _ = add_san_move(n7, b7, "Nc6")
    n7, _ = add_san_move(n7, b7, "d4")
    n7, _ = add_san_move(n7, b7, "exd4")
    n7, _ = add_san_move(n7, b7, "Bc4")
    n7, _ = add_san_move(n7, b7, "Nf6")
    n7, _ = add_san_move(n7, b7, "O-O")
    n7, _ = add_san_move(n7, b7, "Nxe4")
    n7, _ = add_san_move(n7, b7, "Re1")
    n7, _ = add_san_move(n7, b7, "d5")
    n7, _ = add_san_move(n7, b7, "Bxd5")
    n7, _ = add_san_move(n7, b7, "Qxd5")
    n7, _ = add_san_move(n7, b7, "Nc3")
    n7, _ = add_san_move(n7, b7, "Qa5")
    n7, _ = add_san_move(n7, b7, "Nxe4")
    n7, _ = add_san_move(n7, b7, "Be6")
    n7, _ = add_san_move(n7, b7, "Neg5")
    n7, _ = add_san_move(n7, b7, "O-O-O")
    n7, _ = add_san_move(n7, b7, "Nxe6")
    n7, _ = add_san_move(n7, b7, "fxe6")
    n7, _ = add_san_move(n7, b7, "Rxe6")
    n7, _ = add_san_move(n7, b7, "Bd6")
    n7, _ = add_san_move(n7, b7, "Qe2")
    n7, _ = add_san_move(n7, b7, "Qh5")
    n7, _ = add_san_move(n7, b7, "Bd2")
    n7, _ = add_san_move(n7, b7, "d3!", "2 points. Counterattacking in the centre.")

    # Sidelines under 14...d3: 15.cxd3 and 15.Qxd3?
    b_cxd3 = b7.copy()
    n_cxd3, _ = add_san_move(n7, b_cxd3, "cxd3")
    n_cxd3, _ = add_san_move(n_cxd3, b_cxd3, "Nd4!-+")

    b_qxd3 = b7.copy()
    n_qxd3, _ = add_san_move(n7, b_qxd3, "Qxd3?")
    n_qxd3, _ = add_san_move(n_qxd3, b_qxd3, "Bxh2+-+")

    n7, _ = add_san_move(n7, b7, "Qe4")
    n7, _ = add_san_move(n7, b7, "Nd4")
    n7, _ = add_san_move(n7, b7, "g4")
    n7, _ = add_san_move(n7, b7, "Nxf3+")
    n7, _ = add_san_move(n7, b7, "Qxf3")
    n7, _ = add_san_move(n7, b7, "Qxh2+")
    n7, _ = add_san_move(n7, b7, "Kf1")
    n7, _ = add_san_move(n7, b7, "Rhf8")
    n7, _ = add_san_move(n7, b7, "Qg2")
    n7, _ = add_san_move(n7, b7, "Rxf2+")
    n7, _ = add_san_move(n7, b7, "Qxf2")
    n7, _ = add_san_move(n7, b7, "Qh1+", "White resigned.")
    exercises.append(g7)

    # Ex 24.08: V. Antoshin - A. Khasin, Moscow 1955
    h8 = {
        "Event": "Chapter 24: Gambits - Exercise 24.08",
        "Site": "Moscow", "Date": "1955.??.??", "Round": "24.E08",
        "White": "V. Antoshin", "Black": "A. Khasin", "Result": "1/2-1/2",
        "Annotator": "Chess Analysis", "Chapter": "24", "Section": "Exercises",
        "Award": "2 points"
    }
    g8 = create_game(h8)
    b8 = g8.board()
    n8, _ = add_san_move(g8, b8, "e4")
    n8, _ = add_san_move(n8, b8, "e5")
    n8, _ = add_san_move(n8, b8, "Nf3")
    n8, _ = add_san_move(n8, b8, "Nc6")
    n8, _ = add_san_move(n8, b8, "Bc4")
    n8, _ = add_san_move(n8, b8, "Nf6")
    n8, _ = add_san_move(n8, b8, "d4")
    n8, _ = add_san_move(n8, b8, "exd4")
    n8, _ = add_san_move(n8, b8, "O-O")
    n8, _ = add_san_move(n8, b8, "Nxe4")
    n8, _ = add_san_move(n8, b8, "Re1")
    n8, _ = add_san_move(n8, b8, "d5")
    n8, _ = add_san_move(n8, b8, "Bxd5")
    n8, _ = add_san_move(n8, b8, "Qxd5")
    n8, _ = add_san_move(n8, b8, "Nc3")
    n8, _ = add_san_move(n8, b8, "Qa5")
    n8, _ = add_san_move(n8, b8, "Nxe4")
    n8, _ = add_san_move(n8, b8, "Be6")
    n8, _ = add_san_move(n8, b8, "Neg5")
    n8, _ = add_san_move(n8, b8, "O-O-O")
    n8, _ = add_san_move(n8, b8, "Nxe6")
    n8, _ = add_san_move(n8, b8, "fxe6")
    n8, _ = add_san_move(n8, b8, "Rxe6")
    n8, _ = add_san_move(n8, b8, "Bd6")
    n8, _ = add_san_move(n8, b8, "Bg5")
    n8, _ = add_san_move(n8, b8, "Rde8")
    n8, _ = add_san_move(n8, b8, "Qe2")

    # Sidelines 14...Rxe6 and 14...Ref8
    b_rxe6 = b8.copy()
    n_rxe6, _ = add_san_move(n8, b_rxe6, "Rxe6", "1 point.")

    b_ref8 = b8.copy()
    n_ref8, _ = add_san_move(n8, b_ref8, "Ref8", "1 point.")

    n8, _ = add_san_move(n8, b8, "Kd7!", "= (2 points). Black fights for the open file.")

    # Sideline 15.Re1
    b_re1 = b8.copy()
    n_re1, _ = add_san_move(n8, b_re1, "Re1")
    n_re1, _ = add_san_move(n_re1, b_re1, "Qxe1+")
    n_re1, _ = add_san_move(n_re1, b_re1, "Qxe1")
    n_re1, _ = add_san_move(n_re1, b_re1, "Rxe6=+")

    n8, _ = add_san_move(n8, b8, "Re4")
    n8, _ = add_san_move(n8, b8, "Qf5")
    n8, _ = add_san_move(n8, b8, "Re1")
    n8, _ = add_san_move(n8, b8, "Rxe4")
    n8, _ = add_san_move(n8, b8, "Qxe4")
    n8, _ = add_san_move(n8, b8, "Qxe4")
    n8, _ = add_san_move(n8, b8, "Rxe4")
    n8, _ = add_san_move(n8, b8, "Re8")
    exercises.append(g8)

    # Ex 24.09: R. Greger - P. Nielsen 1991
    h9 = {
        "Event": "Chapter 24: Gambits - Exercise 24.09",
        "Site": "Valby", "Date": "1991.??.??", "Round": "24.E09",
        "White": "R. Greger", "Black": "P. Nielsen", "Result": "1-0",
        "Annotator": "Chess Analysis", "Chapter": "24", "Section": "Exercises",
        "Award": "1 point"
    }
    g9 = create_game(h9)
    b9 = g9.board()
    n9, _ = add_san_move(g9, b9, "e4")
    n9, _ = add_san_move(n9, b9, "e5")
    n9, _ = add_san_move(n9, b9, "Bc4")
    n9, _ = add_san_move(n9, b9, "Nf6")
    n9, _ = add_san_move(n9, b9, "d4")
    n9, _ = add_san_move(n9, b9, "exd4")
    n9, _ = add_san_move(n9, b9, "Nf3")
    n9, _ = add_san_move(n9, b9, "Nc6")
    n9, _ = add_san_move(n9, b9, "O-O")
    n9, _ = add_san_move(n9, b9, "Nxe4")
    n9, _ = add_san_move(n9, b9, "Re1")
    n9, _ = add_san_move(n9, b9, "d5")
    n9, _ = add_san_move(n9, b9, "Bxd5")
    n9, _ = add_san_move(n9, b9, "Qxd5")
    n9, _ = add_san_move(n9, b9, "Nc3")
    n9, _ = add_san_move(n9, b9, "Qa5")
    n9, _ = add_san_move(n9, b9, "Nxe4")
    n9, _ = add_san_move(n9, b9, "Be6")
    n9, _ = add_san_move(n9, b9, "Bd2")
    n9, _ = add_san_move(n9, b9, "Bb4")
    n9, _ = add_san_move(n9, b9, "Nxd4")
    n9, _ = add_san_move(n9, b9, "Nxd4")
    n9, _ = add_san_move(n9, b9, "c3")
    n9, _ = add_san_move(n9, b9, "Be7")
    n9, _ = add_san_move(n9, b9, "cxd4")
    n9, _ = add_san_move(n9, b9, "Qd5")
    n9, _ = add_san_move(n9, b9, "Bf4")
    n9, _ = add_san_move(n9, b9, "c6")
    n9, _ = add_san_move(n9, b9, "Nc3")
    n9, _ = add_san_move(n9, b9, "Qd7")
    n9, _ = add_san_move(n9, b9, "Qa4")
    n9, _ = add_san_move(n9, b9, "O-O")
    n9, _ = add_san_move(n9, b9, "d5!", "1 point. The only way for White to get an advantage.")

    # Sidelines 17...cxd5? and 17...Bxd5?
    b_cxd5 = b9.copy()
    n_cxd5, _ = add_san_move(n9, b_cxd5, "cxd5?")
    n_cxd5, _ = add_san_move(n_cxd5, b_cxd5, "Qxd7+-")

    b_bxd5 = b9.copy()
    n_bxd5, _ = add_san_move(n9, b_bxd5, "Bxd5?")
    n_bxd5, _ = add_san_move(n_bxd5, b_bxd5, "Nxd5+-")

    n9, _ = add_san_move(n9, b9, "Bf5")

    # Sideline 18.d6
    b_d6 = b9.copy()
    n_d6, _ = add_san_move(n9, b_d6, "d6")
    n_d6, _ = add_san_move(n_d6, b_d6, "Bf6")
    n_d6, _ = add_san_move(n_d6, b_d6, "Rad1+=")

    n9, _ = add_san_move(n9, b9, "dxc6")
    n9, _ = add_san_move(n9, b9, "bxc6")
    n9, _ = add_san_move(n9, b9, "Rad1")
    exercises.append(g9)

    # Ex 24.10: P. Romanovsky - A. Rabinovich 1920
    h10 = {
        "Event": "Chapter 24: Gambits - Exercise 24.10",
        "Site": "Moscow", "Date": "1920.??.??", "Round": "24.E10",
        "White": "P. Romanovsky", "Black": "A. Rabinovich", "Result": "1-0",
        "Annotator": "Chess Analysis", "Chapter": "24", "Section": "Exercises",
        "Award": "2 points"
    }
    g10 = create_game(h10)
    b10 = g10.board()
    n10, _ = add_san_move(g10, b10, "e4")
    n10, _ = add_san_move(n10, b10, "e5")
    n10, _ = add_san_move(n10, b10, "Nf3")
    n10, _ = add_san_move(n10, b10, "Nc6")
    n10, _ = add_san_move(n10, b10, "Bc4")
    n10, _ = add_san_move(n10, b10, "Nf6")
    n10, _ = add_san_move(n10, b10, "d4")
    n10, _ = add_san_move(n10, b10, "exd4")
    n10, _ = add_san_move(n10, b10, "O-O")
    n10, _ = add_san_move(n10, b10, "Nxe4")
    n10, _ = add_san_move(n10, b10, "Re1")
    n10, _ = add_san_move(n10, b10, "d5")
    n10, _ = add_san_move(n10, b10, "Bxd5")
    n10, _ = add_san_move(n10, b10, "Qxd5")
    n10, _ = add_san_move(n10, b10, "Nc3")
    n10, _ = add_san_move(n10, b10, "Qc4")
    n10, _ = add_san_move(n10, b10, "Nxe4")
    n10, _ = add_san_move(n10, b10, "Be6")
    n10, _ = add_san_move(n10, b10, "Bg5")
    n10, _ = add_san_move(n10, b10, "Bb4")
    n10, _ = add_san_move(n10, b10, "b3")
    n10, _ = add_san_move(n10, b10, "Qa6")
    n10, _ = add_san_move(n10, b10, "Nxd4")
    n10, _ = add_san_move(n10, b10, "Bxe1")

    # Sideline 13.Nxe6
    b_nxe6 = b10.copy()
    n_nxe6, _ = add_san_move(n10, b_nxe6, "Nxe6", "Consolation variation (1 point).")
    n_nxe6, _ = add_san_move(n_nxe6, b_nxe6, "Bxf2+!")
    n_nxe6, _ = add_san_move(n_nxe6, b_nxe6, "Kxf2")
    n_nxe6, _ = add_san_move(n_nxe6, b_nxe6, "fxe6")
    n_nxe6, _ = add_san_move(n_nxe6, b_nxe6, "Nc5")
    n_nxe6, _ = add_san_move(n_nxe6, b_nxe6, "O-O+!-+")

    n10, _ = add_san_move(n10, b10, "Nc5!", "2 points.")
    n10, _ = add_san_move(n10, b10, "Qb6")
    n10, _ = add_san_move(n10, b10, "Ndxe6!")
    n10, _ = add_san_move(n10, b10, "Bxf2+")
    n10, _ = add_san_move(n10, b10, "Kxf2")
    n10, _ = add_san_move(n10, b10, "fxe6")
    n10, _ = add_san_move(n10, b10, "Qd7+")
    n10, _ = add_san_move(n10, b10, "Kf8")
    n10, _ = add_san_move(n10, b10, "Kg3")

    # Sideline 17...Ne5
    b_ne5_10 = b10.copy()
    n_ne5_10, _ = add_san_move(n10, b_ne5_10, "Ne5")
    n_ne5_10, _ = add_san_move(n_ne5_10, b_ne5_10, "Nxe6+")
    n_ne5_10, _ = add_san_move(n_ne5_10, b_ne5_10, "Kg8")
    n_ne5_10, _ = add_san_move(n_ne5_10, b_ne5_10, "Qxg7#")

    n10, _ = add_san_move(n10, b10, "Qxc5")
    n10, _ = add_san_move(n10, b10, "Rf1+")
    n10, _ = add_san_move(n10, b10, "Qf5")
    n10, _ = add_san_move(n10, b10, "Rxf5+")
    n10, _ = add_san_move(n10, b10, "exf5")
    n10, _ = add_san_move(n10, b10, "Qxf5+")
    n10, _ = add_san_move(n10, b10, "Ke8")
    n10, _ = add_san_move(n10, b10, "Qe6+")
    n10, _ = add_san_move(n10, b10, "Kf8")
    exercises.append(g10)

    # Ex 24.11: P. Romanovsky - A. Rabinovich 1920
    h11 = {
        "Event": "Chapter 24: Gambits - Exercise 24.11",
        "Site": "Moscow", "Date": "1920.??.??", "Round": "24.E11",
        "White": "P. Romanovsky", "Black": "A. Rabinovich", "Result": "1-0",
        "FEN": "r4k1r/ppp3pp/2n1Q3/6B1/8/1P4K1/P1P3PP/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "24", "Section": "Exercises",
        "Award": "2 points"
    }
    g11 = create_game(h11, fen=h11["FEN"])
    b11 = g11.board()

    # Sidelines 1.Be3 and 1.Qd7
    b_be3 = b11.copy()
    n_be3, _ = add_san_move(g11, b_be3, "Be3!", "Equally good (2 points).")

    b_qd7 = b11.copy()
    n_qd7, _ = add_san_move(g11, b_qd7, "Qd7", "Not bad, but slower (1 point).")

    n11, _ = add_san_move(g11, b11, "Bc1!", "+- (2 points). The activation of the bishop decides immediately.")

    # Sideline 1...a5
    b_a5 = b11.copy()
    n_a5, _ = add_san_move(n11, b_a5, "a5")
    n_a5, _ = add_san_move(n_a5, b_a5, "Ba3+")
    n_a5, _ = add_san_move(n_a5, b_a5, "Nb4")
    n_a5, _ = add_san_move(n_a5, b_a5, "c3+-")

    n11, _ = add_san_move(n11, b11, "Re8")
    n11, _ = add_san_move(n11, b11, "Ba3+")
    n11, _ = add_san_move(n11, b11, "Ne7")
    n11, _ = add_san_move(n11, b11, "Bxe7+")
    n11, _ = add_san_move(n11, b11, "Rxe7")
    exercises.append(g11)

    # Ex 24.12: P. Romanovsky - A. Rabinovich 1920
    h12 = {
        "Event": "Chapter 24: Gambits - Exercise 24.12",
        "Site": "Moscow", "Date": "1920.??.??", "Round": "24.E12",
        "White": "P. Romanovsky", "Black": "A. Rabinovich", "Result": "1-0",
        "FEN": "5k1r/ppp1r1pp/4Q3/8/8/1P4K1/P1P3PP/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "24", "Section": "Exercises",
        "Award": "2 points"
    }
    g12 = create_game(h12, fen=h12["FEN"])
    b12 = g12.board()

    # Sideline 1.Qc8+
    b_qc8 = b12.copy()
    n_qc8, _ = add_san_move(g12, b_qc8, "Qc8+", "Only 1 point.")

    n12, _ = add_san_move(g12, b12, "Qf5+!", "+- (2 points).")

    # Sidelines 1...Ke8 and 1...Rf7
    b_ke8 = b12.copy()
    n_ke8, _ = add_san_move(n12, b_ke8, "Ke8")
    n_ke8, _ = add_san_move(n_ke8, b_ke8, "Qc8+")
    n_ke8, _ = add_san_move(n_ke8, b_ke8, "Kf7")
    n_ke8, _ = add_san_move(n_ke8, b_ke8, "Qxh8+-")

    b_rf7 = b12.copy()
    n_rf7, _ = add_san_move(n12, b_rf7, "Rf7")
    n_rf7, _ = add_san_move(n_rf7, b_rf7, "Qc8+")
    n_rf7, _ = add_san_move(n_rf7, b_rf7, "Ke7")
    n_rf7, _ = add_san_move(n_rf7, b_rf7, "Qxh8+-")

    n12, _ = add_san_move(n12, b12, "Kg8")
    n12, _ = add_san_move(n12, b12, "Qc8+")
    n12, _ = add_san_move(n12, b12, "Kf7")
    n12, _ = add_san_move(n12, b12, "Qxh8+-")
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
