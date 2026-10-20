"""
Chapter 23: Smothered Mate - Complete PGN Generator (v2.1 Guideline Compliant)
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


def build_ch23_theory():
    theory_games = []

    # ----------------------------------------------------
    # Diag 23-1: Lucena, 1497
    # ----------------------------------------------------
    h1 = {
        "Event": "Smothered Mate - Lucena 1497",
        "Site": "Analysis",
        "Date": "1497.??.??",
        "Round": "23.01",
        "White": "Lucena",
        "Black": "Study",
        "Result": "1-0",
        "FEN": "rr4k1/6pp/2Q5/3KN3/q7/8/8/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "The Classic Smothered Mate"
    }
    c1 = (
        "The classic smothered mate: A single knight mates the king, whose own pieces block its escape squares.\n"
        "Position given as a starting diagram.\n\n"
        "This is one of the oldest and most famous mating combinations in chess."
    )
    g1 = create_game(h1, fen=h1["FEN"], comment=c1, csl=["Ge6", "Gg8", "Gf7"], cal=["Wc6e6", "We5f7"])
    b1 = g1.board()

    # Move 1 White: 1.Qe6+!
    n1_1, _ = add_san_move(g1, b1, "Qe6+")

    # Move 1 Black Mainline FIRST: 1...Kh8
    b_pre1b = b1.copy()
    n1_2, _ = add_san_move(n1_1, b1, "Kh8")

    # Move 1 Black Sideline: 1...Kf8
    b_kf8 = b_pre1b.copy()
    n_kf8, _ = add_san_move(n1_1, b_kf8, "Kf8")
    add_san_move(n_kf8, b_kf8, "Qf7#", "Checkmate on the spot.")

    # Move 2 White: 2.Nf7+
    n1_3, _ = add_san_move(n1_2, b1, "Nf7+")

    # Move 2 Black: 2...Kg8
    n1_4, _ = add_san_move(n1_3, b1, "Kg8")

    # Move 3 White: 3.Nh6+!
    n1_5, _ = add_san_move(n1_4, b1, "Nh6+", "An important double check.")

    # Move 3 Black Mainline FIRST: 3...Kh8
    b_pre3b = b1.copy()
    n1_6, _ = add_san_move(n1_5, b1, "Kh8")

    # Move 3 Black Sideline: 3...Kf8
    b_kf8_2 = b_pre3b.copy()
    n_kf8_2, _ = add_san_move(n1_5, b_kf8_2, "Kf8")
    add_san_move(n_kf8_2, b_kf8_2, "Qf7#", "Checkmate on the spot.")

    # Move 4 White: 4.Qg8+!
    n1_7, _ = add_san_move(n1_6, b1, "Qg8+", "A sacrifice involving decoying forces the rook to block the corner flight square.")

    # Move 4 Black: 4...Rxg8
    n1_8, _ = add_san_move(n1_7, b1, "Rxg8")

    # Move 5 White: 5.Nf7#
    add_san_move(n1_8, b1, "Nf7#", "Smothered mate! The king is completely boxed in by its own forces.")

    theory_games.append(g1)

    # ----------------------------------------------------
    # Diag 23-2: F. Giese - A. Buescher, Bremen Blitz 1990
    # ----------------------------------------------------
    h2 = {
        "Event": "Smothered Mate - Giese vs Buescher 1990",
        "Site": "Bremen",
        "Date": "1990.??.??",
        "Round": "23.02",
        "White": "F. Giese",
        "Black": "A. Buescher",
        "Result": "1-0",
        "FEN": "5r1k/q2bpQbp/3p2p1/6N1/2B5/P6P/5PP1/2R3K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Decoy Queen Sacrifice on g8"
    }
    c2 = (
        "Decoy queen sacrifice supported by bishop.\n"
        "Position given as a starting diagram.\n\n"
        "In this case, the decoy sacrifice works because the bishop helps by controlling the flight square."
    )
    g2 = create_game(h2, fen=h2["FEN"], comment=c2, csl=["Gg8", "Gf7"], cal=["Wf7g8", "Wg5f7"])
    b2 = g2.board()

    n2_1, _ = add_san_move(g2, b2, "Qg8+", "The decoy sacrifice forcing the rook to smother the king.")
    n2_2, _ = add_san_move(n2_1, b2, "Rxg8")
    add_san_move(n2_2, b2, "Nf7#", "Smothered checkmate delivered by the knight.")

    theory_games.append(g2)

    # ----------------------------------------------------
    # Diag 23-3: N.N. - G. Greco, Europe 1620
    # ----------------------------------------------------
    h3 = {
        "Event": "Smothered Mate - Greco 1620",
        "Site": "Europe",
        "Date": "1620.??.??",
        "Round": "23.03",
        "White": "N.N.",
        "Black": "G. Greco",
        "Result": "0-1",
        "FEN": "rn1k1b2/pppb2p1/8/3Q1P2/6n1/5Nq1/PPPPB3/RNBK4 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Smothered Mate in the Centre"
    }
    c3 = (
        "Smothered mate in the centre.\n"
        "Position given as a starting diagram.\n\n"
        "It is not necessary for the king to be in the corner to deliver a smothered mate!"
    )
    g3 = create_game(h3, fen=h3["FEN"], comment=c3, csl=["Gf2", "Ge1", "Gd3"], cal=["Wg4f2"])
    b3 = g3.board()

    # Move 1 Black: 1...Nf2+
    n3_1, _ = add_san_move(g3, b3, "Nf2+")

    # Move 2 White: 2.Ke1
    n3_2, _ = add_san_move(n3_1, b3, "Ke1")

    # Move 2 Black: 2...Nd3+
    n3_3, _ = add_san_move(n3_2, b3, "Nd3+", "Double check driving the king to d1.")

    # Move 3 White Mainline FIRST: 3.Kd1
    b_pre3 = b3.copy()
    n3_4, _ = add_san_move(n3_3, b3, "Kd1")

    # Move 3 White Sideline: 3.Kf1
    b_kf1 = b_pre3.copy()
    n_kf1, _ = add_san_move(n3_3, b_kf1, "Kf1")
    add_san_move(n_kf1, b_kf1, "Qf2#", "Checkmate.")

    # Move 3 Black: 3...Qe1+!
    n3_5, _ = add_san_move(n3_4, b3, "Qe1+", "Decoying the knight to block the escape square.")

    # Move 4 White: 4.Nxe1
    n3_6, _ = add_san_move(n3_5, b3, "Nxe1")

    # Move 4 Black: 4...Nf2#
    add_san_move(n3_6, b3, "Nf2#", "The king is smothered right in the center of the board.")

    theory_games.append(g3)

    # ----------------------------------------------------
    # Diag 23-4: P. Morphy - F. Schrufer, Paris 1859
    # Reconstructed from Move 1!
    # ----------------------------------------------------
    h4 = {
        "Event": "Smothered Mate - Morphy vs Schrufer 1859",
        "Site": "Paris",
        "Date": "1859.03.31",
        "Round": "23.04",
        "White": "P. Morphy",
        "Black": "F. Schrufer",
        "Result": "1-0",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Smothered Mate on the Queenside"
    }
    c4 = (
        "Paul Morphy's masterpiece concluding with a queenside smothered mate.\n\n"
        "The white pieces weave an inescapable web around the black king."
    )
    g4 = create_game(h4, comment=c4)
    b4 = g4.board()

    # Opening moves leading to the diagram at move 20:
    opening_sans = [
        "e4", "e5", "Nf3", "Nc6", "Bc4", "Nf6", "d4", "exd4", "O-O", "Nxe4",
        "Re1", "d5", "Bxd5", "Qxd5", "Nc3", "Qh5", "Nxe4", "Be6", "Neg5", "Bb4",
        "Rxe6+", "fxe6", "Nxe6", "Qf7", "Nfg5", "Qe7", "Qe2", "Bd6", "Nxg7+", "Kd7",
        "Qg4+", "Kd8", "Nf7+", "Qxf7", "Bg5+", "Be7", "Ne6+", "Kc8"
    ]
    curr_node = g4
    for san in opening_sans:
        curr_node, _ = add_san_move(curr_node, b4, san)

    # Move 20 White: 20.Nc5+!
    n4_20, _ = add_san_move(curr_node, b4, "Nc5+", "Discovered check from the queen on g4.")

    # Move 20 Black Mainline FIRST: 20...Kb8
    b_pre20b = b4.copy()
    n4_20b, _ = add_san_move(n4_20, b4, "Kb8")

    # Move 20 Black Sideline: 20...Kd8
    b_kd8 = b_pre20b.copy()
    n_kd8, _ = add_san_move(n4_20, b_kd8, "Kd8")
    add_san_move(n_kd8, b_kd8, "Qd7#", "Immediate checkmate.")

    # Move 21 White: 21.Nd7+
    n4_21, _ = add_san_move(n4_20b, b4, "Nd7+")

    # Move 21 Black: 21...Kc8
    n4_21b, _ = add_san_move(n4_21, b4, "Kc8")

    # Move 22 White: 22.Nb6+!
    n4_22, _ = add_san_move(n4_21b, b4, "Nb6+", "Crucial double check forcing the king back into the corner.")

    # Move 22 Black Mainline FIRST: 22...Kb8
    b_pre22b = b4.copy()
    n4_22b, _ = add_san_move(n4_22, b4, "Kb8")

    # Move 22 Black Sideline: 22...Kd8
    b_kd8_2 = b_pre22b.copy()
    n_kd8_2, _ = add_san_move(n4_22, b_kd8_2, "Kd8")
    add_san_move(n_kd8_2, b_kd8_2, "Qd7#", "Immediate checkmate.")

    # Move 23 White: 23.Qc8+!
    n4_23, _ = add_san_move(n4_22b, b4, "Qc8+", "The decisive decoy queen sacrifice.")

    # Move 23 Black: 23...Rxc8
    n4_23b, _ = add_san_move(n4_23, b4, "Rxc8")

    # Move 24 White: 24.Nd7#
    add_san_move(n4_23b, b4, "Nd7#", "The king is blocked in by five of its own pieces! Smothered mate.")

    theory_games.append(g4)

    # ----------------------------------------------------
    # Diag 23-5: M. Tal - L. Portisch, Biel 1976
    # ----------------------------------------------------
    h5 = {
        "Event": "Smothered Mate - Tal vs Portisch 1976",
        "Site": "Biel",
        "Date": "1976.??.??",
        "Round": "23.05",
        "White": "M. Tal",
        "Black": "L. Portisch",
        "Result": "1-0",
        "FEN": "1nq1r2k/5Qpp/pn2Pb2/1p3NN1/2p3PP/1P6/P4PK1/3R4 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Preparation of Smothered Mate"
    }
    c5 = (
        "Preparation of a smothered mate.\n"
        "Position given as a starting diagram.\n\n"
        "White demonstrates a method to set up the unstoppable threat of a smothered mate."
    )
    g5 = create_game(h5, fen=h5["FEN"], comment=c5, csl=["Gh6", "Gg8"], cal=["Wg5h6"])
    b5 = g5.board()

    # Move 1 White: 1.Nh6!
    n5_1, _ = add_san_move(g5, b5, "Nh6", "Startling knight invasion threatening queen sacrifice on g8 followed by smothered mate.")

    # Move 1 Black Mainline FIRST: 1...Rxe6
    b_pre1b = b5.copy()
    n5_2, _ = add_san_move(n5_1, b5, "Rxe6")

    # Move 1 Black Sideline: 1...gxh6
    b_gxh6 = b_pre1b.copy()
    n_gxh6, _ = add_san_move(n5_1, b_gxh6, "gxh6")
    add_san_move(n_gxh6, b_gxh6, "Qxh7#", "Checkmate on the h-file.")

    # Move 2 White: 2.Nxe6
    add_san_move(n5_2, b5, "Nxe6", "White wins with decisive material superiority.")

    theory_games.append(g5)

    # ----------------------------------------------------
    # Diag 23-6: Dragunov - Odrukovskij, Donetsk 1961
    # ----------------------------------------------------
    h6 = {
        "Event": "Smothered Mate - Dragunov vs Odrukovskij 1961",
        "Site": "Donetsk",
        "Date": "1961.??.??",
        "Round": "23.06",
        "White": "Dragunov",
        "Black": "Odrukovskij",
        "Result": "1-0",
        "FEN": "r1b1rbk1/pp1n1ppp/5p2/q1p2N2/3P4/2PB1Q2/PP3PPP/R1B2RK1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Opening Up the Kingside"
    }
    c6 = (
        "Opening up the kingside.\n"
        "Position given as a starting diagram.\n\n"
        "White prepares the smothered mate by breaking open lines toward the black king."
    )
    g6 = create_game(h6, fen=h6["FEN"], comment=c6, csl=["Gb4", "Gh5", "Gh6"], cal=["Wb2b4", "Wf3h5"])
    b6 = g6.board()

    n6_1, _ = add_san_move(g6, b6, "b4!")
    n6_2, _ = add_san_move(n6_1, b6, "cxb4")

    # Move 2 White: 2.Qh5!
    n6_3, _ = add_san_move(n6_2, b6, "Qh5", "Threatening a discovered attack winning the queen or mating on h7.")

    # Move 2 Black Mainline FIRST: 2...Kh8
    b_pre2b = b6.copy()
    n6_4, _ = add_san_move(n6_3, b6, "Kh8")

    # Move 2 Black Sideline: 2...b6
    b_b6 = b_pre2b.copy()
    n_b6, _ = add_san_move(n6_3, b_b6, "b6")
    n_b6, _ = add_san_move(n_b6, b_b6, "Ne7+")
    n_b6, _ = add_san_move(n_b6, b_b6, "Bxe7")
    n_b6, _ = add_san_move(n_b6, b_b6, "Qxh7+")
    n_b6, _ = add_san_move(n_b6, b_b6, "Kf8")
    add_san_move(n_b6, b_b6, "Qh8#", "Checkmate.")

    # Move 3: 3.Qxf7 Qd8
    n6_5, _ = add_san_move(n6_4, b6, "Qxf7")
    n6_6, _ = add_san_move(n6_5, b6, "Qd8")

    # Move 4 White Mainline FIRST: 4.Nh6!
    b_pre4 = b6.copy()
    n6_7, _ = add_san_move(n6_6, b6, "Nh6", "Threatens smothered mate on g8.")

    # Move 4 White Sideline: 4.Bc4!
    b_bc4 = b_pre4.copy()
    add_san_move(n6_6, b_bc4, "Bc4", "Also strong, threatening checkmate on the back rank.")

    # Move 4 Black Mainline FIRST: 4...Bd6
    b_pre4b = b6.copy()
    n6_8, _ = add_san_move(n6_7, b6, "Bd6")

    # Move 4 Black Sideline: 4...gxh6
    b_gxh6_2 = b_pre4b.copy()
    n_gxh6_2, _ = add_san_move(n6_7, b_gxh6_2, "gxh6")
    add_san_move(n_gxh6_2, b_gxh6_2, "Qxh7#", "Checkmate on the h-file.")

    # Move 5 White: 5.Qg8+!
    n6_9, _ = add_san_move(n6_8, b6, "Qg8+", "Decoying the black rook.")

    # Move 5 Black: 5...Rxg8
    n6_10, _ = add_san_move(n6_9, b6, "Rxg8")

    # Move 6 White: 6.Nf7#
    add_san_move(n6_10, b6, "Nf7#", "Smothered mate.")

    theory_games.append(g6)

    # ----------------------------------------------------
    # Diag 23-8: A. Alekhine - N.N., Pressburg 1933
    # ----------------------------------------------------
    h7 = {
        "Event": "Smothered Mate - Alekhine vs N.N. 1933",
        "Site": "Pressburg",
        "Date": "1933.??.??",
        "Round": "23.07",
        "White": "A. Alekhine",
        "Black": "N.N.",
        "Result": "1-0",
        "FEN": "r2br2k/pbqn2p1/1p2Qn1p/2p5/3P1P1N/P1PB4/1P1B2PP/3R1RK1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Partially Hemmed-in King"
    }
    c7 = (
        "Partially hemmed-in king.\n"
        "Position given as a starting diagram.\n\n"
        "Sometimes the defending king is only partially hemmed in by its own pieces, but the opposing pieces control key escape squares."
    )
    g7 = create_game(h7, fen=h7["FEN"], comment=c7, csl=["Gg6", "Ge5", "Gf7"], cal=["Wh4g6"])
    b7 = g7.board()

    n7_1, _ = add_san_move(g7, b7, "Ng6+")
    n7_2, _ = add_san_move(n7_1, b7, "Kh7")

    # Move 2 White: 2.Ne5+!
    n7_3, _ = add_san_move(n7_2, b7, "Ne5+")

    # Move 2 Black Mainline FIRST: 2...Kh8
    b_pre2b = b7.copy()
    n7_4, _ = add_san_move(n7_3, b7, "Kh8")

    # Move 2 Black Sideline: 2...Be4
    b_be4 = b_pre2b.copy()
    n_be4, _ = add_san_move(n7_3, b_be4, "Be4")
    n_be4, _ = add_san_move(n_be4, b_be4, "Bxe4+")
    n_be4, _ = add_san_move(n_be4, b_be4, "Nxe4")
    n_be4, _ = add_san_move(n_be4, b_be4, "Qg6+")
    n_be4, _ = add_san_move(n_be4, b_be4, "Kg8")
    add_san_move(n_be4, b_be4, "Qxe8+", "Winning decisive material.")

    # Continuation:
    n7_5, _ = add_san_move(n7_4, b7, "Nf7+")
    n7_6, _ = add_san_move(n7_5, b7, "Kg8")
    n7_7, _ = add_san_move(n7_6, b7, "Nxh6+")
    n7_8, _ = add_san_move(n7_7, b7, "Kh8")
    n7_9, _ = add_san_move(n7_8, b7, "Qg8+!")
    n7_10, _ = add_san_move(n7_9, b7, "Rxg8")
    add_san_move(n7_10, b7, "Nf7#", "The bishop on d3 controls the h7-square, completing the smothered mate.")

    theory_games.append(g7)

    # ----------------------------------------------------
    # Diag 23-9: Chennikov - Radchenko, Krasnodar 1960
    # ----------------------------------------------------
    h8 = {
        "Event": "Smothered Mate - Chennikov vs Radchenko 1960",
        "Site": "Krasnodar",
        "Date": "1960.??.??",
        "Round": "23.08",
        "White": "Chennikov",
        "Black": "Radchenko",
        "Result": "0-1",
        "FEN": "r3k2r/p1p3pp/3b4/1p2N3/2PP1n2/1B3P1q/PP2nR1P/RNB1Q2K b kq - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Knight Controlling f1 and h1"
    }
    c8 = (
        "Knight controlling first-rank escape squares.\n"
        "Position given as a starting diagram.\n\n"
        "The advanced knight severely restricts the enemy king by cutting off all first-rank escape routes."
    )
    g8 = create_game(h8, fen=h8["FEN"], comment=c8, csl=["Gg3", "Gg2", "Gh3"], cal=["Wf4g3", "Wh3g2"])
    b8 = g8.board()

    n8_1, _ = add_san_move(g8, b8, "Ng3+")
    n8_2, _ = add_san_move(n8_1, b8, "Kg1")
    n8_3, _ = add_san_move(n8_2, b8, "Qg2+", "A typical decoy sacrifice!")
    n8_4, _ = add_san_move(n8_3, b8, "Rxg2")
    add_san_move(n8_4, b8, "Nh3#", "A wonderful economy of force.")

    theory_games.append(g8)

    # ----------------------------------------------------
    # Diag 23-10: Kandolin - K. Ojanen, Helsinki 1962
    # ----------------------------------------------------
    h9 = {
        "Event": "Smothered Mate - Kandolin vs Ojanen 1962",
        "Site": "Helsinki",
        "Date": "1962.??.??",
        "Round": "23.09",
        "White": "Kandolin",
        "Black": "K. Ojanen",
        "Result": "0-1",
        "FEN": "r2q1rk1/pb2bppp/4pn2/1p4B1/2pnP3/6N1/PPPN2PP/R1Q1RBK1 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Knight + Queen Battery"
    }
    c9 = (
        "Knight and queen battery.\n"
        "Position given as a starting diagram.\n\n"
        "Demonstrating the strength of the discovered battery comprising knight and queen."
    )
    g9 = create_game(h9, fen=h9["FEN"], comment=c9, csl=["Gg4", "Gb6", "Gf2"], cal=["Wf6g4", "Wd8b6"])
    b9 = g9.board()

    n9_1, _ = add_san_move(g9, b9, "Ng4!", "Not the only way to win, but the quickest way.")
    n9_2, _ = add_san_move(n9_1, b9, "Bxe7")

    # Move 2 Black: 2...Qb6!
    n9_3, _ = add_san_move(n9_2, b9, "Qb6", "Never just make a recapture automatically! Threatens a deadly battery.")

    # Move 3 White Mainline FIRST: 3.Kh1
    b_pre3 = b9.copy()
    n9_4, _ = add_san_move(n9_3, b9, "Kh1")

    # Move 3 White Sideline: 3.Re3
    b_re3 = b_pre3.copy()
    n_re3, _ = add_san_move(n9_3, b_re3, "Re3")
    n_re3, _ = add_san_move(n_re3, b_re3, "Ne2+")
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
    add_san_move(n_re3, b_re3, "Nxc1", "White's position is completely lost.")

    # Continuation:
    n9_5, _ = add_san_move(n9_4, b9, "Nf2+")
    n9_6, _ = add_san_move(n9_5, b9, "Kg1")
    n9_7, _ = add_san_move(n9_6, b9, "Ne2+")
    n9_8, _ = add_san_move(n9_7, b9, "Bxe2")
    n9_9, _ = add_san_move(n9_8, b9, "Nh3+")
    n9_10, _ = add_san_move(n9_9, b9, "Kh1")
    n9_11, _ = add_san_move(n9_10, b9, "Qg1+!")
    n9_12, _ = add_san_move(n9_11, b9, "Rxg1")
    add_san_move(n9_12, b9, "Nf2#", "The classic smothered mate finishes the game.")

    theory_games.append(g9)

    # ----------------------------------------------------
    # Diag 23-11: O. Bernstein - J. Metger, Ostend 1907
    # ----------------------------------------------------
    h10 = {
        "Event": "Smothered Mate - Bernstein vs Metger 1907",
        "Site": "Ostend",
        "Date": "1907.??.??",
        "Round": "23.10",
        "White": "O. Bernstein",
        "Black": "J. Metger",
        "Result": "1-0",
        "FEN": "r6k/ppRrb1pp/5p2/nP2p3/4N3/P2P1NPq/Q3PP1P/5RK1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Threat of Discovered Check and Smothered Mate"
    }
    c10 = (
        "Threat of discovered check and smothered mate.\n"
        "Position given as a starting diagram.\n\n"
        "White creates unstoppable threats of discovered check and smothered mate."
    )
    g10 = create_game(h10, fen=h10["FEN"], comment=c10, csl=["Gg5", "Gd7", "Ge5"], cal=["We4g5", "Wc7d7"])
    b10 = g10.board()

    n10_1, _ = add_san_move(g10, b10, "Neg5!", "The threat is not only winning the queen but also a smothered mate sequence.")
    n10_2, _ = add_san_move(n10_1, b10, "fxg5")

    # Move 2 White Mainline FIRST: 2.Rxd7!
    b_pre2 = b10.copy()
    n10_3, _ = add_san_move(n10_2, b10, "Rxd7")

    # Move 2 White Sideline: 2.Nxe5
    b_nxe5 = b_pre2.copy()
    n_nxe5, _ = add_san_move(n10_2, b_nxe5, "Nxe5", "Not so good, allowing Black counterplay.")
    add_san_move(n_nxe5, b_nxe5, "Bd6", "Black stays in the game.")

    n10_4, _ = add_san_move(n10_3, b10, "Qxd7")
    add_san_move(n10_4, b10, "Nxe5", "Black resigned. All queen moves lose to a discovered check or smothered mate.")

    theory_games.append(g10)

    # ----------------------------------------------------
    # Diag 23-12: Lone Knight Smothered Mate (Endgame Study)
    # ----------------------------------------------------
    h11 = {
        "Event": "Smothered Mate - Lone Knight Endgame",
        "Site": "Analysis",
        "Date": "1980.??.??",
        "Round": "23.11",
        "White": "White",
        "Black": "Black",
        "Result": "1-0",
        "FEN": "8/8/8/8/8/4N2p/5K1k/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Lone Knight Smothered Mate"
    }
    c11 = (
        "Lone knight smothered mate in the endgame.\n"
        "Position given as a starting diagram.\n\n"
        "A lone knight, with the modest help of the king, mates the opposing king which is hemmed in."
    )
    g11 = create_game(h11, fen=h11["FEN"], comment=c11, csl=["Gg4", "Gf1", "Gf2"], cal=["We3g4", "Wf2f1"])
    b11 = g11.board()

    n11_1, _ = add_san_move(g11, b11, "Ng4+")
    n11_2, _ = add_san_move(n11_1, b11, "Kh1")
    n11_3, _ = add_san_move(n11_2, b11, "Kf1!", "Black is in zugzwang and must block in his own king.")
    n11_4, _ = add_san_move(n11_3, b11, "h2")
    add_san_move(n11_4, b11, "Nf2#", "A pure smothered mate in an elementary endgame!")

    theory_games.append(g11)

    return theory_games


def build_ch23_book_exercises():
    exercises = []

    # ----------------------------------------------------
    # Ex 23-1: M. Taimanov - Jakobsen, Copenhagen 1967
    # ----------------------------------------------------
    h1 = {
        "Event": "Smothered Mate - Exercise 01",
        "Site": "Copenhagen",
        "Date": "1967.??.??",
        "Round": "23.12",
        "White": "M. Taimanov",
        "Black": "Jakobsen",
        "Result": "1-0",
        "FEN": "4nrkn/r2q1p1p/3p2pQ/NppPpN1P/1P2P3/2P3P1/5P2/R3K2R w KQ - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 23-1 (*)"
    }
    c1 = (
        "Position given as a starting diagram.\n\n"
        "White to move and win.\n"
        "Exercise 23-1 (*)"
    )
    g1 = create_game(h1, fen=h1["FEN"], comment=c1, csl=["Gg7", "Gh6"], cal=["Wh6g7"])
    b1 = g1.board()

    n1_1, _ = add_san_move(g1, b1, "Qg7+", "Queen sacrifice deflecting the knight.")
    n1_2, _ = add_san_move(n1_1, b1, "Nxg7")
    add_san_move(n1_2, b1, "Nh6#", "Smothered mate! (1 point).")

    exercises.append(g1)

    # ----------------------------------------------------
    # Ex 23-2: Pilar - Kvicala, Prague 1899
    # ----------------------------------------------------
    h2 = {
        "Event": "Smothered Mate - Exercise 02",
        "Site": "Prague",
        "Date": "1899.??.??",
        "Round": "23.13",
        "White": "Pilar",
        "Black": "Kvicala",
        "Result": "0-1",
        "FEN": "r5k1/p1q2pp1/2p4p/7n/1PPP2N1/3QBN2/P3n1P1/R6K b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 23-2 (*)"
    }
    c2 = (
        "Position given as a starting diagram.\n\n"
        "Black to move and win.\n"
        "Exercise 23-2 (*)"
    )
    g2 = create_game(h2, fen=h2["FEN"], comment=c2, csl=["Gg3", "Gh2"], cal=["Wh5g3", "Wc7h2"])
    b2 = g2.board()

    n2_1, _ = add_san_move(g2, b2, "Nhg3+")
    n2_2, _ = add_san_move(n2_1, b2, "Kh2")

    # Move 2 Black: 2...Nf1+
    n2_3, _ = add_san_move(n2_2, b2, "Nf1+")

    # Move 3 White Mainline FIRST: 3.Kh1
    b_pre3 = b2.copy()
    n2_4, _ = add_san_move(n2_3, b2, "Kh1")

    # Move 3 White Sideline: 3.Kh3
    b_kh3 = b_pre3.copy()
    n_kh3, _ = add_san_move(n2_3, b_kh3, "Kh3")
    add_san_move(n_kh3, b_kh3, "Qg3#", "Checkmate.")

    # Move 3 Black: 3...Qh2+!
    n2_5, _ = add_san_move(n2_4, b2, "Qh2+", "Decoy sacrifice.")

    # Move 4 White Mainline FIRST: 4.Nfxh2
    b_pre4 = b2.copy()
    n2_6, _ = add_san_move(n2_5, b2, "Nfxh2")

    # Move 4 White Sideline: 4.Ngxh2
    b_ngxh2 = b_pre4.copy()
    n_ngxh2, _ = add_san_move(n2_5, b_ngxh2, "Ngxh2")
    add_san_move(n_ngxh2, b_ngxh2, "Nfg3#", "Smothered mate.")

    # Move 4 Black: 4...Nfg3#
    add_san_move(n2_6, b2, "Nfg3#", "Smothered mate! (1 point).")

    exercises.append(g2)

    # ----------------------------------------------------
    # Ex 23-3: F. Kohnlein, 1914
    # ----------------------------------------------------
    h3 = {
        "Event": "Smothered Mate - Exercise 03",
        "Site": "Study",
        "Date": "1914.??.??",
        "Round": "23.14",
        "White": "F. Kohnlein",
        "Black": "Study",
        "Result": "1-0",
        "FEN": "2r2r2/ppk3pp/3NQ1p1/4p3/n7/8/2PP2q1/2KR4 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 23-3 (**)"
    }
    c3 = (
        "Position given as a starting diagram.\n\n"
        "White to move and win.\n"
        "Exercise 23-3 (**)"
    )
    g3 = create_game(h3, fen=h3["FEN"], comment=c3, csl=["Gb5", "Gc7"], cal=["Wd6b5"])
    b3 = g3.board()

    # Move 1 White: 1.Nb5+!
    n3_1, _ = add_san_move(g3, b3, "Nb5+")

    # Move 1 Black Mainline FIRST: 1...Kd8 (leading to full 2 points)
    b_pre1b = b3.copy()
    n3_2, _ = add_san_move(n3_1, b3, "Kd8")

    # Move 1 Black Sideline: 1...Kb8 (1 point line)
    b_kb8 = b_pre1b.copy()
    n_kb8, _ = add_san_move(n3_1, b_kb8, "Kb8")
    n_kb8, _ = add_san_move(n_kb8, b_kb8, "Qd6+")
    n_kb8, _ = add_san_move(n_kb8, b_kb8, "Ka8")
    n_kb8_nc7, _ = add_san_move(n_kb8, b_kb8, "Nc7+")

    # Under 3.Nc7+: sideline 3...Rxc7
    b_rxc7 = b_kb8.copy()
    n_rxc7, _ = add_san_move(n_kb8_nc7, b_rxc7, "Rxc7")
    add_san_move(n_rxc7, b_rxc7, "Qxf8+", "Winning the rook with check.")

    n_kb8, _ = add_san_move(n_kb8_nc7, b_kb8, "Kb8")
    n_kb8, _ = add_san_move(n_kb8, b_kb8, "Na6+")
    n_kb8, _ = add_san_move(n_kb8, b_kb8, "Ka8")
    n_kb8, _ = add_san_move(n_kb8, b_kb8, "Qb8+!")
    n_kb8, _ = add_san_move(n_kb8, b_kb8, "Rxb8")
    add_san_move(n_kb8, b_kb8, "Nc7#", "Smothered mate (1 point).")

    # Continuation after 1...Kd8:
    n3_3, _ = add_san_move(n3_2, b3, "Qd6+")
    n3_4, _ = add_san_move(n3_3, b3, "Ke8")

    # Move 3 White: 3.Qxe5+
    n3_5, _ = add_san_move(n3_4, b3, "Qxe5+")

    # Move 3 Black Mainline FIRST: 3...Kf7
    b_pre3b = b3.copy()
    n3_6, _ = add_san_move(n3_5, b3, "Kf7")

    # Move 3 Black Sideline: 3...Kd8
    b_kd8_3 = b_pre3b.copy()
    n_kd8_3, _ = add_san_move(n3_5, b_kd8_3, "Kd8")
    n_kd8_3, _ = add_san_move(n_kd8_3, b_kd8_3, "Qd6+")
    n_kd8_3, _ = add_san_move(n_kd8_3, b_kd8_3, "Ke8")
    n_kd8_3, _ = add_san_move(n_kd8_3, b_kd8_3, "Re1+")
    n_kd8_3, _ = add_san_move(n_kd8_3, b_kd8_3, "Kf7")
    add_san_move(n_kd8_3, b_kd8_3, "Qe6#", "Checkmate.")

    # Continuation after 3...Kf7:
    n3_7, _ = add_san_move(n3_6, b3, "Nd6+")
    n3_8, _ = add_san_move(n3_7, b3, "Kg8")
    n3_9, _ = add_san_move(n3_8, b3, "Qe6+")
    n3_10, _ = add_san_move(n3_9, b3, "Kh8")

    # Move 6 White: 6.Nf7+
    n3_11, _ = add_san_move(n3_10, b3, "Nf7+")

    # Move 6 Black Mainline FIRST: 6...Kg8
    b_pre6b = b3.copy()
    n3_12, _ = add_san_move(n3_11, b3, "Kg8")

    # Move 6 Black Sideline: 6...Rxf7
    b_rxf7 = b_pre6b.copy()
    n_rxf7, _ = add_san_move(n3_11, b_rxf7, "Rxf7")
    add_san_move(n_rxf7, b_rxf7, "Qxc8+", "Winning the rook with check.")

    # Continuation after 6...Kg8:
    n3_13, _ = add_san_move(n3_12, b3, "Nh6+")
    n3_14, _ = add_san_move(n3_13, b3, "Kh8")
    n3_15, _ = add_san_move(n3_14, b3, "Qg8+!")
    n3_16, _ = add_san_move(n3_15, b3, "Rxg8")
    add_san_move(n3_16, b3, "Nf7#", "Smothered mate! (1 point, 2 points in total).")

    exercises.append(g3)

    # ----------------------------------------------------
    # Ex 23-4: P. Morphy - Bryan, New York 1859
    # ----------------------------------------------------
    h4 = {
        "Event": "Smothered Mate - Exercise 04",
        "Site": "New York",
        "Date": "1859.??.??",
        "Round": "23.15",
        "White": "P. Morphy",
        "Black": "Bryan",
        "Result": "1-0",
        "FEN": "r4k1r/p1p2ppp/1bN1bq2/8/Q3P3/2P5/P4PPP/RN3RK1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 23-4 (**)"
    }
    c4 = (
        "Position given as a starting diagram.\n\n"
        "White to move and win.\n"
        "Exercise 23-4 (**)"
    )
    g4 = create_game(h4, fen=h4["FEN"], comment=c4, csl=["Ge5", "Ge7"], cal=["We4e5"])
    b4 = g4.board()

    # Move 1 White Mainline FIRST: 1.e5! (2 points)
    b_pre1 = b4.copy()
    n4_1, _ = add_san_move(g4, b4, "e5", "Gaining space and attacking the queen.")

    # Move 1 White Sideline: 1.Qb4+
    b_qb4 = b_pre1.copy()
    n_qb4, _ = add_san_move(g4, b_qb4, "Qb4+", "Equally good continuation.")
    n_qb4, _ = add_san_move(n_qb4, b_qb4, "Ke8")
    n_qb4, _ = add_san_move(n_qb4, b_qb4, "e5")
    n_qb4, _ = add_san_move(n_qb4, b_qb4, "Qg5")
    n_qb4, _ = add_san_move(n_qb4, b_qb4, "h4")
    n_qb4, _ = add_san_move(n_qb4, b_qb4, "a5")
    add_san_move(n_qb4, b_qb4, "Qxb6", "Winning material.")

    # Continuation after 1.e5!:
    n4_2, _ = add_san_move(n4_1, b4, "Qg5")
    n4_3, _ = add_san_move(n4_2, b4, "h4")
    n4_4, _ = add_san_move(n4_3, b4, "Qg4")

    # Move 3 White: 3.Qa3+!
    n4_5, _ = add_san_move(n4_4, b4, "Qa3+")

    # Move 3 Black Mainline FIRST: 3...Kg8
    b_pre3b = b4.copy()
    n4_6, _ = add_san_move(n4_5, b4, "Kg8")

    # Move 3 Black Sideline: 3...Ke8
    b_ke8 = b_pre3b.copy()
    n_ke8, _ = add_san_move(n4_5, b_ke8, "Ke8")
    add_san_move(n_ke8, b_ke8, "Qe7#", "Immediate checkmate.")

    # Continuation after 3...Kg8:
    n4_7, _ = add_san_move(n4_6, b4, "Ne7+")
    n4_8, _ = add_san_move(n4_7, b4, "Kf8")
    n4_9, _ = add_san_move(n4_8, b4, "Ng6+")
    n4_10, _ = add_san_move(n4_9, b4, "Kg8")
    n4_11, _ = add_san_move(n4_10, b4, "Qf8+!")
    n4_12, _ = add_san_move(n4_11, b4, "Rxf8")
    add_san_move(n4_12, b4, "Ne7#", "Smothered mate! (2 points).")

    exercises.append(g4)

    # ----------------------------------------------------
    # Ex 23-5: Fedder - H. Westerinen, Roskilde 1978
    # ----------------------------------------------------
    h5 = {
        "Event": "Smothered Mate - Exercise 05",
        "Site": "Roskilde",
        "Date": "1978.??.??",
        "Round": "23.16",
        "White": "Fedder",
        "Black": "H. Westerinen",
        "Result": "0-1",
        "FEN": "6rk/p2b4/3p1Nqp/2pPpn2/P1P4p/5P1P/Q2B1NP1/6RK b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 23-5 (**)"
    }
    c5 = (
        "Position given as a starting diagram.\n\n"
        "Black to move and win.\n"
        "Exercise 23-5 (**)"
    )
    g5 = create_game(h5, fen=h5["FEN"], comment=c5, csl=["Gg3", "Gf1"], cal=["Wf5g3"])
    b5 = g5.board()

    n5_1, _ = add_san_move(g5, b5, "Ng3+")
    n5_2, _ = add_san_move(n5_1, b5, "Kh2")

    # Move 2 Black: 2...Nf1+! (1 point)
    n5_3, _ = add_san_move(n5_2, b5, "Nf1+", "1 point.")

    # Move 3 White Mainline FIRST: 3.Kh1
    b_pre3 = b5.copy()
    n5_4, _ = add_san_move(n5_3, b5, "Kh1")

    # Move 3 White Sideline: 3.Rxf1
    b_rxf1 = b_pre3.copy()
    n_rxf1, _ = add_san_move(n5_3, b_rxf1, "Rxf1")
    add_san_move(n_rxf1, b_rxf1, "Qxg2#", "Checkmate.")

    # Move 3 Black: 3...Qg3!
    n5_5, _ = add_san_move(n5_4, b5, "Qg3", "Threatening mate on h2.")

    # Move 4 White Mainline FIRST: 4.N6g4
    b_pre4 = b5.copy()
    n5_6, _ = add_san_move(n5_5, b5, "N6g4")

    # Move 4 White Sideline: 4.Bf4
    b_bf4 = b_pre4.copy()
    n_bf4, _ = add_san_move(n5_5, b_bf4, "Bf4")
    add_san_move(n_bf4, b_bf4, "exf4", "Decisive advantage for Black.")

    # Continuation:
    n5_7, _ = add_san_move(n5_6, b5, "Qh2+!")
    n5_8, _ = add_san_move(n5_7, b5, "Nxh2")
    add_san_move(n5_8, b5, "Ng3#", "Smothered mate.")

    exercises.append(g5)

    # ----------------------------------------------------
    # Ex 23-6: D. Janowski - N.N., Paris 1900
    # ----------------------------------------------------
    h6 = {
        "Event": "Smothered Mate - Exercise 06",
        "Site": "Paris",
        "Date": "1900.??.??",
        "Round": "23.17",
        "White": "D. Janowski",
        "Black": "N.N.",
        "Result": "1-0",
        "FEN": "1kr5/p1pR4/2P3pp/5p2/1N6/KP2p2P/2P2r2/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 23-6 (**)"
    }
    c6 = (
        "Position given as a starting diagram.\n\n"
        "White to move and win.\n"
        "Exercise 23-6 (**)"
    )
    g6 = create_game(h6, fen=h6["FEN"], comment=c6, csl=["Ga6", "Gc7"], cal=["Wb4a6"])
    b6 = g6.board()

    n6_1, _ = add_san_move(g6, b6, "Na6+")
    n6_2, _ = add_san_move(n6_1, b6, "Ka8")

    # Move 2 White: 2.Nxc7+! (1 point)
    n6_3, _ = add_san_move(n6_2, b6, "Nxc7+", "1 point.")

    # Move 2 Black Mainline FIRST: 2...Kb8
    b_pre2b = b6.copy()
    n6_4, _ = add_san_move(n6_3, b6, "Kb8")

    # Move 2 Black Sideline: 2...Rxc7
    b_rxc7_6 = b_pre2b.copy()
    n_rxc7_6, _ = add_san_move(n6_3, b_rxc7_6, "Rxc7")
    add_san_move(n_rxc7_6, b_rxc7_6, "Rd8+", "Winning the rook and mating.")

    # Continuation:
    n6_5, _ = add_san_move(n6_4, b6, "Na6+")
    n6_6, _ = add_san_move(n6_5, b6, "Ka8")
    n6_7, _ = add_san_move(n6_6, b6, "Rb7", "1 point (2 points in total). Threatening checkmate on b8.")
    n6_8, _ = add_san_move(n6_7, b6, "e2")
    n6_9, _ = add_san_move(n6_8, b6, "Rb8+!")
    n6_10, _ = add_san_move(n6_9, b6, "Rxb8")
    add_san_move(n6_10, b6, "Nc7#", "Smothered mate.")

    exercises.append(g6)

    # ----------------------------------------------------
    # Ex 23-7: Nikolov - Slavcev, Correspondence 1963
    # ----------------------------------------------------
    h7 = {
        "Event": "Smothered Mate - Exercise 07",
        "Site": "Correspondence",
        "Date": "1963.??.??",
        "Round": "23.18",
        "White": "Nikolov",
        "Black": "Slavcev",
        "Result": "1-0",
        "FEN": "2r4k/5Rbp/2rNQ1p1/p6q/Pp4n1/1B6/4KP2/3R4 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 23-7 (*)"
    }
    c7 = (
        "Position given as a starting diagram.\n\n"
        "White to move and win.\n"
        "Exercise 23-7 (*)"
    )
    g7 = create_game(h7, fen=h7["FEN"], comment=c7, csl=["Gf8", "Gf7"], cal=["Wf7f8"])
    b7 = g7.board()

    # Move 1 White: 1.Rf8+!
    n7_1, _ = add_san_move(g7, b7, "Rf8+", "Deflection check (1 point).")

    # Move 1 Black Mainline FIRST: 1...Rxf8
    b_pre1b = b7.copy()
    n7_2, _ = add_san_move(n7_1, b7, "Rxf8")

    # Move 1 Black Sideline: 1...Bxf8
    b_bxf8 = b_pre1b.copy()
    n_bxf8, _ = add_san_move(n7_1, b_bxf8, "Bxf8")
    add_san_move(n_bxf8, b_bxf8, "Qg8#", "Checkmate.")

    # Continuation:
    n7_3, _ = add_san_move(n7_2, b7, "Qg8+!")
    n7_4, _ = add_san_move(n7_3, b7, "Rxg8")
    add_san_move(n7_4, b7, "Nf7#", "Smothered mate.")

    exercises.append(g7)

    # ----------------------------------------------------
    # Ex 23-8: A. Seletsky, 1933
    # ----------------------------------------------------
    h8 = {
        "Event": "Smothered Mate - Exercise 08",
        "Site": "Study",
        "Date": "1933.??.??",
        "Round": "23.19",
        "White": "A. Seletsky",
        "Black": "Study",
        "Result": "1-0",
        "FEN": "k4q2/n7/B1b5/2N5/8/6Q1/8/6K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 23-8 (**)"
    }
    c8 = (
        "Position given as a starting diagram.\n\n"
        "White to move and win.\n"
        "Exercise 23-8 (**)"
    )
    g8 = create_game(h8, fen=h8["FEN"], comment=c8, csl=["Gb7", "Gd7"], cal=["Wa6b7", "Wc5d7"])
    b8 = g8.board()

    # Move 1 White Mainline FIRST: 1.Bb7+! (1 point)
    b_pre1 = b8.copy()
    n8_1, _ = add_san_move(g8, b8, "Bb7+", "1 point.")

    # Move 1 White Sideline: 1.Ne6?
    b_ne6 = b_pre1.copy()
    n_ne6, _ = add_san_move(g8, b_ne6, "Ne6", "Inaccurate move leading only to a draw.")
    n_ne6, _ = add_san_move(n_ne6, b_ne6, "Qf3")
    n_ne6, _ = add_san_move(n_ne6, b_ne6, "Qg8+")
    n_ne6, _ = add_san_move(n_ne6, b_ne6, "Nc8")
    n_ne6, _ = add_san_move(n_ne6, b_ne6, "Qxc8+")
    add_san_move(n_ne6, b_ne6, "Ka7", "Draw.")

    # Move 1 Black: 1...Bxb7
    n8_2, _ = add_san_move(n8_1, b8, "Bxb7")

    # Move 2 White Mainline FIRST: 2.Nd7! (1 point, 2 in total)
    b_pre2 = b8.copy()
    n8_3, _ = add_san_move(n8_2, b8, "Nd7", "1 point (2 points in total).")

    # Move 2 White Sideline: 2.Ne6?
    b_ne6_2 = b_pre2.copy()
    n_ne6_2, _ = add_san_move(n8_2, b_ne6_2, "Ne6")
    n_ne6_2, _ = add_san_move(n_ne6_2, b_ne6_2, "Qf7")
    n_ne6_2, _ = add_san_move(n_ne6_2, b_ne6_2, "Nc7+")
    n_ne6_2, _ = add_san_move(n_ne6_2, b_ne6_2, "Kb8")
    n_ne6_2, _ = add_san_move(n_ne6_2, b_ne6_2, "Na6+")
    n_ne6_2, _ = add_san_move(n_ne6_2, b_ne6_2, "Kc8")
    n_ne6_2, _ = add_san_move(n_ne6_2, b_ne6_2, "Qb8+")
    n_ne6_2, _ = add_san_move(n_ne6_2, b_ne6_2, "Kd7")
    n_ne6_2, _ = add_san_move(n_ne6_2, b_ne6_2, "Qxb7+")
    add_san_move(n_ne6_2, b_ne6_2, "Ke6", "Draw.")

    # Continuation:
    n8_4, _ = add_san_move(n8_3, b8, "Qd8")
    n8_5, _ = add_san_move(n8_4, b8, "Qb8+!")
    n8_6, _ = add_san_move(n8_5, b8, "Qxb8")
    add_san_move(n8_6, b8, "Nb6#", "Smothered mate.")

    exercises.append(g8)

    # ----------------------------------------------------
    # Ex 23-9: Oltschewski - Tschernik, Correspondence 1979
    # ----------------------------------------------------
    h9 = {
        "Event": "Smothered Mate - Exercise 09",
        "Site": "Correspondence",
        "Date": "1979.??.??",
        "Round": "23.20",
        "White": "Oltschewski",
        "Black": "Tschernik",
        "Result": "1-0",
        "FEN": "5rk1/p1p3pp/4P3/4N3/2pq4/5Q2/P4P1P/6K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 23-9 (*)"
    }
    c9 = (
        "Position given as a starting diagram.\n\n"
        "White to move and win.\n"
        "Exercise 23-9 (*)"
    )
    g9 = create_game(h9, fen=h9["FEN"], comment=c9, csl=["Ge7", "Gf7"], cal=["We6e7"])
    b9 = g9.board()

    n9_1, _ = add_san_move(g9, b9, "e7!", "Decisive promotion push.")
    n9_2, _ = add_san_move(n9_1, b9, "Rxf3")
    n9_3, _ = add_san_move(n9_2, b9, "e8=Q+")
    n9_4, _ = add_san_move(n9_3, b9, "Rf8")
    n9_5, _ = add_san_move(n9_4, b9, "Qe6+")
    n9_6, _ = add_san_move(n9_5, b9, "Kh8")

    # Move 4 White: 4.Nf7+
    n9_7, _ = add_san_move(n9_6, b9, "Nf7+")

    # Move 4 Black Mainline FIRST: 4...Kg8
    b_pre4b = b9.copy()
    n9_8, _ = add_san_move(n9_7, b9, "Kg8")

    # Move 4 Black Sideline: 4...Rxf7
    b_rxf7_9 = b_pre4b.copy()
    n_rxf7_9, _ = add_san_move(n9_7, b_rxf7_9, "Rxf7")
    n_rxf7_9, _ = add_san_move(n_rxf7_9, b_rxf7_9, "Qe8+")
    n_rxf7_9, _ = add_san_move(n_rxf7_9, b_rxf7_9, "Rf8")
    add_san_move(n_rxf7_9, b_rxf7_9, "Qxf8#", "Checkmate.")

    # Continuation after 4...Kg8:
    n9_9, _ = add_san_move(n9_8, b9, "Nh6+")
    n9_10, _ = add_san_move(n9_9, b9, "Kh8")
    n9_11, _ = add_san_move(n9_10, b9, "Qg8+!")
    n9_12, _ = add_san_move(n9_11, b9, "Rxg8")
    add_san_move(n9_12, b9, "Nf7#", "Smothered mate! (1 point).")

    exercises.append(g9)

    # ----------------------------------------------------
    # Ex 23-10: Scheschukov - Garmaschev, USSR 1979
    # ----------------------------------------------------
    h10 = {
        "Event": "Smothered Mate - Exercise 10",
        "Site": "USSR",
        "Date": "1979.??.??",
        "Round": "23.21",
        "White": "Scheschukov",
        "Black": "Garmaschev",
        "Result": "0-1",
        "FEN": "3rr1k1/1pp3pp/5q2/p1b1n3/2P5/1P1b1NP1/R2N1PBP/Q3R1K1 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 23-10 (**)"
    }
    c10 = (
        "Position given as a starting diagram.\n\n"
        "Black to move and win.\n"
        "Exercise 23-10 (**)"
    )
    g10 = create_game(h10, fen=h10["FEN"], comment=c10, csl=["Gf2", "Gg4"], cal=["Wc5f2"])
    b10 = g10.board()

    # Move 1 Black Mainline FIRST: 1...Bxf2+! (1 point)
    b_pre1 = b10.copy()
    n10_1, _ = add_san_move(g10, b10, "Bxf2+", "Sacrifice on f2 opening lines (1 point).")

    # Move 1 Black Sideline: 1...Ng4
    b_ng4 = b_pre1.copy()
    n_ng4, _ = add_san_move(g10, b_ng4, "Ng4", "Not as accurate.")
    n_ng4, _ = add_san_move(n_ng4, b_ng4, "Qxf6")
    n_ng4, _ = add_san_move(n_ng4, b_ng4, "Bxf2+")
    n_ng4, _ = add_san_move(n_ng4, b_ng4, "Kh1")
    add_san_move(n_ng4, b_ng4, "Nxf6", "Black has an edge but missed the forced mate.")

    # Move 2 White Mainline FIRST: 2.Kxf2
    b_pre2 = b10.copy()
    n10_2, _ = add_san_move(n10_1, b10, "Kxf2")

    # Move 2 White Sideline: 2.Kh1
    b_kh1_10 = b_pre2.copy()
    n_kh1_10, _ = add_san_move(n10_1, b_kh1_10, "Kh1")
    add_san_move(n_kh1_10, b_kh1_10, "Bxe1", "Winning the exchange with a decisive attack.")

    # Move 2 Black Mainline FIRST: 2...Ng4+
    b_pre2b = b10.copy()
    n10_3, _ = add_san_move(n10_2, b10, "Ng4+")

    # Move 2 Black Sideline: 2...Qb6+
    b_qb6 = b_pre2b.copy()
    n_qb6, _ = add_san_move(n10_2, b_qb6, "Qb6+", "Equally good continuation.")
    n_qb6, _ = add_san_move(n_qb6, b_qb6, "Nd4")
    add_san_move(n_qb6, b_qb6, "Ng4+", "Winning decisively.")

    # Move 3 White: 3.Kg1
    n10_4, _ = add_san_move(n10_3, b10, "Kg1")

    # Move 3 Black: 3...Qb6+! (1 point, 2 in total)
    n10_5, _ = add_san_move(n10_4, b10, "Qb6+", "1 point (2 points in total).")

    # Move 4 White Mainline FIRST: 4.Kh1
    b_pre4 = b10.copy()
    n10_6, _ = add_san_move(n10_5, b10, "Kh1")

    # Move 4 White Sideline: 4.Nd4
    b_nd4 = b_pre4.copy()
    n_nd4, _ = add_san_move(n10_5, b_nd4, "Nd4")
    n_nd4, _ = add_san_move(n_nd4, b_nd4, "Qxd4+")
    n_nd4, _ = add_san_move(n_nd4, b_nd4, "Qxd4")
    n_nd4, _ = add_san_move(n_nd4, b_nd4, "Rxe1+")
    n_nd4, _ = add_san_move(n_nd4, b_nd4, "Bf1")
    add_san_move(n_nd4, b_nd4, "Rxd4", "Decisive material advantage.")

    # Continuation:
    n10_7, _ = add_san_move(n10_6, b10, "Nf2+")
    n10_8, _ = add_san_move(n10_7, b10, "Kg1")
    n10_9, _ = add_san_move(n10_8, b10, "Nh3+")
    n10_10, _ = add_san_move(n10_9, b10, "Kh1")
    n10_11, _ = add_san_move(n10_10, b10, "Qg1+!")
    n10_12, _ = add_san_move(n10_11, b10, "Rxg1")
    add_san_move(n10_12, b10, "Nf2#", "Smothered mate.")

    exercises.append(g10)

    # ----------------------------------------------------
    # Ex 23-11: A. Salvio, 1792
    # ----------------------------------------------------
    h11 = {
        "Event": "Smothered Mate - Exercise 11",
        "Site": "Study",
        "Date": "1792.??.??",
        "Round": "23.22",
        "White": "A. Salvio",
        "Black": "Study",
        "Result": "1-0",
        "FEN": "8/8/8/8/8/p2N4/k7/2K5 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 23-11 (*)"
    }
    c11 = (
        "Position given as a starting diagram.\n\n"
        "White to move and win.\n"
        "Exercise 23-11 (*)"
    )
    g11 = create_game(h11, fen=h11["FEN"], comment=c11, csl=["Gc2", "Gb3"], cal=["Wc1c2"])
    b11 = g11.board()

    # Move 1 White Mainline FIRST: 1.Kc2! (1 point)
    b_pre1 = b11.copy()
    n11_1, _ = add_san_move(g11, b11, "Kc2", "1 point.")

    # Move 1 White Sideline: 1.Nc5
    b_nc5 = b_pre1.copy()
    n_nc5, _ = add_san_move(g11, b_nc5, "Nc5", "Also earns 1 point.")
    n_nc5, _ = add_san_move(n_nc5, b_nc5, "Ka1")
    n_nc5, _ = add_san_move(n_nc5, b_nc5, "Kc2")
    n_nc5, _ = add_san_move(n_nc5, b_nc5, "Ka2")
    n_nc5, _ = add_san_move(n_nc5, b_nc5, "Nd3")
    n_nc5, _ = add_san_move(n_nc5, b_nc5, "Ka1")
    n_nc5, _ = add_san_move(n_nc5, b_nc5, "Nc1")
    n_nc5, _ = add_san_move(n_nc5, b_nc5, "a2")
    add_san_move(n_nc5, b_nc5, "Nb3#", "Checkmate.")

    # Continuation after 1.Kc2!:
    n11_2, _ = add_san_move(n11_1, b11, "Ka1")
    n11_3, _ = add_san_move(n11_2, b11, "Nc1")
    n11_4, _ = add_san_move(n11_3, b11, "a2")
    add_san_move(n11_4, b11, "Nb3#", "Smothered mate! (1 point).")

    exercises.append(g11)

    # ----------------------------------------------------
    # Ex 23-12: D. Ponziani, 1792
    # ----------------------------------------------------
    h12 = {
        "Event": "Smothered Mate - Exercise 12",
        "Site": "Study",
        "Date": "1792.??.??",
        "Round": "23.23",
        "White": "D. Ponziani",
        "Black": "Study",
        "Result": "1-0",
        "FEN": "8/8/8/8/8/7p/N4K1k/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 23-12 (**)"
    }
    c12 = (
        "Position given as a starting diagram.\n\n"
        "White to move and win.\n"
        "Exercise 23-12 (**)\n\n"
        "SCORING RUBRIC:\n"
        "Total Maximum: 19 points\n"
        "- 17 to 19 points: Excellent (Masterful calculation of smothered mates)\n"
        "- 14 to 16 points: Good (Solid grasp of knight mating geometry)\n"
        "- 10 to 13 points: Pass mark (Adequate basic tactical vision)\n"
        "Below 10 points: Repeat the chapter and exercises."
    )
    g12 = create_game(h12, fen=h12["FEN"], comment=c12, csl=["Gc3", "Gg3"], cal=["Wa2c3"])
    b12 = g12.board()

    # Move 1 White Mainline FIRST: 1.Nc3! (1 point)
    b_pre1 = b12.copy()
    n12_1, _ = add_san_move(g12, b12, "Nc3", "Fastest route to mate (1 point).")

    # Move 1 White Sideline: 1.Nc1
    b_nc1 = b_pre1.copy()
    add_san_move(g12, b_nc1, "Nc1", "Takes two more moves to mate. Only 1 point.")

    # Move 1 Black: 1...Kh1
    n12_2, _ = add_san_move(n12_1, b12, "Kh1")

    # Move 2 White Mainline FIRST: 2.Ne4!
    b_pre2 = b12.copy()
    n12_3, _ = add_san_move(n12_2, b12, "Ne4")

    # Move 2 White Sideline: 2.Ne2
    b_ne2 = b_pre2.copy()
    n_ne2, _ = add_san_move(n12_2, b_ne2, "Ne2", "The mate takes longer.")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Kh2")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Nd4")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Kh1")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Nf5")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Kh2")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Ne3")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Kh1")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "Nf1")
    n_ne2, _ = add_san_move(n_ne2, b_ne2, "h2")
    add_san_move(n_ne2, b_ne2, "Ng3#", "Checkmate.")

    # Move 2 Black Mainline FIRST: 2...Kh2
    b_pre2b = b12.copy()
    n12_4, _ = add_san_move(n12_3, b12, "Kh2")

    # Move 2 Black Sideline: 2...h2
    b_h2 = b_pre2b.copy()
    n_h2, _ = add_san_move(n12_3, b_h2, "h2")
    add_san_move(n_h2, b_h2, "Ng3#", "Immediate smothered mate.")

    # Continuation after 2...Kh2:
    n12_5, _ = add_san_move(n12_4, b12, "Nd2")
    n12_6, _ = add_san_move(n12_5, b12, "Kh1")
    n12_7, _ = add_san_move(n12_6, b12, "Nf1")
    n12_8, _ = add_san_move(n12_7, b12, "h2")
    add_san_move(n12_8, b12, "Ng3#", "Smothered mate! (1 point, 2 points in total).")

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
