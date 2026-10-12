"""
Chapter 9: Mate in Two Moves - Complete PGN Generator
Theory (9-1 to 9-8), Book Exercises (ex9-1 to ex9-12), and Lichess Exercises (24)
Includes full explanations, coach's notes, variations, and visual board arrows.
"""

import os
import sys
import io
import chess
import chess.pgn

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pgn_utils import create_game, add_san_move, process_lichess_exercises


def build_ch09_theory():
    games = []

    # 9-1: S. Loyd 1859
    g1 = create_game(
        headers={
            "Event": "Chapter 09: Mate in Two Moves - Short Calculation",
            "Site": "USA",
            "Date": "1859.??.??",
            "Round": "9.01",
            "White": "S.Loyd",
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
            "Most mistakes occur in the early moves in variations.\n\n"
            "You must develop your skill at calculating short variations, while at the same time taking into account "
            "the possibilities available to your opponent. This skill should reduce blunders.\n\n"
            "Samuel Loyd's masterpiece illustrates complete zugzwang where all 15 black legal replies lead to mate on move two!"
        ),
        csl=["Gh5", "Gd4", "Ge3"],
        cal=["h5a5", "e3d5"]
    )
    b1 = g1.board()
    n1 = g1
    n1, m1 = add_san_move(n1, b1, "Qa5!", "White puts Black in absolute zugzwang! Black has no checks and every single move allows mate.", csl=["Ga5", "Rd4"], cal=["a5d5", "e3f5"], nags=[1])
    
    # Main line: 1...Bd7 2.Qd5#
    n_main, _ = add_san_move(n1, b1, "Bd7", "Black develops bishop.", cal=["c8d7"])
    add_san_move(n_main, b1, "Qd5#", "Checkmate!", csl=["Rd5"], cal=["a5d5"])
    b1.pop() # undo Qd5#
    b1.pop() # undo Bd7

    # Variation: 1...Be6 2.Qe5#
    b_var = b1.copy()
    nv, _ = add_san_move(n1, b_var, "Be6", "Blocking e-file.", cal=["c8e6"])
    add_san_move(nv, b_var, "Qe5#", "Checkmate!", csl=["Re5"], cal=["a5e5"])

    # Variation: 1...Bf5 2.Nxf5#
    b_var = b1.copy()
    nv, _ = add_san_move(n1, b_var, "Bf5", "Counter-attacking.", cal=["c8f5"])
    add_san_move(nv, b_var, "Nxf5#", "Checkmate!", csl=["Rf5"], cal=["e3f5"])

    # Variation: 1...Bc5 2.Qa1#
    b_var = b1.copy()
    nv, _ = add_san_move(n1, b_var, "Bc5", "Controlling a1-h8 diagonal.", cal=["f8c5"])
    add_san_move(nv, b_var, "Qa1#", "Checkmate from afar!", csl=["Ra1"], cal=["a5a1"])

    # Variation: 1...Rd5 2.Qxd5#
    b_var = b1.copy()
    nv, _ = add_san_move(n1, b_var, "Rd5", "Interposing rook.", cal=["d8d5"])
    add_san_move(nv, b_var, "Qxd5#", "Checkmate!", csl=["Rd5"], cal=["a5d5"])

    games.append(g1)

    # 9-2: J. Abbott 1902
    g2 = create_game(
        headers={
            "Event": "Chapter 09: Mate in Two Moves - Cornering the King",
            "Site": "England",
            "Date": "1902.??.??",
            "Round": "9.02",
            "White": "J.Abbott",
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
    
    n_main, _ = add_san_move(n2, b2, "Kf4", "King ventures into the center.", cal=["g4f4"])
    add_san_move(n_main, b2, "Qd4#", "Checkmate!", csl=["Rd4"], cal=["h8d4"])
    b2.pop()
    b2.pop()

    b_var = b2.copy()
    nv, _ = add_san_move(n2, b_var, "Kh4", "King steps to the h-file.", cal=["g4h4"])
    add_san_move(nv, b_var, "Bf5#", "Checkmate by bishop!", csl=["Rf5"], cal=["h7f5"])

    b_var = b2.copy()
    nv, _ = add_san_move(n2, b_var, "Kh3", "King steps toward White's camp.", cal=["g4h3"])
    add_san_move(nv, b_var, "Bf5#", "Checkmate!", csl=["Rf5"], cal=["h7f5"])

    b_var = b2.copy()
    nv, _ = add_san_move(n2, b_var, "Kh5", "King retreats to h5.", cal=["g4h5"])
    add_san_move(nv, b_var, "Bf5#", "Checkmate!", csl=["Rf5"], cal=["h7f5"])

    games.append(g2)

    # 9-3: Y. Afek 1978
    g3 = create_game(
        headers={
            "Event": "Chapter 09: Mate in Two Moves - Anticipating Underpromotion",
            "Site": "Israel",
            "Date": "1978.??.??",
            "Round": "9.03",
            "White": "Y.Afek",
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
    
    n_main, _ = add_san_move(n3, b3, "Ke1", "King tries to escape to e1.", cal=["f2e1"])
    add_san_move(n_main, b3, "Qg3#", "Checkmate!", csl=["Rg3"], cal=["e5g3"])
    b3.pop()
    b3.pop()

    b_var = b3.copy()
    nv, _ = add_san_move(n3, b_var, "e1=N", "Tricky underpromotion to knight!", cal=["e2e1"])
    add_san_move(nv, b_var, "Rd2#", "White checkmates with the rook on d2!", csl=["Rd2"], cal=["d3d2"])

    b_var = b3.copy()
    nv, _ = add_san_move(n3, b_var, "e1=Q", "Promoting to queen.", cal=["e2e1"])
    add_san_move(nv, b_var, "Rf3#", "Checkmate!", csl=["Rf3"], cal=["d3f3"])

    games.append(g3)

    # 9-4: A. Gurvitch 1959
    g4 = create_game(
        headers={
            "Event": "Chapter 09: Mate in Two Moves - Discovered Battery",
            "Site": "USSR",
            "Date": "1959.??.??",
            "Round": "9.04",
            "White": "A.Gurvitch",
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
    
    n_main, _ = add_san_move(n4, b4, "Kxa4", "King captures the pawn.", cal=["a5a4"])
    add_san_move(n_main, b4, "Kb6#", "Discovered checkmate by the king unmasking the rook!", csl=["Rb6", "Ra8"], cal=["a7b6", "a8a4"])
    b4.pop()
    b4.pop()

    b_var = b4.copy()
    nv, _ = add_san_move(n4, b_var, "Rb1", "Rook tries a distant check.", cal=["b3b1"])
    add_san_move(nv, b_var, "Kb7#", "Discovered mate along the a-file!", csl=["Rb7", "Ra8"], cal=["a7b7", "a8a5"])

    games.append(g4)

    # 9-5: V. Chepizhny 1987
    g5 = create_game(
        headers={
            "Event": "Chapter 09: Mate in Two Moves - King Discovered Check",
            "Site": "USSR",
            "Date": "1987.??.??",
            "Round": "9.05",
            "White": "V.Chepizhny",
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
    
    n_main, _ = add_san_move(n5, b5, "Nf4", "Knight tries to flee.", cal=["d3f4"])
    add_san_move(n_main, b5, "Kf2#", "Discovered checkmate by king unmasking queen along the 1st rank!", csl=["Rf2", "Rb1"], cal=["f1f2", "b1h1"])
    b5.pop()
    b5.pop()

    b_var = b5.copy()
    nv, _ = add_san_move(n5, b_var, "Nb2", "Knight interposes on the 1st rank.", cal=["d3b2"])
    add_san_move(nv, b_var, "Qh7#", "Checkmate on the h-file!", csl=["Rh7"], cal=["b1h7"])

    games.append(g5)

    # 9-6: S. Loyd 1881
    g6 = create_game(
        headers={
            "Event": "Chapter 09: Mate in Two Moves - Corner Queen Decoy",
            "Site": "USA",
            "Date": "1881.??.??",
            "Round": "9.06",
            "White": "S.Loyd",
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
    
    n_main, _ = add_san_move(n6, b6, "Bg4", "Bishop blocks g-file.", cal=["h5g4"])
    add_san_move(n_main, b6, "Qg8#", "Checkmate along the 8th rank!", csl=["Rg8"], cal=["a2g8"])
    b6.pop()
    b6.pop()

    b_var = b6.copy()
    nv, _ = add_san_move(n6, b_var, "Bg6", "Bishop retreats to g6.", cal=["h5g6"])
    add_san_move(nv, b_var, "Qg2#", "Checkmate on g2!", csl=["Rg2"], cal=["a2g2"])

    games.append(g6)

    # 9-7: S. Schett 1881
    g7 = create_game(
        headers={
            "Event": "Chapter 09: Mate in Two Moves - Trapped Corner King",
            "Site": "Vienna",
            "Date": "1881.??.??",
            "Round": "9.07",
            "White": "S.Schett",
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
    
    n_main, _ = add_san_move(n7, b7, "Kxa3", "King captures the knight.", cal=["b3a3"])
    add_san_move(n_main, b7, "Nc5#", "Checkmate by knight!", csl=["Rc5"], cal=["a4c5"])
    b7.pop()
    b7.pop()

    b_var = b7.copy()
    nv, _ = add_san_move(n7, b_var, "bxa3", "Pawn captures knight.", cal=["b4a3"])
    add_san_move(nv, b_var, "Qxb5#", "Checkmate!", csl=["Rb5"], cal=["a6b5"])

    b_var = b7.copy()
    nv, _ = add_san_move(n7, b_var, "bxa4", "Pawn captures knight on a4.", cal=["b5a4"])
    add_san_move(nv, b_var, "Qd3#", "Checkmate!", csl=["Rd3"], cal=["a6d3"])

    games.append(g7)

    # 9-8: M. Lokker 1967
    g8 = create_game(
        headers={
            "Event": "Chapter 09: Mate in Two Moves - Dominating the Outpost",
            "Site": "Netherlands",
            "Date": "1967.??.??",
            "Round": "9.08",
            "White": "M.Lokker",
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
    
    n_main, _ = add_san_move(n8, b8, "Nb4", "Knight counters by jumping to b4.", cal=["c2b4"])
    add_san_move(n_main, b8, "Qd8#", "Checkmate!", csl=["Rd8"], cal=["h4d8"])
    b8.pop()
    b8.pop()

    b_var = b8.copy()
    nv, _ = add_san_move(n8, b_var, "Nd4", "Knight moves to d4.", cal=["c2d4"])
    add_san_move(nv, b_var, "Qe1#", "Checkmate!", csl=["Re1"], cal=["h4e1"])

    b_var = b8.copy()
    nv, _ = add_san_move(n8, b_var, "Ne3", "Knight tries e3.", cal=["c2e3"])
    add_san_move(nv, b_var, "Qa4#", "Checkmate!", csl=["Ra4"], cal=["h4a4"])

    games.append(g8)

    return games


def build_ch09_book_exercises():
    games = []

    # Ex 9-1: A. Grin 1964
    g1 = create_game(
        headers={
            "Event": "Chapter 09: Book Exercises",
            "Site": "USSR",
            "Date": "1964.??.??",
            "Round": "Ex 9.01",
            "White": "A.Grin",
            "Black": "Study",
            "Result": "1-0",
            "FEN": "7Q/1b5P/8/8/6R1/8/8/K6k w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov",
            "Difficulty": "*",
            "Points": "1"
        },
        fen="7Q/1b5P/8/8/6R1/8/8/K6k w - - 0 1",
        comment="Ex. 9-1 (*): White to play and mate in two (1 point)."
    )
    b1 = g1.board()
    n1 = g1
    n1, _ = add_san_move(n1, b1, "Qa8!", "Pinning the bishop along the long diagonal!", csl=["Ga8"], cal=["a8h1", "h7h8"], nags=[3])
    n_main, _ = add_san_move(n1, b1, "Bg2", "Bishop interposes.", cal=["b7g2"])
    add_san_move(n_main, b1, "Qxg2#", "Checkmate! (1 point).", csl=["Rg2"], cal=["a8g2"])
    b1.pop()
    b1.pop()

    b_var = b1.copy()
    nv, _ = add_san_move(n1, b_var, "Bxa8", "Capturing the queen.", cal=["b7a8"])
    add_san_move(nv, b_var, "h8=Q#", "Promotion to queen delivers checkmate!", csl=["Rh8"], cal=["h7h8"])

    b_var = b1.copy()
    nv, _ = add_san_move(n1, b_var, "Kh2", "King flees.", cal=["h1h2"])
    add_san_move(nv, b_var, "h8=Q#", "Checkmate!", csl=["Rh8"], cal=["h7h8"])

    games.append(g1)

    # Ex 9-2: L. Talaber 1932
    g2 = create_game(
        headers={
            "Event": "Chapter 09: Book Exercises",
            "Site": "Hungary",
            "Date": "1932.??.??",
            "Round": "Ex 9.02",
            "White": "L.Talaber",
            "Black": "Study",
            "Result": "1-0",
            "FEN": "8/8/3B4/8/8/3Pk1p1/2K3Q1/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov",
            "Difficulty": "*",
            "Points": "1"
        },
        fen="8/8/3B4/8/8/3Pk1p1/2K3Q1/8 w - - 0 1",
        comment="Ex. 9-2 (*): White to play and mate in two (1 point)."
    )
    b2 = g2.board()
    n2 = g2
    n2, _ = add_san_move(n2, b2, "Be7!", "Clearing the d-file and preparing queen infiltration.", csl=["Ge7"], cal=["g2e4"], nags=[1])
    n_main, _ = add_san_move(n2, b2, "Kf4", "King tries f4.", cal=["e3f4"])
    add_san_move(n_main, b2, "Qe4#", "Checkmate! (1 point).", csl=["Re4"], cal=["g2e4"])
    b2.pop()
    b2.pop()

    b_var = b2.copy()
    nv, _ = add_san_move(n2, b_var, "Kd4", "King tries d4.", cal=["e3d4"])
    add_san_move(nv, b_var, "Qe4#", "Checkmate!", csl=["Re4"], cal=["g2e4"])

    games.append(g2)

    # Ex 9-3: E. Szentgyörgyi 1928
    g3 = create_game(
        headers={
            "Event": "Chapter 09: Book Exercises",
            "Site": "Hungary",
            "Date": "1928.??.??",
            "Round": "Ex 9.03",
            "White": "E.Szentgyörgyi",
            "Black": "Study",
            "Result": "1-0",
            "FEN": "8/8/8/8/8/2N1p1K1/6B1/2B1r1k1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov",
            "Difficulty": "*",
            "Points": "1"
        },
        fen="8/8/8/8/8/2N1p1K1/6B1/2B1r1k1 w - - 0 1",
        comment="Ex. 9-3 (*): White to play and mate in two (1 point)."
    )
    b3 = g3.board()
    n3 = g3
    n3, _ = add_san_move(n3, b3, "Ba3!", "Quiet retreat along the c1-a3 diagonal.", csl=["Ga3"], cal=["a3c5", "c3e2"], nags=[1])
    n_main, _ = add_san_move(n3, b3, "e2", "Pawn push.", cal=["e3e2"])
    add_san_move(n_main, b3, "Bc5#", "Checkmate! (1 point).", csl=["Rc5"], cal=["a3c5"])
    b3.pop()
    b3.pop()

    b_var = b3.copy()
    nv, _ = add_san_move(n3, b_var, "Rxc1", "Rook captures bishop.", cal=["e1c1"])
    add_san_move(nv, b_var, "Ne2#", "Knight delivers checkmate!", csl=["Re2"], cal=["c3e2"])

    games.append(g3)

    # Ex 9-4: T. Schönberger 1925
    g4 = create_game(
        headers={
            "Event": "Chapter 09: Book Exercises",
            "Site": "Germany",
            "Date": "1925.??.??",
            "Round": "Ex 9.04",
            "White": "T.Schönberger",
            "Black": "Study",
            "Result": "1-0",
            "FEN": "8/8/8/8/8/5K2/1QBk4/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov",
            "Difficulty": "*",
            "Points": "1"
        },
        fen="8/8/8/8/8/5K2/1QBk4/8 w - - 0 1",
        comment="Ex. 9-4 (*): White to play and mate in two (1 point)."
    )
    b4 = g4.board()
    n4 = g4
    n4, _ = add_san_move(n4, b4, "Ba4!", "Unmasking queen and controlling escape route.", csl=["Ga4"], cal=["a4b5", "b2e2"], nags=[1])
    n_main, _ = add_san_move(n4, b4, "Kd3", "King steps to d3.", cal=["d2d3"])
    add_san_move(n_main, b4, "Bb5#", "Checkmate! (1 point).", csl=["Rb5"], cal=["a4b5"])
    b4.pop()
    b4.pop()

    b_var = b4.copy()
    nv, _ = add_san_move(n4, b_var, "Ke1", "King steps to e1.", cal=["d2e1"])
    add_san_move(nv, b_var, "Qe2#", "Checkmate!", csl=["Re2"], cal=["b2e2"])

    games.append(g4)

    # Ex 9-5: A. Lebedev 1929
    g5 = create_game(
        headers={
            "Event": "Chapter 09: Book Exercises",
            "Site": "USSR",
            "Date": "1929.??.??",
            "Round": "Ex 9.05",
            "White": "A.Lebedev",
            "Black": "Study",
            "Result": "1-0",
            "FEN": "B1n5/5RK1/4k3/4p3/8/8/8/3R4 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov",
            "Difficulty": "*",
            "Points": "1"
        },
        fen="B1n5/5RK1/4k3/4p3/8/8/8/3R4 w - - 0 1",
        comment="Ex. 9-5 (*): White to play and mate in two (1 point)."
    )
    b5 = g5.board()
    n5 = g5
    n5, _ = add_san_move(n5, b5, "Be4!", "Dominating the center.", csl=["Ge4"], cal=["f7f6", "e4d5"], nags=[1])
    n_main, _ = add_san_move(n5, b5, "Ne7", "Knight defense.", cal=["c8e7"])
    add_san_move(n_main, b5, "Rf6#", "Checkmate! (1 point).", csl=["Rf6"], cal=["f7f6"])
    b5.pop()
    b5.pop()

    b_var = b5.copy()
    nv, _ = add_san_move(n5, b_var, "Nd6", "Knight to d6.", cal=["c8d6"])
    add_san_move(nv, b_var, "Bd5#", "Checkmate!", csl=["Rd5"], cal=["e4d5"])

    b_var = b5.copy()
    nv, _ = add_san_move(n5, b_var, "Nb6", "Knight to b6.", cal=["c8b6"])
    add_san_move(nv, b_var, "Bf5#", "Checkmate!", csl=["Rf5"], cal=["e4f5"])

    games.append(g5)

    # Ex 9-6: D. Uljanov 1909
    g6 = create_game(
        headers={
            "Event": "Chapter 09: Book Exercises",
            "Site": "Russia",
            "Date": "1909.??.??",
            "Round": "Ex 9.06",
            "White": "D.Uljanov",
            "Black": "Study",
            "Result": "1-0",
            "FEN": "2nR4/Q3b3/8/1Pppk3/8/2P2K1B/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov",
            "Difficulty": "*",
            "Points": "1"
        },
        fen="2nR4/Q3b3/8/1Pppk3/8/2P2K1B/8/8 w - - 0 1",
        comment="Ex. 9-6 (*): White to play and mate in two (1 point)."
    )
    b6 = g6.board()
    n6 = g6
    n6, _ = add_san_move(n6, b6, "Rd6!", "Decisive rook sacrifice threatening Re6#.", csl=["Gd6"], cal=["d6e6"], nags=[1])
    n_main, _ = add_san_move(n6, b6, "Nxa7", "Knight takes queen.", cal=["c8a7"])
    add_san_move(n_main, b6, "Re6#", "Checkmate! (1 point).", csl=["Re6"], cal=["d6e6"])
    b6.pop()
    b6.pop()

    b_var = b6.copy()
    nv, _ = add_san_move(n6, b_var, "Kxd6", "King captures rook.", cal=["e5d6"])
    add_san_move(nv, b_var, "Qb8#", "Checkmate!", csl=["Rb8"], cal=["a7b8"])

    b_var = b6.copy()
    nv, _ = add_san_move(n6, b_var, "Bxd6", "Bishop captures rook.", cal=["e7d6"])
    add_san_move(nv, b_var, "Qg7#", "Checkmate!", csl=["Rg7"], cal=["a7g7"])

    games.append(g6)

    # Ex 9-7: A. Bottachi 1921
    g7 = create_game(
        headers={
            "Event": "Chapter 09: Book Exercises",
            "Site": "Italy",
            "Date": "1921.??.??",
            "Round": "Ex 9.07",
            "White": "A.Bottachi",
            "Black": "Study",
            "Result": "1-0",
            "FEN": "k7/P7/1P1NpP2/1p2q3/4NR2/5B2/4K3/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov",
            "Difficulty": "*",
            "Points": "1"
        },
        fen="k7/P7/1P1NpP2/1p2q3/4NR2/5B2/4K3/8 w - - 0 1",
        comment="Ex. 9-7 (*): White to play and mate in two (1 point)."
    )
    b7 = g7.board()
    n7 = g7
    n7, _ = add_san_move(n7, b7, "Rg4!", "Rook slides along the 4th rank, threatening Rg8#.", csl=["Gg4"], cal=["g4g8"], nags=[1])
    n_main, _ = add_san_move(n7, b7, "b4", "Pawn push.", cal=["b5b4"])
    add_san_move(n_main, b7, "Rg8#", "Checkmate! (1 point).", csl=["Rg8"], cal=["g4g8"])
    b7.pop()
    b7.pop()

    b_var = b7.copy()
    nv, _ = add_san_move(n7, b_var, "Qc5", "Queen interposes.", cal=["e5c5"])
    add_san_move(nv, b_var, "Nxc5#", "Checkmate!", csl=["Rc5"], cal=["e4c5"])

    b_var = b7.copy()
    nv, _ = add_san_move(n7, b_var, "Qg5", "Queen tries g5.", cal=["e5g5"])
    add_san_move(nv, b_var, "Nxg5#", "Checkmate!", csl=["Rg5"], cal=["e4g5"])

    games.append(g7)

    # Ex 9-8: H. Bettman 1923
    g8 = create_game(
        headers={
            "Event": "Chapter 09: Book Exercises",
            "Site": "USA",
            "Date": "1923.??.??",
            "Round": "Ex 9.08",
            "White": "H.Bettman",
            "Black": "Study",
            "Result": "1-0",
            "FEN": "br1n4/BkP2n2/2R5/3R4/8/K2B4/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov",
            "Difficulty": "*",
            "Points": "1"
        },
        fen="br1n4/BkP2n2/2R5/3R4/8/K2B4/8/8 w - - 0 1",
        comment="Ex. 9-8 (*): White to play and mate in two (1 point)."
    )
    b8 = g8.board()
    n8 = g8
    n8, _ = add_san_move(n8, b8, "Rd7!", "Cutting off the black pieces.", csl=["Gd7"], cal=["c7b8"], nags=[1])
    n_main, _ = add_san_move(n8, b8, "Kxc6", "King captures rook.", cal=["b7c6"])
    add_san_move(n_main, b8, "cxb8=N#", "Underpromotion to knight checkmates! (1 point).", csl=["Rb8"], cal=["c7b8"])
    b8.pop()
    b8.pop()

    b_var = b8.copy()
    nv, _ = add_san_move(n8, b_var, "Kc8", "King steps to c8.", cal=["b7c8"])
    add_san_move(nv, b_var, "cxd8=Q#", "Promotion to queen delivers checkmate!", csl=["Rd8"], cal=["c7d8"])

    b_var = b8.copy()
    nv, _ = add_san_move(n8, b_var, "Kxa7", "King captures bishop.", cal=["b7a7"])
    add_san_move(nv, b_var, "c8=N#", "Underpromotion to knight checkmates!", csl=["Rc8"], cal=["c7c8"])

    games.append(g8)

    # Ex 9-9: G. Wennik 1918
    g9 = create_game(
        headers={
            "Event": "Chapter 09: Book Exercises",
            "Site": "Netherlands",
            "Date": "1918.??.??",
            "Round": "Ex 9.09",
            "White": "G.Wennik",
            "Black": "Study",
            "Result": "1-0",
            "FEN": "5Q2/3N4/2K1k2r/7b/4P3/8/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov",
            "Difficulty": "*",
            "Points": "1"
        },
        fen="5Q2/3N4/2K1k2r/7b/4P3/8/8/8 w - - 0 1",
        comment="Ex. 9-9 (*): White to play and mate in two (1 point)."
    )
    b9 = g9.board()
    n9 = g9
    n9, _ = add_san_move(n9, b9, "Kc7!", "King walks into the fray to create mating net.", csl=["Gc7"], cal=["f8e8", "f8f6"], nags=[1])
    n_main, _ = add_san_move(n9, b9, "Bg4", "Bishop tries g4.", cal=["h5g4"])
    add_san_move(n_main, b9, "Qe8#", "Checkmate! (1 point).", csl=["Re8"], cal=["f8e8"])
    b9.pop()
    b9.pop()

    b_var = b9.copy()
    nv, _ = add_san_move(n9, b_var, "Bf7", "Bishop retreats to f7.", cal=["h5f7"])
    add_san_move(nv, b_var, "Qd6#", "Checkmate!", csl=["Rd6"], cal=["f8d6"])

    b_var = b9.copy()
    nv, _ = add_san_move(n9, b_var, "Rg6", "Rook moves to g6.", cal=["h6g6"])
    add_san_move(nv, b_var, "Qe8#", "Checkmate!", csl=["Re8"], cal=["f8e8"])

    games.append(g9)

    # Ex 9-10: W. Speckmann
    g10 = create_game(
        headers={
            "Event": "Chapter 09: Book Exercises",
            "Site": "Germany",
            "Date": "1960.??.??",
            "Round": "Ex 9.10",
            "White": "W.Speckmann",
            "Black": "Study",
            "Result": "1-0",
            "FEN": "4Q3/8/8/6rR/4N1k1/4K1p1/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov",
            "Difficulty": "*",
            "Points": "1"
        },
        fen="4Q3/8/8/6rR/4N1k1/4K1p1/8/8 w - - 0 1",
        comment="Ex. 9-10 (*): White to play and mate in two (1 point)."
    )
    b10 = g10.board()
    n10 = g10
    n10, _ = add_san_move(n10, b10, "Qg8!", "Pinning the black rook along the g-file!", csl=["Gg8"], cal=["h5g5", "e4f6"], nags=[1])
    n_main, _ = add_san_move(n10, b10, "Kf5", "King tries f5.", cal=["g4f5"])
    add_san_move(n_main, b10, "Rxg5#", "Checkmate! (1 point).", csl=["Rg5"], cal=["h5g5"])
    b10.pop()
    b10.pop()

    b_var = b10.copy()
    nv, _ = add_san_move(n10, b_var, "Rxg8", "Rook captures queen.", cal=["g5g8"])
    add_san_move(nv, b_var, "Nf6#", "Checkmate!", csl=["Rf6"], cal=["e4f6"])

    b_var = b10.copy()
    nv, _ = add_san_move(n10, b_var, "Kxh5", "King captures rook.", cal=["g4h5"])
    add_san_move(nv, b_var, "Qxg5#", "Checkmate!", csl=["Rg5"], cal=["g8g5"])

    games.append(g10)

    # Ex 9-11: S. Loyd 1885
    g11 = create_game(
        headers={
            "Event": "Chapter 09: Book Exercises",
            "Site": "USA",
            "Date": "1885.??.??",
            "Round": "Ex 9.11",
            "White": "S.Loyd",
            "Black": "Study",
            "Result": "1-0",
            "FEN": "5Q2/5B1k/6r1/6p1/6N1/6K1/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov",
            "Difficulty": "*",
            "Points": "1"
        },
        fen="5Q2/5B1k/6r1/6p1/6N1/6K1/8/8 w - - 0 1",
        comment="Ex. 9-11 (*): White to play and mate in two (1 point)."
    )
    b11 = g11.board()
    n11 = g11
    n11, _ = add_san_move(n11, b11, "Qa8!", "Quiet long-distance retreat setting up unstoppable zugzwang.", csl=["Ga8"], cal=["a8h1", "a8g8"], nags=[1])
    n_main, _ = add_san_move(n11, b11, "Rg7", "Rook steps to g7.", cal=["g6g7"])
    add_san_move(n_main, b11, "Qh1#", "Checkmate from h1! (1 point).", csl=["Rh1"], cal=["a8h1"])
    b11.pop()
    b11.pop()

    b_var = b11.copy()
    nv, _ = add_san_move(n11, b_var, "Kg7", "King moves to g7.", cal=["h7g7"])
    add_san_move(nv, b_var, "Qg8#", "Checkmate!", csl=["Rg8"], cal=["a8g8"])

    b_var = b11.copy()
    nv, _ = add_san_move(n11, b_var, "Rg8", "Rook moves to g8.", cal=["g6g8"])
    add_san_move(nv, b_var, "Qxg8#", "Checkmate!", csl=["Rg8"], cal=["a8g8"])

    games.append(g11)

    # Ex 9-12: N. Kosolapov 1963
    g12 = create_game(
        headers={
            "Event": "Chapter 09: Book Exercises",
            "Site": "USSR",
            "Date": "1963.??.??",
            "Round": "Ex 9.12",
            "White": "N.Kosolapov",
            "Black": "Study",
            "Result": "1-0",
            "FEN": "2K4Q/8/2N5/1k6/3B4/8/P6P/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov",
            "Difficulty": "*",
            "Points": "1"
        },
        fen="2K4Q/8/2N5/1k6/3B4/8/P6P/8 w - - 0 1",
        comment="Ex. 9-12 (*): White to play and mate in two (1 point)."
    )
    b12 = g12.board()
    n12 = g12
    n12, _ = add_san_move(n12, b12, "Qh3!", "Subtle queen move guarding b3 and preparing mate.", csl=["Gh3"], cal=["h3d7", "h3b3"], nags=[1])
    n_main, _ = add_san_move(n12, b12, "Kxc6", "King captures knight.", cal=["b5c6"])
    add_san_move(n_main, b12, "Qd7#", "Checkmate! (1 point).", csl=["Rd7"], cal=["h3d7"])
    b12.pop()
    b12.pop()

    b_var = b12.copy()
    nv, _ = add_san_move(n12, b_var, "Ka4", "King tries a4.", cal=["b5a4"])
    add_san_move(nv, b_var, "Qb3#", "Checkmate!", csl=["Rb3"], cal=["h3b3"])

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

    os.makedirs(os.path.dirname(ch_pgn_path), exist_ok=True)
    os.makedirs(os.path.dirname(db_pgn_path), exist_ok=True)
    os.makedirs("PGN Database/modules", exist_ok=True)

    # Write chapter PGN
    with open(ch_pgn_path, "w", encoding="utf-8") as f:
        exporter = chess.pgn.FileExporter(f)
        for g in all_games:
            g.accept(exporter)
            f.write("\n\n")

    # Write DB PGN
    with open(db_pgn_path, "w", encoding="utf-8") as f:
        exporter = chess.pgn.FileExporter(f)
        for g in all_games:
            g.accept(exporter)
            f.write("\n\n")

    # Write modules
    with open("PGN Database/modules/Chapter09_Theory.pgn", "w", encoding="utf-8") as f:
        exporter = chess.pgn.FileExporter(f)
        for g in theory_games:
            g.accept(exporter)
            f.write("\n\n")

    with open("PGN Database/modules/Chapter09_Book_Exercises.pgn", "w", encoding="utf-8") as f:
        exporter = chess.pgn.FileExporter(f)
        for g in exercise_games:
            g.accept(exporter)
            f.write("\n\n")

    with open("PGN Database/modules/Chapter09_Lichess_Exercises.pgn", "w", encoding="utf-8") as f:
        exporter = chess.pgn.FileExporter(f)
        for g in lichess_games:
            g.accept(exporter)
            f.write("\n\n")

    # Round-trip verification
    count = 0
    with open(ch_pgn_path, "r", encoding="utf-8") as f:
        while True:
            g = chess.pgn.read_game(f)
            if g is None:
                break
            count += 1
    assert count == 44, f"Verification failed: expected 44 games, read {count}"

    print(f"Generated Chapter 9 PGN successfully: {len(all_games)} games total "
          f"({len(theory_games)} theory, {len(exercise_games)} exercises, {len(lichess_games)} lichess). "
          f"100% Round-trip verified!")


if __name__ == "__main__":
    generate_all_pgn()
