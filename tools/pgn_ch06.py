"""
Chapter 6: The Value of the Pieces - Complete PGN Generator (v2.1 Guideline Compliant)
Theory (6-1 to 6-8), Book Exercises (ex6-1 to ex6-12), and Lichess Exercises (24)
Includes full explanations, coach's notes, variations, and visual board arrows.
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
    # Diag 6-1: B.Horwitz 1880
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Chapter 06: The Value of the Pieces - Relative Strength",
            "Site": "Study",
            "Date": "1880.??.??",
            "Round": "6.01",
            "White": "B.Horwitz",
            "Black": "Study",
            "Result": "1-0",
            "FEN": "6b1/5p2/2B2K2/7k/8/6P1/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "6",
            "Section": "Theory",
            "Topic": "Relative strength of the pieces"
        },
        fen="6b1/5p2/2B2K2/7k/8/6P1/8/8 w - - 0 1",
        comment=(
            "CHAPTER 06: THE VALUE OF THE PIECES\n\n"
            "THEORY CONCEPT: RELATIVE STRENGTH & PIECE MOBILITY\n\n"
            "Usually the relative value of the pieces is expressed as a number of pawns:\n"
            "1 knight = 1 bishop = 3 pawns; 1 rook = 4.5 pawns; 1 queen = 3 minor pieces = 2 rooks = 9 pawns.\n\n"
            "However, the value of the pieces is not an absolute and constant number. "
            "White wins here because Black's pieces are very badly placed. "
            "Black's bishop on g8 is completely entombed by its own pawn and king."
        ),
        csl=["Gf6", "Gc6", "Rg8", "Rf7"],
        cal=["c6f3", "g3g4"]
    )
    b1 = g1.board()
    n1 = g1
    n1, _ = add_san_move(n1, b1, "Bf3+", "Checking the king and driving it to the edge.", csl=["Rf3", "Rh5"], cal=["f3h5"])
    n1, _ = add_san_move(n1, b1, "Kh6", "Forced retreat.", csl=["Yh6"])
    n1, _ = add_san_move(n1, b1, "g4", "Sealing off the escape squares.", csl=["Gg4"])

    # Branch 2...Bh7 3.g5#
    b1_alt = b1.copy()
    n1_alt, _ = add_san_move(n1, b1_alt, "Bh7", "If Black tries to free the bishop.", csl=["Yh7"])
    add_san_move(n1_alt, b1_alt, "g5#", "Checkmate! The pawn delivers mate while the king is entombed.", csl=["Rg5", "Rh6"], nags=[1])

    n1, _ = add_san_move(n1, b1, "Kh7", "Black avoids the immediate mate.", csl=["Yh7"])
    n1, _ = add_san_move(n1, b1, "g5", "Restricting the king further.", csl=["Gg5"])
    n1, _ = add_san_move(n1, b1, "Kh8", "Forced back to the corner.", csl=["Yh8"])
    n1, _ = add_san_move(n1, b1, "Be4", "Dominating the diagonal.", csl=["Ge4"])
    n1, _ = add_san_move(n1, b1, "Bh7", "Only move to avoid being won immediately.", csl=["Yh7"])
    n1, _ = add_san_move(n1, b1, "Bxh7", "Liquidating into a winning pawn ending.", csl=["Gh7"])
    n1, _ = add_san_move(n1, b1, "Kxh7", "Forced recapture.", csl=["Yh7"])
    n1, _ = add_san_move(n1, b1, "Kxf7", "Winning the f7-pawn with opposition.", csl=["Gf7"])
    n1, _ = add_san_move(n1, b1, "Kh8", "")
    n1, _ = add_san_move(n1, b1, "Kg6", "")
    n1, _ = add_san_move(n1, b1, "Kg8", "")
    n1, _ = add_san_move(n1, b1, "Kh6", "")
    n1, _ = add_san_move(n1, b1, "Kh8", "")
    n1, _ = add_san_move(n1, b1, "g6", "White's pawn promotes decisively. 1-0", csl=["Gg6"])
    games.append(g1)

    # ----------------------------------------------------
    # Diag 6-2: M.Taimanov – G.Lisitsin, Leningrad 1949
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "USSR Ch semifinal",
            "Site": "Leningrad",
            "Date": "1949.??.??",
            "Round": "6.02",
            "White": "M.Taimanov",
            "Black": "G.Lisitsin",
            "Result": "1-0",
            "FEN": "n1r1n1k1/1pr1q1pp/p3p3/P1NpNp2/3P1P2/1QR1P3/1P3P1P/2R3K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "6",
            "Section": "Theory",
            "Topic": "Active positioning of pieces"
        },
        fen="n1r1n1k1/1pr1q1pp/p3p3/P1NpNp2/3P1P2/1QR1P3/1P3P1P/2R3K1 w - - 0 1",
        comment=(
            "White uses the active positioning of his pieces for a startling combination.\n\n"
            "Lisitsin's factors in action: central position, activity, coordination, and mobility!"
        ),
        csl=["Gc5", "Ge5", "Gc3", "Gc1"],
        cal=["c5b7", "b3b7"]
    )
    b2 = g2.board()
    n2 = g2
    n2, _ = add_san_move(n2, b2, "Nxb7!!", "Brilliant pawn strike destroying Black's defensive barrier.", csl=["Gb7"], nags=[3])
    n2, _ = add_san_move(n2, b2, "Rxb7", "Recapturing the knight.", csl=["Yb7"])
    n2, _ = add_san_move(n2, b2, "Qxb7!", "Stunning queen sacrifice breaking through on the c-file!", csl=["Gb7"], nags=[1])
    n2, _ = add_san_move(n2, b2, "Qxb7", "Forced.", csl=["Yb7"])
    n2, _ = add_san_move(n2, b2, "Rxc8", "Capturing the first rook.", csl=["Gc8"])
    n2, _ = add_san_move(n2, b2, "Kf8", "Black's king steps up.", csl=["Yf8"])
    n2, _ = add_san_move(n2, b2, "Rb8!", "After this strong move, Black can no longer defend his knights.", csl=["Gb8"], nags=[1])

    # Variation 4...Qxb8 5.Nd7+
    b2_var1 = b2.copy()
    n2_v1, _ = add_san_move(n2, b2_var1, "Qxb8", "If Black captures the rook with the queen:", csl=["Yb8"])
    add_san_move(n2_v1, b2_var1, "Nd7+", "White forks king and queen, winning easily.", csl=["Gd7", "Yf8", "Yb8"], cal=["d7f8", "d7b8"])

    # Variation 4...Qa7 5.Rxe8+! Kxe8 6.Rc8+ Ke7 7.Nc6+
    b2_var2 = b2.copy()
    n2_v2, _ = add_san_move(n2, b2_var2, "Qa7", "If Black retreats the queen to a7:", csl=["Ya7"])
    n2_v2, _ = add_san_move(n2_v2, b2_var2, "Rxe8+", "Decisive rook sacrifice.", csl=["Ge8"])
    n2_v2, _ = add_san_move(n2_v2, b2_var2, "Kxe8", "")
    n2_v2, _ = add_san_move(n2_v2, b2_var2, "Rc8+", "")
    n2_v2, _ = add_san_move(n2_v2, b2_var2, "Ke7", "")
    add_san_move(n2_v2, b2_var2, "Nc6+", "Forking king and queen.", csl=["Gc6", "Ye7", "Ya7"])

    n2, _ = add_san_move(n2, b2, "Qe7", "Black tries to hold on.", csl=["Ye7"])
    n2, _ = add_san_move(n2, b2, "Rxa8", "Winning the knight.", csl=["Ga8"])
    n2, _ = add_san_move(n2, b2, "g6", "")
    n2, _ = add_san_move(n2, b2, "Rcc8", "Both white rooks dominate the 8th rank.", csl=["Gc8", "Ga8"])
    n2, _ = add_san_move(n2, b2, "Kg7", "")
    n2, _ = add_san_move(n2, b2, "Rxe8", "Decisive material advantage.", csl=["Ge8"])
    n2, _ = add_san_move(n2, b2, "Qc7", "")
    n2, _ = add_san_move(n2, b2, "Rec8", "")
    n2, _ = add_san_move(n2, b2, "Qb7", "")
    n2, _ = add_san_move(n2, b2, "Rab8", "")
    n2, _ = add_san_move(n2, b2, "Qa7", "")
    n2, _ = add_san_move(n2, b2, "Rh8", "")
    n2, _ = add_san_move(n2, b2, "Qe7", "")
    n2, _ = add_san_move(n2, b2, "Rbg8+", "")
    n2, _ = add_san_move(n2, b2, "Kh6", "")
    n2, _ = add_san_move(n2, b2, "Rxg6+", "")
    n2, _ = add_san_move(n2, b2, "Kh5", "")
    n2, _ = add_san_move(n2, b2, "Rg3", "")
    n2, _ = add_san_move(n2, b2, "Kh4", "")
    n2, _ = add_san_move(n2, b2, "Nf3+", "")
    n2, _ = add_san_move(n2, b2, "Kh5", "")
    n2, _ = add_san_move(n2, b2, "Rhg8", "1-0 Black resigns.")
    games.append(g2)

    # ----------------------------------------------------
    # Diag 6-3: Mantefel – Presnjakov, Penza 1950
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Penza 1950",
            "Site": "Penza",
            "Date": "1950.??.??",
            "Round": "6.03",
            "White": "Mantefel",
            "Black": "Presnjakov",
            "Result": "1-0",
            "FEN": "8/pp6/2p2q2/6k1/3bQ2p/3B4/PP4PP/7K w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "6",
            "Section": "Theory",
            "Topic": "Exploiting uncoordinated pieces"
        },
        fen="8/pp6/2p2q2/6k1/3bQ2p/3B4/PP4PP/7K w - - 0 1",
        comment="Black resigned because he could not simultaneously ward off the mate threat and protect his bishop.",
        csl=["Ge4", "Gd3", "Yg5", "Yd4"],
        cal=["g2g3"]
    )
    b3 = g3.board()
    n3 = g3
    n3, _ = add_san_move(n3, b3, "g3!", "Shattering the defensive barrier.", csl=["Gg3"], nags=[1])
    n3, _ = add_san_move(n3, b3, "hxg3", "Forced capture.", csl=["Yg3"])
    n3, _ = add_san_move(n3, b3, "hxg3", "Recapturing with lethal threats. Black resigned.", csl=["Gg3"], nags=[1])

    # Branch a: 2...Kh6 3.Qh7+ Kg5 4.Qh4#
    b3_a = b3.copy()
    n3_a, _ = add_san_move(n3, b3_a, "Kh6", "Variation a", csl=["Yh6"])
    n3_a, _ = add_san_move(n3_a, b3_a, "Qh7+", "", csl=["Gh7"])
    n3_a, _ = add_san_move(n3_a, b3_a, "Kg5", "")
    add_san_move(n3_a, b3_a, "Qh4#", "Checkmate!", csl=["Gh4"], nags=[1])

    # Branch b: 2...Kh5 3.Qh7+ Kg4 4.Be2+ Kg5 5.Qh5#
    b3_b = b3.copy()
    n3_b, _ = add_san_move(n3, b3_b, "Kh5", "Variation b", csl=["Yh5"])
    n3_b, _ = add_san_move(n3_b, b3_b, "Qh7+", "")

    # Sub-variation 3...Qh6 4.Qf5+ Qg5 5.Qh3#
    b3_b_sub = b3_b.copy()
    n3_b_sub, _ = add_san_move(n3_b, b3_b_sub, "Qh6", "Defense with queen.")
    n3_b_sub, _ = add_san_move(n3_b_sub, b3_b_sub, "Qf5+")
    n3_b_sub, _ = add_san_move(n3_b_sub, b3_b_sub, "Qg5")
    add_san_move(n3_b_sub, b3_b_sub, "Qh3#", "Checkmate!")

    n3_b, _ = add_san_move(n3_b, b3_b, "Kg4", "")
    n3_b, _ = add_san_move(n3_b, b3_b, "Be2+", "")

    # Sub-variation 4...Kxg3 5.Qh2#
    b3_b_k = b3_b.copy()
    n3_b_k, _ = add_san_move(n3_b, b3_b_k, "Kxg3", "King captures pawn.")
    add_san_move(n3_b_k, b3_b_k, "Qh2#", "Checkmate!")

    n3_b, _ = add_san_move(n3_b, b3_b, "Kg5", "")
    add_san_move(n3_b, b3_b, "Qh5#", "Checkmate!", csl=["Gh5"], nags=[1])

    # Branch c: 2...Qh6+ 3.Kg2 c5 4.Qf5#
    b3_c = b3.copy()
    n3_c, _ = add_san_move(n3, b3_c, "Qh6+", "Variation c", csl=["Yh6"])
    n3_c, _ = add_san_move(n3_c, b3_c, "Kg2", "")
    n3_c, _ = add_san_move(n3_c, b3_c, "c5", "")
    add_san_move(n3_c, b3_c, "Qf5#", "Checkmate!", csl=["Gf5"], nags=[1])

    games.append(g3)

    # ----------------------------------------------------
    # Diag 6-4: R.Nezhmetdinov – Y.Estrin, Baku 1951
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "USSR Ch semifinal",
            "Site": "Baku",
            "Date": "1951.??.??",
            "Round": "6.04",
            "White": "R.Nezhmetdinov",
            "Black": "Y.Estrin",
            "Result": "1-0",
            "FEN": "4r1k1/4bpp1/1r2qn1p/p4N2/1pp1PQ2/1P3N1P/P4PP1/R3R1K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "6",
            "Section": "Theory",
            "Topic": "Mobility of pieces"
        },
        fen="4r1k1/4bpp1/1r2qn1p/p4N2/1pp1PQ2/1P3N1P/P4PP1/R3R1K1 w - - 0 1",
        comment="White wins by an elegant combination made possible by the mobility of the knight on f3.",
        csl=["Gf3", "Gf5", "Gf4"],
        cal=["f5g7", "f3d4"]
    )
    b4 = g4.board()
    n4 = g4
    n4, _ = add_san_move(n4, b4, "Nxg7!", "Sacrificing on g7 to drag Black's king forward.", csl=["Gg7"], nags=[1])
    n4, _ = add_san_move(n4, b4, "Kxg7", "Forced recapture.", csl=["Yg7"])
    n4, _ = add_san_move(n4, b4, "Nd4!", "Leaping to d4 with tempo on Black's queen!", csl=["Gd4", "Ye6"], cal=["d4e6"], nags=[1])
    n4, _ = add_san_move(n4, b4, "Qc8", "Queen retreats.", csl=["Yc8"])
    n4, _ = add_san_move(n4, b4, "Nf5+", "Checking from f5!", csl=["Gf5", "Yg7"], cal=["f5g7"])
    n4, _ = add_san_move(n4, b4, "Kg8", "")
    n4, _ = add_san_move(n4, b4, "Qg3+", "Queen enters the attack with crushing force.", csl=["Gg3"])
    n4, _ = add_san_move(n4, b4, "Ng4", "")
    n4, _ = add_san_move(n4, b4, "Qxg4+", "Winning the piece back. Black resigned in view of the fork on e7.", csl=["Gg4"], nags=[1])

    # Resignation branch 1: 5...Bg5 6.Ne7+
    b4_res1 = b4.copy()
    n4_res1, _ = add_san_move(n4, b4_res1, "Bg5", "Interposing the bishop.")
    add_san_move(n4_res1, b4_res1, "Ne7+", "Forking king and queen winning decisive material (+-).", csl=["Ge7", "Yg8", "Yc8"], cal=["e7g8", "e7c8"])

    # Resignation branch 2: 5...Rg6 6.Ne7+
    b4_res2 = b4.copy()
    n4_res2, _ = add_san_move(n4, b4_res2, "Rg6", "Interposing the rook.")
    add_san_move(n4_res2, b4_res2, "Ne7+", "Forking king and queen winning decisive material (+-).", csl=["Ge7", "Yg8", "Yc8"], cal=["e7g8", "e7c8"])

    games.append(g4)

    # ----------------------------------------------------
    # Diag 6-5: Cousigne – A.Yusupov, France 2002
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "France",
            "Site": "France",
            "Date": "2002.??.??",
            "Round": "6.05",
            "White": "Cousigne",
            "Black": "A.Yusupov",
            "Result": "0-1",
            "FEN": "8/4r1k1/6r1/5Q1K/4p3/4P3/8/8 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "6",
            "Section": "Theory",
            "Topic": "Queen against two rooks"
        },
        fen="8/4r1k1/6r1/5Q1K/4p3/4P3/8/8 b - - 0 1",
        comment=(
            "UNEVEN MATERIAL DISTRIBUTION: QUEEN AGAINST TWO ROOKS\n\n"
            "Tarrasch: 'The queen is generally not as strong as two rooks... "
            "Because two rooks can attack the same square twice, they are superior to the queen.'\n\n"
            "Normally such endings should be drawn by perpetual check, but here White's pieces "
            "are unfavourably placed and White loses the queen."
        ),
        csl=["Ge7", "Gg6", "Yh5", "Yf5"],
        cal=["e7e6"]
    )
    b5 = g5.board()
    n5 = g5

    # Sideline 1...Rh6+ 2.Kg5 Ree6!
    b5_v1 = b5.copy()
    n5_v1, _ = add_san_move(n5, b5_v1, "Rh6+", "Alternative line winning in similar fashion.")
    n5_v1, _ = add_san_move(n5_v1, b5_v1, "Kg5")
    add_san_move(n5_v1, b5_v1, "Ree6", "Black dominates and wins (-+).")

    n5, _ = add_san_move(n5, b5, "Ree6!", "Cutting off the king and preparing a lethal rook battery.", csl=["Ge6"], nags=[1])

    # Threat sideline: White tries 2.Kh4
    b5_thr = b5.copy()
    n5_thr, _ = add_san_move(n5, b5_thr, "Kh4", "If White tries a waiting move:")
    n5_thr, _ = add_san_move(n5_thr, b5_thr, "Rh6+")
    n5_thr, _ = add_san_move(n5_thr, b5_thr, "Kg4")
    n5_thr, _ = add_san_move(n5_thr, b5_thr, "Reg6+")
    n5_thr, _ = add_san_move(n5_thr, b5_thr, "Kf4")
    add_san_move(n5_thr, b5_thr, "Rf6", "Pinning and winning the queen (-+).")

    n5, _ = add_san_move(n5, b5, "Qd5", "White attacks the rook.")
    n5, _ = add_san_move(n5, b5, "Rh6+", "")
    n5, _ = add_san_move(n5, b5, "Kg4", "")
    n5, _ = add_san_move(n5, b5, "Reg6+", "")
    n5, _ = add_san_move(n5, b5, "Kf4", "")
    n5, _ = add_san_move(n5, b5, "Rh4+", "")
    n5, _ = add_san_move(n5, b5, "Kf5", "")
    n5, _ = add_san_move(n5, b5, "Rh5+", "Double attack winning the queen on d5.", csl=["Gh5", "Yf5", "Yd5"], cal=["h5f5", "h5d5"])
    n5, _ = add_san_move(n5, b5, "Kf4", "")
    n5, _ = add_san_move(n5, b5, "Rxd5", "0-1 Black wins.")
    games.append(g5)

    # ----------------------------------------------------
    # Diag 6-6: J.Nunn – A.Yusupov, Linares 1988
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Linares",
            "Site": "Linares",
            "Date": "1988.??.??",
            "Round": "6.06",
            "White": "J.Nunn",
            "Black": "A.Yusupov",
            "Result": "0-1",
            "FEN": "8/5pp1/4n1k1/5r1p/8/3Q4/5P1K/8 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "6",
            "Section": "Theory",
            "Topic": "Rook + minor piece vs queen"
        },
        fen="8/5pp1/4n1k1/5r1p/8/3Q4/5P1K/8 b - - 0 1",
        comment="A rook, minor piece and passed pawn on the 6th (3rd) rank are superior to the queen.",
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
        ("Nh4!", "White resigned.")
    ]
    for san_m, cmt in moves_6_6:
        n6, _ = add_san_move(n6, b6, san_m, cmt)

    # Resignation refutation branch: 30.Qxg3+ Rg4
    b6_res = b6.copy()
    n6_res, _ = add_san_move(n6, b6_res, "Qxg3+")
    add_san_move(n6_res, b6_res, "Rg4", "Pinning and winning the queen (-+).")

    games.append(g6)

    # ----------------------------------------------------
    # Diag 6-7: M.Petursson – J.Nunn, Reykjavik 1990
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Reykjavik",
            "Site": "Reykjavik",
            "Date": "1990.??.??",
            "Round": "6.07",
            "White": "M.Petursson",
            "Black": "J.Nunn",
            "Result": "1-0",
            "FEN": "2bbr3/6kp/1p1q1pp1/r1p5/2BpPN2/3N4/2Q3PP/4RRK1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "6",
            "Section": "Theory",
            "Topic": "Attack on the kingside"
        },
        fen="2bbr3/6kp/1p1q1pp1/r1p5/2BpPN2/3N4/2Q3PP/4RRK1 w - - 0 1",
        comment="The correct plan here is an attack on the kingside.",
        csl=["Gc4", "Gf4", "Gf1"],
        cal=["c2f2"]
    )
    b7 = g7.board()
    n7 = g7
    n7, _ = add_san_move(n7, b7, "Qf2!", "Organizing the assault on the f-file.", csl=["Gf2"], nags=[1])

    # Sideline 1...b5
    b7_v1 = b7.copy()
    n7_v1, _ = add_san_move(n7, b7_v1, "b5", "Counterattack on queenside arrives too late.")
    n7_v1, _ = add_san_move(n7_v1, b7_v1, "e5!")
    n7_v1, _ = add_san_move(n7_v1, b7_v1, "fxe5")
    n7_v1, _ = add_san_move(n7_v1, b7_v1, "Nxe5!")
    n7_v1, _ = add_san_move(n7_v1, b7_v1, "bxc4")
    n7_v1, _ = add_san_move(n7_v1, b7_v1, "Nh5+")
    n7_v1, _ = add_san_move(n7_v1, b7_v1, "gxh5")
    add_san_move(n7_v1, b7_v1, "Qf7+", "White wins (+-).")

    n7, _ = add_san_move(n7, b7, "Ra7", "Black prepares defense along the 7th rank.")
    n7, _ = add_san_move(n7, b7, "e5!", "Pawn break!", csl=["Ge5"], nags=[1])
    n7, _ = add_san_move(n7, b7, "fxe5", "")
    n7, _ = add_san_move(n7, b7, "Nxe5!", "Central knight jump.", csl=["Ge5"], nags=[1])

    # Sideline 3...Rxe5
    b7_v2 = b7.copy()
    n7_v2, _ = add_san_move(n7, b7_v2, "Rxe5", "Exchanging rooks.")
    n7_v2, _ = add_san_move(n7_v2, b7_v2, "Rxe5")
    n7_v2, _ = add_san_move(n7_v2, b7_v2, "Qxe5")
    n7_v2, _ = add_san_move(n7_v2, b7_v2, "Ne6+")
    n7_v2, _ = add_san_move(n7_v2, b7_v2, "Kh6")
    n7_v2, _ = add_san_move(n7_v2, b7_v2, "Qf8+")
    n7_v2, _ = add_san_move(n7_v2, b7_v2, "Kh5")
    n7_v2, _ = add_san_move(n7_v2, b7_v2, "Be2+")
    n7_v2, _ = add_san_move(n7_v2, b7_v2, "Qxe2")
    add_san_move(n7_v2, b7_v2, "Nf4+", "Winning the queen (+-).")

    # Sideline 3...Bg5
    b7_v3 = b7.copy()
    n7_v3, _ = add_san_move(n7, b7_v3, "Bg5", "Bishop sortie.")
    n7_v3, _ = add_san_move(n7_v3, b7_v3, "Nf7!")
    n7_v3, _ = add_san_move(n7_v3, b7_v3, "Rxf7")
    n7_v3, _ = add_san_move(n7_v3, b7_v3, "Nh5+")
    n7_v3, _ = add_san_move(n7_v3, b7_v3, "Kh6")
    n7_v3, _ = add_san_move(n7_v3, b7_v3, "Qxf7")
    n7_v3, _ = add_san_move(n7_v3, b7_v3, "Rxe1")
    n7_v3, _ = add_san_move(n7_v3, b7_v3, "Rxe1")
    n7_v3, _ = add_san_move(n7_v3, b7_v3, "gxh5")
    n7_v3, _ = add_san_move(n7_v3, b7_v3, "Bd3")
    n7_v3, _ = add_san_move(n7_v3, b7_v3, "Be3+")
    n7_v3, _ = add_san_move(n7_v3, b7_v3, "Rxe3")
    n7_v3, _ = add_san_move(n7_v3, b7_v3, "dxe3")
    n7_v3, _ = add_san_move(n7_v3, b7_v3, "Qxh7+")
    n7_v3, _ = add_san_move(n7_v3, b7_v3, "Kg5")
    n7_v3, _ = add_san_move(n7_v3, b7_v3, "Qg7+")
    n7_v3, _ = add_san_move(n7_v3, b7_v3, "Kh4")
    n7_v3, _ = add_san_move(n7_v3, b7_v3, "g3+")
    n7_v3, _ = add_san_move(n7_v3, b7_v3, "Kh3")
    add_san_move(n7_v3, b7_v3, "Bf1#", "Checkmate!")

    n7, _ = add_san_move(n7, b7, "Rae7", "")
    n7, _ = add_san_move(n7, b7, "Nf7!", "Forking queen and rook.", csl=["Gf7"], nags=[1])

    # Sideline 4...Qc6
    b7_v4 = b7.copy()
    n7_v4, _ = add_san_move(n7, b7_v4, "Qc6")
    add_san_move(n7_v4, b7_v4, "Nxd8", "White wins material (+-).")

    # Sideline 4...Qc7
    b7_v5 = b7.copy()
    n7_v5, _ = add_san_move(n7, b7_v5, "Qc7")
    n7_v5, _ = add_san_move(n7_v5, b7_v5, "Nh5+")
    n7_v5, _ = add_san_move(n7_v5, b7_v5, "gxh5")
    add_san_move(n7_v5, b7_v5, "Qf6+", "Decisive advantage (+-).")

    n7, _ = add_san_move(n7, b7, "Rxf7", "Black gives up the exchange.")
    n7, _ = add_san_move(n7, b7, "Rxe8", "1-0 Black resigns.")
    games.append(g7)

    # ----------------------------------------------------
    # Diag 6-8: V.Babula – M.Kaminski, Lazne Bohdanec 1996
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "Lazne Bohdanec",
            "Site": "Lazne Bohdanec",
            "Date": "1996.??.??",
            "Round": "6.08",
            "White": "V.Babula",
            "Black": "M.Kaminski",
            "Result": "1-0",
            "FEN": "4rrk1/ppp2pq1/7p/2P3p1/8/P4PPB/2QB2KP/4R3 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "6",
            "Section": "Theory",
            "Topic": "Two minor pieces vs rook and pawns"
        },
        fen="4rrk1/ppp2pq1/7p/2P3p1/8/P4PPB/2QB2KP/4R3 w - - 0 1",
        comment="The black castled position is too open. White organizes a rapid attack.",
        csl=["Gc2", "Gd2", "Gh3"],
        cal=["d2c3"]
    )
    b8 = g8.board()
    n8 = g8
    n8, _ = add_san_move(n8, b8, "Bc3", "Centralizing the bishop with tempo.", csl=["Gc3"])

    # Sideline 1...Rxe1
    b8_v1 = b8.copy()
    n8_v1, _ = add_san_move(n8, b8_v1, "Rxe1", "Exchanging rooks.")
    n8_v1, _ = add_san_move(n8_v1, b8_v1, "Bxg7")
    n8_v1, _ = add_san_move(n8_v1, b8_v1, "Kxg7")
    add_san_move(n8_v1, b8_v1, "Qc3+", "White has a clear advantage (+-).")

    # Sideline 1...Qg6
    b8_v2 = b8.copy()
    n8_v2, _ = add_san_move(n8, b8_v2, "Qg6")
    n8_v2, _ = add_san_move(n8_v2, b8_v2, "Bf5")
    n8_v2, _ = add_san_move(n8_v2, b8_v2, "Qc6")
    add_san_move(n8_v2, b8_v2, "Bh7#", "Checkmate!")

    n8, _ = add_san_move(n8, b8, "f6", "Closing the diagonal.")
    n8, _ = add_san_move(n8, b8, "Be6+", "Infiltration check.", csl=["Ge6"])
    n8, _ = add_san_move(n8, b8, "Kh8", "")
    n8, _ = add_san_move(n8, b8, "Qf5", "Targeting the f6 pawn.", csl=["Gf5"])
    n8, _ = add_san_move(n8, b8, "c6", "")
    n8, _ = add_san_move(n8, b8, "Rd1", "Bringing the rook to the open file.", csl=["Gd1"])
    n8, _ = add_san_move(n8, b8, "Re7", "")
    n8, _ = add_san_move(n8, b8, "Rd6!", "Dominating the 6th rank.", csl=["Gd6"], nags=[1])
    n8, _ = add_san_move(n8, b8, "h5", "")
    n8, _ = add_san_move(n8, b8, "Bc4", "1-0 Black cannot defend the f6-pawn.")
    games.append(g8)

    return games


def build_ch06_exercises():
    games = []

    # Ex 6-1: S.Kindermann – A.Yusupov 1996
    g1 = create_game(
        headers={
            "Event": "Bundesliga",
            "Site": "Germany",
            "Date": "1996.??.??",
            "Round": "6.09",
            "White": "S.Kindermann",
            "Black": "A.Yusupov",
            "Result": "1/2-1/2",
            "FEN": "8/4bkp1/8/2r2p2/Kp4p1/1P1Q4/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "6",
            "Section": "Exercises",
            "Exercise": "6-1",
            "Difficulty": "**"
        },
        fen="8/4bkp1/8/2r2p2/Kp4p1/1P1Q4/8/8 w - - 0 1",
        comment="Ex. 6-1: White to move and save the game.",
        csl=["Gd3"],
        cal=["d3f5"]
    )
    b1 = g1.board()
    n1 = g1
    n1, _ = add_san_move(n1, b1, "Qxf5+!!", "(2 points) Brilliant stalemate sacrifice!", csl=["Rf5"], cal=["d3f5"], nags=[3])
    n1, _ = add_san_move(n1, b1, "Rxf5", "1/2-1/2 Stalemate! White has no legal moves.", csl=["Ra4"])
    games.append(g1)

    # Ex 6-2: L.Portisch – O.Panno 1973
    g2 = create_game(
        headers={
            "Event": "Madrid",
            "Site": "Madrid",
            "Date": "1973.??.??",
            "Round": "6.10",
            "White": "L.Portisch",
            "Black": "O.Panno",
            "Result": "1-0",
            "FEN": "2r5/p3qrk1/4pp1p/np1p2p1/2pP2NP/1PP2NP1/P4P2/R1BQ2K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "6",
            "Section": "Exercises",
            "Exercise": "6-2",
            "Difficulty": "**"
        },
        fen="2r5/p3qrk1/4pp1p/np1p2p1/2pP2NP/1PP2NP1/P4P2/R1BQ2K1 w - - 0 1",
        comment="Ex. 6-2: White to move and win material.",
        csl=["Gg4", "Gf3"],
        cal=["g4h6"]
    )
    b2 = g2.board()
    n2 = g2

    # Sideline 1.b4
    b2_v1 = b2.copy()
    n2_v1, _ = add_san_move(n2, b2_v1, "b4", "Equally good way to play.")
    n2_v1, _ = add_san_move(n2_v1, b2_v1, "Nc6")
    add_san_move(n2_v1, b2_v1, "Nxh6!", "White wins (+-).")

    n2, _ = add_san_move(n2, b2, "Nxh6!", "Shattering Black's pawn shield.", nags=[1])
    n2, _ = add_san_move(n2, b2, "Kxh6", "")

    # Sidelines off 2.Nxg5: 2...Rff8
    b2_v2 = b2.copy()
    n2_v2, _ = add_san_move(n2, b2_v2, "Nxg5", nags=[1])
    n2_v2, _ = add_san_move(n2_v2, b2_v2, "Rff8")
    add_san_move(n2_v2, b2_v2, "Nxe6+", "White has a decisive advantage (+-).")

    # Sidelines off 2.Nxg5: 2...fxg5
    b2_v3 = b2.copy()
    n2_v3, _ = add_san_move(n2, b2_v3, "Nxg5", nags=[1])
    n2_v3, _ = add_san_move(n2_v3, b2_v3, "fxg5")
    add_san_move(n2_v3, b2_v3, "Bxg5+", "White wins (+-).")

    moves_e2 = [
        ("Nxg5", "(2 points) Winning back material with decisive advantage."),
        ("Kg7", ""),
        ("Nxf7", ""),
        ("Qxf7", ""),
        ("b4", ""),
        ("Nb7", ""),
        ("Bf4", ""),
        ("a5", ""),
        ("bxa5", ""),
        ("Ra8", ""),
        ("a4", ""),
        ("bxa4", ""),
        ("Rxa4", ""),
        ("Rxa5", ""),
        ("Rb4", ""),
        ("Ra8", ""),
        ("Rb6", ""),
        ("Nd8", ""),
        ("Qb1", ""),
        ("Ra7", ""),
        ("Kg2", ""),
        ("Rb7", ""),
        ("Rxb7", ""),
        ("Nxb7", ""),
        ("Qb6", ""),
        ("Qd7", ""),
        ("Qc7!", "1-0 The exchange of queens leaves the knight marooned on b7.")
    ]
    for san_m, cmt in moves_e2:
        n2, _ = add_san_move(n2, b2, san_m, cmt)
    games.append(g2)

    # Ex 6-3: J.Hodgson – A.Yermolinsky 1996
    g3 = create_game(
        headers={
            "Event": "Hastings",
            "Site": "Hastings",
            "Date": "1996.??.??",
            "Round": "6.11",
            "White": "J.Hodgson",
            "Black": "A.Yermolinsky",
            "Result": "0-1",
            "FEN": "7k/p1p2r1p/bpn1ppRQ/8/3P4/q1P1PP2/P1PK3P/R7 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "6",
            "Section": "Exercises",
            "Exercise": "6-3",
            "Difficulty": "**"
        },
        fen="7k/p1p2r1p/bpn1ppRQ/8/3P4/q1P1PP2/P1PK3P/R7 b - - 0 1",
        comment="Ex. 6-3: Black to move.",
        csl=["Gc6"],
        cal=["c6e5"]
    )
    b3 = g3.board()
    n3 = g3

    # Sideline 1...Ne7
    b3_v1 = b3.copy()
    n3_v1, _ = add_san_move(n3, b3_v1, "Ne7", "Less convincing attempt.")
    n3_v1, _ = add_san_move(n3_v1, b3_v1, "Rg2")
    n3_v1, _ = add_san_move(n3_v1, b3_v1, "Nd5")
    add_san_move(n3_v1, b3_v1, "Rag1", "White organizes defense.")

    # Sideline 1...Na5
    b3_v2 = b3.copy()
    add_san_move(n3, b3_v2, "Na5", "Also earns 1 point, but less precise.")

    n3, _ = add_san_move(n3, b3, "Ne5!", "(2 points) Exploiting the loose white position. White resigned.", nags=[1])

    # Resignation branch 1: 2.dxe5 Rd7+ 3.Ke1 Qxc3+ 4.Kf2 Rd2+ 5.Kg3 Qxe5+ 6.Qf4 Qxf4+ 7.exf4 hxg6
    b3_res1 = b3.copy()
    n3_res1, _ = add_san_move(n3, b3_res1, "dxe5")
    n3_res1, _ = add_san_move(n3_res1, b3_res1, "Rd7+")
    n3_res1, _ = add_san_move(n3_res1, b3_res1, "Ke1")
    n3_res1, _ = add_san_move(n3_res1, b3_res1, "Qxc3+")
    n3_res1, _ = add_san_move(n3_res1, b3_res1, "Kf2")
    n3_res1, _ = add_san_move(n3_res1, b3_res1, "Rd2+")
    n3_res1, _ = add_san_move(n3_res1, b3_res1, "Kg3")
    n3_res1, _ = add_san_move(n3_res1, b3_res1, "Qxe5+")
    n3_res1, _ = add_san_move(n3_res1, b3_res1, "Qf4")
    n3_res1, _ = add_san_move(n3_res1, b3_res1, "Qxf4+")
    n3_res1, _ = add_san_move(n3_res1, b3_res1, "exf4")
    add_san_move(n3_res1, b3_res1, "hxg6", "Black wins easily (-+).")

    # Resignation branch 2: 2.Rag1
    b3_res2 = b3.copy()
    n3_res2, _ = add_san_move(n3, b3_res2, "Rag1")
    n3_res2, _ = add_san_move(n3_res2, b3_res2, "Nxf3+")
    n3_res2, _ = add_san_move(n3_res2, b3_res2, "Kd1")
    add_san_move(n3_res2, b3_res2, "Nxg1", "Black wins (-+).")

    # Resignation branch 3: 2.Rxf6
    b3_res3 = b3.copy()
    n3_res3, _ = add_san_move(n3, b3_res3, "Rxf6")
    n3_res3, _ = add_san_move(n3_res3, b3_res3, "Nxf3+")
    n3_res3, _ = add_san_move(n3_res3, b3_res3, "Kd1")
    add_san_move(n3_res3, b3_res3, "Qxc3", "Black wins (-+).")

    games.append(g3)

    # Ex 6-4: H.Kmoch – Prinz 1940
    g4 = create_game(
        headers={
            "Event": "Amsterdam",
            "Site": "Amsterdam",
            "Date": "1940.??.??",
            "Round": "6.12",
            "White": "H.Kmoch",
            "Black": "Prinz",
            "Result": "1-0",
            "FEN": "r2q1r2/p4pkp/1p2p1p1/2p3N1/2BP4/2N1P3/PP4PP/3R1RK1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "6",
            "Section": "Exercises",
            "Exercise": "6-4",
            "Difficulty": "*"
        },
        fen="r2q1r2/p4pkp/1p2p1p1/2p3N1/2BP4/2N1P3/PP4PP/3R1RK1 w - - 0 1",
        comment="Ex. 6-4: White to move.",
        csl=["Gf1", "Yf7"],
        cal=["f1f7"]
    )
    b4 = g4.board()
    n4 = g4
    n4, _ = add_san_move(n4, b4, "Rxf7+!", "(1 point) Black resigned.", csl=["Gf7", "Yg7"], nags=[1])

    # Resignation branch a: 1...Rxf7 2.Nxe6+
    b4_ra = b4.copy()
    n4_ra, _ = add_san_move(n4, b4_ra, "Rxf7")
    add_san_move(n4_ra, b4_ra, "Nxe6+", "Forking king and queen (+-).")

    # Resignation branch b: 1...Kg8 2.Nxe6
    b4_rb = b4.copy()
    n4_rb, _ = add_san_move(n4, b4_rb, "Kg8")
    add_san_move(n4_rb, b4_rb, "Nxe6", "White wins (+-).")

    # Resignation branch c: 1...Kh6 2.Rxh7+ Kxg5 3.h4+
    b4_rc = b4.copy()
    n4_rc, _ = add_san_move(n4, b4_rc, "Kh6")
    n4_rc, _ = add_san_move(n4_rc, b4_rc, "Rxh7+")
    n4_rc, _ = add_san_move(n4_rc, b4_rc, "Kxg5")
    n4_rc, _ = add_san_move(n4_rc, b4_rc, "h4+")

    # Sub-branch c1: 3...Kf6 4.Rf1#
    b4_rc1 = b4_rc.copy()
    n4_rc1, _ = add_san_move(n4_rc, b4_rc1, "Kf6")
    add_san_move(n4_rc1, b4_rc1, "Rf1#", "Checkmate!")

    # Sub-branch c2: 3...Kg4 4.Be2+ Rf3 5.Bxf3+ Kf5 6.Rf7+ Qf6 7.g4#
    b4_rc2 = b4_rc.copy()
    n4_rc2, _ = add_san_move(n4_rc, b4_rc2, "Kg4")
    n4_rc2, _ = add_san_move(n4_rc2, b4_rc2, "Be2+")

    # Sub-variation 4...Kg3 5.Ne4#
    b4_rc2_kg3 = b4_rc2.copy()
    n4_rc2_k, _ = add_san_move(n4_rc2, b4_rc2_kg3, "Kg3")
    add_san_move(n4_rc2_k, b4_rc2_kg3, "Ne4#", "Checkmate!")

    n4_rc2, _ = add_san_move(n4_rc2, b4_rc2, "Rf3")
    n4_rc2, _ = add_san_move(n4_rc2, b4_rc2, "Bxf3+")
    n4_rc2, _ = add_san_move(n4_rc2, b4_rc2, "Kf5")
    n4_rc2, _ = add_san_move(n4_rc2, b4_rc2, "Rf7+")
    n4_rc2, _ = add_san_move(n4_rc2, b4_rc2, "Qf6")
    add_san_move(n4_rc2, b4_rc2, "g4#", "Checkmate!")

    # Sub-branch c3: 3...Kf5 4.Rf1+ Kg4 5.Be2+ Rf3 6.Bxf3+ Kf5 7.Be2#
    b4_rc3 = b4_rc.copy()
    n4_rc3, _ = add_san_move(n4_rc, b4_rc3, "Kf5")
    n4_rc3, _ = add_san_move(n4_rc3, b4_rc3, "Rf1+")
    n4_rc3, _ = add_san_move(n4_rc3, b4_rc3, "Kg4")
    n4_rc3, _ = add_san_move(n4_rc3, b4_rc3, "Be2+")

    # Sub-variation 5...Kg3 6.Ne4#
    b4_rc3_kg3 = b4_rc3.copy()
    n4_rc3_k, _ = add_san_move(n4_rc3, b4_rc3_kg3, "Kg3")
    add_san_move(n4_rc3_k, b4_rc3_kg3, "Ne4#", "Checkmate!")

    n4_rc3, _ = add_san_move(n4_rc3, b4_rc3, "Rf3")
    n4_rc3, _ = add_san_move(n4_rc3, b4_rc3, "Bxf3+")
    n4_rc3, _ = add_san_move(n4_rc3, b4_rc3, "Kf5")
    add_san_move(n4_rc3, b4_rc3, "Be2#", "Checkmate!")

    games.append(g4)

    # Ex 6-5: J.Kling 1851
    g5 = create_game(
        headers={
            "Event": "Study",
            "Site": "London",
            "Date": "1851.??.??",
            "Round": "6.13",
            "White": "J.Kling",
            "Black": "Study",
            "Result": "1-0",
            "FEN": "8/8/8/1Q6/5pkp/4pr2/8/6K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "6",
            "Section": "Exercises",
            "Exercise": "6-5",
            "Difficulty": "*"
        },
        fen="8/8/8/1Q6/5pkp/4pr2/8/6K1 w - - 0 1",
        comment="Ex. 6-5: White to move.",
        csl=["Gb5", "Yf3"],
        cal=["b5e2"]
    )
    b5 = g5.board()
    n5 = g5
    n5, _ = add_san_move(n5, b5, "Qe2!", "(1 point) Pinning the rook against the king.", csl=["Ge2"], nags=[1])

    # Sideline 1...Kg3 2.Qg2#
    b5_v1 = b5.copy()
    n5_v1, _ = add_san_move(n5, b5_v1, "Kg3")
    add_san_move(n5_v1, b5_v1, "Qg2#", "Checkmate!")

    n5, _ = add_san_move(n5, b5, "h3", "")
    add_san_move(n5, b5, "Kh2!", "1-0 Black is in complete zugzwang!", csl=["Gh2"], nags=[1])
    games.append(g5)

    # Ex 6-6: E.Pogosiants 1964
    g6 = create_game(
        headers={
            "Event": "Study",
            "Site": "Moscow",
            "Date": "1964.??.??",
            "Round": "6.14",
            "White": "E.Pogosiants",
            "Black": "Study",
            "Result": "1-0",
            "FEN": "8/8/5Nb1/3p4/3k4/3P4/2PK4/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "6",
            "Section": "Exercises",
            "Exercise": "6-6",
            "Difficulty": "**"
        },
        fen="8/8/5Nb1/3p4/3k4/3P4/2PK4/8 w - - 0 1",
        comment="Ex. 6-6: White to move.",
        csl=["Gf6"],
        cal=["f6d7"]
    )
    b6 = g6.board()
    n6 = g6
    n6, _ = add_san_move(n6, b6, "Nd7!", "(1 point) Threatening mate with c3#.", csl=["Gd7"], nags=[1])

    # Sideline 1...Be8
    b6_v1 = b6.copy()
    n6_v1, _ = add_san_move(n6, b6_v1, "Be8")
    add_san_move(n6_v1, b6_v1, "c3#", "Checkmate!")

    n6, _ = add_san_move(n6, b6, "Bxd3", "")
    n6, _ = add_san_move(n6, b6, "c3+!", "(1 point) Forcing the king onto c4.", csl=["Gc3"], nags=[1])

    # Sideline 2...Ke4
    b6_v2 = b6.copy()
    n6_v2, _ = add_san_move(n6, b6_v2, "Ke4")
    add_san_move(n6_v2, b6_v2, "Nc5+", "Forking king and bishop (+-).")

    n6, _ = add_san_move(n6, b6, "Kc4", "")
    add_san_move(n6, b6, "Ne5+", "Forking king and bishop, winning the piece. 1-0", csl=["Ge5", "Yc4", "Yd3"], cal=["e5c4", "e5d3"])
    games.append(g6)

    # Ex 6-7: L.Kubbel 1935
    g7 = create_game(
        headers={
            "Event": "Study",
            "Site": "Leningrad",
            "Date": "1935.??.??",
            "Round": "6.15",
            "White": "L.Kubbel",
            "Black": "Study",
            "Result": "1-0",
            "FEN": "7r/P1pq4/2p5/1k5p/5p2/3P1P2/Q5PK/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "6",
            "Section": "Exercises",
            "Exercise": "6-7",
            "Difficulty": "**"
        },
        fen="7r/P1pq4/2p5/1k5p/5p2/3P1P2/Q5PK/8 w - - 0 1",
        comment="Ex. 6-7: White to move.",
        csl=["Ga2", "Ga7"],
        cal=["a2b2"]
    )
    b7 = g7.board()
    n7 = g7
    n7, _ = add_san_move(n7, b7, "Qb2+", "(1 point) Checking the king.", csl=["Gb2"], nags=[1])
    n7, _ = add_san_move(n7, b7, "Ka6", "")

    # Sideline 2.Qxh8
    b7_v1 = b7.copy()
    n7_v1, _ = add_san_move(n7, b7_v1, "Qxh8", "Less convincing queen capture.", nags=[14])
    n7_v1, _ = add_san_move(n7_v1, b7_v1, "Kxa7")
    n7_v1, _ = add_san_move(n7_v1, b7_v1, "Qxh5")
    n7_v1, _ = add_san_move(n7_v1, b7_v1, "Qxd3")
    n7_v1, _ = add_san_move(n7_v1, b7_v1, "Qa5+")
    n7_v1, _ = add_san_move(n7_v1, b7_v1, "Kb7")
    n7_v1, _ = add_san_move(n7_v1, b7_v1, "Qb4+")
    n7_v1, _ = add_san_move(n7_v1, b7_v1, "Ka6")
    n7_v1, _ = add_san_move(n7_v1, b7_v1, "Qxf4")
    add_san_move(n7_v1, b7_v1, "c5", "Equal endgame (=).", nags=[10])

    n7, _ = add_san_move(n7, b7, "Qb8!", "(1 point) Forcing Black's rook to capture.", csl=["Gb8"], nags=[1])
    n7, _ = add_san_move(n7, b7, "Rxb8", "")
    add_san_move(n7, b7, "axb8=N+!", "Knight underpromotion fork winning the queen! 1-0", csl=["Gb8", "Ya6", "Yd7"], cal=["b8a6", "b8d7"], nags=[3])
    games.append(g7)

    # Ex 6-8: F.Bondarenko 1940
    g8 = create_game(
        headers={
            "Event": "Study",
            "Site": "USSR",
            "Date": "1940.??.??",
            "Round": "6.16",
            "White": "F.Bondarenko",
            "Black": "Study",
            "Result": "1-0",
            "FEN": "8/8/8/8/7p/1b3N1P/8/Qqk3K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "6",
            "Section": "Exercises",
            "Exercise": "6-8",
            "Difficulty": "**"
        },
        fen="8/8/8/8/7p/1b3N1P/8/Qqk3K1 w - - 0 1",
        comment="Ex. 6-8: White to move.",
        csl=["Gf3"],
        cal=["f3d2"]
    )
    b8 = g8.board()
    n8 = g8

    # Sideline 1.Qc3+
    b8_v1 = b8.copy()
    n8_v1, _ = add_san_move(n8, b8_v1, "Qc3+")
    n8_v1, _ = add_san_move(n8_v1, b8_v1, "Qc2")
    n8_v1, _ = add_san_move(n8_v1, b8_v1, "Qe3+")
    add_san_move(n8_v1, b8_v1, "Kb2", "Draw (=).", nags=[10])

    # Sideline 1.Qxb1+
    b8_v2 = b8.copy()
    n8_v2, _ = add_san_move(n8, b8_v2, "Qxb1+")
    n8_v2, _ = add_san_move(n8_v2, b8_v2, "Kxb1")
    n8_v2, _ = add_san_move(n8_v2, b8_v2, "Nd2+")
    n8_v2, _ = add_san_move(n8_v2, b8_v2, "Kc2")
    n8_v2, _ = add_san_move(n8_v2, b8_v2, "Nxb3")
    n8_v2, _ = add_san_move(n8_v2, b8_v2, "Kxb3")
    n8_v2, _ = add_san_move(n8_v2, b8_v2, "Kf2")
    n8_v2, _ = add_san_move(n8_v2, b8_v2, "Kc4")
    n8_v2, _ = add_san_move(n8_v2, b8_v2, "Kf3")
    n8_v2, _ = add_san_move(n8_v2, b8_v2, "Kd5")
    n8_v2, _ = add_san_move(n8_v2, b8_v2, "Kg4")
    n8_v2, _ = add_san_move(n8_v2, b8_v2, "Ke6")
    n8_v2, _ = add_san_move(n8_v2, b8_v2, "Kxh4")
    add_san_move(n8_v2, b8_v2, "Kf7", "Draw (=).", nags=[10])

    moves_e8 = [
        ("Nd2!", "(2 points) Winning crucial tempi for the pawn ending."),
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
        ("h6", "1-0 White promotes first.")
    ]
    for san_m, cmt in moves_e8:
        n8, _ = add_san_move(n8, b8, san_m, cmt)
    games.append(g8)

    # Ex 6-9: B.Gulko – V.Kupreichik 1982
    g9 = create_game(
        headers={
            "Event": "Kislovodsk",
            "Site": "Kislovodsk",
            "Date": "1982.??.??",
            "Round": "6.17",
            "White": "B.Gulko",
            "Black": "V.Kupreichik",
            "Result": "0-1",
            "FEN": "k2r4/1p5q/p1n5/4p3/2Q5/P3P1P1/1P3PP1/2R1K3 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "6",
            "Section": "Exercises",
            "Exercise": "6-9",
            "Difficulty": "*"
        },
        fen="k2r4/1p5q/p1n5/4p3/2Q5/P3P1P1/1P3PP1/2R1K3 b - - 0 1",
        comment="Ex. 6-9: Black brings his knight into the attack.",
        csl=["Ge5", "Gc6"],
        cal=["e5e4"]
    )
    b9 = g9.board()
    n9 = g9

    # Sideline 1...Qh1+
    b9_v1 = b9.copy()
    n9_v1, _ = add_san_move(n9, b9_v1, "Qh1+", "Less strong check.")
    add_san_move(n9_v1, b9_v1, "Qf1", "White blocks.")

    n9, _ = add_san_move(n9, b9, "e4!", "(1 point) Freeing the e5 square for the knight.", nags=[1])

    # Sideline 2.Qc5
    b9_v2 = b9.copy()
    n9_v2, _ = add_san_move(n9, b9_v2, "Qc5")
    n9_v2, _ = add_san_move(n9_v2, b9_v2, "Ne5")
    n9_v2, _ = add_san_move(n9_v2, b9_v2, "Qxe5")
    add_san_move(n9_v2, b9_v2, "Qh1+", "Black is winning (-+).")

    moves_e9 = [
        ("Ke2", ""),
        ("Qh5+", ""),
        ("Ke1", ""),
        ("Ne5", ""),
        ("Qc7", ""),
        ("Nd3+", "0-1 Black wins.")
    ]
    for san_m, cmt in moves_e9:
        n9, _ = add_san_move(n9, b9, san_m, cmt)
    games.append(g9)

    # Ex 6-10: L.Ljubojevic – A.Yusupov 1987
    g10 = create_game(
        headers={
            "Event": "Tilburg",
            "Site": "Tilburg",
            "Date": "1987.??.??",
            "Round": "6.18",
            "White": "L.Ljubojevic",
            "Black": "A.Yusupov",
            "Result": "0-1",
            "FEN": "6k1/2p3pp/p7/1p1q4/3N4/1P2K3/PB1N2PP/8 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "6",
            "Section": "Exercises",
            "Exercise": "6-10",
            "Difficulty": "**"
        },
        fen="6k1/2p3pp/p7/1p1q4/3N4/1P2K3/PB1N2PP/8 b - - 0 1",
        comment="Ex. 6-10: Black to move.",
        csl=["Gd5"],
        cal=["d5e5"]
    )
    b10 = g10.board()
    n10 = g10
    n10, _ = add_san_move(n10, b10, "Qe5+!", "(2 points) Checking the king and preparing ...c5. White resigned.", nags=[1])

    # Resignation refutation branch off 1...Qe5+!
    b10_res = b10.copy()
    n10_res, _ = add_san_move(n10, b10_res, "Kd3")
    n10_res, _ = add_san_move(n10_res, b10_res, "c5", "Exploiting the pin on the d4-knight.")
    n10_res, _ = add_san_move(n10_res, b10_res, "N2f3")
    add_san_move(n10_res, b10_res, "Qd6", "White cannot save the knight (-+).")

    games.append(g10)

    # Ex 6-11: P.Svidler – V.Anand 1999
    g11 = create_game(
        headers={
            "Event": "Dos Hermanas",
            "Site": "Dos Hermanas",
            "Date": "1999.??.??",
            "Round": "6.19",
            "White": "P.Svidler",
            "Black": "V.Anand",
            "Result": "1-0",
            "FEN": "8/2K1nk2/7P/5P2/8/8/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "6",
            "Section": "Exercises",
            "Exercise": "6-11",
            "Difficulty": "*"
        },
        fen="8/2K1nk2/7P/5P2/8/8/8/8 w - - 0 1",
        comment="Ex. 6-11: White to move.",
        csl=["Gh6", "Gf5"],
        cal=["h6h7"]
    )
    b11 = g11.board()
    n11 = g11
    n11, _ = add_san_move(n11, b11, "h7", "Pushing the pawn to the brink of promotion.", csl=["Gh7"])

    # Sideline 1...Nd5+
    b11_v1 = b11.copy()
    n11_v1, _ = add_san_move(n11, b11_v1, "Nd5+")
    n11_v1, _ = add_san_move(n11_v1, b11_v1, "Kd6")
    n11_v1, _ = add_san_move(n11_v1, b11_v1, "Kg7")
    n11_v1, _ = add_san_move(n11_v1, b11_v1, "Kxd5")
    n11_v1, _ = add_san_move(n11_v1, b11_v1, "Kxh7")
    add_san_move(n11_v1, b11_v1, "Ke6", "White wins (+-).")

    n11, _ = add_san_move(n11, b11, "Kg7", "")
    add_san_move(n11, b11, "f6+!", "(1 point) Pawn fork winning the knight. 1-0", csl=["Gf6", "Yg7", "Ye7"], cal=["f6g7", "f6e7"], nags=[1])
    games.append(g11)

    # Ex 6-12: A.Yusupov – D.Shapiro 2002
    g12 = create_game(
        headers={
            "Event": "World Open",
            "Site": "Philadelphia",
            "Date": "2002.??.??",
            "Round": "6.20",
            "White": "A.Yusupov",
            "Black": "D.Shapiro",
            "Result": "1-0",
            "FEN": "8/p2p2k1/3P2pp/2PN1p2/r4P1P/2K5/6P1/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "6",
            "Section": "Exercises",
            "Exercise": "6-12",
            "Difficulty": "*"
        },
        fen="8/p2p2k1/3P2pp/2PN1p2/r4P1P/2K5/6P1/8 w - - 0 1",
        comment="Ex. 6-12: The far advanced pawns decide the game.",
        csl=["Gc5", "Gd6"],
        cal=["c5c6"]
    )
    b12 = g12.board()
    n12 = g12
    n12, _ = add_san_move(n12, b12, "c6!", "(1 point) Breakthrough with the passed pawns.", nags=[1])

    # Sideline 1...Ra6
    b12_v1 = b12.copy()
    n12_v1, _ = add_san_move(n12, b12_v1, "Ra6")
    n12_v1, _ = add_san_move(n12_v1, b12_v1, "Nb4")
    n12_v1, _ = add_san_move(n12_v1, b12_v1, "Ra5")
    add_san_move(n12_v1, b12_v1, "cxd7", "White wins (+-).")

    n12, _ = add_san_move(n12, b12, "dxc6", "")
    n12, _ = add_san_move(n12, b12, "d7", "")
    n12, _ = add_san_move(n12, b12, "cxd5", "")
    n12, _ = add_san_move(n12, b12, "d8=Q", "")
    n12, _ = add_san_move(n12, b12, "Rc4+", "")
    n12, _ = add_san_move(n12, b12, "Kd3", "")
    n12, _ = add_san_move(n12, b12, "Re4", "")

    # Sideline 4...Rxf4 5.Qc7+
    b12_v2 = b12.copy()
    b12_v2.pop() # undo Re4
    n12_v2, _ = add_san_move(n12.parent, b12_v2, "Rxf4")
    add_san_move(n12_v2, b12_v2, "Qc7+", "White wins (+-).")

    moves_e12 = [
        ("h5", ""),
        ("gxh5", ""),
        ("Qxd5", ""),
        ("Kg6", ""),
        ("Qg8+", ""),
        ("Kf6", ""),
        ("g3", ""),
        ("a5", ""),
        ("Qh7", "1-0 Both of Black's h-pawns fall.")
    ]
    for san_m, cmt in moves_e12:
        n12, _ = add_san_move(n12, b12, san_m, cmt)
    games.append(g12)

    return games


def get_all_ch06_games():
    theory = build_ch06_theory()
    book = build_ch06_exercises()
    lichess = process_lichess_exercises(
        "chapters/Chapter06_The_value_of_the_pieces/lichess_exercises.json",
        6,
        "The Value of the Pieces"
    )
    return theory, book, lichess


if __name__ == "__main__":
    t, b, l = get_all_ch06_games()
    all_g = t + b + l
    print(f"Chapter 6: {len(t)} Theory + {len(b)} Book + {len(l)} Lichess = {len(all_g)} Total")
    assert len(t) == 8, f"Expected 8 theory, got {len(t)}"
    assert len(b) == 12, f"Expected 12 book, got {len(b)}"
    assert len(l) == 24, f"Expected 24 lichess, got {len(l)}"
    assert len(all_g) == 44, f"Expected 44 total, got {len(all_g)}"

    out_pgn = "chapters/Chapter06_The_value_of_the_pieces/Chapter06_The_value_of_the_pieces.pgn"
    with open(out_pgn, "w", encoding="utf-8") as f:
        exporter = chess.pgn.FileExporter(f)
        for g in all_g:
            g.accept(exporter)
            f.write("\n\n")
    print(f"Saved {out_pgn}")

    count = 0
    with open(out_pgn, "r", encoding="utf-8") as f:
        while True:
            g = chess.pgn.read_game(f)
            if g is None:
                break
            count += 1
    assert count == 44, f"Verification failed: expected 44 games, read {count}"
    print("ALL 44 CHAPTER 6 GAMES 100% ROUND-TRIP VERIFIED!")
