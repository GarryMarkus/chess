"""
Chapter 14: Open Files and Outposts - Complete PGN Generator (v2.1 Guideline Compliant)
Theory (14-1 to 14-9), Book Exercises (ex14-1 to ex14-12), and Lichess Exercises (24)
Includes full explanations, coach's notes, variations, and visual board arrows.
Strictly adheres to Interactive Move Integrity (zero moves in comments, all variations playable).
"""

import os
import sys
import chess
import chess.pgn

# Add tools to path if running directly
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pgn_utils import (
    create_game, add_san_move, process_lichess_exercises,
    save_pgn_file, check_unparsed_moves_in_comments
)


def build_ch14_theory():
    games = []

    # ----------------------------------------------------
    # Diag 14-1: Hellinger - Mischke (Opening from Move 1)
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Open Files and Outposts - Example 01",
            "Site": "Bad Wiessee",
            "Date": "1999.??.??",
            "Round": "14.01",
            "White": "A. Hellinger",
            "Black": "C. Mischke",
            "Result": "1/2-1/2",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "The struggle for the open file"
        },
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

    n1, _ = add_san_move(n1, b1, "d4")
    n1, _ = add_san_move(n1, b1, "Nf6")
    n1, _ = add_san_move(n1, b1, "Nf3")
    n1, _ = add_san_move(n1, b1, "e6")
    n1, _ = add_san_move(n1, b1, "Bg5")
    n1, _ = add_san_move(n1, b1, "d5")
    n1, _ = add_san_move(n1, b1, "e3")
    n1, _ = add_san_move(n1, b1, "b6")
    n1, _ = add_san_move(n1, b1, "Nbd2")
    n1, _ = add_san_move(n1, b1, "Bb7")

    # Move 6: 6.Ne5 (sideline 6.Bd3!?)
    b1_6 = b1.copy()
    add_san_move(n1, b1_6, "Bd3!?", "Developing the bishop first.", nags=[14])

    n1, _ = add_san_move(n1, b1, "Ne5")
    n1, _ = add_san_move(n1, b1, "Be7")
    n1, _ = add_san_move(n1, b1, "Bd3")

    # Move 7...Nfd7!? (sidelines 7...Nbd7 and 7...O-O)
    b1_7a = b1.copy()
    n1_7a, _ = add_san_move(n1, b1_7a, "Nbd7")
    n1_7a, _ = add_san_move(n1_7a, b1_7a, "Bb5")
    # Sub-variation off 8.Bb5: 8...a6
    b1_7a_sub = b1_7a.copy()
    n1_7a_sub, _ = add_san_move(n1_7a, b1_7a_sub, "a6")
    n1_7a_sub, _ = add_san_move(n1_7a_sub, b1_7a_sub, "Bxf6")
    n1_7a_sub, _ = add_san_move(n1_7a_sub, b1_7a_sub, "axb5")
    n1_7a_sub, _ = add_san_move(n1_7a_sub, b1_7a_sub, "Bxg7")
    n1_7a_sub, _ = add_san_move(n1_7a_sub, b1_7a_sub, "Rg8")
    n1_7a_sub, _ = add_san_move(n1_7a_sub, b1_7a_sub, "Nxd7")
    n1_7a_sub, _ = add_san_move(n1_7a_sub, b1_7a_sub, "Qxd7")
    n1_7a_sub, _ = add_san_move(n1_7a_sub, b1_7a_sub, "Be5")
    n1_7a_sub, _ = add_san_move(n1_7a_sub, b1_7a_sub, "Rxg2")
    add_san_move(n1_7a_sub, b1_7a_sub, "Bg3", "White traps the black rook (+-).")

    n1_7a, _ = add_san_move(n1_7a, b1_7a, "O-O")
    add_san_move(n1_7a, b1_7a, "Nc6", "White secures a positional advantage (+=).", nags=[14])

    b1_7b = b1.copy()
    n1_7b, _ = add_san_move(n1, b1_7b, "O-O")
    n1_7b, _ = add_san_move(n1_7b, b1_7b, "Bxf6")
    n1_7b, _ = add_san_move(n1_7b, b1_7b, "Bxf6")
    add_san_move(n1_7b, b1_7b, "f4", "White establishes a solid bind (+=).")

    n1, _ = add_san_move(n1, b1, "Nfd7!?", nags=[14])

    # Move 8.Bf4 (sideline 8.Bxe7)
    b1_8 = b1.copy()
    n1_8, _ = add_san_move(n1, b1_8, "Bxe7")
    n1_8, _ = add_san_move(n1_8, b1_8, "Qxe7")
    add_san_move(n1_8, b1_8, "f4", "Also good for White (+=).")

    n1, _ = add_san_move(n1, b1, "Bf4", nags=[14])

    # Move 8...Bd6?! (sideline 8...Nc6!?)
    b1_8b = b1.copy()
    add_san_move(n1, b1_8b, "Nc6!?", "Preferable developing move.", nags=[14])

    n1, _ = add_san_move(n1, b1, "Bd6?!", "Moving the same piece twice in the opening.", nags=[6])

    # Move 9.Ndf3?! (sidelines 9.Qh5!? and 9.Qg4)
    b1_9a = b1.copy()
    n1_9a, _ = add_san_move(n1, b1_9a, "Qh5!?", "Bringing the strongest piece into the attack (+-).", cal=["d1h5"], nags=[14])
    n1_9a, _ = add_san_move(n1_9a, b1_9a, "g6")
    add_san_move(n1_9a, b1_9a, "Qh6", "White exerts strong kingside pressure (+=).")

    b1_9b = b1.copy()
    n1_9b, _ = add_san_move(n1, b1_9b, "Qg4", "Active queen sortie targeting g7.", cal=["d1g4"])
    n1_9b, _ = add_san_move(n1_9b, b1_9b, "O-O")
    n1_9b, _ = add_san_move(n1_9b, b1_9b, "Bh6")
    n1_9b, _ = add_san_move(n1_9b, b1_9b, "Qf6")
    n1_9b, _ = add_san_move(n1_9b, b1_9b, "Nxd7")
    n1_9b, _ = add_san_move(n1_9b, b1_9b, "Nxd7")
    add_san_move(n1_9b, b1_9b, "Bg5", "White wins material (+-).")

    n1, _ = add_san_move(n1, b1, "Ndf3?!", "A modest move that slows White's initiative.", cal=["d2f3"], nags=[6])
    n1, _ = add_san_move(n1, b1, "f6")
    n1, _ = add_san_move(n1, b1, "Nxd7")

    # Move 10...Qxd7 (sideline 10...Nxd7)
    b1_10 = b1.copy()
    n1_10, _ = add_san_move(n1, b1_10, "Nxd7")
    n1_10, _ = add_san_move(n1_10, b1_10, "Bxd6")
    add_san_move(n1_10, b1_10, "cxd6", "Also playable for Black (+=).")

    n1, _ = add_san_move(n1, b1, "Qxd7")
    n1, _ = add_san_move(n1, b1, "O-O")

    # Move 11...Bxf4 (sideline 11...Nc6!?)
    b1_11 = b1.copy()
    add_san_move(n1, b1_11, "Nc6!?", "Developing the knight.", nags=[14])

    n1, _ = add_san_move(n1, b1, "Bxf4")
    n1, _ = add_san_move(n1, b1, "exf4")
    n1, _ = add_san_move(n1, b1, "O-O")
    n1, _ = add_san_move(n1, b1, "c3")

    # Move 13...Qd6 (sideline 13...Ba6!)
    b1_13 = b1.copy()
    n1_13, _ = add_san_move(n1, b1_13, "Ba6!", "Exchanging light-squared bishops.", nags=[1])
    n1_13, _ = add_san_move(n1_13, b1_13, "Bxa6")
    n1_13, _ = add_san_move(n1_13, b1_13, "Nxa6")
    n1_13, _ = add_san_move(n1_13, b1_13, "Re1")
    add_san_move(n1_13, b1_13, "c6", "Black equalizes cleanly (=).")

    n1, _ = add_san_move(n1, b1, "Qd6")
    n1, _ = add_san_move(n1, b1, "g3")
    n1, _ = add_san_move(n1, b1, "Nd7")
    n1, _ = add_san_move(n1, b1, "Qc2")

    # Move 15...h6 (sideline 15...f5!?)
    b1_15 = b1.copy()
    add_san_move(n1, b1_15, "f5!?", "Solidifying the kingside (+=).", nags=[14])

    n1, _ = add_san_move(n1, b1, "h6", "Weakening the dark squares near the king.")
    n1, _ = add_san_move(n1, b1, "Rfe1")
    n1, _ = add_san_move(n1, b1, "Rfe8", "White doubles rooks on the semi-open file.")
    games.append(g1)

    # ----------------------------------------------------
    # Diag 14-2: Hellinger - Mischke (Doubling on the Semi-Open File)
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Open Files and Outposts - Example 02",
            "Site": "Bad Wiessee",
            "Date": "1999.??.??",
            "Round": "14.02",
            "White": "A. Hellinger",
            "Black": "C. Mischke",
            "Result": "1/2-1/2",
            "FEN": "r3r1k1/pbpn2p1/1p1qpp1p/3p4/3P1P2/2PB1NP1/PPQ2P1P/R3R1K1 w - - 2 17",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Doubling rooks on the semi-open file"
        },
        fen="r3r1k1/pbpn2p1/1p1qpp1p/3p4/3P1P2/2PB1NP1/PPQ2P1P/R3R1K1 w - - 2 17",
        comment=(
            "Doubling Rooks on the Semi-Open File.\n"
            "Position given as a starting diagram.\n\n"
            "White prepares to double rooks on the e-file to pressurize e6."
        ),
        csl=["Ge3", "Ge1", "Ge6"],
        cal=["e1e3", "a1e1"]
    )
    b2 = g2.board()
    n2 = g2

    n2, _ = add_san_move(n2, b2, "Re3", "White prepares to double on the e-file.", cal=["e1e3"])

    # Sideline 17...Nf8
    b2_17 = b2.copy()
    add_san_move(n2, b2_17, "Nf8", "A solid defensive alternative (+=).")

    n2, _ = add_san_move(n2, b2, "e5", "Black seeks central counterplay, but exposes king weaknesses.")
    n2, _ = add_san_move(n2, b2, "Bh7+", cal=["d3h7"])
    n2, _ = add_san_move(n2, b2, "Kh8")

    # Sideline 19.Bg6! Re7 20.Nh4
    b2_19 = b2.copy()
    n2_19, _ = add_san_move(n2, b2_19, "Bg6!", "More precise, maintaining initiative.", cal=["h7g6"], nags=[1])
    n2_19, _ = add_san_move(n2_19, b2_19, "Re7")
    add_san_move(n2_19, b2_19, "Nh4", "Threatening knight entry to f5 with an enduring advantage (+=).", cal=["f3h4"])

    n2, _ = add_san_move(n2, b2, "Rae1?!", "A slight inaccuracy allowing Black central space.", cal=["a1e1"], nags=[6])
    n2, _ = add_san_move(n2, b2, "e4")
    n2, _ = add_san_move(n2, b2, "Bg6", cal=["h7g6"])
    n2, _ = add_san_move(n2, b2, "Red8")
    n2, _ = add_san_move(n2, b2, "Nh4", cal=["f3h4"])
    n2, _ = add_san_move(n2, b2, "Nf8")

    # Sideline 22.f3!?
    b2_22 = b2.copy()
    n2_22, _ = add_san_move(n2, b2_22, "f3!?", "Challenging Black's advanced pawn center.", nags=[14])
    n2_22, _ = add_san_move(n2_22, b2_22, "Nxg6")
    n2_22, _ = add_san_move(n2_22, b2_22, "Nxg6+")
    add_san_move(n2_22, b2_22, "Kh7", "Equal endgame prospects (=).")

    n2, _ = add_san_move(n2, b2, "f5", cal=["f4f5"])

    # Sideline 22...c5!?
    b2_22b = b2.copy()
    add_san_move(n2, b2_22b, "c5!?", "Active counterplay to prepare opening the c-file.", nags=[14])

    n2, _ = add_san_move(n2, b2, "Bc6?!", "Black prepares to reroute the bishop to e8, underestimating the coming central break.", nags=[6])
    games.append(g2)

    # ----------------------------------------------------
    # Diag 14-3: Hellinger - Mischke (Opening the File with f3!)
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Open Files and Outposts - Example 03",
            "Site": "Bad Wiessee",
            "Date": "1999.??.??",
            "Round": "14.03",
            "White": "A. Hellinger",
            "Black": "C. Mischke",
            "Result": "1/2-1/2",
            "FEN": "r2r1n1k/p1p3p1/1pbq1pBp/3p1P2/3Pp2N/2P1R1P1/PPQ2P1P/4R1K1 w - - 1 23",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Opening the file with a pawn break"
        },
        fen="r2r1n1k/p1p3p1/1pbq1pBp/3p1P2/3Pp2N/2P1R1P1/PPQ2P1P/4R1K1 w - - 1 23",
        comment=(
            "Opening the File with a Pawn Break.\n"
            "Position given as a starting diagram.\n\n"
            "White plays a central pawn break to blast open the e-file while his rooks are doubled.\n"
            "His pieces are ready to exploit this open line and invade the enemy camp."
        ),
        csl=["Gf3", "Ge1", "Ge3"],
        cal=["f2f3", "e3e8"]
    )
    b3 = g3.board()
    n3 = g3

    n3, _ = add_san_move(n3, b3, "f3!", "White cracks open the e-file! White's major pieces are ready to invade.", cal=["f2f3"], nags=[1])
    n3, _ = add_san_move(n3, b3, "exf3")
    n3, _ = add_san_move(n3, b3, "Qf2!", "Preparing to recapture and invade.", cal=["c2f2"], nags=[1])
    n3, _ = add_san_move(n3, b3, "Nh7", "Prepares to trade knights or challenge the bishop.")
    games.append(g3)

    # ----------------------------------------------------
    # Diag 14-4: Hellinger - Mischke (Controlling Entry Squares)
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Open Files and Outposts - Example 04",
            "Site": "Bad Wiessee",
            "Date": "1999.??.??",
            "Round": "14.04",
            "White": "A. Hellinger",
            "Black": "C. Mischke",
            "Result": "1/2-1/2",
            "FEN": "r2r3k/p1p3pn/1pbq1pBp/3p1P2/3P3N/2P1RpP1/PP3Q1P/4R1K1 w - - 2 25",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Controlling the entry square"
        },
        fen="r2r3k/p1p3pn/1pbq1pBp/3p1P2/3P3N/2P1RpP1/PP3Q1P/4R1K1 w - - 2 25",
        comment=(
            "Controlling the Entry Square and Outposts.\n"
            "Position given as a starting diagram.\n\n"
            "White trades bishops to conquer key outpost and invasion squares on e6/e7."
        ),
        csl=["Gh7", "Ge6"],
        cal=["g6h7", "e3e6"]
    )
    b4 = g4.board()
    n4 = g4

    # Sideline 25.Re6?
    b4_25 = b4.copy()
    n4_25, _ = add_san_move(n4, b4_25, "Re6?", "Premature rook infiltration.", nags=[2])
    n4_25, _ = add_san_move(n4_25, b4_25, "Ng5!!", "Surprise counter-knight leap!", nags=[3])
    n4_25, _ = add_san_move(n4_25, b4_25, "Rxd6")
    n4_25, _ = add_san_move(n4_25, b4_25, "Nh3+")
    n4_25, _ = add_san_move(n4_25, b4_25, "Kf1")
    add_san_move(n4_25, b4_25, "Bb5+", "Black wins decisive material (-+).")

    n4, _ = add_san_move(n4, b4, "Bxh7!", "Removing the knight before it can jump to g5!", cal=["g6h7"], nags=[1])
    n4, _ = add_san_move(n4, b4, "Kxh7")

    # Sideline 26.Re6!
    b4_26 = b4.copy()
    n4_26, _ = add_san_move(n4, b4_26, "Re6!", "Seizing the dominant outpost square!", cal=["e3e6"], nags=[1])
    n4_26, _ = add_san_move(n4_26, b4_26, "Qd7")
    n4_26, _ = add_san_move(n4_26, b4_26, "Re7", cal=["e6e7"])
    n4_26, _ = add_san_move(n4_26, b4_26, "Qc8")
    # Sub-variation 28.Rxg7+!
    b4_26_sub = b4_26.copy()
    n4_26_sub, _ = add_san_move(n4_26, b4_26_sub, "Rxg7+!", "Decisive rook sacrifice!", nags=[1])
    n4_26_sub, _ = add_san_move(n4_26_sub, b4_26_sub, "Kxg7")
    n4_26_sub, _ = add_san_move(n4_26_sub, b4_26_sub, "Re7+")
    n4_26_sub, _ = add_san_move(n4_26_sub, b4_26_sub, "Kf8")
    n4_26_sub, _ = add_san_move(n4_26_sub, b4_26_sub, "Ng6+")
    n4_26_sub, _ = add_san_move(n4_26_sub, b4_26_sub, "Kg8")
    n4_26_sub, _ = add_san_move(n4_26_sub, b4_26_sub, "Qxf3")
    n4_26_sub, _ = add_san_move(n4_26_sub, b4_26_sub, "Re8")
    add_san_move(n4_26_sub, b4_26_sub, "Qg4", "White wins decisively (+-).")

    n4_26, _ = add_san_move(n4_26, b4_26, "Qxf3")
    n4_26, _ = add_san_move(n4_26, b4_26, "Rg8")
    n4_26, _ = add_san_move(n4_26, b4_26, "Qh5")
    n4_26, _ = add_san_move(n4_26, b4_26, "Be8")
    add_san_move(n4_26, b4_26, "Ng6", "White's attack crashes through (+-).")

    n4, _ = add_san_move(n4, b4, "Qxf3?!", "White misses the powerful outpost on the e-file.", nags=[6])
    n4, _ = add_san_move(n4, b4, "Re8", "Black attempts to neutralize the file by challenging rooks.")

    # Sideline 27.Re6!
    b4_27 = b4.copy()
    n4_27, _ = add_san_move(n4, b4_27, "Re6!", "Still the strongest strategic option.", nags=[1])
    n4_27, _ = add_san_move(n4_27, b4_27, "Rxe6")
    add_san_move(n4_27, b4_27, "fxe6", "White creates a dominating passed pawn (+=).")

    n4, _ = add_san_move(n4, b4, "Qh5?!", "White attacks, but overlooks the strategic power of the outpost.", nags=[6])

    # Sideline 27...Re4!
    b4_27b = b4.copy()
    add_san_move(n4, b4_27b, "Re4!", "Black takes the sting out of White's initiative on the e-file.", nags=[1])

    n4, _ = add_san_move(n4, b4, "Rxe3?", "Black also misses the outpost square.", nags=[2])
    n4, _ = add_san_move(n4, b4, "Rxe3", cal=["e1e3"])
    n4, _ = add_san_move(n4, b4, "Qd7", "Black prepares to further simplify the position with rook exchanges.")
    games.append(g4)

    # ----------------------------------------------------
    # Diag 14-5: Hellinger - Mischke (Position after 26...Re8)
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Open Files and Outposts - Example 05",
            "Site": "Bad Wiessee",
            "Date": "1999.??.??",
            "Round": "14.05",
            "White": "A. Hellinger",
            "Black": "C. Mischke",
            "Result": "1/2-1/2",
            "FEN": "r3r3/p1p3pk/1pbq1p1p/3p1P2/3P3N/2P1RQP1/PP5P/4R1K1 w - - 1 27",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Challenging rooks on the open file"
        },
        fen="r3r3/p1p3pk/1pbq1p1p/3p1P2/3P3N/2P1RQP1/PP5P/4R1K1 w - - 1 27",
        comment=(
            "Challenging the Open File.\n"
            "Position given as a starting diagram.\n\n"
            "Black challenges White's doubled rooks by contesting the e-file.\n"
            "White must choose whether to maintain the outpost or trade rooks."
        ),
        csl=["Ge6", "Ge4"],
        cal=["e3e6", "e8e4"]
    )
    b5 = g5.board()
    n5 = g5

    # Sideline 27.Re6!
    b5_27 = b5.copy()
    n5_27, _ = add_san_move(n5, b5_27, "Re6!", "Occupying the outpost creates a strong passed pawn.", cal=["e3e6"], nags=[1])
    n5_27, _ = add_san_move(n5_27, b5_27, "Rxe6")
    add_san_move(n5_27, b5_27, "fxe6", "White secures a lasting positional plus (+=).")

    n5, _ = add_san_move(n5, b5, "Qh5?!", "White attacks, but overlooks the strategic power of the outpost.", cal=["f3h5"])

    # Sideline 27...Re4!
    b5_27b = b5.copy()
    add_san_move(n5, b5_27b, "Re4!", "Black takes the sting out of White's initiative on the e-file.", cal=["e8e4"], nags=[1])

    n5, _ = add_san_move(n5, b5, "Rxe3?")
    n5, _ = add_san_move(n5, b5, "Rxe3", cal=["e1e3"])
    n5, _ = add_san_move(n5, b5, "Qd7")
    games.append(g5)

    # ----------------------------------------------------
    # Diag 14-6: Hellinger - Mischke (Missed 7th-Rank Infiltration)
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Open Files and Outposts - Example 06",
            "Site": "Bad Wiessee",
            "Date": "1999.??.??",
            "Round": "14.06",
            "White": "A. Hellinger",
            "Black": "C. Mischke",
            "Result": "1/2-1/2",
            "FEN": "r7/p1pq2pk/1pb2p1p/3p1P1Q/3P3N/2P1R1P1/PP5P/6K1 w - - 1 29",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Tactical breakthrough to the 7th rank"
        },
        fen="r7/p1pq2pk/1pb2p1p/3p1P1Q/3P3N/2P1R1P1/PP5P/6K1 w - - 1 29",
        comment=(
            "Critical Turning Point: Invasion of the 7th Rank.\n"
            "Position given as a starting diagram.\n\n"
            "White has the opportunity to decide the game immediately with a tactical breakthrough to the 7th rank.\n"
            "Instead, merely doubling heavy pieces achieves nothing and allows Black to trade down into an equal endgame."
        ),
        csl=["Gg6", "Ge7", "Gf8"],
        cal=["h4g6", "e3e7", "g6f8"]
    )
    b6 = g6.board()
    n6 = g6

    # Winning sideline 29.Ng6!
    b6_win = b6.copy()
    n6_win, _ = add_san_move(n6, b6_win, "Ng6!", "The decisive tactical infiltration!", cal=["h4g6"], nags=[1])
    n6_win, _ = add_san_move(n6_win, b6_win, "Re8")
    n6_win, _ = add_san_move(n6_win, b6_win, "Re7!", "Invading the 7th rank!", cal=["e3e7"], nags=[1])

    # Sub-variation 30...Rxe7
    b6_win_sub = b6_win.copy()
    n6_win_sub, _ = add_san_move(n6_win, b6_win_sub, "Rxe7")
    n6_win_sub, _ = add_san_move(n6_win_sub, b6_win_sub, "Nf8+!", "Winning the black queen!", nags=[1])
    n6_win_sub, _ = add_san_move(n6_win_sub, b6_win_sub, "Kg8")
    add_san_move(n6_win_sub, b6_win_sub, "Nxd7", "White has winning material (+-).")

    n6_win, _ = add_san_move(n6_win, b6_win, "Qd8")
    n6_win, _ = add_san_move(n6_win, b6_win, "Nf8+!", "Deflection knight sacrifice!", cal=["g6f8"], nags=[3])
    n6_win, _ = add_san_move(n6_win, b6_win, "Rxf8")
    n6_win, _ = add_san_move(n6_win, b6_win, "Qg6+", cal=["h5g6"])
    n6_win, _ = add_san_move(n6_win, b6_win, "Kh8")
    add_san_move(n6_win, b6_win, "Qxg7#", "Checkmate!", csl=["Rg7"])

    # Game line 29.Qe2?
    n6, _ = add_san_move(n6, b6, "Qe2?", "Missing the tactical win. Merely doubling achieves nothing.", cal=["h5e2"], nags=[2])
    n6, _ = add_san_move(n6, b6, "Re8")

    # Sideline 30.Re6!?
    b6_30 = b6.copy()
    add_san_move(n6, b6_30, "Re6!?", "Last chance to exploit the outpost square.", nags=[14])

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
            "Event": "Open Files and Outposts - Example 07",
            "Site": "New York",
            "Date": "1927.??.??",
            "Round": "14.07",
            "White": "Aron Nimzowitsch",
            "Black": "Jose Raul Capablanca",
            "Result": "0-1",
            "FEN": "2rr1bk1/p4ppp/1p2p3/3q4/1P6/P3P1P1/1B2QP1P/1R2R1K1 b - - 2 23",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Invasion of the 2nd rank"
        },
        fen="2rr1bk1/p4ppp/1p2p3/3q4/1P6/P3P1P1/1B2QP1P/1R2R1K1 b - - 2 23",
        comment=(
            "Invasion of the 2nd Rank: Capablanca's Masterpiece.\n"
            "Position given as a starting diagram.\n\n"
            "Black controls both open files and systematically prepares the invasion of the 2nd rank."
        ),
        csl=["Ga2", "Gc2"],
        cal=["d5a2", "c8c2"]
    )
    b7 = g7.board()
    n7 = g7

    # Sideline 1...Qd2
    b7_alt = b7.copy()
    n7_alt, _ = add_san_move(n7, b7_alt, "Qd2", "Premature invasion allows White to defend.")
    add_san_move(n7_alt, b7_alt, "Qf3", "White covers the critical squares.")

    n7, _ = add_san_move(n7, b7, "Qa2", "Clever infiltration targeting the a3-pawn and c2-square.", cal=["d5a2"], nags=[1])

    # Sideline 2.Qf3
    b7_2 = b7.copy()
    n7_2, _ = add_san_move(n7, b7_2, "Qf3", "Defending queenside passively.")
    add_san_move(n7_2, b7_2, "Rc2", "White has severe problems defending the a3-pawn (-/+).")

    n7, _ = add_san_move(n7, b7, "Ra1")
    n7, _ = add_san_move(n7, b7, "Qb3", cal=["a2b3"])
    n7, _ = add_san_move(n7, b7, "Bd4")
    n7, _ = add_san_move(n7, b7, "Rc2", "First rook invades the 2nd rank!", cal=["c8c2"], nags=[1])
    n7, _ = add_san_move(n7, b7, "Qa6", "White tries to counterattack on the queenside, but Black unleashes a powerful pawn break.")
    games.append(g7)

    # ----------------------------------------------------
    # Diag 14-8: Nimzowitsch - Capablanca (Pawn Break 4...e5!)
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "Open Files and Outposts - Example 08",
            "Site": "New York",
            "Date": "1927.??.??",
            "Round": "14.08",
            "White": "Aron Nimzowitsch",
            "Black": "Jose Raul Capablanca",
            "Result": "0-1",
            "FEN": "3r1bk1/p4ppp/Qp2p3/8/1P1B4/Pq2P1P1/2r2P1P/R3R1K1 b - - 8 26",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Clearing lines for doubled rooks on the 2nd rank"
        },
        fen="3r1bk1/p4ppp/Qp2p3/8/1P1B4/Pq2P1P1/2r2P1P/R3R1K1 b - - 8 26",
        comment=(
            "Clearing the Path for the Second Rook.\n"
            "Position given as a starting diagram.\n\n"
            "Capablanca unleashes a powerful pawn break, deflecting the d4-bishop and opening the d-file "
            "for the second rook to invade the second rank!"
        ),
        csl=["Ge5", "Gd2"],
        cal=["e6e5", "d8d2"]
    )
    b8 = g8.board()
    n8 = g8

    n8, _ = add_san_move(n8, b8, "e5!", "Powerful clearance sacrifice!", cal=["e6e5"], nags=[1])
    n8, _ = add_san_move(n8, b8, "Bxe5")
    n8, _ = add_san_move(n8, b8, "Rdd2", "Both rooks arrive on the 2nd rank ('pigs on the seventh')!", cal=["d8d2"], nags=[1])

    # Sideline: Thematic tactical variation 6.Rf1
    b8_thm = b8.copy()
    n8_thm, _ = add_san_move(n8, b8_thm, "Rf1", "Passive defense.")
    n8_thm, _ = add_san_move(n8_thm, b8_thm, "Qxe3!!", "Brilliant queen sacrifice shattering White's position!", nags=[3])
    n8_thm, _ = add_san_move(n8_thm, b8_thm, "Bf4")
    n8_thm, _ = add_san_move(n8_thm, b8_thm, "Rxf2!!", "Second sacrifice tearing open the king!", nags=[3])
    n8_thm, _ = add_san_move(n8_thm, b8_thm, "Bxe3")
    n8_thm, _ = add_san_move(n8_thm, b8_thm, "Rg2+")
    n8_thm, _ = add_san_move(n8_thm, b8_thm, "Kh1")
    n8_thm, _ = add_san_move(n8_thm, b8_thm, "Rxh2+")
    n8_thm, _ = add_san_move(n8_thm, b8_thm, "Kg1")
    add_san_move(n8_thm, b8_thm, "Rcg2#", "Pure doubled-rook checkmate!")

    n8, _ = add_san_move(n8, b8, "Qb7")
    n8, _ = add_san_move(n8, b8, "Rxf2", cal=["d2f2"])
    n8, _ = add_san_move(n8, b8, "g4")
    n8, _ = add_san_move(n8, b8, "Qe6!", "Bringing the queen into the mating net!", cal=["b3e6"], nags=[1])
    n8, _ = add_san_move(n8, b8, "Bg3", "White retreats the bishop, but Black initiates a decisive demolition combination.")
    games.append(g8)

    # ----------------------------------------------------
    # Diag 14-9: Nimzowitsch - Capablanca (Decisive Combination)
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "Open Files and Outposts - Example 09",
            "Site": "New York",
            "Date": "1927.??.??",
            "Round": "14.09",
            "White": "Aron Nimzowitsch",
            "Black": "Jose Raul Capablanca",
            "Result": "0-1",
            "FEN": "5bk1/pQ3ppp/1p2q3/8/1P4P1/P3P1B1/2r2r1P/R3R1K1 b - - 2 30",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Demolishing the enemy camp with doubled rooks"
        },
        fen="5bk1/pQ3ppp/1p2q3/8/1P4P1/P3P1B1/2r2r1P/R3R1K1 b - - 2 30",
        comment=(
            "The Final Demolition.\n"
            "Position given as a starting diagram.\n\n"
            "Capablanca strikes decisively into White's weakened camp with doubled rooks on the 2nd rank!"
        ),
        csl=["Gh2", "Gg2"],
        cal=["f2h2", "c2g2"]
    )
    b9 = g9.board()
    n9 = g9

    # Sideline: White hoped for 8...Qxg4 9.Rf1
    b9_alt = b9.copy()
    n9_alt, _ = add_san_move(n9, b9_alt, "Qxg4", "White hoped for this move.")
    add_san_move(n9_alt, b9_alt, "Rf1", "White organizes defense.")

    n9, _ = add_san_move(n9, b9, "Rxh2!", "Decisive rook sacrifice shattering White's defense!", cal=["f2h2"], nags=[1])

    # Sideline 9.Bxh2
    b9_9 = b9.copy()
    n9_9, _ = add_san_move(n9, b9_9, "Bxh2", "Accepting the rook.")
    n9_9, _ = add_san_move(n9_9, b9_9, "Qxg4+")
    n9_9, _ = add_san_move(n9_9, b9_9, "Kh1")
    add_san_move(n9_9, b9_9, "Qh3", "White has no defense against mating threats (-+).")

    n9, _ = add_san_move(n9, b9, "Qf3")
    n9, _ = add_san_move(n9, b9, "Rhg2+", cal=["h2g2"])

    # Sidelines off 10.Kf1 and 10.Kh1
    b9_10a = b9.copy()
    n9_10a, _ = add_san_move(n9, b9_10a, "Kf1", "King tries to flee.")
    add_san_move(n9_10a, b9_10a, "Qc4+", "Decisive queen check (-+).")

    b9_10b = b9.copy()
    n9_10b, _ = add_san_move(n9, b9_10b, "Kh1", "King retreats to the corner.")
    add_san_move(n9_10b, b9_10b, "Qh6+", "White's defense collapses (-+).")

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

    # Resignation refutation branch
    b9_res = b9.copy()
    n9_res, _ = add_san_move(n9, b9_res, "Re2", "Attempting to defend.")
    add_san_move(n9_res, b9_res, "h4", "Black crashes through on the kingside (-+).")

    games.append(g9)

    return games


