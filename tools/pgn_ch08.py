"""
Chapter 8: Centralizing the Pieces - Complete PGN Generator
Theory (8-1 to 8-8), Book Exercises (8-1 to 8-12), and Lichess Exercises (24)
Fully aligned with Curriculum Standards:
- Zero moves in comments (all lines branched as real PGN variations)
- Standardized headers (no Chapter tags, no author names, no Chapter XX: prefixes)
- Root comments with clear pedagogy and starting diagram notices for FEN games
- Full game scores starting from Move 1 for Pillsbury vs. Marco
- Mainline moves added first so solution moves are always the mainline
- Standardized visual annotations (%cal, %csl)
- Synchronized output across all 5 target PGN files
"""

import os
import sys
import chess
import chess.pgn

# Add tools to path if running directly
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pgn_utils import create_game, add_san_move, process_lichess_exercises


def build_ch08_theory():
    games = []

    # ----------------------------------------------------
    # Diag 8-1: S. Tarrasch vs. A. Rubinstein, San Sebastian 1912
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Centralizing the Pieces - Example 01",
            "Site": "San Sebastian",
            "Date": "1912.??.??",
            "Round": "8.01",
            "White": "S. Tarrasch",
            "Black": "A. Rubinstein",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Centralizing the Bishop & King in the Endgame"
        },
        fen="3r4/1r3kp1/b4p2/p2p4/3b1P2/3P1BP1/P1R2NK1/3R4 b - - 0 1",
        comment=(
            "Centralizing the Bishop & King in the Endgame: S. Tarrasch vs. A. Rubinstein, San Sebastian 1912.\n"
            "Position given as a starting diagram.\n\n"
            "As we already know, in the game of chess the centre plays an important role. "
            "Whoever controls the centre can also attack successfully on the flanks. "
            "Dominating the centre is an important strategic goal in the opening and in the middlegame. "
            "But even in the endgame you cannot ignore the centre.\n\n"
            "The dark-squared bishop is occupying a powerful post in the centre and its influence can be felt on both wings. "
            "Rubinstein very cleverly makes use of this advantage."
        )
    )
    b1 = g1.board()
    n1 = g1

    n1_rb2, _ = add_san_move(
        n1, b1, "Rb2!",
        "Black wants to exchange rooks to activate his king in the centre.",
        csl=["Gb2"], cal=["b7b2"], nags=[1]
    )
    n1_rxb2, _ = add_san_move(n1_rb2, b1, "Rxb2", "White trades a pair of rooks.")
    n1_bxb2, _ = add_san_move(n1_rxb2, b1, "Bxb2", "Black recaptures with the bishop.")
    n1_rd2, _ = add_san_move(n1_bxb2, b1, "Rd2", "White challenges the active bishop.")
    n1_bd4, _ = add_san_move(
        n1_rd2, b1, "Bd4!",
        "The bishop returns to its dominant central post on d4.",
        csl=["Gd4"], nags=[1]
    )

    # 4.Rc2 sideline
    v4_b = n1_bd4.board()
    v4_n, _ = add_san_move(n1_bd4, v4_b, "Rc2", "White contesting the open file would be better.")
    v4_n, _ = add_san_move(v4_n, v4_b, "Ke6")
    v4_n, _ = add_san_move(v4_n, v4_b, "Rc6+")
    v4_n, _ = add_san_move(v4_n, v4_b, "Rd6")
    v4_n, _ = add_san_move(v4_n, v4_b, "Rc7")
    v4_n, _ = add_san_move(v4_n, v4_b, "f5")

    n1_nh3, _ = add_san_move(n1_bd4, b1, "Nh3?!", "White retreats the knight passively.", nags=[6])
    n1_ke6, _ = add_san_move(
        n1_nh3, b1, "Ke6!",
        "The black king marches forward towards the centre!",
        csl=["Ge6"], cal=["f7e6"], nags=[1]
    )
    n1_rc2, _ = add_san_move(n1_ke6, b1, "Rc2", "White prepares to contest the c-file.")

    # 5...Bxd3?? sideline
    v5_b = n1_rc2.board()
    v5_n, _ = add_san_move(n1_rc2, v5_b, "Bxd3??", "Pawn grabbing blunders to a pin.", nags=[4])
    v5_n, _ = add_san_move(v5_n, v5_b, "Rd2", "White wins the pinned bishop (+-).", nags=[18])

    n1_kd6, _ = add_san_move(
        n1_rc2, b1, "Kd6",
        "Centralization complete! The king commands the central sector with total dominance. "
        "His opponent can find no antidote to the extremely powerful bishop.",
        csl=["Gd6", "Gd4"], nags=[17]
    )
    n1_f5, _ = add_san_move(n1_kd6, b1, "f5?!", "White tries to disrupt Black's pawns.", nags=[6])
    n1_rc8, _ = add_san_move(
        n1_f5, b1, "Rc8!",
        "Black seizes the c-file.",
        csl=["Gc8"], cal=["d8c8"], nags=[1]
    )
    n1_bd1, _ = add_san_move(n1_rc8, b1, "Bd1", "White retreats the bishop.")
    n1_rxc2, _ = add_san_move(n1_bd1, b1, "Rxc2+", "Exchanging the second pair of rooks.")
    n1_bxc2, _ = add_san_move(n1_rxc2, b1, "Bxc2", "White recaptures.")
    n1_ke5, _ = add_san_move(
        n1_bxc2, b1, "Ke5",
        "With the exchange of rooks, Black's advantage grows, since the black king can now take an active part in the game.",
        csl=["Ge5"], cal=["d6e5"]
    )
    n1_g4, _ = add_san_move(n1_ke5, b1, "g4", "White plays a waiting pawn move.")
    n1_be3, _ = add_san_move(n1_g4, b1, "Be3", "Controlling key diagonals and restraining White's pieces.")
    n1_kf3, _ = add_san_move(n1_be3, b1, "Kf3", "White's king is forced onto the defensive.")
    n1_kd4, _ = add_san_move(
        n1_kf3, b1, "Kd4",
        "The king reaches d4! An absolute monster in the endgame (-+).\n\n"
        "Takeaway: In the endgame, the relative value and activity of your pieces and king increase dramatically in the centre. "
        "Place your minor pieces on dominating central posts and march your king into the heart of the board.",
        csl=["Gd4"], cal=["e5d4"], nags=[17]
    )

    games.append(g1)

    # ----------------------------------------------------
    # Diag 8-2: S. Tarrasch vs. A. Rubinstein, San Sebastian 1912 (King Invasion)
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Centralizing the Pieces - Example 02",
            "Site": "San Sebastian",
            "Date": "1912.??.??",
            "Round": "8.02",
            "White": "S. Tarrasch",
            "Black": "A. Rubinstein",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "King invasion decides the endgame"
        },
        fen="8/6p1/b4p2/p2p1P2/3k2P1/3PbK1N/P1B5/8 w - - 0 11",
        comment=(
            "King invasion decides the endgame: S. Tarrasch vs. A. Rubinstein, San Sebastian 1912.\n"
            "Position given as a starting diagram.\n\n"
            "The king's invasion of the centre decides the game. Black won this endgame easily.\n\n"
            "Notice how Rubinstein first centralized his dark-squared bishop on d4, paralyzing White's queenside, "
            "and then systematically marched his king into the heart of White's camp via e6-d6-e5-d4."
        )
    )
    b2 = g2.board()
    n2 = g2

    n2_ke2, _ = add_san_move(n2, b2, "Ke2", "White tries to defend d3.")
    n2_bc1, _ = add_san_move(
        n2_ke2, b2, "Bc1!",
        "Black infiltrates with the bishop, completely paralyzing White.",
        csl=["Gc1"], nags=[1]
    )
    n2_kd1, _ = add_san_move(n2_bc1, b2, "Kd1", "White's king is driven back.")
    n2_bb2, _ = add_san_move(
        n2_kd1, b2, "Bb2",
        "Black dominates the entire board (-+).\n\n"
        "Takeaway: In the endgame, centralizing your king is paramount! "
        "Unlike the opening or middlegame where the king seeks safety on the wings, in the endgame the king must hurry to the centre. "
        "From d4 or e5, a centralized king controls key breakout squares, supports friendly passed pawns, and denies the opponent's pieces any counterplay.",
        nags=[17]
    )

    games.append(g2)

    # ----------------------------------------------------
    # Diag 8-3: P. Keres vs. R. Fischer, Curacao 1962 (Queen Centralization Save)
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Centralizing the Pieces - Example 03",
            "Site": "Curacao",
            "Date": "1962.??.??",
            "Round": "8.03",
            "White": "P. Keres",
            "Black": "R. Fischer",
            "Result": "1/2-1/2",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Queen Centralization Saves the Game"
        },
        fen="8/p2B3k/1p6/1P6/7K/6Q1/6p1/5q2 w - - 0 1",
        comment=(
            "Queen Centralization Save: P. Keres vs. R. Fischer, Curacao 1962.\n"
            "Position given as a starting diagram.\n\n"
            "Sudden centralization of his queen saved White in this famous game! "
            "Fischer was only expecting White to give check with a bishop sacrifice, leading to a lost queen ending. "
            "Instead, Keres found an extraordinary queen centralization dominating the board."
        )
    )
    b3 = g3.board()
    n3 = g3

    # Mainline 1.Qe5!!
    n3_qe5, _ = add_san_move(
        n3, b3, "Qe5!!",
        "Sudden queen centralization! Completely dominating the critical diagonal and key surrounding squares. "
        "Fischer was only expecting White to play a bishop check.",
        csl=["Ge5"], cal=["g3e5"], nags=[3]
    )

    # Sideline 1.Bf5+?
    v_bf5_b = g3.board()
    v_bf5_n, _ = add_san_move(g3, v_bf5_b, "Bf5+?", "Fischer was only expecting this check, which loses for White.", nags=[2])
    v_bf5_n, _ = add_san_move(v_bf5_n, v_bf5_b, "Qxf5", "Black captures the bishop.")
    v_bf5_n, _ = add_san_move(v_bf5_n, v_bf5_b, "Qxg2", "White recaptures.")
    v_bf5_n, _ = add_san_move(v_bf5_n, v_bf5_b, "Qf4+!", "Winning check!", nags=[1])

    # Sub-variation 3.Kh3
    v_kh3_b = v_bf5_n.board()
    v_kh3_n, _ = add_san_move(v_bf5_n, v_kh3_b, "Kh3")
    v_kh3_n, _ = add_san_move(v_kh3_n, v_kh3_b, "Qh6+", "Decisive skewer winning the queen (-+).", nags=[15])

    v_bf5_n, _ = add_san_move(v_bf5_n, v_bf5_b, "Qg4", "White offers a queen trade.")
    v_bf5_n, _ = add_san_move(v_bf5_n, v_bf5_b, "Qxg4+", "Trading queens.")
    v_bf5_n, _ = add_san_move(v_bf5_n, v_bf5_b, "Kxg4", "Recapture.")
    v_bf5_n, _ = add_san_move(v_bf5_n, v_bf5_b, "Kg6!", "Black wins the pawn ending with an extra pawn (-+).", nags=[15])

    # Sideline 1.Bg4!
    v_bg4_b = g3.board()
    v_bg4_n, _ = add_san_move(g3, v_bg4_b, "Bg4!", "This bishop move would also be good enough for a draw.", nags=[1])

    # 1...Qh1+ subline
    v_qh1_b = v_bg4_n.board()
    v_qh1_n, _ = add_san_move(v_bg4_n, v_qh1_b, "Qh1+")
    v_qh1_n, _ = add_san_move(v_qh1_n, v_qh1_b, "Bh3")

    # 1...g1=Q 2.Bf5+!
    v_bg4_n, _ = add_san_move(v_bg4_n, v_bg4_b, "g1=Q")
    v_bg4_n, _ = add_san_move(v_bg4_n, v_bg4_b, "Bf5+!", "White gives check, threatening mate and offering a bishop sacrifice.", nags=[1])

    # 2...Qxf5 stalemate trick
    v_stal_b = v_bg4_n.board()
    v_stal_n, _ = add_san_move(v_bg4_n, v_stal_b, "Qxf5", "Black takes the bishop.")
    v_stal_n, _ = add_san_move(v_stal_n, v_stal_b, "Qg7+!!", "Brilliant stalemate trick!", nags=[3])
    v_stal_n, _ = add_san_move(v_stal_n, v_stal_b, "Kxg7", "Stalemate! (1/2-1/2).", nags=[10])

    v_bg4_n, _ = add_san_move(v_bg4_n, v_bg4_b, "Kh8")
    v_bg4_n, _ = add_san_move(v_bg4_n, v_bg4_b, "Qe5+", "Centralization!", nags=[1])
    v_bg4_n, _ = add_san_move(v_bg4_n, v_bg4_b, "Qg7")
    v_bg4_n, _ = add_san_move(v_bg4_n, v_bg4_b, "Qb8+")
    v_bg4_n, _ = add_san_move(v_bg4_n, v_bg4_b, "Qg8")
    v_bg4_n, _ = add_san_move(v_bg4_n, v_bg4_b, "Qe5+", "Draw by perpetual check (=).", nags=[10])

    # Mainline 1...Qh1+
    # Sideline 1...Qf2+
    v_qf2_b = n3_qe5.board()
    v_qf2_n, _ = add_san_move(n3_qe5, v_qf2_b, "Qf2+", "The alternative queen check.")
    v_qf2_n, _ = add_san_move(v_qf2_n, v_qf2_b, "Kh3")

    # 2...g1=N+
    v_g1n_b = v_qf2_n.board()
    v_g1n_n, _ = add_san_move(v_qf2_n, v_g1n_b, "g1=N+")
    v_g1n_n, _ = add_san_move(v_g1n_n, v_g1n_b, "Kg4", "Level game (=).", nags=[10])

    v_qf2_n, _ = add_san_move(v_qf2_n, v_qf2_b, "g1=Q")
    v_qf2_n, _ = add_san_move(v_qf2_n, v_qf2_b, "Bf5+")

    # 3...Qxf5+
    v_qxf5_b = v_qf2_n.board()
    v_qxf5_n, _ = add_san_move(v_qf2_n, v_qxf5_b, "Qxf5+")
    v_qxf5_n, _ = add_san_move(v_qxf5_n, v_qxf5_b, "Qxf5+")
    v_qxf5_n, _ = add_san_move(v_qxf5_n, v_qxf5_b, "Qg6")
    v_qxf5_n, _ = add_san_move(v_qxf5_n, v_qxf5_b, "Qxg6+")
    v_qxf5_n, _ = add_san_move(v_qxf5_n, v_qxf5_b, "Kxg6")
    v_qxf5_n, _ = add_san_move(v_qxf5_n, v_qxf5_b, "Kg4", "Opposition! Draw (=).", nags=[10])

    v_qf2_n, _ = add_san_move(v_qf2_n, v_qf2_b, "Kh6")
    v_qf2_n, _ = add_san_move(v_qf2_n, v_qf2_b, "Qf6+")
    v_qf2_n, _ = add_san_move(v_qf2_n, v_qf2_b, "Kh5")
    v_qf2_n, _ = add_san_move(v_qf2_n, v_qf2_b, "Bg6+!", nags=[1])
    v_qf2_n, _ = add_san_move(v_qf2_n, v_qf2_b, "Qxg6")
    v_qf2_n, _ = add_san_move(v_qf2_n, v_qf2_b, "Qg5+!!", "A miraculous queen sacrifice!", nags=[3])
    v_qf2_n, _ = add_san_move(v_qf2_n, v_qf2_b, "Kxg5", "Stalemate! (1/2-1/2).", nags=[10])

    n3_qh1, _ = add_san_move(n3_qe5, b3, "Qh1+", "Fischer gives check.")
    n3_bh3, _ = add_san_move(n3_qh1, b3, "Bh3", "White blocks the check.")

    # 2...g1=Q perpetual check line
    v_g1q_b = n3_bh3.board()
    v_g1q_n, _ = add_san_move(n3_bh3, v_g1q_b, "g1=Q")
    v_g1q_n, _ = add_san_move(v_g1q_n, v_g1q_b, "Qh5+")
    v_g1q_n, _ = add_san_move(v_g1q_n, v_g1q_b, "Kg7")
    v_g1q_n, _ = add_san_move(v_g1q_n, v_g1q_b, "Qg6+!", nags=[1])
    v_g1q_n, _ = add_san_move(v_g1q_n, v_g1q_b, "Kf8")
    v_g1q_n, _ = add_san_move(v_g1q_n, v_g1q_b, "Qf6+")
    v_g1q_n, _ = add_san_move(v_g1q_n, v_g1q_b, "Ke8")
    v_g1q_n, _ = add_san_move(v_g1q_n, v_g1q_b, "Qe6+")
    v_g1q_n, _ = add_san_move(v_g1q_n, v_g1q_b, "Kd8??", nags=[4])
    v_g1q_n, _ = add_san_move(v_g1q_n, v_g1q_b, "Qd7#", "Checkmate!", nags=[18])

    n3_qxh3, _ = add_san_move(n3_bh3, b3, "Qxh3+", "Black captures the bishop on h3.")
    n3_kxh3, _ = add_san_move(n3_qxh3, b3, "Kxh3", "White recaptures.")
    n3_g1q, _ = add_san_move(n3_kxh3, b3, "g1=Q", "Black promotes to a queen.")
    n3_qe7, _ = add_san_move(n3_g1q, b3, "Qe7+", "White gives perpetual check from the central vantage point.", csl=["Ge7"])
    n3_kh8, _ = add_san_move(n3_qe7, b3, "Kh8", "King steps to the corner.")
    n3_qf8, _ = add_san_move(n3_kh8, b3, "Qf8+", "Continuous checks.")
    n3_kh7, _ = add_san_move(n3_qf8, b3, "Kh7", "King moves.")
    n3_qf7, _ = add_san_move(
        n3_kh7, b3, "Qf7+",
        "Perpetual check secures the draw! Black cannot escape: if Black offers a queen trade, "
        "White transitions into a drawn pawn ending with opposition.\n\n"
        "Takeaway: Queen centralization can establish dynamic parity even when down material by generating unstoppable perpetual checks and stalemate nets.",
        nags=[10]
    )

    # Queen trade endgame continuation: 6...Qg7 7.Qxg7+! Kxg7 8.Kg3! Kf6 9.Kf4 Ke6 10.Ke4 Kd6 11.Kd4 Kc7 12.Kd5 Kb7 13.Kc4! Kc7 14.Kd5 Kd7 15.Ke5=
    v_end_b = n3_qf7.board()
    v_end_n, _ = add_san_move(n3_qf7, v_end_b, "Qg7", "Black offers a queen trade to avoid perpetual check.")
    v_end_n, _ = add_san_move(v_end_n, v_end_b, "Qxg7+!", "White trades queens.", nags=[1])
    v_end_n, _ = add_san_move(v_end_n, v_end_b, "Kxg7")
    v_end_n, _ = add_san_move(v_end_n, v_end_b, "Kg3!", "Opposition!", nags=[1])
    v_end_n, _ = add_san_move(v_end_n, v_end_b, "Kf6")
    v_end_n, _ = add_san_move(v_end_n, v_end_b, "Kf4", "Opposition.")
    v_end_n, _ = add_san_move(v_end_n, v_end_b, "Ke6")
    v_end_n, _ = add_san_move(v_end_n, v_end_b, "Ke4")
    v_end_n, _ = add_san_move(v_end_n, v_end_b, "Kd6")
    v_end_n, _ = add_san_move(v_end_n, v_end_b, "Kd4")
    v_end_n, _ = add_san_move(v_end_n, v_end_b, "Kc7")
    v_end_n, _ = add_san_move(v_end_n, v_end_b, "Kd5")
    v_end_n, _ = add_san_move(v_end_n, v_end_b, "Kb7")
    v_end_n, _ = add_san_move(v_end_n, v_end_b, "Kc4!", nags=[1])
    v_end_n, _ = add_san_move(v_end_n, v_end_b, "Kc7")
    v_end_n, _ = add_san_move(v_end_n, v_end_b, "Kd5")
    v_end_n, _ = add_san_move(v_end_n, v_end_b, "Kd7")
    v_end_n, _ = add_san_move(v_end_n, v_end_b, "Ke5", "Drawn opposition (=).", nags=[10])

    games.append(g3)

    # ----------------------------------------------------
    # Diag 8-4: A. Nimzowitsch vs. V. Vukovic, Kecskemet 1927 (Tactical Centralization)
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Centralizing the Pieces - Example 04",
            "Site": "Kecskemet",
            "Date": "1927.??.??",
            "Round": "8.04",
            "White": "A. Nimzowitsch",
            "Black": "V. Vukovic",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Tactical Motifs in the Struggle for the Centre"
        },
        fen="4r2k/7p/2q5/2p1pQ2/8/P7/6PP/2R4K w - - 0 1",
        comment=(
            "Tactical Centralization: A. Nimzowitsch vs. V. Vukovic, Kecskemet 1927.\n"
            "Position given as a starting diagram.\n\n"
            "The black queen on c6 is very active. White exploits tactical motifs to win the struggle in the centre."
        )
    )
    b4 = g4.board()
    n4 = g4

    # Mainline 1.Qh5!
    n4_qh5, _ = add_san_move(
        n4, b4, "Qh5!",
        "White threatens to win a pawn by trading rooks on c5 and capturing the rook on e8.",
        csl=["Gh5"], cal=["f5h5"], nags=[1]
    )

    # Sideline 1.h3
    v1_h3_b = g4.board()
    v1_h3_n, _ = add_san_move(g4, v1_h3_b, "h3", "Passive play would allow Black counterplay.")
    v1_h3_n, _ = add_san_move(v1_h3_n, v1_h3_b, "c4")
    v1_h3_n, _ = add_san_move(v1_h3_n, v1_h3_b, "Qc2")
    v1_h3_n, _ = add_san_move(v1_h3_n, v1_h3_b, "Rg8", "Black obtains active counterplay.")

    # Sideline 1...Kg7
    v1_kg7_b = n4_qh5.board()
    v1_kg7_n, _ = add_san_move(n4_qh5, v1_kg7_b, "Kg7")
    v1_kg7_n, _ = add_san_move(v1_kg7_n, v1_kg7_b, "Rc3", "White attacks with a decisive rook lift.")

    n4_re7, _ = add_san_move(n4_qh5, b4, "Re7", "Black defends e8.")
    n4_rd1, _ = add_san_move(n4_re7, b4, "Rd1", "White seizes the central d-file, intending a rook invasion to d8.", cal=["d1d8"])
    n4_qg6, _ = add_san_move(n4_rd1, b4, "Qg6", "Black offers a queen trade to relieve pressure.")
    n4_qf3, _ = add_san_move(n4_qg6, b4, "Qf3", "White preserves the queen and threatens an invasion check on f8.", cal=["f3f8"])
    n4_kg7, _ = add_san_move(n4_qf3, b4, "Kg7", "King moves away from the back rank.")
    n4_qd5, _ = add_san_move(
        n4_kg7, b4, "Qd5!",
        "The culmination of White's plan: absolute queen centralization! The queen commands the ideal central square d5.\n\n"
        "Takeaway: Centralizing the queen restricts enemy piece coordination while exerting pressure across both flanks.",
        csl=["Gd5"], cal=["f3d5"], nags=[1]
    )

    games.append(g4)

    # ----------------------------------------------------
    # Diag 8-5: A. Nimzowitsch vs. V. Vukovic, Kecskemet 1927 (Queen Domination)
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Centralizing the Pieces - Example 05",
            "Site": "Kecskemet",
            "Date": "1927.??.??",
            "Round": "8.05",
            "White": "A. Nimzowitsch",
            "Black": "V. Vukovic",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Centralized Queen Dominating the Board"
        },
        fen="8/4r1kp/6q1/2pQp3/8/P7/6PP/3R3K b - - 0 4",
        comment=(
            "Centralized Queen Dominating the Board: A. Nimzowitsch vs. V. Vukovic, Kecskemet 1927.\n"
            "Position given as a starting diagram.\n\n"
            "Now compare this position with the earlier stage of the struggle! White's queen has taken command of the ideal central square d5, "
            "from which she radiates power in all directions."
        )
    )
    b5 = g5.board()
    n5 = g5

    n5_qh5, _ = add_san_move(n5, b5, "Qh5", "Black's queen tries to find an outpost on the flank.")
    n5_rd3, _ = add_san_move(n5_qh5, b5, "Rd3", "White prepares a rook lift to g3.", cal=["d1d3", "d3g3"])
    n5_qf7, _ = add_san_move(n5_rd3, b5, "Qf7", "Black's queen retreats.")
    n5_rg3, _ = add_san_move(n5_qf7, b5, "Rg3+", "Check, driving the king into the corner.")
    n5_kh8, _ = add_san_move(n5_rg3, b5, "Kh8", "King steps aside.")
    n5_qxc5, _ = add_san_move(
        n5_kh8, b5, "Qxc5",
        "Capturing the c5-pawn while keeping total control.",
        csl=["Gc5"], nags=[1]
    )
    n5_qf1, _ = add_san_move(n5_qxc5, b5, "Qf1+", "Spite check.")
    n5_qg1, _ = add_san_move(n5_qf1, b5, "Qg1", "White calmly blocks.")
    n5_rf7, _ = add_san_move(n5_qg1, b5, "Rf7", "Rook defends.")
    n5_h3, _ = add_san_move(n5_rf7, b5, "h3", "Loft for the king.")
    n5_e4, _ = add_san_move(n5_h3, b5, "e4", "Black pushes the passed pawn in desperation.")
    n5_kh2, _ = add_san_move(
        n5_e4, b5, "Kh2",
        "King steps to safety. White won easily in the endgame (1-0).\n\n"
        "Takeaway: A centralized queen on d5 or e5 dominates the entire board, combining attack against undefended pawns with airtight defense.",
        nags=[16]
    )

    games.append(g5)

    # ----------------------------------------------------
    # Diag 8-6: H. Pillsbury vs. G. Marco, Paris 1900 - Move 1 to End
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Centralizing the Pieces - Example 06",
            "Site": "Paris",
            "Date": "1900.??.??",
            "Round": "8.06",
            "White": "H. Pillsbury",
            "Black": "G. Marco",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Posting up a Knight on e5"
        },
        comment=(
            "Pillsbury's Favourite Strategy: 'Posting Up' - H. Pillsbury vs. G. Marco, Paris 1900.\n\n"
            "For the knight especially, it is particularly valuable to have a good position in the centre. "
            "A knight is a close-quarters fighter and has to be brought near to the enemy. "
            "It can intervene rapidly in the action if it has a protected central position. "
            "The central squares d4, d5, e4, e5, and c4, c5, f4, f5 are especially suited for that.\n\n"
            "In this classical encounter, Pillsbury demonstrates how anchoring a knight on e5 with pawns on d4 and f4 "
            "creates an unstoppable attacking base."
        )
    )
    b6 = g6.board()
    n6 = g6

    n6, _ = add_san_move(n6, b6, "d4")
    n6, _ = add_san_move(n6, b6, "d5")
    n6, _ = add_san_move(n6, b6, "c4")
    n6, _ = add_san_move(n6, b6, "e6")
    n6, _ = add_san_move(n6, b6, "Nc3")
    n6, _ = add_san_move(n6, b6, "Nf6")
    n6, _ = add_san_move(n6, b6, "Bg5")
    n6, _ = add_san_move(n6, b6, "Be7")
    n6, _ = add_san_move(n6, b6, "e3")
    n6, _ = add_san_move(n6, b6, "O-O")
    n6, _ = add_san_move(n6, b6, "Nf3")

    # 6...h6!? sideline
    v6_h6_b = n6.board()
    v6_h6_n, _ = add_san_move(n6, v6_h6_b, "h6!?")

    n6, _ = add_san_move(n6, b6, "b6")
    n6, _ = add_san_move(n6, b6, "Bd3")
    n6, _ = add_san_move(n6, b6, "Bb7")
    n6, _ = add_san_move(n6, b6, "cxd5")
    n6, _ = add_san_move(n6, b6, "exd5")

    # 9.O-O sideline
    v9_oo_b = n6.board()
    v9_oo_n, _ = add_san_move(n6, v9_oo_b, "O-O", "Castling kingside immediately is the standard alternative.")

    n6_ne5, _ = add_san_move(
        n6, b6, "Ne5",
        "Pillsbury's favourite strategy, known as 'posting up'. "
        "The knight is supported first by the d4-pawn and then by the f4-pawn.",
        csl=["Ge5", "Gd4"], cal=["f2f4"], nags=[1]
    )

    # 9...c5!? sideline
    v9_c5_b = n6_ne5.board()
    v9_c5_n, _ = add_san_move(n6_ne5, v9_c5_b, "c5!?")

    n6_nbd7, _ = add_san_move(n6_ne5, b6, "Nbd7")
    n6_f4, _ = add_san_move(
        n6_nbd7, b6, "f4",
        "Anchoring the knight firmly on e5 with the f-pawn.",
        csl=["Gf4", "Ge5"]
    )

    # 10...Ne4!? sideline
    v10_ne4_b = n6_f4.board()
    v10_ne4_n, _ = add_san_move(
        n6_f4, v10_ne4_b, "Ne4!?",
        "The only way to put White's strategy to the test would be for Black to make use of a central square for his own knight.",
        nags=[1]
    )
    v10_ne4_n, _ = add_san_move(v10_ne4_n, v10_ne4_b, "Bxe7")
    v10_ne4_n, _ = add_san_move(v10_ne4_n, v10_ne4_b, "Qxe7")
    v10_ne4_n, _ = add_san_move(v10_ne4_n, v10_ne4_b, "Bxe4")
    v10_ne4_n, _ = add_san_move(v10_ne4_n, v10_ne4_b, "dxe4")
    v10_ne4_n, _ = add_san_move(v10_ne4_n, v10_ne4_b, "O-O")
    v10_ne4_n, _ = add_san_move(v10_ne4_n, v10_ne4_b, "f6", "With a normal position.")

    n6_c5, _ = add_san_move(n6_f4, b6, "c5", "Black challenges the central pawn chain.")
    n6_oo, _ = add_san_move(n6_c5, b6, "O-O", "White completes kingside development.")

    # 11...cxd4 sideline
    v11_cxd4_b = n6_oo.board()
    v11_cxd4_n, _ = add_san_move(n6_oo, v11_cxd4_b, "cxd4", "Better is this central liquidation.")
    v11_cxd4_n, _ = add_san_move(v11_cxd4_n, v11_cxd4_b, "exd4")
    v11_cxd4_n, _ = add_san_move(v11_cxd4_n, v11_cxd4_b, "Ne4!?")

    n6_c4, _ = add_san_move(
        n6_oo, b6, "c4?",
        "A typical mistake. Black removes the pressure on the centre. His queenside initiative will come too late.",
        nags=[2]
    )
    n6_bc2, _ = add_san_move(n6_c4, b6, "Bc2", "Bishop retreats safely along the b1-h7 diagonal.")
    n6_a6, _ = add_san_move(n6_bc2, b6, "a6", "Black prepares queenside expansion.")

    # 13.a4 sideline
    v13_a4_b = n6_a6.board()
    v13_a4_n, _ = add_san_move(n6_a6, v13_a4_b, "a4", "The flank pawn thrust is also quite playable.")

    n6_qf3, _ = add_san_move(
        n6_a6, b6, "Qf3!",
        "Controls e4 and eyes the kingside. Advancing the a-pawn was also playable.",
        csl=["Qf3"], cal=["d1f3", "f3h3"], nags=[1]
    )
    n6_b5, _ = add_san_move(n6_qf3, b6, "b5", "Black continues on the flank.")
    n6_qh3, _ = add_san_move(
        n6_b5, b6, "Qh3",
        "Directly threatening h7 and e7. Black must defend against knight captures on d7.",
        csl=["Qh3"], cal=["f3h3"]
    )

    # 14...Nxe5? sideline
    v14_nxe5_b = n6_qh3.board()
    v14_nxe5_n, _ = add_san_move(n6_qh3, v14_nxe5_b, "Nxe5?", nags=[2])
    v14_nxe5_n, _ = add_san_move(v14_nxe5_n, v14_nxe5_b, "dxe5!", nags=[1])
    v14_nxe5_n, _ = add_san_move(v14_nxe5_n, v14_nxe5_b, "Ne4")
    v14_nxe5_n, _ = add_san_move(v14_nxe5_n, v14_nxe5_b, "Nxe4")
    v14_nxe5_n, _ = add_san_move(v14_nxe5_n, v14_nxe5_b, "dxe4")
    v14_nxe5_n, _ = add_san_move(v14_nxe5_n, v14_nxe5_b, "Rad1")
    v14_nxe5_n, _ = add_san_move(v14_nxe5_n, v14_nxe5_b, "Qe8")
    v14_nxe5_n, _ = add_san_move(v14_nxe5_n, v14_nxe5_b, "Bxe7")
    v14_nxe5_n, _ = add_san_move(v14_nxe5_n, v14_nxe5_b, "Qxe7")
    v14_nxe5_n, _ = add_san_move(v14_nxe5_n, v14_nxe5_b, "Rd7", "+-", nags=[18])

    # 14...h6? sideline
    v14_h6_b = n6_qh3.board()
    v14_h6_n, _ = add_san_move(n6_qh3, v14_h6_b, "h6?", nags=[2])
    v14_h6_n, _ = add_san_move(v14_h6_n, v14_h6_b, "Bxh6!", nags=[1])
    v14_h6_n, _ = add_san_move(v14_h6_n, v14_h6_b, "gxh6")
    v14_h6_n, _ = add_san_move(v14_h6_n, v14_h6_b, "Qxh6", "Followed by a crushing rook lift to g3.")

    n6_g6, _ = add_san_move(n6_qh3, b6, "g6", "Weakening the dark squares around the king.")
    n6_f5, _ = add_san_move(
        n6_g6, b6, "f5!",
        "White opens lines for an attack.",
        csl=["Gf5"], cal=["f4f5"], nags=[1]
    )
    n6_b4, _ = add_san_move(n6_f5, b6, "b4", "Counter-attacking White's knight.")

    # 16...bxc3? sideline
    v16_bxc3_b = n6_b4.board()
    v16_bxc3_n, _ = add_san_move(n6_b4, v16_bxc3_b, "fxg6!")
    v16_bxc3_n, _ = add_san_move(v16_bxc3_n, v16_bxc3_b, "bxc3?", nags=[2])
    v16_bxc3_n, _ = add_san_move(v16_bxc3_n, v16_bxc3_b, "Rxf6!", nags=[1])
    v16_bxc3_n, _ = add_san_move(v16_bxc3_n, v16_bxc3_b, "Bxf6")
    v16_bxc3_n, _ = add_san_move(v16_bxc3_n, v16_bxc3_b, "Bxf6")
    v16_bxc3_n, _ = add_san_move(v16_bxc3_n, v16_bxc3_b, "fxg6")
    v16_bxc3_n, _ = add_san_move(v16_bxc3_n, v16_bxc3_b, "Qe6+", "+-", nags=[18])

    n6_fxg6, _ = add_san_move(n6_b4, b6, "fxg6!", "Opening the f-file.", nags=[1])
    n6_hxg6, _ = add_san_move(n6_fxg6, b6, "hxg6")

    # 17.Nxd7! sideline
    v17_nxd7_b = n6_hxg6.board()
    v17_nxd7_n, _ = add_san_move(n6_hxg6, v17_nxd7_b, "Nxd7!", "Even simpler is this immediate liquidation.", nags=[1])
    v17_nxd7_n, _ = add_san_move(v17_nxd7_n, v17_nxd7_b, "Nxd7")
    v17_nxd7_n, _ = add_san_move(v17_nxd7_n, v17_nxd7_b, "Bxg6!", nags=[1])
    v17_nxd7_n, _ = add_san_move(v17_nxd7_n, v17_nxd7_b, "fxg6")
    v17_nxd7_n, _ = add_san_move(v17_nxd7_n, v17_nxd7_b, "Qe6+")
    v17_nxd7_n, _ = add_san_move(v17_nxd7_n, v17_nxd7_b, "Kg7")
    v17_nxd7_n, _ = add_san_move(v17_nxd7_n, v17_nxd7_b, "Bxe7", "+-", nags=[18])

    n6_qh4, _ = add_san_move(
        n6_hxg6, b6, "Qh4!?",
        "Setting up devastating pins along the f-file.",
        csl=["Qh4"]
    )
    n6_bxc3, _ = add_san_move(n6_qh4, b6, "bxc3", "Black grabs the knight on c3.")
    n6_nxd7, _ = add_san_move(
        n6_bxc3, b6, "Nxd7!",
        "The knight has done a splendid job, liquidating Black's defensive knight.",
        nags=[1]
    )
    n6_qxd7, _ = add_san_move(n6_nxd7, b6, "Qxd7", "Queen recaptures.")
    n6_rxf6, _ = add_san_move(
        n6_qxd7, b6, "Rxf6!",
        "Crushing exchange sacrifice destroying Black's defense! Black cannot fend off White's attack.",
        csl=["Rf6"], cal=["f1f6"], nags=[1]
    )
    n6_a5, _ = add_san_move(n6_rxf6, b6, "a5", "Black has no defense.")

    # 20.Bxg6! sideline
    v20_bxg6_b = n6_a5.board()
    v20_bxg6_n, _ = add_san_move(n6_a5, v20_bxg6_b, "Bxg6!", "The immediate bishop sacrifice is also crushing.", nags=[1])
    v20_bxg6_n, _ = add_san_move(v20_bxg6_n, v20_bxg6_b, "fxg6")
    v20_bxg6_n, _ = add_san_move(v20_bxg6_n, v20_bxg6_b, "Rxg6+")
    v20_bxg6_n, _ = add_san_move(v20_bxg6_n, v20_bxg6_b, "Kf7")
    v20_bxg6_n, _ = add_san_move(v20_bxg6_n, v20_bxg6_b, "Rf1+")
    v20_bxg6_n, _ = add_san_move(v20_bxg6_n, v20_bxg6_b, "Ke8")
    v20_bxg6_n, _ = add_san_move(v20_bxg6_n, v20_bxg6_b, "Rxf8+")
    v20_bxg6_n, _ = add_san_move(v20_bxg6_n, v20_bxg6_b, "Bxf8")
    v20_bxg6_n, _ = add_san_move(v20_bxg6_n, v20_bxg6_b, "Qh5", "+-", nags=[18])

    n6_raf1, _ = add_san_move(
        n6_a5, b6, "Raf1",
        "Doubling rooks on the open f-file.",
        cal=["a1f1"]
    )
    n6_ra6, _ = add_san_move(n6_raf1, b6, "Ra6", "Desperation defense.")
    n6_bxg6, _ = add_san_move(
        n6_ra6, b6, "Bxg6!",
        "Decisive breakthrough sacrifice!",
        csl=["Gg6"], cal=["c2g6"], nags=[1]
    )
    n6_fxg6, _ = add_san_move(n6_bxg6, b6, "fxg6", "Black must take.")
    n6_rxf8, _ = add_san_move(n6_fxg6, b6, "Rxf8+", "White captures the rook with check.", nags=[1])
    n6_bxf8, _ = add_san_move(n6_rxf8, b6, "Bxf8", "Bishop takes back.")
    n6_rxf8_check, _ = add_san_move(
        n6_bxf8, b6, "Rxf8+!",
        "Second rook sacrifice delivers the knockout punch! Black resigned.",
        csl=["Gf8"], cal=["f1f8"], nags=[1]
    )
    n6_kxf8, _ = add_san_move(n6_rxf8_check, b6, "Kxf8", "King must capture.")
    n6_qh8, _ = add_san_move(n6_kxf8, b6, "Qh8+", "King hunt begins.", nags=[1])
    n6_kf7, _ = add_san_move(n6_qh8, b6, "Kf7", "King moves.")
    n6_qh7, _ = add_san_move(n6_kf7, b6, "Qh7+", "Driving the king into the open.", nags=[1])

    # 25...Ke6 sideline
    v25_ke6_b = n6_qh7.board()
    v25_ke6_n, _ = add_san_move(n6_qh7, v25_ke6_b, "Ke6")
    v25_ke6_n, _ = add_san_move(v25_ke6_n, v25_ke6_b, "Qxg6#", "Checkmate with the queen!", nags=[18])

    n6_ke8, _ = add_san_move(n6_qh7, b6, "Ke8", "King retreats to the back rank.")
    n6_qxd7, _ = add_san_move(
        n6_ke8, b6, "Qxd7+",
        "White wins Black's queen with unstoppable mate to follow (1-0).\n\n"
        "Takeaway: When your knight commands a central outpost, anchored by pawns on d4 and f4, "
        "do not let the opponent challenge it. Keep the center open and coordinate all major pieces for a crushing breakthrough.",
        nags=[18]
    )

    games.append(g6)

    # ----------------------------------------------------
    # Diag 8-7: H. Pillsbury vs. G. Marco, Paris 1900 - Move 1 to End (Opening Lines)
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Centralizing the Pieces - Example 07",
            "Site": "Paris",
            "Date": "1900.??.??",
            "Round": "8.07",
            "White": "H. Pillsbury",
            "Black": "G. Marco",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Opening Lines Against the Black King"
        },
        comment=(
            "Opening Lines: H. Pillsbury vs. G. Marco, Paris 1900.\n\n"
            "White uses the dominant outpost on e5 to blast open lines against the black king.\n\n"
            "Featured moment begins at move fifteen after Black's kingside pawn advance."
        )
    )
    b7 = g7.board()
    n7 = g7
    n7, _ = add_san_move(n7, b7, "d4")
    n7, _ = add_san_move(n7, b7, "d5")
    n7, _ = add_san_move(n7, b7, "c4")
    n7, _ = add_san_move(n7, b7, "e6")
    n7, _ = add_san_move(n7, b7, "Nc3")
    n7, _ = add_san_move(n7, b7, "Nf6")
    n7, _ = add_san_move(n7, b7, "Bg5")
    n7, _ = add_san_move(n7, b7, "Be7")
    n7, _ = add_san_move(n7, b7, "e3")
    n7, _ = add_san_move(n7, b7, "O-O")
    n7, _ = add_san_move(n7, b7, "Nf3")
    n7, _ = add_san_move(n7, b7, "b6")
    n7, _ = add_san_move(n7, b7, "Bd3")
    n7, _ = add_san_move(n7, b7, "Bb7")
    n7, _ = add_san_move(n7, b7, "cxd5")
    n7, _ = add_san_move(n7, b7, "exd5")
    n7, _ = add_san_move(n7, b7, "Ne5")
    n7, _ = add_san_move(n7, b7, "Nbd7")
    n7, _ = add_san_move(n7, b7, "f4")
    n7, _ = add_san_move(n7, b7, "c5")
    n7, _ = add_san_move(n7, b7, "O-O")
    n7, _ = add_san_move(n7, b7, "c4")
    n7, _ = add_san_move(n7, b7, "Bc2")
    n7, _ = add_san_move(n7, b7, "a6")
    n7, _ = add_san_move(n7, b7, "Qf3")
    n7, _ = add_san_move(n7, b7, "b5")
    n7, _ = add_san_move(n7, b7, "Qh3")
    n7, _ = add_san_move(n7, b7, "g6")

    # Move 15 is Diagram 8-7
    n7_f5, _ = add_san_move(
        n7, b7, "f5!",
        "Featured moment: White opens lines for the kingside attack!",
        csl=["Gf5", "Ge5"], cal=["f4f5", "e5d7"], nags=[1]
    )
    n7_b4, _ = add_san_move(n7_f5, b7, "b4", "Black attacks the knight.")
    n7_fxg6, _ = add_san_move(n7_b4, b7, "fxg6!", "Opening the f-file.", nags=[1])
    n7_hxg6, _ = add_san_move(n7_fxg6, b7, "hxg6")
    n7_qh4, _ = add_san_move(n7_hxg6, b7, "Qh4!?", "Setting up tactical pins along the f-file.")
    n7_bxc3, _ = add_san_move(n7_qh4, b7, "bxc3")
    n7_nxd7, _ = add_san_move(n7_bxc3, b7, "Nxd7!", "Removing Black's key defender.", nags=[1])
    n7_qxd7, _ = add_san_move(n7_nxd7, b7, "Qxd7")
    n7_rxf6, _ = add_san_move(n7_qxd7, b7, "Rxf6!", "Decisive exchange sacrifice (+-).", csl=["Rf6"], cal=["f1f6"], nags=[1])
    n7_a5, _ = add_san_move(n7_rxf6, b7, "a5")
    n7_raf1, _ = add_san_move(n7_a5, b7, "Raf1")
    n7_ra6, _ = add_san_move(n7_raf1, b7, "Ra6")
    n7_bxg6, _ = add_san_move(n7_ra6, b7, "Bxg6!", nags=[1])
    n7_fxg6, _ = add_san_move(n7_bxg6, b7, "fxg6")
    n7_rxf8, _ = add_san_move(n7_fxg6, b7, "Rxf8+", nags=[1])
    n7_bxf8, _ = add_san_move(n7_rxf8, b7, "Bxf8")
    n7_rxf8_check, _ = add_san_move(n7_bxf8, b7, "Rxf8+!", nags=[1])
    n7_kxf8, _ = add_san_move(n7_rxf8_check, b7, "Kxf8")
    n7_qh8, _ = add_san_move(n7_kxf8, b7, "Qh8+", nags=[1])
    n7_kf7, _ = add_san_move(n7_qh8, b7, "Kf7")
    n7_qh7, _ = add_san_move(n7_kf7, b7, "Qh7+", nags=[1])
    n7_ke8, _ = add_san_move(n7_qh7, b7, "Ke8")
    n7_qxd7, _ = add_san_move(
        n7_ke8, b7, "Qxd7+",
        "White wins decisively (1-0).\n\n"
        "Takeaway: Use the central outpost to spearhead pawn breaks that pry open attacking lines against the enemy king.",
        nags=[18]
    )

    games.append(g7)

    # ----------------------------------------------------
    # Diag 8-8: H. Pillsbury vs. G. Marco, Paris 1900 - Move 1 to End (Finishing Blow)
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "Centralizing the Pieces - Example 08",
            "Site": "Paris",
            "Date": "1900.??.??",
            "Round": "8.08",
            "White": "H. Pillsbury",
            "Black": "G. Marco",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Decisive Breakthrough on the Kingside"
        },
        comment=(
            "The Decisive Breakthrough: H. Pillsbury vs. G. Marco, Paris 1900.\n\n"
            "The final breakthrough! The knight on e5 commanded the entire board, immobilized Black's pieces, "
            "and paved the way for this devastating sacrifice.\n\n"
            "Featured moment begins at move twenty-one after Black defends along the sixth rank."
        )
    )
    b8 = g8.board()
    n8 = g8
    n8, _ = add_san_move(n8, b8, "d4")
    n8, _ = add_san_move(n8, b8, "d5")
    n8, _ = add_san_move(n8, b8, "c4")
    n8, _ = add_san_move(n8, b8, "e6")
    n8, _ = add_san_move(n8, b8, "Nc3")
    n8, _ = add_san_move(n8, b8, "Nf6")
    n8, _ = add_san_move(n8, b8, "Bg5")
    n8, _ = add_san_move(n8, b8, "Be7")
    n8, _ = add_san_move(n8, b8, "e3")
    n8, _ = add_san_move(n8, b8, "O-O")
    n8, _ = add_san_move(n8, b8, "Nf3")
    n8, _ = add_san_move(n8, b8, "b6")
    n8, _ = add_san_move(n8, b8, "Bd3")
    n8, _ = add_san_move(n8, b8, "Bb7")
    n8, _ = add_san_move(n8, b8, "cxd5")
    n8, _ = add_san_move(n8, b8, "exd5")
    n8, _ = add_san_move(n8, b8, "Ne5")
    n8, _ = add_san_move(n8, b8, "Nbd7")
    n8, _ = add_san_move(n8, b8, "f4")
    n8, _ = add_san_move(n8, b8, "c5")
    n8, _ = add_san_move(n8, b8, "O-O")
    n8, _ = add_san_move(n8, b8, "c4")
    n8, _ = add_san_move(n8, b8, "Bc2")
    n8, _ = add_san_move(n8, b8, "a6")
    n8, _ = add_san_move(n8, b8, "Qf3")
    n8, _ = add_san_move(n8, b8, "b5")
    n8, _ = add_san_move(n8, b8, "Qh3")
    n8, _ = add_san_move(n8, b8, "g6")
    n8, _ = add_san_move(n8, b8, "f5")
    n8, _ = add_san_move(n8, b8, "b4")
    n8, _ = add_san_move(n8, b8, "fxg6")
    n8, _ = add_san_move(n8, b8, "hxg6")
    n8, _ = add_san_move(n8, b8, "Qh4")
    n8, _ = add_san_move(n8, b8, "bxc3")
    n8, _ = add_san_move(n8, b8, "Nxd7")
    n8, _ = add_san_move(n8, b8, "Qxd7")
    n8, _ = add_san_move(n8, b8, "Rxf6")
    n8, _ = add_san_move(n8, b8, "a5")
    n8, _ = add_san_move(n8, b8, "Raf1")
    n8, _ = add_san_move(n8, b8, "Ra6")

    # Move 21 is Diagram 8-8
    n8_bxg6, _ = add_san_move(
        n8, b8, "Bxg6!",
        "Featured moment: Decisive breakthrough sacrifice!",
        csl=["Gg6", "Gf8"], cal=["c2g6", "f6f8"], nags=[3]
    )
    n8_fxg6, _ = add_san_move(n8_bxg6, b8, "fxg6", "Black must take.")
    n8_rxf8, _ = add_san_move(n8_fxg6, b8, "Rxf8+", "White captures the rook with check.", nags=[1])
    n8_bxf8, _ = add_san_move(n8_rxf8, b8, "Bxf8", "Bishop takes back.")
    n8_rxf8_check, _ = add_san_move(
        n8_bxf8, b8, "Rxf8+!",
        "Second rook sacrifice delivers the knockout punch! Black resigned.",
        csl=["Gf8"], cal=["f1f8"], nags=[3]
    )
    n8_kxf8, _ = add_san_move(n8_rxf8_check, b8, "Kxf8", "King must capture.")
    n8_qh8, _ = add_san_move(n8_kxf8, b8, "Qh8+", "King hunt begins.", nags=[1])
    n8_kf7, _ = add_san_move(n8_qh8, b8, "Kf7", "King moves.")
    n8_qh7, _ = add_san_move(n8_kf7, b8, "Qh7+", "Driving the king into the open.", nags=[1])

    # 25...Ke6 sideline
    v25_ke6_b = n8_qh7.board()
    v25_ke6_n, _ = add_san_move(n8_qh7, v25_ke6_b, "Ke6")
    v25_ke6_n, _ = add_san_move(v25_ke6_n, v25_ke6_b, "Qxg6#", "Checkmate with the queen!", nags=[18])

    n8_ke8, _ = add_san_move(n8_qh7, b8, "Ke8", "King retreats to the back rank.")
    n8_qxd7, _ = add_san_move(
        n8_ke8, b8, "Qxd7+",
        "White wins Black's queen with unstoppable mate to follow (1-0).\n\n"
        "Takeaway: Overwhelming centralization creates the tactical foundation for unstoppable sacrifices.",
        nags=[18]
    )

    games.append(g8)

    return games


