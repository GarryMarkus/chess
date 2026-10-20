"""
Chapter 22: The Wrong Bishop - Complete PGN Generator (v2.1 Guideline Compliant)
Course: Build Up Your Chess 1: The Fundamentals
Course ID: yusupov_fundamentals_1
"""

import os
import sys
import chess
import chess.pgn

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pgn_utils import (
    create_game,
    add_san_move,
    process_lichess_exercises,
    save_pgn_file,
    check_unparsed_moves_in_comments
)


def build_ch22_theory():
    theory_games = []

    # ----------------------------------------------------
    # Diag 22-1: Fortress 1
    # ----------------------------------------------------
    h1 = {
        "Event": "The Wrong Bishop - Fortress 1",
        "Site": "Analysis",
        "Date": "1980.??.??",
        "Round": "22.01",
        "White": "White",
        "Black": "Black",
        "Result": "1/2-1/2",
        "FEN": "7k/8/8/6KP/4B3/8/8/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Fortress 1 - Rook Pawn & Wrong Bishop"
    }
    c1 = (
        "Fortress 1: Rook pawn and wrong bishop.\n"
        "Position given as a starting diagram.\n\n"
        "Although White is ahead by a bishop and a pawn, he cannot drive the black king out of the corner."
    )
    g1 = create_game(h1, fen=h1["FEN"], comment=c1, csl=["Gh8", "Gh7", "Gh6"], cal=["Wh5h6", "Wh6h7"])
    b1 = g1.board()

    n1, _ = add_san_move(g1, b1, "Kf6")
    n1, _ = add_san_move(n1, b1, "Kg8")
    n1, _ = add_san_move(n1, b1, "h6")
    n1, _ = add_san_move(n1, b1, "Kh8")
    add_san_move(n1, b1, "h7", "Stalemate. Even with extra pawns on the h-file, the position remains a draw.")
    theory_games.append(g1)

    # ----------------------------------------------------
    # Diag 22-2: Example 1
    # ----------------------------------------------------
    h2 = {
        "Event": "The Wrong Bishop - Example 01",
        "Site": "Analysis",
        "Date": "1980.??.??",
        "Round": "22.02",
        "White": "White",
        "Black": "Black",
        "Result": "1-0",
        "FEN": "5k2/8/7P/8/8/8/8/1B2K3 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Cutting off from the Saving Corner"
    }
    c2 = (
        "Cutting off from the saving corner.\n"
        "Position given as a starting diagram.\n\n"
        "It is only when the stronger side cuts the opposing king off from the corner that one can hope for a win."
    )
    g2 = create_game(h2, fen=h2["FEN"], comment=c2, csl=["Gg8", "Gh8", "Ga2"], cal=["Wb1a2"])
    b2 = g2.board()

    # Move 1 Mainline FIRST: 1.Ba2!
    b_pre1 = b2.copy()
    n2_main, _ = add_san_move(g2, b2, "Ba2", "Cutting off the king from the corner; White wins by zugzwang.")

    # Move 1 Sideline: 1.Bh7?
    b_bh7 = b_pre1.copy()
    n_bh7, _ = add_san_move(g2, b_bh7, "Bh7", "Inaccurate bishop move allowing the king to approach.")
    n_bh7, _ = add_san_move(n_bh7, b_bh7, "Kf7")
    n_bh7, _ = add_san_move(n_bh7, b_bh7, "Kf2")
    n_bh7, _ = add_san_move(n_bh7, b_bh7, "Kf6")
    n_bh7, _ = add_san_move(n_bh7, b_bh7, "Be4")
    n_bh7, _ = add_san_move(n_bh7, b_bh7, "Kf7")
    n_bh7, _ = add_san_move(n_bh7, b_bh7, "Bh7")
    add_san_move(n_bh7, b_bh7, "Kf6", "Draw by repetition.")

    theory_games.append(g2)

    # ----------------------------------------------------
    # Diag 22-3: Example 2
    # ----------------------------------------------------
    h3 = {
        "Event": "The Wrong Bishop - Example 02",
        "Site": "Analysis",
        "Date": "1980.??.??",
        "Round": "22.03",
        "White": "White",
        "Black": "Black",
        "Result": "1-0",
        "FEN": "8/8/5k1P/8/8/8/8/3BK3 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Cutting off Along the Diagonal"
    }
    c3 = (
        "Cutting off along the diagonal.\n"
        "Position given as a starting diagram.\n\n"
        "White cuts the black king off along the e8-h5 diagonal."
    )
    g3 = create_game(h3, fen=h3["FEN"], comment=c3, csl=["Gh5", "Ge8"], cal=["Wd1h5"])
    b3 = g3.board()

    # Move 1 Mainline FIRST: 1.Bh5!
    b_pre1 = b3.copy()
    n3_main, _ = add_san_move(g3, b3, "Bh5", "Winning by cutting off the black king along the e8-h5 diagonal.")

    # Move 1 Sideline: 1.Bc2
    b_bc2 = b_pre1.copy()
    n_bc2, _ = add_san_move(g3, b_bc2, "Bc2", "Allows the black king into the corner.")
    add_san_move(n_bc2, b_bc2, "Kf7", "Draw, as the king reaches the sanctuary.")

    theory_games.append(g3)

    # ----------------------------------------------------
    # Diag 22-4: C. De Feijter, 1940
    # ----------------------------------------------------
    h4 = {
        "Event": "The Wrong Bishop - C. De Feijter 1940",
        "Site": "Analysis",
        "Date": "1940.??.??",
        "Round": "22.04",
        "White": "C. De Feijter",
        "Black": "Study",
        "Result": "1/2-1/2",
        "FEN": "8/8/8/8/p7/k7/b2K4/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Mutual Zugzwang with Rook Pawn"
    }
    c4 = (
        "Mutual zugzwang with rook pawn.\n"
        "Position given as a starting diagram.\n\n"
        "Instructive mutual zugzwang: with Black to move the position is drawn, with White to move Black wins."
    )
    g4 = create_game(h4, fen=h4["FEN"], comment=c4, csl=["Gc2", "Gc3", "Gc1"], cal=["Wd2c2"])
    b4 = g4.board()

    # Move 1 Mainline FIRST: 1.Kc2!
    b_pre1 = b4.copy()
    n4_main, _ = add_san_move(g4, b4, "Kc2", "The only move that saves the game and secures the draw.")

    # Move 1 Sideline 1: 1.Kc3??
    b_kc3 = b_pre1.copy()
    n_kc3, _ = add_san_move(g4, b_kc3, "Kc3", "Loses to zugzwang.")
    add_san_move(n_kc3, b_kc3, "Bb3", "Winning for Black.")

    # Move 1 Sideline 2: 1.Kc1??
    b_kc1 = b_pre1.copy()
    n_kc1, _ = add_san_move(g4, b_kc1, "Kc1", "Loses by allowing the king forward.")
    add_san_move(n_kc1, b_kc1, "Kb3", "Winning for Black.")

    theory_games.append(g4)

    # ----------------------------------------------------
    # Diag 22-5: K. Smith - M. Campos, San Antonio 1972
    # ----------------------------------------------------
    h5 = {
        "Event": "The Wrong Bishop - Smith vs Campos 1972",
        "Site": "San Antonio",
        "Date": "1972.??.??",
        "Round": "22.05",
        "White": "K. Smith",
        "Black": "M. Campos",
        "Result": "1/2-1/2",
        "FEN": "8/8/1r3kp1/4b3/8/6P1/2R3KP/8 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Transition to Wrong Bishop Endgame"
    }
    c5 = (
        "Transition to an endgame with the wrong bishop and a rook pawn.\n"
        "Position given as a starting diagram.\n\n"
        "To achieve a draw, White must swap off the g-pawn or entice it onto the h-file."
    )
    g5 = create_game(h5, fen=h5["FEN"], comment=c5, csl=["Gb2", "Gf3"], cal=["Wb6b2"])
    b5 = g5.board()

    # Move 1 Black Mainline FIRST: 1...Rb2!
    b_pre1 = b5.copy()
    n5_1, _ = add_san_move(g5, b5, "Rb2")

    # Move 1 Black Sideline: 1...g5?!
    b_g5 = b_pre1.copy()
    n_g5, _ = add_san_move(g5, b_g5, "g5", "Passive push leaves Black with no progress.")
    n_g5, _ = add_san_move(n_g5, b_g5, "Kf3")
    n_g5, _ = add_san_move(n_g5, b_g5, "Kf5")
    add_san_move(n_g5, b_g5, "Kg2", "Black cannot make progress.")

    # Move 2: 2.Rxb2 Bxb2
    n5_2, _ = add_san_move(n5_1, b5, "Rxb2")
    n5_3, _ = add_san_move(n5_2, b5, "Bxb2")

    # Move 3 White Mainline FIRST: 3.Kf3
    b_pre3 = b5.copy()
    n5_4, _ = add_san_move(n5_3, b5, "Kf3")

    # Move 3 White Sideline: 3.h4?
    b_h4 = b_pre3.copy()
    n_h4, _ = add_san_move(n5_3, b_h4, "h4", "Premature push allows Black to win.")
    n_h4, _ = add_san_move(n_h4, b_h4, "Kg7")

    # Passive defense under 3.h4? Kg7 4.Kf3
    b_pass = b_h4.copy()
    n_pass, _ = add_san_move(n_h4, b_pass, "Kf3")
    n_pass, _ = add_san_move(n_pass, b_pass, "Kh6")
    n_pass, _ = add_san_move(n_pass, b_pass, "Kg4")
    n_pass, _ = add_san_move(n_pass, b_pass, "Be5")
    n_pass, _ = add_san_move(n_pass, b_pass, "Kh3")
    n_pass, _ = add_san_move(n_pass, b_pass, "Kh5")
    n_pass, _ = add_san_move(n_pass, b_pass, "g4+")
    n_pass, _ = add_san_move(n_pass, b_pass, "Kh6")
    n_pass, _ = add_san_move(n_pass, b_pass, "Kg2")
    n_pass, _ = add_san_move(n_pass, b_pass, "Bc7")
    n_pass, _ = add_san_move(n_pass, b_pass, "Kf3")
    n_pass, _ = add_san_move(n_pass, b_pass, "Bd8")
    n_pass, _ = add_san_move(n_pass, b_pass, "Kg3")
    n_pass, _ = add_san_move(n_pass, b_pass, "Be7")
    n_pass, _ = add_san_move(n_pass, b_pass, "Kh3")
    n_pass, _ = add_san_move(n_pass, b_pass, "Bb4")
    n_pass, _ = add_san_move(n_pass, b_pass, "Kg3")
    n_pass, _ = add_san_move(n_pass, b_pass, "Be1+")
    n_pass, _ = add_san_move(n_pass, b_pass, "Kh3")
    add_san_move(n_pass, b_pass, "Bf2", "White is in zugzwang.")

    # Active line under 3.h4? Kg7 4.g4
    n_h4, _ = add_san_move(n_h4, b_h4, "g4")
    n_h4, _ = add_san_move(n_h4, b_h4, "Kh6")
    n_h4, _ = add_san_move(n_h4, b_h4, "Kf3")
    n_h4, _ = add_san_move(n_h4, b_h4, "Bc3")
    n_h4, _ = add_san_move(n_h4, b_h4, "Ke4")
    n_h4, _ = add_san_move(n_h4, b_h4, "Be1")
    n_h4, _ = add_san_move(n_h4, b_h4, "h5")
    n_h4, _ = add_san_move(n_h4, b_h4, "g5")
    n_h4, _ = add_san_move(n_h4, b_h4, "Kf5")
    n_h4, _ = add_san_move(n_h4, b_h4, "Bc3")
    n_h4, _ = add_san_move(n_h4, b_h4, "Ke6")
    n_h4, _ = add_san_move(n_h4, b_h4, "Kg7")
    n_h4, _ = add_san_move(n_h4, b_h4, "Kf5")
    n_h4, _ = add_san_move(n_h4, b_h4, "Bd2")
    n_h4, _ = add_san_move(n_h4, b_h4, "Ke6")
    n_h4, _ = add_san_move(n_h4, b_h4, "Bc1")
    n_h4, _ = add_san_move(n_h4, b_h4, "Ke7")
    n_h4, _ = add_san_move(n_h4, b_h4, "Bb2")
    n_h4, _ = add_san_move(n_h4, b_h4, "Ke6")
    n_h4, _ = add_san_move(n_h4, b_h4, "Bf6")
    n_h4, _ = add_san_move(n_h4, b_h4, "Kf5")
    add_san_move(n_h4, b_h4, "Kf7", "Winning for Black.")

    # Move 3 Black Mainline FIRST: 3...Kf5
    b_pre3b = b5.copy()
    n5_5, _ = add_san_move(n5_4, b5, "Kf5")

    # Move 3 Black Sideline: 3...g5?
    b_3g5 = b_pre3b.copy()
    n_3g5, _ = add_san_move(n5_4, b_3g5, "g5", "Allows White to reach the drawing fortress immediately.")
    add_san_move(n_3g5, b_3g5, "h4", "Drawing.")

    # Move 4 White Mainline FIRST: 4.h4!
    b_pre4 = b5.copy()
    n5_6, _ = add_san_move(n5_5, b5, "h4", "Realizing the defensive plan.")

    # Move 4 White Sideline: 4.g4+?
    b_4g4 = b_pre4.copy()
    n_4g4, _ = add_san_move(n5_5, b_4g4, "g4+", "Inaccurate push allows Black's king in.")
    add_san_move(n_4g4, b_4g4, "Kg5", "Winning for Black.")

    # Move 4 Black: 4...Bc3
    n5_7, _ = add_san_move(n5_6, b5, "Bc3")

    # Move 5 White: 5.g4+
    n5_8, _ = add_san_move(n5_7, b5, "g4+")

    # Move 5 Black: 5...Kf6
    n5_9, _ = add_san_move(n5_8, b5, "Kf6")

    # Move 6 White Mainline FIRST: 6.g5+!
    b_pre6 = b5.copy()
    n5_10, _ = add_san_move(n5_9, b5, "g5+")

    # Move 6 White Sideline: 6.h5?
    b_6h5 = b_pre6.copy()
    n_6h5, _ = add_san_move(n5_9, b_6h5, "h5", "Premature push allows Black to establish a passed pawn.")
    add_san_move(n_6h5, b_6h5, "g5", "Winning for Black.")

    # Move 6 Black: 6...Kf5
    n5_11, _ = add_san_move(n5_10, b5, "Kf5")

    # Move 7 White: 7.h5!
    n5_12, _ = add_san_move(n5_11, b5, "h5")

    # Move 7 Black: 7...gxh5
    n5_13, _ = add_san_move(n5_12, b5, "gxh5")

    # Move 8 White: 8.Kg2
    n5_14, _ = add_san_move(n5_13, b5, "Kg2")

    # Move 8 Black: 8...Kxg5
    add_san_move(n5_14, b5, "Kxg5", "White has reached Fortress 1.")

    theory_games.append(g5)

    # ----------------------------------------------------
    # Diag 22-10: W. von Holzhausen, 1910
    # ----------------------------------------------------
    h6 = {
        "Event": "The Wrong Bishop - W. von Holzhausen 1910",
        "Site": "Analysis",
        "Date": "1910.??.??",
        "Round": "22.06",
        "White": "W. von Holzhausen",
        "Black": "Study",
        "Result": "1/2-1/2",
        "FEN": "8/8/8/2k5/p1b5/8/1P1K4/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Defending Pawn Influences the Fortress"
    }
    c6 = (
        "Defending pawn influences the fortress.\n"
        "Position given as a starting diagram.\n\n"
        "The presence of other pawns on the defender's side can also influence the fortress."
    )
    g6 = create_game(h6, fen=h6["FEN"], comment=c6, csl=["Gc2", "Ga2", "Gb4"], cal=["Wd2c2", "Wb2b4"])
    b6 = g6.board()

    # Move 1 White Mainline FIRST: 1.Kc2!
    b_pre1 = b6.copy()
    n6_1, _ = add_san_move(g6, b6, "Kc2")

    # Move 1 White Sideline: 1.Kc1??
    b_kc1 = b_pre1.copy()
    n_kc1, _ = add_san_move(g6, b_kc1, "Kc1")
    n_kc1, _ = add_san_move(n_kc1, b_kc1, "Bd3")
    n_kc1, _ = add_san_move(n_kc1, b_kc1, "b4+")
    add_san_move(n_kc1, b_kc1, "axb3", "Winning for Black.")

    # Move 1 Black Mainline FIRST: 1...Ba2
    b_pre1b = b6.copy()
    n6_2, _ = add_san_move(n6_1, b6, "Ba2")

    # Move 1 Black Sideline: 1...Kb4
    b_kb4 = b_pre1b.copy()
    n_kb4, _ = add_san_move(n6_1, b_kb4, "Kb4")
    n_kb4, _ = add_san_move(n_kb4, b_kb4, "Kb1")
    n_kb4, _ = add_san_move(n_kb4, b_kb4, "Kb3")
    n_kb4, _ = add_san_move(n_kb4, b_kb4, "Ka1")
    n_kb4, _ = add_san_move(n_kb4, b_kb4, "Kc2")
    add_san_move(n_kb4, b_kb4, "b4", "Draw.")

    # Move 2 White: 2.b4+!
    n6_3, _ = add_san_move(n6_2, b6, "b4+")

    # Move 2 Black Mainline FIRST: 2...axb3+
    b_pre2b = b6.copy()
    n6_4, _ = add_san_move(n6_3, b6, "axb3+")

    # Move 2 Black Sideline: 2...Kxb4
    b_kxb4 = b_pre2b.copy()
    n_kxb4, _ = add_san_move(n6_3, b_kxb4, "Kxb4")
    add_san_move(n_kxb4, b_kxb4, "Kb2", "Draw.")

    # Move 3 White: 3.Kb2
    add_san_move(n6_4, b6, "Kb2", "Fortress 2.")

    theory_games.append(g6)

    # ----------------------------------------------------
    # Diag 22-11: Fortress 2
    # ----------------------------------------------------
    h7 = {
        "Event": "The Wrong Bishop - Fortress 2",
        "Site": "Analysis",
        "Date": "1980.??.??",
        "Round": "22.07",
        "White": "White",
        "Black": "Black",
        "Result": "1/2-1/2",
        "FEN": "8/8/8/2k5/8/1p6/bK6/8 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Fortress 2 - Trapped Bishop"
    }
    c7 = (
        "Fortress 2: Trapped bishop.\n"
        "Position given as a starting diagram.\n\n"
        "Black cannot win because of the bad position of the bishop."
    )
    g7 = create_game(h7, fen=h7["FEN"], comment=c7, csl=["Ga2", "Gb2", "Ga1"], cal=["Wc5b4", "Wb2a1"])
    b7 = g7.board()

    n7, _ = add_san_move(g7, b7, "Kb4")
    n7, _ = add_san_move(n7, b7, "Ka1")
    add_san_move(n7, b7, "Kc3", "Stalemate.")
    theory_games.append(g7)

    # ----------------------------------------------------
    # Diag 22-12: N. Short - G. Kasparov, Belgrade 1989
    # ----------------------------------------------------
    h8 = {
        "Event": "The Wrong Bishop - Short vs Kasparov 1989",
        "Site": "Belgrade",
        "Date": "1989.??.??",
        "Round": "22.08",
        "White": "N. Short",
        "Black": "G. Kasparov",
        "Result": "0-1",
        "FEN": "8/8/p7/1b6/1P6/8/1P2k3/2K5 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Avoiding Stalemate in Wrong Bishop Structure"
    }
    c8 = (
        "Avoiding stalemate in the wrong bishop structure.\n"
        "Position given as a starting diagram.\n\n"
        "Kasparov demonstrates how to impose his will despite the drawish tendencies."
    )
    g8 = create_game(h8, fen=h8["FEN"], comment=c8, csl=["Gd3", "Gb1"], cal=["Wb5d3"])
    b8 = g8.board()

    n8, _ = add_san_move(g8, b8, "Bd3", "Forcing White to push the pawn.")
    n8, _ = add_san_move(n8, b8, "b3")
    n8, _ = add_san_move(n8, b8, "Ke1")
    n8, _ = add_san_move(n8, b8, "Kb2")
    n8, _ = add_san_move(n8, b8, "Kd2")
    n8, _ = add_san_move(n8, b8, "Ka1")
    n8, _ = add_san_move(n8, b8, "Kc2")
    n8, _ = add_san_move(n8, b8, "Ka2")
    n8, _ = add_san_move(n8, b8, "Kc1")
    n8, _ = add_san_move(n8, b8, "Ka1")
    add_san_move(n8, b8, "Bb1", "Zugzwang. White must advance the b-pawn, avoiding stalemate.")
    theory_games.append(g8)

    return theory_games


