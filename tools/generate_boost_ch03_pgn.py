import os
import sys
import chess
import chess.pgn
import json

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
from pgn_utils import create_game, process_lichess_exercises

def build_ch03_pgn():
    ch_dir = "chapters/yusupov_boost_1/Chapter03_Back_rank_combinations"
    out_pgn = os.path.join(ch_dir, "Chapter03_Back_rank_combinations.pgn")
    lic_json = os.path.join(ch_dir, "lichess_exercises.json")
    
    games = []

    # -------------------------------------------------------------
    # 1. THEORY GAMES (6 games)
    # -------------------------------------------------------------
    # Theory 3.01: Tukmakov - Kochiev
    h1 = {
        "Event": "Back rank combinations - Tukmakov vs Kochiev",
        "Site": "Ashkhabad",
        "Date": "1978.??.??",
        "Round": "3.01",
        "White": "V. Tukmakov",
        "Black": "A. Kochiev",
        "Result": "1-0",
        "FEN": "3r2k1/p4ppp/n3q3/8/2Q5/5BP1/P2rPP1P/2R2RK1 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Deflection and the Double Attack"
    }
    c1 = (
        "Position given as a starting diagram.\n\n"
        "Black must remain alert to back-rank vulnerability when open files are contested."
    )
    g1 = create_game(h1, fen=h1["FEN"], comment=c1, csl=["Gc4", "Gd2"], cal=["Wc4e6", "Wf3d5"])
    # 1... Rxa2?
    n1_main = g1.add_main_variation(chess.Move.from_uci("d2a2"))
    n1_main.comment = "Black does not spot the danger. The correct continuation is to trade queens to eliminate the threat."
    # Sideline: 1... Qxc4
    n1_alt1 = g1.add_variation(chess.Move.from_uci("e6c4"))
    n1_alt1.comment = "Trading queens reduces White's initiative."
    n1_alt2 = n1_alt1.add_main_variation(chess.Move.from_uci("c1c4"))
    n1_alt3 = n1_alt2.add_main_variation(chess.Move.from_uci("d2a2"))
    n1_alt4 = n1_alt3.add_main_variation(chess.Move.from_uci("f1b1"))
    n1_alt5 = n1_alt4.add_main_variation(chess.Move.from_uci("a2a5"))
    n1_alt5.comment = "White has only a slight positional advantage."
    # Main continue: 2. Bd5!
    n2_main = n1_main.add_main_variation(chess.Move.from_uci("f3d5"))
    n2_main.nags.add(chess.pgn.NAG_GOOD_MOVE)
    n2_main.comment = (
        "A decisive double attack combined with deflection. The bishop attacks both the queen on e6 "
        "and the rook on a2, while exploiting Black's weak back rank. Black cannot take the bishop because "
        "the queen must guard the back rank against mate. Black resigns."
    )
    games.append(g1)

    # Theory 3.02: Sliwa - Stoltz
    h2 = {
        "Event": "Back rank combinations - Sliwa vs Stoltz",
        "Site": "Bucharest",
        "Date": "1953.??.??",
        "Round": "3.02",
        "White": "B. Sliwa",
        "Black": "G. Stoltz",
        "Result": "1-0",
        "FEN": "6k1/1p3ppp/1PbNp3/3rP1q1/2Q5/8/5PPP/1R4K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Combination Involving Promotion"
    }
    c2 = (
        "Position given as a starting diagram.\n\n"
        "In this position there is firstly a typical combination involving promotion, coupled with back-rank threats."
    )
    g2 = create_game(h2, fen=h2["FEN"], comment=c2, csl=["Gc6", "Gb7"], cal=["Wc4c6", "Wb6b7"])
    # 1. Qxc6! bxc6 2. b7 Qd8 3. b8=Q Rd1+ 4. Rxd1 Qxb8 5. Nb7!
    n = g2.add_main_variation(chess.Move.from_uci("c4c6"))
    n.nags.add(chess.pgn.NAG_GOOD_MOVE)
    n.comment = "White sacrifices the queen to force the passed pawn through."
    n = n.add_main_variation(chess.Move.from_uci("b7c6"))
    n = n.add_main_variation(chess.Move.from_uci("b6b7"))
    n = n.add_main_variation(chess.Move.from_uci("g5d8"))
    n = n.add_main_variation(chess.Move.from_uci("b7b8q"))
    n.comment = "White queens the pawn. Black now counters with a deflection."
    n = n.add_main_variation(chess.Move.from_uci("d5d1"))
    n = n.add_main_variation(chess.Move.from_uci("b1d1"))
    n = n.add_main_variation(chess.Move.from_uci("d8b8"))
    n_nb7 = n.add_main_variation(chess.Move.from_uci("d6b7"))
    n_nb7.nags.add(chess.pgn.NAG_GOOD_MOVE)
    n_nb7.comment = "White counter-deflects! Black resigns."
    # Sideline: 5... Qxb7 6. Rd8#
    n_alt = n_nb7.add_variation(chess.Move.from_uci("b8b7"))
    n_alt.comment = "If Black takes the knight."
    n_alt2 = n_alt.add_main_variation(chess.Move.from_uci("d1d8"))
    n_alt2.comment = "Checkmate on the back rank."
    games.append(g2)

    # Theory 3.03: Typical Mating Combination
    h3 = {
        "Event": "Back rank combinations - Typical Mating Combination",
        "Site": "Casual",
        "Date": "1980.??.??",
        "Round": "3.03",
        "White": "White",
        "Black": "Black",
        "Result": "0-1",
        "FEN": "5bk1/1B3p1p/Q4qp1/8/2P5/8/1r3PPP/5RK1 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Sacrifice on f2 and Mating Net"
    }
    c3 = (
        "Position given as a starting diagram.\n\n"
        "A classic mating combination exploiting White's back rank weakness by deflecting the guarding rook."
    )
    g3 = create_game(h3, fen=h3["FEN"], comment=c3, csl=["Gf2", "Gg1"], cal=["Bb2b1", "Bf8c5"])
    # 1... Qxf2+! 2. Rxf2 Rb1+ 3. Rf1 Bc5+ 4. Kh1 Rxf1#
    n = g3.add_main_variation(chess.Move.from_uci("f6f2"))
    n.nags.add(chess.pgn.NAG_GOOD_MOVE)
    n.comment = "Sacrificing the queen to force the white rook off the first rank."
    n = n.add_main_variation(chess.Move.from_uci("f1f2"))
    n = n.add_main_variation(chess.Move.from_uci("b2b1"))
    n = n.add_main_variation(chess.Move.from_uci("f2f1"))
    n = n.add_main_variation(chess.Move.from_uci("f8c5"))
    n = n.add_main_variation(chess.Move.from_uci("g1h1"))
    n = n.add_main_variation(chess.Move.from_uci("b1f1"))
    n.comment = "Checkmate! The king has no escape square."
    games.append(g3)

    # Theory 3.04: Alekhine - Popp
    h4 = {
        "Event": "Back rank combinations - Alekhine vs Popp",
        "Site": "Trinidad",
        "Date": "1939.??.??",
        "Round": "3.04",
        "White": "A. Alekhine",
        "Black": "J.G. Popp",
        "Result": "1-0",
        "FEN": "3r3k/3P1ppp/p3q3/1pR1P3/2p5/Q5PP/P4P1K/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "A Far-Advanced Passed Pawn"
    }
    c4 = (
        "Position given as a starting diagram.\n\n"
        "A far-advanced passed pawn plays a decisive role in back rank combinations by controlling "
        "vital escape squares and restricting the defending rook."
    )
    g4 = create_game(h4, fen=h4["FEN"], comment=c4, csl=["Gd7", "Gc8"], cal=["Wc5c8", "Wa3e7"])
    # 1. Rc8!
    n_main = g4.add_main_variation(chess.Move.from_uci("c5c8"))
    n_main.nags.add(chess.pgn.NAG_GOOD_MOVE)
    n_main.comment = "Pinning the defending rook to the back rank."
    # Sideline 1. Rc7?
    n_alt1 = g4.add_variation(chess.Move.from_uci("c5c7"))
    n_alt1.comment = "Not so good as it allows Black to create counterplay."
    n_alt2 = n_alt1.add_main_variation(chess.Move.from_uci("e6b6"))
    n_alt2.comment = "Black attacks both the rook and the f2-pawn with defensive counter-chances."
    # Main continue:
    n_rxc8 = n_main.add_main_variation(chess.Move.from_uci("d8c8"))
    n_qe7 = n_rxc8.add_main_variation(chess.Move.from_uci("a3e7"))
    n_qe7.nags.add(chess.pgn.NAG_GOOD_MOVE)
    n_qe7.comment = (
        "A stunning interference and deflection sacrifice. Black cannot capture the queen without allowing "
        "an immediate back-rank mate. Black resigns."
    )
    # Sidelines off 2. Qe7!:
    # Sideline 1: 2... Qxe7 3. dxc8=Q+ Qf8 4. Qxf8#
    n_alt_q1 = n_qe7.add_variation(chess.Move.from_uci("e6e7"))
    n_alt_q1.comment = "If Black takes the queen."
    n_alt_q2 = n_alt_q1.add_main_variation(chess.Move.from_uci("d7c8q"))
    n_alt_q3 = n_alt_q2.add_main_variation(chess.Move.from_uci("e7f8"))
    n_alt_q4 = n_alt_q3.add_main_variation(chess.Move.from_uci("c8f8"))
    n_alt_q4.comment = "Back rank checkmate."
    # Sideline 2: 2... Rg8 3. Qxe6 fxe6 4. d8=Q
    n_alt_r1 = n_qe7.add_variation(chess.Move.from_uci("c8g8"))
    n_alt_r1.comment = "If Black moves the rook."
    n_alt_r2 = n_alt_r1.add_main_variation(chess.Move.from_uci("e7e6"))
    n_alt_r3 = n_alt_r2.add_main_variation(chess.Move.from_uci("f7e6"))
    n_alt_r4 = n_alt_r3.add_main_variation(chess.Move.from_uci("d7d8q"))
    n_alt_r4.comment = "White promotes to a queen with an easily winning position."
    games.append(g4)

    # Theory 3.05: Minic - Honfi
    h5 = {
        "Event": "Back rank combinations - Minic vs Honfi",
        "Site": "Vrnjacka Banja",
        "Date": "1966.??.??",
        "Round": "3.05",
        "White": "D. Minic",
        "Black": "K. Honfi",
        "Result": "1-0",
        "FEN": "r2r2k1/2q2ppp/8/pp1RP3/8/1pP1Q3/1P3PPP/3R2K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Queen Sacrifice to Deflect Back-Rank Defender"
    }
    c5 = (
        "Position given as a starting diagram.\n\n"
        "In order to deflect the enemy major pieces from the defence of the back rank, White is prepared to sacrifice the queen."
    )
    g5 = create_game(h5, fen=h5["FEN"], comment=c5, csl=["Gd8", "Ga7"], cal=["We3a7"])
    # 1. Qa7!!
    n_qa7 = g5.add_main_variation(chess.Move.from_uci("e3a7"))
    n_qa7.nags.add(chess.pgn.NAG_BRILLIANT_MOVE)
    n_qa7.comment = "A sensational queen deflection sacrifice leaving Black helpless against back-rank mate. Black resigns."
    # Sideline 1: 1... Qxa7 2. Rxd8+ Rxd8 3. Rxd8#
    n_alt_a1 = n_qa7.add_variation(chess.Move.from_uci("c7a7"))
    n_alt_a1.comment = "If the queen captures."
    n_alt_a2 = n_alt_a1.add_main_variation(chess.Move.from_uci("d5d8"))
    n_alt_a3 = n_alt_a2.add_main_variation(chess.Move.from_uci("a8d8"))
    n_alt_a4 = n_alt_a3.add_main_variation(chess.Move.from_uci("d1d8"))
    n_alt_a4.comment = "Checkmate on the back rank."
    # Sideline 2: 1... Rxa7 2. Rxd8+ Qxd8 3. Rxd8#
    n_alt_b1 = n_qa7.add_variation(chess.Move.from_uci("a8a7"))
    n_alt_b1.comment = "If the rook captures."
    n_alt_b2 = n_alt_b1.add_main_variation(chess.Move.from_uci("d5d8"))
    n_alt_b3 = n_alt_b2.add_main_variation(chess.Move.from_uci("c7d8"))
    n_alt_b4 = n_alt_b3.add_main_variation(chess.Move.from_uci("d1d8"))
    n_alt_b4.comment = "Checkmate on the back rank."
    games.append(g5)

    # Theory 3.06: Mikenas - Bronstein
    h6 = {
        "Event": "Back rank combinations - Mikenas vs Bronstein",
        "Site": "Tallinn",
        "Date": "1965.??.??",
        "Round": "3.06",
        "White": "V. Mikenas",
        "Black": "D. Bronstein",
        "Result": "0-1",
        "FEN": "r3r1k1/1p1b1pp1/1p5p/3Pq3/1R6/P2Q1B2/1P4PP/R6K b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Deflection Like a Bolt from the Blue"
    }
    c6 = (
        "Position given as a starting diagram.\n\n"
        "Black exploits the overloaded white pieces guarding the back rank with a startling tactical strike."
    )
    g6 = create_game(h6, fen=h6["FEN"], comment=c6, csl=["Gh1", "Ga3"], cal=["Be5e1", "Ba8a3"])
    # 1... Rxa3!!
    n_main = g6.add_main_variation(chess.Move.from_uci("a8a3"))
    n_main.nags.add(chess.pgn.NAG_BRILLIANT_MOVE)
    n_main.comment = "White resigned immediately. Black attacks the white queen and threatens mate on the first rank."
    # Sideline 2. bxa3
    n_alt1 = n_main.add_variation(chess.Move.from_uci("b2a3"))
    n_alt1.comment = "If White accepts the rook sacrifice."
    n_alt2 = n_alt1.add_main_variation(chess.Move.from_uci("e5e1"))
    n_alt3 = n_alt2.add_main_variation(chess.Move.from_uci("d3f1"))
    n_alt4 = n_alt3.add_main_variation(chess.Move.from_uci("e1a1"))
    n_alt4.comment = "Winning White's heavy pieces."
    # Sideline 2. Qxa3
    n_q1 = n_main.add_variation(chess.Move.from_uci("d3a3"))
    n_q1.comment = "If White captures with the queen."
    n_q2 = n_q1.add_main_variation(chess.Move.from_uci("e5e1"))
    n_q3 = n_q2.add_main_variation(chess.Move.from_uci("a1e1"))
    n_q4 = n_q3.add_main_variation(chess.Move.from_uci("e8e1"))
    n_q4.comment = "Checkmate on the back rank."
    games.append(g6)

    # -------------------------------------------------------------
    # 2. BOOK EXERCISES (12 games)
    # -------------------------------------------------------------
    # Ex 3-1: Jansa - Jongsma
    he1 = {
        "Event": "Back rank combinations - Exercise 01",
        "Site": "Budva",
        "Date": "1963.??.??",
        "Round": "3.07",
        "White": "V. Jansa",
        "Black": "Jongsma",
        "Result": "1-0",
        "FEN": "r2r2k1/5ppp/p5q1/4Q1b1/R1B5/8/1P3PPP/4R1K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 3-1 (*)"
    }
    ce1 = "Position given as a starting diagram.\n\nWhite to move.\nExercise 3-1 (*)"
    ge1 = create_game(he1, fen=he1["FEN"], comment=ce1, csl=["Ga6", "Gg5"], cal=["Wa4a6"])
    # 1. Rxa6! (1 point) 1... Qxa6 2. Bxa6
    ne = ge1.add_main_variation(chess.Move.from_uci("a4a6"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "Deflecting Black's queen or rook (1 point)."
    # Sideline 1... Rxa6 (a8a6!)
    ne_alt = ne.add_variation(chess.Move.from_uci("a8a6"))
    ne_alt.comment = "If Black takes with the rook."
    ne_alt2 = ne_alt.add_main_variation(chess.Move.from_uci("e5e8"))
    ne_alt3 = ne_alt2.add_main_variation(chess.Move.from_uci("d8e8"))
    ne_alt4 = ne_alt3.add_main_variation(chess.Move.from_uci("e1e8"))
    ne_alt4.comment = "Back rank checkmate."
    # Main:
    ne = ne.add_main_variation(chess.Move.from_uci("g6a6"))
    ne = ne.add_main_variation(chess.Move.from_uci("c4a6"))
    ne.comment = "White wins the queen."
    games.append(ge1)

    # Ex 3-2: N.N. - N.N.
    he2 = {
        "Event": "Back rank combinations - Exercise 02",
        "Site": "Casual",
        "Date": "1960.??.??",
        "Round": "3.08",
        "White": "White",
        "Black": "Black",
        "Result": "0-1",
        "FEN": "5rk1/5ppp/8/8/8/4PQ2/r1q2PPP/RR4K1 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 3-2 (*)"
    }
    ce2 = "Position given as a starting diagram.\n\nBlack to move.\nExercise 3-2 (*)"
    ge2 = create_game(he2, fen=he2["FEN"], comment=ce2, csl=["Gb1", "Gf2"], cal=["Bc2b2"])
    # 1... Qb2! (1 point) 2. Qd1 Qxf2+ 3. Kh1 Qxg2#
    ne = ge2.add_main_variation(chess.Move.from_uci("c2b2"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "Exploiting the overloaded white rooks (1 point). Black threatens the queen and back-rank mate."
    # Sideline: 2. Rxb2 Rxa1+ 3. Qd1 Rxd1#
    ne_alt = ne.add_variation(chess.Move.from_uci("b1b2"))
    ne_alt.comment = "If White captures the queen."
    ne_alt2 = ne_alt.add_main_variation(chess.Move.from_uci("a2a1"))
    ne_alt3 = ne_alt2.add_main_variation(chess.Move.from_uci("f3d1"))
    ne_alt4 = ne_alt3.add_main_variation(chess.Move.from_uci("a1d1"))
    ne_alt4.comment = "Checkmate on the back rank."
    # Main continue:
    ne = ne.add_main_variation(chess.Move.from_uci("f3d1"))
    ne = ne.add_main_variation(chess.Move.from_uci("b2f2"))
    ne = ne.add_main_variation(chess.Move.from_uci("g1h1"))
    ne = ne.add_main_variation(chess.Move.from_uci("f2g2"))
    ne.comment = "Checkmate!"
    games.append(ge2)

    # Ex 3-3: Novichkov - Luzganov
    he3 = {
        "Event": "Back rank combinations - Exercise 03",
        "Site": "Casual",
        "Date": "1963.??.??",
        "Round": "3.09",
        "White": "Novichkov",
        "Black": "Luzganov",
        "Result": "0-1",
        "FEN": "2q3k1/p4p1p/4p1p1/4N3/1Q1PR3/8/2r2PPP/6K1 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 3-3 (*)"
    }
    ce3 = "Position given as a starting diagram.\n\nBlack to move.\nExercise 3-3 (*)"
    ge3 = create_game(he3, fen=he3["FEN"], comment=ce3, csl=["Ge4", "Gg1"], cal=["Bc8b7"])
    # 1... Qb7! (1 point) 2. Qe1 Qxe4
    ne = ge3.add_main_variation(chess.Move.from_uci("c8b7"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "Double attack and deflection (1 point). White resigned at once."
    # Sideline 1... Rc1+?
    ne_alt = ge3.add_variation(chess.Move.from_uci("c2c1"))
    ne_alt.nags.add(chess.pgn.NAG_MISTAKE)
    ne_alt.comment = "A mistake because White parries the back-rank threat."
    ne_alt2 = ne_alt.add_main_variation(chess.Move.from_uci("e4e1"))
    ne_alt3 = ne_alt2.add_main_variation(chess.Move.from_uci("c8b7"))
    ne_alt4 = ne_alt3.add_main_variation(chess.Move.from_uci("b4d2"))
    ne_alt4.comment = "White defends successfully."
    # Main continue:
    ne = ne.add_main_variation(chess.Move.from_uci("b4e1"))
    ne = ne.add_main_variation(chess.Move.from_uci("b7e4"))
    ne.comment = "White cannot recapture as it allows an immediate back-rank mate."
    games.append(ge3)

    # Ex 3-4: Engelgard - Schulze
    he4 = {
        "Event": "Back rank combinations - Exercise 04",
        "Site": "Casual",
        "Date": "1958.??.??",
        "Round": "3.10",
        "White": "Engelgard",
        "Black": "Schulze",
        "Result": "0-1",
        "FEN": "2r2r2/pp3qk1/6p1/3PP1Bp/4R3/4Q3/PP4PP/7K b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 3-4 (*)"
    }
    ce4 = "Position given as a starting diagram.\n\nBlack to move.\nExercise 3-4 (*)"
    ge4 = create_game(he4, fen=he4["FEN"], comment=ce4, csl=["Gh1", "Gf1"], cal=["Bc8c1"])
    # 1... Rc1+! 2. Qe1 Qf1+ 3. Qxf1 Rcxf1#
    ne = ge4.add_main_variation(chess.Move.from_uci("c8c1"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "Deflection sacrifice (1 point). The premature queen check gives White time to defend."
    # Sideline 1... Qf1+?
    ne_alt = ge4.add_variation(chess.Move.from_uci("f7f1"))
    ne_alt.nags.add(chess.pgn.NAG_MISTAKE)
    ne_alt.comment = "Premature check allowing White to interpose."
    ne_alt2 = ne_alt.add_main_variation(chess.Move.from_uci("e3g1"))
    ne_alt2.comment = "White stands better."
    # Main continue:
    ne = ne.add_main_variation(chess.Move.from_uci("e3e1"))
    ne = ne.add_main_variation(chess.Move.from_uci("f7f1"))
    ne = ne.add_main_variation(chess.Move.from_uci("e1f1"))
    ne = ne.add_main_variation(chess.Move.from_uci("f8f1"))
    ne.comment = "Checkmate!"
    games.append(ge4)

    # Ex 3-5: N.N. - K. Richter
    he5 = {
        "Event": "Back rank combinations - Exercise 05",
        "Site": "Casual",
        "Date": "1957.??.??",
        "Round": "3.11",
        "White": "White",
        "Black": "K. Richter",
        "Result": "0-1",
        "FEN": "3rRr1k/pp4pp/2p1Q3/8/P7/2P5/1P3qPP/4R2K b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 3-5 (**)"
    }
    ce5 = "Position given as a starting diagram.\n\nBlack to move.\nExercise 3-5 (**)"
    ge5 = create_game(he5, fen=he5["FEN"], comment=ce5, csl=["Ge8", "Gh8"], cal=["Bd8e8"])
    # 1... Rdxe8! (1 point) 2. Qxe8 h6! (1 point) 3. Qxf8+ Qxf8
    ne = ge5.add_main_variation(chess.Move.from_uci("d8e8"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "Eliminating the first back-rank pin (1 point; the queen check on e1 receives only 1 consolation point)."
    # Sideline 1... Qxe1+
    ne_alt = ge5.add_variation(chess.Move.from_uci("f2e1"))
    ne_alt.comment = "One consolation point; not as strong as the main continuation."
    ne_alt2 = ne_alt.add_main_variation(chess.Move.from_uci("e6e1"))
    ne_alt3 = ne_alt2.add_main_variation(chess.Move.from_uci("f8e8"))
    ne_alt3.comment = "Black has only an edge."
    # Main continue:
    ne = ne.add_main_variation(chess.Move.from_uci("e6e8"))
    ne_h6 = ne.add_main_variation(chess.Move.from_uci("h7h6"))
    ne_h6.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne_h6.comment = "Creating a crucial bolt-hole while retaining decisive back-rank pressure (another 1 point)."
    # Sideline: 3. h3 Rxe8 4. Rxe8+ Kh7
    ne_h3 = ne_h6.add_variation(chess.Move.from_uci("h2h3"))
    ne_h3.comment = "If White opens an escape square."
    ne_h3_2 = ne_h3.add_main_variation(chess.Move.from_uci("f8e8"))
    ne_h3_3 = ne_h3_2.add_main_variation(chess.Move.from_uci("e1e8"))
    ne_h3_4 = ne_h3_3.add_main_variation(chess.Move.from_uci("h8h7"))
    ne_h3_4.comment = "Black has a completely winning position."
    # Main continue:
    ne = ne_h6.add_main_variation(chess.Move.from_uci("e8f8"))
    ne = ne.add_main_variation(chess.Move.from_uci("f2f8"))
    ne.comment = "Black wins the queen."
    games.append(ge5)

    # Ex 3-6: Frydman - Regedzinski
    he6 = {
        "Event": "Back rank combinations - Exercise 06",
        "Site": "Lodz",
        "Date": "1938.??.??",
        "Round": "3.12",
        "White": "P. Frydman",
        "Black": "T. Regedzinski",
        "Result": "1-0",
        "FEN": "5r1k/4R1pp/2rQ4/5pq1/8/4PP2/6PP/3R2K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 3-6 (*)"
    }
    ce6 = "Position given as a starting diagram.\n\nWhite to move.\nExercise 3-6 (*)"
    ge6 = create_game(he6, fen=he6["FEN"], comment=ce6, csl=["Gf8", "Gc6"], cal=["We7f7"])
    # Sideline off root: 1. Qxc6 Qxe7
    ne_root_alt = ge6.add_variation(chess.Move.from_uci("d6c6"))
    ne_root_alt.comment = "Premature capture allowing Black to equalize."
    ne_root_alt2 = ne_root_alt.add_main_variation(chess.Move.from_uci("g5e7"))
    ne_root_alt2.comment = "Black remains active."
    # 1. Rf7! (1 point) 1... Rg8 2. Qxc6
    ne = ge6.add_main_variation(chess.Move.from_uci("e7f7"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "Interference and double attack against the rooks (1 point)."
    # Sideline 1... Rxf7
    ne_alt = ne.add_variation(chess.Move.from_uci("f8f7"))
    ne_alt.comment = "If Black captures the rook."
    ne_alt2 = ne_alt.add_main_variation(chess.Move.from_uci("d6d8"))
    ne_alt3 = ne_alt2.add_main_variation(chess.Move.from_uci("g5d8"))
    ne_alt4 = ne_alt3.add_main_variation(chess.Move.from_uci("d1d8"))
    ne_alt5 = ne_alt4.add_main_variation(chess.Move.from_uci("f7f8"))
    ne_alt6 = ne_alt5.add_main_variation(chess.Move.from_uci("d8f8"))
    ne_alt6.comment = "Checkmate!"
    # Main continue:
    ne = ne.add_main_variation(chess.Move.from_uci("f8g8"))
    ne = ne.add_main_variation(chess.Move.from_uci("d6c6"))
    ne.comment = "White wins the rook."
    games.append(ge6)

    # Ex 3-7: Keres - Troeger
    he7 = {
        "Event": "Back rank combinations - Exercise 07",
        "Site": "Hamburg",
        "Date": "1960.??.??",
        "Round": "3.13",
        "White": "P. Keres",
        "Black": "P. Troeger",
        "Result": "1-0",
        "FEN": "k2rr3/ppq3p1/5p2/4p2Q/2n4P/2PR2P1/PPBR1P2/2K5 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 3-7 (**)"
    }
    ce7 = "Position given as a starting diagram.\n\nWhite to move.\nExercise 3-7 (**)"
    ge7 = create_game(he7, fen=he7["FEN"], comment=ce7, csl=["Gd8", "Gc7"], cal=["Wd3d8", "Wh5f7"])
    # Sideline off root: 1. Qf7 (1 consolation point)
    ne_root_alt = ge7.add_variation(chess.Move.from_uci("h5f7"))
    ne_root_alt.comment = "One consolation point; less precise than exchanging rooks first."
    ne_root_alt2 = ne_root_alt.add_main_variation(chess.Move.from_uci("d8c8"))
    ne_root_alt3 = ne_root_alt2.add_main_variation(chess.Move.from_uci("f7c7"))
    ne_root_alt4 = ne_root_alt3.add_main_variation(chess.Move.from_uci("c8c7"))
    ne_root_alt4.comment = "White maintains an endgame advantage."
    # 1. Rxd8+! (1 point) 1... Rxd8 2. Qf7! (1 point) 2... Qc8 3. Qxc4
    ne = ge7.add_main_variation(chess.Move.from_uci("d3d8"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "First removing a back-rank defender (1 point)."
    ne = ne.add_main_variation(chess.Move.from_uci("e8d8"))
    ne = ne.add_main_variation(chess.Move.from_uci("h5f7"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "Decisive deflection of the black queen (another 1 point)."
    # Sideline 2... Qxf7
    ne_alt = ne.add_variation(chess.Move.from_uci("c7f7"))
    ne_alt.comment = "If Black captures the queen."
    ne_alt2 = ne_alt.add_main_variation(chess.Move.from_uci("d2d8"))
    ne_alt2.comment = "Checkmate on the back rank."
    # Main continue:
    ne = ne.add_main_variation(chess.Move.from_uci("c7c8"))
    ne = ne.add_main_variation(chess.Move.from_uci("f7c4"))
    ne.comment = "White wins a piece."
    games.append(ge7)

    # Ex 3-8: Streck - Barash
    he8 = {
        "Event": "Back rank combinations - Exercise 08",
        "Site": "Casual",
        "Date": "1912.??.??",
        "Round": "3.14",
        "White": "Streck",
        "Black": "Barash",
        "Result": "1-0",
        "FEN": "1k6/ppp3qp/3p2p1/4p1B1/2P1p3/1P4Q1/n3r1PP/5R1K w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 3-8 (**)"
    }
    ce8 = "Position given as a starting diagram.\n\nWhite to move.\nExercise 3-8 (**)"
    ge8 = create_game(he8, fen=he8["FEN"], comment=ce8, csl=["Gf8", "Gh6"], cal=["Wg5h6", "Wg3h4"])
    # 1. Bh6! (1 point) 1... Qxh6 2. Qh4! (1 point)
    ne = ge8.add_main_variation(chess.Move.from_uci("g5h6"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "Deflecting the black queen (1 point)."
    # Sideline 1... Qg8
    ne_alt = ne.add_variation(chess.Move.from_uci("g7g8"))
    ne_alt.comment = "More stubborn defence."
    ne_alt2 = ne_alt.add_main_variation(chess.Move.from_uci("f1f8"))
    ne_alt3 = ne_alt2.add_main_variation(chess.Move.from_uci("g8f8"))
    ne_alt4 = ne_alt3.add_main_variation(chess.Move.from_uci("h6f8"))
    ne_alt4.comment = "White wins the queen."
    # Main continue:
    ne = ne.add_main_variation(chess.Move.from_uci("g7h6"))
    ne = ne.add_main_variation(chess.Move.from_uci("g3h4"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "A stunning second deflection! (another 1 point; the queen switch to g5 is equally strong). Black resigns."
    games.append(ge8)

    # Ex 3-9: Malich - Kort
    he9 = {
        "Event": "Back rank combinations - Exercise 09",
        "Site": "Amsterdam",
        "Date": "1971.??.??",
        "Round": "3.15",
        "White": "B. Malich",
        "Black": "J. Kort",
        "Result": "1-0",
        "FEN": "3Rn1k1/1b3ppp/p1p5/4q3/2B1n3/P6P/2Q2PP1/6K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 3-9 (**)"
    }
    ce9 = "Position given as a starting diagram.\n\nWhite to move.\nExercise 3-9 (**)"
    ge9 = create_game(he9, fen=he9["FEN"], comment=ce9, csl=["Ge8", "Gb7"], cal=["Wc2b2"])
    # 1. Qb2! (1 point) 1... Qe7 2. Qxb7! (1 point) 2... Qxd8 3. Qxf7+ Kh8 4. Qg8#
    ne = ge9.add_main_variation(chess.Move.from_uci("c2b2"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "Double attack and deflection (1 point). Black cannot capture the queen without allowing mate."
    # Sideline 1... Qxb2 2. Rxe8#
    ne_q = ne.add_variation(chess.Move.from_uci("e5b2"))
    ne_q.comment = "If Black takes the queen."
    ne_q2 = ne_q.add_main_variation(chess.Move.from_uci("d8e8"))
    ne_q2.comment = "Checkmate on the back rank."
    # Main continue:
    ne = ne.add_main_variation(chess.Move.from_uci("e5e7"))
    ne = ne.add_main_variation(chess.Move.from_uci("b2b7"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "A second deflection sacrifice (another 1 point)."
    ne = ne.add_main_variation(chess.Move.from_uci("e7d8"))
    ne = ne.add_main_variation(chess.Move.from_uci("b7f7"))
    ne = ne.add_main_variation(chess.Move.from_uci("g8h8"))
    ne = ne.add_main_variation(chess.Move.from_uci("f7g8"))
    ne.comment = "Checkmate!"
    games.append(ge9)

    # Ex 3-10: Game 1963
    he10 = {
        "Event": "Back rank combinations - Exercise 10",
        "Site": "Casual",
        "Date": "1963.??.??",
        "Round": "3.16",
        "White": "White",
        "Black": "Black",
        "Result": "1-0",
        "FEN": "1r4k1/p4ppp/5q2/2R5/8/r3P3/3Q1PPP/3R2K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 3-10 (**)"
    }
    ce10 = "Position given as a starting diagram.\n\nWhite to move.\nExercise 3-10 (**)"
    ge10 = create_game(he10, fen=he10["FEN"], comment=ce10, csl=["Gd8", "Gb8"], cal=["Wd2b4"])
    # Sideline off root: 1. Qc1! (2 points)
    ne_root_alt = ge10.add_variation(chess.Move.from_uci("d2c1"))
    ne_root_alt.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne_root_alt.comment = "The queen retreat is equally winning (2 points)."
    ne_root_alt2 = ne_root_alt.add_main_variation(chess.Move.from_uci("f6a6"))
    ne_root_alt3 = ne_root_alt2.add_main_variation(chess.Move.from_uci("c5c6"))
    ne_root_alt3.comment = "White wins decisive material."
    # 1. Qb4! (1 point) 1... Rd8 2. Rcd5! (1 point) 2... Rxd5 3. Qb8+ Rd8 4. Qxd8+ Qxd8 5. Rxd8#
    ne = ge10.add_main_variation(chess.Move.from_uci("d2b4"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "Double attack against both rooks (1 point)."
    # Sideline 1... Rxb4
    ne_alt = ne.add_variation(chess.Move.from_uci("b8b4"))
    ne_alt.comment = "If Black captures the queen."
    ne_alt2 = ne_alt.add_main_variation(chess.Move.from_uci("c5c8"))
    ne_alt3 = ne_alt2.add_main_variation(chess.Move.from_uci("f6d8"))
    ne_alt4 = ne_alt3.add_main_variation(chess.Move.from_uci("d1d8"))
    ne_alt4.comment = "Checkmate!"
    # Main continue:
    ne = ne.add_main_variation(chess.Move.from_uci("b8d8"))
    ne = ne.add_main_variation(chess.Move.from_uci("c5d5"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "Exploiting Black's overloaded rook (another 1 point)."
    ne = ne.add_main_variation(chess.Move.from_uci("d8d5"))
    ne = ne.add_main_variation(chess.Move.from_uci("b4b8"))
    ne = ne.add_main_variation(chess.Move.from_uci("d5d8"))
    ne = ne.add_main_variation(chess.Move.from_uci("b8d8"))
    ne = ne.add_main_variation(chess.Move.from_uci("f6d8"))
    ne = ne.add_main_variation(chess.Move.from_uci("d1d8"))
    ne.comment = "Checkmate!"
    games.append(ge10)

    # Ex 3-11: Ivkov - Eliskases
    he11 = {
        "Event": "Back rank combinations - Exercise 11",
        "Site": "Munich",
        "Date": "1958.??.??",
        "Round": "3.17",
        "White": "B. Ivkov",
        "Black": "E. Eliskases",
        "Result": "1-0",
        "FEN": "3q2k1/1br2ppp/8/1Pp1R3/8/2Q3PB/5P1P/6K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 3-11 (**)"
    }
    ce11 = "Position given as a starting diagram.\n\nWhite to move.\nExercise 3-11 (**)"
    ge11 = create_game(he11, fen=he11["FEN"], comment=ce11, csl=["Gd8", "Ga8"], cal=["Wc3d2", "Wd2a5"])
    # 1. Qd2! (1 point) 1... Qa8 2. Qa5! (1 point) 2... Qb8 3. Qxc7
    ne = ge11.add_main_variation(chess.Move.from_uci("c3d2"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "Deflection along the open d-file (1 point)."
    # Sideline 1... Qf8
    ne_alt = ne.add_variation(chess.Move.from_uci("d8f8"))
    ne_alt.comment = "If Black guards with the queen."
    ne_alt2 = ne_alt.add_main_variation(chess.Move.from_uci("d2e3"))
    ne_alt2.comment = "White penetrates decisively with the rook to follow."
    # Main continue:
    ne = ne.add_main_variation(chess.Move.from_uci("d8a8"))
    ne = ne.add_main_variation(chess.Move.from_uci("d2a5"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "A brilliant second deflection along the 5th rank (another 1 point)."
    ne = ne.add_main_variation(chess.Move.from_uci("a8b8"))
    ne = ne.add_main_variation(chess.Move.from_uci("a5c7"))
    ne.comment = "White wins the rook."
    games.append(ge11)

    # Ex 3-12: Keres - Levenfish
    he12 = {
        "Event": "Back rank combinations - Exercise 12",
        "Site": "Leningrad",
        "Date": "1947.??.??",
        "Round": "3.18",
        "White": "P. Keres",
        "Black": "G. Levenfish",
        "Result": "1-0",
        "FEN": "7k/p2r1ppp/1pQ2bq1/2pB4/2P1P3/2BR2Pb/5P1P/6K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 3-12 (**)"
    }
    ce12 = "Position given as a starting diagram.\n\nWhite to move.\nExercise 3-12 (**)"
    ge12 = create_game(he12, fen=he12["FEN"], comment=ce12, csl=["Gd7", "Ge6"], cal=["Wd5e6"])
    # Sideline off root: 1. Bxf7
    ne_root_alt = ge12.add_variation(chess.Move.from_uci("d5f7"))
    ne_root_alt.comment = "Capturing immediately allows Black to counter-attack."
    ne_root_alt2 = ne_root_alt.add_main_variation(chess.Move.from_uci("g6f7"))
    ne_root_alt3 = ne_root_alt2.add_main_variation(chess.Move.from_uci("d3d7"))
    ne_root_alt4 = ne_root_alt3.add_main_variation(chess.Move.from_uci("f7d7"))
    ne_root_alt5 = ne_root_alt4.add_main_variation(chess.Move.from_uci("c6a8"))
    ne_root_alt6 = ne_root_alt5.add_main_variation(chess.Move.from_uci("d7d8"))
    ne_root_alt6.comment = "Black successfully parries the back-rank threat."
    # 1. Be6! (2 points) 1... h6 2. Bxd7
    ne = ge12.add_main_variation(chess.Move.from_uci("d5e6"))
    ne.nags.add(chess.pgn.NAG_GOOD_MOVE)
    ne.comment = "Decisive deflection and interference (2 points)."
    # Sideline 1... Rxd3
    ne_alt1 = ne.add_variation(chess.Move.from_uci("d7d3"))
    ne_alt1.comment = "If Black captures the rook."
    ne_alt2 = ne_alt1.add_main_variation(chess.Move.from_uci("c6e8"))
    ne_alt2.comment = "Checkmate!"
    # Sideline 1... Bxe6
    ne_b1 = ne.add_variation(chess.Move.from_uci("h3e6"))
    ne_b1.comment = "If Black captures with the bishop."
    ne_b2 = ne_b1.add_main_variation(chess.Move.from_uci("c6c8"))
    ne_b3 = ne_b2.add_main_variation(chess.Move.from_uci("d7d8"))
    ne_b4 = ne_b3.add_main_variation(chess.Move.from_uci("c8d8"))
    ne_b5 = ne_b4.add_main_variation(chess.Move.from_uci("f6d8"))
    ne_b6 = ne_b5.add_main_variation(chess.Move.from_uci("d3d8"))
    ne_b6.comment = "Checkmate!"
    # Main continue:
    ne = ne.add_main_variation(chess.Move.from_uci("h7h6"))
    ne = ne.add_main_variation(chess.Move.from_uci("e6d7"))
    ne.comment = "White wins decisive material."
    games.append(ge12)

    # -------------------------------------------------------------
    # 3. LICHESS PRACTICE EXERCISES (24 games)
    # -------------------------------------------------------------
    lic_games = process_lichess_exercises(lic_json, chapter_num=3, chapter_title="Back rank combinations")
    games.extend(lic_games)

    print(f"Total games synthesized: {len(games)} (Theory: 6, Book Ex: 12, Lichess: {len(lic_games)})")

    with open(out_pgn, "w", encoding="utf-8") as f:
        for idx, g in enumerate(games):
            exporter = chess.pgn.FileExporter(f)
            g.accept(exporter)
            if idx < len(games) - 1:
                f.write("\n\n\n")

    print(f"Wrote master chapter PGN to {out_pgn}")

if __name__ == "__main__":
    build_ch03_pgn()
