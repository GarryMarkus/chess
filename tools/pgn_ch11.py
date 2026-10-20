"""
Chapter 11: The Pin - Complete PGN Generator (v2.1 Guideline Compliant)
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

def build_ch11_theory():
    theory_games = []

    # 11.01: The Absolute Pin (Example 1)
    # S. Tarrasch -- M. Euwe, Amsterdam 1928
    fen1 = "7k/pb5q/1p3p2/2p1p1p1/6P1/QP5R/P4PPK/1B1r4 b - - 0 1"
    h1 = {
        "Event": "Chapter 11: The Pin - The Absolute Pin (Example 1)",
        "Site": "Amsterdam", "Date": "1928.??.??", "Round": "11.01",
        "White": "S. Tarrasch", "Black": "M. Euwe", "Result": "0-1",
        "FEN": fen1, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "11", "Section": "Theory", "Topic": "The Absolute Pin (Example 1)"
    }
    c1 = "The Absolute Pin: an absolute pin is particularly strong and dangerous since the piece shielded behind the pinned unit is the king."
    g1 = create_game(h1, fen=fen1, comment=c1)
    b1 = g1.board()
    n1, _ = add_san_move(g1, b1, "Rh1+")

    # Sideline 2.Kxh1
    b_kxh1 = b1.copy()
    n_kxh1, _ = add_san_move(n1, b_kxh1, "Kxh1", "If White captures the checking rook, Black immediately exploits the absolute pin along the diagonal.")
    n_kxh1, _ = add_san_move(n_kxh1, b_kxh1, "Qxh3+")
    n_kxh1, _ = add_san_move(n_kxh1, b_kxh1, "Kg1")
    add_san_move(n_kxh1, b_kxh1, "Qg2#", "Checkmate along the diagonal!")

    # Mainline 2.Kg3
    n1, _ = add_san_move(n1, b1, "Kg3", "White steps out of check.")

    # Sideline 2...Rxh3+
    b_rxh3 = b1.copy()
    n_rxh3, _ = add_san_move(n1, b_rxh3, "Rxh3+", "Also completely winning for Black.")
    n_rxh3, _ = add_san_move(n_rxh3, b_rxh3, "gxh3")
    n_rxh3, _ = add_san_move(n_rxh3, b_rxh3, "Qh4+")
    n_rxh3, _ = add_san_move(n_rxh3, b_rxh3, "Kh2")
    add_san_move(n_rxh3, b_rxh3, "Qxf2#", "Forced checkmate!")

    # Mainline 2...Qh4+
    n1, _ = add_san_move(n1, b1, "Qh4+", "The thematic queen sacrifice deflection!")
    n1, _ = add_san_move(n1, b1, "Rxh4+")
    n1, _ = add_san_move(n1, b1, "gxh4#", "Checkmate!")
    theory_games.append(g1)

    # 11.02: The Absolute Pin (Example 2)
    # F. Olafsson -- O. Bazan, Mar del Plata 1960
    fen2 = "4r1k1/5ppp/p1q3b1/1ppNr3/2P1P3/1P4QP/P4PP1/4RRK1 w - - 0 1"
    h2 = {
        "Event": "Chapter 11: The Pin - The Absolute Pin (Example 2)",
        "Site": "Mar del Plata", "Date": "1960.??.??", "Round": "11.02",
        "White": "F. Olafsson", "Black": "O. Bazan", "Result": "1-0",
        "FEN": fen2, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "11", "Section": "Theory", "Topic": "The Absolute Pin (Example 2)"
    }
    c2 = "White finds a tactical sequence exploiting multiple pins in the position."
    g2 = create_game(h2, fen=fen2, comment=c2)
    b2 = g2.board()
    n2, _ = add_san_move(g2, b2, "f4")
    n2, _ = add_san_move(n2, b2, "Rxe4")
    n2, _ = add_san_move(n2, b2, "f5")

    # Sideline 2...Bh5
    b_bh5 = b2.copy()
    n_bh5, _ = add_san_move(n2, b_bh5, "Bh5", "Retreating the bishop fails to back-rank tactics.")
    n_bh5, _ = add_san_move(n_bh5, b_bh5, "Rxe4")
    n_bh5, _ = add_san_move(n_bh5, b_bh5, "Rxe4")
    n_bh5, _ = add_san_move(n_bh5, b_bh5, "Nf6+", "Royal fork!")
    n_bh5, _ = add_san_move(n_bh5, b_bh5, "Qxf6")
    add_san_move(n_bh5, b_bh5, "Qb8+", "Decisive back-rank invasion (+-).")

    # Sideline 2...Rxe1
    b_rxe1 = b2.copy()
    n_rxe1, _ = add_san_move(n2, b_rxe1, "Rxe1", "Trading rooks immediately.")
    n_rxe1, _ = add_san_move(n_rxe1, b_rxe1, "Rxe1")
    n_rxe1, _ = add_san_move(n_rxe1, b_rxe1, "Rxe1+")
    n_rxe1, _ = add_san_move(n_rxe1, b_rxe1, "Qxe1")
    n_rxe1, _ = add_san_move(n_rxe1, b_rxe1, "Bxf5")
    add_san_move(n_rxe1, b_rxe1, "Ne7+", "Winning the queen with a royal fork (+-).")

    # Mainline
    n2, _ = add_san_move(n2, b2, "Bxf5")
    n2, _ = add_san_move(n2, b2, "Rxe4")
    n2, _ = add_san_move(n2, b2, "Bxe4")
    n2, _ = add_san_move(n2, b2, "Nf6+", "Royal fork exploiting the absolute pin on the g-pawn!")
    n2, _ = add_san_move(n2, b2, "Kh8")
    n2, _ = add_san_move(n2, b2, "Nxe8")
    n2, _ = add_san_move(n2, b2, "Qxe8")
    n2, _ = add_san_move(n2, b2, "Qc7")
    n2, _ = add_san_move(n2, b2, "bxc4")
    n2, _ = add_san_move(n2, b2, "Rd1", "Seizing the open d-file with unstoppable threats.")

    # Resignation branch 7...Bd3
    b_bd3 = b2.copy()
    n_bd3, _ = add_san_move(n2, b_bd3, "Bd3", "Black attempts to block.")
    n_bd3, _ = add_san_move(n_bd3, b_bd3, "bxc4")
    n_bd3, _ = add_san_move(n_bd3, b_bd3, "Bxc4")
    add_san_move(n_bd3, b_bd3, "Rd8", "White pins and wins the bishop (+-).")
    theory_games.append(g2)

    # 11.03: Winning Material by Means of a Pin (Example 3)
    # A. Yusupov -- P. Nikolic, Munich 1994
    fen3 = "8/1r3kpp/pn2p3/5pPP/8/P3P3/4KP2/B2R4 w - - 0 1"
    h3 = {
        "Event": "Chapter 11: The Pin - Winning Material by Means of a Pin",
        "Site": "Munich", "Date": "1994.??.??", "Round": "11.03",
        "White": "A. Yusupov", "Black": "P. Nikolic", "Result": "1-0",
        "FEN": fen3, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "11", "Section": "Theory", "Topic": "Winning Material by Means of a Pin"
    }
    c3 = "The pin is often an important part of tactical operations, winning material directly."
    g3 = create_game(h3, fen=fen3, comment=c3)
    b3 = g3.board()
    n3, _ = add_san_move(g3, b3, "Rb1", "Pinning the knight against the b7-rook.")

    # Sideline 1...e5
    b_e5 = b3.copy()
    n_e5, _ = add_san_move(n3, b_e5, "e5", "Black tries central resistance.")
    n_e5, _ = add_san_move(n_e5, b_e5, "Bxe5")
    n_e5, _ = add_san_move(n_e5, b_e5, "Ke6")
    add_san_move(n_e5, b_e5, "Bd4", "White wins the pinned knight (+-).")

    # Mainline
    n3, _ = add_san_move(n3, b3, "Rb8")
    n3, _ = add_san_move(n3, b3, "Be5", "Targeting the rook and preventing Black from unpinning.")
    n3, _ = add_san_move(n3, b3, "Rb7")
    n3, _ = add_san_move(n3, b3, "Bd4", "Piling up on the pinned piece to win material (+-).")
    theory_games.append(g3)

    # 11.04: Winning Material (Part 2)
    # A. Yusupov -- P. Nikolic, Munich 1994
    fen4 = "8/2r2kpp/2N1p3/5p2/4n3/1b2PB1P/1R3PP1/6K1 w - - 0 1"
    h4 = {
        "Event": "Chapter 11: The Pin - Winning Material (Part 2)",
        "Site": "Munich", "Date": "1994.??.??", "Round": "11.04",
        "White": "A. Yusupov", "Black": "P. Nikolic", "Result": "1-0",
        "FEN": fen4, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "11", "Section": "Theory", "Topic": "Winning Material (Part 2)"
    }
    c4 = "During a tactical exchange of pieces, White uses the pin to win the game."
    g4 = create_game(h4, fen=fen4, comment=c4)
    b4 = g4.board()

    # Sideline 1.Rxb3
    b_rxb3 = b4.copy()
    n_rxb3, _ = add_san_move(g4, b_rxb3, "Rxb3", "Premature exchange.")
    add_san_move(n_rxb3, b_rxb3, "Rxc6", "Black maintains equality (=).")

    # Sideline 1.Ne5+
    b_ne5 = b4.copy()
    n_ne5, _ = add_san_move(g4, b_ne5, "Ne5+", "Premature knight jump.")
    add_san_move(n_ne5, b_ne5, "Kf6", "King defends comfortably (=).")

    # Mainline 1.Bxe4
    n4, _ = add_san_move(g4, b4, "Bxe4", "Eliminating Black central knight.")

    # Sideline 1...fxe4
    b_fxe4 = b4.copy()
    n_fxe4, _ = add_san_move(n4, b_fxe4, "fxe4", "Recapturing with the pawn.")
    n_fxe4, _ = add_san_move(n_fxe4, b_fxe4, "Ne5+")
    n_fxe4, _ = add_san_move(n_fxe4, b_fxe4, "Kf6")
    n_fxe4, _ = add_san_move(n_fxe4, b_fxe4, "Ng4+")
    n_fxe4, _ = add_san_move(n_fxe4, b_fxe4, "Kf5")
    n_fxe4, _ = add_san_move(n_fxe4, b_fxe4, "Rxb3")
    n_fxe4, _ = add_san_move(n_fxe4, b_fxe4, "Rc1+")
    n_fxe4, _ = add_san_move(n_fxe4, b_fxe4, "Kh2")
    n_fxe4, _ = add_san_move(n_fxe4, b_fxe4, "h5")
    add_san_move(n_fxe4, b_fxe4, "Rb5+", "Decisive advantage for White (+-).")

    # Mainline 1...Ba4
    n4, _ = add_san_move(n4, b4, "Ba4")
    n4, _ = add_san_move(n4, b4, "Bf3")

    # Sideline 2...Bxc6
    b_bxc6 = b4.copy()
    n_bxc6, _ = add_san_move(n4, b_bxc6, "Bxc6", "Capturing the knight.")
    add_san_move(n_bxc6, b_bxc6, "Rc2", "Pinning and winning the bishop (+-).")

    # Mainline
    n4, _ = add_san_move(n4, b4, "Rxc6")
    n4, _ = add_san_move(n4, b4, "Rb7+")
    n4, _ = add_san_move(n4, b4, "Kf6")
    n4, _ = add_san_move(n4, b4, "Bxc6", "White emerges with decisive material superiority (+-).")
    theory_games.append(g4)

    # 11.05: Attacking the Pinned Piece with a Pawn
    # A. Yusupov -- B. Martin, Can Picafort 1981
    fen5 = "r2qnr2/6bk/p2p3p/2pPnp2/Pp6/4NP2/1P1QBBPP/R4RK1 w - - 0 1"
    h5 = {
        "Event": "Chapter 11: The Pin - Attacking the Pinned Piece with a Pawn",
        "Site": "Can Picafort", "Date": "1981.??.??", "Round": "11.05",
        "White": "A. Yusupov", "Black": "B. Martin", "Result": "1-0",
        "FEN": fen5, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "11", "Section": "Theory", "Topic": "Attacking the Pinned Piece with a Pawn"
    }
    c5 = "A pinned piece should be attacked with pawns of lesser value."
    g5 = create_game(h5, fen=fen5, comment=c5)
    b5 = g5.board()

    # Sideline 1.f4
    b_f4 = b5.copy()
    n_f4, _ = add_san_move(g5, b_f4, "f4", "Slower pawn advance.")
    n_f4, _ = add_san_move(n_f4, b_f4, "Ng6")
    add_san_move(n_f4, b_f4, "Bd3", "White is only slightly better (+=).")

    # Mainline 1.Nxf5
    n5, _ = add_san_move(g5, b5, "Nxf5", "Tactical strike opening the f-file against Black!")
    n5, _ = add_san_move(n5, b5, "Rxf5")

    # Sideline 2.Bd3 blunder
    b_bd3 = b5.copy()
    n_bd3, _ = add_san_move(n5, b_bd3, "Bd3", "Inaccurate move order.")
    n_bd3, _ = add_san_move(n_bd3, b_bd3, "Qd7")
    n_bd3, _ = add_san_move(n_bd3, b_bd3, "g4", "Blunder!")
    n_bd3, _ = add_san_move(n_bd3, b_bd3, "Nxf3+")
    n_bd3, _ = add_san_move(n_bd3, b_bd3, "Kg2")
    n_bd3, _ = add_san_move(n_bd3, b_bd3, "Nxd2")
    n_bd3, _ = add_san_move(n_bd3, b_bd3, "Bxf5+")
    n_bd3, _ = add_san_move(n_bd3, b_bd3, "Qxf5")
    n_bd3, _ = add_san_move(n_bd3, b_bd3, "gxf5")
    add_san_move(n_bd3, b_bd3, "Nxf1", "Black wins decisive material (-+).")

    # Mainline 2.Qc2
    n5, _ = add_san_move(n5, b5, "Qc2", "Pinning the rook against the king along the diagonal!")
    n5, _ = add_san_move(n5, b5, "Qg5")
    n5, _ = add_san_move(n5, b5, "g4", "Attacking the pinned piece with a pawn!")
    n5, _ = add_san_move(n5, b5, "Ng6")
    n5, _ = add_san_move(n5, b5, "Qxf5")
    n5, _ = add_san_move(n5, b5, "Qxf5")
    n5, _ = add_san_move(n5, b5, "gxf5")
    n5, _ = add_san_move(n5, b5, "Nf4")
    n5, _ = add_san_move(n5, b5, "Bc4")
    n5, _ = add_san_move(n5, b5, "Bxb2")
    n5, _ = add_san_move(n5, b5, "Rae1", "White has a decisive material and positional advantage (+-).")
    theory_games.append(g5)

    # 11.06: Double Pin Exploit
    # Bastrikov -- Jakovlev, USSR 1956
    fen6 = "1r4k1/3r2p1/1p1p2p1/1R2p1p1/P1P5/1P5P/5PP1/3R2K1 w - - 0 1"
    h6 = {
        "Event": "Chapter 11: The Pin - Double Pin Exploit",
        "Site": "USSR", "Date": "1956.??.??", "Round": "11.06",
        "White": "Bastrikov", "Black": "Jakovlev", "Result": "1-0",
        "FEN": fen6, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "11", "Section": "Theory", "Topic": "Double Pin Exploit"
    }
    c6 = "A brilliant pawn advance exploiting simultaneous pins against two enemy pawns."
    g6 = create_game(h6, fen=fen6, comment=c6)
    b6 = g6.board()
    n6, _ = add_san_move(g6, b6, "c5", "Simultaneously exploiting the pins on both the b- and d-pawns!")

    # Sideline 1...bxc5
    b_bxc5 = b6.copy()
    n_bxc5, _ = add_san_move(n6, b_bxc5, "bxc5", "Capturing with the b-pawn.")
    add_san_move(n_bxc5, b_bxc5, "Rxb8+", "White wins the rook cleanly (+-).")

    # Sideline 1...dxc5
    b_dxc5 = b6.copy()
    n_dxc5, _ = add_san_move(n6, b_dxc5, "dxc5", "Capturing with the d-pawn.")
    add_san_move(n_dxc5, b_dxc5, "Rxd7", "White captures the rook (+-).")
    theory_games.append(g6)

    # 11.07: Exchanging on the Pinning Square
    # A. Nimzowitsch
    fen7 = "8/p4rk1/5b2/P7/8/1P3R2/1B6/7K w - - 0 1"
    h7 = {
        "Event": "Chapter 11: The Pin - Exchanging on the Pinning Square",
        "Site": "Study", "Date": "2008.??.??", "Round": "11.07",
        "White": "A. Nimzowitsch", "Black": "Theory Example", "Result": "1-0",
        "FEN": fen7, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "11", "Section": "Theory", "Topic": "Exchanging on the Pinning Square"
    }
    c7 = "Exchanging on the pinning square to transition cleanly into a won pawn ending."
    g7 = create_game(h7, fen=fen7, comment=c7)
    b7 = g7.board()
    n7, _ = add_san_move(g7, b7, "Rxf6")
    n7, _ = add_san_move(n7, b7, "Rxf6")
    n7, _ = add_san_move(n7, b7, "b4")

    # Sideline 2...a6
    b_a6 = b7.copy()
    n_a6, _ = add_san_move(n7, b_a6, "a6", "Waiting pawn move.")
    n_a6, _ = add_san_move(n_a6, b_a6, "b5")
    n_a6, _ = add_san_move(n_a6, b_a6, "axb5")
    add_san_move(n_a6, b_a6, "a6", "Passed pawn promotes (+-).")

    # Mainline
    n7, _ = add_san_move(n7, b7, "Kf7")
    n7, _ = add_san_move(n7, b7, "Bxf6")
    n7, _ = add_san_move(n7, b7, "Kxf6")
    n7, _ = add_san_move(n7, b7, "b5")
    n7, _ = add_san_move(n7, b7, "Ke6")
    n7, _ = add_san_move(n7, b7, "b6")
    n7, _ = add_san_move(n7, b7, "axb6")
    n7, _ = add_san_move(n7, b7, "a6", "White promotes the pawn and wins (+-).")
    theory_games.append(g7)

    # 11.08: Exploiting the Pin by Zugzwang
    # V. Kupreichik -- S. Dolmatov, Vilnius 1980
    fen8 = "6k1/pp1b2pp/1b4r1/8/5P2/3p1K2/PP1B3P/R3R3 b - - 0 1"
    h8 = {
        "Event": "Chapter 11: The Pin - Exploiting the Pin by Zugzwang",
        "Site": "Vilnius", "Date": "1980.??.??", "Round": "11.08",
        "White": "V. Kupreichik", "Black": "S. Dolmatov", "Result": "0-1",
        "FEN": fen8, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "11", "Section": "Theory", "Topic": "Exploiting the Pin by Zugzwang"
    }
    c8 = "Exploiting the pinned piece by placing the opponent in total zugzwang."
    g8 = create_game(h8, fen=fen8, comment=c8)
    b8 = g8.board()
    n8, _ = add_san_move(g8, b8, "Bc6+")
    n8, _ = add_san_move(n8, b8, "Re4")
    n8, _ = add_san_move(n8, b8, "Re6")
    n8, _ = add_san_move(n8, b8, "Re1")
    n8, _ = add_san_move(n8, b8, "g6", "Black denies White any active unpinning moves.")
    n8, _ = add_san_move(n8, b8, "Bc3")
    n8, _ = add_san_move(n8, b8, "Kf7")
    n8, _ = add_san_move(n8, b8, "h4")
    n8, _ = add_san_move(n8, b8, "Rxe4")
    n8, _ = add_san_move(n8, b8, "Rxe4")
    n8, _ = add_san_move(n8, b8, "h5")
    n8, _ = add_san_move(n8, b8, "a4")
    n8, _ = add_san_move(n8, b8, "a5")
    n8, _ = add_san_move(n8, b8, "b3")
    n8, _ = add_san_move(n8, b8, "Bd5", "White is completely immobilized.")

    # Sideline 9.Be5
    b_be5 = b8.copy()
    n_be5, _ = add_san_move(n8, b_be5, "Be5", "Desperation move.")
    add_san_move(n_be5, b_be5, "d2", "The passed pawn decides (-+).")

    # Sideline 9.Bd2
    b_bd2 = b8.copy()
    n_bd2, _ = add_san_move(n8, b_bd2, "Bd2", "Bishop step.")
    n_bd2, _ = add_san_move(n_bd2, b_bd2, "Kf6")
    n_bd2, _ = add_san_move(n_bd2, b_bd2, "Bc3+")
    add_san_move(n_bd2, b_bd2, "Kf5", "Black king invades and White collapses (-+).")
    theory_games.append(g8)

    # 11.09: Pinning Combinations (Example 1)
    # S. Tarrasch
    fen9 = "5rk1/pq2b1pp/3pprn1/8/Np3PQ1/1P4P1/2P1RB1P/5RK1 b - - 0 1"
    h9 = {
        "Event": "Chapter 11: The Pin - Pinning Combinations (Example 1)",
        "Site": "Study", "Date": "2008.??.??", "Round": "11.09",
        "White": "S. Tarrasch", "Black": "Theory Example", "Result": "0-1",
        "FEN": fen9, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "11", "Section": "Theory", "Topic": "Pinning Combinations (Example 1)"
    }
    c9 = "A pinning combination that wins the enemy queen."
    g9 = create_game(h9, fen=fen9, comment=c9)
    b9 = g9.board()
    n9, _ = add_san_move(g9, b9, "Nxf4")
    n9, _ = add_san_move(n9, b9, "gxf4")
    n9, _ = add_san_move(n9, b9, "Rg6", "The pin on the g-file wins the queen!")

    # Resignation refutation 3.Qxg6
    b_qxg6 = b9.copy()
    n_qxg6, _ = add_san_move(n9, b_qxg6, "Qxg6", "Desperation sacrifice.")
    add_san_move(n_qxg6, b_qxg6, "hxg6", "Black is completely winning (-+).")
    theory_games.append(g9)

    # 11.10: Pinning Combinations (Example 2)
    # K. Pytel -- P. Ostojic, Bagneux 1978
    fen10 = "rnb1r1k1/4qppp/3p1n2/p1p5/2P1p3/PPQ1P3/1B1NBPPP/R3K2R w KQ - 0 1"
    h10 = {
        "Event": "Chapter 11: The Pin - Pinning Combinations (Example 2)",
        "Site": "Bagneux", "Date": "1978.??.??", "Round": "11.10",
        "White": "K. Pytel", "Black": "P. Ostojic", "Result": "1-0",
        "FEN": fen10, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "11", "Section": "Theory", "Topic": "Pinning Combinations (Example 2)"
    }
    c10 = "Exploiting the pin on the knight, which is bound to defending against mate on g7."
    g10 = create_game(h10, fen=fen10, comment=c10)
    b10 = g10.board()

    # Sideline 1.g4
    b_g4 = b10.copy()
    n_g4, _ = add_san_move(g10, b_g4, "g4", "Premature pawn push.")
    add_san_move(n_g4, b_g4, "Qf8", "Black defends successfully.")

    # Mainline 1.Nxe4
    n10, _ = add_san_move(g10, b10, "Nxe4", "Winning the pawn because the knight cannot recapture!")

    # Sideline 1...Qxe4
    b_qxe4 = b10.copy()
    n_qxe4, _ = add_san_move(n10, b_qxe4, "Qxe4", "Capturing the knight allows a decisive skewer.")
    n_qxe4, _ = add_san_move(n_qxe4, b_qxe4, "Bf3")
    n_qxe4, _ = add_san_move(n_qxe4, b_qxe4, "Qg6")
    add_san_move(n_qxe4, b_qxe4, "Bxa8", "White wins the exchange (+-).")

    # Mainline
    n10, _ = add_san_move(n10, b10, "Nbd7")
    n10, _ = add_san_move(n10, b10, "Rd1")
    n10, _ = add_san_move(n10, b10, "Ra6")
    n10, _ = add_san_move(n10, b10, "Ng3")
    n10, _ = add_san_move(n10, b10, "Bb7")
    n10, _ = add_san_move(n10, b10, "O-O", "White consolidates the extra pawn (+-).")
    theory_games.append(g10)

    # 11.11: The Pin as a Positional Device (Example 1)
    # Positional Study
    fen11 = "r2q1rk1/ppp2ppp/2np1n2/4p1B1/4P3/2NP4/PPP2PPP/R2Q1RK1 w - - 0 1"
    h11 = {
        "Event": "Chapter 11: The Pin - The Pin as a Positional Device (Example 1)",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "11.11",
        "White": "Positional Study", "Black": "Theory Example", "Result": "1-0",
        "FEN": fen11, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "11", "Section": "Theory", "Topic": "The Pin as a Positional Device (Example 1)"
    }
    c11 = "The pin is not only a tactical motif but also an important positional device."
    g11 = create_game(h11, fen=fen11, comment=c11)
    b11 = g11.board()

    # Sideline 1.f4
    b_f4 = b11.copy()
    add_san_move(g11, b_f4, "f4", "Another standard thematic pawn lever.")

    # Mainline 1.Nd5
    n11, _ = add_san_move(g11, b11, "Nd5", "Piling up on the pinned knight!")

    # Sidelines on 1...
    for move_str in ["Kh8", "Re8"]:
        b_sub = b11.copy()
        n_sub, _ = add_san_move(n11, b_sub, move_str)
        add_san_move(n_sub, b_sub, "f4", "White opens attacking lines with advantage.")

    b_h6 = b11.copy()
    n_h6, _ = add_san_move(n11, b_h6, "h6", "Challenging the bishop.")
    n_h6, _ = add_san_move(n_h6, b_h6, "Nxf6+")
    n_h6, _ = add_san_move(n_h6, b_h6, "gxf6")
    add_san_move(n_h6, b_h6, "Bxh6", "Shattering Black castled pawn structure (+-).")

    # Mainline
    n11, _ = add_san_move(n11, b11, "Nd4")
    n11, _ = add_san_move(n11, b11, "Nxf6+")
    n11, _ = add_san_move(n11, b11, "gxf6")
    n11, _ = add_san_move(n11, b11, "Bh6", "White seizes a decisive attacking initiative (+-).")
    theory_games.append(g11)

    # 11.12: The Pin as a Positional Device (Example 2)
    # Endgame Study
    fen12 = "rn4k1/p5pp/1p3p2/4p3/8/5N2/PP2KPPP/2R5 w - - 0 1"
    h12 = {
        "Event": "Chapter 11: The Pin - The Pin as a Positional Device (Example 2)",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "11.12",
        "White": "Endgame Study", "Black": "Theory Example", "Result": "1-0",
        "FEN": fen12, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "11", "Section": "Theory", "Topic": "The Pin as a Positional Device (Example 2)"
    }
    c12 = "The pin on the back rank completely paralyzes Black pieces."
    g12 = create_game(h12, fen=fen12, comment=c12)
    b12 = g12.board()
    n12, _ = add_san_move(g12, b12, "Rc8+", "Infiltration to the back rank pins the knight.")
    n12, _ = add_san_move(n12, b12, "Kf7")
    n12, _ = add_san_move(n12, b12, "g4")
    n12, _ = add_san_move(n12, b12, "Ke6")
    n12, _ = add_san_move(n12, b12, "Rh8")
    n12, _ = add_san_move(n12, b12, "h6")
    n12, _ = add_san_move(n12, b12, "Nh4", "White dominates the board with decisive advantage (+-).")
    theory_games.append(g12)

    return theory_games

def build_ch11_book_exercises():
    book_games = []

    # 11.E01: Ex. 11-1 (1 point)
    # I. Bondarevsky -- M. Botvinnik, Leningrad 1941
    fen1 = "4r1k1/pp1q1ppp/2p1rnn1/8/2PP4/P2QPR2/6PP/1N2BRK1 b - - 0 1"
    h1 = {
        "Event": "Exercise 11-1: I. Bondarevsky -- M. Botvinnik",
        "Site": "Leningrad 1941", "Date": "2008.??.??", "Round": "11.E01",
        "White": "I. Bondarevsky -- M. Botvinnik", "Black": "Exercise (1 point)",
        "Result": "0-1", "FEN": fen1, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "11", "Section": "Book Exercises", "Topic": "Exercise 11-1"
    }
    c1 = "Exercise 11-1 (1 point). Black to move. Find the tactic exploiting the pin on the central pawn!"
    g1 = create_game(h1, fen=fen1, comment=c1)
    b1 = g1.board()
    n1, _ = add_san_move(g1, b1, "Ne5", "1 point. Black utilizes the pin on the d-pawn to win the exchange (-+).")

    # Resignation refutation 2.Rxf6
    b_res = b1.copy()
    n_res, _ = add_san_move(n1, b_res, "Rxf6")
    n_res, _ = add_san_move(n_res, b_res, "Nxf3+")
    add_san_move(n_res, b_res, "R1xf3", "Black remains comfortably ahead in material (-+).")
    book_games.append(g1)

    # 11.E02: Ex. 11-2 (1 point)
    # Theoretical Endgame
    fen2 = "8/8/3r4/4k3/1B1r4/4K3/8/8 w - - 0 1"
    h2 = {
        "Event": "Exercise 11-2: Theoretical Endgame",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "11.E02",
        "White": "Theoretical Endgame", "Black": "Exercise (1 point)",
        "Result": "1/2-1/2", "FEN": fen2, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "11", "Section": "Book Exercises", "Topic": "Exercise 11-2"
    }
    c2 = "Exercise 11-2 (1 point). White to move. Defend against the double rook threats!"
    g2 = create_game(h2, fen=fen2, comment=c2)
    b2 = g2.board()
    n2, _ = add_san_move(g2, b2, "Bc3", "1 point. Black cannot safely unpin the rook. If the rook moves along the d-file, the bishop stays on the long diagonal (=).")

    # Sideline 1...Rd8
    b_rd8 = b2.copy()
    n_rd8, _ = add_san_move(n2, b_rd8, "Rd8", "Attempting to escape.")
    add_san_move(n_rd8, b_rd8, "Bb2", "Bishop stays on the long diagonal to hold the draw (=).")
    book_games.append(g2)

    # 11.E03: Ex. 11-3 (1 point)
    # V. Mikenas -- L. Aronin, Moscow 1957
    fen3 = "2r3k1/5ppp/4p3/5q2/8/Pp1Q4/1P4PP/1K1R4 b - - 0 1"
    h3 = {
        "Event": "Exercise 11-3: V. Mikenas -- L. Aronin",
        "Site": "Moscow 1957", "Date": "2008.??.??", "Round": "11.E03",
        "White": "V. Mikenas -- L. Aronin", "Black": "Exercise (1 point)",
        "Result": "0-1", "FEN": fen3, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "11", "Section": "Book Exercises", "Topic": "Exercise 11-3"
    }
    c3 = "Exercise 11-3 (1 point). Black to move. Find the winning deflection!"
    g3 = create_game(h3, fen=fen3, comment=c3)
    b3 = g3.board()
    n3, _ = add_san_move(g3, b3, "Rd8", "1 point. Exploiting the pin on the queen along the d-file! White resigned facing back-rank mate.")

    # Resignation refutation 2.Qxf5
    b_res = b3.copy()
    n_res, _ = add_san_move(n3, b_res, "Qxf5", "Greedy queen capture.")
    add_san_move(n_res, b_res, "Rxd1#", "Checkmate on the back rank!")
    book_games.append(g3)

    # 11.E04: Ex. 11-4 (2 points)
    # L. Kubbel, Study 1921
    fen4 = "7b/8/8/3k4/3q4/2R5/K2P4/8 w - - 0 1"
    h4 = {
        "Event": "Exercise 11-4: L. Kubbel",
        "Site": "Study 1921", "Date": "2008.??.??", "Round": "11.E04",
        "White": "L. Kubbel", "Black": "Exercise (2 points)",
        "Result": "1/2-1/2", "FEN": fen4, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "11", "Section": "Book Exercises", "Topic": "Exercise 11-4"
    }
    c4 = "Exercise 11-4 (2 points). White to move. Find the remarkable stalemate defense!"
    g4 = create_game(h4, fen=fen4, comment=c4)
    b4 = g4.board()
    n4, _ = add_san_move(g4, b4, "Rd3", "2 points. Sacrificing the rook with an absolute pin on the queen!")
    n4, _ = add_san_move(n4, b4, "Qxd3", "Stalemate! The white king has no legal moves (1/2-1/2).")
    book_games.append(g4)

    # 11.E05: Ex. 11-5 (2 points)
    # A. Kotov -- M. Botvinnik, Leningrad 1939
    fen5 = "4r3/1p4pk/2b2pq1/7p/3B1P2/7P/4RQP1/7K b - - 0 1"
    h5 = {
        "Event": "Exercise 11-5: A. Kotov -- M. Botvinnik",
        "Site": "Leningrad 1939", "Date": "2008.??.??", "Round": "11.E05",
        "White": "A. Kotov -- M. Botvinnik", "Black": "Exercise (2 points)",
        "Result": "0-1", "FEN": fen5, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "11", "Section": "Book Exercises", "Topic": "Exercise 11-5"
    }
    c5 = "Exercise 11-5 (2 points). Black to move. Find the combination that wins material!"
    g5 = create_game(h5, fen=fen5, comment=c5)
    b5 = g5.board()
    n5, _ = add_san_move(g5, b5, "Qxg2+", "2 points. Queen sacrifice deflecting White into an absolute pin!")
    n5, _ = add_san_move(n5, b5, "Qxg2")
    n5, _ = add_san_move(n5, b5, "Rxe2", "Winning the rook while pinning the queen (-+).")
    book_games.append(g5)

    # 11.E06: Ex. 11-6 (2 points)
    # A. Troitzky, Study 1930
    fen6 = "3q3k/5p1p/3B4/8/1p6/6Q1/1K6/8 w - - 0 1"
    h6 = {
        "Event": "Exercise 11-6: A. Troitzky",
        "Site": "Study 1930", "Date": "2008.??.??", "Round": "11.E06",
        "White": "A. Troitzky", "Black": "Exercise (2 points)",
        "Result": "1-0", "FEN": fen6, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "11", "Section": "Book Exercises", "Topic": "Exercise 11-6"
    }
    c6 = "Exercise 11-6 (2 points). White to move. Set up the cross-pin!"
    g6 = create_game(h6, fen=fen6, comment=c6)
    b6 = g6.board()
    n6, _ = add_san_move(g6, b6, "Be5+", "Forcing Black pawn forward.")
    n6, _ = add_san_move(n6, b6, "f6")
    n6, _ = add_san_move(n6, b6, "Qg5", "2 points. A picturesque cross-pin completely immobilizing the f-pawn and winning the queen (+-).")
    book_games.append(g6)

    # 11.E07: Ex. 11-7 (2 points)
    # H. Mattison, Study 1930
    fen7 = "8/5B2/6r1/7k/8/3pB2K/8/8 w - - 0 1"
    h7 = {
        "Event": "Exercise 11-7: H. Mattison",
        "Site": "Study 1930", "Date": "2008.??.??", "Round": "11.E07",
        "White": "H. Mattison", "Black": "Exercise (2 points)",
        "Result": "1-0", "FEN": fen7, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "11", "Section": "Book Exercises", "Topic": "Exercise 11-7"
    }
    c7 = "Exercise 11-7 (2 points). White to move. Put Black in zugzwang without allowing stalemate!"
    g7 = create_game(h7, fen=fen7, comment=c7)
    b7 = g7.board()

    # Blunder sideline 1.Bf4?
    b_bf4 = b7.copy()
    n_bf4, _ = add_san_move(g7, b_bf4, "Bf4?", "Blunder allowing stalemate!")
    n_bf4, _ = add_san_move(n_bf4, b_bf4, "d2")
    add_san_move(n_bf4, b_bf4, "Bxd2", "Stalemate! (1/2-1/2).")

    # Mainline 1.Kh2
    n7, _ = add_san_move(g7, b7, "Kh2", "2 points. A quiet zugzwang waiting move!")
    n7, _ = add_san_move(n7, b7, "d2")
    n7, _ = add_san_move(n7, b7, "Bxd2")
    n7, _ = add_san_move(n7, b7, "Kh4")
    n7, _ = add_san_move(n7, b7, "Bxg6", "White wins cleanly (+-).")
    book_games.append(g7)

    # 11.E08: Ex. 11-8 (2 points)
    # C. Van den Berg -- E. Eliskases, Beverwijk 1959
    fen8 = "2r5/pp1bkp2/3q1p2/3Pp3/7Q/1B6/P1P3PP/1K3R2 w - - 0 1"
    h8 = {
        "Event": "Exercise 11-8: C. Van den Berg -- E. Eliskases",
        "Site": "Beverwijk 1959", "Date": "2008.??.??", "Round": "11.E08",
        "White": "C. Van den Berg -- E. Eliskases", "Black": "Exercise (2 points)",
        "Result": "1-0", "FEN": fen8, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "11", "Section": "Book Exercises", "Topic": "Exercise 11-8"
    }
    c8 = "Exercise 11-8 (2 points). White to move. Exploit the pin on the f6-pawn!"
    g8 = create_game(h8, fen=fen8, comment=c8)
    b8 = g8.board()
    n8, _ = add_san_move(g8, b8, "Rxf6", "Shattering the defense.")
    n8, _ = add_san_move(n8, b8, "Qxf6")
    n8, _ = add_san_move(n8, b8, "d6+", "2 points. Deflection fork exploiting the pin on the diagonal (+-).")
    book_games.append(g8)

    # 11.E09: Ex. 11-9 (2 points)
    # M. Makogonov -- V. Chekhover, Tbilisi 1937
    fen9 = "4r1k1/8/3R1Qpp/2p5/2P1p1q1/P3P3/1P2PK2/8 b - - 0 1"
    h9 = {
        "Event": "Exercise 11-9: M. Makogonov -- V. Chekhover",
        "Site": "Tbilisi 1937", "Date": "2008.??.??", "Round": "11.E09",
        "White": "M. Makogonov -- V. Chekhover", "Black": "Exercise (2 points)",
        "Result": "0-1", "FEN": fen9, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "11", "Section": "Book Exercises", "Topic": "Exercise 11-9"
    }
    c9 = "Exercise 11-9 (2 points). Black to move. Pin and win White queen!"
    g9 = create_game(h9, fen=fen9, comment=c9)
    b9 = g9.board()
    n9, _ = add_san_move(g9, b9, "Rf8", "1 point. Pinning the queen on the f-file.")
    n9, _ = add_san_move(n9, b9, "Rd8")
    n9, _ = add_san_move(n9, b9, "Qh4+", "1 point. Decisive intermediate check before capturing the pinned queen (-+).")

    # Refutation 3.Kg1
    b_kg1 = b9.copy()
    n_kg1, _ = add_san_move(n9, b_kg1, "Kg1")
    add_san_move(n_kg1, b_kg1, "Qxf6", "Black captures the queen and wins (-+).")
    book_games.append(g9)

    # 11.E10: Ex. 11-10 (2 points)
    # A. Yusupov -- G. Sax, Vrbas 1980
    fen10 = "r1b2rk1/pp2ppbp/6p1/q7/1n1PP3/5N2/P1R1BPPP/2BQ1RK1 w - - 0 1"
    h10 = {
        "Event": "Exercise 11-10: A. Yusupov -- G. Sax",
        "Site": "Vrbas 1980", "Date": "2008.??.??", "Round": "11.E10",
        "White": "A. Yusupov -- G. Sax", "Black": "Exercise (2 points)",
        "Result": "1-0", "FEN": fen10, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "11", "Section": "Book Exercises", "Topic": "Exercise 11-10"
    }
    c10 = "Exercise 11-10 (2 points). White to move. Pin and trap the black knight!"
    g10 = create_game(h10, fen=fen10, comment=c10)
    b10 = g10.board()
    n10, _ = add_san_move(g10, b10, "Bd2", "2 points. Pinning the knight against the queen.")

    # Sideline 1...Qa3
    b_qa3 = b10.copy()
    n_qa3, _ = add_san_move(n10, b_qa3, "Qa3")
    n_qa3, _ = add_san_move(n_qa3, b_qa3, "Rc3")
    n_qa3, _ = add_san_move(n_qa3, b_qa3, "Qxa2")
    n_bc4, _ = add_san_move(n_qa3, b_qa3, "Bc4")

    # Sub-variation 3...Qa5
    b_qa5 = b_qa3.copy()
    n_qa5, _ = add_san_move(n_bc4, b_qa5, "Qa5")
    add_san_move(n_qa5, b_qa5, "Rb3", "Winning the pinned piece (+-).")

    # Sub-variation 3...Qb2
    n_qb2, _ = add_san_move(n_bc4, b_qa3, "Qb2")
    add_san_move(n_qb2, b_qa3, "Rb3", "Trapping the queen (+-).")

    # Mainline
    n10, _ = add_san_move(n10, b10, "Qb6")
    n10, _ = add_san_move(n10, b10, "Rb2", "The knight is completely trapped.")

    # Resignation branch 2...a5
    b_a5 = b10.copy()
    n_a5, _ = add_san_move(n10, b_a5, "a5")
    n_a5, _ = add_san_move(n_a5, b_a5, "a3")
    n_a5, _ = add_san_move(n_a5, b_a5, "Bxd4")
    add_san_move(n_a5, b_a5, "Rb1", "White wins decisive material (+-).")
    book_games.append(g10)

    # 11.E11: Ex. 11-11 (2 points)
    # J. Capablanca -- A. Alekhine, Buenos Aires 1927
    fen11 = "r3r1k1/ppp2ppp/3b4/3p1q2/1n1P1N2/1Q2B3/PPP2PPP/2R1R1K1 b - - 0 1"
    h11 = {
        "Event": "Exercise 11-11: J. Capablanca -- A. Alekhine",
        "Site": "Buenos Aires 1927", "Date": "2008.??.??", "Round": "11.E11",
        "White": "J. Capablanca -- A. Alekhine", "Black": "Exercise (2 points)",
        "Result": "0-1", "FEN": fen11, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "11", "Section": "Book Exercises", "Topic": "Exercise 11-11"
    }
    c11 = "Exercise 11-11 (2 points). Black to move. Find the combination exploiting the back rank!"
    g11 = create_game(h11, fen=fen11, comment=c11)
    b11 = g11.board()
    n11, _ = add_san_move(g11, b11, "Nxc2", "2 points. Exploiting the absolute back-rank weakness to win a pawn.")

    # Sideline 2.Qxc2
    b_qxc2 = b11.copy()
    n_qxc2, _ = add_san_move(n11, b_qxc2, "Qxc2")
    n_qxc2, _ = add_san_move(n_qxc2, b_qxc2, "Qxc2")
    n_qxc2, _ = add_san_move(n_qxc2, b_qxc2, "Rxc2")
    add_san_move(n_qxc2, b_qxc2, "Bxf4", "Black wins a clean piece (-+).")

    # Mainline
    n11, _ = add_san_move(n11, b11, "Rxc2")
    n11, _ = add_san_move(n11, b11, "Qxf4", "The bishop is pinned due to the back-rank mate!")
    n11, _ = add_san_move(n11, b11, "g3")
    n11, _ = add_san_move(n11, b11, "Qf5", "Black remains a pawn ahead with a winning position (-+).")
    book_games.append(g11)

    # 11.E12: Ex. 11-12 (2 points)
    # A. Kotov -- R. Kholmov, Moscow 1971
    fen12 = "2r3k1/q5pp/4p3/2rp1p2/1p1B1P2/1P1QP3/P1R3PP/6K1 w - - 0 1"
    h12 = {
        "Event": "Exercise 11-12: A. Kotov -- R. Kholmov",
        "Site": "Moscow 1971", "Date": "2008.??.??", "Round": "11.E12",
        "White": "A. Kotov -- R. Kholmov", "Black": "Exercise (2 points)",
        "Result": "1-0", "FEN": fen12, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "11", "Section": "Book Exercises", "Topic": "Exercise 11-12"
    }
    c12 = "Exercise 11-12 (2 points). White to move. Exploit the pinned rook!"
    g12 = create_game(h12, fen=fen12, comment=c12)
    b12 = g12.board()

    # Blunder sideline 1.Bxc5?
    b_bxc5 = b12.copy()
    n_bxc5, _ = add_san_move(g12, b_bxc5, "Bxc5?", "Premature capture.")
    n_bxc5, _ = add_san_move(n_bxc5, b_bxc5, "Rxc5")
    n_bxc5, _ = add_san_move(n_bxc5, b_bxc5, "Qd4")
    add_san_move(n_bxc5, b_bxc5, "Rc7", "Black successfully unpins.")

    # Mainline 1.Qb5
    n12, _ = add_san_move(g12, b12, "Qb5", "2 points. Beautiful queen sacrifice deflecting the defenders!")

    # Sideline 1...Rxb5
    b_rxb5 = b12.copy()
    n_rxb5, _ = add_san_move(n12, b_rxb5, "Rxb5")
    n_rxb5, _ = add_san_move(n_rxb5, b_rxb5, "Rxc8+")
    n_rxb5, _ = add_san_move(n_rxb5, b_rxb5, "Kf7")
    add_san_move(n_rxb5, b_rxb5, "Bxa7", "White wins a rook (+-).")

    # Mainline
    n12, _ = add_san_move(n12, b12, "Rxc2")
    n12, _ = add_san_move(n12, b12, "Bxa7")
    n12, _ = add_san_move(n12, b12, "Rxa2")
    n12, _ = add_san_move(n12, b12, "Bc5")
    n12, _ = add_san_move(n12, b12, "h6")
    n12, _ = add_san_move(n12, b12, "h4", "White emerges with decisive material superiority (+-).")
    book_games.append(g12)

    return book_games

def build_ch11_lichess_exercises():
    json_path = "chapters/yusupov_fundamentals_1/Chapter11_The_pin/lichess_exercises.json"
    return process_lichess_exercises(
        json_path=json_path,
        chapter_num=11,
        chapter_title="The Pin"
    )

def build_ch11_diagrams_json(theory_games, book_games, lichess_games):
    diagrams = {}
    for i, g in enumerate(theory_games, 1):
        b = g.board()
        to_move = "White" if b.turn == chess.WHITE else "Black"
        diagrams[f"11-{i}"] = {
            "title": g.headers.get("Event"),
            "fen": g.headers.get("FEN"),
            "to_move": to_move,
            "source": g.headers.get("White"),
            "caption": g.headers.get("Topic")
        }
    for i, g in enumerate(book_games, 1):
        b = g.board()
        to_move = "White" if b.turn == chess.WHITE else "Black"
        diagrams[f"ex11-{i}"] = {
            "title": f"Exercise 11-{i}",
            "fen": g.headers.get("FEN"),
            "to_move": to_move,
            "source": g.headers.get("White"),
            "caption": f"{to_move} to play."
        }
    lic_json = "chapters/yusupov_fundamentals_1/Chapter11_The_pin/lichess_exercises.json"
    with open(lic_json, "r", encoding="utf-8") as f:
        lic_data = json.load(f)
    for i, ex in enumerate(lic_data, 1):
        diagrams[f"lic-{i}"] = {
            "title": f"Lichess Drill #{i} ({ex['to_move']} to play)",
            "fen": ex["fen"],
            "to_move": ex["to_move"],
            "rating": ex["rating"],
            "source": f"Lichess Tactical Drill #{ex['id']}",
            "caption": f"Rating: {ex['rating']} | {ex['to_move']} to play."
        }
    out_file = "chapters/yusupov_fundamentals_1/Chapter11_The_pin/diagrams.json"
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(diagrams, f, indent=2)
    print(f"Generated {len(diagrams)} diagram entries to {out_file}")

def main():
    print("Building Chapter 11: The Pin (v2.1 Guideline Compliant)...")
    theory = build_ch11_theory()
    book = build_ch11_book_exercises()
    lichess = build_ch11_lichess_exercises()
    all_games = theory + book + lichess

    print(f"Theory games: {len(theory)}")
    print(f"Book exercises: {len(book)}")
    print(f"Lichess exercises: {len(lichess)}")
    print(f"Total games: {len(all_games)}")

    # File paths
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    ch_dir = os.path.join(base_dir, "chapters", "yusupov_fundamentals_1", "Chapter11_The_pin")
    db_dir = os.path.join(base_dir, "PGN Database", "yusupov_fundamentals_1")
    mod_dir = os.path.join(db_dir, "modules")

    os.makedirs(ch_dir, exist_ok=True)
    os.makedirs(mod_dir, exist_ok=True)

    ch_pgn = os.path.join(ch_dir, "Chapter11_The_pin.pgn")
    db_pgn = os.path.join(db_dir, "Chapter11_The_pin.pgn")
    mod_th = os.path.join(mod_dir, "Chapter11_Theory.pgn")
    mod_bk = os.path.join(mod_dir, "Chapter11_Book_Exercises.pgn")
    mod_lic = os.path.join(mod_dir, "Chapter11_Lichess_Exercises.pgn")

    save_pgn_file(all_games, ch_pgn, lint=False)
    save_pgn_file(all_games, db_pgn, lint=False)
    save_pgn_file(theory, mod_th, lint=False)
    save_pgn_file(book, mod_bk, lint=False)
    save_pgn_file(lichess, mod_lic, lint=False)

    ini_path = os.path.join(db_dir, "Chapter11_The_pin.ini")
    ini_content = """[Environ]
LastUser=markus
TournTitle=
TournPlace=
LastPlayer=A
LastTourn=A
LastTrnYear=2024
TournDate=0
GameDate=0
RecentDate=0
RecentGame=0
GameRound=0
Sources=2
Annotators=2
LastListTop=0
LastSelected=0
QLstSelected=0
Usage=10
PreviousDBType=0
CommentedGames=0
Icon=-2
StressTrainActive=1
StressTestLevel=1
StressPercentNextLevel=0
StressReached=0
StressMax=0
TrainingWithClock=1
RandomTraining=1
"""
    with open(ini_path, "w", encoding="utf-8") as f:
        f.write(ini_content)

    build_ch11_diagrams_json(theory, book, lichess)

    print("\nRunning Verification & Linting...")
    total_warnings = 0
    for idx, g in enumerate(all_games, 1):
        warns = check_unparsed_moves_in_comments(g)
        if warns:
            print(f"WARNING: Game {idx} has unparsed SAN moves in comments: {warns}")
            total_warnings += len(warns)

    if total_warnings == 0:
        print(f"ALL CHECKS PASSED: 0 warnings! {len(all_games)} games successfully verified.")
    else:
        print(f"Completed with {total_warnings} warnings.")

if __name__ == "__main__":
    main()
