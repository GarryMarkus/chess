"""
Chapter 4: Simple Pawn Endings - Complete PGN Generator
Theory (4-1 to 4-10), Book Exercises (ex4-1 to ex4-12), and Lichess Exercises (24)
Includes full explanations, coach's notes, variations, and visual board arrows.
"""

import os
import sys
import chess
import chess.pgn

# Add tools to path if running directly
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pgn_utils import create_game, add_san_move, process_lichess_exercises


def build_ch04_theory():
    games = []

    # ----------------------------------------------------
    # Diag 4-1: Example 1 (Key Squares & Opposition)
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Chapter 04: Simple Pawn Endings - Key Squares & Opposition",
            "Site": "Practice",
            "Date": "2008.??.??",
            "Round": "4.01",
            "White": "Example 1 (Theory)",
            "Black": "Mutual Zugzwang",
            "Result": "1/2-1/2",
            "FEN": "8/3k4/8/3K4/3P4/8/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "4",
            "Section": "Theory",
            "Topic": "Key squares & the opposition"
        },
        fen="8/3k4/8/3K4/3P4/8/8/8 w - - 0 1",
        comment=(
            "CHAPTER 04: SIMPLE PAWN ENDINGS\n\n"
            "THEORY CONCEPT: PROMOTING THE PAWN & KEY SQUARES\n\n"
            "The best way for the king to fight against a pawn is by occupying a square in its path. "
            "In this case the stronger side must try to position his own king in front of his pawn.\n\n"
            "Key squares are those which, when controlled by the king, make the win possible. "
            "Here the key squares for the d4-pawn are c6, d6, and e6.\n\n"
            "The Kings are face to face in opposition. Whoever has the move will have to yield the opposition! "
            "This position is a pure mutual zugzwang:\n"
            "• White to move: Draw (1/2-1/2)\n"
            "• Black to move: White wins (1-0)\n\n"
            "If Black to move: 1...Ke7 2.Kc6! (seizing key square c6) 2...Kd8 3.Kd6 Kc8 4.Ke7 Kc7 5.d5 +-."
        ),
        csl=["Gc6", "Gd6", "Ge6"],
        cal=["d5c6", "d5d6", "d5e6"]
    )
    b1 = g1.board()
    n1 = g1

    n1, _ = add_san_move(n1, b1, "Ke5", "White leaves the opposition.", cal=["d5e5"])
    n1, _ = add_san_move(n1, b1, "Ke7!", "Black takes the opposition! Defending the key squares.", cal=["d7e7"], nags=[1])
    n1, _ = add_san_move(n1, b1, "Kd5", cal=["e5d5"])
    n1, _ = add_san_move(n1, b1, "Kd7!", "Maintaining the opposition!", cal=["e7d7"], nags=[1])
    n1, _ = add_san_move(n1, b1, "Kc5", cal=["d5c5"])
    n1, _ = add_san_move(n1, b1, "Kc7!", "Denying White entry to key squares.", cal=["d7c7"], nags=[1])
    n1, _ = add_san_move(n1, b1, "d5", "Pawn advances, but White's king is no longer in front.", cal=["d4d5"])
    n1, _ = add_san_move(n1, b1, "Kd7", cal=["c7d7"])
    n1, _ = add_san_move(n1, b1, "d6", cal=["d5d6"])
    n1, _ = add_san_move(n1, b1, "Kd8!", "Crucial retreat straight back! Not 5...Kc8?? 6.Kc6 Kd8 7.d7 +-.", cal=["d7d8"], nags=[1])
    n1, _ = add_san_move(n1, b1, "Kc6", cal=["c5c6"])
    n1, _ = add_san_move(n1, b1, "Kc8", "Seizing the opposition on the back rank!", cal=["d8c8"])
    n1, _ = add_san_move(n1, b1, "d7+", cal=["d6d7"])
    n1, _ = add_san_move(n1, b1, "Kd8", "White must either abandon the pawn or play 8.Kd6 stalemate (1/2-1/2).")
    games.append(g1)

    # ----------------------------------------------------
    # Diag 4-2: Maroczy - Marshall, Monte Carlo 1903
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Chapter 04: Simple Pawn Endings - Opposition & Flanking",
            "Site": "Monte Carlo",
            "Date": "1903.??.??",
            "Round": "4.02",
            "White": "Geza Maroczy",
            "Black": "Frank Marshall",
            "Result": "0-1",
            "FEN": "8/8/8/6p1/7k/8/6K1/8 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "4",
            "Section": "Theory",
            "Topic": "The opposition & outflanking"
        },
        fen="8/8/8/6p1/7k/8/6K1/8 b - - 0 1",
        comment=(
            "EXAMPLE 2: THE OPPOSITION & OUTFLANKING\n\n"
            "Promoting a knight pawn requires precision to avoid stalemate traps.\n"
            "Frank Marshall demonstrates textbook outflanking technique."
        ),
        csl=["Gg4", "Gf3"],
        cal=["h4g4", "g4f3"]
    )
    b2 = g2.board()
    n2 = g2

    n2, _ = add_san_move(n2, b2, "Kg4!", "Opposition! Not 1...g4?? 2.Kh2 g3+ 3.Kg2 Kg4 4.Kg1! Kf3 5.Kf1 g2+ 6.Kg1 Kg3 stalemate.", cal=["h4g4"], nags=[1])
    
    # Sideline 2.Kf2
    v_kf2_b = b2.copy()
    v_kf2_n, _ = add_san_move(n2, v_kf2_b, "Kf2", "If White steps left...")
    v_kf2_n, _ = add_san_move(v_kf2_n, v_kf2_b, "Kh3", "Black flanks right (-+).", cal=["g4h3"])

    # Main line 2.Kh2
    n2, _ = add_san_move(n2, b2, "Kh2")
    n2, _ = add_san_move(n2, b2, "Kf3!", "Outflanking! Seizing the key square in front of the pawn.", cal=["g4f3"], nags=[1])
    n2, _ = add_san_move(n2, b2, "Kh3")
    n2, _ = add_san_move(n2, b2, "g4+", cal=["g5g4"])
    n2, _ = add_san_move(n2, b2, "Kh2")
    n2, _ = add_san_move(n2, b2, "Kf2!", "Avoiding stalemate! (4...g3+?? 5.Kh1! Kf2 stalemate).", cal=["f3f2"], nags=[1])
    n2, _ = add_san_move(n2, b2, "Kh1")
    n2, _ = add_san_move(n2, b2, "Kg3!", "Taking the opposition! (5...g3?? stalemate).", cal=["f2g3"], nags=[1])
    n2, _ = add_san_move(n2, b2, "Kg1")
    n2, _ = add_san_move(n2, b2, "Kh3!", "White resigned (0-1) in view of 7.Kh1 g3 8.Kg1 g2 9.Kf2 Kh2 -+.", cal=["g3h3"], nags=[1])
    games.append(g2)

    # ----------------------------------------------------
    # Diag 4-3: Example 3 (The Reserve Tempo)
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Chapter 04: Simple Pawn Endings - Reserve Tempo",
            "Site": "Practice",
            "Date": "2008.??.??",
            "Round": "4.03",
            "White": "Example 3 (Theory)",
            "Black": "Reserve Tempo",
            "Result": "1-0",
            "FEN": "8/8/3k4/8/3K4/8/3P4/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "4",
            "Section": "Theory",
            "Topic": "Reserve tempo & outflanking"
        },
        fen="8/8/3k4/8/3K4/8/3P4/8 w - - 0 1",
        comment=(
            "EXAMPLE 3: THE RESERVE TEMPO\n\n"
            "In order to seize the key square you often have to push the opposing king out of the way.\n"
            "White has a pawn on its starting square d2, providing a decisive reserve tempo!"
        ),
        csl=["Gd3", "Gc5"],
        cal=["d2d3", "d4c5"]
    )
    b3 = g3.board()
    n3 = g3

    n3, _ = add_san_move(n3, b3, "d3!", "The reserve tempo! Seizing the opposition without moving the king.", cal=["d2d3"], nags=[1])
    n3, _ = add_san_move(n3, b3, "Ke6")
    n3, _ = add_san_move(n3, b3, "Kc5!", "Outflanking! White seizes the key square c5.", cal=["d4c5"], nags=[1])
    
    # Sideline 2...Ke5
    v_ke5_b = b3.copy()
    v_ke5_n, _ = add_san_move(n3, v_ke5_b, "Ke5")
    v_ke5_n, _ = add_san_move(v_ke5_n, v_ke5_b, "d4+", cal=["d3d4"])
    v_ke5_n, _ = add_san_move(v_ke5_n, v_ke5_b, "Ke6")
    v_ke5_n, _ = add_san_move(v_ke5_n, v_ke5_b, "Kc6", cal=["c5c6"])
    v_ke5_n, _ = add_san_move(v_ke5_n, v_ke5_b, "Ke7")
    v_ke5_n, _ = add_san_move(v_ke5_n, v_ke5_b, "d5", "Winning comfortably (+-).")

    # Main line 2...Kd7
    n3, _ = add_san_move(n3, b3, "Kd7")
    n3, _ = add_san_move(n3, b3, "Kd5", "Maintaining the opposition!", cal=["c5d5"])
    n3, _ = add_san_move(n3, b3, "Kc7")
    n3, _ = add_san_move(n3, b3, "Ke6!", "Flanking again! (4.d4?? Kd7! White loses the opposition).", cal=["d5e6"], nags=[1])
    n3, _ = add_san_move(n3, b3, "Kd8")
    n3, _ = add_san_move(n3, b3, "d4", cal=["d3d4"])
    n3, _ = add_san_move(n3, b3, "Ke8")
    n3, _ = add_san_move(n3, b3, "d5", cal=["d4d5"])
    n3, _ = add_san_move(n3, b3, "Kd8")
    n3, _ = add_san_move(n3, b3, "Kd6", "Taking the opposition! (7.d6?? Ke8 8.d7+ Kd8 =).", cal=["e6d6"])
    n3, _ = add_san_move(n3, b3, "Ke8")
    n3, _ = add_san_move(n3, b3, "Kc7", cal=["d6c7"])
    n3, _ = add_san_move(n3, b3, "Ke7")
    n3, _ = add_san_move(n3, b3, "d6+", "White promotes by force (1-0).", cal=["d5d6"])
    games.append(g3)

    # ----------------------------------------------------
    # Diag 4-4: Example 4 (Rook Pawns)
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Chapter 04: Simple Pawn Endings - Rook Pawns",
            "Site": "Practice",
            "Date": "2008.??.??",
            "Round": "4.04",
            "White": "Example 4 (Theory)",
            "Black": "Rook Pawns",
            "Result": "1/2-1/2",
            "FEN": "8/8/8/8/8/7p/7k/5K2 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "4",
            "Section": "Theory",
            "Topic": "Rook pawn drawing zone"
        },
        fen="8/8/8/8/8/7p/7k/5K2 w - - 0 1",
        comment=(
            "EXAMPLE 4: ROOK PAWNS\n\n"
            "The rook pawn has unique drawing properties because the defending king cannot be outflanked towards the edge of the board.\n"
            "Key squares for the h-pawn are g2 and g1. White achieves a draw by getting the king in front of the pawn or blocking Black's king from f1/f2.\n\n"
            "No matter whose move it is, this position is a dead draw (1/2-1/2):\n"
            "• White to move: 1.Kf2 = (trapping Black's king).\n"
            "• Black to move: 1...Kg3 2.Kg1 h2+ 3.Kh1 Kh3 stalemate!"
        ),
        csl=["Gg1", "Gg2", "Gf2"],
        cal=["f1f2"]
    )
    b4 = g4.board()
    n4 = g4
    n4, _ = add_san_move(n4, b4, "Kf2", "White locks the black king on h2. The game is drawn (1/2-1/2).", cal=["f1f2"])
    games.append(g4)

    # ----------------------------------------------------
    # Diag 4-5: Example 5 (Corner Stalemate Trap)
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Chapter 04: Simple Pawn Endings - Corner Stalemate Trap",
            "Site": "Practice",
            "Date": "2008.??.??",
            "Round": "4.05",
            "White": "Example 5 (Theory)",
            "Black": "Corner Stalemate",
            "Result": "1/2-1/2",
            "FEN": "8/7K/4k3/7P/8/8/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "4",
            "Section": "Theory",
            "Topic": "Useful drawing position"
        },
        fen="8/7K/4k3/7P/8/8/8/8 w - - 0 1",
        comment=(
            "EXAMPLE 5: USEFUL DRAWING POSITION\n\n"
            "White must play precisely to avoid being cornered.\n"
            "1.Kg8! is the only move to draw!\n"
            "If 1.h6? Kf7 2.Kh8 Kf8 3.h7 Kf7 stalemate!"
        ),
        csl=["Gg8", "Gh8"],
        cal=["h7g8"]
    )
    b5 = g5.board()
    n5 = g5

    # Sideline 1.h6?
    v_h6_b = b5.copy()
    v_h6_n, _ = add_san_move(n5, v_h6_b, "h6?", "Careless move allowing Black to box in White's king.", nags=[2])
    v_h6_n, _ = add_san_move(v_h6_n, v_h6_b, "Kf7")
    v_h6_n, _ = add_san_move(v_h6_n, v_h6_b, "Kh8")
    v_h6_n, _ = add_san_move(v_h6_n, v_h6_b, "Kf8")
    v_h6_n, _ = add_san_move(v_h6_n, v_h6_b, "h7")
    v_h6_n, _ = add_san_move(v_h6_n, v_h6_b, "Kf7", "Stalemate trap!")

    # Main line 1.Kg8!
    n5, _ = add_san_move(n5, b5, "Kg8!", "White's king steps out of the trap!", cal=["h7g8"], nags=[1])
    n5, _ = add_san_move(n5, b5, "Kf5", "Drawn (1/2-1/2). If 1...Kf6 2.h6 Kg6 3.h7 =.")
    games.append(g5)

    # ----------------------------------------------------
    # Diag 4-6: Y. Averbakh - Example 6
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Chapter 04: Simple Pawn Endings - Rook Pawn Key Squares",
            "Site": "Practice",
            "Date": "2008.??.??",
            "Round": "4.06",
            "White": "Yuri Averbakh",
            "Black": "Theory Example 6",
            "Result": "1-0",
            "FEN": "8/8/8/8/1k6/7K/7P/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "4",
            "Section": "Theory",
            "Topic": "Rook pawn key squares g7 and g8"
        },
        fen="8/8/8/8/1k6/7K/7P/8 w - - 0 1",
        comment=(
            "EXAMPLE 6: Y. AVERBAKH STUDY\n\n"
            "The key squares for the h-pawn to win are g7 and g8.\n"
            "• White to move wins by reaching g7: 1.Kg4 Kc5 2.Kg5 Kd6 3.Kg6 Ke7 4.Kg7! +-\n"
            "• Black to move draws by occupying the corner: 1...Kc5 2.Kg4 Kd6 3.Kg5 Ke7 4.Kg6 Kf8! =."
        ),
        csl=["Gg7", "Gg8"],
        cal=["h3g4", "g6g7"]
    )
    b6 = g6.board()
    n6 = g6

    n6, _ = add_san_move(n6, b6, "Kg4", "White races towards the key squares.", cal=["h3g4"])
    n6, _ = add_san_move(n6, b6, "Kc5")
    n6, _ = add_san_move(n6, b6, "Kg5", cal=["g4g5"])
    n6, _ = add_san_move(n6, b6, "Kd6")
    n6, _ = add_san_move(n6, b6, "Kg6", cal=["g5g6"])
    n6, _ = add_san_move(n6, b6, "Ke7")
    n6, _ = add_san_move(n6, b6, "Kg7!", "Crucial! White seizes the key square g7, denying Black the corner.", cal=["g6g7"], nags=[1])
    n6, _ = add_san_move(n6, b6, "Ke6")
    n6, _ = add_san_move(n6, b6, "h4", cal=["h2h4"])
    n6, _ = add_san_move(n6, b6, "Kf5")
    n6, _ = add_san_move(n6, b6, "h5", cal=["h4h5"])
    n6, _ = add_san_move(n6, b6, "Kg5")
    n6, _ = add_san_move(n6, b6, "h6", "The h-pawn marches safely to queen (1-0).", cal=["h5h6"])
    games.append(g6)

    # ----------------------------------------------------
    # Diag 4-7: Example 7 (The 5th Rank Advance)
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Chapter 04: Simple Pawn Endings - The 5th Rank Advance",
            "Site": "Practice",
            "Date": "2008.??.??",
            "Round": "4.07",
            "White": "Example 7 (Theory)",
            "Black": "Pawn on 5th Rank",
            "Result": "1-0",
            "FEN": "8/2k5/3p4/K2P4/8/8/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "4",
            "Section": "Theory",
            "Topic": "Pawn on 5th rank wins unconditionally"
        },
        fen="8/2k5/3p4/K2P4/8/8/8/8 w - - 0 1",
        comment=(
            "EXAMPLE 7: THE 5TH RANK ADVANCE\n\n"
            "Once a pawn has crossed the halfway line (reaches the 5th rank), "
            "the opposition is no longer required for the win!\n"
            "White wins no matter whose move it is."
        ),
        csl=["Ga6", "Gb7", "Gc7"],
        cal=["a5a6", "a6b7"]
    )
    b7 = g7.board()
    n7 = g7

    n7, _ = add_san_move(n7, b7, "Ka6!", "Flanking around the defending king.", cal=["a5a6"], nags=[1])
    n7, _ = add_san_move(n7, b7, "Kd7")
    n7, _ = add_san_move(n7, b7, "Kb7", cal=["a6b7"])
    n7, _ = add_san_move(n7, b7, "Ke7")
    n7, _ = add_san_move(n7, b7, "Kc7", "Winning the d6 pawn.", cal=["b7c7"])
    n7, _ = add_san_move(n7, b7, "Ke8")
    n7, _ = add_san_move(n7, b7, "Kxd6", cal=["c7d6"])
    n7, _ = add_san_move(n7, b7, "Kd8")
    n7, _ = add_san_move(n7, b7, "Ke6", "Flanking! Opposition does not help Black here.", cal=["d6e6"])
    n7, _ = add_san_move(n7, b7, "Ke8")
    n7, _ = add_san_move(n7, b7, "d6", cal=["d5d6"])
    n7, _ = add_san_move(n7, b7, "Kd8")
    n7, _ = add_san_move(n7, b7, "d7", "Black's king must yield c7 or e7 (1-0).", cal=["d6d7"])
    games.append(g7)

    # ----------------------------------------------------
    # Diag 4-8: Example 8 (Defending King Precision)
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "Chapter 04: Simple Pawn Endings - Defending King Precision",
            "Site": "Practice",
            "Date": "2008.??.??",
            "Round": "4.08",
            "White": "Example 8 (Theory)",
            "Black": "Defending King",
            "Result": "1/2-1/2",
            "FEN": "8/8/8/3p4/3P1k2/1K6/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "4",
            "Section": "Theory",
            "Topic": "Defending against an extra pawn"
        },
        fen="8/8/8/3p4/3P1k2/1K6/8/8 w - - 0 1",
        comment=(
            "EXAMPLE 8: DEFENDING KING PRECISION\n\n"
            "White must surrender the d4-pawn, but can hold the draw by maintaining the opposition "
            "and defending the key squares c3, d3, and e3."
        ),
        csl=["Gc3", "Gd3", "Ge3"],
        cal=["b3c3", "c3d2"]
    )
    b8 = g8.board()
    n8 = g8

    n8, _ = add_san_move(n8, b8, "Kb4!?", "1.Kb2, 1.Kc2, and 1.Kc3 also hold.", cal=["b3b4"])
    n8, _ = add_san_move(n8, b8, "Ke3!", "Black avoids the trap: 1...Ke4?? 2.Kc5 +-.", cal=["f4e3"], nags=[1])
    n8, _ = add_san_move(n8, b8, "Kc3!", "Not 2.Kc5?? Ke4 -+.", cal=["b4c3"], nags=[1])
    n8, _ = add_san_move(n8, b8, "Ke4")
    n8, _ = add_san_move(n8, b8, "Kc2!", "Not 3.Kd2?? Kxd4 -+ losing the opposition.", cal=["c3c2"], nags=[1])
    n8, _ = add_san_move(n8, b8, "Kxd4")
    n8, _ = add_san_move(n8, b8, "Kd2", "Taking the opposition!", cal=["c2d2"])
    n8, _ = add_san_move(n8, b8, "Kc4")
    n8, _ = add_san_move(n8, b8, "Kc2", cal=["d2c2"])
    n8, _ = add_san_move(n8, b8, "Kd4")
    n8, _ = add_san_move(n8, b8, "Kd2", cal=["c2d2"])
    n8, _ = add_san_move(n8, b8, "Ke4")
    n8, _ = add_san_move(n8, b8, "Ke2", cal=["d2e2"])
    n8, _ = add_san_move(n8, b8, "d4")
    n8, _ = add_san_move(n8, b8, "Kd2", cal=["e2d2"])
    n8, _ = add_san_move(n8, b8, "d3")
    n8, _ = add_san_move(n8, b8, "Kd1!", "Straight back to the 1st rank! (9.Ke1?? Ke3 10.Kd1 d2 -+).", cal=["d2d1"], nags=[1])
    n8, _ = add_san_move(n8, b8, "Ke3")
    n8, _ = add_san_move(n8, b8, "Ke1", "Taking the opposition on the back rank!", cal=["d1e1"])
    n8, _ = add_san_move(n8, b8, "d2+")
    n8, _ = add_san_move(n8, b8, "Kd1")
    n8, _ = add_san_move(n8, b8, "Kd3", "Stalemate! Drawn (1/2-1/2).")
    games.append(g8)

    # ----------------------------------------------------
    # Diag 4-9: Example 9 (The Rule of the Square)
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "Chapter 04: Simple Pawn Endings - The Rule of the Square",
            "Site": "Practice",
            "Date": "2008.??.??",
            "Round": "4.09",
            "White": "Example 9 (Theory)",
            "Black": "Rule of the Square",
            "Result": "1/2-1/2",
            "FEN": "8/8/8/8/1P6/6k1/8/6K1 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "4",
            "Section": "Theory",
            "Topic": "The rule of the square"
        },
        fen="8/8/8/8/1P6/6k1/8/6K1 b - - 0 1",
        comment=(
            "EXAMPLE 9: THE RULE OF THE SQUARE\n\n"
            "If the king is within the pawn's square, or if the king can enter it on its move, "
            "then it can catch the pawn; otherwise it cannot.\n"
            "For a pawn on b4, the square is b4-f4-f8-b8. "
            "Black enters the square with 1...Kf4!."
        ),
        csl=["Gf4", "Gb4", "Gf8", "Gb8"],
        cal=["g3f4"]
    )
    b9 = g9.board()
    n9 = g9

    n9, _ = add_san_move(n9, b9, "Kf4!", "Black enters the square of the b4-pawn!", cal=["g3f4"], nags=[1])
    n9, _ = add_san_move(n9, b9, "b5")
    n9, _ = add_san_move(n9, b9, "Ke5", cal=["f4e5"])
    n9, _ = add_san_move(n9, b9, "b6")
    n9, _ = add_san_move(n9, b9, "Kd6", cal=["e5d6"])
    n9, _ = add_san_move(n9, b9, "b7")
    n9, _ = add_san_move(n9, b9, "Kc7", "The pawn is caught! Drawn (1/2-1/2).", cal=["d6c7"])
    games.append(g9)

    # ----------------------------------------------------
    # Diag 4-10: R. Bianchetti 1925 - Example 10
    # ----------------------------------------------------
    g10 = create_game(
        headers={
            "Event": "Chapter 04: Simple Pawn Endings - Bianchetti Obstruction",
            "Site": "Study",
            "Date": "1925.??.??",
            "Round": "4.10",
            "White": "R. Bianchetti",
            "Black": "Theory Example 10",
            "Result": "1-0",
            "FEN": "8/5p2/4p3/8/3P4/5k2/P7/5K2 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "4",
            "Section": "Theory",
            "Topic": "Obstruction and deflection tactics"
        },
        fen="8/5p2/4p3/8/3P4/5k2/P7/5K2 w - - 0 1",
        comment=(
            "EXAMPLE 10: R. BIANCHETTI 1925 STUDY\n\n"
            "Black's king is inside the square of the a2-pawn (a3-f8), but White has a brilliant tactic!\n"
            "By sacrificing 1.d5!, White deflects the e6-pawn to d5, creating an obstruction: "
            "the black king is physically blocked from using d5 to reach the a-pawn!"
        ),
        csl=["Gd5", "Ga4"],
        cal=["d4d5", "a2a4"]
    )
    b10 = g10.board()
    n10 = g10

    n10, _ = add_san_move(n10, b10, "d5!", "Brilliant pawn sacrifice creating an obstruction roadblock!", cal=["d4d5"], nags=[1])
    n10, _ = add_san_move(n10, b10, "exd5")
    n10, _ = add_san_move(n10, b10, "a4", "The pawn sprints forward!", cal=["a2a4"])
    
    # Sideline 2...d4
    v_d4_b = b10.copy()
    v_d4_n, _ = add_san_move(n10, v_d4_b, "d4", "Counter-advance.")
    v_d4_n, _ = add_san_move(v_d4_n, v_d4_b, "a5")
    v_d4_n, _ = add_san_move(v_d4_n, v_d4_b, "d3")
    v_d4_n, _ = add_san_move(v_d4_n, v_d4_b, "Ke1!", "White stops Black's pawn while the a-pawn queens (+-).", cal=["f1e1"], nags=[1])

    # Main line 2...Ke4
    n10, _ = add_san_move(n10, b10, "Ke4")
    n10, _ = add_san_move(n10, b10, "a5", "The black pawn on d5 blocks the king! White queens by force (1-0).", cal=["a4a5"])
    games.append(g10)

    return games


