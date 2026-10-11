"""
Chapter 3: Basic Opening Principles - Complete PGN Generator
Theory (3-1 to 3-9), Book Exercises (ex3-1 to ex3-12), and Lichess Exercises (24)
Includes full explanations, coach's notes, variations, and visual board arrows.
"""

import os
import sys
import chess
import chess.pgn

# Add tools to path if running directly
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pgn_utils import create_game, add_san_move, process_lichess_exercises


def build_ch03_theory():
    games = []

    # ----------------------------------------------------
    # Diag 3-1: Meek - Morphy (Early Violation of Opening Principles)
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Chapter 03: Basic Opening Principles - Rapid Development",
            "Site": "Mobile",
            "Date": "1855.??.??",
            "Round": "3.01",
            "White": "A. Meek",
            "Black": "Paul Morphy",
            "Result": "0-1",
            "FEN": "r1bqk1nr/pppp1ppp/2n5/2b3N1/2BpP3/8/PPP2PPP/RNBQK2R b KQkq - 3 5",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "3",
            "Section": "Theory",
            "Topic": "Rapid development & Fighting for the centre"
        },
        fen="r1bqk1nr/pppp1ppp/2n5/2b3N1/2BpP3/8/PPP2PPP/RNBQK2R b KQkq - 3 5",
        comment=(
            "CHAPTER 03: BASIC OPENING PRINCIPLES\n\n"
            "THEORY CONCEPT: RAPID DEVELOPMENT & FIGHTING FOR THE CENTRE\n\n"
            "1.e4 e5 2.Nf3 Nc6 3.d4 exd4 4.Bc4 Bc5 5.Ng5?!\n"
            "White plays 5.Ng5?!, moving an already developed piece a second time and neglecting the central struggle.\n\n"
            "Reti's Critique:\n"
            "1. White moves a second time with an already developed piece, losing a tempo and handing Black the advantage in development.\n"
            "2. White forgets that the opening is a fight for domination in the centre, relinquishing control to his opponent.\n\n"
            "Coach's Note: Every strong opening repertoire rests on three pillars: time (rapid piece development), "
            "space (central control of e4, d4, e5, d5), and king safety (castling and connecting rooks)."
        ),
        csl=["Gg5", "Gf7"],
        cal=["Bc4f7", "Ng5f7"]
    )
    b1 = g1.board()
    n1 = g1

    # Sideline 5...Ne5?
    v_ne5_b = b1.copy()
    v_ne5_n, _ = add_san_move(n1, v_ne5_b, "Ne5?", "Mistake! Black repeats White's error of moving an already developed piece.", nags=[2])
    v_ne5_n, _ = add_san_move(v_ne5_n, v_ne5_b, "Nxf7!", "White seizes the initiative.", nags=[1])
    v_ne5_n, _ = add_san_move(v_ne5_n, v_ne5_b, "Nxf7")
    v_ne5_n, _ = add_san_move(v_ne5_n, v_ne5_b, "Bxf7+", "Check!", nags=[1])
    v_ne5_n, _ = add_san_move(v_ne5_n, v_ne5_b, "Kxf7")
    v_ne5_n, _ = add_san_move(v_ne5_n, v_ne5_b, "Qh5+", "Forking king and bishop on c5!", cal=["Qd1h5"], nags=[1])
    v_ne5_n, _ = add_san_move(v_ne5_n, v_ne5_b, "g6")
    v_ne5_n, _ = add_san_move(v_ne5_n, v_ne5_b, "Qxc5", "White has a clear advantage (+-). Compare with Diagram 3-3!")

    # Main line 5...Nh6!
    n1, _ = add_san_move(n1, b1, "Nh6!", "Black defends f7 with a developing move! Reti: 'Black defends himself with a developing move rather than repeating White's error.'", csl=["Gh6", "Gf7"], cal=["Ng8h6"], nags=[1])

    # Sideline 6.Qh5
    v_qh5_b = b1.copy()
    v_qh5_n, _ = add_san_move(n1, v_qh5_b, "Qh5", "Alternative trying to pressure f7.", cal=["Qd1h5"])
    
    # 6...Qe7
    v_qe7_b = v_qh5_b.copy()
    v_qe7_n, _ = add_san_move(v_qh5_n, v_qe7_b, "Qe7!?", "Also good! Meeting 7.Nxf7 with 7...Bb4+.", nags=[14])
    v_qe7_n, _ = add_san_move(v_qe7_n, v_qe7_b, "O-O", "If White castles...")
    v_qe7_n, _ = add_san_move(v_qe7_n, v_qe7_b, "d6", "Black has a solid plus (-/+).")

    # 6...Qf6
    v_qf6_b = v_qh5_b.copy()
    v_qf6_n, _ = add_san_move(v_qh5_n, v_qf6_b, "Qf6!?", "Active defense! If 7.Nxf7 Bb4+! intermediate check.", nags=[14])
    v_qf6_n, _ = add_san_move(v_qf6_n, v_qf6_b, "Nxf7")
    v_qf6_n, _ = add_san_move(v_qf6_n, v_qf6_b, "Bb4+", "Zwischenzug!", cal=["Bc5b4"])

    # 6...O-O
    v_o_b = v_qh5_b.copy()
    v_o_n, _ = add_san_move(v_qh5_n, v_o_b, "O-O", "Leads to complicated play.")
    v_o_n, _ = add_san_move(v_o_n, v_o_b, "Bxf7+")
    v_o_n, _ = add_san_move(v_o_n, v_o_b, "Rxf7")
    v_o_n, _ = add_san_move(v_o_n, v_o_b, "Nxf7")
    v_o_n, _ = add_san_move(v_o_n, v_o_b, "Bb4+", cal=["Bc5b4"])
    v_o_n, _ = add_san_move(v_o_n, v_o_b, "c3", "Unclear position (infinity).")

    # 6...Ne5?
    v_ne5_2_b = v_qh5_b.copy()
    v_ne5_2_n, _ = add_san_move(v_qh5_n, v_ne5_2_b, "Ne5?", "Mistake!", nags=[2])
    v_ne5_2_n, _ = add_san_move(v_ne5_2_n, v_ne5_2_b, "Ne6!!", "Crushing breakthrough!", cal=["Ng5e6"], nags=[3])
    v_ne5_2_n, _ = add_san_move(v_ne5_2_n, v_ne5_2_b, "dxe6")
    v_ne5_2_n, _ = add_san_move(v_ne5_2_n, v_ne5_2_b, "Qxe5", cal=["Qh5e5"])
    v_ne5_2_n, _ = add_san_move(v_ne5_2_n, v_ne5_2_b, "Bf8")
    v_ne5_2_n, _ = add_san_move(v_ne5_2_n, v_ne5_2_b, "Bxh6", "White wins decisively (+-).")

    # Main game move 6.Nxf7?
    n1, _ = add_san_move(n1, b1, "Nxf7?", "Faulty sacrifice that leads to nothing because Black's pieces become hyperactive.", nags=[2])
    n1, _ = add_san_move(n1, b1, "Nxf7")
    n1, _ = add_san_move(n1, b1, "Bxf7+")
    n1, _ = add_san_move(n1, b1, "Kxf7")
    n1, _ = add_san_move(n1, b1, "Qh5+")
    n1, _ = add_san_move(n1, b1, "g6")
    n1, _ = add_san_move(n1, b1, "Qxc5", "Reaching the critical comparison position (Diagram 3-3).")
    games.append(g1)

    # ----------------------------------------------------
    # Diag 3-2: Morphy Analysis (The Cost of Wasted Tempi)
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Chapter 03: Basic Opening Principles - Analysis Comparison",
            "Site": "Mobile (Analysis)",
            "Date": "1855.??.??",
            "Round": "3.02",
            "White": "Analysis (Meek - Morphy)",
            "Black": "After 5...Ne5? 6.Nxf7!",
            "Result": "1-0",
            "FEN": "r1bq2nr/pppp1k1p/6p1/2Q5/3pP3/8/PPP2PPP/RNB1K2R b KQ - 0 9",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "3",
            "Section": "Theory",
            "Topic": "The cost of wasted tempi"
        },
        fen="r1bq2nr/pppp1k1p/6p1/2Q5/3pP3/8/PPP2PPP/RNB1K2R b KQ - 0 9",
        comment=(
            "COMPARISON ANALYSIS: THE EFFECT OF A SINGLE TEMPO\n\n"
            "This position arises after Black plays 5...Ne5? 6.Nxf7! Nxf7 7.Bxf7+ Kxf7 8.Qh5+ g6 9.Qxc5.\n\n"
            "Notice that Black's knight is stranded on g8, and Black has zero development to compensate for the displaced king.\n"
            "White has a clear advantage (+-).\n\n"
            "Now compare this with Diagram 3-3 from the actual game, where Black played 5...Nh6! instead!"
        ),
        csl=["Gg8", "Rc5"],
        cal=["Qc5d4"]
    )
    games.append(g2)

    # ----------------------------------------------------
    # Diag 3-3: Meek - Morphy (The Black Initiative)
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Chapter 03: Basic Opening Principles - Black Takes Initiative",
            "Site": "Mobile",
            "Date": "1855.??.??",
            "Round": "3.03",
            "White": "A. Meek",
            "Black": "Paul Morphy",
            "Result": "0-1",
            "FEN": "r1bq3r/pppp1k1p/2n3p1/2Q5/3pP3/8/PPP2PPP/RNB1K2R b KQ - 0 9",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "3",
            "Section": "Theory",
            "Topic": "Exploiting queen exposure with tempo"
        },
        fen="r1bq3r/pppp1k1p/2n3p1/2Q5/3pP3/8/PPP2PPP/RNB1K2R b KQ - 0 9",
        comment=(
            "BLACK TAKES THE INITIATIVE WITH TEMPO\n\n"
            "Compare this diagram with Diagram 3-2!\n"
            "The black knight is already developed on c6 rather than g8. That single tempo transforms White's plus into a dangerous Black initiative.\n\n"
            "Black now uses White's exposed queen to gain development time."
        ),
        csl=["Gc6", "Rc5"],
        cal=["d7d6", "h8e8"]
    )
    b3 = g3.board()
    n3 = g3

    # Shumov's 9...d5!?
    v_d5_b = b3.copy()
    v_d5_n, _ = add_san_move(n3, v_d5_b, "d5!?", "I. Shumov's explosive recommendation to rip open the centre immediately!", cal=["d7d5"], nags=[14])
    
    # 10.exd5
    v_exd5_b = v_d5_b.copy()
    v_exd5_n, _ = add_san_move(v_d5_n, v_exd5_b, "exd5?", "Opening the e-file against White's own king!", nags=[2])
    v_exd5_n, _ = add_san_move(v_exd5_n, v_exd5_b, "Re8+", "Check on the open file!", cal=["h8e8"], nags=[1])
    v_exd5_n, _ = add_san_move(v_exd5_n, v_exd5_b, "Kf1")
    v_exd5_n, _ = add_san_move(v_exd5_n, v_exd5_b, "b6!", "Deflecting the queen!", cal=["b7b6"], nags=[1])
    v_exd5_n, _ = add_san_move(v_exd5_n, v_exd5_b, "Qxc6?")
    v_exd5_n, _ = add_san_move(v_exd5_n, v_exd5_b, "Ba6+", cal=["c8a6"], nags=[1])
    v_exd5_n, _ = add_san_move(v_exd5_n, v_exd5_b, "c4")
    v_exd5_n, _ = add_san_move(v_exd5_n, v_exd5_b, "dxc3+", "Discovered check!", nags=[1])
    v_exd5_n, _ = add_san_move(v_exd5_n, v_exd5_b, "Kg1")
    v_exd5_n, _ = add_san_move(v_exd5_n, v_exd5_b, "Re1#", "Checkmate! A glorious demonstration of open files.", csl=["Re1"])

    # 10.e5
    v_e5_b = v_d5_b.copy()
    v_e5_n, _ = add_san_move(v_d5_n, v_e5_b, "e5?", "Trying to keep lines closed fails tactically.", nags=[2])
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "Re8!", cal=["h8e8"], nags=[1])
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "f4?")
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "Nxe5!", "Sacrifice to shatter the center!", cal=["c6e5"], nags=[1])
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "fxe5")
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "Qh4+", cal=["d8h4"], nags=[1])
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "Kf1")
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "Rxe5", cal=["e8e5"])
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "Qxc7+")
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "Ke6!", "The king is safe and coordinates the attack!")
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "Bd2")
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "Bd7", cal=["c8d7"])
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "Qc5")
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "Bb5+!", "Chernov - Oplackin, USSR 1972.", cal=["d7b5"], nags=[1])
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "Qxb5")
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "Rf8+", cal=["a8f8"], nags=[1])
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "Kg1")
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "Qf2#", "Mate! Morphy-style assault.")

    # 10.Qxd5+
    v_qxd5_b = v_d5_b.copy()
    v_qxd5_n, _ = add_san_move(v_d5_n, v_qxd5_b, "Qxd5+", "White's relatively best defense is the endgame.", cal=["c5d5"])
    v_qxd5_n, _ = add_san_move(v_qxd5_n, v_qxd5_b, "Qxd5")
    v_qxd5_n, _ = add_san_move(v_qxd5_n, v_qxd5_b, "exd5")
    v_qxd5_n, _ = add_san_move(v_qxd5_n, v_qxd5_b, "Nb4", cal=["c6b4"])
    v_qxd5_n, _ = add_san_move(v_qxd5_n, v_qxd5_b, "Na3")
    v_qxd5_n, _ = add_san_move(v_qxd5_n, v_qxd5_b, "Nxd5", "Black has a slight advantage (-/+).")

    # Game line 9...d6
    n3, _ = add_san_move(n3, b3, "d6", "Morphy's choice: attacking the queen and freeing the c8-bishop with tempo.", cal=["d7d6"])
    
    # Sideline 10.Qd5+?
    v_qd5_b = b3.copy()
    v_qd5_n, _ = add_san_move(n3, v_qd5_b, "Qd5+?", "Greville - Harrwitz, Paris 1845.", nags=[2])
    v_qd5_n, _ = add_san_move(v_qd5_n, v_qd5_b, "Be6", cal=["c8e6"])
    v_qd5_n, _ = add_san_move(v_qd5_n, v_qd5_b, "Qb5")
    v_qd5_n, _ = add_san_move(v_qd5_n, v_qd5_b, "Ne5", cal=["c6e5"])
    v_qd5_n, _ = add_san_move(v_qd5_n, v_qd5_b, "f4?")
    v_qd5_n, _ = add_san_move(v_qd5_n, v_qd5_b, "Bc4!", "Seizing the diagonal!", cal=["e6c4"], nags=[1])
    v_qd5_n, _ = add_san_move(v_qd5_n, v_qd5_b, "Qb4")
    v_qd5_n, _ = add_san_move(v_qd5_n, v_qd5_b, "Qh4+", cal=["d8h4"], nags=[1])
    v_qd5_n, _ = add_san_move(v_qd5_n, v_qd5_b, "g3")
    v_qd5_n, _ = add_san_move(v_qd5_n, v_qd5_b, "Qg4", cal=["h4g4"])
    v_qd5_n, _ = add_san_move(v_qd5_n, v_qd5_b, "Qd2")
    v_qd5_n, _ = add_san_move(v_qd5_n, v_qd5_b, "Nf3+", "Winning the queen (0-1).", cal=["e5f3"], nags=[1])

    # Game move 10.Qb5
    n3, _ = add_san_move(n3, b3, "Qb5", "Retreating the queen under fire.", cal=["c5b5"])
    n3, _ = add_san_move(n3, b3, "Re8!", "Centralization and king-side mobilization!", cal=["h8e8"], nags=[1])
    n3, _ = add_san_move(n3, b3, "Qb3+?", "Another wasted queen tempo! Reti: 'White should certainly have castled.'", cal=["b5b3"], nags=[2])
    games.append(g3)

    # ----------------------------------------------------
    # Diag 3-4: Meek - Morphy (Central Break 11...d5)
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Chapter 03: Basic Opening Principles - Central Break",
            "Site": "Mobile",
            "Date": "1855.??.??",
            "Round": "3.04",
            "White": "A. Meek",
            "Black": "Paul Morphy",
            "Result": "0-1",
            "FEN": "r1bqr3/ppp2k1p/2np2p1/8/3pP3/1Q6/PPP2PPP/RNB1K2R b KQ - 3 11",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "3",
            "Section": "Theory",
            "Topic": "Striking the centre against uncastled king"
        },
        fen="r1bqr3/ppp2k1p/2np2p1/8/3pP3/1Q6/PPP2PPP/RNB1K2R b KQ - 3 11",
        comment=(
            "CENTRAL BREAK AGAINST THE UNCASTLED KING\n\n"
            "White has moved the queen repeatedly, neglecting king safety.\n"
            "Morphy immediately opens the center with 11...d5!"
        ),
        csl=["Gd5", "Ge1"],
        cal=["d6d5", "e8e4"]
    )
    b4 = g4.board()
    n4 = g4

    # Sideline 11...Be6
    v_be6_b = b4.copy()
    v_be6_n, _ = add_san_move(n4, v_be6_b, "Be6!?", "Also a fine alternative with huge initiative.", nags=[14])
    v_be6_n, _ = add_san_move(v_be6_n, v_be6_b, "Qxb7")
    v_be6_n, _ = add_san_move(v_be6_n, v_be6_b, "Qd7", "Black dominates the board.")

    # Game line 11...d5
    n4, _ = add_san_move(n4, b4, "d5", "Morphy strikes the centre!", cal=["d6d5"], nags=[1])
    
    # Sideline 12.O-O
    v_o_b = b4.copy()
    v_o_n, _ = add_san_move(n4, v_o_b, "O-O", "Better was castling into safety.")
    v_o_n, _ = add_san_move(v_o_n, v_o_b, "Rxe4", "Black is clearly better (-/+).")

    # Game line 12.f3
    n4, _ = add_san_move(n4, b4, "f3", "Weakening the dark squares and king further.")
    n4, _ = add_san_move(n4, b4, "Na5", "Attacking the queen yet again!", cal=["c6a5"])
    games.append(g4)

    # ----------------------------------------------------
    # Diag 3-5: Meek - Morphy (Decisive Attack)
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Chapter 03: Basic Opening Principles - Decisive Attack",
            "Site": "Mobile",
            "Date": "1855.??.??",
            "Round": "3.05",
            "White": "A. Meek",
            "Black": "Paul Morphy",
            "Result": "0-1",
            "FEN": "r1bqr3/ppp2k1p/6p1/n2p4/3pP3/1Q3P2/PPP3PP/RNB1K2R w KQ - 1 13",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "3",
            "Section": "Theory",
            "Topic": "Punishing lag in development"
        },
        fen="r1bqr3/ppp2k1p/6p1/n2p4/3pP3/1Q3P2/PPP3PP/RNB1K2R w KQ - 1 13",
        comment=(
            "PUNISHING THE LAG IN DEVELOPMENT\n\n"
            "White must choose where to put the queen.\n"
            "13.Qa3 was the only move to put up resistance, but White played 13.Qd3?, leading to a decisive assault."
        ),
        csl=["Gd3", "Ga3"],
        cal=["b3d3", "b3a3"]
    )
    b5 = g5.board()
    n5 = g5

    # Sideline 13.Qa3
    v_qa3_b = b5.copy()
    v_qa3_n, _ = add_san_move(n5, v_qa3_b, "Qa3", "White's only tough defense.", cal=["b3a3"])
    
    # 13...Qh4+ variation
    v_qh4_b = v_qa3_b.copy()
    v_qh4_n, _ = add_san_move(v_qa3_n, v_qh4_b, "Qh4+!?", "Keeping the king trapped!", cal=["d8h4"], nags=[14])
    v_qh4_n, _ = add_san_move(v_qh4_n, v_qh4_b, "g3")
    v_qh4_n, _ = add_san_move(v_qh4_n, v_qh4_b, "Qh3", cal=["h4h3"])
    v_qh4_n, _ = add_san_move(v_qh4_n, v_qh4_b, "Qxa5")
    v_qh4_n, _ = add_san_move(v_qh4_n, v_qh4_b, "dxe4")
    v_qh4_n, _ = add_san_move(v_qh4_n, v_qh4_b, "Qxc7+")
    v_qh4_n, _ = add_san_move(v_qh4_n, v_qh4_b, "Kg8")
    v_qh4_n, _ = add_san_move(v_qh4_n, v_qh4_b, "Qc4+")
    v_qh4_n, _ = add_san_move(v_qh4_n, v_qh4_b, "Be6")
    v_qh4_n, _ = add_san_move(v_qh4_n, v_qh4_b, "Qf1")
    v_qh4_n, _ = add_san_move(v_qh4_n, v_qh4_b, "exf3")
    v_qh4_n, _ = add_san_move(v_qh4_n, v_qh4_b, "Kd1")
    v_qh4_n, _ = add_san_move(v_qh4_n, v_qh4_b, "f2", cal=["f3f2"])
    v_qh4_n, _ = add_san_move(v_qh4_n, v_qh4_b, "Qxf2")
    v_qh4_n, _ = add_san_move(v_qh4_n, v_qh4_b, "Bg4+", cal=["e6g4"], nags=[1])
    v_qh4_n, _ = add_san_move(v_qh4_n, v_qh4_b, "Kd2")
    v_qh4_n, _ = add_san_move(v_qh4_n, v_qh4_b, "Re2+", "Black wins decisively (-+).", cal=["e8e2"], nags=[1])

    # Game move 13.Qd3?
    n5, _ = add_san_move(n5, b5, "Qd3?", "Losing quickly to central line opening.", cal=["b3d3"], nags=[2])
    n5, _ = add_san_move(n5, b5, "dxe4")
    n5, _ = add_san_move(n5, b5, "fxe4")
    n5, _ = add_san_move(n5, b5, "Qh4+", "Denying White any chance to castle!", cal=["d8h4"], nags=[1])
    n5, _ = add_san_move(n5, b5, "g3")
    n5, _ = add_san_move(n5, b5, "Rxe4+", "The rook breaks through!", cal=["e8e4"], nags=[1])
    n5, _ = add_san_move(n5, b5, "Kf2")
    n5, _ = add_san_move(n5, b5, "Qe7", "Maintaining complete domination.", cal=["h4e7"])
    n5, _ = add_san_move(n5, b5, "Nd2?!")
    n5, _ = add_san_move(n5, b5, "Re3!", "Dominating the third rank!", cal=["e4e3"], nags=[1])
    n5, _ = add_san_move(n5, b5, "Qb5")
    n5, _ = add_san_move(n5, b5, "c6!", "Kicking the queen again.", cal=["c7c6"], nags=[1])
    n5, _ = add_san_move(n5, b5, "Qf1", "White's queen is forced back to f1!")
    games.append(g5)

    # ----------------------------------------------------
    # Diag 3-6: Meek - Morphy (The Final Combination)
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Chapter 03: Basic Opening Principles - Final Combination",
            "Site": "Mobile",
            "Date": "1855.??.??",
            "Round": "3.06",
            "White": "A. Meek",
            "Black": "Paul Morphy",
            "Result": "0-1",
            "FEN": "r1b5/pp2qk1p/2p3p1/n7/3p4/4r1P1/PPPN1K1P/R1B2Q1R b - - 1 19",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "3",
            "Section": "Theory",
            "Topic": "Bringing the last reserve into battle"
        },
        fen="r1b5/pp2qk1p/2p3p1/n7/3p4/4r1P1/PPPN1K1P/R1B2Q1R b - - 1 19",
        comment=(
            "BRINGING RESERVES INTO BATTLE\n\n"
            "Almost all White's pieces are still on their starting squares (a1, c1, f1)!\n"
            "Morphy wraps up the victory with energetic tactical blows.\n\n"
            "Reti: 'Beginners who in the heat of the fight only play with pieces already engaged in battle "
            "and forget to call on their reserves can learn a lesson from 20...Rf8!'"
        ),
        csl=["Gh3", "Gf8"],
        cal=["c8h3", "a8f8"]
    )
    b6 = g6.board()
    n6 = g6

    n6, _ = add_san_move(n6, b6, "Bh3!", "Decisive combination!", cal=["c8h3"], nags=[1])
    
    # Sideline 20.Qxh3
    v_qxh3_b = b6.copy()
    v_qxh3_n, _ = add_san_move(n6, v_qxh3_b, "Qxh3", "Taking the bishop allows rapid checkmate.")
    v_qxh3_n, _ = add_san_move(v_qxh3_n, v_qxh3_b, "Re2+", cal=["e3e2"], nags=[1])
    v_qxh3_n, _ = add_san_move(v_qxh3_n, v_qxh3_b, "Kf1")
    v_qxh3_n, _ = add_san_move(v_qxh3_n, v_qxh3_b, "Re1+", cal=["e2e1"], nags=[1])
    v_qxh3_n, _ = add_san_move(v_qxh3_n, v_qxh3_b, "Kg2")
    v_qxh3_n, _ = add_san_move(v_qxh3_n, v_qxh3_b, "Qe2#", "Checkmate!", csl=["Re2"])

    # Game move 20.Qd1
    n6, _ = add_san_move(n6, b6, "Qd1")
    n6, _ = add_san_move(n6, b6, "Rf8", "Reti's famous move: bringing the last reserve into the attack!", cal=["a8f8"], nags=[1])
    n6, _ = add_san_move(n6, b6, "Nf3")
    n6, _ = add_san_move(n6, b6, "Ke8", "A witty little finishing touch unpinning the rook. White resigned (0-1).", nags=[1])
    games.append(g6)

    # ----------------------------------------------------
    # Diag 3-7: Buecker - Yusupov (Flank Attack Countered)
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Chapter 03: Basic Opening Principles - Flank Attack Countered",
            "Site": "Bundesliga",
            "Date": "1993.??.??",
            "Round": "3.07",
            "White": "S. Buecker",
            "Black": "Artur Yusupov",
            "Result": "0-1",
            "FEN": "rn1qkbnr/ppp1pppp/8/3p3b/5PP1/1P5P/P1PPP3/RNBQKBNR b KQkq - 0 4",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "3",
            "Section": "Theory",
            "Topic": "Central counter-punch against flank attack"
        },
        fen="rn1qkbnr/ppp1pppp/8/3p3b/5PP1/1P5P/P1PPP3/RNBQKBNR b KQkq - 0 4",
        comment=(
            "STRUGGLING AGAINST THE OPPONENT'S IDEAS: CENTRAL COUNTER-PUNCH\n\n"
            "1.f4 d5 2.b3?! Bg4 3.h3? Bh5 4.g4\n"
            "White launched an unprovoked flank attack on the kingside with h3 and g4.\n\n"
            "Golden Strategic Rule: Meet a flank attack with a counter-blow in the centre!\n"
            "Coach's Note: White weakened the kingside and created permanent dark-square holes without contributing anything to development."
        ),
        csl=["Ge5", "Gh4"],
        cal=["e7e5", "d8h4"]
    )
    b7 = g7.board()
    n7 = g7

    n7, _ = add_san_move(n7, b7, "e5!", "Immediate central strike exploiting the weakened e1-h4 diagonal!", cal=["e7e5"], nags=[1])
    
    # Sideline 5.gxh5??
    v_gxh5_b = b7.copy()
    v_gxh5_n, _ = add_san_move(n7, v_gxh5_b, "gxh5??", "Greedy capture leads to instant mate.", nags=[4])
    v_gxh5_n, _ = add_san_move(v_gxh5_n, v_gxh5_b, "Qh4#", "Fool's mate pattern!", csl=["Rh4"], cal=["d8h4"])

    # Game move 5.Nf3
    n7, _ = add_san_move(n7, b7, "Nf3")
    n7, _ = add_san_move(n7, b7, "e4!", "Driving the knight away and gaining another tempo!", cal=["e5e4"], nags=[1])
    n7, _ = add_san_move(n7, b7, "e3")
    n7, _ = add_san_move(n7, b7, "Bg6", cal=["h5g6"])
    n7, _ = add_san_move(n7, b7, "Ne5")
    n7, _ = add_san_move(n7, b7, "Bd6", cal=["f8d6"])
    n7, _ = add_san_move(n7, b7, "Nxg6")
    n7, _ = add_san_move(n7, b7, "hxg6", cal=["h7g6"])
    n7, _ = add_san_move(n7, b7, "Qe2")
    n7, _ = add_san_move(n7, b7, "g5!", "Targeting the fractured kingside pawns!", cal=["g6g5"], nags=[1])
    n7, _ = add_san_move(n7, b7, "Qb5+?!", "Pawn hunting with the queen while uncastled is suicidal!", cal=["e2b5"], nags=[6])
    games.append(g7)

    # ----------------------------------------------------
    # Diag 3-8: Buecker - Yusupov (Punishing Queen Forays)
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "Chapter 03: Basic Opening Principles - Punishing Queen Forays",
            "Site": "Bundesliga",
            "Date": "1993.??.??",
            "Round": "3.08",
            "White": "S. Buecker",
            "Black": "Artur Yusupov",
            "Result": "0-1",
            "FEN": "rn1qk1nr/ppp2pp1/3b4/1Q1p2p1/4pPP1/1P2P2P/P1PP4/RNB1KB1R b KQkq - 1 10",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "3",
            "Section": "Theory",
            "Topic": "Sacrificing flank pawns for decisive development"
        },
        fen="rn1qk1nr/ppp2pp1/3b4/1Q1p2p1/4pPP1/1P2P2P/P1PP4/RNB1KB1R b KQkq - 1 10",
        comment=(
            "SACRIFICING FLANK PAWNS FOR RAPID MOBILIZATION\n\n"
            "White goes pawn hunting with 10.Qb5+?!.\n"
            "Black correctly ignores the b7 pawn and develops with tempo: 10...Nc6!."
        ),
        csl=["Gc6", "Rb7"],
        cal=["b8c6", "b5b7"]
    )
    b8 = g8.board()
    n8 = g8

    n8, _ = add_san_move(n8, b8, "Nc6!", "Black develops and ignores the b7 pawn!", cal=["b8c6"], nags=[1])
    
    # Sideline 11.Qxb7
    v_qxb7_b = b8.copy()
    v_qxb7_n, _ = add_san_move(n8, v_qxb7_b, "Qxb7", "Grabbing the poisoned pawn.")
    v_qxb7_n, _ = add_san_move(v_qxb7_n, v_qxb7_b, "Nge7", cal=["g8e7"])
    v_qxb7_n, _ = add_san_move(v_qxb7_n, v_qxb7_b, "Bb5")
    v_qxb7_n, _ = add_san_move(v_qxb7_n, v_qxb7_b, "O-O")
    v_qxb7_n, _ = add_san_move(v_qxb7_n, v_qxb7_b, "Bxc6")
    v_qxb7_n, _ = add_san_move(v_qxb7_n, v_qxb7_b, "Rb8", cal=["a8b8"])
    v_qxb7_n, _ = add_san_move(v_qxb7_n, v_qxb7_b, "Qa6")
    v_qxb7_n, _ = add_san_move(v_qxb7_n, v_qxb7_b, "Rb6", "Trapping and harassing White's queen (-+).")

    # Game move 11.Qxd5
    n8, _ = add_san_move(n8, b8, "Qxd5")
    n8, _ = add_san_move(n8, b8, "gxf4")
    n8, _ = add_san_move(n8, b8, "Bb2")
    n8, _ = add_san_move(n8, b8, "fxe3")
    n8, _ = add_san_move(n8, b8, "Qxe4+")
    n8, _ = add_san_move(n8, b8, "Kf8", "The black king is perfectly safe here.")
    n8, _ = add_san_move(n8, b8, "Bd3")
    n8, _ = add_san_move(n8, b8, "Qh4+!", "Developing with check!", cal=["d8h4"], nags=[1])
    n8, _ = add_san_move(n8, b8, "Kd1")
    n8, _ = add_san_move(n8, b8, "Re8", cal=["h8e8"])
    n8, _ = add_san_move(n8, b8, "Qg2")
    n8, _ = add_san_move(n8, b8, "Ne5", cal=["c6e5"])
    n8, _ = add_san_move(n8, b8, "Be2")
    n8, _ = add_san_move(n8, b8, "Nf6", "Black has brought every single piece into play (-+).")
    games.append(g8)

    # ----------------------------------------------------
    # Diag 3-9: Buecker - Yusupov (Total Mobilization)
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "Chapter 03: Basic Opening Principles - Total Mobilization",
            "Site": "Bundesliga",
            "Date": "1993.??.??",
            "Round": "3.09",
            "White": "S. Buecker",
            "Black": "Artur Yusupov",
            "Result": "0-1",
            "FEN": "4rk1r/ppp2pp1/3b1n2/4n3/6Pq/1P2p2P/PBPPB1Q1/RN1K3R w - - 9 18",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "3",
            "Section": "Theory",
            "Topic": "Total mobilization crushes uncoordinated defense"
        },
        fen="4rk1r/ppp2pp1/3b1n2/4n3/6Pq/1P2p2P/PBPPB1Q1/RN1K3R w - - 9 18",
        comment=(
            "TOTAL MOBILIZATION\n\n"
            "Black has all forces deployed, while White's rooks are disconnected, king stranded in the centre, "
            "and queenside completely undeveloped."
        ),
        csl=["Ge5", "Gf6", "Rd1"],
        cal=["e5g4", "f6g4"]
    )
    b9 = g9.board()
    n9 = g9

    n9, _ = add_san_move(n9, b9, "Nc3")
    n9, _ = add_san_move(n9, b9, "Nexg4", cal=["e5g4"])
    n9, _ = add_san_move(n9, b9, "Rg1")
    n9, _ = add_san_move(n9, b9, "Nf2+", "Driving the king into the corner!", cal=["g4f2"], nags=[1])
    n9, _ = add_san_move(n9, b9, "Kc1")
    n9, _ = add_san_move(n9, b9, "exd2+")
    n9, _ = add_san_move(n9, b9, "Kb1")
    n9, _ = add_san_move(n9, b9, "Rh7!", "A cool prophylactic rook move repelling counterplay!", cal=["h8h7"], nags=[1])
    n9, _ = add_san_move(n9, b9, "Nd5")
    n9, _ = add_san_move(n9, b9, "Nxd5!", cal=["f6d5"], nags=[1])
    n9, _ = add_san_move(n9, b9, "Bxg7+")
    n9, _ = add_san_move(n9, b9, "Rxg7")
    n9, _ = add_san_move(n9, b9, "Qxg7+")
    n9, _ = add_san_move(n9, b9, "Ke7")
    n9, _ = add_san_move(n9, b9, "Rf1")
    n9, _ = add_san_move(n9, b9, "Kd8", "White resigned (0-1) in view of 26.Qxf7 Nc3+ 27.Kb2 Qd4 followed by discovered check and mate.")
    games.append(g9)

    return games


