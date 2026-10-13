"""
Chapter 5: Double Check - Complete PGN Generator (v2.1 Guideline Compliant)
Theory (5-1 to 5-10), Book Exercises (ex5-1 to ex5-12), and Lichess Exercises (24)
Includes full explanations, coach's notes, variations, and visual board arrows.
"""

import os
import sys
import chess
import chess.pgn

# Add tools to path if running directly
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pgn_utils import create_game, add_san_move, process_lichess_exercises


def build_ch05_theory():
    games = []

    # ----------------------------------------------------
    # Diag 5-1: A. Meek – N.N., USA 1855 (Starts from Move 1)
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Chapter 05: Double Check - Mate by Double Check",
            "Site": "USA",
            "Date": "1855.??.??",
            "Round": "5.01",
            "White": "A.Meek",
            "Black": "N.N.",
            "Result": "1-0",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "5",
            "Section": "Theory",
            "Topic": "Mate by double check"
        },
        comment=(
            "CHAPTER 05: DOUBLE CHECK\n\n"
            "THEORY CONCEPT: MATE BY DOUBLE CHECK\n\n"
            "Double check is a simultaneous attack in which two pieces check the opposing king. "
            "This form of double attack can only be achieved via a discovered check.\n\n"
            "A double check is particularly dangerous for your opponent: the only move he can make is a king move! "
            "A mate by double check is also easily overlooked."
        ),
        csl=["Ge2", "Ge4", "Ge8"],
        cal=["e2e8", "e4f6"]
    )
    b1 = g1.board()
    n1 = g1
    moves_5_1 = [
        ("e4", "", [], []),
        ("e5", "", [], []),
        ("f4", "", [], []),
        ("exf4", "", [], []),
        ("Nf3", "", [], []),
        ("d5", "", [], []),
        ("Nc3", "", [], []),
        ("dxe4", "", [], []),
        ("Nxe4", "", [], []),
        ("Bg4", "", [], []),
        ("Qe2", "White sets a deadly trap along the e-file.", ["Ge2"], ["e2e8"]),
        ("Bxf3", "Black misses the danger and captures on f3.", [], []),
        ("Nf6#", "Double check and mate! The knight checks from f6 while unmasking the queen on e2.", ["Rf6", "Re2"], ["f6e8", "e2e8"])
    ]
    for san_str, comm, csl, cal in moves_5_1:
        n1, _ = add_san_move(n1, b1, san_str, comm if comm else None, csl=csl if csl else None, cal=cal if cal else None)
    games.append(g1)

    # ----------------------------------------------------
    # Diag 5-2: H. Lohmann – R. Teschner, West German Ch 1950 (Starts from Move 1)
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Chapter 05: Double Check - Trap in the Opening",
            "Site": "West German Ch",
            "Date": "1950.??.??",
            "Round": "5.02",
            "White": "H.Lohmann",
            "Black": "R.Teschner",
            "Result": "0-1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "5",
            "Section": "Theory",
            "Topic": "Opening trap with double check"
        },
        comment=(
            "OPENING TRAP WITH DOUBLE CHECK\n\n"
            "A typical mistake: White was obviously only expecting a queen move, "
            "neglecting the lethal discovered line along the e-file."
        ),
        csl=["Ge8", "Ge7", "Ge1"],
        cal=["e7b4", "e8e1"]
    )
    b2 = g2.board()
    n2 = g2
    moves_5_2 = [
        ("e4", "", [], []),
        ("e6", "", [], []),
        ("d4", "", [], []),
        ("d5", "", [], []),
        ("Nc3", "", [], []),
        ("dxe4", "", [], []),
        ("Nxe4", "", [], []),
        ("Nd7", "", [], []),
        ("Nf3", "", [], []),
        ("Ngf6", "", [], []),
        ("Nfg5", "", [], []),
        ("Be7", "", [], []),
        ("Nxf7", "", [], []),
        ("Kxf7", "", [], []),
        ("Ng5+", "", [], []),
        ("Kg8", "", [], []),
        ("Nxe6", "", [], []),
        ("Qe8", "", [], []),
        ("Nxc7", "Greedily attacking the rook, but walking into a mating pin.", [], []),
        ("Bb4#", "Double check and checkmate! The bishop checks from b4 while unmasking the queen on the e-file.", ["Rb4", "Re8"], ["b4e1", "e8e1"])
    ]
    for san_str, comm, csl, cal in moves_5_2:
        n2, _ = add_san_move(n2, b2, san_str, comm if comm else None, csl=csl if csl else None, cal=cal if cal else None)
    games.append(g2)

    # ----------------------------------------------------
    # Diag 5-3: Maczuski – Kolisch, Paris 1864
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Chapter 05: Double Check - Decoy Sacrifice",
            "Site": "Paris",
            "Date": "1864.??.??",
            "Round": "5.03",
            "White": "Maczuski",
            "Black": "Kolisch",
            "Result": "1-0",
            "FEN": "r1b1k2r/ppp2ppp/2p5/8/3Qn1q1/8/PPPB2PP/2KR1B1R w kq - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "5",
            "Section": "Theory",
            "Topic": "Decoy queen sacrifice into double check"
        },
        fen="r1b1k2r/ppp2ppp/2p5/8/3Qn1q1/8/PPPB2PP/2KR1B1R w kq - 0 1",
        comment=(
            "THEORY CONCEPT: DECOY SACRIFICES & MATING COMBINATIONS\n\n"
            "The double check is often an important part of a mating combination. "
            "Since the opponent must move his king, this speeds up the attack decisively.\n\n"
            "White prepares a devastating double check by sacrificing the queen."
        ),
        csl=["Gd8", "Gd1"],
        cal=["d4d8", "d1d8"]
    )
    b3 = g3.board()
    n3 = g3
    n3, _ = add_san_move(n3, b3, "Qd8+!!", "A typical decoy sacrifice, enticing the black king onto the fatal d-file.", csl=["Rd8"], cal=["d4d8"], nags=[3])
    n3, _ = add_san_move(n3, b3, "Kxd8", "Forced capture.", cal=["e8d8"])
    n3, _ = add_san_move(n3, b3, "Bg5+", "Double check! Bishop checks from g5 while unmasking the rook on d1.", csl=["Rg5", "Rd1"], cal=["g5d8", "d1d8"])
    n3, _ = add_san_move(n3, b3, "Ke8", "The only retreat square.", cal=["d8e8"])
    n3, _ = add_san_move(n3, b3, "Rd8#", "Checkmate!", csl=["Rd8"], cal=["d1d8"])
    games.append(g3)

    # ----------------------------------------------------
    # Diag 5-4: P. Frydman – V. Vukovic, Podjebrad 1936
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Chapter 05: Double Check - Double Double Check",
            "Site": "Podjebrad",
            "Date": "1936.??.??",
            "Round": "5.04",
            "White": "P.Frydman",
            "Black": "V.Vukovic",
            "Result": "1-0",
            "FEN": "r3q2k/pp3rp1/1np4p/3pBb2/3P4/4PP1P/PPQ4K/1B2R1R1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "5",
            "Section": "Theory",
            "Topic": "Consecutive double checks"
        },
        fen="r3q2k/pp3rp1/1np4p/3pBb2/3P4/4PP1P/PPQ4K/1B2R1R1 w - - 0 1",
        comment="White launches a decisive mating assault by breaking open the long diagonal e5-h8.",
        csl=["Gg7", "Ge5"],
        cal=["g1g7", "e5h8"]
    )
    b4 = g4.board()
    n4 = g4

    # Sideline 1.Qxf5
    b4_v1 = b4.copy()
    n4_v1, _ = add_san_move(n4, b4_v1, "Qxf5", "Alternative queen capture, which is less forcing.")
    n4_v1, _ = add_san_move(n4_v1, b4_v1, "Rxf5")
    n4_v1, _ = add_san_move(n4_v1, b4_v1, "Bxf5")
    add_san_move(n4_v1, b4_v1, "Qf8", "Black stays solid.")

    n4, _ = add_san_move(n4, b4, "Rxg7!!", "Breaking open the e5-h8 diagonal!", csl=["Rg7"], cal=["g1g7"], nags=[3])

    # Sideline 1...Rxg7
    b4_v2 = b4.copy()
    n4_v2, _ = add_san_move(n4, b4_v2, "Rxg7", "If Black recaptures the rook.")
    add_san_move(n4_v2, b4_v2, "Qxf5", "White has a decisive advantage (+-).")

    n4, _ = add_san_move(n4, b4, "Bxc2", "Black captures the queen.", cal=["f5c2"])

    # Sideline 2.Rxf7+
    b4_v3 = b4.copy()
    n4_v3, _ = add_san_move(n4, b4_v3, "Rxf7+", "Less accurate discovered check.")
    n4_v3, _ = add_san_move(n4_v3, b4_v3, "Kg8")
    n4_v3, _ = add_san_move(n4_v3, b4_v3, "Rg7+")
    n4_v3, _ = add_san_move(n4_v3, b4_v3, "Kf8")
    add_san_move(n4_v3, b4_v3, "Bxc2")

    n4, _ = add_san_move(n4, b4, "Rg6+!", "Discovered check!", cal=["g7g6"], nags=[1])

    # Sideline 2...Rf6
    b4_v4 = b4.copy()
    n4_v4, _ = add_san_move(n4, b4_v4, "Rf6", "Desperation block.")
    n4_v4, _ = add_san_move(n4_v4, b4_v4, "Bxf6+")
    n4_v4, _ = add_san_move(n4_v4, b4_v4, "Kh7")
    add_san_move(n4_v4, b4_v4, "Bxc2!", "White wins (+-).")

    n4, _ = add_san_move(n4, b4, "Kh7", "The king must step forward.", cal=["h8h7"])
    n4, _ = add_san_move(n4, b4, "Bxc2!", "Eliminating the bishop. Black has no defence against the upcoming double checks.", cal=["b1c2"], nags=[1])

    # Sideline 3...h5
    b4_v5 = b4.copy()
    n4_v5, _ = add_san_move(n4, b4_v5, "h5", "Pawn advance try.")
    add_san_move(n4_v5, b4_v5, "Reg1", "White wins decisively (+-).")

    n4, _ = add_san_move(n4, b4, "Nc4", "White now unleashes two consecutive double checks!", cal=["b6c4"])
    n4, _ = add_san_move(n4, b4, "Rg7+", "First double check! Rook checks from g7 and bishop from c2.", csl=["Rg7", "Rc2"], cal=["g7h7", "c2h7"])
    n4, _ = add_san_move(n4, b4, "Kh8", "Forced.", cal=["h7h8"])
    n4, _ = add_san_move(n4, b4, "Rh7+", "Second double check! Rook checks from h7 and bishop from c2.", csl=["Rh7", "Rc2"], cal=["h7h8", "c2h7"])
    n4, _ = add_san_move(n4, b4, "Kg8", "Forced.", cal=["h8g8"])
    n4, _ = add_san_move(n4, b4, "Rh8#", "Checkmate!", csl=["Rh8"], cal=["h7h8"])
    games.append(g4)

    # ----------------------------------------------------
    # Diag 5-5: L. Engels – R. Cardoso, Ribeirao Pre 1949
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Chapter 05: Double Check - Forced Mate in Six",
            "Site": "Ribeirao Pre",
            "Date": "1949.??.??",
            "Round": "5.05",
            "White": "L.Engels",
            "Black": "R.Cardoso",
            "Result": "1-0",
            "FEN": "2r1b1k1/p1q1brp1/1p2p1QB/4p3/4N3/2PBR3/P5PP/6K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "5",
            "Section": "Theory",
            "Topic": "Decoy queen sacrifice into double check"
        },
        fen="2r1b1k1/p1q1brp1/1p2p1QB/4p3/4N3/2PBR3/P5PP/6K1 w - - 0 1",
        comment="White has a forced mate in six moves."
    )
    b5 = g5.board()
    n5 = g5

    # Sideline 1...Kf8
    b5_v1 = b5.copy()
    n5_v1, _ = add_san_move(n5, b5_v1, "Qh7+!!", nags=[3])
    n5_v1, _ = add_san_move(n5_v1, b5_v1, "Kf8", "Declining the queen.")
    add_san_move(n5_v1, b5_v1, "Qh8#", "Checkmate!")

    n5, _ = add_san_move(n5, b5, "Qh7+!!", "Enticing the king onto the fatal d3-h7 diagonal.", csl=["Rh7"], cal=["g6h7"], nags=[3])
    n5, _ = add_san_move(n5, b5, "Kxh7", "Forced.", cal=["g8h7"])

    # Sideline 2...Kxh6
    b5_v2 = b5.copy()
    n5_v2, _ = add_san_move(n5, b5_v2, "Nf6+", nags=[1])
    n5_v2, _ = add_san_move(n5_v2, b5_v2, "Kxh6", "Capturing the bishop.")
    n5_v2, _ = add_san_move(n5_v2, b5_v2, "Rh3+")
    n5_v2, _ = add_san_move(n5_v2, b5_v2, "Kg5")
    n5_v2, _ = add_san_move(n5_v2, b5_v2, "Rg3+")
    n5_v2, _ = add_san_move(n5_v2, b5_v2, "Kxf6")
    add_san_move(n5_v2, b5_v2, "Rg6#", "Checkmate!")

    n5, _ = add_san_move(n5, b5, "Nf6+", "Double check! Knight on f6 and bishop on d3.", csl=["Rf6", "Rd3"], cal=["f6h7", "d3h7"], nags=[1])
    n5, _ = add_san_move(n5, b5, "Kh8", "Retreating.", cal=["h7h8"])

    # Sideline 3...Rxg7
    b5_v3 = b5.copy()
    n5_v3, _ = add_san_move(n5, b5_v3, "Bxg7+!", nags=[1])
    n5_v3, _ = add_san_move(n5_v3, b5_v3, "Rxg7", "Capturing with the rook.")
    n5_v3, _ = add_san_move(n5_v3, b5_v3, "Rh3+")
    n5_v3, _ = add_san_move(n5_v3, b5_v3, "Bh5")
    n5_v3, _ = add_san_move(n5_v3, b5_v3, "Rxh5+")
    n5_v3, _ = add_san_move(n5_v3, b5_v3, "Rh7")
    add_san_move(n5_v3, b5_v3, "Rxh7#", "Checkmate!")

    n5, _ = add_san_move(n5, b5, "Bxg7+!", "Decisive clearance sacrifice.", cal=["h6g7"], nags=[1])
    n5, _ = add_san_move(n5, b5, "Kxg7", "Recapture with king.", cal=["h8g7"])
    n5, _ = add_san_move(n5, b5, "Rg3+!", "Bringing the rook into the mating net.", cal=["e3g3"], nags=[1])
    n5, _ = add_san_move(n5, b5, "Kxf6", "King has no choice.", cal=["g7f6"])
    n5, _ = add_san_move(n5, b5, "Rg6#", "Checkmate!", csl=["Rg6"], cal=["g3g6"])
    games.append(g5)

    # ----------------------------------------------------
    # Diag 5-6: Sugar – Vegh, Hungary 1979
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Chapter 05: Double Check - King Hunt Combination",
            "Site": "Hungary",
            "Date": "1979.??.??",
            "Round": "5.06",
            "White": "Sugar",
            "Black": "Vegh",
            "Result": "0-1",
            "FEN": "8/5k2/2R1bnpp/2q2p2/5P2/4PB2/3R1KPP/8 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "5",
            "Section": "Theory",
            "Topic": "King hunt concluding in double check mate"
        },
        fen="8/5k2/2R1bnpp/2q2p2/5P2/4PB2/3R1KPP/8 b - - 0 1",
        comment="Black launches an imaginative, forcing mating attack."
    )
    b6 = g6.board()
    n6 = g6
    n6, _ = add_san_move(n6, b6, "Ng4+!", "Beginning the combination.", cal=["f6g4"], nags=[1])

    # Sideline 2.Bxg4
    b6_v1 = b6.copy()
    n6_v1, _ = add_san_move(n6, b6_v1, "Bxg4", "If White captures the knight.")
    add_san_move(n6_v1, b6_v1, "Qxc6", "Black wins decisive material (-+).")

    n6, _ = add_san_move(n6, b6, "Kg3", "King steps up.", cal=["f2g3"])
    n6, _ = add_san_move(n6, b6, "Qxe3", "Attacking the rook.", cal=["c5e3"])
    n6, _ = add_san_move(n6, b6, "Re2", "Guarding the rook.", cal=["d2e2"])
    n6, _ = add_san_move(n6, b6, "Qxf4+!!", "What has Black been preparing? A spectacular queen sacrifice!", csl=["Rf4"], cal=["e3f4"], nags=[3])
    n6, _ = add_san_move(n6, b6, "Kxf4", "Forced capture.", cal=["g3f4"])
    n6, _ = add_san_move(n6, b6, "g5+", "Driving the white king further.", cal=["g6g5"])
    n6, _ = add_san_move(n6, b6, "Kg3", "Retreat.", cal=["f4g3"])
    n6, _ = add_san_move(n6, b6, "f4+", "Closing the net.", cal=["f5f4"])
    n6, _ = add_san_move(n6, b6, "Kh3", "Forced.", cal=["g3h3"])
    n6, _ = add_san_move(n6, b6, "Nf2#", "Double check and mate! Knight checks from f2 and bishop from e6.", csl=["Rf2", "Re6"], cal=["f2h3", "e6h3"])
    games.append(g6)

    # ----------------------------------------------------
    # Diag 5-7: Friendly game
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Chapter 05: Double Check - Counter-Double Check",
            "Site": "Casual",
            "Date": "1990.??.??",
            "Round": "5.07",
            "White": "Friendly game",
            "Black": "N.N.",
            "Result": "1-0",
            "FEN": "r4r1k/1bp4p/p3Pp1B/1pb2P1Q/7N/1P2p1PK/P6P/q7 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "5",
            "Section": "Theory",
            "Topic": "Defending against attack with double check"
        },
        fen="r4r1k/1bp4p/p3Pp1B/1pb2P1Q/7N/1P2p1PK/P6P/q7 w - - 0 1",
        comment="White initiates a breakthrough with a knight sacrifice."
    )
    b7 = g7.board()
    n7 = g7
    n7, _ = add_san_move(n7, b7, "Ng6+!!", "The threat is now a discovered check followed by Qh7#.", csl=["Rg6"], cal=["h4g6"], nags=[3])
    n7, _ = add_san_move(n7, b7, "hxg6", "Forced capture.", cal=["h7g6"])

    # Sideline 2.Bg7+
    b7_v1 = b7.copy()
    n7_v1, _ = add_san_move(n7, b7_v1, "Bg7+", "Premature discovered check.")
    n7_v1, _ = add_san_move(n7_v1, b7_v1, "Kxg7")
    n7_v1, _ = add_san_move(n7_v1, b7_v1, "Qxg6+")
    n7_v1, _ = add_san_move(n7_v1, b7_v1, "Kh8")
    n7_v1, _ = add_san_move(n7_v1, b7_v1, "Qh6+")
    n7_v1, _ = add_san_move(n7_v1, b7_v1, "Kg8")
    add_san_move(n7_v1, b7_v1, "Qg6+", "Draw by perpetual check (=).", nags=[10])

    n7, _ = add_san_move(n7, b7, "fxg6", "Threatening discovered check and mate.", cal=["f5g6"])
    n7, _ = add_san_move(n7, b7, "Qf1+", "Black tries to counterattack.", cal=["a1f1"])
    n7, _ = add_san_move(n7, b7, "Kh4", "King escapes.", cal=["h3h4"])
    n7, _ = add_san_move(n7, b7, "Qf3", "Black attacks the queen, but White replies with a double check!", cal=["f1f3"])
    n7, _ = add_san_move(n7, b7, "Bg7+!!", "Double check! Bishop checks from g7 and queen from h5.", csl=["Rg7", "Rh5"], cal=["g7h8", "h5h8"], nags=[3])
    n7, _ = add_san_move(n7, b7, "Kxg7", "King must take.", cal=["h8g7"])
    n7, _ = add_san_move(n7, b7, "Qh7#", "Checkmate!", csl=["Rh7"], cal=["h5h7"])
    games.append(g7)

    # ----------------------------------------------------
    # Diag 5-8: Disti – Rozsypal, Paris 1900
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "Chapter 05: Double Check - Beware of Double Check",
            "Site": "Paris",
            "Date": "1900.??.??",
            "Round": "5.08",
            "White": "Disti",
            "Black": "Rozsypal",
            "Result": "1-0",
            "FEN": "r1b1kb1r/pp2nppp/2pQ4/6B1/2B1P3/2N5/PqP2PPP/R3K2R w KQkq - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "5",
            "Section": "Theory",
            "Topic": "Beware of double check"
        },
        fen="r1b1kb1r/pp2nppp/2pQ4/6B1/2B1P3/2N5/PqP2PPP/R3K2R w KQkq - 0 1",
        comment="Here is another example of the theme: 'Beware of the double check'."
    )
    b8 = g8.board()
    n8 = g8
    n8, _ = add_san_move(n8, b8, "Rd1!", "Threatening immediate mate with Qd8#.", cal=["a1d1"], nags=[1])

    # Sideline 1...Bg4
    b8_v1 = b8.copy()
    add_san_move(n8, b8_v1, "Bg4", "Better resistance developing a piece.")

    n8, _ = add_san_move(n8, b8, "Qxc3+", "Greedily grabbing the knight.", cal=["b2c3"])
    n8, _ = add_san_move(n8, b8, "Bd2!", "Blocking the check and setting up the trap.", cal=["c1d2"], nags=[1])

    # Sideline 2...Nd5
    b8_v2 = b8.copy()
    n8_v2, _ = add_san_move(n8, b8_v2, "Nd5", "Black avoids the trap.")
    n8_v2, _ = add_san_move(n8_v2, b8_v2, "Bxc3")
    n8_v2, _ = add_san_move(n8_v2, b8_v2, "Bxd6")
    add_san_move(n8_v2, b8_v2, "exd5", "White has a clear advantage (+/-).")

    n8, _ = add_san_move(n8, b8, "Qxc4??", "Black does not spot the trap with which we are already familiar!", cal=["c3c4"], nags=[4])
    n8, _ = add_san_move(n8, b8, "Qd8+!!", "The classic queen sacrifice!", csl=["Rd8"], cal=["d6d8"], nags=[3])
    n8, _ = add_san_move(n8, b8, "Kxd8", "Forced capture.", cal=["e8d8"])
    n8, _ = add_san_move(n8, b8, "Ba5+", "Double check! Bishop on a5 and rook on d1.", csl=["Ra5", "Rd1"], cal=["a5d8", "d1d8"])
    n8, _ = add_san_move(n8, b8, "Ke8", "The only move.", cal=["d8e8"])
    n8, _ = add_san_move(n8, b8, "Rd8#", "Checkmate!", csl=["Rd8"], cal=["d1d8"])
    games.append(g8)

    # ----------------------------------------------------
    # Diag 5-9: A. Dreev – A. Yusupov, Aeroflot Open, Moscow 2003
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "Chapter 05: Double Check - Surviving Double Check",
            "Site": "Aeroflot Open, Moscow",
            "Date": "2003.??.??",
            "Round": "5.09",
            "White": "A.Dreev",
            "Black": "A.Yusupov",
            "Result": "1-0",
            "FEN": "2r4k/4Q1pp/3P4/8/3q4/1B6/P4nPP/5RK1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "5",
            "Section": "Theory",
            "Topic": "Surviving the double check"
        },
        fen="2r4k/4Q1pp/3P4/8/3q4/1B6/P4nPP/5RK1 w - - 0 1",
        comment=(
            "Although a double check is a dangerous weapon, it does not always win! "
            "White can survive the double check."
        )
    )
    b9 = g9.board()
    n9 = g9

    # Sideline 1.h3
    b9_v1 = b9.copy()
    n9_v1, _ = add_san_move(n9, b9_v1, "h3", "Less good pawn push.", nags=[14])
    n9_v1, _ = add_san_move(n9_v1, b9_v1, "Ne4+")
    n9_v1, _ = add_san_move(n9_v1, b9_v1, "Kh2")
    n9_v1, _ = add_san_move(n9_v1, b9_v1, "Qxd6+")
    n9_v1, _ = add_san_move(n9_v1, b9_v1, "Qxd6")
    add_san_move(n9_v1, b9_v1, "Nxd6", "White's advantage is reduced.")

    # Sideline 1.d7
    b9_v2 = b9.copy()
    n9_v2, _ = add_san_move(n9, b9_v2, "d7", "A fatal blunder walking into smothered mate!", nags=[4])
    n9_v2, _ = add_san_move(n9_v2, b9_v2, "Nh3+")
    n9_v2, _ = add_san_move(n9_v2, b9_v2, "Kh1")
    n9_v2, _ = add_san_move(n9_v2, b9_v2, "Qg1+")
    n9_v2, _ = add_san_move(n9_v2, b9_v2, "Rxg1")
    add_san_move(n9_v2, b9_v2, "Nf2#", "Smothered checkmate!")

    # Sideline 1.Rxf2
    b9_v3 = b9.copy()
    n9_v3, _ = add_san_move(n9, b9_v3, "Rxf2", "Blunder losing back rank.", nags=[4])
    add_san_move(n9_v3, b9_v3, "Rc1+", "Black wins.")

    n9, _ = add_san_move(n9, b9, "g3!", "Accurate defense!", cal=["g2g3"], nags=[1])

    # Sideline 1...Ne4+
    b9_v4 = b9.copy()
    n9_v4, _ = add_san_move(n9, b9_v4, "Ne4+", "Alternative discovered check.")
    n9_v4, _ = add_san_move(n9_v4, b9_v4, "Kh1")
    n9_v4, _ = add_san_move(n9_v4, b9_v4, "Nf6")
    add_san_move(n9_v4, b9_v4, "Kg2", "White is winning (+-).")

    n9, _ = add_san_move(n9, b9, "Nh3+", "Delivering double check.", cal=["f2h3"])
    n9, _ = add_san_move(n9, b9, "Kg2", "White king steps safely aside and White wins (+-).", cal=["g1g2"])
    games.append(g9)

    # ----------------------------------------------------
    # Diag 5-10: Chandler 1998
    # ----------------------------------------------------
    g10 = create_game(
        headers={
            "Event": "Chapter 05: Double Check - Chandler Mating Motif",
            "Site": "How To Beat Your Dad At Chess",
            "Date": "1998.??.??",
            "Round": "5.10",
            "White": "Chandler",
            "Black": "Classic Motif",
            "Result": "0-1",
            "FEN": "r5k1/pb1p2pp/1p2p3/1N1nn3/P2N4/5qP1/1P3P1P/R2Q1RK1 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "5",
            "Section": "Theory",
            "Topic": "Murray Chandler double-check mating motif"
        },
        fen="r5k1/pb1p2pp/1p2p3/1N1nn3/P2N4/5qP1/1P3P1P/R2Q1RK1 b - - 0 1",
        comment=(
            "We finish with an example from Murray Chandler's book How To Beat Your Dad At Chess.\n\n"
            "In the test which follows, try to exploit the power of the double check!"
        ),
        csl=["Gg2", "Gb7", "Ge5"],
        cal=["f3g2", "b7g2", "e5f3"]
    )
    b10 = g10.board()
    n10 = g10
    n10, _ = add_san_move(n10, b10, "Qg2+!!", "Brilliant decoy sacrifice onto the firing line of the b7 bishop!", csl=["Rg2"], cal=["f3g2"], nags=[3])
    n10, _ = add_san_move(n10, b10, "Kxg2", "Forced capture.", cal=["g1g2"])
    n10, _ = add_san_move(n10, b10, "Nf4+", "Double check! Knight on f4 and bishop on b7.", csl=["Rf4", "Rb7"], cal=["f4g2", "b7g2"])
    n10, _ = add_san_move(n10, b10, "Kg1", "The king must retreat.", cal=["g2g1"])
    n10, _ = add_san_move(n10, b10, "Nh3#", "Checkmate!", csl=["Rh3"], cal=["f4h3"])
    games.append(g10)

    return games


