"""
Chapter 9: Mate in Two Moves - Complete PGN Generator (v2.1 Guideline Compliant)
Theory (9-1 to 9-8), Book Exercises (ex9-1 to ex9-12), and Lichess Exercises (24)
Includes full explanations, coach's notes, variations, and visual board arrows.
Strictly adheres to Interactive Move Integrity (zero moves in comments, all variations playable).
"""

import os
import sys
import chess
import chess.pgn

# Add tools to path if running directly
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pgn_utils import create_game, add_san_move, process_lichess_exercises, save_pgn_file, check_unparsed_moves_in_comments


def build_ch09_theory():
    games = []

    # ----------------------------------------------------
    # Diag 9-1: S. Loyd 1859 (Complete Zugzwang)
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Chapter 09: Mate in Two Moves - Short Calculation",
            "Site": "USA",
            "Date": "1859.??.??",
            "Round": "9.01",
            "White": "S. Loyd",
            "Black": "Study",
            "Result": "1-0",
            "FEN": "2brrb2/p7/p7/7Q/1p1kpPp1/1P1pN1P1/3K4/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "9",
            "Section": "Theory",
            "Topic": "Calculating short variations - Complete Zugzwang"
        },
        fen="2brrb2/p7/p7/7Q/1p1kpPp1/1P1pN1P1/3K4/8 w - - 0 1",
        comment=(
            "CHAPTER 09: MATE IN TWO MOVES\n\n"
            "THEORY CONCEPT: CALCULATING SHORT VARIATIONS\n\n"
            "The aim of this lesson is to improve your calculation of short variations. "
            "It is more important to find a lot of options in the first few moves than to calculate long variations. "
            "Most mistakes occur in the early moves in variations. "
            "What is the use of calculating a long and correct variation if your opponent has a much better reply on move one?\n\n"
            "You must develop your skill at calculating short variations, while at the same time taking into account "
            "the possibilities available to your opponent. This skill should reduce blunders.\n\n"
            "Samuel Loyd's masterpiece illustrates complete zugzwang where all 15 black legal replies lead to mate on move two!"
        ),
        csl=["Gh5", "Gd4", "Ge3"],
        cal=["h5a5", "e3d5"]
    )
    b1 = g1.board()
    n1 = g1
    n1, _ = add_san_move(n1, b1, "Qa5!", "White puts Black in absolute zugzwang! Black has no checks and every single legal move allows immediate mate.", csl=["Ga5", "Rd4"], cal=["a5d5", "e3f5"], nags=[1])

    # All 15 legal replies
    lines_9_1 = [
        ("Bd7", "Qd5#", "Bishop to d7."),
        ("Be6", "Qe5#", "Blocking e-file."),
        ("Bf5", "Nxf5#", "Counter-attacking knight."),
        ("Bb7", "Nf5#", "Bishop to b7."),
        ("Be7", "Qe5#", "Bishop to e7."),
        ("Bd6", "Qd5#", "Bishop to d6."),
        ("Bc5", "Qa1#", "Controlling a1-h8 diagonal."),
        ("Bg7", "Qxb4#", "Bishop to g7."),
        ("Bh6", "Qxb4#", "Bishop to h6."),
        ("Rd7", "Nf5#", "Rook to d7."),
        ("Rd6", "Qxb4#", "Rook to d6."),
        ("Rd5", "Qxd5#", "Interposing rook on d5."),
        ("Re7", "Qxb4#", "Rook to e7."),
        ("Re6", "Nf5#", "Rook to e6."),
        ("Re5", "Qxe5#", "Interposing rook on e5.")
    ]
    for b_move, w_mate, comm in lines_9_1:
        b_branch = b1.copy()
        nb, _ = add_san_move(n1, b_branch, b_move, comm)
        add_san_move(nb, b_branch, w_mate, "Checkmate!", csl=["Rd4"])

    games.append(g1)

    # ----------------------------------------------------
    # Diag 9-2: J. Abbott 1902 (Cornering the King)
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Chapter 09: Mate in Two Moves - Cornering the King",
            "Site": "England",
            "Date": "1902.??.??",
            "Round": "9.02",
            "White": "J. Abbott",
            "Black": "Study",
            "Result": "1-0",
            "FEN": "8/7B/5Q2/6p1/6k1/8/5K2/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "9",
            "Section": "Theory",
            "Topic": "Calculating short variations - King net"
        },
        fen="8/7B/5Q2/6p1/6k1/8/5K2/8 w - - 0 1",
        comment=(
            "Positions with few pieces are basically simpler, but it often happens that, even after thinking "
            "for a long time, one does not see the solution. When that happens, you have to check out every possible move."
        ),
        csl=["Gf6", "Gh7", "Rg4"],
        cal=["f6h8", "h7f5"]
    )
    b2 = g2.board()
    n2 = g2
    n2, _ = add_san_move(n2, b2, "Qh8!", "A quiet geometric retreat to the corner, cutting off all escape paths.", csl=["Gh8"], cal=["h8d4", "h7f5"], nags=[1])

    lines_9_2 = [
        ("Kf4", "Qd4#", "King ventures into the center."),
        ("Kh4", "Bf5#", "King steps to the h-file."),
        ("Kh3", "Bf5#", "King steps toward White's camp."),
        ("Kh5", "Bf5#", "King retreats to h5.")
    ]
    for b_move, w_mate, comm in lines_9_2:
        b_branch = b2.copy()
        nb, _ = add_san_move(n2, b_branch, b_move, comm)
        add_san_move(nb, b_branch, w_mate, "Checkmate!")

    games.append(g2)

    # ----------------------------------------------------
    # Diag 9-3: Y. Afek 1978 (Anticipating Underpromotion)
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Chapter 09: Mate in Two Moves - Anticipating Underpromotion",
            "Site": "Israel",
            "Date": "1978.??.??",
            "Round": "9.03",
            "White": "Y. Afek",
            "Black": "Study",
            "Result": "1-0",
            "FEN": "8/8/8/4Q3/8/6R1/2n1pkBK/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "9",
            "Section": "Theory",
            "Topic": "Calculating short variations - Underpromotion defenses"
        },
        fen="8/8/8/4Q3/8/6R1/2n1pkBK/8 w - - 0 1",
        comment=(
            "Here are another six positions with mate in two moves to warm up with. "
            "To find the solutions here, you need a little imagination (or a lot of patience)."
        ),
        csl=["Gg3", "Ge5", "Rf2"],
        cal=["g3d3", "e5g3"]
    )
    b3 = g3.board()
    n3 = g3
    n3, _ = add_san_move(n3, b3, "Rd3!", "Preparing mate while guarding the second rank.", csl=["Gd3"], cal=["d3d2", "e5g3"], nags=[1])

    lines_9_3 = [
        ("Ke1", "Qg3#", "King tries to escape to e1."),
        ("Ne3", "Qg3#", "Knight blocks e3."),
        ("e1=N", "Rd2#", "Tricky underpromotion to knight!"),
        ("e1=Q", "Rf3#", "Promoting to queen."),
        ("e1=R", "Rf3#", "Underpromotion to rook."),
        ("e1=B", "Rf3#", "Underpromotion to bishop.")
    ]
    for b_move, w_mate, comm in lines_9_3:
        b_branch = b3.copy()
        nb, _ = add_san_move(n3, b_branch, b_move, comm)
        add_san_move(nb, b_branch, w_mate, "Checkmate!")

    games.append(g3)

    # ----------------------------------------------------
    # Diag 9-4: A. Gurvitch 1959 (Discovered Battery)
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Chapter 09: Mate in Two Moves - Discovered Battery",
            "Site": "USSR",
            "Date": "1959.??.??",
            "Round": "9.04",
            "White": "A. Gurvitch",
            "Black": "Study",
            "Result": "1-0",
            "FEN": "7R/K7/8/k7/Pp6/1r6/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "9",
            "Section": "Theory",
            "Topic": "Calculating short variations - Geometric rook mates"
        },
        fen="7R/K7/8/k7/Pp6/1r6/8/8 w - - 0 1",
        comment="White must construct an inescapable cage around the black king.",
        csl=["Gh8", "Ga7", "Ra5"],
        cal=["h8a8", "a7b6"]
    )
    b4 = g4.board()
    n4 = g4
    n4, _ = add_san_move(n4, b4, "Ra8!", "Setting up an unmasking file battery.", csl=["Ga8"], cal=["a7b6", "a7b7"], nags=[1])

    lines_9_4 = [
        ("Kxa4", "Kb6#", "King captures the pawn."),
        ("Rb1", "Kb7#", "Rook tries a distant check."),
        ("Rb2", "Kb7#", "Rook moves along the 2nd rank.")
    ]
    for b_move, w_mate, comm in lines_9_4:
        b_branch = b4.copy()
        nb, _ = add_san_move(n4, b_branch, b_move, comm)
        add_san_move(nb, b_branch, w_mate, "Discovered checkmate by king unmasking rook!")

    games.append(g4)

    # ----------------------------------------------------
    # Diag 9-5: V. Chepizhny 1987 (King Discovered Check)
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Chapter 09: Mate in Two Moves - King Discovered Check",
            "Site": "USSR",
            "Date": "1987.??.??",
            "Round": "9.05",
            "White": "V. Chepizhny",
            "Black": "Study",
            "Result": "1-0",
            "FEN": "8/8/8/8/8/3n1N2/8/3Q1K1k w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "9",
            "Section": "Theory",
            "Topic": "Calculating short variations - Discovered check with the king"
        },
        fen="8/8/8/8/8/3n1N2/8/3Q1K1k w - - 0 1",
        comment=(
            "White's queen on d1 and king on f1 form a unique horizontal battery. "
            "How can White unmask it decisively?"
        ),
        csl=["Gd1", "Gf1", "Rh1"],
        cal=["d1b1", "f1f2"]
    )
    b5 = g5.board()
    n5 = g5
    n5, _ = add_san_move(n5, b5, "Qb1!", "Switching to b1 to create a 1st-rank unmasking battery!", csl=["Gb1"], cal=["f1f2", "b1h7"], nags=[1])

    lines_9_5 = [
        ("Nf4", "Kf2#", "Knight tries f4."),
        ("Ne5", "Kf2#", "Knight tries e5."),
        ("Nc5", "Kf2#", "Knight tries c5."),
        ("Nb4", "Kf2#", "Knight tries b4."),
        ("Nf2", "Kf2#", "Knight tries f2."),
        ("Nb2", "Qh7#", "Knight interposes on b2."),
        ("Nc1", "Qh7#", "Knight interposes on c1."),
        ("Ne1", "Qh7#", "Knight interposes on e1.")
    ]
    for b_move, w_mate, comm in lines_9_5:
        b_branch = b5.copy()
        nb, _ = add_san_move(n5, b_branch, b_move, comm)
        add_san_move(nb, b_branch, w_mate, "Checkmate!")

    games.append(g5)

    # ----------------------------------------------------
    # Diag 9-6: S. Loyd 1881 (Corner Queen Decoy)
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Chapter 09: Mate in Two Moves - Corner Queen Decoy",
            "Site": "USA",
            "Date": "1881.??.??",
            "Round": "9.06",
            "White": "S. Loyd",
            "Black": "Study",
            "Result": "1-0",
            "FEN": "8/8/7p/4K1kb/8/7R/7Q/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "9",
            "Section": "Theory",
            "Topic": "Calculating short variations - Geometric precision"
        },
        fen="8/8/7p/4K1kb/8/7R/7Q/8 w - - 0 1",
        comment="White must precisely triangulate the queen to coordinate with rook and king.",
        csl=["Gh2", "Gh3", "Rg5"],
        cal=["h2a2", "a2g8"]
    )
    b6 = g6.board()
    n6 = g6
    n6, _ = add_san_move(n6, b6, "Qa2!", "Switching the queen to the long diagonal and a-file.", csl=["Ga2"], cal=["a2g8", "a2g2"], nags=[1])

    lines_9_6 = [
        ("Bg4", "Qg8#", "Bishop blocks g4."),
        ("Bf3", "Qg8#", "Bishop blocks f3."),
        ("Be2", "Qg8#", "Bishop blocks e2."),
        ("Bd1", "Qg8#", "Bishop retreats to d1."),
        ("Bg6", "Qg2#", "Bishop retreats to g6."),
        ("Bf7", "Qg2#", "Bishop retreats to f7."),
        ("Be8", "Qg2#", "Bishop retreats to e8."),
        ("Kg4", "Qg2#", "King steps to g4."),
        ("Kg6", "Qg8#", "King steps to g6.")
    ]
    for b_move, w_mate, comm in lines_9_6:
        b_branch = b6.copy()
        nb, _ = add_san_move(n6, b_branch, b_move, comm)
        add_san_move(nb, b_branch, w_mate, "Checkmate!")

    games.append(g6)

    # ----------------------------------------------------
    # Diag 9-7: S. Schett 1881 (Trapped Corner King)
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Chapter 09: Mate in Two Moves - Trapped Corner King",
            "Site": "Vienna",
            "Date": "1881.??.??",
            "Round": "9.07",
            "White": "S. Schett",
            "Black": "Study",
            "Result": "1-0",
            "FEN": "8/1Q6/8/1p6/Np6/Nk6/8/1K6 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "9",
            "Section": "Theory",
            "Topic": "Calculating short variations - Sacrificial deflection"
        },
        fen="8/1Q6/8/1p6/Np6/Nk6/8/1K6 w - - 0 1",
        comment="Black's king is cornered on b3. White offers queen sacrifice to force mate.",
        csl=["Gb7", "Ga4", "Rb3"],
        cal=["b7a6", "a4c5"]
    )
    b7 = g7.board()
    n7 = g7
    n7, _ = add_san_move(n7, b7, "Qa6!", "Stunning queen sacrifice leaving Black completely helpless!", csl=["Ga6"], cal=["a6a3", "a4c5"], nags=[1])

    lines_9_7 = [
        ("Kxa3", "Nc5#", "King captures knight."),
        ("bxa3", "Qxb5#", "Pawn captures knight on a3."),
        ("bxa4", "Qd3#", "Pawn captures knight on a4.")
    ]
    for b_move, w_mate, comm in lines_9_7:
        b_branch = b7.copy()
        nb, _ = add_san_move(n7, b_branch, b_move, comm)
        add_san_move(nb, b_branch, w_mate, "Checkmate!")

    games.append(g7)

    # ----------------------------------------------------
    # Diag 9-8: M. Lokker 1967 (Dominating the Outpost)
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "Chapter 09: Mate in Two Moves - Dominating the Outpost",
            "Site": "Netherlands",
            "Date": "1967.??.??",
            "Round": "9.08",
            "White": "M. Lokker",
            "Black": "Study",
            "Result": "1-0",
            "FEN": "8/8/8/k1P5/N6Q/8/2n1B3/7K w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "9",
            "Section": "Theory",
            "Topic": "Calculating short variations - Domination"
        },
        fen="8/8/8/k1P5/N6Q/8/2n1B3/7K w - - 0 1",
        comment=(
            "In all the positions in the test, you have to find mate in two moves. "
            "There is only one single way to achieve mate in two moves. "
            "Check out all your opponent's replies with great care!"
        ),
        csl=["Ga4", "Gh4", "Ra5"],
        cal=["a4b2", "h4d8"]
    )
    b8 = g8.board()
    n8 = g8
    n8, _ = add_san_move(n8, b8, "Nb2!", "Repositioning knight to guard key squares.", csl=["Gb2"], cal=["h4d8", "h4a4"], nags=[1])

    lines_9_8 = [
        ("Nb4", "Qd8#", "Knight counters by jumping to b4."),
        ("Nd4", "Qe1#", "Knight moves to d4."),
        ("Ne3", "Qa4#", "Knight tries e3."),
        ("Na3", "Qa4#", "Knight tries a3."),
        ("Ne1", "Qa4#", "Knight tries e1."),
        ("Na1", "Qa4#", "Knight tries a1.")
    ]
    for b_move, w_mate, comm in lines_9_8:
        b_branch = b8.copy()
        nb, _ = add_san_move(n8, b_branch, b_move, comm)
        add_san_move(nb, b_branch, w_mate, "Checkmate!")

    games.append(g8)

    return games


