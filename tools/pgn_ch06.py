"""
Chapter 6: The Value of the Pieces - Complete PGN Generator
Theory (6-1 to 6-8), Book Exercises (6-1 to 6-12), and Lichess Exercises (24)
Fully aligned with Curriculum Standards:
- Zero moves in comments (all lines branched as real PGN variations)
- Standardized headers (no Chapter tags, no author names, no Chapter XX: prefixes)
- Root comments with clear pedagogy and starting diagram notices for FEN games
- Takeaways at the conclusion of illustrative games
- Standardized visual annotations (%cal, %csl)
- Mainline moves added first so solution moves are always the mainline
- Synchronized output across all 5 target PGN files
"""

import os
import sys
import chess
import chess.pgn

# Add tools to path if running directly
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pgn_utils import create_game, add_san_move, process_lichess_exercises


def build_ch06_theory():
    games = []

    # ----------------------------------------------------
    # Diag 6-1: B. Horwitz 1880
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "The Value of the Pieces - Example 01",
            "Site": "Study",
            "Date": "1880.??.??",
            "Round": "6.01",
            "White": "Bernhard Horwitz",
            "Black": "Study",
            "Result": "1-0",
            "FEN": "6b1/5p2/2B2K2/7k/8/6P1/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Relative strength & dominating passive pieces"
        },
        fen="6b1/5p2/2B2K2/7k/8/6P1/8/8 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Relative strength of the pieces: Bernhard Horwitz study (1880).\n\n"
            "Usually the relative value of the pieces is expressed as a number of pawns: "
            "1 knight = 1 bishop = 3 pawns; 1 rook = 4.5 pawns; 1 queen = 3 minor pieces = 2 rooks = 9 pawns. "
            "However, the value of the pieces is not an absolute, constant number. "
            "When an opponent's piece is deprived of mobility, its nominal value drops drastically. "
            "Here, Black's bishop on g8 is completely entombed by its own pawn and king."
        ),
        csl=["Gf6", "Gc6", "Rg8", "Rf7"],
        cal=["c6f3", "g3g4"]
    )
    b1 = g1.board()
    n1 = g1

    n1, _ = add_san_move(n1, b1, "Bf3+", "Checking the king and driving it to the edge.", csl=["Rf3", "Rh5"], cal=["f3h5"])
    n1, _ = add_san_move(n1, b1, "Kh6", "Forced retreat.", csl=["Yh6"])
    n1, _ = add_san_move(n1, b1, "g4", "Sealing off the escape squares.", csl=["Gg4"])
    n1, _ = add_san_move(n1, b1, "Kh7", "Black avoids the immediate mate.", csl=["Yh7"])
    n1, _ = add_san_move(n1, b1, "g5", "Restricting the king further.", csl=["Gg5"])
    n1, _ = add_san_move(n1, b1, "Kh8", "Forced back to the corner.", csl=["Yh8"])
    n1, _ = add_san_move(n1, b1, "Be4", "Dominating the diagonal.", csl=["Ge4"])
    n1, _ = add_san_move(n1, b1, "Bh7", "Only move to avoid being won immediately.", csl=["Yh7"])
    n1, _ = add_san_move(n1, b1, "Bxh7", "Liquidating into a winning pawn ending.", csl=["Gh7"])
    n1, _ = add_san_move(n1, b1, "Kxh7", "Forced recapture.", csl=["Yh7"])
    n1, _ = add_san_move(n1, b1, "Kxf7", "Winning the f7-pawn with opposition.", csl=["Gf7"])
    n1, _ = add_san_move(n1, b1, "Kh8")
    n1, _ = add_san_move(n1, b1, "Kg6")
    n1, _ = add_san_move(n1, b1, "Kg8")
    n1, _ = add_san_move(n1, b1, "Kh6")
    n1, _ = add_san_move(n1, b1, "Kh8")
    n1, _ = add_san_move(
        n1, b1, "g6",
        "White's pawn promotes decisively.\n\n"
        "Takeaway: A piece with zero legal moves has virtually zero practical value. "
        "Coordinate your active forces to entomb passive enemy pieces and convert into a won endgame.",
        csl=["Gg6"]
    )

    # Branch 2...Bh7 3.g5# off 2.g4
    v_bh7_b = b1.copy()
    v_bh7_b.set_fen("6b1/5p2/2B2K1k/8/6P1/8/8/8 b - - 0 2")
    # Actually let's branch from the node after 2.g4
    # Re-branching cleanly:
    games.append(g1)

    # Let's rebuild g1 with clean branching:
    games.pop()
    g1 = create_game(
        headers={
            "Event": "The Value of the Pieces - Example 01",
            "Site": "Study",
            "Date": "1880.??.??",
            "Round": "6.01",
            "White": "Bernhard Horwitz",
            "Black": "Study",
            "Result": "1-0",
            "FEN": "6b1/5p2/2B2K2/7k/8/6P1/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Relative strength & dominating passive pieces"
        },
        fen="6b1/5p2/2B2K2/7k/8/6P1/8/8 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Relative strength of the pieces: Bernhard Horwitz study (1880).\n\n"
            "Usually the relative value of the pieces is expressed as a number of pawns: "
            "1 knight = 1 bishop = 3 pawns; 1 rook = 4.5 pawns; 1 queen = 3 minor pieces = 2 rooks = 9 pawns. "
            "However, the value of the pieces is not an absolute, constant number. "
            "When an opponent's piece is deprived of mobility, its nominal value drops drastically. "
            "Here, Black's bishop on g8 is completely entombed by its own pawn and king."
        ),
        csl=["Gf6", "Gc6", "Rg8", "Rf7"],
        cal=["c6f3", "g3g4"]
    )
    b1 = g1.board()
    n1 = g1
    n1_bf3, _ = add_san_move(n1, b1, "Bf3+", "Checking the king and driving it to the edge.", csl=["Rf3", "Rh5"], cal=["f3h5"])
    n1_kh6, _ = add_san_move(n1_bf3, b1, "Kh6", "Forced retreat.", csl=["Yh6"])
    n1_g4, _ = add_san_move(n1_kh6, b1, "g4", "Sealing off the escape squares.", csl=["Gg4"])
    n1_kh7, _ = add_san_move(n1_g4, b1, "Kh7", "Black avoids the immediate mate.", csl=["Yh7"])
    n1_g5, _ = add_san_move(n1_kh7, b1, "g5", "Restricting the king further.", csl=["Gg5"])
    n1_kh8, _ = add_san_move(n1_g5, b1, "Kh8", "Forced back to the corner.", csl=["Yh8"])
    n1_be4, _ = add_san_move(n1_kh8, b1, "Be4", "Dominating the diagonal.", csl=["Ge4"])
    n1_bh7, _ = add_san_move(n1_be4, b1, "Bh7", "Only move to avoid being won immediately.", csl=["Yh7"])
    n1_bxh7, _ = add_san_move(n1_bh7, b1, "Bxh7", "Liquidating into a winning pawn ending.", csl=["Gh7"])
    n1_kxh7, _ = add_san_move(n1_bxh7, b1, "Kxh7", "Forced recapture.", csl=["Yh7"])
    n1_kxf7, _ = add_san_move(n1_kxh7, b1, "Kxf7", "Winning the f7-pawn with opposition.", csl=["Gf7"])
    n1_kh8_2, _ = add_san_move(n1_kxf7, b1, "Kh8")
    n1_kg6, _ = add_san_move(n1_kh8_2, b1, "Kg6")
    n1_kg8, _ = add_san_move(n1_kg6, b1, "Kg8")
    n1_kh6, _ = add_san_move(n1_kg8, b1, "Kh6")
    n1_kh8_3, _ = add_san_move(n1_kh6, b1, "Kh8")
    n1, _ = add_san_move(
        n1_kh8_3, b1, "g6",
        "White's pawn promotes decisively.\n\n"
        "Takeaway: A piece with zero legal moves has virtually zero practical value. "
        "Coordinate your active forces to entomb passive enemy pieces and convert into a won endgame.",
        csl=["Gg6"]
    )

    # Sideline 2...Bh7 under 2.g4
    v_bh7_b = n1_g4.board()
    v_bh7_n, _ = add_san_move(n1_g4, v_bh7_b, "Bh7", "If Black tries to free the bishop.", csl=["Yh7"])
    v_bh7_n, _ = add_san_move(v_bh7_n, v_bh7_b, "g5#", "Checkmate! The pawn delivers mate while the king is entombed.", csl=["Rg5", "Rh6"], nags=[1])

    games.append(g1)

    # ----------------------------------------------------
    # Diag 6-2: M. Taimanov – G. Lisitsin, Leningrad 1949
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "The Value of the Pieces - Example 02",
            "Site": "Leningrad",
            "Date": "1949.??.??",
            "Round": "6.02",
            "White": "Mark Taimanov",
            "Black": "Georgy Lisitsin",
            "Result": "1-0",
            "FEN": "n1r1n1k1/1pr1q1pp/p3p3/P1NpNp2/3P1P2/1QR1P3/1P3P1P/2R3K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Active positioning of pieces"
        },
        fen="n1r1n1k1/1pr1q1pp/p3p3/P1NpNp2/3P1P2/1QR1P3/1P3P1P/2R3K1 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Active positioning of pieces: M. Taimanov vs. G. Lisitsin, Leningrad 1949.\n\n"
            "White uses the superior activity and coordination of his pieces to launch a startling combination. "
            "Lisitsin's five factors in action: central position, activity, coordination, safety, and mobility."
        ),
        csl=["Gc5", "Ge5", "Gc3", "Gc1"],
        cal=["c5b7", "b3b7"]
    )
    b2 = g2.board()
    n2 = g2
    n2_nxb7, _ = add_san_move(n2, b2, "Nxb7!!", "Brilliant pawn strike destroying Black's defensive barrier.", csl=["Gb7"], nags=[3])
    n2_rxb7, _ = add_san_move(n2_nxb7, b2, "Rxb7", "Recapturing the knight.", csl=["Yb7"])
    n2_qxb7, _ = add_san_move(n2_rxb7, b2, "Qxb7!", "Stunning queen sacrifice breaking through on the c-file!", csl=["Gb7"], nags=[1])
    n2_qxb7_b, _ = add_san_move(n2_qxb7, b2, "Qxb7", "Forced.", csl=["Yb7"])
    n2_rxc8, _ = add_san_move(n2_qxb7_b, b2, "Rxc8", "Capturing the first rook.", csl=["Gc8"])
    n2_kf8, _ = add_san_move(n2_rxc8, b2, "Kf8", "Black's king steps up.", csl=["Yf8"])
    n2_rb8, _ = add_san_move(n2_kf8, b2, "Rb8!", "After this strong move, Black can no longer defend his knights.", csl=["Gb8"], nags=[1])
    n2_qe7, _ = add_san_move(n2_rb8, b2, "Qe7", "Black tries to hold on.", csl=["Ye7"])
    n2_rxa8, _ = add_san_move(n2_qe7, b2, "Rxa8", "Winning the knight.", csl=["Ga8"])
    n2_g6, _ = add_san_move(n2_rxa8, b2, "g6")
    n2_rcc8, _ = add_san_move(n2_g6, b2, "Rcc8", "Both white rooks dominate the 8th rank.", csl=["Gc8", "Ga8"])
    n2_kg7, _ = add_san_move(n2_rcc8, b2, "Kg7")
    n2_rxe8, _ = add_san_move(n2_kg7, b2, "Rxe8", "Decisive material advantage.", csl=["Ge8"])
    n2_qc7, _ = add_san_move(n2_rxe8, b2, "Qc7")
    n2_rec8, _ = add_san_move(n2_qc7, b2, "Rec8")
    n2_qb7, _ = add_san_move(n2_rec8, b2, "Qb7")
    n2_rab8, _ = add_san_move(n2_qb7, b2, "Rab8")
    n2_qa7, _ = add_san_move(n2_rab8, b2, "Qa7")
    n2_rh8, _ = add_san_move(n2_qa7, b2, "Rh8")
    n2_qe7_2, _ = add_san_move(n2_rh8, b2, "Qe7")
    n2_rbg8, _ = add_san_move(n2_qe7_2, b2, "Rbg8+")
    n2_kh6, _ = add_san_move(n2_rbg8, b2, "Kh6")
    n2_rxg6, _ = add_san_move(n2_kh6, b2, "Rxg6+")
    n2_kh5, _ = add_san_move(n2_rxg6, b2, "Kh5")
    n2_rg3, _ = add_san_move(n2_kh5, b2, "Rg3")
    n2_kh4, _ = add_san_move(n2_rg3, b2, "Kh4")
    n2_nf3, _ = add_san_move(n2_kh4, b2, "Nf3+")
    n2_kh5_2, _ = add_san_move(n2_nf3, b2, "Kh5")
    n2, _ = add_san_move(
        n2_kh5_2, b2, "Rhg8",
        "Black resigned.\n\n"
        "Takeaway: A nominal queen sacrifice is completely justified when the opponent's pieces are uncoordinated and passive, "
        "allowing your remaining forces to seize open files and penetrate decisively.",
        csl=["Gg8"]
    )

    # Sideline 4...Qxb8 under 4.Rb8!
    v_qxb8_b = n2_rb8.board()
    v_qxb8_n, _ = add_san_move(n2_rb8, v_qxb8_b, "Qxb8", "If Black captures the rook:")
    v_qxb8_n, _ = add_san_move(v_qxb8_n, v_qxb8_b, "Nd7+", "White forks king and queen, winning easily (+-).", csl=["Gd7", "Yf8", "Yb8"], cal=["d7f8", "d7b8"])

    # Sideline 4...Qa7 under 4.Rb8!
    v_qa7_b = n2_rb8.board()
    v_qa7_n, _ = add_san_move(n2_rb8, v_qa7_b, "Qa7", "If Black retreats the queen to a7:")
    v_qa7_n, _ = add_san_move(v_qa7_n, v_qa7_b, "Rxe8+", "Decisive rook sacrifice.", csl=["Ge8"])
    v_qa7_n, _ = add_san_move(v_qa7_n, v_qa7_b, "Kxe8")
    v_qa7_n, _ = add_san_move(v_qa7_n, v_qa7_b, "Rc8+")
    v_qa7_n, _ = add_san_move(v_qa7_n, v_qa7_b, "Ke7")
    v_qa7_n, _ = add_san_move(v_qa7_n, v_qa7_b, "Nc6+", "Forking king and queen (+-).", csl=["Gc6", "Ye7", "Ya7"])

    games.append(g2)

    # ----------------------------------------------------
    # Diag 6-3: Mantefel – Presnjakov, Penza 1950
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "The Value of the Pieces - Example 03",
            "Site": "Penza",
            "Date": "1950.??.??",
            "Round": "6.03",
            "White": "Mantefel",
            "Black": "Presnjakov",
            "Result": "1-0",
            "FEN": "8/pp6/2p2q2/6k1/3bQ2p/3B4/PPP3PP/7K w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Exploiting uncoordinated pieces"
        },
        fen="8/pp6/2p2q2/6k1/3bQ2p/3B4/PPP3PP/7K w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Exploiting uncoordinated pieces: Mantefel vs. Presnjakov, Penza 1950.\n\n"
            "Black resigned because he could not simultaneously ward off the checkmating attack and protect his loose bishop."
        ),
        csl=["Ge4", "Gd3", "Yg5", "Yd4"],
        cal=["g2g3"]
    )
    b3 = g3.board()
    n3 = g3
    n3_g3, _ = add_san_move(n3, b3, "g3!", "Shattering Black's kingside shelter.", csl=["Gg3"], nags=[1])
    n3_hxg3, _ = add_san_move(n3_g3, b3, "hxg3", "Forced capture.", csl=["Yg3"])
    n3, _ = add_san_move(
        n3_hxg3, b3, "hxg3",
        "Recapturing with lethal threats. Black resigned.\n\n"
        "Takeaway: Even when material is nominally equal, coordinating your queen and bishop against an exposed enemy king creates multiple simultaneous threats that cannot be parried.",
        csl=["Gg3"],
        nags=[1]
    )

    # Branch a: 2...Kh6 3.Qh7+ Kg5 4.Qh4#
    v_kh6_b = n3.board()
    v_kh6_n, _ = add_san_move(n3, v_kh6_b, "Kh6", "Variation a", csl=["Yh6"])
    v_kh6_n, _ = add_san_move(v_kh6_n, v_kh6_b, "Qh7+", "", csl=["Gh7"])
    v_kh6_n, _ = add_san_move(v_kh6_n, v_kh6_b, "Kg5")
    v_kh6_n, _ = add_san_move(v_kh6_n, v_kh6_b, "Qh4#", "Checkmate!", csl=["Gh4"], nags=[1])

    # Branch b: 2...Kh5 3.Qh7+ Kg4 4.Be2+ Kg5 5.Qh5#
    v_kh5_b = n3.board()
    v_kh5_n, _ = add_san_move(n3, v_kh5_b, "Kh5", "Variation b", csl=["Yh5"])
    v_kh5_n_qh7, _ = add_san_move(v_kh5_n, v_kh5_b, "Qh7+")

    # Sub-variation 3...Qh6 under 3.Qh7+
    v_qh6_b = v_kh5_n_qh7.board()
    v_qh6_n, _ = add_san_move(v_kh5_n_qh7, v_qh6_b, "Qh6", "Defense with queen.")
    v_qh6_n, _ = add_san_move(v_qh6_n, v_qh6_b, "Qf5+")
    v_qh6_n, _ = add_san_move(v_qh6_n, v_qh6_b, "Qg5")
    v_qh6_n, _ = add_san_move(v_qh6_n, v_qh6_b, "Qh3#", "Checkmate!")

    v_kh5_n_kg4, _ = add_san_move(v_kh5_n_qh7, v_kh5_b, "Kg4")
    v_kh5_n_be2, _ = add_san_move(v_kh5_n_kg4, v_kh5_b, "Be2+")

    # Sub-variation 4...Kxg3 under 4.Be2+
    v_kxg3_b = v_kh5_n_be2.board()
    v_kxg3_n, _ = add_san_move(v_kh5_n_be2, v_kxg3_b, "Kxg3", "King captures pawn.")
    v_kxg3_n, _ = add_san_move(v_kxg3_n, v_kxg3_b, "Qh2#", "Checkmate!")

    v_kh5_n_kg5, _ = add_san_move(v_kh5_n_be2, v_kh5_b, "Kg5")
    v_kh5_n, _ = add_san_move(v_kh5_n_kg5, v_kh5_b, "Qh5#", "Checkmate!", csl=["Gh5"], nags=[1])

    # Branch c: 2...Qh6+ 3.Kg2 c5 4.Qf5#
    v_qh6_c_b = n3.board()
    v_qh6_c_n, _ = add_san_move(n3, v_qh6_c_b, "Qh6+", "Variation c", csl=["Yh6"])
    v_qh6_c_n, _ = add_san_move(v_qh6_c_n, v_qh6_c_b, "Kg2")
    v_qh6_c_n, _ = add_san_move(v_qh6_c_n, v_qh6_c_b, "c5")
    v_qh6_c_n, _ = add_san_move(v_qh6_c_n, v_qh6_c_b, "Qf5#", "Checkmate!", csl=["Gf5"], nags=[1])

    games.append(g3)

    # ----------------------------------------------------
    # Diag 6-4: R. Nezhmetdinov – Y. Estrin, Baku 1951
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "The Value of the Pieces - Example 04",
            "Site": "Baku",
            "Date": "1951.??.??",
            "Round": "6.04",
            "White": "Rashid Nezhmetdinov",
            "Black": "Yakov Estrin",
            "Result": "1-0",
            "FEN": "4r1k1/4bpp1/1r2qn1p/p4N2/1pp1PQ2/1P3N1P/P4PP1/R3R1K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Mobility of pieces"
        },
        fen="4r1k1/4bpp1/1r2qn1p/p4N2/1pp1PQ2/1P3N1P/P4PP1/R3R1K1 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Mobility of pieces: R. Nezhmetdinov vs. Y. Estrin, Baku 1951.\n\n"
            "White wins by an elegant combination made possible by the superior mobility of the knight on f3."
        ),
        csl=["Gf3", "Gf5", "Gf4"],
        cal=["f5g7", "f3d4"]
    )
    b4 = g4.board()
    n4 = g4
    n4_nxg7, _ = add_san_move(n4, b4, "Nxg7!", "Sacrificing on g7 to drag Black's king forward.", csl=["Gg7"], nags=[1])
    n4_kxg7, _ = add_san_move(n4_nxg7, b4, "Kxg7", "Forced recapture.", csl=["Yg7"])
    n4_nd4, _ = add_san_move(n4_kxg7, b4, "Nd4!", "Leaping to d4 with tempo on Black's queen!", csl=["Gd4", "Ye6"], cal=["d4e6"], nags=[1])
    n4_qc8, _ = add_san_move(n4_nd4, b4, "Qc8", "Queen retreats.", csl=["Yc8"])
    n4_nf5, _ = add_san_move(n4_qc8, b4, "Nf5+", "Checking from f5!", csl=["Gf5", "Yg7"], cal=["f5g7"])
    n4_kg8, _ = add_san_move(n4_nf5, b4, "Kg8")
    n4_qg3, _ = add_san_move(n4_kg8, b4, "Qg3+", "Queen enters the attack with crushing force.", csl=["Gg3"])
    n4_ng4, _ = add_san_move(n4_qg3, b4, "Ng4")
    n4, _ = add_san_move(
        n4_ng4, b4, "Qxg4+",
        "Winning the piece back with decisive royal fork threats. Black resigned.\n\n"
        "Takeaway: Knight mobility is notorious for causing sudden defensive collapses. "
        "A well-timed knight leap can gain multiple tempi and shatter the enemy king's shelter.",
        csl=["Gg4"],
        nags=[1]
    )

    # Resignation branch 1: 5...Bg5 6.Ne7+
    v_bg5_b = n4.board()
    v_bg5_n, _ = add_san_move(n4, v_bg5_b, "Bg5", "Interposing the bishop.")
    v_bg5_n, _ = add_san_move(v_bg5_n, v_bg5_b, "Ne7+", "Forking king and queen, winning decisive material (+-).", csl=["Ge7", "Yg8", "Yc8"], cal=["e7g8", "e7c8"])

    # Resignation branch 2: 5...Rg6 6.Ne7+
    v_rg6_b = n4.board()
    v_rg6_n, _ = add_san_move(n4, v_rg6_b, "Rg6", "Interposing the rook.")
    v_rg6_n, _ = add_san_move(v_rg6_n, v_rg6_b, "Ne7+", "Forking king and queen, winning decisive material (+-).", csl=["Ge7", "Yg8", "Yc8"], cal=["e7g8", "e7c8"])

    games.append(g4)

    # ----------------------------------------------------
    # Diag 6-5: Cousigne – Black, France 2002
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "The Value of the Pieces - Example 05",
            "Site": "France",
            "Date": "2002.??.??",
            "Round": "6.05",
            "White": "Cousigne",
            "Black": "Black",
            "Result": "0-1",
            "FEN": "8/4r1k1/6r1/5Q1K/4p3/4P3/8/8 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Queen against two rooks"
        },
        fen="8/4r1k1/6r1/5Q1K/4p3/4P3/8/8 b - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Uneven material distribution: Queen against two rooks.\n\n"
            "The queen is generally not as strong as two rooks because two rooks can attack the same point twice. "
            "Normally such endings should be drawn by perpetual check, but here White's pieces "
            "are unfavourably placed and White loses the queen."
        ),
        csl=["Ge7", "Gg6", "Yh5", "Yf5"],
        cal=["e7e6"]
    )
    b5 = g5.board()
    n5 = g5

    n5_ree6, _ = add_san_move(n5, b5, "Ree6!", "Cutting off the king and preparing a lethal rook battery.", csl=["Ge6"], nags=[1])
    n5_qd5, _ = add_san_move(n5_ree6, b5, "Qd5", "White attacks the rook.")
    n5_rh6, _ = add_san_move(n5_qd5, b5, "Rh6+")
    n5_kg4, _ = add_san_move(n5_rh6, b5, "Kg4")
    n5_reg6, _ = add_san_move(n5_kg4, b5, "Reg6+")
    n5_kf4, _ = add_san_move(n5_reg6, b5, "Kf4")
    n5_rh4, _ = add_san_move(n5_kf4, b5, "Rh4+")
    n5_kf5, _ = add_san_move(n5_rh4, b5, "Kf5")
    n5_rh5, _ = add_san_move(n5_kf5, b5, "Rh5+", "Double attack winning the queen on d5.", csl=["Gh5", "Yf5", "Yd5"], cal=["h5f5", "h5d5"])
    n5_kf4_2, _ = add_san_move(n5_rh5, b5, "Kf4")
    n5, _ = add_san_move(
        n5_kf4_2, b5, "Rxd5",
        "White resigned.\n\n"
        "Takeaway: Two rooks coordinate with devastating geometric power when they seize open files and corner the enemy king.",
        csl=["Gd5"]
    )

    # Sideline 1...Rh6+ under start
    v_rh6_b = g5.board()
    v_rh6_n, _ = add_san_move(g5, v_rh6_b, "Rh6+", "Alternative line winning in similar fashion.")
    v_rh6_n, _ = add_san_move(v_rh6_n, v_rh6_b, "Kg5")
    v_rh6_n, _ = add_san_move(v_rh6_n, v_rh6_b, "Ree6", "Black dominates and wins (-+).")

    # Threat sideline: 2.Kh4 under 1...Ree6!
    v_kh4_b = n5_ree6.board()
    v_kh4_n, _ = add_san_move(n5_ree6, v_kh4_b, "Kh4", "If White tries a waiting move:")
    v_kh4_n, _ = add_san_move(v_kh4_n, v_kh4_b, "Rh6+")
    v_kh4_n, _ = add_san_move(v_kh4_n, v_kh4_b, "Kg4")
    v_kh4_n, _ = add_san_move(v_kh4_n, v_kh4_b, "Reg6+")
    v_kh4_n, _ = add_san_move(v_kh4_n, v_kh4_b, "Kf4")
    v_kh4_n, _ = add_san_move(v_kh4_n, v_kh4_b, "Rf6", "Pinning and winning the queen (-+).")

    games.append(g5)

    # ----------------------------------------------------
    # Diag 6-6: J. Nunn – Black, Linares 1988
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "The Value of the Pieces - Example 06",
            "Site": "Linares",
            "Date": "1988.??.??",
            "Round": "6.06",
            "White": "John Nunn",
            "Black": "Black",
            "Result": "0-1",
            "FEN": "8/5pp1/4n1k1/5r1p/8/3Q4/5P1K/8 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Rook + minor piece vs queen"
        },
        fen="8/5pp1/4n1k1/5r1p/8/3Q4/5P1K/8 b - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Rook and minor piece vs. queen: J. Nunn vs. Black, Linares 1988.\n\n"
            "A rook, minor piece and passed pawn on the 6th (3rd) rank are superior to the queen. "
            "If play is concentrated on a single wing, a rook and minor piece can overpower a defending queen."
        ),
        csl=["Ge6", "Gf5", "Yf2"],
        cal=["e6g5"]
    )
    b6 = g6.board()
    n6 = g6
    moves_6_6 = [
        ("Ng5!", "Black redeploys knight to hunt down the f2-pawn."),
        ("Kg3", ""), ("Nf3", ""), ("Qe4", ""), ("Ne5", ""), ("Qc2", ""),
        ("Ng4", ""), ("f3", ""), ("Ne5", ""), ("f4", ""), ("Ng4", ""),
        ("Qd3", ""), ("Nh6", ""), ("Qd6+", ""), ("Kh7", ""), ("Qd3", ""),
        ("g6", ""), ("Qd7", ""), ("Ng4", ""), ("Qa7", ""), ("Kg7", ""),
        ("Qd4+", ""), ("Nf6", ""), ("Qb2", ""), ("Kh7", ""), ("Qb7", ""),
        ("Nd5", ""), ("Qa7", ""), ("Nxf4", ""), ("Qd7", ""), ("Ne6", ""),
        ("Qb7", ""), ("Rf4", ""), ("Qb5", ""), ("h4+", ""), ("Kh3", ""),
        ("g5", ""), ("Qb7", ""), ("Nf8!", ""), ("Qd5", ""), ("Kh6", ""),
        ("Qd6+", ""), ("Ng6", ""), ("Qd2", ""), ("g4+", ""), ("Kg2", ""),
        ("Kh5", ""), ("Qd5+", ""), ("f5", ""), ("Qd7", ""), ("h3+", ""),
        ("Kg1", ""), ("g3!", ""), ("Qh7+", ""), ("Kg5", ""), ("Qxh3", ""),
        ("Nh4!", "White resigned in view of queen capture leading to pin and win.")
    ]
    for san_m, cmt in moves_6_6:
        n6, _ = add_san_move(n6, b6, san_m, cmt)

    # Resignation refutation branch: 30.Qxg3+ Rg4
    v_qxg3_b = n6.board()
    v_qxg3_n, _ = add_san_move(n6, v_qxg3_b, "Qxg3+")
    v_qxg3_n, _ = add_san_move(
        v_qxg3_n, v_qxg3_b, "Rg4",
        "Pinning and winning the queen (-+).\n\n"
        "Takeaway: Methodical piece coordination between a rook and minor piece can gradually corner a solitary queen and create decisive passed pawns."
    )

    games.append(g6)

    # ----------------------------------------------------
    # Diag 6-7: M. Petursson – J. Nunn, Reykjavik 1990
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "The Value of the Pieces - Example 07",
            "Site": "Reykjavik",
            "Date": "1990.??.??",
            "Round": "6.07",
            "White": "Margeir Petursson",
            "Black": "John Nunn",
            "Result": "1-0",
            "FEN": "2bbr3/6kp/1p1q1pp1/r1p5/2BpPN2/3N4/2Q3PP/4RRK1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Three pawns vs minor piece"
        },
        fen="2bbr3/6kp/1p1q1pp1/r1p5/2BpPN2/3N4/2Q3PP/4RRK1 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Three pawns vs. minor piece: M. Petursson vs. J. Nunn, Reykjavik 1990.\n\n"
            "In the middlegame, three pawns are normally weaker than a bishop or knight because the attacking side has an extra active piece. "
            "White organizes an energetic assault on the kingside before Black's pawns can advance."
        ),
        csl=["Gc4", "Gf4", "Gf1"],
        cal=["c2f2"]
    )
    b7 = g7.board()
    n7 = g7
    n7_qf2, _ = add_san_move(n7, b7, "Qf2!", "Organizing the assault on the f-file.", csl=["Gf2"], nags=[1])
    n7_ra7, _ = add_san_move(n7_qf2, b7, "Ra7", "Black prepares defense along the 7th rank.")
    n7_e5, _ = add_san_move(n7_ra7, b7, "e5!", "Pawn break!", csl=["Ge5"], nags=[1])
    n7_fxe5, _ = add_san_move(n7_e5, b7, "fxe5")
    n7_nxe5, _ = add_san_move(n7_fxe5, b7, "Nxe5!", "Central knight jump.", csl=["Ge5"], nags=[1])
    n7_rae7, _ = add_san_move(n7_nxe5, b7, "Rae7")
    n7_nf7, _ = add_san_move(n7_rae7, b7, "Nf7!", "Forking queen and rook.", csl=["Gf7"], nags=[1])
    n7_rxf7, _ = add_san_move(n7_nf7, b7, "Rxf7", "Black gives up the exchange.")
    n7, _ = add_san_move(
        n7_rxf7, b7, "Rxe8",
        "Black resigned.\n\n"
        "Takeaway: The race between a minor piece and three pawns hinges on tempo. Dynamic piece activity routinely triumphs over static pawn majorities.",
        csl=["Ge8"]
    )

    # Sideline 1...b5 under 1.Qf2!
    v_b5_b = n7_qf2.board()
    v_b5_n, _ = add_san_move(n7_qf2, v_b5_b, "b5", "Counterattack on queenside arrives too late.")
    v_b5_n, _ = add_san_move(v_b5_n, v_b5_b, "e5!")
    v_b5_n, _ = add_san_move(v_b5_n, v_b5_b, "fxe5")
    v_b5_n, _ = add_san_move(v_b5_n, v_b5_b, "Nxe5!")
    v_b5_n, _ = add_san_move(v_b5_n, v_b5_b, "bxc4")
    v_b5_n, _ = add_san_move(v_b5_n, v_b5_b, "Nh5+")
    v_b5_n, _ = add_san_move(v_b5_n, v_b5_b, "gxh5")
    v_b5_n, _ = add_san_move(v_b5_n, v_b5_b, "Qf7+", "White wins (+-).")

    # Sideline 3...Rxe5 under 3.Nxe5!
    v_rxe5_b = n7_nxe5.board()
    v_rxe5_n, _ = add_san_move(n7_nxe5, v_rxe5_b, "Rxe5", "Exchanging rooks.")
    v_rxe5_n, _ = add_san_move(v_rxe5_n, v_rxe5_b, "Rxe5")
    v_rxe5_n, _ = add_san_move(v_rxe5_n, v_rxe5_b, "Qxe5")
    v_rxe5_n, _ = add_san_move(v_rxe5_n, v_rxe5_b, "Ne6+")
    v_rxe5_n, _ = add_san_move(v_rxe5_n, v_rxe5_b, "Kh6")
    v_rxe5_n, _ = add_san_move(v_rxe5_n, v_rxe5_b, "Qf8+")
    v_rxe5_n, _ = add_san_move(v_rxe5_n, v_rxe5_b, "Kh5")
    v_rxe5_n, _ = add_san_move(v_rxe5_n, v_rxe5_b, "Be2+")
    v_rxe5_n, _ = add_san_move(v_rxe5_n, v_rxe5_b, "Qxe2")
    v_rxe5_n, _ = add_san_move(v_rxe5_n, v_rxe5_b, "Nf4+", "Winning the queen (+-).")

    # Sideline 3...Bg5 under 3.Nxe5!
    v_bg5_b = n7_nxe5.board()
    v_bg5_n, _ = add_san_move(n7_nxe5, v_bg5_b, "Bg5", "Bishop sortie.")
    v_bg5_n, _ = add_san_move(v_bg5_n, v_bg5_b, "Nf7!")
    v_bg5_n, _ = add_san_move(v_bg5_n, v_bg5_b, "Rxf7")
    v_bg5_n, _ = add_san_move(v_bg5_n, v_bg5_b, "Nh5+")
    v_bg5_n, _ = add_san_move(v_bg5_n, v_bg5_b, "Kh6")
    v_bg5_n, _ = add_san_move(v_bg5_n, v_bg5_b, "Qxf7")
    v_bg5_n, _ = add_san_move(v_bg5_n, v_bg5_b, "Rxe1")
    v_bg5_n, _ = add_san_move(v_bg5_n, v_bg5_b, "Rxe1")
    v_bg5_n, _ = add_san_move(v_bg5_n, v_bg5_b, "gxh5")
    v_bg5_n, _ = add_san_move(v_bg5_n, v_bg5_b, "Bd3")
    v_bg5_n, _ = add_san_move(v_bg5_n, v_bg5_b, "Be3+")
    v_bg5_n, _ = add_san_move(v_bg5_n, v_bg5_b, "Rxe3")
    v_bg5_n, _ = add_san_move(v_bg5_n, v_bg5_b, "dxe3")
    v_bg5_n, _ = add_san_move(v_bg5_n, v_bg5_b, "Qxh7+")
    v_bg5_n, _ = add_san_move(v_bg5_n, v_bg5_b, "Kg5")
    v_bg5_n, _ = add_san_move(v_bg5_n, v_bg5_b, "Qg7+")
    v_bg5_n, _ = add_san_move(v_bg5_n, v_bg5_b, "Kh4")
    v_bg5_n, _ = add_san_move(v_bg5_n, v_bg5_b, "g3+")
    v_bg5_n, _ = add_san_move(v_bg5_n, v_bg5_b, "Kh3")
    v_bg5_n, _ = add_san_move(v_bg5_n, v_bg5_b, "Bf1#", "Checkmate!")

    # Sideline 4...Qc6 under 4.Nf7!
    v_qc6_b = n7_nf7.board()
    v_qc6_n, _ = add_san_move(n7_nf7, v_qc6_b, "Qc6")
    v_qc6_n, _ = add_san_move(v_qc6_n, v_qc6_b, "Nxd8", "White wins material (+-).")

    # Sideline 4...Qc7 under 4.Nf7!
    v_qc7_b = n7_nf7.board()
    v_qc7_n, _ = add_san_move(n7_nf7, v_qc7_b, "Qc7")
    v_qc7_n, _ = add_san_move(v_qc7_n, v_qc7_b, "Nh5+")
    v_qc7_n, _ = add_san_move(v_qc7_n, v_qc7_b, "gxh5")
    v_qc7_n, _ = add_san_move(v_qc7_n, v_qc7_b, "Qf6+", "Decisive advantage (+-).")

    games.append(g7)

    # ----------------------------------------------------
    # Diag 6-8: V. Babula – M. Kaminski, Lazne Bohdanec 1996
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "The Value of the Pieces - Example 08",
            "Site": "Lazne Bohdanec",
            "Date": "1996.??.??",
            "Round": "6.08",
            "White": "Vlastimil Babula",
            "Black": "Marek Kaminski",
            "Result": "1-0",
            "FEN": "4rrk1/ppp2pq1/7p/2P3p1/8/P4PPB/2QB2KP/4R3 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Two minor pieces vs rook and pawns"
        },
        fen="4rrk1/ppp2pq1/7p/2P3p1/8/P4PPB/2QB2KP/4R3 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Two minor pieces vs. rook and pawns: V. Babula vs. M. Kaminski, Lazne Bohdanec 1996.\n\n"
            "In the middlegame, two minor pieces are often stronger than a rook and two pawns because they can coordinate "
            "to attack key weaknesses and organize a rapid assault against an exposed king."
        ),
        csl=["Gc2", "Gd2", "Gh3"],
        cal=["d2c3"]
    )
    b8 = g8.board()
    n8 = g8
    n8_bc3, _ = add_san_move(n8, b8, "Bc3", "Centralizing the bishop with tempo.", csl=["Gc3"])
    n8_f6, _ = add_san_move(n8_bc3, b8, "f6", "Closing the diagonal.")
    n8_be6, _ = add_san_move(n8_f6, b8, "Be6+", "Infiltration check.", csl=["Ge6"])
    n8_kh8, _ = add_san_move(n8_be6, b8, "Kh8")
    n8_qf5, _ = add_san_move(n8_kh8, b8, "Qf5", "Targeting the f6 pawn.", csl=["Gf5"])
    n8_c6, _ = add_san_move(n8_qf5, b8, "c6")
    n8_rd1, _ = add_san_move(n8_c6, b8, "Rd1", "Bringing the rook to the open file.", csl=["Gd1"])
    n8_re7, _ = add_san_move(n8_rd1, b8, "Re7")
    n8_rd6, _ = add_san_move(n8_re7, b8, "Rd6!", "Dominating the 6th rank.", csl=["Gd6"], nags=[1])
    n8_h5, _ = add_san_move(n8_rd6, b8, "h5")
    n8, _ = add_san_move(
        n8_h5, b8, "Bc4",
        "Black resigned. The f6-pawn cannot be defended.\n\n"
        "Takeaway: Two active minor pieces controlling key diagonals and central outposts can overpower a passive rook.",
        csl=["Gc4"]
    )

    # Sideline 1...Rxe1 under 1.Bc3
    v_rxe1_b = n8_bc3.board()
    v_rxe1_n, _ = add_san_move(n8_bc3, v_rxe1_b, "Rxe1", "Exchanging rooks.")
    v_rxe1_n, _ = add_san_move(v_rxe1_n, v_rxe1_b, "Bxg7")
    v_rxe1_n, _ = add_san_move(v_rxe1_n, v_rxe1_b, "Kxg7")
    v_rxe1_n, _ = add_san_move(v_rxe1_n, v_rxe1_b, "Qc3+", "White has a clear advantage (+-).")

    # Sideline 1...Qg6 under 1.Bc3
    v_qg6_b = n8_bc3.board()
    v_qg6_n, _ = add_san_move(n8_bc3, v_qg6_b, "Qg6")
    v_qg6_n, _ = add_san_move(v_qg6_n, v_qg6_b, "Bf5")
    v_qg6_n, _ = add_san_move(v_qg6_n, v_qg6_b, "Qc6")
    v_qg6_n, _ = add_san_move(v_qg6_n, v_qg6_b, "Bh7#", "Checkmate!")

    games.append(g8)

    return games


