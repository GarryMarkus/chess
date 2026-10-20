"""
Chapter 10: The Opposition - Complete PGN Generator
Theory (10-1 to 10-7), Book Exercises (10-1 to 10-12), and Lichess Exercises (24)
Fully aligned with Curriculum Standards:
- Zero moves in comments (all lines branched as real PGN variations)
- Standardized headers (no Chapter tags, no author names, no Chapter XX: prefixes)
- Root comments with clear pedagogy and starting diagram notices for FEN games
- Mainline moves added first so solution moves are always the mainline
- Standardized visual annotations (%cal, %csl)
- Synchronized output across all 5 target PGN files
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
            "Event": "The Opposition - Example 01",
            "Site": "Chess Theory",
            "Date": "2008.??.??",
            "Round": "10.01",
            "White": "Theory",
            "Black": "Reserve Tempi",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Reserve Tempi & Flanking Manoeuvre"
        },
        fen="8/1k6/1p6/1K6/2P5/8/P7/8 w - - 0 1",
        comment=(
            "The Opposition: Reserve Tempi & Flanking Manoeuvre.\n"
            "Position given as a starting diagram.\n\n"
            "The opposition is a special case of corresponding squares, which are squares on which both sides find themselves in mutual zugzwang.\n"
            "We speak of the opposition when the kings stand opposite each other with only one square between them. When three or five squares separate them, we speak of distant opposition. The opposition can be vertical, horizontal, or diagonal.\n\n"
            "To break down the opponent's defensive blockade in a king-and-pawn ending, you often need to pass the obligation to move to the opponent. This is where reserve tempi become decisive: moving a pawn without compromising the king's placement forces the defender to yield ground. White wins here because he has exactly two reserve tempi with the a-pawn."
        ),
        csl=["Ga3", "Ga4", "Gc4"],
        cal=["b5a6", "b5c6"]
    )
    b1 = g1.board()

    # Mainline First: 1.a3!
    n1_a3, _ = add_san_move(
        g1, b1, "a3!",
        "Correct! White retains the second reserve tempo a4.",
        cal=["a2a3"], nags=[1]
    )

    # Sideline 1.a4?
    b1_a4 = g1.board()
    n_a4, _ = add_san_move(
        g1, b1_a4, "a4?",
        "Wasting a reserve tempo immediately forfeits the win!",
        nags=[2]
    )

    # Sub-variation 1...Ka7? off 1.a4?
    b1_ka7 = b1_a4.copy()
    n_ka7, _ = add_san_move(n_a4, b1_ka7, "Ka7?", "Mistake allowing White to break through.", nags=[2])
    n_ka7, _ = add_san_move(n_ka7, b1_ka7, "a5!")
    n_ka7, _ = add_san_move(n_ka7, b1_ka7, "bxa5")
    add_san_move(n_ka7, b1_ka7, "Kxa5", "White gains the opposition again (+-).")

    # Mainline of 1.a4? is 1...Kc7! 2.Ka6 Kc6 3.Ka7 Kc7! 4.Ka8
    n_alt, _ = add_san_move(n_a4, b1_a4, "Kc7!", "Black takes the opposition.", nags=[1])
    n_alt, _ = add_san_move(n_alt, b1_a4, "Ka6")
    n_alt, _ = add_san_move(n_alt, b1_a4, "Kc6")
    n_alt, _ = add_san_move(n_alt, b1_a4, "Ka7")
    n_alt, _ = add_san_move(n_alt, b1_a4, "Kc7")
    n_alt, _ = add_san_move(n_alt, b1_a4, "Ka8")

    # Main reply to 4.Ka8 is 4...Kc8!
    b1_kc8 = b1_a4.copy()
    add_san_move(n_alt, b1_kc8, "Kc8!", "Black seizes the horizontal opposition and holds the draw! (1/2-1/2)", nags=[1])

    # Sub-variation 4...Kc6? off 4.Ka8
    b1_kc6 = b1_a4.copy()
    n_kc6, _ = add_san_move(n_alt, b1_kc6, "Kc6?", "Blunder allowing White to infiltrate.", nags=[2])
    n_kc6, _ = add_san_move(n_kc6, b1_kc6, "Kb8")
    n_kc6, _ = add_san_move(n_kc6, b1_kc6, "Kc5")
    add_san_move(n_kc6, b1_kc6, "Kb7", "White wins (+-).")

    # Continue Mainline from 1.a3!
    n1_kc7, _ = add_san_move(n1_a3, b1, "Kc7", "The black king must give way to one side.")
    # Sideline 1...Ka7
    b1_sub_ka7 = n1_a3.board()
    n_sub_ka7, _ = add_san_move(n1_a3, b1_sub_ka7, "Ka7")
    n_sub_ka7, _ = add_san_move(n_sub_ka7, b1_sub_ka7, "Kc6")
    n_sub_ka7, _ = add_san_move(n_sub_ka7, b1_sub_ka7, "Ka6")
    n_sub_ka7, _ = add_san_move(n_sub_ka7, b1_sub_ka7, "a4!", "White uses the second reserve tempo to gain horizontal opposition.")
    n_sub_ka7, _ = add_san_move(n_sub_ka7, b1_sub_ka7, "Ka7")
    n_sub_ka7, _ = add_san_move(n_sub_ka7, b1_sub_ka7, "Kc7")
    n_sub_ka7, _ = add_san_move(n_sub_ka7, b1_sub_ka7, "Ka6")
    n_sub_ka7, _ = add_san_move(n_sub_ka7, b1_sub_ka7, "Kb8!", "Flanking manoeuvre after gaining opposition on the 7th rank.")
    n_sub_ka7, _ = add_san_move(n_sub_ka7, b1_sub_ka7, "Ka5")
    add_san_move(n_sub_ka7, b1_sub_ka7, "Kb7", "White wins (+-).")

    n1_ka6, _ = add_san_move(n1_kc7, b1, "Ka6", "White begins the flanking manoeuvre.", cal=["b5a6"])
    n1_kc6, _ = add_san_move(n1_ka6, b1, "Kc6", "Black stays as close as possible.")
    n1_a4, _ = add_san_move(
        n1_kc6, b1, "a4!",
        "White spends his second reserve tempo! Black is in zugzwang.",
        cal=["a3a4"], nags=[1]
    )

    # Sideline 3.Ka7?
    b1_sub_ka7_2 = n1_kc6.board()
    n_sub_ka7_2, _ = add_san_move(n1_kc6, b1_sub_ka7_2, "Ka7?", "Premature flanking.", nags=[2])
    add_san_move(n_sub_ka7_2, b1_sub_ka7_2, "b5!", "Black breaks out and draws (=).")

    n1_kc7_2, _ = add_san_move(n1_a4, b1, "Kc7")
    n1_ka7, _ = add_san_move(n1_kc7_2, b1, "Ka7", "White takes the horizontal opposition!", cal=["a6a7"])
    n1_kc6_2, _ = add_san_move(n1_ka7, b1, "Kc6")
    n1_kb8, _ = add_san_move(n1_kc6_2, b1, "Kb8!", "Flanking manoeuvre around the blockade!", cal=["a7b8"], nags=[1])

    # Sideline 5...Kc5
    b1_sub_kc5 = n1_kb8.board()
    n_sub_kc5, _ = add_san_move(n1_kb8, b1_sub_kc5, "Kc5")
    add_san_move(n_sub_kc5, b1_sub_kc5, "Kb7", "White wins (+-).")

    n1_kd6, _ = add_san_move(n1_kb8, b1, "Kd6")
    n1_kb7, _ = add_san_move(n1_kd6, b1, "Kb7", cal=["b8b7"])
    n1_kc5, _ = add_san_move(n1_kb7, b1, "Kc5", cal=["d6c5"])
    n1_kc7, _ = add_san_move(n1_kc5, b1, "Kc7", cal=["b7c7"])
    n1_kxc4, _ = add_san_move(n1_kc7, b1, "Kxc4", cal=["c5c4"])
    add_san_move(
        n1_kxc4, b1, "Kxb6",
        "White captures the b-pawn and easily queens the outside passed a-pawn! (1-0)",
        cal=["c7b6"]
    )

    games.append(g1)

    # ----------------------------------------------------
    # Diag 10-2: Example 1 continued (Horizontal Opposition)
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "The Opposition - Example 02",
            "Site": "Chess Theory",
            "Date": "2008.??.??",
            "Round": "10.02",
            "White": "Theory",
            "Black": "Horizontal Opposition",
            "Result": "1/2-1/2",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Horizontal Opposition Defense"
        },
        fen="8/K1k5/1p6/8/P1P5/8/8/8 w - - 0 4",
        comment=(
            "The Opposition: Horizontal Opposition Defense.\n"
            "Position given as a starting diagram.\n\n"
            "This position illustrates the defensive power of horizontal opposition. "
            "White erroneously advanced the a-pawn two squares in the earlier phase, and after the kings maneuvered along the file, "
            "White's king tries to penetrate.\n"
            "Black must take the horizontal opposition along the eighth rank to hold the draw."
        ),
        csl=["Ga8", "Gc8"],
        cal=["a7a8", "c7c8"]
    )
    b2 = g2.board()
    n2_ka8, _ = add_san_move(g2, b2, "Ka8", "White steps to the corner.")

    # Mainline First: 4...Kc8!
    b2_main = b2.copy()
    n2_kc8, _ = add_san_move(
        n2_ka8, b2_main, "Kc8!",
        "Black takes the horizontal opposition and holds the draw! (1/2-1/2)",
        csl=["Ga8", "Gc8"], nags=[1]
    )

    # Sideline: 4...Kc6?
    b2_sub = b2.copy()
    n2_kc6, _ = add_san_move(n2_ka8, b2_sub, "Kc6?", "Blunder stepping away from the 8th rank.", nags=[2])
    n2_kb8, _ = add_san_move(n2_kc6, b2_sub, "Kb8")
    n2_kc5, _ = add_san_move(n2_kb8, b2_sub, "Kc5")
    add_san_move(n2_kc5, b2_sub, "Kb7", "White wins (+-).")

    games.append(g2)

    # ----------------------------------------------------
    # Diag 10-3: Example 1 continued (Flanking after Horizontal Opposition)
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "The Opposition - Example 03",
            "Site": "Chess Theory",
            "Date": "2008.??.??",
            "Round": "10.03",
            "White": "Theory",
            "Black": "Outflanking",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Flanking after Horizontal Opposition"
        },
        fen="8/8/Kpk5/8/P1P5/8/8/8 b - - 0 3",
        comment=(
            "The Opposition: Flanking after Horizontal Opposition.\n"
            "Position given as a starting diagram.\n\n"
            "After correctly utilizing both reserve tempi, White has placed Black into mutual zugzwang.\n"
            "Notice that rushing forward with the king would blunder the win by allowing Black's pawn break."
        ),
        csl=["Ga6", "Gc6"],
        cal=["a6a7", "c6c7"]
    )
    b3 = g3.board()

    # Mainline: 3...Kc7 4.Ka7 Kc6 5.Kb8! Kd6 6.Kb7 Kc5 7.Kc7 Kxc4 8.Kxb6 +-
    n3_kc7, _ = add_san_move(g3, b3, "Kc7")
    n3_ka7, _ = add_san_move(n3_kc7, b3, "Ka7", "White takes the horizontal opposition!", cal=["a6a7"])
    n3_kc6, _ = add_san_move(n3_ka7, b3, "Kc6")
    n3_kb8, _ = add_san_move(n3_kc6, b3, "Kb8!", "Flanking manoeuvre!", cal=["a7b8"], nags=[1])

    # Sideline 5...Kc5
    b3_sub_kc5 = n3_kb8.board()
    n3_sub_kc5, _ = add_san_move(n3_kb8, b3_sub_kc5, "Kc5")
    add_san_move(n3_sub_kc5, b3_sub_kc5, "Kb7", "White wins (+-).")

    n3_kd6, _ = add_san_move(n3_kb8, b3, "Kd6")
    n3_kb7, _ = add_san_move(n3_kd6, b3, "Kb7", cal=["b8b7"])
    n3_kc5, _ = add_san_move(n3_kb7, b3, "Kc5", cal=["d6c5"])
    n3_kc7, _ = add_san_move(n3_kc5, b3, "Kc7", cal=["b7c7"])
    n3_kxc4, _ = add_san_move(n3_kc7, b3, "Kxc4", cal=["c5c4"])
    add_san_move(n3_kxc4, b3, "Kxb6", "White captures the b-pawn and wins easily! (1-0)", cal=["c7b6"])

    games.append(g3)

    # ----------------------------------------------------
    # Diag 10-4: Capablanca 1921 (Distant Opposition)
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "The Opposition - Example 04",
            "Site": "Chess Theory",
            "Date": "1921.??.??",
            "Round": "10.04",
            "White": "J.R. Capablanca",
            "Black": "Theory Study",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Distant Opposition & Flanking"
        },
        fen="4k3/8/8/1p5p/1P5P/8/8/4K3 w - - 0 1",
        comment=(
            "Distant Opposition & Flanking. Composed by J.R. Capablanca (1921).\n"
            "Position given as a starting diagram.\n\n"
            "When kings are separated by three or five squares along a file or rank, they are in distant opposition. "
            "The attacker must shorten the distance by using flank approaches while maintaining control over the critical breakthrough squares.\n"
            "White will win the struggle for the key e5-square, after first gaining the distant opposition."
        ),
        csl=["Ge2", "Ge8", "Ge5"],
        cal=["e1e2", "e2e3", "e3e4"]
    )
    b4 = g4.board()
    n4_ke2, _ = add_san_move(
        g4, b4, "Ke2!",
        "White gains the distant opposition on the e-file!",
        csl=["Ge2", "Ge8"], cal=["e1e2"], nags=[1]
    )

    # Mainline: 1...Ke7 2.Ke3 Ke6 3.Ke4
    b4_main = b4.copy()
    n4_ke7, _ = add_san_move(n4_ke2, b4_main, "Ke7")
    n4_ke3, _ = add_san_move(n4_ke7, b4_main, "Ke3!")
    n4_ke6, _ = add_san_move(n4_ke3, b4_main, "Ke6")
    add_san_move(
        n4_ke6, b4_main, "Ke4",
        "Direct opposition! White controls the key e5-square (+-).",
        csl=["Ge4", "Ge6"], nags=[1]
    )

    # Sidelines off 1.Ke2!:
    # Sideline 1...Kd7
    b4_kd7 = b4.copy()
    n4_kd7, _ = add_san_move(n4_ke2, b4_kd7, "Kd7")
    n4_kd7, _ = add_san_move(n4_kd7, b4_kd7, "Kd3")
    n4_kd7, _ = add_san_move(n4_kd7, b4_kd7, "Kc6")
    add_san_move(n4_kd7, b4_kd7, "Ke4", "White occupies the key central square (+-).")

    # Sideline 1...Kd8
    b4_kd8 = b4.copy()
    n4_kd8, _ = add_san_move(n4_ke2, b4_kd8, "Kd8!?")
    n4_kd8, _ = add_san_move(
        n4_kd8, b4_kd8, "Kf3!",
        "Flanking manoeuvre to shorten the distant opposition! Stepping immediately to e3 or d3 would allow Black to seize the distant opposition and draw.",
        cal=["e2f3"], nags=[1]
    )
    n4_kd8, _ = add_san_move(n4_kd8, b4_kd8, "Ke7")
    n4_kd8, _ = add_san_move(
        n4_kd8, b4_kd8, "Ke3!",
        "White regains the distant opposition! Stepping to f4 would give Black the direct opposition and draw.",
        nags=[1]
    )
    n4_kd8, _ = add_san_move(n4_kd8, b4_kd8, "Ke6")
    add_san_move(n4_kd8, b4_kd8, "Ke4", "Direct opposition reached (+-).")

    games.append(g4)

    # ----------------------------------------------------
    # Diag 10-5: Capablanca 1921 continued (Seizing the Key Square)
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "The Opposition - Example 05",
            "Site": "Chess Theory",
            "Date": "1921.??.??",
            "Round": "10.05",
            "White": "J.R. Capablanca",
            "Black": "Theory Study",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Seizing the Key Square"
        },
        fen="8/8/4k3/1p5p/1P2K2P/8/8/8 b - - 0 3",
        comment=(
            "Distant Opposition: Seizing the Key Square. J.R. Capablanca (1921).\n"
            "Position given as a starting diagram.\n\n"
            "Black is in vertical opposition zugzwang and must surrender one of the flanks: Variation A (kingside retreat) or Variation B (queenside retreat).\n"
            "In both variations, White penetrates via the key e5-square to harvest Black's pawns."
        ),
        csl=["Ge4", "Ge6", "Ge5"],
        cal=["e4f4", "e4d4"]
    )
    b5 = g5.board()

    # Mainline First (Variation A: 3...Kf6)
    b5_main = b5.copy()
    n5_kf6, _ = add_san_move(g5, b5_main, "Kf6", "Variation A: Kingside retreat.")
    n5_kf4, _ = add_san_move(n5_kf6, b5_main, "Kf4!", "White maintains the opposition along the rank.", nags=[1])

    # Premature 4.Kd5?
    b5_kd5 = n5_kf6.board()
    n_kd5, _ = add_san_move(n5_kf6, b5_kd5, "Kd5?", "Premature invasion.", nags=[2])
    n_kd5, _ = add_san_move(n_kd5, b5_kd5, "Kf5")
    n_kd5, _ = add_san_move(n_kd5, b5_kd5, "Kc5")
    n_kd5, _ = add_san_move(n_kd5, b5_kd5, "Kg4")
    n_kd5, _ = add_san_move(n_kd5, b5_kd5, "Kxb5")
    n_kd5, _ = add_san_move(n_kd5, b5_kd5, "Kxh4")
    n_kd5, _ = add_san_move(n_kd5, b5_kd5, "Kc5")
    n_kd5, _ = add_san_move(n_kd5, b5_kd5, "Kg4")
    n_kd5, _ = add_san_move(n_kd5, b5_kd5, "b5")
    n_kd5, _ = add_san_move(n_kd5, b5_kd5, "h4")
    n_kd5, _ = add_san_move(n_kd5, b5_kd5, "b6")
    n_kd5, _ = add_san_move(n_kd5, b5_kd5, "h3")
    n_kd5, _ = add_san_move(n_kd5, b5_kd5, "b7")
    n_kd5, _ = add_san_move(n_kd5, b5_kd5, "h2")
    n_kd5, _ = add_san_move(n_kd5, b5_kd5, "b8=Q")
    add_san_move(n_kd5, b5_kd5, "h1=Q", "Drawn queen ending (=).")

    n5_kg6, _ = add_san_move(n5_kf4, b5_main, "Kg6")
    n5_ke5, _ = add_san_move(n5_kg6, b5_main, "Ke5!", "The key square is secured!", csl=["Ge5"], nags=[1])
    n5_kg7, _ = add_san_move(n5_ke5, b5_main, "Kg7")
    n5_kf5, _ = add_san_move(n5_kg7, b5_main, "Kf5")
    n5_kh6, _ = add_san_move(n5_kf5, b5_main, "Kh6")
    n5_kf6, _ = add_san_move(n5_kh6, b5_main, "Kf6")
    n5_kh7, _ = add_san_move(n5_kf6, b5_main, "Kh7")
    add_san_move(n5_kh7, b5_main, "Kg5", "White wins the h-pawn and the game (+-).")

    # Sideline: Variation B (3...Kd6)
    b5_sub_b = b5.copy()
    n5_kd6, _ = add_san_move(g5, b5_sub_b, "Kd6", "Variation B: Queenside retreat.")
    n5_kd4, _ = add_san_move(n5_kd6, b5_sub_b, "Kd4!", "Direct opposition on the d-file.", nags=[1])
    n5_kc6, _ = add_san_move(n5_kd4, b5_sub_b, "Kc6")
    n5_ke5_b, _ = add_san_move(n5_kc6, b5_sub_b, "Ke5!", "White seizes the key breakthrough square e5!", csl=["Ge5"], nags=[1])
    n5_kb6, _ = add_san_move(n5_ke5_b, b5_sub_b, "Kb6")
    n5_kd5, _ = add_san_move(n5_kb6, b5_sub_b, "Kd5")
    n5_kb7, _ = add_san_move(n5_kd5, b5_sub_b, "Kb7")
    n5_kc5, _ = add_san_move(n5_kb7, b5_sub_b, "Kc5")
    n5_ka6, _ = add_san_move(n5_kc5, b5_sub_b, "Ka6")
    n5_kc6, _ = add_san_move(n5_ka6, b5_sub_b, "Kc6")
    n5_ka7, _ = add_san_move(n5_kc6, b5_sub_b, "Ka7")
    n5_kxb5, _ = add_san_move(n5_ka7, b5_sub_b, "Kxb5")
    n5_kb7_b, _ = add_san_move(n5_kxb5, b5_sub_b, "Kb7")
    n5_kc5_b, _ = add_san_move(n5_kb7_b, b5_sub_b, "Kc5")
    n5_kc7, _ = add_san_move(n5_kc5_b, b5_sub_b, "Kc7")
    n5_kd5_b, _ = add_san_move(n5_kc7, b5_sub_b, "Kd5!")
    n5_kb6_b, _ = add_san_move(n5_kd5_b, b5_sub_b, "Kb6")
    n5_ke5_c, _ = add_san_move(n5_kb6_b, b5_sub_b, "Ke5")
    n5_kb5_b, _ = add_san_move(n5_ke5_c, b5_sub_b, "Kb5")
    n5_kf5_b, _ = add_san_move(n5_kb5_b, b5_sub_b, "Kf5")
    n5_kxb4, _ = add_san_move(n5_kf5_b, b5_sub_b, "Kxb4")
    n5_kg5_b, _ = add_san_move(n5_kxb4, b5_sub_b, "Kg5")
    n5_kc5_c, _ = add_san_move(n5_kg5_b, b5_sub_b, "Kc5")
    n5_kxh5, _ = add_san_move(n5_kc5_c, b5_sub_b, "Kxh5")
    n5_kd6_b, _ = add_san_move(n5_kxh5, b5_sub_b, "Kd6")
    n5_kg6_b, _ = add_san_move(n5_kd6_b, b5_sub_b, "Kg6")
    n5_ke7_b, _ = add_san_move(n5_kg6_b, b5_sub_b, "Ke7")
    add_san_move(n5_ke7_b, b5_sub_b, "Kg7!", "White controls the promotion path and wins (+-).", nags=[1])

    games.append(g5)

    # ----------------------------------------------------
    # Diag 10-6: H. Neustadtl 1890 (Distant Horizontal Opposition)
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "The Opposition - Example 06",
            "Site": "Chess Theory",
            "Date": "1890.??.??",
            "Round": "10.06",
            "White": "H. Neustadtl",
            "Black": "Endgame Study",
            "Result": "1/2-1/2",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Distant Horizontal Opposition"
        },
        fen="8/8/8/4p1p1/8/5P2/6K1/3k4 w - - 0 1",
        comment=(
            "Distant Horizontal Opposition. Composed by H. Neustadtl (1890).\n"
            "Position given as a starting diagram.\n\n"
            "Only the distant horizontal opposition along the first rank can save White!\n"
            "White must choose the unique saving square on the 1st rank."
        ),
        csl=["Gh1", "Gd1"],
        cal=["g2h1"]
    )
    b6 = g6.board()

    # Mainline First: 1.Kh1!!
    b6_main = b6.copy()
    n6_kh1, _ = add_san_move(
        g6, b6_main, "Kh1!!",
        "The only move! White seizes the distant horizontal opposition with three squares between the kings.",
        csl=["Gh1", "Gd1"], cal=["g2h1"], nags=[3]
    )

    # Sideline 1.Kf1?
    b6_kf1 = b6.copy()
    n6_kf1, _ = add_san_move(g6, b6_kf1, "Kf1?", "Wrong choice of square.", nags=[2])
    n6_kf1, _ = add_san_move(n6_kf1, b6_kf1, "Kd2")
    n6_kf1, _ = add_san_move(n6_kf1, b6_kf1, "Kf2")
    n6_kf1, _ = add_san_move(n6_kf1, b6_kf1, "Kd3")
    n6_kf1, _ = add_san_move(n6_kf1, b6_kf1, "Kg1")
    n6_kf1, _ = add_san_move(n6_kf1, b6_kf1, "Ke3")
    n6_kf1, _ = add_san_move(n6_kf1, b6_kf1, "Kg2")
    add_san_move(n6_kf1, b6_kf1, "Ke2", "Black gains the opposition and wins (-+).")

    # Sideline 1.Kg3?
    b6_kg3 = b6.copy()
    n6_kg3, _ = add_san_move(g6, b6_kg3, "Kg3?", "Fails to Black's infiltration.", nags=[2])
    n6_kg3, _ = add_san_move(n6_kg3, b6_kg3, "Ke1!")
    n6_kg3, _ = add_san_move(n6_kg3, b6_kg3, "Kg2")
    n6_kg3, _ = add_san_move(n6_kg3, b6_kg3, "Ke2")
    n6_kg3, _ = add_san_move(n6_kg3, b6_kg3, "Kg3")
    n6_kg3, _ = add_san_move(n6_kg3, b6_kg3, "Kf1")
    n6_kg3, _ = add_san_move(n6_kg3, b6_kg3, "Kg4")
    add_san_move(n6_kg3, b6_kg3, "Kf2", "Black wins (-+).")

    # Continue Mainline from 1.Kh1!!
    n6_ke1, _ = add_san_move(n6_kh1, b6_main, "Ke1")

    # Sideline 1...g4
    b6_g4 = n6_kh1.board()
    n_g4, _ = add_san_move(n6_kh1, b6_g4, "g4")
    n_g4, _ = add_san_move(n_g4, b6_g4, "Kg2!")
    n_g4, _ = add_san_move(n_g4, b6_g4, "Kd2")
    n_g4, _ = add_san_move(n_g4, b6_g4, "fxg4")
    n_g4, _ = add_san_move(n_g4, b6_g4, "e4")
    n_g4, _ = add_san_move(n_g4, b6_g4, "g5")
    n_g4, _ = add_san_move(n_g4, b6_g4, "e3")
    n_g4, _ = add_san_move(n_g4, b6_g4, "g6")
    n_g4, _ = add_san_move(n_g4, b6_g4, "e2")
    n_g4, _ = add_san_move(n_g4, b6_g4, "g7")
    n_g4, _ = add_san_move(n_g4, b6_g4, "e1=Q")
    add_san_move(n_g4, b6_g4, "g8=Q", "Drawn queen ending (=).")

    # Sideline 1...Kd2
    b6_kd2 = n6_kh1.board()
    n_kd2, _ = add_san_move(n6_kh1, b6_kd2, "Kd2")
    add_san_move(n_kd2, b6_kd2, "Kh2!", "Draw (=).")

    n6_kg1, _ = add_san_move(n6_ke1, b6_main, "Kg1!", "Horizontal opposition.", nags=[1])
    n6_ke2, _ = add_san_move(n6_kg1, b6_main, "Ke2")
    n6_kg2, _ = add_san_move(n6_ke2, b6_main, "Kg2!")
    n6_ke3, _ = add_san_move(n6_kg2, b6_main, "Ke3")
    n6_kg3, _ = add_san_move(n6_ke3, b6_main, "Kg3!")
    n6_kd2, _ = add_san_move(n6_kg3, b6_main, "Kd2")
    n6_kh2, _ = add_san_move(n6_kd2, b6_main, "Kh2!")
    n6_kd3, _ = add_san_move(n6_kh2, b6_main, "Kd3")
    add_san_move(n6_kd3, b6_main, "Kh3!", "White holds the draw! (1/2-1/2)")

    games.append(g6)

    # ----------------------------------------------------
    # Diag 10-7: Theoretical Study (All Forms of Opposition)
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "The Opposition - Example 07",
            "Site": "Chess Theory",
            "Date": "2008.??.??",
            "Round": "10.07",
            "White": "Theoretical Study",
            "Black": "Corresponding Squares",
            "Result": "1/2-1/2",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "All Forms of Opposition"
        },
        fen="8/8/3k4/8/Pp6/1P6/6K1/8 w - - 0 1",
        comment=(
            "All Forms of Opposition.\n"
            "Position given as a starting diagram.\n\n"
            "This fundamental theoretical study illustrates all forms of opposition in action: diagonal, distant horizontal, direct horizontal, and direct vertical.\n"
            "The black king must remain inside the square of White's outside passed a-pawn, while simultaneously defending the key breakthrough squares c4, d4, and e4.\n"
            "Corresponding squares: d3 (f3, h3) -- d5; e3 (g3) -- e5."
        )
    )
    b7 = g7.board()
    n7 = g7

    moves_10_7 = [
        ("Kf3", ""),
        ("Kd5!", "", [1]),
        ("Kg3", ""),
        ("Ke5!", "Diagonal opposition.", [1]),
        ("Kh3", ""),
        ("Kd5!", "", [1]),
        ("Kh4", ""),
        ("Kd4!", "Distant horizontal opposition.", [1]),
        ("Kh5", ""),
        ("Kd5!", "", [1]),
        ("Kh6", ""),
        ("Kd6!", "", [1]),
        ("Kh7", ""),
        ("Kd7!", "", [1]),
        ("Kh8", ""),
        ("Kd8!", "", [1]),
        ("Kg7", ""),
        ("Ke7!", "Direct horizontal opposition.", [1]),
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
            "Event": "The Opposition - Exercise 01",
            "Site": "Chess Study",
            "Date": "1952.??.??",
            "Round": "10.08",
            "White": "White to move",
            "Black": "Exercise 10-1",
            "Result": "1/2-1/2",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★★",
            "Points": "3"
        },
        fen="8/3k2p1/8/5P2/8/8/8/1K6 w - - 0 1",
        comment=(
            "EXERCISE 10-1 (3 points)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and draw.\n"
            "Target: Find the quiet king approach and the pawn sacrifice that secures distant opposition."
        )
    )
    b1 = g1.board()

    # Mainline First: 1.Kc2!
    b1_main = b1.copy()
    n1_kc2, _ = add_san_move(
        g1, b1_main, "Kc2!",
        "Approaching calmly! (1 point).",
        csl=["Gc2"], cal=["b1c2"], nags=[1]
    )

    # Sideline 1.f6?
    b1_f6 = b1.copy()
    n1_f6, _ = add_san_move(g1, b1_f6, "f6?", "Premature push forfeits the draw.", nags=[2])
    n1_f6, _ = add_san_move(n1_f6, b1_f6, "gxf6")
    n1_f6, _ = add_san_move(n1_f6, b1_f6, "Kc2")
    n1_f6, _ = add_san_move(n1_f6, b1_f6, "Ke6")
    n1_f6, _ = add_san_move(n1_f6, b1_f6, "Kd3")
    add_san_move(n1_f6, b1_f6, "Kf5", "Black occupies g4, the key square for the f6-pawn, and wins (-+).")

    # Continue Mainline: 1...Kd6!
    n1_kd6, _ = add_san_move(n1_kc2, b1_main, "Kd6!")

    # Sideline 1...Ke7
    b1_ke7 = n1_kc2.board()
    n1_ke7, _ = add_san_move(n1_kc2, b1_ke7, "Ke7")
    n1_ke7, _ = add_san_move(n1_ke7, b1_ke7, "Kd3")
    n1_ke7, _ = add_san_move(n1_ke7, b1_ke7, "Kf6")
    add_san_move(n1_ke7, b1_ke7, "Ke4", "Simple draw (=).")

    # Mainline: 2.f6!
    n1_f6_main, _ = add_san_move(
        n1_kd6, b1_main, "f6!",
        "Sacrifice to spoil Black's pawn structure! (1 point).",
        cal=["f5f6"], nags=[1]
    )

    # Sideline 2.Kd3?
    b1_kd3 = n1_kd6.board()
    n1_kd3, _ = add_san_move(n1_kd6, b1_kd3, "Kd3?", "Loses opposition.", nags=[2])
    n1_kd3, _ = add_san_move(n1_kd3, b1_kd3, "Ke5")
    n1_kd3, _ = add_san_move(n1_kd3, b1_kd3, "Ke3")
    n1_kd3, _ = add_san_move(n1_kd3, b1_kd3, "Kxf5")
    n1_kd3, _ = add_san_move(n1_kd3, b1_kd3, "Kf3")
    n1_kd3, _ = add_san_move(n1_kd3, b1_kd3, "Kg5")
    n1_kd3, _ = add_san_move(n1_kd3, b1_kd3, "Kg3")
    add_san_move(n1_kd3, b1_kd3, "g6", "Black wins (-+).")

    # Mainline: 2...gxf6 3.Kd2!
    n1_gxf6, _ = add_san_move(n1_f6_main, b1_main, "gxf6")
    n1_kd2, _ = add_san_move(
        n1_gxf6, b1_main, "Kd2!",
        "The distant opposition! (1 point).",
        csl=["Gd2", "Gd6"], nags=[1]
    )

    # Sideline 3.Kd3?
    b1_kd3_2 = n1_gxf6.board()
    n1_kd3_2, _ = add_san_move(n1_gxf6, b1_kd3_2, "Kd3?", "Yields opposition.", nags=[2])
    n1_kd3_2, _ = add_san_move(n1_kd3_2, b1_kd3_2, "Kd5")
    n1_kd3_2, _ = add_san_move(n1_kd3_2, b1_kd3_2, "Ke3")
    n1_kd3_2, _ = add_san_move(n1_kd3_2, b1_kd3_2, "Ke5")
    n1_kd3_2, _ = add_san_move(n1_kd3_2, b1_kd3_2, "Kf3")
    n1_kd3_2, _ = add_san_move(n1_kd3_2, b1_kd3_2, "Kf5")
    n1_kd3_2, _ = add_san_move(n1_kd3_2, b1_kd3_2, "Ke3")
    add_san_move(n1_kd3_2, b1_kd3_2, "Kg4", "Black penetrates and wins (-+).")

    n1_ke6, _ = add_san_move(n1_kd2, b1_main, "Ke6")
    n1_ke2, _ = add_san_move(n1_ke6, b1_main, "Ke2!", "Maintaining the opposition.", nags=[1])
    n1_kf5, _ = add_san_move(n1_ke2, b1_main, "Kf5")
    add_san_move(
        n1_kf5, b1_main, "Kf3",
        "Direct opposition! White holds the draw! (1/2-1/2)",
        csl=["Gf3", "Gf5"], nags=[1]
    )

    games.append(g1)

    # ----------------------------------------------------
    # Ex 10-2: H. Mattison 1918
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "The Opposition - Exercise 02",
            "Site": "Chess Study",
            "Date": "1918.??.??",
            "Round": "10.09",
            "White": "White to move",
            "Black": "Exercise 10-2",
            "Result": "1/2-1/2",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★★",
            "Points": "3"
        },
        fen="8/5p2/8/6Pk/5P2/8/8/7K w - - 0 1",
        comment=(
            "EXERCISE 10-2 (3 points)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and draw.\n"
            "Target: Find the double pawn sacrifice that deprives Black of reserve tempi."
        )
    )
    b2 = g2.board()

    # Mainline First: 1.g6!
    b2_main = b2.copy()
    n2_g6, _ = add_san_move(
        g2, b2_main, "g6!",
        "First pawn sacrifice to destroy Black's pawn chain! (1 point).",
        cal=["g5g6"], nags=[1]
    )

    # Sideline 1.Kg2?
    b2_kg2 = b2.copy()
    n2_kg2, _ = add_san_move(g2, b2_kg2, "Kg2?", "Passive play loses.", nags=[2])
    n2_kg2, _ = add_san_move(n2_kg2, b2_kg2, "Kg4")
    n2_kg2, _ = add_san_move(n2_kg2, b2_kg2, "Kf2")
    n2_kg2, _ = add_san_move(n2_kg2, b2_kg2, "Kxf4")
    n2_kg2, _ = add_san_move(n2_kg2, b2_kg2, "Kg2")
    n2_kg2, _ = add_san_move(n2_kg2, b2_kg2, "Kxg5")
    n2_kg2, _ = add_san_move(n2_kg2, b2_kg2, "Kg3")
    n2_kg2, _ = add_san_move(n2_kg2, b2_kg2, "f6!", "Black wins because of the reserve tempo f6-f5 (-+).")
    n2_kg2, _ = add_san_move(n2_kg2, b2_kg2, "Kf3")
    add_san_move(n2_kg2, b2_kg2, "f5", "Black wins (-+).")

    # Mainline continue: 1...fxg6 2.f5!
    n2_fxg6, _ = add_san_move(n2_g6, b2_main, "fxg6")
    n2_f5, _ = add_san_move(
        n2_fxg6, b2_main, "f5!",
        "Second pawn sacrifice! Black has no reserve tempi left. (1 point).",
        cal=["f4f5"], nags=[1]
    )

    # Sideline 2.Kg1?
    b2_kg1 = n2_fxg6.board()
    n2_kg1, _ = add_san_move(n2_fxg6, b2_kg1, "Kg1?", nags=[2])
    n2_kg1, _ = add_san_move(n2_kg1, b2_kg1, "Kg4")
    n2_kg1, _ = add_san_move(n2_kg1, b2_kg1, "f5")
    n2_kg1, _ = add_san_move(n2_kg1, b2_kg1, "Kxf5!")
    n2_kg1, _ = add_san_move(n2_kg1, b2_kg1, "Kf2")
    add_san_move(n2_kg1, b2_kg1, "Kf4", "Black wins (-+).")

    # Mainline continue: 2...gxf5 3.Kg1!
    n2_gxf5, _ = add_san_move(n2_f5, b2_main, "gxf5")
    n2_kg1_main, _ = add_san_move(
        n2_gxf5, b2_main, "Kg1!",
        "Distant vertical opposition! (1 point).",
        csl=["Gg1", "Gg5"], nags=[1]
    )

    n2_kg5, _ = add_san_move(n2_kg1_main, b2_main, "Kg5")
    n2_kf1, _ = add_san_move(
        n2_kg5, b2_main, "Kf1!",
        "Shortening the distance correctly! Advancing immediately to the second rank would surrender the opposition and lose.",
        csl=["Gf1", "Gf4"], nags=[1]
    )
    n2_kf4, _ = add_san_move(n2_kf1, b2_main, "Kf4")
    add_san_move(
        n2_kf4, b2_main, "Kf2",
        "Direct opposition! Draw agreed! (1/2-1/2)",
        csl=["Gf2", "Gf4"], nags=[1]
    )

    games.append(g2)

    # ----------------------------------------------------
    # Ex 10-3: I. Dritina 1907
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "The Opposition - Exercise 03",
            "Site": "Chess Study",
            "Date": "1907.??.??",
            "Round": "10.10",
            "White": "White to move",
            "Black": "Exercise 10-3",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★★",
            "Points": "3"
        },
        fen="8/5k2/3p4/3P4/2P5/6K1/8/8 w - - 0 1",
        comment=(
            "EXERCISE 10-3 (3 points)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n"
            "Target: Gain distant opposition and execute flanking manoeuvres to shorten the distance."
        )
    )
    b3 = g3.board()

    # Mainline First: 1.Kf3!
    b3_main = b3.copy()
    n3_kf3, _ = add_san_move(
        g3, b3_main, "Kf3!",
        "White must first gain distant opposition on the f-file! (1 point).",
        csl=["Gf3", "Gf7"], nags=[1]
    )

    # Sideline 1.Kf4?
    b3_kf4 = b3.copy()
    n3_kf4, _ = add_san_move(g3, b3_kf4, "Kf4?", "Premature advance yields opposition.", nags=[2])
    n3_kf4, _ = add_san_move(n3_kf4, b3_kf4, "Kf6")
    n3_kf4, _ = add_san_move(n3_kf4, b3_kf4, "Ke4")
    n3_kf4, _ = add_san_move(n3_kf4, b3_kf4, "Ke7!")
    n3_kf4, _ = add_san_move(n3_kf4, b3_kf4, "Kd4")
    n3_kf4, _ = add_san_move(n3_kf4, b3_kf4, "Kd7!")
    n3_kf4, _ = add_san_move(n3_kf4, b3_kf4, "Kc3")
    n3_kf4, _ = add_san_move(n3_kf4, b3_kf4, "Kc7!")
    n3_kf4, _ = add_san_move(n3_kf4, b3_kf4, "Kb4")
    add_san_move(n3_kf4, b3_kf4, "Kb6!", "Drawn (=).")

    # Continue Mainline: 1...Ke7 2.Kg4!
    n3_ke7, _ = add_san_move(n3_kf3, b3_main, "Ke7")
    n3_kg4, _ = add_san_move(
        n3_ke7, b3_main, "Kg4!",
        "Flanking manoeuvre shortening the distance! (1 point).",
        cal=["f3g4"], nags=[1]
    )

    # Sidelines off 2.Kg4!:
    # Sideline 2...Kf8
    b3_kf8 = n3_kg4.board()
    n3_kf8, _ = add_san_move(n3_kg4, b3_kf8, "Kf8")
    n3_kf8, _ = add_san_move(n3_kf8, b3_kf8, "Kf4!")
    n3_kf8, _ = add_san_move(n3_kf8, b3_kf8, "Ke7")
    add_san_move(n3_kf8, b3_kf8, "Kg5!", "White wins (+-).")

    # Sideline 2...Kf7
    b3_kf7 = n3_kg4.board()
    n3_kf7, _ = add_san_move(n3_kg4, b3_kf7, "Kf7")
    add_san_move(n3_kf7, b3_kf7, "Kf5", "White takes the opposition and wins (+-).")

    # Mainline: 2...Kf6 3.Kf4! Ke7 4.Kg5!
    n3_kf6, _ = add_san_move(n3_kg4, b3_main, "Kf6")
    n3_kf4, _ = add_san_move(n3_kf6, b3_main, "Kf4!", "Direct opposition.", nags=[1])

    # Sideline 3...Kg6
    b3_kg6 = n3_kf4.board()
    n3_kg6, _ = add_san_move(n3_kf4, b3_kg6, "Kg6")
    n3_kg6, _ = add_san_move(n3_kg6, b3_kg6, "Ke4")
    n3_kg6, _ = add_san_move(n3_kg6, b3_kg6, "Kf6")
    n3_kg6, _ = add_san_move(n3_kg6, b3_kg6, "Kd4")
    n3_kg6, _ = add_san_move(n3_kg6, b3_kg6, "Ke7")
    n3_kg6, _ = add_san_move(n3_kg6, b3_kg6, "Kc3")
    n3_kg6, _ = add_san_move(n3_kg6, b3_kg6, "Kd7")
    n3_kg6, _ = add_san_move(n3_kg6, b3_kg6, "Kb4")
    n3_kg6, _ = add_san_move(n3_kg6, b3_kg6, "Kc7")
    n3_kg6, _ = add_san_move(n3_kg6, b3_kg6, "Ka5!")
    n3_kg6, _ = add_san_move(n3_kg6, b3_kg6, "Kb7")
    add_san_move(n3_kg6, b3_kg6, "Kb5", "White wins (+-).")

    n3_ke7_2, _ = add_san_move(n3_kf4, b3_main, "Ke7")
    n3_kg5, _ = add_san_move(n3_ke7_2, b3_main, "Kg5!", "Flanking.", nags=[1])
    n3_kf7, _ = add_san_move(n3_kg5, b3_main, "Kf7")
    n3_kf5, _ = add_san_move(n3_kf7, b3_main, "Kf5!", "Opposition.", nags=[1])
    n3_ke7_3, _ = add_san_move(n3_kf5, b3_main, "Ke7")
    n3_kg6, _ = add_san_move(n3_ke7_3, b3_main, "Kg6!", "Flanking.", nags=[1])
    n3_ke8, _ = add_san_move(n3_kg6, b3_main, "Ke8")
    n3_kf6, _ = add_san_move(n3_ke8, b3_main, "Kf6")
    n3_kd7, _ = add_san_move(n3_kf6, b3_main, "Kd7")
    n3_kf7, _ = add_san_move(n3_kd7, b3_main, "Kf7")
    n3_kd8, _ = add_san_move(n3_kf7, b3_main, "Kd8")
    n3_ke6, _ = add_san_move(n3_kd8, b3_main, "Ke6")
    n3_kc7, _ = add_san_move(n3_ke6, b3_main, "Kc7")
    add_san_move(n3_kc7, b3_main, "Ke7", "White captures the d6-pawn and wins! (1-0)")

    games.append(g3)

    # ----------------------------------------------------
    # Ex 10-4: Theoretical Ending
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "The Opposition - Exercise 04",
            "Site": "Chess Study",
            "Date": "2008.??.??",
            "Round": "10.11",
            "White": "White to move",
            "Black": "Exercise 10-4",
            "Result": "1/2-1/2",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="8/6k1/3K1p2/4p1p1/4P1P1/5P2/8/8 b - - 0 1",
        comment=(
            "EXERCISE 10-4 (1 point)\n"
            "Position given as a starting diagram.\n\n"
            "Black to move and draw.\n"
            "Target: Find the distant horizontal opposition."
        )
    )
    b4 = g4.board()

    # Mainline First: 1...Kh6!
    b4_main = b4.copy()
    n4_kh6, _ = add_san_move(
        g4, b4_main, "Kh6!",
        "The horizontal, distant opposition! (1 point).",
        csl=["Gh6", "Gd6"], nags=[1]
    )

    # Sidelines:
    # 1...Kf7?
    b4_kf7 = b4.copy()
    n4_kf7, _ = add_san_move(g4, b4_kf7, "Kf7?", nags=[2])
    n4_kf7, _ = add_san_move(n4_kf7, b4_kf7, "Kd7")
    n4_kf7, _ = add_san_move(n4_kf7, b4_kf7, "Kg6")
    n4_kf7, _ = add_san_move(n4_kf7, b4_kf7, "Ke6")
    n4_kf7, _ = add_san_move(n4_kf7, b4_kf7, "Kg7")
    n4_kf7, _ = add_san_move(n4_kf7, b4_kf7, "Ke7")
    n4_kf7, _ = add_san_move(n4_kf7, b4_kf7, "Kg6")
    n4_kf7, _ = add_san_move(n4_kf7, b4_kf7, "Kf8")
    n4_kf7, _ = add_san_move(n4_kf7, b4_kf7, "Kh6")
    add_san_move(n4_kf7, b4_kf7, "Kf7", "White wins (+-).")

    # 1...Kg6?
    b4_kg6 = b4.copy()
    n4_kg6, _ = add_san_move(g4, b4_kg6, "Kg6?", nags=[2])
    n4_kg6, _ = add_san_move(n4_kg6, b4_kg6, "Ke6")
    n4_kg6, _ = add_san_move(n4_kg6, b4_kg6, "Kg7")
    add_san_move(n4_kg6, b4_kg6, "Ke7", "White wins (+-).")

    # 1...Kh7?
    b4_kh7 = b4.copy()
    n4_kh7, _ = add_san_move(g4, b4_kh7, "Kh7?", nags=[2])
    n4_kh7, _ = add_san_move(n4_kh7, b4_kh7, "Kd7!")
    n4_kh7, _ = add_san_move(n4_kh7, b4_kh7, "Kh6")
    n4_kh7, _ = add_san_move(n4_kh7, b4_kh7, "Ke8!")
    n4_kh7, _ = add_san_move(n4_kh7, b4_kh7, "Kg7")
    n4_kh7, _ = add_san_move(n4_kh7, b4_kh7, "Ke7")
    n4_kh7, _ = add_san_move(n4_kh7, b4_kh7, "Kg6")
    add_san_move(n4_kh7, b4_kh7, "Kf8", "White wins (+-).")

    # Continue Mainline: 2.Ke7 Kg7! 3.Ke8 Kg8! 4.Kd7 Kh7! =
    n4_ke7, _ = add_san_move(n4_kh6, b4_main, "Ke7")
    n4_kg7, _ = add_san_move(n4_ke7, b4_main, "Kg7!", "Horizontal opposition.", nags=[1])
    n4_ke8, _ = add_san_move(n4_kg7, b4_main, "Ke8")
    n4_kg8, _ = add_san_move(n4_ke8, b4_main, "Kg8!", "Maintaining the opposition.", nags=[1])
    n4_kd7, _ = add_san_move(n4_kg8, b4_main, "Kd7")
    add_san_move(n4_kd7, b4_main, "Kh7!", "Draw! (1/2-1/2)")

    games.append(g4)

    # ----------------------------------------------------
    # Ex 10-5: Theoretical Ending
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "The Opposition - Exercise 05",
            "Site": "Chess Study",
            "Date": "2008.??.??",
            "Round": "10.12",
            "White": "White to move",
            "Black": "Exercise 10-5",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="8/3k4/6p1/5pPp/3K1P1P/8/8/8 w - - 0 1",
        comment=(
            "EXERCISE 10-5 (1 point)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n"
            "Target: Seize the direct vertical opposition."
        )
    )
    b5 = g5.board()

    # Mainline First: 1.Kd5!
    b5_main = b5.copy()
    n5_kd5, _ = add_san_move(
        g5, b5_main, "Kd5!",
        "White takes the opposition! (1 point).",
        csl=["Gd5", "Gd7"], cal=["d4d5"], nags=[1]
    )

    # Sideline 1.Ke5?
    b5_ke5 = b5.copy()
    n5_ke5, _ = add_san_move(g5, b5_ke5, "Ke5?", "Surrenders the opposition.", nags=[2])
    add_san_move(n5_ke5, b5_ke5, "Ke7", "Black takes the opposition and holds the draw (=).")

    # Continue Mainline: 1...Ke7 2.Ke5!
    n5_ke7, _ = add_san_move(n5_kd5, b5_main, "Ke7")
    n5_ke5, _ = add_san_move(
        n5_ke7, b5_main, "Ke5!",
        "Maintaining the opposition! Stepping to c6 would allow Black to seize horizontal opposition and draw.",
        nags=[1]
    )

    # Sideline 2.Kc6?
    b5_kc6 = n5_ke7.board()
    n5_kc6, _ = add_san_move(n5_ke7, b5_kc6, "Kc6?", nags=[2])
    add_san_move(n5_kc6, b5_kc6, "Ke6!", "Black secures horizontal opposition and draws (=).")

    n5_kf7, _ = add_san_move(n5_ke5, b5_main, "Kf7")
    n5_kd6, _ = add_san_move(n5_kf7, b5_main, "Kd6!", "Flanking.", nags=[1])
    n5_kf8, _ = add_san_move(n5_kd6, b5_main, "Kf8")
    n5_ke6, _ = add_san_move(n5_kf8, b5_main, "Ke6")
    n5_kg7, _ = add_san_move(n5_ke6, b5_main, "Kg7")
    n5_ke7, _ = add_san_move(n5_kg7, b5_main, "Ke7")
    n5_kg8, _ = add_san_move(n5_ke7, b5_main, "Kg8")
    n5_kf6, _ = add_san_move(n5_kg8, b5_main, "Kf6")
    n5_kh7, _ = add_san_move(n5_kf6, b5_main, "Kh7")
    add_san_move(n5_kh7, b5_main, "Kf7", "White captures the g6-pawn and wins! (1-0)")

    games.append(g5)

    # ----------------------------------------------------
    # Ex 10-6: Theoretical Ending
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "The Opposition - Exercise 06",
            "Site": "Chess Study",
            "Date": "2008.??.??",
            "Round": "10.13",
            "White": "White to move",
            "Black": "Exercise 10-6",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="8/2K3k1/6p1/5p1p/5P1P/6P1/8/8 w - - 0 1",
        comment=(
            "EXERCISE 10-6 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n"
            "Target: Infiltrate using corresponding squares and outflanking."
        )
    )
    b6 = g6.board()

    # Mainline First: 1.Kc6!
    b6_main = b6.copy()
    n6_kc6, _ = add_san_move(
        g6, b6_main, "Kc6!",
        "The black king has no corresponding square because the g6-pawn obstructs! (1 point).",
        cal=["c7c6"], nags=[1]
    )

    # Sideline 1.Kd6?
    b6_kd6 = b6.copy()
    n6_kd6, _ = add_san_move(g6, b6_kd6, "Kd6?", "Premature advance.", nags=[2])
    n6_kd6, _ = add_san_move(n6_kd6, b6_kd6, "Kf6")
    n6_kd6, _ = add_san_move(n6_kd6, b6_kd6, "Kd7")
    add_san_move(n6_kd6, b6_kd6, "Kf7", "Horizontal opposition draws (=).")

    # Continue Mainline: 1...Kf6 2.Kd6! Kf7 3.Kd7! Kf6 4.Ke8!
    n6_kf6, _ = add_san_move(n6_kc6, b6_main, "Kf6")

    # Sideline 1...Kf7
    b6_kf7 = n6_kc6.board()
    n6_kf7, _ = add_san_move(n6_kc6, b6_kf7, "Kf7")
    add_san_move(n6_kf7, b6_kf7, "Kd7", "White wins (+-).")

    n6_kd6, _ = add_san_move(n6_kf6, b6_main, "Kd6!")
    n6_kf7_2, _ = add_san_move(n6_kd6, b6_main, "Kf7")
    n6_kd7, _ = add_san_move(n6_kf7_2, b6_main, "Kd7!")
    n6_kf6_2, _ = add_san_move(n6_kd7, b6_main, "Kf6")

    # Sideline 3...Kf8
    b6_kf8 = n6_kd7.board()
    n6_kf8, _ = add_san_move(n6_kd7, b6_kf8, "Kf8")
    add_san_move(n6_kf8, b6_kf8, "Ke6", "White wins (+-).")

    n6_ke8, _ = add_san_move(n6_kf6_2, b6_main, "Ke8!", "Flanking after gaining opposition on the 7th rank.", nags=[1])
    n6_kg7, _ = add_san_move(n6_ke8, b6_main, "Kg7")
    n6_ke7, _ = add_san_move(n6_kg7, b6_main, "Ke7")
    n6_kg8, _ = add_san_move(n6_ke7, b6_main, "Kg8")
    n6_kf6, _ = add_san_move(n6_kg8, b6_main, "Kf6")
    n6_kh7, _ = add_san_move(n6_kf6, b6_main, "Kh7")
    n6_kf7, _ = add_san_move(n6_kh7, b6_main, "Kf7")
    n6_kh6, _ = add_san_move(n6_kf7, b6_main, "Kh6")
    n6_kg8, _ = add_san_move(n6_kh6, b6_main, "Kg8!", "1 point! Decisive zugzwang.", nags=[1])
    n6_g5, _ = add_san_move(n6_kg8, b6_main, "g5")
    n6_fxg5, _ = add_san_move(n6_g5, b6_main, "fxg5+")
    n6_kg6, _ = add_san_move(n6_fxg5, b6_main, "Kg6")
    add_san_move(n6_kg6, b6_main, "Kf8", "White queens the g-pawn and wins! (1-0)")

    games.append(g6)

    # ----------------------------------------------------
    # Ex 10-7: Theoretical Ending
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "The Opposition - Exercise 07",
            "Site": "Chess Study",
            "Date": "2008.??.??",
            "Round": "10.14",
            "White": "White to move",
            "Black": "Exercise 10-7",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="8/3k4/4p3/4K3/3P1P2/8/8/8 w - - 0 1",
        comment=(
            "EXERCISE 10-7 (1 point)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n"
            "Target: Find the pawn breakthrough lever."
        )
    )
    b7 = g7.board()

    # Mainline First: 1.d5!
    b7_main = b7.copy()
    n7_d5, _ = add_san_move(
        g7, b7_main, "d5!",
        "Breakthrough pawn lever! (1 point).",
        cal=["d4d5"], nags=[1]
    )

    # Sideline 1.Kf6?
    b7_kf6 = b7.copy()
    n7_kf6, _ = add_san_move(g7, b7_kf6, "Kf6?", "Premature invasion.", nags=[2])
    n7_kf6, _ = add_san_move(n7_kf6, b7_kf6, "Kd6")
    n7_kf6, _ = add_san_move(n7_kf6, b7_kf6, "Kf7")
    add_san_move(n7_kf6, b7_kf6, "Kd7", "Black holds the draw (=).")

    # Continue Mainline: 1...exd5 2.Kxd5! Ke7 3.Ke5 Kf7 4.Kf5! +-
    n7_exd5, _ = add_san_move(n7_d5, b7_main, "exd5")
    n7_kxd5, _ = add_san_move(n7_exd5, b7_main, "Kxd5!", "Opposition.", nags=[1])
    n7_ke7, _ = add_san_move(n7_kxd5, b7_main, "Ke7")
    n7_ke5, _ = add_san_move(n7_ke7, b7_main, "Ke5")
    n7_kf7, _ = add_san_move(n7_ke5, b7_main, "Kf7")
    add_san_move(n7_kf7, b7_main, "Kf5!", "Direct opposition! White wins the f-pawn ending. (1-0)", nags=[1])

    games.append(g7)

    # ----------------------------------------------------
    # Ex 10-8: Theoretical Ending
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "The Opposition - Exercise 08",
            "Site": "Chess Study",
            "Date": "2008.??.??",
            "Round": "10.15",
            "White": "White to move",
            "Black": "Exercise 10-8",
            "Result": "1/2-1/2",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="8/8/5Kpk/5p2/5P2/6P1/8/8 b - - 0 1",
        comment=(
            "EXERCISE 10-8 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "Black to move and draw.\n"
            "Target: Find the precise retreating defense and counter-thrust."
        )
    )
    b8 = g8.board()

    # Mainline First: 1...Kh7!
    b8_main = b8.copy()
    n8_kh7, _ = add_san_move(
        g8, b8_main, "Kh7!",
        "Precision king retreat! (1 point).",
        cal=["h6h7"], nags=[1]
    )

    # Sideline 1...Kh5?
    b8_kh5 = b8.copy()
    n8_kh5, _ = add_san_move(g8, b8_kh5, "Kh5?", "Stepping into White's path.", nags=[2])
    n8_kh5, _ = add_san_move(n8_kh5, b8_kh5, "Kg7")
    n8_kh5, _ = add_san_move(n8_kh5, b8_kh5, "g5")
    n8_kh5, _ = add_san_move(n8_kh5, b8_kh5, "Kf6!")
    n8_kh5, _ = add_san_move(n8_kh5, b8_kh5, "gxf4")
    n8_kh5, _ = add_san_move(n8_kh5, b8_kh5, "gxf4")
    n8_kh5, _ = add_san_move(n8_kh5, b8_kh5, "Kg4")
    add_san_move(n8_kh5, b8_kh5, "Ke5!", "White wins (+-).")

    # Continue Mainline: 2.Kf7 Kh6 3.Kg8 g5! 4.Kf7 gxf4 5.gxf4 Kh7! 6.Kf6 Kg8! 7.Kxf5 Kf7! =
    n8_kf7, _ = add_san_move(n8_kh7, b8_main, "Kf7")
    n8_kh6, _ = add_san_move(n8_kf7, b8_main, "Kh6")
    n8_kg8, _ = add_san_move(n8_kh6, b8_main, "Kg8")
    n8_g5, _ = add_san_move(n8_kg8, b8_main, "g5!", "The counter-breakout!", nags=[1])
    n8_kf7_2, _ = add_san_move(n8_g5, b8_main, "Kf7")
    n8_gxf4, _ = add_san_move(n8_kf7_2, b8_main, "gxf4")
    n8_gxf4_2, _ = add_san_move(n8_gxf4, b8_main, "gxf4")
    n8_kh7_2, _ = add_san_move(n8_gxf4_2, b8_main, "Kh7!")
    n8_kf6, _ = add_san_move(n8_kh7_2, b8_main, "Kf6")
    n8_kg8, _ = add_san_move(n8_kf6, b8_main, "Kg8!")
    n8_kxf5, _ = add_san_move(n8_kg8, b8_main, "Kxf5")
    add_san_move(
        n8_kxf5, b8_main, "Kf7!",
        "1 point! Black secures the opposition and draws! (1/2-1/2)",
        csl=["Gf7", "Gf5"], nags=[1]
    )

    games.append(g8)

    # ----------------------------------------------------
    # Ex 10-9: F. Yates vs. S. Tartakower, Homburg 1927
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "The Opposition - Exercise 09",
            "Site": "Homburg",
            "Date": "1927.??.??",
            "Round": "10.16",
            "White": "F. Yates",
            "Black": "S. Tartakower",
            "Result": "1/2-1/2",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="8/8/8/1p6/1Pk5/1p6/1K6/8 w - - 0 1",
        comment=(
            "EXERCISE 10-9 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and draw.\n"
            "Target: Find the precise tempo waiting manoeuvre that secures opposition."
        )
    )
    b9 = g9.board()

    # Mainline First: 1.Ka3!
    b9_main = b9.copy()
    n9_ka3, _ = add_san_move(
        g9, b9_main, "Ka3!",
        "Flanking king move! (1 point).",
        cal=["b2a3"], nags=[1]
    )

    # Sideline 1.Kb1?
    b9_kb1 = b9.copy()
    n9_kb1, _ = add_san_move(g9, b9_kb1, "Kb1?", "Passive retreat loses.", nags=[2])
    n9_kb1, _ = add_san_move(n9_kb1, b9_kb1, "Kxb4")
    n9_kb1, _ = add_san_move(n9_kb1, b9_kb1, "Kb2")
    n9_kb1, _ = add_san_move(n9_kb1, b9_kb1, "Ka4")
    n9_kb1, _ = add_san_move(n9_kb1, b9_kb1, "Kb1")
    n9_kb1, _ = add_san_move(n9_kb1, b9_kb1, "Ka3")
    n9_kb1, _ = add_san_move(n9_kb1, b9_kb1, "Ka1")
    n9_kb1, _ = add_san_move(n9_kb1, b9_kb1, "b2+")
    n9_kb1, _ = add_san_move(n9_kb1, b9_kb1, "Kb1")
    add_san_move(n9_kb1, b9_kb1, "b4", "Black wins (-+).")

    # Continue Mainline: 1...b2 2.Ka2!
    n9_b2, _ = add_san_move(n9_ka3, b9_main, "b2")

    # Sideline 1...Kc3
    b9_kc3 = n9_ka3.board()
    add_san_move(n9_ka3, b9_kc3, "Kc3", "Stalemate! (=)")

    n9_ka2, _ = add_san_move(
        n9_b2, b9_main, "Ka2!",
        "Waiting move! (1 point). Capturing the pawn immediately would allow Black to take the opposition and win.",
        cal=["a3a2"], nags=[1]
    )

    # Sideline 2.Kxb2?
    b9_kxb2 = n9_b2.board()
    n9_kxb2, _ = add_san_move(n9_b2, b9_kxb2, "Kxb2?", nags=[2])
    add_san_move(n9_kxb2, b9_kxb2, "Kxb4", "Black gains the opposition and wins (-+).")

    n9_b1q, _ = add_san_move(n9_ka2, b9_main, "b1=Q+")
    n9_kxb1, _ = add_san_move(n9_b1q, b9_main, "Kxb1")
    n9_kxb4, _ = add_san_move(n9_kxb1, b9_main, "Kxb4")
    add_san_move(
        n9_kxb4, b9_main, "Kb2!",
        "Opposition draws! Draw agreed! (1/2-1/2)",
        csl=["Gb2", "Gb4"], nags=[1]
    )

    games.append(g9)

    # ----------------------------------------------------
    # Ex 10-10: J. Ban 1949
    # ----------------------------------------------------
    g10 = create_game(
        headers={
            "Event": "The Opposition - Exercise 10",
            "Site": "Chess Study",
            "Date": "1949.??.??",
            "Round": "10.17",
            "White": "White to move",
            "Black": "Exercise 10-10",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="5k2/8/3P4/8/6K1/8/8/8 w - - 0 1",
        comment=(
            "EXERCISE 10-10 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n"
            "Target: Recognize that opposition is not universal, but a case of corresponding squares."
        )
    )
    b10 = g10.board()

    # Mainline First: 1.Kf5!
    b10_main = b10.copy()
    n10_kf5, _ = add_san_move(
        g10, b10_main, "Kf5!",
        "White must advance to the 5th rank! (1 point).",
        cal=["g4f5"], nags=[1]
    )

    # Sideline 1.Kf4?
    b10_kf4 = b10.copy()
    n10_kf4, _ = add_san_move(g10, b10_kf4, "Kf4?", "Taking distant opposition makes no sense here.", nags=[2])
    n10_kf4, _ = add_san_move(n10_kf4, b10_kf4, "Ke8")
    n10_kf4, _ = add_san_move(n10_kf4, b10_kf4, "Ke5")
    add_san_move(n10_kf4, b10_kf4, "Kd7", "Black gets in front of the pawn and draws (=).")

    # Continue Mainline: 1...Kf7 2.Ke5! Kf8 3.Kf6! Ke8 4.Ke6 Kd8 5.d7! +-
    n10_kf7, _ = add_san_move(n10_kf5, b10_main, "Kf7")
    n10_ke5, _ = add_san_move(n10_kf7, b10_main, "Ke5!")

    # Sideline 2...Ke8
    b10_ke8 = n10_ke5.board()
    n10_ke8, _ = add_san_move(n10_ke5, b10_ke8, "Ke8")
    n10_ke8, _ = add_san_move(n10_ke8, b10_ke8, "Ke6")
    n10_ke8, _ = add_san_move(n10_ke8, b10_ke8, "Kd8")
    add_san_move(n10_ke8, b10_ke8, "d7", "White wins (+-).")

    n10_kf8, _ = add_san_move(n10_ke5, b10_main, "Kf8")
    n10_kf6, _ = add_san_move(n10_kf8, b10_main, "Kf6!")
    n10_ke8_2, _ = add_san_move(n10_kf6, b10_main, "Ke8")
    n10_ke6, _ = add_san_move(n10_ke8_2, b10_main, "Ke6")
    n10_kd8, _ = add_san_move(n10_ke6, b10_main, "Kd8")
    add_san_move(
        n10_kd8, b10_main, "d7!",
        "1 point! Black is in zugzwang and must step aside. (1-0)",
        nags=[1]
    )

    games.append(g10)

    # ----------------------------------------------------
    # Ex 10-11: H. Cohn 1927
    # ----------------------------------------------------
    g11 = create_game(
        headers={
            "Event": "The Opposition - Exercise 11",
            "Site": "Chess Study",
            "Date": "1927.??.??",
            "Round": "10.18",
            "White": "White to move",
            "Black": "Exercise 10-11",
            "Result": "1/2-1/2",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★★★",
            "Points": "4"
        },
        fen="8/8/8/3p2k1/6q1/3R4/8/7K w - - 0 1",
        comment=(
            "EXERCISE 10-11 (4 points)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and draw.\n"
            "Target: The ending of rook against queen is lost, but White can fight for stalemate and opposition."
        )
    )
    b11 = g11.board()

    # Mainline First: 1.Rg3!!
    b11_main = b11.copy()
    n11_rg3, _ = add_san_move(
        g11, b11_main, "Rg3!!",
        "The only chance to save the game! Stunning rook pin and stalemate offer! (2 points).",
        cal=["d3g3"], nags=[3]
    )

    # Sidelines off 1.Rg3!!:
    # 1...Qxg3 stalemate
    b11_qxg3 = n11_rg3.board()
    add_san_move(n11_rg3, b11_qxg3, "Qxg3", "Stalemate! (=)")

    # 1...Kf4
    b11_kf4 = n11_rg3.board()
    n11_kf4, _ = add_san_move(n11_rg3, b11_kf4, "Kf4")
    n11_kf4, _ = add_san_move(n11_kf4, b11_kf4, "Rxg4+")
    n11_kf4, _ = add_san_move(n11_kf4, b11_kf4, "Kxg4")
    n11_kf4, _ = add_san_move(n11_kf4, b11_kf4, "Kg2!", "White keeps the opposition.")
    n11_kf4, _ = add_san_move(n11_kf4, b11_kf4, "Kf4")
    n11_kf4, _ = add_san_move(n11_kf4, b11_kf4, "Kf2")
    n11_kf4, _ = add_san_move(n11_kf4, b11_kf4, "Ke4")
    n11_kf4, _ = add_san_move(n11_kf4, b11_kf4, "Ke2")
    n11_kf4, _ = add_san_move(n11_kf4, b11_kf4, "Kd4")
    add_san_move(n11_kf4, b11_kf4, "Kd2", "Opposition draws (=).")

    # Continue Mainline: 1...d4 2.Kg2!
    n11_d4, _ = add_san_move(n11_rg3, b11_main, "d4")
    n11_kg2, _ = add_san_move(
        n11_d4, b11_main, "Kg2!",
        "Quiet king move maintaining stalemate defense! (1 point).",
        cal=["h1g2"], nags=[1]
    )

    # Sideline 2.Rxg4+?
    b11_rxg4 = n11_d4.board()
    n_rxg4, _ = add_san_move(n11_d4, b11_rxg4, "Rxg4+?", nags=[2])
    n_rxg4, _ = add_san_move(n_rxg4, b11_rxg4, "Kxg4")
    n_rxg4, _ = add_san_move(n_rxg4, b11_rxg4, "Kg2")
    n_rxg4, _ = add_san_move(n_rxg4, b11_rxg4, "d3")
    n_rxg4, _ = add_san_move(n_rxg4, b11_rxg4, "Kf2")
    n_rxg4, _ = add_san_move(n_rxg4, b11_rxg4, "Kf4")
    n_rxg4, _ = add_san_move(n_rxg4, b11_rxg4, "Kf1")
    n_rxg4, _ = add_san_move(n_rxg4, b11_rxg4, "Kf3!")
    n_rxg4, _ = add_san_move(n_rxg4, b11_rxg4, "Ke1")
    n_rxg4, _ = add_san_move(n_rxg4, b11_rxg4, "Ke3")
    n_rxg4, _ = add_san_move(n_rxg4, b11_rxg4, "Kd1")
    add_san_move(n_rxg4, b11_rxg4, "d2", "Black wins (-+).")

    # Continue Mainline: 2...d3 3.Kf1!!
    n11_d3, _ = add_san_move(n11_kg2, b11_main, "d3")
    n11_kf1, _ = add_san_move(
        n11_d3, b11_main, "Kf1!!",
        "The second quiet retreat! White retains the stalemate net! (1 point).",
        cal=["g2f1"], nags=[3]
    )

    # Sidelines off 3.Kf1!!:
    # 3...d2
    b11_d2 = n11_kf1.board()
    n_d2, _ = add_san_move(n11_kf1, b11_d2, "d2")
    n_d2, _ = add_san_move(n_d2, b11_d2, "Rxg4+")
    n_d2, _ = add_san_move(n_d2, b11_d2, "Kxg4")
    add_san_move(n_d2, b11_d2, "Ke2", "White catches the pawn and draws (=).")

    # 3...Kf4
    b11_kf4_2 = n11_kf1.board()
    n_kf4_2, _ = add_san_move(n11_kf1, b11_kf4_2, "Kf4")
    n_kf4_2, _ = add_san_move(n_kf4_2, b11_kf4_2, "Rxg4+")
    n_kf4_2, _ = add_san_move(n_kf4_2, b11_kf4_2, "Kxg4")
    add_san_move(n_kf4_2, b11_kf4_2, "Ke1!", "Draw (=).")

    # Mainline conclusion: 3...Qxg3 stalemate!
    add_san_move(n11_kf1, b11_main, "Qxg3", "Stalemate! Draw agreed! (1/2-1/2)")

    games.append(g11)

    # ----------------------------------------------------
    # Ex 10-12: C. Salvioli 1887
    # ----------------------------------------------------
    g12 = create_game(
        headers={
            "Event": "The Opposition - Exercise 12",
            "Site": "Chess Study",
            "Date": "1887.??.??",
            "Round": "10.19",
            "White": "White to move",
            "Black": "Exercise 10-12",
            "Result": "1/2-1/2",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="8/k1K5/p7/8/1P6/8/8/8 b - - 0 1",
        comment=(
            "EXERCISE 10-12 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "Black to move and draw.\n"
            "Target: Find the only king retreat that maintains drawing opposition.\n\n"
            "Scoring Guide:\n"
            "Maximum score: 26 points.\n"
            "22-26 points: Excellent.\n"
            "18-21 points: Good.\n"
            "12-17 points: Pass mark.\n"
            "If you scored less than 12 points, review the theory and retry the exercises."
        )
    )
    b12 = g12.board()

    # Mainline First: 1...Ka8!
    b12_main = b12.copy()
    n12_ka8, _ = add_san_move(
        g12, b12_main, "Ka8!",
        "Only retreat holds! (1 point).",
        cal=["a7a8"], nags=[1]
    )

    # Sideline 1...a5?
    b12_a5 = b12.copy()
    n12_a5, _ = add_san_move(g12, b12_a5, "a5?", "Blunder allowing White to queen with checkmate.", nags=[4])
    n12_a5, _ = add_san_move(n12_a5, b12_a5, "b5")
    n12_a5, _ = add_san_move(n12_a5, b12_a5, "a4")
    n12_a5, _ = add_san_move(n12_a5, b12_a5, "b6+")
    n12_a5, _ = add_san_move(n12_a5, b12_a5, "Ka6")
    n12_a5, _ = add_san_move(n12_a5, b12_a5, "b7")
    n12_a5, _ = add_san_move(n12_a5, b12_a5, "a3")
    n12_a5, _ = add_san_move(n12_a5, b12_a5, "b8=Q")
    n12_a5, _ = add_san_move(n12_a5, b12_a5, "a2")
    add_san_move(n12_a5, b12_a5, "Qb6#", "Checkmate.")

    # Continue Mainline: 2.Kb6 a5! 3.Kxa5 Ka7! 4.Kb5 Kb7! =
    n12_kb6, _ = add_san_move(n12_ka8, b12_main, "Kb6")

    # Sideline 2...Kb8?
    b12_kb8 = n12_kb6.board()
    n12_kb8, _ = add_san_move(n12_kb6, b12_kb8, "Kb8?", nags=[2])
    add_san_move(n12_kb8, b12_kb8, "Kxa6", "White occupies the key square for the b-pawn and wins (+-).")

    n12_a5_main, _ = add_san_move(n12_kb6, b12_main, "a5!", "Sacrifice to reach the drawing opposition fortress.")

    # Sidelines off 3.Kxa5:
    # 3.bxa5
    b12_bxa5 = n12_a5_main.board()
    n12_bxa5, _ = add_san_move(n12_a5_main, b12_bxa5, "bxa5")
    add_san_move(n12_bxa5, b12_bxa5, "Kb8", "Draw (=).")

    # 3.b5
    b12_b5 = n12_a5_main.board()
    n12_b5, _ = add_san_move(n12_a5_main, b12_b5, "b5")
    n12_b5, _ = add_san_move(n12_b5, b12_b5, "Kb8!")
    n12_b5, _ = add_san_move(n12_b5, b12_b5, "Kxa5")
    add_san_move(n12_b5, b12_b5, "Kb7", "Draw (=).")

    n12_kxa5, _ = add_san_move(n12_a5_main, b12_main, "Kxa5")
    n12_ka7, _ = add_san_move(n12_kxa5, b12_main, "Ka7!", "Seizing the opposition!")
    n12_kb5, _ = add_san_move(n12_ka7, b12_main, "Kb5")
    add_san_move(
        n12_kb5, b12_main, "Kb7!",
        "Maintaining the opposition! Draw agreed! (1 point). (1/2-1/2)",
        csl=["Gb7", "Gb5"], nags=[1]
    )

    games.append(g12)

    return games


def get_all_ch10_games():
    theory = build_ch10_theory()
    book = build_ch10_book_exercises()
    lichess = process_lichess_exercises(
        "chapters/yusupov_fundamentals_1/Chapter10_The_opposition/lichess_exercises.json",
        10,
        "The Opposition"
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
    theory, book_ex, lic_ex = get_all_ch10_games()
    all_games = theory + book_ex + lic_ex

    print(f"Chapter 10: {len(theory)} Theory + {len(book_ex)} Book + {len(lic_ex)} Lichess = {len(all_games)} Total")
    assert len(theory) == 7, f"Expected 7 theory, got {len(theory)}"
    assert len(book_ex) == 12, f"Expected 12 book, got {len(book_ex)}"
    assert len(lic_ex) == 24, f"Expected 24 lichess, got {len(lic_ex)}"
    assert len(all_games) == 43, f"Expected 43 total, got {len(all_games)}"

    # 1. Master Chapter PGN in chapters/
    write_pgn_file("chapters/yusupov_fundamentals_1/Chapter10_The_opposition/Chapter10_The_opposition.pgn", all_games)

    # 2. Database Chapter PGN
    write_pgn_file("PGN Database/yusupov_fundamentals_1/Chapter10_The_opposition.pgn", all_games)

    # 3. Submodule: Theory
    write_pgn_file("PGN Database/yusupov_fundamentals_1/modules/Chapter10_Theory.pgn", theory)

    # 4. Submodule: Book Exercises
    write_pgn_file("PGN Database/yusupov_fundamentals_1/modules/Chapter10_Book_Exercises.pgn", book_ex)

    # 5. Submodule: Lichess Exercises
    write_pgn_file("PGN Database/yusupov_fundamentals_1/modules/Chapter10_Lichess_Exercises.pgn", lic_ex)

    print("ALL CHAPTER 10 PGN FILES SYNCHRONIZED SUCCESSFULLY!")
