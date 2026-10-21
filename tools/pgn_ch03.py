"""
Chapter 3: Basic Opening Principles - Complete PGN Generator
Theory (3-1 to 3-9), Book Exercises (ex3-1 to ex3-12), and Lichess Exercises (24)
Fully aligned with Curriculum Standards:
- Zero moves in comments (all lines branched as real PGN variations)
- Standardized headers (no Chapter tags, no author names, no Chapter XX: prefixes)
- Root comments with clear pedagogy and starting diagram notices for FEN games
- Takeaways at the conclusion of illustrative games
- Standardized visual annotations (%cal, %csl)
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
    # Starts from Move 1 (Author Starting Point Rule)
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Basic Opening Principles - Rapid Development",
            "Site": "Mobile",
            "Date": "1855.??.??",
            "Round": "3.01",
            "White": "A. Meek",
            "Black": "Paul Morphy",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Rapid development & Fighting for the centre"
        },
        comment=(
            "Basic opening principles revolve around three foundational pillars: time (rapid piece mobilization), "
            "space (domination of the central squares), and king safety (early castling).\n\n"
            "In this historic game from Mobile 1855, White commits a classic opening mistake by moving an already "
            "developed piece a second time, neglecting central development. Paul Morphy punishes White with "
            "laser-like precision."
        ),
        csl=["Ge4", "Gd4", "Ge5", "Gd5"],
        cal=["e2e4", "e7e5"]
    )
    b1 = g1.board()
    n1 = g1

    n1, _ = add_san_move(n1, b1, "e4", "White claims central space.", cal=["e2e4"])
    n1, _ = add_san_move(n1, b1, "e5", "Black establishes equal presence in the centre.", cal=["e7e5"])
    n1, _ = add_san_move(n1, b1, "Nf3", "Developing with attack.", cal=["g1f3"])
    n1, _ = add_san_move(n1, b1, "Nc6", "Developing and defending.", cal=["b8c6"])
    n1, _ = add_san_move(n1, b1, "d4", "The Scotch Game: White challenges Black's centre immediately.", cal=["d2d4"])
    n1, _ = add_san_move(n1, b1, "exd4")
    n1, _ = add_san_move(n1, b1, "Bc4", "Scotch Gambit: White aims at the vulnerable f7 square.", cal=["f1c4"])
    n1, _ = add_san_move(n1, b1, "Bc5", "Black develops actively, controlling key central squares.", cal=["f8c5"])
    n1, _ = add_san_move(
        n1, b1, "Ng5?!",
        "White moves an already developed piece a second time and neglects the central struggle.\n\n"
        "Two fundamental errors:\n"
        "1. Moving a second time with an already developed piece loses a tempo and gives Black the advantage in development.\n"
        "2. Neglecting the struggle for domination in the centre relinquishes central control to the opponent.\n\n"
        "Coach's Note: Every strong opening repertoire rests on three pillars: time (rapid piece development), "
        "space (domination of the central squares), and king safety (castling and connecting rooks).",
        csl=["Gg5", "Gf7"],
        cal=["Bc4f7", "Ng5f7"],
        nags=[14]
    )

    # Sideline 5...Ne5?
    v_ne5_b = b1.copy()
    v_ne5_n, _ = add_san_move(n1, v_ne5_b, "Ne5?", "Mistake! Black repeats White's error of moving an already developed piece.", nags=[2])
    v_ne5_n, _ = add_san_move(v_ne5_n, v_ne5_b, "Nxf7!", "White seizes the initiative.", nags=[1])
    v_ne5_n, _ = add_san_move(v_ne5_n, v_ne5_b, "Nxf7")
    v_ne5_n, _ = add_san_move(v_ne5_n, v_ne5_b, "Bxf7+", "Check!", nags=[1])
    v_ne5_n, _ = add_san_move(v_ne5_n, v_ne5_b, "Kxf7")
    v_ne5_n, _ = add_san_move(v_ne5_n, v_ne5_b, "Qh5+", "Forking king and bishop on c5!", cal=["d1h5"], nags=[1])
    v_ne5_n, _ = add_san_move(v_ne5_n, v_ne5_b, "g6")
    v_ne5_n, _ = add_san_move(v_ne5_n, v_ne5_b, "Qxc5", "White has a clear advantage (+-). Black's king is displaced while White maintains central pressure.")

    # Main line 5...Nh6!
    n1, _ = add_san_move(n1, b1, "Nh6!", "Black defends f7 with a developing move rather than repeating White's error of moving an already developed piece.", csl=["Gh6", "Gf7"], cal=["g8h6"], nags=[1])

    # Sideline 6.Qh5
    v_qh5_b = b1.copy()
    v_qh5_n, _ = add_san_move(n1, v_qh5_b, "Qh5", "Alternative trying to pressure f7.", cal=["d1h5"])
    
    # 6...Qe7
    v_qe7_b = v_qh5_b.copy()
    v_qe7_n, _ = add_san_move(v_qh5_n, v_qe7_b, "Qe7!?", "Also good, preparing an intermediate check with the bishop if White captures on f7.", nags=[14])
    v_qe7_n, _ = add_san_move(v_qe7_n, v_qe7_b, "O-O", "If White castles...")
    v_qe7_n, _ = add_san_move(v_qe7_n, v_qe7_b, "d6", "Black has a solid plus (-/+).")

    # 6...Qf6
    v_qf6_b = v_qh5_b.copy()
    v_qf6_n, _ = add_san_move(v_qh5_n, v_qf6_b, "Qf6!?", "Active defense, preparing an intermediate check with the bishop if White captures on f7.", nags=[14])
    v_qf6_n, _ = add_san_move(v_qf6_n, v_qf6_b, "Nxf7")
    v_qf6_n, _ = add_san_move(v_qf6_n, v_qf6_b, "Bb4+", "Zwischenzug!", cal=["c5b4"])

    # 6...O-O
    v_o_b = v_qh5_b.copy()
    v_o_n, _ = add_san_move(v_qh5_n, v_o_b, "O-O", "Leads to complicated play.")
    v_o_n, _ = add_san_move(v_o_n, v_o_b, "Bxf7+")
    v_o_n, _ = add_san_move(v_o_n, v_o_b, "Rxf7")
    v_o_n, _ = add_san_move(v_o_n, v_o_b, "Nxf7")
    v_o_n, _ = add_san_move(v_o_n, v_o_b, "Bb4+", cal=["c5b4"])
    v_o_n, _ = add_san_move(v_o_n, v_o_b, "c3", "Unclear position.")

    # 6...Ne5?
    v_ne5_2_b = v_qh5_b.copy()
    v_ne5_2_n, _ = add_san_move(v_qh5_n, v_ne5_2_b, "Ne5?", "Mistake!", nags=[2])
    v_ne5_2_n, _ = add_san_move(v_ne5_2_n, v_ne5_2_b, "Ne6!!", "Crushing breakthrough!", cal=["g5e6"], nags=[3])
    v_ne5_2_n, _ = add_san_move(v_ne5_2_n, v_ne5_2_b, "dxe6")
    v_ne5_2_n, _ = add_san_move(v_ne5_2_n, v_ne5_2_b, "Qxe5", cal=["h5e5"])
    v_ne5_2_n, _ = add_san_move(v_ne5_2_n, v_ne5_2_b, "Bf8")
    v_ne5_2_n, _ = add_san_move(v_ne5_2_n, v_ne5_2_b, "Bxh6", "White wins decisively (+-).")

    # Main game move 6.Nxf7?
    n1, _ = add_san_move(n1, b1, "Nxf7?", "Faulty sacrifice that leads to nothing because Black's pieces become hyperactive.", nags=[2])
    n1, _ = add_san_move(n1, b1, "Nxf7")
    n1, _ = add_san_move(n1, b1, "Bxf7+")
    n1, _ = add_san_move(n1, b1, "Kxf7")
    n1, _ = add_san_move(n1, b1, "Qh5+")
    n1, _ = add_san_move(n1, b1, "g6")
    n1, _ = add_san_move(
        n1, b1, "Qxc5",
        "White recovers the piece with queen checks, but Black gains time to strike back in the centre.\n\n"
        "Takeaway: Never move a developed piece twice in the opening to launch an isolated attack before castling and securing the centre. Development with threats is the most effective defense."
    )
    games.append(g1)

    # ----------------------------------------------------
    # Diag 3-2: Morphy Analysis (The Cost of Wasted Tempi)
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Basic Opening Principles - Analysis Comparison",
            "Site": "Mobile (Analysis)",
            "Date": "1855.??.??",
            "Round": "3.02",
            "White": "Analysis",
            "Black": "The Cost of Wasted Tempi",
            "Result": "1-0",
            "FEN": "r1bq2nr/pppp1k1p/6p1/2Q5/3pP3/8/PPP2PPP/RNB1K2R b KQ - 0 9",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "The cost of wasted tempi"
        },
        fen="r1bq2nr/pppp1k1p/6p1/2Q5/3pP3/8/PPP2PPP/RNB1K2R b KQ - 0 9",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Comparison Analysis: The effect of a single tempo.\n\n"
            "This position arises in the analysis after Black mistakenly moves the knight a second time and White sacrifices on f7.\n\n"
            "Notice that Black's kingside knight remains stranded on its original square g8, and Black has zero development to compensate for the displaced king.\n"
            "White has a decisive advantage (+-).\n\n"
            "Takeaway: In open positions, a single lost tempo can be fatal. Failing to develop leaves the king defenseless against direct central breakthrough."
        ),
        csl=["Gg8", "Rc5"],
        cal=["c5d4"]
    )
    games.append(g2)

    # ----------------------------------------------------
    # Diag 3-3: Meek - Morphy (The Black Initiative)
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Basic Opening Principles - Black Takes Initiative",
            "Site": "Mobile",
            "Date": "1855.??.??",
            "Round": "3.03",
            "White": "A. Meek",
            "Black": "Paul Morphy",
            "Result": "0-1",
            "FEN": "r1bq3r/pppp1k1p/2n3p1/2Q5/3pP3/8/PPP2PPP/RNB1K2R b KQ - 0 9",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Exploiting queen exposure with tempo"
        },
        fen="r1bq3r/pppp1k1p/2n3p1/2Q5/3pP3/8/PPP2PPP/RNB1K2R b KQ - 0 9",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Black takes the initiative with tempo.\n\n"
            "In contrast to the faulty variation where the knight sat idle on g8, here the black knight is actively developed on c6. That single tempo transforms the position into a dangerous initiative for Black, using White's exposed queen to accelerate development."
        ),
        csl=["Gc6", "Rc5"],
        cal=["d7d6", "h8e8"]
    )
    b3 = g3.board()
    n3 = g3

    # Shumov's 9...d5!?
    v_d5_b = b3.copy()
    v_d5_n, _ = add_san_move(n3, v_d5_b, "d5!?", "An explosive recommendation to rip open the centre immediately!", cal=["d7d5"], nags=[14])
    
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
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "Bb5+!", "Decisive pin and check!", cal=["d7b5"], nags=[1])
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "Qxb5")
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "Rf8+", cal=["a8f8"], nags=[1])
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "Kg1")
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "Qf2#", "Checkmate!")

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
    v_qd5_n, _ = add_san_move(n3, v_qd5_b, "Qd5+?", "Early queen check loses time.", nags=[2])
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
    n3, _ = add_san_move(n3, b3, "Re8!", "Centralization and kingside mobilization!", cal=["h8e8"], nags=[1])
    n3, _ = add_san_move(
        n3, b3, "Qb3+?",
        "Another wasted queen tempo! White should certainly have castled.\n\n"
        "Takeaway: Use the opponent's prematurely centralized queen as a target to gain rapid tempos for piece development and central pawn breaks.",
        cal=["b5b3"],
        nags=[2]
    )
    games.append(g3)

    # ----------------------------------------------------
    # Diag 3-4: Meek - Morphy (Central Break)
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Basic Opening Principles - Central Break",
            "Site": "Mobile",
            "Date": "1855.??.??",
            "Round": "3.04",
            "White": "A. Meek",
            "Black": "Paul Morphy",
            "Result": "0-1",
            "FEN": "r1bqr3/ppp2k1p/2np2p1/8/3pP3/1Q6/PPP2PPP/RNB1K2R b KQ - 3 11",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Central break against uncastled king"
        },
        fen="r1bqr3/ppp2k1p/2np2p1/8/3pP3/1Q6/PPP2PPP/RNB1K2R b KQ - 3 11",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Central break against the uncastled king.\n\n"
            "White has moved the queen repeatedly, neglecting king safety. "
            "Morphy immediately strikes in the centre with a thematic pawn break, using the pin on the e-file."
        ),
        csl=["Gd5", "Ge4"],
        cal=["d6d5", "e8e4"]
    )
    b4 = g4.board()
    n4 = g4

    # Sideline 11...Be6!?
    v_be6_b = b4.copy()
    v_be6_n, _ = add_san_move(n4, v_be6_b, "Be6!?", "Active development with the initiative.", cal=["c8e6"], nags=[14])
    v_be6_n, _ = add_san_move(v_be6_n, v_be6_b, "Qxb7")
    v_be6_n, _ = add_san_move(v_be6_n, v_be6_b, "Qd7", "Black holds a dangerous lead in development.")

    # Main line 11...d5
    n4, _ = add_san_move(n4, b4, "d5", "Morphy rips open the centre!", cal=["d6d5"])

    # Sideline 12.O-O
    v_o_b2 = b4.copy()
    v_o_n2, _ = add_san_move(n4, v_o_b2, "O-O", "Better was seeking king safety immediately.", nags=[1])
    v_o_n2, _ = add_san_move(v_o_n2, v_o_b2, "Rxe4", "Black retains the initiative with an extra pawn (-/+).", cal=["e8e4"])

    # Game move 12.f3
    n4, _ = add_san_move(n4, b4, "f3", "Weakening more light squares around the king.", cal=["f2f3"])
    n4, _ = add_san_move(
        n4, b4, "Na5!",
        "Driving White's queen away once again!\n\n"
        "Takeaway: When the opponent's king is stuck in the centre and their development lags, blast open the central files immediately, even at the cost of a pawn.",
        cal=["c6a5"],
        nags=[1]
    )
    games.append(g4)

    # ----------------------------------------------------
    # Diag 3-5: Meek - Morphy (Decisive Attack)
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Basic Opening Principles - Decisive Attack",
            "Site": "Mobile",
            "Date": "1855.??.??",
            "Round": "3.05",
            "White": "A. Meek",
            "Black": "Paul Morphy",
            "Result": "0-1",
            "FEN": "r1bqr3/ppp2k1p/6p1/n2p4/3pP3/1Q3P2/PPP3PP/RNB1K2R w KQ - 1 13",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Punishing lag in development"
        },
        fen="r1bqr3/ppp2k1p/6p1/n2p4/3pP3/1Q3P2/PPP3PP/RNB1K2R w KQ - 1 13",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Punishing the lag in development.\n\n"
            "White must choose where to put the queen under attack. "
            "Moving the queen to a3 was the only move to put up stubborn resistance, "
            "whereas the game continuation quickly succumbs to a decisive attack."
        ),
        csl=["Qa3", "Qd3"],
        cal=["b3a3", "b3d3"]
    )
    b5 = g5.board()
    n5 = g5

    # Sideline 13.Qa3
    v_qa3_b = b5.copy()
    v_qa3_n, _ = add_san_move(n5, v_qa3_b, "Qa3", "The only tenacious defense.", cal=["b3a3"])
    
    # 13...Qh4+!?
    v_qh4_b = v_qa3_b.copy()
    v_qh4_n, _ = add_san_move(v_qa3_n, v_qh4_b, "Qh4+!?", "Keeping the white king trapped in the centre!", cal=["d8h4"], nags=[14])
    v_qh4_n, _ = add_san_move(v_qh4_n, v_qh4_b, "g3")
    v_qh4_n, _ = add_san_move(v_qh4_n, v_qh4_b, "Qh3")
    v_qh4_n, _ = add_san_move(v_qh4_n, v_qh4_b, "Qxa5")
    v_qh4_n, _ = add_san_move(v_qh4_n, v_qh4_b, "dxe4")
    
    # Branch a: 16.Qxc7+
    v_qxc7_b = v_qh4_b.copy()
    v_qxc7_n, _ = add_san_move(v_qh4_n, v_qxc7_b, "Qxc7+")
    v_qxc7_n, _ = add_san_move(v_qxc7_n, v_qxc7_b, "Kg8")
    v_qxc7_n, _ = add_san_move(v_qxc7_n, v_qxc7_b, "Qc4+")
    v_qxc7_n, _ = add_san_move(v_qxc7_n, v_qxc7_b, "Be6")
    v_qxc7_n, _ = add_san_move(v_qxc7_n, v_qxc7_b, "Qf1")
    v_qxc7_n, _ = add_san_move(v_qxc7_n, v_qxc7_b, "exf3!")
    v_qxc7_n, _ = add_san_move(v_qxc7_n, v_qxc7_b, "Kd1")
    v_qxc7_n, _ = add_san_move(v_qxc7_n, v_qxc7_b, "f2")
    v_qxc7_n, _ = add_san_move(v_qxc7_n, v_qxc7_b, "Qxf2")
    v_qxc7_n, _ = add_san_move(v_qxc7_n, v_qxc7_b, "Bg4+")
    v_qxc7_n, _ = add_san_move(v_qxc7_n, v_qxc7_b, "Kd2")
    v_qxc7_n, _ = add_san_move(v_qxc7_n, v_qxc7_b, "Re2+", "Black wins decisively (-+).")

    # Branch b: 16.fxe4!?
    v_fxe4_b = v_qh4_b.copy()
    v_fxe4_n, _ = add_san_move(v_qh4_n, v_fxe4_b, "fxe4!?")
    v_fxe4_n, _ = add_san_move(v_fxe4_n, v_fxe4_b, "Rxe4+")
    v_fxe4_n, _ = add_san_move(v_fxe4_n, v_fxe4_b, "Kf2")
    v_fxe4_n, _ = add_san_move(v_fxe4_n, v_fxe4_b, "Bf5!", "Mobilizing the last piece!", cal=["c8f5"], nags=[1])
    v_fxe4_n, _ = add_san_move(v_fxe4_n, v_fxe4_b, "Nd2")
    v_fxe4_n, _ = add_san_move(v_fxe4_n, v_fxe4_b, "Re2+!", cal=["e4e2"], nags=[1])
    v_fxe4_n, _ = add_san_move(v_fxe4_n, v_fxe4_b, "Kxe2")
    v_fxe4_n, _ = add_san_move(v_fxe4_n, v_fxe4_b, "Qg2+")
    v_fxe4_n, _ = add_san_move(v_fxe4_n, v_fxe4_b, "Ke1")
    v_fxe4_n, _ = add_san_move(v_fxe4_n, v_fxe4_b, "Re8#", "Mate! A spectacular victory for full piece mobilization.")

    # Other branch from 13.Qa3: 13...dxe4 14.O-O!
    v_dxe4_b = v_qa3_b.copy()
    v_dxe4_n, _ = add_san_move(v_qa3_n, v_dxe4_b, "dxe4")
    v_dxe4_n, _ = add_san_move(v_dxe4_n, v_dxe4_b, "O-O!", cal=["e1g1"], nags=[1])
    v_dxe4_n, _ = add_san_move(v_dxe4_n, v_dxe4_b, "Nc6")
    v_dxe4_n, _ = add_san_move(v_dxe4_n, v_dxe4_b, "fxe4+")
    v_dxe4_n, _ = add_san_move(v_dxe4_n, v_dxe4_b, "Kg7", "Equal chances (=).")

    # Main game move 13.Qd3?
    n5, _ = add_san_move(n5, b5, "Qd3?", "Fails to resist Morphy's onslaught.", cal=["b3d3"], nags=[2])
    n5, _ = add_san_move(n5, b5, "dxe4")
    n5, _ = add_san_move(n5, b5, "fxe4")
    n5, _ = add_san_move(n5, b5, "Qh4+!", "Preventing White from ever castling!", cal=["d8h4"], nags=[1])
    n5, _ = add_san_move(n5, b5, "g3")
    n5, _ = add_san_move(n5, b5, "Rxe4+", "Morphy sacrifices the exchange to keep the attack burning!", cal=["e8e4"], nags=[1])
    
    # Sideline 16.Be3
    v_be3_b2 = b5.copy()
    v_be3_n2, _ = add_san_move(n5, v_be3_b2, "Be3!!", "White's only theoretical chance to prolong the battle.", nags=[3])
    v_be3_n2, _ = add_san_move(v_be3_n2, v_be3_b2, "Qg4")
    v_be3_n2, _ = add_san_move(v_be3_n2, v_be3_b2, "O-O+")
    v_be3_n2, _ = add_san_move(v_be3_n2, v_be3_b2, "Bf5")
    v_be3_n2, _ = add_san_move(v_be3_n2, v_be3_b2, "Bd2")
    v_be3_n2, _ = add_san_move(v_be3_n2, v_be3_b2, "Nc6")
    v_be3_n2, _ = add_san_move(v_be3_n2, v_be3_b2, "Qb3+")
    v_be3_n2, _ = add_san_move(v_be3_n2, v_be3_b2, "Re6")
    v_be3_n2, _ = add_san_move(v_be3_n2, v_be3_b2, "Qxb7")
    v_be3_n2, _ = add_san_move(v_be3_n2, v_be3_b2, "Rae8", "Black retains powerful attacking pressure (-/+).")

    # Main game move 16.Kf2
    n5, _ = add_san_move(n5, b5, "Kf2", "Leaving the king fatally exposed.", cal=["e1f2"])
    n5, _ = add_san_move(n5, b5, "Qe7")
    n5, _ = add_san_move(n5, b5, "Nd2?!", cal=["b1d2"], nags=[14])
    n5, _ = add_san_move(n5, b5, "Re3!", "Driving the white queen away from defending e2!", cal=["e4e3"], nags=[1])
    n5, _ = add_san_move(n5, b5, "Qb5")
    n5, _ = add_san_move(n5, b5, "c6!", "Calmly deflecting the queen!", cal=["c7c6"], nags=[1])
    n5, _ = add_san_move(
        n5, b5, "Qf1",
        "White's pieces are utterly trapped on the back rank.\n\n"
        "Takeaway: An uncastled king surrounded by uncoordinated pieces cannot survive an open board against fully mobilized rooks and queen."
    )
    games.append(g5)

    # ----------------------------------------------------
    # Diag 3-6: Meek - Morphy (Final Combination)
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Basic Opening Principles - Final Combination",
            "Site": "Mobile",
            "Date": "1855.??.??",
            "Round": "3.06",
            "White": "A. Meek",
            "Black": "Paul Morphy",
            "Result": "0-1",
            "FEN": "r1b5/pp2qk1p/2p3p1/n7/3p4/4r1P1/PPPN1K1P/R1B2Q1R b - - 1 19",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Bringing reserves into battle"
        },
        fen="r1b5/pp2qk1p/2p3p1/n7/3p4/4r1P1/PPPN1K1P/R1B2Q1R b - - 1 19",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Bringing reserves into battle.\n\n"
            "Almost all White's army remains paralyzed on the home rank! "
            "Morphy wraps up the game with an energetic combination, activating his final reserve rook into the attack."
        ),
        csl=["Gh3", "Gf8", "Ra1", "Rc1"],
        cal=["c8h3", "a8f8"]
    )
    b6 = g6.board()
    n6 = g6

    n6, _ = add_san_move(n6, b6, "Bh3!", "Decisive clearance and deflection sacrifice!", cal=["c8h3"], nags=[1])
    
    # Sideline 20.Qxh3
    v_qxh3_b = b6.copy()
    v_qxh3_n, _ = add_san_move(n6, v_qxh3_b, "Qxh3")
    v_qxh3_n, _ = add_san_move(v_qxh3_n, v_qxh3_b, "Re2+")
    
    # Sub-branch 21.Kf3
    v_kf3_b = v_qxh3_b.copy()
    v_kf3_n, _ = add_san_move(v_qxh3_n, v_kf3_b, "Kf3")
    v_kf3_n, _ = add_san_move(v_kf3_n, v_kf3_b, "Qe3+")
    v_kf3_n, _ = add_san_move(v_kf3_n, v_kf3_b, "Kg4")
    v_kf3_n, _ = add_san_move(v_kf3_n, v_kf3_b, "h5+")
    v_kf3_n, _ = add_san_move(v_kf3_n, v_kf3_b, "Kh4")
    v_kf3_n, _ = add_san_move(v_kf3_n, v_kf3_b, "Qe7#", "Checkmate!")

    # Sub-branch 21.Kf1
    v_kf1_b = v_qxh3_b.copy()
    v_kf1_n, _ = add_san_move(v_qxh3_n, v_kf1_b, "Kf1")
    v_kf1_n, _ = add_san_move(v_kf1_n, v_kf1_b, "Re1+")
    v_kf1_n, _ = add_san_move(v_kf1_n, v_kf1_b, "Kg2")
    v_kf1_n, _ = add_san_move(v_kf1_n, v_kf1_b, "Qe2#", "Checkmate!")

    # Game move 20.Qd1
    n6, _ = add_san_move(n6, b6, "Qd1")
    n6, _ = add_san_move(n6, b6, "Rf8!", "Activating the final reserve piece into the assault!", cal=["a8f8"], nags=[1])
    n6, _ = add_san_move(n6, b6, "Nf3")
    n6, _ = add_san_move(
        n6, b6, "Ke8",
        "A calm king move unpinning the rook. White has no defense against the incoming sacrifice on f3 (0-1).\n\n"
        "Takeaway: In an attack, do not rely only on pieces already engaged in battle. Always mobilize your final reserve forces to deliver the decisive blow.",
        cal=["f7e8"]
    )
    games.append(g6)

    # ----------------------------------------------------
    # Diag 3-7: Buecker - Black (Flank Attack Countered)
    # Starts from Move 1 (Author Starting Point Rule)
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Basic Opening Principles - Flank Attack Countered",
            "Site": "Bundesliga",
            "Date": "1993.??.??",
            "Round": "3.07",
            "White": "S. Buecker",
            "Black": "Black",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Central counter-punch against premature flank attack"
        },
        comment=(
            "Struggling against the opponent's ideas: Central counter-strike.\n\n"
            "White launches an unprepared flank attack, creating kingside weaknesses while completely neglecting the centre. "
            "Black immediately counters by striking in the centre, demonstrating the timeless rule: the best response to an unprepared flank attack is an energetic central counter-blow."
        ),
        csl=["Ge5", "Gg4"],
        cal=["e7e5", "d8h4"]
    )
    b7 = g7.board()
    n7 = g7

    n7, _ = add_san_move(n7, b7, "f4", "Bird's Opening.")
    n7, _ = add_san_move(n7, b7, "d5", "Black claims the centre.")
    n7, _ = add_san_move(n7, b7, "b3?!", "Inaccurate fianchetto setup.", nags=[14])
    n7, _ = add_san_move(n7, b7, "Bg4!", "Restraining knight mobilization to f3 and hindering natural development.", cal=["c8g4"], nags=[1])
    n7, _ = add_san_move(n7, b7, "h3?", "Creating kingside weaknesses.", nags=[2])
    n7, _ = add_san_move(n7, b7, "Bh5")
    n7, _ = add_san_move(n7, b7, "g4", "Weakening the kingside even further.")
    n7, _ = add_san_move(n7, b7, "e5!", "A textbook central counter-blow! Striking in the centre while White's flank pushes falter.", cal=["e7e5"], nags=[1])
    
    # Sideline 5.gxh5??
    v_gxh5_b = b7.copy()
    v_gxh5_n, _ = add_san_move(n7, v_gxh5_b, "gxh5??", "Fatal blunder!", nags=[4])
    v_gxh5_n, _ = add_san_move(v_gxh5_n, v_gxh5_b, "Qh4#", "Checkmate along the exposed diagonal!", csl=["Rh4"])

    # Game move 5.Nf3
    n7, _ = add_san_move(n7, b7, "Nf3")
    n7, _ = add_san_move(n7, b7, "e4!", "Pushing the pawn further and forcing White to move an already developed piece a second time!", cal=["e5e4"], nags=[1])
    n7, _ = add_san_move(n7, b7, "e3")
    n7, _ = add_san_move(n7, b7, "Bg6")
    n7, _ = add_san_move(n7, b7, "Ne5")
    n7, _ = add_san_move(n7, b7, "Bd6", "Developing another piece with threats against e5.", cal=["f8d6"])
    n7, _ = add_san_move(n7, b7, "Nxg6")
    n7, _ = add_san_move(n7, b7, "hxg6")
    n7, _ = add_san_move(n7, b7, "Qe2")
    n7, _ = add_san_move(n7, b7, "g5!", "Targeting the weakened white kingside structure!", cal=["g6g5"], nags=[1])
    n7, _ = add_san_move(
        n7, b7, "Qb5+?!",
        "White goes pawn hunting with the queen while hopelessly behind in development.\n\n"
        "Takeaway: Meet an early flank attack with an immediate strike in the centre. Flank pawn pushes without central control create fatal weaknesses.",
        cal=["e2b5"],
        nags=[14]
    )
    games.append(g7)

    # ----------------------------------------------------
    # Diag 3-8: Buecker - Black (Punishing Queen Forays)
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "Basic Opening Principles - Punishing Queen Forays",
            "Site": "Bundesliga",
            "Date": "1993.??.??",
            "Round": "3.08",
            "White": "S. Buecker",
            "Black": "Black",
            "Result": "0-1",
            "FEN": "rn1qk1nr/ppp2pp1/3b4/1Q1p2p1/4pPP1/1P2P2P/P1PP4/RNB1KB1R b KQkq - 1 10",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Sacrificing flank pawns for development"
        },
        fen="rn1qk1nr/ppp2pp1/3b4/1Q1p2p1/4pPP1/1P2P2P/P1PP4/RNB1KB1R b KQkq - 1 10",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Sacrificing flank pawns for rapid mobilization.\n\n"
            "White goes pawn hunting with an early queen check. "
            "Black correctly ignores the queenside pawns to accelerate development and seize open attacking files."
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
    n8, _ = add_san_move(
        n8, b8, "Nf6",
        "Black has brought every single piece into play (-+).\n\n"
        "Takeaway: Never delay development to grab distant flank pawns in the opening. The time gained by the opponent will far outweigh the material."
    )
    games.append(g8)

    # ----------------------------------------------------
    # Diag 3-9: Buecker - Black (Total Mobilization)
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "Basic Opening Principles - Total Mobilization",
            "Site": "Bundesliga",
            "Date": "1993.??.??",
            "Round": "3.09",
            "White": "S. Buecker",
            "Black": "Black",
            "Result": "0-1",
            "FEN": "4rk1r/ppp2pp1/3b1n2/4n3/6Pq/1P2p2P/PBPPB1Q1/RN1K3R w - - 9 18",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Total mobilization crushes uncoordinated defense"
        },
        fen="4rk1r/ppp2pp1/3b1n2/4n3/6Pq/1P2p2P/PBPPB1Q1/RN1K3R w - - 9 18",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Total mobilization.\n\n"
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
    
    # Sideline 21.Kxd2
    v_kxd2_b = b9.copy()
    v_kxd2_n, _ = add_san_move(n9, v_kxd2_b, "Kc1")
    v_kxd2_n, _ = add_san_move(v_kxd2_n, v_kxd2_b, "exd2+")
    v_kxd2_n, _ = add_san_move(v_kxd2_n, v_kxd2_b, "Kxd2", "If the king takes the pawn...")
    v_kxd2_n, _ = add_san_move(v_kxd2_n, v_kxd2_b, "Bf4+", cal=["d6f4"])
    v_kxd2_n, _ = add_san_move(v_kxd2_n, v_kxd2_b, "Ke1")
    v_kxd2_n, _ = add_san_move(v_kxd2_n, v_kxd2_b, "N2g4+")
    v_kxd2_n, _ = add_san_move(v_kxd2_n, v_kxd2_b, "Kd1")
    v_kxd2_n, _ = add_san_move(v_kxd2_n, v_kxd2_b, "Ne3+", "Forking king and queen (-+).")

    # Main line 20.Kc1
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
    n9_end, _ = add_san_move(
        n9, b9, "Kd8",
        "White resigned (0-1) in view of the unstoppable mating assault.\n\n"
        "Takeaway: A completely mobilized army overwhelms an opponent whose rooks remain disconnected and whose king is trapped in the center."
    )
    
    # Resignation sibling variation under 25...Kd8
    v_res_b = b9.copy()
    v_res_n, _ = add_san_move(n9_end, v_res_b, "Qxf7", "Attempting counterplay.")
    v_res_n, _ = add_san_move(v_res_n, v_res_b, "Nc3+", "Discovered check!", cal=["e5c3"], nags=[1])
    v_res_n, _ = add_san_move(v_res_n, v_res_b, "Kb2")
    v_res_n, _ = add_san_move(v_res_n, v_res_b, "Qd4", "Decisive assault concluding in mate (-+).", cal=["h4d4"])

    games.append(g9)

    return games


def build_ch03_book_exercises():
    games = []

    # ----------------------------------------------------
    # Ex 3-1: Sample Game (King Safety Neglected)
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Basic Opening Principles - Book Exercise 01",
            "Site": "Practice",
            "Date": "2008.??.??",
            "Round": "3.10",
            "White": "Black to move",
            "Black": "Exercise 01",
            "Result": "*",
            "FEN": "rnbqk1nr/ppp2ppp/3b4/8/8/2N5/PPPPP1PP/R1BQKBNR b KQkq - 1 4",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "King safety neglected",
            "Difficulty": "★",
            "Points": "1 point"
        },
        fen="rnbqk1nr/ppp2ppp/3b4/8/8/2N5/PPPPP1PP/R1BQKBNR b KQkq - 1 4",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Black to move and deliver forced mate.\n\n"
            "Difficulty: ★ | Pass Mark: 1 point\n"
            "Topic: King safety neglected.\n\n"
            "White has severely compromised the king's diagonal with reckless opening pawn pushes. Punish White at once!"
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
            "Event": "Basic Opening Principles - Book Exercise 02",
            "Site": "Amsterdam",
            "Date": "1927.??.??",
            "Round": "3.11",
            "White": "White to move",
            "Black": "Exercise 02",
            "Result": "*",
            "FEN": "r1bqk2r/pppp1ppp/1bn2n2/8/2BPP3/5N2/PP3PPP/RNBQK2R w KQkq - 1 7",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Central expansion with tempo",
            "Difficulty": "★★★",
            "Points": "3 points"
        },
        fen="r1bqk2r/pppp1ppp/1bn2n2/8/2BPP3/5N2/PP3PPP/RNBQK2R w KQkq - 1 7",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and gain a decisive advantage.\n\n"
            "Difficulty: ★★★ | Pass Mark: 3 points (developing moves earn 1 point, the secondary pawn thrust earns 2 points, the primary central advance earns 3 points)\n"
            "Topic: Central expansion with tempo.\n\n"
            "White has established a classic pawn duo in the centre. "
            "Developing moves earn 1 point. What is the most energetic move to extend White's central dominance with tempo?"
        ),
        csl=["Gd5", "Ge5"],
        cal=["d4d5", "e4e5"]
    )
    b2 = g2.board()
    n2 = g2

    # Main line 7.d5! (3 points)
    n2, _ = add_san_move(n2, b2, "d5!", "3 points! Gaining space and dislodging Black's knight with tempo.", cal=["d4d5"], nags=[1])

    # Sideline 7.Nc3 (1 point)
    v_nc3_b = g2.board()
    v_nc3_n, _ = add_san_move(g2, v_nc3_b, "Nc3", "1 point. Natural piece development.")

    # Sideline 7.O-O (1 point)
    v_oo_b = g2.board()
    v_oo_n, _ = add_san_move(g2, v_oo_b, "O-O", "1 point. King safety.")

    # Sideline 7.Bg5 (1 point)
    v_bg5_b = g2.board()
    v_bg5_n, _ = add_san_move(g2, v_bg5_b, "Bg5", "1 point. Active pin development.")

    # Sideline 7.e5!? (2 points)
    v_e5_b = g2.board()
    v_e5_n, _ = add_san_move(g2, v_e5_b, "e5!?", "2 points. Strong central thrust.", nags=[14])
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "d5!?")
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "exf6")
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "dxc4")
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "d5")
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "Nb4")
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "Qa4+")
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "c6")
    v_e5_n, _ = add_san_move(v_e5_n, v_e5_b, "O-O", "White is clearly better (+-).")
    
    # Sidelines under 7...Ne7
    v_nxe4_b = b2.copy()
    v_nxe4_n, _ = add_san_move(n2, v_nxe4_b, "Nxe4?", "Other moves are no better.", nags=[2])
    v_nxe4_n, _ = add_san_move(v_nxe4_n, v_nxe4_b, "dxc6")
    v_nxe4_n, _ = add_san_move(v_nxe4_n, v_nxe4_b, "Bxf2+")
    v_nxe4_n, _ = add_san_move(v_nxe4_n, v_nxe4_b, "Kf1", "White has a decisive advantage (+-).")

    v_na5_b = b2.copy()
    v_na5_n, _ = add_san_move(n2, v_na5_b, "Na5?", "Passive retreat loses.", nags=[2])
    v_na5_n, _ = add_san_move(v_na5_n, v_na5_b, "Bd3")
    v_na5_n, _ = add_san_move(v_na5_n, v_na5_b, "c6")
    v_na5_n, _ = add_san_move(v_na5_n, v_na5_b, "b4")
    v_na5_n, _ = add_san_move(v_na5_n, v_na5_b, "Ng4")
    v_na5_n, _ = add_san_move(v_na5_n, v_na5_b, "O-O")
    v_na5_n, _ = add_san_move(v_na5_n, v_na5_b, "Nxf2")
    v_na5_n, _ = add_san_move(v_na5_n, v_na5_b, "Rxf2")
    v_na5_n, _ = add_san_move(v_na5_n, v_na5_b, "Bxf2+")
    v_na5_n, _ = add_san_move(v_na5_n, v_na5_b, "Kxf2")
    v_na5_n, _ = add_san_move(v_na5_n, v_na5_b, "Qb6+")
    v_na5_n, _ = add_san_move(v_na5_n, v_na5_b, "Kf1")
    v_na5_n, _ = add_san_move(v_na5_n, v_na5_b, "Qxb4")
    v_na5_n, _ = add_san_move(v_na5_n, v_na5_b, "Qc2", "White has a decisive material advantage (+-).")

    # Main game line 7...Ne7
    n2, _ = add_san_move(n2, b2, "Ne7")
    n2, _ = add_san_move(n2, b2, "e5!", "Pounding the center!", cal=["e4e5"], nags=[1])
    n2, _ = add_san_move(n2, b2, "Ne4?!", "The knight will be attacked here, costing Black even more time.")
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
            "Event": "Basic Opening Principles - Book Exercise 03",
            "Site": "New York",
            "Date": "1857.??.??",
            "Round": "3.12",
            "White": "White to move",
            "Black": "Exercise 03",
            "Result": "*",
            "FEN": "r2qk2r/pp1nbppp/5n2/1BpPp1B1/4P3/2N2Q2/PPP3PP/R3K2R w KQkq - 6 11",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Exploiting pins by opening files",
            "Difficulty": "★★★",
            "Points": "3 points"
        },
        fen="r2qk2r/pp1nbppp/5n2/1BpPp1B1/4P3/2N2Q2/PPP3PP/R3K2R w KQkq - 6 11",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★★★ | Pass Mark: 3 points (castling earns only 1 point)\n"
            "Topic: Exploiting pins by opening files.\n\n"
            "Castling earns only 1 point, allowing Black time to break the pin with a pawn push to a6.\n"
            "How does White immediately exploit the pins and blast open the d-file?"
        ),
        csl=["Gd6", "Rd7"],
        cal=["d5d6", "b5d7", "g5f6"]
    )
    b3 = g3.board()
    n3 = g3

    # Main line 11.d6! (3 points)
    n3, _ = add_san_move(n3, b3, "d6!", "3 points! Ripping open the d-file immediately!", cal=["d5d6"], nags=[1])

    # Sideline 11.O-O-O (1 point)
    v_ooo_b = g3.board()
    v_ooo_n, _ = add_san_move(g3, v_ooo_b, "O-O-O", "1 point only: allowing Black to break the pin.")
    v_ooo_n, _ = add_san_move(v_ooo_n, v_ooo_b, "a6")

    # Sideline 11.O-O (1 point)
    v_oo_b3 = g3.board()
    v_oo_n3, _ = add_san_move(g3, v_oo_b3, "O-O", "1 point only: allowing Black to break the pin.")
    v_oo_n3, _ = add_san_move(v_oo_n3, v_oo_b3, "a6")
    n3, _ = add_san_move(n3, b3, "Bxd6")
    n3, _ = add_san_move(n3, b3, "O-O-O", "Bringing the rook to the open d-file with tempo! White is winning (+-).", cal=["e1c1"], nags=[1])

    # Sideline 12...Be7
    v_be7_b = b3.copy()
    v_be7_n, _ = add_san_move(n3, v_be7_b, "Be7")
    v_be7_n, _ = add_san_move(v_be7_n, v_be7_b, "Bxf6")
    v_be7_n, _ = add_san_move(v_be7_n, v_be7_b, "Bxf6")
    v_be7_n, _ = add_san_move(v_be7_n, v_be7_b, "Rxd7", "Winning a piece (+-).")

    # Sideline 12...Qe7
    v_qe7_b2 = b3.copy()
    v_qe7_n2, _ = add_san_move(n3, v_qe7_b2, "Qe7")
    v_qe7_n2, _ = add_san_move(v_qe7_n2, v_qe7_b2, "Bxf6")
    v_qe7_n2, _ = add_san_move(v_qe7_n2, v_qe7_b2, "gxf6")
    v_qe7_n2, _ = add_san_move(v_qe7_n2, v_qe7_b2, "Nd5")
    v_qe7_n2, _ = add_san_move(v_qe7_n2, v_qe7_b2, "Qe6")
    v_qe7_n2, _ = add_san_move(v_qe7_n2, v_qe7_b2, "Nxf6+", "Winning decisively (+-).")

    # Game continuation 12...Qe7 13.Bxd7+
    n3, _ = add_san_move(n3, b3, "Qe7")
    n3, _ = add_san_move(n3, b3, "Bxd7+", cal=["b5d7"], nags=[1])
    n3, _ = add_san_move(n3, b3, "Kxd7")
    n3, _ = add_san_move(n3, b3, "Nb5", "Dominating the pinned position! White wins decisive material (1-0).", cal=["c3b5"], nags=[1])
    games.append(g3)

    # ----------------------------------------------------
    # Ex 3-4: P. Morphy - A. Morphy, New Orleans match 1849
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Basic Opening Principles - Book Exercise 04",
            "Site": "New Orleans",
            "Date": "1849.??.??",
            "Round": "3.13",
            "White": "White to move",
            "Black": "Exercise 04",
            "Result": "*",
            "FEN": "r3k1nr/pppq1ppp/1b2b3/n7/3P4/B1NB1N2/P4PPP/R2Q1RK1 w kq - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Opening lines against king in centre",
            "Difficulty": "★★★",
            "Points": "3 points"
        },
        fen="r3k1nr/pppq1ppp/1b2b3/n7/3P4/B1NB1N2/P4PPP/R2Q1RK1 w kq - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★★★ | Pass Mark: 3 points (quiet centralization earns 1 point, the bishop pin earns 2 points, the central pawn break earns 3 points)\n"
            "Topic: Opening lines against king in centre.\n\n"
            "Black has delayed development and kept the king in the centre. "
            "How does White smash open the central files?"
        ),
        csl=["Gd5", "Ge1"],
        cal=["d4d5", "f1e1"]
    )
    b4 = g4.board()
    n4 = g4

    # Main line 1.d5! (3 points)
    n4, _ = add_san_move(n4, b4, "d5!", "3 points! Sacrificing the pawn to blow open the e-file!", cal=["d4d5"], nags=[1])

    # Sideline 1.Re1 (1 point)
    v_re1_b = g4.board()
    v_re1_n, _ = add_san_move(g4, v_re1_b, "Re1", "1 point. Black breaks the pin by castling queenside.")
    v_re1_n, _ = add_san_move(v_re1_n, v_re1_b, "O-O-O")

    # Sideline 1.Bb5!? (2 points)
    v_bb5_b = g4.board()
    v_bb5_n, _ = add_san_move(g4, v_bb5_b, "Bb5!?", "2 points. Active pinning try.", nags=[14])
    v_bb5_n, _ = add_san_move(v_bb5_n, v_bb5_b, "c6")
    v_bb5_n, _ = add_san_move(v_bb5_n, v_bb5_b, "d5!")
    v_bb5_n, _ = add_san_move(v_bb5_n, v_bb5_b, "cxb5")
    v_bb5_n, _ = add_san_move(v_bb5_n, v_bb5_b, "Ne5!", "White has a strong attack.")
    
    # Sideline 1...Bg4
    v_bg4_b = b4.copy()
    v_bg4_n, _ = add_san_move(n4, v_bg4_b, "Bg4")
    v_bg4_n, _ = add_san_move(v_bg4_n, v_bg4_b, "Qe1+")
    v_bg4_n, _ = add_san_move(v_bg4_n, v_bg4_b, "Ne7")
    v_bg4_n, _ = add_san_move(v_bg4_n, v_bg4_b, "Ne5", "White has a winning attack (+-).")

    # Sideline 1...O-O-O
    v_ooo_b2 = b4.copy()
    v_ooo_n2, _ = add_san_move(n4, v_ooo_b2, "O-O-O")
    v_ooo_n2, _ = add_san_move(v_ooo_n2, v_ooo_b2, "Ne5")
    v_ooo_n2, _ = add_san_move(v_ooo_n2, v_ooo_b2, "Qe8")
    v_ooo_n2, _ = add_san_move(v_ooo_n2, v_ooo_b2, "dxe6")
    v_ooo_n2, _ = add_san_move(v_ooo_n2, v_ooo_b2, "Qxe6")
    v_ooo_n2, _ = add_san_move(v_ooo_n2, v_ooo_b2, "Re1", "White wins decisively (+-).")

    # Main line 1...Bxd5
    n4, _ = add_san_move(n4, b4, "Bxd5")
    n4, _ = add_san_move(n4, b4, "Nxd5", cal=["c3d5"])
    n4, _ = add_san_move(n4, b4, "Qxd5")
    n4, _ = add_san_move(n4, b4, "Re1+", "Check on the open e-file! Black is lost.", cal=["f1e1"], nags=[1])
    
    # Sub-branch 3...Kd7
    v_kd7_b = b4.copy()
    v_kd7_n, _ = add_san_move(n4, v_kd7_b, "Kd7")
    v_kd7_n, _ = add_san_move(v_kd7_n, v_kd7_b, "Bb5+", "Winning the queen (+-).")

    # Main line 3...Kd8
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
            "Event": "Basic Opening Principles - Book Exercise 05",
            "Site": "Birmingham",
            "Date": "1858.??.??",
            "Round": "3.14",
            "White": "White to move",
            "Black": "Exercise 05",
            "Result": "*",
            "FEN": "rnb1k2r/ppp2p1p/3p4/8/3PqB2/8/PPP2KP1/R2Q1B1R w kq - 0 13",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Exploiting the unsafe central king",
            "Difficulty": "★★",
            "Points": "2 points"
        },
        fen="rnb1k2r/ppp2p1p/3p4/8/3PqB2/8/PPP2KP1/R2Q1B1R w kq - 0 13",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★★ | Pass Mark: 2 points\n"
            "Topic: Exploiting the unsafe central king.\n\n"
            "Black has hunted pawns with the queen and left the king stranded on e8. "
            "How does White launch a decisive direct assault?"
        ),
        csl=["Gb5", "Ge8"],
        cal=["f1b5", "h1e1"]
    )
    b5 = g5.board()
    n5 = g5

    n5, _ = add_san_move(n5, b5, "Bb5+!", "2 points! Check with development, preventing Black from defending calmly.", cal=["f1b5"], nags=[1])
    
    # Sidelines under 13...Kf8
    v_c6_b = b5.copy()
    v_c6_n, _ = add_san_move(n5, v_c6_b, "c6")
    v_c6_n, _ = add_san_move(v_c6_n, v_c6_b, "Re1", "Pinning and winning the queen (+-).")

    v_kd8_b = b5.copy()
    v_kd8_n, _ = add_san_move(n5, v_kd8_b, "Kd8")
    v_kd8_n, _ = add_san_move(v_kd8_n, v_kd8_b, "Bg5+", "Decisive assault (+-).")

    # Main line 13...Kf8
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
    # Ex 3-6: Armando - Black, Innsbruck 1977
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Basic Opening Principles - Book Exercise 06",
            "Site": "World Junior Ch, Innsbruck",
            "Date": "1977.??.??",
            "Round": "3.15",
            "White": "Black to move",
            "Black": "Exercise 06",
            "Result": "*",
            "FEN": "r2qkb1r/5p1p/p1np4/1p1Npb2/8/N4Q2/PPP2PPP/R3KB1R b KQkq - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Dynamic tactical counter-strike",
            "Difficulty": "★★★",
            "Points": "3 points"
        },
        fen="r2qkb1r/5p1p/p1np4/1p1Npb2/8/N4Q2/PPP2PPP/R3KB1R b KQkq - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Black to move and seize the initiative.\n\n"
            "Difficulty: ★★★ | Pass Mark: 3 points (2 points for move, 1 bonus point for evaluating the counter-check)\n"
            "Topic: Dynamic tactical counter-strike.\n\n"
            "White's queen on f3 creates tactical complications. Find the dynamic blow for Black!"
        ),
        csl=["Gd4", "Rc7"],
        cal=["c6d4", "d5c7"]
    )
    b6 = g6.board()
    n6 = g6

    n6, _ = add_san_move(n6, b6, "Nd4!", "2 points! Central counter-punch threatening both the queen and c2 fork.", cal=["c6d4"], nags=[1])
    
    # Sideline 2.Nf6+
    v_nf6_b = b6.copy()
    v_nf6_n, _ = add_san_move(n6, v_nf6_b, "Nf6+")
    v_nf6_n, _ = add_san_move(v_nf6_n, v_nf6_b, "Ke7")
    v_nf6_n, _ = add_san_move(v_nf6_n, v_nf6_b, "Nd5+")
    v_nf6_n, _ = add_san_move(v_nf6_n, v_nf6_b, "Ke6!", "Black retains a decisive plus (-/+).")

    # Main line 2.Nc7+
    n6, _ = add_san_move(n6, b6, "Nc7+", "Take 1 bonus point if you evaluated this counter-check!")
    n6, _ = add_san_move(n6, b6, "Qxc7")
    n6, _ = add_san_move(n6, b6, "Qxa8+")
    n6, _ = add_san_move(n6, b6, "Ke7")
    
    # Sideline 4.c3
    v_c3_b = b6.copy()
    v_c3_n, _ = add_san_move(n6, v_c3_b, "c3")
    v_c3_n, _ = add_san_move(v_c3_n, v_c3_b, "b4!")
    v_c3_n, _ = add_san_move(v_c3_n, v_c3_b, "cxb4")
    v_c3_n, _ = add_san_move(v_c3_n, v_c3_b, "Qb6", "Black has a crushing attack (-+).")

    # Main line 4.Rd1?!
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
    # Ex 3-7: J. Van der Wiel - Black, Telechess 1978
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Basic Opening Principles - Book Exercise 07",
            "Site": "Telechess Olympiad",
            "Date": "1978.??.??",
            "Round": "3.16",
            "White": "Black to move",
            "Black": "Exercise 07",
            "Result": "*",
            "FEN": "r5k1/1b2qpbp/3p4/1B2p3/1N6/2P2P2/1P4PP/3QK2R b K - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Preventing the opponent from castling",
            "Difficulty": "★★★",
            "Points": "3 points"
        },
        fen="r5k1/1b2qpbp/3p4/1B2p3/1N6/2P2P2/1P4PP/3QK2R b K - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Black to move and seize the initiative.\n\n"
            "Difficulty: ★★★ | Pass Mark: 3 points (the pawn thrust earns 1 point, the central counter-strike earns 3 points)\n"
            "Topic: Preventing the opponent from castling.\n\n"
            "White has not yet castled. How can Black prevent White from castling and seize the initiative?"
        ),
        csl=["Gd5", "Ge1"],
        cal=["d6d5", "e7c5"]
    )
    b7 = g7.board()
    n7 = g7

    # Main line 1...d5! (3 points)
    n7, _ = add_san_move(n7, b7, "d5!", "3 points! Controlling the central squares and preventing kingside castling.", cal=["d6d5"], nags=[1])

    # Sideline 1...e4 (1 point)
    v_e4_b = g7.board()
    v_e4_n, _ = add_san_move(g7, v_e4_b, "e4", "1 point. White castles and regains control of the long diagonal.")
    v_e4_n, _ = add_san_move(v_e4_n, v_e4_b, "O-O")
    v_e4_n, _ = add_san_move(v_e4_n, v_e4_b, "exf3")
    v_e4_n, _ = add_san_move(v_e4_n, v_e4_b, "Bc6")

    # Sideline 1...Bxf3?
    v_bxf3_b = g7.board()
    v_bxf3_n, _ = add_san_move(g7, v_bxf3_b, "Bxf3?", "Mistake: White retains the advantage.", nags=[2])
    v_bxf3_n, _ = add_san_move(v_bxf3_n, v_bxf3_b, "gxf3")
    v_bxf3_n, _ = add_san_move(v_bxf3_n, v_bxf3_b, "Qh4+")
    v_bxf3_n, _ = add_san_move(v_bxf3_n, v_bxf3_b, "Ke2")
    v_bxf3_n, _ = add_san_move(v_bxf3_n, v_bxf3_b, "e4")
    v_bxf3_n, _ = add_san_move(v_bxf3_n, v_bxf3_b, "Bc6", "White is clearly better (+-).")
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
            "Event": "Basic Opening Principles - Book Exercise 08",
            "Site": "Leipzig Olympiad",
            "Date": "1960.??.??",
            "Round": "3.17",
            "White": "White to move",
            "Black": "Exercise 08",
            "Result": "*",
            "FEN": "r2qk2r/2nbpp1p/p2p1bp1/2pP4/P1p5/2N5/1PP1BPPP/R1BQ1RK1 w kq - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Preventing opponent's castling",
            "Difficulty": "★★",
            "Points": "2 points"
        },
        fen="r2qk2r/2nbpp1p/p2p1bp1/2pP4/P1p5/2N5/1PP1BPPP/R1BQ1RK1 w kq - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and gain a clear advantage.\n\n"
            "Difficulty: ★★ | Pass Mark: 2 points (pawn recapture earns 1 point, the bishop blockade earns 2 points)\n"
            "Topic: Preventing opponent's castling.\n\n"
            "White has the chance to permanently prevent Black from castling. "
            "Capturing the c4-pawn earns only 1 point because Black can castle kingside to safety. "
            "Find the correct strategic move!"
        ),
        csl=["Gh6", "Gf8"],
        cal=["c1h6"]
    )
    b8 = g8.board()
    n8 = g8

    # Main line 1.Bh6! (2 points)
    n8, _ = add_san_move(n8, b8, "Bh6!", "2 points! Dominating the f8 square and locking Black's king in the middle (+-).", cal=["c1h6"], nags=[1])

    # Sideline 1.Bxc4 (1 point)
    v_bxc4_b = g8.board()
    v_bxc4_n, _ = add_san_move(g8, v_bxc4_b, "Bxc4", "1 point only: Black brings the king to safety.")
    v_bxc4_n, _ = add_san_move(v_bxc4_n, v_bxc4_b, "O-O", "Black is fine.")
    games.append(g8)

    # ----------------------------------------------------
    # Ex 3-9: P. Morphy - 'Allies', Paris Opera 1858
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "Basic Opening Principles - Book Exercise 09",
            "Site": "Paris Opera",
            "Date": "1858.??.??",
            "Round": "3.18",
            "White": "White to move",
            "Black": "Exercise 09",
            "Result": "*",
            "FEN": "rn2kb1r/p3qppp/2p2n2/1p2p1B1/2B1P3/1QN5/PPP2PPP/R3K2R w KQkq - 0 10",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "The immortal Opera Game sacrifice",
            "Difficulty": "★★★",
            "Points": "3 points"
        },
        fen="rn2kb1r/p3qppp/2p2n2/1p2p1B1/2B1P3/1QN5/PPP2PPP/R3K2R w KQkq - 0 10",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★★★ | Pass Mark: 3 points (quiet bishop retreat earns 1 point, the knight sacrifice earns 3 points)\n"
            "Topic: Sacrificial assault against the uncastled king.\n\n"
            "The world-famous Opera Game position! White has dynamic superiority.\n"
            "Find the piece sacrifice that shatters Black's barrier!"
        ),
        csl=["Gb5", "Ge8"],
        cal=["c3b5", "c4b5"]
    )
    b9 = g9.board()
    n9 = g9

    # Main line 10.Nxb5! (3 points)
    n9, _ = add_san_move(n9, b9, "Nxb5!", "3 points! The immortal Opera knight sacrifice!", cal=["c3b5"], nags=[1])

    # Sideline 10.Be2 (1 point)
    v_be2_b3 = g9.board()
    v_be2_n3, _ = add_san_move(g9, v_be2_b3, "Be2", "1 point only: modest retreat gives equal chances (=).")
    v_be2_n3, _ = add_san_move(v_be2_n3, v_be2_b3, "Qb4", "Black challenges queens.")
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
    # Ex 3-10: White - Khatib, Tunis 1979
    # ----------------------------------------------------
    g10 = create_game(
        headers={
            "Event": "Basic Opening Principles - Book Exercise 10",
            "Site": "Tunis Interzonal",
            "Date": "1979.??.??",
            "Round": "3.19",
            "White": "White to move",
            "Black": "Exercise 10",
            "Result": "*",
            "FEN": "r1b1qrk1/p2n2pp/1ppbpn2/3p1p2/2PP4/3N1NP1/PPQ1PPBP/R1B2RK1 w - - 0 12",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Direct central breakthrough",
            "Difficulty": "★★★",
            "Points": "3 points"
        },
        fen="r1b1qrk1/p2n2pp/1ppbpn2/3p1p2/2PP4/3N1NP1/PPQ1PPBP/R1B2RK1 w - - 0 12",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win material.\n\n"
            "Difficulty: ★★★ | Pass Mark: 3 points (developing the bishop earns 1 point, the central pawn capture earns 3 points)\n"
            "Topic: Direct central breakthrough.\n\n"
            "Black has just weakened the pawn chain with a premature move. Always calculate forcing captures and checks first.\n"
            "How does White immediately win material?"
        ),
        csl=["Gd5", "Gc6"],
        cal=["c4d5", "c2c6"]
    )
    b10 = g10.board()
    n10 = g10

    # Main line 12.cxd5! (3 points)
    n10, _ = add_san_move(n10, b10, "cxd5!", "3 points! Striking the central chain.", cal=["c4d5"], nags=[1])

    # Sideline 12.Bf4 (1 point)
    v_bf4_b = g10.board()
    v_bf4_n, _ = add_san_move(g10, v_bf4_b, "Bf4", "1 point only: positional move, but White can win a pawn immediately!")
    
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
    # Ex 3-11: Khatib - Black, Tunis 1979
    # ----------------------------------------------------
    g11 = create_game(
        headers={
            "Event": "Basic Opening Principles - Book Exercise 11",
            "Site": "Tunis Interzonal",
            "Date": "1979.??.??",
            "Round": "3.20",
            "White": "Black to move",
            "Black": "Exercise 11",
            "Result": "*",
            "FEN": "r1b1k2r/pp2qppp/2np1n2/2pPp3/2P5/P1PBPN2/2Q2PPP/R1B1K2R b KQkq - 0 10",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Fighting for the initiative",
            "Difficulty": "★★",
            "Points": "2 points"
        },
        fen="r1b1k2r/pp2qppp/2np1n2/2pPp3/2P5/P1PBPN2/2Q2PPP/R1B1K2R b KQkq - 0 10",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Black to move and seize the initiative.\n\n"
            "Difficulty: ★★ | Pass Mark: 2 points\n"
            "Topic: Fighting for the initiative.\n\n"
            "White pushed the d-pawn attacking Black's knight. Retreating passively gives White the upper hand.\n"
            "Find the energetic counter-attack!"
        ),
        csl=["Ge4", "Gf3"],
        cal=["e5e4", "e4d3"]
    )
    b11 = g11.board()
    n11 = g11

    # Main line 10...e4! (2 points)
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
            "Event": "Basic Opening Principles - Book Exercise 12",
            "Site": "Wroclaw",
            "Date": "1972.??.??",
            "Round": "3.21",
            "White": "White to move",
            "Black": "Exercise 12",
            "Result": "*",
            "FEN": "rnb2k1r/pppp1ppp/5n2/8/5N1q/2P2B2/PPP1QP1P/R1B1K2R w KQ - 6 11",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Energetic assault against uncastled king",
            "Difficulty": "★★★",
            "Points": "3 points"
        },
        fen="rnb2k1r/pppp1ppp/5n2/8/5N1q/2P2B2/PPP1QP1P/R1B1K2R w KQ - 6 11",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★★★ | Pass Mark: 3 points (developing the bishop earns 2 points, the queen attack earns 3 points)\n"
            "Topic: Energetic assault against uncastled king.\n\n"
            "White has a huge lead in development and must strike before Black mobilizes. "
            "Developing the bishop earns 2 points. What is the most energetic move threatening devastating tactical blows?"
        ),
        csl=["Gc4", "Ge6"],
        cal=["e2c4", "f4e6"]
    )
    b12 = g12.board()
    n12 = g12

    # Main line 11.Qc4! (3 points)
    n12, _ = add_san_move(n12, b12, "Qc4!", "3 points! Threatening a discovered attack on e6 to win the black queen.", cal=["e2c4"], nags=[1])

    # Sideline 11.Be3 (2 points)
    v_be3_b = g12.board()
    v_be3_n, _ = add_san_move(g12, v_be3_b, "Be3", "2 points. Simple rapid mobilization, preparing queenside castling.")
    
    # Sideline 11...Ng4
    v_ng4_b = b12.copy()
    v_ng4_n, _ = add_san_move(n12, v_ng4_b, "Ng4")
    v_ng4_n, _ = add_san_move(v_ng4_n, v_ng4_b, "Bxg4")
    v_ng4_n, _ = add_san_move(v_ng4_n, v_ng4_b, "Qxg4")
    v_ng4_n, _ = add_san_move(v_ng4_n, v_ng4_b, "Qxc7")
    v_ng4_n, _ = add_san_move(v_ng4_n, v_ng4_b, "Nc6")
    v_ng4_n, _ = add_san_move(v_ng4_n, v_ng4_b, "Qd6+")
    v_ng4_n, _ = add_san_move(v_ng4_n, v_ng4_b, "Kg8")
    v_ng4_n, _ = add_san_move(v_ng4_n, v_ng4_b, "Be3", "White is clearly winning (+-).")

    # Main game line 11...g5
    n12, _ = add_san_move(n12, b12, "g5")
    n12, _ = add_san_move(n12, b12, "Qxc7", cal=["c4c7"])
    n12, _ = add_san_move(n12, b12, "Na6")
    n12, _ = add_san_move(n12, b12, "Qd6+", cal=["c7d6"], nags=[1])
    n12, _ = add_san_move(n12, b12, "Kg7")
    n12, _ = add_san_move(n12, b12, "Be3", cal=["c1e3"])
    n12, _ = add_san_move(n12, b12, "Re8")
    n12_end, _ = add_san_move(n12, b12, "O-O-O", "White's king is safe, and Black's position collapses.", cal=["e1c1"], nags=[1])
    
    # Resignation sibling variation under 15.O-O-O
    v_gxf4_b = b12.copy()
    v_gxf4_n, _ = add_san_move(n12_end, v_gxf4_b, "gxf4", "Black resigned, because capturing the knight leads to mate.")
    v_gxf4_n, _ = add_san_move(v_gxf4_n, v_gxf4_b, "Rhg1+", cal=["h1g1"], nags=[1])
    v_gxf4_n, _ = add_san_move(v_gxf4_n, v_gxf4_b, "Kh8")
    v_gxf4_n, _ = add_san_move(v_gxf4_n, v_gxf4_b, "Bd4", "Decisive pin!", cal=["e3d4"], nags=[1])
    v_gxf4_n, _ = add_san_move(v_gxf4_n, v_gxf4_b, "Re6")
    v_gxf4_n, _ = add_san_move(v_gxf4_n, v_gxf4_b, "Qf8#", "Checkmate!", csl=["Rf8"])

    games.append(g12)

    return games


def get_all_ch03_games():
    """Return all games for Chapter 3: Theory + Book Exercises + Lichess Exercises."""
    theory = build_ch03_theory()
    book_ex = build_ch03_book_exercises()
    lic_ex = process_lichess_exercises(
        "chapters/yusupov_fundamentals_1/Chapter03_Basic_opening_principles/lichess_exercises.json",
        3,
        "Basic Opening Principles"
    )
    return theory, book_ex, lic_ex


if __name__ == "__main__":
    theory, book_ex, lic_ex = get_all_ch03_games()
    all_games = theory + book_ex + lic_ex
    print(f"Chapter 3: {len(theory)} Theory + {len(book_ex)} Book + {len(lic_ex)} Lichess = {len(all_games)} Total")
    assert len(theory) == 9, f"Expected 9 theory, got {len(theory)}"
    assert len(book_ex) == 12, f"Expected 12 book, got {len(book_ex)}"
    assert len(lic_ex) == 24, f"Expected 24 lichess, got {len(lic_ex)}"
    assert len(all_games) == 45, f"Expected 45 total, got {len(all_games)}"

    # 1. Write Chapter Master in chapters/
    ch_path = "chapters/yusupov_fundamentals_1/Chapter03_Basic_opening_principles/Chapter03_Basic_opening_principles.pgn"
    with open(ch_path, "w", encoding="utf-8") as f:
        for g in all_games:
            f.write(str(g) + "\n\n")
    print(f"Wrote {len(all_games)} games to {ch_path}")

    # 2. Write Chapter Master in PGN Database/
    db_path = "PGN Database/yusupov_fundamentals_1/Chapter03_Basic_opening_principles.pgn"
    with open(db_path, "w", encoding="utf-8") as f:
        for g in all_games:
            f.write(str(g) + "\n\n")
    print(f"Wrote {len(all_games)} games to {db_path}")

    # 3. Write modular sub-PGNs
    t_path = "PGN Database/yusupov_fundamentals_1/modules/Chapter03_Theory.pgn"
    with open(t_path, "w", encoding="utf-8") as f:
        for g in theory:
            f.write(str(g) + "\n\n")
    print(f"Wrote {len(theory)} games to {t_path}")

    b_path = "PGN Database/yusupov_fundamentals_1/modules/Chapter03_Book_Exercises.pgn"
    with open(b_path, "w", encoding="utf-8") as f:
        for g in book_ex:
            f.write(str(g) + "\n\n")
    print(f"Wrote {len(book_ex)} games to {b_path}")

    l_path = "PGN Database/yusupov_fundamentals_1/modules/Chapter03_Lichess_Exercises.pgn"
    with open(l_path, "w", encoding="utf-8") as f:
        for g in lic_ex:
            f.write(str(g) + "\n\n")
    print(f"Wrote {len(lic_ex)} games to {l_path}")

    print("ALL CHAPTER 3 PGN FILES SYNCHRONIZED SUCCESSFULLY!")