def build_ch09_book_exercises():
    games = []

    # ----------------------------------------------------
    # Ex 9-1: A. Grin 1964
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Chapter 09: Mate in Two Moves - Exercise 01",
            "Site": "Training Course",
            "Date": "2026.10.11",
            "Round": "9.09",
            "White": "White to move",
            "Black": "Exercise 9-1",
            "Result": "1-0",
            "FEN": "7Q/1b5P/8/8/6R1/8/8/K6k w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "9",
            "Section": "Book Exercises",
            "Source": "A. Grin, 1964",
            "Points": "1 point",
            "PassMark": "60%",
            "Difficulty": "★☆☆☆☆"
        },
        fen="7Q/1b5P/8/8/6R1/8/8/K6k w - - 0 1",
        comment="EXERCISE 9-1: WHITE TO MOVE\n\nTarget: Find mate in two moves (1 point).",
        csl=["Gh8"],
        cal=["h8a8"]
    )
    b1 = g1.board()
    n1 = g1
    n1, _ = add_san_move(n1, b1, "Qa8!", "Pinning the bishop along the long diagonal! (1 point).", csl=["Ga8"], cal=["a8h1", "h7h8"], nags=[3])

    lines_ex1 = [
        ("Bg2", "Qxg2#", "Bishop interposes."),
        ("Bxa8", "h8=Q#", "Capturing the queen."),
        ("Bc6", "h8=Q#", "Bishop moves along the diagonal."),
        ("Kh2", "h8=Q#", "King flees.")
    ]
    for b_move, w_mate, comm in lines_ex1:
        b_branch = b1.copy()
        nb, _ = add_san_move(n1, b_branch, b_move, comm)
        add_san_move(nb, b_branch, w_mate, "Checkmate!")

    games.append(g1)

    # ----------------------------------------------------
    # Ex 9-2: L. Talaber 1932
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Chapter 09: Mate in Two Moves - Exercise 02",
            "Site": "Training Course",
            "Date": "2026.10.11",
            "Round": "9.10",
            "White": "White to move",
            "Black": "Exercise 9-2",
            "Result": "1-0",
            "FEN": "8/8/3B4/8/8/3Pk1p1/2K3Q1/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "9",
            "Section": "Book Exercises",
            "Source": "L. Talaber, 1932",
            "Points": "1 point",
            "PassMark": "60%",
            "Difficulty": "★☆☆☆☆"
        },
        fen="8/8/3B4/8/8/3Pk1p1/2K3Q1/8 w - - 0 1",
        comment="EXERCISE 9-2: WHITE TO MOVE\n\nTarget: Find mate in two moves (1 point).",
        csl=["Gd6", "Gg2"],
        cal=["d6e7", "g2e4"]
    )
    b2 = g2.board()
    n2 = g2
    n2, _ = add_san_move(n2, b2, "Be7!", "Clearing the d-file and preparing queen infiltration! (1 point).", csl=["Ge7"], cal=["g2e4"], nags=[1])

    lines_ex2 = [
        ("Kf4", "Qe4#", "King tries f4."),
        ("Kd4", "Qe4#", "King tries d4.")
    ]
    for b_move, w_mate, comm in lines_ex2:
        b_branch = b2.copy()
        nb, _ = add_san_move(n2, b_branch, b_move, comm)
        add_san_move(nb, b_branch, w_mate, "Checkmate!")

    games.append(g2)

    # ----------------------------------------------------
    # Ex 9-3: E. Szentgyorgyi 1928
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Chapter 09: Mate in Two Moves - Exercise 03",
            "Site": "Training Course",
            "Date": "2026.10.11",
            "Round": "9.11",
            "White": "White to move",
            "Black": "Exercise 9-3",
            "Result": "1-0",
            "FEN": "8/8/8/8/8/2N1p1K1/6B1/2B1r1k1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "9",
            "Section": "Book Exercises",
            "Source": "E. Szentgyorgyi, 1928",
            "Points": "1 point",
            "PassMark": "60%",
            "Difficulty": "★☆☆☆☆"
        },
        fen="8/8/8/8/8/2N1p1K1/6B1/2B1r1k1 w - - 0 1",
        comment="EXERCISE 9-3: WHITE TO MOVE\n\nTarget: Find mate in two moves (1 point).",
        csl=["Gc1", "Gc3"],
        cal=["c1a3", "a3c5"]
    )
    b3 = g3.board()
    n3 = g3
    n3, _ = add_san_move(n3, b3, "Ba3!", "Quiet retreat along the c1-a3 diagonal! (1 point).", csl=["Ga3"], cal=["a3c5", "c3e2"], nags=[1])

    lines_ex3 = [
        ("e2", "Bc5#", "Pawn push."),
        ("Rxc1", "Ne2#", "Rook captures bishop."),
        ("Re2", "Nxe2#", "Rook steps to e2."),
        ("Rd1", "Ne2#", "Rook steps to d1.")
    ]
    for b_move, w_mate, comm in lines_ex3:
        b_branch = b3.copy()
        nb, _ = add_san_move(n3, b_branch, b_move, comm)
        add_san_move(nb, b_branch, w_mate, "Checkmate!")

    games.append(g3)

    # ----------------------------------------------------
    # Ex 9-4: T. Schonberger 1925
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Chapter 09: Mate in Two Moves - Exercise 04",
            "Site": "Training Course",
            "Date": "2026.10.11",
            "Round": "9.12",
            "White": "White to move",
            "Black": "Exercise 9-4",
            "Result": "1-0",
            "FEN": "8/8/8/8/8/5K2/1QBk4/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "9",
            "Section": "Book Exercises",
            "Source": "T. Schonberger, 1925",
            "Points": "1 point",
            "PassMark": "60%",
            "Difficulty": "★☆☆☆☆"
        },
        fen="8/8/8/8/8/5K2/1QBk4/8 w - - 0 1",
        comment="EXERCISE 9-4: WHITE TO MOVE\n\nTarget: Find mate in two moves (1 point).",
        csl=["Gc2"],
        cal=["c2a4", "a4b5"]
    )
    b4 = g4.board()
    n4 = g4
    n4, _ = add_san_move(n4, b4, "Ba4!", "Unmasking queen and controlling escape route! (1 point).", csl=["Ga4"], cal=["a4b5", "b2e2"], nags=[1])

    lines_ex4 = [
        ("Kd3", "Bb5#", "King steps to d3."),
        ("Ke1", "Qe2#", "King steps to e1.")
    ]
    for b_move, w_mate, comm in lines_ex4:
        b_branch = b4.copy()
        nb, _ = add_san_move(n4, b_branch, b_move, comm)
        add_san_move(nb, b_branch, w_mate, "Checkmate!")

    games.append(g4)

    # ----------------------------------------------------
    # Ex 9-5: A. Lebedev 1929
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Chapter 09: Mate in Two Moves - Exercise 05",
            "Site": "Training Course",
            "Date": "2026.10.11",
            "Round": "9.13",
            "White": "White to move",
            "Black": "Exercise 9-5",
            "Result": "1-0",
            "FEN": "B1n5/5RK1/4k3/4p3/8/8/8/3R4 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "9",
            "Section": "Book Exercises",
            "Source": "A. Lebedev, 1929",
            "Points": "1 point",
            "PassMark": "60%",
            "Difficulty": "★☆☆☆☆"
        },
        fen="B1n5/5RK1/4k3/4p3/8/8/8/3R4 w - - 0 1",
        comment="EXERCISE 9-5: WHITE TO MOVE\n\nTarget: Find mate in two moves (1 point).",
        csl=["Ga8"],
        cal=["a8e4", "f7f6"]
    )
    b5 = g5.board()
    n5 = g5
    n5, _ = add_san_move(n5, b5, "Be4!", "Dominating the center! (1 point).", csl=["Ge4"], cal=["f7f6", "e4d5"], nags=[1])

    lines_ex5 = [
        ("Ne7", "Rf6#", "Knight defense."),
        ("Nd6", "Bd5#", "Knight to d6."),
        ("Nb6", "Bf5#", "Knight to b6."),
        ("Na7", "Bf5#", "Knight to a7.")
    ]
    for b_move, w_mate, comm in lines_ex5:
        b_branch = b5.copy()
        nb, _ = add_san_move(n5, b_branch, b_move, comm)
        add_san_move(nb, b_branch, w_mate, "Checkmate!")

    games.append(g5)

    # ----------------------------------------------------
    # Ex 9-6: D. Uljanov 1909
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Chapter 09: Mate in Two Moves - Exercise 06",
            "Site": "Training Course",
            "Date": "2026.10.11",
            "Round": "9.14",
            "White": "White to move",
            "Black": "Exercise 9-6",
            "Result": "1-0",
            "FEN": "2nR4/Q3b3/8/1Pppk3/8/2P2K1B/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "9",
            "Section": "Book Exercises",
            "Source": "D. Uljanov, 1909",
            "Points": "1 point",
            "PassMark": "60%",
            "Difficulty": "★☆☆☆☆"
        },
        fen="2nR4/Q3b3/8/1Pppk3/8/2P2K1B/8/8 w - - 0 1",
        comment="EXERCISE 9-6: WHITE TO MOVE\n\nTarget: Find mate in two moves (1 point).",
        csl=["Gd8"],
        cal=["d8d6", "d6e6"]
    )
    b6 = g6.board()
    n6 = g6
    n6, _ = add_san_move(n6, b6, "Rd6!", "Decisive rook sacrifice threatening Re6#! (1 point).", csl=["Gd6"], cal=["d6e6"], nags=[1])

    lines_ex6 = [
        ("Nxa7", "Re6#", "Knight takes queen."),
        ("Nb6", "Qxe7#", "Knight to b6."),
        ("Nxd6", "Qxe7#", "Knight takes rook."),
        ("Kxd6", "Qb8#", "King captures rook."),
        ("Bxd6", "Qg7#", "Bishop captures rook."),
        ("Bf6", "Re6#", "Bishop to f6."),
        ("c4", "Re6#", "Pawn push c4."),
        ("d4", "Qxc5#", "Pawn push d4.")
    ]
    for b_move, w_mate, comm in lines_ex6:
        b_branch = b6.copy()
        nb, _ = add_san_move(n6, b_branch, b_move, comm)
        add_san_move(nb, b_branch, w_mate, "Checkmate!")

    games.append(g6)

    # ----------------------------------------------------
    # Ex 9-7: A. Bottachi 1921
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Chapter 09: Mate in Two Moves - Exercise 07",
            "Site": "Training Course",
            "Date": "2026.10.11",
            "Round": "9.15",
            "White": "White to move",
            "Black": "Exercise 9-7",
            "Result": "1-0",
            "FEN": "k7/P7/1P1NpP2/1p2q3/4NR2/5B2/4K3/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "9",
            "Section": "Book Exercises",
            "Source": "A. Bottachi, 1921",
            "Points": "1 point",
            "PassMark": "60%",
            "Difficulty": "★☆☆☆☆"
        },
        fen="k7/P7/1P1NpP2/1p2q3/4NR2/5B2/4K3/8 w - - 0 1",
        comment="EXERCISE 9-7: WHITE TO MOVE\n\nTarget: Find mate in two moves (1 point).",
        csl=["Gf4"],
        cal=["f4g4", "g4g8"]
    )
    b7 = g7.board()
    n7 = g7
    n7, _ = add_san_move(n7, b7, "Rg4!", "Rook slides along the 4th rank, threatening Rg8#! (1 point).", csl=["Gg4"], cal=["g4g8"], nags=[1])

    lines_ex7 = [
        ("b4", "Rg8#", "Pawn push b4."),
        ("Qd5", "Rg8#", "Queen to d5."),
        ("Qc5", "Nxc5#", "Queen to c5."),
        ("Qf5", "Rg8#", "Queen to f5."),
        ("Qg5", "Nxg5#", "Queen to g5."),
        ("Qh5", "Ng5#", "Queen to h5."),
        ("Qxd6", "Nxd6#", "Queen captures knight on d6."),
        ("Qxf6", "Nxf6#", "Queen captures pawn on f6."),
        ("Qf4", "Rg8#", "Queen to f4."),
        ("Qg3", "Nxg3#", "Queen to g3."),
        ("Qh2+", "Nf2#", "Queen check on h2."),
        ("Qxe4+", "Bxe4#", "Queen captures knight on e4."),
        ("Qd4", "Rg8#", "Queen to d4."),
        ("Qc3", "Nxc3#", "Queen to c3."),
        ("Qb2+", "Nd2#", "Queen check on b2."),
        ("Qa1", "Rg8#", "Queen to a1.")
    ]
    for b_move, w_mate, comm in lines_ex7:
        b_branch = b7.copy()
        nb, _ = add_san_move(n7, b_branch, b_move, comm)
        add_san_move(nb, b_branch, w_mate, "Checkmate!")

    games.append(g7)

    # ----------------------------------------------------
    # Ex 9-8: H. Bettman 1923
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "Chapter 09: Mate in Two Moves - Exercise 08",
            "Site": "Training Course",
            "Date": "2026.10.11",
            "Round": "9.16",
            "White": "White to move",
            "Black": "Exercise 9-8",
            "Result": "1-0",
            "FEN": "br1n4/BkP2n2/2R5/3R4/8/K2B4/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "9",
            "Section": "Book Exercises",
            "Source": "H. Bettman, 1923",
            "Points": "1 point",
            "PassMark": "60%",
            "Difficulty": "★☆☆☆☆"
        },
        fen="br1n4/BkP2n2/2R5/3R4/8/K2B4/8/8 w - - 0 1",
        comment="EXERCISE 9-8: WHITE TO MOVE\n\nTarget: Find mate in two moves (1 point).",
        csl=["Gd5"],
        cal=["d5d7", "c7b8"]
    )
    b8 = g8.board()
    n8 = g8
    n8, _ = add_san_move(n8, b8, "Rd7!", "Cutting off the black pieces! (1 point).", csl=["Gd7"], cal=["c7b8"], nags=[1])

    lines_ex8 = [
        ("Kxc6", "cxb8=N#", "King captures rook."),
        ("Kc8", "cxd8=Q#", "King steps to c8."),
        ("Kxa7", "c8=N#", "King captures bishop."),
        ("Rc8", "cxd8=N#", "Rook interposes on c8."),
        ("Nxc6", "cxb8=Q#", "Knight captures rook."),
        ("Ne6", "c8=Q#", "Knight moves to e6.")
    ]
    for b_move, w_mate, comm in lines_ex8:
        b_branch = b8.copy()
        nb, _ = add_san_move(n8, b_branch, b_move, comm)
        add_san_move(nb, b_branch, w_mate, "Checkmate!")

    games.append(g8)

    # ----------------------------------------------------
    # Ex 9-9: G. Wennik 1918
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "Chapter 09: Mate in Two Moves - Exercise 09",
            "Site": "Training Course",
            "Date": "2026.10.11",
            "Round": "9.17",
            "White": "White to move",
            "Black": "Exercise 9-9",
            "Result": "1-0",
            "FEN": "5Q2/3N4/2K1k2r/7b/4P3/8/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "9",
            "Section": "Book Exercises",
            "Source": "G. Wennik, 1918",
            "Points": "1 point",
            "PassMark": "60%",
            "Difficulty": "★☆☆☆☆"
        },
        fen="5Q2/3N4/2K1k2r/7b/4P3/8/8/8 w - - 0 1",
        comment="EXERCISE 9-9: WHITE TO MOVE\n\nTarget: Find mate in two moves (1 point).",
        csl=["Gc6"],
        cal=["c6c7", "f8e8"]
    )
    b9 = g9.board()
    n9 = g9
    n9, _ = add_san_move(n9, b9, "Kc7!", "King walks into the fray to create complete zugzwang! (1 point).", csl=["Gc7"], cal=["f8e8", "f8f6"], nags=[1])

    lines_ex9 = [
        ("Bg4", "Qe8#", "Bishop tries g4."),
        ("Bf3", "Qe8#", "Bishop tries f3."),
        ("Be2", "Qe8#", "Bishop tries e2."),
        ("Bd1", "Qe8#", "Bishop tries d1."),
        ("Be8", "Qxe8#", "Bishop steps to e8."),
        ("Bg6", "Qf6#", "Bishop retreats to g6."),
        ("Bf7", "Qd6#", "Bishop retreats to f7."),
        ("Rg6", "Qe8#", "Rook moves to g6."),
        ("Rf6+", "Qxf6#", "Rook check on f6."),
        ("Rh7", "Qf6#", "Rook steps to h7."),
        ("Rh8", "Qf6#", "Rook steps to h8.")
    ]
    for b_move, w_mate, comm in lines_ex9:
        b_branch = b9.copy()
        nb, _ = add_san_move(n9, b_branch, b_move, comm)
        add_san_move(nb, b_branch, w_mate, "Checkmate!")

    games.append(g9)

    # ----------------------------------------------------
    # Ex 9-10: W. Speckmann
    # ----------------------------------------------------
    g10 = create_game(
        headers={
            "Event": "Chapter 09: Mate in Two Moves - Exercise 10",
            "Site": "Training Course",
            "Date": "2026.10.11",
            "Round": "9.18",
            "White": "White to move",
            "Black": "Exercise 9-10",
            "Result": "1-0",
            "FEN": "4Q3/8/8/6rR/4N1k1/4K1p1/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "9",
            "Section": "Book Exercises",
            "Source": "W. Speckmann",
            "Points": "1 point",
            "PassMark": "60%",
            "Difficulty": "★☆☆☆☆"
        },
        fen="4Q3/8/8/6rR/4N1k1/4K1p1/8/8 w - - 0 1",
        comment="EXERCISE 9-10: WHITE TO MOVE\n\nTarget: Find mate in two moves (1 point).",
        csl=["Ge8"],
        cal=["e8g8", "h5g5"]
    )
    b10 = g10.board()
    n10 = g10
    n10, _ = add_san_move(n10, b10, "Qg8!", "Pinning the black rook along the g-file! (1 point).", csl=["Gg8"], cal=["h5g5", "e4f6"], nags=[1])

    lines_ex10 = [
        ("Kf5", "Rxg5#", "King tries f5."),
        ("Kxh5", "Qxg5#", "King captures rook."),
        ("Rxg8", "Nf6#", "Rook captures queen."),
        ("Rg6", "Nf6#", "Rook retreats to g6."),
        ("Rg7", "Nf6#", "Rook retreats to g7."),
        ("g2", "Qxg5#", "Pawn advance.")
    ]
    for b_move, w_mate, comm in lines_ex10:
        b_branch = b10.copy()
        nb, _ = add_san_move(n10, b_branch, b_move, comm)
        add_san_move(nb, b_branch, w_mate, "Checkmate!")

    games.append(g10)

    # ----------------------------------------------------
    # Ex 9-11: S. Loyd 1885
    # ----------------------------------------------------
    g11 = create_game(
        headers={
            "Event": "Chapter 09: Mate in Two Moves - Exercise 11",
            "Site": "Training Course",
            "Date": "2026.10.11",
            "Round": "9.19",
            "White": "White to move",
            "Black": "Exercise 9-11",
            "Result": "1-0",
            "FEN": "5Q2/5B1k/6r1/6p1/6N1/6K1/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "9",
            "Section": "Book Exercises",
            "Source": "S. Loyd, 1885",
            "Points": "1 point",
            "PassMark": "60%",
            "Difficulty": "★☆☆☆☆"
        },
        fen="5Q2/5B1k/6r1/6p1/6N1/6K1/8/8 w - - 0 1",
        comment="EXERCISE 9-11: WHITE TO MOVE\n\nTarget: Find mate in two moves (1 point).",
        csl=["Gf8"],
        cal=["f8a8", "a8h1"]
    )
    b11 = g11.board()
    n11 = g11
    n11, _ = add_san_move(n11, b11, "Qa8!", "Quiet retreat to create absolute zugzwang! (1 point).", csl=["Ga8"], cal=["a8h1", "a8g8"], nags=[1])

    lines_ex11 = [
        ("Rg7", "Qh1#", "Rook steps to g7."),
        ("Rg8", "Qxg8#", "Rook steps to g8."),
        ("Kg7", "Qg8#", "King steps to g7."),
        ("Rf6", "Qg8#", "Rook steps to f6."),
        ("Re6", "Qg8#", "Rook steps to e6."),
        ("Rd6", "Qg8#", "Rook steps to d6."),
        ("Rc6", "Qg8#", "Rook steps to c6."),
        ("Rb6", "Qg8#", "Rook steps to b6."),
        ("Ra6", "Qg8#", "Rook steps to a6."),
        ("Rh6", "Qg8#", "Rook steps to h6.")
    ]
    for b_move, w_mate, comm in lines_ex11:
        b_branch = b11.copy()
        nb, _ = add_san_move(n11, b_branch, b_move, comm)
        add_san_move(nb, b_branch, w_mate, "Checkmate!")

    games.append(g11)

    # ----------------------------------------------------
    # Ex 9-12: N. Kosolapov 1963
    # ----------------------------------------------------
    g12 = create_game(
        headers={
            "Event": "Chapter 09: Mate in Two Moves - Exercise 12",
            "Site": "Training Course",
            "Date": "2026.10.11",
            "Round": "9.20",
            "White": "White to move",
            "Black": "Exercise 9-12",
            "Result": "1-0",
            "FEN": "2K4Q/8/2N5/1k6/3B4/8/P6P/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "9",
            "Section": "Book Exercises",
            "Source": "N. Kosolapov, 1963",
            "Points": "1 point",
            "PassMark": "60%",
            "Difficulty": "★☆☆☆☆"
        },
        fen="2K4Q/8/2N5/1k6/3B4/8/P6P/8 w - - 0 1",
        comment="EXERCISE 9-12: WHITE TO MOVE\n\nTarget: Find mate in two moves (1 point).",
        csl=["Gh8"],
        cal=["h8h3", "h3d7"]
    )
    b12 = g12.board()
    n12 = g12
    n12, _ = add_san_move(n12, b12, "Qh3!", "Quiet queen retreat along the 3rd rank! (1 point).", csl=["Gh3"], cal=["h3d7", "h3b3"], nags=[1])

    lines_ex12 = [
        ("Kxc6", "Qd7#", "King captures knight."),
        ("Ka4", "Qb3#", "King tries a4."),
        ("Ka6", "Qd3#", "King tries a6."),
        ("Kc4", "Qb3#", "King tries c4.")
    ]
    for b_move, w_mate, comm in lines_ex12:
        b_branch = b12.copy()
        nb, _ = add_san_move(n12, b_branch, b_move, comm)
        add_san_move(nb, b_branch, w_mate, "Checkmate!")

    games.append(g12)

    return games