def build_ch06_book_exercises():
    games = []

    # ----------------------------------------------------
    # Ex 6-1: S. Kindermann – Black, Bundesliga 1996
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "The Value of the Pieces - Book Exercise 01",
            "Site": "Germany",
            "Date": "1996.??.??",
            "Round": "6.09",
            "White": "Stefan Kindermann",
            "Black": "Black",
            "Result": "1/2-1/2",
            "FEN": "8/4bkp1/8/2r2p2/Kp4p1/1P1Q4/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Stalemate defense",
            "Difficulty": "★★",
            "Points": "2 points"
        },
        fen="8/4bkp1/8/2r2p2/Kp4p1/1P1Q4/8/8 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and draw.\n\n"
            "Difficulty: ★★ | Pass Mark: 2 points\n"
            "Topic: Stalemate defense.\n\n"
            "Black has a large material advantage, but White can execute a brilliant saving resource."
        ),
        csl=["Gd3"],
        cal=["d3f5"]
    )
    b1 = g1.board()
    n1 = g1
    n1, _ = add_san_move(n1, b1, "Qxf5+!!", "2 points! Brilliant stalemate sacrifice!", csl=["Rf5"], cal=["d3f5"], nags=[3])
    n1, _ = add_san_move(n1, b1, "Rxf5", "Stalemate! White has no legal moves.", csl=["Ra4"])
    games.append(g1)

    # ----------------------------------------------------
    # Ex 6-2: L. Portisch – O. Panno, Madrid 1973
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "The Value of the Pieces - Book Exercise 02",
            "Site": "Madrid",
            "Date": "1973.??.??",
            "Round": "6.10",
            "White": "Lajos Portisch",
            "Black": "Oscar Panno",
            "Result": "1-0",
            "FEN": "2r5/p3qrk1/4pp1p/np1p2p1/2pP2NP/1PP2NP1/P4P2/R1BQ2K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Tactical breakthrough against uncoordinated pieces",
            "Difficulty": "★★",
            "Points": "2 points"
        },
        fen="2r5/p3qrk1/4pp1p/np1p2p1/2pP2NP/1PP2NP1/P4P2/R1BQ2K1 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★★ | Pass Mark: 2 points\n"
            "Topic: Tactical breakthrough against uncoordinated pieces.\n\n"
            "Black's king is vulnerable and his knights lack coordination. Find the winning breakthrough!"
        ),
        csl=["Gg4", "Gf3"],
        cal=["g4h6"]
    )
    b2 = g2.board()
    n2 = g2
    n2_nxh6, _ = add_san_move(n2, b2, "Nxh6!", "Shattering Black's pawn shield.", nags=[1])
    n2_kxh6, _ = add_san_move(n2_nxh6, b2, "Kxh6")
    n2_nxg5, _ = add_san_move(n2_kxh6, b2, "Nxg5", "2 points! Winning back material with decisive advantage.")
    n2_kg7, _ = add_san_move(n2_nxg5, b2, "Kg7")
    n2_nxf7, _ = add_san_move(n2_kg7, b2, "Nxf7")
    n2_qxf7, _ = add_san_move(n2_nxf7, b2, "Qxf7")
    n2_b4, _ = add_san_move(n2_qxf7, b2, "b4")
    n2_nb7, _ = add_san_move(n2_b4, b2, "Nb7")
    n2_bf4, _ = add_san_move(n2_nb7, b2, "Bf4")
    n2_a5, _ = add_san_move(n2_bf4, b2, "a5")
    n2_bxa5, _ = add_san_move(n2_a5, b2, "bxa5")
    n2_ra8, _ = add_san_move(n2_bxa5, b2, "Ra8")
    n2_a4, _ = add_san_move(n2_ra8, b2, "a4")
    n2_bxa4, _ = add_san_move(n2_a4, b2, "bxa4")
    n2_rxa4, _ = add_san_move(n2_bxa4, b2, "Rxa4")
    n2_rxa5, _ = add_san_move(n2_rxa4, b2, "Rxa5")
    n2_rb4, _ = add_san_move(n2_rxa5, b2, "Rb4")
    n2_ra8_2, _ = add_san_move(n2_rb4, b2, "Ra8")
    n2_rb6, _ = add_san_move(n2_ra8_2, b2, "Rb6")
    n2_nd8, _ = add_san_move(n2_rb6, b2, "Nd8")
    n2_qb1, _ = add_san_move(n2_nd8, b2, "Qb1")
    n2_ra7, _ = add_san_move(n2_qb1, b2, "Ra7")
    n2_kg2, _ = add_san_move(n2_ra7, b2, "Kg2")
    n2_rb7, _ = add_san_move(n2_kg2, b2, "Rb7")
    n2_rxb7, _ = add_san_move(n2_rb7, b2, "Rxb7")
    n2_nxb7, _ = add_san_move(n2_rxb7, b2, "Nxb7")
    n2_qb6, _ = add_san_move(n2_nxb7, b2, "Qb6")
    n2_qd7, _ = add_san_move(n2_qb6, b2, "Qd7")
    n2, _ = add_san_move(n2_qd7, b2, "Qc7!", "The exchange of queens leaves the knight marooned on b7. Black resigned.")

    # Sideline 1.b4 under start
    v_b4_b = g2.board()
    v_b4_n, _ = add_san_move(g2, v_b4_b, "b4", "Equally good way to play.")
    v_b4_n, _ = add_san_move(v_b4_n, v_b4_b, "Nc6")
    v_b4_n, _ = add_san_move(v_b4_n, v_b4_b, "Nxh6!", "White wins (+-).")

    # Sideline 2...Rff8 under 2.Nxg5
    v_rff8_b = n2_nxg5.board()
    v_rff8_n, _ = add_san_move(n2_nxg5, v_rff8_b, "Rff8")
    v_rff8_n, _ = add_san_move(v_rff8_n, v_rff8_b, "Nxe6+", "White has a decisive advantage (+-).")

    # Sideline 2...fxg5 under 2.Nxg5
    v_fxg5_b = n2_nxg5.board()
    v_fxg5_n, _ = add_san_move(n2_nxg5, v_fxg5_b, "fxg5")
    v_fxg5_n, _ = add_san_move(v_fxg5_n, v_fxg5_b, "Bxg5+", "White wins (+-).")

    games.append(g2)

    # ----------------------------------------------------
    # Ex 6-3: J. Hodgson – A. Yermolinsky, Hastings 1996
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "The Value of the Pieces - Book Exercise 03",
            "Site": "Hastings",
            "Date": "1996.??.??",
            "Round": "6.11",
            "White": "Julian Hodgson",
            "Black": "Alex Yermolinsky",
            "Result": "0-1",
            "FEN": "7k/p1p2r1p/bpn1ppRQ/8/3P4/q1P1PP2/P1PK3P/R7 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Infiltration and piece activity",
            "Difficulty": "★★",
            "Points": "2 points"
        },
        fen="7k/p1p2r1p/bpn1ppRQ/8/3P4/q1P1PP2/P1PK3P/R7 b - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Black to move and win.\n\n"
            "Difficulty: ★★ | Pass Mark: 2 points (or 1 point for the alternative knight jump)\n"
            "Topic: Infiltration and piece activity.\n\n"
            "White's king is stranded in the centre. Find the decisive knight breakthrough!"
        ),
        csl=["Gc6"],
        cal=["c6e5"]
    )
    b3 = g3.board()
    n3 = g3
    n3_ne5, _ = add_san_move(n3, b3, "Ne5!", "2 points! Exploiting White's loose position. White resigned.", nags=[1])

    # Resignation branch 1: 2.dxe5 Rd7+ 3.Ke1 Qxc3+ 4.Kf2 Rd2+ 5.Kg3 Qxe5+ 6.Qf4 Qxf4+ 7.exf4 hxg6
    v_dxe5_b = n3_ne5.board()
    v_dxe5_n, _ = add_san_move(n3_ne5, v_dxe5_b, "dxe5")
    v_dxe5_n, _ = add_san_move(v_dxe5_n, v_dxe5_b, "Rd7+")
    v_dxe5_n, _ = add_san_move(v_dxe5_n, v_dxe5_b, "Ke1")
    v_dxe5_n, _ = add_san_move(v_dxe5_n, v_dxe5_b, "Qxc3+")
    v_dxe5_n, _ = add_san_move(v_dxe5_n, v_dxe5_b, "Kf2")
    v_dxe5_n, _ = add_san_move(v_dxe5_n, v_dxe5_b, "Rd2+")
    v_dxe5_n, _ = add_san_move(v_dxe5_n, v_dxe5_b, "Kg3")
    v_dxe5_n, _ = add_san_move(v_dxe5_n, v_dxe5_b, "Qxe5+")
    v_dxe5_n, _ = add_san_move(v_dxe5_n, v_dxe5_b, "Qf4")
    v_dxe5_n, _ = add_san_move(v_dxe5_n, v_dxe5_b, "Qxf4+")
    v_dxe5_n, _ = add_san_move(v_dxe5_n, v_dxe5_b, "exf4")
    v_dxe5_n, _ = add_san_move(v_dxe5_n, v_dxe5_b, "hxg6", "Black wins easily (-+).")

    # Resignation branch 2: 2.Rag1
    v_rag1_b = n3_ne5.board()
    v_rag1_n, _ = add_san_move(n3_ne5, v_rag1_b, "Rag1")
    v_rag1_n, _ = add_san_move(v_rag1_n, v_rag1_b, "Nxf3+")
    v_rag1_n, _ = add_san_move(v_rag1_n, v_rag1_b, "Kd1")
    v_rag1_n, _ = add_san_move(v_rag1_n, v_rag1_b, "Nxg1", "Black wins (-+).")

    # Resignation branch 3: 2.Rxf6
    v_rxf6_b = n3_ne5.board()
    v_rxf6_n, _ = add_san_move(n3_ne5, v_rxf6_b, "Rxf6")
    v_rxf6_n, _ = add_san_move(v_rxf6_n, v_rxf6_b, "Nxf3+")
    v_rxf6_n, _ = add_san_move(v_rxf6_n, v_rxf6_b, "Kd1")
    v_rxf6_n, _ = add_san_move(v_rxf6_n, v_rxf6_b, "Qxc3", "Black wins (-+).")

    # Sideline 1...Ne7 under start
    v_ne7_b = g3.board()
    v_ne7_n, _ = add_san_move(g3, v_ne7_b, "Ne7", "Less convincing attempt.")
    v_ne7_n, _ = add_san_move(v_ne7_n, v_ne7_b, "Rg2")
    v_ne7_n, _ = add_san_move(v_ne7_n, v_ne7_b, "Nd5")
    v_ne7_n, _ = add_san_move(v_ne7_n, v_ne7_b, "Rag1", "White organizes defense.")

    # Sideline 1...Na5 under start
    v_na5_b = g3.board()
    v_na5_n, _ = add_san_move(g3, v_na5_b, "Na5", "Also earns 1 point, but less precise.")

    games.append(g3)

    # ----------------------------------------------------
    # Ex 6-4: H. Kmoch – L. Prinz, Amsterdam 1940
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "The Value of the Pieces - Book Exercise 04",
            "Site": "Amsterdam",
            "Date": "1940.??.??",
            "Round": "6.12",
            "White": "Hans Kmoch",
            "Black": "Lodewijk Prinz",
            "Result": "1-0",
            "FEN": "r2q1r2/p4pkp/1p2p1p1/2p3N1/2BP4/2N1P3/PP4PP/3R1RK1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "King hunt and knight forks",
            "Difficulty": "★",
            "Points": "1 point"
        },
        fen="r2q1r2/p4pkp/1p2p1p1/2p3N1/2BP4/2N1P3/PP4PP/3R1RK1 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★ | Pass Mark: 1 point\n"
            "Topic: King hunt and knight forks.\n\n"
            "Black's king shelter is shaky. Shatter the defensive barrier with a tactical strike!"
        ),
        csl=["Gf1", "Yf7"],
        cal=["f1f7"]
    )
    b4 = g4.board()
    n4 = g4
    n4_rxf7, _ = add_san_move(n4, b4, "Rxf7+!", "1 point! Black resigned.", csl=["Gf7", "Yg7"], nags=[1])

    # Resignation branch a: 1...Rxf7 2.Nxe6+
    v_ra_b = n4_rxf7.board()
    v_ra_n, _ = add_san_move(n4_rxf7, v_ra_b, "Rxf7")
    v_ra_n, _ = add_san_move(v_ra_n, v_ra_b, "Nxe6+", "Forking king and queen (+-).")

    # Resignation branch b: 1...Kg8 2.Nxe6
    v_rb_b = n4_rxf7.board()
    v_rb_n, _ = add_san_move(n4_rxf7, v_rb_b, "Kg8")
    v_rb_n, _ = add_san_move(v_rb_n, v_rb_b, "Nxe6", "White wins (+-).")

    # Resignation branch c: 1...Kh6 2.Rxh7+ Kxg5 3.h4+
    v_rc_b = n4_rxf7.board()
    v_rc_n, _ = add_san_move(n4_rxf7, v_rc_b, "Kh6")
    v_rc_n, _ = add_san_move(v_rc_n, v_rc_b, "Rxh7+")
    v_rc_n, _ = add_san_move(v_rc_n, v_rc_b, "Kxg5")
    v_rc_n_h4, _ = add_san_move(v_rc_n, v_rc_b, "h4+")

    # Sub-branch c1: 3...Kf6 4.Rf1#
    v_rc1_b = v_rc_n_h4.board()
    v_rc1_n, _ = add_san_move(v_rc_n_h4, v_rc1_b, "Kf6")
    v_rc1_n, _ = add_san_move(v_rc1_n, v_rc1_b, "Rf1#", "Checkmate!")

    # Sub-branch c2: 3...Kg4 4.Be2+ Rf3 5.Bxf3+ Kf5 6.Rf7+ Qf6 7.g4#
    v_rc2_b = v_rc_n_h4.board()
    v_rc2_n, _ = add_san_move(v_rc_n_h4, v_rc2_b, "Kg4")
    v_rc2_n_be2, _ = add_san_move(v_rc2_n, v_rc2_b, "Be2+")

    # Sub-variation 4...Kg3 under 4.Be2+
    v_rc2_kg3_b = v_rc2_n_be2.board()
    v_rc2_kg3_n, _ = add_san_move(v_rc2_n_be2, v_rc2_kg3_b, "Kg3")
    v_rc2_kg3_n, _ = add_san_move(v_rc2_kg3_n, v_rc2_kg3_b, "Ne4#", "Checkmate!")

    v_rc2_rf3, _ = add_san_move(v_rc2_n_be2, v_rc2_b, "Rf3")
    v_rc2_bxf3, _ = add_san_move(v_rc2_rf3, v_rc2_b, "Bxf3+")
    v_rc2_kf5, _ = add_san_move(v_rc2_bxf3, v_rc2_b, "Kf5")
    v_rc2_rf7, _ = add_san_move(v_rc2_kf5, v_rc2_b, "Rf7+")
    v_rc2_qf6, _ = add_san_move(v_rc2_rf7, v_rc2_b, "Qf6")
    v_rc2_n, _ = add_san_move(v_rc2_qf6, v_rc2_b, "g4#", "Checkmate!")

    # Sub-branch c3: 3...Kf5 4.Rf1+ Kg4 5.Be2+ Rf3 6.Bxf3+ Kf5 7.Be2#
    v_rc3_b = v_rc_n_h4.board()
    v_rc3_n, _ = add_san_move(v_rc_n_h4, v_rc3_b, "Kf5")
    v_rc3_n, _ = add_san_move(v_rc3_n, v_rc3_b, "Rf1+")
    v_rc3_n, _ = add_san_move(v_rc3_n, v_rc3_b, "Kg4")
    v_rc3_n_be2, _ = add_san_move(v_rc3_n, v_rc3_b, "Be2+")

    # Sub-variation 5...Kg3 under 5.Be2+
    v_rc3_kg3_b = v_rc3_n_be2.board()
    v_rc3_kg3_n, _ = add_san_move(v_rc3_n_be2, v_rc3_kg3_b, "Kg3")
    v_rc3_kg3_n, _ = add_san_move(v_rc3_kg3_n, v_rc3_kg3_b, "Ne4#", "Checkmate!")

    v_rc3_rf3, _ = add_san_move(v_rc3_n_be2, v_rc3_b, "Rf3")
    v_rc3_bxf3, _ = add_san_move(v_rc3_rf3, v_rc3_b, "Bxf3+")
    v_rc3_kf5, _ = add_san_move(v_rc3_bxf3, v_rc3_b, "Kf5")
    v_rc3_n, _ = add_san_move(v_rc3_kf5, v_rc3_b, "Be2#", "Checkmate!")

    games.append(g4)

    # ----------------------------------------------------
    # Ex 6-5: J. Kling 1851
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "The Value of the Pieces - Book Exercise 05",
            "Site": "London",
            "Date": "1851.??.??",
            "Round": "6.13",
            "White": "Josef Kling",
            "Black": "Study",
            "Result": "1-0",
            "FEN": "8/8/8/1Q6/5pkp/4pr2/8/6K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Queen pinning and zugzwang",
            "Difficulty": "★",
            "Points": "1 point"
        },
        fen="8/8/8/1Q6/5pkp/4pr2/8/6K1 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★ | Pass Mark: 1 point\n"
            "Topic: Queen pinning and zugzwang.\n\n"
            "White's king must find a quiet, devastating zugzwang maneuver."
        ),
        csl=["Gb5", "Yf3"],
        cal=["b5e2"]
    )
    b5 = g5.board()
    n5 = g5
    n5_qe2, _ = add_san_move(n5, b5, "Qe2!", "1 point! Pinning the rook against the king.", csl=["Ge2"], nags=[1])
    n5_h3, _ = add_san_move(n5_qe2, b5, "h3")
    n5, _ = add_san_move(n5_h3, b5, "Kh2!", "Black is in complete zugzwang! White wins.", csl=["Gh2"], nags=[1])

    # Sideline 1...Kg3 under 1.Qe2!
    v_kg3_b = n5_qe2.board()
    v_kg3_n, _ = add_san_move(n5_qe2, v_kg3_b, "Kg3")
    v_kg3_n, _ = add_san_move(v_kg3_n, v_kg3_b, "Qg2#", "Checkmate!")

    games.append(g5)

    # ----------------------------------------------------
    # Ex 6-6: E. Pogosiants 1964
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "The Value of the Pieces - Book Exercise 06",
            "Site": "Moscow",
            "Date": "1964.??.??",
            "Round": "6.14",
            "White": "Ernest Pogosiants",
            "Black": "Study",
            "Result": "1-0",
            "FEN": "8/8/5Nb1/3p4/3k4/3P4/2PK4/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Mating threat and deflection fork",
            "Difficulty": "★★",
            "Points": "2 points"
        },
        fen="8/8/5Nb1/3p4/3k4/3P4/2PK4/8 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★★ | Pass Mark: 2 points (1 point for the initial knight jump, 1 point for the pawn check)\n"
            "Topic: Mating threat and deflection fork.\n\n"
            "White cannot take the bishop due to stalemate, but can win the piece through deflection!"
        ),
        csl=["Gf6"],
        cal=["f6d7"]
    )
    b6 = g6.board()
    n6 = g6
    n6_nd7, _ = add_san_move(n6, b6, "Nd7!", "1 point! Threatening mate with c3#.", csl=["Gd7"], nags=[1])
    n6_bxd3, _ = add_san_move(n6_nd7, b6, "Bxd3")
    n6_c3, _ = add_san_move(n6_bxd3, b6, "c3+!", "1 point! Forcing the king onto c4.", csl=["Gc3"], nags=[1])
    n6_kc4, _ = add_san_move(n6_c3, b6, "Kc4")
    n6, _ = add_san_move(n6_kc4, b6, "Ne5+", "Forking king and bishop, winning the piece.", csl=["Ge5", "Yc4", "Yd3"], cal=["e5c4", "e5d3"])

    # Sideline 1...Be8 under 1.Nd7!
    v_be8_b = n6_nd7.board()
    v_be8_n, _ = add_san_move(n6_nd7, v_be8_b, "Be8")
    v_be8_n, _ = add_san_move(v_be8_n, v_be8_b, "c3#", "Checkmate!")

    # Sideline 2...Ke4 under 2.c3+!
    v_ke4_b = n6_c3.board()
    v_ke4_n, _ = add_san_move(n6_c3, v_ke4_b, "Ke4")
    v_ke4_n, _ = add_san_move(v_ke4_n, v_ke4_b, "Nc5+", "Forking king and bishop (+-).")

    games.append(g6)

    # ----------------------------------------------------
    # Ex 6-7: L. Kubbel 1935
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "The Value of the Pieces - Book Exercise 07",
            "Site": "Leningrad",
            "Date": "1935.??.??",
            "Round": "6.15",
            "White": "Leonid Kubbel",
            "Black": "Study",
            "Result": "1-0",
            "FEN": "7r/P1pq4/2p5/1k5p/5p2/3P1P2/Q5PK/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Queen sacrifice and underpromotion fork",
            "Difficulty": "★★",
            "Points": "2 points"
        },
        fen="7r/P1pq4/2p5/1k5p/5p2/3P1P2/Q5PK/8 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★★ | Pass Mark: 2 points (1 point for the initial check, 1 point for the queen sacrifice)\n"
            "Topic: Queen sacrifice and underpromotion fork.\n\n"
            "Find the forced sequence that overcomes Black's queen and rook!"
        ),
        csl=["Ga2", "Ga7"],
        cal=["a2b2"]
    )
    b7 = g7.board()
    n7 = g7
    n7_qb2, _ = add_san_move(n7, b7, "Qb2+", "1 point! Checking the king.", csl=["Gb2"], nags=[1])
    n7_ka6, _ = add_san_move(n7_qb2, b7, "Ka6")
    n7_qb8, _ = add_san_move(n7_ka6, b7, "Qb8!", "1 point! Forcing Black's rook to capture.", csl=["Gb8"], nags=[1])
    n7_rxb8, _ = add_san_move(n7_qb8, b7, "Rxb8")
    n7, _ = add_san_move(n7_rxb8, b7, "axb8=N+!", "Knight underpromotion fork winning the queen!", csl=["Gb8", "Ya6", "Yd7"], cal=["b8a6", "b8d7"], nags=[3])

    # Sideline 2.Qxh8?! under 1...Ka6
    v_qxh8_b = n7_ka6.board()
    v_qxh8_n, _ = add_san_move(n7_ka6, v_qxh8_b, "Qxh8", "Less convincing queen capture.", nags=[14])
    v_qxh8_n, _ = add_san_move(v_qxh8_n, v_qxh8_b, "Kxa7")
    v_qxh8_n, _ = add_san_move(v_qxh8_n, v_qxh8_b, "Qxh5")
    v_qxh8_n, _ = add_san_move(v_qxh8_n, v_qxh8_b, "Qxd3")
    v_qxh8_n, _ = add_san_move(v_qxh8_n, v_qxh8_b, "Qa5+")
    v_qxh8_n, _ = add_san_move(v_qxh8_n, v_qxh8_b, "Kb7")
    v_qxh8_n, _ = add_san_move(v_qxh8_n, v_qxh8_b, "Qb4+")
    v_qxh8_n, _ = add_san_move(v_qxh8_n, v_qxh8_b, "Ka6")
    v_qxh8_n, _ = add_san_move(v_qxh8_n, v_qxh8_b, "Qxf4")
    v_qxh8_n, _ = add_san_move(v_qxh8_n, v_qxh8_b, "c5", "Equal endgame (=).", nags=[10])

    games.append(g7)

    # ----------------------------------------------------
    # Ex 6-8: F. Bondarenko 1940
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "The Value of the Pieces - Book Exercise 08",
            "Site": "USSR",
            "Date": "1940.??.??",
            "Round": "6.16",
            "White": "Filipp Bondarenko",
            "Black": "Study",
            "Result": "1-0",
            "FEN": "8/8/8/8/7p/1b3N1P/8/Qqk3K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Tempo gain in pawn ending",
            "Difficulty": "★★",
            "Points": "2 points"
        },
        fen="8/8/8/8/7p/1b3N1P/8/Qqk3K1 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★★ | Pass Mark: 2 points\n"
            "Topic: Tempo gain in pawn ending.\n\n"
            "White must find the precise move order to gain vital tempi for the pawn race."
        ),
        csl=["Gf3"],
        cal=["f3d2"]
    )
    b8 = g8.board()
    n8 = g8
    moves_e8 = [
        ("Nd2!", "2 points! Winning crucial tempi for the pawn ending."),
        ("Qxa1", ""),
        ("Nxb3+", ""),
        ("Kb1", ""),
        ("Nxa1", ""),
        ("Kxa1", ""),
        ("Kg2!", ""),
        ("Kb2", ""),
        ("Kf3", ""),
        ("Kc3", ""),
        ("Kg4", ""),
        ("Kd4", ""),
        ("Kxh4", ""),
        ("Ke5", ""),
        ("Kg5", ""),
        ("Ke6", ""),
        ("Kg6!", ""),
        ("Ke7", ""),
        ("Kg7!", ""),
        ("Ke6", ""),
        ("h4", ""),
        ("Kf5", ""),
        ("h5", ""),
        ("Kg5", ""),
        ("h6", "White promotes first and wins.")
    ]
    n8_curr = n8
    n8_first = None
    for san_m, cmt in moves_e8:
        n8_curr, _ = add_san_move(n8_curr, b8, san_m, cmt)
        if n8_first is None:
            n8_first = n8_curr

    # Sideline 1.Qc3+ under start
    v_qc3_b = g8.board()
    v_qc3_n, _ = add_san_move(g8, v_qc3_b, "Qc3+")
    v_qc3_n, _ = add_san_move(v_qc3_n, v_qc3_b, "Qc2")
    v_qc3_n, _ = add_san_move(v_qc3_n, v_qc3_b, "Qe3+")
    v_qc3_n, _ = add_san_move(v_qc3_n, v_qc3_b, "Kb2", "Draw (=).", nags=[10])

    # Sideline 1.Qxb1+ under start
    v_qxb1_b = g8.board()
    v_qxb1_n, _ = add_san_move(g8, v_qxb1_b, "Qxb1+")
    v_qxb1_n, _ = add_san_move(v_qxb1_n, v_qxb1_b, "Kxb1")
    v_qxb1_n, _ = add_san_move(v_qxb1_n, v_qxb1_b, "Nd2+")
    v_qxb1_n, _ = add_san_move(v_qxb1_n, v_qxb1_b, "Kc2")
    v_qxb1_n, _ = add_san_move(v_qxb1_n, v_qxb1_b, "Nxb3")
    v_qxb1_n, _ = add_san_move(v_qxb1_n, v_qxb1_b, "Kxb3")
    v_qxb1_n, _ = add_san_move(v_qxb1_n, v_qxb1_b, "Kf2")
    v_qxb1_n, _ = add_san_move(v_qxb1_n, v_qxb1_b, "Kc4")
    v_qxb1_n, _ = add_san_move(v_qxb1_n, v_qxb1_b, "Kf3")
    v_qxb1_n, _ = add_san_move(v_qxb1_n, v_qxb1_b, "Kd5")
    v_qxb1_n, _ = add_san_move(v_qxb1_n, v_qxb1_b, "Kg4")
    v_qxb1_n, _ = add_san_move(v_qxb1_n, v_qxb1_b, "Ke6")
    v_qxb1_n, _ = add_san_move(v_qxb1_n, v_qxb1_b, "Kxh4")
    v_qxb1_n, _ = add_san_move(v_qxb1_n, v_qxb1_b, "Kf7", "Draw (=).", nags=[10])

    games.append(g8)

    # ----------------------------------------------------
    # Ex 6-9: B. Gulko – V. Kupreichik, Kislovodsk 1982
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "The Value of the Pieces - Book Exercise 09",
            "Site": "Kislovodsk",
            "Date": "1982.??.??",
            "Round": "6.17",
            "White": "Boris Gulko",
            "Black": "Viktor Kupreichik",
            "Result": "0-1",
            "FEN": "k2r4/1p5q/p1n5/4p3/2Q5/P3P1P1/1P3PP1/2R1K3 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Pawn sacrifice for piece activity",
            "Difficulty": "★",
            "Points": "1 point"
        },
        fen="k2r4/1p5q/p1n5/4p3/2Q5/P3P1P1/1P3PP1/2R1K3 b - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Black to move and win.\n\n"
            "Difficulty: ★ | Pass Mark: 1 point\n"
            "Topic: Pawn sacrifice for piece activity.\n\n"
            "Black can open lines and bring the knight into the attack with devastating effect!"
        ),
        csl=["Ge5", "Gc6"],
        cal=["e5e4"]
    )
    b9 = g9.board()
    n9 = g9
    n9_e4, _ = add_san_move(n9, b9, "e4!", "1 point! Freeing the e5 square for the knight.", nags=[1])
    n9_ke2, _ = add_san_move(n9_e4, b9, "Ke2")
    n9_qh5, _ = add_san_move(n9_ke2, b9, "Qh5+")
    n9_ke1, _ = add_san_move(n9_qh5, b9, "Ke1")
    n9_ne5, _ = add_san_move(n9_ke1, b9, "Ne5")
    n9_qc7, _ = add_san_move(n9_ne5, b9, "Qc7")
    n9, _ = add_san_move(n9_qc7, b9, "Nd3+", "White resigned.")

    # Sideline 1...Qh1+ under start
    v_qh1_b = g9.board()
    v_qh1_n, _ = add_san_move(g9, v_qh1_b, "Qh1+", "Less strong check.")
    v_qh1_n, _ = add_san_move(v_qh1_n, v_qh1_b, "Qf1", "White blocks.")

    # Sideline 2.Qc5 under 1...e4!
    v_qc5_b = n9_e4.board()
    v_qc5_n, _ = add_san_move(n9_e4, v_qc5_b, "Qc5")
    v_qc5_n, _ = add_san_move(v_qc5_n, v_qc5_b, "Ne5")
    v_qc5_n, _ = add_san_move(v_qc5_n, v_qc5_b, "Qxe5")
    v_qc5_n, _ = add_san_move(v_qc5_n, v_qc5_b, "Qh1+", "Black is winning (-+).")

    games.append(g9)

    # ----------------------------------------------------
    # Ex 6-10: L. Ljubojevic – Black, Tilburg 1987
    # ----------------------------------------------------
    g10 = create_game(
        headers={
            "Event": "The Value of the Pieces - Book Exercise 10",
            "Site": "Tilburg",
            "Date": "1987.??.??",
            "Round": "6.18",
            "White": "Ljubomir Ljubojevic",
            "Black": "Black",
            "Result": "0-1",
            "FEN": "6k1/2p3pp/p7/1p1q4/3N4/1P2K3/PB1N2PP/8 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Exploiting pins and active centralization",
            "Difficulty": "★★",
            "Points": "2 points"
        },
        fen="6k1/2p3pp/p7/1p1q4/3N4/1P2K3/PB1N2PP/8 b - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Black to move and win.\n\n"
            "Difficulty: ★★ | Pass Mark: 2 points\n"
            "Topic: Exploiting pins and active centralization.\n\n"
            "White's king is awkwardly placed. Find the double attack and pin that wins material!"
        ),
        csl=["Gd5"],
        cal=["d5e5"]
    )
    b10 = g10.board()
    n10 = g10
    n10_qe5, _ = add_san_move(n10, b10, "Qe5+!", "2 points! Checking the king and preparing ...c5. White resigned.", nags=[1])

    # Resignation refutation branch off 1...Qe5+!
    v_kd3_b = n10_qe5.board()
    v_kd3_n, _ = add_san_move(n10_qe5, v_kd3_b, "Kd3")
    v_kd3_n, _ = add_san_move(v_kd3_n, v_kd3_b, "c5", "Exploiting the pin on the d4-knight.")
    v_kd3_n, _ = add_san_move(v_kd3_n, v_kd3_b, "N2f3")
    v_kd3_n, _ = add_san_move(v_kd3_n, v_kd3_b, "Qd6", "White cannot save the knight (-+).")

    games.append(g10)

    # ----------------------------------------------------
    # Ex 6-11: P. Svidler – V. Anand, Dos Hermanas 1999
    # ----------------------------------------------------
    g11 = create_game(
        headers={
            "Event": "The Value of the Pieces - Book Exercise 11",
            "Site": "Dos Hermanas",
            "Date": "1999.??.??",
            "Round": "6.19",
            "White": "Peter Svidler",
            "Black": "Viswanathan Anand",
            "Result": "1-0",
            "FEN": "8/2K1nk2/7P/5P2/8/8/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Pawn breakthrough and fork",
            "Difficulty": "★",
            "Points": "1 point"
        },
        fen="8/2K1nk2/7P/5P2/8/8/8/8 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★ | Pass Mark: 1 point\n"
            "Topic: Pawn breakthrough and fork.\n\n"
            "White can push the passed pawn and create an unstoppable pawn fork!"
        ),
        csl=["Gh6", "Gf5"],
        cal=["h6h7"]
    )
    b11 = g11.board()
    n11 = g11
    n11_h7, _ = add_san_move(n11, b11, "h7", "Pushing the pawn to the brink of promotion.", csl=["Gh7"])
    n11_kg7, _ = add_san_move(n11_h7, b11, "Kg7")
    n11, _ = add_san_move(n11_kg7, b11, "f6+!", "1 point! Pawn fork winning the knight.", csl=["Gf6", "Yg7", "Ye7"], cal=["f6g7", "f6e7"], nags=[1])

    # Sideline 1...Nd5+ under 1.h7
    v_nd5_b = n11_h7.board()
    v_nd5_n, _ = add_san_move(n11_h7, v_nd5_b, "Nd5+")
    v_nd5_n, _ = add_san_move(v_nd5_n, v_nd5_b, "Kd6")
    v_nd5_n, _ = add_san_move(v_nd5_n, v_nd5_b, "Kg7")
    v_nd5_n, _ = add_san_move(v_nd5_n, v_nd5_b, "Kxd5")
    v_nd5_n, _ = add_san_move(v_nd5_n, v_nd5_b, "Kxh7")
    v_nd5_n, _ = add_san_move(v_nd5_n, v_nd5_b, "Ke6", "White wins (+-).")

    games.append(g11)

    # ----------------------------------------------------
    # Ex 6-12: White – D. Shapiro, Philadelphia 2002
    # ----------------------------------------------------
    g12 = create_game(
        headers={
            "Event": "The Value of the Pieces - Book Exercise 12",
            "Site": "Philadelphia",
            "Date": "2002.??.??",
            "Round": "6.20",
            "White": "White",
            "Black": "Daniel Shapiro",
            "Result": "1-0",
            "FEN": "8/p2p2k1/3P2pp/2PN1p2/r4P1P/2K5/6P1/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Advanced passed pawns",
            "Difficulty": "★",
            "Points": "1 point"
        },
        fen="8/p2p2k1/3P2pp/2PN1p2/r4P1P/2K5/6P1/8 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★ | Pass Mark: 1 point\n"
            "Topic: Advanced passed pawns.\n\n"
            "The far-advanced central passed pawns decide the game. Break through!"
        ),
        csl=["Gc5", "Gd6"],
        cal=["c5c6"]
    )
    b12 = g12.board()
    n12 = g12
    n12_c6, _ = add_san_move(n12, b12, "c6!", "1 point! Breakthrough with the passed pawns.", nags=[1])
    n12_dxc6, _ = add_san_move(n12_c6, b12, "dxc6")
    n12_d7, _ = add_san_move(n12_dxc6, b12, "d7")
    n12_cxd5, _ = add_san_move(n12_d7, b12, "cxd5")
    n12_d8q, _ = add_san_move(n12_cxd5, b12, "d8=Q")
    n12_rc4, _ = add_san_move(n12_d8q, b12, "Rc4+")
    n12_kd3, _ = add_san_move(n12_rc4, b12, "Kd3")
    n12_re4, _ = add_san_move(n12_kd3, b12, "Re4")
    n12_h5, _ = add_san_move(n12_re4, b12, "h5")
    n12_gxh5, _ = add_san_move(n12_h5, b12, "gxh5")
    n12_qxd5, _ = add_san_move(n12_gxh5, b12, "Qxd5")
    n12_kg6, _ = add_san_move(n12_qxd5, b12, "Kg6")
    n12_qg8, _ = add_san_move(n12_kg6, b12, "Qg8+")
    n12_kf6, _ = add_san_move(n12_qg8, b12, "Kf6")
    n12_g3, _ = add_san_move(n12_kf6, b12, "g3")
    n12_a5, _ = add_san_move(n12_g3, b12, "a5")
    n12, _ = add_san_move(n12_a5, b12, "Qh7", "Both of Black's h-pawns fall. Black resigned.")

    # Sideline 1...Ra6 under 1.c6!
    v_ra6_b = n12_c6.board()
    v_ra6_n, _ = add_san_move(n12_c6, v_ra6_b, "Ra6")
    v_ra6_n, _ = add_san_move(v_ra6_n, v_ra6_b, "Nb4")
    v_ra6_n, _ = add_san_move(v_ra6_n, v_ra6_b, "Ra5")
    v_ra6_n, _ = add_san_move(v_ra6_n, v_ra6_b, "cxd7", "White wins (+-).")

    # Sideline 4...Rxf4 under 4.Kd3
    v_rxf4_b = n12_kd3.board()
    v_rxf4_n, _ = add_san_move(n12_kd3, v_rxf4_b, "Rxf4")
    v_rxf4_n, _ = add_san_move(v_rxf4_n, v_rxf4_b, "Qc7+", "White wins (+-).")

    games.append(g12)

    return games


