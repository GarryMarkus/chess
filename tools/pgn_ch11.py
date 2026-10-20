"""
Chapter 11: The Pin - Complete PGN Generator
Theory (11-1 to 11-12), Book Exercises (11-1 to 11-12), and Lichess Exercises (24)
Fully aligned with Curriculum Standards:
- Zero moves in comments (all lines branched as real PGN variations)
- Standardized headers (no Chapter tags, no author names, no Chapter XX: prefixes)
- Root comments with clear pedagogy and starting diagram notices for FEN games
- Mainline moves added first so solution moves are always the mainline
- Standardized visual annotations (%cal, %csl)
- Synchronized output across all 5 target PGN files
"""

import os
import sys
import chess
import chess.pgn

# Add tools to path if running directly
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pgn_utils import create_game, add_san_move, process_lichess_exercises


def build_ch11_theory():
    games = []

    # ----------------------------------------------------
    # Diag 11-1: Schatz vs. Giegold, Hof 1928
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "The Pin - Example 01",
            "Site": "Hof",
            "Date": "1928.??.??",
            "Round": "11.01",
            "White": "Schatz",
            "Black": "Giegold",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "The Absolute Pin"
        },
        fen="7k/pb5q/1p3p2/2p1p1p1/6P1/QP5R/P4PPK/1B1r4 b - - 0 1",
        comment=(
            "The Absolute Pin: Schatz vs. Giegold, Hof 1928.\n"
            "Position given as a starting diagram.\n\n"
            "The pin is one of the most common and potent tactical weapons in chess. "
            "A piece is pinned when it cannot move without exposing a more valuable piece behind it to capture.\n\n"
            "When the piece shielded behind the pinned unit is the king, we speak of an absolute pin. "
            "An absolutely pinned piece cannot legally move if doing so places its own king in check. "
            "The protection offered by a piece which is pinned is purely imaginary; in reality, it is crippled and immobile.\n\n"
            "Black launches a decisive combination based on an absolute pin along the long diagonal."
        ),
        csl=["Gg2", "Ga8", "Gh1"],
        cal=["b7h1", "d1h1"]
    )
    b1 = g1.board()

    # Mainline: 1...Rh1+! 2.Kg3 Qh4+! 3.Rxh4+ gxh4#
    n1_rh1, _ = add_san_move(
        g1, b1, "Rh1+!",
        "Deflecting the white king and setting up a decisive mating net!",
        csl=["Gh1"], cal=["d1h1"], nags=[1]
    )

    # Sideline 2.Kxh1
    b1_kxh1 = n1_rh1.board()
    n_kxh1, _ = add_san_move(n1_rh1, b1_kxh1, "Kxh1", "If White captures the rook.")
    n_kxh1, _ = add_san_move(
        n_kxh1, b1_kxh1, "Qxh3+!",
        "Exploiting the absolute pin on the g2-pawn along the long diagonal!",
        csl=["Gg2"], cal=["b7h1"], nags=[1]
    )
    n_kxh1, _ = add_san_move(n_kxh1, b1_kxh1, "Kg1")
    add_san_move(n_kxh1, b1_kxh1, "Qg2#", "Checkmate along the diagonal!")

    # Mainline continue 2.Kg3
    n1_kg3, _ = add_san_move(n1_rh1, b1, "Kg3", "White steps out of check.")

    # Sideline 2...Rxh3+
    b1_rxh3 = n1_kg3.board()
    n_rxh3, _ = add_san_move(n1_kg3, b1_rxh3, "Rxh3+", "Also completely winning for Black.")
    n_rxh3, _ = add_san_move(n_rxh3, b1_rxh3, "gxh3")
    n_rxh3, _ = add_san_move(n_rxh3, b1_rxh3, "Qh4+")
    n_rxh3, _ = add_san_move(n_rxh3, b1_rxh3, "Kh2")
    add_san_move(n_rxh3, b1_rxh3, "Qxf2#", "Forced checkmate!")

    n1_qh4, _ = add_san_move(
        n1_kg3, b1, "Qh4+!",
        "Thematic queen sacrifice deflection!",
        csl=["Gh4"], cal=["h7h4"], nags=[3]
    )
    n1_rxh4, _ = add_san_move(n1_qh4, b1, "Rxh4+")
    add_san_move(n1_rxh4, b1, "gxh4#", "Checkmate by the pawn!")

    games.append(g1)

    # ----------------------------------------------------
    # Diag 11-2: F. Olafsson vs. O. Bazan, Mar del Plata 1960
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "The Pin - Example 02",
            "Site": "Mar del Plata",
            "Date": "1960.??.??",
            "Round": "11.02",
            "White": "F. Olafsson",
            "Black": "O. Bazan",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "The Absolute Pin"
        },
        fen="4r1k1/5ppp/p1q3b1/1ppNr3/2P1P3/1P4QP/P4PP1/4RRK1 w - - 0 1",
        comment=(
            "The Absolute Pin: F. Olafsson vs. O. Bazan, Mar del Plata 1960.\n"
            "Position given as a starting diagram.\n\n"
            "White discovers a forcing tactical sequence targeting pinned pieces on the board."
        ),
        csl=["Gg6", "Ge5"],
        cal=["f2f4", "e4e5"]
    )
    b2 = g2.board()

    # Mainline: 1.f4! Rxe4 2.f5! Bxf5 3.Rxe4 Bxe4 4.Nf6+! Kh8 5.Nxe8 Qxe8 6.Qc7 bxc4 7.Rd1! +-
    n2_f4, _ = add_san_move(g2, b2, "f4!", "Striking at the pinned rook on e5!", cal=["f2f4"], nags=[1])
    n2_rxe4, _ = add_san_move(n2_f4, b2, "Rxe4")
    n2_f5, _ = add_san_move(n2_rxe4, b2, "f5!", "Attacking the bishop which is pinned to the e8-rook!", nags=[1])

    # Sideline 2...Bh5
    b2_bh5 = n2_f5.board()
    n_bh5, _ = add_san_move(n2_f5, b2_bh5, "Bh5", "Retreating the bishop fails to back-rank tactics.")
    n_bh5, _ = add_san_move(n_bh5, b2_bh5, "Rxe4")
    n_bh5, _ = add_san_move(n_bh5, b2_bh5, "Rxe4")
    n_bh5, _ = add_san_move(n_bh5, b2_bh5, "Nf6+!", "Royal fork exploiting the absolute pin on the g7-pawn!", nags=[1])
    n_bh5, _ = add_san_move(n_bh5, b2_bh5, "Qxf6")
    add_san_move(n_bh5, b2_bh5, "Qb8+", "Decisive back-rank invasion (+-).")

    # Sideline 2...Rxe1
    b2_rxe1 = n2_f5.board()
    n_rxe1, _ = add_san_move(n2_f5, b2_rxe1, "Rxe1", "Trading rooks immediately.")
    n_rxe1, _ = add_san_move(n_rxe1, b2_rxe1, "Rxe1")
    n_rxe1, _ = add_san_move(n_rxe1, b2_rxe1, "Rxe1+")
    n_rxe1, _ = add_san_move(n_rxe1, b2_rxe1, "Qxe1")
    n_rxe1, _ = add_san_move(n_rxe1, b2_rxe1, "Bxf5")
    add_san_move(n_rxe1, b2_rxe1, "Ne7+", "Winning the queen with a royal fork (+-).")

    n2_bxf5, _ = add_san_move(n2_f5, b2, "Bxf5")
    n2_rxe4_2, _ = add_san_move(n2_bxf5, b2, "Rxe4")
    n2_bxe4, _ = add_san_move(n2_rxe4_2, b2, "Bxe4")
    n2_nf6, _ = add_san_move(
        n2_bxe4, b2, "Nf6+!",
        "The g7-pawn is absolutely pinned to the black king!",
        csl=["Gg7"], cal=["d5f6"], nags=[1]
    )
    n2_kh8, _ = add_san_move(n2_nf6, b2, "Kh8")
    n2_nxe8, _ = add_san_move(n2_kh8, b2, "Nxe8")
    n2_qxe8, _ = add_san_move(n2_nxe8, b2, "Qxe8")
    n2_qc7, _ = add_san_move(n2_qxe8, b2, "Qc7")
    n2_bxc4, _ = add_san_move(n2_qc7, b2, "bxc4")
    add_san_move(
        n2_bxc4, b2, "Rd1!",
        "Black resigned due to the unstoppable threat of rook invasion to the back rank! (+-)",
        cal=["f1d1"], nags=[1]
    )

    games.append(g2)

    # ----------------------------------------------------
    # Diag 11-3: J. Lautier, Amsterdam 1994
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "The Pin - Example 03",
            "Site": "Amsterdam",
            "Date": "1994.??.??",
            "Round": "11.03",
            "White": "White",
            "Black": "J. Lautier",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Winning Material by Means of a Pin"
        },
        fen="8/1r3kpp/pn2p3/5pPP/8/P3P3/4KP2/B2R4 w - - 0 1",
        comment=(
            "Winning Material by Means of a Pin: Amsterdam 1994.\n"
            "Position given as a starting diagram.\n\n"
            "A pinned piece loses its mobility. Once immobilized, it can be attacked by pieces of lesser value "
            "or subjected to increasing pressure until the defense collapses."
        ),
        csl=["Gb5"],
        cal=["b1b5", "c2c5"]
    )
    b3 = g3.board()

    # Mainline: 1.Rb1! Rb8 2.Be5! Rb7 3.Bd4! +-
    n3_rb1, _ = add_san_move(
        g3, b3, "Rb1!",
        "Pinning the knight along the b-file against the b7-rook. White threatens to pile up pressure on d4.",
        cal=["b1b5"], nags=[1]
    )
    n3_rb8, _ = add_san_move(n3_rb1, b3, "Rb8", "Black prepares to unpin by maneuvering the knight.")
    n3_be5, _ = add_san_move(n3_rb8, b3, "Be5!", "White prevents the knight maneuver and cements the pin!", nags=[1])
    n3_rb7, _ = add_san_move(n3_be5, b3, "Rb7")
    add_san_move(n3_rb7, b3, "Bd4!", "White wins the pinned knight outright (+-).", nags=[1])

    games.append(g3)

    # ----------------------------------------------------
    # Diag 11-4: P. Nikolic, Munich 1994
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "The Pin - Example 04",
            "Site": "Munich",
            "Date": "1994.??.??",
            "Round": "11.04",
            "White": "White",
            "Black": "P. Nikolic",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Winning Material (Part 2)"
        },
        fen="8/2r2kpp/2N1p3/5p2/4n3/1b2PB1P/1R3PP1/6K1 w - - 0 1",
        comment=(
            "Winning Material by Means of a Pin: Munich 1994.\n"
            "Position given as a starting diagram.\n\n"
            "During a tactical skirmish, White utilizes a pin to seize decisive material."
        ),
        csl=["Gc6", "Gd5"],
        cal=["e4d5", "b3b7"]
    )
    b4 = g4.board()

    # Mainline: 1.Bxe4! Ba4 2.Bf3! Rxc6 3.Rb7+ Kf6 4.Bxc6! +-
    n4_bxe4, _ = add_san_move(
        g4, b4, "Bxe4!",
        "Eliminating the defender and cementing the pin on c6!",
        nags=[1]
    )

    # Sideline 1...fxe4
    b4_fxe4 = n4_bxe4.board()
    n_fxe4, _ = add_san_move(n4_bxe4, b4_fxe4, "fxe4")
    n_fxe4, _ = add_san_move(n_fxe4, b4_fxe4, "Ne5+")
    n_fxe4, _ = add_san_move(n_fxe4, b4_fxe4, "Kf6")
    n_fxe4, _ = add_san_move(n_fxe4, b4_fxe4, "Ng4+")
    n_fxe4, _ = add_san_move(n_fxe4, b4_fxe4, "Kf5")
    n_fxe4, _ = add_san_move(n_fxe4, b4_fxe4, "Rxb3")
    n_fxe4, _ = add_san_move(n_fxe4, b4_fxe4, "Rc1+")
    n_fxe4, _ = add_san_move(n_fxe4, b4_fxe4, "Kh2")
    n_fxe4, _ = add_san_move(n_fxe4, b4_fxe4, "h5")
    add_san_move(n_fxe4, b4_fxe4, "Rb5+", "White wins (+-).")

    n4_ba4, _ = add_san_move(n4_bxe4, b4, "Ba4")
    n4_bf3, _ = add_san_move(n4_ba4, b4, "Bf3!", "Retaining the bishop and cementing the pin on c6.", nags=[1])
    n4_rxc6, _ = add_san_move(n4_bf3, b4, "Rxc6")
    n4_rb7, _ = add_san_move(n4_rxc6, b4, "Rb7+")
    n4_kf6, _ = add_san_move(n4_rb7, b4, "Kf6")
    add_san_move(n4_kf6, b4, "Bxc6", "White wins the exchange and the game (+-).")

    games.append(g4)

    # ----------------------------------------------------
    # Diag 11-5: B. Martin, Can Picafort 1981
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "The Pin - Example 05",
            "Site": "Can Picafort",
            "Date": "1981.??.??",
            "Round": "11.05",
            "White": "White",
            "Black": "B. Martin",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Attacking the Pinned Piece with a Pawn"
        },
        fen="r2qnr2/6bk/p2p3p/2pPnp2/Pp6/4NP2/1P1QBBPP/R4RK1 w - - 0 1",
        comment=(
            "Attacking the Pinned Piece with a Pawn: Can Picafort 1981.\n"
            "Position given as a starting diagram.\n\n"
            "The golden rule when exploiting a pin is: attack the pinned piece with a pawn! "
            "Because a pawn possesses minimal value, the pinned piece cannot afford to trade, "
            "nor can it flee without exposing the valuable target behind it."
        ),
        csl=["Gf5", "Gg4"],
        cal=["f3f4", "g2g4"]
    )
    b5 = g5.board()

    # Mainline: 1.Nxf5! Rxf5 2.Qc2! Qg5 3.g4! Ng6 4.Qxf5 Qxf5 5.gxf5 Nf4 6.Bc4 Bxb2 7.Rae1! +-
    n5_nxf5, _ = add_san_move(g5, b5, "Nxf5!", "Tactical strike opening lines against Black!", nags=[1])

    # Sideline 1.f4
    b5_f4 = g5.board()
    n_f4, _ = add_san_move(g5, b5_f4, "f4", "Slower pawn advance.")
    n_f4, _ = add_san_move(n_f4, b5_f4, "Ng6")
    add_san_move(n_f4, b5_f4, "Bd3", "White is only slightly better (+=).")

    n5_rxf5, _ = add_san_move(n5_nxf5, b5, "Rxf5")
    n5_qc2, _ = add_san_move(
        n5_rxf5, b5, "Qc2!",
        "Pinning the rook against the king along the diagonal!",
        csl=["Gc2", "Gh7"], cal=["c2h7"], nags=[1]
    )

    # Sideline 2.Bd3?
    b5_bd3 = n5_rxf5.board()
    n_bd3, _ = add_san_move(n5_rxf5, b5_bd3, "Bd3?", "Inaccurate move order.", nags=[2])
    n_bd3, _ = add_san_move(n_bd3, b5_bd3, "Qd7")
    n_bd3, _ = add_san_move(n_bd3, b5_bd3, "g4?")
    n_bd3, _ = add_san_move(n_bd3, b5_bd3, "Nxf3+!")
    n_bd3, _ = add_san_move(n_bd3, b5_bd3, "Kg2")
    n_bd3, _ = add_san_move(n_bd3, b5_bd3, "Nxd2")
    n_bd3, _ = add_san_move(n_bd3, b5_bd3, "Bxf5+")
    n_bd3, _ = add_san_move(n_bd3, b5_bd3, "Qxf5")
    n_bd3, _ = add_san_move(n_bd3, b5_bd3, "gxf5")
    add_san_move(n_bd3, b5_bd3, "Nxf1", "Black wins decisive material (-+).")

    n5_qg5, _ = add_san_move(n5_qc2, b5, "Qg5")
    n5_g4, _ = add_san_move(
        n5_qg5, b5, "g4!",
        "The classic pawn assault against the pinned rook!",
        csl=["Gg4"], cal=["g2g4"], nags=[1]
    )
    n5_ng6, _ = add_san_move(n5_g4, b5, "Ng6")
    n5_qxf5, _ = add_san_move(n5_ng6, b5, "Qxf5")
    n5_qxf5_2, _ = add_san_move(n5_qxf5, b5, "Qxf5")
    n5_gxf5, _ = add_san_move(n5_qxf5_2, b5, "gxf5")
    n5_nf4, _ = add_san_move(n5_gxf5, b5, "Nf4")
    n5_bc4, _ = add_san_move(n5_nf4, b5, "Bc4")
    n5_bxb2, _ = add_san_move(n5_bc4, b5, "Bxb2")
    add_san_move(n5_bxb2, b5, "Rae1!", "White emerges with a decisive material plus (+-).", nags=[1])

    games.append(g5)

    # ----------------------------------------------------
    # Diag 11-6: Bastrikov vs. Jakovlev, USSR 1956
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "The Pin - Example 06",
            "Site": "USSR",
            "Date": "1956.??.??",
            "Round": "11.06",
            "White": "Bastrikov",
            "Black": "Jakovlev",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Double Pin Exploit"
        },
        fen="1r4k1/3r2p1/1p1p2p1/1R2p1p1/P1P5/1P5P/5PP1/3R2K1 w - - 0 1",
        comment=(
            "Double Pin Exploit: Bastrikov vs. Jakovlev, USSR 1956.\n"
            "Position given as a starting diagram.\n\n"
            "White converts his positional superiority through a double pin exploit: "
            "pinned pawns lose their ability to capture or support adjacent files."
        ),
        csl=["Gc5", "Gb6", "Gd6"],
        cal=["c4c5", "b5b8", "d1d7"]
    )
    b6 = g6.board()

    # Mainline: 1.c5!
    n6_c5, _ = add_san_move(
        g6, b6, "c5!",
        "A stunning move that simultaneously attacks two enemy pawns pinned along adjacent files!",
        cal=["c4c5"], nags=[1]
    )

    # Sideline 1...bxc5
    b6_bxc5 = n6_c5.board()
    n_bxc5, _ = add_san_move(n6_c5, b6_bxc5, "bxc5", "Capturing with the b-pawn.")
    add_san_move(n_bxc5, b6_bxc5, "Rxb8+", "White wins the rook cleanly (+-).")

    # Sideline 1...dxc5
    b6_dxc5 = n6_c5.board()
    n_dxc5, _ = add_san_move(n6_c5, b6_dxc5, "dxc5", "Capturing with the d-pawn.")
    add_san_move(n_dxc5, b6_dxc5, "Rxd7", "White captures the rook (+-).")

    games.append(g6)

    # ----------------------------------------------------
    # Diag 11-7: A. Nimzowitsch Study
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "The Pin - Example 07",
            "Site": "Chess Study",
            "Date": "2008.??.??",
            "Round": "11.07",
            "White": "A. Nimzowitsch",
            "Black": "Theory Study",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Exchanging on the Pinning Square"
        },
        fen="8/p4rk1/5b2/P7/8/1P3R2/1B6/7K w - - 0 1",
        comment=(
            "Exchanging on the Pinning Square: A. Nimzowitsch Study.\n"
            "Position given as a starting diagram.\n\n"
            "Once an opponent's piece is securely pinned, you can cash in the pin by trading into a winning endgame."
        ),
        csl=["Gf6"],
        cal=["f3f6", "b2f6"]
    )
    b7 = g7.board()

    # Mainline: 1.Rxf6! Rxf6 2.b4! Kf7 3.Bxf6 Kxf6 4.b5 Ke6 5.b6 axb6 6.a6! +-
    n7_rxf6, _ = add_san_move(
        g7, b7, "Rxf6!",
        "Trading rook for bishop to win a vital tempo!",
        nags=[1]
    )

    # Sideline 1.Bxf6+?
    b7_bxf6 = g7.board()
    n_bxf6, _ = add_san_move(g7, b7_bxf6, "Bxf6+?", "Wrong capture order yields only a draw.")
    n_bxf6, _ = add_san_move(n_bxf6, b7_bxf6, "Rxf6")
    n_bxf6, _ = add_san_move(n_bxf6, b7_bxf6, "Rxf6")
    n_bxf6, _ = add_san_move(n_bxf6, b7_bxf6, "Kxf6")
    n_bxf6, _ = add_san_move(n_bxf6, b7_bxf6, "b4")
    n_bxf6, _ = add_san_move(n_bxf6, b7_bxf6, "Ke5")
    n_bxf6, _ = add_san_move(n_bxf6, b7_bxf6, "b5")
    add_san_move(n_bxf6, b7_bxf6, "Kd6", "Black holds the draw (=).")

    n7_rxf6_2, _ = add_san_move(n7_rxf6, b7, "Rxf6")
    n7_b4, _ = add_san_move(n7_rxf6_2, b7, "b4!", "Passed pawn advance!", cal=["b3b4"], nags=[1])

    # Sideline 2...a6
    b7_a6 = n7_b4.board()
    n_a6, _ = add_san_move(n7_b4, b7_a6, "a6")
    n_a6, _ = add_san_move(n_a6, b7_a6, "b5")
    n_a6, _ = add_san_move(n_a6, b7_a6, "axb5")
    add_san_move(n_a6, b7_a6, "a6", "Passed pawn promotes (+-).")

    n7_kf7, _ = add_san_move(n7_b4, b7, "Kf7")
    n7_bxf6, _ = add_san_move(n7_kf7, b7, "Bxf6")
    n7_kxf6, _ = add_san_move(n7_bxf6, b7, "Kxf6")
    n7_b5, _ = add_san_move(n7_kxf6, b7, "b5")
    n7_ke6, _ = add_san_move(n7_b5, b7, "Ke6")
    n7_b6, _ = add_san_move(n7_ke6, b7, "b6")
    n7_axb6, _ = add_san_move(n7_b6, b7, "axb6")
    add_san_move(n7_axb6, b7, "a6!", "White's passed pawn queens uncontested! (+-)", cal=["a5a6"], nags=[1])

    games.append(g7)

    # ----------------------------------------------------
    # Diag 11-8: V. Kupreichik vs. S. Dolmatov, Vilnius 1980
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "The Pin - Example 08",
            "Site": "Vilnius",
            "Date": "1980.??.??",
            "Round": "11.08",
            "White": "V. Kupreichik",
            "Black": "S. Dolmatov",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Exploiting the Pin by Zugzwang"
        },
        fen="6k1/pp1b2pp/1b4r1/8/5P2/3p1K2/PP1B3P/R3R3 b - - 0 1",
        comment=(
            "Exploiting the Pin by Zugzwang: V. Kupreichik vs. S. Dolmatov, Vilnius 1980.\n"
            "Position given as a starting diagram.\n\n"
            "Pins can be used to completely strangle the defender through zugzwang."
        ),
        csl=["Ge4"],
        cal=["c6e4", "e6e4"]
    )
    b8 = g8.board()

    # Mainline: 1...Bc6+ 2.Re4 Re6 3.Re1 g6! 4.Bc3 Kf7 5.h4 Rxe4 6.Rxe4 h5 7.a4 a5 8.b3 Bd5! -+
    n8_bc6, _ = add_san_move(g8, b8, "Bc6+", "Setting up the deadly pin along the diagonal!", cal=["d7c6"], nags=[1])
    n8_re4, _ = add_san_move(n8_bc6, b8, "Re4")
    n8_re6, _ = add_san_move(n8_re4, b8, "Re6", "Piling up on the pinned rook!")
    n8_re1, _ = add_san_move(n8_re6, b8, "Re1")
    n8_g6, _ = add_san_move(
        n8_re1, b8, "g6!",
        "Quiet, suffocating move denying White any unpinning counterplay.",
        nags=[1]
    )
    n8_bc3, _ = add_san_move(n8_g6, b8, "Bc3")
    n8_kf7, _ = add_san_move(n8_bc3, b8, "Kf7")
    n8_h4, _ = add_san_move(n8_kf7, b8, "h4")
    n8_rxe4, _ = add_san_move(n8_h4, b8, "Rxe4")
    n8_rxe4_2, _ = add_san_move(n8_rxe4, b8, "Rxe4")
    n8_h5, _ = add_san_move(n8_rxe4_2, b8, "h5")
    n8_a4, _ = add_san_move(n8_h5, b8, "a4")
    n8_a5, _ = add_san_move(n8_a4, b8, "a5")
    n8_b3, _ = add_san_move(n8_a5, b8, "b3")
    n8_bd5, _ = add_san_move(
        n8_b3, b8, "Bd5!",
        "White is in total zugzwang!",
        nags=[1]
    )

    # Sideline 9.Be5
    b8_be5 = n8_bd5.board()
    n_be5, _ = add_san_move(n8_bd5, b8_be5, "Be5", "Desperation move.")
    add_san_move(n_be5, b8_be5, "d2", "The passed pawn decides (-+).")

    # Sideline 9.Bd2
    b8_bd2 = n8_bd5.board()
    n_bd2, _ = add_san_move(n8_bd5, b8_bd2, "Bd2")
    n_bd2, _ = add_san_move(n_bd2, b8_bd2, "Kf6")
    n_bd2, _ = add_san_move(n_bd2, b8_bd2, "Bc3+")
    add_san_move(n_bd2, b8_bd2, "Kf5", "Black king invades and White collapses (-+).")

    games.append(g8)

    # ----------------------------------------------------
    # Diag 11-9: S. Tarrasch
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "The Pin - Example 09",
            "Site": "Chess Study",
            "Date": "2008.??.??",
            "Round": "11.09",
            "White": "Theory Study",
            "Black": "S. Tarrasch",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Pinning Combinations"
        },
        fen="5rk1/pq2b1pp/3pprn1/8/Np3PQ1/1P4P1/2P1RB1P/5RK1 b - - 0 1",
        comment=(
            "Pinning Combinations: S. Tarrasch.\n"
            "Position given as a starting diagram.\n\n"
            "Black executes a geometric pin combination that traps the enemy queen."
        ),
        csl=["Gg4", "Gg1"],
        cal=["f6g6"]
    )
    b9 = g9.board()

    # Mainline: 1...Nxf4! 2.gxf4 Rg6! -+
    n9_nxf4, _ = add_san_move(g9, b9, "Nxf4!", "Sacrifice destroying the queen's shelter!", cal=["g6f4"], nags=[1])

    n9_gxf4, _ = add_san_move(n9_nxf4, b9, "gxf4")
    n9_rg6, _ = add_san_move(
        n9_gxf4, b9, "Rg6!",
        "The white queen is absolutely pinned against the king along the g-file and cannot escape!",
        csl=["Gg4"], cal=["f6g6"], nags=[1]
    )

    # Resignation refutation 3.Qxg6
    b9_qxg6 = n9_rg6.board()
    n_qxg6, _ = add_san_move(n9_rg6, b9_qxg6, "Qxg6", "Desperation sacrifice.")
    add_san_move(n_qxg6, b9_qxg6, "hxg6", "Black wins easily (-+).")

    games.append(g9)

    # ----------------------------------------------------
    # Diag 11-10: K. Pytel vs. P. Ostojic, Bagneux 1978
    # ----------------------------------------------------
    g10 = create_game(
        headers={
            "Event": "The Pin - Example 10",
            "Site": "Bagneux",
            "Date": "1978.??.??",
            "Round": "11.10",
            "White": "K. Pytel",
            "Black": "P. Ostojic",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Pinning Combinations (Defense Overload)"
        },
        fen="rnb1r1k1/4qppp/3p1n2/p1p5/2P1p3/PPQ1P3/1B1NBPPP/R3K2R w KQ - 0 1",
        comment=(
            "Pinning Combinations: K. Pytel vs. P. Ostojic, Bagneux 1978.\n"
            "Position given as a starting diagram.\n\n"
            "Exploiting the pin on the f6-knight, which is bound to defending against checkmate on g7."
        ),
        csl=["Gf6", "Gg7"],
        cal=["c3g7", "b2g7"]
    )
    b10 = g10.board()

    # Mainline: 1.Nxe4! Nbd7 2.Rd1 Ra6 3.Ng3 Bb7 4.O-O! +-
    n10_nxe4, _ = add_san_move(
        g10, b10, "Nxe4!",
        "Winning the pawn because the f6-knight cannot legally recapture without allowing mate on g7!",
        nags=[1]
    )

    # Sideline 1...Qxe4
    b10_qxe4 = n10_nxe4.board()
    n_qxe4, _ = add_san_move(n10_nxe4, b10_qxe4, "Qxe4", "Capturing allows a decisive diagonal skewer.")
    n_qxe4, _ = add_san_move(n_qxe4, b10_qxe4, "Bf3!", "Pinning the queen against the a8-rook!")
    n_qxe4, _ = add_san_move(n_qxe4, b10_qxe4, "Qg6")
    add_san_move(n_qxe4, b10_qxe4, "Bxa8", "White wins the exchange (+-).")

    n10_nbd7, _ = add_san_move(n10_nxe4, b10, "Nbd7")
    n10_rd1, _ = add_san_move(n10_nbd7, b10, "Rd1")
    n10_ra6, _ = add_san_move(n10_rd1, b10, "Ra6")
    n10_ng3, _ = add_san_move(n10_ra6, b10, "Ng3")
    n10_bb7, _ = add_san_move(n10_ng3, b10, "Bb7")
    add_san_move(n10_bb7, b10, "O-O", "White consolidates the extra pawn with a commanding position (+-).")

    games.append(g10)

    # ----------------------------------------------------
    # Diag 11-11: Positional Study
    # ----------------------------------------------------
    g11 = create_game(
        headers={
            "Event": "The Pin - Example 11",
            "Site": "Chess Study",
            "Date": "2008.??.??",
            "Round": "11.11",
            "White": "Theory Study",
            "Black": "Analysis",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "The Pin as a Positional Device"
        },
        fen="r2q1rk1/ppp2ppp/2np1n2/4p1B1/4P3/2NP4/PPP2PPP/R2Q1RK1 w - - 0 1",
        comment=(
            "The Pin as a Positional Device.\n"
            "Position given as a starting diagram.\n\n"
            "The pin along the h4-d8 diagonal paralyzes Black's kingside and facilitates decisive piece infiltration."
        ),
        csl=["Gf6", "Gg5"],
        cal=["g5f6", "c3d5"]
    )
    b11 = g11.board()

    # Mainline: 1.Nd5! Nd4 2.Nxf6+ gxf6 3.Bh6! +-
    n11_nd5, _ = add_san_move(
        g11, b11, "Nd5!",
        "Increasing the pressure on the pinned knight!",
        cal=["c3d5"], nags=[1]
    )

    # Sideline 1...Kh8
    b11_kh8 = n11_nd5.board()
    n_kh8, _ = add_san_move(n11_nd5, b11_kh8, "Kh8")
    add_san_move(n_kh8, b11_kh8, "f4", "White opens attacking lines with clear advantage (+-).")

    # Sideline 1...h6
    b11_h6 = n11_nd5.board()
    n_h6, _ = add_san_move(n11_nd5, b11_h6, "h6")
    n_h6, _ = add_san_move(n_h6, b11_h6, "Nxf6+")
    n_h6, _ = add_san_move(n_h6, b11_h6, "gxf6")
    add_san_move(n_h6, b11_h6, "Bxh6", "Shattering Black's king fortress (+-).")

    n11_nd4, _ = add_san_move(n11_nd5, b11, "Nd4")
    n11_nxf6, _ = add_san_move(n11_nd4, b11, "Nxf6+")
    n11_gxf6, _ = add_san_move(n11_nxf6, b11, "gxf6")
    add_san_move(
        n11_gxf6, b11, "Bh6",
        "Black's king position is irreparably shattered, facing a deadly queen check on the g-file (+-)."
    )

    games.append(g11)

    # ----------------------------------------------------
    # Diag 11-12: Endgame Study
    # ----------------------------------------------------
    g12 = create_game(
        headers={
            "Event": "The Pin - Example 12",
            "Site": "Chess Study",
            "Date": "2008.??.??",
            "Round": "11.12",
            "White": "Theory Study",
            "Black": "Analysis",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Endgame Paralyzation by Pin"
        },
        fen="rn4k1/p5pp/1p3p2/4p3/8/5N2/PP2KPPP/2R5 w - - 0 1",
        comment=(
            "Endgame Paralyzation by Pin.\n"
            "Position given as a starting diagram.\n\n"
            "Even when down a pawn, a dominating pin can decide the battle: "
            "the pin on the b8-knight completely immobilizes Black's queenside."
        ),
        csl=["Gb8", "Gc8"],
        cal=["c1c8"]
    )
    b12 = g12.board()

    # Mainline: 1.Rc8+! Kf7 2.g4! Ke6 3.Rh8! h6 4.Nh4! +-
    n12_rc8, _ = add_san_move(
        g12, b12, "Rc8+!",
        "Infiltration to the back rank pins the knight against the a8-rook!",
        cal=["c1c8"], nags=[1]
    )
    n12_kf7, _ = add_san_move(n12_rc8, b12, "Kf7")
    n12_g4, _ = add_san_move(n12_kf7, b12, "g4!", "Gaining space and restraining Black's kingside pawns.")
    n12_ke6, _ = add_san_move(n12_g4, b12, "Ke6")
    n12_rh8, _ = add_san_move(n12_ke6, b12, "Rh8!", "Attacking the h-pawn and maintaining the bind.", cal=["c8h8"], nags=[1])
    n12_h6, _ = add_san_move(n12_rh8, b12, "h6")
    add_san_move(
        n12_h6, b12, "Nh4!",
        "White's pieces dominate while Black's queenside remains completely paralyzed (+-).",
        cal=["f3h4", "h4f5"], nags=[1]
    )

    games.append(g12)

    return games


