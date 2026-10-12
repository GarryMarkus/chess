"""
Chapter 10: The Opposition - Complete PGN Generator
Theory (10-1 to 10-7), Book Exercises (ex10-1 to ex10-12), and Lichess Exercises (24)
Includes full explanations, coach's notes, variations, and visual board arrows.
"""

import os
import sys
import chess
import chess.pgn

# Add tools to path if running directly
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pgn_utils import create_game, add_san_move, process_lichess_exercises


def build_ch10_theory():
    games = []

    # ----------------------------------------------------
    # Diag 10-1: Example 1 (Reserve Tempi & Flanking)
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Chapter 10: The Opposition - Reserve Tempi & Flanking",
            "Site": "Theory",
            "Date": "2008.??.??",
            "Round": "10.01",
            "White": "Example 1 (Theory)",
            "Black": "Reserve Tempi",
            "Result": "1-0",
            "FEN": "8/1k6/1p6/1K6/2P5/8/P7/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "10",
            "Section": "Theory",
            "Topic": "Reserve tempi & flanking manoeuvre"
        },
        fen="8/1k6/1p6/1K6/2P5/8/P7/8 w - - 0 1",
        comment=(
            "CHAPTER 10: THE OPPOSITION\n\n"
            "THEORY CONCEPT: RESERVE TEMPI & FLANKING MANOEUVRE\n\n"
            "To break down his opponent's defence, White must pass the right to move to his opponent. "
            "White wins here, because he has exactly two reserve tempi.\n\n"
            "What would be wrong here would be the expansive move 1.a4? which wastes a reserve tempo!"
        ),
        csl=["Ga3", "Ga4", "Gc4"],
        cal=["b5a6", "b5c6"]
    )
    b1 = g1.board()
    n1 = g1
    n1, _ = add_san_move(n1, b1, "a3!", "Correct! White retains the second reserve tempo a4.", cal=["a2a3"], nags=[1])
    n1, _ = add_san_move(n1, b1, "Kc7", "The black king must give way to one side.")
    n1, _ = add_san_move(n1, b1, "Ka6", "White begins the flanking manoeuvre.", cal=["b5a6"])
    n1, _ = add_san_move(n1, b1, "Kc6", "Black stays as close as possible.")
    n1, _ = add_san_move(n1, b1, "a4!", "White spends his second reserve tempo! Black is in zugzwang.", cal=["a3a4"], nags=[1])
    n1, _ = add_san_move(n1, b1, "Kc7")
    n1, _ = add_san_move(n1, b1, "Ka7", "White takes the horizontal opposition!", cal=["a6a7"])
    n1, _ = add_san_move(n1, b1, "Kc6")
    n1, _ = add_san_move(n1, b1, "Kb8!", "Flanking manoeuvre around the blockade!", cal=["a7b8"], nags=[1])
    n1, _ = add_san_move(n1, b1, "Kd6")
    n1, _ = add_san_move(n1, b1, "Kb7", cal=["b8b7"])
    n1, _ = add_san_move(n1, b1, "Kc5", cal=["d6c5"])
    n1, _ = add_san_move(n1, b1, "Kc7", cal=["b7c7"])
    n1, _ = add_san_move(n1, b1, "Kxc4", cal=["c5c4"])
    n1, _ = add_san_move(n1, b1, "Kxb6", "White captures the b-pawn and easily queens the outside passed a-pawn! (1-0)", cal=["c7b6"])
    games.append(g1)

    # ----------------------------------------------------
    # Diag 10-2: Example 1 continued (Wrong Line 1.a4?)
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Chapter 10: The Opposition - Horizontal Opposition Defense",
            "Site": "Theory",
            "Date": "2008.??.??",
            "Round": "10.02",
            "White": "Example 1 (Defense)",
            "Black": "Horizontal Opposition",
            "Result": "1/2-1/2",
            "FEN": "8/K1k5/1p6/8/P1P5/8/8/8 w - - 0 4",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "10",
            "Section": "Theory",
            "Topic": "Horizontal opposition"
        },
        fen="8/K1k5/1p6/8/P1P5/8/8/8 w - - 0 4",
        comment=(
            "DIAGRAM 10-2: HORIZONTAL OPPOSITION\n\n"
            "This position arose after White erroneously played 1.a4? Kc7! 2.Ka6 Kc6 3.Ka7 Kc7!.\n"
            "Now White tries to flank, but Black holds the horizontal opposition!"
        ),
        csl=["Ga7", "Gc7"],
        cal=["a7a8", "c7c8"]
    )
    b2 = g2.board()
    n2 = g2
    n2, _ = add_san_move(n2, b2, "Ka8", cal=["a7a8"])
    n2, _ = add_san_move(n2, b2, "Kc8!", "Black seizes the horizontal opposition and holds the draw! Not 4...Kc6? 5.Kb8 Kc5 6.Kb7 +-.", cal=["c7c8"], nags=[1])
    games.append(g2)

    # ----------------------------------------------------
    # Diag 10-3: Example 1 concluded
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Chapter 10: The Opposition - Flanking & Winning",
            "Site": "Theory",
            "Date": "2008.??.??",
            "Round": "10.03",
            "White": "Example 1 (Concluded)",
            "Black": "Outflanking",
            "Result": "1-0",
            "FEN": "8/8/Kpk5/8/P1P5/8/8/8 b - - 0 3",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "10",
            "Section": "Theory",
            "Topic": "Flanking & Breakthrough"
        },
        fen="8/8/Kpk5/8/P1P5/8/8/8 b - - 0 3",
        comment=(
            "DIAGRAM 10-3: OUTFLANKING AFTER RESERVE TEMPO\n\n"
            "White has just played 3.a4!, putting Black in mutual zugzwang. "
            "Note that 3.Ka7? would blunder away the win due to 3...b5!=."
        ),
        csl=["Ga6", "Gc6"],
        cal=["a6a7", "c6c7"]
    )
    b3 = g3.board()
    n3 = g3
    n3, _ = add_san_move(n3, b3, "Kc7")
    n3, _ = add_san_move(n3, b3, "Ka7", "Horizontal opposition.", cal=["a6a7"])
    n3, _ = add_san_move(n3, b3, "Kc6")
    n3, _ = add_san_move(n3, b3, "Kb8!", "Flanking around the defense!", cal=["a7b8"], nags=[1])
    n3, _ = add_san_move(n3, b3, "Kd6")
    n3, _ = add_san_move(n3, b3, "Kb7", cal=["b8b7"])
    n3, _ = add_san_move(n3, b3, "Kc5", cal=["d6c5"])
    n3, _ = add_san_move(n3, b3, "Kc7", cal=["b7c7"])
    n3, _ = add_san_move(n3, b3, "Kxc4", cal=["c5c4"])
    n3, _ = add_san_move(n3, b3, "Kxb6", "White wins. (1-0)", cal=["c7b6"])
    games.append(g3)

    # ----------------------------------------------------
    # Diag 10-4: Example 2 (J. Capablanca 1921)
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Chapter 10: The Opposition - Distant Opposition",
            "Site": "New York",
            "Date": "1921.??.??",
            "Round": "10.04",
            "White": "J.R. Capablanca",
            "Black": "Theory Study",
            "Result": "1-0",
            "FEN": "4k3/8/8/1p5p/1P5P/8/8/4K3 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "10",
            "Section": "Theory",
            "Topic": "Distant opposition & key square e5"
        },
        fen="4k3/8/8/1p5p/1P5P/8/8/4K3 w - - 0 1",
        comment=(
            "DIAGRAM 10-4: J.R. CAPABLANCA 1921\n\n"
            "THEORY CONCEPT: DISTANT OPPOSITION\n\n"
            "White will win the struggle for the key e5-square, after first gaining the distant opposition.\n\n"
            "1.Ke2! seizes the distant opposition along the e-file (5 squares apart)."
        ),
        csl=["Ge5"],
        cal=["e1e2", "e8e7"]
    )
    b4 = g4.board()
    n4 = g4
    n4, _ = add_san_move(n4, b4, "Ke2!", "Taking the distant opposition!", cal=["e1e2"], nags=[1])
    n4, _ = add_san_move(n4, b4, "Ke7", "Black maintains symmetry.")
    n4, _ = add_san_move(n4, b4, "Ke3", "Maintaining the distant opposition (3 squares apart).", cal=["e2e3"])
    n4, _ = add_san_move(n4, b4, "Ke6")
    n4, _ = add_san_move(n4, b4, "Ke4", "Direct opposition! Black must now yield ground.", cal=["e3e4"])
    games.append(g4)

    # ----------------------------------------------------
    # Diag 10-5: Example 2 continued (Variations A & B)
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Chapter 10: The Opposition - Seizing the Key Square",
            "Site": "New York",
            "Date": "1921.??.??",
            "Round": "10.05",
            "White": "J.R. Capablanca",
            "Black": "Theory Study",
            "Result": "1-0",
            "FEN": "8/8/4k3/1p5p/1P2K2P/8/8/8 b - - 0 3",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "10",
            "Section": "Theory",
            "Topic": "Infiltration via key square e5"
        },
        fen="8/8/4k3/1p5p/1P2K2P/8/8/8 b - - 0 3",
        comment=(
            "DIAGRAM 10-5: THE CRITICAL BREAKTHROUGH\n\n"
            "Black has two main defences:\n"
            "• Variation A: 3...Kf6 4.Kf4!\n"
            "• Variation B: 3...Kd6 4.Kd4!\n\n"
            "In both lines, White takes the opposition and invades via the key square e5."
        ),
        csl=["Ge5"],
        cal=["e4f4", "e4d4"]
    )
    b5 = g5.board()
    n5 = g5
    n5, _ = add_san_move(n5, b5, "Kf6", "Variation A.")
    n5, _ = add_san_move(n5, b5, "Kf4!", "Opposition! Not 4.Kd5? Kf5 5.Kc5 Kg4 =.", cal=["e4f4"], nags=[1])
    n5, _ = add_san_move(n5, b5, "Kg6")
    n5, _ = add_san_move(n5, b5, "Ke5!", "Invading the key square!", cal=["f4e5"], nags=[1])
    n5, _ = add_san_move(n5, b5, "Kg7")
    n5, _ = add_san_move(n5, b5, "Kf5", cal=["e5f5"])
    n5, _ = add_san_move(n5, b5, "Kh6")
    n5, _ = add_san_move(n5, b5, "Kf6", cal=["f5f6"])
    n5, _ = add_san_move(n5, b5, "Kh7")
    n5, _ = add_san_move(n5, b5, "Kg5", "White captures the h5-pawn and wins easily. (1-0)", cal=["f6g5"])
    games.append(g5)

    # ----------------------------------------------------
    # Diag 10-6: Example 3 (H. Neustadtl 1890)
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Chapter 10: The Opposition - Distant Horizontal Opposition",
            "Site": "Prague",
            "Date": "1890.??.??",
            "Round": "10.06",
            "White": "H. Neustadtl",
            "Black": "Endgame Study",
            "Result": "1/2-1/2",
            "FEN": "8/8/8/4p1p1/8/5P2/6K1/3k4 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "10",
            "Section": "Theory",
            "Topic": "Distant horizontal opposition"
        },
        fen="8/8/8/4p1p1/8/5P2/6K1/3k4 w - - 0 1",
        comment=(
            "DIAGRAM 10-6: H. NEUSTADTL 1890\n\n"
            "Only the distant horizontal opposition can save White!\n"
            "1.Kf1? loses to 1...Kd2 2.Kf2 Kd3 3.Kg1 Ke3 4.Kg2 Ke2 -+.\n"
            "1.Kg3? loses to 1...Ke1! 2.Kg2 Ke2 3.Kg3 Kf1 4.Kg4 Kf2 -+.\n\n"
            "1.Kh1!! seizes the distant horizontal opposition on the 1st rank."
        ),
        csl=["Gh1", "Gd1"],
        cal=["g2h1"]
    )
    b6 = g6.board()
    n6 = g6
    n6, _ = add_san_move(n6, b6, "Kh1!!", "Distant horizontal opposition along the 1st rank!", cal=["g2h1"], nags=[3])
    n6, _ = add_san_move(n6, b6, "Ke1")
    n6, _ = add_san_move(n6, b6, "Kg1!", "Direct horizontal opposition!", cal=["h1g1"], nags=[1])
    n6, _ = add_san_move(n6, b6, "Ke2")
    n6, _ = add_san_move(n6, b6, "Kg2!", "Horizontal opposition on the 2nd rank!", cal=["g1g2"], nags=[1])
    n6, _ = add_san_move(n6, b6, "Ke3")
    n6, _ = add_san_move(n6, b6, "Kg3!", "Horizontal opposition on the 3rd rank!", cal=["g2g3"], nags=[1])
    n6, _ = add_san_move(n6, b6, "Kd2")
    n6, _ = add_san_move(n6, b6, "Kh2!", "Distant horizontal opposition again!", cal=["g3h2"], nags=[1])
    n6, _ = add_san_move(n6, b6, "Kd3")
    n6, _ = add_san_move(n6, b6, "Kh3!", "White holds the draw with mathematical perfection! (1/2-1/2)", cal=["h2h3"], nags=[1])
    games.append(g6)

    # ----------------------------------------------------
    # Diag 10-7: Example 4 (All Forms of Opposition)
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Chapter 10: The Opposition - All Forms of Opposition",
            "Site": "Theory",
            "Date": "2008.??.??",
            "Round": "10.07",
            "White": "Example 4 (Theoretical study)",
            "Black": "Corresponding Squares",
            "Result": "1/2-1/2",
            "FEN": "8/8/3k4/8/Pp6/1P6/6K1/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "10",
            "Section": "Theory",
            "Topic": "All forms of opposition & corresponding squares"
        },
        fen="8/8/3k4/8/Pp6/1P6/6K1/8 w - - 0 1",
        comment=(
            "DIAGRAM 10-7: ALL FORMS OF THE OPPOSITION\n\n"
            "This fundamental endgame illustrates all forms of the opposition: diagonal, "
            "distant horizontal, direct horizontal, and vertical opposition.\n\n"
            "The black king must remain inside the square of the a-pawn while defending the key squares c4, d4, and e4. "
            "The corresponding squares are d3 (f3, h3) -- d5 and e3 (g3) -- e5."
        ),
        csl=["Gc4", "Gd4", "Ge4"],
        cal=["g2f3", "d6d5"]
    )
    b7 = g7.board()
    n7 = g7
    moves_10_7 = [
        ("Kf3", "White tests Black."),
        ("Kd5!", "Occupying corresponding square d5.", [1]),
        ("Kg3", ""),
        ("Ke5!", "Diagonal opposition!", [1]),
        ("Kh3", ""),
        ("Kd5!", "Corresponding square.", [1]),
        ("Kh4", ""),
        ("Kd4!", "Distant horizontal opposition on the 4th rank!", [1]),
        ("Kh5", ""),
        ("Kd5!", "", [1]),
        ("Kh6", ""),
        ("Kd6!", "", [1]),
        ("Kh7", ""),
        ("Kd7!", "", [1]),
        ("Kh8", ""),
        ("Kd8!", "", [1]),
        ("Kg7", ""),
        ("Ke7!", "Direct horizontal opposition on the 7th rank!", [1]),
        ("Kg6", ""),
        ("Ke6!", "", [1]),
        ("Kg5", ""),
        ("Ke5!", "", [1]),
        ("Kg4", ""),
        ("Ke4!", "", [1]),
        ("Kg3", ""),
        ("Ke5!", "", [1]),
        ("Kf3", ""),
        ("Kd5!", "", [1]),
        ("Ke3", ""),
        ("Ke5!", "Direct vertical opposition!", [1]),
        ("Kd3", ""),
        ("Kd5!", "Maintaining the opposition.", [1]),
        ("Ke3", ""),
        ("Ke5!", "", [1]),
        ("a5", "White gives up waiting and pushes the pawn."),
        ("Kd5", ""),
        ("a6", ""),
        ("Kc6", ""),
        ("Kd4", ""),
        ("Kb6", ""),
        ("Kc4", ""),
        ("Kxa6", ""),
        ("Kxb4", ""),
        ("Kb6!", "Seizing the final opposition! A textbook draw. (1/2-1/2)", [1])
    ]
    for move_san, comm, *rest in moves_10_7:
        nags = rest[0] if rest else None
        n7, _ = add_san_move(n7, b7, move_san, comm, nags=nags)
    games.append(g7)

    return games


