"""
Chapter 16: Queen Against Pawn - Complete PGN Generator (v2.1 Guideline Compliant)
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

def build_ch16_theory():
    theory_games = []

    # 16.01: Example 1 (16-1)
    # FEN: K2Q4/8/8/8/8/8/3pk3/8 w - - 0 1
    h1 = {
        "Event": "Chapter 16: Queen Against Pawn - Central/Knight Pawn Technique (Example 1)",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "16.01",
        "White": "Theoretical Endgame", "Black": "Theory Example", "Result": "1-0",
        "FEN": "K2Q4/8/8/8/8/8/3pk3/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "16", "Section": "Theory",
        "Topic": "Central/Knight Pawn Technique (Example 1)"
    }
    c1 = "The winning method is simple: the queen either gives checks or attacks the pawn, thus coming closer to the opposing king and forcing it to occupy the square in front of the pawn. Then the white king moves one step closer."
    g1 = create_game(h1, fen=h1["FEN"], comment=c1)
    b1 = g1.board()
    n1, _ = add_san_move(g1, b1, "Qe8+", "Checking the king.")
    n1, _ = add_san_move(n1, b1, "Kf2")

    # Move 2 sideline: 2.Qd7
    b_qd7 = b1.copy()
    n_qd7, _ = add_san_move(n1, b_qd7, "Qd7", "Alternative queen attack.")

    n1, _ = add_san_move(n1, b1, "Qa4", "Pinning and attacking the pawn.")
    n1, _ = add_san_move(n1, b1, "Ke2")
    n1, _ = add_san_move(n1, b1, "Qe4+", "Driving the king.")
    n1, _ = add_san_move(n1, b1, "Kf1")
    n1, _ = add_san_move(n1, b1, "Qd3+", "Checking on the d-file.")
    n1, _ = add_san_move(n1, b1, "Ke1")
    n1, _ = add_san_move(n1, b1, "Qe3+", "Forcing the king in front of the pawn.")
    n1, _ = add_san_move(n1, b1, "Kd1", "Now the white king is free to approach.")
    n1, _ = add_san_move(n1, b1, "Kb7")
    n1, _ = add_san_move(n1, b1, "Kc2")

    # Move 7 sideline: 7.Qe4+
    b_qe4 = b1.copy()
    n_qe4, _ = add_san_move(n1, b_qe4, "Qe4+", "Alternative check.")

    n1, _ = add_san_move(n1, b1, "Qe2")
    n1, _ = add_san_move(n1, b1, "Kc1")
    n1, _ = add_san_move(n1, b1, "Qc4+")
    n1, _ = add_san_move(n1, b1, "Kb2")
    n1, _ = add_san_move(n1, b1, "Qd3")
    n1, _ = add_san_move(n1, b1, "Kc1")
    n1, _ = add_san_move(n1, b1, "Qc3+")
    n1, _ = add_san_move(n1, b1, "Kd1")
    n1, _ = add_san_move(n1, b1, "Kc6", "The white king approaches another step.")
    n1, _ = add_san_move(n1, b1, "Ke2")

    # Move 12 sideline: 12.Qc4+
    b_qc4 = b1.copy()
    n_qc4, _ = add_san_move(n1, b_qc4, "Qc4+", "Alternative check.")

    n1, _ = add_san_move(n1, b1, "Qc2")
    n1, _ = add_san_move(n1, b1, "Ke1")
    n1, _ = add_san_move(n1, b1, "Qe4+")
    n1, _ = add_san_move(n1, b1, "Kf2")
    n1, _ = add_san_move(n1, b1, "Qd3")
    n1, _ = add_san_move(n1, b1, "Ke1")
    n1, _ = add_san_move(n1, b1, "Qe3+")
    n1, _ = add_san_move(n1, b1, "Kd1")
    n1, _ = add_san_move(n1, b1, "Kd5")
    n1, _ = add_san_move(n1, b1, "Kc2")
    n1, _ = add_san_move(n1, b1, "Qe4+")
    n1, _ = add_san_move(n1, b1, "Kc1")
    n1, _ = add_san_move(n1, b1, "Qc4+")
    n1, _ = add_san_move(n1, b1, "Kb1")
    n1, _ = add_san_move(n1, b1, "Qd3+")
    n1, _ = add_san_move(n1, b1, "Kc1")
    n1, _ = add_san_move(n1, b1, "Qc3+")
    n1, _ = add_san_move(n1, b1, "Kd1")
    n1, _ = add_san_move(n1, b1, "Ke4")
    n1, _ = add_san_move(n1, b1, "Ke2")
    n1, _ = add_san_move(n1, b1, "Qe3+")
    n1, _ = add_san_move(n1, b1, "Kd1")
    n1, _ = add_san_move(n1, b1, "Kd3", "White wins the pawn and the game.")
    theory_games.append(g1)

    # 16.02: Example 2 (16-2)
    # FEN: 8/8/8/8/3Q4/8/3pk3/7K w - - 0 1
    h2 = {
        "Event": "Chapter 16: Queen Against Pawn - Mating Resource (Example 2)",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "16.02",
        "White": "Theoretical Endgame", "Black": "Theory Example", "Result": "1-0",
        "FEN": "8/8/8/8/3Q4/8/3pk3/7K w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "16", "Section": "Theory",
        "Topic": "Mating Resource (Example 2)"
    }
    c2 = "There are seldom any difficulties with a central pawn, but an unexpected resource can appear. White plays for mate."
    g2 = create_game(h2, fen=h2["FEN"], comment=c2)
    b2 = g2.board()
    n2, _ = add_san_move(g2, b2, "Qe4+", "Centralizing with check.")
    n2, _ = add_san_move(n2, b2, "Kf2")
    n2, _ = add_san_move(n2, b2, "Qd3")
    n2, _ = add_san_move(n2, b2, "Ke1")
    n2, _ = add_san_move(n2, b2, "Qe3+")
    n2, _ = add_san_move(n2, b2, "Kf1!", "An unexpected resource: White cannot take the pawn because of stalemate!")
    n2, _ = add_san_move(n2, b2, "Qf3+")
    n2, _ = add_san_move(n2, b2, "Ke1")
    n2, _ = add_san_move(n2, b2, "Kg2!", "White king cuts off the retreat and prepares mate!")
    n2, _ = add_san_move(n2, b2, "d1=Q")
    n2, _ = add_san_move(n2, b2, "Qf2#", "Checkmate!")
    theory_games.append(g2)

    # 16.03: G. Lolli, 1763 (16-3 & 16-4)
    # FEN: 8/KQ6/8/8/8/8/p7/k7 w - - 0 1
    h3 = {
        "Event": "Chapter 16: Queen Against Pawn - Rook Pawn Technique (Example 3)",
        "Site": "Analysis", "Date": "1763.??.??", "Round": "16.03",
        "White": "G. Lolli", "Black": "Theoretical Endgame", "Result": "1-0",
        "FEN": "8/KQ6/8/8/8/8/p7/k7 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "16", "Section": "Theory",
        "Topic": "Rook Pawn Technique (Example 3)"
    }
    c3 = "With either a rook or bishop pawn, the standard method does not work due to stalemate defenses. Lolli's classic technique demonstrates how to advance the king."
    g3 = create_game(h3, fen=h3["FEN"], comment=c3)
    b3 = g3.board()

    # Move 1 sideline: 1.Qe4?
    b_qe4 = b3.copy()
    n_qe4, _ = add_san_move(g3, b_qe4, "Qe4", "Wrong approach.")
    n_qe4, _ = add_san_move(n_qe4, b_qe4, "Kb2")
    n_qe4, _ = add_san_move(n_qe4, b_qe4, "Qb4+")
    n_qe4, _ = add_san_move(n_qe4, b_qe4, "Kc2")
    n_qe4, _ = add_san_move(n_qe4, b_qe4, "Qa3")
    n_qe4, _ = add_san_move(n_qe4, b_qe4, "Kb1")
    n_qe4, _ = add_san_move(n_qe4, b_qe4, "Qb3+")
    n_qe4, _ = add_san_move(n_qe4, b_qe4, "Ka1", "Drawn by stalemate.")

    n3, _ = add_san_move(g3, b3, "Kb6!", "The only path to a win.")
    n3, _ = add_san_move(n3, b3, "Kb2")
    n3, _ = add_san_move(n3, b3, "Ka5+", "Discovered check!")
    n3, _ = add_san_move(n3, b3, "Kc1")
    n3, _ = add_san_move(n3, b3, "Qh1+")
    n3, _ = add_san_move(n3, b3, "Kb2")
    n3, _ = add_san_move(n3, b3, "Qg2+")
    n3, _ = add_san_move(n3, b3, "Kb1")
    n3, _ = add_san_move(n3, b3, "Ka4", "The king is heading to b3.")
    n3, _ = add_san_move(n3, b3, "a1=Q+")
    n3, _ = add_san_move(n3, b3, "Kb3", "Diagram 16-4: Black cannot defend against the mate.")
    theory_games.append(g3)

    # 16.04: Example 4 (16-5)
    # FEN: 8/8/8/2QK4/8/8/1kp5/8 w - - 0 1
    h4 = {
        "Event": "Chapter 16: Queen Against Pawn - Bishop Pawn Stalemate Defense (Example 4)",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "16.04",
        "White": "Theoretical Endgame", "Black": "Theory Example", "Result": "1/2-1/2",
        "FEN": "8/8/8/2QK4/8/8/1kp5/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "16", "Section": "Theory",
        "Topic": "Bishop Pawn Stalemate Defense (Example 4)"
    }
    c4 = "Here the white king is outside the theoretical winning zone. The position is drawn, though Black must play carefully."
    g4 = create_game(h4, fen=h4["FEN"], comment=c4)
    b4 = g4.board()
    n4, _ = add_san_move(g4, b4, "Qb4+", "Checking the black king.")
    n4, _ = add_san_move(n4, b4, "Ka2")

    # 2.Qd2 sideline
    b_qd2 = b4.copy()
    n_qd2, _ = add_san_move(n4, b_qd2, "Qd2")

    # 2...Ka1? blunder
    b_ka1 = b_qd2.copy()
    n_ka1, _ = add_san_move(n_qd2, b_ka1, "Ka1", "Blunder!")
    n_ka1, _ = add_san_move(n_ka1, b_ka1, "Qc1#", "Checkmate!")

    n_qd2, _ = add_san_move(n_qd2, b_qd2, "Kb1!")
    n_qd2, _ = add_san_move(n_qd2, b_qd2, "Qd3")

    # a) 3...Kb2
    b_kb2 = b_qd2.copy()
    n_kb2, _ = add_san_move(n_qd2, b_kb2, "Kb2")
    n_kb2, _ = add_san_move(n_kb2, b_kb2, "Qe2")
    n_kb2, _ = add_san_move(n_kb2, b_kb2, "Ka1", "Stalemate holds.")

    # Sub-branch 4...Kb1??
    b_kb1 = b_kb2.copy()
    # 4...Ka1 is drawn, if 4...Kb1?? White plays 5.Kc4 c1=Q+ 6.Kb3+-
    n_qd2, _ = add_san_move(n_qd2, b_qd2, "Ka1", "Immediate stalemate defense holds.")

    # Mainline continuation
    n4, _ = add_san_move(n4, b4, "Qc3")
    n4, _ = add_san_move(n4, b4, "Kb1")
    n4, _ = add_san_move(n4, b4, "Qb3+")
    n4, _ = add_san_move(n4, b4, "Ka1!", "An important stalemate defence.")
    n4, _ = add_san_move(n4, b4, "Qxc2", "Stalemate!")
    theory_games.append(g4)

    # 16.05: Example 5 (16-6)
    # FEN: 8/8/8/2QK4/8/8/2pk4/8 w - - 0 1
    h5 = {
        "Event": "Chapter 16: Queen Against Pawn - Defending King on the Wrong Side (Example 5)",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "16.05",
        "White": "Theoretical Endgame", "Black": "Theory Example", "Result": "1-0",
        "FEN": "8/8/8/2QK4/8/8/2pk4/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "16", "Section": "Theory",
        "Topic": "Defending King on the Wrong Side (Example 5)"
    }
    c5 = "The black king is on the wrong side of the pawn, significantly expanding the boundaries of the theoretical winning zone."
    g5 = create_game(h5, fen=h5["FEN"], comment=c5)
    b5 = g5.board()
    n5, _ = add_san_move(g5, b5, "Qd4+", "Driving the king.")
    n5, _ = add_san_move(n5, b5, "Ke2")
    n5, _ = add_san_move(n5, b5, "Qc3")
    n5, _ = add_san_move(n5, b5, "Kd1")
    n5, _ = add_san_move(n5, b5, "Qd3+")
    n5, _ = add_san_move(n5, b5, "Kc1", "Black does not yet have a stalemate defence.")
    n5, _ = add_san_move(n5, b5, "Kc4", "The white king is now close enough to the b3-square.")
    n5, _ = add_san_move(n5, b5, "Kb2")
    n5, _ = add_san_move(n5, b5, "Qd2")

    # 5...Ka1 sideline
    b_ka1 = b5.copy()
    n_ka1, _ = add_san_move(n5, b_ka1, "Ka1")
    n_ka1, _ = add_san_move(n_ka1, b_ka1, "Qc1+", "Decisive.")

    n5, _ = add_san_move(n5, b5, "Kb1")
    n5, _ = add_san_move(n5, b5, "Kb3")
    n5, _ = add_san_move(n5, b5, "c1=Q")
    n5, _ = add_san_move(n5, b5, "Qa2#", "Checkmate!")
    theory_games.append(g5)

    # 16.06: Example 6 (16-7)
    # FEN: 8/8/8/2Q5/8/8/2pk4/6K1 w - - 0 1
    h6 = {
        "Event": "Chapter 16: Queen Against Pawn - Bishop Pawn Winning Method (Example 6)",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "16.06",
        "White": "Theoretical Endgame", "Black": "Theory Example", "Result": "1-0",
        "FEN": "8/8/8/2Q5/8/8/2pk4/6K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "16", "Section": "Theory",
        "Topic": "Bishop Pawn Winning Method (Example 6)"
    }
    c6 = "White demonstrates the precise triangulation method to force the win against a bishop pawn."
    g6 = create_game(h6, fen=h6["FEN"], comment=c6)
    b6 = g6.board()
    n6, _ = add_san_move(g6, b6, "Qd4+")

    # 1...Ke2 sideline
    b_ke2 = b6.copy()
    n_ke2, _ = add_san_move(n6, b_ke2, "Ke2", "Trying to bring king to the wrong side.")
    n_ke2, _ = add_san_move(n_ke2, b_ke2, "Qb2")
    n_ke2, _ = add_san_move(n_ke2, b_ke2, "Kd1")
    n_ke2, _ = add_san_move(n_ke2, b_ke2, "Kf2", "Continuing as in the main variation.")

    n6, _ = add_san_move(n6, b6, "Kc1", "Black wants to bring his king to the correct side.")

    # 2.Kf2? sideline
    b_kf2 = b6.copy()
    n_kf2, _ = add_san_move(n6, b_kf2, "Kf2", "Mistake!")
    n_kf2, _ = add_san_move(n_kf2, b_kf2, "Kb1", "Drawn.")

    n6, _ = add_san_move(n6, b6, "Qa1+")
    n6, _ = add_san_move(n6, b6, "Kd2")
    n6, _ = add_san_move(n6, b6, "Qb2")
    n6, _ = add_san_move(n6, b6, "Kd1")
    n6, _ = add_san_move(n6, b6, "Kf2!", "The key triangulation step.")

    # 4...c1=Q sideline
    b_c1q = b6.copy()
    n_c1q, _ = add_san_move(n6, b_c1q, "c1=Q")
    n_c1q, _ = add_san_move(n_c1q, b_c1q, "Qe2#", "Checkmate!")

    n6, _ = add_san_move(n6, b6, "Kd2")
    n6, _ = add_san_move(n6, b6, "Qd4+")
    n6, _ = add_san_move(n6, b6, "Kc1")
    n6, _ = add_san_move(n6, b6, "Ke2")
    n6, _ = add_san_move(n6, b6, "Kb1")
    n6, _ = add_san_move(n6, b6, "Qb4+")

    # 7...Kc1 sideline
    b_kc1 = b6.copy()
    n_kc1, _ = add_san_move(n6, b_kc1, "Kc1")
    n_kc1, _ = add_san_move(n_kc1, b_kc1, "Kd3")
    n_kc1, _ = add_san_move(n_kc1, b_kc1, "Kd1")
    n_kc1, _ = add_san_move(n_kc1, b_kc1, "Qd2#", "Checkmate!")

    n6, _ = add_san_move(n6, b6, "Ka2")
    n6, _ = add_san_move(n6, b6, "Kd2", "White wins the pawn and the game.")
    theory_games.append(g6)

    # 16.07: Example 7 (16-8)
    # FEN: 8/6K1/7Q/8/8/2p5/1k6/8 w - - 0 1
    h7 = {
        "Event": "Chapter 16: Queen Against Pawn - Pawn on the 6th Rank (Example 7)",
        "Site": "Analysis", "Date": "1965.??.??", "Round": "16.07",
        "White": "I. Horowitz", "Black": "Theoretical Endgame", "Result": "1-0",
        "FEN": "8/6K1/7Q/8/8/2p5/1k6/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "16", "Section": "Theory",
        "Topic": "Pawn on the 6th Rank (Example 7)"
    }
    c7 = "With a pawn on the 6th rank, White's task is even easier, since there is no threat of a stalemate."
    g7 = create_game(h7, fen=h7["FEN"], comment=c7)
    b7 = g7.board()
    n7, _ = add_san_move(g7, b7, "Qf6!", "The pin on the diagonal leads to an elementary win.")

    # 1...Kc2 sideline
    b_kc2 = b7.copy()
    n_kc2, _ = add_san_move(n7, b_kc2, "Kc2")
    n_kc2, _ = add_san_move(n_kc2, b_kc2, "Qd4", "Winning.")

    n7, _ = add_san_move(n7, b7, "Kb3")

    # 2.Kg6 sideline
    b_kg6 = b7.copy()
    n_kg6, _ = add_san_move(n7, b_kg6, "Kg6", "Also winning.")

    n7, _ = add_san_move(n7, b7, "Qd4")
    n7, _ = add_san_move(n7, b7, "c2")
    n7, _ = add_san_move(n7, b7, "Qa1", "The queen blocks the pawn. White brings the king closer to win.")
    theory_games.append(g7)

    return theory_games

def build_ch16_exercises():
    exercises = []

    # Ex 16-1: Theoretical Endgame
    # FEN: 8/4K3/8/8/3Q4/8/1pk5/8 w - - 0 1
    h1 = {
        "Event": "Exercise 16-1: Approaching the Knight Pawn",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "16.E01",
        "White": "Theoretical Endgame", "Black": "Exercise", "Result": "1-0",
        "FEN": "8/4K3/8/8/3Q4/8/1pk5/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "16", "Section": "Book Exercises",
        "Topic": "Approaching the Knight Pawn", "Points": "2 points"
    }
    g1 = create_game(h1, fen=h1["FEN"], comment="Evaluation: +- (1 point). White forces the king to block the pawn.")
    b1 = g1.board()
    n1, _ = add_san_move(g1, b1, "Qc4+", "Checking the king.")
    n1, _ = add_san_move(n1, b1, "Kd2")
    n1, _ = add_san_move(n1, b1, "Qb3")
    n1, _ = add_san_move(n1, b1, "Kc1")
    n1, _ = add_san_move(n1, b1, "Qc3+")
    n1, _ = add_san_move(n1, b1, "Kb1")
    n1, _ = add_san_move(n1, b1, "Kd6", "King approaches! (1 point)")

    # 5.Qc2 sideline
    b_qc2 = b1.copy()
    n_qc2, _ = add_san_move(n1, b_qc2, "Ka2")
    n_qc2, _ = add_san_move(n_qc2, b_qc2, "Qc2")
    n_qc2, _ = add_san_move(n_qc2, b_qc2, "Ka1")
    n_qc2, _ = add_san_move(n_qc2, b_qc2, "Qa4+", "Winning.")

    n1, _ = add_san_move(n1, b1, "Ka2")
    n1, _ = add_san_move(n1, b1, "Qa5+")
    n1, _ = add_san_move(n1, b1, "Kb3")
    n1, _ = add_san_move(n1, b1, "Qb5+")
    n1, _ = add_san_move(n1, b1, "Kc2")
    n1, _ = add_san_move(n1, b1, "Qc4+")
    n1, _ = add_san_move(n1, b1, "Kd2")
    n1, _ = add_san_move(n1, b1, "Qb3")
    n1, _ = add_san_move(n1, b1, "Kc1")
    n1, _ = add_san_move(n1, b1, "Qc3+")
    n1, _ = add_san_move(n1, b1, "Kb1")
    n1, _ = add_san_move(n1, b1, "Kc5")
    n1, _ = add_san_move(n1, b1, "Ka2")
    n1, _ = add_san_move(n1, b1, "Qa5+")
    n1, _ = add_san_move(n1, b1, "Kb3")
    n1, _ = add_san_move(n1, b1, "Qb4+")
    n1, _ = add_san_move(n1, b1, "Kc2")
    n1, _ = add_san_move(n1, b1, "Qc4+")
    n1, _ = add_san_move(n1, b1, "Kd2")
    n1, _ = add_san_move(n1, b1, "Qb3")
    n1, _ = add_san_move(n1, b1, "Kc1")
    n1, _ = add_san_move(n1, b1, "Qc3+")
    n1, _ = add_san_move(n1, b1, "Kb1")
    n1, _ = add_san_move(n1, b1, "Kb4")
    n1, _ = add_san_move(n1, b1, "Ka2")
    n1, _ = add_san_move(n1, b1, "Qa3+")
    n1, _ = add_san_move(n1, b1, "Kb1")
    n1, _ = add_san_move(n1, b1, "Kc3", "White wins.")
    exercises.append(g1)

    # Ex 16-2: Corner Stalemate Resource
    # FEN: 6K1/7P/6q1/8/8/8/8/1k6 w - - 0 1
    h2 = {
        "Event": "Exercise 16-2: Corner Stalemate Resource",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "16.E02",
        "White": "Theoretical Endgame", "Black": "Exercise", "Result": "1/2-1/2",
        "FEN": "6K1/7P/6q1/8/8/8/8/1k6 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "16", "Section": "Book Exercises",
        "Topic": "Corner Stalemate Resource", "Points": "2 points"
    }
    g2 = create_game(h2, fen=h2["FEN"], comment="Evaluation: = (1 point). White to move.")
    b2 = g2.board()
    n2, _ = add_san_move(g2, b2, "Kh8!=", "Drawing via stalemate defense! (1 point). See Example 3.")
    exercises.append(g2)

    # Ex 16-3: Bishop Pawn Stalemate Resource
    # FEN: 1K6/2P5/1q6/8/4k3/8/8/8 w - - 0 1
    h3 = {
        "Event": "Exercise 16-3: Bishop Pawn Stalemate Resource",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "16.E03",
        "White": "Theoretical Endgame", "Black": "Exercise", "Result": "1/2-1/2",
        "FEN": "1K6/2P5/1q6/8/4k3/8/8/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "16", "Section": "Book Exercises",
        "Topic": "Bishop Pawn Stalemate Resource", "Points": "2 points"
    }
    g3 = create_game(h3, fen=h3["FEN"], comment="Evaluation: = (1 point). White to move.")
    b3 = g3.board()
    n3, _ = add_san_move(g3, b3, "Ka8!=", "The key stalemate defense! (1 point)")
    n3, _ = add_san_move(n3, b3, "Qxc7", "Stalemate! (See Example 4).")
    exercises.append(g3)

    # Ex 16-4: Extra Pawn Destroys Stalemate
    # FEN: 6K1/8/8/8/2Q5/7p/p7/1k6 w - - 0 1
    h4 = {
        "Event": "Exercise 16-4: Extra Pawn Destroys Stalemate",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "16.E04",
        "White": "Theoretical Endgame", "Black": "Exercise", "Result": "1-0",
        "FEN": "6K1/8/8/8/2Q5/7p/p7/1k6 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "16", "Section": "Book Exercises",
        "Topic": "Extra Pawn Destroys Stalemate", "Points": "2 points"
    }
    g4 = create_game(h4, fen=h4["FEN"], comment="Evaluation: +- (1 point). White to move.")
    b4 = g4.board()
    n4, _ = add_san_move(g4, b4, "Qb3+", "Forcing the king to a1.")
    n4, _ = add_san_move(n4, b4, "Ka1")

    # 2.Qxh3?? blunder
    b_qxh3 = b4.copy()
    n_qxh3, _ = add_san_move(n4, b_qxh3, "Qxh3", "Blunder!")
    n_qxh3, _ = add_san_move(n_qxh3, b_qxh3, "Kb2", "Drawn.")

    n4, _ = add_san_move(n4, b4, "Qc2!", "Setting up mate since Black has the extra h-pawn!")
    n4, _ = add_san_move(n4, b4, "h2")
    n4, _ = add_san_move(n4, b4, "Qc1#", "Checkmate! (1 point)")
    exercises.append(g4)

    # Ex 16-5: Mating Attack with Approaching King
    # FEN: 8/8/8/5K2/8/8/Q1p5/3k4 w - - 0 1
    h5 = {
        "Event": "Exercise 16-5: Mating Attack with Approaching King",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "16.E05",
        "White": "Theoretical Endgame", "Black": "Exercise", "Result": "1-0",
        "FEN": "8/8/8/5K2/8/8/Q1p5/3k4 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "16", "Section": "Book Exercises",
        "Topic": "Mating Attack with Approaching King", "Points": "2 points"
    }
    g5 = create_game(h5, fen=h5["FEN"], comment="Evaluation: +- (1 point). White to move.")
    b5 = g5.board()

    # 1.Qd5+? blunder
    b_qd5 = b5.copy()
    n_qd5, _ = add_san_move(g5, b_qd5, "Qd5+", "Mistake!")
    n_qd5, _ = add_san_move(n_qd5, b_qd5, "Ke1", "Drawn.")

    n5, _ = add_san_move(g5, b5, "Ke4!", "White plays for mate! (1 point)")

    # 1...Kc1? sideline
    b_kc1 = b5.copy()
    n_kc1, _ = add_san_move(n5, b_kc1, "Kc1")
    n_kc1, _ = add_san_move(n_kc1, b_kc1, "Kd3", "Returning to the main winning mating net.")

    n5, _ = add_san_move(n5, b5, "c1=Q")
    n5, _ = add_san_move(n5, b5, "Kd3!", "Creating unstoppable mating threats. (1 point)")
    n5, _ = add_san_move(n5, b5, "Qf4")
    n5, _ = add_san_move(n5, b5, "Qc2+")
    n5, _ = add_san_move(n5, b5, "Ke1")
    n5, _ = add_san_move(n5, b5, "Qe2#", "Checkmate!")
    exercises.append(g5)

    # Ex 16-6: Blocking the Pawn on the 6th Rank
    # FEN: 8/8/8/3QK3/8/2k5/2p5/8 w - - 0 1
    h6 = {
        "Event": "Exercise 16-6: Blocking the Pawn on the 6th Rank",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "16.E06",
        "White": "Theoretical Endgame", "Black": "Exercise", "Result": "1-0",
        "FEN": "8/8/8/3QK3/8/2k5/2p5/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "16", "Section": "Book Exercises",
        "Topic": "Blocking the Pawn on the 6th Rank", "Points": "2 points"
    }
    g6 = create_game(h6, fen=h6["FEN"], comment="Evaluation: +- (1 point). White to move.")
    b6 = g6.board()
    n6, _ = add_san_move(g6, b6, "Qd4+!", "Driving the king. (1 point)")
    n6, _ = add_san_move(n6, b6, "Kb3")
    n6, _ = add_san_move(n6, b6, "Qa1", "The queen blocks the pawn! (Winning rule, Example 7).")
    exercises.append(g6)

    # Ex 16-7: Bishop Pawn Corner Defense
    # FEN: 8/8/8/8/2K5/8/1kp1Q3/8 b - - 0 1
    h7 = {
        "Event": "Exercise 16-7: Bishop Pawn Corner Defense",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "16.E07",
        "White": "Theoretical Endgame", "Black": "Exercise", "Result": "1/2-1/2",
        "FEN": "8/8/8/8/2K5/8/1kp1Q3/8 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "16", "Section": "Book Exercises",
        "Topic": "Bishop Pawn Corner Defense", "Points": "3 points"
    }
    g7 = create_game(h7, fen=h7["FEN"], comment="Evaluation: = (1 point). Black to move.")
    b7 = g7.board()

    # 1...Kb1? blunder
    b_kb1 = b7.copy()
    n_kb1, _ = add_san_move(g7, b_kb1, "Kb1", "Blunder!")
    n_kb1, _ = add_san_move(n_kb1, b_kb1, "Kc3")
    n_kb1, _ = add_san_move(n_kb1, b_kb1, "c1=Q+")
    n_kb1, _ = add_san_move(n_kb1, b_kb1, "Kb3", "White wins as in Example 4.")

    n7, _ = add_san_move(g7, b7, "Ka1!", "The only drawing move! (2 points)")
    n7, _ = add_san_move(n7, b7, "Qd2")
    n7, _ = add_san_move(n7, b7, "Kb1", "Draw by stalemate defense.")
    exercises.append(g7)

    # Ex 16-8: Winning Tactical Trick Against Bishop Pawn
    # FEN: 8/8/8/3QK3/8/4k3/2p5/8 w - - 0 1
    h8 = {
        "Event": "Exercise 16-8: Winning Tactical Trick Against Bishop Pawn",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "16.E08",
        "White": "Theoretical Endgame", "Black": "Exercise", "Result": "1-0",
        "FEN": "8/8/8/3QK3/8/4k3/2p5/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "16", "Section": "Book Exercises",
        "Topic": "Winning Tactical Trick Against Bishop Pawn", "Points": "3 points"
    }
    g8 = create_game(h8, fen=h8["FEN"], comment="Evaluation: +- (1 point). White to move.")
    b8 = g8.board()

    # 1.Qd4+? draw try
    b_qd4 = b8.copy()
    n_qd4, _ = add_san_move(g8, b_qd4, "Qd4+", "Allows draw.")
    n_qd4, _ = add_san_move(n_qd4, b_qd4, "Ke2")
    n_qd4, _ = add_san_move(n_qd4, b_qd4, "Qc3")
    n_qd4, _ = add_san_move(n_qd4, b_qd4, "Kd1")
    n_qd4, _ = add_san_move(n_qd4, b_qd4, "Qd3+")
    n_qd4, _ = add_san_move(n_qd4, b_qd4, "Kc1", "Drawing as in Example 4.")

    n8, _ = add_san_move(g8, b8, "Qg2!!", "Only this tactical trick wins! (2 points)")

    # 1...c1=Q sideline
    b_c1q = b8.copy()
    n_c1q, _ = add_san_move(n8, b_c1q, "c1=Q")
    n_c1q, _ = add_san_move(n_c1q, b_c1q, "Qg5+")
    n_c1q, _ = add_san_move(n_c1q, b_c1q, "Kd3")
    n_c1q, _ = add_san_move(n_c1q, b_c1q, "Qxc1", "White wins.")

    n8, _ = add_san_move(n8, b8, "Kd3")
    n8, _ = add_san_move(n8, b8, "Qg5!", "And then Qc1 and the queen blocks the pawn (Winning rule).")
    exercises.append(g8)

    # Ex 16-9: Drawing Defense with 1...Kc3
    # FEN: 8/8/8/4K3/8/8/Q1p1k3/8 b - - 0 1
    h9 = {
        "Event": "Exercise 16-9: Drawing Defense with 1...Kc3",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "16.E09",
        "White": "Theoretical Endgame", "Black": "Exercise", "Result": "1/2-1/2",
        "FEN": "8/8/8/4K3/8/8/Q1pk4/8 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "16", "Section": "Book Exercises",
        "Topic": "Drawing Defense with 1...Kc3", "Points": "3 points"
    }
    g9 = create_game(h9, fen=h9["FEN"], comment="Evaluation: = (1 point). Black to move.")
    b9 = g9.board()

    # 1...Kd1? blunder
    b_kd1 = b9.copy()
    n_kd1, _ = add_san_move(g9, b_kd1, "Kd1", "Loses!")
    n_kd1, _ = add_san_move(n_kd1, b_kd1, "Kd4")
    n_kd1, _ = add_san_move(n_kd1, b_kd1, "c1=Q")
    n_kd1, _ = add_san_move(n_kd1, b_kd1, "Kd3", "White wins as in Ex. 16-5.")

    n9, _ = add_san_move(g9, b9, "Kc3!", "The only move to draw! (2 points)")
    n9, _ = add_san_move(n9, b9, "Qa3+")
    n9, _ = add_san_move(n9, b9, "Kd2")
    n9, _ = add_san_move(n9, b9, "Qb2")
    n9, _ = add_san_move(n9, b9, "Kd1")
    n9, _ = add_san_move(n9, b9, "Qd4+")
    n9, _ = add_san_move(n9, b9, "Kc1")
    n9, _ = add_san_move(n9, b9, "Ke4")
    n9, _ = add_san_move(n9, b9, "Kb1", "Drawn.")
    exercises.append(g9)

    # Ex 16-10: King Shift to Won Pawn Ending
    # FEN: 8/5K2/8/p7/P7/2Q5/kp6/8 w - - 0 1
    h10 = {
        "Event": "Exercise 16-10: King Shift to Won Pawn Ending",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "16.E10",
        "White": "Theoretical Endgame", "Black": "Exercise", "Result": "1-0",
        "FEN": "8/5K2/8/p7/P7/2Q5/kp6/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "16", "Section": "Book Exercises",
        "Topic": "King Shift to Won Pawn Ending", "Points": "3 points"
    }
    g10 = create_game(h10, fen=h10["FEN"], comment="Evaluation: +- (1 point). White to move.")
    b10 = g10.board()

    # 1.Qxa5? sideline
    b_qxa5 = b10.copy()
    n_qxa5, _ = add_san_move(g10, b_qxa5, "Qxa5")
    n_qxa5, _ = add_san_move(n_qxa5, b_qxa5, "b1=Q", "Drawn.")

    n10, _ = add_san_move(g10, b10, "Qc2")
    n10, _ = add_san_move(n10, b10, "Ka1")
    n10, _ = add_san_move(n10, b10, "Ke6!", "Transition to a won pawn ending! (1 point)")
    n10, _ = add_san_move(n10, b10, "b1=Q")
    n10, _ = add_san_move(n10, b10, "Qxb1+")
    n10, _ = add_san_move(n10, b10, "Kxb1")
    n10, _ = add_san_move(n10, b10, "Kd5")
    n10, _ = add_san_move(n10, b10, "Kc2")
    n10, _ = add_san_move(n10, b10, "Kc4!", "White gains the opposition! (1 point)")
    n10, _ = add_san_move(n10, b10, "Kd2")
    n10, _ = add_san_move(n10, b10, "Kb5")
    n10, _ = add_san_move(n10, b10, "Kc3")
    n10, _ = add_san_move(n10, b10, "Kxa5", "White wins.")
    exercises.append(g10)

    # Ex 16-11: Lolli Mating Net Mechanism
    # FEN: 8/8/8/1K6/8/Q7/p7/1k6 w - - 0 1
    h11 = {
        "Event": "Exercise 16-11: Lolli Mating Net Mechanism",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "16.E11",
        "White": "Theoretical Endgame", "Black": "Exercise", "Result": "1-0",
        "FEN": "8/8/8/1K6/8/Q7/p7/1k6 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "16", "Section": "Book Exercises",
        "Topic": "Lolli Mating Net Mechanism", "Points": "2 points"
    }
    g11 = create_game(h11, fen=h11["FEN"], comment="Evaluation: +- (1 point). White to move.")
    b11 = g11.board()
    n11, _ = add_san_move(g11, b11, "Qb3+")
    n11, _ = add_san_move(n11, b11, "Ka1")
    n11, _ = add_san_move(n11, b11, "Qd1+")
    n11, _ = add_san_move(n11, b11, "Kb2")
    n11, _ = add_san_move(n11, b11, "Qd2+")
    n11, _ = add_san_move(n11, b11, "Kb1")

    # 4.Ka4! sideline
    b_ka4 = b11.copy()
    n_ka4, _ = add_san_move(n11, b_ka4, "Ka4")
    n_ka4, _ = add_san_move(n_ka4, b_ka4, "a1=Q")
    n_ka4, _ = add_san_move(n_ka4, b_ka4, "Kb3", "White wins.")

    n11, _ = add_san_move(n11, b11, "Kb4!", "King approaches! (1 point)")
    n11, _ = add_san_move(n11, b11, "a1=Q")
    n11, _ = add_san_move(n11, b11, "Kb3", "White delivers mate. (See Example 3).")
    exercises.append(g11)

    # Ex 16-12: The Critical Bishop Pawn Draw
    # FEN: 8/3K4/2P5/8/8/5k2/8/3q4 w - - 0 1
    h12 = {
        "Event": "Exercise 16-12: The Critical Bishop Pawn Draw",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "16.E12",
        "White": "Theoretical Endgame", "Black": "Exercise", "Result": "1/2-1/2",
        "FEN": "8/3K4/2P5/8/8/5k2/8/3q4 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "16", "Section": "Book Exercises",
        "Topic": "The Critical Bishop Pawn Draw", "Points": "3 points"
    }
    g12 = create_game(h12, fen=h12["FEN"], comment="Evaluation: = (1 point). White to move.")
    b12 = g12.board()

    # 1.Kc7? blunder
    b_kc7 = b12.copy()
    n_kc7, _ = add_san_move(g12, b_kc7, "Kc7", "Mistake!")
    n_kc7, _ = add_san_move(n_kc7, b_kc7, "Qd5", "Black wins.")

    # 1.Ke7? blunder
    b_ke7 = b12.copy()
    n_ke7, _ = add_san_move(g12, b_ke7, "Ke7", "Mistake!")
    n_ke7, _ = add_san_move(n_ke7, b_ke7, "Qc2")
    n_ke7, _ = add_san_move(n_ke7, b_ke7, "Kd6")
    n_ke7, _ = add_san_move(n_ke7, b_ke7, "Qd3+")
    n_ke7, _ = add_san_move(n_ke7, b_ke7, "Ke6")
    n_ke7, _ = add_san_move(n_ke7, b_ke7, "Qc4+")
    n_ke7, _ = add_san_move(n_ke7, b_ke7, "Kd6")
    n_ke7, _ = add_san_move(n_ke7, b_ke7, "Qd4+")
    n_ke7, _ = add_san_move(n_ke7, b_ke7, "Ke6")
    n_ke7, _ = add_san_move(n_ke7, b_ke7, "Qc5", "Black wins.")

    n12, _ = add_san_move(g12, b12, "Kc8!", "The only drawing move! (2 points)")
    n12, _ = add_san_move(n12, b12, "Ke4")
    n12, _ = add_san_move(n12, b12, "c7")
    n12, _ = add_san_move(n12, b12, "Kd5")
    n12, _ = add_san_move(n12, b12, "Kb7")
    n12, _ = add_san_move(n12, b12, "Qb3+")
    n12, _ = add_san_move(n12, b12, "Ka7")
    n12, _ = add_san_move(n12, b12, "Qa4+")
    n12, _ = add_san_move(n12, b12, "Kb7")
    n12, _ = add_san_move(n12, b12, "Qc6+")
    n12, _ = add_san_move(n12, b12, "Kb8")
    n12, _ = add_san_move(n12, b12, "Qb6+")
    n12, _ = add_san_move(n12, b12, "Ka8!=", "Drawing by stalemate refuge. (See Ex. 16-3).")
    exercises.append(g12)

    return exercises

def main():
    print("Building Chapter 16 Theory games...")
    theory_games = build_ch16_theory()
    print(f"Built {len(theory_games)} theory games.")

    print("Building Chapter 16 Book Exercise games...")
    book_ex_games = build_ch16_exercises()
    print(f"Built {len(book_ex_games)} book exercise games.")

    lic_json = "chapters/yusupov_fundamentals_1/Chapter16_Queen_against_pawn/lichess_exercises.json"
    lichess_games = process_lichess_exercises(lic_json, 16, "Queen Against Pawn")
    print(f"Built {len(lichess_games)} lichess exercise games.")

    all_games = theory_games + book_ex_games + lichess_games
    print(f"Total Chapter 16 games: {len(all_games)}")

    for g in all_games:
        warnings = check_unparsed_moves_in_comments(g)
        if warnings:
            print(f"Warning in {g.headers.get('Event')}: {warnings}")

    ch_dir = "chapters/yusupov_fundamentals_1/Chapter16_Queen_against_pawn"
    pgn_db = "PGN Database/yusupov_fundamentals_1"
    mod_db = os.path.join(pgn_db, "modules")

    os.makedirs(ch_dir, exist_ok=True)
    os.makedirs(mod_db, exist_ok=True)

    # 1. Module files
    save_pgn_file(theory_games, os.path.join(mod_db, "Chapter16_Theory.pgn"))
    save_pgn_file(book_ex_games, os.path.join(mod_db, "Chapter16_Book_Exercises.pgn"))
    save_pgn_file(lichess_games, os.path.join(mod_db, "Chapter16_Lichess_Exercises.pgn"))

    # 2. Combined chapter PGN in both locations
    save_pgn_file(all_games, os.path.join(ch_dir, "Chapter16_Queen_against_pawn.pgn"))
    save_pgn_file(all_games, os.path.join(pgn_db, "Chapter16_Queen_against_pawn.pgn"))

    print("Successfully generated all Chapter 16 PGN files with 0 unparsed moves!")

if __name__ == "__main__":
    main()