def build_ch11_book_exercises():
    games = []

    # ----------------------------------------------------
    # Ex 11-1: I. Bondarevsky vs. M. Botvinnik, Leningrad 1941
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "The Pin - Exercise 01",
            "Site": "Leningrad",
            "Date": "1941.??.??",
            "Round": "11.13",
            "White": "Black to move",
            "Black": "Exercise 11-1",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="4r1k1/pp1q1ppp/2p1rnn1/8/2PP4/P2QPR2/6PP/1N2BRK1 b - - 0 1",
        comment=(
            "EXERCISE 11-1 (1 point)\n"
            "Position given as a starting diagram.\n\n"
            "Black to move and win.\n"
            "Target: Find the tactic exploiting the pin on the central pawn!"
        )
    )
    b1 = g1.board()

    # Mainline: 1...Ne5!
    n1_ne5, _ = add_san_move(
        g1, b1, "Ne5!",
        "Black utilizes the pin on the d4-pawn along the d-file to win the exchange! (1 point).",
        csl=["Gd4", "Ge5"], cal=["g6e5", "d7d4"], nags=[1]
    )

    # Sideline 2.Rxf6
    b1_rxf6 = n1_ne5.board()
    n_rxf6, _ = add_san_move(n1_ne5, b1_rxf6, "Rxf6")
    n_rxf6, _ = add_san_move(n_rxf6, b1_rxf6, "Nxf3+")
    add_san_move(n_rxf6, b1_rxf6, "R1xf3", "Black remains comfortably ahead in material (-+).")

    games.append(g1)

    # ----------------------------------------------------
    # Ex 11-2: Theoretical Endgame
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "The Pin - Exercise 02",
            "Site": "Chess Study",
            "Date": "2008.??.??",
            "Round": "11.14",
            "White": "White to move",
            "Black": "Exercise 11-2",
            "Result": "1/2-1/2",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="8/8/3r4/4k3/1B1r4/4K3/8/8 w - - 0 1",
        comment=(
            "EXERCISE 11-2 (1 point)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and draw.\n"
            "Target: Defend against the double rook threats using the pin!"
        )
    )
    b2 = g2.board()

    # Mainline: 1.Bc3!=
    n2_bc3, _ = add_san_move(
        g2, b2, "Bc3!",
        "Pinning the d4-rook to the king! (1 point). Black cannot safely unpin.",
        csl=["Gc3", "Gd4", "Ge5"], cal=["b4c3", "c3e5"], nags=[1]
    )

    # Sideline 1...Rd8
    b2_rd8 = n2_bc3.board()
    n_rd8, _ = add_san_move(n2_bc3, b2_rd8, "Rd8")
    add_san_move(n_rd8, b2_rd8, "Bb2", "Bishop stays on the long diagonal to hold the draw (=).")

    games.append(g2)

    # ----------------------------------------------------
    # Ex 11-3: V. Mikenas vs. L. Aronin, Moscow 1957
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "The Pin - Exercise 03",
            "Site": "Moscow",
            "Date": "1957.??.??",
            "Round": "11.15",
            "White": "Black to move",
            "Black": "Exercise 11-3",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="2r3k1/5ppp/4p3/5q2/8/Pp1Q4/1P4PP/1K1R4 b - - 0 1",
        comment=(
            "EXERCISE 11-3 (1 point)\n"
            "Position given as a starting diagram.\n\n"
            "Black to move and win.\n"
            "Target: Exploit the absolute pin on the enemy queen!"
        )
    )
    b3 = g3.board()

    # Mainline: 1...Rd8!
    n3_rd8, _ = add_san_move(
        g3, b3, "Rd8!",
        "Exploiting the absolute pin on the d3-queen along the d-file! (1 point).",
        csl=["Gd3"], cal=["c8d8", "d8d1"], nags=[1]
    )

    # Resignation refutation 2.Qxf5
    b3_qxf5 = n3_rd8.board()
    n_qxf5, _ = add_san_move(n3_rd8, b3_qxf5, "Qxf5", "Capturing the queen allows instant mate.")
    add_san_move(n_qxf5, b3_qxf5, "Rxd1#", "Checkmate on the back rank!")

    games.append(g3)

    # ----------------------------------------------------
    # Ex 11-4: L. Kubbel 1921
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "The Pin - Exercise 04",
            "Site": "Chess Study",
            "Date": "1921.??.??",
            "Round": "11.16",
            "White": "White to move",
            "Black": "Exercise 11-4",
            "Result": "1/2-1/2",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="7b/8/8/3k4/3q4/2R5/K2P4/8 w - - 0 1",
        comment=(
            "EXERCISE 11-4 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and draw.\n"
            "Target: Find the extraordinary pin and stalemate defense!"
        )
    )
    b4 = g4.board()

    # Mainline: 1.Rd3! Qxd3
    n4_rd3, _ = add_san_move(
        g4, b4, "Rd3!",
        "Sacrificing the rook with an absolute pin on the black queen! (2 points).",
        csl=["Gd3", "Gd4"], cal=["c3d3", "d3d5"], nags=[3]
    )
    add_san_move(
        n4_rd3, b4, "Qxd3",
        "Stalemate! The white king has no legal moves! (1/2-1/2)"
    )

    games.append(g4)

    # ----------------------------------------------------
    # Ex 11-5: A. Kotov vs. M. Botvinnik, Leningrad 1939
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "The Pin - Exercise 05",
            "Site": "Leningrad",
            "Date": "1939.??.??",
            "Round": "11.17",
            "White": "Black to move",
            "Black": "Exercise 11-5",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="4r3/1p4pk/2b2pq1/7p/3B1P2/7P/4RQP1/7K b - - 0 1",
        comment=(
            "EXERCISE 11-5 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "Black to move and win.\n"
            "Target: Find the combination that wins decisive material via an absolute pin!"
        )
    )
    b5 = g5.board()

    # Mainline: 1...Qxg2+! 2.Qxg2 Rxe2!
    n5_qxg2, _ = add_san_move(
        g5, b5, "Qxg2+!",
        "Queen sacrifice deflecting White into an absolute pin! (2 points).",
        cal=["g6g2"], nags=[1]
    )
    n5_qxg2_2, _ = add_san_move(n5_qxg2, b5, "Qxg2")
    add_san_move(
        n5_qxg2_2, b5, "Rxe2!",
        "Winning the rook while pinning the queen along the 2nd rank! (-+)",
        csl=["Ge2", "Gg2"], cal=["e8e2"], nags=[1]
    )

    games.append(g5)

    # ----------------------------------------------------
    # Ex 11-6: A. Troitzky 1930
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "The Pin - Exercise 06",
            "Site": "Chess Study",
            "Date": "1930.??.??",
            "Round": "11.18",
            "White": "White to move",
            "Black": "Exercise 11-6",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="3q3k/5p1p/3B4/8/1p6/6Q1/1K6/8 w - - 0 1",
        comment=(
            "EXERCISE 11-6 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n"
            "Target: Set up a picturesque cross-pin!"
        )
    )
    b6 = g6.board()

    # Mainline: 1.Be5+ f6 2.Qg5!
    n6_be5, _ = add_san_move(g6, b6, "Be5+", "Forcing the black pawn forward into the pin.", cal=["d6e5"])
    n6_f6, _ = add_san_move(n6_be5, b6, "f6")
    add_san_move(
        n6_f6, b6, "Qg5!",
        "A picturesque cross-pin! The f6-pawn is doubly pinned and completely helpless! (2 points). (+-)",
        csl=["Gf6"], cal=["g3g8", "e5h8"], nags=[3]
    )

    games.append(g6)

    # ----------------------------------------------------
    # Ex 11-7: H. Mattison 1930
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "The Pin - Exercise 07",
            "Site": "Chess Study",
            "Date": "1930.??.??",
            "Round": "11.19",
            "White": "White to move",
            "Black": "Exercise 11-7",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="8/5B2/6r1/7k/8/3pB2K/8/8 w - - 0 1",
        comment=(
            "EXERCISE 11-7 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n"
            "Target: Put Black in zugzwang without allowing stalemate!"
        )
    )
    b7 = g7.board()

    # Mainline First: 1.Kh2!
    b7_main = b7.copy()
    n7_kh2, _ = add_san_move(
        g7, b7_main, "Kh2!",
        "A quiet zugzwang waiting move! (2 points).",
        cal=["h3h2"], nags=[1]
    )

    # Blunder sideline 1.Bf4?
    b7_bf4 = b7.copy()
    n_bf4, _ = add_san_move(g7, b7_bf4, "Bf4?", "Blunder allowing stalemate!", nags=[2])
    n_bf4, _ = add_san_move(n_bf4, b7_bf4, "d2")
    add_san_move(n_bf4, b7_bf4, "Bxd2", "Stalemate! (1/2-1/2).")

    n7_d2, _ = add_san_move(n7_kh2, b7_main, "d2")
    n7_bxd2, _ = add_san_move(n7_d2, b7_main, "Bxd2")
    n7_kh4, _ = add_san_move(n7_bxd2, b7_main, "Kh4")
    add_san_move(n7_kh4, b7_main, "Bxg6", "White wins the pinned rook and the game (+-).")

    games.append(g7)

    # ----------------------------------------------------
    # Ex 11-8: C. Van den Berg vs. E. Eliskases, Beverwijk 1959
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "The Pin - Exercise 08",
            "Site": "Beverwijk",
            "Date": "1959.??.??",
            "Round": "11.20",
            "White": "White to move",
            "Black": "Exercise 11-8",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="2r5/pp1bkp2/3q1p2/3Pp3/7Q/1B6/P1P3PP/1K3R2 w - - 0 1",
        comment=(
            "EXERCISE 11-8 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n"
            "Target: Exploit the pin on the f6-pawn to win the queen!"
        )
    )
    b8 = g8.board()

    # Mainline: 1.Rxf6! Qxf6 2.d6+! +-
    n8_rxf6, _ = add_san_move(
        g8, b8, "Rxf6!",
        "Shattering the defensive barrier!",
        cal=["f1f6"], nags=[1]
    )
    n8_qxf6, _ = add_san_move(n8_rxf6, b8, "Qxf6")
    add_san_move(
        n8_qxf6, b8, "d6+!",
        "Deflection fork exploiting the pin on the d7-bishop to win the queen! (2 points). (+-)",
        csl=["Gd7"], cal=["d5d6"], nags=[1]
    )

    games.append(g8)

    # ----------------------------------------------------
    # Ex 11-9: M. Makogonov vs. V. Chekhover, Tbilisi 1937
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "The Pin - Exercise 09",
            "Site": "Tbilisi",
            "Date": "1937.??.??",
            "Round": "11.21",
            "White": "Black to move",
            "Black": "Exercise 11-9",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="4r1k1/8/3R1Qpp/2p5/2P1p1q1/P3P3/1P2PK2/8 b - - 0 1",
        comment=(
            "EXERCISE 11-9 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "Black to move and win.\n"
            "Target: Pin and win the white queen!"
        )
    )
    b9 = g9.board()

    # Mainline: 1...Rf8! 2.Rd8 Qh4+!
    n9_rf8, _ = add_san_move(
        g9, b9, "Rf8!",
        "Pinning the queen on the f-file! (1 point).",
        csl=["Gf6"], cal=["e8f8"], nags=[1]
    )
    n9_rd8, _ = add_san_move(n9_rf8, b9, "Rd8")
    n9_qh4, _ = add_san_move(
        n9_rd8, b9, "Qh4+!",
        "Decisive intermediate check exploiting the absolute pin along the 4th rank! (1 point).",
        cal=["g4h4"], nags=[1]
    )

    # Refutation 3.Kg1
    b9_kg1 = n9_qh4.board()
    n_kg1, _ = add_san_move(n9_qh4, b9_kg1, "Kg1")
    add_san_move(n_kg1, b9_kg1, "Qxf6", "Black captures the queen and wins (-+).")

    games.append(g9)

    # ----------------------------------------------------
    # Ex 11-10: Vrbas 1980
    # ----------------------------------------------------
    g10 = create_game(
        headers={
            "Event": "The Pin - Exercise 10",
            "Site": "Vrbas",
            "Date": "1980.??.??",
            "Round": "11.22",
            "White": "White to move",
            "Black": "Exercise 11-10",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="r1b2rk1/pp2ppbp/6p1/q7/1n1PP3/5N2/P1R1BPPP/2BQ1RK1 w - - 0 1",
        comment=(
            "EXERCISE 11-10 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n"
            "Target: Pin and trap the black knight!"
        )
    )
    b10 = g10.board()

    # Mainline: 1.Bd2! Qb6 2.Rb2! +-
    n10_bd2, _ = add_san_move(
        g10, b10, "Bd2!",
        "Pinning the knight against the queen! (2 points).",
        csl=["Gb4", "Ga5"], cal=["c1d2", "d2a5"], nags=[1]
    )

    # Sideline 1...Qa3
    b10_qa3 = n10_bd2.board()
    n_qa3, _ = add_san_move(n10_bd2, b10_qa3, "Qa3")
    n_qa3, _ = add_san_move(n_qa3, b10_qa3, "Rc3")
    n_qa3, _ = add_san_move(n_qa3, b10_qa3, "Qxa2")
    n_bc4, _ = add_san_move(n_qa3, b10_qa3, "Bc4")

    # Sub-variation 3...Qa5
    b_qa5 = b10_qa3.copy()
    n_qa5, _ = add_san_move(n_bc4, b_qa5, "Qa5")
    add_san_move(n_qa5, b_qa5, "Rb3", "Winning the pinned piece (+-).")

    # Sub-variation 3...Qb2
    n_qb2, _ = add_san_move(n_bc4, b10_qa3, "Qb2")
    add_san_move(n_qb2, b10_qa3, "Rb3", "Trapping the queen (+-).")

    n10_qb6, _ = add_san_move(n10_bd2, b10, "Qb6")
    n10_rb2, _ = add_san_move(n10_qb6, b10, "Rb2!", "The knight is completely pinned and trapped (+-).", nags=[1])

    # Resignation branch 2...a5
    b10_a5 = n10_rb2.board()
    n_a5, _ = add_san_move(n10_rb2, b10_a5, "a5")
    n_a5, _ = add_san_move(n_a5, b10_a5, "a3")
    n_a5, _ = add_san_move(n_a5, b10_a5, "Bxd4")
    add_san_move(n_a5, b10_a5, "Rb1", "White wins decisive material (+-).")

    games.append(g10)

    # ----------------------------------------------------
    # Ex 11-11: J. Capablanca vs. A. Alekhine, Buenos Aires 1927
    # ----------------------------------------------------
    g11 = create_game(
        headers={
            "Event": "The Pin - Exercise 11",
            "Site": "Buenos Aires",
            "Date": "1927.??.??",
            "Round": "11.23",
            "White": "Black to move",
            "Black": "Exercise 11-11",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="r3r1k1/ppp2ppp/3b4/3p1q2/1n1P1N2/1Q2B3/PPP2PPP/2R1R1K1 b - - 0 1",
        comment=(
            "EXERCISE 11-11 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "Black to move and win.\n"
            "Target: Find the combination exploiting the absolute back-rank weakness!"
        )
    )
    b11 = g11.board()

    # Mainline: 1...Nxc2! 2.Rxc2 Qxf4! 3.g3 Qf5 -+
    n11_nxc2, _ = add_san_move(
        g11, b11, "Nxc2!",
        "Exploiting the back-rank mate threat to win a pawn! (2 points).",
        cal=["b4c2"], nags=[1]
    )

    # Sideline 2.Qxc2
    b11_qxc2 = n11_nxc2.board()
    n_qxc2, _ = add_san_move(n11_nxc2, b11_qxc2, "Qxc2")
    n_qxc2, _ = add_san_move(n_qxc2, b11_qxc2, "Qxc2")
    n_qxc2, _ = add_san_move(n_qxc2, b11_qxc2, "Rxc2")
    add_san_move(n_qxc2, b11_qxc2, "Bxf4", "Black wins a clean piece (-+).")

    n11_rxc2, _ = add_san_move(n11_nxc2, b11, "Rxc2")
    n11_qxf4, _ = add_san_move(
        n11_rxc2, b11, "Qxf4!",
        "The e3-bishop is pinned due to the back-rank checkmate threat!",
        csl=["Ge3"], cal=["e8e1"], nags=[1]
    )
    n11_g3, _ = add_san_move(n11_qxf4, b11, "g3")
    add_san_move(n11_g3, b11, "Qf5", "Black remains a pawn ahead with a winning position (-+).")

    games.append(g11)

    # ----------------------------------------------------
    # Ex 11-12: A. Kotov vs. R. Kholmov, Moscow 1971
    # ----------------------------------------------------
    g12 = create_game(
        headers={
            "Event": "The Pin - Exercise 12",
            "Site": "Moscow",
            "Date": "1971.??.??",
            "Round": "11.24",
            "White": "White to move",
            "Black": "Exercise 11-12",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="2r3k1/q5pp/4p3/2rp1p2/1p1B1P2/1P1QP3/P1R3PP/6K1 w - - 0 1",
        comment=(
            "EXERCISE 11-12 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n"
            "Target: Exploit the pinned rook to win decisive material!\n\n"
            "Scoring Guide:\n"
            "Maximum score: 21 points.\n"
            "19-21 points: Excellent.\n"
            "16-18 points: Good.\n"
            "11-15 points: Pass mark.\n"
            "If you scored less than 11 points, review the theory and retry the exercises."
        )
    )
    b12 = g12.board()

    # Mainline First: 1.Qb5!
    b12_main = b12.copy()
    n12_qb5, _ = add_san_move(
        g12, b12_main, "Qb5!",
        "Beautiful queen offer deflecting the defenders! (2 points).",
        cal=["d3b5"], nags=[1]
    )

    # Blunder sideline 1.Bxc5?
    b12_bxc5 = b12.copy()
    n_bxc5, _ = add_san_move(g12, b12_bxc5, "Bxc5?", "Premature capture allows Black to unpin.")
    n_bxc5, _ = add_san_move(n_bxc5, b12_bxc5, "Rxc5")
    n_bxc5, _ = add_san_move(n_bxc5, b12_bxc5, "Qd4")
    add_san_move(n_bxc5, b12_bxc5, "Rc7", "Black successfully unpins (=).")

    # Sideline 1...Rxb5
    b12_rxb5 = n12_qb5.board()
    n_rxb5, _ = add_san_move(n12_qb5, b12_rxb5, "Rxb5")
    n_rxb5, _ = add_san_move(n_rxb5, b12_rxb5, "Rxc8+")
    n_rxb5, _ = add_san_move(n_rxb5, b12_rxb5, "Kf7")
    add_san_move(n_rxb5, b12_rxb5, "Bxa7", "White wins a rook (+-).")

    # Mainline continue: 1...Rxc2 2.Bxa7 Rxa2 3.Bc5 h6 4.h4 +-
    n12_rxc2, _ = add_san_move(n12_qb5, b12_main, "Rxc2")
    n12_bxa7, _ = add_san_move(n12_rxc2, b12_main, "Bxa7")
    n12_rxa2, _ = add_san_move(n12_bxa7, b12_main, "Rxa2")
    n12_bc5, _ = add_san_move(n12_rxa2, b12_main, "Bc5")
    n12_h6, _ = add_san_move(n12_bc5, b12_main, "h6")
    add_san_move(n12_h6, b12_main, "h4", "White emerges with decisive material superiority (+-).")

    games.append(g12)

    return games


def get_all_ch11_games():
    theory = build_ch11_theory()
    book = build_ch11_book_exercises()
    lichess = process_lichess_exercises(
        "chapters/yusupov_fundamentals_1/Chapter11_The_pin/lichess_exercises.json",
        11,
        "The Pin"
    )
    return theory, book, lichess


def write_pgn_file(filename, games):
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    with open(filename, "w", encoding="utf-8") as f:
        exporter = chess.pgn.FileExporter(f)
        for g in games:
            g.accept(exporter)
            f.write("\n\n")
    print(f"Wrote {len(games)} games to {filename}")


if __name__ == "__main__":
    theory, book_ex, lic_ex = get_all_ch11_games()
    all_games = theory + book_ex + lic_ex

    print(f"Chapter 11: {len(theory)} Theory + {len(book_ex)} Book + {len(lic_ex)} Lichess = {len(all_games)} Total")
    assert len(theory) == 12, f"Expected 12 theory, got {len(theory)}"
    assert len(book_ex) == 12, f"Expected 12 book, got {len(book_ex)}"
    assert len(lic_ex) == 24, f"Expected 24 lichess, got {len(lic_ex)}"
    assert len(all_games) == 48, f"Expected 48 total, got {len(all_games)}"

    # 1. Master Chapter PGN in chapters/
    write_pgn_file("chapters/yusupov_fundamentals_1/Chapter11_The_pin/Chapter11_The_pin.pgn", all_games)

    # 2. Database Chapter PGN
    write_pgn_file("PGN Database/yusupov_fundamentals_1/Chapter11_The_pin.pgn", all_games)

    # 3. Submodule: Theory
    write_pgn_file("PGN Database/yusupov_fundamentals_1/modules/Chapter11_Theory.pgn", theory)

    # 4. Submodule: Book Exercises
    write_pgn_file("PGN Database/yusupov_fundamentals_1/modules/Chapter11_Book_Exercises.pgn", book_ex)

    # 5. Submodule: Lichess Exercises
    write_pgn_file("PGN Database/yusupov_fundamentals_1/modules/Chapter11_Lichess_Exercises.pgn", lic_ex)

    print("ALL CHAPTER 11 PGN FILES SYNCHRONIZED SUCCESSFULLY!")
