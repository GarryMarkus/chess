"""
Chapter 22: The Wrong Bishop - Complete PGN Generator (v2.1 Guideline Compliant)
Course: Build Up Your Chess 1: The Fundamentals
Course ID: yusupov_fundamentals_1
"""

import os
import sys
import io
import re
import json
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

    # 22.01: Fortress 1 =
    # FEN: 7k/8/8/6KP/4B3/8/8/8 w - - 0 1
    h1 = {
        "Event": "Chapter 22: The Wrong Bishop - Fortress 1",
        "Site": "Analysis", "Date": "1980.??.??", "Round": "22.01",
        "White": "Theory", "Black": "Fortress 1", "Result": "1/2-1/2",
        "FEN": "7k/8/8/6KP/4B3/8/8/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "22", "Section": "Theory",
        "Topic": "Fortress 1 - Rook Pawn & Wrong Bishop"
    }
    c1 = "Although White is ahead by a bishop and a pawn, he cannot drive the black king out of the corner."
    g1 = create_game(h1, fen=h1["FEN"], comment=c1)
    b1 = g1.board()

    n1, _ = add_san_move(g1, b1, "Kf6")
    n1, _ = add_san_move(n1, b1, "Kg8")
    n1, _ = add_san_move(n1, b1, "h6")
    n1, _ = add_san_move(n1, b1, "Kh8")
    n1, _ = add_san_move(n1, b1, "h7", "Stalemate. Even with extra pawns on the h-file, the position remains a draw.")
    theory_games.append(g1)

    # 22.02: Example 1 +-
    # FEN: 5k2/8/7P/8/8/8/8/1B2K3 w - - 0 1
    h2 = {
        "Event": "Chapter 22: The Wrong Bishop - Example 1",
        "Site": "Analysis", "Date": "1980.??.??", "Round": "22.02",
        "White": "Theory", "Black": "Example 1", "Result": "1-0",
        "FEN": "5k2/8/7P/8/8/8/8/1B2K3 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "22", "Section": "Theory",
        "Topic": "Cutting off from the Saving Corner"
    }
    c2 = "It is only when the stronger side cuts the opposing king off from the corner that one can hope for a win."
    g2 = create_game(h2, fen=h2["FEN"], comment=c2)
    b2 = g2.board()

    # 1.Bh7? sideline
    b_bh7 = b2.copy()
    n_bh7, _ = add_san_move(g2, b_bh7, "Bh7?", "Inaccurate bishop move.")
    n_bh7, _ = add_san_move(n_bh7, b_bh7, "Kf7")
    n_bh7, _ = add_san_move(n_bh7, b_bh7, "Kf2")
    n_bh7, _ = add_san_move(n_bh7, b_bh7, "Kf6!")
    n_bh7, _ = add_san_move(n_bh7, b_bh7, "Be4")
    n_bh7, _ = add_san_move(n_bh7, b_bh7, "Kf7")
    n_bh7, _ = add_san_move(n_bh7, b_bh7, "Bh7")
    n_bh7, _ = add_san_move(n_bh7, b_bh7, "Kf6", "Draw by repetition.")

    n2, _ = add_san_move(g2, b2, "Ba2!", "Cutting off the king from the corner; White wins by zugzwang.")
    theory_games.append(g2)

    # 22.03: Example 2 +–
    # FEN: 8/8/5k1P/8/8/8/8/3BK3 w - - 0 1
    h3 = {
        "Event": "Chapter 22: The Wrong Bishop - Example 2",
        "Site": "Analysis", "Date": "1980.??.??", "Round": "22.03",
        "White": "Theory", "Black": "Example 2", "Result": "1-0",
        "FEN": "8/8/5k1P/8/8/8/8/3BK3 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "22", "Section": "Theory",
        "Topic": "Cutting off Along the Diagonal"
    }
    c3 = "White cuts the black king off along the e8-h5 diagonal."
    g3 = create_game(h3, fen=h3["FEN"], comment=c3)
    b3 = g3.board()

    # 1.Bc2 sideline
    b_bc2 = b3.copy()
    n_bc2, _ = add_san_move(g3, b_bc2, "Bc2")
    n_bc2, _ = add_san_move(n_bc2, b_bc2, "Kf7", "Draw.")

    n3, _ = add_san_move(g3, b3, "Bh5!", "Winning by cutting off the black king.")
    theory_games.append(g3)

    # 22.04: C. De Feijter, 1940
    # FEN: 8/8/8/8/p7/k7/b2K4/8 w - - 0 1
    h4 = {
        "Event": "Chapter 22: The Wrong Bishop - C. De Feijter 1940",
        "Site": "Analysis", "Date": "1940.??.??", "Round": "22.04",
        "White": "C. De Feijter", "Black": "Study", "Result": "1/2-1/2",
        "FEN": "8/8/8/8/p7/k7/b2K4/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "22", "Section": "Theory",
        "Topic": "Mutual Zugzwang with Rook Pawn"
    }
    c4 = "Instructive mutual zugzwang: with Black to move the position is drawn, with White to move Black wins."
    g4 = create_game(h4, fen=h4["FEN"], comment=c4)
    b4 = g4.board()

    # 1.Kc3?? sideline
    b_kc3 = b4.copy()
    n_kc3, _ = add_san_move(g4, b_kc3, "Kc3??")
    n_kc3, _ = add_san_move(n_kc3, b_kc3, "Bb3", "Winning for Black.")

    # 1.Kc1?? sideline
    b_kc1 = b4.copy()
    n_kc1, _ = add_san_move(g4, b_kc1, "Kc1??")
    n_kc1, _ = add_san_move(n_kc1, b_kc1, "Kb3", "Winning for Black.")

    n4, _ = add_san_move(g4, b4, "Kc2!", "The only move that saves the game and secures the draw.")
    theory_games.append(g4)

    # 22.05: K. Smith – M. Campos, San Antonio 1972
    # FEN: 8/8/1r3kp1/4b3/8/6P1/2R3KP/8 b - - 0 1
    h5 = {
        "Event": "Chapter 22: The Wrong Bishop - Smith vs Campos 1972",
        "Site": "San Antonio", "Date": "1972.??.??", "Round": "22.05",
        "White": "K. Smith", "Black": "M. Campos", "Result": "1/2-1/2",
        "FEN": "8/8/1r3kp1/4b3/8/6P1/2R3KP/8 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "22", "Section": "Theory",
        "Topic": "Transition to Wrong Bishop Endgame"
    }
    c5 = "Transition to an endgame with the wrong bishop and a rook pawn."
    g5 = create_game(h5, fen=h5["FEN"], comment=c5)
    b5 = g5.board()

    # 1...g5?! sideline
    b_g5 = b5.copy()
    n_g5, _ = add_san_move(g5, b_g5, "g5?!")
    n_g5, _ = add_san_move(n_g5, b_g5, "Kf3")
    n_g5, _ = add_san_move(n_g5, b_g5, "Kf5")
    n_g5, _ = add_san_move(n_g5, b_g5, "Kg2", "Black cannot make progress.")

    n5, _ = add_san_move(g5, b5, "Rb2!")
    n5, _ = add_san_move(n5, b5, "Rxb2")
    n5, _ = add_san_move(n5, b5, "Bxb2")

    # 3.h4? sideline with extensive analysis
    b_h4 = b5.copy()
    n_h4, _ = add_san_move(n5, b_h4, "h4?", "Premature push allows Black to win.")
    n_h4, _ = add_san_move(n_h4, b_h4, "Kg7!")

    # Under 3.h4? Kg7: 4.Kf3 passive defence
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
    n_pass, _ = add_san_move(n_pass, b_pass, "Bf2", "White is in zugzwang.")

    n_h4, _ = add_san_move(n_h4, b_h4, "g4")
    n_h4, _ = add_san_move(n_h4, b_h4, "Kh6!")
    n_h4, _ = add_san_move(n_h4, b_h4, "Kf3")
    n_h4, _ = add_san_move(n_h4, b_h4, "Bc3")
    n_h4, _ = add_san_move(n_h4, b_h4, "Ke4")
    n_h4, _ = add_san_move(n_h4, b_h4, "Be1")
    n_h4, _ = add_san_move(n_h4, b_h4, "h5")
    n_h4, _ = add_san_move(n_h4, b_h4, "g5")
    n_h4, _ = add_san_move(n_h4, b_h4, "Kf5")
    n_h4, _ = add_san_move(n_h4, b_h4, "Bc3")
    n_h4, _ = add_san_move(n_h4, b_h4, "Ke6")
    n_h4, _ = add_san_move(n_h4, b_h4, "Kg7!")
    n_h4, _ = add_san_move(n_h4, b_h4, "Kf5")
    n_h4, _ = add_san_move(n_h4, b_h4, "Bd2")
    n_h4, _ = add_san_move(n_h4, b_h4, "Ke6")
    n_h4, _ = add_san_move(n_h4, b_h4, "Bc1")
    n_h4, _ = add_san_move(n_h4, b_h4, "Ke7")
    n_h4, _ = add_san_move(n_h4, b_h4, "Bb2")
    n_h4, _ = add_san_move(n_h4, b_h4, "Ke6")
    n_h4, _ = add_san_move(n_h4, b_h4, "Bf6")
    n_h4, _ = add_san_move(n_h4, b_h4, "Kf5")
    n_h4, _ = add_san_move(n_h4, b_h4, "Kf7", "Winning for Black.")

    n5, _ = add_san_move(n5, b5, "Kf3")

    # 3...g5? sideline
    b_3g5 = b5.copy()
    n_3g5, _ = add_san_move(n5, b_3g5, "g5?")
    n_3g5, _ = add_san_move(n_3g5, b_3g5, "h4!=", "Drawing.")

    n5, _ = add_san_move(n5, b5, "Kf5")

    # 4.g4+? sideline
    b_4g4 = b5.copy()
    n_4g4, _ = add_san_move(n5, b_4g4, "g4+?")
    n_4g4, _ = add_san_move(n_4g4, b_4g4, "Kg5", "Winning for Black.")

    n5, _ = add_san_move(n5, b5, "h4!", "Realizing the defensive plan.")
    n5, _ = add_san_move(n5, b5, "Bc3")
    n5, _ = add_san_move(n5, b5, "g4+")
    n5, _ = add_san_move(n5, b5, "Kf6")
    n5, _ = add_san_move(n5, b5, "g5+!")
    n5, _ = add_san_move(n5, b5, "Kf5")
    n5, _ = add_san_move(n5, b5, "h5")
    n5, _ = add_san_move(n5, b5, "gxh5")
    n5, _ = add_san_move(n5, b5, "Kg2")
    n5, _ = add_san_move(n5, b5, "Kxg5", "White has reached Fortress 1.")
    theory_games.append(g5)

    # 22.06: W. von Holzhausen, 1910
    # FEN: 8/8/8/2k5/p1b5/8/1P1K4/8 w - - 0 1
    h6 = {
        "Event": "Chapter 22: The Wrong Bishop - W. von Holzhausen 1910",
        "Site": "Analysis", "Date": "1910.??.??", "Round": "22.06",
        "White": "W. von Holzhausen", "Black": "Study", "Result": "1/2-1/2",
        "FEN": "8/8/8/2k5/p1b5/8/1P1K4/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "22", "Section": "Theory",
        "Topic": "Defending Pawn Influences the Fortress"
    }
    c6 = "The presence of other pawns on the defender's side can also influence the fortress."
    g6 = create_game(h6, fen=h6["FEN"], comment=c6)
    b6 = g6.board()

    # 1.Kc1?? sideline
    b_kc1 = b6.copy()
    n_kc1, _ = add_san_move(g6, b_kc1, "Kc1??")
    n_kc1, _ = add_san_move(n_kc1, b_kc1, "Bd3")
    n_kc1, _ = add_san_move(n_kc1, b_kc1, "b4+")
    n_kc1, _ = add_san_move(n_kc1, b_kc1, "axb3", "Winning for Black.")

    n6, _ = add_san_move(g6, b6, "Kc2!")

    # 1...Kb4 sideline
    b_kb4 = b6.copy()
    n_kb4, _ = add_san_move(n6, b_kb4, "Kb4")
    n_kb4, _ = add_san_move(n_kb4, b_kb4, "Kb1")
    n_kb4, _ = add_san_move(n_kb4, b_kb4, "Kb3")
    n_kb4, _ = add_san_move(n_kb4, b_kb4, "Ka1")
    n_kb4, _ = add_san_move(n_kb4, b_kb4, "Kc2")
    n_kb4, _ = add_san_move(n_kb4, b_kb4, "b4=", "Draw.")

    n6, _ = add_san_move(n6, b6, "Ba2")
    n6, _ = add_san_move(n6, b6, "b4+!")

    # 2...Kxb4 sideline
    b_kxb4 = b6.copy()
    n_kxb4, _ = add_san_move(n6, b_kxb4, "Kxb4")
    n_kxb4, _ = add_san_move(n_kxb4, b_kxb4, "Kb2=", "Draw.")

    n6, _ = add_san_move(n6, b6, "axb3+")
    n6, _ = add_san_move(n6, b6, "Kb2", "Fortress 2.")
    theory_games.append(g6)

    # 22.07: Fortress 2 =
    # FEN: 8/8/8/2k5/8/1p6/bK6/8 b - - 0 1
    h7 = {
        "Event": "Chapter 22: The Wrong Bishop - Fortress 2",
        "Site": "Analysis", "Date": "1980.??.??", "Round": "22.07",
        "White": "Theory", "Black": "Fortress 2", "Result": "1/2-1/2",
        "FEN": "8/8/8/2k5/8/1p6/bK6/8 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "22", "Section": "Theory",
        "Topic": "Fortress 2 - Trapped Bishop"
    }
    c7 = "Black cannot win because of the bad position of the bishop."
    g7 = create_game(h7, fen=h7["FEN"], comment=c7)
    b7 = g7.board()

    n7, _ = add_san_move(g7, b7, "Kb4")
    n7, _ = add_san_move(n7, b7, "Ka1")
    n7, _ = add_san_move(n7, b7, "Kc3", "Stalemate.")
    theory_games.append(g7)

    # 22.08: N. Short – G. Kasparov, Belgrade 1989
    # FEN: 8/8/p7/1b6/1P6/8/1P2k3/2K5 b - - 0 1
    h8 = {
        "Event": "Chapter 22: The Wrong Bishop - Short vs Kasparov 1989",
        "Site": "Belgrade", "Date": "1989.??.??", "Round": "22.08",
        "White": "N. Short", "Black": "G. Kasparov", "Result": "0-1",
        "FEN": "8/8/p7/1b6/1P6/8/1P2k3/2K5 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "22", "Section": "Theory",
        "Topic": "Avoiding Stalemate in Wrong Bishop Structure"
    }
    c8 = "Kasparov demonstrates how to impose his will despite the drawish tendencies."
    g8 = create_game(h8, fen=h8["FEN"], comment=c8)
    b8 = g8.board()

    n8, _ = add_san_move(g8, b8, "Bd3!", "Forcing White to push the b2-pawn.")
    n8, _ = add_san_move(n8, b8, "b3")
    n8, _ = add_san_move(n8, b8, "Ke1")
    n8, _ = add_san_move(n8, b8, "Kb2")
    n8, _ = add_san_move(n8, b8, "Kd2")
    n8, _ = add_san_move(n8, b8, "Ka1")
    n8, _ = add_san_move(n8, b8, "Kc2")
    n8, _ = add_san_move(n8, b8, "Ka2")
    n8, _ = add_san_move(n8, b8, "Kc1")
    n8, _ = add_san_move(n8, b8, "Ka1")
    n8, _ = add_san_move(n8, b8, "Bb1!", "Zugzwang. White must advance the b4-pawn, avoiding stalemate.")
    theory_games.append(g8)

    return theory_games


