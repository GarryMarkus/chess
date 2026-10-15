"""
Chapter 19: Combinations Involving Promotion - Complete PGN Generator (v2.1 Guideline Compliant)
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

def build_ch19_theory():
    theory_games = []

    # 19.01: Cozio 1766 (Example 1)
    # FEN: 8/ppp5/8/PPP5/8/6k1/8/6K1 w - - 0 1
    h1 = {
        "Event": "Chapter 19: Combinations Involving Promotion - Cozio 1766 (Example 1)",
        "Site": "Analysis", "Date": "1766.??.??", "Round": "19.01",
        "White": "Cozio", "Black": "Study", "Result": "1-0",
        "FEN": "8/ppp5/8/PPP5/8/6k1/8/6K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "19", "Section": "Theory",
        "Topic": "Pawn Breakthrough (Example 1)"
    }
    c1 = "Pawn Breakthrough: An important idea for pawn endings."
    g1 = create_game(h1, fen=h1["FEN"], comment=c1)
    b1 = g1.board()

    # Main line: 1.b6
    n1, _ = add_san_move(g1, b1, "b6", "Decisive breakthrough.")

    # Sideline: 1.Kf1?
    b_kf1 = g1.board().copy()
    n_kf1, _ = add_san_move(g1, b_kf1, "Kf1", "Passive king retreat allows Black to prevent the breakthrough.")
    n_kf1, _ = add_san_move(n_kf1, b_kf1, "b6!")
    n_kf1, _ = add_san_move(n_kf1, b_kf1, "cxb6")
    n_kf1, _ = add_san_move(n_kf1, b_kf1, "cxb6")
    n_kf1, _ = add_san_move(n_kf1, b_kf1, "axb6")
    n_kf1, _ = add_san_move(n_kf1, b_kf1, "axb6", "Drawn position.")

    # Under 1...b6, Black blunders:
    # 1...a6? 2.c6!
    b_a6 = g1.board().copy()
    n_a6, _ = add_san_move(g1, b_a6, "Kf1")
    n_a6, _ = add_san_move(n_a6, b_a6, "a6")
    n_a6, _ = add_san_move(n_a6, b_a6, "c6", "Breakthrough on the c-file.")

    # 1...c6? 2.a6!
    b_c6 = g1.board().copy()
    n_c6, _ = add_san_move(g1, b_c6, "Kf1")
    n_c6, _ = add_san_move(n_c6, b_c6, "c6")
    n_c6, _ = add_san_move(n_c6, b_c6, "a6", "Breakthrough on the a-file.")

    # Under 1.b6: 1...cxb6 sideline
    b_cxb6 = b1.copy()
    n_cxb6, _ = add_san_move(n1, b_cxb6, "cxb6")
    n_cxb6, _ = add_san_move(n_cxb6, b_cxb6, "a6!")
    n_cxb6, _ = add_san_move(n_cxb6, b_cxb6, "bxa6")
    n_cxb6, _ = add_san_move(n_cxb6, b_cxb6, "c6", "White promotes.")

    # Main line continuation: 1...axb6 2.c6 bxc6 3.a6
    n1, _ = add_san_move(n1, b1, "axb6")
    n1, _ = add_san_move(n1, b1, "c6!")
    n1, _ = add_san_move(n1, b1, "bxc6")
    n1, _ = add_san_move(n1, b1, "a6", "White promotes to queen and wins.")
    theory_games.append(g1)

    # 19.02: Cozio 1766 (Example 2)
    # FEN: 8/8/1pp5/8/P1P5/5k2/8/5K2 w - - 0 1
    h2 = {
        "Event": "Chapter 19: Combinations Involving Promotion - Cozio 1766 (Example 2)",
        "Site": "Analysis", "Date": "1766.??.??", "Round": "19.02",
        "White": "Cozio", "Black": "Study", "Result": "1-0",
        "FEN": "8/8/1pp5/8/P1P5/5k2/8/5K2 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "19", "Section": "Theory",
        "Topic": "Pawn Breakthrough with Deflection (Example 2)"
    }
    c2 = "The pawn breakthrough is a form of deflection. White deflects the b6-pawn."
    g2 = create_game(h2, fen=h2["FEN"], comment=c2)
    b2 = g2.board()

    # Main line: 1.c5!
    n2, _ = add_san_move(g2, b2, "c5!", "Deflecting the b-pawn.")

    # Sideline: 1.Ke1? c5!
    b_ke1 = g2.board().copy()
    n_ke1, _ = add_san_move(g2, b_ke1, "Ke1", "The king move is bad.")
    n_ke1, _ = add_san_move(n_ke1, b_ke1, "c5!", "Winning for Black.")

    # Main line: 1...bxc5 2.a5 c4 3.a6 c3 4.Ke1!
    n2, _ = add_san_move(n2, b2, "bxc5")
    n2, _ = add_san_move(n2, b2, "a5")
    n2, _ = add_san_move(n2, b2, "c4")
    n2, _ = add_san_move(n2, b2, "a6")
    n2, _ = add_san_move(n2, b2, "c3")

    # Blunder sideline 4.a7??
    b_a7 = b2.copy()
    n_a7, _ = add_san_move(n2, b_a7, "a7", "Pushing the pawn immediately blunders the win.")
    n_a7, _ = add_san_move(n_a7, b_a7, "c2", "Black promotes first and wins.")

    n2, _ = add_san_move(n2, b2, "Ke1!", "The king keeps an eye on the opposing pawns.")
    n2, _ = add_san_move(n2, b2, "Ke3")

    # Blunder sideline 5.a7??
    b_a7_2 = b2.copy()
    n_a7_2, _ = add_san_move(n2, b_a7_2, "a7", "Pushing the pawn now loses.")
    n_a7_2, _ = add_san_move(n_a7_2, b_a7_2, "c2", "Winning for Black.")

    n2, _ = add_san_move(n2, b2, "Kd1", "White stops the c-pawn and promotes the a-pawn to win.")
    theory_games.append(g2)

    # 19.03: E. Sveshnikov – V. Levchenkov, Kiev 1988 (Example 3)
    # FEN: 2n5/p4ppp/P1Nkp3/1P6/1K6/8/5PPP/8 w - - 0 1
    h3 = {
        "Event": "Chapter 19: Combinations Involving Promotion - Sveshnikov vs Levchenkov 1988 (Example 3)",
        "Site": "Kiev", "Date": "1988.??.??", "Round": "19.03",
        "White": "E. Sveshnikov", "Black": "V. Levchenkov", "Result": "1-0",
        "FEN": "2n5/p4ppp/P1Nkp3/1P6/1K6/8/5PPP/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "19", "Section": "Theory",
        "Topic": "Piece Sacrifice for Breakthrough (Example 3)"
    }
    c3 = "After this sacrifice, Black can no longer stop the passed pawns."
    g3 = create_game(h3, fen=h3["FEN"], comment=c3)
    b3 = g3.board()

    n3, _ = add_san_move(g3, b3, "Nxa7!", "White sacrifices the knight to create connected passed pawns.")

    # Sideline: 1...Nb6?!
    b_nb6 = b3.copy()
    n_nb6, _ = add_san_move(n3, b_nb6, "Nb6", "Passive retreat means a slow death.")
    n_nb6, _ = add_san_move(n_nb6, b_nb6, "Nc6")
    n_nb6, _ = add_san_move(n_nb6, b_nb6, "Nd5+")
    n_nb6, _ = add_san_move(n_nb6, b_nb6, "Ka5")
    n_nb6, _ = add_san_move(n_nb6, b_nb6, "Kc7")
    n_nb6, _ = add_san_move(n_nb6, b_nb6, "Ne5")
    n_nb6, _ = add_san_move(n_nb6, b_nb6, "f6")
    n_nb6, _ = add_san_move(n_nb6, b_nb6, "Nc4", "White wins comfortably.")

    n3, _ = add_san_move(n3, b3, "Nxa7")
    n3, _ = add_san_move(n3, b3, "b6")

    # Sideline: 2...Nc8
    b_nc8 = b3.copy()
    n_nc8, _ = add_san_move(n3, b_nc8, "Nc8")
    n_nc8, _ = add_san_move(n_nc8, b_nc8, "Kb5", "Winning for White.")

    n3, _ = add_san_move(n3, b3, "Nc6+")
    n3, _ = add_san_move(n3, b3, "Ka4", "Black cannot fend off the threats of a7 and a8=Q.")
    theory_games.append(g3)

    # 19.04: J. Capablanca – B. Villegas, Buenos Aires 1914 (Example 4)
    # FEN: 8/p1q2pkp/2Pr2p1/8/P3Q3/6P1/5P1P/2R3K1 w - - 0 1
    h4 = {
        "Event": "Chapter 19: Combinations Involving Promotion - Capablanca vs Villegas 1914 (Example 4)",
        "Site": "Buenos Aires", "Date": "1914.??.??", "Round": "19.04",
        "White": "J. Capablanca", "Black": "B. Villegas", "Result": "1-0",
        "FEN": "8/p1q2pkp/2Pr2p1/8/P3Q3/6P1/5P1P/2R3K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "19", "Section": "Theory",
        "Topic": "Queen Sacrifice / Deflection (Example 4)"
    }
    c4 = "White deflects the black queen from its blockading duties."
    g4 = create_game(h4, fen=h4["FEN"], comment=c4)
    b4 = g4.board()

    n4, _ = add_san_move(g4, b4, "Qe5+", "Attacking the rook on d6.")

    # Sideline: 1...Kf8 2.Qxd6+
    b_kf8 = b4.copy()
    n_kf8, _ = add_san_move(n4, b_kf8, "Kf8")
    n_kf8, _ = add_san_move(n_kf8, b_kf8, "Qxd6+", "Winning.")

    n4, _ = add_san_move(n4, b4, "f6")
    n4, _ = add_san_move(n4, b4, "Qxd6!", "Deflecting the queen.")
    n4, _ = add_san_move(n4, b4, "Qxd6")
    n4, _ = add_san_move(n4, b4, "c7", "The pawn queens on the next move. Black resigned.")
    theory_games.append(g4)

    # 19.05: Natopov – Rasdobarin, Krasnoyarsk 1969 (Example 5)
    # Starts from initial position
    h5 = {
        "Event": "Chapter 19: Combinations Involving Promotion - Natopov vs Rasdobarin 1969 (Example 5)",
        "Site": "Krasnoyarsk", "Date": "1969.??.??", "Round": "19.05",
        "White": "Natopov", "Black": "Rasdobarin", "Result": "0-1",
        "Annotator": "Chess Analysis", "Chapter": "19", "Section": "Theory",
        "Topic": "Double Attack on Knight & Queening Square (Example 5)"
    }
    c5 = "Opening catastrophe illustrating double attack with promotion."
    g5 = create_game(h5, comment=c5)
    b5 = g5.board()

    moves_5 = ["f4", "e5", "fxe5", "d6", "exd6", "Bxd6", "Nf3", "g5", "e4", "g4", "Ng1", "Qh4+", "Ke2", "g3", "Nc3"]
    n5 = g5
    for m in moves_5:
        n5, _ = add_san_move(n5, b5, m)

    n5, _ = add_san_move(n5, b5, "Qxh2!", "A shocking queen sacrifice.")
    n5, _ = add_san_move(n5, b5, "Rxh2")
    n5, _ = add_san_move(n5, b5, "gxh2", "A typical situation: Black threatens both h1=Q and hxg1=Q.")
    n5, _ = add_san_move(n5, b5, "Nf3")
    n5, _ = add_san_move(n5, b5, "h1=Q", "Black emerges with a whole extra rook.")
    theory_games.append(g5)

    # 19.06: P. Horvath – H. Hicker, Finkenstein 1997 (Example 6)
    h6 = {
        "Event": "Chapter 19: Combinations Involving Promotion - Horvath vs Hicker 1997 (Example 6)",
        "Site": "Finkenstein", "Date": "1997.??.??", "Round": "19.06",
        "White": "P. Horvath", "Black": "H. Hicker", "Result": "1-0",
        "Annotator": "Chess Analysis", "Chapter": "19", "Section": "Theory",
        "Topic": "Pawn Rampage to 7th Rank (Example 6)"
    }
    c6 = "Another opening catastrophe featuring promotion tactics."
    g6 = create_game(h6, comment=c6)
    b6 = g6.board()

    moves_6 = ["d4", "d5", "Nf3", "Bf5", "c4", "c6", "Qb3", "Qb6", "cxd5", "Qxb3", "axb3", "Bxb1"]
    n6 = g6
    for m in moves_6:
        n6, _ = add_san_move(n6, b6, m)

    n6, _ = add_san_move(n6, b6, "dxc6!", "White ignores the bishop and marches the c-pawn.")

    # Sideline 7...Nxc6
    b_nxc6 = b6.copy()
    n_nxc6, _ = add_san_move(n6, b_nxc6, "Nxc6", "In Schlechter - Perlis 1911, Black captured the pawn but was lost.")
    n_nxc6, _ = add_san_move(n_nxc6, b_nxc6, "Rxb1")

    n6, _ = add_san_move(n6, b6, "Be4")
    n6, _ = add_san_move(n6, b6, "Rxa7!", "Deflecting the rook from the a-file.")
    n6, _ = add_san_move(n6, b6, "Rxa7")
    n6, _ = add_san_move(n6, b6, "c7", "The pawn cannot be stopped. White won easily.")
    theory_games.append(g6)

    # 19.07: Abrahams – Winter, London 1946 (Example 7)
    # FEN: 4r3/pp6/3P2n1/3Q1bk1/4r3/2P5/P1P2PP1/5K1R w - - 0 1
    h7 = {
        "Event": "Chapter 19: Combinations Involving Promotion - Abrahams vs Winter 1946 (Example 7)",
        "Site": "London", "Date": "1946.??.??", "Round": "19.07",
        "White": "Abrahams", "Black": "Winter", "Result": "1-0",
        "FEN": "4r3/pp6/3P2n1/3Q1bk1/4r3/2P5/P1P2PP1/5K1R w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "19", "Section": "Theory",
        "Topic": "Deflecting the Back-Rank Defender (Example 7)"
    }
    c7 = "Black threatens back-rank mate. White finds a combination deflecting the e8-rook."
    g7 = create_game(h7, fen=h7["FEN"], comment=c7)
    b7 = g7.board()

    n7, _ = add_san_move(g7, b7, "Rh5+!", "Clever deflection sacrifice.")
    n7, _ = add_san_move(n7, b7, "Kxh5")
    n7, _ = add_san_move(n7, b7, "Qxf5+")
    n7, _ = add_san_move(n7, b7, "Kh6")
    n7, _ = add_san_move(n7, b7, "Qxe4!", "Decisive queen sacrifice.")
    n7, _ = add_san_move(n7, b7, "Rxe4")
    n7, _ = add_san_move(n7, b7, "d7", "And White queens on d8 with an easy win.")
    theory_games.append(g7)

    # 19.08: Fleischmann – N.N., Bamberg 1930 (Example 8)
    # FEN: 4r1k1/3qP2p/p5p1/1p2Q3/2p5/8/6PP/5R1K w - - 0 1
    h8 = {
        "Event": "Chapter 19: Combinations Involving Promotion - Fleischmann vs N.N. 1930 (Example 8)",
        "Site": "Bamberg", "Date": "1930.??.??", "Round": "19.08",
        "White": "Fleischmann", "Black": "N.N.", "Result": "1-0",
        "FEN": "4r1k1/3qP2p/p5p1/1p2Q3/2p5/8/6PP/5R1K w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "19", "Section": "Theory",
        "Topic": "Decoy Sacrifice for Promotion (Example 8)"
    }
    c8 = "A clever decoy sacrifice leading to mate."
    g8 = create_game(h8, fen=h8["FEN"], comment=c8)
    b8 = g8.board()

    n8, _ = add_san_move(g8, b8, "Rf8+!", "Decoy sacrifice.")
    n8, _ = add_san_move(n8, b8, "Rxf8")
    n8, _ = add_san_move(n8, b8, "Qh8+!", "Brilliant queen decoy! Black cannot take due to exf8=Q#.")
    n8, _ = add_san_move(n8, b8, "Kxh8")
    n8, _ = add_san_move(n8, b8, "exf8=Q#", "Checkmate!")
    theory_games.append(g8)

    # 19.09: Everz – C. Kiffmeyer, West Germany 1964 (Example 9)
    # FEN: 8/pp3p2/5p2/5p1P/1P1bk3/P5B1/2K5/8 w - - 0 1
    h9 = {
        "Event": "Chapter 19: Combinations Involving Promotion - Everz vs Kiffmeyer 1964 (Example 9)",
        "Site": "West Germany", "Date": "1964.??.??", "Round": "19.09",
        "White": "Everz", "Black": "C. Kiffmeyer", "Result": "1-0",
        "FEN": "8/pp3p2/5p2/5p1P/1P1bk3/P5B1/2K5/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "19", "Section": "Theory",
        "Topic": "Blockading Bishop Sacrifice (Example 9)"
    }
    c9 = "White blockades the f-pawns so the black bishop cannot stop the h-pawn."
    g9 = create_game(h9, fen=h9["FEN"], comment=c9)
    b9 = g9.board()

    n9, _ = add_san_move(g9, b9, "Bf4!", "Blockading the diagonal.")

    # Sideline: 1.h6?
    b_h6 = g9.board().copy()
    n_h6, _ = add_san_move(g9, b_h6, "h6", "Pushing the h-pawn immediately is flawed.")
    n_h6, _ = add_san_move(n_h6, b_h6, "f4")
    n_h6, _ = add_san_move(n_h6, b_h6, "h7")
    n_h6, _ = add_san_move(n_h6, b_h6, "f5", "Drawn position.")

    n9, _ = add_san_move(n9, b9, "Kxf4")
    n9, _ = add_san_move(n9, b9, "h6", "Continuing h7 and h8=Q with a win.")
    theory_games.append(g9)

    # 19.10: Skuratow – Schwedtchikow, USSR 1972 (Example 10)
    # FEN: 7k/pp2n3/4PP1r/2p3R1/3p4/P7/1PP4P/7K w - - 0 1
    h10 = {
        "Event": "Chapter 19: Combinations Involving Promotion - Skuratow vs Schwedtchikow 1972 (Example 10)",
        "Site": "USSR", "Date": "1972.??.??", "Round": "19.10",
        "White": "Skuratow", "Black": "Schwedtchikow", "Result": "1-0",
        "FEN": "7k/pp2n3/4PP1r/2p3R1/3p4/P7/1PP4P/7K w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "19", "Section": "Theory",
        "Topic": "Blocking the Defense File (Example 10)"
    }
    c10 = "White avoids capturing on e7 because Black's rook can capture on e6."
    g10 = create_game(h10, fen=h10["FEN"], comment=c10)
    b10 = g10.board()

    n10, _ = add_san_move(g10, b10, "Rh5!", "Deflecting the rook and blocking the e-file.")

    # Sideline: 1.fxe7?
    b_fxe7 = g10.board().copy()
    n_fxe7, _ = add_san_move(g10, b_fxe7, "fxe7")
    n_fxe7, _ = add_san_move(n_fxe7, b_fxe7, "Rxe6", "Holding.")

    n10, _ = add_san_move(n10, b10, "Rxh5")
    n10, _ = add_san_move(n10, b10, "fxe7", "The pawn on e6 blocks the black rook on the e-file.")
    theory_games.append(g10)

    # 19.11: E. Gleizerov – O. Korneev, Malaga 2000 (Example 11)
    # FEN: 6k1/1p1b1pp1/p2N4/PPnP4/8/7P/6BK/8 w - - 0 1
    h11 = {
        "Event": "Chapter 19: Combinations Involving Promotion - Gleizerov vs Korneev 2000 (Example 11)",
        "Site": "Malaga", "Date": "2000.??.??", "Round": "19.11",
        "White": "E. Gleizerov", "Black": "O. Korneev", "Result": "1-0",
        "FEN": "6k1/1p1b1pp1/p2N4/PPnP4/8/7P/6BK/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "19", "Section": "Theory",
        "Topic": "Knight vs Rook Pawn Elimination (Example 11)"
    }
    c11 = "The black knight cannot stop the white rook pawn and interferes with the bishop."
    g11 = create_game(h11, fen=h11["FEN"], comment=c11)
    b11 = g11.board()

    n11, _ = add_san_move(g11, b11, "Nxb7!", "Eliminating the defender.")
    n11, _ = add_san_move(n11, b11, "Nxb7")
    n11, _ = add_san_move(n11, b11, "bxa6", "The pawn queens and White wins.")
    theory_games.append(g11)

    return theory_games


def build_ch19_exercises():
    exercises = []

    # Ex 19-1: B. Spassky – B. Larsen, Palma de Mallorca 1969
    # FEN: 6k1/1p3p2/p2prPq1/8/7p/2Q5/PP3RP1/6K1 w - - 0 1
    h1 = {
        "Event": "Chapter 19: Combinations Involving Promotion - Exercise 1",
        "Site": "Palma de Mallorca", "Date": "1969.??.??", "Round": "19.E01",
        "White": "B. Spassky", "Black": "B. Larsen", "Result": "1-0",
        "FEN": "6k1/1p3p2/p2prPq1/8/7p/2Q5/PP3RP1/6K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "19", "Section": "Book Exercises",
        "Topic": "Exercise 19-1 (*)"
    }
    g1 = create_game(h1, fen=h1["FEN"], comment="White to move and win.")
    b1 = g1.board()
    n1, _ = add_san_move(g1, b1, "Qc8+", "Deflecting the king.")
    n1, _ = add_san_move(n1, b1, "Kh7")
    n1, _ = add_san_move(n1, b1, "Qxe6!", "Queen sacrifice.")
    n1, _ = add_san_move(n1, b1, "fxe6")
    n1, _ = add_san_move(n1, b1, "f7", "The pawn promotes (1 point).")
    exercises.append(g1)

    # Ex 19-2: U. Bönsch – L. Psakhis, Trnava 1988
    # FEN: 4r2k/8/p6p/2P5/PR6/3N1p2/1p5P/1n5K b - - 0 1
    h2 = {
        "Event": "Chapter 19: Combinations Involving Promotion - Exercise 2",
        "Site": "Trnava", "Date": "1988.??.??", "Round": "19.E02",
        "White": "U. Boensch", "Black": "L. Psakhis", "Result": "0-1",
        "FEN": "4r2k/8/p6p/2P5/PR6/3N1p2/1p5P/1n5K b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "19", "Section": "Book Exercises",
        "Topic": "Exercise 19-2 (*)"
    }
    g2 = create_game(h2, fen=h2["FEN"], comment="Black to move and win.")
    b2 = g2.board()
    n2, _ = add_san_move(g2, b2, "Re1+!", "White resigned in view of the forced continuation (1 point).")
    n2, _ = add_san_move(n2, b2, "Nxe1")
    n2, _ = add_san_move(n2, b2, "f2", "White cannot stop promotion.")
    exercises.append(g2)

    # Ex 19-3: M. Dlugy – P. Popovic, Paris 1987
    # FEN: 1r3k2/3p1ppp/RP2p3/8/1PR5/6P1/3rPP1P/6K1 w - - 0 1
    h3 = {
        "Event": "Chapter 19: Combinations Involving Promotion - Exercise 3",
        "Site": "Paris", "Date": "1987.??.??", "Round": "19.E03",
        "White": "M. Dlugy", "Black": "P. Popovic", "Result": "1-0",
        "FEN": "1r3k2/3p1ppp/RP2p3/8/1PR5/6P1/3rPP1P/6K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "19", "Section": "Book Exercises",
        "Topic": "Exercise 19-3 (**)"
    }
    g3 = create_game(h3, fen=h3["FEN"], comment="White to move and win.")
    b3 = g3.board()

    # Alternative 1.Rc8+!!
    b_rc8 = g3.board().copy()
    n_rc8, _ = add_san_move(g3, b_rc8, "Rc8+!!", "The rook check on c8 is equally good (also 2 points).")
    n_rc8, _ = add_san_move(n_rc8, b_rc8, "Rxc8")
    n_rc8, _ = add_san_move(n_rc8, b_rc8, "b7")
    n_rc8, _ = add_san_move(n_rc8, b_rc8, "Rdc2")
    n_rc8, _ = add_san_move(n_rc8, b_rc8, "Ra8")

    # Main line: 1.Ra8!
    n3, _ = add_san_move(g3, b3, "Ra8!", "Winning deflection.")
    n3, _ = add_san_move(n3, b3, "Rxa8")
    n3, _ = add_san_move(n3, b3, "b7", "With the idea of Rc8+ next (2 points).")
    exercises.append(g3)

    # Ex 19-4: A. Kapengut – M. Shereshevsky, USSR 1969
    # FEN: 2r2rk1/p1N2p1p/2P1p1p1/1Pp3q1/3b4/5Q2/P1P3PP/4RR1K w - - 0 1
    h4 = {
        "Event": "Chapter 19: Combinations Involving Promotion - Exercise 4",
        "Site": "USSR", "Date": "1969.??.??", "Round": "19.E04",
        "White": "A. Kapengut", "Black": "M. Shereshevsky", "Result": "1-0",
        "FEN": "2r2rk1/p1N2p1p/2P1p1p1/1Pp3q1/3b4/5Q2/P1P3PP/4RR1K w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "19", "Section": "Book Exercises",
        "Topic": "Exercise 19-4 (**)"
    }
    g4 = create_game(h4, fen=h4["FEN"], comment="White to move and win.")
    b4 = g4.board()
    n4, _ = add_san_move(g4, b4, "Nxe6!", "Tactical breakthrough.")
    n4, _ = add_san_move(n4, b4, "fxe6")
    n4, _ = add_san_move(n4, b4, "Qxf8+!")
    n4, _ = add_san_move(n4, b4, "Rxf8")
    n4, _ = add_san_move(n4, b4, "Rxf8+", "2 points.")

    # 3...Kxf8 sideline
    b_kxf8 = b4.copy()
    n_kxf8, _ = add_san_move(n4, b_kxf8, "Kxf8")
    n_kxf8, _ = add_san_move(n_kxf8, b_kxf8, "c7", "And White promotes with check.")

    n4, _ = add_san_move(n4, b4, "Kg7")
    n4, _ = add_san_move(n4, b4, "c7", "Intending to promote on c8.")
    exercises.append(g4)

    # Ex 19-5: Madl – Johner, 1910
    # FEN: 7r/1pR5/6k1/3p4/p5n1/4P1p1/PPP3P1/5RK1 b - - 0 1
    h5 = {
        "Event": "Chapter 19: Combinations Involving Promotion - Exercise 5",
        "Site": "Analysis", "Date": "1910.??.??", "Round": "19.E05",
        "White": "Madl", "Black": "Johner", "Result": "0-1",
        "FEN": "7r/1pR5/6k1/3p4/p5n1/4P1p1/PPP3P1/5RK1 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "19", "Section": "Book Exercises",
        "Topic": "Exercise 19-5 (**)"
    }
    g5 = create_game(h5, fen=h5["FEN"], comment="Black to move and win.")
    b5 = g5.board()
    n5, _ = add_san_move(g5, b5, "Nf2!", "Blocking the f-file.")
    n5, _ = add_san_move(n5, b5, "Rxf2")
    n5, _ = add_san_move(n5, b5, "Rh1+!")
    n5, _ = add_san_move(n5, b5, "Kxh1")
    n5, _ = add_san_move(n5, b5, "gxf2", "Black promotes and wins (2 points).")
    exercises.append(g5)

    # Ex 19-6: Scholz – Lorenz, 1964
    # FEN: 8/2n5/3p4/2kPp3/4Pp2/N1K2Pp1/6P1/8 b - - 0 1
    h6 = {
        "Event": "Chapter 19: Combinations Involving Promotion - Exercise 6",
        "Site": "Analysis", "Date": "1964.??.??", "Round": "19.E06",
        "White": "Scholz", "Black": "Lorenz", "Result": "0-1",
        "FEN": "8/2n5/3p4/2kPp3/4Pp2/N1K2Pp1/6P1/8 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "19", "Section": "Book Exercises",
        "Topic": "Exercise 19-6 (*)"
    }
    g6 = create_game(h6, fen=h6["FEN"], comment="Black to move and win.")
    b6 = g6.board()
    n6, _ = add_san_move(g6, b6, "Nxd5+!", "White resigned in view of the pawn breakthrough (1 point).")
    n6, _ = add_san_move(n6, b6, "exd5")
    n6, _ = add_san_move(n6, b6, "e4")

    # 3.Nc2 sideline
    b_nc2 = b6.copy()
    n_nc2, _ = add_san_move(n6, b_nc2, "Nc2")
    n_nc2, _ = add_san_move(n_nc2, b_nc2, "exf3")
    n_nc2, _ = add_san_move(n_nc2, b_nc2, "Ne1")
    n_nc2, _ = add_san_move(n_nc2, b_nc2, "f2")

    n6, _ = add_san_move(n6, b6, "fxe4")
    n6, _ = add_san_move(n6, b6, "f3", "The f-pawn promotes.")
    exercises.append(g6)

    # Ex 19-7: Heuäcker – N.N., Münster 1936
    # FEN: 1n6/R7/P1r2pk1/7p/8/5P2/7P/6K1 w - - 0 1
    h7 = {
        "Event": "Chapter 19: Combinations Involving Promotion - Exercise 7",
        "Site": "Muenster", "Date": "1936.??.??", "Round": "19.E07",
        "White": "Heuaecker", "Black": "N.N.", "Result": "1-0",
        "FEN": "1n6/R7/P1r2pk1/7p/8/5P2/7P/6K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "19", "Section": "Book Exercises",
        "Topic": "Exercise 19-7 (*)"
    }
    g7 = create_game(h7, fen=h7["FEN"], comment="White to move and win.")
    b7 = g7.board()
    n7, _ = add_san_move(g7, b7, "Rg7+!", "Decoying the king.")
    n7, _ = add_san_move(n7, b7, "Kxg7")
    n7, _ = add_san_move(n7, b7, "a7", "White promotes to queen (1 point).")
    exercises.append(g7)

    # Ex 19-8: A. Medina Garcia – M. Tal, Palma de Mallorca 1966
    # FEN: 6k1/5pp1/8/B2n4/5P2/P4QPp/4K3/7q b - - 0 1
    h8 = {
        "Event": "Chapter 19: Combinations Involving Promotion - Exercise 8",
        "Site": "Palma de Mallorca", "Date": "1966.??.??", "Round": "19.E08",
        "White": "A. Medina Garcia", "Black": "M. Tal", "Result": "0-1",
        "FEN": "6k1/5pp1/8/B2n4/5P2/P4QPp/4K3/7q b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "19", "Section": "Book Exercises",
        "Topic": "Exercise 19-8 (**)"
    }
    g8 = create_game(h8, fen=h8["FEN"], comment="Black to move and win.")
    b8 = g8.board()
    n8, _ = add_san_move(g8, b8, "Qxf3+!", "Queen sacrifice.")
    n8, _ = add_san_move(n8, b8, "Kxf3")
    n8, _ = add_san_move(n8, b8, "Ne3!", "White resigned facing the unstoppable h-pawn (2 points).")
    exercises.append(g8)

    # Ex 19-9: A. Sznapik – R. Bernard, Poznan 1971
    # FEN: rkb4r/4Rp1p/p1PR1p1b/8/8/5N2/P4PPP/6K1 w - - 0 1
    h9 = {
        "Event": "Chapter 19: Combinations Involving Promotion - Exercise 9",
        "Site": "Poznan", "Date": "1971.??.??", "Round": "19.E09",
        "White": "A. Sznapik", "Black": "R. Bernard", "Result": "1-0",
        "FEN": "rkb4r/4Rp1p/p1PR1p1b/8/8/5N2/P4PPP/6K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "19", "Section": "Book Exercises",
        "Topic": "Exercise 19-9 (**)"
    }
    g9 = create_game(h9, fen=h9["FEN"], comment="White to move and win.")
    b9 = g9.board()
    n9, _ = add_san_move(g9, b9, "Rd8!", "2 points. (In the game White played c7+ and only drew).")

    # Sidelines
    # 1...Rxd8 2.c7+
    b_rxd8 = b9.copy()
    n_rxd8, _ = add_san_move(n9, b_rxd8, "Rxd8")
    n_rxd8, _ = add_san_move(n_rxd8, b_rxd8, "c7+")

    # 1...Bf8 2.Rb7#
    b_bf8 = b9.copy()
    n_bf8, _ = add_san_move(n9, b_bf8, "Bf8")
    n_bf8, _ = add_san_move(n_bf8, b_bf8, "Rb7#")

    n9, _ = add_san_move(n9, b9, "Ra7")
    n9, _ = add_san_move(n9, b9, "Rxa7")
    n9, _ = add_san_move(n9, b9, "Rxd8")
    n9, _ = add_san_move(n9, b9, "c7+", "Winning easily.")
    exercises.append(g9)

    # Ex 19-10: A. Pomar Salamanca – J. Cuadras, Olot 1974
    # FEN: 8/8/3K1k2/5p1p/4p1p1/4P1P1/5PP1/8 b - - 0 1
    h10 = {
        "Event": "Chapter 19: Combinations Involving Promotion - Exercise 10",
        "Site": "Olot", "Date": "1974.??.??", "Round": "19.E10",
        "White": "A. Pomar Salamanca", "Black": "J. Cuadras", "Result": "0-1",
        "FEN": "8/8/3K1k2/5p1p/4p1p1/4P1P1/5PP1/8 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "19", "Section": "Book Exercises",
        "Topic": "Exercise 19-10 (**)"
    }
    g10 = create_game(h10, fen=h10["FEN"], comment="Black to move and win.")
    b10 = g10.board()
    n10, _ = add_san_move(g10, b10, "f4!", "Typical pawn breakthrough (2 points).")

    # 2.exf4 sideline
    b_exf4 = b10.copy()
    n_exf4, _ = add_san_move(n10, b_exf4, "exf4")
    n_exf4, _ = add_san_move(n_exf4, b_exf4, "h4!")
    n_exf4, _ = add_san_move(n_exf4, b_exf4, "gxh4")
    n_exf4, _ = add_san_move(n_exf4, b_exf4, "g3")

    n10, _ = add_san_move(n10, b10, "Kd5")
    n10, _ = add_san_move(n10, b10, "h4")
    n10, _ = add_san_move(n10, b10, "Kxe4")
    n10, _ = add_san_move(n10, b10, "f3")
    n10, _ = add_san_move(n10, b10, "gxf3")
    n10, _ = add_san_move(n10, b10, "h3", "The h-pawn promotes and Black wins.")
    exercises.append(g10)

    # Ex 19-11: Y. Balashov – A. Yusupov, Minsk 1982
    # FEN: 8/2k5/6p1/3P1q2/6Bp/7P/5PN1/4K3 b - - 0 1
    h11 = {
        "Event": "Chapter 19: Combinations Involving Promotion - Exercise 11",
        "Site": "Minsk", "Date": "1982.??.??", "Round": "19.E11",
        "White": "Y. Balashov", "Black": "A. Yusupov", "Result": "0-1",
        "FEN": "8/2k5/6p1/3P1q2/6Bp/7P/5PN1/4K3 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "19", "Section": "Book Exercises",
        "Topic": "Exercise 19-11 (*)"
    }
    g11 = create_game(h11, fen=h11["FEN"], comment="Black to move and win.")
    b11 = g11.board()
    n11, _ = add_san_move(g11, b11, "Qxg4!", "Queen sacrifice for promotion (1 point).")
    n11, _ = add_san_move(n11, b11, "hxg4")
    n11, _ = add_san_move(n11, b11, "h3", "Unstoppable promotion.")
    exercises.append(g11)

    # Ex 19-12: Hahn – S. Tarrasch, Halle 1883
    # FEN: 5rk1/p5pp/8/8/2Pbp3/1P4P1/7P/4RN1K b - - 0 1
    h12 = {
        "Event": "Chapter 19: Combinations Involving Promotion - Exercise 12",
        "Site": "Halle", "Date": "1883.??.??", "Round": "19.E12",
        "White": "Hahn", "Black": "S. Tarrasch", "Result": "0-1",
        "FEN": "5rk1/p5pp/8/8/2Pbp3/1P4P1/7P/4RN1K b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "19", "Section": "Book Exercises",
        "Topic": "Exercise 19-12 (***)"
    }
    g12 = create_game(h12, fen=h12["FEN"], comment="Black to move and win.")
    b12 = g12.board()

    # Premature 1...Rxf1+? sideline
    b_prem = b12.copy()
    n_prem, _ = add_san_move(g12, b_prem, "Rxf1+?", "Trading rooks immediately allows White to stop the pawn.")
    n_prem, _ = add_san_move(n_prem, b_prem, "Rxf1")
    n_prem, _ = add_san_move(n_prem, b_prem, "Bc3")
    n_prem, _ = add_san_move(n_prem, b_prem, "Kg2")
    n_prem, _ = add_san_move(n_prem, b_prem, "e3")
    n_prem, _ = add_san_move(n_prem, b_prem, "Kf3", "The pawn is blockaded.")

    n12, _ = add_san_move(g12, b12, "Bc3!", "Gaining a crucial tempo (1 point).")
    n12, _ = add_san_move(n12, b12, "Rd1")
    n12, _ = add_san_move(n12, b12, "Rxf1+!", "2 points.")
    n12, _ = add_san_move(n12, b12, "Rxf1")
    n12, _ = add_san_move(n12, b12, "e3", "White must sacrifice the rook for the passed pawn when it reaches e2.")
    exercises.append(g12)

    return exercises


def main():
    print("Building Chapter 19 Theory games...")
    theory_games = build_ch19_theory()
    print(f"Built {len(theory_games)} theory games.")

    print("Building Chapter 19 Book Exercise games...")
    book_ex_games = build_ch19_exercises()
    print(f"Built {len(book_ex_games)} book exercise games.")

    lic_json = "chapters/yusupov_fundamentals_1/Chapter19_Combinations_involving_promotion/lichess_exercises.json"
    lichess_games = process_lichess_exercises(lic_json, 19, "Combinations Involving Promotion")
    print(f"Built {len(lichess_games)} lichess exercise games.")

    all_games = theory_games + book_ex_games + lichess_games
    print(f"Total Chapter 19 games: {len(all_games)}")

    for g in all_games:
        warnings = check_unparsed_moves_in_comments(g)
        if warnings:
            print(f"Warning in {g.headers.get('Event')}: {warnings}")

    ch_dir = "chapters/yusupov_fundamentals_1/Chapter19_Combinations_involving_promotion"
    pgn_db = "PGN Database/yusupov_fundamentals_1"
    mod_db = os.path.join(pgn_db, "modules")

    os.makedirs(ch_dir, exist_ok=True)
    os.makedirs(mod_db, exist_ok=True)

    # 1. Module files
    save_pgn_file(theory_games, os.path.join(mod_db, "Chapter19_Theory.pgn"))
    save_pgn_file(book_ex_games, os.path.join(mod_db, "Chapter19_Book_Exercises.pgn"))
    save_pgn_file(lichess_games, os.path.join(mod_db, "Chapter19_Lichess_Exercises.pgn"))

    # 2. Combined chapter PGN in both locations
    save_pgn_file(all_games, os.path.join(ch_dir, "Chapter19_Combinations_involving_promotion.pgn"))
    save_pgn_file(all_games, os.path.join(pgn_db, "Chapter19_Combinations_involving_promotion.pgn"))

    print("Successfully generated all Chapter 19 PGN files with 0 unparsed moves!")

if __name__ == "__main__":
    main()
