"""
Chapter 10: The Opposition - Complete PGN Generator (v2.1 Guideline Compliant)
Theory (10-1 to 10-7), Book Exercises (ex10-1 to ex10-12), and Lichess Exercises (24)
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
            "Wasting a reserve tempo immediately forfeits the win!"
        ),
        csl=["Ga3", "Ga4", "Gc4"],
        cal=["b5a6", "b5c6"]
    )
    b1 = g1.board()
    n1 = g1

    # Sideline 1.a4?
    b1_alt = b1.copy()
    n1_alt, _ = add_san_move(n1, b1_alt, "a4?", "Wasting a reserve tempo!", nags=[2])
    n1_alt, _ = add_san_move(n1_alt, b1_alt, "Kc7!", "Black takes the opposition.", nags=[1])
    n1_alt, _ = add_san_move(n1_alt, b1_alt, "Ka6")
    n1_alt, _ = add_san_move(n1_alt, b1_alt, "Kc6")
    n1_alt, _ = add_san_move(n1_alt, b1_alt, "Ka7")
    n1_alt, _ = add_san_move(n1_alt, b1_alt, "Kc7")
    n1_alt, _ = add_san_move(n1_alt, b1_alt, "Ka8")
    nb_alt = b1_alt.copy()
    n_blund, _ = add_san_move(n1_alt, nb_alt, "Kc6?", "Blunder allowing White to break through.", nags=[2])
    n_blund, _ = add_san_move(n_blund, nb_alt, "Kb8")
    n_blund, _ = add_san_move(n_blund, nb_alt, "Kc5")
    add_san_move(n_blund, nb_alt, "Kb7", "White wins (+-).")
    add_san_move(n1_alt, b1_alt, "Kc8!", "Black seizes the horizontal opposition and holds the draw! (1/2-1/2)", nags=[1])

    # Mainline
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
    # Diag 10-2: Example 1 continued (Horizontal Opposition)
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
            "This position arose after White erroneously wasted a reserve tempo.\n"
            "Now White tries to flank, but Black holds the horizontal opposition!"
        ),
        csl=["Ga7", "Gc7"],
        cal=["a7a8", "c7c8"]
    )
    b2 = g2.board()
    n2 = g2
    n2, _ = add_san_move(n2, b2, "Ka8", cal=["a7a8"])

    # Sideline 4...Kc6?
    b2_alt = b2.copy()
    n2_alt, _ = add_san_move(n2, b2_alt, "Kc6?", "Blunder allowing White to outflank.", nags=[2])
    n2_alt, _ = add_san_move(n2_alt, b2_alt, "Kb8")
    n2_alt, _ = add_san_move(n2_alt, b2_alt, "Kc5")
    add_san_move(n2_alt, b2_alt, "Kb7", "White wins (+-).")

    # Mainline
    n2, _ = add_san_move(n2, b2, "Kc8!", "Black seizes the horizontal opposition and holds the draw! (1/2-1/2)", cal=["c7c8"], nags=[1])
    games.append(g2)

    # ----------------------------------------------------
    # Diag 10-3: Example 1 concluded (Outflanking)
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
            "White has just spent the second reserve tempo, putting Black in mutual zugzwang."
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
    # Diag 10-4: Example 2 (J. Capablanca 1921 - Distant Opposition)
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
            "White will win the struggle for the key e5-square, after first gaining the distant opposition."
        ),
        csl=["Ge5"],
        cal=["e1e2", "e8e7"]
    )
    b4 = g4.board()
    n4 = g4
    n4, _ = add_san_move(n4, b4, "Ke2!", "Taking the distant opposition!", cal=["e1e2"], nags=[1])

    # Sideline 1...Kd7
    b4_v1 = b4.copy()
    n4_v1, _ = add_san_move(n4, b4_v1, "Kd7")
    n4_v1, _ = add_san_move(n4_v1, b4_v1, "Kd3")
    n4_v1, _ = add_san_move(n4_v1, b4_v1, "Kc6")
    add_san_move(n4_v1, b4_v1, "Ke4", "White invades (+-).")

    # Sideline 1...Kd8!?
    b4_v2 = b4.copy()
    n4_v2, _ = add_san_move(n4, b4_v2, "Kd8!?", "Flanking attempt.", nags=[14])
    n4_v2, _ = add_san_move(n4_v2, b4_v2, "Kf3!", "Shortening the distance!", nags=[1])
    n4_v2, _ = add_san_move(n4_v2, b4_v2, "Ke7")
    add_san_move(n4_v2, b4_v2, "Ke4", "Direct opposition (+-).")

    # Mainline
    n4, _ = add_san_move(n4, b4, "Ke7", "Black maintains symmetry.")

    # Sideline 2.Ke3?
    b4_v3 = b4.copy()
    n4_v3, _ = add_san_move(n4, b4_v3, "Ke3?", "Inaccurate.", nags=[2])
    n4_v3, _ = add_san_move(n4_v3, b4_v3, "Ke6!")
    n4_v3, _ = add_san_move(n4_v3, b4_v3, "Ke4")
    add_san_move(n4_v3, b4_v3, "Kd6", "Black draws (=).")

    n4, _ = add_san_move(n4, b4, "Ke3", "Maintaining the distant opposition (3 squares apart).", cal=["e2e3"])
    n4, _ = add_san_move(n4, b4, "Ke6")
    n4, _ = add_san_move(n4, b4, "Ke4", "Direct opposition! Black must now yield ground.", cal=["e3e4"])
    games.append(g4)

    # ----------------------------------------------------
    # Diag 10-5: Example 2 continued (Critical Breakthrough)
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
            "Black has two main defences: Variation A (king to f6) and Variation B (king to d6).\n"
            "In both lines, White takes the opposition and invades via the key square e5."
        ),
        csl=["Ge5"],
        cal=["e4f4", "e4d4"]
    )
    b5 = g5.board()
    n5 = g5

    # Variation B off root: 3...Kd6
    b5_vb = b5.copy()
    n5_vb, _ = add_san_move(n5, b5_vb, "Kd6", "Variation B.")
    n5_vb, _ = add_san_move(n5_vb, b5_vb, "Kd4!", "Direct opposition!", nags=[1])

    b5_vb_alt = b5_vb.copy()
    n5_vb_alt, _ = add_san_move(n5_vb, b5_vb_alt, "Ke6")
    add_san_move(n5_vb_alt, b5_vb_alt, "Kc5", "White invades (+-).")

    n5_vb, _ = add_san_move(n5_vb, b5_vb, "Kc6")
    n5_vb, _ = add_san_move(n5_vb, b5_vb, "Ke5", "Seizing the key square!")
    n5_vb, _ = add_san_move(n5_vb, b5_vb, "Kb6")
    n5_vb, _ = add_san_move(n5_vb, b5_vb, "Kd5")
    n5_vb, _ = add_san_move(n5_vb, b5_vb, "Kb7")
    n5_vb, _ = add_san_move(n5_vb, b5_vb, "Kc5")
    n5_vb, _ = add_san_move(n5_vb, b5_vb, "Ka6")
    n5_vb, _ = add_san_move(n5_vb, b5_vb, "Kc6")
    n5_vb, _ = add_san_move(n5_vb, b5_vb, "Ka7")
    n5_vb, _ = add_san_move(n5_vb, b5_vb, "Kxb5")
    n5_vb, _ = add_san_move(n5_vb, b5_vb, "Kb7")
    n5_vb, _ = add_san_move(n5_vb, b5_vb, "Kc5")
    n5_vb, _ = add_san_move(n5_vb, b5_vb, "Kc7")
    n5_vb, _ = add_san_move(n5_vb, b5_vb, "Kd5")
    n5_vb, _ = add_san_move(n5_vb, b5_vb, "Kb6")
    n5_vb, _ = add_san_move(n5_vb, b5_vb, "Ke5")
    n5_vb, _ = add_san_move(n5_vb, b5_vb, "Kb5")
    n5_vb, _ = add_san_move(n5_vb, b5_vb, "Kf5")
    n5_vb, _ = add_san_move(n5_vb, b5_vb, "Kxb4")
    n5_vb, _ = add_san_move(n5_vb, b5_vb, "Kg5")
    n5_vb, _ = add_san_move(n5_vb, b5_vb, "Kc5")
    n5_vb, _ = add_san_move(n5_vb, b5_vb, "Kxh5")
    n5_vb, _ = add_san_move(n5_vb, b5_vb, "Kd6")
    n5_vb, _ = add_san_move(n5_vb, b5_vb, "Kg6")
    n5_vb, _ = add_san_move(n5_vb, b5_vb, "Ke7")
    add_san_move(n5_vb, b5_vb, "Kg7", "White queens the h-pawn and wins (+-).")

    # Mainline (Variation A): 3...Kf6
    n5, _ = add_san_move(n5, b5, "Kf6", "Variation A.")

    # Sideline 4.Kd5?
    b5_v1 = b5.copy()
    n5_v1, _ = add_san_move(n5, b5_v1, "Kd5?", "Premature invasion.", nags=[2])
    n5_v1, _ = add_san_move(n5_v1, b5_v1, "Kf5")
    n5_v1, _ = add_san_move(n5_v1, b5_v1, "Kc5")
    n5_v1, _ = add_san_move(n5_v1, b5_v1, "Kg4")
    n5_v1, _ = add_san_move(n5_v1, b5_v1, "Kxb5")
    n5_v1, _ = add_san_move(n5_v1, b5_v1, "Kxh4")
    n5_v1, _ = add_san_move(n5_v1, b5_v1, "Kc5")
    n5_v1, _ = add_san_move(n5_v1, b5_v1, "Kg4")
    n5_v1, _ = add_san_move(n5_v1, b5_v1, "b5")
    n5_v1, _ = add_san_move(n5_v1, b5_v1, "h4")
    n5_v1, _ = add_san_move(n5_v1, b5_v1, "b6")
    n5_v1, _ = add_san_move(n5_v1, b5_v1, "h3")
    n5_v1, _ = add_san_move(n5_v1, b5_v1, "b7")
    n5_v1, _ = add_san_move(n5_v1, b5_v1, "h2")
    n5_v1, _ = add_san_move(n5_v1, b5_v1, "b8=Q")
    add_san_move(n5_v1, b5_v1, "h1=Q", "Both sides queen simultaneously (=).")

    n5, _ = add_san_move(n5, b5, "Kf4!", "Opposition!", cal=["e4f4"], nags=[1])

    # Sideline 4...Ke6
    b5_v2 = b5.copy()
    n5_v2, _ = add_san_move(n5, b5_v2, "Ke6")
    n5_v2, _ = add_san_move(n5_v2, b5_v2, "Kg5")
    n5_v2, _ = add_san_move(n5_v2, b5_v2, "Kd5")
    n5_v2, _ = add_san_move(n5_v2, b5_v2, "Kxh5")
    n5_v2, _ = add_san_move(n5_v2, b5_v2, "Kc4")
    n5_v2, _ = add_san_move(n5_v2, b5_v2, "Kg5")
    n5_v2, _ = add_san_move(n5_v2, b5_v2, "Kxb4")
    n5_v2, _ = add_san_move(n5_v2, b5_v2, "h5")
    n5_v2, _ = add_san_move(n5_v2, b5_v2, "Kc4")
    n5_v2, _ = add_san_move(n5_v2, b5_v2, "h6")
    n5_v2, _ = add_san_move(n5_v2, b5_v2, "b4")
    n5_v2, _ = add_san_move(n5_v2, b5_v2, "h7")
    n5_v2, _ = add_san_move(n5_v2, b5_v2, "b3")
    add_san_move(n5_v2, b5_v2, "h8=Q+", "White queens with check and wins (+-).")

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
            "White must choose the unique saving square on the 1st rank."
        ),
        csl=["Gh1", "Gd1"],
        cal=["g2h1"]
    )
    b6 = g6.board()
    n6 = g6

    # Sideline 1.Kf1?
    b6_v1 = b6.copy()
    n6_v1, _ = add_san_move(n6, b6_v1, "Kf1?", "Losing move.", nags=[2])
    n6_v1, _ = add_san_move(n6_v1, b6_v1, "Kd2")
    n6_v1, _ = add_san_move(n6_v1, b6_v1, "Kf2")
    n6_v1, _ = add_san_move(n6_v1, b6_v1, "Kd3")
    n6_v1, _ = add_san_move(n6_v1, b6_v1, "Kg1")
    n6_v1, _ = add_san_move(n6_v1, b6_v1, "Ke3")
    n6_v1, _ = add_san_move(n6_v1, b6_v1, "Kg2")
    add_san_move(n6_v1, b6_v1, "Ke2", "Black wins (-+).")

    # Sideline 1.Kg3?
    b6_v2 = b6.copy()
    n6_v2, _ = add_san_move(n6, b6_v2, "Kg3?", "Fails to distant opposition.", nags=[2])
    n6_v2, _ = add_san_move(n6_v2, b6_v2, "Ke1!")
    n6_v2, _ = add_san_move(n6_v2, b6_v2, "Kg2")
    n6_v2, _ = add_san_move(n6_v2, b6_v2, "Ke2")
    n6_v2, _ = add_san_move(n6_v2, b6_v2, "Kg3")
    n6_v2, _ = add_san_move(n6_v2, b6_v2, "Kf1")
    n6_v2, _ = add_san_move(n6_v2, b6_v2, "Kg4")
    add_san_move(n6_v2, b6_v2, "Kf2", "Black wins (-+).")

    # Mainline 1.Kh1!!
    n6, _ = add_san_move(n6, b6, "Kh1!!", "Distant horizontal opposition along the 1st rank!", cal=["g2h1"], nags=[3])

    # Sideline 1...g4
    b6_v3 = b6.copy()
    n6_v3, _ = add_san_move(n6, b6_v3, "g4", "Black pushes the g-pawn.")
    n6_v3, _ = add_san_move(n6_v3, b6_v3, "Kg2!")
    n6_v3, _ = add_san_move(n6_v3, b6_v3, "Kd2")
    n6_v3, _ = add_san_move(n6_v3, b6_v3, "fxg4")
    n6_v3, _ = add_san_move(n6_v3, b6_v3, "e4")
    n6_v3, _ = add_san_move(n6_v3, b6_v3, "g5")
    n6_v3, _ = add_san_move(n6_v3, b6_v3, "e3")
    n6_v3, _ = add_san_move(n6_v3, b6_v3, "g6")
    n6_v3, _ = add_san_move(n6_v3, b6_v3, "e2")
    n6_v3, _ = add_san_move(n6_v3, b6_v3, "g7")
    n6_v3, _ = add_san_move(n6_v3, b6_v3, "e1=Q")
    add_san_move(n6_v3, b6_v3, "g8=Q", "Both sides promote to queen with a drawn endgame (=).")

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

    # Sideline 1.Kh3
    b7_v1 = b7.copy()
    n7_v1, _ = add_san_move(n7, b7_v1, "Kh3")
    add_san_move(n7_v1, b7_v1, "Kd5!", "Corresponding square (=).")

    # Sideline 1.Kg3
    b7_v2 = b7.copy()
    n7_v2, _ = add_san_move(n7, b7_v2, "Kg3")
    add_san_move(n7_v2, b7_v2, "Ke5!", "Diagonal opposition (=).")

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

    # ----------------------------------------------------
    # Ex 10-1: J. Moravec 1952
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Chapter 10: The Opposition - Exercise 01",
            "Site": "Training Course",
            "Date": "2026.10.11",
            "Round": "10.08",
            "White": "White to move",
            "Black": "Exercise 10-1",
            "Result": "1/2-1/2",
            "FEN": "8/3k2p1/8/5P2/8/8/8/1K6 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "10",
            "Section": "Book Exercises",
            "Source": "J. Moravec, 1952",
            "Points": "3 points",
            "PassMark": "60%",
            "Difficulty": "★★★☆☆"
        },
        fen="8/3k2p1/8/5P2/8/8/8/1K6 w - - 0 1",
        comment="EXERCISE 10-1: WHITE TO MOVE\n\nTarget: White to move and draw (3 points).\nJ. Moravec 1952."
    )
    b1 = g1.board()
    n1 = g1

    # Sideline 1.f6?
    b1_v1 = b1.copy()
    n1_v1, _ = add_san_move(n1, b1_v1, "f6?", "Premature push.", nags=[2])
    n1_v1, _ = add_san_move(n1_v1, b1_v1, "gxf6")
    n1_v1, _ = add_san_move(n1_v1, b1_v1, "Kc2")
    n1_v1, _ = add_san_move(n1_v1, b1_v1, "Ke6")
    n1_v1, _ = add_san_move(n1_v1, b1_v1, "Kd3")
    add_san_move(n1_v1, b1_v1, "Kf5", "Black occupies g4 and wins (-+).")

    n1, _ = add_san_move(n1, b1, "Kc2!", "1 point! Approaching calmly.", nags=[1])

    # Sideline 1...Ke7
    b1_v2 = b1.copy()
    n1_v2, _ = add_san_move(n1, b1_v2, "Ke7")
    n1_v2, _ = add_san_move(n1_v2, b1_v2, "Kd3")
    n1_v2, _ = add_san_move(n1_v2, b1_v2, "Kf6")
    add_san_move(n1_v2, b1_v2, "Ke4", "Simple draw (=).")

    n1, _ = add_san_move(n1, b1, "Kd6!")

    # Sideline 2.Kd3?
    b1_v3 = b1.copy()
    n1_v3, _ = add_san_move(n1, b1_v3, "Kd3?", "Loses opposition.", nags=[2])
    n1_v3, _ = add_san_move(n1_v3, b1_v3, "Ke5")
    n1_v3, _ = add_san_move(n1_v3, b1_v3, "Ke3")
    n1_v3, _ = add_san_move(n1_v3, b1_v3, "Kxf5")
    n1_v3, _ = add_san_move(n1_v3, b1_v3, "Kf3")
    n1_v3, _ = add_san_move(n1_v3, b1_v3, "Kg5")
    n1_v3, _ = add_san_move(n1_v3, b1_v3, "Kg3")
    add_san_move(n1_v3, b1_v3, "g6", "Black wins (-+).")

    n1, _ = add_san_move(n1, b1, "f6!", "1 point! Sacrifice to spoil Black's pawn structure!", nags=[1])
    n1, _ = add_san_move(n1, b1, "gxf6")

    # Sideline 3.Kd3?
    b1_v4 = b1.copy()
    n1_v4, _ = add_san_move(n1, b1_v4, "Kd3?", "Yields opposition.", nags=[2])
    n1_v4, _ = add_san_move(n1_v4, b1_v4, "Kd5")
    n1_v4, _ = add_san_move(n1_v4, b1_v4, "Ke3")
    n1_v4, _ = add_san_move(n1_v4, b1_v4, "Ke5")
    n1_v4, _ = add_san_move(n1_v4, b1_v4, "Kf3")
    n1_v4, _ = add_san_move(n1_v4, b1_v4, "Kf5")
    n1_v4, _ = add_san_move(n1_v4, b1_v4, "Ke3")
    add_san_move(n1_v4, b1_v4, "Kg4", "Black wins (-+).")

    n1, _ = add_san_move(n1, b1, "Kd2!", "1 point! Seizing the distant opposition!", nags=[1])
    n1, _ = add_san_move(n1, b1, "Ke6")
    n1, _ = add_san_move(n1, b1, "Ke2!", "Maintaining the distant opposition.")
    n1, _ = add_san_move(n1, b1, "Kf5")
    n1, _ = add_san_move(n1, b1, "Kf3", "Direct opposition! Draw. (1/2-1/2)")
    games.append(g1)

    # ----------------------------------------------------
    # Ex 10-2: H. Mattison 1918
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Chapter 10: The Opposition - Exercise 02",
            "Site": "Training Course",
            "Date": "2026.10.11",
            "Round": "10.09",
            "White": "White to move",
            "Black": "Exercise 10-2",
            "Result": "1/2-1/2",
            "FEN": "8/5p2/8/6Pk/5P2/8/8/7K w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "10",
            "Section": "Book Exercises",
            "Source": "H. Mattison, 1918",
            "Points": "3 points",
            "PassMark": "60%",
            "Difficulty": "★★★☆☆"
        },
        fen="8/5p2/8/6Pk/5P2/8/8/7K w - - 0 1",
        comment="EXERCISE 10-2: WHITE TO MOVE\n\nTarget: White to move and draw (3 points).\nH. Mattison 1918."
    )
    b2 = g2.board()
    n2 = g2

    # Sideline 1.Kg2?
    b2_v1 = b2.copy()
    n2_v1, _ = add_san_move(n2, b2_v1, "Kg2?", "Inaccurate.", nags=[2])
    n2_v1, _ = add_san_move(n2_v1, b2_v1, "Kg4")
    n2_v1, _ = add_san_move(n2_v1, b2_v1, "Kf2")
    n2_v1, _ = add_san_move(n2_v1, b2_v1, "Kxf4")
    n2_v1, _ = add_san_move(n2_v1, b2_v1, "Kg2")
    n2_v1, _ = add_san_move(n2_v1, b2_v1, "Kxg5")
    n2_v1, _ = add_san_move(n2_v1, b2_v1, "Kg3")
    n2_v1, _ = add_san_move(n2_v1, b2_v1, "Kf5")
    n2_v1, _ = add_san_move(n2_v1, b2_v1, "Kf3")
    add_san_move(n2_v1, b2_v1, "f6", "Black wins (-+).")

    n2, _ = add_san_move(n2, b2, "g6!", "1 point! Breaking Black's pawn structure.", nags=[1])
    n2, _ = add_san_move(n2, b2, "fxg6")

    # Sideline 2.Kg1?
    b2_v2 = b2.copy()
    n2_v2, _ = add_san_move(n2, b2_v2, "Kg1?", nags=[2])
    n2_v2, _ = add_san_move(n2_v2, b2_v2, "Kg4")
    n2_v2, _ = add_san_move(n2_v2, b2_v2, "f5")
    n2_v2, _ = add_san_move(n2_v2, b2_v2, "Kxf5!")
    n2_v2, _ = add_san_move(n2_v2, b2_v2, "Kf2")
    add_san_move(n2_v2, b2_v2, "Kf4", "Black wins (-+).")

    # Sideline 2.Kg2?
    b2_v3 = b2.copy()
    n2_v3, _ = add_san_move(n2, b2_v3, "Kg2?", nags=[2])
    n2_v3, _ = add_san_move(n2_v3, b2_v3, "Kg4")
    n2_v3, _ = add_san_move(n2_v3, b2_v3, "Kf1")
    n2_v3, _ = add_san_move(n2_v3, b2_v3, "Kxf4")
    n2_v3, _ = add_san_move(n2_v3, b2_v3, "Kf2")
    add_san_move(n2_v3, b2_v3, "g5", "Black wins (-+).")

    n2, _ = add_san_move(n2, b2, "f5!", "1 point! Clearing the f-pawn to secure the opposition.", nags=[1])
    n2, _ = add_san_move(n2, b2, "gxf5")
    n2, _ = add_san_move(n2, b2, "Kg1!", "1 point! Distant opposition along the g-file!", nags=[1])
    n2, _ = add_san_move(n2, b2, "Kg5")

    # Sideline 4.Kg2?
    b2_v4 = b2.copy()
    n2_v4, _ = add_san_move(n2, b2_v4, "Kg2?", nags=[2])
    add_san_move(n2_v4, b2_v4, "Kg4", "Black wins (-+).")

    n2, _ = add_san_move(n2, b2, "Kf1!", "Maintaining distant opposition.")

    # Sideline 4...Kf4
    n2, _ = add_san_move(n2, b2, "Kf4")
    n2, _ = add_san_move(n2, b2, "Kf2", "Direct vertical opposition! Draw. (1/2-1/2)")
    games.append(g2)

    # ----------------------------------------------------
    # Ex 10-3: I. Dritina 1907
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Chapter 10: The Opposition - Exercise 03",
            "Site": "Training Course",
            "Date": "2026.10.11",
            "Round": "10.10",
            "White": "White to move",
            "Black": "Exercise 10-3",
            "Result": "1-0",
            "FEN": "8/5k2/3p4/3P4/2P5/6K1/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "10",
            "Section": "Book Exercises",
            "Source": "I. Dritina, 1907",
            "Points": "3 points",
            "PassMark": "60%",
            "Difficulty": "★★★☆☆"
        },
        fen="8/5k2/3p4/3P4/2P5/6K1/8/8 w - - 0 1",
        comment="EXERCISE 10-3: WHITE TO MOVE\n\nTarget: White to move and win (3 points).\nI. Dritina 1907."
    )
    b3 = g3.board()
    n3 = g3

    # Sideline 1.Kf4?
    b3_v1 = b3.copy()
    n3_v1, _ = add_san_move(n3, b3_v1, "Kf4?", "Premature approach.", nags=[2])
    n3_v1, _ = add_san_move(n3_v1, b3_v1, "Kf6")
    n3_v1, _ = add_san_move(n3_v1, b3_v1, "Ke4")
    n3_v1, _ = add_san_move(n3_v1, b3_v1, "Ke7!")
    n3_v1, _ = add_san_move(n3_v1, b3_v1, "Kd4")
    n3_v1, _ = add_san_move(n3_v1, b3_v1, "Kd7!")
    n3_v1, _ = add_san_move(n3_v1, b3_v1, "Kc3")
    n3_v1, _ = add_san_move(n3_v1, b3_v1, "Kc7!")
    n3_v1, _ = add_san_move(n3_v1, b3_v1, "Kb4")
    add_san_move(n3_v1, b3_v1, "Kb6!", "Black holds the opposition and draws (=).")

    n3, _ = add_san_move(n3, b3, "Kf3!", "1 point! Gaining distant opposition on the f-file.", nags=[1])

    # Sideline 1...Ke8
    b3_v2 = b3.copy()
    n3_v2, _ = add_san_move(n3, b3_v2, "Ke8")
    n3_v2, _ = add_san_move(n3_v2, b3_v2, "Ke4")
    n3_v2, _ = add_san_move(n3_v2, b3_v2, "Ke7")
    add_san_move(n3_v2, b3_v2, "Kf5", "White wins (+-).")

    n3, _ = add_san_move(n3, b3, "Ke7")
    n3, _ = add_san_move(n3, b3, "Kg4!", "1 point! Flanking manoeuvre!", nags=[1])

    # Sideline 2...Kf8
    b3_v3 = b3.copy()
    n3_v3, _ = add_san_move(n3, b3_v3, "Kf8")
    n3_v3, _ = add_san_move(n3_v3, b3_v3, "Kf4!")
    n3_v3, _ = add_san_move(n3_v3, b3_v3, "Ke7")
    add_san_move(n3_v3, b3_v3, "Kg5!", "White wins (+-).")

    n3, _ = add_san_move(n3, b3, "Kf6")
    n3, _ = add_san_move(n3, b3, "Kf4!", "1 point! Direct opposition.", nags=[1])

    # Sideline 3...Kg6
    b3_v4 = b3.copy()
    n3_v4, _ = add_san_move(n3, b3_v4, "Kg6")
    n3_v4, _ = add_san_move(n3_v4, b3_v4, "Ke4")
    n3_v4, _ = add_san_move(n3_v4, b3_v4, "Kf6")
    n3_v4, _ = add_san_move(n3_v4, b3_v4, "Kd4")
    n3_v4, _ = add_san_move(n3_v4, b3_v4, "Ke7")
    n3_v4, _ = add_san_move(n3_v4, b3_v4, "Kc3")
    n3_v4, _ = add_san_move(n3_v4, b3_v4, "Kd7")
    n3_v4, _ = add_san_move(n3_v4, b3_v4, "Kb4")
    n3_v4, _ = add_san_move(n3_v4, b3_v4, "Kc7")
    n3_v4, _ = add_san_move(n3_v4, b3_v4, "Ka5!")
    n3_v4, _ = add_san_move(n3_v4, b3_v4, "Kb7")
    add_san_move(n3_v4, b3_v4, "Kb5", "White wins (+-).")

    n3, _ = add_san_move(n3, b3, "Ke7")
    n3, _ = add_san_move(n3, b3, "Kg5!", "Flanking again.", nags=[1])
    n3, _ = add_san_move(n3, b3, "Kf7")
    n3, _ = add_san_move(n3, b3, "Kf5!", "Direct opposition.", nags=[1])
    n3, _ = add_san_move(n3, b3, "Ke7")
    n3, _ = add_san_move(n3, b3, "Kg6!", "Flanking around.", nags=[1])
    n3, _ = add_san_move(n3, b3, "Ke8")
    n3, _ = add_san_move(n3, b3, "Kf6")
    n3, _ = add_san_move(n3, b3, "Kd7")
    n3, _ = add_san_move(n3, b3, "Kf7")
    n3, _ = add_san_move(n3, b3, "Kd8")
    n3, _ = add_san_move(n3, b3, "Ke6")
    n3, _ = add_san_move(n3, b3, "Kc7")
    n3, _ = add_san_move(n3, b3, "Ke7", "White wins Black's d6-pawn and the game! (1-0)")
    games.append(g3)

    # ----------------------------------------------------
    # Ex 10-4: Theoretical ending
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Chapter 10: The Opposition - Exercise 04",
            "Site": "Training Course",
            "Date": "2026.10.11",
            "Round": "10.11",
            "White": "White to move",
            "Black": "Exercise 10-4",
            "Result": "1/2-1/2",
            "FEN": "8/6k1/3K1p2/4p1p1/4P1P1/5P2/8/8 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "10",
            "Section": "Book Exercises",
            "Source": "Theoretical pawn ending",
            "Points": "1 point",
            "PassMark": "60%",
            "Difficulty": "★☆☆☆☆"
        },
        fen="8/6k1/3K1p2/4p1p1/4P1P1/5P2/8/8 b - - 0 1",
        comment="EXERCISE 10-4: BLACK TO MOVE\n\nTarget: Black to move and draw (1 point).\nDistant horizontal opposition."
    )
    b4 = g4.board()
    n4 = g4

    # Sideline 1...Kf7?
    b4_v1 = b4.copy()
    n4_v1, _ = add_san_move(n4, b4_v1, "Kf7?", nags=[2])
    n4_v1, _ = add_san_move(n4_v1, b4_v1, "Kd7")
    n4_v1, _ = add_san_move(n4_v1, b4_v1, "Kg6")
    n4_v1, _ = add_san_move(n4_v1, b4_v1, "Ke6")
    n4_v1, _ = add_san_move(n4_v1, b4_v1, "Kg7")
    n4_v1, _ = add_san_move(n4_v1, b4_v1, "Ke7")
    n4_v1, _ = add_san_move(n4_v1, b4_v1, "Kg6")
    n4_v1, _ = add_san_move(n4_v1, b4_v1, "Kf8")
    n4_v1, _ = add_san_move(n4_v1, b4_v1, "Kh6")
    add_san_move(n4_v1, b4_v1, "Kf7", "White wins (+-).")

    # Sideline 1...Kg6?
    b4_v2 = b4.copy()
    n4_v2, _ = add_san_move(n4, b4_v2, "Kg6?", nags=[2])
    n4_v2, _ = add_san_move(n4_v2, b4_v2, "Ke6")
    n4_v2, _ = add_san_move(n4_v2, b4_v2, "Kg7")
    add_san_move(n4_v2, b4_v2, "Ke7", "White wins (+-).")

    # Sideline 1...Kh7?
    b4_v3 = b4.copy()
    n4_v3, _ = add_san_move(n4, b4_v3, "Kh7?", nags=[2])
    n4_v3, _ = add_san_move(n4_v3, b4_v3, "Kd7!")
    n4_v3, _ = add_san_move(n4_v3, b4_v3, "Kh6")
    n4_v3, _ = add_san_move(n4_v3, b4_v3, "Ke8!")
    n4_v3, _ = add_san_move(n4_v3, b4_v3, "Kg7")
    n4_v3, _ = add_san_move(n4_v3, b4_v3, "Ke7")
    n4_v3, _ = add_san_move(n4_v3, b4_v3, "Kg6")
    add_san_move(n4_v3, b4_v3, "Kf8", "White wins (+-).")

    # Mainline 1...Kh6!
    n4, _ = add_san_move(n4, b4, "Kh6!", "1 point! Distant horizontal opposition on the 6th rank!", nags=[1])
    n4, _ = add_san_move(n4, b4, "Ke7")
    n4, _ = add_san_move(n4, b4, "Kg7!", "Horizontal opposition on the 7th rank.", nags=[1])
    n4, _ = add_san_move(n4, b4, "Ke8")
    n4, _ = add_san_move(n4, b4, "Kg8!", "Horizontal opposition on the 8th rank.", nags=[1])
    n4, _ = add_san_move(n4, b4, "Kd7")
    n4, _ = add_san_move(n4, b4, "Kh7!", "Distant horizontal opposition holds the draw! (1/2-1/2)", nags=[1])
    games.append(g4)

    # ----------------------------------------------------
    # Ex 10-5: Theoretical ending
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Chapter 10: The Opposition - Exercise 05",
            "Site": "Training Course",
            "Date": "2026.10.11",
            "Round": "10.12",
            "White": "White to move",
            "Black": "Exercise 10-5",
            "Result": "1-0",
            "FEN": "8/3k4/6p1/5pPp/3K1P1P/8/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "10",
            "Section": "Book Exercises",
            "Source": "Theoretical pawn ending",
            "Points": "1 point",
            "PassMark": "60%",
            "Difficulty": "★☆☆☆☆"
        },
        fen="8/3k4/6p1/5pPp/3K1P1P/8/8/8 w - - 0 1",
        comment="EXERCISE 10-5: WHITE TO MOVE\n\nTarget: White to move and win (1 point)."
    )
    b5 = g5.board()
    n5 = g5

    # Sideline 1.Ke5?
    b5_v1 = b5.copy()
    n5_v1, _ = add_san_move(n5, b5_v1, "Ke5?", nags=[2])
    add_san_move(n5_v1, b5_v1, "Ke7", "Black takes the opposition (=).")

    n5, _ = add_san_move(n5, b5, "Kd5!", "1 point! Seizing the opposition.", nags=[1])
    n5, _ = add_san_move(n5, b5, "Ke7")

    # Sideline 2.Kc6?
    b5_v2 = b5.copy()
    n5_v2, _ = add_san_move(n5, b5_v2, "Kc6?", nags=[2])
    add_san_move(n5_v2, b5_v2, "Ke6!", "Horizontal opposition draws (=).")

    n5, _ = add_san_move(n5, b5, "Ke5!", "Direct opposition.", nags=[1])
    n5, _ = add_san_move(n5, b5, "Kf7")
    n5, _ = add_san_move(n5, b5, "Kd6!", "Flanking.", nags=[1])
    n5, _ = add_san_move(n5, b5, "Kf8")
    n5, _ = add_san_move(n5, b5, "Ke6")
    n5, _ = add_san_move(n5, b5, "Kg7")
    n5, _ = add_san_move(n5, b5, "Ke7")
    n5, _ = add_san_move(n5, b5, "Kg8")
    n5, _ = add_san_move(n5, b5, "Kf6")
    n5, _ = add_san_move(n5, b5, "Kh7")
    n5, _ = add_san_move(n5, b5, "Kf7", "White wins. (1-0)")
    games.append(g5)

    # ----------------------------------------------------
    # Ex 10-6: Theoretical ending
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Chapter 10: The Opposition - Exercise 06",
            "Site": "Training Course",
            "Date": "2026.10.11",
            "Round": "10.13",
            "White": "White to move",
            "Black": "Exercise 10-6",
            "Result": "1-0",
            "FEN": "8/2K3k1/6p1/5p1p/5P1P/6P1/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "10",
            "Section": "Book Exercises",
            "Source": "Theoretical pawn ending",
            "Points": "2 points",
            "PassMark": "60%",
            "Difficulty": "★★☆☆☆"
        },
        fen="8/2K3k1/6p1/5p1p/5P1P/6P1/8/8 w - - 0 1",
        comment="EXERCISE 10-6: WHITE TO MOVE\n\nTarget: White to move and win (2 points)."
    )
    b6 = g6.board()
    n6 = g6

    # Sideline 1.Kd6?
    b6_v1 = b6.copy()
    n6_v1, _ = add_san_move(n6, b6_v1, "Kd6?", nags=[2])
    n6_v1, _ = add_san_move(n6_v1, b6_v1, "Kf6")
    n6_v1, _ = add_san_move(n6_v1, b6_v1, "Kd7")
    add_san_move(n6_v1, b6_v1, "Kf7", "Horizontal opposition draws (=).")

    n6, _ = add_san_move(n6, b6, "Kc6!", "1 point! Black has no corresponding square.", nags=[1])

    # Sideline 1...Kf7
    b6_v2 = b6.copy()
    n6_v2, _ = add_san_move(n6, b6_v2, "Kf7")
    add_san_move(n6_v2, b6_v2, "Kd7", "White wins (+-).")

    n6, _ = add_san_move(n6, b6, "Kf6")
    n6, _ = add_san_move(n6, b6, "Kd6!", "Direct vertical opposition.", nags=[1])
    n6, _ = add_san_move(n6, b6, "Kf7")
    n6, _ = add_san_move(n6, b6, "Kd7!", "Opposition.", nags=[1])
    n6, _ = add_san_move(n6, b6, "Kf6")
    n6, _ = add_san_move(n6, b6, "Ke8!", "Flanking on the 8th rank.", nags=[1])
    n6, _ = add_san_move(n6, b6, "Kg7")
    n6, _ = add_san_move(n6, b6, "Ke7")
    n6, _ = add_san_move(n6, b6, "Kg8")
    n6, _ = add_san_move(n6, b6, "Kf6")
    n6, _ = add_san_move(n6, b6, "Kh7")
    n6, _ = add_san_move(n6, b6, "Kf7")
    n6, _ = add_san_move(n6, b6, "Kh6")
    n6, _ = add_san_move(n6, b6, "Kg8!", "1 point! Decisive zugzwang!", nags=[1])
    n6, _ = add_san_move(n6, b6, "g5")
    n6, _ = add_san_move(n6, b6, "fxg5+")
    n6, _ = add_san_move(n6, b6, "Kg6")
    n6, _ = add_san_move(n6, b6, "Kf8", "White wins. (1-0)")
    games.append(g6)

    # ----------------------------------------------------
    # Ex 10-7: Theoretical ending
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Chapter 10: The Opposition - Exercise 07",
            "Site": "Training Course",
            "Date": "2026.10.11",
            "Round": "10.14",
            "White": "White to move",
            "Black": "Exercise 10-7",
            "Result": "1-0",
            "FEN": "8/3k4/4p3/4K3/3P1P2/8/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "10",
            "Section": "Book Exercises",
            "Source": "Theoretical pawn ending",
            "Points": "1 point",
            "PassMark": "60%",
            "Difficulty": "★☆☆☆☆"
        },
        fen="8/3k4/4p3/4K3/3P1P2/8/8/8 w - - 0 1",
        comment="EXERCISE 10-7: WHITE TO MOVE\n\nTarget: White to move and win (1 point)."
    )
    b7 = g7.board()
    n7 = g7

    # Sideline 1.Kf6?
    b7_v1 = b7.copy()
    n7_v1, _ = add_san_move(n7, b7_v1, "Kf6?", nags=[2])
    n7_v1, _ = add_san_move(n7_v1, b7_v1, "Kd6")
    n7_v1, _ = add_san_move(n7_v1, b7_v1, "Kf7")
    add_san_move(n7_v1, b7_v1, "Kd7", "Black draws (=).")

    n7, _ = add_san_move(n7, b7, "d5!", "1 point! Breakthrough to seize the opposition.", nags=[1])
    n7, _ = add_san_move(n7, b7, "exd5")
    n7, _ = add_san_move(n7, b7, "Kxd5!", "Direct opposition.", nags=[1])
    n7, _ = add_san_move(n7, b7, "Ke7")
    n7, _ = add_san_move(n7, b7, "Ke5!", "Maintaining the opposition.", nags=[1])
    n7, _ = add_san_move(n7, b7, "Kf7")
    n7, _ = add_san_move(n7, b7, "Kf5!", "Outflanking! White wins. (1-0)", nags=[1])
    games.append(g7)

    # ----------------------------------------------------
    # Ex 10-8: Theoretical ending
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "Chapter 10: The Opposition - Exercise 08",
            "Site": "Training Course",
            "Date": "2026.10.11",
            "Round": "10.15",
            "White": "White to move",
            "Black": "Exercise 10-8",
            "Result": "1/2-1/2",
            "FEN": "8/8/5Kpk/5p2/5P2/6P1/8/8 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "10",
            "Section": "Book Exercises",
            "Source": "Theoretical pawn ending",
            "Points": "2 points",
            "PassMark": "60%",
            "Difficulty": "★★☆☆☆"
        },
        fen="8/8/5Kpk/5p2/5P2/6P1/8/8 b - - 0 1",
        comment="EXERCISE 10-8: BLACK TO MOVE\n\nTarget: Black to move and draw (2 points)."
    )
    b8 = g8.board()
    n8 = g8

    # Sideline 1...Kh5?
    b8_v1 = b8.copy()
    n8_v1, _ = add_san_move(n8, b8_v1, "Kh5?", nags=[2])
    n8_v1, _ = add_san_move(n8_v1, b8_v1, "Kg7")
    n8_v1, _ = add_san_move(n8_v1, b8_v1, "g5")
    n8_v1, _ = add_san_move(n8_v1, b8_v1, "Kf6!")
    n8_v1, _ = add_san_move(n8_v1, b8_v1, "gxf4")
    n8_v1, _ = add_san_move(n8_v1, b8_v1, "gxf4")
    n8_v1, _ = add_san_move(n8_v1, b8_v1, "Kg4")
    add_san_move(n8_v1, b8_v1, "Ke5", "Zugzwang! White wins (+-).")

    n8, _ = add_san_move(n8, b8, "Kh7!", "1 point! Distant opposition.", nags=[1])
    n8, _ = add_san_move(n8, b8, "Kf7")
    n8, _ = add_san_move(n8, b8, "Kh6")
    n8, _ = add_san_move(n8, b8, "Kg8")
    n8, _ = add_san_move(n8, b8, "g5!", "Essential liquidating move!")
    n8, _ = add_san_move(n8, b8, "Kf7")
    n8, _ = add_san_move(n8, b8, "gxf4")
    n8, _ = add_san_move(n8, b8, "gxf4")
    n8, _ = add_san_move(n8, b8, "Kh7!", "Opposition.")
    n8, _ = add_san_move(n8, b8, "Kf6")
    n8, _ = add_san_move(n8, b8, "Kg8!", "Crucial straight retreat.")
    n8, _ = add_san_move(n8, b8, "Kxf5")
    n8, _ = add_san_move(n8, b8, "Kf7!", "1 point! Seizing the opposition to secure the draw! (1/2-1/2)", nags=[1])
    games.append(g8)

    # ----------------------------------------------------
    # Ex 10-9: F. Yates - S. Tartakower 1927
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "Chapter 10: The Opposition - Exercise 09",
            "Site": "Training Course",
            "Date": "2026.10.11",
            "Round": "10.16",
            "White": "White to move",
            "Black": "Exercise 10-9",
            "Result": "1/2-1/2",
            "FEN": "8/8/8/1p6/1Pk5/1p6/1K6/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "10",
            "Section": "Book Exercises",
            "Source": "F. Yates - S. Tartakower, Homburg 1927",
            "Points": "2 points",
            "PassMark": "60%",
            "Difficulty": "★★☆☆☆"
        },
        fen="8/8/8/1p6/1Pk5/1p6/1K6/8 w - - 0 1",
        comment="EXERCISE 10-9: WHITE TO MOVE\n\nTarget: White to move and draw (2 points).\nF. Yates – S. Tartakower, Homburg 1927."
    )
    b9 = g9.board()
    n9 = g9

    # Sideline 1.Kb1?
    b9_v1 = b9.copy()
    n9_v1, _ = add_san_move(n9, b9_v1, "Kb1?", nags=[2])
    n9_v1, _ = add_san_move(n9_v1, b9_v1, "Kxb4")
    n9_v1, _ = add_san_move(n9_v1, b9_v1, "Kb2")
    n9_v1, _ = add_san_move(n9_v1, b9_v1, "Ka4")
    n9_v1, _ = add_san_move(n9_v1, b9_v1, "Kb1")
    n9_v1, _ = add_san_move(n9_v1, b9_v1, "Ka3")
    n9_v1, _ = add_san_move(n9_v1, b9_v1, "Ka1")
    n9_v1, _ = add_san_move(n9_v1, b9_v1, "b2+")
    n9_v1, _ = add_san_move(n9_v1, b9_v1, "Kb1")
    add_san_move(n9_v1, b9_v1, "b4", "Black wins (-+).")

    n9, _ = add_san_move(n9, b9, "Ka3!", "1 point! The only drawing move.", nags=[1])

    # Sideline 1...Kc3 stalemate
    b9_v2 = b9.copy()
    add_san_move(n9, b9_v2, "Kc3", "Stalemate! (=)")

    n9, _ = add_san_move(n9, b9, "b2")

    # Sideline 2.Kxb2?
    b9_v3 = b9.copy()
    n9_v3, _ = add_san_move(n9, b9_v3, "Kxb2?", nags=[2])
    n9_v3, _ = add_san_move(n9_v3, b9_v3, "Kxb4")
    add_san_move(n9_v3, b9_v3, "Kb1", "Black has the opposition and wins (-+).")

    n9, _ = add_san_move(n9, b9, "Ka2!", "1 point! Maintaining stalemate threats.", nags=[1])
    n9, _ = add_san_move(n9, b9, "b1=Q+")
    n9, _ = add_san_move(n9, b9, "Kxb1")
    n9, _ = add_san_move(n9, b9, "Kxb4")
    n9, _ = add_san_move(n9, b9, "Kb2!", "Direct opposition! Draw agreed! (1/2-1/2)", nags=[1])
    games.append(g9)

    # ----------------------------------------------------
    # Ex 10-10: J. Ban 1949
    # ----------------------------------------------------
    g10 = create_game(
        headers={
            "Event": "Chapter 10: The Opposition - Exercise 10",
            "Site": "Training Course",
            "Date": "2026.10.11",
            "Round": "10.17",
            "White": "White to move",
            "Black": "Exercise 10-10",
            "Result": "1-0",
            "FEN": "5k2/8/3P4/8/6K1/8/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "10",
            "Section": "Book Exercises",
            "Source": "J. Ban, 1949",
            "Points": "2 points",
            "PassMark": "60%",
            "Difficulty": "★★☆☆☆"
        },
        fen="5k2/8/3P4/8/6K1/8/8/8 w - - 0 1",
        comment="EXERCISE 10-10: WHITE TO MOVE\n\nTarget: White to move and win (2 points).\nJ. Ban 1949."
    )
    b10 = g10.board()
    n10 = g10

    # Sideline 1.Kf4?
    b10_v1 = b10.copy()
    n10_v1, _ = add_san_move(n10, b10_v1, "Kf4?", nags=[2])
    n10_v1, _ = add_san_move(n10_v1, b10_v1, "Ke8")
    n10_v1, _ = add_san_move(n10_v1, b10_v1, "Ke5")
    add_san_move(n10_v1, b10_v1, "Kd7", "Black draws (=).")

    n10, _ = add_san_move(n10, b10, "Kf5!", "1 point! Heading for the key squares!", nags=[1])
    n10, _ = add_san_move(n10, b10, "Kf7")
    n10, _ = add_san_move(n10, b10, "Ke5!", "Direct opposition.", nags=[1])

    # Sideline 2...Ke8
    b10_v2 = b10.copy()
    n10_v2, _ = add_san_move(n10, b10_v2, "Ke8")
    n10_v2, _ = add_san_move(n10_v2, b10_v2, "Ke6")
    n10_v2, _ = add_san_move(n10_v2, b10_v2, "Kd8")
    add_san_move(n10_v2, b10_v2, "d7", "White wins (+-).")

    n10, _ = add_san_move(n10, b10, "Kf8")
    n10, _ = add_san_move(n10, b10, "Kf6!", "Direct opposition.", nags=[1])
    n10, _ = add_san_move(n10, b10, "Ke8")
    n10, _ = add_san_move(n10, b10, "Ke6", "Opposition.")
    n10, _ = add_san_move(n10, b10, "Kd8")
    n10, _ = add_san_move(n10, b10, "d7", "1 point! White queens and wins! (1-0)", nags=[1])
    games.append(g10)

    # ----------------------------------------------------
    # Ex 10-11: H. Cohn 1927
    # ----------------------------------------------------
    g11 = create_game(
        headers={
            "Event": "Chapter 10: The Opposition - Exercise 11",
            "Site": "Training Course",
            "Date": "2026.10.11",
            "Round": "10.18",
            "White": "White to move",
            "Black": "Exercise 10-11",
            "Result": "1/2-1/2",
            "FEN": "8/8/8/3p2k1/6q1/3R4/8/7K w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "10",
            "Section": "Book Exercises",
            "Source": "H. Cohn, 1927",
            "Points": "4 points",
            "PassMark": "60%",
            "Difficulty": "★★★★☆"
        },
        fen="8/8/8/3p2k1/6q1/3R4/8/7K w - - 0 1",
        comment="EXERCISE 10-11: WHITE TO MOVE\n\nTarget: White to move and draw (4 points).\nH. Cohn 1927."
    )
    b11 = g11.board()
    n11 = g11

    # Sideline 1...Qxg3
    b11_v1 = b11.copy()
    n11_v1, _ = add_san_move(n11, b11_v1, "Rg3!!", nags=[3])
    add_san_move(n11_v1, b11_v1, "Qxg3", "Stalemate! (=)")

    # Sideline 1...Kf4
    b11_v2 = b11.copy()
    n11_v2, _ = add_san_move(n11, b11_v2, "Rg3!!", nags=[3])
    n11_v2, _ = add_san_move(n11_v2, b11_v2, "Kf4")
    n11_v2, _ = add_san_move(n11_v2, b11_v2, "Rxg4+")
    n11_v2, _ = add_san_move(n11_v2, b11_v2, "Kxg4")
    n11_v2, _ = add_san_move(n11_v2, b11_v2, "Kg2!")
    n11_v2, _ = add_san_move(n11_v2, b11_v2, "Kf4")
    n11_v2, _ = add_san_move(n11_v2, b11_v2, "Kf2")
    n11_v2, _ = add_san_move(n11_v2, b11_v2, "Ke4")
    n11_v2, _ = add_san_move(n11_v2, b11_v2, "Ke2")
    n11_v2, _ = add_san_move(n11_v2, b11_v2, "Kd4")
    add_san_move(n11_v2, b11_v2, "Kd2", "White keeps the opposition and draws (=).")

    # Mainline
    n11, _ = add_san_move(n11, b11, "Rg3!!", "2 points! The only saving move!", nags=[3])
    n11, _ = add_san_move(n11, b11, "d4")

    # Sideline 2.Rxg4+?
    b11_v3 = b11.copy()
    n11_v3, _ = add_san_move(n11, b11_v3, "Rxg4+?", nags=[2])
    n11_v3, _ = add_san_move(n11_v3, b11_v3, "Kxg4")
    n11_v3, _ = add_san_move(n11_v3, b11_v3, "Kg2")
    n11_v3, _ = add_san_move(n11_v3, b11_v3, "d3")
    n11_v3, _ = add_san_move(n11_v3, b11_v3, "Kf2")
    n11_v3, _ = add_san_move(n11_v3, b11_v3, "Kf4")
    n11_v3, _ = add_san_move(n11_v3, b11_v3, "Kf1")
    n11_v3, _ = add_san_move(n11_v3, b11_v3, "Kf3")
    n11_v3, _ = add_san_move(n11_v3, b11_v3, "Ke1")
    n11_v3, _ = add_san_move(n11_v3, b11_v3, "Ke3")
    n11_v3, _ = add_san_move(n11_v3, b11_v3, "Kd1")
    n11_v3, _ = add_san_move(n11_v3, b11_v3, "d2")
    n11_v3, _ = add_san_move(n11_v3, b11_v3, "Kc2")
    add_san_move(n11_v3, b11_v3, "Ke2", "Black wins (-+).")

    n11, _ = add_san_move(n11, b11, "Kg2!", "1 point! Maintaining the pin and preparing king defense.", nags=[1])
    n11, _ = add_san_move(n11, b11, "d3")

    # Sideline 3.Rxg4+?
    b11_v5 = b11.copy()
    n11_v5, _ = add_san_move(n11, b11_v5, "Rxg4+?", nags=[2])
    n11_v5, _ = add_san_move(n11_v5, b11_v5, "Kxg4")
    n11_v5, _ = add_san_move(n11_v5, b11_v5, "Kf2")
    n11_v5, _ = add_san_move(n11_v5, b11_v5, "Kf4")
    n11_v5, _ = add_san_move(n11_v5, b11_v5, "Kf1")
    n11_v5, _ = add_san_move(n11_v5, b11_v5, "Kf3")
    n11_v5, _ = add_san_move(n11_v5, b11_v5, "Ke1")
    n11_v5, _ = add_san_move(n11_v5, b11_v5, "Ke3")
    n11_v5, _ = add_san_move(n11_v5, b11_v5, "Kd1")
    n11_v5, _ = add_san_move(n11_v5, b11_v5, "d2")
    n11_v5, _ = add_san_move(n11_v5, b11_v5, "Kc2")
    add_san_move(n11_v5, b11_v5, "Ke2", "Black wins (-+).")

    n11, _ = add_san_move(n11, b11, "Kf1!!", "1 point! Brilliant retreat!", nags=[3])

    # Sidelines off 3.Kf1!!
    b11_v6 = b11.copy()
    n11_v6, _ = add_san_move(n11, b11_v6, "d2")
    n11_v6, _ = add_san_move(n11_v6, b11_v6, "Rxg4+")
    n11_v6, _ = add_san_move(n11_v6, b11_v6, "Kxg4")
    add_san_move(n11_v6, b11_v6, "Ke2", "Draw (=).")

    b11_v7 = b11.copy()
    n11_v7, _ = add_san_move(n11, b11_v7, "Kf4")
    n11_v7, _ = add_san_move(n11_v7, b11_v7, "Rxg4+")
    n11_v7, _ = add_san_move(n11_v7, b11_v7, "Kxg4")
    add_san_move(n11_v7, b11_v7, "Ke1!", "Draw (=).")

    add_san_move(n11, b11, "Qxg3", "Stalemate! (1/2-1/2)")
    games.append(g11)

    # ----------------------------------------------------
    # Ex 10-12: C. Salvioli 1887
    # ----------------------------------------------------
    g12 = create_game(
        headers={
            "Event": "Chapter 10: The Opposition - Exercise 12",
            "Site": "Training Course",
            "Date": "2026.10.11",
            "Round": "10.19",
            "White": "White to move",
            "Black": "Exercise 10-12",
            "Result": "1/2-1/2",
            "FEN": "8/k1K5/p7/8/1P6/8/8/8 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "10",
            "Section": "Book Exercises",
            "Source": "C. Salvioli, 1887",
            "Points": "2 points",
            "PassMark": "60%",
            "Difficulty": "★★☆☆☆"
        },
        fen="8/k1K5/p7/8/1P6/8/8/8 b - - 0 1",
        comment="EXERCISE 10-12: BLACK TO MOVE\n\nTarget: Black to move and draw (2 points).\nC. Salvioli 1887."
    )
    b12 = g12.board()
    n12 = g12

    # Sideline 1...a5?
    b12_v1 = b12.copy()
    n12_v1, _ = add_san_move(n12, b12_v1, "a5?", nags=[2])
    n12_v1, _ = add_san_move(n12_v1, b12_v1, "b5")
    n12_v1, _ = add_san_move(n12_v1, b12_v1, "a4")
    n12_v1, _ = add_san_move(n12_v1, b12_v1, "b6+")
    n12_v1, _ = add_san_move(n12_v1, b12_v1, "Ka6")
    n12_v1, _ = add_san_move(n12_v1, b12_v1, "b7")
    n12_v1, _ = add_san_move(n12_v1, b12_v1, "a3")
    n12_v1, _ = add_san_move(n12_v1, b12_v1, "b8=Q")
    n12_v1, _ = add_san_move(n12_v1, b12_v1, "a2")
    add_san_move(n12_v1, b12_v1, "Qb6#", "Checkmate!")

    n12, _ = add_san_move(n12, b12, "Ka8!", "1 point! Corner retreat!", nags=[1])
    n12, _ = add_san_move(n12, b12, "Kb6")

    # Sideline 2...Kb8?
    b12_v2 = b12.copy()
    n12_v2, _ = add_san_move(n12, b12_v2, "Kb8?", nags=[2])
    add_san_move(n12_v2, b12_v2, "Kxa6", "White wins (+-).")

    n12, _ = add_san_move(n12, b12, "a5!", "Undermining the b-pawn!", nags=[1])

    # Sideline 3.bxa5
    b12_v3 = b12.copy()
    n12_v3, _ = add_san_move(n12, b12_v3, "bxa5")
    add_san_move(n12_v3, b12_v3, "Kb8", "Draw (=).")

    # Sideline 3.b5
    b12_v4 = b12.copy()
    n12_v4, _ = add_san_move(n12, b12_v4, "b5")
    n12_v4, _ = add_san_move(n12_v4, b12_v4, "Kb8!")
    n12_v4, _ = add_san_move(n12_v4, b12_v4, "Kxa5")
    add_san_move(n12_v4, b12_v4, "Kb7", "Draw (=).")

    n12, _ = add_san_move(n12, b12, "Kxa5")
    n12, _ = add_san_move(n12, b12, "Ka7!", "Seizing the opposition!")
    n12, _ = add_san_move(n12, b12, "Kb5")
    n12, _ = add_san_move(n12, b12, "Kb7", "1 point! Maintaining the opposition. Draw agreed! (1/2-1/2)", nags=[1])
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


def generate_all_pgn():
    theory, book, lichess = get_all_ch10_games()
    all_g = theory + book + lichess

    ch_pgn_path = "chapters/Chapter10_The_opposition/Chapter10_The_opposition.pgn"
    db_pgn_path = "PGN Database/Chapter10_The_opposition.pgn"

    # Save and lint
    save_pgn_file(all_g, ch_pgn_path, lint=True)
    save_pgn_file(all_g, db_pgn_path, lint=False)
    save_pgn_file(theory, "PGN Database/modules/Chapter10_Theory.pgn", lint=False)
    save_pgn_file(book, "PGN Database/modules/Chapter10_Book_Exercises.pgn", lint=False)
    save_pgn_file(lichess, "PGN Database/modules/Chapter10_Lichess_Exercises.pgn", lint=False)

    print(f"Generated Chapter 10 PGN successfully: {len(all_g)} games total "
          f"({len(theory)} theory, {len(book)} exercises, {len(lichess)} lichess). "
          f"100% Round-trip verified!")


if __name__ == '__main__':
    generate_all_pgn()
