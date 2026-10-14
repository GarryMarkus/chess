"""
Chapter 8: Centralizing the Pieces - Complete PGN Generator
Theory (8-1 to 8-8), Book Exercises (ex8-1 to ex8-12), and Lichess Exercises (24)
Includes full explanations, coach's notes, variations, and visual board arrows.
Compliant with v2.1 guidelines:
- Author Starting Point Rule: Games analyzed from Move 1 start at Move 1.
- Zero-Moves-in-Comments Rule: All moves are interactive PGN branches.
- Resignation Branching Standard: Mainlines end on resignation; mating refutations branch as sibling RAVs.
"""

import os
import sys
import chess
import chess.pgn

# Add tools to path if running directly
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pgn_utils import create_game, add_san_move, process_lichess_exercises, save_pgn_file


def build_ch08_theory():
    games = []

    # ----------------------------------------------------
    # Diag 8-1: S.Tarrasch – A.Rubinstein, San Sebastian 1912 (Part 1)
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - King & Bishop in Endgame",
            "Site": "San Sebastian",
            "Date": "1912.??.??",
            "Round": "8.01",
            "White": "S.Tarrasch",
            "Black": "A.Rubinstein",
            "Result": "0-1",
            "FEN": "3r4/1r3kp1/b4p2/p2p4/3b1P2/3P1BP1/P1R2NK1/3R4 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Theory",
            "Topic": "Centralizing the Bishop & King in the Endgame"
        },
        fen="3r4/1r3kp1/b4p2/p2p4/3b1P2/3P1BP1/P1R2NK1/3R4 b - - 0 1",
        comment=(
            "CHAPTER 08: CENTRALIZING THE PIECES\n\n"
            "THEORY CONCEPT: KING AND BISHOP CENTRALIZATION IN THE ENDGAME\n\n"
            "The dark-squared bishop is occupying a powerful post on d4 in the centre, "
            "and its influence can be felt on both wings. Rubinstein very cleverly makes use "
            "of this advantage by exchanging rooks to activate his king."
        ),
        csl=["Gd4", "Ge5", "Gd6"],
        cal=["d4b2", "d4g1", "f7e6"]
    )
    b1 = g1.board()
    n1 = g1
    n1, _ = add_san_move(n1, b1, "Rb2", "Black wants to exchange rooks to activate his king in the centre.", csl=["Gb2"], cal=["b7b2"], nags=[1])
    n1, _ = add_san_move(n1, b1, "Rxb2", "White captures on b2.")
    n1, _ = add_san_move(n1, b1, "Bxb2", "Black recaptures with the bishop.")
    n1, _ = add_san_move(n1, b1, "Rd2", "White challenges the bishop.")
    n1, _ = add_san_move(n1, b1, "Bd4", "The bishop returns to its dominant central post on d4.", csl=["Gd4"], nags=[1])

    # Move 4 sideline: 4.Rc2
    v4_b = b1.copy()
    add_san_move(n1, v4_b, "Rc2", "White contesting the open file would be better.")

    n1, _ = add_san_move(n1, b1, "Nh3", "White retreats passively.", nags=[5])
    n1, _ = add_san_move(n1, b1, "Ke6", "The black king marches forward towards the centre!", csl=["Ge6"], cal=["f7e6"], nags=[1])
    n1, _ = add_san_move(n1, b1, "Rc2", "White prepares to contest the c-file.")

    # Move 5 blunder sideline: 5...Bxd3?? 6.Rd2
    v5_b = b1.copy()
    v5_n, _ = add_san_move(n1, v5_b, "Bxd3", "Pawn grabbing blunders to a pin.", nags=[4])
    add_san_move(v5_n, v5_b, "Rd2", "White wins the pinned bishop.", nags=[18])

    n1, _ = add_san_move(n1, b1, "Kd6", "Centralization complete! The king controls vital squares d5, c5, e5.", csl=["Gd6", "Gd4"], nags=[17])
    n1, _ = add_san_move(n1, b1, "f5", "White tries to disrupt Black's pawns.", nags=[5])
    n1, _ = add_san_move(n1, b1, "Rc8", "Black seizes the c-file.", csl=["Gc8"], cal=["d8c8"], nags=[1])
    n1, _ = add_san_move(n1, b1, "Bd1", "White retreats the bishop.")
    n1, _ = add_san_move(n1, b1, "Rxc2+", "Exchanging the second pair of rooks.")
    n1, _ = add_san_move(n1, b1, "Bxc2", "White recaptures.")
    n1, _ = add_san_move(n1, b1, "Ke5", "The black king invades deeper into the heart of White's camp!", csl=["Ge5"], cal=["d6e5"], nags=[1])
    n1, _ = add_san_move(n1, b1, "g4", "White plays a waiting pawn move.")
    n1, _ = add_san_move(n1, b1, "Be3", "Controlling key diagonals and restraining White's pieces.")
    n1, _ = add_san_move(n1, b1, "Kf3", "White's king is forced onto the defense.")
    n1, _ = add_san_move(n1, b1, "Kd4", "The king reaches d4! An absolute monster in the endgame (0-1).", csl=["Gd4"], cal=["e5d4"], nags=[17])
    games.append(g1)

    # ----------------------------------------------------
    # Diag 8-2: S.Tarrasch – A.Rubinstein, San Sebastian 1912 (Part 2)
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - King Invasion",
            "Site": "San Sebastian",
            "Date": "1912.??.??",
            "Round": "8.02",
            "White": "S.Tarrasch",
            "Black": "A.Rubinstein",
            "Result": "0-1",
            "FEN": "8/6p1/b4p2/p2p1P2/3k2P1/3PbK1N/P1B5/8 w - - 0 11",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Theory",
            "Topic": "King invasion decides the endgame"
        },
        fen="8/6p1/b4p2/p2p1P2/3k2P1/3PbK1N/P1B5/8 w - - 0 11",
        comment=(
            "The king's invasion of the centre decides the game. Black won this endgame easily.\n\n"
            "COACH'S NOTE:\n"
            "In the endgame, centralizing your king is paramount! From d4 or e5, a centralized "
            "king controls key breakout squares, supports friendly passed pawns, and denies "
            "the opponent's pieces any counterplay."
        ),
        csl=["Gd4", "Ge3"],
        cal=["d4d3", "e3c1"]
    )
    b2 = g2.board()
    n2 = g2
    n2, _ = add_san_move(n2, b2, "Ke2", "White tries to defend d3.")
    n2, _ = add_san_move(n2, b2, "Bc1", "Black infiltrates with the bishop, completely paralyzing White.", csl=["Gc1"], nags=[1])
    n2, _ = add_san_move(n2, b2, "Kd1", "White's king is driven back.")
    n2, _ = add_san_move(n2, b2, "Bb2", "Black dominates the entire board (0-1).", nags=[17])
    games.append(g2)

    # ----------------------------------------------------
    # Diag 8-3: P.Keres – R.Fischer, Curacao 1962
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Queen Centralization Save",
            "Site": "Curacao",
            "Date": "1962.??.??",
            "Round": "8.03",
            "White": "P.Keres",
            "Black": "R.Fischer",
            "Result": "1/2-1/2",
            "FEN": "8/p2B3k/1p6/1P6/7K/6Q1/6p1/5q2 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Theory",
            "Topic": "Queen Centralization Saves the Game"
        },
        comment=(
            "Sudden centralization of his queen saved White in this famous game!\n"
            "Fischer was only expecting White to give check, leading to a lost queen ending.\n"
            "Instead, Keres found an extraordinary queen centralization dominating the board."
        ),
        csl=["Ge5", "Gg3"],
        cal=["g3e5"]
    )
    b3 = g3.board()
    n3 = g3

    # Root Sideline 1: 1.Bf5+?
    v_bf5_b = b3.copy()
    v_bf5_n, _ = add_san_move(n3, v_bf5_b, "Bf5+", "Fischer only expected this check.", nags=[2])
    v_bf5_n, _ = add_san_move(v_bf5_n, v_bf5_b, "Qxf5", "Black takes the bishop.")
    v_bf5_n, _ = add_san_move(v_bf5_n, v_bf5_b, "Qxg2", "White captures the pawn.")
    v_bf5_n, _ = add_san_move(v_bf5_n, v_bf5_b, "Qf4+", "Winning check!", nags=[1])

    # Sub-sideline: 3.Kh3
    v_kh3_b = v_bf5_b.copy()
    v_kh3_n, _ = add_san_move(v_bf5_n, v_kh3_b, "Kh3", "King steps to h3.")
    add_san_move(v_kh3_n, v_kh3_b, "Qh6+", "Decisive skewer winning the queen (0-1).", nags=[15])

    v_bf5_n, _ = add_san_move(v_bf5_n, v_bf5_b, "Qg4", "White offers queen trade.")
    v_bf5_n, _ = add_san_move(v_bf5_n, v_bf5_b, "Qxg4+", "Trading queens.")
    v_bf5_n, _ = add_san_move(v_bf5_n, v_bf5_b, "Kxg4", "Recapture.")
    add_san_move(v_bf5_n, v_bf5_b, "Kg6", "Black wins the pawn endgame with an extra pawn (0-1).", nags=[15])

    # Root Sideline 2: 1.Bg4!
    v_bg4_b = b3.copy()
    v_bg4_n, _ = add_san_move(n3, v_bg4_b, "Bg4", "This bishop move would also be good enough for a draw.", nags=[1])
    v_bg4_n, _ = add_san_move(v_bg4_n, v_bg4_b, "g1=Q", "Black promotes.")
    add_san_move(v_bg4_n, v_bg4_b, "Qxg1", "Draw (1/2-1/2).", nags=[10])

    n3, _ = add_san_move(n3, b3, "Qe5", "Sudden queen centralization! Controls e8, g7, f6, e7.", csl=["Ge5"], cal=["g3e5"], nags=[3])

    # Sibling mainline: 1...Qf2+ (analyzed by Keres)
    v_qf2_b = b3.copy()
    v_qf2_n, _ = add_san_move(n3, v_qf2_b, "Qf2+", "The alternative queen check.")
    v_qf2_n, _ = add_san_move(v_qf2_n, v_qf2_b, "Kh3", "King steps up.")

    # Sub-variation: 2...g1=N+
    v_g1n_b = v_qf2_b.copy()
    v_g1n_n, _ = add_san_move(v_qf2_n, v_g1n_b, "g1=N+", "Underpromotion to knight check.")
    add_san_move(v_g1n_n, v_g1n_b, "Kg4", "Drawn ending (1/2-1/2).", nags=[10])

    v_qf2_n, _ = add_san_move(v_qf2_n, v_qf2_b, "g1=Q", "Black queens the pawn.")
    v_qf2_n, _ = add_san_move(v_qf2_n, v_qf2_b, "Bf5+", "White forces stalemate motifs!", nags=[1])

    # Sub-variation: 3...Qxf5+
    v_qxf5_b = v_qf2_b.copy()
    v_qxf5_n, _ = add_san_move(v_qf2_n, v_qxf5_b, "Qxf5+", "Greedy queen sacrifice.")
    v_qxf5_n, _ = add_san_move(v_qxf5_n, v_qxf5_b, "Qxf5+", "Recapturing.")
    v_qxf5_n, _ = add_san_move(v_qxf5_n, v_qxf5_b, "Qg6", "Black blocks.")
    v_qxf5_n, _ = add_san_move(v_qxf5_n, v_qxf5_b, "Qxg6+", "Trading queens.")
    v_qxf5_n, _ = add_san_move(v_qxf5_n, v_qxf5_b, "Kxg6", "Recapturing.")
    add_san_move(v_qxf5_n, v_qxf5_b, "Kg4", "Opposition draw (1/2-1/2).", nags=[10])

    v_qf2_n, _ = add_san_move(v_qf2_n, v_qf2_b, "Kh6", "King steps to h6.")
    v_qf2_n, _ = add_san_move(v_qf2_n, v_qf2_b, "Qf6+", "White's queen remains centralized and relentlessly checking.", csl=["Qf6"], nags=[1])
    v_qf2_n, _ = add_san_move(v_qf2_n, v_qf2_b, "Kh5", "King forced to h5.")
    v_qf2_n, _ = add_san_move(v_qf2_n, v_qf2_b, "Bg6+", "Brilliant deflection sacrifice!", nags=[1])
    v_qf2_n, _ = add_san_move(v_qf2_n, v_qf2_b, "Qxg6", "Black must take.")
    v_qf2_n, _ = add_san_move(v_qf2_n, v_qf2_b, "Qg5+", "Stalemate sacrifice! Black has no choice but to accept.", csl=["Gg5"], nags=[3])
    add_san_move(v_qf2_n, v_qf2_b, "Kxg5", "Stalemate draw! (1/2-1/2).", nags=[10])

    # Fischer's game continuation: 1...Qh1+
    m_b = b3.copy()
    m_n, _ = add_san_move(n3, m_b, "Qh1+", "Fischer gives check.")
    m_n, _ = add_san_move(m_n, m_b, "Bh3", "White blocks the check.")

    # Variation: 2...g1=Q
    v_g1q_b = m_b.copy()
    v_g1q_n, _ = add_san_move(m_n, v_g1q_b, "g1=Q", "Black queens immediately.")
    v_g1q_n, _ = add_san_move(v_g1q_n, v_g1q_b, "Qh5+", "Check!")
    v_g1q_n, _ = add_san_move(v_g1q_n, v_g1q_b, "Kg7", "King moves.")
    v_g1q_n, _ = add_san_move(v_g1q_n, v_g1q_b, "Qg6+", "Perpetual check!")
    v_g1q_n, _ = add_san_move(v_g1q_n, v_g1q_b, "Kf8", "King flees.")
    v_g1q_n, _ = add_san_move(v_g1q_n, v_g1q_b, "Qf6+", "Continuous checks.")
    v_g1q_n, _ = add_san_move(v_g1q_n, v_g1q_b, "Ke8", "King runs.")
    v_g1q_n, _ = add_san_move(v_g1q_n, v_g1q_b, "Qe6+", "Check!")
    v_g1q_n, _ = add_san_move(v_g1q_n, v_g1q_b, "Kd8", "King steps to d8.")
    add_san_move(v_g1q_n, v_g1q_b, "Qd7#", "Checkmate!", nags=[1])

    m_n, _ = add_san_move(m_n, m_b, "Qxh3+", "Black captures on h3.")
    m_n, _ = add_san_move(m_n, m_b, "Kxh3", "Recapture.")
    m_n, _ = add_san_move(m_n, m_b, "g1=Q", "Black queens the pawn.")
    m_n, _ = add_san_move(m_n, m_b, "Qe7+", "Perpetual check or queen trade.", csl=["Ge7"], nags=[1])
    m_n, _ = add_san_move(m_n, m_b, "Kh8", "King moves away.")
    m_n, _ = add_san_move(m_n, m_b, "Qf8+", "Continuous checks.")
    m_n, _ = add_san_move(m_n, m_b, "Kh7", "King moves.")
    m_n, _ = add_san_move(m_n, m_b, "Qf7+", "Perpetual check secures the draw (1/2-1/2).", nags=[10])

    # Fischer's defensive try: 6...Qg7
    v_qg7_b = m_b.copy()
    v_qg7_n, _ = add_san_move(m_n, v_qg7_b, "Qg7", "Black offers a queen trade to avoid perpetual check.")
    v_qg7_n, _ = add_san_move(v_qg7_n, v_qg7_b, "Qxg7+", "White trades queens.")
    v_qg7_n, _ = add_san_move(v_qg7_n, v_qg7_b, "Kxg7", "King recaptures.")
    v_qg7_n, _ = add_san_move(v_qg7_n, v_qg7_b, "Kg3", "White's king hurries to seize the opposition.")
    v_qg7_n, _ = add_san_move(v_qg7_n, v_qg7_b, "Kf6", "King marches.")
    v_qg7_n, _ = add_san_move(v_qg7_n, v_qg7_b, "Kf4", "Opposition seized! The pawn endgame is a dead draw.")
    v_qg7_n, _ = add_san_move(v_qg7_n, v_qg7_b, "Ke6", "King steps aside.")
    v_qg7_n, _ = add_san_move(v_qg7_n, v_qg7_b, "Ke4", "Maintaining opposition.")
    v_qg7_n, _ = add_san_move(v_qg7_n, v_qg7_b, "Kd6", "King moves.")
    v_qg7_n, _ = add_san_move(v_qg7_n, v_qg7_b, "Kd4", "Maintaining opposition.")
    v_qg7_n, _ = add_san_move(v_qg7_n, v_qg7_b, "Kc7", "King tries flank breakout.")
    v_qg7_n, _ = add_san_move(v_qg7_n, v_qg7_b, "Kd5", "Invading.")
    v_qg7_n, _ = add_san_move(v_qg7_n, v_qg7_b, "Kb7", "King retreats.")
    v_qg7_n, _ = add_san_move(v_qg7_n, v_qg7_b, "Kc4", "Accurate king placement.")
    v_qg7_n, _ = add_san_move(v_qg7_n, v_qg7_b, "Kc7", "King moves.")
    v_qg7_n, _ = add_san_move(v_qg7_n, v_qg7_b, "Kd5", "Repeating opposition.")
    v_qg7_n, _ = add_san_move(v_qg7_n, v_qg7_b, "Kd7", "King tries defense.")
    add_san_move(v_qg7_n, v_qg7_b, "Ke5", "Drawn pawn ending (1/2-1/2).", nags=[10])

    games.append(g3)

    # ----------------------------------------------------
    # Diag 8-4: A.Nimzowitsch – V.Vukovic, Kecskemet 1927 (Part 1)
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Tactical Centralization",
            "Site": "Kecskemet",
            "Date": "1927.??.??",
            "Round": "8.04",
            "White": "A.Nimzowitsch",
            "Black": "V.Vukovic",
            "Result": "1-0",
            "FEN": "4r2k/7p/2q5/2p1pQ2/8/P7/6PP/2R4K w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Theory",
            "Topic": "Tactical Motifs in the Struggle for the Centre"
        },
        fen="4r2k/7p/2q5/2p1pQ2/8/P7/6PP/2R4K w - - 0 1",
        comment=(
            "The black queen on c6 is very active. White exploits tactical motifs "
            "to win the struggle in the centre and establish absolute domination."
        ),
        csl=["Gh5", "Gc5"],
        cal=["f5h5", "c1c5"]
    )
    b4 = g4.board()
    n4 = g4

    # Sideline 1: 1.h3
    v1_b4 = b4.copy()
    v1_n4, _ = add_san_move(n4, v1_b4, "h3", "Passive play would be worse.")
    v1_n4, _ = add_san_move(v1_n4, v1_b4, "c4", "Black pushes the passed pawn.")
    v1_n4, _ = add_san_move(v1_n4, v1_b4, "Qc2", "Queen moves.")
    add_san_move(v1_n4, v1_b4, "Rg8", "Black obtains active counterplay.", nags=[13])

    n4, _ = add_san_move(n4, b4, "Qh5", "Threatening to win a pawn with a tactical rook capture.", csl=["Gh5"], cal=["f5h5"], nags=[1])

    # Tactical threat variation: 1...h6 2.Rxc5 Qxc5 3.Qxe8+
    v_th_b = b4.copy()
    v_th_n, _ = add_san_move(n4, v_th_b, "h6", "If Black plays passively on the flank...")
    v_th_n, _ = add_san_move(v_th_n, v_th_b, "Rxc5", "White deflects the queen.")
    v_th_n, _ = add_san_move(v_th_n, v_th_b, "Qxc5", "Black takes the rook.")
    add_san_move(v_th_n, v_th_b, "Qxe8+", "White wins a clean exchange and pawn (1-0).", nags=[18])

    # Sideline: 1...Kg7 2.Rc3
    v_kg7_b = b4.copy()
    v_kg7_n, _ = add_san_move(n4, v_kg7_b, "Kg7", "King steps up.")
    add_san_move(v_kg7_n, v_kg7_b, "Rc3", "White attacks with the rook lift.", nags=[16])

    n4, _ = add_san_move(n4, b4, "Re7", "Black protects e8 and defends.")
    n4, _ = add_san_move(n4, b4, "Rd1", "Intending Rd8+.", cal=["d1d8"], nags=[1])
    n4, _ = add_san_move(n4, b4, "Qg6", "Black offers a queen trade to relieve pressure.")
    n4, _ = add_san_move(n4, b4, "Qf3", "Intending Qf8+.", cal=["f3f8"], nags=[1])
    n4, _ = add_san_move(n4, b4, "Kg7", "King moves away from the back rank.")
    n4, _ = add_san_move(n4, b4, "Qd5", "The culmination of White's plan: absolute queen centralization! (1-0).", csl=["Gd5"], cal=["f3d5"], nags=[3])
    games.append(g4)

    # ----------------------------------------------------
    # Diag 8-5: A.Nimzowitsch – V.Vukovic, Kecskemet 1927 (Part 2)
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Queen Domination",
            "Site": "Kecskemet",
            "Date": "1927.??.??",
            "Round": "8.05",
            "White": "A.Nimzowitsch",
            "Black": "V.Vukovic",
            "Result": "1-0",
            "FEN": "8/4r1kp/6q1/2pQp3/8/P7/6PP/3R3K b - - 0 4",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Theory",
            "Topic": "Centralized Queen Dominating the Board"
        },
        fen="8/4r1kp/6q1/2pQp3/8/P7/6PP/3R3K b - - 0 4",
        comment=(
            "Now compare this position with Diagram 8-4! White's queen has taken command "
            "of the ideal central square d5, from which she radiates power in all directions."
        ),
        csl=["Gd5", "Gc5", "Ge5"],
        cal=["d5c5", "d5e5"]
    )
    b5 = g5.board()
    n5 = g5
    n5, _ = add_san_move(n5, b5, "Qh5", "Black's queen tries to find an outpost on the flank.")
    n5, _ = add_san_move(n5, b5, "Rd3", "White prepares Rg3.", cal=["d1d3", "d3g3"], nags=[1])
    n5, _ = add_san_move(n5, b5, "Qf7", "Black's queen retreats.")
    n5, _ = add_san_move(n5, b5, "Rg3+", "Check, driving the king into the corner.")
    n5, _ = add_san_move(n5, b5, "Kh8", "King steps aside.")
    n5, _ = add_san_move(n5, b5, "Qxc5", "Capturing the c5-pawn while keeping total control.", csl=["Gc5"], nags=[1])
    n5, _ = add_san_move(n5, b5, "Qf1+", "Spite check.")
    n5, _ = add_san_move(n5, b5, "Qg1", "White calmly blocks.")
    n5, _ = add_san_move(n5, b5, "Rf7", "Rook defends.")
    n5, _ = add_san_move(n5, b5, "h3", "Loft for the king.")
    n5, _ = add_san_move(n5, b5, "e4", "Black pushes the passed pawn in desperation.")
    n5, _ = add_san_move(n5, b5, "Kh2", "King steps to safety. White won easily in the endgame (1-0).", nags=[16])
    games.append(g5)

    # ----------------------------------------------------
    # Diag 8-6: H.Pillsbury – G.Marco, Paris 1900 (Part 1)
    # Starts from Move 1 per Author Starting Point Rule
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Pillsbury's Strategy",
            "Site": "Paris",
            "Date": "1900.??.??",
            "Round": "8.06",
            "White": "H.Pillsbury",
            "Black": "G.Marco",
            "Result": "1-0",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Theory",
            "Topic": "Posting up a Knight on e5"
        },
        comment=(
            "PILLSBURY'S FAVOURITE STRATEGY: 'POSTING UP'\n\n"
            "The knight is supported first by d4 and later by f4. A knight in the centre "
            "commands 8 squares and serves as the pivot for kingside assault."
        ),
        csl=["Ge5", "Gd4", "Gf4"],
        cal=["f2f4", "e5d7"]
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

    # Move 6 sideline: 6...h6
    v6_b = b6.copy()
    add_san_move(n6, v6_b, "h6", "Flank pawn move is an active alternative.")

    n6, _ = add_san_move(n6, b6, "b6")
    n6, _ = add_san_move(n6, b6, "Bd3")
    n6, _ = add_san_move(n6, b6, "Bb7")
    n6, _ = add_san_move(n6, b6, "cxd5")
    n6, _ = add_san_move(n6, b6, "exd5")

    # Move 9 sideline: 9.O-O
    v9_b = b6.copy()
    add_san_move(n6, v9_b, "O-O", "Castling immediately is the standard alternative.")

    n6_ne5, _ = add_san_move(n6, b6, "Ne5", "Pillsbury's trademark outpost on e5!", nags=[1])

    # Move 9 sideline: 9...c5
    v9c_b = b6.copy()
    add_san_move(n6_ne5, v9c_b, "c5", "Central pawn thrust immediately challenges White's centre.")

    n6, _ = add_san_move(n6_ne5, b6, "Nbd7")
    n6_f4, _ = add_san_move(n6, b6, "f4", "Anchoring the e5-knight permanently with the f-pawn!", csl=["Gf4", "Ge5"], nags=[1])

    # Move 10 sideline: 10...Ne4
    v10_b = b6.copy()
    v10_n, _ = add_san_move(n6_f4, v10_b, "Ne4", "The only way to put White's strategy to the test.")
    v10_n, _ = add_san_move(v10_n, v10_b, "Bxe7", "White trades bishops.")
    v10_n, _ = add_san_move(v10_n, v10_b, "Qxe7", "Recapture.")
    v10_n, _ = add_san_move(v10_n, v10_b, "Bxe4", "White removes the central knight.")
    v10_n, _ = add_san_move(v10_n, v10_b, "dxe4", "Recapture.")
    v10_n, _ = add_san_move(v10_n, v10_b, "O-O", "Castling.")
    add_san_move(v10_n, v10_b, "f6", "Black achieves a playable position.", nags=[10])

    n6, _ = add_san_move(n6_f4, b6, "c5", "Challenging the d4-pawn.")
    n6_o_o, _ = add_san_move(n6, b6, "O-O", "White completes kingside development.", nags=[1])

    # Move 11 sideline: 11...cxd4
    v11_b = b6.copy()
    v11_n, _ = add_san_move(n6_o_o, v11_b, "cxd4", "Better is this central exchange.")
    v11_n, _ = add_san_move(v11_n, v11_b, "exd4", "Recapture.")
    add_san_move(v11_n, v11_b, "Ne4", "Central counterplay.", nags=[10])

    n6, _ = add_san_move(n6_o_o, b6, "c4", "A fatal mistake! Releasing central tension frees White's hands on the kingside.", nags=[2])
    n6, _ = add_san_move(n6, b6, "Bc2", "Bishop retreats safely along the b1-h7 diagonal.")
    n6_a6, _ = add_san_move(n6, b6, "a6", "Black prepares queenside expansion.")

    # Move 13 sideline: 13.a4
    v13_b = b6.copy()
    add_san_move(n6_a6, v13_b, "a4", "Flank pawn thrust is also quite playable.")

    n6, _ = add_san_move(n6_a6, b6, "Qf3", "Controls e4 and eyes the kingside.", csl=["Qf3"], cal=["d1f3", "f3h3"], nags=[1])
    n6, _ = add_san_move(n6, b6, "b5", "Black continues on the flank.")
    n6, _ = add_san_move(n6, b6, "Qh3", "Directly threatening h7 and e7.", csl=["Qh3"], cal=["f3h3"], nags=[1])
    n6, _ = add_san_move(n6, b6, "g6", "Weakening the dark squares around the king (1-0).")
    games.append(g6)

    # ----------------------------------------------------
    # Diag 8-7: H.Pillsbury – G.Marco, Paris 1900 (Part 2)
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Opening Lines",
            "Site": "Paris",
            "Date": "1900.??.??",
            "Round": "8.07",
            "White": "H.Pillsbury",
            "Black": "G.Marco",
            "Result": "1-0",
            "FEN": "r2q1rk1/1b1nbp1p/p4np1/1p1pN1B1/2pP1P2/2N1P2Q/PPB3PP/R4RK1 w - - 0 15",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Theory",
            "Topic": "Sacrificial Breakthrough from Central Outpost"
        },
        fen="r2q1rk1/1b1nbp1p/p4np1/1p1pN1B1/2pP1P2/2N1P2Q/PPB3PP/R4RK1 w - - 0 15",
        comment=(
            "White uses the dominant outpost on e5 to blast open lines against the black king."
        ),
        csl=["Gf5", "Ge5"],
        cal=["f4f5", "e5d7"]
    )
    b7 = g7.board()
    n7 = g7

    n7, _ = add_san_move(n7, b7, "f5", "White opens lines for the attack!", csl=["Gf5"], cal=["f4f5"], nags=[1])
    n7, _ = add_san_move(n7, b7, "b4", "Counter-attacking White's knight.")
    n7_fxg6, _ = add_san_move(n7, b7, "fxg6", "Opening the f-file.", nags=[1])

    # Move 16 sideline: 16...bxc3
    v16_sub_b = b7.copy()
    v16_sub_n, _ = add_san_move(n7_fxg6, v16_sub_b, "bxc3", "Greedy capture loses quickly.", nags=[2])
    v16_sub_n, _ = add_san_move(v16_sub_n, v16_sub_b, "Rxf6", "Sacrificing on f6!", nags=[1])
    v16_sub_n, _ = add_san_move(v16_sub_n, v16_sub_b, "Bxf6", "Recapture.")
    v16_sub_n, _ = add_san_move(v16_sub_n, v16_sub_b, "Bxf6", "Bishop recapture.")
    v16_sub_n, _ = add_san_move(v16_sub_n, v16_sub_b, "fxg6", "Pawn takes.")
    add_san_move(v16_sub_n, v16_sub_b, "Qe6+", "White wins (1-0).", nags=[18])

    n7_hxg6, _ = add_san_move(n7_fxg6, b7, "hxg6", "Black recaptures.")

    # Move 17 sideline: 17.Nxd7!
    v17_b = b7.copy()
    v17_n, _ = add_san_move(n7_hxg6, v17_b, "Nxd7", "Even simpler is this immediate liquidation.", nags=[1])
    v17_n, _ = add_san_move(v17_n, v17_b, "Nxd7", "Black recaptures.")
    v17_n, _ = add_san_move(v17_n, v17_b, "Bxg6", "Breakthrough sacrifice!", nags=[1])
    v17_n, _ = add_san_move(v17_n, v17_b, "fxg6", "Pawn takes.")
    v17_n, _ = add_san_move(v17_n, v17_b, "Qe6+", "Check!")
    v17_n, _ = add_san_move(v17_n, v17_b, "Kg7", "King moves.")
    add_san_move(v17_n, v17_b, "Bxe7", "White is winning (1-0).", nags=[18])

    n7, _ = add_san_move(n7_hxg6, b7, "Qh4", "Setting up devastating pins along the f-file.", csl=["Qh4"], nags=[1])
    n7, _ = add_san_move(n7, b7, "bxc3", "Black grabs the knight on c3.")
    n7, _ = add_san_move(n7, b7, "Nxd7", "Liquidating Black's defensive knight!", nags=[1])
    n7, _ = add_san_move(n7, b7, "Qxd7", "Queen recaptures.")
    n7, _ = add_san_move(n7, b7, "Rxf6", "Crushing exchange sacrifice destroying Black's defense!", csl=["Rf6"], cal=["f1f6"], nags=[3])
    n7, _ = add_san_move(n7, b7, "a5", "Black has no defense.")
    n7, _ = add_san_move(n7, b7, "Raf1", "Doubling rooks on the open f-file.", cal=["a1f1"], nags=[1])
    n7, _ = add_san_move(n7, b7, "Ra6", "Desperation defense (1-0).")
    games.append(g7)

    # ----------------------------------------------------
    # Diag 8-8: H.Pillsbury – G.Marco, Paris 1900 (Part 3)
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Finishing Blow",
            "Site": "Paris",
            "Date": "1900.??.??",
            "Round": "8.08",
            "White": "H.Pillsbury",
            "Black": "G.Marco",
            "Result": "1-0",
            "FEN": "5rk1/1b1qbp2/r4Rp1/p2p2B1/2pP3Q/2p1P3/PPB3PP/5RK1 w - - 2 21",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Theory",
            "Topic": "Decisive Breakthrough on the Kingside"
        },
        fen="5rk1/1b1qbp2/r4Rp1/p2p2B1/2pP3Q/2p1P3/PPB3PP/5RK1 w - - 2 21",
        comment=(
            "The final breakthrough! The knight on e5 commanded the entire board, "
            "immobilized Black's pieces, and paved the way for this devastating sacrifice."
        ),
        csl=["Gg6", "Gf8"],
        cal=["c2g6", "f6f8"]
    )
    b8 = g8.board()
    n8 = g8
    n8, _ = add_san_move(n8, b8, "Bxg6", "Decisive breakthrough sacrifice!", csl=["Gg6"], cal=["c2g6"], nags=[3])
    n8, _ = add_san_move(n8, b8, "fxg6", "Black must take.")
    n8, _ = add_san_move(n8, b8, "Rxf8+", "White captures the rook with check.", nags=[1])
    n8, _ = add_san_move(n8, b8, "Bxf8", "Bishop takes back.")
    n8, _ = add_san_move(n8, b8, "Rxf8+", "Second rook sacrifice delivers the knockout punch! Black resigned (1-0).", csl=["Gf8"], cal=["f1f8"], nags=[3])

    # Sibling resignation refutations
    v_res_b8 = b8.copy()
    v_res_n8, _ = add_san_move(n8, v_res_b8, "Kxf8", "King must capture.")
    v_res_n8, _ = add_san_move(v_res_n8, v_res_b8, "Qh8+", "King hunt begins.", nags=[1])
    v_res_n8, _ = add_san_move(v_res_n8, v_res_b8, "Kf7", "King moves.")
    v_res_n8, _ = add_san_move(v_res_n8, v_res_b8, "Qh7+", "Driving the king to e8.", nags=[1])

    # Sub-variation: 25...Ke6
    v_ke6_b = v_res_b8.copy()
    v_ke6_n, _ = add_san_move(v_res_n8, v_ke6_b, "Ke6", "If king runs to e6...")
    add_san_move(v_ke6_n, v_ke6_b, "Qxg6#", "Checkmate with the queen!", nags=[1])

    v_res_n8, _ = add_san_move(v_res_n8, v_res_b8, "Ke8", "King retreats to e8.")
    add_san_move(v_res_n8, v_res_b8, "Qxd7+", "White wins the queen with unstoppable mate to follow (1-0).", nags=[18])

    games.append(g8)

    return games