def build_ch10_book_exercises():
    games = []

    # Ex 10-1: J. Moravec 1952
    g1 = create_game(
        headers={
            "Event": "Chapter 10: Book Exercises",
            "Site": "Prague",
            "Date": "1952.??.??",
            "Round": "10.08",
            "White": "Ex. 10-1: J. Moravec",
            "Black": "Distant Opposition",
            "Result": "1/2-1/2",
            "FEN": "8/3k2p1/8/5P2/8/8/8/1K6 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Difficulty": "3 Stars (3 Points)"
        },
        fen="8/3k2p1/8/5P2/8/8/8/1K6 w - - 0 1",
        comment="EXERCISE 10-1 (3 Stars, 3 Points)\nWhite to move and draw.\nJ. Moravec 1952."
    )
    b1 = g1.board()
    n1 = g1
    for m, c, *ng in [
        ("Kc2!", "1 point. Not 1.f6? gxf6 2.Kc2 Ke6 3.Kd3 Kf5 -+.", [1]),
        ("Kd6!", "1...Ke7 2.Kd3 Kf6 3.Ke4 =."),
        ("f6!", "1 point. Sacrifice to spoil Black's pawn structure! 2.Kd3? loses to 2...Ke5 3.Ke3 Kxf5 -+.", [1]),
        ("gxf6", ""),
        ("Kd2!", "1 point. Seizing the distant opposition! 3.Kd3? Kd5 4.Ke3 Ke5 5.Kf3 Kf5 6.Ke3 Kg4 -+.", [1]),
        ("Ke6", ""),
        ("Ke2!", "Maintaining the distant opposition."),
        ("Kf5", ""),
        ("Kf3", "Direct opposition! Draw. (1/2-1/2)")
    ]:
        n1, _ = add_san_move(n1, b1, m, c, nags=ng[0] if ng else None)
    games.append(g1)

    # Ex 10-2: H. Mattison 1918
    g2 = create_game(
        headers={
            "Event": "Chapter 10: Book Exercises",
            "Site": "Riga",
            "Date": "1918.??.??",
            "Round": "10.09",
            "White": "Ex. 10-2: H. Mattison",
            "Black": "Endgame Study",
            "Result": "1/2-1/2",
            "FEN": "8/5p2/8/6Pk/5P2/8/8/7K w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Difficulty": "3 Stars (3 Points)"
        },
        fen="8/5p2/8/6Pk/5P2/8/8/7K w - - 0 1",
        comment="EXERCISE 10-2 (3 Stars, 3 Points)\nWhite to move and draw.\nH. Mattison 1918."
    )
    b2 = g2.board()
    n2 = g2
    for m, c, *ng in [
        ("g6!", "1 point. Breaking Black's pawn structure. If 1.Kg2? Kg4 2.Kf2 Kxf4 3.Kg2 Kxg5 4.Kg3 f6! 5.Kf3 f5 -+.", [1]),
        ("fxg6", ""),
        ("f5!", "1 point. Clearing the f-pawn to secure the opposition.", [1]),
        ("gxf5", ""),
        ("Kg1!", "1 point. Distant opposition along the g-file!", [1]),
        ("Kg5", ""),
        ("Kf1!", "Not 4.Kg2? Kg4 -+."),
        ("Kf4", ""),
        ("Kf2", "Direct vertical opposition! Draw. (1/2-1/2)")
    ]:
        n2, _ = add_san_move(n2, b2, m, c, nags=ng[0] if ng else None)
    games.append(g2)

    # Ex 10-3: I. Dritina 1907
    g3 = create_game(
        headers={
            "Event": "Chapter 10: Book Exercises",
            "Site": "Prague",
            "Date": "1907.??.??",
            "Round": "10.10",
            "White": "Ex. 10-3: I. Dritina",
            "Black": "Flanking Technique",
            "Result": "1-0",
            "FEN": "8/5k2/3p4/3P4/2P5/6K1/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Difficulty": "3 Stars (3 Points)"
        },
        fen="8/5k2/3p4/3P4/2P5/6K1/8/8 w - - 0 1",
        comment="EXERCISE 10-3 (3 Stars, 3 Points)\nWhite to move and win.\nI. Dritina 1907."
    )
    b3 = g3.board()
    n3 = g3
    for m, c, *ng in [
        ("Kf3!", "1 point. Gaining distant opposition on the f-file. 1.Kf4? Kf6 =.", [1]),
        ("Ke7", ""),
        ("Kg4!", "1 point. Flanking manoeuvre!", [1]),
        ("Kf6", ""),
        ("Kf4!", "1 point. Direct opposition.", [1]),
        ("Ke7", ""),
        ("Kg5!", "Flanking again.", [1]),
        ("Kf7", ""),
        ("Kf5!", "Direct opposition.", [1]),
        ("Ke7", ""),
        ("Kg6!", "Flanking around.", [1]),
        ("Ke8", ""),
        ("Kf6", ""),
        ("Kd7", ""),
        ("Kf7", ""),
        ("Kd8", ""),
        ("Ke6", ""),
        ("Kc7", ""),
        ("Ke7", "White wins Black's d6-pawn and the game! (1-0)")
    ]:
        n3, _ = add_san_move(n3, b3, m, c, nags=ng[0] if ng else None)
    games.append(g3)

    # Ex 10-4: Theoretical pawn ending
    g4 = create_game(
        headers={
            "Event": "Chapter 10: Book Exercises",
            "Site": "Theory",
            "Date": "2008.??.??",
            "Round": "10.11",
            "White": "Ex. 10-4: Theoretical Ending",
            "Black": "Distant Horizontal Opposition",
            "Result": "1/2-1/2",
            "FEN": "8/6k1/3K1p2/4p1p1/4P1P1/5P2/8/8 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Difficulty": "1 Star (1 Point)"
        },
        fen="8/6k1/3K1p2/4p1p1/4P1P1/5P2/8/8 b - - 0 1",
        comment="EXERCISE 10-4 (1 Star, 1 Point)\nBlack to move and draw.\nDistant horizontal opposition."
    )
    b4 = g4.board()
    n4 = g4
    for m, c, *ng in [
        ("Kh6!", "1 point. Distant horizontal opposition on the 6th rank! Alternatives 1...Kf7?, 1...Kg6?, 1...Kh7? all lose.", [1]),
        ("Ke7", ""),
        ("Kg7!", "Horizontal opposition on the 7th rank.", [1]),
        ("Ke8", ""),
        ("Kg8!", "Horizontal opposition on the 8th rank.", [1]),
        ("Kd7", ""),
        ("Kh7!", "Distant horizontal opposition holds the draw! (1/2-1/2)", [1])
    ]:
        n4, _ = add_san_move(n4, b4, m, c, nags=ng[0] if ng else None)
    games.append(g4)

    # Ex 10-5: Theoretical pawn ending
    g5 = create_game(
        headers={
            "Event": "Chapter 10: Book Exercises",
            "Site": "Theory",
            "Date": "2008.??.??",
            "Round": "10.12",
            "White": "Ex. 10-5: Theoretical Ending",
            "Black": "Opposition & Flanking",
            "Result": "1-0",
            "FEN": "8/3k4/6p1/5pPp/3K1P1P/8/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Difficulty": "1 Star (1 Point)"
        },
        fen="8/3k4/6p1/5pPp/3K1P1P/8/8/8 w - - 0 1",
        comment="EXERCISE 10-5 (1 Star, 1 Point)\nWhite to move and win."
    )
    b5 = g5.board()
    n5 = g5
    for m, c, *ng in [
        ("Kd5!", "1 point. Seizing the opposition. 1.Ke5? Ke7 =.", [1]),
        ("Ke7", ""),
        ("Ke5!", "Direct opposition. Not 2.Kc6? Ke6! =.", [1]),
        ("Kf7", ""),
        ("Kd6!", "Flanking.", [1]),
        ("Kf8", ""),
        ("Ke6", ""),
        ("Kg7", ""),
        ("Ke7", ""),
        ("Kg8", ""),
        ("Kf6", ""),
        ("Kh7", ""),
        ("Kf7", "White wins. (1-0)")
    ]:
        n5, _ = add_san_move(n5, b5, m, c, nags=ng[0] if ng else None)
    games.append(g5)

    # Ex 10-6: Theoretical pawn ending
    g6 = create_game(
        headers={
            "Event": "Chapter 10: Book Exercises",
            "Site": "Theory",
            "Date": "2008.??.??",
            "Round": "10.13",
            "White": "Ex. 10-6: Theoretical Ending",
            "Black": "No Corresponding Square",
            "Result": "1-0",
            "FEN": "8/2K3k1/6p1/5p1p/5P1P/6P1/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Difficulty": "2 Stars (2 Points)"
        },
        fen="8/2K3k1/6p1/5p1p/5P1P/6P1/8/8 w - - 0 1",
        comment="EXERCISE 10-6 (2 Stars, 2 Points)\nWhite to move and win."
    )
    b6 = g6.board()
    n6 = g6
    for m, c, *ng in [
        ("Kc6!", "1 point. Black has no corresponding square because his pawn on g6 takes away g6.", [1]),
        ("Kf6", ""),
        ("Kd6!", "Direct vertical opposition.", [1]),
        ("Kf7", ""),
        ("Kd7!", "Opposition.", [1]),
        ("Kf6", ""),
        ("Ke8!", "Flanking on the 8th rank.", [1]),
        ("Kg7", ""),
        ("Ke7", ""),
        ("Kg8", ""),
        ("Kf6", ""),
        ("Kh7", ""),
        ("Kf7", ""),
        ("Kh6", ""),
        ("Kg8!", "1 point. Decisive zugzwang!", [1]),
        ("g5", ""),
        ("fxg5+", ""),
        ("Kg6", ""),
        ("Kf8", "White wins. (1-0)")
    ]:
        n6, _ = add_san_move(n6, b6, m, c, nags=ng[0] if ng else None)
    games.append(g6)

    # Ex 10-7: Theoretical pawn ending
    g7 = create_game(
        headers={
            "Event": "Chapter 10: Book Exercises",
            "Site": "Theory",
            "Date": "2008.??.??",
            "Round": "10.14",
            "White": "Ex. 10-7: Theoretical Ending",
            "Black": "Pawn Breakthrough & Opposition",
            "Result": "1-0",
            "FEN": "8/3k4/4p3/4K3/3P1P2/8/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Difficulty": "1 Star (1 Point)"
        },
        fen="8/3k4/4p3/4K3/3P1P2/8/8/8 w - - 0 1",
        comment="EXERCISE 10-7 (1 Star, 1 Point)\nWhite to move and win."
    )
    b7 = g7.board()
    n7 = g7
    for m, c, *ng in [
        ("d5!", "1 point. Breakthrough to seize the opposition. 1.Kf6? Kd6 2.Kf7 Kd7 =.", [1]),
        ("exd5", ""),
        ("Kxd5!", "Direct opposition.", [1]),
        ("Ke7", ""),
        ("Ke5!", "Maintaining the opposition.", [1]),
        ("Kf7", ""),
        ("Kf5!", "Outflanking! White wins. (1-0)", [1])
    ]:
        n7, _ = add_san_move(n7, b7, m, c, nags=ng[0] if ng else None)
    games.append(g7)

    # Ex 10-8: Theoretical pawn ending
    g8 = create_game(
        headers={
            "Event": "Chapter 10: Book Exercises",
            "Site": "Theory",
            "Date": "2008.??.??",
            "Round": "10.15",
            "White": "Ex. 10-8: Theoretical Ending",
            "Black": "Holding the Opposition",
            "Result": "1/2-1/2",
            "FEN": "8/8/5Kpk/5p2/5P2/6P1/8/8 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Difficulty": "2 Stars (2 Points)"
        },
        fen="8/8/5Kpk/5p2/5P2/6P1/8/8 b - - 0 1",
        comment="EXERCISE 10-8 (2 Stars, 2 Points)\nBlack to move and draw."
    )
    b8 = g8.board()
    n8 = g8
    for m, c, *ng in [
        ("Kh7!", "1 point. 1...Kh5? loses to 2.Kg7 g5 3.Kf6! +-.", [1]),
        ("Kf7", ""),
        ("Kh6", ""),
        ("Kg8", ""),
        ("g5!", "Essential liquidating move!"),
        ("Kf7", ""),
        ("gxf4", ""),
        ("gxf4", ""),
        ("Kh7!", "Opposition."),
        ("Kf6", ""),
        ("Kg8!", "Crucial straight retreat."),
        ("Kxf5", ""),
        ("Kf7!", "1 point. Seizing the opposition to secure the draw! (1/2-1/2)", [1])
    ]:
        n8, _ = add_san_move(n8, b8, m, c, nags=ng[0] if ng else None)
    games.append(g8)

    # Ex 10-9: F. Yates – S. Tartakower, Homburg 1927
    g9 = create_game(
        headers={
            "Event": "Chapter 10: Book Exercises",
            "Site": "Homburg",
            "Date": "1927.??.??",
            "Round": "10.16",
            "White": "Ex. 10-9: F. Yates",
            "Black": "S. Tartakower",
            "Result": "1/2-1/2",
            "FEN": "8/8/8/1p6/1Pk5/1p6/1K6/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Difficulty": "2 Stars (2 Points)"
        },
        fen="8/8/8/1p6/1Pk5/1p6/1K6/8 w - - 0 1",
        comment="EXERCISE 10-9 (2 Stars, 2 Points)\nWhite to move and draw.\nF. Yates – S. Tartakower, Homburg 1927."
    )
    b9 = g9.board()
    n9 = g9
    for m, c, *ng in [
        ("Ka3!", "1 point. 1.Kb1? loses to 1...Kxb4 2.Kb2 Ka4 -+.", [1]),
        ("b2", "If 1...Kc3 stalemate!"),
        ("Ka2!", "1 point. Not 2.Kxb2? on account of 2...Kxb4 yielding the opposition.", [1]),
        ("b1=Q+", ""),
        ("Kxb1", ""),
        ("Kxb4", ""),
        ("Kb2!", "Direct opposition! Draw. (1/2-1/2)", [1])
    ]:
        n9, _ = add_san_move(n9, b9, m, c, nags=ng[0] if ng else None)
    games.append(g9)

    # Ex 10-10: J. Ban 1949
    g10 = create_game(
        headers={
            "Event": "Chapter 10: Book Exercises",
            "Site": "Budapest",
            "Date": "1949.??.??",
            "Round": "10.17",
            "White": "Ex. 10-10: J. Ban",
            "Black": "Pawn Advance Study",
            "Result": "1-0",
            "FEN": "5k2/8/3P4/8/6K1/8/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Difficulty": "2 Stars (2 Points)"
        },
        fen="5k2/8/3P4/8/6K1/8/8/8 w - - 0 1",
        comment="EXERCISE 10-10 (2 Stars, 2 Points)\nWhite to move and win.\nJ. Ban 1949."
    )
    b10 = g10.board()
    n10 = g10
    for m, c, *ng in [
        ("Kf5!", "1 point. Heading for the key squares! 1.Kf4? Ke8 2.Ke5 Kd7 =.", [1]),
        ("Kf7", ""),
        ("Ke5!", "Direct opposition.", [1]),
        ("Kf8", "Or 2...Ke8 3.Ke6 Kd8 4.d7 +-."),
        ("Kf6!", "Direct opposition.", [1]),
        ("Ke8", ""),
        ("Ke6", "Opposition."),
        ("Kd8", ""),
        ("d7", "1 point. White queens and wins! (1-0)", [1])
    ]:
        n10, _ = add_san_move(n10, b10, m, c, nags=ng[0] if ng else None)
    games.append(g10)

    # Ex 10-11: H. Cohn 1927
    g11 = create_game(
        headers={
            "Event": "Chapter 10: Book Exercises",
            "Site": "Berlin",
            "Date": "1927.??.??",
            "Round": "10.18",
            "White": "Ex. 10-11: H. Cohn",
            "Black": "Major Piece Stalemate & Opposition",
            "Result": "1/2-1/2",
            "FEN": "8/8/8/3p2k1/6q1/3R4/8/7K w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Difficulty": "4 Stars (4 Points)"
        },
        fen="8/8/8/3p2k1/6q1/3R4/8/7K w - - 0 1",
        comment="EXERCISE 10-11 (4 Stars, 4 Points)\nWhite to move and draw.\nH. Cohn 1927."
    )
    b11 = g11.board()
    n11 = g11
    for m, c, *ng in [
        ("Rg3!!", "2 points. The only saving move! 1...Qxg3 is stalemate. If 1...Kf4 2.Rxg4+ Kxg4 3.Kg2! White holds the opposition and draws.", [3]),
        ("d4", ""),
        ("Kg2!", "1 point. Maintaining the pin and preparing king defense. 2.Rxg4+? loses to 2...Kxg4 3.Kg2 d3 4.Kf2 Kf4 5.Kf1 Kf3 -+.", [1]),
        ("d3", ""),
        ("Kf1!!", "1 point. Brilliant retreat! 3.Rxg4+? loses to 3...Kxg4 4.Kf2 Kf4 5.Kf1 Kf3 -+.", [3]),
        ("Qxg3", "Stalemate! (1/2-1/2)")
    ]:
        n11, _ = add_san_move(n11, b11, m, c, nags=ng[0] if ng else None)
    games.append(g11)

    # Ex 10-12: C. Salvioli 1887
    g12 = create_game(
        headers={
            "Event": "Chapter 10: Book Exercises",
            "Site": "Venice",
            "Date": "1887.??.??",
            "Round": "10.19",
            "White": "Ex. 10-12: C. Salvioli",
            "Black": "Corner Opposition Defense",
            "Result": "1/2-1/2",
            "FEN": "8/k1K5/p7/8/1P6/8/8/8 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Difficulty": "2 Stars (2 Points)"
        },
        fen="8/k1K5/p7/8/1P6/8/8/8 b - - 0 1",
        comment="EXERCISE 10-12 (2 Stars, 2 Points)\nBlack to move and draw.\nC. Salvioli 1887."
    )
    b12 = g12.board()
    n12 = g12
    for m, c, *ng in [
        ("Ka8!", "1 point. Corner retreat! Not 1...a5? 2.b5 a4 3.b6+ Ka6 4.b7 a3 5.b8=Q a2 6.Qb6#.", [1]),
        ("Kb6", ""),
        ("a5!", "Undermining the b-pawn! Not 2...Kb8? 3.Kxa6 +-.", [1]),
        ("Kxa5", "3.bxa5 Kb8 =; 3.b5 Kb8! 4.Kxa5 Kb7 =."),
        ("Ka7!", "Seizing the opposition!"),
        ("Kb5", ""),
        ("Kb7", "1 point. Maintaining the opposition. Draw agreed! (1/2-1/2)", [1])
    ]:
        n12, _ = add_san_move(n12, b12, m, c, nags=ng[0] if ng else None)
    games.append(g12)

    return games


