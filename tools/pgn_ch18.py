"""
Chapter 18: Forced Variations - Complete PGN Generator (Curriculum Standard Compliant)
Course: Build Up Your Chess 1: The Fundamentals
Course ID: yusupov_fundamentals_1
Total Games: 44 (8 Theory Examples + 12 Book Exercises + 24 Practice Exercises)
Strictly adheres to Curriculum Standards:
- Zero hidden moves in comments (all variations playable)
- Mainline-first rule on all games and exercises
- Standard headers (no 'Chapter XX:' prefix, no [Chapter] tag)
- Author names replaced neutrally
- Rich pedagogical theory and 23-point scoring guide on Exercise 12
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


def build_ch18_theory():
    theory_games = []

    # ----------------------------------------------------
    # Diag 18-1 & 18-2: Example 1 - N. Grigoriev 1930
    # ----------------------------------------------------
    h1 = {
        "Event": "Forced Variations - Example 01",
        "Site": "Analysis",
        "Date": "1930.??.??",
        "Round": "18.01",
        "White": "N. Grigoriev",
        "Black": "Study",
        "Result": "1-0",
        "FEN": "8/p2p4/8/8/8/k7/5P1P/7K w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Forced Passed Pawn Race"
    }
    c1 = (
        "Forced Variations: Passed Pawn Race and Breakthrough.\n"
        "Position given as a starting diagram.\n\n"
        "In tactical calculation, active moves—checks, captures, and direct threats—drastically restrict "
        "the opponent's defensive options. When an opponent is compelled to respond to concrete threats, "
        "the play assumes a strictly forced character. Here, White has more dangerous passed pawns and forces a decisive win."
    )
    g1 = create_game(h1, fen=h1["FEN"], comment=c1, csl=["Gf4", "Gh4"], cal=["f2f4", "h2h4"])
    b1 = g1.board()

    # Move 1 White Mainline: 1.f4!
    n1, _ = add_san_move(g1, b1, "f4", "Advancing the f-pawn and establishing a passed pawn.", cal=["f2f4"])

    # Move 1 Black Mainline: 1...Kb4
    n_kb4, _ = add_san_move(n1, b1, "Kb4", "Black enters the square of the f-pawn.")

    # Sideline 1...d5
    b_d5 = n1.board().copy()
    nd5, _ = add_san_move(n1, b_d5, "d5")
    nd5, _ = add_san_move(nd5, b_d5, "f5")
    nd5, _ = add_san_move(nd5, b_d5, "d4")
    nd5, _ = add_san_move(nd5, b_d5, "f6")
    nd5, _ = add_san_move(nd5, b_d5, "d3")
    nd5, _ = add_san_move(nd5, b_d5, "f7")
    nd5, _ = add_san_move(nd5, b_d5, "d2")
    add_san_move(nd5, b_d5, "f8=Q+", "White promotes with check and wins easily.")

    # Move 2 White Mainline: 2.h4!
    n_h4, _ = add_san_move(n_kb4, b1, "h4", "Launching the second passed pawn on the opposite flank.", cal=["h2h4"])

    # Move 2 Black Mainline: 2...d5
    n_d5, _ = add_san_move(n_h4, b1, "d5", "Black pushes the central passed pawn.")

    # Sideline 2...a5
    b_a5 = n_h4.board().copy()
    na5, _ = add_san_move(n_h4, b_a5, "a5")
    na5, _ = add_san_move(na5, b_a5, "h5")
    na5, _ = add_san_move(na5, b_a5, "a4")
    na5, _ = add_san_move(na5, b_a5, "h6")
    na5, _ = add_san_move(na5, b_a5, "a3")
    na5, _ = add_san_move(na5, b_a5, "h7")
    na5, _ = add_san_move(na5, b_a5, "a2")
    add_san_move(na5, b_a5, "h8=Q+", "The newly promoted queen controls the queening square a1.")

    # Move 3 White Mainline: 3.f5!
    n_f5, _ = add_san_move(n_d5, b1, "f5", "Pushing the f-pawn forward.", cal=["f4f5"])

    # Sideline 3.h5?
    b_h5 = n_d5.board().copy()
    nh5, _ = add_san_move(n_d5, b_h5, "h5?", "Inaccurate timing.")
    add_san_move(nh5, b_h5, "d4", "Black draws.")

    # Move 3 Black Mainline: 3...Kc5
    n_kc5, _ = add_san_move(n_f5, b1, "Kc5", "Black king tries to block the f-pawn.")

    # Move 4 White Mainline: 4.h5!
    n_h5_4, _ = add_san_move(n_kc5, b1, "h5", "Now the h-pawn advances!", cal=["h4h5"])

    # Move 4 Black Mainline: 4...d4
    n_d4, _ = add_san_move(n_h5_4, b1, "d4", "Reaching the critical breakthrough position.")

    # Move 5 White Mainline: 5.f6!
    n_f6, _ = add_san_move(n_d4, b1, "f6", "The decisive breakthrough! Direct and elegant.", cal=["f5f6"])

    # Sideline 5.Kg2
    b_kg2 = n_d4.board().copy()
    nkg2, _ = add_san_move(n_d4, b_kg2, "Kg2")
    nkg2, _ = add_san_move(nkg2, b_kg2, "Kc4")
    nkg2, _ = add_san_move(nkg2, b_kg2, "Kf2")
    nkg2, _ = add_san_move(nkg2, b_kg2, "Kb3")
    nkg2, _ = add_san_move(nkg2, b_kg2, "f6")
    nkg2, _ = add_san_move(nkg2, b_kg2, "d3")
    nkg2, _ = add_san_move(nkg2, b_kg2, "f7")
    nkg2, _ = add_san_move(nkg2, b_kg2, "d2")
    nkg2, _ = add_san_move(nkg2, b_kg2, "f8=Q")
    nkg2, _ = add_san_move(nkg2, b_kg2, "d1=Q")
    nkg2, _ = add_san_move(nkg2, b_kg2, "Qf3+")
    nkg2, _ = add_san_move(nkg2, b_kg2, "Qxf3+")
    nkg2, _ = add_san_move(nkg2, b_kg2, "Kxf3")
    nkg2, _ = add_san_move(nkg2, b_kg2, "a5")
    nkg2, _ = add_san_move(nkg2, b_kg2, "h6")
    nkg2, _ = add_san_move(nkg2, b_kg2, "a4")
    nkg2, _ = add_san_move(nkg2, b_kg2, "h7")
    nkg2, _ = add_san_move(nkg2, b_kg2, "a3")
    nkg2, _ = add_san_move(nkg2, b_kg2, "h8=Q")
    nkg2, _ = add_san_move(nkg2, b_kg2, "a2")
    add_san_move(nkg2, b_kg2, "Qa1+", "Also winning for White, though more protracted.")

    # Mainline continuation
    n_kd6, _ = add_san_move(n_f6, b1, "Kd6")
    n_h6, _ = add_san_move(n_kd6, b1, "h6", "Pushing the h-pawn.", cal=["h5h6"])
    n_d3, _ = add_san_move(n_h6, b1, "d3")
    n_f7, _ = add_san_move(n_d3, b1, "f7", "Pushing the f-pawn to the 7th rank.", cal=["f6f7"])
    n_ke7, _ = add_san_move(n_f7, b1, "Ke7")
    n_h7, _ = add_san_move(n_ke7, b1, "h7", "Pushing the h-pawn to the 7th rank.", cal=["h6h7"])
    n_d2, _ = add_san_move(n_h7, b1, "d2")
    n_qcheck, _ = add_san_move(n_d2, b1, "f8=Q+", "Enticing the king to f8 so that the h-pawn promotes with check!", cal=["f7f8"])
    n_kxf8, _ = add_san_move(n_qcheck, b1, "Kxf8")
    add_san_move(n_kxf8, b1, "h8=Q+", "White promotes with check, skewering and winning the game!", cal=["h7h8"])
    theory_games.append(g1)

    # ----------------------------------------------------
    # Diag 18-3: Example 2 - J. Capablanca vs F. Yates 1924
    # ----------------------------------------------------
    h2 = {
        "Event": "Forced Variations - Example 02",
        "Site": "New York",
        "Date": "1924.??.??",
        "Round": "18.02",
        "White": "J. Capablanca",
        "Black": "F. Yates",
        "Result": "1-0",
        "FEN": "8/3b2kp/4p1p1/pr1n4/N1N4P/1P4P1/1K3P2/3R4 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Forced Attack on a5-Pawn"
    }
    c2 = (
        "Forced Variations: Attack on the a5-Pawn.\n"
        "Position given as a starting diagram.\n\n"
        "Active forcing moves constrain the opponent's options. Capablanca finds a forced sequence of knight maneuvers to win the key pawn."
    )
    g2 = create_game(h2, fen=h2["FEN"], comment=c2, csl=["Ga5", "Gc3"], cal=["a4c3"])
    b2 = g2.board()

    n2, _ = add_san_move(g2, b2, "Nc3", "Attacking the black rook.", cal=["a4c3"])
    n2, _ = add_san_move(n2, b2, "Rc5")
    n2, _ = add_san_move(n2, b2, "Ne4", "Threatening the rook and forks.", cal=["c4e4"])
    n_rb5, _ = add_san_move(n2, b2, "Rb5")

    # Move 3 White Mainline: 3.Ned6!
    n_ned6, _ = add_san_move(n_rb5, b2, "Ned6", "Even stronger than advancing the rook to the a-file.", cal=["e4d6"])

    # Sideline 3.Ra1
    b_ra1 = n_rb5.board().copy()
    nra1, _ = add_san_move(n_rb5, b_ra1, "Ra1")
    nra1, _ = add_san_move(nra1, b_ra1, "Nb6")
    nra1, _ = add_san_move(nra1, b_ra1, "Nxb6")
    nra1, _ = add_san_move(nra1, b_ra1, "Rxb6")
    nra1, _ = add_san_move(nra1, b_ra1, "Rxa5")
    add_san_move(nra1, b_ra1, "Bc6", "White is a pawn up, but the game is still complex.")

    # Mainline continuation
    n_rc5, _ = add_san_move(n_ned6, b2, "Rc5")
    n_nb7, _ = add_san_move(n_rc5, b2, "Nb7", "A decisive double attack on rook and a5-pawn.", cal=["c3b7"])
    n_rc7, _ = add_san_move(n_nb7, b2, "Rc7")
    add_san_move(n_rc7, b2, "Nbxa5", "White wins the key pawn with overwhelming positional control.", cal=["b7a5"])
    theory_games.append(g2)

    # ----------------------------------------------------
    # Diag 18-4: Example 3 - M. Euwe vs A. Alekhine 1934
    # ----------------------------------------------------
    h3 = {
        "Event": "Forced Variations - Example 03",
        "Site": "Zuerich",
        "Date": "1934.??.??",
        "Round": "18.03",
        "White": "M. Euwe",
        "Black": "A. Alekhine",
        "Result": "1-0",
        "FEN": "r1b2rk1/2p1nppp/pp1q1n2/3p4/3P4/P1NBP3/1PQ1NPPP/R3K2R w KQ - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Forcing Central Pawn Break"
    }
    c3 = (
        "Forced Variations: Forcing Central Pawn Break.\n"
        "Position given as a starting diagram.\n\n"
        "White can win a pawn with an energetic central breakthrough, threatening a fork."
    )
    g3 = create_game(h3, fen=h3["FEN"], comment=c3, csl=["Ge4", "Gh7"], cal=["e3e4", "d3h7"])
    b3 = g3.board()

    # Move 1 White Mainline: 1.e4!
    n3, _ = add_san_move(g3, b3, "e4", "Threatening the central fork e4-e5.", cal=["e3e4"])

    # Move 1 Black Mainline: 1...dxe4
    n_dxe4, _ = add_san_move(n3, b3, "dxe4", "Black captures the pawn.")

    # Sideline 1...Qd8
    b_qd8 = n3.board().copy()
    nqd8, _ = add_san_move(n3, b_qd8, "Qd8")
    add_san_move(nqd8, b_qd8, "e5", "White pushes forward and wins quickly on h7.")

    # Sideline 1...Nh5!?
    b_nh5 = n3.board().copy()
    add_san_move(n3, b_nh5, "Nh5", "Best practical defense, but White remains better after central liquidation.")

    # Mainline continuation
    n3, _ = add_san_move(n_dxe4, b3, "Nxe4", "Recapturing with active piece centralization.", cal=["c3e4"])
    n3, _ = add_san_move(n3, b3, "Nxe4")
    n3, _ = add_san_move(n3, b3, "Bxe4", "Forking the a8-rook and the h7-pawn.", cal=["d3e4"])
    n3, _ = add_san_move(n3, b3, "Nd5")
    add_san_move(n3, b3, "Bxh7+", "White wins a clean pawn with check and decisive advantage.", cal=["e4h7"])
    theory_games.append(g3)

    # ----------------------------------------------------
    # Diag 18-5: Example 4 - S. Larsen vs Model Game 2003
    # ----------------------------------------------------
    h4 = {
        "Event": "Forced Variations - Example 04",
        "Site": "Copenhagen",
        "Date": "2003.??.??",
        "Round": "18.04",
        "White": "S. Larsen",
        "Black": "Model Game",
        "Result": "0-1",
        "FEN": "3rr1k1/5p1p/1p4p1/8/1Pbp4/5BP1/4PP2/3RR1K1 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Forced Liquidation to Won Endgame"
    }
    c4 = (
        "Forced Variations: Forced Liquidation to Won Endgame.\n"
        "Position given as a starting diagram.\n\n"
        "Black calculates a precise forcing variation to simplify into an easily won endgame."
    )
    g4 = create_game(h4, fen=h4["FEN"], comment=c4, csl=["Gd3", "Ge1"], cal=["d4d3"])
    b4 = g4.board()

    n4, _ = add_san_move(g4, b4, "Kg7", "Prepares the king for subsequent exchanges.", cal=["g8g7"])
    n4, _ = add_san_move(n4, b4, "Rd2")
    n_d3, _ = add_san_move(n4, b4, "d3", "Depriving White of counterplay against the d-pawn.", cal=["d4d3"])

    # Move 3 White Mainline: 3.Red1
    n_red1, _ = add_san_move(n_d3, b4, "Red1", "Attacking the d3-pawn.", cal=["e1d1"])

    # Sideline 3.e3
    b_e3 = n_d3.board().copy()
    add_san_move(n_d3, b_e3, "e3", "Positionally comfortable for Black.")

    # Move 3 Black Mainline: 3...dxe2
    n_dxe2, _ = add_san_move(n_red1, b4, "dxe2", "Advancing with capture.")
    n_rxd8, _ = add_san_move(n_dxe2, b4, "Rxd8")

    # Move 4 Black Mainline: 4...e1=Q+!
    n_e1q, _ = add_san_move(n_rxd8, b4, "e1=Q+", "Promoting with check forces the complete exchange of heavy pieces!", cal=["e2e1"])

    # Sideline 4...Rxd8
    b_rxd8 = n_rxd8.board().copy()
    nrxd, _ = add_san_move(n_rxd8, b_rxd8, "Rxd8")
    add_san_move(nrxd, b_rxd8, "Bxe2", "Less clear for Black.")

    # Mainline continuation
    n4, _ = add_san_move(n_e1q, b4, "Rxe1")
    n4, _ = add_san_move(n4, b4, "Rxe1+")
    n4, _ = add_san_move(n4, b4, "Kh2")
    n4, _ = add_san_move(n4, b4, "Rb1", "Black wins a second pawn and converts effortlessly.", cal=["e1b1"])
    n4, _ = add_san_move(n4, b4, "Rd4")
    n4, _ = add_san_move(n4, b4, "b5")
    n4, _ = add_san_move(n4, b4, "Bd5")
    n4, _ = add_san_move(n4, b4, "Rxb4")
    n4, _ = add_san_move(n4, b4, "Bxc4")
    n4, _ = add_san_move(n4, b4, "Rxc4")
    n4, _ = add_san_move(n4, b4, "Rd6")
    n4, _ = add_san_move(n4, b4, "h5")
    n4, _ = add_san_move(n4, b4, "Rb6")
    n4, _ = add_san_move(n4, b4, "b4")
    n4, _ = add_san_move(n4, b4, "Kg2")
    n4, _ = add_san_move(n4, b4, "g5")
    n4, _ = add_san_move(n4, b4, "Kh2")
    n4, _ = add_san_move(n4, b4, "h4")
    n4, _ = add_san_move(n4, b4, "Kh3")
    n4, _ = add_san_move(n4, b4, "hxg3")
    n4, _ = add_san_move(n4, b4, "fxg3")
    n4, _ = add_san_move(n4, b4, "Kf8")
    n4, _ = add_san_move(n4, b4, "Rb5")
    n4, _ = add_san_move(n4, b4, "f6")
    n4, _ = add_san_move(n4, b4, "Rb7")
    n4, _ = add_san_move(n4, b4, "Ke8")
    n4, _ = add_san_move(n4, b4, "Ra7")
    n4, _ = add_san_move(n4, b4, "b3")
    n4, _ = add_san_move(n4, b4, "Rb7")
    n4, _ = add_san_move(n4, b4, "Rc3")
    n4, _ = add_san_move(n4, b4, "Kg4")
    n4, _ = add_san_move(n4, b4, "Kd8")
    n4, _ = add_san_move(n4, b4, "Kf5")
    n4, _ = add_san_move(n4, b4, "Kc8")
    n4, _ = add_san_move(n4, b4, "Rb4")
    n4, _ = add_san_move(n4, b4, "Rxg3")
    n4, _ = add_san_move(n4, b4, "Kxf6")
    n4, _ = add_san_move(n4, b4, "Kd7")
    n4, _ = add_san_move(n4, b4, "Ke5")
    n4, _ = add_san_move(n4, b4, "Kc6")
    n4, _ = add_san_move(n4, b4, "Rb8")
    add_san_move(n4, b4, "Kc5", "White resigned.")
    theory_games.append(g4)

    # ----------------------------------------------------
    # Diag 18-6: Example 5 - R. Hansen vs Model Game 2003
    # ----------------------------------------------------
    h5 = {
        "Event": "Forced Variations - Example 05",
        "Site": "Copenhagen",
        "Date": "2003.??.??",
        "Round": "18.05",
        "White": "R. Hansen",
        "Black": "Model Game",
        "Result": "0-1",
        "FEN": "6k1/6p1/1p2q2p/4P3/P2Qp3/1P2r2P/6P1/1KR5 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Forcing King Hunt and Mating Net"
    }
    c5 = (
        "Forced Variations: Forcing King Hunt and Mating Net.\n"
        "Position given as a starting diagram.\n\n"
        "In king attacks, every check and intermediate move must be calculated with absolute precision."
    )
    g5 = create_game(h5, fen=h5["FEN"], comment=c5, csl=["Gb3", "Gc2"], cal=["e3b3", "e6d5"])
    b5 = g5.board()

    # Move 1 Black Mainline: 1...Rxb3+!
    n5, _ = add_san_move(g5, b5, "Rxb3+", "Shattering White's king position.", cal=["e3b3"])

    # Move 2 White Mainline: 2.Kc2
    n_kc2, _ = add_san_move(n5, b5, "Kc2", "King flees to c2.")

    # Sideline 2.Ka1
    b_ka1 = n5.board().copy()
    nka1, _ = add_san_move(n5, b_ka1, "Ka1")
    nka1, _ = add_san_move(nka1, b_ka1, "Ra3+")
    nka1, _ = add_san_move(nka1, b_ka1, "Kb1")
    add_san_move(nka1, b_ka1, "Qxb3#", "Checkmate!")

    # Move 2 Black Mainline: 2...Rd3!
    n_rd3, _ = add_san_move(n_kc2, b5, "Rd3", "Attacking the queen and preparing queen infiltration.", cal=["b3d3"])

    # Move 3 White Mainline: 3.Qb2
    n_qb2, _ = add_san_move(n_rd3, b5, "Qb2", "Retreating the queen.")

    # Sideline 3.Qb4
    b_qb4 = n_rd3.board().copy()
    nqb4, _ = add_san_move(n_rd3, b_qb4, "Qb4")
    nqb4, _ = add_san_move(nqb4, b_qb4, "Qa2+")
    nqb4, _ = add_san_move(nqb4, b_qb4, "Qb2")
    add_san_move(nqb4, b_qb4, "Rd2+", "Winning the white queen.")

    # Move 3 Black Mainline: 3...Qd5!
    n_qd5, _ = add_san_move(n_qb2, b5, "Qd5", "Renewing the decisive threats on a2 and d2.", cal=["e6d5"])

    # Move 4 White Mainline: 4.Qb4
    n_qb4_4, _ = add_san_move(n_qd5, b5, "Qb4", "White queen attempts to defend.")

    # Sideline 4.Qxb6
    b_qxb6 = n_qd5.board().copy()
    nqxb6, _ = add_san_move(n_qd5, b_qxb6, "Qxb6")
    add_san_move(nqxb6, b_qxb6, "Qa2+", "Decisive mating net.")

    # Move 4 Black Mainline: 4...Qa2+
    add_san_move(n_qb4_4, b5, "Qa2+", "White resigned in view of the forced mate.", cal=["d5a2"])
    theory_games.append(g5)

    # ----------------------------------------------------
    # Diag 18-7: Example 6 - Chaplinsky vs Ustinov 1951
    # ----------------------------------------------------
    h6 = {
        "Event": "Forced Variations - Example 06",
        "Site": "Leningrad",
        "Date": "1951.??.??",
        "Round": "18.06",
        "White": "Chaplinsky",
        "Black": "Ustinov",
        "Result": "1-0",
        "FEN": "1r3k2/2q2b1p/5Qp1/1p2n3/p3P3/8/PPP3PP/1K1R1R2 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Intermediate Check and Deflection"
    }
    c6 = (
        "Forced Variations: Intermediate Check and Deflection.\n"
        "Position given as a starting diagram.\n\n"
        "White forces the win using an intermediate check that prevents Black from consolidating."
    )
    g6 = create_game(h6, fen=h6["FEN"], comment=c6, csl=["Gd7", "Gh8", "Gc7"], cal=["d1d7", "f6h8", "f6c7"])
    b6 = g6.board()

    # Move 1 White Mainline: 1.Rd7!
    n6, _ = add_san_move(g6, b6, "Rd7", "Decisive deflection sacrifice!", cal=["d1d7"])

    # Sideline 1.Rd5
    b_rd5 = g6.board().copy()
    add_san_move(g6, b_rd5, "Rd5", "Also winning, but less forceful.")

    # Mainline continuation
    n6, _ = add_san_move(n6, b6, "Qxd7")
    n6, _ = add_san_move(n6, b6, "Qh8+", "Driving the king into the open.", cal=["f6h8"])
    n6, _ = add_san_move(n6, b6, "Ke7")
    n6, _ = add_san_move(n6, b6, "Qxe5+", "Capturing the knight with check.", cal=["h8e5"])
    n_qe6, _ = add_san_move(n6, b6, "Qe6")

    # Move 4 White Mainline: 4.Qc7+!
    n_qc7, _ = add_san_move(n_qe6, b6, "Qc7+", "An essential intermediate check!", cal=["e5c7"])

    # Sideline 4.Qxb8?
    b_qxb = n_qe6.board().copy()
    nqxb, _ = add_san_move(n_qe6, b_qxb, "Qxb8?")
    nqxb, _ = add_san_move(nqxb, b_qxb, "Qxa2+")
    nqxb, _ = add_san_move(nqxb, b_qxb, "Kc1")
    nqxb, _ = add_san_move(nqxb, b_qxb, "Qa1+")
    nqxb, _ = add_san_move(nqxb, b_qxb, "Kd2")
    add_san_move(nqxb, b_qxb, "Qxf1", "Black escapes and wins.")

    # Move 4 Black Mainline: 4...Kf8
    n_kf8, _ = add_san_move(n_qc7, b6, "Kf8")

    # Sideline 4...Qd7
    b_qd7 = n_qc7.board().copy()
    nqd7, _ = add_san_move(n_qc7, b_qd7, "Qd7")
    add_san_move(nqd7, b_qd7, "Rxf7+", "Winning easily.")

    # Move 5 White Mainline: 5.Qxb8+
    add_san_move(n_kf8, b6, "Qxb8+", "Black resigned.", cal=["c7b8"])
    theory_games.append(g6)

    # ----------------------------------------------------
    # Diag 18-8: Example 7 - E. Bogoljubow vs R. Spielmann 1927
    # ----------------------------------------------------
    h7 = {
        "Event": "Forced Variations - Example 07",
        "Site": "Magdeburg",
        "Date": "1927.??.??",
        "Round": "18.07",
        "White": "E. Bogoljubow",
        "Black": "R. Spielmann",
        "Result": "0-1",
        "FEN": "5r1k/pp4pp/5r2/2b5/3qp3/1B4Q1/P3RPPP/5RK1 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Decisive Forcing Rook Sacrifice"
    }
    c7 = (
        "Forced Variations: Decisive Forcing Rook Sacrifice.\n"
        "Position given as a starting diagram.\n\n"
        "Black finds a forced win on the f2-square by sequentially stripping White's defensive rooks."
    )
    g7 = create_game(h7, fen=h7["FEN"], comment=c7, csl=["Gf2", "Ge5"], cal=["f6f2", "d4e5"])
    b7 = g7.board()

    # Move 1 Black Mainline: 1...Rxf2!
    n7, _ = add_san_move(g7, b7, "Rxf2", "Striking at the pinned point f2.", cal=["f6f2"])

    # Move 2 White Mainline: 2.Rexf2
    n_rexf2, _ = add_san_move(n7, b7, "Rexf2", "Recapturing with the e2-rook.")

    # Sideline 2.Rfxf2
    b_rfxf = n7.board().copy()
    nrf, _ = add_san_move(n7, b_rfxf, "Rfxf2")
    add_san_move(nrf, b_rfxf, "Qa1+", "Winning White's queen.")

    # Move 2 Black Mainline: 2...Rxf2!
    n_rxf2, _ = add_san_move(n_rexf2, b7, "Rxf2", "Sacrificing the second rook!", cal=["f8f2"])

    # Move 3 White Mainline: 3.Qxf2
    n_qxf2, _ = add_san_move(n_rxf2, b7, "Qxf2", "White captures with the queen.")

    # Sidelines on Move 3 White:
    b_qb8 = n_rxf2.board().copy()
    nqb8, _ = add_san_move(n_rxf2, b_qb8, "Qb8+")
    add_san_move(nqb8, b_qb8, "Rf8+", "Black is winning.")

    b_rxf = n_rxf2.board().copy()
    nrxf, _ = add_san_move(n_rxf2, b_rxf, "Rxf2")
    add_san_move(nrxf, b_rxf, "Qa1+", "Winning the queen.")

    # Move 3 Black Mainline: 3...Qe5!
    add_san_move(n_qxf2, b7, "Qe5", "Pinning and winning the white queen.", cal=["d4e5", "e5f2"])
    theory_games.append(g7)

    # ----------------------------------------------------
    # Diag 18-9: Example 8 - R. Spielmann vs E. Gruenfeld 1929
    # ----------------------------------------------------
    h8 = {
        "Event": "Forced Variations - Example 08",
        "Site": "Karlsbad",
        "Date": "1929.??.??",
        "Round": "18.08",
        "White": "R. Spielmann",
        "Black": "E. Gruenfeld",
        "Result": "1-0",
        "FEN": "r4rk1/1q3ppp/p1b1p1n1/1p6/3BP2P/1BP1Q1P1/P4P2/R2R2K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Pawn Storm and Decisive Bishop Sacrifice"
    }
    c8 = (
        "Forced Variations: Pawn Storm and Decisive Bishop Sacrifice.\n"
        "Position given as a starting diagram.\n\n"
        "White attacks forcefully with a pawn thrust followed by a piece sacrifice that demolishes Black's king."
    )
    g8 = create_game(h8, fen=h8["FEN"], comment=c8, csl=["Gh5", "Gg7"], cal=["h4h5", "d4g7"])
    b8 = g8.board()

    # Move 1 White Mainline: 1.h5!
    n8, _ = add_san_move(g8, b8, "h5", "Driving the defensive knight.", cal=["h4h5"])

    # Move 1 Black Mainline: 1...Ne7
    n_ne7, _ = add_san_move(n8, b8, "Ne7", "Knight retreats.")

    # Sideline 1...e5
    b_e5 = n8.board().copy()
    ne5, _ = add_san_move(n8, b_e5, "e5")
    ne5, _ = add_san_move(ne5, b_e5, "hxg6")
    ne5, _ = add_san_move(ne5, b_e5, "exd4")
    ne5, _ = add_san_move(ne5, b_e5, "gxf7+")
    ne5, _ = add_san_move(ne5, b_e5, "Kh8")
    add_san_move(ne5, b_e5, "Rxd4", "White wins two pawns with crushing attack.")

    # Move 2 White Mainline: 2.Bxg7!
    n_bxg7, _ = add_san_move(n_ne7, b8, "Bxg7", "Demolishing Black's king shelter.", cal=["d4g7"])

    # Sideline 2.Qg5
    b_qg5 = n_ne7.board().copy()
    nqg5, _ = add_san_move(n_ne7, b_qg5, "Qg5")
    nqg5, _ = add_san_move(nqg5, b_qg5, "f6")
    nqg5, _ = add_san_move(nqg5, b_qg5, "Bxe6+")
    nqg5, _ = add_san_move(nqg5, b_qg5, "Kh8")
    add_san_move(nqg5, b_qg5, "h6", "Also completely winning.")

    # Mainline continuation
    n8, _ = add_san_move(n_bxg7, b8, "Kxg7")
    n8, _ = add_san_move(n8, b8, "Qg5+", "Checking along the g-file.", cal=["e3g5"])
    n8, _ = add_san_move(n8, b8, "Ng6")
    add_san_move(n8, b8, "h6+", "Black has no defense against the queen infiltration followed by mate on g7.", cal=["h5h6"])
    theory_games.append(g8)

    return theory_games


def build_ch18_book_exercises():
    exercises = []

    # ----------------------------------------------------
    # Ex 18-1: Spielmann vs Tartakower 1925
    # ----------------------------------------------------
    h1 = {
        "Event": "Forced Variations - Exercise 01",
        "Site": "Marienbad",
        "Date": "1925.??.??",
        "Round": "18.10",
        "White": "R. Spielmann",
        "Black": "S. Tartakower",
        "Result": "1-0",
        "FEN": "5rk1/1b3p1p/pp3p2/3n1N2/1P6/P1qB1PP1/3Q3P/4R1K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 18-01 [*]"
    }
    c1 = (
        "Exercise 18-01 (1 Star / 1 Point)\n"
        "Position given as a starting diagram.\n\n"
        "White to move and win. 1 point."
    )
    g1 = create_game(h1, fen=h1["FEN"], comment=c1, csl=["Gh6", "Gg7"], cal=["d2h6"])
    b = g1.board()

    n, _ = add_san_move(g1, b, "Qh6", "Threatening mate on g7.", cal=["d2h6"])
    n, _ = add_san_move(n, b, "Qxe1+")

    # Move 2 White Mainline: 2.Bf1!
    n_bf1, _ = add_san_move(n, b, "Bf1", "1 point. Safe retreat shutting down all checks.", cal=["d3f1"])

    # Sideline 2.Kg2
    b_kg2 = n.board().copy()
    nkg2, _ = add_san_move(n, b_kg2, "Kg2")
    nkg2, _ = add_san_move(nkg2, b_kg2, "Ne3+")
    add_san_move(nkg2, b_kg2, "Kh3", "Also winning, but retreating the bishop is much cleaner.")

    # Move 2 Black Mainline: 2...Re8
    n_re8, _ = add_san_move(n_bf1, b, "Re8", "Black attempts to defend.")

    # Sideline 2...Qe3+
    b_qe3 = n_bf1.board().copy()
    nqe3, _ = add_san_move(n_bf1, b_qe3, "Qe3+")
    add_san_move(nqe3, b_qe3, "Nxe3", "White wins easily.")

    # Move 3 Mainline
    add_san_move(n_re8, b, "Qg7#", "Checkmate!", csl=["Rg7"])
    exercises.append(g1)

    # ----------------------------------------------------
    # Ex 18-2: Spielmann vs Gerlinger 1929
    # ----------------------------------------------------
    h2 = {
        "Event": "Forced Variations - Exercise 02",
        "Site": "Vienna",
        "Date": "1929.??.??",
        "Round": "18.11",
        "White": "R. Spielmann",
        "Black": "Gerlinger",
        "Result": "1-0",
        "FEN": "2r1nrk1/p4p1p/1p2p1pQ/nPqbRN2/8/P2B4/1BP2PPP/6K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 18-02 [**]"
    }
    c2 = (
        "Exercise 18-02 (2 Stars / 2 Points)\n"
        "Position given as a starting diagram.\n\n"
        "White to move and win. Maximum 2 points."
    )
    g2 = create_game(h2, fen=h2["FEN"], comment=c2, csl=["Ge7", "Gh7"], cal=["f5e7", "h6h7"])
    b = g2.board()

    n, _ = add_san_move(g2, b, "Ne7+", "Forcing check to deflect the defender.", cal=["f5e7"])
    n_qxe7, _ = add_san_move(n, b, "Qxe7")

    # Move 2 White Mainline: 2.Qxh7+!
    n_qh7, _ = add_san_move(n_qxe7, b, "Qxh7+", "1 point. Queen sacrifice to open the h-file.", cal=["h6h7"])

    # Sideline 2.Rh5?
    b_rh5 = n_qxe7.board().copy()
    nrh, _ = add_san_move(n_qxe7, b_rh5, "Rh5?")
    add_san_move(nrh, b_rh5, "f5", "Refutes White's attack.")

    # Mainline continuation
    n, _ = add_san_move(n_qh7, b, "Kxh7")
    n, _ = add_san_move(n, b, "Rh5+", "Checking along the opened file.", cal=["e5h5"])
    n, _ = add_san_move(n, b, "Kg8")
    add_san_move(n, b, "Rh8#", "1 point. Checkmate!", csl=["Rh8"])
    exercises.append(g2)

    # ----------------------------------------------------
    # Ex 18-3: Paul Morphy
    # ----------------------------------------------------
    h3 = {
        "Event": "Forced Variations - Exercise 03",
        "Site": "Analysis",
        "Date": "2008.??.??",
        "Round": "18.12",
        "White": "Paul Morphy",
        "Black": "Exercise 18-03",
        "Result": "1-0",
        "FEN": "1k1q1Q1r/1pp1n1pp/1P6/4p3/3p4/7P/6P1/R4RK1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 18-03 [***]"
    }
    c3 = (
        "Exercise 18-03 (3 Stars / 3 Points)\n"
        "Position given as a starting diagram.\n\n"
        "White to move and win. Maximum 3 points."
    )
    g3 = create_game(h3, fen=h3["FEN"], comment=c3, csl=["Ga8", "Gc7"], cal=["a1a8", "b6c7"])
    b = g3.board()

    # Move 1 White Mainline: 1.Ra8+!
    n, _ = add_san_move(g3, b, "Ra8+", "2 points. Brilliant clearance sacrifice.", cal=["a1a8"])

    # Sideline 1.bxc7+
    b_bxc = g3.board().copy()
    nbxc, _ = add_san_move(g3, b_bxc, "bxc7+", "Alternative move order (scores 1 point).")
    nbxc, _ = add_san_move(nbxc, b_bxc, "Kxc7")
    add_san_move(nbxc, b_bxc, "Qxg7", "Winning, but less forceful.")

    # Move 1 Black Mainline: 1...Kxa8
    n, _ = add_san_move(n, b, "Kxa8")

    # Move 2 White Mainline: 2.bxc7!
    n_c7, _ = add_san_move(n, b, "bxc7", "1 point. Decisive pawn fork.", cal=["b6c7"])

    # Sideline 2.Qxd8+?
    b_qxd = n.board().copy()
    nqxd, _ = add_san_move(n, b_qxd, "Qxd8+?")
    nqxd, _ = add_san_move(nqxd, b_qxd, "Rxd8")
    nqxd, _ = add_san_move(nqxd, b_qxd, "bxc7")
    add_san_move(nqxd, b_qxd, "Rd6", "Draw.")

    # Mainline continuation
    n, _ = add_san_move(n_c7, b, "Qxf8")
    add_san_move(n, b, "Ra1#", "Checkmate!", csl=["Ra8"])
    exercises.append(g3)

    # ----------------------------------------------------
    # Ex 18-4: W. Steinitz vs M. Chigorin 1892
    # ----------------------------------------------------
    h4 = {
        "Event": "Forced Variations - Exercise 04",
        "Site": "Havana",
        "Date": "1892.??.??",
        "Round": "18.13",
        "White": "W. Steinitz",
        "Black": "M. Chigorin",
        "Result": "1-0",
        "FEN": "4rr2/1ppb2k1/2q3p1/p7/3n4/1BP1B3/PP3PP1/2K4Q w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 18-04 [**]"
    }
    c4 = (
        "Exercise 18-04 (2 Stars / 2 Points)\n"
        "Position given as a starting diagram.\n\n"
        "White to move and win. Maximum 2 points."
    )
    g4 = create_game(h4, fen=h4["FEN"], comment=c4, csl=["Gh6", "Gh4"], cal=["e3h6", "h1h4"])
    b = g4.board()

    # Move 1 White Mainline: 1.Bh6+!
    n, _ = add_san_move(g4, b, "Bh6+", "1 point. Forcing the king forward.", cal=["e3h6"])

    # Sideline 1.Qh6+
    b_qh6 = g4.board().copy()
    nqh6, _ = add_san_move(g4, b_qh6, "Qh6+")
    nqh6, _ = add_san_move(nqh6, b_qh6, "Kf6")
    add_san_move(nqh6, b_qh6, "Qh4+", "Also winning.")

    # Move 1 Black Mainline: 1...Kf6
    n_kf6, _ = add_san_move(n, b, "Kf6")

    # Sideline 1...Kh7
    b_kh7 = n.board().copy()
    nkh7, _ = add_san_move(n, b_kh7, "Kh7")
    add_san_move(nkh7, b_kh7, "Bxf8#", "Checkmate!")

    # Mainline continuation
    n, _ = add_san_move(n_kf6, b, "Qh4+", "Checking the exposed king.", cal=["h1h4"])
    n, _ = add_san_move(n, b, "Ke5")
    n, _ = add_san_move(n, b, "Qxd4+", "1 point. Decisive capture.", cal=["h4d4"])
    n, _ = add_san_move(n, b, "Kf5")
    add_san_move(n, b, "Qf4#", "Checkmate!", csl=["Rf4"])
    exercises.append(g4)

    # ----------------------------------------------------
    # Ex 18-5: E. Vasiukov vs H. Pfleger 1965
    # ----------------------------------------------------
    h5 = {
        "Event": "Forced Variations - Exercise 05",
        "Site": "Hastings",
        "Date": "1965.??.??",
        "Round": "18.14",
        "White": "E. Vasiukov",
        "Black": "H. Pfleger",
        "Result": "1-0",
        "FEN": "r3r1kb/5p1p/p1q3pB/1p1bP3/4N2Q/5N1P/PP3PP1/3R2K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 18-05 [*]"
    }
    c5 = (
        "Exercise 18-05 (1 Star / 1 Point)\n"
        "Position given as a starting diagram.\n\n"
        "White to move and win. 1 point."
    )
    g5 = create_game(h5, fen=h5["FEN"], comment=c5, csl=["Gd5", "Gf6"], cal=["d1d5", "e4f6"])
    b = g5.board()

    n, _ = add_san_move(g5, b, "Rxd5", "1 point. Eliminating the key defender; Black resigned.", cal=["d1d5"])
    n, _ = add_san_move(n, b, "Qxd5")
    n, _ = add_san_move(n, b, "Nf6+", "Knight fork check.", cal=["e4f6"])
    n, _ = add_san_move(n, b, "Bxf6")
    n, _ = add_san_move(n, b, "Qxf6", "Recapturing with mate threat on g7.", cal=["h4f6"])
    n, _ = add_san_move(n, b, "Qd1+")
    add_san_move(n, b, "Kh2", "Mate on g7 cannot be prevented.", csl=["Rg7"])
    exercises.append(g5)

    # ----------------------------------------------------
    # Ex 18-6: S. Winawer vs M. Chigorin 1882
    # ----------------------------------------------------
    h6 = {
        "Event": "Forced Variations - Exercise 06",
        "Site": "Warsaw",
        "Date": "1882.??.??",
        "Round": "18.15",
        "White": "S. Winawer",
        "Black": "M. Chigorin",
        "Result": "0-1",
        "FEN": "r5k1/pppb1rpp/3p4/3P3q/3QN3/5P2/PB3P1P/R5RK b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 18-06 [*]"
    }
    c6 = (
        "Exercise 18-06 (1 Star / 1 Point)\n"
        "Position given as a starting diagram.\n\n"
        "Black to move and win. 1 point."
    )
    g6 = create_game(h6, fen=h6["FEN"], comment=c6, csl=["Gf3", "Gh3", "Ge8"], cal=["h5f3", "d7h3"])
    b = g6.board()

    n, _ = add_san_move(g6, b, "Qxf3+", "Queen sacrifice check.", cal=["h5f3"])
    n, _ = add_san_move(n, b, "Rg2")
    n, _ = add_san_move(n, b, "Bh3", "Pinning and attacking the rook.", cal=["d7h3"])
    n, _ = add_san_move(n, b, "Rg1")
    n_re8, _ = add_san_move(n, b, "Re8", "1 point. Bringing the last piece into the attack.", cal=["a8e8"])

    # Move 4 White Mainline: 4.Qc3
    n_qc3, _ = add_san_move(n_re8, b, "Qc3", "Attempting to defend.")

    # Sideline 4.Ng3
    b_ng3 = n_re8.board().copy()
    nng3, _ = add_san_move(n_re8, b_ng3, "Ng3")
    nng3, _ = add_san_move(nng3, b_ng3, "Bxg2+")
    nng3, _ = add_san_move(nng3, b_ng3, "Rxg2")
    add_san_move(nng3, b_ng3, "Re1+", "Winning decisive material.")

    # Sideline 4.Qe3
    b_qe3 = n_re8.board().copy()
    nqe3, _ = add_san_move(n_re8, b_qe3, "Qe3")
    nqe3, _ = add_san_move(nqe3, b_qe3, "Bxg2+")
    nqe3, _ = add_san_move(nqe3, b_qe3, "Rxg2")
    add_san_move(nqe3, b_qe3, "Qxe4", "Black wins easily.")

    # Mainline continuation
    n, _ = add_san_move(n_qc3, b, "Bxg2+")
    n, _ = add_san_move(n, b, "Rxg2")
    add_san_move(n, b, "Rxe4", "Black wins decisive material.", cal=["e8e4"])
    exercises.append(g6)

    # ----------------------------------------------------
    # Ex 18-7: Pavelchak vs N.N. 1951
    # ----------------------------------------------------
    h7 = {
        "Event": "Forced Variations - Exercise 07",
        "Site": "Berlin",
        "Date": "1951.??.??",
        "Round": "18.16",
        "White": "Pavelchak",
        "Black": "N.N.",
        "Result": "1-0",
        "FEN": "1q4r1/p5pk/1p2r2p/3pNp1P/P2P4/1P4Q1/2P5/K5R1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 18-07 [*]"
    }
    c7 = (
        "Exercise 18-07 (1 Star / 1 Point)\n"
        "Position given as a starting diagram.\n\n"
        "White to move and win. 1 point."
    )
    g7 = create_game(h7, fen=h7["FEN"], comment=c7, csl=["Gg6", "Gf7"], cal=["g3g6", "e5f7"])
    b = g7.board()

    n, _ = add_san_move(g7, b, "Qg6+", "Queen sacrifice check.", cal=["g3g6"])
    n, _ = add_san_move(n, b, "Rxg6")
    n, _ = add_san_move(n, b, "hxg6+", "Recapturing with check.", cal=["h5g6"])
    n, _ = add_san_move(n, b, "Kh8")
    add_san_move(n, b, "Nf7#", "1 point. Checkmate!", csl=["Rf7"])
    exercises.append(g7)

    # ----------------------------------------------------
    # Ex 18-8: H. Rinck 1904
    # ----------------------------------------------------
    h8 = {
        "Event": "Forced Variations - Exercise 08",
        "Site": "Analysis",
        "Date": "1904.??.??",
        "Round": "18.17",
        "White": "H. Rinck",
        "Black": "Exercise 18-08",
        "Result": "1/2-1/2",
        "FEN": "8/5k2/4N3/8/8/2p2p1p/7P/7K w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 18-08 [***]"
    }
    c8 = (
        "Exercise 18-08 (3 Stars / 3 Points)\n"
        "Position given as a starting diagram.\n\n"
        "White to move and draw. Maximum 3 points."
    )
    g8 = create_game(h8, fen=h8["FEN"], comment=c8, csl=["Gg5", "Gf3", "Gg1"], cal=["e6g5", "g5f3", "f3g1"])
    b = g8.board()

    n, _ = add_san_move(g8, b, "Ng5+", "1 point. Checking the king.", cal=["e6g5"])
    n_kf6, _ = add_san_move(n, b, "Kf6")

    # Move 2 White Mainline: 2.Nxf3!
    n_nxf3, _ = add_san_move(n_kf6, b, "Nxf3", "1 point. Eliminating the f3-pawn.", cal=["g5f3"])

    # Sideline 2.Ne4+?
    b_ne4 = n_kf6.board().copy()
    nne4, _ = add_san_move(n_kf6, b_ne4, "Ne4+?")
    nne4, _ = add_san_move(nne4, b_ne4, "Ke5")
    nne4, _ = add_san_move(nne4, b_ne4, "Nxc3")
    add_san_move(nne4, b_ne4, "f2", "Black wins easily.")

    # Mainline continuation
    n, _ = add_san_move(n_nxf3, b, "c2")
    n, _ = add_san_move(n, b, "Ng1", "1 point. White stops the pawn with the knight if Black does not promote.", cal=["f3g1"])
    add_san_move(n, b, "c1=Q", "Stalemate! White has no legal moves.", csl=["Rh1"])
    exercises.append(g8)

    # ----------------------------------------------------
    # Ex 18-9: A. Selesniev 1927
    # ----------------------------------------------------
    h9 = {
        "Event": "Forced Variations - Exercise 09",
        "Site": "Analysis",
        "Date": "1927.??.??",
        "Round": "18.18",
        "White": "A. Selesniev",
        "Black": "Exercise 18-09",
        "Result": "1-0",
        "FEN": "8/8/8/p2Pkp2/2K5/8/8/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 18-09 [***]"
    }
    c9 = (
        "Exercise 18-09 (3 Stars / 3 Points)\n"
        "Position given as a starting diagram.\n\n"
        "White to move and win. Maximum 3 points."
    )
    g9 = create_game(h9, fen=h9["FEN"], comment=c9, csl=["Gc5", "Gd6", "Gf8"], cal=["c4c5", "d5d6", "e8f8"])
    b = g9.board()

    n, _ = add_san_move(g9, b, "Kc5", "1 point. King steps into active square.", cal=["c4c5"])

    # Move 1 Black Mainline: 1...f4
    n_f4, _ = add_san_move(n, b, "f4", "Pushing the f-pawn.")

    # Sideline 1...a4
    b_a4 = n.board().copy()
    na4, _ = add_san_move(n, b_a4, "a4")
    na4, _ = add_san_move(na4, b_a4, "d6")
    na4, _ = add_san_move(na4, b_a4, "Ke6")
    na4, _ = add_san_move(na4, b_a4, "Kc6")
    na4, _ = add_san_move(na4, b_a4, "a3")
    na4, _ = add_san_move(na4, b_a4, "d7")
    na4, _ = add_san_move(na4, b_a4, "a2")
    na4, _ = add_san_move(na4, b_a4, "d8=Q")
    na4, _ = add_san_move(na4, b_a4, "a1=Q")
    na4, _ = add_san_move(na4, b_a4, "Qe8+")
    na4, _ = add_san_move(na4, b_a4, "Kf6")
    add_san_move(na4, b_a4, "Qh8+", "Skewering the king and queen.")

    # Move 2 White Mainline: 2.d6!
    n_d6, _ = add_san_move(n_f4, b, "d6", "Pushing the passed pawn.", cal=["d5d6"])

    # Move 2 Black Mainline: 2...f3
    n_f3, _ = add_san_move(n_d6, b, "f3")

    # Sideline 2...Ke6
    b_ke6 = n_d6.board().copy()
    nke6, _ = add_san_move(n_d6, b_ke6, "Ke6")
    nke6, _ = add_san_move(nke6, b_ke6, "Kc6")
    nke6, _ = add_san_move(nke6, b_ke6, "f3")
    nke6, _ = add_san_move(nke6, b_ke6, "d7")
    nke6, _ = add_san_move(nke6, b_ke6, "f2")
    nke6, _ = add_san_move(nke6, b_ke6, "d8=Q")
    nke6, _ = add_san_move(nke6, b_ke6, "f1=Q")
    nke6, _ = add_san_move(nke6, b_ke6, "Qe8+")
    nke6, _ = add_san_move(nke6, b_ke6, "Kf6")
    add_san_move(nke6, b_ke6, "Qf8+", "Winning the queen.")

    # Mainline continuation
    n, _ = add_san_move(n_f3, b, "d7")
    n, _ = add_san_move(n, b, "f2")
    n, _ = add_san_move(n, b, "d8=Q")
    n, _ = add_san_move(n, b, "f1=Q")
    n, _ = add_san_move(n, b, "Qe8+")
    n, _ = add_san_move(n, b, "Kf4")
    add_san_move(n, b, "Qf8+", "1 point. Skewering the king and queen.", cal=["e8f8"])
    exercises.append(g9)

    # ----------------------------------------------------
    # Ex 18-10: Kruta vs Basl 1962
    # ----------------------------------------------------
    h10 = {
        "Event": "Forced Variations - Exercise 10",
        "Site": "Prague",
        "Date": "1962.??.??",
        "Round": "18.19",
        "White": "Kruta",
        "Black": "Basl",
        "Result": "1-0",
        "FEN": "r1b1Q3/1p4pk/p3pr1p/8/P3pPB1/2b4R/1qP4P/6RK w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 18-10 [**]"
    }
    c10 = (
        "Exercise 18-10 (2 Stars / 2 Points)\n"
        "Position given as a starting diagram.\n\n"
        "White to move and win. Maximum 2 points."
    )
    g10 = create_game(h10, fen=h10["FEN"], comment=c10, csl=["Gf5", "Gg7"], cal=["g4f5", "g1g7"])
    b = g10.board()

    n, _ = add_san_move(g10, b, "Bf5+", "Discovered attack check.", cal=["g4f5"])

    # Move 1 Black Mainline: 1...exf5
    n_exf5, _ = add_san_move(n, b, "exf5")

    # Sideline 1...Rxf5
    b_rxf = n.board().copy()
    nrxf, _ = add_san_move(n, b_rxf, "Rxf5")
    nrxf, _ = add_san_move(nrxf, b_rxf, "Rxh6+!")
    b_kxh = b_rxf.copy()
    nkxh, _ = add_san_move(nrxf, b_kxh, "Kxh6")
    add_san_move(nkxh, b_kxh, "Qg6#", "Checkmate!")
    nrxf, _ = add_san_move(nrxf, b_rxf, "gxh6")
    add_san_move(nrxf, b_rxf, "Qg8#", "Checkmate!")

    # Mainline continuation
    n, _ = add_san_move(n_exf5, b, "Rxg7+")
    n, _ = add_san_move(n, b, "Kxg7")
    n, _ = add_san_move(n, b, "Rg3+")
    n, _ = add_san_move(n, b, "Rg6")
    n, _ = add_san_move(n, b, "Rxg6+")
    n, _ = add_san_move(n, b, "Kh7")
    add_san_move(n, b, "Qg8#", "1 point. Checkmate!", csl=["Rg8"])
    exercises.append(g10)

    # ----------------------------------------------------
    # Ex 18-11: Forintos vs Tomovic 1957
    # ----------------------------------------------------
    h11 = {
        "Event": "Forced Variations - Exercise 11",
        "Site": "Budapest",
        "Date": "1957.??.??",
        "Round": "18.20",
        "White": "Forintos",
        "Black": "Tomovic",
        "Result": "1-0",
        "FEN": "7k/1p3p2/1p4pp/r3P3/PQ4P1/3B1b1K/1P5P/6q1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 18-11 [**]"
    }
    c11 = (
        "Exercise 18-11 (2 Stars / 2 Points)\n"
        "Position given as a starting diagram.\n\n"
        "White to move and win. Maximum 2 points."
    )
    g11 = create_game(h11, fen=h11["FEN"], comment=c11, csl=["Gf8", "Gf7"], cal=["b4f8", "f8f7"])
    b = g11.board()

    n, _ = add_san_move(g11, b, "Qf8+", "Forcing check.", cal=["b4f8"])
    n_kh7, _ = add_san_move(n, b, "Kh7")

    # Move 2 White Mainline: 2.Qxf7+!
    n_qxf7, _ = add_san_move(n_kh7, b, "Qxf7+", "1 point. Eliminating the f7-pawn with check.", cal=["f8f7"])

    # Sideline 2.Bxg6+?
    b_bxg = n_kh7.board().copy()
    nbxg, _ = add_san_move(n_kh7, b_bxg, "Bxg6+?")
    add_san_move(nbxg, b_bxg, "fxg6", "Draw.")

    # Mainline continuation
    n, _ = add_san_move(n_qxf7, b, "Kh8")
    n, _ = add_san_move(n, b, "Qf8+")
    n, _ = add_san_move(n, b, "Kh7")
    n, _ = add_san_move(n, b, "Bxg6+")
    n, _ = add_san_move(n, b, "Kxg6")
    add_san_move(n, b, "Qg8#", "1 point. Checkmate!", csl=["Rg8"])
    exercises.append(g11)

    # ----------------------------------------------------
    # Ex 18-12: Suetin Match 1980
    # ----------------------------------------------------
    h12 = {
        "Event": "Forced Variations - Exercise 12",
        "Site": "Moscow",
        "Date": "1980.??.??",
        "Round": "18.21",
        "White": "White",
        "Black": "A. Suetin",
        "Result": "1-0",
        "FEN": "1n1r1r1k/4qp1p/p3p1pb/2p1Pn2/2P3NN/2B3P1/P1Q2PBP/4R1K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 18-12 [**]"
    }
    c12 = (
        "Exercise 18-12 (2 Stars / 2 Points)\n"
        "Position given as a starting diagram.\n\n"
        "White to move and win. Maximum 2 points.\n\n"
        "Scoring Guide:\n"
        "Maximum score: 23 points.\n"
        "- 20-23 points: Excellent\n"
        "- 16-19 points: Good\n"
        "- 12-15 points: Pass mark\n"
        "If you scored less than 12 points, review the theory and retry the exercises."
    )
    g12 = create_game(h12, fen=h12["FEN"], comment=c12, csl=["Gf5", "Gh6"], cal=["g4f5", "h4h6"])
    b = g12.board()

    n, _ = add_san_move(g12, b, "Nxf5", "Demolishing Black's central knight.", cal=["g4f5"])
    n, _ = add_san_move(n, b, "gxf5")
    n_nxh6, _ = add_san_move(n, b, "Nxh6", "1 point. Removing the dark-squared bishop.", cal=["h4h6"])

    # Move 2 Black Mainline: 2...Qg5
    n_qg5, _ = add_san_move(n_nxh6, b, "Qg5", "Attacking the knight.")

    # Sideline 2...Kg7
    b_kg7 = n_nxh6.board().copy()
    nkg7, _ = add_san_move(n_nxh6, b_kg7, "Kg7")
    add_san_move(nkg7, b_kg7, "Bd2", "Winning decisive material.")

    # Move 3 White Mainline: 3.Nxf5!
    n_nxf5_3, _ = add_san_move(n_qg5, b, "Nxf5", "1 point. Black resigned.", cal=["h6f5"])

    # Resignation refutation 3...Qxf5
    b_qxf5 = n_nxf5_3.board().copy()
    nqxf, _ = add_san_move(n_nxf5_3, b_qxf5, "Qxf5")
    nqxf, _ = add_san_move(nqxf, b_qxf5, "Qxf5")
    nqxf, _ = add_san_move(nqxf, b_qxf5, "exf5")
    nqxf, _ = add_san_move(nqxf, b_qxf5, "e6+")
    nqxf, _ = add_san_move(nqxf, b_qxf5, "Kg8")
    add_san_move(nqxf, b_qxf5, "e7", "Winning easily.")
    exercises.append(g12)

    return exercises


def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    pgn_mod_dir = os.path.join(base_dir, "PGN Database", "yusupov_fundamentals_1", "modules")
    pgn_root_dir = os.path.join(base_dir, "PGN Database", "yusupov_fundamentals_1")
    ch_dir = os.path.join(base_dir, "chapters", "yusupov_fundamentals_1", "Chapter18_Forced_variations")
    os.makedirs(pgn_mod_dir, exist_ok=True)
    os.makedirs(ch_dir, exist_ok=True)

    print("Building Chapter 18 Theory PGN...")
    theory_games = build_ch18_theory()
    save_pgn_file(theory_games, os.path.join(pgn_mod_dir, "Chapter18_Theory.pgn"))

    print("Building Chapter 18 Book Exercises PGN...")
    book_exercises = build_ch18_book_exercises()
    save_pgn_file(book_exercises, os.path.join(pgn_mod_dir, "Chapter18_Book_Exercises.pgn"))

    print("Processing Chapter 18 Practice Exercises PGN...")
    lic_json = os.path.join(ch_dir, "lichess_exercises.json")
    lichess_games = process_lichess_exercises(
        lic_json,
        chapter_num=18,
        chapter_title="Forced Variations"
    )
    save_pgn_file(lichess_games, os.path.join(pgn_mod_dir, "Chapter18_Lichess_Exercises.pgn"))

    print("Building combined Chapter 18 PGN...")
    all_games = theory_games + book_exercises + lichess_games
    master_pgn = os.path.join(pgn_root_dir, "Chapter18_Forced_variations.pgn")
    ch_pgn = os.path.join(ch_dir, "Chapter18_Forced_variations.pgn")
    save_pgn_file(all_games, master_pgn)
    save_pgn_file(all_games, ch_pgn)

    print(f"Chapter 18 PGN generation complete: {len(all_games)} total games/positions.")


if __name__ == "__main__":
    main()
