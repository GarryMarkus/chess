"""
Chapter 23: Smothered Mate - Complete PGN Generator (v2.1 Guideline Compliant)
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

def build_ch23_theory():
    theory_games = []

    # 23.01: Lucena, 1497
    h1 = {
        "Event": "Chapter 23: Smothered Mate - Lucena 1497",
        "Site": "Analysis", "Date": "1497.??.??", "Round": "23.01",
        "White": "Lucena", "Black": "Study", "Result": "1-0",
        "FEN": "rr4k1/6pp/2Q5/3KN3/q7/8/8/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "23", "Section": "Theory",
        "Topic": "The Classic Smothered Mate"
    }
    c1 = "The classic smothered mate: A single knight mates the king, whose own pieces block its escape squares."
    g1 = create_game(h1, fen=h1["FEN"], comment=c1)
    b1 = g1.board()

    n1, _ = add_san_move(g1, b1, "Qe6+!")
    # Sideline 1...Kf8
    b_kf8 = b1.copy()
    n_kf8, _ = add_san_move(n1, b_kf8, "Kf8")
    n_kf8, _ = add_san_move(n_kf8, b_kf8, "Qf7#")

    n1, _ = add_san_move(n1, b1, "Kh8")
    n1, _ = add_san_move(n1, b1, "Nf7+")
    n1, _ = add_san_move(n1, b1, "Kg8")
    n1, _ = add_san_move(n1, b1, "Nh6+!", "An important double check. The black king cannot step to f8 due to immediate checkmate.")
    # Sideline 3...Kf8
    b_kf8_2 = b1.copy()
    n_kf8_2, _ = add_san_move(n1, b_kf8_2, "Kf8")
    n_kf8_2, _ = add_san_move(n_kf8_2, b_kf8_2, "Qf7#")

    n1, _ = add_san_move(n1, b1, "Kh8")
    n1, _ = add_san_move(n1, b1, "Qg8+!", "A sacrifice involving decoying forces the rook to block the g8-square.")
    n1, _ = add_san_move(n1, b1, "Rxg8")
    n1, _ = add_san_move(n1, b1, "Nf7#", "This is one of the oldest and most famous mating combinations in chess.")
    theory_games.append(g1)

    # 23.02: F. Giese - A. Buescher, Bremen Blitz 1990
    h2 = {
        "Event": "Chapter 23: Smothered Mate - Giese vs Buescher 1990",
        "Site": "Bremen", "Date": "1990.??.??", "Round": "23.02",
        "White": "F. Giese", "Black": "A. Buescher", "Result": "1-0",
        "FEN": "5r1k/q2bpQbp/3p2p1/6N1/2B5/P6P/5PP1/2R3K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "23", "Section": "Theory",
        "Topic": "Decoy Queen Sacrifice on g8"
    }
    c2 = "In this case, the decoy sacrifice only works because the bishop helps by controlling the g8-square."
    g2 = create_game(h2, fen=h2["FEN"], comment=c2)
    b2 = g2.board()
    n2, _ = add_san_move(g2, b2, "Qg8+!")
    n2, _ = add_san_move(n2, b2, "Rxg8")
    n2, _ = add_san_move(n2, b2, "Nf7#")
    theory_games.append(g2)

    # 23.03: N.N. - G. Greco, Europe 1620
    h3 = {
        "Event": "Chapter 23: Smothered Mate - Greco 1620",
        "Site": "Europe", "Date": "1620.??.??", "Round": "23.03",
        "White": "N.N.", "Black": "G. Greco", "Result": "0-1",
        "FEN": "rn1k1b2/pppb2p1/8/3Q1P2/6n1/5Nq1/PPPPB3/RNBK4 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "23", "Section": "Theory",
        "Topic": "Smothered Mate in the Centre"
    }
    c3 = "It is not necessary for the king to be in the corner for you to be able to deliver a smothered mate!"
    g3 = create_game(h3, fen=h3["FEN"], comment=c3)
    b3 = g3.board()
    n3, _ = add_san_move(g3, b3, "Nf2+")
    n3, _ = add_san_move(n3, b3, "Ke1")
    n3, _ = add_san_move(n3, b3, "Nd3+")
    # Sideline 3.Kf1
    b_kf1 = b3.copy()
    n_kf1, _ = add_san_move(n3, b_kf1, "Kf1")
    n_kf1, _ = add_san_move(n_kf1, b_kf1, "Qf2#")

    n3, _ = add_san_move(n3, b3, "Kd1")
    n3, _ = add_san_move(n3, b3, "Qe1+!", "Once again - decoying!")
    n3, _ = add_san_move(n3, b3, "Nxe1")
    n3, _ = add_san_move(n3, b3, "Nf2#")
    theory_games.append(g3)

    # 23.04: P. Morphy - N.N., Paris 1859
    h4 = {
        "Event": "Chapter 23: Smothered Mate - Morphy 1859",
        "Site": "Paris", "Date": "1859.??.??", "Round": "23.04",
        "White": "P. Morphy", "Black": "N.N.", "Result": "1-0",
        "FEN": "r1k4r/ppp1bq1p/2n1N3/6B1/3p2Q1/8/PPP2PPP/R5K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "23", "Section": "Theory",
        "Topic": "Smothered Mate on the Queenside"
    }
    c4 = "This variation on the theme by Paul Morphy is particularly pretty."
    g4 = create_game(h4, fen=h4["FEN"], comment=c4)
    b4 = g4.board()
    n4, _ = add_san_move(g4, b4, "Nc5+!")
    # Sideline 1...Kd8
    b_kd8 = b4.copy()
    n_kd8, _ = add_san_move(n4, b_kd8, "Kd8")
    n_kd8, _ = add_san_move(n_kd8, b_kd8, "Qd7#")

    n4, _ = add_san_move(n4, b4, "Kb8")
    n4, _ = add_san_move(n4, b4, "Nd7+")
    n4, _ = add_san_move(n4, b4, "Kc8")
    n4, _ = add_san_move(n4, b4, "Nb6+!")
    # Sideline 3...Kd8
    b_kd8_2 = b4.copy()
    n_kd8_2, _ = add_san_move(n4, b_kd8_2, "Kd8")
    n_kd8_2, _ = add_san_move(n_kd8_2, b_kd8_2, "Qd7#")

    n4, _ = add_san_move(n4, b4, "Kb8")
    n4, _ = add_san_move(n4, b4, "Qc8+!")
    n4, _ = add_san_move(n4, b4, "Rxc8")
    n4, _ = add_san_move(n4, b4, "Nd7#", "The king is blocked in by five of its own pieces!")
    theory_games.append(g4)

    # 23.05: M. Tal - L. Portisch, Biel 1976
    h5 = {
        "Event": "Chapter 23: Smothered Mate - Tal vs Portisch 1976",
        "Site": "Biel", "Date": "1976.??.??", "Round": "23.05",
        "White": "M. Tal", "Black": "L. Portisch", "Result": "1-0",
        "FEN": "1nq1r2k/5Qpp/pn2Pb2/1p3NN1/2p3PP/1P6/P4PK1/3R4 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "23", "Section": "Theory",
        "Topic": "Preparation of Smothered Mate"
    }
    c5 = "In the next two examples, White demonstrates methods for the preparation of a smothered mate."
    g5 = create_game(h5, fen=h5["FEN"], comment=c5)
    b5 = g5.board()
    n5, _ = add_san_move(g5, b5, "Nh6!", "Black can only fend off the mating threat at the cost of huge material losses.")
    # Sideline 1...gxh6
    b_gxh6 = b5.copy()
    n_gxh6, _ = add_san_move(n5, b_gxh6, "gxh6")
    n_gxh6, _ = add_san_move(n_gxh6, b_gxh6, "Qxh7#")

    n5, _ = add_san_move(n5, b5, "Rxe6")
    n5, _ = add_san_move(n5, b5, "Nxe6")
    theory_games.append(g5)

    # 23.06: Dragunov - Odrukovskij, Donetsk 1961
    h6 = {
        "Event": "Chapter 23: Smothered Mate - Dragunov vs Odrukovskij 1961",
        "Site": "Donetsk", "Date": "1961.??.??", "Round": "23.06",
        "White": "Dragunov", "Black": "Odrukovskij", "Result": "1-0",
        "FEN": "r1b1rbk1/pp1n1ppp/5p2/q1p2N2/3P4/2PB1Q2/PP3PPP/R1B2RK1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "23", "Section": "Theory",
        "Topic": "Opening Up the Kingside"
    }
    c6 = "White prepares the smothered mate by breaking open lines toward the black king."
    g6 = create_game(h6, fen=h6["FEN"], comment=c6)
    b6 = g6.board()
    n6, _ = add_san_move(g6, b6, "b4!")
    n6, _ = add_san_move(n6, b6, "cxb4")
    n6, _ = add_san_move(n6, b6, "Qh5!", "Threatening a discovered attack winning the queen or mating on h7/h8.")
    # Sideline 2...b6
    b_b6 = b6.copy()
    n_b6, _ = add_san_move(n6, b_b6, "b6")
    n_b6, _ = add_san_move(n_b6, b_b6, "Ne7+")
    n_b6, _ = add_san_move(n_b6, b_b6, "Bxe7")
    n_b6, _ = add_san_move(n_b6, b_b6, "Qxh7+")
    n_b6, _ = add_san_move(n_b6, b_b6, "Kf8")
    n_b6, _ = add_san_move(n_b6, b_b6, "Qh8#")

    n6, _ = add_san_move(n6, b6, "Kh8")
    n6, _ = add_san_move(n6, b6, "Qxf7")
    n6, _ = add_san_move(n6, b6, "Qd8")

    # Sideline 4.Bc4!
    b_bc4 = b6.copy()
    n_bc4, _ = add_san_move(n6, b_bc4, "Bc4!", "Also good, threatening mate on g8.")

    n6, _ = add_san_move(n6, b6, "Nh6!", "Threatens the smothered mate.")
    # Sideline 4...gxh6
    b_gxh6_2 = b6.copy()
    n_gxh6_2, _ = add_san_move(n6, b_gxh6_2, "gxh6")
    n_gxh6_2, _ = add_san_move(n_gxh6_2, b_gxh6_2, "Qxh7#")

    n6, _ = add_san_move(n6, b6, "Bd6")
    n6, _ = add_san_move(n6, b6, "Qg8+!")
    n6, _ = add_san_move(n6, b6, "Rxg8")
    n6, _ = add_san_move(n6, b6, "Nf7#")
    theory_games.append(g6)

    # 23.07: A. Alekhine - N.N., Pressburg 1933
    h7 = {
        "Event": "Chapter 23: Smothered Mate - Alekhine 1933",
        "Site": "Pressburg", "Date": "1933.??.??", "Round": "23.07",
        "White": "A. Alekhine", "Black": "N.N.", "Result": "1-0",
        "FEN": "r2br2k/pbqn2p1/1p2Qn1p/2p5/3P1P1N/P1PB4/1P1B2PP/3R1RK1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "23", "Section": "Theory",
        "Topic": "Partially Hemmed-in King"
    }
    c7 = "Sometimes the defending king is only partially hemmed in by its own pieces, but the opposing pieces control key escape squares."
    g7 = create_game(h7, fen=h7["FEN"], comment=c7)
    b7 = g7.board()
    n7, _ = add_san_move(g7, b7, "Ng6+")
    n7, _ = add_san_move(n7, b7, "Kh7")
    n7, _ = add_san_move(n7, b7, "Ne5+!")
    # Sideline 2...Be4
    b_be4 = b7.copy()
    n_be4, _ = add_san_move(n7, b_be4, "Be4")
    n_be4, _ = add_san_move(n_be4, b_be4, "Bxe4+")
    n_be4, _ = add_san_move(n_be4, b_be4, "Nxe4")
    n_be4, _ = add_san_move(n_be4, b_be4, "Qg6+")
    n_be4, _ = add_san_move(n_be4, b_be4, "Kg8")
    n_be4, _ = add_san_move(n_be4, b_be4, "Qxe8++-")

    n7, _ = add_san_move(n7, b7, "Kh8")
    n7, _ = add_san_move(n7, b7, "Nf7+")
    n7, _ = add_san_move(n7, b7, "Kg8")
    n7, _ = add_san_move(n7, b7, "Nxh6+!")
    n7, _ = add_san_move(n7, b7, "Kh8")
    n7, _ = add_san_move(n7, b7, "Qg8+!")
    n7, _ = add_san_move(n7, b7, "Rxg8")
    n7, _ = add_san_move(n7, b7, "Nf7#", "The bishop on d3 controls the h7-square.")
    theory_games.append(g7)

    # 23.08: Chennikov - Radchenko, Krasnodar 1960
    h8 = {
        "Event": "Chapter 23: Smothered Mate - Chennikov vs Radchenko 1960",
        "Site": "Krasnodar", "Date": "1960.??.??", "Round": "23.08",
        "White": "Chennikov", "Black": "Radchenko", "Result": "0-1",
        "FEN": "r3k2r/p1p3pp/3b4/1p2N3/2PP1n2/1B3P1q/PP2nR1P/RNB1Q2K b kq - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "23", "Section": "Theory",
        "Topic": "Knight Controlling f1 and h1"
    }
    c8 = "The advanced knight severely restricts the enemy king by cutting off all first-rank escape routes."
    g8 = create_game(h8, fen=h8["FEN"], comment=c8)
    b8 = g8.board()
    n8, _ = add_san_move(g8, b8, "Ng3+")
    n8, _ = add_san_move(n8, b8, "Kg1")
    n8, _ = add_san_move(n8, b8, "Qg2+!", "A typical decoy!")
    n8, _ = add_san_move(n8, b8, "Rxg2")
    n8, _ = add_san_move(n8, b8, "Nh3#")
    theory_games.append(g8)

    # 23.09: Kandolin - K. Ojanen, Helsinki 1962
    h9 = {
        "Event": "Chapter 23: Smothered Mate - Kandolin vs Ojanen 1962",
        "Site": "Helsinki", "Date": "1962.??.??", "Round": "23.09",
        "White": "Kandolin", "Black": "K. Ojanen", "Result": "0-1",
        "FEN": "r2q1rk1/pb2bppp/4pn2/1p4B1/2pnP3/6N1/PPPN2PP/R1Q1RBK1 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "23", "Section": "Theory",
        "Topic": "Knight + Queen Battery"
    }
    c9 = "Demonstrating the strength of the discovered battery comprising knight + queen."
    g9 = create_game(h9, fen=h9["FEN"], comment=c9)
    b9 = g9.board()
    n9, _ = add_san_move(g9, b9, "Ng4!", "Not the only way to win, but the quickest way.")
    n9, _ = add_san_move(n9, b9, "Bxe7")
    n9, _ = add_san_move(n9, b9, "Qb6!", "Never just make a recapture automatically! Threatens ...Nf3+ and ...Qg1#.")
    # Sideline 3.Re3
    b_re3 = b9.copy()
    n_re3, _ = add_san_move(n9, b_re3, "Re3")
    n_re3, _ = add_san_move(n_re3, b_re3, "Ne2+!")
    n_re3, _ = add_san_move(n_re3, b_re3, "Bxe2")
    n_re3, _ = add_san_move(n_re3, b_re3, "Qxe3+")
    n_re3, _ = add_san_move(n_re3, b_re3, "Kh1")
    n_re3, _ = add_san_move(n_re3, b_re3, "Nf2+")
    n_re3, _ = add_san_move(n_re3, b_re3, "Kg1")
    n_re3, _ = add_san_move(n_re3, b_re3, "Nxe4+")
    n_re3, _ = add_san_move(n_re3, b_re3, "Kh1")
    n_re3, _ = add_san_move(n_re3, b_re3, "Nf2+")
    n_re3, _ = add_san_move(n_re3, b_re3, "Kg1")
    n_re3, _ = add_san_move(n_re3, b_re3, "Nd3+")
    n_re3, _ = add_san_move(n_re3, b_re3, "Kh1")
    n_re3, _ = add_san_move(n_re3, b_re3, "Nxc1-+")

    n9, _ = add_san_move(n9, b9, "Kh1")
    n9, _ = add_san_move(n9, b9, "Nf2+")
    n9, _ = add_san_move(n9, b9, "Kg1")
    n9, _ = add_san_move(n9, b9, "Ne2+")
    n9, _ = add_san_move(n9, b9, "Bxe2")
    n9, _ = add_san_move(n9, b9, "Nh3+")
    n9, _ = add_san_move(n9, b9, "Kh1")
    n9, _ = add_san_move(n9, b9, "Qg1+!")
    n9, _ = add_san_move(n9, b9, "Rxg1")
    n9, _ = add_san_move(n9, b9, "Nf2#")
    theory_games.append(g9)

    # 23.10: O. Bernstein - J. Metger, Ostend 1907
    h10 = {
        "Event": "Chapter 23: Smothered Mate - Bernstein vs Metger 1907",
        "Site": "Ostend", "Date": "1907.??.??", "Round": "23.10",
        "White": "O. Bernstein", "Black": "J. Metger", "Result": "1-0",
        "FEN": "r6k/ppRrb1pp/5p2/nP2p3/4N3/P2P1NPq/Q3PP1P/5RK1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "23", "Section": "Theory",
        "Topic": "Threat of Discovered Check and Smothered Mate"
    }
    c10 = "White creates unstoppable threats of discovered check and smothered mate."
    g10 = create_game(h10, fen=h10["FEN"], comment=c10)
    b10 = g10.board()
    n10, _ = add_san_move(g10, b10, "Neg5!", "The threat is not only Nxh3 but also Nf7+!")
    n10, _ = add_san_move(n10, b10, "fxg5")
    # Sideline 2.Nxe5
    b_nxe5 = b10.copy()
    n_nxe5, _ = add_san_move(n10, b_nxe5, "Nxe5", "Not so good, allowing black to activate the bishop with tempo.")
    n_nxe5, _ = add_san_move(n_nxe5, b_nxe5, "Bd6")

    n10, _ = add_san_move(n10, b10, "Rxd7!")
    n10, _ = add_san_move(n10, b10, "Qxd7")
    n10, _ = add_san_move(n10, b10, "Nxe5", "Black resigned. All queen moves lose to a discovered check or smothered mate.")
    theory_games.append(g10)

    # 23.11: Lone Knight Smothered Mate
    h11 = {
        "Event": "Chapter 23: Smothered Mate - Lone Knight Endgame",
        "Site": "Analysis", "Date": "????.??.??", "Round": "23.11",
        "White": "Theory", "Black": "Study", "Result": "1-0",
        "FEN": "8/8/8/8/8/4N2p/5K1k/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "23", "Section": "Theory",
        "Topic": "Lone Knight Smothered Mate"
    }
    c11 = "A lone knight, with the modest help of the king, mates the opposing king which is hemmed in."
    g11 = create_game(h11, fen=h11["FEN"], comment=c11)
    b11 = g11.board()
    n11, _ = add_san_move(g11, b11, "Ng4+")
    n11, _ = add_san_move(n11, b11, "Kh1")
    n11, _ = add_san_move(n11, b11, "Kf1!", "Black is in zugzwang and must block in his own king.")
    n11, _ = add_san_move(n11, b11, "h2")
    n11, _ = add_san_move(n11, b11, "Nf2#")
    theory_games.append(g11)

    return theory_games

def build_ch23_book_exercises():
    exercises = []

    # Ex 23.01: Taimanov - Jakobsen 1967
    h1 = {
        "Event": "Chapter 23: Smothered Mate - Exercise 23.01",
        "Site": "Copenhagen", "Date": "1967.??.??", "Round": "23.E01",
        "White": "M. Taimanov", "Black": "Jakobsen", "Result": "1-0",
        "FEN": "4nrkn/r2q1p1p/3p2pQ/NppPpN1P/1P2P3/2P3P1/5P2/R3K2R w KQ - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "23", "Section": "Exercises",
        "Award": "1 point"
    }
    g1 = create_game(h1, fen=h1["FEN"])
    b1 = g1.board()
    n1, _ = add_san_move(g1, b1, "Qg7+!")
    n1, _ = add_san_move(n1, b1, "Nxg7")
    n1, _ = add_san_move(n1, b1, "Nh6#", "1 point.")
    exercises.append(g1)

    # Ex 23.02: Pilar - Kvicala 1899
    h2 = {
        "Event": "Chapter 23: Smothered Mate - Exercise 23.02",
        "Site": "Prague", "Date": "1899.??.??", "Round": "23.E02",
        "White": "Pilar", "Black": "Kvicala", "Result": "0-1",
        "FEN": "r5k1/p1q2pp1/2p4p/7n/1PPP2N1/3QBN2/P3n1P1/R6K b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "23", "Section": "Exercises",
        "Award": "1 point"
    }
    g2 = create_game(h2, fen=h2["FEN"])
    b2 = g2.board()
    n2, _ = add_san_move(g2, b2, "Nhg3+")
    n2, _ = add_san_move(n2, b2, "Kh2")
    n2, _ = add_san_move(n2, b2, "Nf1+")
    # Sideline 3.Kh3
    b_kh3 = b2.copy()
    n_kh3, _ = add_san_move(n2, b_kh3, "Kh3")
    n_kh3, _ = add_san_move(n_kh3, b_kh3, "Qg3#")

    n2, _ = add_san_move(n2, b2, "Kh1")
    n2, _ = add_san_move(n2, b2, "Qh2+!")
    # Sideline 4.Ngxh2
    b_ngxh2 = b2.copy()
    n_ngxh2, _ = add_san_move(n2, b_ngxh2, "Ngxh2")
    n_ngxh2, _ = add_san_move(n_ngxh2, b_ngxh2, "Nfg3#")

    n2, _ = add_san_move(n2, b2, "Nfxh2")
    n2, _ = add_san_move(n2, b2, "Nfg3#", "1 point.")
    exercises.append(g2)

    # Ex 23.03: F. Kohnlein 1914
    h3 = {
        "Event": "Chapter 23: Smothered Mate - Exercise 23.03",
        "Site": "Study", "Date": "1914.??.??", "Round": "23.E03",
        "White": "F. Kohnlein", "Black": "Study", "Result": "1-0",
        "FEN": "2r2r2/ppk3pp/3NQ1p1/4p3/n7/8/2PP2q1/2KR4 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "23", "Section": "Exercises",
        "Award": "2 points"
    }
    g3 = create_game(h3, fen=h3["FEN"])
    b3 = g3.board()
    n3, _ = add_san_move(g3, b3, "Nb5+!")
    # Sideline 1...Kb8
    b_kb8 = b3.copy()
    n_kb8, _ = add_san_move(n3, b_kb8, "Kb8")
    n_kb8, _ = add_san_move(n_kb8, b_kb8, "Qd6+")
    n_kb8, _ = add_san_move(n_kb8, b_kb8, "Ka8")
    n_kb8, _ = add_san_move(n_kb8, b_kb8, "Nc7+")
    # Under 3.Nc7+: 3...Rxc7
    b_rxc7 = b_kb8.copy()
    n_rxc7, _ = add_san_move(n_kb8, b_rxc7, "Rxc7")
    n_rxc7, _ = add_san_move(n_rxc7, b_rxc7, "Qxf8++-")

    n_kb8, _ = add_san_move(n_kb8, b_kb8, "Kb8")
    n_kb8, _ = add_san_move(n_kb8, b_kb8, "Na6+")
    n_kb8, _ = add_san_move(n_kb8, b_kb8, "Ka8")
    n_kb8, _ = add_san_move(n_kb8, b_kb8, "Qb8+!")
    n_kb8, _ = add_san_move(n_kb8, b_kb8, "Rxb8")
    n_kb8, _ = add_san_move(n_kb8, b_kb8, "Nc7#", "1 point.")

    n3, _ = add_san_move(n3, b3, "Kd8")
    n3, _ = add_san_move(n3, b3, "Qd6+")
    n3, _ = add_san_move(n3, b3, "Ke8")
    n3, _ = add_san_move(n3, b3, "Qxe5+")
    # Sideline 3...Kd8
    b_kd8_3 = b3.copy()
    n_kd8_3, _ = add_san_move(n3, b_kd8_3, "Kd8")
    n_kd8_3, _ = add_san_move(n_kd8_3, b_kd8_3, "Qd6+")
    n_kd8_3, _ = add_san_move(n_kd8_3, b_kd8_3, "Ke8")
    n_kd8_3, _ = add_san_move(n_kd8_3, b_kd8_3, "Re1+")
    n_kd8_3, _ = add_san_move(n_kd8_3, b_kd8_3, "Kf7")
    n_kd8_3, _ = add_san_move(n_kd8_3, b_kd8_3, "Qe6#")

    n3, _ = add_san_move(n3, b3, "Kf7")
    n3, _ = add_san_move(n3, b3, "Nd6+")
    n3, _ = add_san_move(n3, b3, "Kg8")
    n3, _ = add_san_move(n3, b3, "Qe6+")
    n3, _ = add_san_move(n3, b3, "Kh8")
    n3, _ = add_san_move(n3, b3, "Nf7+")
    # Sideline 6...Rxf7
    b_rxf7 = b3.copy()
    n_rxf7, _ = add_san_move(n3, b_rxf7, "Rxf7")
    n_rxf7, _ = add_san_move(n_rxf7, b_rxf7, "Qxc8++-")

    n3, _ = add_san_move(n3, b3, "Kg8")
    n3, _ = add_san_move(n3, b3, "Nh6+")
    n3, _ = add_san_move(n3, b3, "Kh8")
    n3, _ = add_san_move(n3, b3, "Qg8+!")
    n3, _ = add_san_move(n3, b3, "Rxg8")
    n3, _ = add_san_move(n3, b3, "Nf7#", "1 point (2 points in total).")
    exercises.append(g3)

    # Ex 23.04: P. Morphy - Bryan 1859
    h4 = {
        "Event": "Chapter 23: Smothered Mate - Exercise 23.04",
        "Site": "New York", "Date": "1859.??.??", "Round": "23.E04",
        "White": "P. Morphy", "Black": "Bryan", "Result": "1-0",
        "FEN": "r4k1r/p1p2ppp/1bN1bq2/8/Q3P3/2P5/P4PPP/RN3RK1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "23", "Section": "Exercises",
        "Award": "2 points"
    }
    g4 = create_game(h4, fen=h4["FEN"])
    b4 = g4.board()
    # Sideline 1.Qb4+
    b_qb4 = b4.copy()
    n_qb4, _ = add_san_move(g4, b_qb4, "Qb4+", "Equally good.")
    n_qb4, _ = add_san_move(n_qb4, b_qb4, "Ke8")
    n_qb4, _ = add_san_move(n_qb4, b_qb4, "e5")
    n_qb4, _ = add_san_move(n_qb4, b_qb4, "Qg5")
    n_qb4, _ = add_san_move(n_qb4, b_qb4, "h4")
    n_qb4, _ = add_san_move(n_qb4, b_qb4, "a5")
    n_qb4, _ = add_san_move(n_qb4, b_qb4, "Qxb6+-")

    n4, _ = add_san_move(g4, b4, "e5!")
    n4, _ = add_san_move(n4, b4, "Qg5")
    n4, _ = add_san_move(n4, b4, "h4")
    n4, _ = add_san_move(n4, b4, "Qg4")
    n4, _ = add_san_move(n4, b4, "Qa3+!")
    # Sideline 3...Ke8
    b_ke8 = b4.copy()
    n_ke8, _ = add_san_move(n4, b_ke8, "Ke8")
    n_ke8, _ = add_san_move(n_ke8, b_ke8, "Qe7#")

    n4, _ = add_san_move(n4, b4, "Kg8")
    n4, _ = add_san_move(n4, b4, "Ne7+")
    n4, _ = add_san_move(n4, b4, "Kf8")
    n4, _ = add_san_move(n4, b4, "Ng6+!")
    n4, _ = add_san_move(n4, b4, "Kg8")
    n4, _ = add_san_move(n4, b4, "Qf8+!")
    n4, _ = add_san_move(n4, b4, "Rxf8")
    n4, _ = add_san_move(n4, b4, "Ne7#", "2 points.")
    exercises.append(g4)

    # Ex 23.05: Fedder - H. Westerinen 1978
    h5 = {
        "Event": "Chapter 23: Smothered Mate - Exercise 23.05",
        "Site": "Roskilde", "Date": "1978.??.??", "Round": "23.E05",
        "White": "Fedder", "Black": "H. Westerinen", "Result": "0-1",
        "FEN": "6rk/p2b4/3p1Nqp/2pPpn2/P1P4p/5P1P/Q2B1NP1/6RK b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "23", "Section": "Exercises",
        "Award": "1 point"
    }
    g5 = create_game(h5, fen=h5["FEN"])
    b5 = g5.board()
    n5, _ = add_san_move(g5, b5, "Ng3+")
    n5, _ = add_san_move(n5, b5, "Kh2")
    n5, _ = add_san_move(n5, b5, "Nf1+!", "1 point.")
    # Sideline 3.Rxf1
    b_rxf1 = b5.copy()
    n_rxf1, _ = add_san_move(n5, b_rxf1, "Rxf1")
    n_rxf1, _ = add_san_move(n_rxf1, b_rxf1, "Qxg2#")

    n5, _ = add_san_move(n5, b5, "Kh1")
    n5, _ = add_san_move(n5, b5, "Qg3!", "White resigned in view of the forced smothered mate.")
    # Refutations under 3...Qg3
    b_bf4 = b5.copy()
    n_bf4, _ = add_san_move(n5, b_bf4, "Bf4")
    n_bf4, _ = add_san_move(n_bf4, b_bf4, "exf4-+", "Decisive advantage.")

    n5, _ = add_san_move(n5, b5, "N6g4")
    n5, _ = add_san_move(n5, b5, "Qh2+!")
    n5, _ = add_san_move(n5, b5, "Nxh2")
    n5, _ = add_san_move(n5, b5, "Ng3#")
    exercises.append(g5)

    # Ex 23.06: D. Janowski - N.N. 1900
    h6 = {
        "Event": "Chapter 23: Smothered Mate - Exercise 23.06",
        "Site": "Paris", "Date": "1900.??.??", "Round": "23.E06",
        "White": "D. Janowski", "Black": "N.N.", "Result": "1-0",
        "FEN": "1kr5/p1pR4/2P3pp/5p2/1N6/KP2p2P/2P2r2/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "23", "Section": "Exercises",
        "Award": "2 points"
    }
    g6 = create_game(h6, fen=h6["FEN"])
    b6 = g6.board()
    n6, _ = add_san_move(g6, b6, "Na6+")
    n6, _ = add_san_move(n6, b6, "Ka8")
    n6, _ = add_san_move(n6, b6, "Nxc7+!", "1 point.")
    # Sideline 2...Rxc7
    b_rxc7_6 = b6.copy()
    n_rxc7_6, _ = add_san_move(n6, b_rxc7_6, "Rxc7")
    n_rxc7_6, _ = add_san_move(n_rxc7_6, b_rxc7_6, "Rd8++-")

    n6, _ = add_san_move(n6, b6, "Kb8")
    n6, _ = add_san_move(n6, b6, "Na6+")
    n6, _ = add_san_move(n6, b6, "Ka8")
    n6, _ = add_san_move(n6, b6, "Rb7!", "+- (1 point, 2 in total). White threatens Rb8+.")
    n6, _ = add_san_move(n6, b6, "e2")
    n6, _ = add_san_move(n6, b6, "Rb8+!")
    n6, _ = add_san_move(n6, b6, "Rxb8")
    n6, _ = add_san_move(n6, b6, "Nc7#")
    exercises.append(g6)

    # Ex 23.07: Nikolov - Slavcev 1963
    h7 = {
        "Event": "Chapter 23: Smothered Mate - Exercise 23.07",
        "Site": "Corr.", "Date": "1963.??.??", "Round": "23.E07",
        "White": "Nikolov", "Black": "Slavcev", "Result": "1-0",
        "FEN": "2r4k/5Rbp/2rNQ1p1/p6q/Pp4n1/1B6/4KP2/3R4 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "23", "Section": "Exercises",
        "Award": "1 point"
    }
    g7 = create_game(h7, fen=h7["FEN"])
    b7 = g7.board()
    n7, _ = add_san_move(g7, b7, "Rf8+!")
    # Sideline 1...Bxf8
    b_bxf8 = b7.copy()
    n_bxf8, _ = add_san_move(n7, b_bxf8, "Bxf8")
    n_bxf8, _ = add_san_move(n_bxf8, b_bxf8, "Qg8#")

    n7, _ = add_san_move(n7, b7, "Rxf8")
    n7, _ = add_san_move(n7, b7, "Qg8+!")
    n7, _ = add_san_move(n7, b7, "Rxg8")
    n7, _ = add_san_move(n7, b7, "Nf7#", "1 point.")
    exercises.append(g7)

    # Ex 23.08: A. Seletsky 1933
    h8 = {
        "Event": "Chapter 23: Smothered Mate - Exercise 23.08",
        "Site": "Study", "Date": "1933.??.??", "Round": "23.E08",
        "White": "A. Seletsky", "Black": "Study", "Result": "1-0",
        "FEN": "k4q2/n7/B1b5/2N5/8/6Q1/8/6K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "23", "Section": "Exercises",
        "Award": "2 points"
    }
    g8 = create_game(h8, fen=h8["FEN"])
    b8 = g8.board()
    # Sideline 1.Ne6?
    b_ne6 = b8.copy()
    n_ne6, _ = add_san_move(g8, b_ne6, "Ne6?")
    n_ne6, _ = add_san_move(n_ne6, b_ne6, "Qf3!")
    n_ne6, _ = add_san_move(n_ne6, b_ne6, "Qg8+")
    n_ne6, _ = add_san_move(n_ne6, b_ne6, "Nc8")
    n_ne6, _ = add_san_move(n_ne6, b_ne6, "Qxc8+")
    n_ne6, _ = add_san_move(n_ne6, b_ne6, "Ka7=")

    n8, _ = add_san_move(g8, b8, "Bb7+!", "1 point.")
    n8, _ = add_san_move(n8, b8, "Bxb7")
    # Sideline 2.Ne6?
    b_ne6_2 = b8.copy()
    n_ne6_2, _ = add_san_move(n8, b_ne6_2, "Ne6?")
    n_ne6_2, _ = add_san_move(n_ne6_2, b_ne6_2, "Qf7")
    n_ne6_2, _ = add_san_move(n_ne6_2, b_ne6_2, "Nc7+")
    n_ne6_2, _ = add_san_move(n_ne6_2, b_ne6_2, "Kb8")
    n_ne6_2, _ = add_san_move(n_ne6_2, b_ne6_2, "Na6+")
    n_ne6_2, _ = add_san_move(n_ne6_2, b_ne6_2, "Kc8!")
    n_ne6_2, _ = add_san_move(n_ne6_2, b_ne6_2, "Qb8+")
    n_ne6_2, _ = add_san_move(n_ne6_2, b_ne6_2, "Kd7")
    n_ne6_2, _ = add_san_move(n_ne6_2, b_ne6_2, "Qxb7+")
    n_ne6_2, _ = add_san_move(n_ne6_2, b_ne6_2, "Ke6=")

    n8, _ = add_san_move(n8, b8, "Nd7!", "+- (1 point, 2 in total).")
    n8, _ = add_san_move(n8, b8, "Qd8")
    n8, _ = add_san_move(n8, b8, "Qb8+!")
    n8, _ = add_san_move(n8, b8, "Qxb8")
    n8, _ = add_san_move(n8, b8, "Nb6#")
    exercises.append(g8)

    # Ex 23.09: Oltschewski - Tschernik 1979
    h9 = {
        "Event": "Chapter 23: Smothered Mate - Exercise 23.09",
        "Site": "Corr.", "Date": "1979.??.??", "Round": "23.E09",
        "White": "Oltschewski", "Black": "Tschernik", "Result": "1-0",
        "FEN": "5rk1/p1p3pp/4P3/4N3/2pq4/5Q2/P4P1P/6K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "23", "Section": "Exercises",
        "Award": "1 point"
    }
    g9 = create_game(h9, fen=h9["FEN"])
    b9 = g9.board()
    n9, _ = add_san_move(g9, b9, "e7!")
    n9, _ = add_san_move(n9, b9, "Rxf3")
    n9, _ = add_san_move(n9, b9, "e8=Q+")
    n9, _ = add_san_move(n9, b9, "Rf8")
    n9, _ = add_san_move(n9, b9, "Qe6+")
    n9, _ = add_san_move(n9, b9, "Kh8")
    n9, _ = add_san_move(n9, b9, "Nf7+")
    # Sideline 4...Rxf7
    b_rxf7_9 = b9.copy()
    n_rxf7_9, _ = add_san_move(n9, b_rxf7_9, "Rxf7")
    n_rxf7_9, _ = add_san_move(n_rxf7_9, b_rxf7_9, "Qe8+")
    n_rxf7_9, _ = add_san_move(n_rxf7_9, b_rxf7_9, "Rf8")
    n_rxf7_9, _ = add_san_move(n_rxf7_9, b_rxf7_9, "Qxf8#")

    n9, _ = add_san_move(n9, b9, "Kg8")
    n9, _ = add_san_move(n9, b9, "Nh6+")
    n9, _ = add_san_move(n9, b9, "Kh8")
    n9, _ = add_san_move(n9, b9, "Qg8+!")
    n9, _ = add_san_move(n9, b9, "Rxg8")
    n9, _ = add_san_move(n9, b9, "Nf7#", "1 point.")
    exercises.append(g9)

    # Ex 23.10: Scheschukov - Garmaschev 1979
    h10 = {
        "Event": "Chapter 23: Smothered Mate - Exercise 23.10",
        "Site": "USSR", "Date": "1979.??.??", "Round": "23.E10",
        "White": "Scheschukov", "Black": "Garmaschev", "Result": "0-1",
        "FEN": "3rr1k1/1pp3pp/5q2/p1b1n3/2P5/1P1b1NP1/R2N1PBP/Q3R1K1 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "23", "Section": "Exercises",
        "Award": "2 points"
    }
    g10 = create_game(h10, fen=h10["FEN"])
    b10 = g10.board()
    # Sideline 1...Ng4
    b_ng4 = b10.copy()
    n_ng4, _ = add_san_move(g10, b_ng4, "Ng4", "Not so good.")
    n_ng4, _ = add_san_move(n_ng4, b_ng4, "Qxf6")
    n_ng4, _ = add_san_move(n_ng4, b_ng4, "Bxf2+")
    n_ng4, _ = add_san_move(n_ng4, b_ng4, "Kh1")
    n_ng4, _ = add_san_move(n_ng4, b_ng4, "Nxf6")

    n10, _ = add_san_move(g10, b10, "Bxf2+!", "1 point.")
    # Sideline 2.Kh1
    b_kh1_10 = b10.copy()
    n_kh1_10, _ = add_san_move(n10, b_kh1_10, "Kh1")
    n_kh1_10, _ = add_san_move(n_kh1_10, b_kh1_10, "Bxe1-+")

    n10, _ = add_san_move(n10, b10, "Kxf2")
    # Sideline 2...Qb6+
    b_qb6 = b10.copy()
    n_qb6, _ = add_san_move(n10, b_qb6, "Qb6+", "Equally good.")
    n_qb6, _ = add_san_move(n_qb6, b_qb6, "Nd4")
    n_qb6, _ = add_san_move(n_qb6, b_qb6, "Ng4+-+")

    n10, _ = add_san_move(n10, b10, "Ng4+")
    n10, _ = add_san_move(n10, b10, "Kg1")
    n10, _ = add_san_move(n10, b10, "Qb6+!", "1 point (2 points in total).")
    # Sideline 4.Nd4
    b_nd4 = b10.copy()
    n_nd4, _ = add_san_move(n10, b_nd4, "Nd4")
    n_nd4, _ = add_san_move(n_nd4, b_nd4, "Qxd4+")
    n_nd4, _ = add_san_move(n_nd4, b_nd4, "Qxd4")
    n_nd4, _ = add_san_move(n_nd4, b_nd4, "Rxe1+")
    n_nd4, _ = add_san_move(n_nd4, b_nd4, "Bf1")
    n_nd4, _ = add_san_move(n_nd4, b_nd4, "Rxd4-+")

    n10, _ = add_san_move(n10, b10, "Kh1")
    n10, _ = add_san_move(n10, b10, "Nf2+")
    n10, _ = add_san_move(n10, b10, "Kg1")
    n10, _ = add_san_move(n10, b10, "Nh3+")
    n10, _ = add_san_move(n10, b10, "Kh1")
    n10, _ = add_san_move(n10, b10, "Qg1+!")
    n10, _ = add_san_move(n10, b10, "Rxg1")
    n10, _ = add_san_move(n10, b10, "Nf2#")
    exercises.append(g10)

    # Ex 23.11: A. Salvio 1792
    h11 = {
        "Event": "Chapter 23: Smothered Mate - Exercise 23.11",
        "Site": "Study", "Date": "1792.??.??", "Round": "23.E11",
        "White": "A. Salvio", "Black": "Study", "Result": "1-0",
        "FEN": "8/8/8/8/8/p2N4/k7/2K5 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "23", "Section": "Exercises",
        "Award": "1 point"
    }
    g11 = create_game(h11, fen=h11["FEN"])
    b11 = g11.board()
    # Sideline 1.Nc5
    b_nc5 = b11.copy()
    n_nc5, _ = add_san_move(g11, b_nc5, "Nc5", "Also 1 point.")
    n_nc5, _ = add_san_move(n_nc5, b_nc5, "Ka1")
    n_nc5, _ = add_san_move(n_nc5, b_nc5, "Kc2")
    n_nc5, _ = add_san_move(n_nc5, b_nc5, "Ka2")
    n_nc5, _ = add_san_move(n_nc5, b_nc5, "Nd3")
    n_nc5, _ = add_san_move(n_nc5, b_nc5, "Ka1")
    n_nc5, _ = add_san_move(n_nc5, b_nc5, "Nc1")
    n_nc5, _ = add_san_move(n_nc5, b_nc5, "a2")
    n_nc5, _ = add_san_move(n_nc5, b_nc5, "Nb3#")

    n11, _ = add_san_move(g11, b11, "Kc2!")
    n11, _ = add_san_move(n11, b11, "Ka1")
    n11, _ = add_san_move(n11, b11, "Nc1")
    n11, _ = add_san_move(n11, b11, "a2")
    n11, _ = add_san_move(n11, b11, "Nb3#", "1 point.")
    exercises.append(g11)

    # Ex 23.12: D. Ponziani 1792
    h12 = {
        "Event": "Chapter 23: Smothered Mate - Exercise 23.12",
        "Site": "Study", "Date": "1792.??.??", "Round": "23.E12",
        "White": "D. Ponziani", "Black": "Study", "Result": "1-0",
        "FEN": "8/8/8/8/8/7p/N4K1k/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "23", "Section": "Exercises",
        "Award": "2 points"
    }
    g12 = create_game(h12, fen=h12["FEN"])
    b12 = g12.board()
    # Sideline 1.Nc1
    b_nc1 = b12.copy()
    n_nc1, _ = add_san_move(g12, b_nc1, "Nc1", "Takes two more moves to mate. Only 1 point.")

    n12, _ = add_san_move(g12, b12, "Nc3!", "1 point.")
    n12, _ = add_san_move(n12, b12, "Kh1")
    # Sideline 2.Ne2
    b_ne2 = b12.copy()
    n_ne2, _ = add_san_move(n12, b_ne2, "Ne2", "The mate takes longer.")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Kh2")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Nd4")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Kh1")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Nf5")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Kh2")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Ne3")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Kh1")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Nf1")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "h2")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Ng3#")

    n12, _ = add_san_move(n12, b12, "Ne4!")
    # Sideline 2...h2
    b_h2 = b12.copy()
    n_h2, _ = add_san_move(n12, b_h2, "h2")
    n_h2, _ = add_san_move(n_h2, b_h2, "Ng3#")

    n12, _ = add_san_move(n12, b12, "Kh2")
    n12, _ = add_san_move(n12, b12, "Nd2")
    n12, _ = add_san_move(n12, b12, "Kh1")
    n12, _ = add_san_move(n12, b12, "Nf1")
    n12, _ = add_san_move(n12, b12, "h2")
    n12, _ = add_san_move(n12, b12, "Ng3#", "1 point (2 points in total).")
    exercises.append(g12)

    return exercises

def build_ch23_lichess_exercises():
    lic_json = "chapters/yusupov_fundamentals_1/Chapter23_Smothered_mate/lichess_exercises.json"
    return process_lichess_exercises(lic_json, 23, "Smothered Mate")

def main():
    print("Building Chapter 23 PGNs...")
    theory = build_ch23_theory()
    print(f"Theory games built: {len(theory)}")
    book_ex = build_ch23_book_exercises()
    print(f"Book exercises built: {len(book_ex)}")
    lic_ex = build_ch23_lichess_exercises()
    print(f"Lichess exercises built: {len(lic_ex)}")

    all_games = theory + book_ex + lic_ex
    print(f"Total games for Chapter 23: {len(all_games)}")

    # Check for unparsed moves in comments
    warnings_total = 0
    for g in all_games:
        w = check_unparsed_moves_in_comments(g)
        warnings_total += len(w)
        for warn in w:
            print(f"[PGN LINTER WARNING] {g.headers.get('Event')}: {warn}")

    print(f"Total linter warnings: {warnings_total}")

    # Output paths
    db_modules = "PGN Database/yusupov_fundamentals_1/modules"
    db_dir = "PGN Database/yusupov_fundamentals_1"
    ch_dir = "chapters/yusupov_fundamentals_1/Chapter23_Smothered_mate"

    os.makedirs(db_modules, exist_ok=True)
    os.makedirs(ch_dir, exist_ok=True)

    save_pgn_file(theory, os.path.join(db_modules, "Chapter23_Theory.pgn"))
    save_pgn_file(book_ex, os.path.join(db_modules, "Chapter23_Book_Exercises.pgn"))
    save_pgn_file(lic_ex, os.path.join(db_modules, "Chapter23_Lichess_Exercises.pgn"))
    save_pgn_file(all_games, os.path.join(db_dir, "Chapter23_Smothered_mate.pgn"))
    save_pgn_file(all_games, os.path.join(ch_dir, "Chapter23_Smothered_mate.pgn"))

    print("Chapter 23 PGN files saved successfully!")

if __name__ == "__main__":
    main()