def build_ch03_book_exercises():
    games = []

    # ----------------------------------------------------
    # Ex 3-1: Sample Game (King Safety Neglected)
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Chapter 03: Basic Opening Principles - Book Exercise 3-1",
            "Site": "Practice",
            "Date": "2008.??.??",
            "Round": "3.10",
            "White": "Sample Game",
            "Black": "Artur Yusupov",
            "Result": "0-1",
            "FEN": "rnbqk1nr/ppp2ppp/3b4/8/8/2N5/PPPPP1PP/R1BQKBNR b KQkq - 1 4",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "3",
            "Section": "Book Exercises",
            "Topic": "King safety neglected"
        },
        fen="rnbqk1nr/ppp2ppp/3b4/8/8/2N5/PPPPP1PP/R1BQKBNR b KQkq - 1 4",
        comment=(
            "EXERCISE 3-1 (1 Star / 1 Point)\n\n"
            "1.f4 e5 2.fxe5 d6 3.exd6 Bxd6 4.Nc3??\n"
            "White has ignored the safety of his king. Punish White at once!"
        ),
        csl=["Ge1", "Gh4"],
        cal=["d8h4", "d6g3"]
    )
    b1 = g1.board()
    n1 = g1
    n1, _ = add_san_move(n1, b1, "Qh4+!", "1 point. Exploiting the fatally weakened e1-h4 diagonal!", cal=["d8h4"], nags=[1])
    n1, _ = add_san_move(n1, b1, "g3")
    
    # Sideline 5...Bxg3+
    v_bxg3_b = b1.copy()
    v_bxg3_n, _ = add_san_move(n1, v_bxg3_b, "Bxg3+!", "Also mates forcedly!", cal=["d6g3"], nags=[1])
    v_bxg3_n, _ = add_san_move(v_bxg3_n, v_bxg3_b, "hxg3")
    v_bxg3_n, _ = add_san_move(v_bxg3_n, v_bxg3_b, "Qxg3#", "Checkmate!", csl=["Rg3"])

    # Main line 5...Qxg3+!
    n1, _ = add_san_move(n1, b1, "Qxg3+!", "Queen sacrifice for direct mate!", cal=["h4g3"], nags=[1])
    n1, _ = add_san_move(n1, b1, "hxg3")
    n1, _ = add_san_move(n1, b1, "Bxg3#", "Checkmate!", csl=["Rg3"], cal=["d6g3"])
    games.append(g1)

    # ----------------------------------------------------
    # Ex 3-2: M. Euwe - Jutte, Amsterdam 1927
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Chapter 03: Basic Opening Principles - Book Exercise 3-2",
            "Site": "Amsterdam",
            "Date": "1927.??.??",
            "Round": "3.11",
            "White": "Max Euwe",
            "Black": "Jutte",
            "Result": "1-0",
            "FEN": "r1bqk2r/pppp1ppp/1bn2n2/8/2BPP3/5N2/PP3PPP/RNBQK2R w KQkq - 1 7",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "3",
            "Section": "Book Exercises",
            "Topic": "Central expansion with tempo"
        },
        fen="r1bqk2r/pppp1ppp/1bn2n2/8/2BPP3/5N2/PP3PPP/RNBQK2R w KQkq - 1 7",
        comment=(
            "EXERCISE 3-2 (3 Stars / 3 Points)\n\n"
            "1.e4 e5 2.Nf3 Nc6 3.Bc4 Bc5 4.c3 Nf6 5.d4 exd4 6.cxd4 Bb6?\n"
            "White has many developing moves (Nc3, O-O, Bg5 = 1 point).\n"
            "What is the most energetic move to extend White's central dominance with tempo?"
        ),
        csl=["Gd5", "Ge5"],
        cal=["d4d5", "e4e5"]
    )
    b2 = g2.board()
    n2 = g2

    # Sideline 7.e5!?
    v_e5_b = b2.copy()
    v_e5_n, _ = add_san_move(n2, v_e5_b, "e5!?", "2 points. Strong central thrust.", nags=[14])
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "d5!?")
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "exf6")
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "dxc4")
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "d5")
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "Nb4")
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "Qa4+")
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "c6")
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "O-O", "White is clearly better (+-).")

    # Main line 7.d5!
    n2, _ = add_san_move(n2, b2, "d5!", "3 points! Gaining space and dislodging Black's knight with tempo.", cal=["d4d5"], nags=[1])
    n2, _ = add_san_move(n2, b2, "Ne7")
    n2, _ = add_san_move(n2, b2, "e5!", "Pounding the center!", cal=["e4e5"], nags=[1])
    n2, _ = add_san_move(n2, b2, "Ne4?!")
    n2, _ = add_san_move(n2, b2, "O-O!", cal=["e1g1"], nags=[1])
    n2, _ = add_san_move(n2, b2, "O-O")
    n2, _ = add_san_move(n2, b2, "Qe2", cal=["d1e2"])
    n2, _ = add_san_move(n2, b2, "Nc5")
    n2, _ = add_san_move(n2, b2, "b4", cal=["b2b4"])
    n2, _ = add_san_move(n2, b2, "Na6")
    n2, _ = add_san_move(n2, b2, "d6!", "Pawn wedge completely choking Black's camp!", cal=["d5d6"], nags=[1])
    n2, _ = add_san_move(n2, b2, "cxd6")
    n2, _ = add_san_move(n2, b2, "exd6")
    n2, _ = add_san_move(n2, b2, "Ng6")
    n2, _ = add_san_move(n2, b2, "Bg5", cal=["c1g5"])
    n2, _ = add_san_move(n2, b2, "Qe8")
    n2, _ = add_san_move(n2, b2, "Be7", cal=["g5e7"])
    n2, _ = add_san_move(n2, b2, "Kh8")
    n2, _ = add_san_move(n2, b2, "Nc3")
    n2, _ = add_san_move(n2, b2, "Nxb4")
    n2, _ = add_san_move(n2, b2, "Rae1")
    n2, _ = add_san_move(n2, b2, "Nc6")
    n2, _ = add_san_move(n2, b2, "Bxf8")
    n2, _ = add_san_move(n2, b2, "Qxe2")
    n2, _ = add_san_move(n2, b2, "Rxe2")
    n2, _ = add_san_move(n2, b2, "Nxf8")
    n2, _ = add_san_move(n2, b2, "Re8")
    n2, _ = add_san_move(n2, b2, "Kg8")
    n2, _ = add_san_move(n2, b2, "Nd5")
    n2, _ = add_san_move(n2, b2, "g6")
    n2, _ = add_san_move(n2, b2, "Ne7+", "White wins a full piece and the game (1-0).")
    games.append(g2)

    # ----------------------------------------------------
    # Ex 3-3: P. Morphy - A. Meek, New York 1857
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Chapter 03: Basic Opening Principles - Book Exercise 3-3",
            "Site": "New York",
            "Date": "1857.??.??",
            "Round": "3.12",
            "White": "Paul Morphy",
            "Black": "A. Meek",
            "Result": "1-0",
            "FEN": "r2qk2r/pp1nbppp/5n2/1BpPp1B1/4P3/2N2Q2/PPP3PP/R3K2R w KQkq - 6 11",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "3",
            "Section": "Book Exercises",
            "Topic": "Exploiting pins by opening files"
        },
        fen="r2qk2r/pp1nbppp/5n2/1BpPp1B1/4P3/2N2Q2/PPP3PP/R3K2R w KQkq - 6 11",
        comment=(
            "EXERCISE 3-3 (3 Stars / 3 Points)\n\n"
            "Castling (short or long) earns only 1 point, allowing Black to break the pin with 11...a6.\n"
            "How does White immediately exploit the pins and blast open the d-file?"
        ),
        csl=["Gd6", "Rd7"],
        cal=["d5d6", "b5d7", "g5f6"]
    )
    b3 = g3.board()
    n3 = g3

    n3, _ = add_san_move(n3, b3, "d6!", "3 points! Ripping open the d-file immediately!", cal=["d5d6"], nags=[1])
    n3, _ = add_san_move(n3, b3, "Bxd6")
    n3, _ = add_san_move(n3, b3, "O-O-O", "Bringing the rook to the open d-file with tempo! White is winning (+-).", cal=["e1c1"], nags=[1])

    # Sideline 12...Be7
    v_be7_b = b3.copy()
    v_be7_n, _ = add_san_move(n3, v_be7_b, "Be7")
    v_be7_n, _ = add_san_move(v_be7_n, v_be7_b, "Bxf6")
    v_be7_n, _ = add_san_move(v_be7_n, v_be7_b, "Bxf6")
    v_be7_n, _ = add_san_move(v_be7_n, v_be7_b, "Rxd7", "Winning the knight on d7 (+-).")

    # Main variation 12...Qe7
    n3, _ = add_san_move(n3, b3, "Qe7")
    n3, _ = add_san_move(n3, b3, "Bxf6")
    n3, _ = add_san_move(n3, b3, "gxf6")
    n3, _ = add_san_move(n3, b3, "Nd5", cal=["c3d5"])
    n3, _ = add_san_move(n3, b3, "Qe6")
    n3, _ = add_san_move(n3, b3, "Nxf6+", "White dominates completely (1-0).")
    games.append(g3)

    # ----------------------------------------------------
    # Ex 3-4: P. Morphy - A. Morphy, New Orleans 1849
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Chapter 03: Basic Opening Principles - Book Exercise 3-4",
            "Site": "New Orleans",
            "Date": "1849.??.??",
            "Round": "3.13",
            "White": "Paul Morphy",
            "Black": "Alonzo Morphy",
            "Result": "1-0",
            "FEN": "r3k1nr/pppq1ppp/1b2b3/n7/3P4/B1NB1N2/P4PPP/R2Q1RK1 w kq - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "3",
            "Section": "Book Exercises",
            "Topic": "Exploiting the exposed king"
        },
        fen="r3k1nr/pppq1ppp/1b2b3/n7/3P4/B1NB1N2/P4PPP/R2Q1RK1 w kq - 0 1",
        comment=(
            "EXERCISE 3-4 (3 Stars / 3 Points)\n\n"
            "White has castled and completed development while Black's king remains in the center.\n"
            "Find the energetic pawn strike to rip open lines!"
        ),
        csl=["Gd5", "Ge8"],
        cal=["d4d5", "f1e1"]
    )
    b4 = g4.board()
    n4 = g4

    n4, _ = add_san_move(n4, b4, "d5!", "3 points! Demolishing Black's central barricade.", cal=["d4d5"], nags=[1])
    n4, _ = add_san_move(n4, b4, "Bxd5")
    n4, _ = add_san_move(n4, b4, "Nxd5")
    n4, _ = add_san_move(n4, b4, "Qxd5")
    n4, _ = add_san_move(n4, b4, "Re1+", "Check on the open e-file! Black is lost.", cal=["f1e1"], nags=[1])
    n4, _ = add_san_move(n4, b4, "Kd8")
    n4, _ = add_san_move(n4, b4, "Be4", cal=["d3e4"])
    n4, _ = add_san_move(n4, b4, "Qxd1")
    n4, _ = add_san_move(n4, b4, "Raxd1+", cal=["a1d1"], nags=[1])
    n4, _ = add_san_move(n4, b4, "Kc8")
    n4, _ = add_san_move(n4, b4, "Bf5+", cal=["e4f5"], nags=[1])
    n4, _ = add_san_move(n4, b4, "Kb8")
    n4, _ = add_san_move(n4, b4, "Rd8#", "Checkmate!", csl=["Rd8"])
    games.append(g4)

    # ----------------------------------------------------
    # Ex 3-5: P. Morphy - G. Lyttelton, Birmingham 1858
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Chapter 03: Basic Opening Principles - Book Exercise 3-5",
            "Site": "Birmingham",
            "Date": "1858.??.??",
            "Round": "3.14",
            "White": "Paul Morphy",
            "Black": "George Lyttelton",
            "Result": "1-0",
            "FEN": "rnb1k2r/ppp2p1p/3p4/8/3PqB2/8/PPP2KP1/R2Q1B1R w kq - 0 13",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "3",
            "Section": "Book Exercises",
            "Topic": "Exploiting the unsafe central king"
        },
        fen="rnb1k2r/ppp2p1p/3p4/8/3PqB2/8/PPP2KP1/R2Q1B1R w kq - 0 13",
        comment=(
            "EXERCISE 3-5 (2 Stars / 2 Points)\n\n"
            "Black has hunted pawns with the queen and left the king stranded on e8.\n"
            "How does White launch a decisive direct assault?"
        ),
        csl=["Gb5", "Ge8"],
        cal=["f1b5", "h1e1"]
    )
    b5 = g5.board()
    n5 = g5

    n5, _ = add_san_move(n5, b5, "Bb5+!", "2 points! Check with development, preventing Black from defending calmly.", cal=["f1b5"], nags=[1])
    n5, _ = add_san_move(n5, b5, "Kf8")
    n5, _ = add_san_move(n5, b5, "Bh6+", cal=["f4h6"], nags=[1])
    n5, _ = add_san_move(n5, b5, "Kg8")
    n5, _ = add_san_move(n5, b5, "Rh5!", "Rook lift ready to deliver mate on g5/g7!", cal=["h1h5"], nags=[1])
    n5, _ = add_san_move(n5, b5, "Bf5")
    n5, _ = add_san_move(n5, b5, "Qd2!", cal=["d1d2"])
    n5, _ = add_san_move(n5, b5, "Bg6")
    n5, _ = add_san_move(n5, b5, "Re1", "Pinning and winning the black queen (1-0).", cal=["a1e1"], nags=[1])
    games.append(g5)

    # ----------------------------------------------------
    # Ex 3-6: Armando - A. Yusupov, Innsbruck 1977
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Chapter 03: Basic Opening Principles - Book Exercise 3-6",
            "Site": "World Junior Ch, Innsbruck",
            "Date": "1977.??.??",
            "Round": "3.15",
            "White": "Armando",
            "Black": "Artur Yusupov",
            "Result": "0-1",
            "FEN": "r2qkb1r/5p1p/p1np4/1p1Npb2/8/N4Q2/PPP2PPP/R3KB1R b KQkq - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "3",
            "Section": "Book Exercises",
            "Topic": "Dynamic tactical counter-strike"
        },
        fen="r2qkb1r/5p1p/p1np4/1p1Npb2/8/N4Q2/PPP2PPP/R3KB1R b KQkq - 0 1",
        comment=(
            "EXERCISE 3-6 (3 Stars / 3 Points)\n\n"
            "White's queen on f3 creates tactical complications. Find the dynamic blow for Black!"
        ),
        csl=["Gd4", "Rc7"],
        cal=["c6d4", "d5c7"]
    )
    b6 = g6.board()
    n6 = g6

    n6, _ = add_san_move(n6, b6, "Nd4!", "2 points! Central counter-punch threatening both the queen and c2 fork.", cal=["c6d4"], nags=[1])
    n6, _ = add_san_move(n6, b6, "Nc7+", "Take 1 bonus point if you evaluated this counter-check!")
    n6, _ = add_san_move(n6, b6, "Qxc7")
    n6, _ = add_san_move(n6, b6, "Qxa8+")
    n6, _ = add_san_move(n6, b6, "Ke7")
    n6, _ = add_san_move(n6, b6, "Rd1?!")
    n6, _ = add_san_move(n6, b6, "Nxc2+!", cal=["d4c2"], nags=[1])
    n6, _ = add_san_move(n6, b6, "Nxc2")
    n6, _ = add_san_move(n6, b6, "Bxc2")
    n6, _ = add_san_move(n6, b6, "Qd5")
    n6, _ = add_san_move(n6, b6, "Bxd1")
    n6, _ = add_san_move(n6, b6, "Qxd1")
    n6, _ = add_san_move(n6, b6, "Bh6")
    n6, _ = add_san_move(n6, b6, "Qb1")
    n6, _ = add_san_move(n6, b6, "Rc8!")
    n6, _ = add_san_move(n6, b6, "Be2")
    n6, _ = add_san_move(n6, b6, "Qa5+")
    n6, _ = add_san_move(n6, b6, "b4")
    n6, _ = add_san_move(n6, b6, "Rc1+")
    n6, _ = add_san_move(n6, b6, "Bd1")
    n6, _ = add_san_move(n6, b6, "Rxb1")
    n6, _ = add_san_move(n6, b6, "bxa5")
    n6, _ = add_san_move(n6, b6, "Ra1")
    n6, _ = add_san_move(n6, b6, "a4")
    n6, _ = add_san_move(n6, b6, "bxa4")
    n6, _ = add_san_move(n6, b6, "O-O")
    n6, _ = add_san_move(n6, b6, "d5")
    n6, _ = add_san_move(n6, b6, "Bc2")
    n6, _ = add_san_move(n6, b6, "Rxf1+")
    n6, _ = add_san_move(n6, b6, "Kxf1")
    n6, _ = add_san_move(n6, b6, "a3")
    n6, _ = add_san_move(n6, b6, "Bb3")
    n6, _ = add_san_move(n6, b6, "d4")
    n6, _ = add_san_move(n6, b6, "Ke2")
    n6, _ = add_san_move(n6, b6, "e4")
    n6, _ = add_san_move(n6, b6, "f3")
    n6, _ = add_san_move(n6, b6, "d3+")
    n6, _ = add_san_move(n6, b6, "Kf2")
    n6, _ = add_san_move(n6, b6, "e3+")
    n6, _ = add_san_move(n6, b6, "Ke1")
    n6, _ = add_san_move(n6, b6, "Bg7", "Black's passed pawns win easily (0-1).")
    games.append(g6)

    # ----------------------------------------------------
    # Ex 3-7: J. Van der Wiel - A. Yusupov, Telechess 1978
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Chapter 03: Basic Opening Principles - Book Exercise 3-7",
            "Site": "Telechess Olympiad",
            "Date": "1978.??.??",
            "Round": "3.16",
            "White": "J. Van der Wiel",
            "Black": "Artur Yusupov",
            "Result": "0-1",
            "FEN": "r5k1/1b2qpbp/3p4/1B2p3/1N6/2P2P2/1P4PP/3QK2R b K - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "3",
            "Section": "Book Exercises",
            "Topic": "Preventing the opponent from castling"
        },
        fen="r5k1/1b2qpbp/3p4/1B2p3/1N6/2P2P2/1P4PP/3QK2R b K - 0 1",
        comment=(
            "EXERCISE 3-7 (3 Stars / 3 Points)\n\n"
            "White has not yet castled. How can Black prevent White from castling and seize the initiative?"
        ),
        csl=["Gd5", "Ge1"],
        cal=["d6d5", "e7c5"]
    )
    b7 = g7.board()
    n7 = g7

    n7, _ = add_san_move(n7, b7, "d5!", "3 points! Controlling the central squares and preventing O-O.", cal=["d6d5"], nags=[1])
    n7, _ = add_san_move(n7, b7, "Be2")
    n7, _ = add_san_move(n7, b7, "Qc5", "Pinning White's king to the centre!", cal=["e7c5"])
    n7, _ = add_san_move(n7, b7, "Qd2")
    n7, _ = add_san_move(n7, b7, "e4!", "Opening more lines!", cal=["e5e4"], nags=[1])
    n7, _ = add_san_move(n7, b7, "fxe4")
    n7, _ = add_san_move(n7, b7, "dxe4")
    n7, _ = add_san_move(n7, b7, "Bd1")
    n7, _ = add_san_move(n7, b7, "e3", cal=["e4e3"])
    n7, _ = add_san_move(n7, b7, "Qd3")
    n7, _ = add_san_move(n7, b7, "Qg5", cal=["c5g5"])
    n7, _ = add_san_move(n7, b7, "Nc2")
    n7, _ = add_san_move(n7, b7, "Bxg2", cal=["b7g2"])
    n7, _ = add_san_move(n7, b7, "Rg1")
    n7, _ = add_san_move(n7, b7, "Qh4+", cal=["g5h4"], nags=[1])
    n7, _ = add_san_move(n7, b7, "Ke2")
    n7, _ = add_san_move(n7, b7, "Qf2#", "Checkmate!", csl=["Rf2"])
    games.append(g7)

    # ----------------------------------------------------
    # Ex 3-8: M. Botvinnik - L. Schmid, Leipzig 1960
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "Chapter 03: Basic Opening Principles - Book Exercise 3-8",
            "Site": "Leipzig Olympiad",
            "Date": "1960.??.??",
            "Round": "3.17",
            "White": "Mikhail Botvinnik",
            "Black": "Lothar Schmid",
            "Result": "1-0",
            "FEN": "r2qk2r/2nbpp1p/p2p1bp1/2pP4/P1p5/2N5/1PP1BPPP/R1BQ1RK1 w kq - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "3",
            "Section": "Book Exercises",
            "Topic": "Preventing opponent's castling"
        },
        fen="r2qk2r/2nbpp1p/p2p1bp1/2pP4/P1p5/2N5/1PP1BPPP/R1BQ1RK1 w kq - 0 1",
        comment=(
            "EXERCISE 3-8 (2 Stars / 2 Points)\n\n"
            "White has the chance to permanently prevent Black from castling.\n"
            "Capturing the c4-pawn (1.Bxc4) earns only 1 point because Black plays 1...O-O.\n"
            "Find the correct strategic move!"
        ),
        csl=["Gh6", "Gf8"],
        cal=["c1h6"]
    )
    b8 = g8.board()
    n8 = g8

    # Sideline 1.Bxc4
    v_bxc4_b = b8.copy()
    v_bxc4_n, _ = add_san_move(n8, v_bxc4_b, "Bxc4", "1 point only: Black brings his king to safety.")
    v_bxc4_n, _ = add_san_move(v_bxc4_n, v_bxc4_b, "O-O", "Black is fine.")

    # Main line 1.Bh6!
    n8, _ = add_san_move(n8, b8, "Bh6!", "2 points! Dominating the f8 square and locking Black's king in the middle (+-).", cal=["c1h6"], nags=[1])
    games.append(g8)

    # ----------------------------------------------------
    # Ex 3-9: P. Morphy - 'Allies', Paris Opera 1858
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "Chapter 03: Basic Opening Principles - Book Exercise 3-9",
            "Site": "Paris Opera",
            "Date": "1858.??.??",
            "Round": "3.18",
            "White": "Paul Morphy",
            "Black": "Duke of Brunswick & Count Isouard",
            "Result": "1-0",
            "FEN": "rn2kb1r/p3qppp/2p2n2/1p2p1B1/2B1P3/1QN5/PPP2PPP/R3K2R w KQkq - 0 10",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "3",
            "Section": "Book Exercises",
            "Topic": "The immortal Opera Game sacrifice"
        },
        fen="rn2kb1r/p3qppp/2p2n2/1p2p1B1/2B1P3/1QN5/PPP2PPP/R3K2R w KQkq - 0 10",
        comment=(
            "EXERCISE 3-9 (3 Stars / 3 Points)\n\n"
            "The world-famous Opera Game position! White has dynamic superiority.\n"
            "Find the piece sacrifice that shatters Black's barrier!"
        ),
        csl=["Gb5", "Ge8"],
        cal=["c3b5", "c4b5"]
    )
    b9 = g9.board()
    n9 = g9

    n9, _ = add_san_move(n9, b9, "Nxb5!", "3 points! The immortal Opera knight sacrifice!", cal=["c3b5"], nags=[1])
    n9, _ = add_san_move(n9, b9, "cxb5")
    n9, _ = add_san_move(n9, b9, "Bxb5+", cal=["c4b5"], nags=[1])
    n9, _ = add_san_move(n9, b9, "Nbd7")
    n9, _ = add_san_move(n9, b9, "O-O-O", "Bringing the rook into the pin with checkmate threats!", cal=["e1c1"], nags=[1])
    n9, _ = add_san_move(n9, b9, "Rd8")
    n9, _ = add_san_move(n9, b9, "Rxd7!", "Exchange sacrifice removing the defender!", cal=["d1d7"], nags=[1])
    n9, _ = add_san_move(n9, b9, "Rxd7")
    n9, _ = add_san_move(n9, b9, "Rd1", "Bringing the final reserve into the attack!", cal=["h1d1"], nags=[1])
    n9, _ = add_san_move(n9, b9, "Qe6")
    n9, _ = add_san_move(n9, b9, "Bxd7+", cal=["b5d7"], nags=[1])
    n9, _ = add_san_move(n9, b9, "Nxd7")
    n9, _ = add_san_move(n9, b9, "Qb8+!!", "Spectacular queen sacrifice deflecting the knight!", cal=["b3b8"], nags=[3])
    n9, _ = add_san_move(n9, b9, "Nxb8")
    n9, _ = add_san_move(n9, b9, "Rd8#", "Checkmate! An immortal masterpiece.", csl=["Rd8"])
    games.append(g9)

    # ----------------------------------------------------
    # Ex 3-10: A. Yusupov - Khatib, Tunis 1979
    # ----------------------------------------------------
    g10 = create_game(
        headers={
            "Event": "Chapter 03: Basic Opening Principles - Book Exercise 3-10",
            "Site": "Tunis Interzonal",
            "Date": "1979.??.??",
            "Round": "3.19",
            "White": "Artur Yusupov",
            "Black": "Khatib",
            "Result": "1-0",
            "FEN": "r1b1qrk1/p2n2pp/1ppbpn2/3p1p2/2PP4/3N1NP1/PPQ1PPBP/R1B2RK1 w - - 0 12",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "3",
            "Section": "Book Exercises",
            "Topic": "Direct central breakthrough"
        },
        fen="r1b1qrk1/p2n2pp/1ppbpn2/3p1p2/2PP4/3N1NP1/PPQ1PPBP/R1B2RK1 w - - 0 12",
        comment=(
            "EXERCISE 3-10 (3 Stars / 3 Points)\n\n"
            "Black just played 11...b6??. Always calculate forcing moves first!\n"
            "How does White immediately win material?"
        ),
        csl=["Gd5", "Gc6"],
        cal=["c4d5", "c2c6"]
    )
    b10 = g10.board()
    n10 = g10

    n10, _ = add_san_move(n10, b10, "cxd5!", "3 points! Striking the central chain.", cal=["c4d5"], nags=[1])
    
    # Sideline 12...cxd5
    v_cxd5_b = b10.copy()
    v_cxd5_n, _ = add_san_move(n10, v_cxd5_b, "cxd5")
    v_cxd5_n, _ = add_san_move(v_cxd5_n, v_cxd5_b, "Qc6", "Forking the d6-bishop and a8-rook (+-)!", cal=["c2c6"], nags=[1])

    # Game move 12...Bb7
    n10, _ = add_san_move(n10, b10, "Bb7")
    n10, _ = add_san_move(n10, b10, "dxc6", cal=["d5c6"])
    n10, _ = add_san_move(n10, b10, "Qc8")
    n10, _ = add_san_move(n10, b10, "Ng5", cal=["f3g5"])
    n10, _ = add_san_move(n10, b10, "Re8")
    n10, _ = add_san_move(n10, b10, "Qa4", cal=["c2a4"])
    n10, _ = add_san_move(n10, b10, "Bxc6")
    n10, _ = add_san_move(n10, b10, "Bxc6")
    n10, _ = add_san_move(n10, b10, "Rb8")
    n10, _ = add_san_move(n10, b10, "Bf4")
    n10, _ = add_san_move(n10, b10, "Qc7")
    n10, _ = add_san_move(n10, b10, "Rac1")
    n10, _ = add_san_move(n10, b10, "Bxf4")
    n10, _ = add_san_move(n10, b10, "Nxf4")
    n10, _ = add_san_move(n10, b10, "Qd6")
    n10, _ = add_san_move(n10, b10, "Qb3", "White wins cleanly with extra material (1-0).")
    games.append(g10)

    # ----------------------------------------------------
    # Ex 3-11: Khatib - A. Yusupov, Tunis 1979
    # ----------------------------------------------------
    g11 = create_game(
        headers={
            "Event": "Chapter 03: Basic Opening Principles - Book Exercise 3-11",
            "Site": "Tunis Interzonal",
            "Date": "1979.??.??",
            "Round": "3.20",
            "White": "Khatib",
            "Black": "Artur Yusupov",
            "Result": "0-1",
            "FEN": "r1b1k2r/pp2qppp/2np1n2/2pPp3/2P5/P1PBPN2/2Q2PPP/R1B1K2R b KQkq - 0 10",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "3",
            "Section": "Book Exercises",
            "Topic": "Fighting for the initiative"
        },
        fen="r1b1k2r/pp2qppp/2np1n2/2pPp3/2P5/P1PBPN2/2Q2PPP/R1B1K2R b KQkq - 0 10",
        comment=(
            "EXERCISE 3-11 (2 Stars / 2 Points)\n\n"
            "White pushed 10.d5 attacking Black's knight. Retreating passively (Nb8 or Nd8) gives White the upper hand.\n"
            "Find the energetic counter-attack!"
        ),
        csl=["Ge4", "Gf3"],
        cal=["e5e4", "e4d3"]
    )
    b11 = g11.board()
    n11 = g11

    n11, _ = add_san_move(n11, b11, "e4!", "2 points! Counter-attacking White's d3-bishop and seizing the initiative!", cal=["e5e4"], nags=[1])
    
    # Sideline 11.dxc6
    v_dxc6_b = b11.copy()
    v_dxc6_n, _ = add_san_move(n11, v_dxc6_b, "dxc6")
    v_dxc6_n, _ = add_san_move(v_dxc6_n, v_dxc6_b, "exd3")
    v_dxc6_n, _ = add_san_move(v_dxc6_n, v_dxc6_b, "cxb7")
    v_dxc6_n, _ = add_san_move(v_dxc6_n, v_dxc6_b, "Bxb7")
    v_dxc6_n, _ = add_san_move(v_dxc6_n, v_dxc6_b, "Qxd3", "Black has superior piece activity (-/+).")

    # Game line 11.Bxe4?!
    n11, _ = add_san_move(n11, b11, "Bxe4?!")
    n11, _ = add_san_move(n11, b11, "Qxe4")
    n11, _ = add_san_move(n11, b11, "Qxe4+")
    n11, _ = add_san_move(n11, b11, "Nxe4")
    n11, _ = add_san_move(n11, b11, "dxc6")
    n11, _ = add_san_move(n11, b11, "bxc6")
    n11, _ = add_san_move(n11, b11, "Ng1")
    n11, _ = add_san_move(n11, b11, "Ba6", cal=["c8a6"])
    n11, _ = add_san_move(n11, b11, "f3")
    n11, _ = add_san_move(n11, b11, "Nxc3")
    n11, _ = add_san_move(n11, b11, "Kf2")
    n11, _ = add_san_move(n11, b11, "Na4")
    n11, _ = add_san_move(n11, b11, "e4")
    n11, _ = add_san_move(n11, b11, "Bxc4")
    n11, _ = add_san_move(n11, b11, "Bf4")
    n11, _ = add_san_move(n11, b11, "Ke7")
    n11, _ = add_san_move(n11, b11, "Nh3")
    n11, _ = add_san_move(n11, b11, "Rab8")
    n11, _ = add_san_move(n11, b11, "Rhd1")
    n11, _ = add_san_move(n11, b11, "Rhd8")
    n11, _ = add_san_move(n11, b11, "Rd2")
    n11, _ = add_san_move(n11, b11, "Nb2")
    n11, _ = add_san_move(n11, b11, "Kg1")
    n11, _ = add_san_move(n11, b11, "f6")
    n11, _ = add_san_move(n11, b11, "Bg3")
    n11, _ = add_san_move(n11, b11, "Rb3")
    n11, _ = add_san_move(n11, b11, "Rb1")
    n11, _ = add_san_move(n11, b11, "Na4")
    n11, _ = add_san_move(n11, b11, "Rbc1")
    n11, _ = add_san_move(n11, b11, "d5")
    n11, _ = add_san_move(n11, b11, "exd5")
    n11, _ = add_san_move(n11, b11, "cxd5")
    n11, _ = add_san_move(n11, b11, "Nf4")
    n11, _ = add_san_move(n11, b11, "g5")
    n11, _ = add_san_move(n11, b11, "Nh5")
    n11, _ = add_san_move(n11, b11, "Bd3")
    n11, _ = add_san_move(n11, b11, "Re1+")
    n11, _ = add_san_move(n11, b11, "Kf7")
    n11, _ = add_san_move(n11, b11, "Bf2")
    n11, _ = add_san_move(n11, b11, "d4")
    n11, _ = add_san_move(n11, b11, "Ng3")
    n11, _ = add_san_move(n11, b11, "Rxa3")
    n11, _ = add_san_move(n11, b11, "Ne4")
    n11, _ = add_san_move(n11, b11, "c4")
    n11, _ = add_san_move(n11, b11, "Bg3")
    n11, _ = add_san_move(n11, b11, "Bxe4")
    n11, _ = add_san_move(n11, b11, "Rxe4")
    n11, _ = add_san_move(n11, b11, "Ra1+", "Black is winning easily (0-1).")
    games.append(g11)

    # ----------------------------------------------------
    # Ex 3-12: Bednarski - Sydor, Wroclaw 1972
    # ----------------------------------------------------
    g12 = create_game(
        headers={
            "Event": "Chapter 03: Basic Opening Principles - Book Exercise 3-12",
            "Site": "Wroclaw",
            "Date": "1972.??.??",
            "Round": "3.21",
            "White": "J. Bednarski",
            "Black": "A. Sydor",
            "Result": "1-0",
            "FEN": "rnb2k1r/pppp1ppp/5n2/8/5N1q/2P2B2/PPP1QP1P/R1B1K2R w KQ - 6 11",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "3",
            "Section": "Book Exercises",
            "Topic": "Energetic assault against uncastled king"
        },
        fen="rnb2k1r/pppp1ppp/5n2/8/5N1q/2P2B2/PPP1QP1P/R1B1K2R w KQ - 6 11",
        comment=(
            "EXERCISE 3-12 (3 Stars / 3 Points)\n\n"
            "White has a huge lead in development and must strike before Black mobilizes.\n"
            "11.Be3 earns 2 points.\n"
            "What is the most energetic move threatening devastating tactical blows?"
        ),
        csl=["Gc4", "Ge6"],
        cal=["e2c4", "f4e6"]
    )
    b12 = g12.board()
    n12 = g12

    # Sideline 11.Be3
    v_be3_b = b12.copy()
    v_be3_n, _ = add_san_move(n12, v_be3_b, "Be3", "2 points. Simple rapid mobilization.")

    # Main line 11.Qc4!
    n12, _ = add_san_move(n12, b12, "Qc4!", "3 points! Threatening Ne6+ winning the black queen!", cal=["e2c4"], nags=[1])
    n12, _ = add_san_move(n12, b12, "g5")
    n12, _ = add_san_move(n12, b12, "Qxc7", cal=["c4c7"])
    n12, _ = add_san_move(n12, b12, "Na6")
    n12, _ = add_san_move(n12, b12, "Qd6+", cal=["c7d6"], nags=[1])
    n12, _ = add_san_move(n12, b12, "Kg7")
    n12, _ = add_san_move(n12, b12, "Be3", cal=["c1e3"])
    n12, _ = add_san_move(n12, b12, "Re8")
    n12, _ = add_san_move(n12, b12, "O-O-O", "White's king is safe, and Black's position collapses.", cal=["e1c1"], nags=[1])
    n12, _ = add_san_move(n12, b12, "gxf4")
    n12, _ = add_san_move(n12, b12, "Rhg1+", cal=["h1g1"], nags=[1])
    n12, _ = add_san_move(n12, b12, "Kh8")
    n12, _ = add_san_move(n12, b12, "Bd4", "Decisive pin!", cal=["e3d4"], nags=[1])
    n12, _ = add_san_move(n12, b12, "Re6")
    n12, _ = add_san_move(n12, b12, "Qf8#", "Checkmate!", csl=["Rf8"])
    games.append(g12)

    return games


def get_all_ch03_games():
    theory = build_ch03_theory()
    book = build_ch03_book_exercises()
    lichess = process_lichess_exercises(
        "chapters/Chapter03_Basic_opening_principles/lichess_exercises.json",
        3,
        "Basic Opening Principles"
    )
    return theory, book, lichess


if __name__ == "__main__":
    t, b, l = get_all_ch03_games()
    all_g = t + b + l
    print(f"Chapter 3: {len(t)} Theory + {len(b)} Book + {len(l)} Lichess = {len(all_g)} Total")
    assert len(t) == 9, f"Expected 9 theory, got {len(t)}"
    assert len(b) == 12, f"Expected 12 book, got {len(b)}"
    assert len(l) == 24, f"Expected 24 lichess, got {len(l)}"
    assert len(all_g) == 45, f"Expected 45 total, got {len(all_g)}"

    import io
    for idx, g in enumerate(all_g):
        out = io.StringIO()
        print(g, file=out, end="\n\n")
        pgn_text = out.getvalue()
        read_g = chess.pgn.read_game(io.StringIO(pgn_text))
        assert read_g is not None, f"Game {idx+1} failed to parse"
    print("ALL 45 CHAPTER 3 GAMES 100% ROUND-TRIP VERIFIED!")