def build_ch08_book_exercises():
    games = []

    # ----------------------------------------------------
    # Ex 8-1: B. Spassky vs. R. Fischer, Mar del Plata 1960
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Centralizing the Pieces - Book Exercise 01",
            "Site": "Mar del Plata",
            "Date": "1960.??.??",
            "Round": "8.09",
            "White": "B. Spassky",
            "Black": "R. Fischer",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★★",
            "Points": "3"
        },
        fen="5r1k/pp2b1rp/8/6q1/3QR3/2pN4/P1P2RP1/6K1 w - - 0 1",
        comment=(
            "EXERCISE 8-1 (3 points)\n"
            "Position given as a starting diagram.\n\n"
            "White to move. Find the path to centralization and material gain!"
        ),
        csl=["Ge5", "Gd8"], cal=["e4e5", "f8d8"]
    )
    b1 = g1.board()

    # Mainline: 1.Re5!
    n1_re5, _ = add_san_move(
        g1, b1, "Re5!",
        "Centralizing the rook and attacking the queen! (3 points).",
        csl=["Ge5"], cal=["e4e5"], nags=[3]
    )

    # Sideline 1.Rxf8+?
    v_rxf8_b = g1.board()
    v_rxf8_n, _ = add_san_move(g1, v_rxf8_b, "Rxf8+?", "Premature exchange only earns 1 point.", nags=[2])
    v_rxf8_n, _ = add_san_move(v_rxf8_n, v_rxf8_b, "Bxf8", "Recapture.")
    v_rxf8_n, _ = add_san_move(v_rxf8_n, v_rxf8_b, "Ne5??", "Careless knight move allows instant mate.", nags=[4])
    v_rxf8_n, _ = add_san_move(v_rxf8_n, v_rxf8_b, "Qxg2#", "Checkmate on g2! (-+).", nags=[18])

    # Sideline 1.Ne5?
    v_ne5_b = g1.board()
    v_ne5_n, _ = add_san_move(g1, v_ne5_b, "Ne5?", "Premature knight move fails to tactics.", nags=[2])
    v_ne5_n, _ = add_san_move(v_ne5_n, v_ne5_b, "Rxf2", "Black sacrifices the rook.")
    v_ne5_n, _ = add_san_move(v_ne5_n, v_ne5_b, "Qxf2", "Recapture.")
    v_ne5_n, _ = add_san_move(v_ne5_n, v_ne5_b, "Bc5!", "Deadly pin on the queen!", nags=[1])
    v_ne5_n, _ = add_san_move(v_ne5_n, v_ne5_b, "Qxc5", "Forced capture.")
    v_ne5_n, _ = add_san_move(v_ne5_n, v_ne5_b, "Qxg2#", "Checkmate! (-+).", nags=[18])

    # 1...Qg6 sideline
    v_qg6_b = n1_re5.board()
    v_qg6_n, _ = add_san_move(n1_re5, v_qg6_b, "Qg6", "Queen steps aside.")
    v_qg6_n, _ = add_san_move(v_qg6_n, v_qg6_b, "Rxe7", "White wins a clean bishop (+-).", nags=[18])

    # 1...Qh4 sideline
    v_qh4_b = n1_re5.board()
    v_qh4_n, _ = add_san_move(n1_re5, v_qh4_b, "Qh4", "Flank retreat.")
    v_qh4_n, _ = add_san_move(v_qh4_n, v_qh4_b, "Rxf8+", "Trading rooks with check.")
    v_qh4_n, _ = add_san_move(v_qh4_n, v_qh4_b, "Bxf8", "Recapture.")
    v_qh4_n, _ = add_san_move(v_qh4_n, v_qh4_b, "Qxh4", "White wins Black's queen (+-).", nags=[18])

    # 1...Qf6 sideline
    v_qf6_b = n1_re5.board()
    v_qf6_n, _ = add_san_move(n1_re5, v_qf6_b, "Qf6", "Defending.")
    v_qf6_n, _ = add_san_move(v_qf6_n, v_qf6_b, "Qd6!", "Decisive centralization winning a piece (+-).", nags=[18])

    # Mainline continuation 1...Rd8
    n1_rd8, _ = add_san_move(n1_re5, b1, "Rd8", "Black attacks White's queen.")
    n1_qe4, _ = add_san_move(
        n1_rd8, b1, "Qe4!",
        "Central queen maneuver keeping all tactical threats alive!",
        csl=["Ge4"], cal=["d4e4"], nags=[3]
    )
    n1_qh4, _ = add_san_move(n1_qe4, b1, "Qh4", "Black queen retreats to h4.")
    n1_rf4, _ = add_san_move(
        n1_qh4, b1, "Rf4",
        "Pinning and winning! Black resigned (1-0).",
        csl=["Gf4"], cal=["f2f4"], nags=[18]
    )

    # Resignation branch 3...Qg3 4.Rxe7
    v_res_b = n1_rf4.board()
    v_res_n, _ = add_san_move(n1_rf4, v_res_b, "Qg3", "Desperation try.")
    v_res_n, _ = add_san_move(v_res_n, v_res_b, "Rxe7", "White wins decisive material (+-).", nags=[18])

    games.append(g1)

    # ----------------------------------------------------
    # Ex 8-2: A. Nimzowitsch vs. O. Duras, San Sebastian 1912
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Centralizing the Pieces - Book Exercise 02",
            "Site": "San Sebastian",
            "Date": "1912.??.??",
            "Round": "8.10",
            "White": "A. Nimzowitsch",
            "Black": "O. Duras",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★★",
            "Points": "3"
        },
        fen="1k1r3r/pp2b1p1/1q2p1p1/3pP3/bP6/8/P1NQ1PPP/R1B2RK1 w - - 0 1",
        comment=(
            "EXERCISE 8-2 (3 points)\n"
            "Position given as a starting diagram.\n\n"
            "White to move. Centralize your pieces to dominate the position!"
        ),
        csl=["Gd4", "Ge3"], cal=["c2d4", "d2e3"]
    )
    b2 = g2.board()

    # Mainline: 1.Nd4!
    n2_nd4, _ = add_san_move(
        g2, b2, "Nd4!",
        "The knight reaches the dream square d4! (3 points). "
        "White blockades Black's passed pawn and establishes a splendid central post.",
        csl=["Gd4"], cal=["c2d4"], nags=[3]
    )

    # Sideline 1.Qd3?
    v_qd3_b = g2.board()
    v_qd3_n, _ = add_san_move(g2, v_qd3_b, "Qd3?", "Premature queen move is bad.", nags=[2])
    v_qd3_n, _ = add_san_move(v_qd3_n, v_qd3_b, "Bb5", "Black seizes the initiative (-+).", nags=[15])

    # Sideline 1.Bb2
    v_bb2_b = g2.board()
    v_bb2_n, _ = add_san_move(g2, v_bb2_b, "Bb2", "Allows Black to swap off the strong knight (1 point).")
    v_bb2_n, _ = add_san_move(v_bb2_n, v_bb2_b, "Bxc2")
    v_bb2_n, _ = add_san_move(v_bb2_n, v_bb2_b, "Qxc2")
    v_bb2_n, _ = add_san_move(v_bb2_n, v_bb2_b, "Qxb4")
    v_bb2_n, _ = add_san_move(v_bb2_n, v_bb2_b, "Rab1")
    v_bb2_n, _ = add_san_move(v_bb2_n, v_bb2_b, "Rc8")
    v_bb2_n, _ = add_san_move(v_bb2_n, v_bb2_b, "Qxg6")
    v_bb2_n, _ = add_san_move(v_bb2_n, v_bb2_b, "Rxh2!!", nags=[3])
    v_bb2_n, _ = add_san_move(v_bb2_n, v_bb2_b, "Kxh2")
    v_bb2_n, _ = add_san_move(v_bb2_n, v_bb2_b, "Qh4+")
    v_bb2_n, _ = add_san_move(v_bb2_n, v_bb2_b, "Kg1")
    v_bb2_n, _ = add_san_move(v_bb2_n, v_bb2_b, "Rh8")
    v_bb2_n, _ = add_san_move(v_bb2_n, v_bb2_b, "f3")
    v_bb2_n, _ = add_san_move(v_bb2_n, v_bb2_b, "Bc5+", "-+", nags=[15])

    # 1...Bxb4 sideline
    v_bxb4_b = n2_nd4.board()
    v_bxb4_n, _ = add_san_move(n2_nd4, v_bxb4_b, "Bxb4", "Greedy pawn grab opens lines for White.")
    v_bxb4_n, _ = add_san_move(v_bxb4_n, v_bxb4_b, "Qd3", "White obtains a strong queenside initiative.", nags=[14])

    n2_rh5, _ = add_san_move(n2_nd4, b2, "Rh5!", "Black activates the rook on the h-file.", nags=[1])
    n2_qd3, _ = add_san_move(n2_rh5, b2, "Qd3", "Queen centralization preparing defense and queenside initiative.")
    n2_rdh8, _ = add_san_move(n2_qd3, b2, "Rdh8?!", "Black doubles rooks on the h-file.", nags=[6])
    n2_h3, _ = add_san_move(n2_rdh8, b2, "h3", "Loft and defense against kingside assault.")
    n2_g5, _ = add_san_move(n2_h3, b2, "g5?!", "Black pushes pawns.", nags=[6])
    n2_be3, _ = add_san_move(n2_g5, b2, "Be3", "Bishop develops actively to e3.")

    # 5.Rfc1! alternative
    v_rfc1_b = n2_be3.board()
    v_rfc1_n, _ = add_san_move(n2_be3, v_rfc1_b, "g4")
    v_rfc1_n, _ = add_san_move(v_rfc1_n, v_rfc1_b, "Rfc1!", "Lifting the rook into the attack is also very strong.", nags=[1])

    n2_g4, _ = add_san_move(n2_be3, b2, "g4", "Black pushes.")
    n2_nf5, _ = add_san_move(n2_g4, b2, "Nf5", "Knight jumps into the f5 outpost!", csl=["Gf5"])

    # 5...Qd8 sideline
    v_qd8_b = n2_nf5.board()
    v_qd8_n, _ = add_san_move(n2_nf5, v_qd8_b, "Qd8", "Passive queen retreat.")
    v_qd8_n, _ = add_san_move(v_qd8_n, v_qd8_b, "Nxe7", "Removing the defender.")
    v_qd8_n, _ = add_san_move(v_qd8_n, v_qd8_b, "Qxe7", "Recapture.")
    v_qd8_n, _ = add_san_move(v_qd8_n, v_qd8_b, "Qd4", "Dominating queen centralization (+-).", nags=[16])

    n2_bb5, _ = add_san_move(n2_nf5, b2, "Bb5", "Black counter-attacks.")
    n2_qa3, _ = add_san_move(n2_bb5, b2, "Qa3", "Queen hits a6 and b4.")
    n2_qa6, _ = add_san_move(n2_qa3, b2, "Qa6", "Queen trade offered.")
    n2_qxa6, _ = add_san_move(n2_qa6, b2, "Qxa6", "Trading queens.")
    n2_bxa6, _ = add_san_move(n2_qxa6, b2, "Bxa6", "Recapture.")
    n2_nxe7, _ = add_san_move(n2_bxa6, b2, "Nxe7", "Winning the bishop.")
    n2_bxf1, _ = add_san_move(n2_nxe7, b2, "Bxf1", "Black takes the exchange.")
    n2_rxf1, _ = add_san_move(n2_bxf1, b2, "Rxf1", "White recaptures with overwhelming positional advantage (1-0).", nags=[16])

    games.append(g2)

    # ----------------------------------------------------
    # Ex 8-3: R. Fischer vs. F. Olafsson, Belgrade 1959
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Centralizing the Pieces - Book Exercise 03",
            "Site": "Belgrade",
            "Date": "1959.??.??",
            "Round": "8.11",
            "White": "R. Fischer",
            "Black": "F. Olafsson",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="r1b1kb1r/4p2p/pqp1pnp1/3pB3/3N4/5N2/PPP2PPP/R2Q1RK1 w kq - 0 1",
        comment=(
            "EXERCISE 8-3 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "White to move. Strike in the centre to punish Black's backward e6-pawn!"
        ),
        csl=["Gg5", "Ge6"], cal=["f3g5", "d4e6"]
    )
    b3 = g3.board()

    # Mainline: 1.Ng5!
    n3_ng5, _ = add_san_move(
        g3, b3, "Ng5!",
        "Attacking the weak e6-pawn! (1 point).",
        csl=["Gg5", "Ge6"], cal=["f3g5"], nags=[3]
    )

    # Sideline 1...c5
    v_c5_b = n3_ng5.board()
    v_c5_n, _ = add_san_move(n3_ng5, v_c5_b, "c5", "Challenging White's knight.")
    v_c5_n, _ = add_san_move(v_c5_n, v_c5_b, "Ndxe6!", "Tactical knight sacrifice.", nags=[1])
    v_c5_n, _ = add_san_move(v_c5_n, v_c5_b, "Bxe6", "Recapture.")
    v_c5_n, _ = add_san_move(v_c5_n, v_c5_b, "Bxf6", "Removing the defensive knight.")
    v_c5_n, _ = add_san_move(v_c5_n, v_c5_b, "exf6", "Recapture.")
    v_c5_n, _ = add_san_move(v_c5_n, v_c5_b, "Nxe6", "Recapturing on e6.")
    v_c5_n, _ = add_san_move(v_c5_n, v_c5_b, "Qxe6", "Taking with the queen falls into a fatal pin.")
    v_c5_n, _ = add_san_move(v_c5_n, v_c5_b, "Re1", "White wins Black's queen (+-). (1 point)", nags=[18])

    n3_bh6, _ = add_san_move(n3_ng5, b3, "Bh6", "Black defends e6.")
    n3_ndxe6, _ = add_san_move(
        n3_bh6, b3, "Ndxe6",
        "Liquidating into a dominant central ending! (1 point).",
        csl=["Ge6"], cal=["d4e6"], nags=[1]
    )
    n3_bxg5, _ = add_san_move(n3_ndxe6, b3, "Bxg5", "Bishop trades.")
    n3_nxg5, _ = add_san_move(n3_bxg5, b3, "Nxg5", "Recapture.")
    n3_oo, _ = add_san_move(n3_nxg5, b3, "O-O", "Black castles.")
    n3_qd2, _ = add_san_move(n3_oo, b3, "Qd2", "Developing the queen.")
    n3_bf5, _ = add_san_move(n3_qd2, b3, "Bf5", "Bishop develops.")
    n3_rae1, _ = add_san_move(n3_bf5, b3, "Rae1", "White has clear positional dominance (+-).", nags=[16])

    games.append(g3)

    # ----------------------------------------------------
    # Ex 8-4: A. Rubinstein vs. B. Nikolaev, Russian Ch, Kiev 1903
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Centralizing the Pieces - Book Exercise 04",
            "Site": "Russian Ch, Kiev",
            "Date": "1903.??.??",
            "Round": "8.12",
            "White": "A. Rubinstein",
            "Black": "B. Nikolaev",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="r2q1rk1/pb1nbppp/1pp3n1/3pN3/3P4/2NBP1B1/PP3PPP/R2Q1RK1 w - - 0 1",
        comment=(
            "EXERCISE 8-4 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "White to move. Consolidate your central knight and launch a kingside offensive!"
        ),
        csl=["Gf4", "Gh5"], cal=["f2f4", "d1h5"]
    )
    b4 = g4.board()

    # Mainline: 1.f4!
    n4_f4, _ = add_san_move(
        g4, b4, "f4!",
        "Anchoring the e5-knight permanently! (2 points). "
        "The knight is well-placed in the centre and needs to have its position secured.",
        csl=["Gf4"], cal=["f2f4"], nags=[3]
    )

    # Sideline 1.Qh5
    v_qh5_b = g4.board()
    v_qh5_n, _ = add_san_move(g4, v_qh5_b, "Qh5", "Premature attack only earns 1 point.")

    # Sideline 1.Nxg6
    v_nxg6_b = g4.board()
    v_nxg6_n, _ = add_san_move(g4, v_nxg6_b, "Nxg6", "Trading the outpost knight only earns 1 point.")

    # 1...c5 sideline
    v_c5_b = n4_f4.board()
    v_c5_n, _ = add_san_move(n4_f4, v_c5_b, "c5", "Better counterplay for Black.")
    v_c5_n, _ = add_san_move(v_c5_n, v_c5_b, "Qf3", "White retains a solid edge (+=).", nags=[14])

    n4_ndxe5, _ = add_san_move(n4_f4, b4, "Ndxe5?!", "Black captures on e5, strengthening White's center.", nags=[6])
    n4_fxe5, _ = add_san_move(n4_ndxe5, b4, "fxe5", "Opening the f-file with a powerful central wedge.")
    n4_bc8, _ = add_san_move(n4_fxe5, b4, "Bc8", "Bishop retreats.")
    n4_qh5, _ = add_san_move(
        n4_bc8, b4, "Qh5",
        "Targeting kingside dark squares.",
        csl=["Gh5"], cal=["d1h5"], nags=[1]
    )
    n4_be6, _ = add_san_move(n4_qh5, b4, "Be6", "Black blocks.")
    n4_ne2, _ = add_san_move(
        n4_be6, b4, "Ne2!",
        "Knight routes toward f4 and d4.",
        cal=["c3e2", "e2f4"], nags=[1]
    )
    n4_qd7, _ = add_san_move(n4_ne2, b4, "Qd7", "Queen develops, threatening a bishop maneuver.")
    n4_h3, _ = add_san_move(n4_qd7, b4, "h3", "Preventing Black's bishop from landing on g4.", csl=["Gh3"])
    n4_bd8, _ = add_san_move(n4_h3, b4, "Bd8?!", "Bishop reorganizes. Striking at the center with the c-pawn was better.", nags=[6])
    n4_nf4, _ = add_san_move(n4_bd8, b4, "Nf4", "Dominating the f4 outpost.", csl=["Gf4"], nags=[14])
    n4_be7, _ = add_san_move(n4_nf4, b4, "Be7", "Bishop returns.")
    n4_rac1, _ = add_san_move(n4_be7, b4, "Rac1", "Developing the queen's rook. The immediate rook lift to f3 was also very strong.")
    n4_c5, _ = add_san_move(n4_rac1, b4, "c5", "Black strikes at the center.")
    n4_rf3, _ = add_san_move(n4_c5, b4, "Rf3", "Rook lift toward the kingside.")
    n4_c4, _ = add_san_move(n4_rf3, b4, "c4", "Black closes the queenside.")
    n4_bb1, _ = add_san_move(n4_c4, b4, "Bb1", "Bishop preserves the attacking diagonal.")
    n4_rae8, _ = add_san_move(n4_bb1, b4, "Rae8", "Rook centralizes.")
    n4_rcf1, _ = add_san_move(n4_rae8, b4, "Rcf1", "Doubling on the open f-file.")
    n4_bd8_2, _ = add_san_move(n4_rcf1, b4, "Bd8", "Bishop reorganizes.")
    n4_nxe6, _ = add_san_move(n4_bd8_2, b4, "Nxe6", "Liquidating Black's bishop.")
    n4_qxe6, _ = add_san_move(n4_nxe6, b4, "Qxe6", "Queen recaptures.")
    n4_bf5, _ = add_san_move(n4_qxe6, b4, "Bf5", "Dominating dark squares.")
    n4_qe7, _ = add_san_move(n4_bf5, b4, "Qe7", "Queen retreats.")
    n4_h4, _ = add_san_move(n4_qe7, b4, "h4", "Advancing kingside pawns.")
    n4_a5, _ = add_san_move(n4_h4, b4, "a5", "Queenside counterplay.")
    n4_e4, _ = add_san_move(n4_a5, b4, "e4!", "Decisive central breakthrough!", nags=[1])
    n4_qb7, _ = add_san_move(n4_e4, b4, "Qb7", "Queen retreats.")
    n4_qg4, _ = add_san_move(n4_qb7, b4, "Qg4", "Queen centralizes.")
    n4_dxe4, _ = add_san_move(n4_qg4, b4, "dxe4", "Pawn takes.")
    n4_bxe4, _ = add_san_move(n4_dxe4, b4, "Bxe4", "Bishop dominates the long diagonal.")
    n4_qe7_2, _ = add_san_move(n4_bxe4, b4, "Qe7", "Queen moves.")
    n4_bd5, _ = add_san_move(n4_qe7_2, b4, "Bd5!", "Central domination!", nags=[1])
    n4_nh8, _ = add_san_move(n4_bd5, b4, "Nh8", "Knight flees.")
    n4_bxc4, _ = add_san_move(n4_nh8, b4, "Bxc4", "Winning pawns.")
    n4_qb4, _ = add_san_move(n4_bxc4, b4, "Qb4", "Counter-attack.")
    n4_b3, _ = add_san_move(n4_qb4, b4, "b3", "Solidifying.")
    n4_b5, _ = add_san_move(n4_b3, b4, "b5", "Pawn advance.")
    n4_be1, _ = add_san_move(n4_b5, b4, "Be1", "Bishop repositions.")
    n4_qa3, _ = add_san_move(n4_be1, b4, "Qa3", "Queen infiltrates.")
    n4_bxb5, _ = add_san_move(n4_qa3, b4, "Bxb5", "Winning another pawn.")
    n4_re7, _ = add_san_move(n4_bxb5, b4, "Re7", "Rook defends.")
    n4_bc4, _ = add_san_move(n4_re7, b4, "Bc4", "Bishop returns.")
    n4_bb6, _ = add_san_move(n4_bc4, b4, "Bb6", "Pinning d4.")
    n4_kh1, _ = add_san_move(n4_bb6, b4, "Kh1", "King steps aside.")
    n4_qxa2, _ = add_san_move(n4_kh1, b4, "Qxa2", "Desperation pawn grab.")
    n4_e6, _ = add_san_move(n4_qxa2, b4, "e6", "Pawn push breaks open the king.")
    n4_f6, _ = add_san_move(n4_e6, b4, "f6", "Black blocks.")
    n4_d5, _ = add_san_move(n4_f6, b4, "d5", "Passed pawns roll.")
    n4_bc5, _ = add_san_move(n4_d5, b4, "Bc5", "Bishop retreats.")
    n4_bc3, _ = add_san_move(n4_bc5, b4, "Bc3", "Pinning.")
    n4_ng6, _ = add_san_move(n4_bc3, b4, "Ng6", "Knight returns.")
    n4_h5, _ = add_san_move(
        n4_ng6, b4, "h5",
        "Total annihilation. Black resigned (1-0).\n\n"
        "Takeaway: When a knight establishes a dominant central post, anchor it with f4 to secure lines of attack for your heavy pieces.",
        nags=[18]
    )

    games.append(g4)

    # ----------------------------------------------------
    # Ex 8-5: A. Anastasian vs. Black, Aeroflot Open, Moscow 2003
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Centralizing the Pieces - Book Exercise 05",
            "Site": "Aeroflot Open, Moscow",
            "Date": "2003.??.??",
            "Round": "8.13",
            "White": "A. Anastasian",
            "Black": "Black",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="4rbk1/1R3pp1/2Q5/6p1/3rn3/q2N2P1/5PBP/5RK1 b - - 0 1",
        comment=(
            "EXERCISE 8-5 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "Black to move. Find the active central rook move to neutralize White's threats!"
        ),
        csl=["Ge6", "Gd6"], cal=["e8e6", "e4d6"]
    )
    b5 = g5.board()

    # Mainline: 1...Re6!
    n5_re6, _ = add_san_move(
        g5, b5, "Re6!",
        "Decisive rook centralization attacking White's queen! (2 points). "
        "The rook defends e8 and attacks the queen simultaneously.",
        csl=["Ge6"], cal=["e8e6"], nags=[3]
    )

    # Sideline 1...Nd6
    v_nd6_b = g5.board()
    v_nd6_n, _ = add_san_move(g5, v_nd6_b, "Nd6", "Less accurate knight move only earns 1 point.")
    v_nd6_n, _ = add_san_move(v_nd6_n, v_nd6_b, "Rd7", "White counter-attacks.")

    # 2...Rc8? subline
    v_rc8_b = v_nd6_n.board()
    v_rc8_n, _ = add_san_move(v_nd6_n, v_rc8_b, "Rc8?", "Careless defense falls to queen sacrifice.", nags=[2])
    v_rc8_n, _ = add_san_move(v_rc8_n, v_rc8_b, "Qxc8!", "White wins (+-).", nags=[18])

    v_nd6_n, _ = add_san_move(v_nd6_n, v_nd6_b, "Qxd3", "Black takes the knight.")
    v_nd6_n, _ = add_san_move(v_nd6_n, v_nd6_b, "Rxd6!", "White captures.", nags=[1])
    v_nd6_n, _ = add_san_move(v_nd6_n, v_nd6_b, "Rxd6", "Black recaptures.")
    v_nd6_n, _ = add_san_move(v_nd6_n, v_nd6_b, "Qxe8", "Level endgame (=).", nags=[10])

    n5_qc8, _ = add_san_move(n5_re6, b5, "Qc8", "Queen retreats.")
    n5_nd6, _ = add_san_move(
        n5_qc8, b5, "Nd6",
        "Dominating the board with an extra piece! White resigned (0-1).\n\n"
        "Takeaway: Centralize your defensive pieces actively so they can perform multiple tasks simultaneously.",
        csl=["Gd6"], cal=["e4d6"], nags=[18]
    )

    games.append(g5)

    # ----------------------------------------------------
    # Ex 8-6: A. Rubinstein vs. S. Tarrasch, Karlsbad 1923
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Centralizing the Pieces - Book Exercise 06",
            "Site": "Karlsbad",
            "Date": "1923.??.??",
            "Round": "8.14",
            "White": "A. Rubinstein",
            "Black": "S. Tarrasch",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="1n1r1rk1/R5p1/5q1p/4p3/8/4P1P1/4Q1BP/R5K1 w - - 0 1",
        comment=(
            "EXERCISE 8-6 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "White to move. Centralize the bishop to dominate the board!"
        ),
        csl=["Ge4", "Ga8"], cal=["g2e4", "a7a8"]
    )
    b6 = g6.board()

    # Mainline: 1.Be4!
    n6_be4, _ = add_san_move(
        g6, b6, "Be4!",
        "Dominating the central e4-square! (2 points). "
        "The centralization of the bishop improves White's position dramatically.",
        csl=["Ge4"], cal=["g2e4"], nags=[3]
    )

    # Sideline 1.Rb7
    v_rb7_b = g6.board()
    v_rb7_n, _ = add_san_move(g6, v_rb7_b, "Rb7", "Doubling rooks on the 7th rank is playable (1 point).")

    # Sideline 1.Rb1
    v_rb1_b = g6.board()
    v_rb1_n, _ = add_san_move(g6, v_rb1_b, "Rb1", "Preparing to double rooks (1 point).")

    n6_rd7, _ = add_san_move(n6_be4, b6, "Rd7", "Black challenges the 7th rank.")
    n6_ra8, _ = add_san_move(
        n6_rd7, b6, "Ra8",
        "Pinning Black's queenside pieces.",
        cal=["a7a8"], nags=[1]
    )
    n6_rdd8, _ = add_san_move(n6_ra8, b6, "Rdd8", "Black defends.")
    n6_rf1, _ = add_san_move(
        n6_rdd8, b6, "Rf1!",
        "Controlling the open f-file.",
        cal=["a1f1"], nags=[1]
    )

    # 3...Qxf1+ sideline
    v_qxf1_b = n6_rf1.board()
    v_qxf1_n, _ = add_san_move(n6_rf1, v_qxf1_b, "Qxf1+", "Desperation queen sacrifice.", nags=[2])
    v_qxf1_n, _ = add_san_move(v_qxf1_n, v_qxf1_b, "Qxf1", "Recapture.")
    v_qxf1_n, _ = add_san_move(v_qxf1_n, v_qxf1_b, "Rxf1+", "Exchanging rooks.")
    v_qxf1_n, _ = add_san_move(v_qxf1_n, v_qxf1_b, "Kxf1", "King recaptures.")
    v_qxf1_n, _ = add_san_move(v_qxf1_n, v_qxf1_b, "Rf8+", "Check.")
    v_qxf1_n, _ = add_san_move(v_qxf1_n, v_qxf1_b, "Ke2", "King steps to safety.")
    v_qxf1_n, _ = add_san_move(v_qxf1_n, v_qxf1_b, "Nd7", "Developing the knight.")
    v_qxf1_n, _ = add_san_move(v_qxf1_n, v_qxf1_b, "Ra5", "White has a clear advantage (+=).", nags=[14])

    n6_qd6, _ = add_san_move(n6_rf1, b6, "Qd6", "Queen retreats.")
    n6_rxf8, _ = add_san_move(n6_qd6, b6, "Rxf8+", "Exchanging rooks.")
    n6_rxf8_rec, _ = add_san_move(n6_rxf8, b6, "Rxf8", "Recapture.")
    n6_kg2, _ = add_san_move(n6_rxf8_rec, b6, "Kg2", "Consolidating the king.")
    n6_qb4, _ = add_san_move(n6_kg2, b6, "Qb4", "Black attempts counterplay.")
    n6_qd3, _ = add_san_move(n6_qb4, b6, "Qd3", "Defending e4 and eyeing the kingside.")
    n6_kh8, _ = add_san_move(n6_qd3, b6, "Kh8", "King steps aside.")
    n6_ra7, _ = add_san_move(n6_kh8, b6, "Ra7", "Infiltrating the 7th rank with decisive advantage.")
    n6_qb2, _ = add_san_move(n6_ra7, b6, "Qb2+", "Counter-check.")
    n6_kh3, _ = add_san_move(n6_qb2, b6, "Kh3", "King steps to h3.")
    n6_qb6, _ = add_san_move(n6_kh3, b6, "Qb6", "Queen retreats.")
    n6_ra8_2, _ = add_san_move(n6_qb6, b6, "Ra8", "Pins the knight.")
    n6_rd8, _ = add_san_move(n6_ra8_2, b6, "Rd8", "Rook defends.")
    n6_qc4, _ = add_san_move(n6_rd8, b6, "Qc4", "Dominating queen centralization.")
    n6_nd7, _ = add_san_move(n6_qc4, b6, "Nd7", "Knight develops.")
    n6_qc6, _ = add_san_move(
        n6_nd7, b6, "Qc6!",
        "Dominating penetration!",
        nags=[1]
    )
    n6_rxa8, _ = add_san_move(n6_qc6, b6, "Rxa8", "Black trades rooks.")
    n6_qxa8, _ = add_san_move(n6_rxa8, b6, "Qxa8+", "Check!")
    n6_nb8, _ = add_san_move(n6_qxa8, b6, "Nb8", "Knight blocks.")
    n6_qd5, _ = add_san_move(n6_nb8, b6, "Qd5", "Queen centralizes.")
    n6_qc7, _ = add_san_move(n6_qd5, b6, "Qc7", "Queen defends.")
    n6_bf5, _ = add_san_move(
        n6_qc7, b6, "Bf5!",
        "Dominating dark squares!",
        nags=[1]
    )
    n6_nc6, _ = add_san_move(n6_bf5, b6, "Nc6", "Knight moves.")
    n6_qc4_2, _ = add_san_move(
        n6_nc6, b6, "Qc4!",
        "Pinning the knight!",
        nags=[1]
    )
    n6_qd6, _ = add_san_move(n6_qc4_2, b6, "Qd6?", "Queen moves to an unsafe square.", nags=[2])
    n6_qf7, _ = add_san_move(
        n6_qd6, b6, "Qf7!",
        "Infiltrating with decisive threat!",
        nags=[1]
    )
    n6_qd8, _ = add_san_move(n6_qf7, b6, "Qd8", "Queen retreats.")
    n6_qg6, _ = add_san_move(
        n6_qd8, b6, "Qg6",
        "Black resigned due to unstoppable mate on h7 (1-0).\n\n"
        "Takeaway: A centralized bishop controls key diagonal cross-sections, paralyzing enemy pieces and anchoring attacks.",
        nags=[18]
    )

    games.append(g6)

    # ----------------------------------------------------
    # Ex 8-7: A. Rubinstein vs. F. Sämisch, Marienbad 1925
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Centralizing the Pieces - Book Exercise 07",
            "Site": "Marienbad",
            "Date": "1925.??.??",
            "Round": "8.15",
            "White": "A. Rubinstein",
            "Black": "F. Sämisch",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="r2b1rk1/2pn3p/1p1pq3/5pp1/1PP5/4NPP1/2Q1PB1P/2RR2K1 w - - 0 1",
        comment=(
            "EXERCISE 8-7 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "White to move. Restrain Black's queenside and secure the dominant d5-outpost!"
        ),
        csl=["Gb5", "Gd5"], cal=["b4b5", "e3d5"]
    )
    b7 = g7.board()

    # Mainline: 1.b5!
    n7_b5, _ = add_san_move(
        g7, b7, "b5!",
        "Fixing Black's queenside pawns and securing d5! (2 points). "
        "White must secure the d5-square before jumping in.",
        csl=["Gb5", "Gd5"], cal=["b4b5"], nags=[3]
    )

    # Sideline 1.Nd5
    v_nd5_b = g7.board()
    v_nd5_n, _ = add_san_move(g7, v_nd5_b, "Nd5", "Premature jump allows pawns to drive it away (1 point).")
    v_nd5_n, _ = add_san_move(v_nd5_n, v_nd5_b, "c6", "Black repels the knight.")

    # Sideline 1.Rd5
    v_rd5_b = g7.board()
    v_rd5_n, _ = add_san_move(g7, v_rd5_b, "Rd5", "Rook centralization only gets 1 point.")
    v_rd5_n, _ = add_san_move(v_rd5_n, v_rd5_b, "f4", "Black achieves equality (=).", nags=[10])

    n7_ne5, _ = add_san_move(n7_b5, b7, "Ne5", "Black centralizes the knight.")
    n7_nd5, _ = add_san_move(
        n7_ne5, b7, "Nd5",
        "White plants a knight firmly on d5 with positional dominance.",
        csl=["Gd5"], cal=["e3d5"], nags=[14]
    )
    n7_h6, _ = add_san_move(n7_nd5, b7, "h6", "Guarding g5.")
    n7_ra1, _ = add_san_move(
        n7_h6, b7, "Ra1!",
        "Controlling the open a-file.",
        cal=["c1a1"], nags=[1]
    )
    n7_rxa1, _ = add_san_move(n7_ra1, b7, "Rxa1", "Exchanging rooks.")
    n7_rxa1_rec, _ = add_san_move(n7_rxa1, b7, "Rxa1", "White recaptures.")
    n7_g4, _ = add_san_move(n7_rxa1_rec, b7, "g4?", "Black pushes pawns recklessly.", nags=[2])
    n7_f4, _ = add_san_move(
        n7_g4, b7, "f4!",
        "Solidifying central superiority! (1-0).",
        nags=[18]
    )
    n7_ng6, _ = add_san_move(n7_f4, b7, "Ng6", "Knight retreats.")
    n7_ra7, _ = add_san_move(n7_ng6, b7, "Ra7", "Infiltrating the 7th rank.")
    n7_rf7, _ = add_san_move(n7_ra7, b7, "Rf7", "Rook defends.")
    n7_bd4, _ = add_san_move(n7_rf7, b7, "Bd4!", "Bishop dominates the long diagonal.", nags=[1])
    n7_kh7, _ = add_san_move(n7_bd4, b7, "Kh7", "King moves.")
    n7_ra8, _ = add_san_move(n7_kh7, b7, "Ra8", "Dominating the 8th rank.")
    n7_rd7, _ = add_san_move(n7_ra8, b7, "Rd7", "Rook retreats.")
    n7_bb2, _ = add_san_move(n7_rd7, b7, "Bb2", "Bishop repositions.")
    n7_h5, _ = add_san_move(n7_bb2, b7, "h5", "Pawn advance.")
    n7_qc3, _ = add_san_move(n7_h5, b7, "Qc3", "Forming a lethal battery on the long diagonal.")
    n7_qf7, _ = add_san_move(
        n7_qc3, b7, "Qf7",
        "Black defends. The position reaches Exercise 8-8.\n\n"
        "Takeaway: Outposts in the centre must often be prepared by flank pawn thrusts (such as b5) to prevent the opponent from driving the piece away with pawns."
    )

    games.append(g7)

    # ----------------------------------------------------
    # Ex 8-8: A. Rubinstein vs. F. Sämisch, Marienbad 1925
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "Centralizing the Pieces - Book Exercise 08",
            "Site": "Marienbad",
            "Date": "1925.??.??",
            "Round": "8.16",
            "White": "A. Rubinstein",
            "Black": "F. Sämisch",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★★",
            "Points": "3"
        },
        fen="R2b4/2pr1q1k/1p1p2n1/1P1N1p1p/2P2Pp1/2Q3P1/1B2P2P/6K1 w - - 0 1",
        comment=(
            "EXERCISE 8-8 (3 points)\n"
            "Position given as a starting diagram.\n\n"
            "White to move. Strike with tactical precision exploiting the d5-outpost!"
        ),
        csl=["Ge3", "Gf5"], cal=["d5e3", "e3f5"]
    )
    b8 = g8.board()

    # Mainline: 1.Ne3!
    n8_ne3, _ = add_san_move(
        g8, b8, "Ne3!",
        "Targeting the weak f5-pawn! (3 points). White wins a pawn by force.",
        csl=["Ge3", "Gf5"], cal=["d5e3"], nags=[3]
    )

    # Sideline 1.Qd3
    v_qd3_b = g8.board()
    v_qd3_n, _ = add_san_move(g8, v_qd3_b, "Qd3", "Centralizing queen intending e2-e4 earns 2 points.")

    # Sideline 1.Qd4
    v_qd4_b = g8.board()
    v_qd4_n, _ = add_san_move(g8, v_qd4_b, "Qd4", "Centralizing queen intending e2-e4 earns 2 points.")

    n8_qf8, _ = add_san_move(n8_ne3, b8, "Qf8", "Queen defends.")
    n8_nxf5, _ = add_san_move(
        n8_qf8, b8, "Nxf5",
        "Winning the pawn with a crushing attack!",
        nags=[1]
    )

    # 2...Qxf5 sideline
    v_qxf5_b = n8_nxf5.board()
    v_qxf5_n, _ = add_san_move(n8_nxf5, v_qxf5_b, "Qxf5", "Recapturing the knight.")
    v_qxf5_n, _ = add_san_move(v_qxf5_n, v_qxf5_b, "Rxd8!", "Deflection sacrifice!", nags=[1])
    v_qxf5_n, _ = add_san_move(v_qxf5_n, v_qxf5_b, "Rxd8", "Rook recaptures.")
    v_qxf5_n, _ = add_san_move(v_qxf5_n, v_qxf5_b, "Qg7#", "Checkmate on g7! (1-0).", nags=[18])

    n8_d5, _ = add_san_move(n8_nxf5, b8, "d5", "Black opens the center in desperation.")
    n8_cxd5, _ = add_san_move(n8_d5, b8, "cxd5", "Pawn takes back.")
    n8_qxf5_main, _ = add_san_move(n8_cxd5, b8, "Qxf5", "Queen takes knight.")
    n8_rxd8, _ = add_san_move(
        n8_qxf5_main, b8, "Rxd8!",
        "Deflection sacrifice!",
        nags=[1]
    )
    n8_re7, _ = add_san_move(n8_rxd8, b8, "Re7", "Rook steps aside.")
    n8_re8, _ = add_san_move(
        n8_re7, b8, "Re8!",
        "Infiltrating decisively!",
        nags=[1]
    )
    n8_rd7, _ = add_san_move(n8_re8, b8, "Rd7", "Rook defends.")
    n8_e4, _ = add_san_move(n8_rd7, b8, "e4", "Pawn advance opens the center.")
    n8_qf7, _ = add_san_move(n8_e4, b8, "Qf7", "Queen moves.")
    n8_rh8, _ = add_san_move(
        n8_qf7, b8, "Rh8+!",
        "Rook sacrifice dragging the knight away!",
        nags=[1]
    )
    n8_nxh8, _ = add_san_move(n8_rh8, b8, "Nxh8", "Knight takes rook.")
    n8_qxh8, _ = add_san_move(
        n8_nxh8, b8, "Qxh8+!",
        "Queen check!",
        nags=[1]
    )
    n8_kg6, _ = add_san_move(n8_qxh8, b8, "Kg6", "King moves.")
    n8_f5, _ = add_san_move(
        n8_kg6, b8, "f5+!",
        "Pawn check!",
        nags=[1]
    )
    n8_kg5, _ = add_san_move(n8_f5, b8, "Kg5", "King forced forward.")
    n8_bc1, _ = add_san_move(
        n8_kg5, b8, "Bc1#",
        "Checkmate with the bishop! (1-0).\n\n"
        "Takeaway: A dominant central outpost allows pieces to switch rapidly from positional pressure to decisive tactical assaults.",
        nags=[18]
    )

    games.append(g8)

    # ----------------------------------------------------
    # Ex 8-9: R. Fischer vs. J. Bolbochan, Stockholm 1962
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "Centralizing the Pieces - Book Exercise 09",
            "Site": "Stockholm Interzonal",
            "Date": "1962.??.??",
            "Round": "8.17",
            "White": "R. Fischer",
            "Black": "J. Bolbochan",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="2rq1rk1/4bppp/pn1p4/1p2p1P1/4P2P/2N1BP1R/PPPQ4/1K1R4 w - - 0 1",
        comment=(
            "EXERCISE 8-9 (1 point)\n"
            "Position given as a starting diagram.\n\n"
            "White to move. Eliminate Black's knight to establish total central dominance on d5!"
        ),
        csl=["Gb6", "Gd5"], cal=["e3b6", "c3d5"]
    )
    b9 = g9.board()

    # Mainline: 1.Bxb6!
    n9_bxb6, _ = add_san_move(
        g9, b9, "Bxb6!",
        "Eliminating the defender of d5! (1 point). The knight is a monster on d5.",
        csl=["Gb6"], cal=["e3b6"], nags=[1]
    )
    n9_qxb6, _ = add_san_move(n9_bxb6, b9, "Qxb6", "Queen recaptures.")
    n9_nd5, _ = add_san_move(
        n9_qxb6, b9, "Nd5",
        "The knight lands on d5 with overwhelming authority.",
        csl=["Gd5"], cal=["c3d5"], nags=[14]
    )
    n9_qd8, _ = add_san_move(n9_nd5, b9, "Qd8", "Queen retreats.")

    # Sideline 3.Nxe7+?
    v_nxe7_b = n9_qd8.board()
    v_nxe7_n, _ = add_san_move(n9_qd8, v_nxe7_b, "Nxe7+?", "Premature trade throws away the advantage.", nags=[2])
    v_nxe7_n, _ = add_san_move(v_nxe7_n, v_nxe7_b, "Qxe7", "Recapture.")
    v_nxe7_n, _ = add_san_move(v_nxe7_n, v_nxe7_b, "Qxd6??", "Greedy capture loses to tactics.", nags=[4])
    v_nxe7_n, _ = add_san_move(v_nxe7_n, v_nxe7_b, "Rfd8", "Black wins White's queen (-+).", nags=[15])

    n9_f4, _ = add_san_move(
        n9_qd8, b9, "f4!",
        "White rolls forward on the kingside with decisive advantage.",
        nags=[1]
    )
    n9_exf4, _ = add_san_move(n9_f4, b9, "exf4", "Pawn trade.")
    n9_qxf4, _ = add_san_move(n9_exf4, b9, "Qxf4", "Recapture.")
    n9_qd7, _ = add_san_move(n9_qxf4, b9, "Qd7", "Queen steps aside.")

    # 5.Nf6+?! sideline
    v_nf6_b = n9_qd7.board()
    v_nf6_n, _ = add_san_move(n9_qd7, v_nf6_b, "Nf6+?!", "Premature jump is less clear.", nags=[6])
    v_nf6_n, _ = add_san_move(v_nf6_n, v_nf6_b, "gxf6", "Black takes.")
    v_nf6_n, _ = add_san_move(v_nf6_n, v_nf6_b, "gxf6", "White takes back.")
    v_nf6_n, _ = add_san_move(v_nf6_n, v_nf6_b, "Kh8", "Less clear position (+=).", nags=[14])

    n9_qf5, _ = add_san_move(
        n9_qd7, b9, "Qf5!",
        "Dominating queen centralization! (1-0).\n\n"
        "Takeaway: Exchanging a piece to establish an unchallengeable knight outpost in the center is one of the most effective strategic investments.",
        csl=["Gf5"], nags=[14]
    )

    games.append(g9)

    # ----------------------------------------------------
    # Ex 8-10: R. Fischer vs. R. Steinmeyer, USA Ch, New York 1963
    # ----------------------------------------------------
    g10 = create_game(
        headers={
            "Event": "Centralizing the Pieces - Book Exercise 10",
            "Site": "USA Ch, New York",
            "Date": "1963.??.??",
            "Round": "8.18",
            "White": "R. Fischer",
            "Black": "R. Steinmeyer",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="2kr1b1r/pp3pp1/2p1pn1p/8/2PPnq1P/2B2NN1/PPQ2PP1/1K1R3R w - - 0 1",
        comment=(
            "EXERCISE 8-10 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "White to move. Seize the e5-square and trap Black's overextended queen!"
        ),
        csl=["Ge5", "Gf1"], cal=["f3e5", "d1f1"]
    )
    b10 = g10.board()

    # Mainline: 1.Ne5!
    n10_ne5, _ = add_san_move(
        g10, b10, "Ne5!",
        "Centralizing the knight on e5! (2 points). White threatens a deadly fork on f7.",
        csl=["Ge5"], cal=["f3e5"], nags=[3]
    )

    # Sideline 1.Ba5
    v_ba5_b = g10.board()
    v_ba5_n, _ = add_san_move(g10, v_ba5_b, "Ba5", "Developing the bishop only earns 1 point.")

    # Sideline 1.Nxe4
    v_nxe4_b = g10.board()
    v_nxe4_n, _ = add_san_move(g10, v_nxe4_b, "Nxe4", "Trading knights only earns 1 point.")

    # 1...Nxg3 sideline
    v_nxg3_b = n10_ne5.board()
    v_nxg3_n, _ = add_san_move(n10_ne5, v_nxg3_b, "Nxg3", "Greedy capture.")
    v_nxg3_n, _ = add_san_move(v_nxg3_n, v_nxg3_b, "fxg3", "White takes back.")
    v_nxg3_n, _ = add_san_move(v_nxg3_n, v_nxg3_b, "Qxg3", "Black takes the pawn.")
    v_nxg3_n, _ = add_san_move(v_nxg3_n, v_nxg3_b, "Rd3", "Rook lifts.")
    v_nxg3_n, _ = add_san_move(v_nxg3_n, v_nxg3_b, "Qf4", "Queen flees.")
    v_nxg3_n, _ = add_san_move(v_nxg3_n, v_nxg3_b, "Rf3", "Attacking the queen.")
    v_nxg3_n, _ = add_san_move(v_nxg3_n, v_nxg3_b, "Qe4", "Queen steps aside.")
    v_nxg3_n, _ = add_san_move(v_nxg3_n, v_nxg3_b, "Nxf7", "+-", nags=[18])

    # 1...Nxc3+ sideline
    v_nxc3_b = n10_ne5.board()
    v_nxc3_n, _ = add_san_move(n10_ne5, v_nxc3_b, "Nxc3+", "Check.")
    v_nxc3_n, _ = add_san_move(v_nxc3_n, v_nxc3_b, "bxc3", "Recapturing.")
    v_nxc3_n, _ = add_san_move(v_nxc3_n, v_nxc3_b, "Rg8")
    v_nxc3_n, _ = add_san_move(v_nxc3_n, v_nxc3_b, "Nxf7", "White has a clear advantage (+=).", nags=[14])

    n10_nxf2, _ = add_san_move(n10_ne5, b10, "Nxf2?!", "Black tries counterplay.", nags=[6])
    n10_rdf1, _ = add_san_move(
        n10_nxf2, b10, "Rdf1!",
        "Decisive pin! Black resigned in view of queen captures on g3 followed by rook takes knight with crushing threats (1-0).\n\n"
        "Takeaway: Centralizing a knight creates multiple tactical threats that paralyze the opponent's pieces.",
        csl=["Gf1"], nags=[18]
    )

    games.append(g10)

    # ----------------------------------------------------
    # Ex 8-11: R. Fischer vs. S. Gligoric, Havana 1966
    # ----------------------------------------------------
    g11 = create_game(
        headers={
            "Event": "Centralizing the Pieces - Book Exercise 11",
            "Site": "Havana Olympiad",
            "Date": "1966.??.??",
            "Round": "8.19",
            "White": "R. Fischer",
            "Black": "S. Gligoric",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="3r3r/kpp3pp/p1pqbpn1/2N5/Q2PP3/5NPP/PP4P1/2R2RK1 w - - 0 1",
        comment=(
            "EXERCISE 8-11 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "White to move. Find the crushing knight sacrifice to shatter Black's king defense!"
        ),
        csl=["Ga6", "Ge5"], cal=["c5a6", "e4e5"]
    )
    b11 = g11.board()

    # Mainline: 1.Nxa6!
    n11_nxa6, _ = add_san_move(
        g11, b11, "Nxa6!",
        "Crushing sacrifice demolishing Black's king defense! (2 points).",
        csl=["Ga6"], cal=["c5a6"], nags=[3]
    )

    # Sideline 1...bxa6
    v_bxa6_b = n11_nxa6.board()
    v_bxa6_n, _ = add_san_move(n11_nxa6, v_bxa6_b, "bxa6", "Accepting the sacrifice loses quickly.")
    v_bxa6_n, _ = add_san_move(v_bxa6_n, v_bxa6_b, "Rxc6", "White takes the pawn with crushing attack.")
    v_bxa6_n, _ = add_san_move(v_bxa6_n, v_bxa6_b, "Qd7", "Queen steps aside.")
    v_bxa6_n, _ = add_san_move(v_bxa6_n, v_bxa6_b, "Rxa6+", "Check!")
    v_bxa6_n, _ = add_san_move(v_bxa6_n, v_bxa6_b, "Kb7", "King moves.")
    v_bxa6_n, _ = add_san_move(v_bxa6_n, v_bxa6_b, "Ra7+", "Check!")
    v_bxa6_n, _ = add_san_move(v_bxa6_n, v_bxa6_b, "Kb8", "King moves.")
    v_bxa6_n, _ = add_san_move(v_bxa6_n, v_bxa6_b, "Ra8+", "Check!")
    v_bxa6_n, _ = add_san_move(v_bxa6_n, v_bxa6_b, "Kb7", "King moves.")
    v_bxa6_n, _ = add_san_move(v_bxa6_n, v_bxa6_b, "Qa6#", "Checkmate on a6! (+-).", nags=[18])

    n11_bxh3, _ = add_san_move(n11_nxa6, b11, "Bxh3", "Desperation counter-attack.")
    n11_e5, _ = add_san_move(
        n11_bxh3, b11, "e5",
        "Central pawn push opening the board!",
        csl=["Ge5"], cal=["e4e5"], nags=[1]
    )

    # 2...fxe5 sideline
    v_fxe5_b = n11_e5.board()
    v_fxe5_n, _ = add_san_move(n11_e5, v_fxe5_b, "fxe5", "Recapturing with the f-pawn.")
    v_fxe5_n, _ = add_san_move(v_fxe5_n, v_fxe5_b, "Nc5+", "Discovered check!")
    v_fxe5_n, _ = add_san_move(v_fxe5_n, v_fxe5_b, "Kb8", "King moves.")
    v_fxe5_n, _ = add_san_move(v_fxe5_n, v_fxe5_b, "Rc3", "Intending a rook swing to a3 with unstoppable mate (+-).", nags=[18])

    n11_nxe5, _ = add_san_move(n11_e5, b11, "Nxe5", "Knight takes.")
    n11_dxe5, _ = add_san_move(n11_nxe5, b11, "dxe5", "Pawn takes back.")
    n11_fxe5_rec, _ = add_san_move(n11_dxe5, b11, "fxe5", "Black recaptures.")
    n11_nc5, _ = add_san_move(
        n11_fxe5_rec, b11, "Nc5+",
        "Discovered check!",
        nags=[1]
    )
    n11_kb8, _ = add_san_move(n11_nc5, b11, "Kb8", "King steps to the corner.")
    n11_gxh3, _ = add_san_move(n11_kb8, b11, "gxh3", "Capturing the bishop.")
    n11_e4, _ = add_san_move(n11_gxh3, b11, "e4", "Black pushes.")
    n11_nxe4, _ = add_san_move(n11_e4, b11, "Nxe4", "Knight takes central passed pawn.")
    n11_qe7, _ = add_san_move(n11_nxe4, b11, "Qe7", "Queen steps aside.")
    n11_rc3, _ = add_san_move(n11_qe7, b11, "Rc3", "Rook lift with overwhelming attack.")
    n11_b5, _ = add_san_move(n11_rc3, b11, "b5", "Pawn thrust.")
    n11_qc2, _ = add_san_move(
        n11_b5, b11, "Qc2",
        "Total dominance (1-0).\n\n"
        "Takeaway: Central control provides the essential security needed to launch devastating piece sacrifices on the wing.",
        nags=[18]
    )

    games.append(g11)

    # ----------------------------------------------------
    # Ex 8-12: R. Fischer vs. E. Geller, Monte Carlo 1967
    # ----------------------------------------------------
    g12 = create_game(
        headers={
            "Event": "Centralizing the Pieces - Book Exercise 12",
            "Site": "Monte Carlo",
            "Date": "1967.??.??",
            "Round": "8.20",
            "White": "R. Fischer",
            "Black": "E. Geller",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★★",
            "Points": "3"
        },
        fen="r3k3/1b4pp/p3B3/2b1p1B1/2p5/3q4/P5PP/4QR1K b - - 0 1",
        comment=(
            "EXERCISE 8-12 (3 points)\n"
            "Position given as a starting diagram.\n\n"
            "Black to move. Find the superb bishop centralization that shuts down White's attack!"
        ),
        csl=["Ge4", "Gb8"], cal=["c5e4", "a8b8"]
    )
    b12 = g12.board()

    # Mainline: 1...Be4!
    n12_be4, _ = add_san_move(
        g12, b12, "Be4!",
        "Magnificent centralizing bishop move dominating the board! (3 points). "
        "The strong bishop move strengthens the black position and fends off White's attack.",
        csl=["Ge4"], cal=["c5e4"], nags=[3]
    )

    # Sideline 1...h6
    v_h6_b = g12.board()
    v_h6_n, _ = add_san_move(g12, v_h6_b, "h6", "Weak flank move only gets 2 points.")
    v_h6_n, _ = add_san_move(v_h6_n, v_h6_b, "Bxc4!", nags=[1])
    v_h6_n, _ = add_san_move(v_h6_n, v_h6_b, "Qxc4")
    v_h6_n, _ = add_san_move(v_h6_n, v_h6_b, "Qxe5+")
    v_h6_n, _ = add_san_move(v_h6_n, v_h6_b, "Kd7")
    v_h6_n, _ = add_san_move(v_h6_n, v_h6_b, "Qxg7+")
    v_h6_n, _ = add_san_move(v_h6_n, v_h6_b, "Kc8")
    v_h6_n, _ = add_san_move(v_h6_n, v_h6_b, "Rc1", "And it is not clear whether Black can win the game.")

    # Sideline 1...e4?!
    v_e4_b = g12.board()
    v_e4_n, _ = add_san_move(g12, v_e4_b, "e4?!", "Advancing the pawn allows counterplay.", nags=[6])
    v_e4_n, _ = add_san_move(v_e4_n, v_e4_b, "Qa1", "Queen infiltrates.")
    v_e4_n, _ = add_san_move(v_e4_n, v_e4_b, "Bd4", "Bishop blocks.")
    v_e4_n, _ = add_san_move(v_e4_n, v_e4_b, "Qc1", "White gets strong counterplay.")

    # Sideline 1...Qe4
    v_qe4_b = g12.board()
    v_qe4_n, _ = add_san_move(g12, v_qe4_b, "Qe4", "Centralizing the queen only earns 1 point.")

    # 2.Bf5 sideline
    v_bf5_b = n12_be4.board()
    v_bf5_n, _ = add_san_move(n12_be4, v_bf5_b, "Bf5", "Counter-attack on the bishop.")
    v_bf5_n, _ = add_san_move(v_bf5_n, v_bf5_b, "Bxf5", "Recapture.")
    v_bf5_n, _ = add_san_move(v_bf5_n, v_bf5_b, "Qxe5+", "Check.")
    v_bf5_n, _ = add_san_move(v_bf5_n, v_bf5_b, "Kd7")
    v_bf5_n, _ = add_san_move(v_bf5_n, v_bf5_b, "Qxg7+", "Check.")
    v_bf5_n, _ = add_san_move(v_bf5_n, v_bf5_b, "Kc6", "King marches.")
    v_bf5_n, _ = add_san_move(v_bf5_n, v_bf5_b, "Qf6+", "Check.")
    v_bf5_n, _ = add_san_move(v_bf5_n, v_bf5_b, "Bd6", "Bishop blocks.")
    v_bf5_n, _ = add_san_move(v_bf5_n, v_bf5_b, "Qxf5", "Queen trades.")
    v_bf5_n, _ = add_san_move(v_bf5_n, v_bf5_b, "Qxf5", "Recapture.")
    v_bf5_n, _ = add_san_move(v_bf5_n, v_bf5_b, "Rxf5", "Rook takes.")
    v_bf5_n, _ = add_san_move(v_bf5_n, v_bf5_b, "Rb8", "Black wins the endgame (-+).", nags=[15])

    n12_bg4, _ = add_san_move(n12_be4, b12, "Bg4", "White defends.")
    n12_rb8, _ = add_san_move(n12_bg4, b12, "Rb8", "Contesting the open b-file.")

    # 3.Be2 sideline
    v_be2_b = n12_rb8.board()
    v_be2_n, _ = add_san_move(n12_rb8, v_be2_b, "Be2", "Retreating the bishop.")
    v_be2_n, _ = add_san_move(v_be2_n, v_be2_b, "Bxg2+!", "Desperado sacrifice!", nags=[1])
    v_be2_n, _ = add_san_move(v_be2_n, v_be2_b, "Kxg2", "Recapture.")
    v_be2_n, _ = add_san_move(v_be2_n, v_be2_b, "Rb2", "Decisive pin wins the queen (-+).", nags=[15])

    n12_bd1, _ = add_san_move(n12_rb8, b12, "Bd1", "Threatening a decisive bishop check along the d1-a4 diagonal.")
    n12_kd7, _ = add_san_move(n12_bd1, b12, "Kd7", "King moves to safety.")
    n12_rf7, _ = add_san_move(n12_kd7, b12, "Rf7+", "Check.")
    n12_ke6, _ = add_san_move(
        n12_rf7, b12, "Ke6",
        "White resigned (-+).\n\n"
        "Takeaway: Centralizing a piece can be the most effective defensive tool, simultaneously shielding the king and launching decisive counter-attacks.",
        nags=[15]
    )

    # Resignation branch 5.Rxg7
    v_rxg7_b = n12_ke6.board()
    v_rxg7_n, _ = add_san_move(n12_ke6, v_rxg7_b, "Rxg7")
    v_rxg7_n, _ = add_san_move(v_rxg7_n, v_rxg7_b, "Bxg2+!", nags=[1])
    v_rxg7_n, _ = add_san_move(v_rxg7_n, v_rxg7_b, "Kxg2")
    v_rxg7_n, _ = add_san_move(v_rxg7_n, v_rxg7_b, "Rb2+")
    v_rxg7_n, _ = add_san_move(v_rxg7_n, v_rxg7_b, "Kh1")
    v_rxg7_n, _ = add_san_move(v_rxg7_n, v_rxg7_b, "Qd5+", "Black wins White's queen (-+).", nags=[15])

    # Resignation branch 5.Rf1
    v_rf1_b = n12_ke6.board()
    v_rf1_n, _ = add_san_move(n12_ke6, v_rf1_b, "Rf1")
    v_rf1_n, _ = add_san_move(v_rf1_n, v_rf1_b, "Rb2")
    v_rf1_n, _ = add_san_move(v_rf1_n, v_rf1_b, "Bg4+")
    v_rf1_n, _ = add_san_move(v_rf1_n, v_rf1_b, "Kd5")
    v_rf1_n, _ = add_san_move(v_rf1_n, v_rf1_b, "Bf3")
    v_rf1_n, _ = add_san_move(v_rf1_n, v_rf1_b, "Bxf3")
    v_rf1_n, _ = add_san_move(v_rf1_n, v_rf1_b, "gxf3")
    v_rf1_n, _ = add_san_move(v_rf1_n, v_rf1_b, "Rxa2", "Winning ending for Black (-+).", nags=[15])

    games.append(g12)

    return games


def get_all_ch08_games():
    theory = build_ch08_theory()
    book = build_ch08_book_exercises()
    lichess = process_lichess_exercises(
        "chapters/yusupov_fundamentals_1/Chapter08_Centralizing_the_pieces/lichess_exercises.json",
        8,
        "Centralizing the Pieces"
    )
    return theory, book, lichess


def write_pgn_file(filename, games):
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    with open(filename, "w", encoding="utf-8") as f:
        exporter = chess.pgn.FileExporter(f)
        for g in games:
            g.accept(exporter)
            f.write("\n\n")
    print(f"Wrote {len(games)} games to {filename}")


if __name__ == "__main__":
    theory, book_ex, lic_ex = get_all_ch08_games()
    all_games = theory + book_ex + lic_ex

    print(f"Chapter 8: {len(theory)} Theory + {len(book_ex)} Book + {len(lic_ex)} Lichess = {len(all_games)} Total")
    assert len(theory) == 8, f"Expected 8 theory, got {len(theory)}"
    assert len(book_ex) == 12, f"Expected 12 book, got {len(book_ex)}"
    assert len(lic_ex) == 24, f"Expected 24 lichess, got {len(lic_ex)}"
    assert len(all_games) == 44, f"Expected 44 total, got {len(all_games)}"

    # 1. Master Chapter PGN in chapters/
    write_pgn_file("chapters/yusupov_fundamentals_1/Chapter08_Centralizing_the_pieces/Chapter08_Centralizing_the_pieces.pgn", all_games)

    # 2. Database Chapter PGN
    write_pgn_file("PGN Database/yusupov_fundamentals_1/Chapter08_Centralizing_the_pieces.pgn", all_games)

    # 3. Submodule: Theory
    write_pgn_file("PGN Database/yusupov_fundamentals_1/modules/Chapter08_Theory.pgn", theory)

    # 4. Submodule: Book Exercises
    write_pgn_file("PGN Database/yusupov_fundamentals_1/modules/Chapter08_Book_Exercises.pgn", book_ex)

    # 5. Submodule: Lichess Exercises
    write_pgn_file("PGN Database/yusupov_fundamentals_1/modules/Chapter08_Lichess_Exercises.pgn", lic_ex)

    print("ALL CHAPTER 8 PGN FILES SYNCHRONIZED SUCCESSFULLY!")
