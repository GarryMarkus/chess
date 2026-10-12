"""
Chapter 5: Double Check - Complete PGN Generator
Theory (5-1 to 5-10), Book Exercises (ex5-1 to ex5-12), and Lichess Exercises (24)
Includes full explanations, coach's notes, variations, and visual board arrows.
"""

import os
import sys
import io
import chess
import chess.pgn

# Add tools to path if running directly
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pgn_utils import create_game, add_san_move, process_lichess_exercises


def build_ch05_theory():
    games = []

    # ----------------------------------------------------
    # Diag 5-1: A. Meek – N.N., USA 1855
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
            "FEN": "rn1qkbnr/ppp2ppp/8/8/4Np2/5b2/PPPPQ1PP/R1B1KB1R w KQkq - 0 7",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "5",
            "Section": "Theory",
            "Topic": "Mate by double check"
        },
        fen="rn1qkbnr/ppp2ppp/8/8/4Np2/5b2/PPPPQ1PP/R1B1KB1R w KQkq - 0 7",
        comment=(
            "CHAPTER 05: DOUBLE CHECK\n\n"
            "THEORY CONCEPT: MATE BY DOUBLE CHECK\n\n"
            "Double check is a simultaneous attack in which two pieces check the opposing king. "
            "This form of double attack can only be achieved via a discovered check.\n\n"
            "A double check is particularly dangerous for your opponent: the only move he can make is a king move! "
            "A mate by double check is also easily overlooked.\n\n"
            "Black hasn't seen the trap and captured on f3 with 6...Bxf3??."
        ),
        csl=["Ge2", "Ge4", "Ge8"],
        cal=["e2e8", "e4f6"]
    )
    b1 = g1.board()
    n1 = g1
    n1, _ = add_san_move(n1, b1, "Nf6#", "Double check and mate! The knight checks from f6 while unmasking the queen on e2.", csl=["Rf6", "Re2"], cal=["f6e8", "e2e8"], nags=[1])
    games.append(g1)

    # ----------------------------------------------------
    # Diag 5-2: H. Lohmann – R. Teschner, West German Ch 1950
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
            "FEN": "r1b1q1kr/ppNnb1pp/5n2/8/3P4/8/PPP2PPP/R1BQKB1R b KQ - 0 10",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "5",
            "Section": "Theory",
            "Topic": "Opening trap with double check"
        },
        fen="r1b1q1kr/ppNnb1pp/5n2/8/3P4/8/PPP2PPP/R1BQKB1R b KQ - 0 10",
        comment=(
            "1.e4 e6 2.d4 d5 3.Nc3 dxe4 4.Nxe4 Nd7 5.Nf3 Ngf6 6.Nfg5 Be7 7.Nxf7 Kxf7 8.Ng5+ Kg8 9.Nxe6 Qe8 10.Nxc7??\n\n"
            "A typical mistake: White was obviously only expecting a queen move, neglecting the lethal discovered line along the e-file."
        ),
        csl=["Ge8", "Ge7", "Ge1"],
        cal=["e7b4", "e8e1"]
    )
    b2 = g2.board()
    n2 = g2
    n2, _ = add_san_move(n2, b2, "Bb4#", "Double check and checkmate! The bishop checks from b4 while unmasking the queen on the e-file.", csl=["Rb4", "Re8"], cal=["b4e1", "e8e1"], nags=[1])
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
        comment=(
            "White launches a decisive mating assault by breaking open the long diagonal e5-h8."
        ),
        csl=["Gg7", "Ge5"],
        cal=["g1g7", "e5h8"]
    )
    b4 = g4.board()
    n4 = g4
    n4, _ = add_san_move(n4, b4, "Rxg7!!", "Breaking open the e5-h8 diagonal! (1.Qxf5 Rxf5 2.Bxf5 Qf8 is less clear).", csl=["Rg7"], cal=["g1g7"], nags=[3])
    n4, _ = add_san_move(n4, b4, "Bxc2", "Black captures the queen. (If 1...Rxg7 2.Qxf5 +-).", cal=["f5c2"])
    n4, _ = add_san_move(n4, b4, "Rg6+!", "Discovered check! But not 2.Rxf7+ Kg8 3.Rg7+ Kf8 4.Bxc2 which is less accurate.", cal=["g7g6"], nags=[1])
    n4, _ = add_san_move(n4, b4, "Kh7", "The king must step forward. (If 2...Rf6 3.Bxf6+ Kh7 4.Bxc2! +-).", cal=["h8h7"])
    n4, _ = add_san_move(n4, b4, "Bxc2!", "Eliminating the bishop. Black has no defence against the upcoming double checks.", cal=["b1c2"], nags=[1])
    n4, _ = add_san_move(n4, b4, "Nc4", "If 3...h5 4.Reg1 +-. White now unleashes two consecutive double checks!", cal=["b6c4"])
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
    n5, _ = add_san_move(n5, b5, "Qh7+!!", "Enticing the king onto the fatal d3-h7 diagonal. (1...Kf8 2.Qh8#).", csl=["Rh7"], cal=["g6h7"], nags=[3])
    n5, _ = add_san_move(n5, b5, "Kxh7", "Forced.", cal=["g8h7"])
    n5, _ = add_san_move(n5, b5, "Nf6+", "Double check! Knight on f6 and bishop on d3.", csl=["Rf6", "Rd3"], cal=["f6h7", "d3h7"], nags=[1])
    n5, _ = add_san_move(n5, b5, "Kh8", "Retreating. If 2...Kxh6 3.Rh3+ Kg5 4.Rg3+ Kxf6 5.Rg6#.", cal=["h7h8"])
    n5, _ = add_san_move(n5, b5, "Bxg7+!", "Decisive clearance sacrifice.", cal=["h6g7"], nags=[1])
    n5, _ = add_san_move(n5, b5, "Kxg7", "If 3...Rxg7 4.Rh3+ Bh5 5.Rxh5+ Rh7 6.Rxh7#.", cal=["h8g7"])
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
    n6, _ = add_san_move(n6, b6, "Ng4+!", "Beginning the combination. (If 2.Bxg4 Qxc6 -+).", cal=["f6g4"], nags=[1])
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
    n7, _ = add_san_move(n7, b7, "fxg6", "Threatening discovered check and mate. (2.Bg7+ only leads to a draw after 2...Kxg7 3.Qxg6+ Kh8 4.Qh6+ Kg8 5.Qg6+=).", cal=["f5g6"])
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
    n8, _ = add_san_move(n8, b8, "Qxc3+", "Greedily grabbing the knight. (1...Bg4 was better).", cal=["b2c3"])
    n8, _ = add_san_move(n8, b8, "Bd2!", "Blocking the check and setting up the trap.", cal=["c1d2"], nags=[1])
    n8, _ = add_san_move(n8, b8, "Qxc4??", "Black does not spot the trap with which we are already familiar! He had to play 2...Nd5 3.Bxc3 Bxd6 4.exd5 +/-.", cal=["c3c4"], nags=[4])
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
    n9, _ = add_san_move(n9, b9, "g3!", "Accurate defense! (1.h3?! Ne4+ 2.Kh2 Qxd6+ is less good. And certainly not 1.d7?? Nh3+ 2.Kh1 Qg1+ 3.Rxg1 Nf2# smothered mate!).", cal=["g2g3"], nags=[1])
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
    n2, _ = add_san_move(n2, b2, "Ke1", "3.Kg1 meets the same fate: 3...Rf1#.", cal=["f1e1"])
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
    n3, _ = add_san_move(n3, b3, "Rxe6!!", "Opening up the c4-g8 diagonal! (1...Qf7 2.Rg6+ hxg6 3.Qxf7#; 1...Nxe6 2.Bxe6++-).", csl=["Re6"], cal=["e1e6"], nags=[3])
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
    n4, _ = add_san_move(n4, b4, "Qxe5+!!", "Sacrificing the queen! (1.Rd7! also earns 1 point).", csl=["Re5"], cal=["e6e5"], nags=[3])
    n4, _ = add_san_move(n4, b4, "Nxe5", "If 1...Kf8 2.Rd8# or 1...Rf6 2.Bxf6++-.", cal=["g6e5"])
    n4, _ = add_san_move(n4, b4, "Bf6+!", "First double check! (1 point). But not 2.Bh6+? Kh8.", csl=["Rf6", "Rd6"], cal=["f6g7", "d6g6"], nags=[1])
    n4, _ = add_san_move(n4, b4, "Kh6", "If 2...Kf8 3.Rd8#.", cal=["g7h6"])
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
    n7, _ = add_san_move(n7, b7, "Ne8+", "Double check! Knight on e8 and queen on e5.", csl=["Re8", "Re5"], cal=["e8g7", "e5g7"])
    n7, _ = add_san_move(n7, b7, "Kh6", "If 2...Kg8 3.Qg7#.", cal=["g7h6"])
    n7, _ = add_san_move(n7, b7, "Qf4+", "Continuing the king hunt. (3...Kh5 4.Nf6#).", cal=["e5f4"])
    n7, _ = add_san_move(n7, b7, "g5", "Desperation block.", cal=["g6g5"])
    n7, _ = add_san_move(n7, b7, "Qf6+", "Driving the king into the open.", cal=["f4f6"])
    n7, _ = add_san_move(n7, b7, "Kh5", "Forced.", cal=["h6h5"])
    n7, _ = add_san_move(n7, b7, "Ng7+", "Decisive check! (1 point - total 2 points). Black resigned. After 5...Kh4 there comes 6.Qf2#.", cal=["e8g7"])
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
    n8, _ = add_san_move(n8, b8, "Bg5+", "Double check! (1 point). Black resigned. If 10...Kc7 11.Bd8#, and after 10...Ke8 11.Rd8#.", csl=["Rg5", "Rd1"], cal=["g5d8", "d1d8"])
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
    n9, _ = add_san_move(n9, b9, "Qd8+!!", "Decoy sacrifice! (If 1...Kf7 2.e6+ Kxe6 3.Nf4+ Kf7 4.Ne5#).", csl=["Rd8"], cal=["d4d8"], nags=[3])
    n9, _ = add_san_move(n9, b9, "Kxd8", "Forced.", cal=["e8d8"])
    n9, _ = add_san_move(n9, b9, "Bg5+", "Double check! (1 point).", csl=["Rg5", "Rd1"], cal=["g5d8", "d1d8"])
    n9, _ = add_san_move(n9, b9, "Ke8", "Retreat.", cal=["d8e8"])
    n9, _ = add_san_move(n9, b9, "Rd8+", "Driving the king into the open.", cal=["d1d8"])
    n9, _ = add_san_move(n9, b9, "Kf7", "Only move.", cal=["e8f7"])
    n9, _ = add_san_move(n9, b9, "e6+!", "Sacrificing the pawn to open lines! (1 point).", cal=["e5e6"], nags=[1])
    n9, _ = add_san_move(n9, b9, "Kxe6", "If 4...Kg6 5.Nf4#, or 4...Bxe6 5.Ne5#.", cal=["f7e6"])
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
    n10, _ = add_san_move(n10, b10, "Qd1+!!", "White resigned in view of 2.Kxd1 Ne3+ 3.Ke1 Rxd1#.", csl=["Rd1"], cal=["d3d1"], nags=[3])
    n10, _ = add_san_move(n10, b10, "Kxd1", "Forced capture.", cal=["e1d1"])
    n10, _ = add_san_move(n10, b10, "Ne3+", "Double check! Knight on e3 and rook on d8.", csl=["Re3", "Rd8"], cal=["e3d1", "d8d1"])
    n10, _ = add_san_move(n10, b10, "Ke1", "Only retreat.", cal=["d1e1"])
    n10, _ = add_san_move(n10, b10, "Rxd1#", "Checkmate! (1 point).", csl=["Rd1"], cal=["d8d1"])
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