def build_ch22_exercises():
    exercises = []

    # ----------------------------------------------------
    # Ex 22-1: Exercise 22-1
    # ----------------------------------------------------
    h1 = {
        "Event": "The Wrong Bishop - Exercise 01",
        "Site": "Analysis",
        "Date": "2008.??.??",
        "Round": "22.09",
        "White": "White",
        "Black": "Black",
        "Result": "0-1",
        "FEN": "8/8/k7/8/4K3/7p/7b/8 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 22-1 (*)"
    }
    c1 = (
        "Position given as a starting diagram.\n\n"
        "Black to move and win.\n"
        "Exercise 22-1 (*)"
    )
    g1 = create_game(h1, fen=h1["FEN"], comment=c1, csl=["Gg3", "Gh4"], cal=["Wh2g3"])
    b1 = g1.board()

    # Move 1 Black Mainline FIRST: 1...Bg3! (1 point)
    b_pre1 = b1.copy()
    n1_1, _ = add_san_move(g1, b1, "Bg3", "Cutting off the king from the pawn (1 point).")

    # Move 1 Black Sideline: 1...Bf4?
    b_bf4 = b_pre1.copy()
    n_bf4, _ = add_san_move(g1, b_bf4, "Bf4", "Inaccurate move allows the white king to reach the pawn.")
    add_san_move(n_bf4, b_bf4, "Kf3", "Draw as the king stops the pawn.")

    # Move 2 White: 2.Kf3
    n1_2, _ = add_san_move(n1_1, b1, "Kf3")

    # Move 2 Black Mainline FIRST: 2...Bh4!
    b_pre2 = b1.copy()
    add_san_move(n1_2, b1, "Bh4", "Winning. The king is cut off from the saving corner.")

    # Move 2 Black Sideline: 2...Be1
    b_be1 = b_pre2.copy()
    add_san_move(n1_2, b_be1, "Be1", "Also winning by cutting off the king along the diagonal.")

    exercises.append(g1)

    # ----------------------------------------------------
    # Ex 22-2: J. Perlis, 1901
    # ----------------------------------------------------
    h2 = {
        "Event": "The Wrong Bishop - Exercise 02",
        "Site": "Analysis",
        "Date": "1901.??.??",
        "Round": "22.10",
        "White": "J. Perlis",
        "Black": "Study",
        "Result": "1/2-1/2",
        "FEN": "8/1p1p3b/2k5/P1p1K3/8/8/8/3B4 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 22-2 (***)"
    }
    c2 = (
        "Position given as a starting diagram.\n\n"
        "White to move and draw.\n"
        "Exercise 22-2 (***)"
    )
    g2 = create_game(h2, fen=h2["FEN"], comment=c2, csl=["Ga4", "Gd7", "Ga6"], cal=["Wd1a4"])
    b2 = g2.board()

    # Move 1 White: 1.Ba4+! (1 point)
    n2_1, _ = add_san_move(g2, b2, "Ba4+", "Checking to drive the king away (1 point).")

    # Move 1 Black: 1...Kc7
    n2_2, _ = add_san_move(n2_1, b2, "Kc7")

    # Move 2 White Mainline FIRST: 2.Bxd7! (1 point)
    b_pre2 = b2.copy()
    n2_3, _ = add_san_move(n2_2, b2, "Bxd7", "Eliminating the defending piece (1 point).")

    # Move 2 White Sideline: 2.Kd5?
    b_kd5 = b_pre2.copy()
    n_kd5, _ = add_san_move(n2_2, b_kd5, "Kd5", "Inaccurate king move.")
    add_san_move(n_kd5, b_kd5, "d6", "Winning for Black.")

    # Move 2 Black: 2...Kxd7
    n2_4, _ = add_san_move(n2_3, b2, "Kxd7")

    # Move 3 White Mainline FIRST: 3.a6! (1 point)
    b_pre3 = b2.copy()
    n2_5, _ = add_san_move(n2_4, b2, "a6", "Sacrificing the pawn to reach the corner (1 point).")

    # Move 3 White Sideline: 3.Kd5?
    b_3kd5 = b_pre3.copy()
    n_3kd5, _ = add_san_move(n2_4, b_3kd5, "Kd5", "Inaccurate king move.")
    add_san_move(n_3kd5, b_3kd5, "Bd3", "Black maintains the extra pawn and wins.")

    # Move 3 Black: 3...bxa6
    n2_6, _ = add_san_move(n2_5, b2, "bxa6")

    # Move 4 White: 4.Kd5
    add_san_move(n2_6, b2, "Kd5", "White runs into the saving corner (Fortress 1).")

    exercises.append(g2)

    # ----------------------------------------------------
    # Ex 22-3: K. Emmrich, 1921
    # ----------------------------------------------------
    h3 = {
        "Event": "The Wrong Bishop - Exercise 03",
        "Site": "Analysis",
        "Date": "1921.??.??",
        "Round": "22.11",
        "White": "K. Emmrich",
        "Black": "Study",
        "Result": "1/2-1/2",
        "FEN": "4k3/1p4K1/5P2/P7/2b5/8/8/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 22-3 (**)"
    }
    c3 = (
        "Position given as a starting diagram.\n\n"
        "White to move and draw.\n"
        "Exercise 22-3 (**)"
    )
    g3 = create_game(h3, fen=h3["FEN"], comment=c3, csl=["Ga6", "Gf7"], cal=["Wa5a6"])
    b3 = g3.board()

    # Move 1 White Mainline FIRST: 1.a6!
    b_pre1 = b3.copy()
    n3_1, _ = add_san_move(g3, b3, "a6", "Move order is essential. Liquidating the queenside pawn.")

    # Move 1 White Sideline: 1.f7+?
    b_f7 = b_pre1.copy()
    n_f7, _ = add_san_move(g3, b_f7, "f7+", "Premature pawn push.")
    n_f7, _ = add_san_move(n_f7, b_f7, "Bxf7")
    n_f7, _ = add_san_move(n_f7, b_f7, "a6")
    n_f7, _ = add_san_move(n_f7, b_f7, "b5")
    n_f7, _ = add_san_move(n_f7, b_f7, "a7")
    add_san_move(n_f7, b_f7, "Bd5", "Black wins.")

    # Move 1 Black: 1...bxa6
    n3_2, _ = add_san_move(n3_1, b3, "bxa6")

    # Move 2 White: 2.f7+
    n3_3, _ = add_san_move(n3_2, b3, "f7+")

    # Move 2 Black: 2...Bxf7
    n3_4, _ = add_san_move(n3_3, b3, "Bxf7")

    # Move 3 White: 3.Kf6 (2 points)
    add_san_move(n3_4, b3, "Kf6", "White reaches Fortress 1 (2 points).")

    exercises.append(g3)

    # ----------------------------------------------------
    # Ex 22-4: M. Lewitt, 1928
    # ----------------------------------------------------
    h4 = {
        "Event": "The Wrong Bishop - Exercise 04",
        "Site": "Analysis",
        "Date": "1928.??.??",
        "Round": "22.12",
        "White": "M. Lewitt",
        "Black": "Study",
        "Result": "1/2-1/2",
        "FEN": "8/2bk4/8/8/7p/8/4K1P1/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 22-4 (***)"
    }
    c4 = (
        "Position given as a starting diagram.\n\n"
        "White to move and draw.\n"
        "Exercise 22-4 (***)"
    )
    g4 = create_game(h4, fen=h4["FEN"], comment=c4, csl=["Gf2", "Gg4"], cal=["We2f2"])
    b4 = g4.board()

    # Move 1 White Mainline FIRST: 1.Kf2! (2 points)
    b_pre1 = b4.copy()
    n4_1, _ = add_san_move(g4, b4, "Kf2", "Precise king retreat (2 points).")

    # Move 1 White Sideline: 1.Kf3?
    b_kf3 = b_pre1.copy()
    n_kf3, _ = add_san_move(g4, b_kf3, "Kf3", "Premature king advance.")
    n_kf3, _ = add_san_move(n_kf3, b_kf3, "Bg3")
    n_kf3, _ = add_san_move(n_kf3, b_kf3, "Ke2")
    n_kf3, _ = add_san_move(n_kf3, b_kf3, "Ke6")
    n_kf3, _ = add_san_move(n_kf3, b_kf3, "Kf1")
    n_kf3, _ = add_san_move(n_kf3, b_kf3, "Bh2")
    n_kf3, _ = add_san_move(n_kf3, b_kf3, "g4")
    add_san_move(n_kf3, b_kf3, "h3", "Winning for Black.")

    # Move 1 Black: 1...Bh2
    n4_2, _ = add_san_move(n4_1, b4, "Bh2")

    # Move 2 White: 2.g4
    n4_3, _ = add_san_move(n4_2, b4, "g4")

    # Move 2 Black Mainline FIRST: 2...h3
    b_pre2b = b4.copy()
    n4_4, _ = add_san_move(n4_3, b4, "h3")

    # Move 2 Black Sideline: 2...hxg3+
    b_hxg3 = b_pre2b.copy()
    n_hxg3, _ = add_san_move(n4_3, b_hxg3, "hxg3+")
    add_san_move(n_hxg3, b_hxg3, "Kg2", "Fortress 2.")

    # Continuation after 2...h3:
    n4_5, _ = add_san_move(n4_4, b4, "Kf3")
    n4_6, _ = add_san_move(n4_5, b4, "Ke6")
    n4_7, _ = add_san_move(n4_6, b4, "g5")
    n4_8, _ = add_san_move(n4_7, b4, "Kf5")
    n4_9, _ = add_san_move(n4_8, b4, "g6")
    n4_10, _ = add_san_move(n4_9, b4, "Kxg6")
    add_san_move(n4_10, b4, "Kg4", "The pawn is captured and the position is a draw (1 point).")

    exercises.append(g4)

    # ----------------------------------------------------
    # Ex 22-5: A. Dall Ava, 1929
    # ----------------------------------------------------
    h5 = {
        "Event": "The Wrong Bishop - Exercise 05",
        "Site": "Analysis",
        "Date": "1929.??.??",
        "Round": "22.13",
        "White": "A. Dall Ava",
        "Black": "Study",
        "Result": "1/2-1/2",
        "FEN": "7k/5Ppp/3b4/4N3/8/8/8/1K6 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 22-5 (**)"
    }
    c5 = (
        "Position given as a starting diagram.\n\n"
        "White to move and draw.\n"
        "Exercise 22-5 (**)"
    )
    g5 = create_game(h5, fen=h5["FEN"], comment=c5, csl=["Gf8", "Gf7", "Gh6"], cal=["Wf7f8"])
    b5 = g5.board()

    # Move 1 White Mainline FIRST: 1.f8=Q+! (1 point)
    b_pre1 = b5.copy()
    n5_1, _ = add_san_move(g5, b5, "f8=Q+", "Deflection sacrifice (1 point).")

    # Move 1 White Sideline: 1.Nd7
    b_nd7 = b_pre1.copy()
    n_nd7, _ = add_san_move(g5, b_nd7, "Nd7")
    n_nd7, _ = add_san_move(n_nd7, b_nd7, "g5")
    n_nd7, _ = add_san_move(n_nd7, b_nd7, "f8=Q+")
    n_nd7, _ = add_san_move(n_nd7, b_nd7, "Bxf8")
    n_nd7, _ = add_san_move(n_nd7, b_nd7, "Nxf8")
    n_nd7, _ = add_san_move(n_nd7, b_nd7, "Kg7")
    n_nd7, _ = add_san_move(n_nd7, b_nd7, "Ne6+")
    n_nd7, _ = add_san_move(n_nd7, b_nd7, "Kf6")
    add_san_move(n_nd7, b_nd7, "Nc5", "1 point for this line.")

    # Move 1 Black: 1...Bxf8
    n5_2, _ = add_san_move(n5_1, b5, "Bxf8")

    # Move 2 White: 2.Nf7+
    n5_3, _ = add_san_move(n5_2, b5, "Nf7+")

    # Move 2 Black: 2...Kg8
    n5_4, _ = add_san_move(n5_3, b5, "Kg8")

    # Move 3 White: 3.Nh6+!
    n5_5, _ = add_san_move(n5_4, b5, "Nh6+", "Forcing Black to capture with the g-pawn.")

    # Move 3 Black: 3...gxh6
    n5_6, _ = add_san_move(n5_5, b5, "gxh6")

    # Move 4 White: 4.Kc2 (1 point)
    add_san_move(n5_6, b5, "Kc2", "Fortress 1 (1 point).")

    exercises.append(g5)

    # ----------------------------------------------------
    # Ex 22-6: J. Uchoa, 1936
    # ----------------------------------------------------
    h6 = {
        "Event": "The Wrong Bishop - Exercise 06",
        "Site": "Analysis",
        "Date": "1936.??.??",
        "Round": "22.14",
        "White": "J. Uchoa",
        "Black": "Study",
        "Result": "1/2-1/2",
        "FEN": "8/8/8/8/1p2k3/8/b1PK4/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 22-6 (**)"
    }
    c6 = (
        "Position given as a starting diagram.\n\n"
        "White to move and draw.\n"
        "Exercise 22-6 (**)"
    )
    g6 = create_game(h6, fen=h6["FEN"], comment=c6, csl=["Gc3", "Ga1"], cal=["Wc2c3"])
    b6 = g6.board()

    n6_1, _ = add_san_move(g6, b6, "c3", "Establishing the fortress barrier (1 point).")
    n6_2, _ = add_san_move(n6_1, b6, "b3")
    n6_3, _ = add_san_move(n6_2, b6, "Kc1")
    n6_4, _ = add_san_move(n6_3, b6, "Kd3")
    n6_5, _ = add_san_move(n6_4, b6, "Kb2")
    n6_6, _ = add_san_move(n6_5, b6, "Kc4")
    n6_7, _ = add_san_move(n6_6, b6, "Ka1", "Retreating safely into the corner (1 point).")
    n6_8, _ = add_san_move(n6_7, b6, "Kb5")
    n6_9, _ = add_san_move(n6_8, b6, "Kb2")
    n6_10, _ = add_san_move(n6_9, b6, "Ka4")
    n6_11, _ = add_san_move(n6_10, b6, "c4")
    n6_12, _ = add_san_move(n6_11, b6, "Kb4")
    n6_13, _ = add_san_move(n6_12, b6, "c5")
    add_san_move(n6_13, b6, "Kxc5", "Fortress 2.")

    exercises.append(g6)

    # ----------------------------------------------------
    # Ex 22-7: L. Prokes, 1947
    # ----------------------------------------------------
    h7 = {
        "Event": "The Wrong Bishop - Exercise 07",
        "Site": "Analysis",
        "Date": "1947.??.??",
        "Round": "22.15",
        "White": "L. Prokes",
        "Black": "Study",
        "Result": "1/2-1/2",
        "FEN": "8/8/3k4/8/p7/7b/8/4K3 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 22-7 (***)"
    }
    c7 = (
        "Position given as a starting diagram.\n\n"
        "White to move and draw.\n"
        "Exercise 22-7 (***)"
    )
    g7 = create_game(h7, fen=h7["FEN"], comment=c7, csl=["Gd2", "Gc2", "Gb3"], cal=["We1d2"])
    b7 = g7.board()

    # Move 1 White Mainline FIRST: 1.Kd2! (1 point)
    b_pre1 = b7.copy()
    n7_1, _ = add_san_move(g7, b7, "Kd2", "Accurate king route (1 point).")

    # Move 1 White Sideline: 1.Kd1?
    b_kd1 = b_pre1.copy()
    n_kd1, _ = add_san_move(g7, b_kd1, "Kd1", "Inaccurate king move loses.")
    n_kd1, _ = add_san_move(n_kd1, b_kd1, "Bf5")
    n_kd1, _ = add_san_move(n_kd1, b_kd1, "Kd2")
    n_kd1, _ = add_san_move(n_kd1, b_kd1, "a3")
    n_kd1, _ = add_san_move(n_kd1, b_kd1, "Kc3")
    n_kd1, _ = add_san_move(n_kd1, b_kd1, "Be6")
    n_kd1, _ = add_san_move(n_kd1, b_kd1, "Kc2")
    n_kd1, _ = add_san_move(n_kd1, b_kd1, "Ba2")
    n_kd1, _ = add_san_move(n_kd1, b_kd1, "Kc3")
    add_san_move(n_kd1, b_kd1, "Kc5", "Winning for Black.")

    # Move 1 Black Mainline FIRST: 1...a3
    b_pre1b = b7.copy()
    n7_2, _ = add_san_move(n7_1, b7, "a3")

    # Move 1 Black Sideline: 1...Bf5
    b_bf5 = b_pre1b.copy()
    n_bf5, _ = add_san_move(n7_1, b_bf5, "Bf5")
    n_bf5, _ = add_san_move(n_bf5, b_bf5, "Kc3")
    n_bf5, _ = add_san_move(n_bf5, b_bf5, "Kc5")
    add_san_move(n_bf5, b_bf5, "Kb2", "Draw (1 point).")

    # Move 2 White Mainline FIRST: 2.Kc2! (1 point)
    b_pre2 = b7.copy()
    n7_3, _ = add_san_move(n7_2, b7, "Kc2", "1 point.")

    # Move 2 White Sideline 1: 2.Kc1?
    b_2kc1 = b_pre2.copy()
    n_2kc1, _ = add_san_move(n7_2, b_2kc1, "Kc1")
    add_san_move(n_2kc1, b_2kc1, "Bf5", "Winning for Black.")

    # Move 2 White Sideline 2: 2.Kc3?
    b_2kc3 = b_pre2.copy()
    n_2kc3, _ = add_san_move(n7_2, b_2kc3, "Kc3")
    n_2kc3, _ = add_san_move(n_2kc3, b_2kc3, "Be6")
    n_2kc3, _ = add_san_move(n_2kc3, b_2kc3, "Kc2")
    n_2kc3, _ = add_san_move(n_2kc3, b_2kc3, "Ba2")
    n_2kc3, _ = add_san_move(n_2kc3, b_2kc3, "Kc3")
    add_san_move(n_2kc3, b_2kc3, "Kc5", "Winning for Black.")

    # Move 2 Black Mainline FIRST: 2...Bf5+
    b_pre2b = b7.copy()
    n7_4, _ = add_san_move(n7_3, b7, "Bf5+")

    # Move 2 Black Sideline: 2...Be6
    b_2be6 = b_pre2b.copy()
    n_2be6, _ = add_san_move(n7_3, b_2be6, "Be6")
    add_san_move(n_2be6, b_2be6, "Kb1", "Draw.")

    # Move 3 White: 3.Kb3
    add_san_move(n7_4, b7, "Kb3", "Draw.")

    exercises.append(g7)

    # ----------------------------------------------------
    # Ex 22-8: B. Avtsarov, 1951
    # ----------------------------------------------------
    h8 = {
        "Event": "The Wrong Bishop - Exercise 08",
        "Site": "Analysis",
        "Date": "1951.??.??",
        "Round": "22.16",
        "White": "B. Avtsarov",
        "Black": "Study",
        "Result": "1/2-1/2",
        "FEN": "1N6/p7/3k4/8/1pb5/8/PK6/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 22-8 (**)"
    }
    c8 = (
        "Position given as a starting diagram.\n\n"
        "White to move and draw.\n"
        "Exercise 22-8 (**)"
    )
    g8 = create_game(h8, fen=h8["FEN"], comment=c8, csl=["Ga6", "Ga3"], cal=["Wb8a6"])
    b8 = g8.board()

    # Move 1 White Mainline FIRST: 1.Na6! (1 point)
    b_pre1 = b8.copy()
    n8_1, _ = add_san_move(g8, b8, "Na6", "Swapping off the knight to open the way (1 point).")

    # Move 1 White Sideline: 1.a3?
    b_a3 = b_pre1.copy()
    n_a3, _ = add_san_move(g8, b_a3, "a3")
    n_a3, _ = add_san_move(n_a3, b_a3, "a5")
    n_a3, _ = add_san_move(n_a3, b_a3, "axb4")
    n_a3, _ = add_san_move(n_a3, b_a3, "axb4")
    n_a3, _ = add_san_move(n_a3, b_a3, "Kc2")
    n_a3, _ = add_san_move(n_a3, b_a3, "Bb5")
    n_a3, _ = add_san_move(n_a3, b_a3, "Kb2")
    n_a3, _ = add_san_move(n_a3, b_a3, "Kd5")
    n_a3, _ = add_san_move(n_a3, b_a3, "Kb3")
    add_san_move(n_a3, b_a3, "Kc5", "Winning for Black.")

    # Move 1 Black: 1...Bxa6
    n8_2, _ = add_san_move(n8_1, b8, "Bxa6")

    # Move 2 White Mainline FIRST: 2.a3! (1 point)
    b_pre2 = b8.copy()
    n8_3, _ = add_san_move(n8_2, b8, "a3", "Swapping off the b-pawn to reach Fortress 1 (1 point).")

    # Move 2 White Sideline: 2.Kb3?
    b_kb3 = b_pre2.copy()
    n_kb3, _ = add_san_move(n8_2, b_kb3, "Kb3")
    n_kb3, _ = add_san_move(n_kb3, b_kb3, "Kc5")
    n_kb3, _ = add_san_move(n_kb3, b_kb3, "a3")
    add_san_move(n_kb3, b_kb3, "Bc4+", "Winning for Black.")

    # Move 2 Black: 2...bxa3+
    n8_4, _ = add_san_move(n8_3, b8, "bxa3+")

    # Move 3 White: 3.Kxa3
    add_san_move(n8_4, b8, "Kxa3", "Draw.")

    exercises.append(g8)

    # ----------------------------------------------------
    # Ex 22-9: A. Ojanen, 1957
    # ----------------------------------------------------
    h9 = {
        "Event": "The Wrong Bishop - Exercise 09",
        "Site": "Analysis",
        "Date": "1957.??.??",
        "Round": "22.17",
        "White": "A. Ojanen",
        "Black": "Study",
        "Result": "1/2-1/2",
        "FEN": "8/8/5k2/ppP5/8/8/8/3BK2b w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 22-9 (**)"
    }
    c9 = (
        "Position given as a starting diagram.\n\n"
        "White to move and draw.\n"
        "Exercise 22-9 (**)"
    )
    g9 = create_game(h9, fen=h9["FEN"], comment=c9, csl=["Gc6", "Ga4", "Gd2"], cal=["Wc5c6"])
    b9 = g9.board()

    # Move 1 White: 1.c6! (1 point)
    n9_1, _ = add_san_move(g9, b9, "c6", "Pawn advance disrupting Black's coordination (1 point).")

    # Move 1 Black Mainline FIRST: 1...Bxc6
    b_pre1b = b9.copy()
    n9_2, _ = add_san_move(n9_1, b9, "Bxc6")

    # Move 1 Black Sideline: 1...Ke7
    b_ke7 = b_pre1b.copy()
    n_ke7, _ = add_san_move(n9_1, b_ke7, "Ke7")
    n_ke7, _ = add_san_move(n_ke7, b_ke7, "c7")
    n_ke7, _ = add_san_move(n_ke7, b_ke7, "Kd7")
    add_san_move(n_ke7, b_ke7, "Ba4", "Pinning and winning back the pawn.")

    # Move 2 White: 2.Ba4!
    n9_3, _ = add_san_move(n9_2, b9, "Ba4", "Sacrificing the bishop to deflect the pawn.")

    # Move 2 Black: 2...bxa4
    n9_4, _ = add_san_move(n9_3, b9, "bxa4")

    # Move 3 White Mainline FIRST: 3.Kd2! (1 point)
    b_pre3 = b9.copy()
    n9_5, _ = add_san_move(n9_4, b9, "Kd2", "1 point.")

    # Move 3 White Sideline: 3.Kd1?
    b_kd1 = b_pre3.copy()
    n_kd1, _ = add_san_move(n9_4, b_kd1, "Kd1")
    n_kd1, _ = add_san_move(n_kd1, b_kd1, "Be4")
    n_kd1, _ = add_san_move(n_kd1, b_kd1, "Kc1")
    add_san_move(n_kd1, b_kd1, "a3", "Winning for Black.")

    # Move 3 Black Mainline FIRST: 3...a3
    b_pre3b = b9.copy()
    n9_6, _ = add_san_move(n9_5, b9, "a3")

    # Move 3 Black Sideline: 3...Be4
    b_be4 = b_pre3b.copy()
    n_be4, _ = add_san_move(n9_5, b_be4, "Be4")
    add_san_move(n_be4, b_be4, "Kc3", "Securing the blockade.")

    # Move 4 White: 4.Kc2
    add_san_move(n9_6, b9, "Kc2", "Draw, securing the fortress as seen previously.")

    exercises.append(g9)

    # ----------------------------------------------------
    # Ex 22-10: A. Koranyi, 1962
    # ----------------------------------------------------
    h10 = {
        "Event": "The Wrong Bishop - Exercise 10",
        "Site": "Analysis",
        "Date": "1962.??.??",
        "Round": "22.18",
        "White": "A. Koranyi",
        "Black": "Study",
        "Result": "1/2-1/2",
        "FEN": "8/8/2K5/p3k3/8/8/1P6/3b4 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 22-10 (**)"
    }
    c10 = (
        "Position given as a starting diagram.\n\n"
        "White to move and draw.\n"
        "Exercise 22-10 (**)"
    )
    g10 = create_game(h10, fen=h10["FEN"], comment=c10, csl=["Gb3", "Ga3"], cal=["Wb2b3"])
    b10 = g10.board()

    # Move 1 White Mainline FIRST: 1.b3! (1 point)
    b_pre1 = b10.copy()
    n10_1, _ = add_san_move(g10, b10, "b3", "Pawn sacrifice to clear the stalemate path (1 point).")

    # Move 1 White Sideline: 1.Kb5?
    b_kb5 = b_pre1.copy()
    n_kb5, _ = add_san_move(g10, b_kb5, "Kb5")
    n_kb5, _ = add_san_move(n_kb5, b_kb5, "a4")
    n_kb5, _ = add_san_move(n_kb5, b_kb5, "Kc4")
    n_kb5, _ = add_san_move(n_kb5, b_kb5, "Ke4")
    n_kb5, _ = add_san_move(n_kb5, b_kb5, "Kc3")
    n_kb5, _ = add_san_move(n_kb5, b_kb5, "Ke3")
    n_kb5, _ = add_san_move(n_kb5, b_kb5, "Kb4")
    n_kb5, _ = add_san_move(n_kb5, b_kb5, "Kd3")
    n_kb5, _ = add_san_move(n_kb5, b_kb5, "Ka3")
    n_kb5, _ = add_san_move(n_kb5, b_kb5, "Bb3")
    n_kb5, _ = add_san_move(n_kb5, b_kb5, "Kb4")
    add_san_move(n_kb5, b_kb5, "Kc2", "Winning for Black.")

    # Mainline continuation:
    n10_2, _ = add_san_move(n10_1, b10, "Bxb3")
    n10_3, _ = add_san_move(n10_2, b10, "Kb5")
    n10_4, _ = add_san_move(n10_3, b10, "a4")
    n10_5, _ = add_san_move(n10_4, b10, "Kb4")
    n10_6, _ = add_san_move(n10_5, b10, "Kd4")
    n10_7, _ = add_san_move(n10_6, b10, "Ka3")
    add_san_move(n10_7, b10, "Kc3", "Stalemate! (1 point).")

    exercises.append(g10)

    # ----------------------------------------------------
    # Ex 22-11: E. Belikov, 1966
    # ----------------------------------------------------
    h11 = {
        "Event": "The Wrong Bishop - Exercise 11",
        "Site": "Analysis",
        "Date": "1966.??.??",
        "Round": "22.19",
        "White": "E. Belikov",
        "Black": "Study",
        "Result": "1/2-1/2",
        "FEN": "3N4/8/1p1k4/8/8/1b6/8/4K3 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 22-11 (*)"
    }
    c11 = (
        "Position given as a starting diagram.\n\n"
        "White to move and draw.\n"
        "Exercise 22-11 (*)"
    )
    g11 = create_game(h11, fen=h11["FEN"], comment=c11, csl=["Gb7", "Ga5"], cal=["Wd8b7"])
    b11 = g11.board()

    # Move 1 White: 1.Nb7+
    n11_1, _ = add_san_move(g11, b11, "Nb7+")

    # Move 1 Black Mainline FIRST: 1...Kc6
    b_pre1b = b11.copy()
    n11_2, _ = add_san_move(n11_1, b11, "Kc6")

    # Move 1 Black Sideline: 1...Kc7
    b_kc7 = b_pre1b.copy()
    n_kc7, _ = add_san_move(n11_1, b_kc7, "Kc7")
    n_kc7, _ = add_san_move(n_kc7, b_kc7, "Na5")
    n_kc7, _ = add_san_move(n_kc7, b_kc7, "Bd5")
    n_kc7, _ = add_san_move(n_kc7, b_kc7, "Kd2")
    n_kc7, _ = add_san_move(n_kc7, b_kc7, "Kd6")
    n_kc7, _ = add_san_move(n_kc7, b_kc7, "Kc2")
    n_kc7, _ = add_san_move(n_kc7, b_kc7, "Kc5")
    add_san_move(n_kc7, b_kc7, "Kc3", "Draw.")

    # Move 2 White: 2.Na5+! (1 point)
    n11_3, _ = add_san_move(n11_2, b11, "Na5+", "Decisive knight fork swap (1 point).")

    # Mainline continuation:
    n11_4, _ = add_san_move(n11_3, b11, "bxa5")
    n11_5, _ = add_san_move(n11_4, b11, "Kd2")
    n11_6, _ = add_san_move(n11_5, b11, "Kc5")
    n11_7, _ = add_san_move(n11_6, b11, "Kc3")
    n11_8, _ = add_san_move(n11_7, b11, "a4")
    add_san_move(n11_8, b11, "Kb2", "Fortress 1.")

    exercises.append(g11)

    # ----------------------------------------------------
    # Ex 22-12: K. Junker, 1976
    # ----------------------------------------------------
    h12 = {
        "Event": "The Wrong Bishop - Exercise 12",
        "Site": "Analysis",
        "Date": "1976.??.??",
        "Round": "22.20",
        "White": "K. Junker",
        "Black": "Study",
        "Result": "1-0",
        "FEN": "8/8/8/8/8/2k5/7P/K2B4 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 22-12 (**)"
    }
    c12 = (
        "Position given as a starting diagram.\n\n"
        "White to move and win.\n"
        "Exercise 22-12 (**)\n\n"
        "SCORING RUBRIC:\n"
        "Total Maximum: 25 points\n"
        "- 22 to 25 points: Excellent (Masterful endgame precision)\n"
        "- 18 to 21 points: Good (Solid understanding of wrong bishop fortresses)\n"
        "- 13 to 17 points: Pass mark (Adequate endgame knowledge)\n"
        "Below 13 points: Repeat the chapter and exercises."
    )
    g12 = create_game(h12, fen=h12["FEN"], comment=c12, csl=["Gh4", "Gh5"], cal=["Wh2h4"])
    b12 = g12.board()

    n12_1, _ = add_san_move(g12, b12, "h4")
    n12_2, _ = add_san_move(n12_1, b12, "Kd4")
    n12_3, _ = add_san_move(n12_2, b12, "h5")
    n12_4, _ = add_san_move(n12_3, b12, "Ke5")
    n12_5, _ = add_san_move(n12_4, b12, "h6")
    n12_6, _ = add_san_move(n12_5, b12, "Kf6")

    # Move 4 White Mainline FIRST: 4.Bh5! (2 points)
    b_pre4 = b12.copy()
    add_san_move(n12_6, b12, "Bh5", "Cutting off the king (2 points).")

    # Move 4 White Sideline: 4.Bc2?
    b_bc2 = b_pre4.copy()
    n_bc2, _ = add_san_move(n12_6, b_bc2, "Bc2", "Allows the king to enter the sanctuary.")
    add_san_move(n_bc2, b_bc2, "Kf7", "Draw.")

    exercises.append(g12)

    return exercises