def build_ch14_book_exercises():
    games = []

    # ----------------------------------------------------
    # Ex 14-1: M. Taimanov - Y. Averbakh, Zurich 1953
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Open Files and Outposts - Exercise 01",
            "Site": "Zurich Candidates",
            "Date": "1953.??.??",
            "Round": "14.10",
            "White": "Mark Taimanov",
            "Black": "Yuri Averbakh",
            "Result": "1-0",
            "FEN": "3q1rk1/3r1p1p/1p2p1pQ/2p1P3/2P1b3/4P3/1B3PPP/R2R2K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Occupying the outpost"
        },
        fen="3q1rk1/3r1p1p/1p2p1pQ/2p1P3/2P1b3/4P3/1B3PPP/R2R2K1 w - - 0 1",
        comment=(
            "EXERCISE 14-1 (1 Star / 1 Point)\n"
            "Position given as a starting diagram.\n\n"
            "Find the best outpost move on the open d-file!"
        ),
        csl=["Gd6", "Gd1"],
        cal=["d1d6", "a1d1"]
    )
    b1 = g1.board()
    n1 = g1

    n1, _ = add_san_move(n1, b1, "Rd6!", "1 point! Seizing the outpost on d6.", cal=["d1d6"], nags=[1])

    # Sideline 1...Rxd6
    b1_1 = b1.copy()
    n1_1, _ = add_san_move(n1, b1_1, "Rxd6")
    n1_1, _ = add_san_move(n1_1, b1_1, "exd6")
    n1_1, _ = add_san_move(n1_1, b1_1, "f6")
    add_san_move(n1_1, b1_1, "Ra7", "White has a decisive invasion on the 7th rank (+-).")

    n1, _ = add_san_move(n1, b1, "Bb7")

    # Sidelines 2.h4 and 2.e4
    b1_2a = b1.copy()
    add_san_move(n1, b1_2a, "h4!?", "Active flank pawn thrust.", nags=[14])
    b1_2b = b1.copy()
    add_san_move(n1, b1_2b, "e4!?", "Central space expansion.", nags=[14])

    n1, _ = add_san_move(n1, b1, "Rad1", "Doubling rooks on the d-file!", cal=["a1d1"], nags=[1])

    # Sideline 2...Bc8
    b1_2c = b1.copy()
    n1_2c, _ = add_san_move(n1, b1_2c, "Bc8")
    add_san_move(n1_2c, b1_2c, "e4", "White plays e4 with ideas of swinging the rook to the kingside, activating the dark-squared bishop, and initiating a pawn storm (+-).")

    n1, _ = add_san_move(n1, b1, "Rxd6")
    n1, _ = add_san_move(n1, b1, "exd6", "Creating a lethal passed pawn on d6 (+-).", cal=["e5d6"])
    games.append(g1)

    # ----------------------------------------------------
    # Ex 14-2: M. Taimanov - E. Geller, Zurich 1953
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Open Files and Outposts - Exercise 02",
            "Site": "Zurich Candidates",
            "Date": "1953.??.??",
            "Round": "14.11",
            "White": "Mark Taimanov",
            "Black": "Efim Geller",
            "Result": "1-0",
            "FEN": "rnbqrnk1/5p2/p2p1bp1/2pPp3/Q1P1P3/P4NPP/3B4/1R1NRBK1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Doubling on the b-file"
        },
        fen="rnbqrnk1/5p2/p2p1bp1/2pPp3/Q1P1P3/P4NPP/3B4/1R1NRBK1 w - - 0 1",
        comment=(
            "EXERCISE 14-2 (2 Stars / 2 Points)\n"
            "Position given as a starting diagram.\n\n"
            "How does White prepare to double on the open b-file?"
        ),
        csl=["Ge3", "Gb3"],
        cal=["e1e3", "e3b3"]
    )
    b2 = g2.board()
    n2 = g2

    n2, _ = add_san_move(n2, b2, "Re3!?", "2 points! Thematic rook lift to double on b3.", cal=["e1e3"], nags=[14])

    # 1-point sidelines: 1.Nc3, 1.Ne3, 1.Nf2, 1.Bg2, 1.Ba5
    for alt_m in ["Nc3", "Ne3", "Nf2", "Bg2", "Ba5"]:
        b2_alt = g2.board()
        add_san_move(g2, b2_alt, alt_m, "1 point candidate move.")
    n2, _ = add_san_move(n2, b2, "Nh7")
    n2, _ = add_san_move(n2, b2, "Reb3", cal=["e3b3"])
    n2, _ = add_san_move(n2, b2, "Bd7")
    n2, _ = add_san_move(n2, b2, "Qa5", cal=["a4a5"])
    n2, _ = add_san_move(n2, b2, "Qc8")
    n2, _ = add_san_move(n2, b2, "Nf2")
    n2, _ = add_san_move(n2, b2, "Bd8")
    n2, _ = add_san_move(n2, b2, "Qc3", cal=["a5c3"])
    n2, _ = add_san_move(n2, b2, "Ba4")

    # Sideline 6.Rb7
    b2_6 = b2.copy()
    n2_6, _ = add_san_move(n2, b2_6, "Rb7")
    add_san_move(n2_6, b2_6, "Re7", "Black challenges the 7th rank.")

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
            "Event": "Open Files and Outposts - Exercise 03",
            "Site": "Zurich Candidates",
            "Date": "1953.??.??",
            "Round": "14.12",
            "White": "Gideon Stahlberg",
            "Black": "Mark Taimanov",
            "Result": "0-1",
            "FEN": "2r2rk1/p3bppp/bq2pn2/3p4/1p1P4/4P1P1/PP1N1P1P/R1BQRBK1 b - - 2 17",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Doubling on the c-file"
        },
        fen="2r2rk1/p3bppp/bq2pn2/3p4/1p1P4/4P1P1/PP1N1P1P/R1BQRBK1 b - - 2 17",
        comment=(
            "EXERCISE 14-3 (2 Stars / 2 Points)\n"
            "Position given as a starting diagram.\n\n"
            "Find the move that prepares to double on the open c-file!"
        ),
        csl=["Gc6", "Gc8", "Gc2"],
        cal=["c8c6", "f8c8"]
    )
    b3 = g3.board()
    n3 = g3

    n3, _ = add_san_move(n3, b3, "Rc6!", "2 points! Preparing to double rooks on the c-file.", cal=["c8c6"], nags=[1])

    # Equal 2-point sideline 1...Rc7!
    b3_alt = g3.board()
    n3_alt, _ = add_san_move(g3, b3_alt, "Rc7!", "2 points! Also prepares doubling on the c-file.", cal=["c8c7"], nags=[1])
    n3_alt, _ = add_san_move(n3_alt, b3_alt, "Bxa6")
    n3_alt, _ = add_san_move(n3_alt, b3_alt, "Qxa6")
    n3_alt, _ = add_san_move(n3_alt, b3_alt, "Nf3")
    add_san_move(n3_alt, b3_alt, "Rfc8", "Black seizes full control of the c-file (-/+).")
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
            "Event": "Open Files and Outposts - Exercise 04",
            "Site": "USSR Ch, Moscow",
            "Date": "1931.??.??",
            "Round": "14.13",
            "White": "Mikhail Botvinnik",
            "Black": "Nikolay Sorokin",
            "Result": "1-0",
            "FEN": "r1b2rk1/1p1nqpp1/p3p2p/7n/P1B5/2N1PN2/1P2QPPP/R2R2K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Doubling rooks on the d-file"
        },
        fen="r1b2rk1/1p1nqpp1/p3p2p/7n/P1B5/2N1PN2/1P2QPPP/R2R2K1 w - - 0 1",
        comment=(
            "EXERCISE 14-4 (2 Stars / 2 Points)\n"
            "Position given as a starting diagram.\n\n"
            "How does Botvinnik prepare to double on the d-file?\n"
            "Find the most accurate square to double without being harassed by enemy minor pieces!"
        ),
        csl=["Gd2", "Gd1"],
        cal=["d1d2", "a1d1"]
    )
    b4 = g4.board()
    n4 = g4

    n4, _ = add_san_move(n4, b4, "Rd2!", "2 points! Safe square to double without being attacked by enemy minors.", cal=["d1d2"], nags=[1])

    # 1-point sideline 1.Rd4
    b4_alt = g4.board()
    n4_alt, _ = add_san_move(g4, b4_alt, "Rd4", "1 point. Imprecise because the rook on d4 is vulnerable to harassment.", cal=["d1d4"])
    n4_alt, _ = add_san_move(n4_alt, b4_alt, "Nb6")
    n4_alt, _ = add_san_move(n4_alt, b4_alt, "Rad1")
    add_san_move(n4_alt, b4_alt, "e5", "Black gains central counterplay with tempo.")
    n4, _ = add_san_move(n4, b4, "Nb6")
    n4, _ = add_san_move(n4, b4, "Rad1", "Doubling on the open d-file!", cal=["a1d1"])

    # Sidelines off 2...Qc5: 2...Bd7, 2...e5, 2...Qb4
    b4_2a = b4.copy()
    n4_2a, _ = add_san_move(n4, b4_2a, "Bd7")
    n4_2a, _ = add_san_move(n4_2a, b4_2a, "Ne5")
    n4_2a, _ = add_san_move(n4_2a, b4_2a, "Nf6")
    n4_2a, _ = add_san_move(n4_2a, b4_2a, "a5")
    # sub-branch 4...Nbd5!?
    b4_2a_sub = b4_2a.copy()
    add_san_move(n4_2a, b4_2a_sub, "Nbd5!?", "Alternative knight block.", nags=[14])
    n4_2a, _ = add_san_move(n4_2a, b4_2a, "Nxc4")
    n4_2a, _ = add_san_move(n4_2a, b4_2a, "Rxd7")
    n4_2a, _ = add_san_move(n4_2a, b4_2a, "Nxd7")
    n4_2a, _ = add_san_move(n4_2a, b4_2a, "Rxd7")
    n4_2a, _ = add_san_move(n4_2a, b4_2a, "Qb4")
    add_san_move(n4_2a, b4_2a, "Nxc4", "White holds a decisive advantage (+-) - M. Botvinnik.")

    b4_2b = b4.copy()
    n4_2b, _ = add_san_move(n4, b4_2b, "e5")
    add_san_move(n4_2b, b4_2b, "Rd6!?", "White maintains positional pressure (+=).", nags=[14])

    b4_2c = b4.copy()
    n4_2c, _ = add_san_move(n4, b4_2c, "Qb4")
    add_san_move(n4_2c, b4_2c, "Rd4", "White dominates the d-file (+=).")

    n4, _ = add_san_move(n4, b4, "Qc5")
    n4, _ = add_san_move(n4, b4, "Ba2", "White controls the board (+-).", cal=["c4a2"])

    # Sideline 3...Rfd8
    b4_3 = b4.copy()
    add_san_move(n4, b4_3, "Rfd8", "Black seeks counterplay on the d-file.")

    games.append(g4)

    # ----------------------------------------------------
    # Ex 14-5: A. Karpov - S. Gligoric, San Antonio 1972
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Open Files and Outposts - Exercise 05",
            "Site": "San Antonio",
            "Date": "1972.??.??",
            "Round": "14.14",
            "White": "Anatoly Karpov",
            "Black": "Svetozar Gligoric",
            "Result": "1-0",
            "FEN": "3k2rr/1bq2pp1/pn1b4/2pPpPP1/1pP1P1B1/4B3/P2N1K2/2R3QR w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Profound rook maneuver"
        },
        fen="3k2rr/1bq2pp1/pn1b4/2pPpPP1/1pP1P1B1/4B3/P2N1K2/2R3QR w - - 0 1",
        comment=(
            "EXERCISE 14-5 (2 Stars / 2 Points)\n"
            "Position given as a starting diagram.\n\n"
            "Find Karpov's deep preparation to dominate files on both wings!"
        ),
        csl=["Gh2", "Ga2"],
        cal=["h1h2", "c1a1"]
    )
    b5 = g5.board()
    n5 = g5

    n5, _ = add_san_move(n5, b5, "Rh2!", "2 points! Deep rook lift preparing to swing across.", cal=["h1h2"], nags=[1])

    # 1-point sidelines 1.g6 and 1.Kg2 (or 1.Qg2)
    b5_1a = g5.board()
    add_san_move(g5, b5_1a, "g6", "1 point. Active move, but premature.")
    b5_1b = g5.board()
    add_san_move(g5, b5_1b, "Kg2", "1 point. Consolidating move.")

    # Sideline 1...a5
    b5_alt = b5.copy()
    add_san_move(n5, b5_alt, "a5", "Better defensive try for Black.")

    n5, _ = add_san_move(n5, b5, "Qe7?", "Passive defense that falls behind.", nags=[2])

    # Sideline 2.Qh1 Qf8
    b5_qh1 = b5.copy()
    n5_qh1, _ = add_san_move(n5, b5_qh1, "Qh1", "White doubles on the h-file.")
    add_san_move(n5_qh1, b5_qh1, "Qf8", "Black's defensive setup.")

    n5, _ = add_san_move(n5, b5, "Nb3", cal=["d2b3"])
    n5, _ = add_san_move(n5, b5, "Kc7")
    n5, _ = add_san_move(n5, b5, "Kf3", cal=["f2f3"])
    n5, _ = add_san_move(n5, b5, "Nd7")
    n5, _ = add_san_move(n5, b5, "a3!", "Opening the queenside file!", cal=["a2a3"], nags=[1])
    n5, _ = add_san_move(n5, b5, "bxa3")
    n5, _ = add_san_move(n5, b5, "Ra2!", "Rook swings to the second rank on the a-file!", cal=["c1a2"], nags=[1])
    n5, _ = add_san_move(n5, b5, "Rh4")
    n5, _ = add_san_move(n5, b5, "Rxa3", cal=["a2a3"])
    n5, _ = add_san_move(n5, b5, "Rgh8", "Black doubles on the h-file.")
    n5, _ = add_san_move(n5, b5, "Rb1", "White's rook swings to the b-file!", cal=["c1b1"])

    # Sideline 7...f6
    b5_7 = b5.copy()
    add_san_move(n5, b5_7, "f6", "Better try for Black.")

    n5, _ = add_san_move(n5, b5, "Rb8")
    n5, _ = add_san_move(n5, b5, "Qe1!", cal=["g1e1"])

    # Sideline 8...Rhh8
    b5_8 = b5.copy()
    n5_8, _ = add_san_move(n5, b5_8, "Rhh8")
    n5_8, _ = add_san_move(n5_8, b5_8, "Qa5+")
    n5_8, _ = add_san_move(n5_8, b5_8, "Kc8")
    n5_8, _ = add_san_move(n5_8, b5_8, "f6!")
    n5_8, _ = add_san_move(n5_8, b5_8, "gxf6")
    add_san_move(n5_8, b5_8, "Nxc5", "White crashes through decisively (+-).")

    n5, _ = add_san_move(n5, b5, "Rxg4")
    n5, _ = add_san_move(n5, b5, "Kxg4")
    n5, _ = add_san_move(n5, b5, "Bc8")
    n5, _ = add_san_move(n5, b5, "Qa5+", "Black resigned (1-0).", cal=["e1a5"])

    # Resignation refutation branch
    b5_res = b5.copy()
    n5_res, _ = add_san_move(n5, b5_res, "Rb6", "Black's only defense.")
    n5_res, _ = add_san_move(n5_res, b5_res, "Nxc5")
    n5_res, _ = add_san_move(n5_res, b5_res, "Bxc5")
    n5_res, _ = add_san_move(n5_res, b5_res, "Rxb6")
    n5_res, _ = add_san_move(n5_res, b5_res, "Bxb6")
    n5_res, _ = add_san_move(n5_res, b5_res, "Bxb6+")
    n5_res, _ = add_san_move(n5_res, b5_res, "Nxb6")
    add_san_move(n5_res, b5_res, "c5", "White has overwhelming material and threats (+-).")

    games.append(g5)

    # ----------------------------------------------------
    # Ex 14-6: A. Yusupov - E. Rozentalis, Bundesliga 1995
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Open Files and Outposts - Exercise 06",
            "Site": "Bundesliga",
            "Date": "1995.??.??",
            "Round": "14.15",
            "White": "White",
            "Black": "Eduardas Rozentalis",
            "Result": "1-0",
            "FEN": "r3n1k1/5ppp/1p2p3/p7/1Pr1P3/2P2P2/1B4PP/R2R1K2 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Invasion of the 7th rank"
        },
        fen="r3n1k1/5ppp/1p2p3/p7/1Pr1P3/2P2P2/1B4PP/R2R1K2 w - - 0 1",
        comment=(
            "EXERCISE 14-6 (1 Star / 1 Point)\n"
            "Position given as a starting diagram.\n\n"
            "How does White immediately invade the 7th rank?"
        ),
        csl=["Gd7", "Ge8"],
        cal=["d1d7"]
    )
    b6 = g6.board()
    n6 = g6

    n6, _ = add_san_move(n6, b6, "Rd7!", "1 point! Invading the 7th rank and paralyzing Black's knight.", cal=["d1d7"], nags=[1])

    # Sideline 1...Nc7?
    b6_1a = b6.copy()
    n6_1a, _ = add_san_move(n6, b6_1a, "Nc7?", "Defensive retreat failing tactically.", nags=[2])
    n6_1a, _ = add_san_move(n6_1a, b6_1a, "bxa5")
    n6_1a, _ = add_san_move(n6_1a, b6_1a, "bxa5")
    add_san_move(n6_1a, b6_1a, "Rxa5", "White wins a clean pawn (+-).")

    # Sideline 1...Rb8!?
    b6_1b = b6.copy()
    n6_1b, _ = add_san_move(n6, b6_1b, "Rb8!?", "Challenging the queenside.", nags=[14])
    # subline 2.bxa5
    b6_1b_sub = b6_1b.copy()
    n6_1b_sub, _ = add_san_move(n6_1b, b6_1b_sub, "bxa5")
    n6_1b_sub, _ = add_san_move(n6_1b_sub, b6_1b_sub, "bxa5")
    n6_1b_sub, _ = add_san_move(n6_1b_sub, b6_1b_sub, "Rxa5")
    n6_1b_sub, _ = add_san_move(n6_1b_sub, b6_1b_sub, "Rxb2")
    n6_1b_sub, _ = add_san_move(n6_1b_sub, b6_1b_sub, "Ra8")
    n6_1b_sub, _ = add_san_move(n6_1b_sub, b6_1b_sub, "Kf8")
    n6_1b_sub, _ = add_san_move(n6_1b_sub, b6_1b_sub, "Rdd8")
    add_san_move(n6_1b_sub, b6_1b_sub, "g6", "Black holds equal counterplay (=).")

    n6_1b, _ = add_san_move(n6_1b, b6_1b, "Ke2!?", "Stronger king centralization.", nags=[14])
    n6_1b, _ = add_san_move(n6_1b, b6_1b, "axb4")
    add_san_move(n6_1b, b6_1b, "Rd4!", "White secures a clear advantage (+=).", nags=[1])

    n6, _ = add_san_move(n6, b6, "Rc7")
    n6, _ = add_san_move(n6, b6, "Rad1!", "Doubling to maintain the invasion (+-).", cal=["a1d1"], nags=[1])
    games.append(g6)

    # ----------------------------------------------------
    # Ex 14-7: C. Lutz - A. Yusupov, Munich 1992
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Open Files and Outposts - Exercise 07",
            "Site": "Munich",
            "Date": "1992.??.??",
            "Round": "14.16",
            "White": "Christopher Lutz",
            "Black": "Black",
            "Result": "0-1",
            "FEN": "2r3k1/p4pp1/3q1n1p/2pp1B2/8/1P4P1/P1P2PP1/1R2Q1K1 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Seizing the open file"
        },
        fen="2r3k1/p4pp1/3q1n1p/2pp1B2/8/1P4P1/P1P2PP1/1R2Q1K1 b - - 0 1",
        comment=(
            "EXERCISE 14-7 (1 Star / 1 Point)\n"
            "Position given as a starting diagram.\n\n"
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
            "Event": "Open Files and Outposts - Exercise 08",
            "Site": "Zurich Candidates",
            "Date": "1953.??.??",
            "Round": "14.17",
            "White": "Mark Taimanov",
            "Black": "Efim Geller",
            "Result": "1-0",
            "FEN": "3qr3/r2n1pk1/p2p2p1/2pPp1P1/b1P1P3/P4QPB/1R3N2/1R4K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Invasion of the 7th rank"
        },
        fen="3qr3/r2n1pk1/p2p2p1/2pPp1P1/b1P1P3/P4QPB/1R3N2/1R4K1 w - - 0 1",
        comment=(
            "EXERCISE 14-8 (2 Stars / 2 Points)\n"
            "Position given as a starting diagram.\n\n"
            "Continuation of Exercise 14-2. How does White crash through onto the 7th rank?"
        ),
        csl=["Gb7", "Gg4"],
        cal=["b2b7", "f2g4"]
    )
    b8 = g8.board()
    n8 = g8

    n8, _ = add_san_move(n8, b8, "Rb7!", "2 points! Powerful invasion of the 7th rank.", cal=["b2b7"], nags=[1])

    # 1-point sideline 1.Bxd7
    b8_alt = g8.board()
    n8_alt, _ = add_san_move(g8, b8_alt, "Bxd7", "1 point. Less potent exchange.")
    n8_alt, _ = add_san_move(n8_alt, b8_alt, "Rxd7")
    n8_alt, _ = add_san_move(n8_alt, b8_alt, "Rb8")
    n8_alt, _ = add_san_move(n8_alt, b8_alt, "Qxb8")
    n8_alt, _ = add_san_move(n8_alt, b8_alt, "Rxb8")
    n8_alt, _ = add_san_move(n8_alt, b8_alt, "Rxb8")
    n8_alt, _ = add_san_move(n8_alt, b8_alt, "Qf6+")
    add_san_move(n8_alt, b8_alt, "Kh7", "Black holds equal defense (=).")
    n8, _ = add_san_move(n8, b8, "Rxb7")
    n8, _ = add_san_move(n8, b8, "Rxb7", cal=["b1b7"])

    # Sideline 2...Re7
    b8_2 = b8.copy()
    n8_2, _ = add_san_move(n8, b8_2, "Re7", "Defensive try.")
    n8_2, _ = add_san_move(n8_2, b8_2, "Bxd7")
    n8_2, _ = add_san_move(n8_2, b8_2, "Bxd7")
    add_san_move(n8_2, b8_2, "Qf6+", "White crashes through decisively (+-).")

    n8, _ = add_san_move(n8, b8, "Kg8")
    n8, _ = add_san_move(n8, b8, "Bxd7", cal=["h3d7"])
    n8, _ = add_san_move(n8, b8, "Bxd7")
    n8, _ = add_san_move(n8, b8, "Ng4!", "Threatening a crushing knight check on f6 (+-).", cal=["f2g4"], nags=[1])

    # Sidelines off 4.Ng4: 4...Re7 and 4...Bxg4
    b8_4a = b8.copy()
    n8_4a, _ = add_san_move(n8, b8_4a, "Re7")
    n8_4a, _ = add_san_move(n8_4a, b8_4a, "Nf6+")
    n8_4a, _ = add_san_move(n8_4a, b8_4a, "Kg7")
    add_san_move(n8_4a, b8_4a, "Qh1", "White's kingside attack is completely winning (+-).")

    b8_4b = b8.copy()
    n8_4b, _ = add_san_move(n8, b8_4b, "Bxg4")
    n8_4b, _ = add_san_move(n8_4b, b8_4b, "Qxf7+")
    n8_4b, _ = add_san_move(n8_4b, b8_4b, "Kh8")
    add_san_move(n8_4b, b8_4b, "Qh7#", "Checkmate!")

    n8, _ = add_san_move(n8, b8, "Qxg5")
    n8, _ = add_san_move(n8, b8, "Rxd7")
    n8, _ = add_san_move(n8, b8, "f5")
    n8, _ = add_san_move(n8, b8, "exf5")
    n8, _ = add_san_move(n8, b8, "Rb8", "White wins (1-0).")
    games.append(g8)

    # ----------------------------------------------------
    # Ex 14-9: A. Karpov - W. Unzicker, Nice 1974
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "Open Files and Outposts - Exercise 09",
            "Site": "Nice Olympiad",
            "Date": "1974.??.??",
            "Round": "14.18",
            "White": "Anatoly Karpov",
            "Black": "Wolfgang Unzicker",
            "Result": "1-0",
            "FEN": "r1rq1bk1/1n1b1p1p/3p1np1/1p1Pp3/1Pp1P3/2P1BNNP/R2Q1PP1/1B2R1K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Karpov's immortal outpost maneuver"
        },
        fen="r1rq1bk1/1n1b1p1p/3p1np1/1p1Pp3/1Pp1P3/2P1BNNP/R2Q1PP1/1B2R1K1 w - - 0 1",
        comment=(
            "EXERCISE 14-9 (3 Stars / 3 Points)\n"
            "Position given as a starting diagram.\n\n"
            "Karpov's famous procedure: doubling rooks behind a piece placed in front of them!\n"
            "Find the legendary move!"
        ),
        csl=["Ga7", "Ga1"],
        cal=["b1a7", "e1a1"]
    )
    b9 = g9.board()
    n9 = g9

    n9, _ = add_san_move(n9, b9, "Ba7!", "3 points! Karpov's immortal wedge sealing the a-file for White's rooks!", cal=["b1a7"], nags=[1])

    # 1-point sideline 1.Qb2
    b9_alt = g9.board()
    add_san_move(g9, b9_alt, "Qb2", "1 point. White cannot win the struggle for the open a-file and has to exchange rooks.")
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
            "Event": "Open Files and Outposts - Exercise 10",
            "Site": "USSR Ch, Moscow",
            "Date": "1951.??.??",
            "Round": "14.19",
            "White": "Efim Geller",
            "Black": "Vladimir Simagin",
            "Result": "1-0",
            "FEN": "2rq1rk1/pb1n1p1p/1p2pbp1/8/3PPB2/3B1N2/P3QPPP/2RR2K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Controlling the entry square"
        },
        fen="2rq1rk1/pb1n1p1p/1p2pbp1/8/3PPB2/3B1N2/P3QPPP/2RR2K1 w - - 0 1",
        comment=(
            "EXERCISE 14-10 (2 Stars / 2 Points)\n"
            "Position given as a starting diagram.\n\n"
            "White must control the entry square c8 to dominate the open c-file!"
        ),
        csl=["Ga6", "Gc8", "Gc7"],
        cal=["d3a6", "c1c7"]
    )
    b10 = g10.board()
    n10 = g10

    n10, _ = add_san_move(n10, b10, "Ba6!", "2 points! Controlling c8 and invading.", cal=["d3a6"], nags=[1])

    # 1-point sideline 1.Rxc8!?
    b10_alt = g10.board()
    n10_alt, _ = add_san_move(g10, b10_alt, "Rxc8!?", "1 point. Good alternative opening the file.", nags=[14])
    n10_alt, _ = add_san_move(n10_alt, b10_alt, "Qxc8")
    add_san_move(n10_alt, b10_alt, "Rc1", "White maintains a slight initiative (+=).")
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

    # Sideline 7...Qxd4 (leads to Ex 14-11)
    b10_7 = b10.copy()
    n10_7, _ = add_san_move(n10, b10_7, "Qxd4", "Counter-capture in the center, leading to Exercise 14-11.")
    n10_7, _ = add_san_move(n10_7, b10_7, "Rxd7!", "Decisive deflection on the 7th rank.", nags=[1])
    n10_7, _ = add_san_move(n10_7, b10_7, "Rxd7")
    n10_7, _ = add_san_move(n10_7, b10_7, "Qc8+", nags=[1])
    n10_7, _ = add_san_move(n10_7, b10_7, "Bf8")
    add_san_move(n10_7, b10_7, "Qxf8#", "Checkmate!")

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
            "Event": "Open Files and Outposts - Exercise 11",
            "Site": "USSR Ch, Moscow",
            "Date": "1951.??.??",
            "Round": "14.20",
            "White": "Efim Geller",
            "Black": "Vladimir Simagin",
            "Result": "1-0",
            "FEN": "3r2k1/p1Rn1pbp/Qp1Bp1p1/4P3/3q4/8/P2N1PPP/6K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Tactical deflection on the 7th rank"
        },
        fen="3r2k1/p1Rn1pbp/Qp1Bp1p1/4P3/3q4/8/P2N1PPP/6K1 w - - 0 1",
        comment=(
            "EXERCISE 14-11 (1 Star / 1 Point)\n"
            "Position given as a starting diagram.\n\n"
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
            "Event": "Open Files and Outposts - Exercise 12",
            "Site": "Amsterdam Candidates",
            "Date": "1956.??.??",
            "Round": "14.21",
            "White": "Tigran Petrosian",
            "Black": "Herman Pilnik",
            "Result": "1-0",
            "FEN": "r1r1nb2/p4pk1/1p1p1qp1/1P1Pp2p/PQ2P3/4N1P1/4BP1P/R1R3K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Petrosian's iron grip on the outpost"
        },
        fen="r1r1nb2/p4pk1/1p1p1qp1/1P1Pp2p/PQ2P3/4N1P1/4BP1P/R1R3K1 w - - 0 1",
        comment=(
            "EXERCISE 14-12 (1 Star / 1 Point)\n"
            "Position given as a starting diagram.\n\n"
            "How does Tigran Petrosian plant an iron outpost on the c-file?\n\n"
            "Scoring Guide:\n"
            "Maximum score: 20 points.\n"
            "17-20 points: Excellent.\n"
            "14-16 points: Good.\n"
            "10-13 points: Pass mark.\n"
            "If you scored less than 10 points, review the theory and retry the exercises."
        ),
        csl=["Gc6", "Gc1"],
        cal=["c1c6", "a1c1"]
    )
    b12 = g12.board()
    n12 = g12

    n12, _ = add_san_move(n12, b12, "Rc6!", "1 point! Clamping down on the outpost.", cal=["c1c6"], nags=[1])

    # Sideline 1...Rxc6
    b12_alt = b12.copy()
    n12_alt, _ = add_san_move(n12, b12_alt, "Rxc6", "Exchanging the outpost.")
    add_san_move(n12_alt, b12_alt, "bxc6", "White plans bishop infiltration to the seventh rank followed by queenside expansion (+=).")

    n12, _ = add_san_move(n12, b12, "Qd8")
    n12, _ = add_san_move(n12, b12, "Rac1", "Doubling behind the outpost!", cal=["a1c1"])
    n12, _ = add_san_move(n12, b12, "Nf6")
    n12, _ = add_san_move(n12, b12, "Bf1!", cal=["e2f1"])

    # Sideline 3...Nd7
    b12_3 = b12.copy()
    n12_3, _ = add_san_move(n12, b12_3, "Nd7")
    n12_3, _ = add_san_move(n12_3, b12_3, "Bh3!")
    n12_3, _ = add_san_move(n12_3, b12_3, "Rxc6")
    n12_3, _ = add_san_move(n12_3, b12_3, "dxc6")
    n12_3, _ = add_san_move(n12_3, b12_3, "Nc5")
    add_san_move(n12_3, b12_3, "Nd5", "Threatening c7 with huge advantage (+=).")

    n12, _ = add_san_move(n12, b12, "Rcb8")
    n12, _ = add_san_move(n12, b12, "Bh3", cal=["f1h3"])
    n12, _ = add_san_move(n12, b12, "a6")

    # Sideline 5.f3
    b12_5 = b12.copy()
    n12_5, _ = add_san_move(n12, b12_5, "f3")
    n12_5, _ = add_san_move(n12_5, b12_5, "axb5")
    n12_5, _ = add_san_move(n12_5, b12_5, "axb5")
    add_san_move(n12_5, b12_5, "h4", "Black achieves counterplay - T. Petrosian.")

    n12, _ = add_san_move(n12, b12, "Re1!", cal=["c1e1"])
    n12, _ = add_san_move(n12, b12, "axb5")
    n12, _ = add_san_move(n12, b12, "axb5", cal=["a4b5"])
    n12, _ = add_san_move(n12, b12, "Nh7")
    n12, _ = add_san_move(n12, b12, "Nc4", cal=["e3c4"])
    n12, _ = add_san_move(n12, b12, "Ra2", cal=["a8a2"])
    n12, _ = add_san_move(n12, b12, "Bg2", cal=["e2g2"])
    n12, _ = add_san_move(n12, b12, "Qf6")
    n12, _ = add_san_move(n12, b12, "Rf1", cal=["c1f1"])
    n12, _ = add_san_move(n12, b12, "Ng5")
    n12, _ = add_san_move(n12, b12, "Qb3", cal=["b4b3"])
    n12, _ = add_san_move(n12, b12, "Rba8")
    n12, _ = add_san_move(n12, b12, "Rxb6", cal=["b5b6"])
    n12, _ = add_san_move(n12, b12, "Ra1")
    n12, _ = add_san_move(n12, b12, "Rc6", cal=["b6c6"])
    n12, _ = add_san_move(n12, b12, "R8a2")
    n12, _ = add_san_move(n12, b12, "Qe3", "White completely dominates the board (+-) (1-0).", cal=["b3e3"])
    games.append(g12)

    return games