def build_ch08_book_exercises():
    games = []

    # ----------------------------------------------------
    # Ex 8-1: B.Spassky – R.Fischer, Mar del Plata 1960
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Book Exercise 01",
            "Site": "Mar del Plata",
            "Date": "1960.??.??",
            "Round": "8.09",
            "White": "B.Spassky",
            "Black": "R.Fischer",
            "Result": "1-0",
            "FEN": "5r1k/pp2b1rp/8/6q1/3QR3/2pN4/P1P2RP1/6K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Book Exercises",
            "Difficulty": "★★★",
            "Points": "3"
        },
        fen="5r1k/pp2b1rp/8/6q1/3QR3/2pN4/P1P2RP1/6K1 w - - 0 1",
        comment=(
            "EXERCISE 8-1 (3 points)\n\n"
            "White to move. Find the path to centralization and material gain!"
        ),
        csl=["Ge5", "Gd8"],
        cal=["e4e5", "f8d8"]
    )
    b1 = g1.board()
    n1 = g1

    # Root Sideline 1: 1.Rxf8+?
    v_rxf8_b = b1.copy()
    v_rxf8_n, _ = add_san_move(n1, v_rxf8_b, "Rxf8+", "Premature exchange only gets 1 point.", nags=[2])
    v_rxf8_n, _ = add_san_move(v_rxf8_n, v_rxf8_b, "Bxf8", "Recapture.")
    v_rxf8_n, _ = add_san_move(v_rxf8_n, v_rxf8_b, "Ne5", "Careless knight move allows checkmate.", nags=[4])
    add_san_move(v_rxf8_n, v_rxf8_b, "Qxg2#", "Checkmate on g2!", nags=[1])

    # Root Sideline 2: 1.Ne5?
    v_ne5_b = b1.copy()
    v_ne5_n, _ = add_san_move(n1, v_ne5_b, "Ne5", "Premature centralization fails to tactics.", nags=[2])
    v_ne5_n, _ = add_san_move(v_ne5_n, v_ne5_b, "Rxf2", "Black sacrifices the rook.")
    v_ne5_n, _ = add_san_move(v_ne5_n, v_ne5_b, "Qxf2", "Recapture.")
    v_ne5_n, _ = add_san_move(v_ne5_n, v_ne5_b, "Bc5", "Deadly pin on the queen!", nags=[1])
    v_ne5_n, _ = add_san_move(v_ne5_n, v_ne5_b, "Qxc5", "Forced capture.")
    add_san_move(v_ne5_n, v_ne5_b, "Qxg2#", "Checkmate!", nags=[1])

    n1, _ = add_san_move(n1, b1, "Re5", "Centralizing the rook and attacking the queen! (3 points).", csl=["Ge5"], cal=["e4e5"], nags=[3])

    # Variation: 1...Qg6 2.Rxe7
    v_qg6_b = b1.copy()
    v_qg6_n, _ = add_san_move(n1, v_qg6_b, "Qg6", "Queen steps aside.")
    add_san_move(v_qg6_n, v_qg6_b, "Rxe7", "White wins a clean bishop with decisive advantage (1-0).", nags=[18])

    # Variation: 1...Qh4 2.Rxf8+ Bxf8 3.Qxh4
    v_qh4_b = b1.copy()
    v_qh4_n, _ = add_san_move(n1, v_qh4_b, "Qh4", "Flank retreat.")
    v_qh4_n, _ = add_san_move(v_qh4_n, v_qh4_b, "Rxf8+", "Trading rooks with check.")
    v_qh4_n, _ = add_san_move(v_qh4_n, v_qh4_b, "Bxf8", "Recapture.")
    add_san_move(v_qh4_n, v_qh4_b, "Qxh4", "White wins Black's queen (1-0).", nags=[18])

    # Variation: 1...Qf6 2.Qd6
    v_qf6_b = b1.copy()
    v_qf6_n, _ = add_san_move(n1, v_qf6_b, "Qf6", "Defending.")
    add_san_move(v_qf6_n, v_qf6_b, "Qd6", "Decisive centralization winning a piece (1-0).", nags=[18])

    n1, _ = add_san_move(n1, b1, "Rd8", "Black attacks White's queen.")
    n1, _ = add_san_move(n1, b1, "Qe4", "Central queen maneuver keeping all tactical threats alive!", csl=["Ge4"], cal=["d4e4"], nags=[3])
    n1, _ = add_san_move(n1, b1, "Qh4", "Black queen retreats to h4.")
    n1, _ = add_san_move(n1, b1, "Rf4", "Pinning and winning! Black resigned (1-0).", csl=["Gf4"], cal=["f2f4"], nags=[18])

    # Sibling resignation refutation
    v_res_b1 = b1.copy()
    v_res_n1, _ = add_san_move(n1, v_res_b1, "Qg3", "Desperation try.")
    add_san_move(v_res_n1, v_res_b1, "Rxe7", "White wins a piece with an easily winning position (1-0).", nags=[18])

    games.append(g1)

    # ----------------------------------------------------
    # Ex 8-2: A.Nimzowitsch – O.Duras, San Sebastian 1912
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Book Exercise 02",
            "Site": "San Sebastian",
            "Date": "1912.??.??",
            "Round": "8.10",
            "White": "A.Nimzowitsch",
            "Black": "O.Duras",
            "Result": "1-0",
            "FEN": "1k1r3r/pp2b1p1/1q2p1p1/3pP3/bP6/8/P1NQ1PPP/R1B2RK1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Book Exercises",
            "Difficulty": "★★★",
            "Points": "3"
        },
        fen="1k1r3r/pp2b1p1/1q2p1p1/3pP3/bP6/8/P1NQ1PPP/R1B2RK1 w - - 0 1",
        comment=(
            "EXERCISE 8-2 (3 points)\n\n"
            "White to move. Centralize your pieces to dominate the position!"
        ),
        csl=["Gd4", "Ge3"],
        cal=["c2d4", "d2e3"]
    )
    b2 = g2.board()
    n2 = g2

    # Root Sideline 1: 1.Qd3?
    v_qd3_b = b2.copy()
    v_qd3_n, _ = add_san_move(n2, v_qd3_b, "Qd3", "Premature queen move is bad.", nags=[2])
    add_san_move(v_qd3_n, v_qd3_b, "Bb5", "Black seizes the initiative (0-1).", nags=[15])

    # Root Sideline 2: 1.Bb2
    v_bb2_b = b2.copy()
    add_san_move(n2, v_bb2_b, "Bb2", "Allows Black to swap off the strong knight (1 point).")

    n2, _ = add_san_move(n2, b2, "Nd4", "The knight reaches the dream square d4! (3 points).", csl=["Gd4"], cal=["c2d4"], nags=[3])

    # Move 1 sideline: 1...Bxb4
    v_bxb4_b = b2.copy()
    v_bxb4_n, _ = add_san_move(n2, v_bxb4_b, "Bxb4", "Greedy pawn grab opens lines for White.")
    add_san_move(v_bxb4_n, v_bxb4_b, "Qd3", "White obtains a strong queenside attack.", nags=[16])

    n2, _ = add_san_move(n2, b2, "Rh5", "Black activates the rook on the h-file.")
    n2, _ = add_san_move(n2, b2, "Qd3", "Queen centralization preparing defense and queenside initiative.")
    n2, _ = add_san_move(n2, b2, "Rdh8", "Black doubles rooks on the h-file.")
    n2, _ = add_san_move(n2, b2, "h3", "Loft and defense against kingside assault.")
    n2, _ = add_san_move(n2, b2, "g5", "Black pushes pawns.")
    n2, _ = add_san_move(n2, b2, "Be3", "Bishop develops actively to e3.")
    n2, _ = add_san_move(n2, b2, "g4", "Black pushes.")
    n2, _ = add_san_move(n2, b2, "Nf5", "Knight jumps into f5 outpost!", csl=["Gf5"], nags=[1])

    # Move 5 sideline: 5...Qd8
    v5_b = b2.copy()
    v5_n, _ = add_san_move(n2, v5_b, "Qd8", "Passive queen retreat.")
    v5_n, _ = add_san_move(v5_n, v5_b, "Nxe7", "Removing the defender.")
    v5_n, _ = add_san_move(v5_n, v5_b, "Qxe7", "Recapture.")
    add_san_move(v5_n, v5_b, "Qd4", "Dominating queen centralization.", nags=[16])

    n2, _ = add_san_move(n2, b2, "Bb5", "Black counter-attacks.")
    n2, _ = add_san_move(n2, b2, "Qa3", "Queen hits a6 and b4.")
    n2, _ = add_san_move(n2, b2, "Qa6", "Queen trade offered.")
    n2, _ = add_san_move(n2, b2, "Qxa6", "Trading queens.")
    n2, _ = add_san_move(n2, b2, "Bxa6", "Recapture.")
    n2, _ = add_san_move(n2, b2, "Nxe7", "Winning the bishop.")
    n2, _ = add_san_move(n2, b2, "Bxf1", "Black takes the exchange.")
    n2, _ = add_san_move(n2, b2, "Rxf1", "White recaptures with overwhelming positional advantage (1-0).", nags=[16])
    games.append(g2)

    # ----------------------------------------------------
    # Ex 8-3: R.Fischer – F.Olafsson, Belgrade 1959
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Book Exercise 03",
            "Site": "Belgrade",
            "Date": "1959.??.??",
            "Round": "8.11",
            "White": "R.Fischer",
            "Black": "F.Olafsson",
            "Result": "1-0",
            "FEN": "r1b1kb1r/4p2p/pqp1pnp1/3pB3/3N4/5N2/PPP2PPP/R2Q1RK1 w kq - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="r1b1kb1r/4p2p/pqp1pnp1/3pB3/3N4/5N2/PPP2PPP/R2Q1RK1 w kq - 0 1",
        comment=(
            "EXERCISE 8-3 (2 points)\n\n"
            "White to move. Strike in the centre to punish Black's backward e6-pawn!"
        ),
        csl=["Gg5", "Ge6"],
        cal=["f3g5", "d4e6"]
    )
    b3 = g3.board()
    n3 = g3
    n3, _ = add_san_move(n3, b3, "Ng5", "Attacking the weak e6-pawn! (1 point).", csl=["Gg5", "Ge6"], cal=["f3g5"], nags=[3])

    # Move 1 sideline: 1...c5
    v1_b3 = b3.copy()
    v1_n3, _ = add_san_move(n3, v1_b3, "c5", "Challenging White's knight.")
    v1_n3, _ = add_san_move(v1_n3, v1_b3, "Ndxe6", "Tactical knight sacrifice.")
    v1_n3, _ = add_san_move(v1_n3, v1_b3, "Bxe6", "Recapture.")
    v1_n3, _ = add_san_move(v1_n3, v1_b3, "Bxf6", "Removing the defensive knight.")
    v1_n3, _ = add_san_move(v1_n3, v1_b3, "exf6", "Recapture.")
    v1_n3, _ = add_san_move(v1_n3, v1_b3, "Nxe6", "Recapturing on e6.")
    v1_sub_b = v1_b3.copy()
    v1_sub_n, _ = add_san_move(v1_n3, v1_sub_b, "Qxe6", "Taking with queen falls into a pin.")
    add_san_move(v1_sub_n, v1_sub_b, "Re1", "White wins Black's queen (1-0).", nags=[18])

    n3, _ = add_san_move(n3, b3, "Bh6", "Black defends e6.")
    n3, _ = add_san_move(n3, b3, "Ndxe6", "Liquidating into a dominant central ending! (1 point).", csl=["Ge6"], cal=["d4e6"], nags=[1])
    n3, _ = add_san_move(n3, b3, "Bxg5", "Bishop trades.")
    n3, _ = add_san_move(n3, b3, "Nxg5", "Recapture.")
    n3, _ = add_san_move(n3, b3, "O-O", "Black castles.")
    n3, _ = add_san_move(n3, b3, "Qd2", "Developing the queen.")
    n3, _ = add_san_move(n3, b3, "Bf5", "Bishop develops.")
    n3, _ = add_san_move(n3, b3, "Rae1", "White has clear positional dominance (1-0).", nags=[16])
    games.append(g3)

    # ----------------------------------------------------
    # Ex 8-4: A.Rubinstein – B.Nikolaev, Kiev 1903
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Book Exercise 04",
            "Site": "Russian Ch, Kiev",
            "Date": "1903.??.??",
            "Round": "8.12",
            "White": "A.Rubinstein",
            "Black": "B.Nikolaev",
            "Result": "1-0",
            "FEN": "r2q1rk1/pb1nbppp/1pp3n1/3pN3/3P4/2NBP1B1/PP3PPP/R2Q1RK1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="r2q1rk1/pb1nbppp/1pp3n1/3pN3/3P4/2NBP1B1/PP3PPP/R2Q1RK1 w - - 0 1",
        comment=(
            "EXERCISE 8-4 (2 points)\n\n"
            "White to move. Consolidate your central knight and launch a kingside offensive!"
        ),
        csl=["Gf4", "Gh5"],
        cal=["f2f4", "d1h5"]
    )
    b4 = g4.board()
    n4 = g4

    # Root Sidelines: 1.Qh5 or 1.Nxg6 (1 point)
    v_qh5_b = b4.copy()
    add_san_move(n4, v_qh5_b, "Qh5", "Premature attack only earns 1 point.")
    v_nxg6_b = b4.copy()
    add_san_move(n4, v_nxg6_b, "Nxg6", "Trading the outpost knight only earns 1 point.")

    n4, _ = add_san_move(n4, b4, "f4", "Anchoring the e5-knight permanently! (2 points).", csl=["Gf4"], cal=["f2f4"], nags=[3])

    # Move 1 sideline: 1...c5
    v1_b4 = b4.copy()
    v1_n4, _ = add_san_move(n4, v1_b4, "c5", "Better counterplay for Black.")
    add_san_move(v1_n4, v1_b4, "Qf3", "White retains a solid edge.", nags=[14])

    n4, _ = add_san_move(n4, b4, "Ndxe5", "Black captures on e5.")
    n4, _ = add_san_move(n4, b4, "fxe5", "Opening the f-file with a powerful passed wedge.")
    n4, _ = add_san_move(n4, b4, "Bc8", "Bishop retreats.")
    n4, _ = add_san_move(n4, b4, "Qh5", "Targeting kingside dark squares.", csl=["Gh5"], cal=["d1h5"], nags=[1])
    n4, _ = add_san_move(n4, b4, "Be6", "Black blocks.")
    n4, _ = add_san_move(n4, b4, "Ne2", "Knight routes toward f4 and d4.", cal=["c3e2", "e2f4"], nags=[1])
    n4, _ = add_san_move(n4, b4, "Qd7", "Queen develops.")
    n4, _ = add_san_move(n4, b4, "h3", "Preventing Bg4.")

    # Move 5 sideline: 5...c5
    v5_b4 = b4.copy()
    add_san_move(n4, v5_b4, "c5", "Challenging the center immediately is better.")

    n4, _ = add_san_move(n4, b4, "Bd8", "Bishop reorganizes.")
    n4, _ = add_san_move(n4, b4, "Nf4", "Dominating the f4 outpost.", csl=["Gf4"], nags=[14])
    n4, _ = add_san_move(n4, b4, "Be7", "Bishop returns.")

    # Move 7 sideline: 7.Rf3
    v7_b4 = b4.copy()
    add_san_move(n4, v7_b4, "Rf3", "Direct rook lift is also very strong.")

    n4, _ = add_san_move(n4, b4, "Rac1", "Developing the queen's rook.")
    n4, _ = add_san_move(n4, b4, "c5", "Black strikes at the center.")
    n4, _ = add_san_move(n4, b4, "Rf3", "Rook lift toward the kingside.")
    n4, _ = add_san_move(n4, b4, "c4", "Black closes the queenside.")
    n4, _ = add_san_move(n4, b4, "Bb1", "Bishop preserves the attacking diagonal.")
    n4, _ = add_san_move(n4, b4, "Rae8", "Rook centralizes.")
    n4, _ = add_san_move(n4, b4, "Rcf1", "Doubling on the open f-file.")
    n4, _ = add_san_move(n4, b4, "Bd8", "Bishop reorganizes.")
    n4, _ = add_san_move(n4, b4, "Nxe6", "Liquidating Black's bishop.")
    n4, _ = add_san_move(n4, b4, "Qxe6", "Queen recaptures.")
    n4, _ = add_san_move(n4, b4, "Bf5", "Dominating dark squares.")
    n4, _ = add_san_move(n4, b4, "Qe7", "Queen retreats.")
    n4, _ = add_san_move(n4, b4, "h4", "Advancing kingside pawns.")
    n4, _ = add_san_move(n4, b4, "a5", "Queenside counterplay.")
    n4, _ = add_san_move(n4, b4, "e4", "Decisive central breakthrough!", nags=[1])
    n4, _ = add_san_move(n4, b4, "Qb7", "Queen retreats.")
    n4, _ = add_san_move(n4, b4, "Qg4", "Queen centralizes.")
    n4, _ = add_san_move(n4, b4, "dxe4", "Pawn takes.")
    n4, _ = add_san_move(n4, b4, "Bxe4", "Bishop dominates.")
    n4, _ = add_san_move(n4, b4, "Qe7", "Queen moves.")
    n4, _ = add_san_move(n4, b4, "Bd5", "Central domination!", nags=[1])
    n4, _ = add_san_move(n4, b4, "Nh8", "Knight flees.")
    n4, _ = add_san_move(n4, b4, "Bxc4", "Winning pawns.")
    n4, _ = add_san_move(n4, b4, "Qb4", "Counter-attack.")
    n4, _ = add_san_move(n4, b4, "b3", "Solidifying.")
    n4, _ = add_san_move(n4, b4, "b5", "Pawn advance.")
    n4, _ = add_san_move(n4, b4, "Be1", "Bishop repositions.")
    n4, _ = add_san_move(n4, b4, "Qa3", "Queen infiltrates.")
    n4, _ = add_san_move(n4, b4, "Bxb5", "Winning another pawn.")
    n4, _ = add_san_move(n4, b4, "Re7", "Rook defends.")
    n4, _ = add_san_move(n4, b4, "Bc4", "Bishop returns.")
    n4, _ = add_san_move(n4, b4, "Bb6", "Pinning d4.")
    n4, _ = add_san_move(n4, b4, "Kh1", "King steps aside.")
    n4, _ = add_san_move(n4, b4, "Qxa2", "Desperation pawn grab.")
    n4, _ = add_san_move(n4, b4, "e6", "Pawn push breaks open the king.")
    n4, _ = add_san_move(n4, b4, "f6", "Black blocks.")
    n4, _ = add_san_move(n4, b4, "d5", "Passed pawns roll.")
    n4, _ = add_san_move(n4, b4, "Bc5", "Bishop retreats.")
    n4, _ = add_san_move(n4, b4, "Bc3", "Pinning.")
    n4, _ = add_san_move(n4, b4, "Ng6", "Knight returns.")
    n4, _ = add_san_move(n4, b4, "h5", "Total annihilation. Black resigned (1-0).", nags=[18])
    games.append(g4)

    # ----------------------------------------------------
    # Ex 8-5: A.Anastasian – A.Yusupov, Moscow 2003
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Book Exercise 05",
            "Site": "Aeroflot Open, Moscow",
            "Date": "2003.??.??",
            "Round": "8.13",
            "White": "A.Anastasian",
            "Black": "A.Yusupov",
            "Result": "0-1",
            "FEN": "4rbk1/1R3pp1/2Q5/6p1/3rn3/q2N2P1/5PBP/5RK1 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="4rbk1/1R3pp1/2Q5/6p1/3rn3/q2N2P1/5PBP/5RK1 b - - 0 1",
        comment=(
            "EXERCISE 8-5 (2 points)\n\n"
            "Black to move. Find the active central rook move to neutralize White's threats!"
        ),
        csl=["Ge6", "Gd6"],
        cal=["e8e6", "e4d6"]
    )
    b5 = g5.board()
    n5 = g5

    # Root Sideline: 1...Rd6
    v_rd6_b = b5.copy()
    v_rd6_n, _ = add_san_move(n5, v_rd6_b, "Rd6", "Less accurate rook centralization (1 point).")
    v_rd6_n, _ = add_san_move(v_rd6_n, v_rd6_b, "Rd7", "White counter-attacks.")
    v_sub_b = v_rd6_b.copy()
    v_sub_n, _ = add_san_move(v_rd6_n, v_sub_b, "Rc8", "Careless defense falls to queen sacrifice.", nags=[4])
    add_san_move(v_sub_n, v_sub_b, "Qxc8", "White wins (1-0).", nags=[18])

    v_rd6_n, _ = add_san_move(v_rd6_n, v_rd6_b, "Rxd3", "Black takes the knight.")
    v_rd6_n, _ = add_san_move(v_rd6_n, v_rd6_b, "Rxd6", "White captures.")
    v_rd6_n, _ = add_san_move(v_rd6_n, v_rd6_b, "Rxd6", "Black recaptures.")
    add_san_move(v_rd6_n, v_rd6_b, "Qxe8", "Level endgame (1/2-1/2).", nags=[10])

    n5, _ = add_san_move(n5, b5, "Re6", "Decisive rook centralization attacking White's queen! (2 points).", csl=["Ge6"], cal=["e8e6"], nags=[3])
    n5, _ = add_san_move(n5, b5, "Qc8", "Queen retreats.")
    n5, _ = add_san_move(n5, b5, "Nd6", "Dominating the board with an extra piece! White resigned (0-1).", csl=["Gd6"], cal=["e4d6"], nags=[18])
    games.append(g5)

    # ----------------------------------------------------
    # Ex 8-6: A.Rubinstein – S.Tarrasch, Karlsbad 1923
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Book Exercise 06",
            "Site": "Karlsbad",
            "Date": "1923.??.??",
            "Round": "8.14",
            "White": "A.Rubinstein",
            "Black": "S.Tarrasch",
            "Result": "1-0",
            "FEN": "1n1r1rk1/R5p1/5q1p/4p3/8/4P1P1/4Q1BP/R5K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="1n1r1rk1/R5p1/5q1p/4p3/8/4P1P1/4Q1BP/R5K1 w - - 0 1",
        comment=(
            "EXERCISE 8-6 (2 points)\n\n"
            "White to move. Centralize the bishop to dominate the board!"
        ),
        csl=["Ge4", "Ga8"],
        cal=["g2e4", "a7a8"]
    )
    b6 = g6.board()
    n6 = g6

    # Root Sidelines: 1.Rb7 or 1.Rb1 (1 point)
    v_rb7_b = b6.copy()
    add_san_move(n6, v_rb7_b, "Rb7", "Doubling rooks on the 7th rank is playable (1 point).")
    v_rb1_b = b6.copy()
    add_san_move(n6, v_rb1_b, "Rb1", "Preparing to double rooks (1 point).")

    n6, _ = add_san_move(n6, b6, "Be4", "Dominating the central e4-square! (2 points).", csl=["Ge4"], cal=["g2e4"], nags=[3])
    n6, _ = add_san_move(n6, b6, "Rd7", "Black challenges the 7th rank.")
    n6, _ = add_san_move(n6, b6, "Ra8", "Pinning Black's queenside pieces.", cal=["a7a8"], nags=[1])
    n6, _ = add_san_move(n6, b6, "Rdd8", "Black defends.")

    # Move 3 sideline: 3...Qxf1+
    n6_rf1, _ = add_san_move(n6, b6, "Rf1", "Controlling the open f-file.", cal=["a1f1"], nags=[1])

    v3_b = b6.copy()
    v3_n, _ = add_san_move(n6_rf1, v3_b, "Qxf1+", "Desperation queen sacrifice.", nags=[2])
    v3_n, _ = add_san_move(v3_n, v3_b, "Qxf1", "Recapture.")
    v3_n, _ = add_san_move(v3_n, v3_b, "Rxf1+", "Exchanging rooks.")
    v3_n, _ = add_san_move(v3_n, v3_b, "Kxf1", "King recaptures.")
    v3_n, _ = add_san_move(v3_n, v3_b, "Rf8+", "Check.")
    v3_n, _ = add_san_move(v3_n, v3_b, "Ke2", "King steps to safety.")
    v3_n, _ = add_san_move(v3_n, v3_b, "Nd7", "Developing the knight.")
    add_san_move(v3_n, v3_b, "Ra5", "White has a clear advantage.", nags=[14])

    n6, _ = add_san_move(n6_rf1, b6, "Qd6", "Queen retreats.")
    n6, _ = add_san_move(n6, b6, "Rxf8+", "Exchanging rooks.")
    n6, _ = add_san_move(n6, b6, "Rxf8", "Recapture.")
    n6, _ = add_san_move(n6, b6, "Kg2", "Consolidating the king.")
    n6, _ = add_san_move(n6, b6, "Qb4", "Black attempts counterplay.")
    n6, _ = add_san_move(n6, b6, "Qd3", "Defending e4 and eyeing the kingside.")
    n6, _ = add_san_move(n6, b6, "Kh8", "King steps aside.")
    n6, _ = add_san_move(n6, b6, "Ra7", "Infiltrating the 7th rank with decisive advantage.")
    n6, _ = add_san_move(n6, b6, "Qb2+", "Counter-check.")
    n6, _ = add_san_move(n6, b6, "Kh3", "King steps to h3.")
    n6, _ = add_san_move(n6, b6, "Qb6", "Queen retreats.")
    n6, _ = add_san_move(n6, b6, "Ra8", "Pins the knight.")
    n6, _ = add_san_move(n6, b6, "Rd8", "Rook defends.")

    # Move 10 blunder sideline: 10...Qxe3?
    n6_qc4, _ = add_san_move(n6, b6, "Qc4", "Dominating queen centralization.")
    v10_sub_b = b6.copy()
    v10_sub_n, _ = add_san_move(n6_qc4, v10_sub_b, "Qxe3", "Greedy pawn grab loses instantly.", nags=[4])
    add_san_move(v10_sub_n, v10_sub_b, "Qb4", "White wins (1-0).", nags=[18])

    n6, _ = add_san_move(n6_qc4, b6, "Nd7", "Knight develops.")

    # Move 11 blunder sideline: 11...Qxc6?? 12.Rxd8+
    n6_qc6, _ = add_san_move(n6, b6, "Qc6", "Dominating penetration!", nags=[1])
    v11_sub_b = b6.copy()
    v11_sub_n, _ = add_san_move(n6_qc6, v11_sub_b, "Qxc6", "Greedy queen trade loses to back-rank mate.", nags=[4])
    add_san_move(v11_sub_n, v11_sub_b, "Rxd8+", "White checkmates (1-0).", nags=[18])

    n6, _ = add_san_move(n6_qc6, b6, "Rxa8", "Black trades rooks.")
    n6, _ = add_san_move(n6, b6, "Qxa8+", "Check!")
    n6, _ = add_san_move(n6, b6, "Nb8", "Knight blocks.")
    n6, _ = add_san_move(n6, b6, "Qd5", "Queen centralizes.")
    n6, _ = add_san_move(n6, b6, "Qc7", "Queen defends.")
    n6, _ = add_san_move(n6, b6, "Bf5", "Dominating dark squares!", nags=[1])
    n6, _ = add_san_move(n6, b6, "Nc6", "Knight moves.")

    # Move 15 sideline: 15...Qb7
    n6_qc4_2, _ = add_san_move(n6, b6, "Qc4", "Pinning the knight!", nags=[1])
    v15_sub_b = b6.copy()
    v15_sub_n, _ = add_san_move(n6_qc4_2, v15_sub_b, "Qb7", "Better defense.")
    v15_sub_n, _ = add_san_move(v15_sub_n, v15_sub_b, "Qe6", "Infiltrating.")
    v15_sub_n, _ = add_san_move(v15_sub_n, v15_sub_b, "Ne7", "Knight defends.")
    add_san_move(v15_sub_n, v15_sub_b, "Qxe5", "White is clearly better.", nags=[14])

    n6, _ = add_san_move(n6_qc4_2, b6, "Qd6", "Queen moves.", nags=[2])
    n6, _ = add_san_move(n6, b6, "Qf7", "Infiltrating with decisive threat!", nags=[1])
    n6, _ = add_san_move(n6, b6, "Qd8", "Queen retreats.")
    n6, _ = add_san_move(n6, b6, "Qg6", "Black resigned due to unstoppable mate (1-0).", nags=[18])
    games.append(g6)

    # ----------------------------------------------------
    # Ex 8-7: A.Rubinstein – F.Sämisch, Marienbad 1925 (Part 1)
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Book Exercise 07",
            "Site": "Marienbad",
            "Date": "1925.??.??",
            "Round": "8.15",
            "White": "A.Rubinstein",
            "Black": "F.Sämisch",
            "Result": "1-0",
            "FEN": "r2b1rk1/2pn3p/1p1pq3/5pp1/1PP5/4NPP1/2Q1PB1P/2RR2K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="r2b1rk1/2pn3p/1p1pq3/5pp1/1PP5/4NPP1/2Q1PB1P/2RR2K1 w - - 0 1",
        comment=(
            "EXERCISE 8-7 (2 points)\n\n"
            "White to move. Restrain Black's queenside and secure the dominant d5-outpost!"
        ),
        csl=["Gb5", "Gd5"],
        cal=["b4b5", "e3d5"]
    )
    b7 = g7.board()
    n7 = g7

    # Root Sidelines: 1.Nd5 or 1.Rd5
    v_nd5_b = b7.copy()
    v_nd5_n, _ = add_san_move(n7, v_nd5_b, "Nd5", "Premature jump allows pawns to drive it away (1 point).")
    add_san_move(v_nd5_n, v_nd5_b, "c6", "Black repels the knight.")

    v_rd5_b = b7.copy()
    v_rd5_n, _ = add_san_move(n7, v_rd5_b, "Rd5", "Rook centralization only gets 1 point.")
    add_san_move(v_rd5_n, v_rd5_b, "f4", "Black achieves equality (1/2-1/2).", nags=[10])

    n7, _ = add_san_move(n7, b7, "b5", "Fixing Black's queenside pawns and securing d5! (2 points).", csl=["Gb5", "Gd5"], cal=["b4b5"], nags=[3])
    n7, _ = add_san_move(n7, b7, "Ne5", "Black centralizes the knight.")
    n7, _ = add_san_move(n7, b7, "Nd5", "White plants a knight firmly on d5 with positional dominance.", csl=["Gd5"], cal=["e3d5"], nags=[14])
    n7, _ = add_san_move(n7, b7, "h6", "Guarding g5.")
    n7, _ = add_san_move(n7, b7, "Ra1", "Controlling the open a-file.", cal=["c1a1"], nags=[1])
    n7, _ = add_san_move(n7, b7, "Rxa1", "Exchanging rooks.")
    n7, _ = add_san_move(n7, b7, "Rxa1", "Recapture.")
    n7, _ = add_san_move(n7, b7, "g4", "Black pushes pawns.", nags=[2])
    n7, _ = add_san_move(n7, b7, "f4", "Solidifying central superiority! (1-0).", nags=[18])
    n7, _ = add_san_move(n7, b7, "Ng6", "Knight retreats.")
    n7, _ = add_san_move(n7, b7, "Ra7", "Infiltrating the 7th rank.")
    n7, _ = add_san_move(n7, b7, "Rf7", "Rook defends.")
    n7, _ = add_san_move(n7, b7, "Bd4", "Bishop dominates the long diagonal.")
    n7, _ = add_san_move(n7, b7, "Kh7", "King moves.")
    n7, _ = add_san_move(n7, b7, "Ra8", "Dominating the 8th rank.")
    n7, _ = add_san_move(n7, b7, "Rd7", "Rook retreats.")
    n7, _ = add_san_move(n7, b7, "Bb2", "Bishop repositions.")
    n7, _ = add_san_move(n7, b7, "h5", "Pawn advance.")
    n7, _ = add_san_move(n7, b7, "Qc3", "Batteries on the diagonal.")
    n7, _ = add_san_move(n7, b7, "Qf7", "Black defends. Position reaches Exercise 8-8.")
    games.append(g7)

    # ----------------------------------------------------
    # Ex 8-8: A.Rubinstein – F.Sämisch, Marienbad 1925 (Part 2)
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Book Exercise 08",
            "Site": "Marienbad",
            "Date": "1925.??.??",
            "Round": "8.16",
            "White": "A.Rubinstein",
            "Black": "F.Sämisch",
            "Result": "1-0",
            "FEN": "R2b4/2pr1q1k/1p1p2n1/1P1N1p1p/2P2Pp1/2Q3P1/1B2P2P/6K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Book Exercises",
            "Difficulty": "★★★",
            "Points": "3"
        },
        fen="R2b4/2pr1q1k/1p1p2n1/1P1N1p1p/2P2Pp1/2Q3P1/1B2P2P/6K1 w - - 0 1",
        comment=(
            "EXERCISE 8-8 (3 points)\n\n"
            "White to move. Strike with tactical precision exploiting the d5-outpost!"
        ),
        csl=["Ge3", "Gf5"],
        cal=["d5e3", "e3f5"]
    )
    b8 = g8.board()
    n8 = g8

    # Root Sidelines: 1.Qd3 or 1.Qd4 (2 points)
    v_qd3_b = b8.copy()
    add_san_move(n8, v_qd3_b, "Qd3", "Centralizing queen intending e2-e4 earns 2 points.")
    v_qd4_b = b8.copy()
    add_san_move(n8, v_qd4_b, "Qd4", "Centralizing queen intending e2-e4 earns 2 points.")

    n8, _ = add_san_move(n8, b8, "Ne3", "Targeting the weak f5-pawn! (3 points).", csl=["Ge3", "Gf5"], cal=["d5e3"], nags=[3])
    n8, _ = add_san_move(n8, b8, "Qf8", "Queen defends.")
    n8, _ = add_san_move(n8, b8, "Nxf5", "Winning the pawn with a crushing attack!", nags=[1])

    # Move 2 sideline: 2...Qxf5 3.Rxd8! Rxd8 4.Qg7#
    v2_b8 = b8.copy()
    v2_n8, _ = add_san_move(n8, v2_b8, "Qxf5", "Recapturing the knight.")
    v2_n8, _ = add_san_move(v2_n8, v2_b8, "Rxd8", "Deflection sacrifice!", nags=[1])
    v2_n8, _ = add_san_move(v2_n8, v2_b8, "Rxd8", "Rook recaptures.")
    add_san_move(v2_n8, v2_b8, "Qg7#", "Checkmate on g7!", nags=[1])

    n8, _ = add_san_move(n8, b8, "d5", "Black opens the center in desperation.")
    n8, _ = add_san_move(n8, b8, "cxd5", "Pawn takes back.")
    n8, _ = add_san_move(n8, b8, "Qxf5", "Queen takes knight.")
    n8, _ = add_san_move(n8, b8, "Rxd8", "Deflection sacrifice!", nags=[1])
    n8, _ = add_san_move(n8, b8, "Re7", "Rook steps aside.")
    n8, _ = add_san_move(n8, b8, "Re8", "Infiltrating decisively!", nags=[1])
    n8, _ = add_san_move(n8, b8, "Rd7", "Rook defends.")
    n8, _ = add_san_move(n8, b8, "e4", "Pawn advance opens the center.")
    n8, _ = add_san_move(n8, b8, "Qf7", "Queen moves.")
    n8, _ = add_san_move(n8, b8, "Rh8+", "Rook sacrifice dragging knight away!", nags=[1])
    n8, _ = add_san_move(n8, b8, "Nxh8", "Knight takes rook.")
    n8, _ = add_san_move(n8, b8, "Qxh8+", "Queen check!", nags=[1])
    n8, _ = add_san_move(n8, b8, "Kg6", "King moves.")
    n8, _ = add_san_move(n8, b8, "f5+", "Pawn check!", nags=[1])
    n8, _ = add_san_move(n8, b8, "Kg5", "King forced forward.")
    add_san_move(n8, b8, "Bc1#", "Checkmate with the bishop! (1-0).", nags=[1])
    games.append(g8)

    # ----------------------------------------------------
    # Ex 8-9: R.Fischer – J.Bolbochan, Stockholm 1962
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Book Exercise 09",
            "Site": "Stockholm Interzonal",
            "Date": "1962.??.??",
            "Round": "8.17",
            "White": "R.Fischer",
            "Black": "J.Bolbochan",
            "Result": "1-0",
            "FEN": "2rq1rk1/4bppp/pn1p4/1p2p1P1/4P2P/2N1BP1R/PPPQ4/1K1R4 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="2rq1rk1/4bppp/pn1p4/1p2p1P1/4P2P/2N1BP1R/PPPQ4/1K1R4 w - - 0 1",
        comment=(
            "EXERCISE 8-9 (1 point)\n\n"
            "White to move. Eliminate Black's knight to establish total central dominance on d5!"
        ),
        csl=["Gb6", "Gd5"],
        cal=["e3b6", "c3d5"]
    )
    b9 = g9.board()
    n9 = g9
    n9, _ = add_san_move(n9, b9, "Bxb6", "Eliminating the defender of d5! (1 point).", csl=["Gb6"], cal=["e3b6"], nags=[1])
    n9, _ = add_san_move(n9, b9, "Qxb6", "Queen recaptures.")
    n9, _ = add_san_move(n9, b9, "Nd5", "The knight lands on d5 with overwhelming authority.", csl=["Gd5"], cal=["c3d5"], nags=[14])
    n9, _ = add_san_move(n9, b9, "Qd8", "Queen retreats.")

    # Move 3 blunder sideline: 3.Nxe7+?
    v3_b9 = b9.copy()
    v3_n9, _ = add_san_move(n9, v3_b9, "Nxe7+", "Premature trade throws away the advantage.", nags=[2])
    v3_n9, _ = add_san_move(v3_n9, v3_b9, "Qxe7", "Recapture.")
    v3_n9, _ = add_san_move(v3_n9, v3_b9, "Qxd6", "Greedy capture loses to tactics.", nags=[4])
    add_san_move(v3_n9, v3_b9, "Rcd8", "Black wins White's queen (0-1).", nags=[15])

    n9, _ = add_san_move(n9, b9, "f4", "White rolls forward on the kingside with decisive advantage.", nags=[14])
    n9, _ = add_san_move(n9, b9, "exf4", "Pawn trade.")
    n9, _ = add_san_move(n9, b9, "Qxf4", "Recapture.")
    n9, _ = add_san_move(n9, b9, "Qd7", "Queen steps aside.")

    # Move 5 sideline: 5.Nf6+?!
    v5_b9 = b9.copy()
    v5_n9, _ = add_san_move(n9, v5_b9, "Nf6+", "Premature jump is less clear.", nags=[6])
    v5_n9, _ = add_san_move(v5_n9, v5_b9, "gxf6", "Black takes.")
    v5_n9, _ = add_san_move(v5_n9, v5_b9, "gxf6", "White takes back.")
    add_san_move(v5_n9, v5_b9, "Kh8", "Less clear position.", nags=[14])

    n9, _ = add_san_move(n9, b9, "Qf5", "Dominating queen centralization! (1-0).", csl=["Gf5"], nags=[14])
    games.append(g9)

    # ----------------------------------------------------
    # Ex 8-10: R.Fischer – R.Steinmeyer, New York 1963
    # ----------------------------------------------------
    g10 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Book Exercise 10",
            "Site": "USA Ch, New York",
            "Date": "1963.??.??",
            "Round": "8.18",
            "White": "R.Fischer",
            "Black": "R.Steinmeyer",
            "Result": "1-0",
            "FEN": "2kr1b1r/pp3pp1/2p1pn1p/8/2PPnq1P/2B2NN1/PPQ2PP1/1K1R3R w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="2kr1b1r/pp3pp1/2p1pn1p/8/2PPnq1P/2B2NN1/PPQ2PP1/1K1R3R w - - 0 1",
        comment=(
            "EXERCISE 8-10 (2 points)\n\n"
            "White to move. Seize the e5-square and trap Black's overextended queen!"
        ),
        csl=["Ge5", "Gf1"],
        cal=["f3e5", "d1f1"]
    )
    b10 = g10.board()
    n10 = g10

    # Root Sidelines: 1.Ba5 or 1.Nxe4 (1 point)
    v_ba5_b = b10.copy()
    add_san_move(n10, v_ba5_b, "Ba5", "Developing the bishop only earns 1 point.")
    v_nxe4_b = b10.copy()
    add_san_move(n10, v_nxe4_b, "Nxe4", "Trading knights only earns 1 point.")

    n10, _ = add_san_move(n10, b10, "Ne5", "Centralizing the knight on e5! (2 points). Threatens Nxf7.", csl=["Ge5"], cal=["f3e5"], nags=[3])

    # Move 1 sideline: 1...Nxg3
    v1_b10 = b10.copy()
    v1_n10, _ = add_san_move(n10, v1_b10, "Nxg3", "Greedy capture.")
    v1_n10, _ = add_san_move(v1_n10, v1_b10, "fxg3", "White takes back.")
    v1_n10, _ = add_san_move(v1_n10, v1_b10, "Qxg3", "Black takes the pawn.")
    v1_n10, _ = add_san_move(v1_n10, v1_b10, "Rd3", "Rook lifts.")
    v1_n10, _ = add_san_move(v1_n10, v1_b10, "Qf4", "Queen flees.")
    v1_n10, _ = add_san_move(v1_n10, v1_b10, "Rf3", "Attacking the queen.")
    v1_n10, _ = add_san_move(v1_n10, v1_b10, "Qe4", "Queen steps aside.")
    add_san_move(v1_n10, v1_b10, "Nxf7", "White wins (1-0).", nags=[18])

    # Move 1 sideline: 1...Nxc3+
    v1c_b10 = b10.copy()
    v1c_n10, _ = add_san_move(n10, v1c_b10, "Nxc3+", "Check.")
    v1c_n10, _ = add_san_move(v1c_n10, v1c_b10, "bxc3", "Recapturing.")
    v1c_sub_b = v1c_b10.copy()
    v1c_sub_n, _ = add_san_move(v1c_n10, v1c_sub_b, "Ng4", "Knight jump.")
    v1c_sub_n, _ = add_san_move(v1c_sub_n, v1c_sub_b, "Nh5", "White attacks.")
    v1c_sub_n, _ = add_san_move(v1c_sub_n, v1c_sub_b, "Qf5", "Queen steps aside.")
    v1c_sub_n, _ = add_san_move(v1c_sub_n, v1c_sub_b, "Qxf5", "Trades.")
    v1c_sub_n, _ = add_san_move(v1c_sub_n, v1c_sub_b, "exf5", "Recapture.")
    add_san_move(v1c_sub_n, v1c_sub_b, "Nxf7", "White wins the exchange.", nags=[14])

    v1c_n10, _ = add_san_move(v1c_n10, v1c_b10, "Rg8", "Rook moves.")
    add_san_move(v1c_n10, v1c_b10, "Nxf7", "White has a clear advantage.", nags=[14])

    n10, _ = add_san_move(n10, b10, "Nxf2", "Black tries counterplay.", nags=[6])
    n10, _ = add_san_move(n10, b10, "Rdf1", "Decisive pin! Black resigned (1-0).", csl=["Gf1"], nags=[18])

    # Sibling resignation refutation
    v_res_b10 = b10.copy()
    v_res_n10, _ = add_san_move(n10, v_res_b10, "Qxg3", "Desperation queen capture.")
    v_res_n10, _ = add_san_move(v_res_n10, v_res_b10, "Rxf2", "Recapture with deadly threats!")
    v_res_n10, _ = add_san_move(v_res_n10, v_res_b10, "Qe3", "Queen flees.")
    v_res_n10, _ = add_san_move(v_res_n10, v_res_b10, "Re2", "Chasing the queen.")
    v_res_n10, _ = add_san_move(v_res_n10, v_res_b10, "Qf4", "Queen steps aside.")
    add_san_move(v_res_n10, v_res_b10, "Nxf7", "White wins a full piece with a completely winning position (1-0).", nags=[18])

    games.append(g10)

    # ----------------------------------------------------
    # Ex 8-11: R.Fischer – S.Gligoric, Havana 1966
    # ----------------------------------------------------
    g11 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Book Exercise 11",
            "Site": "Havana Olympiad",
            "Date": "1966.??.??",
            "Round": "8.19",
            "White": "R.Fischer",
            "Black": "S.Gligoric",
            "Result": "1-0",
            "FEN": "3r3r/kpp3pp/p1pqbpn1/2N5/Q2PP3/5NPP/PP4P1/2R2RK1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="3r3r/kpp3pp/p1pqbpn1/2N5/Q2PP3/5NPP/PP4P1/2R2RK1 w - - 0 1",
        comment=(
            "EXERCISE 8-11 (2 points)\n\n"
            "White to move. Find the crushing knight sacrifice on the flank to blow open the enemy king!"
        ),
        csl=["Ga6", "Ge5"],
        cal=["c5a6", "e4e5"]
    )
    b11 = g11.board()
    n11 = g11
    n11, _ = add_san_move(n11, b11, "Nxa6", "Crushing sacrifice demolishing Black's king defense! (2 points).", csl=["Ga6"], cal=["c5a6"], nags=[3])

    # Move 1 sideline: 1...bxa6
    v1_b11 = b11.copy()
    v1_n11, _ = add_san_move(n11, v1_b11, "bxa6", "Accepting the sacrifice loses quickly.")
    v1_n11, _ = add_san_move(v1_n11, v1_b11, "Rxc6", "White takes the pawn with crushing attack.")
    v1_n11, _ = add_san_move(v1_n11, v1_b11, "Qd7", "Queen steps aside.")
    v1_n11, _ = add_san_move(v1_n11, v1_b11, "Rxa6+", "Check!")
    v1_n11, _ = add_san_move(v1_n11, v1_b11, "Kb7", "King moves.")
    v1_n11, _ = add_san_move(v1_n11, v1_b11, "Ra7+", "Check!")
    v1_n11, _ = add_san_move(v1_n11, v1_b11, "Kb8", "King moves.")
    v1_n11, _ = add_san_move(v1_n11, v1_b11, "Ra8+", "Check!")
    v1_n11, _ = add_san_move(v1_n11, v1_b11, "Kb7", "King moves.")
    add_san_move(v1_n11, v1_b11, "Qa6#", "Checkmate on a6!", nags=[1])

    n11, _ = add_san_move(n11, b11, "Bxh3", "Desperation counter-attack.")
    n11, _ = add_san_move(n11, b11, "e5", "Central pawn push opening the board!", csl=["Ge5"], cal=["e4e5"], nags=[1])

    # Move 2 sideline: 2...fxe5
    v2_b11 = b11.copy()
    v2_n11, _ = add_san_move(n11, v2_b11, "fxe5", "Recapturing with the f-pawn.")
    v2_n11, _ = add_san_move(v2_n11, v2_b11, "Nc5+", "Discovered check!")
    v2_n11, _ = add_san_move(v2_n11, v2_b11, "Kb8", "King moves.")
    add_san_move(v2_n11, v2_b11, "Rc3", "Intending Ra3 with unstoppable mate (1-0).", nags=[18])

    n11, _ = add_san_move(n11, b11, "Nxe5", "Knight takes.")
    n11, _ = add_san_move(n11, b11, "dxe5", "Pawn takes back.")
    n11, _ = add_san_move(n11, b11, "fxe5", "Black recaptures.")
    n11, _ = add_san_move(n11, b11, "Nc5+", "Discovered check!", nags=[1])
    n11, _ = add_san_move(n11, b11, "Kb8", "King steps to the corner.")
    n11, _ = add_san_move(n11, b11, "gxh3", "Capturing the bishop.")
    n11, _ = add_san_move(n11, b11, "e4", "Black pushes.")
    n11, _ = add_san_move(n11, b11, "Nxe4", "Knight takes central passed pawn.")
    n11, _ = add_san_move(n11, b11, "Qe7", "Queen steps aside.")
    n11, _ = add_san_move(n11, b11, "Rc3", "Rook lift with overwhelming attack.")
    n11, _ = add_san_move(n11, b11, "b5", "Pawn thrust.")
    n11, _ = add_san_move(n11, b11, "Qc2", "Total dominance (1-0).", nags=[18])
    games.append(g11)

    # ----------------------------------------------------
    # Ex 8-12: R.Fischer – E.Geller, Monte Carlo 1967
    # ----------------------------------------------------
    g12 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Book Exercise 12",
            "Site": "Monte Carlo",
            "Date": "1967.??.??",
            "Round": "8.20",
            "White": "R.Fischer",
            "Black": "E.Geller",
            "Result": "0-1",
            "FEN": "r3k3/1b4pp/p3B3/2b1p1B1/2p5/3q4/P5PP/4QR1K b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Book Exercises",
            "Difficulty": "★★★",
            "Points": "3"
        },
        fen="r3k3/1b4pp/p3B3/2b1p1B1/2p5/3q4/P5PP/4QR1K b - - 0 1",
        comment=(
            "EXERCISE 8-12 (3 points)\n\n"
            "Black to move. Find the superb bishop centralization that shuts down White's attack!"
        ),
        csl=["Ge4", "Gb8"],
        cal=["c5e4", "a8b8"]
    )
    b12 = g12.board()
    n12 = g12

    # Root Sideline 1: 1...h6
    v_h6_b = b12.copy()
    v_h6_n, _ = add_san_move(n12, v_h6_b, "h6", "Weak flank move only gets 2 points.")
    v_h6_n, _ = add_san_move(v_h6_n, v_h6_b, "Bxc4", "White sacrifices.")
    v_h6_n, _ = add_san_move(v_h6_n, v_h6_b, "Qxc4", "Black captures.")
    v_h6_n, _ = add_san_move(v_h6_n, v_h6_b, "Qxe5+", "Check!")
    v_h6_n, _ = add_san_move(v_h6_n, v_h6_b, "Kd7", "King moves.")
    v_h6_n, _ = add_san_move(v_h6_n, v_h6_b, "Qxg7+", "Check!")
    v_h6_n, _ = add_san_move(v_h6_n, v_h6_b, "Kc8", "King moves.")
    v_h6_n, _ = add_san_move(v_h6_n, v_h6_b, "Rc1", "Pinning.")
    v_h6_n, _ = add_san_move(v_h6_n, v_h6_b, "Bxg2+", "Desperado check.")
    v_h6_n, _ = add_san_move(v_h6_n, v_h6_b, "Kxg2", "King recaptures.")
    v_h6_n, _ = add_san_move(v_h6_n, v_h6_b, "Qg4+", "Counter-check.")
    v_h6_n, _ = add_san_move(v_h6_n, v_h6_b, "Kf1", "King moves.")
    v_h6_n, _ = add_san_move(v_h6_n, v_h6_b, "Qg1+", "Check.")
    add_san_move(v_h6_n, v_h6_b, "Ke2", "Unclear double-edged position.", nags=[13])

    # Root Sideline 2: 1...e4
    v_e4_b = b12.copy()
    v_e4_n, _ = add_san_move(n12, v_e4_b, "e4", "Advancing the pawn allows counterplay.")
    v_e4_n, _ = add_san_move(v_e4_n, v_e4_b, "Qa1", "Queen infiltrates.")
    v_e4_n, _ = add_san_move(v_e4_n, v_e4_b, "Bd4", "Bishop blocks.")
    add_san_move(v_e4_n, v_e4_b, "Qc1", "White gets strong counterplay.")

    # Root Sideline 3: 1...Qe4 (1 point)
    v_qe4_b = b12.copy()
    add_san_move(n12, v_qe4_b, "Qe4", "Centralizing the queen only earns 1 point.")

    n12, _ = add_san_move(n12, b12, "Be4", "Magnificent centralizing bishop move dominating the board! (3 points).", csl=["Ge4"], cal=["c5e4"], nags=[3])

    # Move 2 sideline: 2.Bf5
    v2_b12 = b12.copy()
    v2_n12, _ = add_san_move(n12, v2_b12, "Bf5", "Counter-attack on the bishop.")
    v2_n12, _ = add_san_move(v2_n12, v2_b12, "Bxf5", "Recapture.")
    v2_n12, _ = add_san_move(v2_n12, v2_b12, "Qxe5+", "Check.")
    v2_n12, _ = add_san_move(v2_n12, v2_b12, "Kd7", "King moves.")
    v2_sub_b = v2_b12.copy()
    v2_sub_n, _ = add_san_move(v2_n12, v2_sub_b, "Qxg7+", "Check.")
    v2_sub_n, _ = add_san_move(v2_sub_n, v2_sub_b, "Kc6", "King marches.")
    v2_sub_n, _ = add_san_move(v2_sub_n, v2_sub_b, "Qf6+", "Check.")
    v2_sub_n, _ = add_san_move(v2_sub_n, v2_sub_b, "Bd6", "Bishop blocks.")
    v2_sub_n, _ = add_san_move(v2_sub_n, v2_sub_b, "Qxf5", "Queen takes.")
    v2_sub_n, _ = add_san_move(v2_sub_n, v2_sub_b, "Qxf5", "Queen trades.")
    v2_sub_n, _ = add_san_move(v2_sub_n, v2_sub_b, "Rxf5", "Recapture.")
    add_san_move(v2_sub_n, v2_sub_b, "Rab8", "Black has a completely winning position (0-1).", nags=[15])

    v2_n12, _ = add_san_move(v2_n12, v2_b12, "Qxf5+", "Queen trade.")
    v2_n12, _ = add_san_move(v2_n12, v2_b12, "Qxf5", "Recapture.")
    v2_n12, _ = add_san_move(v2_n12, v2_b12, "Rxf5", "Rook recaptures.")
    add_san_move(v2_n12, v2_b12, "Kc6", "Black wins the endgame (0-1).", nags=[15])

    n12, _ = add_san_move(n12, b12, "Bg4", "White defends.")
    n12, _ = add_san_move(n12, b12, "Rb8", "Contesting the open b-file.")

    # Move 3 sideline: 3.Be2
    v3_b12 = b12.copy()
    v3_n12, _ = add_san_move(n12, v3_b12, "Be2", "Retreating the bishop.")
    v3_n12, _ = add_san_move(v3_n12, v3_b12, "Bxg2+", "Desperado sacrifice!", nags=[1])
    v3_n12, _ = add_san_move(v3_n12, v3_b12, "Kxg2", "Recapture.")
    add_san_move(v3_n12, v3_b12, "Rb2", "Decisive pin wins the queen (0-1).", nags=[15])

    n12, _ = add_san_move(n12, b12, "Bd1", "Threatening Ba4+.")
    n12, _ = add_san_move(n12, b12, "Kd7", "King moves to safety.")
    n12, _ = add_san_move(n12, b12, "Rf7+", "Check.")
    n12, _ = add_san_move(n12, b12, "Ke6", "White resigned (0-1).", nags=[18])

    # Sibling resignation refutation 1: 5.Rxg7
    v_res1_b = b12.copy()
    v_res1_n, _ = add_san_move(n12, v_res1_b, "Rxg7", "If White takes the pawn...")
    v_res1_n, _ = add_san_move(v_res1_n, v_res1_b, "Bxg2+", "Sacrifice on g2!")
    v_res1_n, _ = add_san_move(v_res1_n, v_res1_b, "Kxg2", "Recapture.")
    v_res1_n, _ = add_san_move(v_res1_n, v_res1_b, "Rb2+", "Pinning rook check!")
    v_res1_n, _ = add_san_move(v_res1_n, v_res1_b, "Kh1", "King to corner.")
    add_san_move(v_res1_n, v_res1_b, "Qd5+", "Black wins White's queen (0-1).", nags=[15])

    # Sibling resignation refutation 2: 5.Rf1
    v_res2_b = b12.copy()
    v_res2_n, _ = add_san_move(n12, v_res2_b, "Rf1", "If White retreats the rook...")
    v_res2_n, _ = add_san_move(v_res2_n, v_res2_b, "Rb2", "Infiltrating with the rook.")
    v_res2_n, _ = add_san_move(v_res2_n, v_res2_b, "Bg4+", "Counter-check.")
    v_res2_n, _ = add_san_move(v_res2_n, v_res2_b, "Kd5", "King invades.")
    v_res2_n, _ = add_san_move(v_res2_n, v_res2_b, "Bf3", "Bishop blocks.")
    v_res2_n, _ = add_san_move(v_res2_n, v_res2_b, "Bxf3", "Trades.")
    v_res2_n, _ = add_san_move(v_res2_n, v_res2_b, "gxf3", "Recapture.")
    add_san_move(v_res2_n, v_res2_b, "Rxa2", "Completely winning endgame for Black (0-1).", nags=[15])

    games.append(g12)

    return games


