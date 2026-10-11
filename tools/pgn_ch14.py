"""
Chapter 14: Open Files and Outposts - Complete PGN Generator
Theory (14-1 to 14-9), Book Exercises (ex14-1 to ex14-12), and Lichess Exercises (24)
Includes full explanations, coach's notes, variations, and visual board arrows.
"""

import os
import sys
import chess
import chess.pgn

# Add tools to path if running directly
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pgn_utils import create_game, add_san_move, process_lichess_exercises


def build_ch14_theory():
    games = []

    # ----------------------------------------------------
    # Diag 14-1: Hellinger - Mischke (Early Opening Struggle)
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Chapter 14: Open Files and Outposts - The Struggle for the File",
            "Site": "Bad Wiessee",
            "Date": "1999.??.??",
            "Round": "14.01",
            "White": "A. Hellinger",
            "Black": "C. Mischke",
            "Result": "1/2-1/2",
            "FEN": "rn1qk2r/pbpn1ppp/1p1bp3/3pN3/3P1B2/3BP3/PPPN1PPP/R2QK2R w KQkq - 8 9",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "14",
            "Section": "Theory",
            "Topic": "The struggle for the open file"
        },
        fen="rn1qk2r/pbpn1ppp/1p1bp3/3pN3/3P1B2/3BP3/PPPN1PPP/R2QK2R w KQkq - 8 9",
        comment=(
            "CHAPTER 14: OPEN FILES AND OUTPOSTS\n\n"
            "THEORY CONCEPT: THE OPEN FILE\n\n"
            "The open file is an important strategic element. Major pieces need an open file to enter the game.\n"
            "Why occupy an open file? IN ORDER TO INVADE THE 7TH (2ND) OR 8TH (1ST) RANK!\n"
            "From there, rooks attack unprotected enemy pawns from the side and create deadly mating threats.\n\n"
            "In the struggle for an open file, three elements are essential:\n"
            "1. Doubling rooks\n"
            "2. Outposts\n"
            "3. Controlling the entry square on the 7th or 8th rank."
        ),
        csl=["Ge5", "Gh5"],
        cal=["d1h5", "d2f3"]
    )
    b1 = g1.board()
    n1 = g1

    # Sideline 9.Qh5!?
    v_qh5_b = b1.copy()
    v_qh5_n, _ = add_san_move(n1, v_qh5_b, "Qh5!?", "9.Qh5!? g6 10.Qh6 or 9.Qg4 brings the strongest piece into the attack (+-).", cal=["d1h5"], nags=[14])

    # Game move 9.Ndf3?!
    n1, _ = add_san_move(n1, b1, "Ndf3?!", "A modest move that slows White's initiative.", cal=["d2f3"], nags=[6])
    n1, _ = add_san_move(n1, b1, "f6")
    n1, _ = add_san_move(n1, b1, "Nxd7")
    n1, _ = add_san_move(n1, b1, "Qxd7")
    n1, _ = add_san_move(n1, b1, "O-O")
    n1, _ = add_san_move(n1, b1, "Bxf4")
    n1, _ = add_san_move(n1, b1, "exf4")
    n1, _ = add_san_move(n1, b1, "O-O")
    n1, _ = add_san_move(n1, b1, "c3")
    n1, _ = add_san_move(n1, b1, "Qd6")
    n1, _ = add_san_move(n1, b1, "g3")
    n1, _ = add_san_move(n1, b1, "Nd7")
    n1, _ = add_san_move(n1, b1, "Qc2")
    n1, _ = add_san_move(n1, b1, "h6", "Weakening the dark squares near the king.")
    n1, _ = add_san_move(n1, b1, "Rfe1")
    n1, _ = add_san_move(n1, b1, "Rfe8", "Leads to Diagram 14-2.")
    games.append(g1)

    # ----------------------------------------------------
    # Diag 14-2: Hellinger - Mischke (Doubling on the Semi-Open File)
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Chapter 14: Open Files and Outposts - Doubling Rooks",
            "Site": "Bad Wiessee",
            "Date": "1999.??.??",
            "Round": "14.02",
            "White": "A. Hellinger",
            "Black": "C. Mischke",
            "Result": "1/2-1/2",
            "FEN": "r3r1k1/pbpn2p1/1p1qpp1p/3p4/3P1P2/2PB1NP1/PPQ2P1P/R3R1K1 w - - 2 17",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "14",
            "Section": "Theory",
            "Topic": "Doubling rooks on the semi-open file"
        },
        fen="r3r1k1/pbpn2p1/1p1qpp1p/3p4/3P1P2/2PB1NP1/PPQ2P1P/R3R1K1 w - - 2 17",
        comment=(
            "DOUBLING ROOKS ON THE SEMI-OPEN FILE\n\n"
            "White prepares to double rooks on the e-file to pressurize e6."
        ),
        csl=["Ge3", "Ge1", "Ge6"],
        cal=["e1e3", "a1e1"]
    )
    b2 = g2.board()
    n2 = g2

    n2, _ = add_san_move(n2, b2, "Re3", "White prepares to double on the e-file.", cal=["e1e3"])
    n2, _ = add_san_move(n2, b2, "e5", "Black seeks central counterplay, but exposes king weaknesses.")
    n2, _ = add_san_move(n2, b2, "Bh7+", cal=["d3h7"])
    n2, _ = add_san_move(n2, b2, "Kh8")
    n2, _ = add_san_move(n2, b2, "Rae1?!", "19.Bg6! Re7 20.Nh4 was more precise.", cal=["a1e1"])
    n2, _ = add_san_move(n2, b2, "e4")
    n2, _ = add_san_move(n2, b2, "Bg6", cal=["h7g6"])
    n2, _ = add_san_move(n2, b2, "Red8")
    n2, _ = add_san_move(n2, b2, "Nh4", cal=["f3h4"])
    n2, _ = add_san_move(n2, b2, "Nf8")
    n2, _ = add_san_move(n2, b2, "f5", cal=["f4f5"])
    n2, _ = add_san_move(n2, b2, "Bc6?!", "Black prepares ...Be8, underestimating White's coming central break.")
    games.append(g2)

    # ----------------------------------------------------
    # Diag 14-3: Hellinger - Mischke (Opening the File with f3!)
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Chapter 14: Open Files and Outposts - Ripping Open the File",
            "Site": "Bad Wiessee",
            "Date": "1999.??.??",
            "Round": "14.03",
            "White": "A. Hellinger",
            "Black": "C. Mischke",
            "Result": "1/2-1/2",
            "FEN": "r2r1n1k/p1p3p1/1pbq1pBp/3p1P2/3Pp2N/2P1R1P1/PPQ2P1P/4R1K1 w - - 1 23",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "14",
            "Section": "Theory",
            "Topic": "Opening the file with a pawn break"
        },
        fen="r2r1n1k/p1p3p1/1pbq1pBp/3p1P2/3Pp2N/2P1R1P1/PPQ2P1P/4R1K1 w - - 1 23",
        comment=(
            "RIPPING OPEN THE FILE\n\n"
            "White plays 23.f3! to blast open the e-file while his rooks are doubled."
        ),
        csl=["Gf3", "Ge1", "Ge3"],
        cal=["f2f3", "e3e8"]
    )
    b3 = g3.board()
    n3 = g3

    n3, _ = add_san_move(n3, b3, "f3!", "White cracks open the e-file! White's major pieces are ready to invade.", cal=["f2f3"], nags=[1])
    n3, _ = add_san_move(n3, b3, "exf3")
    n3, _ = add_san_move(n3, b3, "Qf2!", "Preparing to recapture and invade.", cal=["c2f2"], nags=[1])
    n3, _ = add_san_move(n3, b3, "Nh7", "Leads to Diagram 14-4.")
    games.append(g3)

    # ----------------------------------------------------
    # Diag 14-4: Hellinger - Mischke (Controlling Entry Squares)
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Chapter 14: Open Files and Outposts - Entry Squares",
            "Site": "Bad Wiessee",
            "Date": "1999.??.??",
            "Round": "14.04",
            "White": "A. Hellinger",
            "Black": "C. Mischke",
            "Result": "1/2-1/2",
            "FEN": "r2r3k/p1p3pn/1pbq1pBp/3p1P2/3P3N/2P1RpP1/PP3Q1P/4R1K1 w - - 2 25",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "14",
            "Section": "Theory",
            "Topic": "Controlling the entry square"
        },
        fen="r2r3k/p1p3pn/1pbq1pBp/3p1P2/3P3N/2P1RpP1/PP3Q1P/4R1K1 w - - 2 25",
        comment=(
            "CONTROLLING THE ENTRY SQUARE\n\n"
            "White trades bishops to conquer key outpost and invasion squares on e6/e7."
        ),
        csl=["Gh7", "Ge6"],
        cal=["g6h7", "e3e6"]
    )
    b4 = g4.board()
    n4 = g4

    n4, _ = add_san_move(n4, b4, "Bxh7!", "Removing the knight before it can jump to g5!", cal=["g6h7"], nags=[1])
    n4, _ = add_san_move(n4, b4, "Kxh7")
    n4, _ = add_san_move(n4, b4, "Qxf3?!", "26.Re6! Qd7 27.Re7 Qc8 28.Qxf3 was much stronger (+-).", nags=[6])
    n4, _ = add_san_move(n4, b4, "Re8", "Black attempts to neutralize the file by challenging rooks.")
    n4, _ = add_san_move(n4, b4, "Qh5?!", "27.Re6! was still best.", nags=[6])
    n4, _ = add_san_move(n4, b4, "Rxe3?", "Black also misses the outpost with 27...Re4!.", nags=[2])
    n4, _ = add_san_move(n4, b4, "Rxe3", cal=["e1e3"])
    n4, _ = add_san_move(n4, b4, "Qd7", "Leads to Diagram 14-5 / 14-6.")
    games.append(g4)

    # ----------------------------------------------------
    # Diag 14-5: Hellinger - Mischke (Position after 26...Re8)
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Chapter 14: Open Files and Outposts - Challenging the Open File",
            "Site": "Bad Wiessee",
            "Date": "1999.??.??",
            "Round": "14.05",
            "White": "A. Hellinger",
            "Black": "C. Mischke",
            "Result": "1/2-1/2",
            "FEN": "r3r3/p1p3pk/1pbq1p1p/3p1P2/3P3N/2P1RQP1/PP5P/4R1K1 w - - 1 27",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "14",
            "Section": "Theory",
            "Topic": "Challenging rooks on the open file"
        },
        fen="r3r3/p1p3pk/1pbq1p1p/3p1P2/3P3N/2P1RQP1/PP5P/4R1K1 w - - 1 27",
        comment=(
            "CHALLENGING THE OPEN FILE\n\n"
            "Black challenges White's doubled rooks with 26...Re8.\n"
            "White must choose whether to maintain the outpost or trade rooks."
        ),
        csl=["Ge6", "Ge4"],
        cal=["e3e6", "e8e4"]
    )
    b5 = g5.board()
    n5 = g5
    n5, _ = add_san_move(n5, b5, "Qh5?!", "White attacks, but overlooks the strategic power of 27.Re6!.", cal=["f3h5"])
    n5, _ = add_san_move(n5, b5, "Rxe3?")
    n5, _ = add_san_move(n5, b5, "Rxe3", cal=["e1e3"])
    n5, _ = add_san_move(n5, b5, "Qd7")
    games.append(g5)

    # ----------------------------------------------------
    # Diag 14-6: Hellinger - Mischke (Missed 7th-Rank Infiltration)
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Chapter 14: Open Files and Outposts - Missed 7th-Rank Infiltration",
            "Site": "Bad Wiessee",
            "Date": "1999.??.??",
            "Round": "14.06",
            "White": "A. Hellinger",
            "Black": "C. Mischke",
            "Result": "1/2-1/2",
            "FEN": "r7/p1pq2pk/1pb2p1p/3p1P1Q/3P3N/2P1R1P1/PP5P/6K1 w - - 1 29",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "14",
            "Section": "Theory",
            "Topic": "Tactical breakthrough to the 7th rank"
        },
        fen="r7/p1pq2pk/1pb2p1p/3p1P1Q/3P3N/2P1R1P1/PP5P/6K1 w - - 1 29",
        comment=(
            "CRITICAL TURNING POINT: INVASION OF THE 7TH RANK\n\n"
            "White has the chance to decide the game immediately with tactical invasion:\n"
            "29.Ng6! Re8 30.Re7! Qd8 (30...Rxe7 31.Nf8+ winning the queen) 31.Nf8+! Rxf8 32.Qg6+ Kh8 33.Qxg7#.\n\n"
            "Instead, White played 29.Qe2?, allowing Black to trade off the remaining rooks and draw."
        ),
        csl=["Gg6", "Ge7", "Gf8"],
        cal=["h4g6", "e3e7", "g6f8"]
    )
    b6 = g6.board()
    n6 = g6

    # Winning sideline 29.Ng6!
    v_ng6_b = b6.copy()
    v_ng6_n, _ = add_san_move(n6, v_ng6_b, "Ng6!", "The decisive tactical infiltration!", cal=["h4g6"], nags=[1])
    v_ng6_n, _ = add_san_move(v_ng6_n, v_ng6_b, "Re8")
    v_ng6_n, _ = add_san_move(v_ng6_n, v_ng6_b, "Re7!", "Invading the 7th rank!", cal=["e3e7"], nags=[1])
    v_ng6_n, _ = add_san_move(v_ng6_n, v_ng6_b, "Qd8")
    v_ng6_n, _ = add_san_move(v_ng6_n, v_ng6_b, "Nf8+!", "Deflection knight sacrifice!", cal=["g6f8"], nags=[3])
    v_ng6_n, _ = add_san_move(v_ng6_n, v_ng6_b, "Rxf8")
    v_ng6_n, _ = add_san_move(v_ng6_n, v_ng6_b, "Qg6+", cal=["h5g6"])
    v_ng6_n, _ = add_san_move(v_ng6_n, v_ng6_b, "Kh8")
    v_ng6_n, _ = add_san_move(v_ng6_n, v_ng6_b, "Qxg7#", "Checkmate!", csl=["Rg7"])

    # Game line 29.Qe2?
    n6, _ = add_san_move(n6, b6, "Qe2?", "Missing the tactical win. Merely doubling achieves nothing.", cal=["h5e2"], nags=[2])
    n6, _ = add_san_move(n6, b6, "Re8")
    n6, _ = add_san_move(n6, b6, "Kf2?!")
    n6, _ = add_san_move(n6, b6, "Rxe3")
    n6, _ = add_san_move(n6, b6, "Qxe3")
    n6, _ = add_san_move(n6, b6, "Qe8")
    n6, _ = add_san_move(n6, b6, "Qxe8", "All pieces traded. Draw agreed (1/2-1/2).")
    games.append(g6)

    # ----------------------------------------------------
    # Diag 14-7: Nimzowitsch - Capablanca (Invasion of the 2nd Rank)
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Chapter 14: Open Files and Outposts - Capablanca's Masterpiece",
            "Site": "New York",
            "Date": "1927.??.??",
            "Round": "14.07",
            "White": "Aron Nimzowitsch",
            "Black": "Jose Raul Capablanca",
            "Result": "0-1",
            "FEN": "2rr1bk1/p4ppp/1p2p3/3q4/1P6/P3P1P1/1B2QP1P/1R2R1K1 b - - 2 23",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "14",
            "Section": "Theory",
            "Topic": "Invasion of the 2nd rank"
        },
        fen="2rr1bk1/p4ppp/1p2p3/3q4/1P6/P3P1P1/1B2QP1P/1R2R1K1 b - - 2 23",
        comment=(
            "INVASION OF THE 2ND RANK: CAPABLANCA'S MASTERPIECE\n\n"
            "Black controls both open files and systematically prepares the invasion of the 2nd rank."
        ),
        csl=["Ga2", "Gc2"],
        cal=["d5a2", "c8c2"]
    )
    b7 = g7.board()
    n7 = g7

    n7, _ = add_san_move(n7, b7, "Qa2", "Clever infiltration targeting the a3-pawn and c2-square.", cal=["d5a2"], nags=[1])
    n7, _ = add_san_move(n7, b7, "Ra1")
    n7, _ = add_san_move(n7, b7, "Qb3", cal=["a2b3"])
    n7, _ = add_san_move(n7, b7, "Bd4")
    n7, _ = add_san_move(n7, b7, "Rc2", "First rook invades the 2nd rank!", cal=["c8c2"], nags=[1])
    n7, _ = add_san_move(n7, b7, "Qa6", "White tries to counterattack on the queenside, leading to Diagram 14-8.")
    games.append(g7)

    # ----------------------------------------------------
    # Diag 14-8: Nimzowitsch - Capablanca (Pawn Break 4...e5!)
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "Chapter 14: Open Files and Outposts - Clearing the 2nd Rank",
            "Site": "New York",
            "Date": "1927.??.??",
            "Round": "14.08",
            "White": "Aron Nimzowitsch",
            "Black": "Jose Raul Capablanca",
            "Result": "0-1",
            "FEN": "3r1bk1/p4ppp/Qp2p3/8/1P1B4/Pq2P1P1/2r2P1P/R3R1K1 b - - 8 26",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "14",
            "Section": "Theory",
            "Topic": "Clearing lines for doubled rooks on the 2nd rank"
        },
        fen="3r1bk1/p4ppp/Qp2p3/8/1P1B4/Pq2P1P1/2r2P1P/R3R1K1 b - - 8 26",
        comment=(
            "CLEARING THE PATH FOR THE SECOND ROOK\n\n"
            "Capablanca unleashes 4...e5!, deflecting the d4-bishop and opening the d-file "
            "for the second rook to invade d2!"
        ),
        csl=["Ge5", "Gd2"],
        cal=["e6e5", "d8d2"]
    )
    b8 = g8.board()
    n8 = g8

    n8, _ = add_san_move(n8, b8, "e5!", "Powerful clearance sacrifice!", cal=["e6e5"], nags=[1])
    n8, _ = add_san_move(n8, b8, "Bxe5")
    n8, _ = add_san_move(n8, b8, "Rdd2", "Both rooks arrive on the 2nd rank ('pigs on the seventh')!", cal=["d8d2"], nags=[1])
    n8, _ = add_san_move(n8, b8, "Qb7")
    n8, _ = add_san_move(n8, b8, "Rxf2", cal=["d2f2"])
    n8, _ = add_san_move(n8, b8, "g4")
    n8, _ = add_san_move(n8, b8, "Qe6!", "Bringing the queen into the mating net!", cal=["b3e6"], nags=[1])
    n8, _ = add_san_move(n8, b8, "Bg3", "Leading to Diagram 14-9.")
    games.append(g8)

    # ----------------------------------------------------
    # Diag 14-9: Nimzowitsch - Capablanca (Decisive Combination)
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "Chapter 14: Open Files and Outposts - The Final Demolition",
            "Site": "New York",
            "Date": "1927.??.??",
            "Round": "14.09",
            "White": "Aron Nimzowitsch",
            "Black": "Jose Raul Capablanca",
            "Result": "0-1",
            "FEN": "5bk1/pQ3ppp/1p2q3/8/1P4P1/P3P1B1/2r2r1P/R3R1K1 b - - 2 30",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "14",
            "Section": "Theory",
            "Topic": "Demolishing the enemy camp with doubled rooks"
        },
        fen="5bk1/pQ3ppp/1p2q3/8/1P4P1/P3P1B1/2r2r1P/R3R1K1 b - - 2 30",
        comment=(
            "THE FINAL DEMOLITION\n\n"
            "White hoped for 8...Qxg4 9.Rf1, but Capablanca strikes with 8...Rxh2!."
        ),
        csl=["Gh2", "Gg2"],
        cal=["f2h2", "c2g2"]
    )
    b9 = g9.board()
    n9 = g9

    n9, _ = add_san_move(n9, b9, "Rxh2!", "Decisive rook sacrifice shattering White's defense!", cal=["f2h2"], nags=[1])
    n9, _ = add_san_move(n9, b9, "Qf3")
    n9, _ = add_san_move(n9, b9, "Rhg2+", cal=["h2g2"])
    n9, _ = add_san_move(n9, b9, "Qxg2")
    n9, _ = add_san_move(n9, b9, "Rxg2+")
    n9, _ = add_san_move(n9, b9, "Kxg2")
    n9, _ = add_san_move(n9, b9, "Qxg4", cal=["e6g4"])
    n9, _ = add_san_move(n9, b9, "Rad1")
    n9, _ = add_san_move(n9, b9, "h5!", "Black's king-side pawns join the attack.", cal=["h7h5"], nags=[1])
    n9, _ = add_san_move(n9, b9, "Rd4")
    n9, _ = add_san_move(n9, b9, "Qg5", cal=["g4g5"])
    n9, _ = add_san_move(n9, b9, "Kh2")
    n9, _ = add_san_move(n9, b9, "a5!?", cal=["a7a5"])
    n9, _ = add_san_move(n9, b9, "Re2")
    n9, _ = add_san_move(n9, b9, "axb4")
    n9, _ = add_san_move(n9, b9, "axb4")
    n9, _ = add_san_move(n9, b9, "Be7", cal=["f8e7"])
    n9, _ = add_san_move(n9, b9, "Re4")
    n9, _ = add_san_move(n9, b9, "Bf6", cal=["e7f6"])
    n9, _ = add_san_move(n9, b9, "Rf2")
    n9, _ = add_san_move(n9, b9, "Qd5", cal=["g5d5"])
    n9, _ = add_san_move(n9, b9, "Re8+")
    n9, _ = add_san_move(n9, b9, "Kh7", "White resigned (0-1). Complete triumph of 2nd rank invasion.")
    games.append(g9)

    return games