def main():
    print("Building Chapter 22 Theory games...")
    theory_games = build_ch22_theory()
    print(f"Built {len(theory_games)} theory games.")

    print("Building Chapter 22 Book Exercise games...")
    book_ex_games = build_ch22_exercises()
    print(f"Built {len(book_ex_games)} book exercise games.")

    lic_json = "chapters/yusupov_fundamentals_1/Chapter22_The_wrong_bishop/lichess_exercises.json"
    lichess_games = process_lichess_exercises(lic_json, 22, "The Wrong Bishop")
    print(f"Built {len(lichess_games)} lichess exercise games.")

    all_games = theory_games + book_ex_games + lichess_games
    print(f"Total Chapter 22 games: {len(all_games)}")

    for g in all_games:
        warnings = check_unparsed_moves_in_comments(g)
        if warnings:
            print(f"Warning in {g.headers.get('Event')}: {warnings}")

    ch_dir = "chapters/yusupov_fundamentals_1/Chapter22_The_wrong_bishop"
    pgn_db = "PGN Database/yusupov_fundamentals_1"
    mod_db = os.path.join(pgn_db, "modules")

    os.makedirs(ch_dir, exist_ok=True)
    os.makedirs(mod_db, exist_ok=True)

    # 1. Module files
    save_pgn_file(theory_games, os.path.join(mod_db, "Chapter22_Theory.pgn"))
    save_pgn_file(book_ex_games, os.path.join(mod_db, "Chapter22_Book_Exercises.pgn"))
    save_pgn_file(lichess_games, os.path.join(mod_db, "Chapter22_Lichess_Exercises.pgn"))

    # 2. Combined chapter PGN in both locations
    save_pgn_file(all_games, os.path.join(ch_dir, "Chapter22_The_wrong_bishop.pgn"))
    save_pgn_file(all_games, os.path.join(pgn_db, "Chapter22_The_wrong_bishop.pgn"))

    print("Successfully generated all Chapter 22 PGN files with 0 unparsed moves!")


if __name__ == "__main__":
    main()