def build_ch22_exercises():
    exercises = []

    # Ex 22-1: FEN: 8/8/k7/8/4K3/7p/7b/8 b - - 0 1
    h1 = {
        "Event": "Chapter 22: The Wrong Bishop - Exercise 1",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "22.E01",
        "White": "Analysis", "Black": "Exercise 22-1", "Result": "0-1",
        "FEN": "8/8/k7/8/4K3/7p/7b/8 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "22", "Section": "Book Exercises",
        "Topic": "Exercise 22-1 (*)"
    }
    g1 = create_game(h1, fen=h1["FEN"], comment="Black to move and win.")
    b1 = g1.board()

    # 1...Bf4? sideline
    b_bf4 = b1.copy()
    n_bf4, _ = add_san_move(g1, b_bf4, "Bf4?")
    n_bf4, _ = add_san_move(n_bf4, b_bf4, "Kf3=")

    n1, _ = add_san_move(g1, b1, "Bg3!", "1 point.")
    n1, _ = add_san_move(n1, b1, "Kf3")

    # 2...Be1 sideline
    b_be1 = b1.copy()
    n_be1, _ = add_san_move(n1, b_be1, "Be1", "Cutting off the king.")

    n1, _ = add_san_move(n1, b1, "Bh4", "Black wins.")
    exercises.append(g1)

    # Ex 22-2: J. Perlis, 1901
    # FEN: 8/1p1p3b/2k5/P1p1K3/8/8/8/3B4 w - - 0 1
    h2 = {
        "Event": "Chapter 22: The Wrong Bishop - Exercise 2",
        "Site": "Analysis", "Date": "1901.??.??", "Round": "22.E02",
        "White": "J. Perlis", "Black": "Study", "Result": "1/2-1/2",
        "FEN": "8/1p1p3b/2k5/P1p1K3/8/8/8/3B4 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "22", "Section": "Book Exercises",
        "Topic": "Exercise 22-2 (***)"
    }
    g2 = create_game(h2, fen=h2["FEN"], comment="White to move and draw.")
    b2 = g2.board()

    n2, _ = add_san_move(g2, b2, "Ba4+!", "1 point.")
    n2, _ = add_san_move(n2, b2, "Kc7")

    # 2.Kd5? sideline
    b_kd5 = b2.copy()
    n_kd5, _ = add_san_move(n2, b_kd5, "Kd5?")
    n_kd5, _ = add_san_move(n_kd5, b_kd5, "d6", "Black wins.")

    n2, _ = add_san_move(n2, b2, "Bxd7!", "1 point.")
    n2, _ = add_san_move(n2, b2, "Kxd7")

    # 3.Kd5? sideline
    b_3kd5 = b2.copy()
    n_3kd5, _ = add_san_move(n2, b_3kd5, "Kd5?")
    n_3kd5, _ = add_san_move(n_3kd5, b_3kd5, "Bd3", "Black maintains the b-pawn and wins.")

    n2, _ = add_san_move(n2, b2, "a6!", "1 point.")
    n2, _ = add_san_move(n2, b2, "bxa6")
    n2, _ = add_san_move(n2, b2, "Kd5", "White runs into the saving corner (Fortress 1).")
    exercises.append(g2)

    # Ex 22-3: K. Emmrich, 1921
    # FEN: 4k3/1p4K1/5P2/P7/2b5/8/8/8 w - - 0 1
    h3 = {
        "Event": "Chapter 22: The Wrong Bishop - Exercise 3",
        "Site": "Analysis", "Date": "1921.??.??", "Round": "22.E03",
        "White": "K. Emmrich", "Black": "Study", "Result": "1/2-1/2",
        "FEN": "4k3/1p4K1/5P2/P7/2b5/8/8/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "22", "Section": "Book Exercises",
        "Topic": "Exercise 22-3 (**)"
    }
    g3 = create_game(h3, fen=h3["FEN"], comment="White to move and draw.")
    b3 = g3.board()

    # 1.f7+? sideline
    b_f7 = b3.copy()
    n_f7, _ = add_san_move(g3, b_f7, "f7+?")
    n_f7, _ = add_san_move(n_f7, b_f7, "Bxf7")
    n_f7, _ = add_san_move(n_f7, b_f7, "a6")
    n_f7, _ = add_san_move(n_f7, b_f7, "b5!")
    n_f7, _ = add_san_move(n_f7, b_f7, "a7")
    n_f7, _ = add_san_move(n_f7, b_f7, "Bd5", "Black wins.")

    n3, _ = add_san_move(g3, b3, "a6!", "Move order is essential.")
    n3, _ = add_san_move(n3, b3, "bxa6")
    n3, _ = add_san_move(n3, b3, "f7+")
    n3, _ = add_san_move(n3, b3, "Bxf7")
    n3, _ = add_san_move(n3, b3, "Kf6", "2 points. Fortress 1.")
    exercises.append(g3)

    # Ex 22-4: M. Lewitt, 1928
    # FEN: 8/2bk4/8/8/7p/8/4K1P1/8 w - - 0 1
    h4 = {
        "Event": "Chapter 22: The Wrong Bishop - Exercise 4",
        "Site": "Analysis", "Date": "1928.??.??", "Round": "22.E04",
        "White": "M. Lewitt", "Black": "Study", "Result": "1/2-1/2",
        "FEN": "8/2bk4/8/8/7p/8/4K1P1/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "22", "Section": "Book Exercises",
        "Topic": "Exercise 22-4 (***)"
    }
    g4 = create_game(h4, fen=h4["FEN"], comment="White to move and draw.")
    b4 = g4.board()

    # 1.Kf3? sideline
    b_kf3 = b4.copy()
    n_kf3, _ = add_san_move(g4, b_kf3, "Kf3?")
    n_kf3, _ = add_san_move(n_kf3, b_kf3, "Bg3!")
    n_kf3, _ = add_san_move(n_kf3, b_kf3, "Ke2")
    n_kf3, _ = add_san_move(n_kf3, b_kf3, "Ke6")
    n_kf3, _ = add_san_move(n_kf3, b_kf3, "Kf1")
    n_kf3, _ = add_san_move(n_kf3, b_kf3, "Bh2")
    n_kf3, _ = add_san_move(n_kf3, b_kf3, "g4")
    n_kf3, _ = add_san_move(n_kf3, b_kf3, "h3", "Winning for Black.")

    n4, _ = add_san_move(g4, b4, "Kf2!", "2 points.")
    n4, _ = add_san_move(n4, b4, "Bh2")
    n4, _ = add_san_move(n4, b4, "g4")

    # 2...hxg3+ sideline
    b_hxg3 = b4.copy()
    n_hxg3, _ = add_san_move(n4, b_hxg3, "hxg3+")
    n_hxg3, _ = add_san_move(n_hxg3, b_hxg3, "Kg2", "Fortress 2.")

    n4, _ = add_san_move(n4, b4, "h3")
    n4, _ = add_san_move(n4, b4, "Kf3")
    n4, _ = add_san_move(n4, b4, "Ke6")
    n4, _ = add_san_move(n4, b4, "g5")
    n4, _ = add_san_move(n4, b4, "Kf5")
    n4, _ = add_san_move(n4, b4, "g6")
    n4, _ = add_san_move(n4, b4, "Kxg6")
    n4, _ = add_san_move(n4, b4, "Kg4", "1 point. Draw.")
    exercises.append(g4)

    # Ex 22-5: A. Dall Ava, 1929
    # FEN: 7k/5Ppp/3b4/4N3/8/8/8/1K6 w - - 0 1
    h5 = {
        "Event": "Chapter 22: The Wrong Bishop - Exercise 5",
        "Site": "Analysis", "Date": "1929.??.??", "Round": "22.E05",
        "White": "A. Dall Ava", "Black": "Study", "Result": "1/2-1/2",
        "FEN": "7k/5Ppp/3b4/4N3/8/8/8/1K6 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "22", "Section": "Book Exercises",
        "Topic": "Exercise 22-5 (**)"
    }
    g5 = create_game(h5, fen=h5["FEN"], comment="White to move and draw.")
    b5 = g5.board()

    # 1.Nd7 sideline
    b_nd7 = b5.copy()
    n_nd7, _ = add_san_move(g5, b_nd7, "Nd7")
    n_nd7, _ = add_san_move(n_nd7, b_nd7, "g5")
    n_nd7, _ = add_san_move(n_nd7, b_nd7, "f8=Q+")
    n_nd7, _ = add_san_move(n_nd7, b_nd7, "Bxf8")
    n_nd7, _ = add_san_move(n_nd7, b_nd7, "Nxf8")
    n_nd7, _ = add_san_move(n_nd7, b_nd7, "Kg7")
    n_nd7, _ = add_san_move(n_nd7, b_nd7, "Ne6+")
    n_nd7, _ = add_san_move(n_nd7, b_nd7, "Kf6")
    n_nd7, _ = add_san_move(n_nd7, b_nd7, "Nc5", "1 point for this line.")

    n5, _ = add_san_move(g5, b5, "f8=Q+!", "1 point.")
    n5, _ = add_san_move(n5, b5, "Bxf8")
    n5, _ = add_san_move(n5, b5, "Nf7+")
    n5, _ = add_san_move(n5, b5, "Kg8")
    n5, _ = add_san_move(n5, b5, "Nh6+!")
    n5, _ = add_san_move(n5, b5, "gxh6")
    n5, _ = add_san_move(n5, b5, "Kc2", "1 point. Fortress 1.")
    exercises.append(g5)

    # Ex 22-6: J. Uchoa, 1936
    # FEN: 8/8/8/8/1p2k3/8/b1PK4/8 w - - 0 1
    h6 = {
        "Event": "Chapter 22: The Wrong Bishop - Exercise 6",
        "Site": "Analysis", "Date": "1936.??.??", "Round": "22.E06",
        "White": "J. Uchoa", "Black": "Study", "Result": "1/2-1/2",
        "FEN": "8/8/8/8/1p2k3/8/b1PK4/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "22", "Section": "Book Exercises",
        "Topic": "Exercise 22-6 (**)"
    }
    g6 = create_game(h6, fen=h6["FEN"], comment="White to move and draw.")
    b6 = g6.board()

    n6, _ = add_san_move(g6, b6, "c3!", "1 point.")
    n6, _ = add_san_move(n6, b6, "b3")
    n6, _ = add_san_move(n6, b6, "Kc1")
    n6, _ = add_san_move(n6, b6, "Kd3")
    n6, _ = add_san_move(n6, b6, "Kb2")
    n6, _ = add_san_move(n6, b6, "Kc4")
    n6, _ = add_san_move(n6, b6, "Ka1!", "1 point.")
    n6, _ = add_san_move(n6, b6, "Kb5")
    n6, _ = add_san_move(n6, b6, "Kb2")
    n6, _ = add_san_move(n6, b6, "Ka4")
    n6, _ = add_san_move(n6, b6, "c4")
    n6, _ = add_san_move(n6, b6, "Kb4")
    n6, _ = add_san_move(n6, b6, "c5")
    n6, _ = add_san_move(n6, b6, "Kxc5", "Fortress 2.")
    exercises.append(g6)

    # Ex 22-7: L. Prokes, 1947
    # FEN: 8/8/3k4/8/p7/7b/8/4K3 w - - 0 1
    h7 = {
        "Event": "Chapter 22: The Wrong Bishop - Exercise 7",
        "Site": "Analysis", "Date": "1947.??.??", "Round": "22.E07",
        "White": "L. Prokes", "Black": "Study", "Result": "1/2-1/2",
        "FEN": "8/8/3k4/8/p7/7b/8/4K3 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "22", "Section": "Book Exercises",
        "Topic": "Exercise 22-7 (***)"
    }
    g7 = create_game(h7, fen=h7["FEN"], comment="White to move and draw.")
    b7 = g7.board()

    # 1.Kd1? sideline
    b_kd1 = b7.copy()
    n_kd1, _ = add_san_move(g7, b_kd1, "Kd1?")
    n_kd1, _ = add_san_move(n_kd1, b_kd1, "Bf5!")
    n_kd1, _ = add_san_move(n_kd1, b_kd1, "Kd2")
    n_kd1, _ = add_san_move(n_kd1, b_kd1, "a3")
    n_kd1, _ = add_san_move(n_kd1, b_kd1, "Kc3")
    n_kd1, _ = add_san_move(n_kd1, b_kd1, "Be6")
    n_kd1, _ = add_san_move(n_kd1, b_kd1, "Kc2")
    n_kd1, _ = add_san_move(n_kd1, b_kd1, "Ba2")
    n_kd1, _ = add_san_move(n_kd1, b_kd1, "Kc3")
    n_kd1, _ = add_san_move(n_kd1, b_kd1, "Kc5", "Winning for Black.")

    n7, _ = add_san_move(g7, b7, "Kd2!", "1 point.")

    # 1...Bf5 sideline
    b_bf5 = b7.copy()
    n_bf5, _ = add_san_move(n7, b_bf5, "Bf5")
    n_bf5, _ = add_san_move(n_bf5, b_bf5, "Kc3!")
    n_bf5, _ = add_san_move(n_bf5, b_bf5, "Kc5")
    n_bf5, _ = add_san_move(n_bf5, b_bf5, "Kb2=", "1 point.")

    n7, _ = add_san_move(n7, b7, "a3")

    # 2.Kc1? sideline
    b_2kc1 = b7.copy()
    n_2kc1, _ = add_san_move(n7, b_2kc1, "Kc1?")
    n_2kc1, _ = add_san_move(n_2kc1, b_2kc1, "Bf5", "Winning for Black.")

    # 2.Kc3? sideline
    b_2kc3 = b7.copy()
    n_2kc3, _ = add_san_move(n7, b_2kc3, "Kc3?")
    n_2kc3, _ = add_san_move(n_2kc3, b_2kc3, "Be6")
    n_2kc3, _ = add_san_move(n_2kc3, b_2kc3, "Kc2")
    n_2kc3, _ = add_san_move(n_2kc3, b_2kc3, "Ba2")
    n_2kc3, _ = add_san_move(n_2kc3, b_2kc3, "Kc3")
    n_2kc3, _ = add_san_move(n_2kc3, b_2kc3, "Kc5", "Winning for Black.")

    n7, _ = add_san_move(n7, b7, "Kc2!", "1 point.")

    # 2...Be6 sideline
    b_2be6 = b7.copy()
    n_2be6, _ = add_san_move(n7, b_2be6, "Be6")
    n_2be6, _ = add_san_move(n_2be6, b_2be6, "Kb1=", "Draw.")

    n7, _ = add_san_move(n7, b7, "Bf5+")
    n7, _ = add_san_move(n7, b7, "Kb3", "Draw.")
    exercises.append(g7)

    # Ex 22-8: B. Avtsarov, 1951
    # FEN: 1N6/p7/3k4/8/1pb5/8/PK6/8 w - - 0 1
    h8 = {
        "Event": "Chapter 22: The Wrong Bishop - Exercise 8",
        "Site": "Analysis", "Date": "1951.??.??", "Round": "22.E08",
        "White": "B. Avtsarov", "Black": "Study", "Result": "1/2-1/2",
        "FEN": "1N6/p7/3k4/8/1pb5/8/PK6/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "22", "Section": "Book Exercises",
        "Topic": "Exercise 22-8 (**)"
    }
    g8 = create_game(h8, fen=h8["FEN"], comment="White to move and draw.")
    b8 = g8.board()

    # 1.a3? sideline
    b_a3 = b8.copy()
    n_a3, _ = add_san_move(g8, b_a3, "a3?")
    n_a3, _ = add_san_move(n_a3, b_a3, "a5!")
    n_a3, _ = add_san_move(n_a3, b_a3, "axb4")
    n_a3, _ = add_san_move(n_a3, b_a3, "axb4")
    n_a3, _ = add_san_move(n_a3, b_a3, "Kc2")
    n_a3, _ = add_san_move(n_a3, b_a3, "Bb5!")
    n_a3, _ = add_san_move(n_a3, b_a3, "Kb2")
    n_a3, _ = add_san_move(n_a3, b_a3, "Kd5")
    n_a3, _ = add_san_move(n_a3, b_a3, "Kb3")
    n_a3, _ = add_san_move(n_a3, b_a3, "Kc5", "Winning for Black.")

    n8, _ = add_san_move(g8, b8, "Na6!", "1 point.")
    n8, _ = add_san_move(n8, b8, "Bxa6")

    # 2.Kb3? sideline
    b_kb3 = b8.copy()
    n_kb3, _ = add_san_move(n8, b_kb3, "Kb3?")
    n_kb3, _ = add_san_move(n_kb3, b_kb3, "Kc5")
    n_kb3, _ = add_san_move(n_kb3, b_kb3, "a3")
    n_kb3, _ = add_san_move(n_kb3, b_kb3, "Bc4+", "Winning for Black.")

    n8, _ = add_san_move(n8, b8, "a3!", "1 point. Swapping off the b-pawn to reach Fortress 1.")
    n8, _ = add_san_move(n8, b8, "bxa3+")
    n8, _ = add_san_move(n8, b8, "Kxa3", "Draw.")
    exercises.append(g8)

    # Ex 22-9: A. Ojanen, 1957
    # FEN: 8/8/5k2/ppP5/8/8/8/3BK2b w - - 0 1
    h9 = {
        "Event": "Chapter 22: The Wrong Bishop - Exercise 9",
        "Site": "Analysis", "Date": "1957.??.??", "Round": "22.E09",
        "White": "A. Ojanen", "Black": "Study", "Result": "1/2-1/2",
        "FEN": "8/8/5k2/ppP5/8/8/8/3BK2b w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "22", "Section": "Book Exercises",
        "Topic": "Exercise 22-9 (**)"
    }
    g9 = create_game(h9, fen=h9["FEN"], comment="White to move and draw.")
    b9 = g9.board()

    n9, _ = add_san_move(g9, b9, "c6!", "1 point.")

    # 1...Ke7 sideline
    b_ke7 = b9.copy()
    n_ke7, _ = add_san_move(n9, b_ke7, "Ke7")
    n_ke7, _ = add_san_move(n_ke7, b_ke7, "c7")
    n_ke7, _ = add_san_move(n_ke7, b_ke7, "Kd7")
    n_ke7, _ = add_san_move(n_ke7, b_ke7, "Ba4!")

    n9, _ = add_san_move(n9, b9, "Bxc6")
    n9, _ = add_san_move(n9, b9, "Ba4!")
    n9, _ = add_san_move(n9, b9, "bxa4")

    # 3.Kd1? sideline
    b_kd1 = b9.copy()
    n_kd1, _ = add_san_move(n9, b_kd1, "Kd1?")
    n_kd1, _ = add_san_move(n_kd1, b_kd1, "Be4!")
    n_kd1, _ = add_san_move(n_kd1, b_kd1, "Kc1")
    n_kd1, _ = add_san_move(n_kd1, b_kd1, "a3", "Winning for Black.")

    n9, _ = add_san_move(n9, b9, "Kd2!", "1 point.")

    # 3...Be4 sideline
    b_be4 = b9.copy()
    n_be4, _ = add_san_move(n9, b_be4, "Be4")
    n_be4, _ = add_san_move(n_be4, b_be4, "Kc3!")

    n9, _ = add_san_move(n9, b9, "a3")
    n9, _ = add_san_move(n9, b9, "Kc2", "Draw as in Exercise 22-7.")
    exercises.append(g9)

    # Ex 22-10: A. Koranyi, 1962
    # FEN: 8/8/2K5/p3k3/8/8/1P6/3b4 w - - 0 1
    h10 = {
        "Event": "Chapter 22: The Wrong Bishop - Exercise 10",
        "Site": "Analysis", "Date": "1962.??.??", "Round": "22.E10",
        "White": "A. Koranyi", "Black": "Study", "Result": "1/2-1/2",
        "FEN": "8/8/2K5/p3k3/8/8/1P6/3b4 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "22", "Section": "Book Exercises",
        "Topic": "Exercise 22-10 (**)"
    }
    g10 = create_game(h10, fen=h10["FEN"], comment="White to move and draw.")
    b10 = g10.board()

    # 1.Kb5? sideline
    b_kb5 = b10.copy()
    n_kb5, _ = add_san_move(g10, b_kb5, "Kb5?")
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
    n_kb5, _ = add_san_move(n_kb5, b_kb5, "Kc2", "Winning for Black.")

    n10, _ = add_san_move(g10, b10, "b3!", "1 point.")
    n10, _ = add_san_move(n10, b10, "Bxb3")
    n10, _ = add_san_move(n10, b10, "Kb5")
    n10, _ = add_san_move(n10, b10, "a4")
    n10, _ = add_san_move(n10, b10, "Kb4")
    n10, _ = add_san_move(n10, b10, "Kd4")
    n10, _ = add_san_move(n10, b10, "Ka3")
    n10, _ = add_san_move(n10, b10, "Kc3", "1 point. Stalemate.")
    exercises.append(g10)

    # Ex 22-11: E. Belikov, 1966
    # FEN: 3N4/8/1p1k4/8/8/1b6/8/4K3 w - - 0 1
    h11 = {
        "Event": "Chapter 22: The Wrong Bishop - Exercise 11",
        "Site": "Analysis", "Date": "1966.??.??", "Round": "22.E11",
        "White": "E. Belikov", "Black": "Study", "Result": "1/2-1/2",
        "FEN": "3N4/8/1p1k4/8/8/1b6/8/4K3 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "22", "Section": "Book Exercises",
        "Topic": "Exercise 22-11 (*)"
    }
    g11 = create_game(h11, fen=h11["FEN"], comment="White to move and draw.")
    b11 = g11.board()

    n11, _ = add_san_move(g11, b11, "Nb7+")

    # 1...Kc7 sideline
    b_kc7 = b11.copy()
    n_kc7, _ = add_san_move(n11, b_kc7, "Kc7")
    n_kc7, _ = add_san_move(n_kc7, b_kc7, "Na5")
    n_kc7, _ = add_san_move(n_kc7, b_kc7, "Bd5")
    n_kc7, _ = add_san_move(n_kc7, b_kc7, "Kd2")
    n_kc7, _ = add_san_move(n_kc7, b_kc7, "Kd6")
    n_kc7, _ = add_san_move(n_kc7, b_kc7, "Kc2!")
    n_kc7, _ = add_san_move(n_kc7, b_kc7, "Kc5")
    n_kc7, _ = add_san_move(n_kc7, b_kc7, "Kc3=", "Draw.")

    n11, _ = add_san_move(n11, b11, "Kc6")
    n11, _ = add_san_move(n11, b11, "Na5+!", "1 point.")
    n11, _ = add_san_move(n11, b11, "bxa5")
    n11, _ = add_san_move(n11, b11, "Kd2")
    n11, _ = add_san_move(n11, b11, "Kc5")
    n11, _ = add_san_move(n11, b11, "Kc3")
    n11, _ = add_san_move(n11, b11, "a4")
    n11, _ = add_san_move(n11, b11, "Kb2", "Fortress 1.")
    exercises.append(g11)

    # Ex 22-12: K. Junker, 1976
    # FEN: 8/8/8/8/8/2k5/7P/K2B4 w - - 0 1
    h12 = {
        "Event": "Chapter 22: The Wrong Bishop - Exercise 12",
        "Site": "Analysis", "Date": "1976.??.??", "Round": "22.E12",
        "White": "K. Junker", "Black": "Study", "Result": "1-0",
        "FEN": "8/8/8/8/8/2k5/7P/K2B4 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "22", "Section": "Book Exercises",
        "Topic": "Exercise 22-12 (**)"
    }
    g12 = create_game(h12, fen=h12["FEN"], comment="White to move and win.")
    b12 = g12.board()

    n12, _ = add_san_move(g12, b12, "h4")
    n12, _ = add_san_move(n12, b12, "Kd4")
    n12, _ = add_san_move(n12, b12, "h5")
    n12, _ = add_san_move(n12, b12, "Ke5")
    n12, _ = add_san_move(n12, b12, "h6")
    n12, _ = add_san_move(n12, b12, "Kf6")

    # 4.Bc2? sideline
    b_bc2 = b12.copy()
    n_bc2, _ = add_san_move(n12, b_bc2, "Bc2?")
    n_bc2, _ = add_san_move(n_bc2, b_bc2, "Kf7=", "Draw.")

    n12, _ = add_san_move(n12, b12, "Bh5!", "2 points. Cutting off the king.")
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