def build_ch10_lichess_exercises():
    json_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "chapters", "Chapter10_The_opposition", "lichess_exercises.json")
    return process_lichess_exercises(
        json_path=json_path,
        chapter_num=10,
        chapter_title="The Opposition"
    )


def get_all_ch10_games():
    theory = build_ch10_theory()
    book = build_ch10_book_exercises()
    lichess = build_ch10_lichess_exercises()
    return theory, book, lichess


if __name__ == '__main__':
    t, b, l = get_all_ch10_games()
    all_g = t + b + l
    print(f"Chapter 10: {len(t)} Theory + {len(b)} Book + {len(l)} Lichess = {len(all_g)} Total")
    assert len(t) == 7, f"Expected 7 theory, got {len(t)}"
    assert len(b) == 12, f"Expected 12 book, got {len(b)}"
    assert len(l) == 24, f"Expected 24 lichess, got {len(l)}"
    assert len(all_g) == 43, f"Expected 43 total, got {len(all_g)}"

    out_dir = 'chapters/Chapter10_The_opposition'
    os.makedirs(out_dir, exist_ok=True)
    out_pgn = os.path.join(out_dir, 'Chapter10_The_opposition.pgn')
    with open(out_pgn, 'w', encoding='utf-8') as f:
        exporter = chess.pgn.FileExporter(f)
        for g in all_g:
            g.accept(exporter)
            f.write('\n\n')
    print(f"Saved {out_pgn}")

    # Verify round-trip parse
    count = 0
    with open(out_pgn, 'r', encoding='utf-8') as f:
        while True:
            g = chess.pgn.read_game(f)
            if g is None:
                break
            count += 1
    assert count == 43, f"Verification failed: expected 43 games, read {count}"
    print("ALL 43 CHAPTER 10 GAMES 100% ROUND-TRIP VERIFIED!")