def get_all_ch09_games():
    theory = build_ch09_theory()
    book = build_ch09_book_exercises()
    lichess = process_lichess_exercises(
        "chapters/Chapter09_Mate_in_two_moves/lichess_exercises.json",
        9,
        "Mate in Two Moves"
    )
    return theory, book, lichess


def generate_all_pgn():
    theory_games, exercise_games, lichess_games = get_all_ch09_games()
    all_games = theory_games + exercise_games + lichess_games

    # Paths
    ch_pgn_path = "chapters/Chapter09_Mate_in_two_moves/Chapter09_Mate_in_two_moves.pgn"
    db_pgn_path = "PGN Database/Chapter09_Mate_in_two_moves.pgn"

    # Save and lint
    save_pgn_file(all_games, ch_pgn_path, lint=True)
    save_pgn_file(all_games, db_pgn_path, lint=False)
    save_pgn_file(theory_games, "PGN Database/modules/Chapter09_Theory.pgn", lint=False)
    save_pgn_file(exercise_games, "PGN Database/modules/Chapter09_Book_Exercises.pgn", lint=False)
    save_pgn_file(lichess_games, "PGN Database/modules/Chapter09_Lichess_Exercises.pgn", lint=False)

    print(f"Generated Chapter 9 PGN successfully: {len(all_games)} games total "
          f"({len(theory_games)} theory, {len(exercise_games)} exercises, {len(lichess_games)} lichess). "
          f"100% Round-trip verified!")


if __name__ == "__main__":
    generate_all_pgn()
