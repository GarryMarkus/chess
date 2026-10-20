"""
Chapter 16: Queen Against Pawn - Complete PGN Generator (Curriculum Standard Compliant)
Course: Build Up Your Chess 1: The Fundamentals
Course ID: yusupov_fundamentals_1
Total Games: 43 (7 Theory Examples + 12 Book Exercises + 24 Lichess Exercises)
Strictly adheres to Curriculum Standards:
- Zero hidden moves in comments (all variations playable)
- Mainline-first rule on all games and exercises
- Standard headers (no 'Chapter XX:' prefix, no [Chapter] tag)
- Author names replaced neutrally
- Rich pedagogical theory and 29-point scoring guide on Exercise 12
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


def build_ch16_theory():
    theory_games = []

    # ----------------------------------------------------
    # Diag 16-1: Example 1 - The Standard Winning Method
    # ----------------------------------------------------
    h1 = {
        "Event": "Queen Against Pawn - Example 01",
        "Site": "Analysis",
        "Date": "2008.??.??",
        "Round": "16.01",
        "White": "Theoretical Endgame",
        "Black": "Theory Example",
        "Result": "1-0",
        "FEN": "K2Q4/8/8/8/8/8/3pk3/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Central/Knight Pawn Technique"
    }
    c1 = (
        "Queen Against Pawn: Central and Knight Pawn Technique.\n"
        "Position given as a starting diagram.\n\n"
        "This endgame is quite simple, with only a few fundamental positions and ideas to master.\n\n"
        "Pawn on the 7th (2nd) rank:\n"
        "Normally, the queen wins against a pawn on the 6th (3rd) rank without difficulty. "
        "Positions where the pawn has reached the 7th rank are of great practical importance. "
        "Here, the file on which the pawn stands plays a decisive role.\n\n"
        "Important winning rule: If the queen is in front of the pawn, the position is always won!\n\n"
        "The winning method against a central or knight pawn is systematic: "
        "the queen gives checks or attacks the pawn, forcing the defending king to occupy the square "
        "in front of the pawn (blocking it). Each time the pawn is blocked, the attacking king advances one step closer."
    )
    g1 = create_game(h1, fen=h1["FEN"], comment=c1, csl=["Gd2", "Gd1"], cal=["d8e8", "a8b7"])
    b1 = g1.board()

    # Move 1
    n1, _ = add_san_move(g1, b1, "Qe8+", "Checking the king.", cal=["d8e8"])
    n1, _ = add_san_move(n1, b1, "Kf2")

    # Move 2 branching
    n_kf2 = n1
    b_m2 = b1.copy()

    # Mainline 2.Qa4
    n1, _ = add_san_move(n_kf2, b1, "Qa4", "Pinning and attacking the pawn.", cal=["e8a4"])

    # Sideline 2.Qd7
    b_qd7 = b_m2.copy()
    n_qd7, _ = add_san_move(n_kf2, b_qd7, "Qd7", "Alternative queen attack.")
    add_san_move(n_qd7, b_qd7, "Ke2", "King defends the pawn.")

    n1, _ = add_san_move(n1, b1, "Ke2")
    n1, _ = add_san_move(n1, b1, "Qe4+", "Driving the king.", cal=["a4e4"])
    n1, _ = add_san_move(n1, b1, "Kf2")
    n1, _ = add_san_move(n1, b1, "Qd3", "Attacking the pawn.", cal=["e4d3"])
    n1, _ = add_san_move(n1, b1, "Ke1")
    n1, _ = add_san_move(n1, b1, "Qe3+", "Forcing the king in front of the pawn.", cal=["d3e3"])
    n1, _ = add_san_move(n1, b1, "Kd1", "The pawn is blocked; White's king is now free to advance.")
    n1, _ = add_san_move(n1, b1, "Kb7", "White king steps closer!", cal=["a8b7"])
    n1, _ = add_san_move(n1, b1, "Kc2")

    # Move 7 branching
    n_kc2 = n1
    b_m7 = b1.copy()

    # Mainline 7.Qe4+
    n1, _ = add_san_move(n_kc2, b1, "Qe4+", cal=["e3e4"])

    # Sideline 7.Qe2
    b_qe2 = b_m7.copy()
    add_san_move(n_kc2, b_qe2, "Qe2", "Alternative pinning approach.")

    n1, _ = add_san_move(n1, b1, "Kc1")
    n1, _ = add_san_move(n1, b1, "Qc4+", cal=["e4c4"])
    n1, _ = add_san_move(n1, b1, "Kb2")
    n1, _ = add_san_move(n1, b1, "Qd3", cal=["c4d3"])
    n1, _ = add_san_move(n1, b1, "Kc1")
    n1, _ = add_san_move(n1, b1, "Qc3+", cal=["d3c3"])
    n1, _ = add_san_move(n1, b1, "Kd1")
    n1, _ = add_san_move(n1, b1, "Kc6", "The white king approaches another step.", cal=["b7c6"])
    n1, _ = add_san_move(n1, b1, "Ke2")

    # Move 12 branching
    n_ke2 = n1
    b_m12 = b1.copy()

    # Mainline 12.Qc2
    n1, _ = add_san_move(n_ke2, b1, "Qc2", cal=["c3c2"])

    # Sideline 12.Qc4+
    b_qc4 = b_m12.copy()
    add_san_move(n_ke2, b_qc4, "Qc4+", "Alternative check.")

    n1, _ = add_san_move(n1, b1, "Ke1")
    n1, _ = add_san_move(n1, b1, "Qe4+", cal=["c2e4"])
    n1, _ = add_san_move(n1, b1, "Kf2")
    n1, _ = add_san_move(n1, b1, "Qd3", cal=["e4d3"])
    n1, _ = add_san_move(n1, b1, "Ke1")
    n1, _ = add_san_move(n1, b1, "Qe3+", cal=["d3e3"])
    n1, _ = add_san_move(n1, b1, "Kd1")
    n1, _ = add_san_move(n1, b1, "Kd5", "King approaches again.", cal=["c6d5"])
    n1, _ = add_san_move(n1, b1, "Kc2")
    n1, _ = add_san_move(n1, b1, "Qe4+", cal=["e3e4"])
    n1, _ = add_san_move(n1, b1, "Kc1")
    n1, _ = add_san_move(n1, b1, "Qc4+", cal=["e4c4"])
    n1, _ = add_san_move(n1, b1, "Kb1")
    n1, _ = add_san_move(n1, b1, "Qd3+", cal=["c4d3"])
    n1, _ = add_san_move(n1, b1, "Kc1")
    n1, _ = add_san_move(n1, b1, "Qc3+", cal=["d3c3"])
    n1, _ = add_san_move(n1, b1, "Kd1")
    n1, _ = add_san_move(n1, b1, "Ke4", "King marches into the critical zone.", cal=["d5e4"])
    n1, _ = add_san_move(n1, b1, "Ke2")
    n1, _ = add_san_move(n1, b1, "Qe3+", cal=["c3e3"])
    n1, _ = add_san_move(n1, b1, "Kd1")
    n1, _ = add_san_move(n1, b1, "Kd3", "White wins the pawn and the game (+-) (1-0).", cal=["e4d3"])
    theory_games.append(g1)

    # ----------------------------------------------------
    # Diag 16-2: Example 2 - The Mating Resource
    # ----------------------------------------------------
    h2 = {
        "Event": "Queen Against Pawn - Example 02",
        "Site": "Analysis",
        "Date": "2008.??.??",
        "Round": "16.02",
        "White": "Theoretical Endgame",
        "Black": "Theory Example",
        "Result": "1-0",
        "FEN": "8/8/8/8/3Q4/8/3pk3/7K w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Mating Resource"
    }
    c2 = (
        "Queen Against Pawn: The Mating Resource.\n"
        "Position given as a starting diagram.\n\n"
        "There are seldom any difficulties with central pawns, but an unexpected stalemate resource can appear. "
        "When the white king is already close, White can exploit the defender's stalemate try by playing directly for checkmate!"
    )
    g2 = create_game(h2, fen=h2["FEN"], comment=c2, csl=["Gd2", "Gf1"], cal=["d4e4", "h1g2"])
    b2 = g2.board()

    # Mainline: 1.Qe4+ Kf2 2.Qd3 Ke1 3.Qe3+ Kf1! 4.Qf3+ Ke1 5.Kg2! d1=Q 6.Qf2#
    n2, _ = add_san_move(g2, b2, "Qe4+", "Centralizing with check.", cal=["d4e4"])
    n2, _ = add_san_move(n2, b2, "Kf2")
    n2, _ = add_san_move(n2, b2, "Qd3", cal=["e4d3"])
    n2, _ = add_san_move(n2, b2, "Ke1")
    n2, _ = add_san_move(n2, b2, "Qe3+", cal=["d3e3"])
    n2, _ = add_san_move(n2, b2, "Kf1!", "An unexpected resource: White cannot take the pawn because of stalemate!", nags=[1])
    n2, _ = add_san_move(n2, b2, "Qf3+", cal=["e3f3"])
    n2, _ = add_san_move(n2, b2, "Ke1")
    n2, _ = add_san_move(n2, b2, "Kg2!", "The white king cuts off retreat and weaves an inescapable mating net!", cal=["h1g2"], nags=[1])
    n2, _ = add_san_move(n2, b2, "d1=Q")
    n2, _ = add_san_move(n2, b2, "Qf2#", "Checkmate! A picture-perfect finish (1-0).", csl=["Rf2"])
    theory_games.append(g2)

    # ----------------------------------------------------
    # Diag 16-3: G. Lolli, 1763 - Rook Pawn Technique
    # ----------------------------------------------------
    h3 = {
        "Event": "Queen Against Pawn - Example 03",
        "Site": "Analysis",
        "Date": "1763.??.??",
        "Round": "16.03",
        "White": "G. Lolli",
        "Black": "Theoretical Endgame",
        "Result": "1-0",
        "FEN": "8/KQ6/8/8/8/8/p7/k7 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Rook Pawn Technique"
    }
    c3 = (
        "Queen Against Pawn: Rook Pawn Technique (G. Lolli, 1763).\n"
        "Position given as a starting diagram.\n\n"
        "With either a rook or a bishop pawn, the standard winning method does not work due to stalemate defenses. "
        "Hence many endings of this type finish in a draw.\n\n"
        "The win only becomes possible if the attacking king is close enough to deliver mate or win the pawn. "
        "The white king is outside the normal theoretical winning zone, but a clever discovered-check trick enables the king to approach!"
    )
    g3 = create_game(h3, fen=h3["FEN"], comment=c3, csl=["Ga2", "Gb6"], cal=["a7b6", "b7b3"])
    b3 = g3.board()
    b_init3 = b3.copy()

    # Mainline FIRST: 1.Kb6! Kb2 2.Ka5+! Kc1 3.Qh1+ Kb2 4.Qg2+ Kb1 5.Ka4! a1=Q+ 6.Kb3! 1-0
    n3, _ = add_san_move(g3, b3, "Kb6!", "The only path to a win!", cal=["a7b6"], nags=[1])

    # Sideline 1.Qe4?
    b_qe4 = b_init3.copy()
    n_qe4, _ = add_san_move(g3, b_qe4, "Qe4?", "Mistaken attempt to use the standard method.", nags=[2])
    n_qe4, _ = add_san_move(n_qe4, b_qe4, "Kb2")
    n_qe4, _ = add_san_move(n_qe4, b_qe4, "Qb4+")
    n_qe4, _ = add_san_move(n_qe4, b_qe4, "Kc2")
    n_qe4, _ = add_san_move(n_qe4, b_qe4, "Qa3")
    n_qe4, _ = add_san_move(n_qe4, b_qe4, "Kb1")
    n_qe4, _ = add_san_move(n_qe4, b_qe4, "Qb3+")
    add_san_move(n_qe4, b_qe4, "Ka1!=", "Drawn by stalemate defense (=).")

    n3, _ = add_san_move(n3, b3, "Kb2")
    n3, _ = add_san_move(n3, b3, "Ka5+!", "Discovered check gaining a vital tempo!", cal=["b6a5"], nags=[1])
    n3, _ = add_san_move(n3, b3, "Kc1")
    n3, _ = add_san_move(n3, b3, "Qh1+", cal=["b7h1"])
    n3, _ = add_san_move(n3, b3, "Kb2")
    n3, _ = add_san_move(n3, b3, "Qg2+", cal=["h1g2"])
    n3, _ = add_san_move(n3, b3, "Kb1")
    n3, _ = add_san_move(n3, b3, "Ka4!", "The king marches to b3!", cal=["a5a4"], nags=[1])
    n3, _ = add_san_move(n3, b3, "a1=Q+")
    n3, _ = add_san_move(
        n3, b3, "Kb3!",
        "Black cannot defend against the mate. White threatens checkmate on c2 and f1 (+-) (1-0).",
        cal=["a4b3"], csl=["Rc2", "Rf1"], nags=[1]
    )
    theory_games.append(g3)

    # ----------------------------------------------------
    # Diag 16-4: Example 4 - Bishop Pawn Stalemate Defense
    # ----------------------------------------------------
    h4 = {
        "Event": "Queen Against Pawn - Example 04",
        "Site": "Analysis",
        "Date": "2008.??.??",
        "Round": "16.04",
        "White": "Theoretical Endgame",
        "Black": "Theory Example",
        "Result": "1/2-1/2",
        "FEN": "8/8/8/2QK4/8/8/1kp5/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Bishop Pawn Stalemate Defense"
    }
    c4 = (
        "Queen Against Pawn: Bishop Pawn Stalemate Defense.\n"
        "Position given as a starting diagram.\n\n"
        "Here the white king is outside the theoretical winning zone. "
        "The position is a theoretical draw, though Black must play accurately to reach the stalemate refuge."
    )
    g4 = create_game(h4, fen=h4["FEN"], comment=c4, csl=["Gc2", "Ga1"], cal=["c5b4", "b2a1"])
    b4 = g4.board()

    # Move 1
    n4, _ = add_san_move(g4, b4, "Qb4+", "Checking the black king.", cal=["c5b4"])
    n4, _ = add_san_move(n4, b4, "Ka2")

    # Move 2 branching
    n_ka2 = n4
    b_m2 = b4.copy()

    # Mainline 2.Qc3
    n4, _ = add_san_move(n_ka2, b4, "Qc3", cal=["b4c3"])

    # Sideline 2.Qd2
    b_qd2 = b_m2.copy()
    n_qd2, _ = add_san_move(n_ka2, b_qd2, "Qd2")

    # Sub-branch 2...Ka1? blunder
    b_ka1 = b_qd2.copy()
    n_ka1, _ = add_san_move(n_qd2, b_ka1, "Ka1?", "Blunder allowing immediate mate.", nags=[2])
    add_san_move(n_ka1, b_ka1, "Qc1#", "Checkmate!", csl=["Rc1"])

    n_qd2, _ = add_san_move(n_qd2, b_qd2, "Kb1!", nags=[1])
    n_qd2, _ = add_san_move(n_qd2, b_qd2, "Qd3")

    # Sub-branch 3...Kb2
    b_kb2 = b_qd2.copy()
    n_kb2, _ = add_san_move(n_qd2, b_kb2, "Kb2")
    n_kb2, _ = add_san_move(n_kb2, b_kb2, "Qe2")
    add_san_move(n_kb2, b_kb2, "Ka1", "Stalemate holds (=).")

    add_san_move(n_qd2, b_qd2, "Ka1", "Immediate stalemate defense holds (=).")

    # Mainline continuation 2...Kb1
    n4, _ = add_san_move(n4, b4, "Kb1")
    n4, _ = add_san_move(n4, b4, "Qb3+", cal=["c3b3"])
    n4, _ = add_san_move(n4, b4, "Ka1!", "An essential stalemate defense!", cal=["b1a1"], nags=[1])
    n4, _ = add_san_move(n4, b4, "Qxc2", "Stalemate! An important defensive resource (=).")
    theory_games.append(g4)

    # ----------------------------------------------------
    # Diag 16-5: Example 5 - Defending King on the Wrong Side
    # ----------------------------------------------------
    h5 = {
        "Event": "Queen Against Pawn - Example 05",
        "Site": "Analysis",
        "Date": "2008.??.??",
        "Round": "16.05",
        "White": "Theoretical Endgame",
        "Black": "Theory Example",
        "Result": "1-0",
        "FEN": "8/8/8/2QK4/8/8/2pk4/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "King on the Wrong Side"
    }
    c5 = (
        "Queen Against Pawn: Defending King on the Wrong Side.\n"
        "Position given as a starting diagram.\n\n"
        "The black king is on the wrong side of the pawn (kingside instead of queenside). "
        "Consequently, the theoretical winning zone is much larger, allowing White's king to cut off the defender from the stalemate corner in time."
    )
    g5 = create_game(h5, fen=h5["FEN"], comment=c5, csl=["Gc2", "Gb3"], cal=["c5d4", "d5c4"])
    b5 = g5.board()

    # Mainline: 1.Qd4+ Ke2 2.Qc3 Kd1 3.Qd3+ Kc1 4.Kc4! Kb2 5.Qd2 Kb1 6.Kb3 c1=Q 7.Qa2#
    n5, _ = add_san_move(g5, b5, "Qd4+", "Driving the king.", cal=["c5d4"])
    n5, _ = add_san_move(n5, b5, "Ke2")
    n5, _ = add_san_move(n5, b5, "Qc3", cal=["d4c3"])
    n5, _ = add_san_move(n5, b5, "Kd1")
    n5, _ = add_san_move(n5, b5, "Qd3+", cal=["c3d3"])
    n5, _ = add_san_move(n5, b5, "Kc1", "Black does not yet have a stalemate defense.")
    n5, _ = add_san_move(n5, b5, "Kc4!", "The white king is now close enough to the b3-square.", cal=["d5c4"], nags=[1])
    n5, _ = add_san_move(n5, b5, "Kb2")
    n5, _ = add_san_move(n5, b5, "Qd2", cal=["d3d2"])

    # Move 5... branching
    n_qd2 = n5
    b_m5 = b5.copy()

    # Mainline 5...Kb1
    n5, _ = add_san_move(n_qd2, b5, "Kb1")

    # Sideline 5...Ka1
    b_ka1 = b_m5.copy()
    n_ka1, _ = add_san_move(n_qd2, b_ka1, "Ka1")
    add_san_move(n_ka1, b_ka1, "Qc1+", "Decisive queen check (+-).")

    n5, _ = add_san_move(n5, b5, "Kb3", cal=["c4b3"])
    n5, _ = add_san_move(n5, b5, "c1=Q")
    n5, _ = add_san_move(n5, b5, "Qa2#", "Checkmate! (1-0).", csl=["Ra2"])
    theory_games.append(g5)

    # ----------------------------------------------------
    # Diag 16-6: Example 6 - Bishop Pawn Winning Method
    # ----------------------------------------------------
    h6 = {
        "Event": "Queen Against Pawn - Example 06",
        "Site": "Analysis",
        "Date": "2008.??.??",
        "Round": "16.06",
        "White": "Theoretical Endgame",
        "Black": "Theory Example",
        "Result": "1-0",
        "FEN": "8/8/8/2Q5/8/8/2pk4/6K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Winning by Triangulation"
    }
    c6 = (
        "Queen Against Pawn: Winning by Triangulation.\n"
        "Position given as a starting diagram.\n\n"
        "White demonstrates the precise triangulation method to force the win against a bishop pawn. "
        "If the king is close by, you must check out the specific tactical variations."
    )
    g6 = create_game(h6, fen=h6["FEN"], comment=c6, csl=["Gc1", "Gf2"], cal=["c5d4", "g1f2"])
    b6 = g6.board()

    # Move 1
    n6, _ = add_san_move(g6, b6, "Qd4+", cal=["c5d4"])

    # Move 1... branching
    n_qd4 = n6
    b_m1 = b6.copy()

    # Mainline 1...Kc1
    n6, _ = add_san_move(n_qd4, b6, "Kc1", "Black wants to bring the king to the correct side.")

    # Sideline 1...Ke2
    b_ke2 = b_m1.copy()
    n_ke2, _ = add_san_move(n_qd4, b_ke2, "Ke2", "Stepping to the wrong side.")
    n_ke2, _ = add_san_move(n_ke2, b_ke2, "Qb2", cal=["d4b2"])
    n_ke2, _ = add_san_move(n_ke2, b_ke2, "Kd1")
    add_san_move(n_ke2, b_ke2, "Kf2", "Continuing as in the main variation (+-).", cal=["g1f2"])

    # Move 2 branching
    n_kc1 = n6
    b_m2 = b6.copy()

    # Mainline 2.Qa1+!
    n6, _ = add_san_move(n_kc1, b6, "Qa1+!", "Pinning the pawn from the rear!", cal=["d4a1"], nags=[1])

    # Sideline 2.Kf2?
    b_kf2 = b_m2.copy()
    n_kf2, _ = add_san_move(n_kc1, b_kf2, "Kf2?", "Premature king move allowing stalemate defense.", nags=[2])
    add_san_move(n_kf2, b_kf2, "Kb1", "Drawn (=).")

    n6, _ = add_san_move(n6, b6, "Kd2")
    n6, _ = add_san_move(n6, b6, "Qb2", cal=["a1b2"])
    n6, _ = add_san_move(n6, b6, "Kd1")
    n6, _ = add_san_move(n6, b6, "Kf2!", "The key triangulation step!", cal=["g1f2"], nags=[1])

    # Move 4... branching
    n_kf2 = n6
    b_m4 = b6.copy()

    # Mainline 4...Kd2
    n6, _ = add_san_move(n_kf2, b6, "Kd2")

    # Sideline 4...c1=Q
    b_c1q = b_m4.copy()
    n_c1q, _ = add_san_move(n_kf2, b_c1q, "c1=Q")
    add_san_move(n_c1q, b_c1q, "Qe2#", "Checkmate!", csl=["Re2"])

    n6, _ = add_san_move(n6, b6, "Qd4+", cal=["b2d4"])
    n6, _ = add_san_move(n6, b6, "Kc1")
    n6, _ = add_san_move(n6, b6, "Ke2", cal=["f2e2"])
    n6, _ = add_san_move(n6, b6, "Kb1")
    n6, _ = add_san_move(n6, b6, "Qb4+", cal=["d4b4"])

    # Move 7... branching
    n_qb4 = n6
    b_m7 = b6.copy()

    # Mainline 7...Ka2
    n6, _ = add_san_move(n_qb4, b6, "Ka2")

    # Sideline 7...Kc1
    b_kc1 = b_m7.copy()
    n_kc1, _ = add_san_move(n_qb4, b_kc1, "Kc1")
    n_kc1, _ = add_san_move(n_kc1, b_kc1, "Kd3", cal=["e2d3"])
    n_kc1, _ = add_san_move(n_kc1, b_kc1, "Kd1")
    add_san_move(n_kc1, b_kc1, "Qd2#", "Checkmate!", csl=["Rd2"])

    n6, _ = add_san_move(n6, b6, "Kd2", "White wins the pawn and the game (+-) (1-0).", cal=["e2d2"])
    theory_games.append(g6)

    # ----------------------------------------------------
    # Diag 16-7: Example 7 - Pawn on the 6th Rank (I. Horowitz 1965)
    # ----------------------------------------------------
    h7 = {
        "Event": "Queen Against Pawn - Example 07",
        "Site": "Analysis",
        "Date": "1965.??.??",
        "Round": "16.07",
        "White": "I. Horowitz",
        "Black": "Theoretical Endgame",
        "Result": "1-0",
        "FEN": "8/6K1/7Q/8/8/2p5/1k6/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Pawn on the 6th Rank"
    }
    c7 = (
        "Queen Against Pawn: Pawn on the 6th Rank (I. Horowitz, 1965).\n"
        "Position given as a starting diagram.\n\n"
        "With a pawn on the 6th rank, White's task is even easier, since there is no immediate stalemate threat. "
        "The pin on the diagonal leads to an elementary blockade and win."
    )
    g7 = create_game(h7, fen=h7["FEN"], comment=c7, csl=["Gc3", "Ga1"], cal=["h6f6", "d4a1"])
    b7 = g7.board()

    # Move 1
    n7, _ = add_san_move(g7, b7, "Qf6!", "The pin on the diagonal leads to an elementary win.", cal=["h6f6"], nags=[1])

    # Move 1... branching
    n_qf6 = n7
    b_m1 = b7.copy()

    # Mainline 1...Kb3
    n7, _ = add_san_move(n_qf6, b7, "Kb3")

    # Sideline 1...Kc2
    b_kc2 = b_m1.copy()
    n_kc2, _ = add_san_move(n_qf6, b_kc2, "Kc2")
    add_san_move(n_kc2, b_kc2, "Qd4", "Winning comfortably (+-).", cal=["f6d4"])

    # Move 2 branching
    n_kb3 = n7
    b_m2 = b7.copy()

    # Mainline 2.Qd4
    n7, _ = add_san_move(n_kb3, b7, "Qd4", cal=["f6d4"])

    # Sideline 2.Kg6
    b_kg6 = b_m2.copy()
    add_san_move(n_kb3, b_kg6, "Kg6", "Also winning (+-).", cal=["g7g6"])

    n7, _ = add_san_move(n7, b7, "c2")
    n7, _ = add_san_move(
        n7, b7, "Qa1!",
        "The queen blockades the pawn. White brings the king closer to win (+-) (1-0).",
        cal=["d4a1"], nags=[1]
    )
    theory_games.append(g7)

    return theory_games


def build_ch16_exercises():
    exercises = []

    # ----------------------------------------------------
    # Ex 16-1: Approaching the Knight Pawn
    # ----------------------------------------------------
    h1 = {
        "Event": "Queen Against Pawn - Exercise 01",
        "Site": "Analysis",
        "Date": "2008.??.??",
        "Round": "16.08",
        "White": "Theoretical Endgame",
        "Black": "Exercise",
        "Result": "1-0",
        "FEN": "8/4K3/8/8/3Q4/8/1pk5/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Approaching the Knight Pawn"
    }
    c1 = (
        "Exercise 16-1 (2 Stars / 2 Points)\n"
        "Position given as a starting diagram.\n\n"
        "White to move. Evaluate the position (+-, =, or -+) and find the winning method!"
    )
    g1 = create_game(h1, fen=h1["FEN"], comment=c1, csl=["Gb2", "Gc3"], cal=["d4c4", "e7d6"])
    b1 = g1.board()

    # Mainline: 1.Qc4+! Kd2 2.Qb3 Kc1 3.Qc3+ Kb1 4.Kd6 Ka2 5.Qa5+ Kb3 6.Qb5+ Kc2 7.Qc4+ Kd2 8.Qb3 Kc1 9.Qc3+ Kb1 10.Kc5 Ka2 11.Qa5+ Kb3 12.Qb4+ Kc2 13.Qc4+ Kd2 14.Qb3 Kc1 15.Qc3+ Kb1 16.Kb4 Ka2 17.Qa3+ Kb1 18.Kc3 1-0
    n1, _ = add_san_move(g1, b1, "Qc4+!", "1 point for Evaluation: +- (winning). White forces the king in front of the pawn.", cal=["d4c4"], nags=[1])
    n1, _ = add_san_move(n1, b1, "Kd2")
    n1, _ = add_san_move(n1, b1, "Qb3", cal=["c4b3"])
    n1, _ = add_san_move(n1, b1, "Kc1")
    n1, _ = add_san_move(n1, b1, "Qc3+", cal=["b3c3"])
    n1, _ = add_san_move(n1, b1, "Kb1")
    n1, _ = add_san_move(n1, b1, "Kd6", "The white king steps closer! (1 point). (2 points total).", cal=["e7d6"])
    n1, _ = add_san_move(n1, b1, "Ka2")

    # Move 5 branching
    n_ka2 = n1
    b_m5 = b1.copy()

    # Mainline 5.Qa5+
    n1, _ = add_san_move(n_ka2, b1, "Qa5+", cal=["c3a5"])

    # Sideline 5.Qc2
    b_qc2 = b_m5.copy()
    n_qc2, _ = add_san_move(n_ka2, b_qc2, "Qc2")
    n_qc2, _ = add_san_move(n_qc2, b_qc2, "Ka1")
    add_san_move(n_qc2, b_qc2, "Qa4+", "Winning (+-).")

    n1, _ = add_san_move(n1, b1, "Kb3")
    n1, _ = add_san_move(n1, b1, "Qb5+", cal=["a5b5"])
    n1, _ = add_san_move(n1, b1, "Kc2")
    n1, _ = add_san_move(n1, b1, "Qc4+", cal=["b5c4"])
    n1, _ = add_san_move(n1, b1, "Kd2")
    n1, _ = add_san_move(n1, b1, "Qb3", cal=["c4b3"])
    n1, _ = add_san_move(n1, b1, "Kc1")
    n1, _ = add_san_move(n1, b1, "Qc3+", cal=["b3c3"])
    n1, _ = add_san_move(n1, b1, "Kb1")
    n1, _ = add_san_move(n1, b1, "Kc5", cal=["d6c5"])
    n1, _ = add_san_move(n1, b1, "Ka2")
    n1, _ = add_san_move(n1, b1, "Qa5+", cal=["c3a5"])
    n1, _ = add_san_move(n1, b1, "Kb3")
    n1, _ = add_san_move(n1, b1, "Qb4+", cal=["a5b4"])
    n1, _ = add_san_move(n1, b1, "Kc2")
    n1, _ = add_san_move(n1, b1, "Qc4+", cal=["b4c4"])
    n1, _ = add_san_move(n1, b1, "Kd2")
    n1, _ = add_san_move(n1, b1, "Qb3", cal=["c4b3"])
    n1, _ = add_san_move(n1, b1, "Kc1")
    n1, _ = add_san_move(n1, b1, "Qc3+", cal=["b3c3"])
    n1, _ = add_san_move(n1, b1, "Kb1")
    n1, _ = add_san_move(n1, b1, "Kb4", cal=["c5b4"])
    n1, _ = add_san_move(n1, b1, "Ka2")
    n1, _ = add_san_move(n1, b1, "Qa3+", cal=["c3a3"])
    n1, _ = add_san_move(n1, b1, "Kb1")
    n1, _ = add_san_move(n1, b1, "Kc3", "White wins the pawn and the game (+-) (1-0).", cal=["b4c3"])
    exercises.append(g1)

    # ----------------------------------------------------
    # Ex 16-2: Corner Stalemate Resource
    # ----------------------------------------------------
    h2 = {
        "Event": "Queen Against Pawn - Exercise 02",
        "Site": "Analysis",
        "Date": "2008.??.??",
        "Round": "16.09",
        "White": "Theoretical Endgame",
        "Black": "Exercise",
        "Result": "1/2-1/2",
        "FEN": "6K1/7P/6q1/8/8/8/8/1k6 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Corner Stalemate Resource"
    }
    c2 = (
        "Exercise 16-2 (2 Stars / 2 Points)\n"
        "Position given as a starting diagram.\n\n"
        "White to move. Evaluate the position and find the drawing resource!"
    )
    g2 = create_game(h2, fen=h2["FEN"], comment=c2, csl=["Gh8", "Gh7"], cal=["g8h8"])
    b2 = g2.board()

    # Mainline: 1.Kh8! 1/2-1/2
    n2, _ = add_san_move(
        g2, b2, "Kh8!",
        "1 point for move, 1 point for Evaluation: = (draw). The rook pawn stalemate defense holds! (2 points total).",
        cal=["g8h8"], nags=[1]
    )
    exercises.append(g2)

    # ----------------------------------------------------
    # Ex 16-3: Bishop Pawn Stalemate Resource
    # ----------------------------------------------------
    h3 = {
        "Event": "Queen Against Pawn - Exercise 03",
        "Site": "Analysis",
        "Date": "2008.??.??",
        "Round": "16.10",
        "White": "Theoretical Endgame",
        "Black": "Exercise",
        "Result": "1/2-1/2",
        "FEN": "1K6/2P5/1q6/8/4k3/8/8/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Bishop Pawn Stalemate Resource"
    }
    c3 = (
        "Exercise 16-3 (2 Stars / 2 Points)\n"
        "Position given as a starting diagram.\n\n"
        "White to move. Evaluate the position and find the drawing move!"
    )
    g3 = create_game(h3, fen=h3["FEN"], comment=c3, csl=["Ga8", "Gc7"], cal=["b8a8"])
    b3 = g3.board()

    # Mainline: 1.Ka8! Qxc7 1/2-1/2
    n3, _ = add_san_move(
        g3, b3, "Ka8!",
        "1 point for move, 1 point for Evaluation: = (draw). The key stalemate refuge! (2 points total).",
        cal=["b8a8"], nags=[1]
    )
    n3, _ = add_san_move(n3, b3, "Qxc7", "Stalemate! An essential defensive technique (=).")
    exercises.append(g3)

    # ----------------------------------------------------
    # Ex 16-4: Extra Pawn Destroys Stalemate
    # ----------------------------------------------------
    h4 = {
        "Event": "Queen Against Pawn - Exercise 04",
        "Site": "Analysis",
        "Date": "2008.??.??",
        "Round": "16.11",
        "White": "Theoretical Endgame",
        "Black": "Exercise",
        "Result": "1-0",
        "FEN": "6K1/8/8/8/2Q5/7p/p7/1k6 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Extra Pawn Destroys Stalemate"
    }
    c4 = (
        "Exercise 16-4 (2 Stars / 2 Points)\n"
        "Position given as a starting diagram.\n\n"
        "White to move. Evaluate the position and find the forced win!"
    )
    g4 = create_game(h4, fen=h4["FEN"], comment=c4, csl=["Gc2", "Gh3"], cal=["c4b3", "b3c2"])
    b4 = g4.board()

    # Move 1
    n4, _ = add_san_move(g4, b4, "Qb3+!", "1 point for Evaluation: +- (winning). Forcing the king to a1.", cal=["c4b3"], nags=[1])
    n4, _ = add_san_move(n4, b4, "Ka1")

    # Move 2 branching
    n_ka1 = n4
    b_m2 = b4.copy()

    # Mainline 2.Qc2!
    n4, _ = add_san_move(n_ka1, b4, "Qc2!", "Setting up mate! Black's extra h-pawn destroys the stalemate defense.", cal=["b3c2"], nags=[1])

    # Sideline 2.Qxh3?? blunder
    b_qxh3 = b_m2.copy()
    n_qxh3, _ = add_san_move(n_ka1, b_qxh3, "Qxh3??", "Blunder! Capturing the pawn allows stalemate defense.", nags=[4])
    add_san_move(n_qxh3, b_qxh3, "Kb2", "Drawn (=).")

    n4, _ = add_san_move(n4, b4, "h2")
    n4, _ = add_san_move(n4, b4, "Qc1#", "Checkmate! (1 point). (2 points total).", csl=["Rc1"])
    exercises.append(g4)

    # ----------------------------------------------------
    # Ex 16-5: Mating Attack with Approaching King
    # ----------------------------------------------------
    h5 = {
        "Event": "Queen Against Pawn - Exercise 05",
        "Site": "Analysis",
        "Date": "2008.??.??",
        "Round": "16.12",
        "White": "Theoretical Endgame",
        "Black": "Exercise",
        "Result": "1-0",
        "FEN": "8/8/8/5K2/8/8/Q1p5/3k4 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Mating Attack with Approaching King"
    }
    c5 = (
        "Exercise 16-5 (2 Stars / 2 Points)\n"
        "Position given as a starting diagram.\n\n"
        "White to move. Evaluate the position and find the winning plan!"
    )
    g5 = create_game(h5, fen=h5["FEN"], comment=c5, csl=["Gc2", "Gd3"], cal=["f5e4", "e4d3"])
    b5 = g5.board()
    b_init5 = b5.copy()

    # Mainline FIRST: 1.Ke4!
    n5, _ = add_san_move(g5, b5, "Ke4!", "1 point for Evaluation: +- (winning). White plays for mate!", cal=["f5e4"], nags=[1])

    # Sideline 1.Qd5+?
    b_qd5 = b_init5.copy()
    n_qd5, _ = add_san_move(g5, b_qd5, "Qd5+?", "Checking allows the black king to escape.", nags=[2])
    add_san_move(n_qd5, b_qd5, "Ke1", "Drawn (=).")

    # Move 1... branching
    n_ke4 = n5
    b_m1 = b5.copy()

    # Mainline 1...c1=Q
    n5, _ = add_san_move(n_ke4, b5, "c1=Q")

    # Sideline 1...Kc1?
    b_kc1 = b_m1.copy()
    n_kc1, _ = add_san_move(n_ke4, b_kc1, "Kc1", "Retreating king.")
    add_san_move(n_kc1, b_kc1, "Kd3", "Returning to the main winning mating net (+-).", cal=["e4d3"])

    n5, _ = add_san_move(n5, b5, "Kd3!", "Creating unstoppable mating threats! (1 point). (2 points total).", cal=["e4d3"], nags=[1])
    n5, _ = add_san_move(n5, b5, "Qf4")
    n5, _ = add_san_move(n5, b5, "Qc2+", cal=["a2c2"])
    n5, _ = add_san_move(n5, b5, "Ke1")
    n5, _ = add_san_move(n5, b5, "Qe2#", "Checkmate!", csl=["Re2"])
    exercises.append(g5)

    # ----------------------------------------------------
    # Ex 16-6: Blocking the Pawn on the 6th Rank
    # ----------------------------------------------------
    h6 = {
        "Event": "Queen Against Pawn - Exercise 06",
        "Site": "Analysis",
        "Date": "2008.??.??",
        "Round": "16.13",
        "White": "Theoretical Endgame",
        "Black": "Exercise",
        "Result": "1-0",
        "FEN": "8/8/8/3QK3/8/2k5/2p5/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Blocking the Pawn on the 6th Rank"
    }
    c6 = (
        "Exercise 16-6 (2 Stars / 2 Points)\n"
        "Position given as a starting diagram.\n\n"
        "White to move. Evaluate the position and find the blockading maneuver!"
    )
    g6 = create_game(h6, fen=h6["FEN"], comment=c6, csl=["Gc2", "Ga1"], cal=["d5d4", "d4a1"])
    b6 = g6.board()

    # Mainline: 1.Qd4+! Kb3 2.Qa1! 1-0
    n6, _ = add_san_move(g6, b6, "Qd4+!", "1 point for move, 1 point for Evaluation: +- (winning). Driving the king.", cal=["d5d4"], nags=[1])
    n6, _ = add_san_move(n6, b6, "Kb3")
    n6, _ = add_san_move(n6, b6, "Qa1!", "The white queen blocks the pawn! (Winning rule, 2 points total).", cal=["d4a1"], nags=[1])
    exercises.append(g6)

    # ----------------------------------------------------
    # Ex 16-7: Bishop Pawn Corner Defense
    # ----------------------------------------------------
    h7 = {
        "Event": "Queen Against Pawn - Exercise 07",
        "Site": "Analysis",
        "Date": "2008.??.??",
        "Round": "16.14",
        "White": "Theoretical Endgame",
        "Black": "Exercise",
        "Result": "1/2-1/2",
        "FEN": "8/8/8/8/2K5/8/1kp1Q3/8 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Bishop Pawn Corner Defense"
    }
    c7 = (
        "Exercise 16-7 (3 Stars / 3 Points)\n"
        "Position given as a starting diagram.\n\n"
        "Black to move. Evaluate the position and find the exact drawing move!"
    )
    g7 = create_game(h7, fen=h7["FEN"], comment=c7, csl=["Ga1", "Gc2"], cal=["b2a1"])
    b7 = g7.board()
    b_init7 = b7.copy()

    # Mainline FIRST: 1...Ka1! 2.Qd2 Kb1 1/2-1/2
    n7, _ = add_san_move(
        g7, b7, "Ka1!",
        "The only drawing move! (2 points). 1 point for Evaluation: = (draw). (3 points total).",
        cal=["b2a1"], nags=[1]
    )

    # Sideline 1...Kb1? blunder
    b_kb1 = b_init7.copy()
    n_kb1, _ = add_san_move(g7, b_kb1, "Kb1?", "Blunder allowing White's king to weave a mating net.", nags=[2])
    n_kb1, _ = add_san_move(n_kb1, b_kb1, "Kc3", cal=["c4c3"])
    n_kb1, _ = add_san_move(n_kb1, b_kb1, "c1=Q+")
    add_san_move(n_kb1, b_kb1, "Kb3", "White delivers a forced checkmate (+-).", cal=["c3b3"])

    n7, _ = add_san_move(n7, b7, "Qd2")
    n7, _ = add_san_move(n7, b7, "Kb1", "Draw by stalemate defense (=).")
    exercises.append(g7)

    # ----------------------------------------------------
    # Ex 16-8: Winning Tactical Trick Against Bishop Pawn
    # ----------------------------------------------------
    h8 = {
        "Event": "Queen Against Pawn - Exercise 08",
        "Site": "Analysis",
        "Date": "2008.??.??",
        "Round": "16.15",
        "White": "Theoretical Endgame",
        "Black": "Exercise",
        "Result": "1-0",
        "FEN": "8/8/8/3QK3/8/4k3/2p5/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Winning Tactical Trick Against Bishop Pawn"
    }
    c8 = (
        "Exercise 16-8 (3 Stars / 3 Points)\n"
        "Position given as a starting diagram.\n\n"
        "White to move. Evaluate the position and find the tactical finesse!"
    )
    g8 = create_game(h8, fen=h8["FEN"], comment=c8, csl=["Gg2", "Gc1"], cal=["d5g2", "g5c1"])
    b8 = g8.board()
    b_init8 = b8.copy()

    # Mainline FIRST: 1.Qg2!!
    n8, _ = add_san_move(
        g8, b8, "Qg2!!",
        "Only this tactical trick wins! (2 points). 1 point for Evaluation: +- (winning). (3 points total).",
        cal=["d5g2"], nags=[3]
    )

    # Sideline 1.Qd4+?
    b_qd4 = b_init8.copy()
    n_qd4, _ = add_san_move(g8, b_qd4, "Qd4+?", "Standard check leads to a draw.", nags=[2])
    n_qd4, _ = add_san_move(n_qd4, b_qd4, "Ke2")
    n_qd4, _ = add_san_move(n_qd4, b_qd4, "Qc3")
    n_qd4, _ = add_san_move(n_qd4, b_qd4, "Kd1")
    n_qd4, _ = add_san_move(n_qd4, b_qd4, "Qd3+")
    add_san_move(n_qd4, b_qd4, "Kc1", "Drawing via stalemate defense (=).")

    # Move 1... branching
    n_qg2 = n8
    b_m1 = b8.copy()

    # Mainline 1...Kd3
    n8, _ = add_san_move(n_qg2, b8, "Kd3")

    # Sideline 1...c1=Q
    b_c1q = b_m1.copy()
    n_c1q, _ = add_san_move(n_qg2, b_c1q, "c1=Q")
    n_c1q, _ = add_san_move(n_c1q, b_c1q, "Qg5+", cal=["g2g5"])
    n_c1q, _ = add_san_move(n_c1q, b_c1q, "Kd3")
    add_san_move(n_c1q, b_c1q, "Qxc1", "White wins (+-).")

    n8, _ = add_san_move(
        n8, b8, "Qg5!",
        "Next, the queen blockades the pawn on c1 to secure the win (Winning rule).",
        cal=["g2g5"], nags=[1]
    )
    exercises.append(g8)

    # ----------------------------------------------------
    # Ex 16-9: Drawing Defense with 1...Kc3
    # ----------------------------------------------------
    h9 = {
        "Event": "Queen Against Pawn - Exercise 09",
        "Site": "Analysis",
        "Date": "2008.??.??",
        "Round": "16.16",
        "White": "Theoretical Endgame",
        "Black": "Exercise",
        "Result": "1/2-1/2",
        "FEN": "8/8/8/4K3/8/8/Q1pk4/8 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Drawing Defense with Kc3"
    }
    c9 = (
        "Exercise 16-9 (3 Stars / 3 Points)\n"
        "Position given as a starting diagram.\n\n"
        "Black to move. Evaluate the position and find the drawing defense!"
    )
    g9 = create_game(h9, fen=h9["FEN"], comment=c9, csl=["Gc3", "Gc1"], cal=["d2c3"])
    b9 = g9.board()
    b_init9 = b9.copy()

    # Mainline FIRST: 1...Kc3! 2.Qa3+ Kd2 3.Qb2 Kd1 4.Qd4+ Kc1 5.Ke4 Kb1 1/2-1/2
    n9, _ = add_san_move(
        g9, b9, "Kc3!",
        "The only move to draw! (2 points). 1 point for Evaluation: = (draw). (3 points total).",
        cal=["d2c3"], nags=[1]
    )

    # Sideline 1...Kd1? blunder
    b_kd1 = b_init9.copy()
    n_kd1, _ = add_san_move(g9, b_kd1, "Kd1?", "Losing king move.", nags=[2])
    n_kd1, _ = add_san_move(n_kd1, b_kd1, "Kd4", cal=["e5d4"])
    n_kd1, _ = add_san_move(n_kd1, b_kd1, "c1=Q")
    add_san_move(n_kd1, b_kd1, "Kd3", "White weaves a winning mating net (+-).", cal=["d4d3"])

    n9, _ = add_san_move(n9, b9, "Qa3+", cal=["a2a3"])
    n9, _ = add_san_move(n9, b9, "Kd2")
    n9, _ = add_san_move(n9, b9, "Qb2", cal=["a3b2"])
    n9, _ = add_san_move(n9, b9, "Kd1")
    n9, _ = add_san_move(n9, b9, "Qd4+", cal=["b2d4"])
    n9, _ = add_san_move(n9, b9, "Kc1")
    n9, _ = add_san_move(n9, b9, "Ke4", cal=["e5e4"])
    n9, _ = add_san_move(n9, b9, "Kb1", "Drawn by stalemate defense (=).")
    exercises.append(g9)

    # ----------------------------------------------------
    # Ex 16-10: King Shift to Won Pawn Ending
    # ----------------------------------------------------
    h10 = {
        "Event": "Queen Against Pawn - Exercise 10",
        "Site": "Analysis",
        "Date": "2008.??.??",
        "Round": "16.17",
        "White": "Theoretical Endgame",
        "Black": "Exercise",
        "Result": "1-0",
        "FEN": "8/5K2/8/p7/P7/2Q5/kp6/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "King Shift to Won Pawn Ending"
    }
    c10 = (
        "Exercise 16-10 (3 Stars / 3 Points)\n"
        "Position given as a starting diagram.\n\n"
        "White to move. Evaluate the position and find the winning transition!"
    )
    g10 = create_game(h10, fen=h10["FEN"], comment=c10, csl=["Gc2", "Ge6"], cal=["c3c2", "f7e6"])
    b10 = g10.board()
    b_init10 = b10.copy()

    # Mainline FIRST: 1.Qc2
    n10, _ = add_san_move(
        g10, b10, "Qc2",
        "1 point for Evaluation: +- (winning). Pinning the b2-pawn.",
        cal=["c3c2"]
    )

    # Sideline 1.Qxa5?
    b_qxa5 = b_init10.copy()
    n_qxa5, _ = add_san_move(g10, b_qxa5, "Qxa5?", "Premature pawn capture allowing Black to queen.", nags=[2])
    add_san_move(n_qxa5, b_qxa5, "b1=Q", "Drawn (=).")

    n10, _ = add_san_move(n10, b10, "Ka1")
    n10, _ = add_san_move(
        n10, b10, "Ke6!",
        "Transition to a won pawn ending! (1 point).",
        cal=["f7e6"], nags=[1]
    )
    n10, _ = add_san_move(n10, b10, "b1=Q")
    n10, _ = add_san_move(n10, b10, "Qxb1+", cal=["c2b1"])
    n10, _ = add_san_move(n10, b10, "Kxb1")
    n10, _ = add_san_move(n10, b10, "Kd5", cal=["e6d5"])
    n10, _ = add_san_move(n10, b10, "Kc2")
    n10, _ = add_san_move(
        n10, b10, "Kc4!",
        "White gains the opposition! (1 point). (3 points total).",
        cal=["d5c4"], nags=[1]
    )
    n10, _ = add_san_move(n10, b10, "Kd2")
    n10, _ = add_san_move(n10, b10, "Kb5", cal=["c4b5"])
    n10, _ = add_san_move(n10, b10, "Kc3")
    n10, _ = add_san_move(n10, b10, "Kxa5", "White wins easily (+-) (1-0).", cal=["b5a5"])
    exercises.append(g10)

    # ----------------------------------------------------
    # Ex 16-11: Lolli Mating Net Mechanism
    # ----------------------------------------------------
    h11 = {
        "Event": "Queen Against Pawn - Exercise 11",
        "Site": "Analysis",
        "Date": "2008.??.??",
        "Round": "16.18",
        "White": "Theoretical Endgame",
        "Black": "Exercise",
        "Result": "1-0",
        "FEN": "8/8/8/1K6/8/Q7/p7/1k6 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Lolli Mating Net Mechanism"
    }
    c11 = (
        "Exercise 16-11 (2 Stars / 2 Points)\n"
        "Position given as a starting diagram.\n\n"
        "White to move. Evaluate the position and execute the Lolli mating net!"
    )
    g11 = create_game(h11, fen=h11["FEN"], comment=c11, csl=["Gb3", "Gb4"], cal=["a3b3", "b5b4"])
    b11 = g11.board()

    # Mainline: 1.Qb3+ Ka1 2.Qd1+ Kb2 3.Qd2+ Kb1 4.Kb4! a1=Q 5.Kb3! 1-0
    n11, _ = add_san_move(g11, b11, "Qb3+", "1 point for Evaluation: +- (winning). Driving the king.", cal=["a3b3"])
    n11, _ = add_san_move(n11, b11, "Ka1")
    n11, _ = add_san_move(n11, b11, "Qd1+", cal=["b3d1"])
    n11, _ = add_san_move(n11, b11, "Kb2")
    n11, _ = add_san_move(n11, b11, "Qd2+", cal=["d1d2"])
    n11, _ = add_san_move(n11, b11, "Kb1")

    # Move 4 branching
    n_kb1 = n11
    b_m4 = b11.copy()

    # Mainline 4.Kb4!
    n11, _ = add_san_move(n_kb1, b11, "Kb4!", "King approaches into the winning zone! (1 point). (2 points total).", cal=["b5b4"], nags=[1])

    # Sideline 4.Ka4!
    b_ka4 = b_m4.copy()
    n_ka4, _ = add_san_move(n_kb1, b_ka4, "Ka4!", "Equally winning king advance.", cal=["b5a4"], nags=[1])
    n_ka4, _ = add_san_move(n_ka4, b_ka4, "a1=Q")
    add_san_move(n_ka4, b_ka4, "Kb3", "White delivers mate (+-).", cal=["a4b3"])

    n11, _ = add_san_move(n11, b11, "a1=Q")
    n11, _ = add_san_move(n11, b11, "Kb3!", "White delivers the unstoppable Lolli checkmate (+-) (1-0).", cal=["b4b3"], nags=[1])
    exercises.append(g11)

    # ----------------------------------------------------
    # Ex 16-12: The Critical Bishop Pawn Draw
    # ----------------------------------------------------
    h12 = {
        "Event": "Queen Against Pawn - Exercise 12",
        "Site": "Analysis",
        "Date": "2008.??.??",
        "Round": "16.19",
        "White": "Theoretical Endgame",
        "Black": "Exercise",
        "Result": "1/2-1/2",
        "FEN": "8/3K4/2P5/8/8/5k2/8/3q4 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "The Critical Bishop Pawn Draw"
    }
    c12 = (
        "Exercise 16-12 (3 Stars / 3 Points)\n"
        "Position given as a starting diagram.\n\n"
        "White to move. Evaluate the position and find the path to a draw!\n\n"
        "Scoring Guide:\n"
        "Maximum score: 29 points.\n"
        "25-29 points: Excellent (Outstanding endgame technique).\n"
        "21-24 points: Good (Solid understanding of queen vs pawn).\n"
        "15-20 points: Pass mark (Adequate theoretical knowledge).\n"
        "If you scored less than 15 points, review the theory and retry the exercises."
    )
    g12 = create_game(h12, fen=h12["FEN"], comment=c12, csl=["Gc8", "Ga8"], cal=["d7c8", "b8a8"])
    b12 = g12.board()
    b_init12 = b12.copy()

    # Mainline FIRST: 1.Kc8!
    n12, _ = add_san_move(
        g12, b12, "Kc8!",
        "The only drawing move! (2 points). 1 point for Evaluation: = (draw). (3 points total).",
        cal=["d7c8"], nags=[1]
    )

    # Sideline 1.Kc7? blunder
    b_kc7 = b_init12.copy()
    n_kc7, _ = add_san_move(g12, b_kc7, "Kc7?", "Mistake allowing Black's queen to blockade.", nags=[2])
    add_san_move(n_kc7, b_kc7, "Qd5", "Black wins (-+).", cal=["d1d5"])

    # Sideline 1.Ke7? blunder
    b_ke7 = b_init12.copy()
    n_ke7, _ = add_san_move(g12, b_ke7, "Ke7?", "Hopeless king retreat.", nags=[2])
    n_ke7, _ = add_san_move(n_ke7, b_ke7, "Qc2", cal=["d1c2"])
    n_ke7, _ = add_san_move(n_ke7, b_ke7, "Kd6")
    n_ke7, _ = add_san_move(n_ke7, b_ke7, "Qd3+")
    n_ke7, _ = add_san_move(n_ke7, b_ke7, "Ke6")
    n_ke7, _ = add_san_move(n_ke7, b_ke7, "Qc4+")
    n_ke7, _ = add_san_move(n_ke7, b_ke7, "Kd6")
    n_ke7, _ = add_san_move(n_ke7, b_ke7, "Qd4+")
    n_ke7, _ = add_san_move(n_ke7, b_ke7, "Ke6")
    add_san_move(n_ke7, b_ke7, "Qc5", "Black wins (-+).")

    n12, _ = add_san_move(n12, b12, "Ke4")
    n12, _ = add_san_move(n12, b12, "c7", cal=["c6c7"])
    n12, _ = add_san_move(n12, b12, "Kd5")
    n12, _ = add_san_move(n12, b12, "Kb7", cal=["c8b7"])
    n12, _ = add_san_move(n12, b12, "Qb3+", cal=["d1b3"])
    n12, _ = add_san_move(n12, b12, "Ka7", cal=["b7a7"])
    n12, _ = add_san_move(n12, b12, "Qa4+", cal=["b3a4"])
    n12, _ = add_san_move(n12, b12, "Kb7", cal=["a7b7"])
    n12, _ = add_san_move(n12, b12, "Qc6+", cal=["a4c6"])
    n12, _ = add_san_move(n12, b12, "Kb8", cal=["b7b8"])

    # Move 6... branching
    n_kb8 = n12
    b_m6 = b12.copy()

    # Mainline 6...Qb6+
    n12, _ = add_san_move(n_kb8, b12, "Qb6+", cal=["c6b6"])

    # Sideline 6...Qd6
    b_qd6 = b_m6.copy()
    n_qd6, _ = add_san_move(n_kb8, b_qd6, "Qd6")
    n_qd6, _ = add_san_move(n_qd6, b_qd6, "Kb7", cal=["b8b7"])
    n_qd6, _ = add_san_move(n_qd6, b_qd6, "Qe7")
    n_qd6, _ = add_san_move(n_qd6, b_qd6, "Ka8!", cal=["b7a8"], nags=[1])
    n_qd6, _ = add_san_move(n_qd6, b_qd6, "Kc6")
    n_qd6, _ = add_san_move(n_qd6, b_qd6, "c8=Q+")
    n_qd6, _ = add_san_move(n_qd6, b_qd6, "Kb6")
    add_san_move(n_qd6, b_qd6, "Qb8+", "Draw by perpetual check or stalemate defense (=).")

    n12, _ = add_san_move(n12, b12, "Ka8!=", "Drawing by the bishop pawn corner stalemate refuge (=).", cal=["b8a8"], nags=[1])
    exercises.append(g12)

    return exercises


def main():
    print("Generating Chapter 16 Theory games...")
    theory_games = build_ch16_theory()
    print(f"Built {len(theory_games)} theory games.")

    print("Generating Chapter 16 Book Exercise games...")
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

    print("Successfully generated all Chapter 16 PGN files synchronized!")


if __name__ == "__main__":
    main()