def get_all_ch08_games():
    theory_games = build_ch08_theory()
    book_games = build_ch08_book_exercises()
    lichess_json = os.path.join(os.path.dirname(__file__), "..", "chapters", "Chapter08_Centralizing_the_pieces", "lichess_exercises.json")
    lichess_games = process_lichess_exercises(lichess_json, 8, "Centralizing the Pieces")
    return theory_games, book_games, lichess_games


def main():
    print("Building Chapter 08 PGN Database...")
    theory = build_ch08_theory()
    print(f"Built {len(theory)} Theory games.")
    book = build_ch08_book_exercises()
    print(f"Built {len(book)} Book Exercise games.")
    lichess_json = os.path.join(os.path.dirname(__file__), "..", "chapters", "Chapter08_Centralizing_the_pieces", "lichess_exercises.json")
    lichess = process_lichess_exercises(lichess_json, 8, "Centralizing the Pieces")
    print(f"Built {len(lichess)} Lichess Exercise games.")

    all_games = theory + book + lichess
    print(f"Total Chapter 08 games: {len(all_games)}")

    # 1. Output to chapter folder
    ch_pgn = os.path.join(os.path.dirname(__file__), "..", "chapters", "Chapter08_Centralizing_the_pieces", "Chapter08_Centralizing_the_pieces.pgn")
    save_pgn_file(all_games, ch_pgn)

    # 2. Output to PGN Database folder
    db_pgn = os.path.join(os.path.dirname(__file__), "..", "PGN Database", "Chapter08_Centralizing_the_pieces.pgn")
    save_pgn_file(all_games, db_pgn)

    # 3. Output modular sub-databases
    modules_dir = os.path.join(os.path.dirname(__file__), "..", "PGN Database", "modules")
    save_pgn_file(theory, os.path.join(modules_dir, "Chapter08_Theory.pgn"))
    save_pgn_file(book, os.path.join(modules_dir, "Chapter08_Book_Exercises.pgn"))
    save_pgn_file(lichess, os.path.join(modules_dir, "Chapter08_Lichess_Exercises.pgn"))

    print("All Chapter 08 PGN files created and verified successfully!")


if __name__ == "__main__":
    main()