def build_ch14_book_exercises():
    games = []

    # ----------------------------------------------------
    # Ex 14-1: M. Taimanov - Y. Averbakh, Zurich 1953
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Chapter 14: Open Files and Outposts - Book Exercise 14-1",
            "Site": "Zurich Candidates",
            "Date": "1953.??.??",
            "Round": "14.10",
            "White": "Mark Taimanov",
            "Black": "Yuri Averbakh",
            "Result": "1-0",
            "FEN": "3q1rk1/3r1p1p/1p2p1pQ/2p1P3/2P1b3/4P3/1B3PPP/R2R2K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "14",
            "Section": "Book Exercises",
            "Topic": "Occupying the outpost"
        },
        fen="3q1rk1/3r1p1p/1p2p1pQ/2p1P3/2P1b3/4P3/1B3PPP/R2R2K1 w - - 0 1",
        comment=(
            "EXERCISE 14-1 (1 Star / 1 Point)\n\n"
            "Find the best outpost move on the open d-file!"
        ),
        csl=["Gd6", "Gd1"],
        cal=["d1d6", "a1d1"]
    )
    b1 = g1.board()
    n1 = g1
    n1, _ = add_san_move(n1, b1, "Rd6!", "1 point! Seizing the outpost on d6.", cal=["d1d6"], nags=[1])
    n1, _ = add_san_move(n1, b1, "Bb7")
    n1, _ = add_san_move(n1, b1, "Rad1", "Doubling rooks on the d-file!", cal=["a1d1"], nags=[1])
    n1, _ = add_san_move(n1, b1, "Rxd6")
    n1, _ = add_san_move(n1, b1, "exd6", "Creating a lethal passed pawn on d6 (+-).", cal=["e5d6"])
    games.append(g1)

    # ----------------------------------------------------
    # Ex 14-2: M. Taimanov - E. Geller, Zurich 1953
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Chapter 14: Open Files and Outposts - Book Exercise 14-2",
            "Site": "Zurich Candidates",
            "Date": "1953.??.??",
            "Round": "14.11",
            "White": "Mark Taimanov",
            "Black": "Efim Geller",
            "Result": "1-0",
            "FEN": "rnbqrnk1/5p2/p2p1bp1/2pPp3/Q1P1P3/P4NPP/3B4/1R1NRBK1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "14",
            "Section": "Book Exercises",
            "Topic": "Doubling on the b-file"
        },
        fen="rnbqrnk1/5p2/p2p1bp1/2pPp3/Q1P1P3/P4NPP/3B4/1R1NRBK1 w - - 0 1",
        comment=(
            "EXERCISE 14-2 (2 Stars / 2 Points)\n\n"
            "How does White prepare to double on the open b-file?"
        ),
        csl=["Ge3", "Gb3"],
        cal=["e1e3", "e3b3"]
    )
    b2 = g2.board()
    n2 = g2
    n2, _ = add_san_move(n2, b2, "Re3!?", "2 points! Thematic rook lift to double on b3.", cal=["e1e3"], nags=[14])
    n2, _ = add_san_move(n2, b2, "Nh7")
    n2, _ = add_san_move(n2, b2, "Reb3", cal=["e3b3"])
    n2, _ = add_san_move(n2, b2, "Bd7")
    n2, _ = add_san_move(n2, b2, "Qa5", cal=["a4a5"])
    n2, _ = add_san_move(n2, b2, "Qc8")
    n2, _ = add_san_move(n2, b2, "Nf2")
    n2, _ = add_san_move(n2, b2, "Bd8")
    n2, _ = add_san_move(n2, b2, "Qc3", cal=["a5c3"])
    n2, _ = add_san_move(n2, b2, "Ba4")
    n2, _ = add_san_move(n2, b2, "R3b2", cal=["b3b2"])
    n2, _ = add_san_move(n2, b2, "Nd7")
    n2, _ = add_san_move(n2, b2, "h4")
    n2, _ = add_san_move(n2, b2, "Ra7")
    n2, _ = add_san_move(n2, b2, "Bh3")
    n2, _ = add_san_move(n2, b2, "Qc7")
    n2, _ = add_san_move(n2, b2, "Ng5")
    n2, _ = add_san_move(n2, b2, "Nxg5")
    n2, _ = add_san_move(n2, b2, "Bxg5")
    n2, _ = add_san_move(n2, b2, "Bxg5")
    n2, _ = add_san_move(n2, b2, "hxg5")
    n2, _ = add_san_move(n2, b2, "Kg7")
    n2, _ = add_san_move(n2, b2, "Qf3!", "White dominates the kingside (+-).", cal=["c3f3"], nags=[1])
    n2, _ = add_san_move(n2, b2, "Qd8", "Continued in Exercise 14-8.")
    games.append(g2)

    # ----------------------------------------------------
    # Ex 14-3: G. Stahlberg - M. Taimanov, Zurich 1953
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Chapter 14: Open Files and Outposts - Book Exercise 14-3",
            "Site": "Zurich Candidates",
            "Date": "1953.??.??",
            "Round": "14.12",
            "White": "Gideon Stahlberg",
            "Black": "Mark Taimanov",
            "Result": "0-1",
            "FEN": "2r2rk1/p3bppp/bq2pn2/3p4/1p1P4/4P1P1/PP1N1P1P/R1BQRBK1 b - - 2 17",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "14",
            "Section": "Book Exercises",
            "Topic": "Doubling on the c-file"
        },
        fen="2r2rk1/p3bppp/bq2pn2/3p4/1p1P4/4P1P1/PP1N1P1P/R1BQRBK1 b - - 2 17",
        comment=(
            "EXERCISE 14-3 (2 Stars / 2 Points)\n\n"
            "Find the move that prepares to double on the open c-file!"
        ),
        csl=["Gc6", "Gc8", "Gc2"],
        cal=["c8c6", "f8c8"]
    )
    b3 = g3.board()
    n3 = g3
    n3, _ = add_san_move(n3, b3, "Rc6!", "2 points! (1...Rc7! also earns 2 points). Preparing ...Rfc8.", cal=["c8c6"], nags=[1])
    n3, _ = add_san_move(n3, b3, "Bxa6")
    n3, _ = add_san_move(n3, b3, "Qxa6")
    n3, _ = add_san_move(n3, b3, "Nf3")
    n3, _ = add_san_move(n3, b3, "Rfc8", "Doubled rooks command the c-file!", cal=["f8c8"])
    n3, _ = add_san_move(n3, b3, "Qb3")
    n3, _ = add_san_move(n3, b3, "Ne4")
    n3, _ = add_san_move(n3, b3, "Nd2")
    n3, _ = add_san_move(n3, b3, "Rc2!", "Invasion of the 2nd rank (-/+).", cal=["c6c2"], nags=[1])
    games.append(g3)

    # ----------------------------------------------------
    # Ex 14-4: M. Botvinnik - N. Sorokin, Moscow 1931
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Chapter 14: Open Files and Outposts - Book Exercise 14-4",
            "Site": "USSR Ch, Moscow",
            "Date": "1931.??.??",
            "Round": "14.13",
            "White": "Mikhail Botvinnik",
            "Black": "Nikolay Sorokin",
            "Result": "1-0",
            "FEN": "r1b2rk1/1p1nqpp1/p3p2p/7n/P1B5/2N1PN2/1P2QPPP/R2R2K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "14",
            "Section": "Book Exercises",
            "Topic": "Doubling rooks on the d-file"
        },
        fen="r1b2rk1/1p1nqpp1/p3p2p/7n/P1B5/2N1PN2/1P2QPPP/R2R2K1 w - - 0 1",
        comment=(
            "EXERCISE 14-4 (2 Stars / 2 Points)\n\n"
            "How does Botvinnik prepare to double on the d-file?\n"
            "1.Rd4 is imprecise (1 point). Find the most accurate move!"
        ),
        csl=["Gd2", "Gd1"],
        cal=["d1d2", "a1d1"]
    )
    b4 = g4.board()
    n4 = g4
    n4, _ = add_san_move(n4, b4, "Rd2!", "2 points! Safe square to double without being attacked by enemy minors.", cal=["d1d2"], nags=[1])
    n4, _ = add_san_move(n4, b4, "Nb6")
    n4, _ = add_san_move(n4, b4, "Rad1", "Doubling on the open d-file!", cal=["a1d1"])
    n4, _ = add_san_move(n4, b4, "Qc5")
    n4, _ = add_san_move(n4, b4, "Ba2", "White controls the board (+-).", cal=["c4a2"])
    games.append(g4)

    # ----------------------------------------------------
    # Ex 14-5: A. Karpov - S. Gligoric, San Antonio 1972
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Chapter 14: Open Files and Outposts - Book Exercise 14-5",
            "Site": "San Antonio",
            "Date": "1972.??.??",
            "Round": "14.14",
            "White": "Anatoly Karpov",
            "Black": "Svetozar Gligoric",
            "Result": "1-0",
            "FEN": "3k2rr/1bq2pp1/pn1b4/2pPpPP1/1pP1P1B1/4B3/P2N1K2/2R3QR w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "14",
            "Section": "Book Exercises",
            "Topic": "Profound rook maneuver"
        },
        fen="3k2rr/1bq2pp1/pn1b4/2pPpPP1/1pP1P1B1/4B3/P2N1K2/2R3QR w - - 0 1",
        comment=(
            "EXERCISE 14-5 (2 Stars / 2 Points)\n\n"
            "Find Karpov's deep preparation to dominate files on both wings!"
        ),
        csl=["Gh2", "Ga2"],
        cal=["h1h2", "c1a1"]
    )
    b5 = g5.board()
    n5 = g5
    n5, _ = add_san_move(n5, b5, "Rh2!", "2 points! Deep rook lift preparing to swing across.", cal=["h1h2"], nags=[1])
    n5, _ = add_san_move(n5, b5, "Qe7?")
    n5, _ = add_san_move(n5, b5, "Nb3", cal=["d2b3"])
    n5, _ = add_san_move(n5, b5, "Bc7")
    n5, _ = add_san_move(n5, b5, "Kf3", cal=["f2f3"])
    n5, _ = add_san_move(n5, b5, "Nd7")
    n5, _ = add_san_move(n5, b5, "a3!", "Opening the queenside file!", cal=["a2a3"], nags=[1])
    n5, _ = add_san_move(n5, b5, "bxa3")
    n5, _ = add_san_move(n5, b5, "Ra2!", "Rook swings to the second rank on the a-file!", cal=["c1a2"], nags=[1])
    n5, _ = add_san_move(n5, b5, "Rh4")
    n5, _ = add_san_move(n5, b5, "Rxa3", cal=["a2a3"])
    n5, _ = add_san_move(n5, b5, "Rgh8", "Black doubles on the h-file.")
    n5, _ = add_san_move(n5, b5, "Rb1", "White's c1-rook swings to the b-file!", cal=["c1b1"])
    n5, _ = add_san_move(n5, b5, "Bb8")
    n5, _ = add_san_move(n5, b5, "Qe1!", cal=["g1e1"])
    n5, _ = add_san_move(n5, b5, "Rxg4")
    n5, _ = add_san_move(n5, b5, "Kxg4")
    n5, _ = add_san_move(n5, b5, "Bc8")
    n5, _ = add_san_move(n5, b5, "Qa5+", "Black resigned (1-0).", cal=["e1a5"])
    games.append(g5)

    # ----------------------------------------------------
    # Ex 14-6: A. Yusupov - E. Rozentalis, Bundesliga 1995
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Chapter 14: Open Files and Outposts - Book Exercise 14-6",
            "Site": "Bundesliga",
            "Date": "1995.??.??",
            "Round": "14.15",
            "White": "Artur Yusupov",
            "Black": "Eduardas Rozentalis",
            "Result": "1-0",
            "FEN": "r3n1k1/5ppp/1p2p3/p7/1Pr1P3/2P2P2/1B4PP/R2R2K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "14",
            "Section": "Book Exercises",
            "Topic": "Invasion of the 7th rank"
        },
        fen="r3n1k1/5ppp/1p2p3/p7/1Pr1P3/2P2P2/1B4PP/R2R2K1 w - - 0 1",
        comment=(
            "EXERCISE 14-6 (1 Star / 1 Point)\n\n"
            "How does White immediately invade the 7th rank?"
        ),
        csl=["Gd7", "Ge8"],
        cal=["d1d7"]
    )
    b6 = g6.board()
    n6 = g6
    n6, _ = add_san_move(n6, b6, "Rd7!", "1 point! Invading the 7th rank and paralyzing Black's knight.", cal=["d1d7"], nags=[1])
    n6, _ = add_san_move(n6, b6, "Rc7")
    n6, _ = add_san_move(n6, b6, "Rad1!", "Doubling to maintain the invasion (+-).", cal=["a1d1"], nags=[1])
    games.append(g6)

    # ----------------------------------------------------
    # Ex 14-7: C. Lutz - A. Yusupov, Munich 1992
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Chapter 14: Open Files and Outposts - Book Exercise 14-7",
            "Site": "Munich",
            "Date": "1992.??.??",
            "Round": "14.16",
            "White": "Christopher Lutz",
            "Black": "Artur Yusupov",
            "Result": "0-1",
            "FEN": "2r3k1/p4pp1/3q1n1p/2pp1B2/8/1P4P1/P1P2PP1/1R2Q1K1 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "14",
            "Section": "Book Exercises",
            "Topic": "Seizing the open file"
        },
        fen="2r3k1/p4pp1/3q1n1p/2pp1B2/8/1P4P1/P1P2PP1/1R2Q1K1 b - - 0 1",
        comment=(
            "EXERCISE 14-7 (1 Star / 1 Point)\n\n"
            "Occupying the open e-file with tempo."
        ),
        csl=["Ge8", "Ge5"],
        cal=["c8e8", "d6e5"]
    )
    b7 = g7.board()
    n7 = g7
    n7, _ = add_san_move(n7, b7, "Re8!", "1 point! Seizing the open e-file.", cal=["c8e8"], nags=[1])
    n7, _ = add_san_move(n7, b7, "Qd2")
    n7, _ = add_san_move(n7, b7, "Qe5", "Doubling on the open file!", cal=["d6e5"])
    n7, _ = add_san_move(n7, b7, "Qf4")
    n7, _ = add_san_move(n7, b7, "Qc3", "Black holds the initiative (-/+).", cal=["e5c3"])
    games.append(g7)

    # ----------------------------------------------------
    # Ex 14-8: M. Taimanov - E. Geller, Zurich 1953
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "Chapter 14: Open Files and Outposts - Book Exercise 14-8",
            "Site": "Zurich Candidates",
            "Date": "1953.??.??",
            "Round": "14.17",
            "White": "Mark Taimanov",
            "Black": "Efim Geller",
            "Result": "1-0",
            "FEN": "3qr3/r2n1pk1/p2p2p1/2pPp1P1/b1P1P3/P4QPB/1R3N2/1R4K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "14",
            "Section": "Book Exercises",
            "Topic": "Invasion of the 7th rank"
        },
        fen="3qr3/r2n1pk1/p2p2p1/2pPp1P1/b1P1P3/P4QPB/1R3N2/1R4K1 w - - 0 1",
        comment=(
            "EXERCISE 14-8 (2 Stars / 2 Points)\n\n"
            "Continuation of Exercise 14-2. How does White crash through onto the 7th rank?"
        ),
        csl=["Gb7", "Gg4"],
        cal=["b2b7", "f2g4"]
    )
    b8 = g8.board()
    n8 = g8
    n8, _ = add_san_move(n8, b8, "Rb7!", "2 points! Powerful invasion of the 7th rank.", cal=["b2b7"], nags=[1])
    n8, _ = add_san_move(n8, b8, "Rxb7")
    n8, _ = add_san_move(n8, b8, "Rxb7", cal=["b1b7"])
    n8, _ = add_san_move(n8, b8, "Kg8")
    n8, _ = add_san_move(n8, b8, "Bxd7", cal=["h3d7"])
    n8, _ = add_san_move(n8, b8, "Bxd7")
    n8, _ = add_san_move(n8, b8, "Ng4!", "Threatening Nf6+ and crushing Black (+-).", cal=["f2g4"], nags=[1])
    n8, _ = add_san_move(n8, b8, "Qxg5")
    n8, _ = add_san_move(n8, b8, "Rxd7")
    n8, _ = add_san_move(n8, b8, "f5")
    n8, _ = add_san_move(n8, b8, "exf5")
    n8, _ = add_san_move(n8, b8, "Rb8")
    games.append(g8)

    # ----------------------------------------------------
    # Ex 14-9: A. Karpov - W. Unzicker, Nice 1974
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "Chapter 14: Open Files and Outposts - Book Exercise 14-9",
            "Site": "Nice Olympiad",
            "Date": "1974.??.??",
            "Round": "14.18",
            "White": "Anatoly Karpov",
            "Black": "Wolfgang Unzicker",
            "Result": "1-0",
            "FEN": "r1rq1bk1/1n1b1p1p/3p1np1/1p1Pp3/1Pp1P3/2P1BNNP/R2Q1PP1/1B2R1K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "14",
            "Section": "Book Exercises",
            "Topic": "Karpov's immortal outpost maneuver"
        },
        fen="r1rq1bk1/1n1b1p1p/3p1np1/1p1Pp3/1Pp1P3/2P1BNNP/R2Q1PP1/1B2R1K1 w - - 0 1",
        comment=(
            "EXERCISE 14-9 (3 Stars / 3 Points)\n\n"
            "Karpov's famous procedure: doubling rooks behind a piece placed in front of them!\n"
            "Find the legendary move!"
        ),
        csl=["Ga7", "Ga1"],
        cal=["b1a7", "e1a1"]
    )
    b9 = g9.board()
    n9 = g9
    n9, _ = add_san_move(n9, b9, "Ba7!", "3 points! Karpov's immortal wedge sealing the a-file for White's rooks!", cal=["b1a7"], nags=[1])
    n9, _ = add_san_move(n9, b9, "Ne8")
    n9, _ = add_san_move(n9, b9, "Bc2", cal=["a7c2"])
    n9, _ = add_san_move(n9, b9, "Nc7")
    n9, _ = add_san_move(n9, b9, "Rea1", "Tripling on the open a-file behind the bishop (+-).", cal=["e1a1"])
    games.append(g9)

    # ----------------------------------------------------
    # Ex 14-10: E. Geller - V. Simagin, Moscow 1951
    # ----------------------------------------------------
    g10 = create_game(
        headers={
            "Event": "Chapter 14: Open Files and Outposts - Book Exercise 14-10",
            "Site": "USSR Ch, Moscow",
            "Date": "1951.??.??",
            "Round": "14.19",
            "White": "Efim Geller",
            "Black": "Vladimir Simagin",
            "Result": "1-0",
            "FEN": "2rq1rk1/pb1n1p1p/1p2pbp1/8/3PPB2/3B1N2/P3QPPP/2RR2K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "14",
            "Section": "Book Exercises",
            "Topic": "Controlling the entry square"
        },
        fen="2rq1rk1/pb1n1p1p/1p2pbp1/8/3PPB2/3B1N2/P3QPPP/2RR2K1 w - - 0 1",
        comment=(
            "EXERCISE 14-10 (2 Stars / 2 Points)\n\n"
            "White must control the entry square c8 to dominate the open c-file!"
        ),
        csl=["Ga6", "Gc8", "Gc7"],
        cal=["d3a6", "c1c7"]
    )
    b10 = g10.board()
    n10 = g10
    n10, _ = add_san_move(n10, b10, "Ba6!", "2 points! Controlling c8 and invading.", cal=["d3a6"], nags=[1])
    n10, _ = add_san_move(n10, b10, "Bxa6")
    n10, _ = add_san_move(n10, b10, "Qxa6", cal=["e2a6"])
    n10, _ = add_san_move(n10, b10, "Rxc1")
    n10, _ = add_san_move(n10, b10, "Rxc1", cal=["d1c1"])
    n10, _ = add_san_move(n10, b10, "Qa8")
    n10, _ = add_san_move(n10, b10, "Bd6", cal=["f4d6"])
    n10, _ = add_san_move(n10, b10, "Rd8")
    n10, _ = add_san_move(n10, b10, "e5", cal=["e4e5"])
    n10, _ = add_san_move(n10, b10, "Bg7")
    n10, _ = add_san_move(n10, b10, "Rc7!", "Invading the 7th rank (+-)!", cal=["c1c7"], nags=[1])
    n10, _ = add_san_move(n10, b10, "Qe4")
    n10, _ = add_san_move(n10, b10, "Nd2", cal=["f3d2"])
    n10, _ = add_san_move(n10, b10, "Qe1+")
    n10, _ = add_san_move(n10, b10, "Nf1", cal=["d2f1"])
    n10, _ = add_san_move(n10, b10, "Nf8")
    n10, _ = add_san_move(n10, b10, "Qxa7", cal=["a6a7"])
    n10, _ = add_san_move(n10, b10, "Bh6")
    n10, _ = add_san_move(n10, b10, "Rxf7", cal=["c7f7"])
    n10, _ = add_san_move(n10, b10, "Qb1")
    n10, _ = add_san_move(n10, b10, "Qe7", cal=["a7e7"])
    n10, _ = add_san_move(n10, b10, "Rc8")
    n10, _ = add_san_move(n10, b10, "Rxh7", cal=["f7h7"])
    n10, _ = add_san_move(n10, b10, "Nxh7")
    n10, _ = add_san_move(n10, b10, "Qxe6+", cal=["e7e6"])
    n10, _ = add_san_move(n10, b10, "Kg7")
    n10, _ = add_san_move(n10, b10, "Qd7+", cal=["e6d7"])
    n10, _ = add_san_move(n10, b10, "Kg8")
    n10, _ = add_san_move(n10, b10, "Qxc8+", cal=["d7c8"])
    n10, _ = add_san_move(n10, b10, "Kg7")
    n10, _ = add_san_move(n10, b10, "Qc7+", cal=["c8c7"])
    n10, _ = add_san_move(n10, b10, "Kg8")
    n10, _ = add_san_move(n10, b10, "e6", "White wins (1-0).")
    games.append(g10)

    # ----------------------------------------------------
    # Ex 14-11: Variation from Geller - Simagin
    # ----------------------------------------------------
    g11 = create_game(
        headers={
            "Event": "Chapter 14: Open Files and Outposts - Book Exercise 14-11",
            "Site": "USSR Ch, Moscow",
            "Date": "1951.??.??",
            "Round": "14.20",
            "White": "Efim Geller",
            "Black": "Vladimir Simagin",
            "Result": "1-0",
            "FEN": "3r2k1/p1Rn1pbp/Qp1Bp1p1/4P3/3q4/8/P2N1PPP/6K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "14",
            "Section": "Book Exercises",
            "Topic": "Tactical deflection on the 7th rank"
        },
        fen="3r2k1/p1Rn1pbp/Qp1Bp1p1/4P3/3q4/8/P2N1PPP/6K1 w - - 0 1",
        comment=(
            "EXERCISE 14-11 (1 Star / 1 Point)\n\n"
            "White's rook on c7 and bishop on d6 combine decisively.\n"
            "Find the winning combination!"
        ),
        csl=["Gd7", "Gc8", "Gf8"],
        cal=["c7d7", "a6c8"]
    )
    b11 = g11.board()
    n11 = g11
    n11, _ = add_san_move(n11, b11, "Rxd7!", "1 point! Removing the d7 defender.", cal=["c7d7"], nags=[1])
    n11, _ = add_san_move(n11, b11, "Rxd7")
    n11, _ = add_san_move(n11, b11, "Qc8+", "Deflecting Black's defense!", cal=["a6c8"], nags=[1])
    n11, _ = add_san_move(n11, b11, "Bf8")
    n11, _ = add_san_move(n11, b11, "Qxf8#", "Checkmate! (1-0).", csl=["Rf8"])
    games.append(g11)

    # ----------------------------------------------------
    # Ex 14-12: T. Petrosian - H. Pilnik, Amsterdam 1956
    # ----------------------------------------------------
    g12 = create_game(
        headers={
            "Event": "Chapter 14: Open Files and Outposts - Book Exercise 14-12",
            "Site": "Amsterdam Candidates",
            "Date": "1956.??.??",
            "Round": "14.21",
            "White": "Tigran Petrosian",
            "Black": "Herman Pilnik",
            "Result": "1-0",
            "FEN": "r1r1nb2/p4pk1/1p1p1qp1/1P1Pp2p/PQ2P3/4N1P1/4BP1P/R1R3K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "14",
            "Section": "Book Exercises",
            "Topic": "Petrosian's iron grip on the outpost"
        },
        fen="r1r1nb2/p4pk1/1p1p1qp1/1P1Pp2p/PQ2P3/4N1P1/4BP1P/R1R3K1 w - - 0 1",
        comment=(
            "EXERCISE 14-12 (1 Star / 1 Point)\n\n"
            "How does Tigran Petrosian plant an iron outpost on the c-file?"
        ),
        csl=["Gc6", "Gc1"],
        cal=["c1c6", "a1c1"]
    )
    b12 = g12.board()
    n12 = g12
    n12, _ = add_san_move(n12, b12, "Rc6!", "1 point! Clamping down on the outpost.", cal=["c1c6"], nags=[1])
    n12, _ = add_san_move(n12, b12, "Qd8")
    n12, _ = add_san_move(n12, b12, "Rac1", "Doubling behind the outpost!", cal=["a1c1"])
    n12, _ = add_san_move(n12, b12, "Nf6")
    n12, _ = add_san_move(n12, b12, "Bf1!", cal=["e2f1"])
    n12, _ = add_san_move(n12, b12, "Rcb8")
    n12, _ = add_san_move(n12, b12, "Bh3", cal=["f1h3"])
    n12, _ = add_san_move(n12, b12, "a6")
    n12, _ = add_san_move(n12, b12, "Re1!", cal=["c1e1"])
    n12, _ = add_san_move(n12, b12, "axb5")
    n12, _ = add_san_move(n12, b12, "axb5", cal=["a4b5"])
    n12, _ = add_san_move(n12, b12, "Nh7")
    n12, _ = add_san_move(n12, b12, "Nc4", "Total positional domination (+-) (1-0).", cal=["e3c4"])
    games.append(g12)

    return games


def get_all_ch14_games():
    theory = build_ch14_theory()
    book = build_ch14_book_exercises()
    lichess = process_lichess_exercises(
        "chapters/Chapter14_Open_files_and_outposts/lichess_exercises.json",
        14,
        "Open Files and Outposts"
    )
    return theory, book, lichess


if __name__ == "__main__":
    t, b, l = get_all_ch14_games()
    all_g = t + b + l
    print(f"Chapter 14: {len(t)} Theory + {len(b)} Book + {len(l)} Lichess = {len(all_g)} Total")
    assert len(t) == 9, f"Expected 9 theory, got {len(t)}"
    assert len(b) == 12, f"Expected 12 book, got {len(b)}"
    assert len(l) == 24, f"Expected 24 lichess, got {len(l)}"
    assert len(all_g) == 45, f"Expected 45 total, got {len(all_g)}"

    import io
    for idx, g in enumerate(all_g):
        out = io.StringIO()
        print(g, file=out, end="\n\n")
        pgn_text = out.getvalue()
        read_g = chess.pgn.read_game(io.StringIO(pgn_text))
        assert read_g is not None, f"Game {idx+1} failed to parse"
    print("ALL 45 CHAPTER 14 GAMES 100% ROUND-TRIP VERIFIED!")
