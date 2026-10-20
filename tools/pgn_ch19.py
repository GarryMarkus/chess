"""
Chapter 19: Combinations Involving Promotion - Complete PGN Generator (Curriculum Standard Compliant)
Course: Build Up Your Chess 1: The Fundamentals
Course ID: yusupov_fundamentals_1
Total Games: 47 (11 Theory Examples + 12 Book Exercises + 24 Practice Exercises)
Strictly adheres to Curriculum Standards:
- Zero hidden moves in comments (all variations playable)
- Mainline-first rule on all games and exercises
- Standard headers (no 'Chapter XX:' prefix, no [Chapter] tag)
- Author names replaced neutrally
- Rich pedagogical theory and 20-point scoring guide on Exercise 12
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


def build_ch19_theory():
    theory_games = []

    # ----------------------------------------------------
    # Diag 19-1: Example 1 - Cozio 1766
    # ----------------------------------------------------
    h1 = {
        "Event": "Combinations Involving Promotion - Example 01",
        "Site": "Analysis",
        "Date": "1766.??.??",
        "Round": "19.01",
        "White": "Cozio",
        "Black": "Study",
        "Result": "1-0",
        "FEN": "8/ppp5/8/PPP5/8/6k1/8/6K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Pawn Breakthrough (Example 1)"
    }
    c1 = (
        "Combinations Involving Promotion: Pawn Breakthrough.\n"
        "Position given as a starting diagram.\n\n"
        "An important part of chess strategy is the promotion of pawns. The value of a pawn increases dramatically "
        "as it nears the queening square. Here is an essential breakthrough motif for pawn endings."
    )
    g1 = create_game(h1, fen=h1["FEN"], comment=c1, csl=["Gb6", "Gc6", "Ga6"], cal=["b5b6", "c5c6", "a5a6"])
    b1 = g1.board()

    # Move 1 White Mainline: 1.b6!
    n1, _ = add_san_move(g1, b1, "b6", "The decisive breakthrough thrust!", cal=["b5b6"])

    # Sideline 1.Kf1?
    b_kf1 = g1.board().copy()
    n_kf1, _ = add_san_move(g1, b_kf1, "Kf1", "Passive king retreat allows Black to prevent the breakthrough.")
    n_kf1, _ = add_san_move(n_kf1, b_kf1, "b6!")
    n_kf1, _ = add_san_move(n_kf1, b_kf1, "cxb6")
    n_kf1, _ = add_san_move(n_kf1, b_kf1, "cxb6")
    n_kf1, _ = add_san_move(n_kf1, b_kf1, "axb6")
    add_san_move(n_kf1, b_kf1, "axb6", "Drawn position.")

    # Move 1 Black Mainline: 1...axb6
    n_axb6, _ = add_san_move(n1, b1, "axb6", "Black captures with the a-pawn.")

    # Sideline 1...cxb6
    b_cxb6 = n1.board().copy()
    n_cxb6, _ = add_san_move(n1, b_cxb6, "cxb6")
    n_cxb6, _ = add_san_move(n_cxb6, b_cxb6, "a6!")
    n_cxb6, _ = add_san_move(n_cxb6, b_cxb6, "bxa6")
    add_san_move(n_cxb6, b_cxb6, "c6", "White promotes.")

    # Move 2 White Mainline: 2.c6!
    n_c6, _ = add_san_move(n_axb6, b1, "c6", "Sacrificing the second pawn to clear the runway!", cal=["c5c6"])

    # Move 2 Black Mainline: 2...bxc6
    n_bxc6, _ = add_san_move(n_c6, b1, "bxc6")

    # Move 3 White Mainline: 3.a6
    add_san_move(n_bxc6, b1, "a6", "White promotes to queen and wins.", cal=["a5a6"])
    theory_games.append(g1)

    # ----------------------------------------------------
    # Diag 19-2: Example 2 - Cozio 1766
    # ----------------------------------------------------
    h2 = {
        "Event": "Combinations Involving Promotion - Example 02",
        "Site": "Analysis",
        "Date": "1766.??.??",
        "Round": "19.02",
        "White": "Cozio",
        "Black": "Study",
        "Result": "1-0",
        "FEN": "8/8/1pp5/8/P1P5/5k2/8/5K2 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Pawn Breakthrough with Deflection (Example 2)"
    }
    c2 = (
        "Combinations Involving Promotion: Pawn Breakthrough with Deflection.\n"
        "Position given as a starting diagram.\n\n"
        "The pawn breakthrough is a form of deflection. White deflects the b6-pawn to create an unstoppable passed pawn."
    )
    g2 = create_game(h2, fen=h2["FEN"], comment=c2, csl=["Gc5", "Ga5"], cal=["c4c5", "a4a5"])
    b2 = g2.board()

    # Move 1 White Mainline: 1.c5!
    n2, _ = add_san_move(g2, b2, "c5", "Deflecting the b-pawn.", cal=["c4c5"])

    # Sideline 1.Ke1?
    b_ke1 = g2.board().copy()
    n_ke1, _ = add_san_move(g2, b_ke1, "Ke1", "The king move is bad.")
    add_san_move(n_ke1, b_ke1, "c5", "Winning for Black.")

    # Move 1 Black Mainline: 1...bxc5
    n2, _ = add_san_move(n2, b2, "bxc5")
    n2, _ = add_san_move(n2, b2, "a5", "The outside passed pawn marches.", cal=["a4a5"])
    n2, _ = add_san_move(n2, b2, "c4")
    n2, _ = add_san_move(n2, b2, "a6", cal=["a5a6"])
    n_c3, _ = add_san_move(n2, b2, "c3")

    # Move 4 White Mainline: 4.Ke1!
    n_ke1_4, _ = add_san_move(n_c3, b2, "Ke1", "The king keeps an eye on the opposing pawns.", cal=["f1e1"])

    # Sideline 4.a7??
    b_a7 = n_c3.board().copy()
    n_a7, _ = add_san_move(n_c3, b_a7, "a7", "Pushing the pawn immediately blunders the win.")
    add_san_move(n_a7, b_a7, "c2", "Black promotes first and wins.")

    # Move 4 Black Mainline: 4...Ke3
    n_ke3, _ = add_san_move(n_ke1_4, b2, "Ke3")

    # Move 5 White Mainline: 5.Kd1
    n_kd1, _ = add_san_move(n_ke3, b2, "Kd1", "White stops the c-pawn and promotes the a-pawn to win.", cal=["e1d1"])

    # Sideline 5.a7??
    b_a7_2 = n_ke3.board().copy()
    n_a7_2, _ = add_san_move(n_ke3, b_a7_2, "a7", "Pushing the pawn now loses.")
    add_san_move(n_a7_2, b_a7_2, "c2", "Winning for Black.")

    theory_games.append(g2)

    # ----------------------------------------------------
    # Diag 19-3: Example 3 - E. Sveshnikov vs V. Levchenkov 1988
    # ----------------------------------------------------
    h3 = {
        "Event": "Combinations Involving Promotion - Example 03",
        "Site": "Kiev",
        "Date": "1988.??.??",
        "Round": "19.03",
        "White": "E. Sveshnikov",
        "Black": "V. Levchenkov",
        "Result": "1-0",
        "FEN": "2n5/p4ppp/P1Nkp3/1P6/1K6/8/5PPP/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Piece Sacrifice for Breakthrough"
    }
    c3 = (
        "Combinations Involving Promotion: Piece Sacrifice for Breakthrough.\n"
        "Position given as a starting diagram.\n\n"
        "After this sacrifice, Black can no longer stop the connected passed pawns."
    )
    g3 = create_game(h3, fen=h3["FEN"], comment=c3, csl=["Ga7", "Gb6"], cal=["c6a7", "b5b6"])
    b3 = g3.board()

    # Move 1 White Mainline: 1.Nxa7!
    n3, _ = add_san_move(g3, b3, "Nxa7", "White sacrifices the knight to create connected passed pawns.", cal=["c6a7"])

    # Move 1 Black Mainline: 1...Nxa7
    n_nxa7, _ = add_san_move(n3, b3, "Nxa7")

    # Sideline 1...Nb6?!
    b_nb6 = n3.board().copy()
    n_nb6, _ = add_san_move(n3, b_nb6, "Nb6", "Passive retreat means a slow death.")
    n_nb6, _ = add_san_move(n_nb6, b_nb6, "Nc6")
    n_nb6, _ = add_san_move(n_nb6, b_nb6, "Nd5+")
    n_nb6, _ = add_san_move(n_nb6, b_nb6, "Ka5")
    n_nb6, _ = add_san_move(n_nb6, b_nb6, "Kc7")
    n_nb6, _ = add_san_move(n_nb6, b_nb6, "Ne5")
    n_nb6, _ = add_san_move(n_nb6, b_nb6, "f6")
    add_san_move(n_nb6, b_nb6, "Nc4", "White wins comfortably.")

    # Move 2 White Mainline: 2.b6
    n_b6, _ = add_san_move(n_nxa7, b3, "b6", "Pushing the pawn.", cal=["b5b6"])

    # Move 2 Black Mainline: 2...Nc6+
    n_nc6, _ = add_san_move(n_b6, b3, "Nc6+")

    # Sideline 2...Nc8
    b_nc8 = n_b6.board().copy()
    n_nc8, _ = add_san_move(n_b6, b_nc8, "Nc8")
    add_san_move(n_nc8, b_nc8, "Kb5", "Winning for White.")

    # Move 3 White Mainline: 3.Ka4
    add_san_move(n_nc6, b3, "Ka4", "Black cannot prevent the pawn from promoting on a8.", cal=["a6a7"])
    theory_games.append(g3)

    # ----------------------------------------------------
    # Diag 19-4: Example 4 - J. Capablanca vs B. Villegas 1914
    # ----------------------------------------------------
    h4 = {
        "Event": "Combinations Involving Promotion - Example 04",
        "Site": "Buenos Aires",
        "Date": "1914.??.??",
        "Round": "19.04",
        "White": "J. Capablanca",
        "Black": "B. Villegas",
        "Result": "1-0",
        "FEN": "8/p1q2pkp/2Pr2p1/8/P3Q3/6P1/5P1P/2R3K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Queen Sacrifice and Deflection"
    }
    c4 = (
        "Combinations Involving Promotion: Queen Sacrifice and Deflection.\n"
        "Position given as a starting diagram.\n\n"
        "White deflects the black queen from its blockading post."
    )
    g4 = create_game(h4, fen=h4["FEN"], comment=c4, csl=["Ge5", "Gd6", "Gc7"], cal=["e4e5", "e5d6", "c6c7"])
    b4 = g4.board()

    # Move 1 White Mainline: 1.Qe5+!
    n4, _ = add_san_move(g4, b4, "Qe5+", "Attacking the rook on d6.", cal=["e4e5"])

    # Move 1 Black Mainline: 1...f6
    n_f6, _ = add_san_move(n4, b4, "f6")

    # Sideline 1...Kf8
    b_kf8 = n4.board().copy()
    n_kf8, _ = add_san_move(n4, b_kf8, "Kf8")
    add_san_move(n_kf8, b_kf8, "Qxd6+", "Winning.")

    # Mainline continuation
    n4, _ = add_san_move(n_f6, b4, "Qxd6", "Deflecting the queen.", cal=["e5d6"])
    n4, _ = add_san_move(n4, b4, "Qxd6")
    add_san_move(n4, b4, "c7", "The pawn queens on the next move. Black resigned.", cal=["c6c7"])
    theory_games.append(g4)

    # ----------------------------------------------------
    # Diag 19-5: Example 5 - Natopov vs Rasdobarin 1969
    # ----------------------------------------------------
    h5 = {
        "Event": "Combinations Involving Promotion - Example 05",
        "Site": "Krasnoyarsk",
        "Date": "1969.??.??",
        "Round": "19.05",
        "White": "Natopov",
        "Black": "Rasdobarin",
        "Result": "0-1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Double Attack on Knight and Queening Square"
    }
    c5 = (
        "Combinations Involving Promotion: Double Attack on Knight and Queening Square.\n"
        "Opening catastrophe illustrating promotion tactics in the early middlegame."
    )
    g5 = create_game(h5, comment=c5)
    b5 = g5.board()

    moves_5 = ["f4", "e5", "fxe5", "d6", "exd6", "Bxd6", "Nf3", "g5", "e4", "g4", "Ng1", "Qh4+", "Ke2", "g3", "Nc3"]
    n5 = g5
    for m in moves_5:
        n5, _ = add_san_move(n5, b5, m)

    n5, _ = add_san_move(n5, b5, "Qxh2", "A shocking queen sacrifice!", cal=["h4h2"])
    n5, _ = add_san_move(n5, b5, "Rxh2")
    n5, _ = add_san_move(n5, b5, "gxh2", "A typical double threat: Black threatens to promote on h1 as well as capture on g1 with promotion.", cal=["g3h2"])
    n5, _ = add_san_move(n5, b5, "Nf3")
    add_san_move(n5, b5, "h1=Q", "Black emerges with a whole extra rook.", cal=["h2h1"])
    theory_games.append(g5)

    # ----------------------------------------------------
    # Diag 19-6: Example 6 - P. Horvath vs H. Hicker 1997
    # ----------------------------------------------------
    h6 = {
        "Event": "Combinations Involving Promotion - Example 06",
        "Site": "Finkenstein",
        "Date": "1997.??.??",
        "Round": "19.06",
        "White": "P. Horvath",
        "Black": "H. Hicker",
        "Result": "1-0",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Pawn Rampage to 7th Rank"
    }
    c6 = (
        "Combinations Involving Promotion: Pawn Rampage to 7th Rank.\n"
        "Another opening catastrophe featuring promotion tactics."
    )
    g6 = create_game(h6, comment=c6)
    b6 = g6.board()

    moves_6 = ["d4", "d5", "Nf3", "Bf5", "c4", "c6", "Qb3", "Qb6", "cxd5", "Qxb3", "axb3", "Bxb1"]
    n6 = g6
    for m in moves_6:
        n6, _ = add_san_move(n6, b6, m)

    # Move 7 White Mainline: 7.dxc6!
    n_dxc6, _ = add_san_move(n6, b6, "dxc6", "White ignores the bishop and marches the c-pawn!", cal=["d5c6"])

    # Move 7 Black Mainline: 7...Be4
    n_be4, _ = add_san_move(n_dxc6, b6, "Be4", "Bishop retreats to challenge the passer.")

    # Sideline 7...Nxc6
    b_nxc6 = n_dxc6.board().copy()
    n_nxc6, _ = add_san_move(n_dxc6, b_nxc6, "Nxc6", "Black captures the pawn but remains lost.")
    add_san_move(n_nxc6, b_nxc6, "Rxb1", "White won easily.")

    # Mainline continuation
    n6, _ = add_san_move(n_be4, b6, "Rxa7", "Deflecting the rook from the a-file.", cal=["a1a7"])
    n6, _ = add_san_move(n6, b6, "Rxa7")
    add_san_move(n6, b6, "c7", "The pawn cannot be stopped. White won easily.", cal=["c6c7"])
    theory_games.append(g6)

    # ----------------------------------------------------
    # Diag 19-7: Example 7 - Abrahams vs Winter 1946
    # ----------------------------------------------------
    h7 = {
        "Event": "Combinations Involving Promotion - Example 07",
        "Site": "London",
        "Date": "1946.??.??",
        "Round": "19.07",
        "White": "Abrahams",
        "Black": "Winter",
        "Result": "1-0",
        "FEN": "4r3/pp6/3P2n1/3Q1bk1/4r3/2P5/P1P2PP1/5K1R w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Deflecting the Back-Rank Defender"
    }
    c7 = (
        "Combinations Involving Promotion: Deflecting the Back-Rank Defender.\n"
        "Position given as a starting diagram.\n\n"
        "Black threatens back-rank mate. White finds a combination deflecting the e8-rook."
    )
    g7 = create_game(h7, fen=h7["FEN"], comment=c7, csl=["Gh5", "Ge4", "Gd7"], cal=["h1h5", "d5e4", "d6d7"])
    b7 = g7.board()

    n7, _ = add_san_move(g7, b7, "Rh5+", "Clever deflection sacrifice.", cal=["h1h5"])
    n7, _ = add_san_move(n7, b7, "Kxh5")
    n7, _ = add_san_move(n7, b7, "Qxf5+")
    n7, _ = add_san_move(n7, b7, "Kh6")
    n7, _ = add_san_move(n7, b7, "Qxe4", "Decisive queen sacrifice.", cal=["f5e4"])
    n7, _ = add_san_move(n7, b7, "Rxe4")
    add_san_move(n7, b7, "d7", "And White queens on d8 with an easy win.", cal=["d6d7"])
    theory_games.append(g7)

    # ----------------------------------------------------
    # Diag 19-8: Example 8 - Fleischmann vs N.N. 1930
    # ----------------------------------------------------
    h8 = {
        "Event": "Combinations Involving Promotion - Example 08",
        "Site": "Bamberg",
        "Date": "1930.??.??",
        "Round": "19.08",
        "White": "Fleischmann",
        "Black": "N.N.",
        "Result": "1-0",
        "FEN": "4r1k1/3qP2p/p5p1/1p2Q3/2p5/8/6PP/5R1K w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Decoy Sacrifice for Promotion"
    }
    c8 = (
        "Combinations Involving Promotion: Decoy Sacrifice for Promotion.\n"
        "Position given as a starting diagram.\n\n"
        "A brilliant decoy sacrifice leading to checkmate."
    )
    g8 = create_game(h8, fen=h8["FEN"], comment=c8, csl=["Gf8", "Gh8"], cal=["f1f8", "e5h8"])
    b8 = g8.board()

    n8, _ = add_san_move(g8, b8, "Rf8+", "Decoy sacrifice.", cal=["f1f8"])
    n8, _ = add_san_move(n8, b8, "Rxf8")
    n8, _ = add_san_move(n8, b8, "Qh8+", "Brilliant queen decoy! Capturing the queen allows an immediate checkmate with pawn promotion.", cal=["e5h8"])

    # Move 2 Black Mainline: 2...Kxh8
    n_kxh8, _ = add_san_move(n8, b8, "Kxh8")

    # Sideline 2...Kf7
    b_kf7 = n8.board().copy()
    n_kf7, _ = add_san_move(n8, b_kf7, "Kf7")
    add_san_move(n_kf7, b_kf7, "exf8=Q#", "Checkmate!")

    # Mainline continuation
    add_san_move(n_kxh8, b8, "exf8=Q#", "Checkmate!", csl=["Rf8"])
    theory_games.append(g8)

    # ----------------------------------------------------
    # Diag 19-9: Example 9 - Everz vs C. Kiffmeyer 1964
    # ----------------------------------------------------
    h9 = {
        "Event": "Combinations Involving Promotion - Example 09",
        "Site": "West Germany",
        "Date": "1964.??.??",
        "Round": "19.09",
        "White": "Everz",
        "Black": "C. Kiffmeyer",
        "Result": "1-0",
        "FEN": "8/pp3p2/5p2/5p1P/1P1bk3/P5B1/2K5/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Blockading Bishop Sacrifice"
    }
    c9 = (
        "Combinations Involving Promotion: Blockading Bishop Sacrifice.\n"
        "Position given as a starting diagram.\n\n"
        "White blockades the f-pawns so the black bishop cannot stop the h-pawn."
    )
    g9 = create_game(h9, fen=h9["FEN"], comment=c9, csl=["Gf4", "Gh6"], cal=["g3f4", "h5h6"])
    b9 = g9.board()

    # Move 1 White Mainline: 1.Bf4!
    n9, _ = add_san_move(g9, b9, "Bf4", "Blockading the diagonal.", cal=["g3f4"])

    # Sideline 1.h6?
    b_h6 = g9.board().copy()
    n_h6, _ = add_san_move(g9, b_h6, "h6", "Pushing the h-pawn immediately is flawed.")
    n_h6, _ = add_san_move(n_h6, b_h6, "f4")
    n_h6, _ = add_san_move(n_h6, b_h6, "h7")
    add_san_move(n_h6, b_h6, "f5", "Drawn position.")

    # Mainline continuation
    n9, _ = add_san_move(n9, b9, "Kxf4")
    add_san_move(n9, b9, "h6", "White will push the pawn through to the eighth rank with an elementary win.", cal=["h5h6"])
    theory_games.append(g9)

    # ----------------------------------------------------
    # Diag 19-10: Example 10 - Skuratow vs Schwedtchikow 1972
    # ----------------------------------------------------
    h10 = {
        "Event": "Combinations Involving Promotion - Example 10",
        "Site": "USSR",
        "Date": "1972.??.??",
        "Round": "19.10",
        "White": "Skuratow",
        "Black": "Schwedtchikow",
        "Result": "1-0",
        "FEN": "7k/pp2n3/4PP1r/2p3R1/3p4/P7/1PP4P/7K w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Blocking the Defense File"
    }
    c10 = (
        "Combinations Involving Promotion: Blocking the Defense File.\n"
        "Position given as a starting diagram.\n\n"
        "White avoids capturing on e7 immediately because Black's rook can capture on e6."
    )
    g10 = create_game(h10, fen=h10["FEN"], comment=c10, csl=["Gh5", "Ge7"], cal=["g5h5", "f6e7"])
    b10 = g10.board()

    # Move 1 White Mainline: 1.Rh5!
    n10, _ = add_san_move(g10, b10, "Rh5", "Deflecting the rook and blocking the e-file.", cal=["g5h5"])

    # Sideline 1.fxe7?
    b_fxe7 = g10.board().copy()
    n_fxe7, _ = add_san_move(g10, b_fxe7, "fxe7")
    add_san_move(n_fxe7, b_fxe7, "Rxe6", "Holding.")

    # Mainline continuation
    n10, _ = add_san_move(n10, b10, "Rxh5")
    add_san_move(n10, b10, "fxe7", "The pawn on e6 blocks the black rook on the e-file.", cal=["f6e7"])
    theory_games.append(g10)

    # ----------------------------------------------------
    # Diag 19-11: Example 11 - E. Gleizerov vs O. Korneev 2000
    # ----------------------------------------------------
    h11 = {
        "Event": "Combinations Involving Promotion - Example 11",
        "Site": "Malaga",
        "Date": "2000.??.??",
        "Round": "19.11",
        "White": "E. Gleizerov",
        "Black": "O. Korneev",
        "Result": "1-0",
        "FEN": "6k1/1p1b1pp1/p2N4/PPnP4/8/7P/6BK/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Knight vs Rook Pawn Elimination"
    }
    c11 = (
        "Combinations Involving Promotion: Knight vs Rook Pawn Elimination.\n"
        "Position given as a starting diagram.\n\n"
        "The black knight cannot stop the white rook pawn and even gets in the way of its own bishop."
    )
    g11 = create_game(h11, fen=h11["FEN"], comment=c11, csl=["Gb7", "Ga6"], cal=["d6b7", "b5a6"])
    b11 = g11.board()

    n11, _ = add_san_move(g11, b11, "Nxb7", "Eliminating the defender.", cal=["d6b7"])
    n11, _ = add_san_move(n11, b11, "Nxb7")
    add_san_move(n11, b11, "bxa6", "The pawn queens inevitably and White wins.", cal=["b5a6"])
    theory_games.append(g11)

    return theory_games


def build_ch19_exercises():
    exercises = []

    # ----------------------------------------------------
    # Ex 19-1: B. Spassky vs B. Larsen 1969
    # ----------------------------------------------------
    h1 = {
        "Event": "Combinations Involving Promotion - Exercise 01",
        "Site": "Palma de Mallorca",
        "Date": "1969.??.??",
        "Round": "19.12",
        "White": "B. Spassky",
        "Black": "B. Larsen",
        "Result": "1-0",
        "FEN": "6k1/1p3p2/p2prPq1/8/7p/2Q5/PP3RP1/6K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 19-01 [*]"
    }
    c1 = (
        "Exercise 19-01 (1 Star / 1 Point)\n"
        "Position given as a starting diagram.\n\n"
        "White to move and win. 1 point."
    )
    g1 = create_game(h1, fen=h1["FEN"], comment=c1, csl=["Gc8", "Ge6", "Gf7"], cal=["c3c8", "c8e6", "f6f7"])
    b1 = g1.board()

    n1, _ = add_san_move(g1, b1, "Qc8+", "Deflecting the king.", cal=["c3c8"])
    n1, _ = add_san_move(n1, b1, "Kh7")
    n1, _ = add_san_move(n1, b1, "Qxe6", "Queen sacrifice.", cal=["c8e6"])
    n1, _ = add_san_move(n1, b1, "fxe6")
    add_san_move(n1, b1, "f7", "The pawn promotes (1 point).", cal=["f6f7"])
    exercises.append(g1)

    # ----------------------------------------------------
    # Ex 19-2: U. Boensch vs L. Psakhis 1988
    # ----------------------------------------------------
    h2 = {
        "Event": "Combinations Involving Promotion - Exercise 02",
        "Site": "Trnava",
        "Date": "1988.??.??",
        "Round": "19.13",
        "White": "U. Boensch",
        "Black": "L. Psakhis",
        "Result": "0-1",
        "FEN": "4r2k/8/p6p/2P5/PR6/3N1p2/1p5P/1n5K b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 19-02 [*]"
    }
    c2 = (
        "Exercise 19-02 (1 Star / 1 Point)\n"
        "Position given as a starting diagram.\n\n"
        "Black to move and win. 1 point."
    )
    g2 = create_game(h2, fen=h2["FEN"], comment=c2, csl=["Ge1", "Gf2"], cal=["e8e1", "f3f2"])
    b2 = g2.board()

    n2, _ = add_san_move(g2, b2, "Re1+", "White resigned in view of the forced continuation (1 point).", cal=["e8e1"])
    n2, _ = add_san_move(n2, b2, "Nxe1")
    add_san_move(n2, b2, "f2", "White cannot stop promotion.", cal=["f3f2"])
    exercises.append(g2)

    # ----------------------------------------------------
    # Ex 19-3: M. Dlugy vs P. Popovic 1987
    # ----------------------------------------------------
    h3 = {
        "Event": "Combinations Involving Promotion - Exercise 03",
        "Site": "Paris",
        "Date": "1987.??.??",
        "Round": "19.14",
        "White": "M. Dlugy",
        "Black": "P. Popovic",
        "Result": "1-0",
        "FEN": "1r3k2/3p1ppp/RP2p3/8/1PR5/6P1/3rPP1P/6K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 19-03 [**]"
    }
    c3 = (
        "Exercise 19-03 (2 Stars / 2 Points)\n"
        "Position given as a starting diagram.\n\n"
        "White to move and win. Maximum 2 points."
    )
    g3 = create_game(h3, fen=h3["FEN"], comment=c3, csl=["Ga8", "Gb7"], cal=["a6a8", "b6b7"])
    b3 = g3.board()

    # Move 1 White Mainline: 1.Ra8!
    n3, _ = add_san_move(g3, b3, "Ra8", "Winning deflection sacrifice (2 points).", cal=["a6a8"])

    # Sideline 1.Rc8+!!
    b_rc8 = g3.board().copy()
    n_rc8, _ = add_san_move(g3, b_rc8, "Rc8+", "The rook check on c8 is equally good (also 2 points).")
    n_rc8, _ = add_san_move(n_rc8, b_rc8, "Rxc8")
    n_rc8, _ = add_san_move(n_rc8, b_rc8, "b7")
    n_rc8, _ = add_san_move(n_rc8, b_rc8, "Rdc2")
    add_san_move(n_rc8, b_rc8, "Ra8", "White wins.")

    # Mainline continuation
    n3, _ = add_san_move(n3, b3, "Rxa8")
    add_san_move(n3, b3, "b7", "With the decisive threat of a back-rank rook check next.", cal=["b6b7"])
    exercises.append(g3)

    # ----------------------------------------------------
    # Ex 19-4: A. Kapengut vs M. Shereshevsky 1969
    # ----------------------------------------------------
    h4 = {
        "Event": "Combinations Involving Promotion - Exercise 04",
        "Site": "USSR",
        "Date": "1969.??.??",
        "Round": "19.15",
        "White": "A. Kapengut",
        "Black": "M. Shereshevsky",
        "Result": "1-0",
        "FEN": "2r2rk1/p1N2p1p/2P1p1p1/1Pp3q1/3b4/5Q2/P1P3PP/4RR1K w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 19-04 [**]"
    }
    c4 = (
        "Exercise 19-04 (2 Stars / 2 Points)\n"
        "Position given as a starting diagram.\n\n"
        "White to move and win. Maximum 2 points."
    )
    g4 = create_game(h4, fen=h4["FEN"], comment=c4, csl=["Ge6", "Gf8", "Gc7"], cal=["c7e6", "f3f8", "c6c7"])
    b4 = g4.board()

    n4, _ = add_san_move(g4, b4, "Nxe6", "Tactical breakthrough.", cal=["c7e6"])
    n4, _ = add_san_move(n4, b4, "fxe6")
    n4, _ = add_san_move(n4, b4, "Qxf8+", "Queen sacrifice.", cal=["f3f8"])
    n4, _ = add_san_move(n4, b4, "Rxf8")
    n_rxf8, _ = add_san_move(n4, b4, "Rxf8+", "2 points.", cal=["e1f8"])

    # Move 3 Black Mainline: 3...Kg7
    n_kg7, _ = add_san_move(n_rxf8, b4, "Kg7")

    # Sideline 3...Kxf8
    b_kxf8 = n_rxf8.board().copy()
    n_kxf8, _ = add_san_move(n_rxf8, b_kxf8, "Kxf8")
    add_san_move(n_kxf8, b_kxf8, "c7", "And White promotes with check.")

    # Mainline continuation
    add_san_move(n_kg7, b4, "c7", "Intending to promote on c8.", cal=["c6c7"])
    exercises.append(g4)

    # ----------------------------------------------------
    # Ex 19-5: Madl vs Johner 1910
    # ----------------------------------------------------
    h5 = {
        "Event": "Combinations Involving Promotion - Exercise 05",
        "Site": "Analysis",
        "Date": "1910.??.??",
        "Round": "19.16",
        "White": "Madl",
        "Black": "Johner",
        "Result": "0-1",
        "FEN": "7r/1pR5/6k1/3p4/p5n1/4P1p1/PPP3P1/5RK1 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 19-05 [**]"
    }
    c5 = (
        "Exercise 19-05 (2 Stars / 2 Points)\n"
        "Position given as a starting diagram.\n\n"
        "Black to move and win. Maximum 2 points."
    )
    g5 = create_game(h5, fen=h5["FEN"], comment=c5, csl=["Gf2", "Gh1"], cal=["g4f2", "h8h1"])
    b5 = g5.board()

    n5, _ = add_san_move(g5, b5, "Nf2", "Blocking the f-file.", cal=["g4f2"])
    n5, _ = add_san_move(n5, b5, "Rxf2")
    n5, _ = add_san_move(n5, b5, "Rh1+", "Decisive rook sacrifice!", cal=["h8h1"])
    n5, _ = add_san_move(n5, b5, "Kxh1")
    add_san_move(n5, b5, "gxf2", "Black promotes and wins (2 points).", cal=["g3f2"])
    exercises.append(g5)

    # ----------------------------------------------------
    # Ex 19-6: Scholz vs Lorenz 1964
    # ----------------------------------------------------
    h6 = {
        "Event": "Combinations Involving Promotion - Exercise 06",
        "Site": "Analysis",
        "Date": "1964.??.??",
        "Round": "19.17",
        "White": "Scholz",
        "Black": "Lorenz",
        "Result": "0-1",
        "FEN": "8/2n5/3p4/2kPp3/4Pp2/N1K2Pp1/6P1/8 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 19-06 [*]"
    }
    c6 = (
        "Exercise 19-06 (1 Star / 1 Point)\n"
        "Position given as a starting diagram.\n\n"
        "Black to move and win. 1 point."
    )
    g6 = create_game(h6, fen=h6["FEN"], comment=c6, csl=["Gd5", "Ge4", "Gf3"], cal=["c7d5", "e5e4", "f4f3"])
    b6 = g6.board()

    n6, _ = add_san_move(g6, b6, "Nxd5+", "White resigned in view of the pawn breakthrough (1 point).", cal=["c7d5"])
    n6, _ = add_san_move(n6, b6, "exd5")
    n_e4, _ = add_san_move(n6, b6, "e4", "Advancing the passer.", cal=["e5e4"])

    # Move 3 White Mainline: 3.fxe4
    n_fxe4, _ = add_san_move(n_e4, b6, "fxe4")

    # Sideline 3.Nc2
    b_nc2 = n_e4.board().copy()
    n_nc2, _ = add_san_move(n_e4, b_nc2, "Nc2")
    n_nc2, _ = add_san_move(n_nc2, b_nc2, "exf3")
    n_nc2, _ = add_san_move(n_nc2, b_nc2, "Ne1")
    add_san_move(n_nc2, b_nc2, "f2", "Promoting.")

    # Mainline continuation
    add_san_move(n_fxe4, b6, "f3", "The f-pawn promotes inevitably.", cal=["f4f3"])
    exercises.append(g6)

    # ----------------------------------------------------
    # Ex 19-7: Heuaecker vs N.N. 1936
    # ----------------------------------------------------
    h7 = {
        "Event": "Combinations Involving Promotion - Exercise 07",
        "Site": "Muenster",
        "Date": "1936.??.??",
        "Round": "19.18",
        "White": "Heuaecker",
        "Black": "N.N.",
        "Result": "1-0",
        "FEN": "1n6/R7/P1r2pk1/7p/8/5P2/7P/6K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 19-07 [*]"
    }
    c7 = (
        "Exercise 19-07 (1 Star / 1 Point)\n"
        "Position given as a starting diagram.\n\n"
        "White to move and win. 1 point."
    )
    g7 = create_game(h7, fen=h7["FEN"], comment=c7, csl=["Gg7", "Ga7"], cal=["a7g7", "a6a7"])
    b7 = g7.board()

    n7, _ = add_san_move(g7, b7, "Rg7+", "Decoying the king.", cal=["a7g7"])
    n7, _ = add_san_move(n7, b7, "Kxg7")
    add_san_move(n7, b7, "a7", "White promotes to queen (1 point).", cal=["a6a7"])
    exercises.append(g7)

    # ----------------------------------------------------
    # Ex 19-8: A. Medina Garcia vs M. Tal 1966
    # ----------------------------------------------------
    h8 = {
        "Event": "Combinations Involving Promotion - Exercise 08",
        "Site": "Palma de Mallorca",
        "Date": "1966.??.??",
        "Round": "19.19",
        "White": "A. Medina Garcia",
        "Black": "M. Tal",
        "Result": "0-1",
        "FEN": "6k1/5pp1/8/B2n4/5P2/P4QPp/4K3/7q b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 19-08 [**]"
    }
    c8 = (
        "Exercise 19-08 (2 Stars / 2 Points)\n"
        "Position given as a starting diagram.\n\n"
        "Black to move and win. Maximum 2 points."
    )
    g8 = create_game(h8, fen=h8["FEN"], comment=c8, csl=["Gf3", "Ge3"], cal=["h1f3", "d5e3"])
    b8 = g8.board()

    n8, _ = add_san_move(g8, b8, "Qxf3+", "Queen sacrifice.", cal=["h1f3"])
    n8, _ = add_san_move(n8, b8, "Kxf3")
    add_san_move(n8, b8, "Ne3", "White resigned facing the unstoppable h-pawn (2 points).", cal=["d5e3"])
    exercises.append(g8)

    # ----------------------------------------------------
    # Ex 19-9: A. Sznapik vs R. Bernard 1971
    # ----------------------------------------------------
    h9 = {
        "Event": "Combinations Involving Promotion - Exercise 09",
        "Site": "Poznan",
        "Date": "1971.??.??",
        "Round": "19.20",
        "White": "A. Sznapik",
        "Black": "R. Bernard",
        "Result": "1-0",
        "FEN": "rkb4r/4Rp1p/p1PR1p1b/8/8/5N2/P4PPP/6K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 19-09 [**]"
    }
    c9 = (
        "Exercise 19-09 (2 Stars / 2 Points)\n"
        "Position given as a starting diagram.\n\n"
        "White to move and win. Maximum 2 points."
    )
    g9 = create_game(h9, fen=h9["FEN"], comment=c9, csl=["Gd8", "Gc7"], cal=["d6d8"])
    b9 = g9.board()

    # Move 1 White Mainline: 1.Rd8!
    n9, _ = add_san_move(g9, b9, "Rd8", "2 points. Deflecting the back-rank piece.", cal=["d6d8"])

    # Move 1 Black Mainline: 1...Ra7
    n_ra7, _ = add_san_move(n9, b9, "Ra7", "Black seeks counterplay.")

    # Sideline 1...Rxd8
    b_rxd8 = n9.board().copy()
    n_rxd8, _ = add_san_move(n9, b_rxd8, "Rxd8")
    add_san_move(n_rxd8, b_rxd8, "c7+", "Winning easily.")

    # Sideline 1...Bf8
    b_bf8 = n9.board().copy()
    n_bf8, _ = add_san_move(n9, b_bf8, "Bf8")
    add_san_move(n_bf8, b_bf8, "Rb7#", "Checkmate!")

    # Mainline continuation
    n9, _ = add_san_move(n_ra7, b9, "Rxa7")
    n9, _ = add_san_move(n9, b9, "Rxd8")
    add_san_move(n9, b9, "c7+", "Winning easily.", cal=["c6c7"])
    exercises.append(g9)

    # ----------------------------------------------------
    # Ex 19-10: A. Pomar Salamanca vs J. Cuadras 1974
    # ----------------------------------------------------
    h10 = {
        "Event": "Combinations Involving Promotion - Exercise 10",
        "Site": "Olot",
        "Date": "1974.??.??",
        "Round": "19.21",
        "White": "A. Pomar Salamanca",
        "Black": "J. Cuadras",
        "Result": "0-1",
        "FEN": "8/8/3K1k2/5p1p/4p1p1/4P1P1/5PP1/8 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 19-10 [**]"
    }
    c10 = (
        "Exercise 19-10 (2 Stars / 2 Points)\n"
        "Position given as a starting diagram.\n\n"
        "Black to move and win. Maximum 2 points."
    )
    g10 = create_game(h10, fen=h10["FEN"], comment=c10, csl=["Gf4", "Gh4", "Gf3"], cal=["f5f4", "h5h4", "f4f3"])
    b10 = g10.board()

    n10, _ = add_san_move(g10, b10, "f4", "Typical pawn breakthrough (2 points).", cal=["f5f4"])

    # Move 2 White Mainline: 2.Kd5
    n_kd5, _ = add_san_move(n10, b10, "Kd5")

    # Sideline 2.exf4
    b_exf4 = n10.board().copy()
    n_exf4, _ = add_san_move(n10, b_exf4, "exf4")
    n_exf4, _ = add_san_move(n_exf4, b_exf4, "h4!")
    n_exf4, _ = add_san_move(n_exf4, b_exf4, "gxh4")
    add_san_move(n_exf4, b_exf4, "g3", "Winning.")

    # Mainline continuation
    n10, _ = add_san_move(n_kd5, b10, "h4", "Pawn advance on the h-file.", cal=["h5h4"])
    n10, _ = add_san_move(n10, b10, "Kxe4")
    n10, _ = add_san_move(n10, b10, "f3", "The decisive breakthrough!", cal=["f4f3"])
    n10, _ = add_san_move(n10, b10, "gxf3")
    add_san_move(n10, b10, "h3", "The h-pawn promotes and Black wins.", cal=["h4h3"])
    exercises.append(g10)

    # ----------------------------------------------------
    # Ex 19-11: Y. Balashov vs Black 1982
    # ----------------------------------------------------
    h11 = {
        "Event": "Combinations Involving Promotion - Exercise 11",
        "Site": "Minsk",
        "Date": "1982.??.??",
        "Round": "19.22",
        "White": "Y. Balashov",
        "Black": "Black",
        "Result": "0-1",
        "FEN": "8/2k5/6p1/3P1q2/6Bp/7P/5PN1/4K3 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 19-11 [*]"
    }
    c11 = (
        "Exercise 19-11 (1 Star / 1 Point)\n"
        "Position given as a starting diagram.\n\n"
        "Black to move and win. 1 point."
    )
    g11 = create_game(h11, fen=h11["FEN"], comment=c11, csl=["Gg4", "Gh3"], cal=["f5g4", "h4h3"])
    b11 = g11.board()

    n11, _ = add_san_move(g11, b11, "Qxg4", "Queen sacrifice for promotion (1 point).", cal=["f5g4"])
    n11, _ = add_san_move(n11, b11, "hxg4")
    add_san_move(n11, b11, "h3", "Unstoppable promotion.", cal=["h4h3"])
    exercises.append(g11)

    # ----------------------------------------------------
    # Ex 19-12: Hahn vs S. Tarrasch 1883
    # ----------------------------------------------------
    h12 = {
        "Event": "Combinations Involving Promotion - Exercise 12",
        "Site": "Halle",
        "Date": "1883.??.??",
        "Round": "19.23",
        "White": "Hahn",
        "Black": "S. Tarrasch",
        "Result": "0-1",
        "FEN": "5rk1/p5pp/8/8/2Pbp3/1P4P1/7P/4RN1K b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 19-12 [***]"
    }
    c12 = (
        "Exercise 19-12 (3 Stars / 3 Points)\n"
        "Position given as a starting diagram.\n\n"
        "Black to move and win. Maximum 3 points.\n\n"
        "Scoring Guide:\n"
        "Maximum score: 20 points.\n"
        "- 18-20 points: Excellent (Outstanding combinational skill)\n"
        "- 15-17 points: Good (Solid understanding of promotion tactics)\n"
        "- 11-14 points: Pass mark (Adequate tactical calculation)\n"
        "If you scored less than 11 points, review the chapter and retry the exercises."
    )
    g12 = create_game(h12, fen=h12["FEN"], comment=c12, csl=["Gc3", "Ge3"], cal=["d4c3", "e4e3"])
    b12 = g12.board()

    # Move 1 Black Mainline: 1...Bc3!
    n12, _ = add_san_move(g12, b12, "Bc3", "Gaining a crucial tempo (1 point).", cal=["d4c3"])

    # Sideline 1...Rxf1+?
    b_prem = g12.board().copy()
    n_prem, _ = add_san_move(g12, b_prem, "Rxf1+?", "Trading rooks immediately allows White to stop the pawn.")
    n_prem, _ = add_san_move(n_prem, b_prem, "Rxf1")
    n_prem, _ = add_san_move(n_prem, b_prem, "Bc3")
    n_prem, _ = add_san_move(n_prem, b_prem, "Kg2")
    n_prem, _ = add_san_move(n_prem, b_prem, "e3")
    add_san_move(n_prem, b_prem, "Kf3", "The pawn is blockaded.")

    # Mainline continuation
    n12, _ = add_san_move(n12, b12, "Rd1")
    n12, _ = add_san_move(n12, b12, "Rxf1+", "2 points.", cal=["f8f1"])
    n12, _ = add_san_move(n12, b12, "Rxf1")
    add_san_move(n12, b12, "e3", "White must sacrifice the rook for the passed pawn when it reaches e2.", cal=["e4e3"])
    exercises.append(g12)

    return exercises


def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    pgn_mod_dir = os.path.join(base_dir, "PGN Database", "yusupov_fundamentals_1", "modules")
    pgn_root_dir = os.path.join(base_dir, "PGN Database", "yusupov_fundamentals_1")
    ch_dir = os.path.join(base_dir, "chapters", "yusupov_fundamentals_1", "Chapter19_Combinations_involving_promotion")
    os.makedirs(pgn_mod_dir, exist_ok=True)
    os.makedirs(ch_dir, exist_ok=True)

    print("Building Chapter 19 Theory PGN...")
    theory_games = build_ch19_theory()
    save_pgn_file(theory_games, os.path.join(pgn_mod_dir, "Chapter19_Theory.pgn"))

    print("Building Chapter 19 Book Exercises PGN...")
    book_exercises = build_ch19_exercises()
    save_pgn_file(book_exercises, os.path.join(pgn_mod_dir, "Chapter19_Book_Exercises.pgn"))

    print("Processing Chapter 19 Practice Exercises PGN...")
    lic_json = os.path.join(ch_dir, "lichess_exercises.json")
    lichess_games = process_lichess_exercises(
        lic_json,
        chapter_num=19,
        chapter_title="Combinations Involving Promotion"
    )
    save_pgn_file(lichess_games, os.path.join(pgn_mod_dir, "Chapter19_Lichess_Exercises.pgn"))

    print("Building combined Chapter 19 PGN...")
    all_games = theory_games + book_exercises + lichess_games
    master_pgn = os.path.join(pgn_root_dir, "Chapter19_Combinations_involving_promotion.pgn")
    ch_pgn = os.path.join(ch_dir, "Chapter19_Combinations_involving_promotion.pgn")
    save_pgn_file(all_games, master_pgn)
    save_pgn_file(all_games, ch_pgn)

    print(f"Chapter 19 PGN generation complete: {len(all_games)} total games/positions.")


if __name__ == "__main__":
    main()