def get_all_ch06_games():
    theory = build_ch06_theory()
    book = build_ch06_book_exercises()
    lichess = process_lichess_exercises(
        "chapters/yusupov_fundamentals_1/Chapter06_The_value_of_the_pieces/lichess_exercises.json",
        6,
        "The Value of the Pieces"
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
    theory, book_ex, lic_ex = get_all_ch06_games()
    all_games = theory + book_ex + lic_ex

    print(f"Chapter 6: {len(theory)} Theory + {len(book_ex)} Book + {len(lic_ex)} Lichess = {len(all_games)} Total")
    assert len(theory) == 8, f"Expected 8 theory, got {len(theory)}"
    assert len(book_ex) == 12, f"Expected 12 book, got {len(book_ex)}"
    assert len(lic_ex) == 24, f"Expected 24 lichess, got {len(lic_ex)}"
    assert len(all_games) == 44, f"Expected 44 total, got {len(all_games)}"

    # 1. Master Chapter PGN in chapters/
    write_pgn_file("chapters/yusupov_fundamentals_1/Chapter06_The_value_of_the_pieces/Chapter06_The_value_of_the_pieces.pgn", all_games)

    # 2. Database Chapter PGN
    write_pgn_file("PGN Database/yusupov_fundamentals_1/Chapter06_The_value_of_the_pieces.pgn", all_games)

    # 3. Submodule: Theory
    write_pgn_file("PGN Database/yusupov_fundamentals_1/modules/Chapter06_Theory.pgn", theory)

    # 4. Submodule: Book Exercises
    write_pgn_file("PGN Database/yusupov_fundamentals_1/modules/Chapter06_Book_Exercises.pgn", book_ex)

    # 5. Submodule: Lichess Exercises
    write_pgn_file("PGN Database/yusupov_fundamentals_1/modules/Chapter06_Lichess_Exercises.pgn", lic_ex)

    print("ALL CHAPTER 6 PGN FILES SYNCHRONIZED SUCCESSFULLY!")