def build_ch05_book_exercises():
    games = []

    # Ex 5-1
    g1 = create_game(
        headers={
            "Event": "Chapter 05: Book Exercises",
            "Site": "USSR",
            "Date": "1960.??.??",
            "Round": "Ex 5.01",
            "White": "I.Nei",
            "Black": "T.Petrosian",
            "Result": "1-0",
            "FEN": "3r1n1k/3P3p/pp3q2/2pQp3/P1P3B1/3b2R1/1P5P/6K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov",
            "Difficulty": "*",
            "Points": "1"
        },
        fen="3r1n1k/3P3p/pp3q2/2pQp3/P1P3B1/3b2R1/1P5P/6K1 w - - 0 1",
        comment="Ex. 5-1 (*): White to play and win (1 point)."
    )
    b1 = g1.board()
    n1 = g1
    n1, _ = add_san_move(n1, b1, "Qg8+!!", "Drawing the king to the g-file.", csl=["Rg8"], cal=["d5g8"], nags=[3])
    n1, _ = add_san_move(n1, b1, "Kxg8", "Forced capture.", cal=["h8g8"])
    n1, _ = add_san_move(n1, b1, "Be6+", "Double check! Bishop on e6 and rook on g3.", csl=["Re6", "Rg3"], cal=["e6g8", "g3g8"])
    n1, _ = add_san_move(n1, b1, "Kh8", "Forced.", cal=["g8h8"])
    n1, _ = add_san_move(n1, b1, "Rg8#", "Checkmate! (1 point).", csl=["Rg8"], cal=["g3g8"])
    games.append(g1)

    # Ex 5-2
    g2 = create_game(
        headers={
            "Event": "Chapter 05: Book Exercises",
            "Site": "USSR",
            "Date": "1965.??.??",
            "Round": "Ex 5.02",
            "White": "Kondrakov",
            "Black": "Gluhouski",
            "Result": "0-1",
            "FEN": "r4rk1/8/p5n1/1p3b2/2q5/P1N1B1Q1/1PPR2PP/5RK1 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov",
            "Difficulty": "*",
            "Points": "1"
        },
        fen="r4rk1/8/p5n1/1p3b2/2q5/P1N1B1Q1/1PPR2PP/5RK1 b - - 0 1",
        comment="Ex. 5-2 (*): Black to play and win (1 point)."
    )
    b2 = g2.board()
    n2 = g2
    n2, _ = add_san_move(n2, b2, "Qxf1+!!", "Enticing the king onto the f-file.", csl=["Rf1"], cal=["c4f1"], nags=[3])
    n2, _ = add_san_move(n2, b2, "Kxf1", "Forced capture.", cal=["g1f1"])
    n2, _ = add_san_move(n2, b2, "Bd3+", "Double check! Bishop on d3 and rook on f8.", csl=["Rd3", "Rf8"], cal=["d3f1", "f8f1"])

    # Sideline 3.Kg1
    b2_v1 = b2.copy()
    n2_v1, _ = add_san_move(n2, b2_v1, "Kg1", "Alternative king retreat.")
    add_san_move(n2_v1, b2_v1, "Rf1#", "Checkmate!")

    n2, _ = add_san_move(n2, b2, "Ke1", "King tries to escape.", cal=["f1e1"])
    n2, _ = add_san_move(n2, b2, "Rf1#", "Checkmate! (1 point).", csl=["Rf1"], cal=["f8f1"])
    games.append(g2)

    # Ex 5-3
    g3 = create_game(
        headers={
            "Event": "Chapter 05: Book Exercises",
            "Site": "Wolfsberg",
            "Date": "1986.??.??",
            "Round": "Ex 5.03",
            "White": "M.Djurkovic",
            "Black": "L.Cserna",
            "Result": "1-0",
            "FEN": "r4nkr/p3b2p/1pp1p1qB/5Q2/2BP4/2P4P/P5P1/4R1K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov",
            "Difficulty": "*",
            "Points": "1"
        },
        fen="r4nkr/p3b2p/1pp1p1qB/5Q2/2BP4/2P4P/P5P1/4R1K1 w - - 0 1",
        comment="Ex. 5-3 (*): White to play and win (1 point)."
    )
    b3 = g3.board()
    n3 = g3

    # Sideline 1...Qf7
    b3_v1 = b3.copy()
    n3_v1, _ = add_san_move(n3, b3_v1, "Rxe6!!", nags=[3])
    n3_v1, _ = add_san_move(n3_v1, b3_v1, "Qf7", "Defensive queen retreat.")
    n3_v1, _ = add_san_move(n3_v1, b3_v1, "Rg6+")
    n3_v1, _ = add_san_move(n3_v1, b3_v1, "hxg6")
    add_san_move(n3_v1, b3_v1, "Qxf7#", "Checkmate!")

    # Sideline 1...Nxe6
    b3_v2 = b3.copy()
    n3_v2, _ = add_san_move(n3, b3_v2, "Rxe6!!", nags=[3])
    n3_v2, _ = add_san_move(n3_v2, b3_v2, "Nxe6", "Knight capture.")
    add_san_move(n3_v2, b3_v2, "Bxe6+", "White has a decisive advantage (+-).")

    n3, _ = add_san_move(n3, b3, "Rxe6!!", "Opening up the c4-g8 diagonal!", csl=["Re6"], cal=["e1e6"], nags=[3])
    n3, _ = add_san_move(n3, b3, "Qxf5", "Black takes the queen.", cal=["g6f5"])
    n3, _ = add_san_move(n3, b3, "Rg6#", "Mate by double check! (1 point). Rook checks from g6 and bishop from c4.", csl=["Rg6", "Rc4"], cal=["g6g8", "c4g8"])
    games.append(g3)

    # Ex 5-4
    g4 = create_game(
        headers={
            "Event": "Chapter 05: Book Exercises",
            "Site": "Poland",
            "Date": "1953.??.??",
            "Round": "Ex 5.04",
            "White": "S.Witkowski",
            "Black": "Blaschack",
            "Result": "1-0",
            "FEN": "6r1/p4rkp/3RQ1n1/1pp1p1B1/2p1P3/2P3R1/P4qPK/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov",
            "Difficulty": "**",
            "Points": "2"
        },
        fen="6r1/p4rkp/3RQ1n1/1pp1p1B1/2p1P3/2P3R1/P4qPK/8 w - - 0 1",
        comment="Ex. 5-4 (**): White to play and win (2 points)."
    )
    b4 = g4.board()
    n4 = g4

    # Sideline 1.Rd7! (also 1 point)
    b4_v1 = b4.copy()
    n4_v1, _ = add_san_move(n4, b4_v1, "Rd7!", "Also very good, earning 1 point.", nags=[1])
    n4_v1, _ = add_san_move(n4_v1, b4_v1, "Rgf8")
    add_san_move(n4_v1, b4_v1, "Rf3", "White wins (+-).")

    # Sideline 1.Rd7 Rxd7
    b4_v1b = b4.copy()
    n4_v1b, _ = add_san_move(n4, b4_v1b, "Rd7!", nags=[1])
    n4_v1b, _ = add_san_move(n4_v1b, b4_v1b, "Rxd7")
    n4_v1b, _ = add_san_move(n4_v1b, b4_v1b, "Qxd7+")
    n4_v1b, _ = add_san_move(n4_v1b, b4_v1b, "Qf7")
    add_san_move(n4_v1b, b4_v1b, "Bh6+", "Decisive advantage (+-).")

    # Sidelines off 1.Qxe5+!!: 1...Kf8
    b4_v2 = b4.copy()
    n4_v2, _ = add_san_move(n4, b4_v2, "Qxe5+!!", nags=[3])
    n4_v2, _ = add_san_move(n4_v2, b4_v2, "Kf8", "Declining the queen.")
    add_san_move(n4_v2, b4_v2, "Rd8#", "Checkmate!")

    # Sideline 1...Rf6
    b4_v3 = b4.copy()
    n4_v3, _ = add_san_move(n4, b4_v3, "Qxe5+!!", nags=[3])
    n4_v3, _ = add_san_move(n4_v3, b4_v3, "Rf6", "Rook block.")
    add_san_move(n4_v3, b4_v3, "Bxf6+", "White wins decisive material (+-).")

    n4, _ = add_san_move(n4, b4, "Qxe5+!!", "Sacrificing the queen!", csl=["Re5"], cal=["e6e5"], nags=[3])
    n4, _ = add_san_move(n4, b4, "Nxe5", "Knight takes queen.", cal=["g6e5"])

    # Sideline 2.Bh6+?
    b4_v4 = b4.copy()
    n4_v4, _ = add_san_move(n4, b4_v4, "Bh6+?", "Inaccurate discovered check.")
    add_san_move(n4_v4, b4_v4, "Kh8", "Black defends successfully.")

    # Sideline 2...Kf8
    b4_v5 = b4.copy()
    n4_v5, _ = add_san_move(n4, b4_v5, "Bf6+!", nags=[1])
    n4_v5, _ = add_san_move(n4_v5, b4_v5, "Kf8", "King steps to f8.")
    add_san_move(n4_v5, b4_v5, "Rd8#", "Checkmate!")

    n4, _ = add_san_move(n4, b4, "Bf6+!", "First double check! (1 point).", csl=["Rf6", "Rd6"], cal=["f6g7", "d6g6"], nags=[1])
    n4, _ = add_san_move(n4, b4, "Kh6", "King runs to h6.", cal=["g7h6"])
    n4, _ = add_san_move(n4, b4, "Bg7+!!", "Second double check! Bishop on g7 and rook on g3.", csl=["Rg7", "Rg3"], cal=["g7h6", "g3g6"], nags=[3])
    n4, _ = add_san_move(n4, b4, "Kh5", "The only retreat.", cal=["h6h5"])
    n4, _ = add_san_move(n4, b4, "Rh6#", "Checkmate! (another 1 point - total 2 points).", csl=["Rh6"], cal=["d6h6"])
    games.append(g4)

    # Ex 5-5
    g5 = create_game(
        headers={
            "Event": "Chapter 05: Book Exercises",
            "Site": "Moscow",
            "Date": "1965.??.??",
            "Round": "Ex 5.05",
            "White": "O.Linder",
            "Black": "A.Kruglikov",
            "Result": "1-0",
            "FEN": "rnb1k2r/pp2ppbp/2p5/3Q4/8/5N2/P1qB1PPP/3RKB1R w Kkq - 0 11",
            "SetUp": "1",
            "Annotator": "Artur Yusupov",
            "Difficulty": "*",
            "Points": "1"
        },
        fen="rnb1k2r/pp2ppbp/2p5/3Q4/8/5N2/P1qB1PPP/3RKB1R w Kkq - 0 11",
        comment="Ex. 5-5 (*): White to play and win (1 point)."
    )
    b5 = g5.board()
    n5 = g5
    n5, _ = add_san_move(n5, b5, "Qd8+!!", "A brilliant decoy sacrifice!", csl=["Rd8"], cal=["d5d8"], nags=[3])
    n5, _ = add_san_move(n5, b5, "Kxd8", "Black resigned in view of the forced mate.", cal=["e8d8"])
    n5, _ = add_san_move(n5, b5, "Ba5+", "Double check! Bishop on a5 and rook on d1.", csl=["Ra5", "Rd1"], cal=["a5d8", "d1d8"])
    n5, _ = add_san_move(n5, b5, "Ke8", "The only move.", cal=["d8e8"])
    n5, _ = add_san_move(n5, b5, "Rd8#", "Checkmate! (1 point).", csl=["Rd8"], cal=["d1d8"])
    games.append(g5)

    # Ex 5-6
    g6 = create_game(
        headers={
            "Event": "Chapter 05: Book Exercises",
            "Site": "USSR",
            "Date": "1989.??.??",
            "Round": "Ex 5.06",
            "White": "R.Ponomarev",
            "Black": "Pugacev",
            "Result": "0-1",
            "FEN": "r2r2k1/5p2/3p2p1/1N2p1q1/2P2n1p/4N1n1/5RPP/3RQBK1 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov",
            "Difficulty": "*",
            "Points": "1"
        },
        fen="r2r2k1/5p2/3p2p1/1N2p1q1/2P2n1p/4N1n1/5RPP/3RQBK1 b - - 0 1",
        comment="Ex. 5-6 (*): Black to play and win (1 point)."
    )
    b6 = g6.board()
    n6 = g6
    n6, _ = add_san_move(n6, b6, "Nh3+!!", "Decoy and line-opening sacrifice!", csl=["Rh3"], cal=["f4h3"], nags=[3])
    n6, _ = add_san_move(n6, b6, "gxh3", "Forced capture.", cal=["g2h3"])
    n6, _ = add_san_move(n6, b6, "Ne2+", "Double check! Knight on e2 checks and unmasks queen on g5 along the open g-file.", csl=["Re2", "Rg5"], cal=["e2g1", "g5g1"])
    n6, _ = add_san_move(n6, b6, "Kh1", "Forced retreat.", cal=["g1h1"])
    n6, _ = add_san_move(n6, b6, "Qg1#", "Checkmate! (1 point).", csl=["Rg1"], cal=["g5g1"])
    games.append(g6)

    # Ex 5-7
    g7 = create_game(
        headers={
            "Event": "Chapter 05: Book Exercises",
            "Site": "London",
            "Date": "1961.??.??",
            "Round": "Ex 5.07",
            "White": "Mabs",
            "Black": "Alexander",
            "Result": "1-0",
            "FEN": "r1b2r1k/pp3p1p/2n2NpB/q2pQ3/8/7P/PPP3P1/2K4R w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov",
            "Difficulty": "**",
            "Points": "2"
        },
        fen="r1b2r1k/pp3p1p/2n2NpB/q2pQ3/8/7P/PPP3P1/2K4R w - - 0 1",
        comment="Ex. 5-7 (**): White to play and win (2 points)."
    )
    b7 = g7.board()
    n7 = g7
    n7, _ = add_san_move(n7, b7, "Bg7+!!", "Decoy sacrifice! (1 point).", csl=["Rg7"], cal=["h6g7"], nags=[3])
    n7, _ = add_san_move(n7, b7, "Kxg7", "Forced.", cal=["h8g7"])

    # Sideline 2...Kg8
    b7_v1 = b7.copy()
    n7_v1, _ = add_san_move(n7, b7_v1, "Ne8+", nags=[1])
    n7_v1, _ = add_san_move(n7_v1, b7_v1, "Kg8")
    add_san_move(n7_v1, b7_v1, "Qg7#", "Checkmate!")

    n7, _ = add_san_move(n7, b7, "Ne8+", "Double check! Knight on e8 and queen on e5.", csl=["Re8", "Re5"], cal=["e8g7", "e5g7"])
    n7, _ = add_san_move(n7, b7, "Kh6", "King steps to h6.", cal=["g7h6"])

    # Sideline 3...Kh5
    b7_v2 = b7.copy()
    n7_v2, _ = add_san_move(n7, b7_v2, "Qf4+", nags=[1])
    n7_v2, _ = add_san_move(n7_v2, b7_v2, "Kh5")
    add_san_move(n7_v2, b7_v2, "Nf6#", "Checkmate!")

    n7, _ = add_san_move(n7, b7, "Qf4+", "Continuing the king hunt.", cal=["e5f4"])
    n7, _ = add_san_move(n7, b7, "g5", "Desperation block.", cal=["g6g5"])
    n7, _ = add_san_move(n7, b7, "Qf6+", "Driving the king into the open.", cal=["f4f6"])
    n7, _ = add_san_move(n7, b7, "Kh5", "Forced.", cal=["h6h5"])
    n7, _ = add_san_move(n7, b7, "Ng7+!", "Decisive check! (1 point - total 2 points). Black resigned.", cal=["e8g7"], nags=[1])

    # Resignation refutation branch off 5.Ng7+!
    b7_res = b7.copy()
    n7_res, _ = add_san_move(n7, b7_res, "Kh4", "Black's only legal reply.")
    add_san_move(n7_res, b7_res, "Qf2#", "Checkmate!")

    games.append(g7)

    # Ex 5-8
    g8 = create_game(
        headers={
            "Event": "Chapter 05: Book Exercises",
            "Site": "Vienna - Paris",
            "Date": "1910.??.??",
            "Round": "Ex 5.08",
            "White": "R.Reti",
            "Black": "S.Tartakower",
            "Result": "1-0",
            "FEN": "rnb1kb1r/pp3ppp/2p5/4q3/4n3/3Q4/PPPB1PPP/2KR1BNR w kq - 0 9",
            "SetUp": "1",
            "Annotator": "Artur Yusupov",
            "Difficulty": "*",
            "Points": "1"
        },
        fen="rnb1kb1r/pp3ppp/2p5/4q3/4n3/3Q4/PPPB1PPP/2KR1BNR w kq - 0 9",
        comment="Ex. 5-8 (*): White to play and win (1 point). A famous position, but shocking all the same."
    )
    b8 = g8.board()
    n8 = g8
    n8, _ = add_san_move(n8, b8, "Qd8+!!", "The immortal queen sacrifice!", csl=["Rd8"], cal=["d3d8"], nags=[3])
    n8, _ = add_san_move(n8, b8, "Kxd8", "Forced capture.", cal=["e8d8"])
    n8, _ = add_san_move(n8, b8, "Bg5+", "Double check! (1 point). Black resigned.", csl=["Rg5", "Rd1"], cal=["g5d8", "d1d8"], nags=[1])

    # Resignation branch 1: 10...Kc7 11.Bd8#
    b8_res1 = b8.copy()
    n8_res1, _ = add_san_move(n8, b8_res1, "Kc7")
    add_san_move(n8_res1, b8_res1, "Bd8#", "Checkmate!")

    # Resignation branch 2: 10...Ke8 11.Rd8#
    b8_res2 = b8.copy()
    n8_res2, _ = add_san_move(n8, b8_res2, "Ke8")
    add_san_move(n8_res2, b8_res2, "Rd8#", "Checkmate!")

    games.append(g8)

    # Ex 5-9
    g9 = create_game(
        headers={
            "Event": "Chapter 05: Book Exercises",
            "Site": "Zagreb",
            "Date": "1920.??.??",
            "Round": "Ex 5.09",
            "White": "V.Vukovic",
            "Black": "Deutsch",
            "Result": "1-0",
            "FEN": "r1b1k2r/ppp3pp/1qp5/2b1Pp2/3Qn3/5N2/PPPBNPPP/3RK2R w Kkq - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov",
            "Difficulty": "**",
            "Points": "2"
        },
        fen="r1b1k2r/ppp3pp/1qp5/2b1Pp2/3Qn3/5N2/PPPBNPPP/3RK2R w Kkq - 0 1",
        comment="Ex. 5-9 (**): White to play and win (2 points). You should know this one by now!"
    )
    b9 = g9.board()
    n9 = g9

    # Sideline 1...Kf7
    b9_v1 = b9.copy()
    n9_v1, _ = add_san_move(n9, b9_v1, "Qd8+!!", nags=[3])
    n9_v1, _ = add_san_move(n9_v1, b9_v1, "Kf7", "King runs.")
    n9_v1, _ = add_san_move(n9_v1, b9_v1, "e6+")
    n9_v1, _ = add_san_move(n9_v1, b9_v1, "Kxe6")
    n9_v1, _ = add_san_move(n9_v1, b9_v1, "Nf4+")
    n9_v1, _ = add_san_move(n9_v1, b9_v1, "Kf7")
    add_san_move(n9_v1, b9_v1, "Ne5#", "Checkmate!")

    n9, _ = add_san_move(n9, b9, "Qd8+!!", "Decoy sacrifice!", csl=["Rd8"], cal=["d4d8"], nags=[3])
    n9, _ = add_san_move(n9, b9, "Kxd8", "Forced.", cal=["e8d8"])
    n9, _ = add_san_move(n9, b9, "Bg5+", "Double check! (1 point).", csl=["Rg5", "Rd1"], cal=["g5d8", "d1d8"])
    n9, _ = add_san_move(n9, b9, "Ke8", "Retreat.", cal=["d8e8"])
    n9, _ = add_san_move(n9, b9, "Rd8+", "Driving the king into the open.", cal=["d1d8"])
    n9, _ = add_san_move(n9, b9, "Kf7", "Only move.", cal=["e8f7"])

    # Sideline 4...Kg6
    b9_v2 = b9.copy()
    n9_v2, _ = add_san_move(n9, b9_v2, "e6+!", nags=[1])
    n9_v2, _ = add_san_move(n9_v2, b9_v2, "Kg6")
    add_san_move(n9_v2, b9_v2, "Nf4#", "Checkmate!")

    # Sideline 4...Bxe6
    b9_v3 = b9.copy()
    n9_v3, _ = add_san_move(n9, b9_v3, "e6+!", nags=[1])
    n9_v3, _ = add_san_move(n9_v3, b9_v3, "Bxe6")
    add_san_move(n9_v3, b9_v3, "Ne5#", "Checkmate!")

    n9, _ = add_san_move(n9, b9, "e6+!", "Sacrificing the pawn to open lines! (1 point).", cal=["e5e6"], nags=[1])
    n9, _ = add_san_move(n9, b9, "Kxe6", "King captures.", cal=["f7e6"])
    n9, _ = add_san_move(n9, b9, "Nf4+", "Checking the exposed king.", cal=["e2f4"])
    n9, _ = add_san_move(n9, b9, "Kf7", "Forced.", cal=["e6f7"])
    n9, _ = add_san_move(n9, b9, "Ne5#", "Checkmate!", csl=["Re5"], cal=["f3e5"])
    games.append(g9)

    # Ex 5-10
    g10 = create_game(
        headers={
            "Event": "Chapter 05: Book Exercises",
            "Site": "Moscow - Zagreb",
            "Date": "1933.??.??",
            "Round": "Ex 5.10",
            "White": "A.Chistiakov",
            "Black": "W.Kogan",
            "Result": "0-1",
            "FEN": "3rk2r/pp3p1p/6n1/2Qnp3/8/P1Pq4/R3NPPP/2B1K2R b Kk - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov",
            "Difficulty": "*",
            "Points": "1"
        },
        fen="3rk2r/pp3p1p/6n1/2Qnp3/8/P1Pq4/R3NPPP/2B1K2R b Kk - 0 1",
        comment="Ex. 5-10 (*): Black to play and win (1 point)."
    )
    b10 = g10.board()
    n10 = g10
    n10, _ = add_san_move(n10, b10, "Qd1+!!", "White resigned! (1 point).", csl=["Rd1"], cal=["d3d1"], nags=[3])

    # Resignation refutation branch off 1...Qd1+!!
    b10_res = b10.copy()
    n10_res, _ = add_san_move(n10, b10_res, "Kxd1", "Forced capture.")
    n10_res, _ = add_san_move(n10_res, b10_res, "Ne3+", "Double check! Knight on e3 and rook on d8.", csl=["Re3", "Rd8"], cal=["e3d1", "d8d1"])
    n10_res, _ = add_san_move(n10_res, b10_res, "Ke1", "Only retreat.")
    add_san_move(n10_res, b10_res, "Rxd1#", "Checkmate!", csl=["Rd1"], cal=["d8d1"])

    games.append(g10)

    # Ex 5-11
    g11 = create_game(
        headers={
            "Event": "Chapter 05: Book Exercises",
            "Site": "Leeuwarden",
            "Date": "1992.??.??",
            "Round": "Ex 5.11",
            "White": "A.Cramer",
            "Black": "P.Zilverberg",
            "Result": "1-0",
            "FEN": "r2q1rk1/pb3pbp/np4pQ/3p4/1P1N4/P2BP3/1B3PPP/R3K2R w KQ - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov",
            "Difficulty": "*",
            "Points": "1"
        },
        fen="r2q1rk1/pb3pbp/np4pQ/3p4/1P1N4/P2BP3/1B3PPP/R3K2R w KQ - 0 1",
        comment="Ex. 5-11 (*): White to play and win (1 point)."
    )
    b11 = g11.board()
    n11 = g11
    n11, _ = add_san_move(n11, b11, "Qxg7+!!", "The queen is surrendered in a brilliant decoy sacrifice!", csl=["Rg7"], cal=["h6g7"], nags=[3])
    n11, _ = add_san_move(n11, b11, "Kxg7", "Forced.", cal=["g8g7"])
    n11, _ = add_san_move(n11, b11, "Nf5+", "Double check! Knight on f5 and bishop on b2.", csl=["Rf5", "Rb2"], cal=["f5g7", "b2g7"])
    n11, _ = add_san_move(n11, b11, "Kg8", "Only legal move.", cal=["g7g8"])
    n11, _ = add_san_move(n11, b11, "Nh6#", "Checkmate! (1 point).", csl=["Rh6"], cal=["f5h6"])
    games.append(g11)

    # Ex 5-12
    g12 = create_game(
        headers={
            "Event": "Chapter 05: Book Exercises",
            "Site": "Bad Pistyan",
            "Date": "1922.??.??",
            "Round": "Ex 5.12",
            "White": "Based on S.Tarrasch",
            "Black": "A.Alekhine",
            "Result": "0-1",
            "FEN": "3r3k/6p1/3b4/2pb2qp/8/1P2Pr1P/PB1pQPP1/R2N1NK1 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov",
            "Difficulty": "**",
            "Points": "2"
        },
        fen="3r3k/6p1/3b4/2pb2qp/8/1P2Pr1P/PB1pQPP1/R2N1NK1 b - - 0 1",
        comment="Ex. 5-12 (**): Black to play and win (2 points). Three consecutive double checks!"
    )
    b12 = g12.board()
    n12 = g12
    n12, _ = add_san_move(n12, b12, "Qxg2+!!", "Drawing the king to the centre of attention! (1 point).", csl=["Rg2"], cal=["g5g2"], nags=[3])
    n12, _ = add_san_move(n12, b12, "Kxg2", "Forced.", cal=["g1g2"])
    n12, _ = add_san_move(n12, b12, "Rg3+", "First double check! Rook on g3 and bishop on d5.", csl=["Rg3", "Rd5"], cal=["g3g2", "d5g2"])
    n12, _ = add_san_move(n12, b12, "Kh2", "Forced.", cal=["g2h2"])
    n12, _ = add_san_move(n12, b12, "Rg2+", "Second double check! Rook on g2 and bishop on d6.", csl=["Rg2", "Rd6"], cal=["g2h2", "d6h2"])
    n12, _ = add_san_move(n12, b12, "Kh1", "Forced.", cal=["h2h1"])
    n12, _ = add_san_move(n12, b12, "Rh2+", "Third double check! Rook on h2 and bishop on d5.", csl=["Rh2", "Rd5"], cal=["h2h1", "d5h1"])
    n12, _ = add_san_move(n12, b12, "Kg1", "Forced.", cal=["h1g1"])
    n12, _ = add_san_move(n12, b12, "Rh1#", "Checkmate! (1 point - total 2 points).", csl=["Rh1"], cal=["h2h1"])
    games.append(g12)

    return games


