"""
Chapter 15: Combinations - Complete PGN Generator (Curriculum Standard Compliant)
Course: Build Up Your Chess 1: The Fundamentals
Course ID: yusupov_fundamentals_1
Total Games: 44 (8 Theory Examples + 12 Book Exercises + 24 Lichess Exercises)
Strictly adheres to Curriculum Standards:
- Zero hidden moves in comments (all variations playable)
- Mainline-first rule on all games and exercises
- Standard headers (no 'Chapter XX:' prefix, no [Chapter] tag)
- Author names replaced neutrally (Artur Yusupov -> White / Black)
- Rich pedagogical theory and 22-point scoring guide on Exercise 12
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


def build_ch15_theory():
    theory_games = []

    # ----------------------------------------------------
    # Diag 15-1: N. Short -- C. Lutz, Budapest 2003
    # ----------------------------------------------------
    h1 = {
        "Event": "Combinations - Example 01",
        "Site": "Budapest",
        "Date": "2003.??.??",
        "Round": "15.01",
        "White": "N. Short",
        "Black": "C. Lutz",
        "Result": "1-0",
        "FEN": "3b1kr1/3p1p1R/q1rP4/3R2P1/4QP2/PK6/1P6/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Forcing Mating Attack"
    }
    c1 = (
        "Combinations: Forcing Mating Attack.\n"
        "Position given as a starting diagram.\n\n"
        "By a combination we mean a sequence of forcing moves with a specific goal, grounded in tactics. "
        "A sacrifice is almost invariably present. The aim of a combination need not simply be mate; "
        "it can also be winning material, stalemate, or promoting a pawn.\n\n"
        "What is most important of all is that the opponent is enticed into a forced sequence of moves "
        "and has to follow through to the end of the variations.\n\n"
        "In this example, White calculates a decisive mating assault against the uncastled king."
    )
    g1 = create_game(h1, fen=h1["FEN"], comment=c1, csl=["Gf7", "Gf5"], cal=["h7f7", "e4f5"])
    b1 = g1.board()

    # Mainline: 1.Rxf7+! Kxf7 2.Qf5+ Kg7 3.Qxd7+ Kg6 4.Qe6+ 1-0
    n1, _ = add_san_move(g1, b1, "Rxf7+!", "Sacrificing the rook to expose the black king!", cal=["h7f7"], nags=[1])
    n1, _ = add_san_move(n1, b1, "Kxf7")
    n1, _ = add_san_move(n1, b1, "Qf5+", "Checking with decisive tempo.", cal=["e4f5"])

    # Sideline 2...Ke8
    b_var = b1.copy()
    n_var, _ = add_san_move(n1, b_var, "Ke8", "Defending on the back rank.")
    n_var, _ = add_san_move(n_var, b_var, "Re5+", cal=["d5e5"])
    n_var, _ = add_san_move(n_var, b_var, "Be7")
    n_var, _ = add_san_move(n_var, b_var, "Rxe7+", cal=["e5e7"])
    n_var, _ = add_san_move(n_var, b_var, "Kd8")
    add_san_move(n_var, b_var, "Qxd7#", "Forced checkmate!", csl=["Rd7"])

    # Mainline continuation 2...Kg7
    n1, _ = add_san_move(n1, b1, "Kg7")
    n1, _ = add_san_move(n1, b1, "Qxd7+", "White recaptures with check.", cal=["f5d7"])

    # Sideline 3...Be7
    b_var2 = b1.copy()
    n_var2, _ = add_san_move(n1, b_var2, "Be7", "Interposing the bishop.")
    n_var2, _ = add_san_move(n_var2, b_var2, "Qxe7+", cal=["d7e7"])
    n_var2, _ = add_san_move(n_var2, b_var2, "Kh8")
    n_var2, _ = add_san_move(n_var2, b_var2, "Qf6+", cal=["e7f6"])
    n_var2, _ = add_san_move(n_var2, b_var2, "Rg7")
    n_var2, _ = add_san_move(n_var2, b_var2, "Qf8+", cal=["f6f8"])

    # Sub-branch 6...Rg8
    b_sub_rg8 = b_var2.copy()
    n_sub_rg8, _ = add_san_move(n_var2, b_sub_rg8, "Rg8", "Retreating the rook.")
    add_san_move(n_sub_rg8, b_sub_rg8, "Qh6#", "Mate!", csl=["Rh6"])

    n_var2, _ = add_san_move(n_var2, b_var2, "Kh7")
    n_var2, _ = add_san_move(n_var2, b_var2, "g6+", cal=["g5g6"])

    # Sub-branch 7...Kxg6
    b_sub_kxg6 = b_var2.copy()
    n_sub_kxg6, _ = add_san_move(n_var2, b_sub_kxg6, "Kxg6")
    add_san_move(n_sub_kxg6, b_sub_kxg6, "Rg5+", "Decisive rook check leading to mate (+-).", cal=["d5g5"])

    # Sub-branch 7...Rxg6
    b_sub_rxg6 = b_var2.copy()
    n_sub_rxg6, _ = add_san_move(n_var2, b_sub_rxg6, "Rxg6")
    add_san_move(n_sub_rxg6, b_sub_rxg6, "Rh5+", "Followed by mate (+-).", cal=["d5h5"])

    n_var2, _ = add_san_move(n_var2, b_var2, "Kh6")
    n_var2, _ = add_san_move(n_var2, b_var2, "Qh8+", cal=["f8h8"])
    n_var2, _ = add_san_move(n_var2, b_var2, "Kxg6")
    n_var2, _ = add_san_move(n_var2, b_var2, "Qh5+", "Driving the king into the open.", cal=["h8h5"])
    n_var2, _ = add_san_move(n_var2, b_var2, "Kf6")
    add_san_move(n_var2, b_var2, "Qf5#", "Checkmate!", csl=["Rf5"])

    # Mainline continuation 3...Kg6
    n1, _ = add_san_move(n1, b1, "Kg6")
    n1, _ = add_san_move(n1, b1, "Qe6+!", "Black resigned in view of inevitable mate (+-).", cal=["d7e6"], nags=[1])

    # Resignation refutations
    b_res1 = b1.copy()
    n_res1, _ = add_san_move(n1, b_res1, "Kh5", "Trying to escape forward.")
    n_res1, _ = add_san_move(n_res1, b_res1, "Qh3+", cal=["e6h3"])
    n_res1, _ = add_san_move(n_res1, b_res1, "Kg6")
    n_res1, _ = add_san_move(n_res1, b_res1, "Qh6+", cal=["h3h6"])
    n_res1, _ = add_san_move(n_res1, b_res1, "Kf7")
    n_res1, _ = add_san_move(n_res1, b_res1, "Rf5+", cal=["d5f5"])
    n_res1, _ = add_san_move(n_res1, b_res1, "Ke8")
    add_san_move(n_res1, b_res1, "Qe6#", "Checkmate!", csl=["Re6"])

    b_res2 = b1.copy()
    n_res2, _ = add_san_move(n1, b_res2, "Bf6", "Blocking with the bishop.")
    n_res2, _ = add_san_move(n_res2, b_res2, "Qf5+", cal=["e6f5"])
    n_res2, _ = add_san_move(n_res2, b_res2, "Kh5")
    n_res2, _ = add_san_move(n_res2, b_res2, "Qh3+", cal=["f5h3"])
    n_res2, _ = add_san_move(n_res2, b_res2, "Kg6")
    n_res2, _ = add_san_move(n_res2, b_res2, "Qh6+", cal=["h3h6"])
    n_res2, _ = add_san_move(n_res2, b_res2, "Kf7")
    n_res2, _ = add_san_move(n_res2, b_res2, "Qxf6+", cal=["h6f6"])
    n_res2, _ = add_san_move(n_res2, b_res2, "Ke8")
    add_san_move(n_res2, b_res2, "Qe7#", "Checkmate!", csl=["Re7"])

    theory_games.append(g1)

    # ----------------------------------------------------
    # Diag 15-2: J. Polgar -- F. Berkes, Budapest 2003
    # ----------------------------------------------------
    h2 = {
        "Event": "Combinations - Example 02",
        "Site": "Budapest",
        "Date": "2003.??.??",
        "Round": "15.02",
        "White": "J. Polgar",
        "Black": "F. Berkes",
        "Result": "1-0",
        "FEN": "1r1q1r2/pbpnbpk1/1p2p1p1/6P1/3PBQP1/5N2/PPP2P2/2KR3R w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Rook Sacrifice for Open File"
    }
    c2 = (
        "Combinations: Rook Sacrifice for Open File.\n"
        "Position given as a starting diagram.\n\n"
        "White sacrifices a whole rook to bring the queen onto the open h-file with devastating tempo.\n\n"
        "In a combination, always calculate active moves first: checks, captures, and direct threats!"
    )
    g2 = create_game(h2, fen=h2["FEN"], comment=c2, csl=["Gh7", "Gh2"], cal=["h1h7", "f4h2"])
    b2 = g2.board()

    # Mainline: 1.Rh7+! Kxh7 2.Qh2+ Kg8 3.Rh1! Bxg5+ 4.Nxg5 Qxg5+ 5.f4 Qxf4+ 6.Qxf4 Bxe4 7.Qxe4 1-0
    n2, _ = add_san_move(g2, b2, "Rh7+!", "The spectacular thematic sacrifice!", cal=["h1h7"], nags=[1])
    n2, _ = add_san_move(n2, b2, "Kxh7")
    n2, _ = add_san_move(n2, b2, "Qh2+", "Transferring the queen with check.", cal=["f4h2"])

    # Sideline 2...Kg7
    b_var = b2.copy()
    n_var, _ = add_san_move(n2, b_var, "Kg7", "Remaining on the g-file is even worse.")
    add_san_move(n_var, b_var, "Qh6#", "Checkmate!", csl=["Rh6"])

    n2, _ = add_san_move(n2, b2, "Kg8")
    n2, _ = add_san_move(
        n2, b2, "Rh1!",
        "Threatening checkmate on h8 or h7. Black must surrender the queen to prevent mate.",
        cal=["d1h1"], nags=[1]
    )
    n2, _ = add_san_move(n2, b2, "Bxg5+")
    n2, _ = add_san_move(n2, b2, "Nxg5", cal=["f3g5"])

    # Sideline 4...Kg7
    b_var2 = b2.copy()
    n_var2, _ = add_san_move(n2, b_var2, "Kg7", "Trying to flee.")
    n_var2, _ = add_san_move(n_var2, b_var2, "Nxe6+!", "Decisive breakthrough!", cal=["g5e6"], nags=[1])
    n_var2, _ = add_san_move(n_var2, b_var2, "fxe6")
    n_var2, _ = add_san_move(n_var2, b_var2, "Qh7+", cal=["h2h7"])
    n_var2, _ = add_san_move(n_var2, b_var2, "Kf6")
    n_var2, _ = add_san_move(n_var2, b_var2, "g5+!", cal=["g4g5"], nags=[1])
    n_var2, _ = add_san_move(n_var2, b_var2, "Kxg5")
    add_san_move(n_var2, b_var2, "Qh4#", "Checkmate!", csl=["Rh4"])

    n2, _ = add_san_move(n2, b2, "Qxg5+")
    n2, _ = add_san_move(n2, b2, "f4")
    n2, _ = add_san_move(n2, b2, "Qxf4+")
    n2, _ = add_san_move(n2, b2, "Qxf4")
    n2, _ = add_san_move(n2, b2, "Bxe4")

    # Sideline 7.Qh6?? blunder
    b_bad7 = b2.copy()
    n_bad7, _ = add_san_move(n2, b_bad7, "Qh6", "Blunder trying to deliver mate prematurely!")
    add_san_move(n_bad7, b_bad7, "Bxh1", "Black captures the rook and wins (-+).")

    n2, _ = add_san_move(
        n2, b2, "Qxe4",
        "White has a decisive material and positional advantage (+-) (1-0).",
        cal=["f4e4"]
    )
    theory_games.append(g2)

    # ----------------------------------------------------
    # Diag 15-3: Enit -- Effel, Correspondence 1957
    # ----------------------------------------------------
    h3 = {
        "Event": "Combinations - Example 03",
        "Site": "Correspondence",
        "Date": "1957.??.??",
        "Round": "15.03",
        "White": "Enit",
        "Black": "Effel",
        "Result": "1/2-1/2",
        "FEN": "1r4k1/R5p1/6Pp/5p2/5P2/3pnP1q/5Q2/6K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Stalemate Combination"
    }
    c3 = (
        "Combinations: Stalemate Combination.\n"
        "Position given as a starting diagram.\n\n"
        "The goal of a combination is not solely mate; saving a lost game via stalemate is an equally beautiful objective.\n"
        "White is faced with imminent mate on g2 or h1. A lovely drawing combination saves the half point!"
    )
    g3 = create_game(h3, fen=h3["FEN"], comment=c3, csl=["Ga8", "Ga2"], cal=["a7a8", "f2a2"])
    b3 = g3.board()

    # Mainline: 1.Ra8! Rxa8 2.Qa2+!! Rxa2 1/2-1/2
    n3, _ = add_san_move(g3, b3, "Ra8!", "Deflecting Black's rook!", cal=["a7a8"], nags=[1])
    n3, _ = add_san_move(n3, b3, "Rxa8")
    n3, _ = add_san_move(n3, b3, "Qa2+!!", "Checking while forcing stalemate!", cal=["f2a2"], nags=[3])

    # Sideline 2...Kf8??
    b_var = b3.copy()
    n_var, _ = add_san_move(n3, b_var, "Kf8", "Attempting to decline the queen sacrifice.")
    add_san_move(n_var, b_var, "Qf7#", "Punishing checkmate!", csl=["Rf7"])

    n3, _ = add_san_move(n3, b3, "Rxa2", "Stalemate! The white king has no legal moves (=).")
    theory_games.append(g3)

    # ----------------------------------------------------
    # Diag 15-4: A. Alekhine -- V. Mikenas, Kemeri 1937
    # ----------------------------------------------------
    h4 = {
        "Event": "Combinations - Example 04",
        "Site": "Kemeri",
        "Date": "1937.??.??",
        "Round": "15.04",
        "White": "A. Alekhine",
        "Black": "V. Mikenas",
        "Result": "0-1",
        "FEN": "2rr2k1/1p2ppbp/6p1/pP1nPb2/4N1q1/P4NP1/1B2QP1P/R3R2K b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Active Moves in Tactics"
    }
    c4 = (
        "Combinations: Active Moves in Tactics.\n"
        "Position given as a starting diagram.\n\n"
        "In a combination, calculate active moves first: checks, captures, and threats.\n"
        "In the game, Black played the modest bishop exchange and obtained only a small advantage. "
        "Black missed the immediate combinational refutation!"
    )
    g4 = create_game(h4, fen=h4["FEN"], comment=c4, csl=["Gc2", "Gf3"], cal=["c8c2", "g4f3"])
    b4 = g4.board()

    # Mainline FIRST (The winning combination: 1...Rc2!):
    n4, _ = add_san_move(
        g4, b4, "Rc2!",
        "An explosive deflection attacking the queen!",
        cal=["c8c2"], nags=[1]
    )
    n4, _ = add_san_move(n4, b4, "Qxc2")
    n4, _ = add_san_move(n4, b4, "Qxf3+", "Decisive capture with check!", cal=["g4f3"])
    n4, _ = add_san_move(n4, b4, "Kg1")
    n4, _ = add_san_move(n4, b4, "Bh3!", "Unstoppable mate threat on g2 (-+).", cal=["g7h3"], nags=[1])
    n4, _ = add_san_move(n4, b4, "Nf6+")
    n4, _ = add_san_move(n4, b4, "Nxf6", "Winning immediately as White cannot avert mate on g2 (0-1).")

    # Sideline: In the game Black played 1...Bxe4?!
    b_game = g4.board()
    n_game, _ = add_san_move(
        g4, b_game, "Bxe4?!",
        "In the game Black played this and obtained only a small advantage.",
        nags=[6]
    )
    add_san_move(n_game, b_game, "Qxe4", "White stays in the game (+=).")

    theory_games.append(g4)

    # ----------------------------------------------------
    # Diag 15-5: N. Krogius -- G. Lisitsin, Leningrad 1951
    # ----------------------------------------------------
    h5 = {
        "Event": "Combinations - Example 05",
        "Site": "Leningrad",
        "Date": "1951.??.??",
        "Round": "15.05",
        "White": "N. Krogius",
        "Black": "G. Lisitsin",
        "Result": "0-1",
        "FEN": "6k1/2r1q1n1/4pR1Q/p2pP1Pp/7P/1r6/1P6/1K3R2 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Checks Take Highest Priority"
    }
    c5 = (
        "Combinations: Checks Take Highest Priority.\n"
        "Position given as a starting diagram.\n\n"
        "Of course, the highest priority has to be given to checks. "
        "In this position, Black found a forced win through consecutive checks."
    )
    g5 = create_game(h5, fen=h5["FEN"], comment=c5, csl=["Gb2", "Gb4"], cal=["b3b2", "e7b4"])
    b5 = g5.board()

    # Mainline: 1...Rxb2+! 2.Kxb2 Qb4+ 3.Ka1 Qa3+ 4.Kb1 Rb7+ 5.Kc2 Rb2+ 6.Kd1 Qa1# 0-1
    n5, _ = add_san_move(g5, b5, "Rxb2+!", "Forcing the king out into the open!", cal=["b3b2"], nags=[1])
    n5, _ = add_san_move(n5, b5, "Kxb2")
    n5, _ = add_san_move(n5, b5, "Qb4+", "Driving the king into the corner.", cal=["e7b4"])

    # Sideline 3.Ka2
    b_var = b5.copy()
    n_var, _ = add_san_move(n5, b_var, "Ka2", "Stepping to a2.")
    n_var, _ = add_san_move(n_var, b_var, "Rc2+", cal=["c7c2"])
    n_var, _ = add_san_move(n_var, b_var, "Ka1")
    add_san_move(n_var, b_var, "Qb2#", "Checkmate!", csl=["Rb2"])

    n5, _ = add_san_move(n5, b5, "Ka1")
    n5, _ = add_san_move(n5, b5, "Qa3+", cal=["b4a3"])
    n5, _ = add_san_move(n5, b5, "Kb1")
    n5, _ = add_san_move(n5, b5, "Rb7+", cal=["c7b7"])
    n5, _ = add_san_move(n5, b5, "Kc2")
    n5, _ = add_san_move(n5, b5, "Rb2+", cal=["b7b2"])
    n5, _ = add_san_move(n5, b5, "Kd1")
    n5, _ = add_san_move(n5, b5, "Qa1#", "Checkmate! (0-1).", csl=["Ra1"])
    theory_games.append(g5)

    # ----------------------------------------------------
    # Diag 15-6: Kofman -- Kotlerman, Ukrainian Ch 1947
    # ----------------------------------------------------
    h6 = {
        "Event": "Combinations - Example 06",
        "Site": "Ukrainian Ch",
        "Date": "1947.??.??",
        "Round": "15.06",
        "White": "Kofman",
        "Black": "Kotlerman",
        "Result": "1-0",
        "FEN": "7r/p1rbpk2/3q1p2/3P4/1p2QNPp/1P5P/P1P2R1K/4R3 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Attack and Demolition of King"
    }
    c6 = (
        "Combinations: Attack and Demolition of King.\n"
        "Position given as a starting diagram.\n\n"
        "In order to achieve the goal of the combination, you often have to accept temporary material losses. "
        "When this is the case, you should not break off your calculation of lines too soon. "
        "The position can only be evaluated when there are no more active moves left.\n\n"
        "White has a strong attack and demolishes the king's shelter with an energetic rook interference."
    )
    g6 = create_game(h6, fen=h6["FEN"], comment=c6, csl=["Gg6", "Ge6"], cal=["e4g6", "e1e6"])
    b6 = g6.board()

    # Mainline: 1.Qg6+ Kf8 2.Re6!! Qc5 3.Rxf6+! exf6 4.Qxf6+ Kg8 5.Qg6+ Kf8 6.Ne6+ Ke7 7.Qf6+ Kd6 8.Nf4+ Be6 9.Qxe6#
    n6, _ = add_san_move(g6, b6, "Qg6+", cal=["e4g6"])
    n6, _ = add_san_move(n6, b6, "Kf8")
    n6, _ = add_san_move(n6, b6, "Re6!!", "An energetic interference and attack against the black queen!", cal=["e1e6"], nags=[3])

    # Sideline 2...Bxe6
    b_var = b6.copy()
    n_var, _ = add_san_move(n6, b_var, "Bxe6", "Capturing the rook.")
    add_san_move(n_var, b_var, "dxe6", "Black cannot defend against mate on f7 (+-).", cal=["d5e6"])

    n6, _ = add_san_move(n6, b6, "Qc5")
    n6, _ = add_san_move(n6, b6, "Rxf6+!", "Demolishing the defensive pawn barrier!", cal=["f2f6"], nags=[1])
    n6, _ = add_san_move(n6, b6, "exf6")
    n6, _ = add_san_move(n6, b6, "Qxf6+", cal=["g6f6"])

    # Sideline 4...Ke8
    b_var2 = b6.copy()
    n_var2, _ = add_san_move(n6, b_var2, "Ke8", "Escaping toward the center.")
    add_san_move(n_var2, b_var2, "Qxh8+", "Winning the rook with check (+-).", cal=["f6h8"])

    n6, _ = add_san_move(n6, b6, "Kg8")
    n6, _ = add_san_move(n6, b6, "Qg6+", cal=["f6g6"])
    n6, _ = add_san_move(n6, b6, "Kf8")
    n6, _ = add_san_move(n6, b6, "Ne6+", cal=["f4e6"])
    n6, _ = add_san_move(n6, b6, "Ke7")
    n6, _ = add_san_move(n6, b6, "Qf6+", cal=["g6f6"])

    # Sideline 7...Ke8
    b_var3 = b6.copy()
    n_var3, _ = add_san_move(n6, b_var3, "Ke8", "Fleeing to e8.")
    add_san_move(n_var3, b_var3, "Ng7#", "Smothered checkmate!", csl=["Rg7"])

    n6, _ = add_san_move(n6, b6, "Kd6")
    n6, _ = add_san_move(n6, b6, "Nf4+", cal=["e6f4"])
    n6, _ = add_san_move(n6, b6, "Be6")
    n6, _ = add_san_move(n6, b6, "Qxe6#", "Checkmate! (1-0).", csl=["Re6"])
    theory_games.append(g6)

    # ----------------------------------------------------
    # Diag 15-7: J. Capablanca -- A. Alekhine, Buenos Aires 1927
    # ----------------------------------------------------
    h7 = {
        "Event": "Combinations - Example 07",
        "Site": "Buenos Aires",
        "Date": "1927.??.??",
        "Round": "15.07",
        "White": "J. Capablanca",
        "Black": "A. Alekhine",
        "Result": "0-1",
        "FEN": "1R6/4qp1k/1p4p1/2p1r3/P2p3P/3Q2P1/1P3P2/6K1 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Pursuing the Attack"
    }
    c7 = (
        "Combinations: Pursuing the Attack.\n"
        "Position given as a starting diagram.\n\n"
        "Do not break off calculations prematurely when material is sacrificed. "
        "Follow the active moves to their conclusion. Try to attack the opposing pieces!"
    )
    g7 = create_game(h7, fen=h7["FEN"], comment=c7, csl=["Gc7", "Gc6"], cal=["e7c7", "c7c6"])
    b7 = g7.board()

    # Mainline: 1...Qc7! 2.Rf8 Kg7! 3.Ra8 Re1+ 4.Kh2 Qc6 0-1
    n7, _ = add_san_move(g7, b7, "Qc7!", "Attacking the rook!", cal=["e7c7"], nags=[1])

    # Sideline 2.Qb3
    b_var = b7.copy()
    n_var, _ = add_san_move(n7, b_var, "Qb3", "Counterattacking the f7-pawn.")
    n_var, _ = add_san_move(n_var, b_var, "Qxb8")
    n_var, _ = add_san_move(n_var, b_var, "Qxf7+")
    add_san_move(n_var, b_var, "Kh6", "Black escapes all checks and remains a full rook ahead (-+).")

    # Sideline 2.Ra8
    b_var2 = b7.copy()
    n_var2, _ = add_san_move(n7, b_var2, "Ra8", "Retreating the rook.")
    add_san_move(
        n_var2, b_var2, "Qc6",
        "Attacking the rook and preparing rook check on e1 (-+).",
        cal=["c7c6"]
    )

    n7, _ = add_san_move(n7, b7, "Rf8")
    n7, _ = add_san_move(n7, b7, "Kg7!", "Attacking the rook again!", cal=["h7g7"], nags=[1])
    n7, _ = add_san_move(n7, b7, "Ra8")

    # Sideline move order: 3...Qc6
    b_var3 = b7.copy()
    add_san_move(n7, b_var3, "Qc6", "Alternative move order (-+).")

    n7, _ = add_san_move(n7, b7, "Re1+", cal=["e5e1"])
    n7, _ = add_san_move(n7, b7, "Kh2")
    n7, _ = add_san_move(
        n7, b7, "Qc6",
        "Creating a double attack on the a8-rook and checkmate on h1 (-+) (0-1).",
        cal=["c7c6"], csl=["Ga8", "Gh1"]
    )
    theory_games.append(g7)

    # ----------------------------------------------------
    # Diag 15-8: Em. Lasker -- V. Ragozin, Moscow 1936
    # ----------------------------------------------------
    h8 = {
        "Event": "Combinations - Example 08",
        "Site": "Moscow",
        "Date": "1936.??.??",
        "Round": "15.08",
        "White": "Em. Lasker",
        "Black": "V. Ragozin",
        "Result": "0-1",
        "FEN": "2r3k1/1q3p1p/p2R2p1/bp6/6P1/P6P/1PP2QP1/5BK1 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Pin and Skewer Decoy"
    }
    c8 = (
        "Combinations: Pin and Skewer Decoy.\n"
        "Position given as a starting diagram.\n\n"
        "Ragozin coordinates his pieces to exploit tactical geometry against the white queen and rook.\n\n"
        "Coach's Note: A combination frequently begins with a violent clearance or deflection sacrifice. "
        "By giving up material, you seize tempi and force the opponent's king or heavy pieces onto indefensible coordinates. "
        "Always calculate checks, captures, and threats first, and never break off your calculation until all forcing responses are exhausted."
    )
    g8 = create_game(h8, fen=h8["FEN"], comment=c8, csl=["Gc7", "Gc5"], cal=["a5c7", "e7c5"])
    b8 = g8.board()

    # Mainline: 1...Bc7! 2.Rf6 Bd8! 3.Rd6 Be7 4.Rb6 Qxb6! 5.Qxb6 Bc5+ 0-1
    n8, _ = add_san_move(g8, b8, "Bc7!", "Attacking the rook and clearing the a5-square.", cal=["a5c7"], nags=[1])
    n8, _ = add_san_move(n8, b8, "Rf6", "The rook must protect the b6-square!")
    n8, _ = add_san_move(n8, b8, "Bd8!", "Decisive retreat to d8.", cal=["c7d8"], nags=[1])
    n8, _ = add_san_move(n8, b8, "Rd6")
    n8, _ = add_san_move(n8, b8, "Be7", cal=["d8e7"])
    n8, _ = add_san_move(n8, b8, "Rb6")
    n8, _ = add_san_move(n8, b8, "Qxb6!", "Decisive exchange sacrifice!", cal=["b7b6"], nags=[1])
    n8, _ = add_san_move(n8, b8, "Qxb6")
    n8, _ = add_san_move(n8, b8, "Bc5+", "Decisive skewer winning the queen and a won ending (-+) (0-1).", cal=["e7c5"])
    theory_games.append(g8)

    return theory_games


def build_ch15_exercises():
    exercises = []

    # ----------------------------------------------------
    # Ex 15-1: Ljutov -- M. Botvinnik, Leningrad 1925
    # ----------------------------------------------------
    h1 = {
        "Event": "Combinations - Exercise 01",
        "Site": "Leningrad",
        "Date": "1925.??.??",
        "Round": "15.09",
        "White": "Ljutov",
        "Black": "M. Botvinnik",
        "Result": "0-1",
        "FEN": "8/p5kp/1p3p2/6p1/8/1P3QPK/P2N4/6q1 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Decisive Queen Hunt"
    }
    c1 = (
        "Exercise 15-1 (2 Stars / 2 Points)\n"
        "Position given as a starting diagram.\n\n"
        "Black to move. Find the decisive combination!"
    )
    g1 = create_game(h1, fen=h1["FEN"], comment=c1, csl=["Gh5", "Gh1"], cal=["h7h5", "g1h1"])
    b1 = g1.board()

    # Mainline FIRST: 1...h5! 2.Qxh5 Qh1+ 3.Kg4 Qd1+ 4.Nf3 Qd7#
    n1, _ = add_san_move(g1, b1, "h5!", "The only winning preparatory move! (1 point)", cal=["h7h5"], nags=[1])

    # Sideline 2.g4
    b_g4 = b1.copy()
    n_g4, _ = add_san_move(n1, b_g4, "g4")
    n_g4, _ = add_san_move(n_g4, b_g4, "hxg4+")
    n_g4, _ = add_san_move(n_g4, b_g4, "Qxg4")
    n_g4, _ = add_san_move(n_g4, b_g4, "Qh1+")
    n_g4, _ = add_san_move(n_g4, b_g4, "Kg3")
    add_san_move(n_g4, b_g4, "Qe1+", "Black is winning (-+).")

    n1, _ = add_san_move(n1, b1, "Qxh5")
    n1, _ = add_san_move(n1, b1, "Qh1+", cal=["g1h1"])
    n1, _ = add_san_move(n1, b1, "Kg4")
    n1, _ = add_san_move(n1, b1, "Qd1+", cal=["h1d1"])
    n1, _ = add_san_move(n1, b1, "Nf3")
    n1, _ = add_san_move(n1, b1, "Qd7#", "Checkmate! (1 point). (2 points total).", csl=["Rd7"])

    # Sideline blunder on move 1: 1...g4+??
    b_bad = g1.board()
    n_bad, _ = add_san_move(g1, b_bad, "g4+??", "Blunder! White captures with check.", nags=[4])
    add_san_move(n_bad, b_bad, "Qxg4+", "White captures with check and wins (+-).")

    exercises.append(g1)

    # ----------------------------------------------------
    # Ex 15-2: A. Alekhine -- Freyman, New York 1924
    # ----------------------------------------------------
    h2 = {
        "Event": "Combinations - Exercise 02",
        "Site": "New York",
        "Date": "1924.??.??",
        "Round": "15.10",
        "White": "A. Alekhine",
        "Black": "Freyman",
        "Result": "1-0",
        "FEN": "6k1/pr3ppp/1p3qn1/5NQ1/2p5/8/P4PPP/4R1K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Back-Rank Deflection"
    }
    c2 = (
        "Exercise 15-2 (2 Stars / 2 Points)\n"
        "Position given as a starting diagram.\n\n"
        "White to move. Find the combination!"
    )
    g2 = create_game(h2, fen=h2["FEN"], comment=c2, csl=["Ge8", "Gh6"], cal=["e1e8", "f5h6"])
    b2 = g2.board()

    # Mainline: 1.Re8+! Nf8 2.Nh6+! Qxh6 3.Rxf8+! Kxf8 4.Qd8#
    n2, _ = add_san_move(g2, b2, "Re8+!", "Forcing back-rank deflection! (1 point)", cal=["e1e8"], nags=[1])
    n2, _ = add_san_move(n2, b2, "Nf8")
    n2, _ = add_san_move(n2, b2, "Nh6+!", "Exploiting the pin on the g-file!", cal=["f5h6"], nags=[1])
    n2, _ = add_san_move(n2, b2, "Qxh6")
    n2, _ = add_san_move(n2, b2, "Rxf8+!", "Deflecting the king away!", cal=["e8f8"], nags=[1])
    n2, _ = add_san_move(n2, b2, "Kxf8")
    n2, _ = add_san_move(n2, b2, "Qd8#", "Checkmate! (1 point). (2 points total).", csl=["Rd8"])
    exercises.append(g2)

    # ----------------------------------------------------
    # Ex 15-3: O. Duras -- R. Spielmann, Vienna 1907
    # ----------------------------------------------------
    h3 = {
        "Event": "Combinations - Exercise 03",
        "Site": "Vienna",
        "Date": "1907.??.??",
        "Round": "15.11",
        "White": "O. Duras",
        "Black": "R. Spielmann",
        "Result": "1-0",
        "FEN": "2k1r3/2p2pp1/1n6/N1q3Pp/Pn6/4B3/4QP1P/1K1R4 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Rook Deflection on d8"
    }
    c3 = (
        "Exercise 15-3 (1 Star / 1 Point)\n"
        "Position given as a starting diagram.\n\n"
        "White to move. Find the decisive combination!"
    )
    g3 = create_game(h3, fen=h3["FEN"], comment=c3, csl=["Gd8", "Gc5"], cal=["d1d8", "e3c5"])
    b3 = g3.board()

    # Mainline: 1.Rd8+! (1 point). Black resigned.
    n3, _ = add_san_move(g3, b3, "Rd8+!", "Decisive rook deflection! (1 point). Black resigned.", cal=["d1d8"], nags=[1])

    # Refutations
    b_rxd8 = b3.copy()
    n_rxd8, _ = add_san_move(n3, b_rxd8, "Rxd8")
    add_san_move(n_rxd8, b_rxd8, "Bxc5", "Winning the queen (+-).", cal=["e3c5"])

    b_kxd8 = b3.copy()
    n_kxd8, _ = add_san_move(n3, b_kxd8, "Kxd8")
    add_san_move(n_kxd8, b_kxd8, "Nb7+", "Forking king and queen (+-).", cal=["a5b7"])

    exercises.append(g3)

    # ----------------------------------------------------
    # Ex 15-4: J. Mieses -- C. Von Bardeleben, Barmen 1905
    # ----------------------------------------------------
    h4 = {
        "Event": "Combinations - Exercise 04",
        "Site": "Barmen",
        "Date": "1905.??.??",
        "Round": "15.12",
        "White": "J. Mieses",
        "Black": "C. Von Bardeleben",
        "Result": "1-0",
        "FEN": "k5r1/p4b2/2P5/5p2/3P1P2/4QBrq/P5P1/4R1K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Deflection and Pawn Promotion"
    }
    c4 = (
        "Exercise 15-4 (2 Stars / 2 Points)\n"
        "Position given as a starting diagram.\n\n"
        "White to move. Find the combination!"
    )
    g4 = create_game(h4, fen=h4["FEN"], comment=c4, csl=["Ge8", "Gc7"], cal=["e3e8", "c6c7"])
    b4 = g4.board()

    # Mainline FIRST: 1.Qe8+! Rxe8 2.Rxe8+ Bxe8 3.c7+ Rxf3 4.c8=Q#
    n4, _ = add_san_move(g4, b4, "Qe8+!", "Decisive queen sacrifice! (1 point)", cal=["e3e8"], nags=[1])
    n4, _ = add_san_move(n4, b4, "Rxe8")
    n4, _ = add_san_move(n4, b4, "Rxe8+", cal=["e1e8"])
    n4, _ = add_san_move(n4, b4, "Bxe8")
    n4, _ = add_san_move(n4, b4, "c7+", cal=["c6c7"])
    n4, _ = add_san_move(n4, b4, "Rxf3")
    n4, _ = add_san_move(n4, b4, "c8=Q#", "Checkmate! (1 point). (2 points total).", csl=["Rc8"])

    # Alternative solution move order: 1.c7+!
    b_c7 = g4.board()
    n_c7, _ = add_san_move(g4, b_c7, "c7+!", "Alternative move order (also 1 point).", cal=["c6c7"], nags=[1])
    n_c7, _ = add_san_move(n_c7, b_c7, "Rxf3")
    n_c7, _ = add_san_move(n_c7, b_c7, "Qe8+!", cal=["e3e8"], nags=[1])
    n_c7, _ = add_san_move(n_c7, b_c7, "Rxe8")
    n_c7, _ = add_san_move(n_c7, b_c7, "Rxe8+")
    n_c7, _ = add_san_move(n_c7, b_c7, "Kb7")
    add_san_move(n_c7, b_c7, "c8=Q+", "White wins (+-).")

    # Passive try sideline: 1.Re2?
    b_re2 = g4.board()
    n_re2, _ = add_san_move(g4, b_re2, "Re2?", "Passive defense that fails tactically.", nags=[2])
    add_san_move(n_re2, b_re2, "Rxf3", "Black wins (-+).")

    exercises.append(g4)

    # ----------------------------------------------------
    # Ex 15-5: E. Bogoljubow -- Monticelli, San Remo 1930
    # ----------------------------------------------------
    h5 = {
        "Event": "Combinations - Exercise 05",
        "Site": "San Remo",
        "Date": "1930.??.??",
        "Round": "15.13",
        "White": "E. Bogoljubow",
        "Black": "Monticelli",
        "Result": "0-1",
        "FEN": "2k2r2/2p5/1pq5/p1p1n3/P1P4B/1R4Pp/2Q1R3/6K1 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Rook Sacrifice for Mate"
    }
    c5 = (
        "Exercise 15-5 (2 Stars / 2 Points)\n"
        "Position given as a starting diagram.\n\n"
        "Black to move. Find the winning combination!"
    )
    g5 = create_game(h5, fen=h5["FEN"], comment=c5, csl=["Gf1", "Gh1"], cal=["f8f1", "c6h1"])
    b5 = g5.board()

    # Mainline FIRST: 1...Rf1+! 2.Kxf1 Qh1+ 3.Kf2 Ng4#
    n5, _ = add_san_move(g5, b5, "Rf1+!", "Decisive clearance and deflection! (2 points)", cal=["f8f1"], nags=[1])
    n5, _ = add_san_move(n5, b5, "Kxf1")
    n5, _ = add_san_move(n5, b5, "Qh1+", cal=["c6h1"])
    n5, _ = add_san_move(n5, b5, "Kf2")
    n5, _ = add_san_move(n5, b5, "Ng4#", "Checkmate! (2 points total).", csl=["Rg4"])

    # Sideline blunder: 1...Qh1+??
    b_bad = g5.board()
    n_bad, _ = add_san_move(g5, b_bad, "Qh1+??", "Premature! White captures on h3 and survives.", nags=[4])
    n_bad, _ = add_san_move(n_bad, b_bad, "Kxh1")
    n_bad, _ = add_san_move(n_bad, b_bad, "Rf1+")
    n_bad, _ = add_san_move(n_bad, b_bad, "Kh2")
    n_bad, _ = add_san_move(n_bad, b_bad, "Ng4+")
    add_san_move(n_bad, b_bad, "Kxh3", "White captures on h3 and wins (+-).")

    exercises.append(g5)

    # ----------------------------------------------------
    # Ex 15-6: Riemann -- S. Tarrasch, Leipzig 1883
    # ----------------------------------------------------
    h6 = {
        "Event": "Combinations - Exercise 06",
        "Site": "Leipzig",
        "Date": "1883.??.??",
        "Round": "15.14",
        "White": "Riemann",
        "Black": "S. Tarrasch",
        "Result": "0-1",
        "FEN": "6k1/ppp3pp/8/8/8/2Nqn1QP/PP4PK/5r1R b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Knight Deflection on g4"
    }
    c6 = (
        "Exercise 15-6 (2 Stars / 2 Points)\n"
        "Position given as a starting diagram.\n\n"
        "Black to move. Find the combination!"
    )
    g6 = create_game(h6, fen=h6["FEN"], comment=c6, csl=["Gg4", "Gd6"], cal=["e3g4", "d3d6"])
    b6 = g6.board()

    # Mainline FIRST: 1...Ng4+! 2.Qxg4 Qd6+ 3.g3 Qd2+ 4.Ne2 Rf2+ 5.Kg1 Qe1#
    n6, _ = add_san_move(g6, b6, "Ng4+!", "Splendid knight sacrifice! (1 point)", cal=["e3g4"], nags=[1])

    # Sideline 2.hxg4
    b_hxg4 = b6.copy()
    n_hxg4, _ = add_san_move(n6, b_hxg4, "hxg4")
    n_hxg4, _ = add_san_move(n_hxg4, b_hxg4, "Rxh1+")
    n_hxg4, _ = add_san_move(n_hxg4, b_hxg4, "Kxh1")
    add_san_move(n_hxg4, b_hxg4, "Qxg3", "Winning easily (-+).")

    n6, _ = add_san_move(n6, b6, "Qxg4")
    n6, _ = add_san_move(n6, b6, "Qd6+", cal=["d3d6"])

    # Sideline 3.Qg3
    b_qg3 = b6.copy()
    n_qg3, _ = add_san_move(n6, b_qg3, "Qg3")
    add_san_move(n_qg3, b_qg3, "Rxh1+", "Winning (-+).")

    n6, _ = add_san_move(n6, b6, "g3")
    n6, _ = add_san_move(n6, b6, "Qd2+", cal=["d6d2"])

    # Sideline 4.Qe2
    b_qe2 = b6.copy()
    n_qe2, _ = add_san_move(n6, b_qe2, "Qe2")
    add_san_move(n_qe2, b_qe2, "Rf2+", "Winning (-+).")

    n6, _ = add_san_move(n6, b6, "Ne2")
    n6, _ = add_san_move(n6, b6, "Rf2+", cal=["f1f2"])
    n6, _ = add_san_move(n6, b6, "Kg1")
    n6, _ = add_san_move(n6, b6, "Qe1#", "Checkmate! (1 point). (2 points total).", csl=["Re1"])

    # Sideline blunder on move 1: 1...Nd1??
    b_bad = g6.board()
    n_bad, _ = add_san_move(g6, b_bad, "Nd1??", "Blunder!", nags=[4])
    n_bad, _ = add_san_move(n_bad, b_bad, "Qxd3")
    n_bad, _ = add_san_move(n_bad, b_bad, "Rxh1+")
    add_san_move(n_bad, b_bad, "Kg3", "White escapes and wins (+-).")

    exercises.append(g6)

    # ----------------------------------------------------
    # Ex 15-7: G. Siegel -- V. Mikhalevski, Neuchatel 1996
    # ----------------------------------------------------
    h7 = {
        "Event": "Combinations - Exercise 07",
        "Site": "Neuchatel",
        "Date": "1996.??.??",
        "Round": "15.15",
        "White": "G. Siegel",
        "Black": "V. Mikhalevski",
        "Result": "0-1",
        "FEN": "8/4bk1p/pQ4p1/1N1pB3/5PP1/4P1KP/2q5/8 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Decisive Bishop Clearance"
    }
    c7 = (
        "Exercise 15-7 (2 Stars / 2 Points)\n"
        "Position given as a starting diagram.\n\n"
        "Black to move. Find the combination!"
    )
    g7 = create_game(h7, fen=h7["FEN"], comment=c7, csl=["Gh4", "Gf2"], cal=["e7h4", "c2f2"])
    b7 = g7.board()

    # Mainline FIRST: 1...Bh4+! (1 point). White resigned.
    n7, _ = add_san_move(g7, b7, "Bh4+!", "Decisive bishop sacrifice! (1 point). White resigned.", cal=["e7h4"], nags=[1])

    # Resignation refutations
    b_kxh4 = b7.copy()
    n_kxh4, _ = add_san_move(n7, b_kxh4, "Kxh4")
    n_kxh4, _ = add_san_move(n_kxh4, b_kxh4, "Qf2+", cal=["c2f2"])
    n_kxh4, _ = add_san_move(n_kxh4, b_kxh4, "Kg5")
    n_kxh4, _ = add_san_move(n_kxh4, b_kxh4, "h6+", cal=["h7h6"])
    n_kxh4, _ = add_san_move(n_kxh4, b_kxh4, "Kxh6")
    add_san_move(n_kxh4, b_kxh4, "Qh4#", "Checkmate! (1 point). (2 points total).", csl=["Rh4"])

    b_kf3 = b7.copy()
    n_kf3, _ = add_san_move(n7, b_kf3, "Kf3")
    add_san_move(n_kf3, b_kf3, "Qf2#", "Checkmate! (1 point). (2 points total).", csl=["Rf2"])

    # Sideline: 1...axb5
    b_axb5 = g7.board()
    n_axb5, _ = add_san_move(g7, b_axb5, "axb5", "Premature pawn capture.")
    add_san_move(n_axb5, b_axb5, "Qxb7", "Only equalizes (=).")

    exercises.append(g7)

    # ----------------------------------------------------
    # Ex 15-8: Eckart -- S. Tarrasch, Nuremberg 1887
    # ----------------------------------------------------
    h8 = {
        "Event": "Combinations - Exercise 08",
        "Site": "Nuremberg",
        "Date": "1887.??.??",
        "Round": "15.16",
        "White": "Eckart",
        "Black": "S. Tarrasch",
        "Result": "0-1",
        "FEN": "6nr/pQ4pp/2Bk4/2b5/3r1pbq/2N5/PPP3PP/R1B2K1R b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Queen Sacrifice for Discovered Check"
    }
    c8 = (
        "Exercise 15-8 (1 Star / 1 Point)\n"
        "Position given as a starting diagram.\n\n"
        "Black to move. Find the forced combination!"
    )
    g8 = create_game(h8, fen=h8["FEN"], comment=c8, csl=["Gf2", "Gd1"], cal=["h4f2", "d4d1"])
    b8 = g8.board()

    # Mainline FIRST: 1...Qf2+!! 2.Kxf2 Rd1#
    n8, _ = add_san_move(g8, b8, "Qf2+!!", "Spectacular queen sacrifice!", cal=["h4f2"], nags=[3])
    n8, _ = add_san_move(n8, b8, "Kxf2")
    n8, _ = add_san_move(n8, b8, "Rd1#", "Discovered checkmate! (1 point).", csl=["Rd1"], nags=[1])

    # Sideline blunder: 1...Rd1+??
    b_bad = g8.board()
    n_bad, _ = add_san_move(g8, b_bad, "Rd1+??", "Fails to mate!", nags=[4])
    n_bad, _ = add_san_move(n_bad, b_bad, "Nxd1")
    add_san_move(n_bad, b_bad, "Qf2+", "Unfortunately not checkmate (+-).")

    exercises.append(g8)

    # ----------------------------------------------------
    # Ex 15-9: Kratkovsky -- Lapshis, USSR 1982
    # ----------------------------------------------------
    h9 = {
        "Event": "Combinations - Exercise 09",
        "Site": "USSR",
        "Date": "1982.??.??",
        "Round": "15.17",
        "White": "Kratkovsky",
        "Black": "Lapshis",
        "Result": "1-0",
        "FEN": "5b1k/6np/pq1p2p1/1pr1p3/4P1N1/PQ1P4/1P4PP/2R3K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Smothered Mate Combination"
    }
    c9 = (
        "Exercise 15-9 (2 Stars / 2 Points)\n"
        "Position given as a starting diagram.\n\n"
        "White to move. Find the combination!"
    )
    g9 = create_game(h9, fen=h9["FEN"], comment=c9, csl=["Gg8", "Gh6", "Gf7"], cal=["b3g8", "g4h6", "h6f7"])
    b9 = g9.board()

    # Mainline FIRST: 1.Qg8+!! Kxg8 2.Nh6+ Kh8 3.Nf7#
    n9, _ = add_san_move(g9, b9, "Qg8+!!", "Spectacular queen sacrifice! (2 points)", cal=["b3g8"], nags=[3])
    n9, _ = add_san_move(n9, b9, "Kxg8")
    n9, _ = add_san_move(n9, b9, "Nh6+", cal=["g4h6"])
    n9, _ = add_san_move(n9, b9, "Kh8")
    n9, _ = add_san_move(n9, b9, "Nf7#", "Smothered checkmate! (2 points total).", csl=["Rf7"])

    # Sideline blunder: 1.Rxc5?
    b_bad = g9.board()
    n_bad, _ = add_san_move(g9, b_bad, "Rxc5?", "Premature capture without check.", nags=[2])
    add_san_move(n_bad, b_bad, "Qxc5+", "Recapturing with check and winning (-+).")

    exercises.append(g9)

    # ----------------------------------------------------
    # Ex 15-10: White -- M. Carlsen, Copenhagen 2003
    # ----------------------------------------------------
    h10 = {
        "Event": "Combinations - Exercise 10",
        "Site": "Copenhagen",
        "Date": "2003.??.??",
        "Round": "15.18",
        "White": "White",
        "Black": "M. Carlsen",
        "Result": "1-0",
        "FEN": "2r1r3/1b1n2kp/1p2q1pN/p7/P1pPp1PB/2P1P2P/2Q5/2R2RK1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Rook Penetration on f7"
    }
    c10 = (
        "Exercise 15-10 (2 Stars / 2 Points)\n"
        "Position given as a starting diagram.\n\n"
        "White to move. Find the combination!"
    )
    g10 = create_game(h10, fen=h10["FEN"], comment=c10, csl=["Gf7", "Gg5"], cal=["f1f7", "g4g5"])
    b10 = g10.board()

    # Mainline: 1.Rf7+! Kxh6 2.g5+ Kh5 3.Rxh7#
    n10, _ = add_san_move(g10, b10, "Rf7+!", "Decisive rook penetration! (1 point)", cal=["f1f7"], nags=[1])

    # Sideline 1...Qxf7
    b_qxf7 = b10.copy()
    n_qxf7, _ = add_san_move(n10, b_qxf7, "Qxf7")
    n_qxf7, _ = add_san_move(n_qxf7, b_qxf7, "Nxf7")
    n_qxf7, _ = add_san_move(n_qxf7, b_qxf7, "Kxf7")
    add_san_move(n_qxf7, b_qxf7, "Rf1+", "White is winning (+-).", cal=["c1f1"])

    # Sideline 1...Kh8
    b_kh8 = b10.copy()
    n_kh8, _ = add_san_move(n10, b_kh8, "Kh8")
    add_san_move(n_kh8, b_kh8, "Rxd7!", "Winning (+-).", cal=["f7d7"], nags=[1])

    n10, _ = add_san_move(n10, b10, "Kxh6")
    n10, _ = add_san_move(n10, b10, "g5+", cal=["g4g5"])
    n10, _ = add_san_move(n10, b10, "Kh5")
    n10, _ = add_san_move(n10, b10, "Rxh7#", "Checkmate! (1 point). (2 points total).", csl=["Rh7"])
    exercises.append(g10)

    # ----------------------------------------------------
    # Ex 15-11: Nikonov -- Hardin, Kirov 1981
    # ----------------------------------------------------
    h11 = {
        "Event": "Combinations - Exercise 11",
        "Site": "Kirov",
        "Date": "1981.??.??",
        "Round": "15.19",
        "White": "Nikonov",
        "Black": "Hardin",
        "Result": "1-0",
        "FEN": "4r1k1/5ppn/6q1/pp2pN2/4P3/P6Q/1PP2P2/4K2R w K - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Deflection Sacrifice on e7"
    }
    c11 = (
        "Exercise 15-11 (2 Stars / 2 Points)\n"
        "Position given as a starting diagram.\n\n"
        "White to move. Find the combination!"
    )
    g11 = create_game(h11, fen=h11["FEN"], comment=c11, csl=["Ge7", "Gc8", "Gf8"], cal=["f5e7", "h3c8", "c8f8"])
    b11 = g11.board()

    # Mainline: 1.Ne7+! Rxe7 2.Qc8+ Nf8 3.Qxf8+! Kxf8 4.Rh8#
    n11, _ = add_san_move(g11, b11, "Ne7+!", "Decisive knight fork and deflection! (1 point)", cal=["f5e7"], nags=[1])
    n11, _ = add_san_move(n11, b11, "Rxe7")
    n11, _ = add_san_move(n11, b11, "Qc8+", cal=["h3c8"])

    # Sideline 2...Re8
    b_re8 = b11.copy()
    n_re8, _ = add_san_move(n11, b_re8, "Re8")
    n_re8, _ = add_san_move(n_re8, b_re8, "Qxe8+")
    n_re8, _ = add_san_move(n_re8, b_re8, "Nf8")
    add_san_move(n_re8, b_re8, "Qxe5", "Winning easily (+-).")

    n11, _ = add_san_move(n11, b11, "Nf8")
    n11, _ = add_san_move(n11, b11, "Qxf8+!", "Spectacular queen sacrifice!", cal=["c8f8"], nags=[3])
    n11, _ = add_san_move(n11, b11, "Kxf8")
    n11, _ = add_san_move(n11, b11, "Rh8#", "Back-rank checkmate! (1 point). (2 points total).", csl=["Rh8"])
    exercises.append(g11)

    # ----------------------------------------------------
    # Ex 15-12: Celander -- Black, Stockholm 2002
    # ----------------------------------------------------
    h12 = {
        "Event": "Combinations - Exercise 12",
        "Site": "Stockholm",
        "Date": "2002.??.??",
        "Round": "15.20",
        "White": "Celander",
        "Black": "Black",
        "Result": "0-1",
        "FEN": "1k1q1b2/pp4p1/8/Q4b2/7r/4Pn2/PP1B1P1P/2RK3R b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Deflecting the Queen with b6"
    }
    c12 = (
        "Exercise 15-12 (2 Stars / 2 Points)\n"
        "Position given as a starting diagram.\n\n"
        "Black to move. Find the winning combination!\n\n"
        "Scoring Guide:\n"
        "Maximum score: 22 points.\n"
        "19-22 points: Excellent (Outstanding tactical vision).\n"
        "16-18 points: Good (Solid combinational mastery).\n"
        "12-15 points: Pass mark (Adequate tactical calculation).\n"
        "If you scored less than 12 points, review the theory and retry the exercises."
    )
    g12 = create_game(h12, fen=h12["FEN"], comment=c12, csl=["Gb6", "Gc4"], cal=["b7b6", "h4c4"])
    b12 = g12.board()

    # Mainline FIRST: 1...b6! 2.Qc3 Rc4!
    n12, _ = add_san_move(
        g12, b12, "b6!",
        "The queen cannot leave the a5-d2 diagonal! (1 point)",
        cal=["b7b6"], nags=[1]
    )

    # Sideline 2.Qxf5
    b_qxf5 = b12.copy()
    n_qxf5, _ = add_san_move(n12, b_qxf5, "Qxf5")
    add_san_move(n_qxf5, b_qxf5, "Qxd2#", "Checkmate!", csl=["Rd2"])

    n12, _ = add_san_move(n12, b12, "Qc3")

    # Sideline 2...Bb4
    b_bb4 = b12.copy()
    add_san_move(n12, b_bb4, "Bb4", "Equally winning move (-+).", cal=["f8b4"])

    n12, _ = add_san_move(
        n12, b12, "Rc4!",
        "Decisive rook deflection! (1 point). White has no defense against the checkmate threat (2 points total).",
        cal=["h4c4"], nags=[1]
    )

    # Refutation of 3.Qxc4
    b_qxc4 = b12.copy()
    n_qxc4, _ = add_san_move(n12, b_qxc4, "Qxc4")
    add_san_move(n_qxc4, b_qxc4, "Qxd2#", "Checkmate!", csl=["Rd2"])

    # Sideline: 1...Qxd2+
    b_qxd2 = g12.board()
    n_qxd2, _ = add_san_move(g12, b_qxd2, "Qxd2+?", "Premature queen capture.", nags=[2])
    n_qxd2, _ = add_san_move(n_qxd2, b_qxd2, "Qxd2")
    n_qxd2, _ = add_san_move(n_qxd2, b_qxd2, "Nxd2")
    add_san_move(n_qxd2, b_qxd2, "Kxd2", "White puts up better resistance in the endgame.")

    exercises.append(g12)

    return exercises


def main():
    print("Generating Chapter 15 Theory games...")
    theory_games = build_ch15_theory()
    print(f"Built {len(theory_games)} theory games.")

    print("Generating Chapter 15 Book Exercise games...")
    book_ex_games = build_ch15_exercises()
    print(f"Built {len(book_ex_games)} book exercise games.")

    lic_json = "chapters/yusupov_fundamentals_1/Chapter15_Combinations/lichess_exercises.json"
    lichess_games = process_lichess_exercises(lic_json, 15, "Combinations")
    print(f"Built {len(lichess_games)} lichess exercise games.")

    all_games = theory_games + book_ex_games + lichess_games
    print(f"Total Chapter 15 games: {len(all_games)}")

    for g in all_games:
        warnings = check_unparsed_moves_in_comments(g)
        if warnings:
            print(f"Warning in {g.headers.get('Event')}: {warnings}")

    ch_dir = "chapters/yusupov_fundamentals_1/Chapter15_Combinations"
    pgn_db = "PGN Database/yusupov_fundamentals_1"
    mod_db = os.path.join(pgn_db, "modules")

    os.makedirs(ch_dir, exist_ok=True)
    os.makedirs(mod_db, exist_ok=True)

    # 1. Module files
    save_pgn_file(theory_games, os.path.join(mod_db, "Chapter15_Theory.pgn"))
    save_pgn_file(book_ex_games, os.path.join(mod_db, "Chapter15_Book_Exercises.pgn"))
    save_pgn_file(lichess_games, os.path.join(mod_db, "Chapter15_Lichess_Exercises.pgn"))

    # 2. Combined chapter PGN in both locations
    save_pgn_file(all_games, os.path.join(ch_dir, "Chapter15_Combinations.pgn"))
    save_pgn_file(all_games, os.path.join(pgn_db, "Chapter15_Combinations.pgn"))

    print("Successfully generated all Chapter 15 PGN files synchronized!")


if __name__ == "__main__":
    main()