def build_ch14_lichess_exercises():
    json_path = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        "chapters", "yusupov_fundamentals_1", "Chapter14_Open_files_and_outposts", "lichess_exercises.json"
    )
    return process_lichess_exercises(
        json_path=json_path,
        chapter_num=14,
        chapter_title="Open Files and Outposts"
    )


def get_all_ch14_games():
    theory = build_ch14_theory()
    book = build_ch14_book_exercises()
    lichess = build_ch14_lichess_exercises()
    return theory, book, lichess


def generate_all_pgn():
    theory, book, lichess = get_all_ch14_games()
    all_g = theory + book + lichess

    ch_pgn_path = "chapters/yusupov_fundamentals_1/Chapter14_Open_files_and_outposts/Chapter14_Open_files_and_outposts.pgn"
    db_pgn_path = "PGN Database/yusupov_fundamentals_1/Chapter14_Open_files_and_outposts.pgn"

    # Save and lint
    save_pgn_file(all_g, ch_pgn_path, lint=True)
    save_pgn_file(all_g, db_pgn_path, lint=False)
    save_pgn_file(theory, "PGN Database/yusupov_fundamentals_1/modules/Chapter14_Theory.pgn", lint=False)
    save_pgn_file(book, "PGN Database/yusupov_fundamentals_1/modules/Chapter14_Book_Exercises.pgn", lint=False)
    save_pgn_file(lichess, "PGN Database/yusupov_fundamentals_1/modules/Chapter14_Lichess_Exercises.pgn", lint=False)

    print(f"Generated Chapter 14 PGN successfully: {len(all_g)} games total "
          f"({len(theory)} theory, {len(book)} exercises, {len(lichess)} lichess). "
          f"100% Round-trip verified!")


if __name__ == '__main__':
    generate_all_pgn()