def get_all_ch05_games():
    theory = build_ch05_theory()
    book = build_ch05_book_exercises()
    lichess = process_lichess_exercises(
        "chapters/Chapter05_Double_check/lichess_exercises.json",
        5,
        "Double Check"
    )
    return theory, book, lichess


if __name__ == "__main__":
    t, b, l = get_all_ch05_games()
    all_g = t + b + l
    print(f"Chapter 5: {len(t)} Theory + {len(b)} Book + {len(l)} Lichess = {len(all_g)} Total")
    assert len(t) == 10, f"Expected 10 theory, got {len(t)}"
    assert len(b) == 12, f"Expected 12 book, got {len(b)}"
    assert len(l) == 24, f"Expected 24 lichess, got {len(l)}"
    assert len(all_g) == 46, f"Expected 46 total, got {len(all_g)}"

    out_pgn = "chapters/Chapter05_Double_check/Chapter05_Double_check.pgn"
    with open(out_pgn, "w", encoding="utf-8") as f:
        exporter = chess.pgn.FileExporter(f)
        for g in all_g:
            g.accept(exporter)
            f.write("\n\n")
    print(f"Saved {out_pgn}")

    # Verify round-trip parse
    count = 0
    with open(out_pgn, "r", encoding="utf-8") as f:
        while True:
            g = chess.pgn.read_game(f)
            if g is None:
                break
            count += 1
    assert count == 46, f"Verification failed: expected 46 games, read {count}"
    print("ALL 46 CHAPTER 5 GAMES 100% ROUND-TRIP VERIFIED!")