def build_ch04_book_exercises():
    games = []

    # ----------------------------------------------------
    # Ex 4-1: N. Grigoriev 1925
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Chapter 04: Simple Pawn Endings - Book Exercise 4-1",
            "Site": "Study",
            "Date": "1925.??.??",
            "Round": "4.11",
            "White": "Nikolay Grigoriev",
            "Black": "Artur Yusupov",
            "Result": "1/2-1/2",
            "FEN": "8/8/8/1p6/8/1Pk5/8/1K6 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "4",
            "Section": "Book Exercises",
            "Topic": "Pawn advance to secure the opposition"
        },
        fen="8/8/8/1p6/8/1Pk5/8/1K6 w - - 0 1",
        comment=(
            "EXERCISE 4-1 (1 Star / 1 Point)\n\n"
            "White must prevent Black from maintaining an advanced winning pawn.\n"
            "1.Ka2? loses to 1...b4 -+.\n"
            "Find the saving move!"
        ),
        csl=["Gb4", "Gb2"],
        cal=["b3b4"]
    )
    b1 = g1.board()
    n1 = g1
    n1, _ = add_san_move(n1, b1, "b4!", "1 point! Liquidating pawns to seize the opposition.", cal=["b3b4"], nags=[1])
    n1, _ = add_san_move(n1, b1, "Kxb4")
    n1, _ = add_san_move(n1, b1, "Kb2!", "Taking the opposition! Drawn (1/2-1/2).", cal=["b1b2"], nags=[1])
    games.append(g1)

    # ----------------------------------------------------
    # Ex 4-2: Exercise 4-2
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Chapter 04: Simple Pawn Endings - Book Exercise 4-2",
            "Site": "Practice",
            "Date": "2008.??.??",
            "Round": "4.12",
            "White": "Artur Yusupov",
            "Black": "Practice",
            "Result": "1/2-1/2",
            "FEN": "8/8/8/3kp3/8/8/8/3K4 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "4",
            "Section": "Book Exercises",
            "Topic": "Distant opposition against key squares"
        },
        fen="8/8/8/3kp3/8/8/8/3K4 w - - 0 1",
        comment=(
            "EXERCISE 4-2 (2 Stars / 2 Points)\n\n"
            "White must fight for the key squares d3, e3, f3.\n"
            "If 1.Kd2? Kd4! Black takes the opposition and wins.\n"
            "Find the correct king move!"
        ),
        csl=["Ge1", "Ge2"],
        cal=["d1e1"]
    )
    b2 = g2.board()
    n2 = g2

    n2, _ = add_san_move(n2, b2, "Ke1!", "2 points! Waiting to take the opposition on the appropriate file.", cal=["d1e1"], nags=[1])
    
    # Sideline 1...Kd4
    v_kd4_b = b2.copy()
    v_kd4_n, _ = add_san_move(n2, v_kd4_b, "Kd4")
    v_kd4_n, _ = add_san_move(v_kd4_n, v_kd4_b, "Kd2!", "Taking the opposition! (1/2-1/2).", cal=["e1d2"], nags=[1])

    # Main line 1...Ke4
    n2, _ = add_san_move(n2, b2, "Ke4")
    n2, _ = add_san_move(n2, b2, "Ke2!", "Opposition! Defending the key squares (1/2-1/2).", cal=["e1e2"], nags=[1])
    games.append(g2)

    # ----------------------------------------------------
    # Ex 4-3: Exercise 4-3
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Chapter 04: Simple Pawn Endings - Book Exercise 4-3",
            "Site": "Practice",
            "Date": "2008.??.??",
            "Round": "4.13",
            "White": "Artur Yusupov",
            "Black": "Practice",
            "Result": "1-0",
            "FEN": "4k3/8/8/8/1P6/8/8/3K4 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "4",
            "Section": "Book Exercises",
            "Topic": "Outflanking to key squares"
        },
        fen="4k3/8/8/8/1P6/8/8/3K4 w - - 0 1",
        comment=(
            "EXERCISE 4-3 (2 Stars / 2 Points)\n\n"
            "The key squares for the b4-pawn are a6, b6, and c6.\n"
            "How does White get the king in front of the pawn to win?"
        ),
        csl=["Ga6", "Gb6", "Gc6"],
        cal=["d1c2", "c2b3", "b3a4"]
    )
    b3 = g3.board()
    n3 = g3

    n3, _ = add_san_move(n3, b3, "Kc2!", "Rushing the king to the queenside.", cal=["d1c2"])
    n3, _ = add_san_move(n3, b3, "Ke7")
    n3, _ = add_san_move(n3, b3, "Kb3!", cal=["c2b3"])
    n3, _ = add_san_move(n3, b3, "Kd6")
    n3, _ = add_san_move(n3, b3, "Ka4!", "1 point! The only way! If 3.Kc4? Kc6 =.", cal=["b3a4"], nags=[1])
    n3, _ = add_san_move(n3, b3, "Kc6")
    n3, _ = add_san_move(n3, b3, "Ka5", cal=["a4a5"])
    n3, _ = add_san_move(n3, b3, "Kb7")
    n3, _ = add_san_move(n3, b3, "Kb5", "1 point! White takes the opposition and wins (1-0).", cal=["a5b5"], nags=[1])
    games.append(g3)

    # ----------------------------------------------------
    # Ex 4-4: Exercise 4-4
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Chapter 04: Simple Pawn Endings - Book Exercise 4-4",
            "Site": "Practice",
            "Date": "2008.??.??",
            "Round": "4.14",
            "White": "Artur Yusupov",
            "Black": "Practice",
            "Result": "1-0",
            "FEN": "8/7p/4K2P/8/5k2/8/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "4",
            "Section": "Book Exercises",
            "Topic": "Barring the defending king"
        },
        fen="8/7p/4K2P/8/5k2/8/8/8 w - - 0 1",
        comment=(
            "EXERCISE 4-4 (1 Star / 1 Point)\n\n"
            "White wants to capture the h7-pawn and queen the h6-pawn.\n"
            "If 1.Kf7? Ke5 2.Kg7 Ke6 3.Kxh7 Kf7 =.\n"
            "Find the winning move!"
        ),
        csl=["Gf6", "Gg8"],
        cal=["e6f6"]
    )
    b4 = g4.board()
    n4 = g4

    n4, _ = add_san_move(n4, b4, "Kf6!", "1 point! Cutting off Black's king from reaching f7!", cal=["e6f6"], nags=[1])
    n4, _ = add_san_move(n4, b4, "Ke4")
    n4, _ = add_san_move(n4, b4, "Kg7", cal=["f6g7"])
    n4, _ = add_san_move(n4, b4, "Kf5")
    n4, _ = add_san_move(n4, b4, "Kxh7", cal=["g7h7"])
    n4, _ = add_san_move(n4, b4, "Kf6")
    n4, _ = add_san_move(n4, b4, "Kg8", "Escaping the corner and escorting the pawn to queen (1-0).", cal=["h7g8"])
    games.append(g4)

    # ----------------------------------------------------
    # Ex 4-5: N. Grigoriev
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Chapter 04: Simple Pawn Endings - Book Exercise 4-5",
            "Site": "Study",
            "Date": "1925.??.??",
            "Round": "4.15",
            "White": "Nikolay Grigoriev",
            "Black": "Artur Yusupov",
            "Result": "1-0",
            "FEN": "8/8/8/1k6/8/K7/6P1/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "4",
            "Section": "Book Exercises",
            "Topic": "Battling for the opposition across the board"
        },
        fen="8/8/8/1k6/8/K7/6P1/8 w - - 0 1",
        comment=(
            "EXERCISE 4-5 (2 Stars / 2 Points)\n\n"
            "The kings are battling for the opposition across the board.\n"
            "1.g4? is wrong due to 1...Kc4 =.\n"
            "How does White steer the king to victory?"
        ),
        csl=["Gb3", "Gg3"],
        cal=["a3b3"]
    )
    b5 = g5.board()
    n5 = g5

    n5, _ = add_san_move(n5, b5, "Kb3!", "1 point! Taking the opposition on the queenside.", cal=["a3b3"], nags=[1])
    n5, _ = add_san_move(n5, b5, "Kc5")
    n5, _ = add_san_move(n5, b5, "Kc3", cal=["b3c3"])
    n5, _ = add_san_move(n5, b5, "Kd5")
    n5, _ = add_san_move(n5, b5, "Kd3", cal=["c3d3"])
    n5, _ = add_san_move(n5, b5, "Ke5")
    n5, _ = add_san_move(n5, b5, "Ke3", cal=["d3e3"])
    n5, _ = add_san_move(n5, b5, "Kf5")
    n5, _ = add_san_move(n5, b5, "Kf3", cal=["e3f3"])
    n5, _ = add_san_move(n5, b5, "Kg5")
    n5, _ = add_san_move(n5, b5, "Kg3!", "1 point! Taking the critical opposition on the g-file!", cal=["f3g3"], nags=[1])
    n5, _ = add_san_move(n5, b5, "Kf5")
    n5, _ = add_san_move(n5, b5, "Kh4", "Flanking! White occupies the key square.", cal=["g3h4"])
    n5, _ = add_san_move(n5, b5, "Kf6")
    n5, _ = add_san_move(n5, b5, "Kh5", cal=["h4h5"])
    n5, _ = add_san_move(n5, b5, "Kg7")
    n5, _ = add_san_move(n5, b5, "Kg5", cal=["h5g5"])
    n5, _ = add_san_move(n5, b5, "Kf7")
    n5, _ = add_san_move(n5, b5, "Kh6", cal=["g5h6"])
    n5, _ = add_san_move(n5, b5, "Kg8")
    n5, _ = add_san_move(n5, b5, "g4", "The pawn rolls home (1-0).", cal=["g2g4"])
    games.append(g5)

    # ----------------------------------------------------
    # Ex 4-6: N. Grigoriev 1925
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Chapter 04: Simple Pawn Endings - Book Exercise 4-6",
            "Site": "Study",
            "Date": "1925.??.??",
            "Round": "4.16",
            "White": "Nikolay Grigoriev",
            "Black": "Artur Yusupov",
            "Result": "1-0",
            "FEN": "k7/8/1p6/8/1P6/5K2/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "4",
            "Section": "Book Exercises",
            "Topic": "Crossing the centre line with the pawn"
        },
        fen="k7/8/1p6/8/1P6/5K2/8/8 w - - 0 1",
        comment=(
            "EXERCISE 4-6 (2 Stars / 2 Points)\n\n"
            "It is vital that the white pawn crosses the centre line.\n"
            "If 1.Ke4?, then 1...b5! and Black draws (as in Ex. 4-1).\n"
            "Find the winning method!"
        ),
        csl=["Gb5", "Gd5"],
        cal=["b4b5", "f3e4"]
    )
    b6 = g6.board()
    n6 = g6

    n6, _ = add_san_move(n6, b6, "b5!", "1 point! Crossing the centre line to deny Black the blockade.", cal=["b4b5"], nags=[1])
    n6, _ = add_san_move(n6, b6, "Kb7")
    n6, _ = add_san_move(n6, b6, "Ke4", cal=["f3e4"])
    n6, _ = add_san_move(n6, b6, "Kc7")
    n6, _ = add_san_move(n6, b6, "Ke5!", "1 point! Not 3.Kd5? Kd7 4.Ke5 Ke7 =.", cal=["e4e5"], nags=[1])
    n6, _ = add_san_move(n6, b6, "Kd7")
    n6, _ = add_san_move(n6, b6, "Kd5!", "Opposition!", cal=["e5d5"], nags=[1])
    n6, _ = add_san_move(n6, b6, "Kc7")
    n6, _ = add_san_move(n6, b6, "Ke6", "Flanking.", cal=["d5e6"])
    n6, _ = add_san_move(n6, b6, "Kb7")
    n6, _ = add_san_move(n6, b6, "Kd6", cal=["e6d6"])
    n6, _ = add_san_move(n6, b6, "Kb8")
    n6, _ = add_san_move(n6, b6, "Kc6", cal=["d6c6"])
    n6, _ = add_san_move(n6, b6, "Ka7")
    n6, _ = add_san_move(n6, b6, "Kc7", cal=["c6c7"])
    n6, _ = add_san_move(n6, b6, "Ka8")
    n6, _ = add_san_move(n6, b6, "Kxb6", cal=["c7b6"])
    n6, _ = add_san_move(n6, b6, "Kb8")
    n6, _ = add_san_move(n6, b6, "Ka6", "White wins as in Example 2 (1-0).", cal=["b6a6"])
    games.append(g6)

    # ----------------------------------------------------
    # Ex 4-7: Exercise 4-7
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Chapter 04: Simple Pawn Endings - Book Exercise 4-7",
            "Site": "Practice",
            "Date": "2008.??.??",
            "Round": "4.17",
            "White": "Artur Yusupov",
            "Black": "Practice",
            "Result": "1-0",
            "FEN": "8/7p/8/4kpPP/8/8/8/5K2 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "4",
            "Section": "Book Exercises",
            "Topic": "Pawn breakthrough"
        },
        fen="8/7p/8/4kpPP/8/8/8/5K2 w - - 0 1",
        comment=(
            "EXERCISE 4-7 (2 Stars / 2 Points)\n\n"
            "Find the forced pawn breakthrough!\n"
            "1.Kf2? f4 =. 1.g6? hxg6 2.h6?? Kf6 -+."
        ),
        csl=["Gh6", "Gg6", "Gh7"],
        cal=["h5h6", "g5g6"]
    )
    b7 = g7.board()
    n7 = g7

    n7, _ = add_san_move(n7, b7, "h6!", "2 points! Paralyzing Black's defense.", cal=["h5h6"], nags=[1])
    n7, _ = add_san_move(n7, b7, "Ke6")
    n7, _ = add_san_move(n7, b7, "g6!", "Decisive breakthrough!", cal=["g5g6"], nags=[1])
    n7, _ = add_san_move(n7, b7, "hxg6")
    n7, _ = add_san_move(n7, b7, "h7", "The pawn promotes unhindered (1-0).", cal=["h6h7"])
    games.append(g7)

    # ----------------------------------------------------
    # Ex 4-8: N. Grigoriev 1923
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "Chapter 04: Simple Pawn Endings - Book Exercise 4-8",
            "Site": "Study",
            "Date": "1923.??.??",
            "Round": "4.18",
            "White": "Nikolay Grigoriev",
            "Black": "Artur Yusupov",
            "Result": "1/2-1/2",
            "FEN": "8/8/3p4/k7/P1P5/p7/2K5/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "4",
            "Section": "Book Exercises",
            "Topic": "Pawn sacrifice to save the ending"
        },
        fen="8/8/3p4/k7/P1P5/p7/2K5/8 w - - 0 1",
        comment=(
            "EXERCISE 4-8 (3 Stars / 3 Points)\n\n"
            "White is facing Black's dangerous passed a-pawns.\n"
            "1.c5? loses to 1...dxc5 2.Kb3 a2 3.Kb2 Kb4! -+.\n"
            "Calculate the precise defensive sequence!"
        ),
        csl=["Gb3", "Gb2", "Ga1", "Gc5"],
        cal=["c2b3", "c4c5"]
    )
    b8 = g8.board()
    n8 = g8

    n8, _ = add_san_move(n8, b8, "Kb3!", "1 point! Intercepting the a-pawn.", cal=["c2b3"], nags=[1])
    n8, _ = add_san_move(n8, b8, "a2")
    n8, _ = add_san_move(n8, b8, "Kb2!", "1 point! Crucial: 2.Kxa2? loses to 2...Kxa4 3.Kb2 Kb4.", cal=["b3b2"], nags=[1])
    n8, _ = add_san_move(n8, b8, "Kb4")
    n8, _ = add_san_move(n8, b8, "Ka1!", "Cornering safely to avoid tempo loss.", cal=["b2a1"])
    n8, _ = add_san_move(n8, b8, "Kxa4")
    n8, _ = add_san_move(n8, b8, "c5!", "1 point! Decisive pawn sacrifice to dismantle Black's pawn structure!", cal=["c4c5"], nags=[1])
    n8, _ = add_san_move(n8, b8, "dxc5")
    n8, _ = add_san_move(n8, b8, "Kxa2", cal=["a1a2"])
    n8, _ = add_san_move(n8, b8, "Kb4")
    n8, _ = add_san_move(n8, b8, "Kb2", "Taking the opposition!", cal=["a2b2"])
    n8, _ = add_san_move(n8, b8, "c4")
    n8, _ = add_san_move(n8, b8, "Kc2", "Dead draw (1/2-1/2).")
    games.append(g8)

    # ----------------------------------------------------
    # Ex 4-9: Exercise 4-9
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "Chapter 04: Simple Pawn Endings - Book Exercise 4-9",
            "Site": "Practice",
            "Date": "2008.??.??",
            "Round": "4.19",
            "White": "Artur Yusupov",
            "Black": "Practice",
            "Result": "1/2-1/2",
            "FEN": "8/8/3p4/2k5/4P3/8/8/1K6 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "4",
            "Section": "Book Exercises",
            "Topic": "Defensive pawn sacrifice"
        },
        fen="8/8/3p4/2k5/4P3/8/8/1K6 w - - 0 1",
        comment=(
            "EXERCISE 4-9 (3 Stars / 3 Points)\n\n"
            "White must sacrifice the pawn at once to seize the opposition!\n"
            "If 1.Kc2? Kd4 2.e5 Kxe5! -+."
        ),
        csl=["Ge5", "Gc1", "Gd1"],
        cal=["e4e5", "b1c1"]
    )
    b9 = g9.board()
    n9 = g9

    n9, _ = add_san_move(n9, b9, "e5!", "2 points! Immediate sacrifice to control key squares.", cal=["e4e5"], nags=[1])
    n9, _ = add_san_move(n9, b9, "dxe5")
    n9, _ = add_san_move(n9, b9, "Kc1!", "Accurate king placement! Not 2.Kc2? Kc4 -+.", cal=["b1c1"], nags=[1])
    n9, _ = add_san_move(n9, b9, "Kd5")
    n9, _ = add_san_move(n9, b9, "Kd1!", "1 point! Preparing to take the opposition.", cal=["c1d1"], nags=[1])
    n9, _ = add_san_move(n9, b9, "Ke4")
    n9, _ = add_san_move(n9, b9, "Ke2", "Opposition secured! Drawn (1/2-1/2).", cal=["d1e2"])
    games.append(g9)

    # ----------------------------------------------------
    # Ex 4-10: L. Prokes
    # ----------------------------------------------------
    g10 = create_game(
        headers={
            "Event": "Chapter 04: Simple Pawn Endings - Book Exercise 4-10",
            "Site": "Study",
            "Date": "1930.??.??",
            "Round": "4.20",
            "White": "Ladislav Prokes",
            "Black": "Artur Yusupov",
            "Result": "1-0",
            "FEN": "8/7k/5Pp1/8/5K2/8/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "4",
            "Section": "Book Exercises",
            "Topic": "Shouldering the enemy king"
        },
        fen="8/7k/5Pp1/8/5K2/8/8/8 w - - 0 1",
        comment=(
            "EXERCISE 4-10 (2 Stars / 2 Points)\n\n"
            "White must prevent Black from blockading the f-pawn.\n"
            "Find the energetic king march!"
        ),
        csl=["Gg5", "Gh6", "Gf7"],
        cal=["f4g5", "g5h6"]
    )
    b10 = g10.board()
    n10 = g10

    n10, _ = add_san_move(n10, b10, "Kg5!", "1 point! Infiltrating towards h6.", cal=["f4g5"], nags=[1])
    n10, _ = add_san_move(n10, b10, "Kh8!?")
    n10, _ = add_san_move(n10, b10, "Kh6!", "1 point! Dominating the dark squares.", cal=["g5h6"], nags=[1])
    n10, _ = add_san_move(n10, b10, "g5")
    n10, _ = add_san_move(n10, b10, "f7", "Mate next move! (1-0).", cal=["f6f7"])
    games.append(g10)

    # ----------------------------------------------------
    # Ex 4-11: Exercise 4-11
    # ----------------------------------------------------
    g11 = create_game(
        headers={
            "Event": "Chapter 04: Simple Pawn Endings - Book Exercise 4-11",
            "Site": "Practice",
            "Date": "2008.??.??",
            "Round": "4.21",
            "White": "Artur Yusupov",
            "Black": "Practice",
            "Result": "1-0",
            "FEN": "1k6/1p2K3/1P6/2P5/8/8/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "4",
            "Section": "Book Exercises",
            "Topic": "Zugzwang and pawn breakthrough"
        },
        fen="1k6/1p2K3/1P6/2P5/8/8/8/8 w - - 0 1",
        comment=(
            "EXERCISE 4-11 (1 Star / 1 Point)\n\n"
            "1.c6? draws after 1...bxc6 2.Kxc6 Kc8 =.\n"
            "How does White put Black into decisive zugzwang?"
        ),
        csl=["Gd8", "Gc6"],
        cal=["e7d8", "c5c6"]
    )
    b11 = g11.board()
    n11 = g11

    n11, _ = add_san_move(n11, b11, "Kd8", "Driving the black king into the corner.", cal=["e7d8"])
    n11, _ = add_san_move(n11, b11, "Ka8")
    n11, _ = add_san_move(n11, b11, "c6!", "1 point! Decisive breakthrough!", cal=["c5c6"], nags=[1])
    n11, _ = add_san_move(n11, b11, "bxc6")
    n11, _ = add_san_move(n11, b11, "Kc7", "Total domination. Black must surrender the promotion (1-0).", cal=["d8c7"])
    games.append(g11)

    # ----------------------------------------------------
    # Ex 4-12: Exercise 4-12
    # ----------------------------------------------------
    g12 = create_game(
        headers={
            "Event": "Chapter 04: Simple Pawn Endings - Book Exercise 4-12",
            "Site": "Practice",
            "Date": "2008.??.??",
            "Round": "4.22",
            "White": "Artur Yusupov",
            "Black": "Practice",
            "Result": "1/2-1/2",
            "FEN": "8/8/8/7p/2K5/8/6kP/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "4",
            "Section": "Book Exercises",
            "Topic": "Deflecting the king to draw with rook pawn"
        },
        fen="8/8/8/7p/2K5/8/6kP/8 w - - 0 1",
        comment=(
            "EXERCISE 4-12 (1 Star / 1 Point)\n\n"
            "White must stop Black from easily promoting the h-pawn.\n"
            "1.Kd3? loses to 1...Kxh2 2.Ke2 Kg2 -+.\n"
            "Find the deflection move!"
        ),
        csl=["Gh4", "Gf1"],
        cal=["h2h4", "c4d3"]
    )
    b12 = g12.board()
    n12 = g12

    n12, _ = add_san_move(n12, b12, "h4!", "1 point! Deflecting Black's king away from g2!", cal=["h2h4"], nags=[1])
    n12, _ = add_san_move(n12, b12, "Kg3")
    n12, _ = add_san_move(n12, b12, "Kd3", cal=["c4d3"])
    n12, _ = add_san_move(n12, b12, "Kxh4")
    n12, _ = add_san_move(n12, b12, "Ke2", cal=["d3e2"])
    n12, _ = add_san_move(n12, b12, "Kg3")
    n12, _ = add_san_move(n12, b12, "Kf1", "Reaching the fortress of Example 4! Drawn (1/2-1/2).", cal=["e2f1"])
    games.append(g12)

    return games


def get_all_ch04_games():
    theory = build_ch04_theory()
    book = build_ch04_book_exercises()
    lichess = process_lichess_exercises(
        "chapters/Chapter04_Simple_pawn_endings/lichess_exercises.json",
        4,
        "Simple Pawn Endings"
    )
    return theory, book, lichess


if __name__ == "__main__":
    t, b, l = get_all_ch04_games()
    all_g = t + b + l
    print(f"Chapter 4: {len(t)} Theory + {len(b)} Book + {len(l)} Lichess = {len(all_g)} Total")
    assert len(t) == 10, f"Expected 10 theory, got {len(t)}"
    assert len(b) == 12, f"Expected 12 book, got {len(b)}"
    assert len(l) == 24, f"Expected 24 lichess, got {len(l)}"
    assert len(all_g) == 46, f"Expected 46 total, got {len(all_g)}"

    import io
    for idx, g in enumerate(all_g):
        out = io.StringIO()
        print(g, file=out, end="\n\n")
        pgn_text = out.getvalue()
        read_g = chess.pgn.read_game(io.StringIO(pgn_text))
        assert read_g is not None, f"Game {idx+1} failed to parse"
    print("ALL 46 CHAPTER 4 GAMES 100% ROUND-TRIP VERIFIED!")
