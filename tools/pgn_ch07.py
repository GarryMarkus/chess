"""
Chapter 7: The Discovered Attack - Complete PGN Generator
Theory (7-1 to 7-10), Book Exercises (ex7-1 to ex7-12), and Lichess Exercises (24)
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


def build_ch07_theory():
    games = []

    # ----------------------------------------------------
    # Diag 7-1: Example 1 (French Defence Trap)
    # Starts from Move 1 per Author Starting Point Rule
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Chapter 07: The Discovered Attack - Definition",
            "Site": "Opening Analysis",
            "Date": "2008.??.??",
            "Round": "7.01",
            "White": "Analysis",
            "Black": "Example 1",
            "Result": "0-1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "7",
            "Section": "Theory",
            "Topic": "The discovered attack"
        },
        comment=(
            "CHAPTER 07: THE DISCOVERED ATTACK\n\n"
            "THEORY CONCEPT: THE DISCOVERED ATTACK\n\n"
            "If, by moving away, a piece opens up a line of attack (file, rank or diagonal) "
            "for a friendly piece lying behind it, this is called a discovered attack.\n\n"
            "The discovered attack is extraordinarily dangerous because the moving piece and "
            "the unmasked piece can create two distinct, independent threats at the same time."
        )
    )
    b1 = g1.board()
    n1 = g1
    n1, _ = add_san_move(n1, b1, "e4")
    n1, _ = add_san_move(n1, b1, "e6")
    n1, _ = add_san_move(n1, b1, "d4")
    n1, _ = add_san_move(n1, b1, "d5")
    n1, _ = add_san_move(n1, b1, "e5")
    n1, _ = add_san_move(n1, b1, "c5")
    n1, _ = add_san_move(n1, b1, "c3")
    n1, _ = add_san_move(n1, b1, "Nc6")
    n1, _ = add_san_move(n1, b1, "Bb5", "This bishop move is slightly inaccurate.", nags=[6])
    n1, _ = add_san_move(n1, b1, "Bd7", "Black develops and unpins the knight.")
    n1, _ = add_san_move(n1, b1, "Nf3", "White falls into a discovered attack trap.", nags=[2])
    n1, _ = add_san_move(
        n1, b1, "Nxe5",
        "This typical discovered attack can easily be overlooked. By jumping to e5, the knight unmasks the bishop on d7 against White's bishop on b5, while simultaneously attacking the bishop itself! Black wins a pawn.",
        csl=["Re5", "Rd7"], cal=["d7b5", "e5b5"], nags=[1]
    )

    # Mainline: 7.Bxd7+ Nxd7
    m1_b = b1.copy()
    m1_n, _ = add_san_move(n1, m1_b, "Bxd7+", "White trades bishops.")
    add_san_move(m1_n, m1_b, "Nxd7", "Black remains a healthy pawn ahead with a superior position (0-1).", nags=[15])

    # Variation: 7.Nxe5 Bxb5
    v1_b = b1.copy()
    v1_n, _ = add_san_move(n1, v1_b, "Nxe5", "White recaptures the knight.")
    add_san_move(v1_n, v1_b, "Bxb5", "Black captures the bishop on b5 and remains a pawn ahead (0-1).", nags=[15])

    games.append(g1)

    # ----------------------------------------------------
    # Diag 7-2: Karff – Graf-Stivenson, Moscow 1955
    # Starts from Move 1 per Author Starting Point Rule
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Chapter 07: The Discovered Attack - Line Clearance",
            "Site": "Moscow",
            "Date": "1955.??.??",
            "Round": "7.02",
            "White": "Karff",
            "Black": "Graf-Stivenson",
            "Result": "0-1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "7",
            "Section": "Theory",
            "Topic": "Opening rank for discovered attack"
        },
        comment=(
            "Opening a rank for a discovered attack.\n\n"
            "In this game Black exploits White's loose knight on g5 with a tactical strike along the fifth rank."
        )
    )
    b2 = g2.board()
    n2 = g2
    n2, _ = add_san_move(n2, b2, "d4")
    n2, _ = add_san_move(n2, b2, "d5")
    n2, _ = add_san_move(n2, b2, "c4")
    n2, _ = add_san_move(n2, b2, "e6")
    n2, _ = add_san_move(n2, b2, "Nc3")
    n2, _ = add_san_move(n2, b2, "Nf6")
    n2, _ = add_san_move(n2, b2, "Bg5")
    n2, _ = add_san_move(n2, b2, "c6")
    n2, _ = add_san_move(n2, b2, "Nf3")
    n2, _ = add_san_move(n2, b2, "Nbd7")
    n2, _ = add_san_move(n2, b2, "e3")
    n2, _ = add_san_move(n2, b2, "Qa5")

    # Move 7 sidelines
    v7_b1 = b2.copy()
    add_san_move(n2, v7_b1, "cxd5", "A safer capture for White.")
    v7_b2 = b2.copy()
    add_san_move(n2, v7_b2, "Nd2", "Also a solid alternative.")

    n2, _ = add_san_move(n2, b2, "Qc2", "Careless queen development.", nags=[6])
    n2, _ = add_san_move(n2, b2, "Ne4", "Black immediately targets the pinned c3-knight and g5-bishop.")

    # Move 8 sideline: 8.cxd5 Bb4!
    v8_b = b2.copy()
    v8_n, _ = add_san_move(n2, v8_b, "cxd5", "This central capture was required.")
    add_san_move(v8_n, v8_b, "Bb4", "Black maintains strong pressure.", nags=[15])

    n2, _ = add_san_move(n2, b2, "Bd3", "A fatal blunder.", nags=[4])
    n2, _ = add_san_move(n2, b2, "Nxg5", "Eliminating the bishop.")
    n2, _ = add_san_move(n2, b2, "Nxg5", "Recapturing.")
    n2, _ = add_san_move(
        n2, b2, "dxc4",
        "This discovered attack unmasks the black queen along the fifth rank to strike the knight on g5, while simultaneously attacking the bishop on d3 with the pawn.",
        csl=["Ra5", "Rc4"], cal=["a5g5", "c4d3"], nags=[1]
    )
    n2, _ = add_san_move(n2, b2, "Bxc4", "White recaptures the pawn.")
    n2, _ = add_san_move(n2, b2, "Qxg5", "White has lost a piece and resigned (0-1).", nags=[15])
    games.append(g2)

    # ----------------------------------------------------
    # Diag 7-3: Milner-Barry Gambit (Opening Trap)
    # Starts from Move 1 per Author Starting Point Rule
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Chapter 07: The Discovered Attack - Discovered Check",
            "Site": "Opening Analysis",
            "Date": "2008.??.??",
            "Round": "7.03",
            "White": "Analysis",
            "Black": "Milner-Barry Gambit Trap",
            "Result": "1-0",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "7",
            "Section": "Theory",
            "Topic": "Discovered attack with check"
        },
        comment=(
            "THEORY CONCEPT: DISCOVERED CHECK\n\n"
            "A particularly effective form of this attack is the discovered attack with check. "
            "The piece which moves away frequently wins material on the next move, "
            "because the opponent must first react to the check!"
        )
    )
    b3 = g3.board()
    n3 = g3
    n3, _ = add_san_move(n3, b3, "e4")
    n3, _ = add_san_move(n3, b3, "e6")
    n3, _ = add_san_move(n3, b3, "d4")
    n3, _ = add_san_move(n3, b3, "d5")
    n3, _ = add_san_move(n3, b3, "e5")
    n3, _ = add_san_move(n3, b3, "c5")
    n3, _ = add_san_move(n3, b3, "c3")
    n3, _ = add_san_move(n3, b3, "Nc6")
    n3, _ = add_san_move(n3, b3, "Nf3")
    n3, _ = add_san_move(n3, b3, "Qb6")
    n3, _ = add_san_move(n3, b3, "Bd3")
    n3, _ = add_san_move(n3, b3, "cxd4")
    n3, _ = add_san_move(n3, b3, "cxd4")

    # Move 7 sideline: 7...Bd7 8.O-O
    v7_b = b3.copy()
    v7_n, _ = add_san_move(n3, v7_b, "Bd7", "Black should prepare the threat with this bishop move; castling leads to the Milner-Barry Gambit.")
    add_san_move(v7_n, v7_b, "O-O", "White sacrifices the d4-pawn for rapid development.")

    n3, _ = add_san_move(n3, b3, "Nxd4", "A typical mistake. Black grabs the pawn prematurely.", nags=[4])
    n3, _ = add_san_move(n3, b3, "Nxd4", "White removes the knight.")
    n3, _ = add_san_move(n3, b3, "Qxd4", "Black captures on d4, walking into a fatal discovered check.", nags=[2])
    n3, _ = add_san_move(
        n3, b3, "Bb5+",
        "Discovered check! The bishop attacks e8 with check while unmasking White's queen on d1 against Black's queen on d4. White wins the queen!",
        csl=["Rb5", "Rd1"], cal=["b5e8", "d1d4"], nags=[1]
    )

    # Sibling RAV showing queen capture
    v_win_b = b3.copy()
    v_win_n, _ = add_san_move(n3, v_win_b, "Bd7", "Black blocks the check.")
    v_win_n, _ = add_san_move(v_win_n, v_win_b, "Bxd7+", "White trades.")
    v_win_n, _ = add_san_move(v_win_n, v_win_b, "Kxd7", "King recaptures.")
    add_san_move(v_win_n, v_win_b, "Qxd4", "White captures the queen with a decisive material advantage (1-0).", nags=[18])

    games.append(g3)

    # ----------------------------------------------------
    # Diag 7-4: T.Ghitescu – R.Fischer, Leipzig Olympiad 1960
    # Starts from Move 1 per Author Starting Point Rule
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Chapter 07: The Discovered Attack - Grandmaster Blunder",
            "Site": "Leipzig Olympiad",
            "Date": "1960.??.??",
            "Round": "7.04",
            "White": "T.Ghitescu",
            "Black": "R.Fischer",
            "Result": "0-1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "7",
            "Section": "Theory",
            "Topic": "Discovered attack with check winning queen"
        },
        comment=(
            "Even an experienced master can fall victim to a discovered attack with check."
        )
    )
    b4 = g4.board()
    n4 = g4
    n4, _ = add_san_move(n4, b4, "d4")
    n4, _ = add_san_move(n4, b4, "Nf6")
    n4, _ = add_san_move(n4, b4, "c4")
    n4, _ = add_san_move(n4, b4, "e6")
    n4, _ = add_san_move(n4, b4, "Nc3")
    n4, _ = add_san_move(n4, b4, "Bb4")
    n4, _ = add_san_move(n4, b4, "e3")
    n4, _ = add_san_move(n4, b4, "O-O")
    n4, _ = add_san_move(n4, b4, "Bd3")
    n4, _ = add_san_move(n4, b4, "d5")
    n4, _ = add_san_move(n4, b4, "Nf3")
    n4, _ = add_san_move(n4, b4, "Nc6")
    n4, _ = add_san_move(n4, b4, "O-O")
    n4, _ = add_san_move(n4, b4, "dxc4")
    n4, _ = add_san_move(n4, b4, "Bxc4")
    n4, _ = add_san_move(n4, b4, "Bd6")
    n4, _ = add_san_move(n4, b4, "Bb5")
    n4, _ = add_san_move(n4, b4, "e5")
    n4, _ = add_san_move(n4, b4, "Bxc6")
    n4, _ = add_san_move(n4, b4, "exd4", "A strong intermediate move.", nags=[1])
    n4, _ = add_san_move(n4, b4, "exd4")
    n4, _ = add_san_move(n4, b4, "bxc6")
    n4, _ = add_san_move(n4, b4, "Bg5")
    n4, _ = add_san_move(n4, b4, "Re8")
    n4, _ = add_san_move(n4, b4, "Qd3")
    n4, _ = add_san_move(n4, b4, "c5", "Challenging White's center.", nags=[1])
    n4, _ = add_san_move(n4, b4, "dxc5", "A shocking oversight.", nags=[4])
    n4, _ = add_san_move(
        n4, b4, "Bxh2+",
        "Another typical discovered attack with check. The bishop gives check on h2 while unmasking the black queen on d8 against White's queen on d3. White resigned immediately (0-1).",
        csl=["Rh2", "Rd8"], cal=["h2g1", "d8d3"], nags=[1]
    )

    # Sibling RAV showing queen win
    v_res_b = b4.copy()
    v_res_n, _ = add_san_move(n4, v_res_b, "Nxh2", "If White recaptures the bishop...")
    add_san_move(v_res_n, v_res_b, "Qxd3", "Black takes the queen with a decisive advantage (0-1).", nags=[15])

    games.append(g4)

    # ----------------------------------------------------
    # Diag 7-5: J.Zukertort – J.Blackburne, London 1883
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Chapter 07: The Discovered Attack - Decoy & Queen Win",
            "Site": "London",
            "Date": "1883.??.??",
            "Round": "7.05",
            "White": "J.Zukertort",
            "Black": "J.Blackburne",
            "Result": "1-0",
            "FEN": "5k2/pb2q3/1p6/2pPB3/4Q3/1P2R3/P1r3PP/6K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "7",
            "Section": "Theory",
            "Topic": "Decoy tactics and queen win"
        },
        fen="5k2/pb2q3/1p6/2pPB3/4Q3/1P2R3/P1r3PP/6K1 w - - 0 1",
        comment=(
            "THEORY CONCEPT: DECOY TACTICS & WINNING THE QUEEN\n\n"
            "White finds a stunning discovered attack to crown one of the greatest games in chess history."
        ),
        csl=["Ge5", "Gf8", "Ge4", "Ge7"],
        cal=["e5g7", "e4e7"]
    )
    b5 = g5.board()
    n5 = g5
    n5, _ = add_san_move(n5, b5, "Bg7+", "This discovered attack wins White the queen and the game.", csl=["Rg7", "Re4"], cal=["g7f8", "e4e7"], nags=[1])

    # Mainline: 1...Kg8 2.Qxe7
    m5_b = b5.copy()
    m5_n, _ = add_san_move(n5, m5_b, "Kg8", "Black avoids immediate mate.")
    add_san_move(m5_n, m5_b, "Qxe7", "White captures the queen with an overwhelming advantage. Black resigned (1-0).", nags=[18])

    # Variation: 1...Qxg7 2.Qe8#
    v1_b = b5.copy()
    v1_n, _ = add_san_move(n5, v1_b, "Qxg7", "Taking the bishop falls into instant mate.")
    add_san_move(v1_n, v1_b, "Qe8#", "Checkmate on the back rank!", nags=[1])

    # Variation: 1...Kxg7 2.Qxe7+
    v2_b = b5.copy()
    v2_n, _ = add_san_move(n5, v2_b, "Kxg7", "Taking the bishop allows a simple queen capture with check.")
    add_san_move(v2_n, v2_b, "Qxe7+", "White wins the queen with check.", nags=[18])

    games.append(g5)

    # ----------------------------------------------------
    # Diag 7-6: S.Reshevsky – R.Byrne, USA Ch, Chicago 1973
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Chapter 07: The Discovered Attack - Queen Sacrifice into Discovered Check",
            "Site": "USA Ch, Chicago",
            "Date": "1973.??.??",
            "Round": "7.06",
            "White": "S.Reshevsky",
            "Black": "R.Byrne",
            "Result": "0-1",
            "FEN": "6rk/p5bp/1p1Q4/2p1B3/2P5/1P2R3/q5PK/8 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "7",
            "Section": "Theory",
            "Topic": "Decoy queen sacrifice into discovered check"
        },
        fen="6rk/p5bp/1p1Q4/2p1B3/2P5/1P2R3/q5PK/8 b - - 0 1",
        comment=(
            "Black prepares a devastating discovered attack through a brilliant decoy sacrifice!"
        ),
        csl=["Ga2", "Gg2", "Gg8", "Gd6"],
        cal=["a2g2", "g7e5", "g8g2"]
    )
    b6 = g6.board()
    n6 = g6

    # Sideline: 1...Bxe5?
    v_bad_b = b6.copy()
    v_bad_n, _ = add_san_move(n6, v_bad_b, "Bxe5", "Recapturing immediately on e5 is bad on account of White's counter-check.", nags=[2])
    v_bad_n, _ = add_san_move(v_bad_n, v_bad_b, "Qxe5+", "Counter-check!")
    v_bad_n, _ = add_san_move(v_bad_n, v_bad_b, "Rg7", "Forced.")
    add_san_move(v_bad_n, v_bad_b, "Rg3", "White wins (1-0).", nags=[18])

    n6, _ = add_san_move(n6, b6, "Qxg2+", "Black sacrifices the queen to lure the white king onto g2!", csl=["Rg2"], cal=["a2g2"], nags=[3])
    n6, _ = add_san_move(n6, b6, "Kxg2", "White is forced to capture the queen.")
    n6, _ = add_san_move(
        n6, b6, "Bxe5+",
        "Discovered check! The bishop checks on e5 while unmasking the rook on g8 against White's queen on d6. Black regains the queen with interest! White resigned (0-1).",
        csl=["Re5", "Rg8"], cal=["e5g2", "g8d6"], nags=[1]
    )

    # Sibling resignation refutations
    v_res1_b = b6.copy()
    v_res1_n, _ = add_san_move(n6, v_res1_b, "Kh3", "King steps aside.")
    add_san_move(v_res1_n, v_res1_b, "Bxd6", "Black wins the queen with an easy win (0-1).", nags=[15])

    v_res2_b = b6.copy()
    v_res2_n, _ = add_san_move(n6, v_res2_b, "Rg3", "White blocks with the rook.")
    add_san_move(v_res2_n, v_res2_b, "Bxd6", "Black wins the queen (0-1).", nags=[15])

    games.append(g6)

    # ----------------------------------------------------
    # Diag 7-7: F.Ferraro – T.Navarro, Pan American Ch, Cascavel 1996
    # Starts from Move 1 per Author Starting Point Rule
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Chapter 07: The Discovered Attack - Queen and Rook Fork",
            "Site": "Cascavel",
            "Date": "1996.??.??",
            "Round": "7.07",
            "White": "F.Ferraro",
            "Black": "T.Navarro",
            "Result": "1-0",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "7",
            "Section": "Theory",
            "Topic": "The discovered attack threatens mate and material"
        },
        comment=(
            "THEORY CONCEPT: DISCOVERED ATTACK THREATENS MATE & MATERIAL\n\n"
            "A discovered attack is particularly effective if it is linked to a threat of mate, "
            "or if a very valuable piece is attacked."
        )
    )
    b7 = g7.board()
    n7 = g7
    n7, _ = add_san_move(n7, b7, "e4")
    n7, _ = add_san_move(n7, b7, "c5")
    n7, _ = add_san_move(n7, b7, "Nf3")
    n7, _ = add_san_move(n7, b7, "d6")
    n7, _ = add_san_move(n7, b7, "Bb5+")
    n7, _ = add_san_move(n7, b7, "Bd7")
    n7, _ = add_san_move(n7, b7, "Bxd7+")
    n7, _ = add_san_move(n7, b7, "Qxd7")
    n7, _ = add_san_move(n7, b7, "O-O")
    n7, _ = add_san_move(n7, b7, "Nf6")
    n7, _ = add_san_move(n7, b7, "e5")
    n7, _ = add_san_move(n7, b7, "dxe5")
    n7, _ = add_san_move(n7, b7, "Nxe5")
    n7, _ = add_san_move(n7, b7, "Qc7")
    n7, _ = add_san_move(n7, b7, "d4", "An enterprising central thrust.", nags=[5])
    n7, _ = add_san_move(n7, b7, "cxd4")
    n7, _ = add_san_move(n7, b7, "Bf4")

    # Move 9 sideline: 9...Qb6
    v9_b = b7.copy()
    add_san_move(n7, v9_b, "Qb6", "Better is this theoretical queen move.")

    n7, _ = add_san_move(n7, b7, "e6", "This advance walks into a discovered attack.", nags=[2])
    n7, _ = add_san_move(
        n7, b7, "Ng6",
        "A typical discovered attack. White unmasks the bishop on f4 against the black queen on c7, while the knight simultaneously attacks the rook on h8. Black resigned (1-0).",
        csl=["Rg6", "Rf4"], cal=["f4c7", "g6h8"], nags=[1]
    )

    # Sibling resignation refutation
    v_res_b7 = b7.copy()
    v_res_n7, _ = add_san_move(n7, v_res_b7, "Bd6", "Desperation defense.")
    v_res_n7, _ = add_san_move(v_res_n7, v_res_b7, "Bxd6", "White trades.")
    v_res_n7, _ = add_san_move(v_res_n7, v_res_b7, "Qxd6", "Recapturing.")
    add_san_move(v_res_n7, v_res_b7, "Nxh8", "White wins the exchange and the game (1-0).", nags=[18])

    games.append(g7)

    # ----------------------------------------------------
    # Diag 7-8: Medor – Zunker, 1973
    # Starts from Move 1 per Author Starting Point Rule
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "Chapter 07: The Discovered Attack - Double Threat of Mate and Queen",
            "Site": "Corr.",
            "Date": "1973.??.??",
            "Round": "7.08",
            "White": "Medor",
            "Black": "Zunker",
            "Result": "1-0",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "7",
            "Section": "Theory",
            "Topic": "Discovered attack with mate threat"
        },
        comment=(
            "Discovered attack with double threat of mate and queen capture."
        )
    )
    b8 = g8.board()
    n8 = g8
    n8, _ = add_san_move(n8, b8, "e4")
    n8, _ = add_san_move(n8, b8, "c5")
    n8, _ = add_san_move(n8, b8, "Nf3")
    n8, _ = add_san_move(n8, b8, "Nc6")
    n8, _ = add_san_move(n8, b8, "d4")
    n8, _ = add_san_move(n8, b8, "cxd4")
    n8, _ = add_san_move(n8, b8, "Nxd4")
    n8, _ = add_san_move(n8, b8, "g6")
    n8, _ = add_san_move(n8, b8, "c4")
    n8, _ = add_san_move(n8, b8, "Nf6")
    n8, _ = add_san_move(n8, b8, "Nc3")
    n8, _ = add_san_move(n8, b8, "Nxd4")
    n8, _ = add_san_move(n8, b8, "Qxd4")
    n8, _ = add_san_move(n8, b8, "d6")
    n8, _ = add_san_move(n8, b8, "Bg5")
    n8, _ = add_san_move(n8, b8, "Bg7")
    n8, _ = add_san_move(n8, b8, "Be2")
    n8, _ = add_san_move(n8, b8, "O-O")
    n8, _ = add_san_move(n8, b8, "Qd2")
    n8, _ = add_san_move(n8, b8, "Qa5")
    n8, _ = add_san_move(n8, b8, "O-O")
    n8, _ = add_san_move(n8, b8, "Rd8", "This rook move is slightly inaccurate.", nags=[6])
    n8, _ = add_san_move(n8, b8, "Bh6")
    n8, _ = add_san_move(n8, b8, "Bh8", "A blunder that allows a crushing tactical blow.", nags=[4])
    n8, _ = add_san_move(
        n8, b8, "Nd5",
        "With the double threat of knight checkmate and winning the queen. Black cannot meet both threats at once. Black resigned (1-0).",
        csl=["Rd5", "Rd2"], cal=["d5e7", "d2a5"], nags=[1]
    )

    # Sibling refutation 1: 13...Qxd2 14.Nxe7#
    v1_b8 = b8.copy()
    v1_n8, _ = add_san_move(n8, v1_b8, "Qxd2", "If Black takes the queen...")
    add_san_move(v1_n8, v1_b8, "Nxe7#", "Checkmate with the knight!", nags=[1])

    # Sibling refutation 2: 13...Re8 14.Qxa5
    v2_b8 = b8.copy()
    v2_n8, _ = add_san_move(n8, v2_b8, "Re8", "If Black defends e7...")
    add_san_move(v2_n8, v2_b8, "Qxa5", "White simply captures the queen (1-0).", nags=[18])

    games.append(g8)

    # ----------------------------------------------------
    # Diag 7-9: I.Von Popiel – G.Marco, Monte Carlo 1902
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "Chapter 07: The Discovered Attack - The Popiel-Marco Motif",
            "Site": "Monte Carlo",
            "Date": "1902.??.??",
            "Round": "7.09",
            "White": "I.Von Popiel",
            "Black": "G.Marco",
            "Result": "0-1",
            "FEN": "7k/1b1r2p1/p6p/1p2qN2/3bP3/3Q4/P5PP/1B1R3K b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "7",
            "Section": "Theory",
            "Topic": "Discovered attack with double threat of mate and queen"
        },
        fen="7k/1b1r2p1/p6p/1p2qN2/3bP3/3Q4/P5PP/1B1R3K b - - 0 1",
        comment=(
            "THEORY CONCEPT: TACTICAL MASTERY & OVERLOOKED ATTACKS\n\n"
            "The bishop on d4 is pinned to the rook on d7 and attacked by White's rook and knight. "
            "Believing his bishop was inevitably lost, Georg Marco resigned here! "
            "Yet Black could have won the game immediately with a brilliant discovered attack."
        ),
        csl=["Gd4", "Gd7", "Gd3", "Gh2"],
        cal=["d4g1", "d7d3", "e5h2"]
    )
    b9 = g9.board()
    n9 = g9
    n9, _ = add_san_move(
        n9, b9, "Bg1",
        "A stunning discovered attack! After this brilliant move there are two unstoppable threats: ...Rxd3 winning White's queen, and mate on h2 with ...Qxh2#! White cannot defend against both. White resigned (0-1).",
        csl=["Rg1", "Rd7"], cal=["d7d3", "e5h2"], nags=[3]
    )

    # Sibling resignation refutations
    v1_b9 = b9.copy()
    v1_n9, _ = add_san_move(n9, v1_b9, "Kxg1", "If White takes the bishop...")
    add_san_move(v1_n9, v1_b9, "Rxd3", "Black captures the queen (0-1).", nags=[15])

    v2_b9 = b9.copy()
    v2_n9, _ = add_san_move(n9, v2_b9, "Qh3", "If White defends h2 with the queen...")
    add_san_move(v2_n9, v2_b9, "Rxd1", "Black wins the rook and remains completely winning (0-1).", nags=[15])

    v3_b9 = b9.copy()
    v3_n9, _ = add_san_move(n9, v3_b9, "Qg3", "If White offers a queen trade...")
    add_san_move(v3_n9, v3_b9, "Qxg3", "Black takes the queen (0-1).", nags=[15])

    games.append(g9)

    # ----------------------------------------------------
    # Diag 7-10: V.Kanzaveli – J.Running, California 1993
    # Starts from Move 1 per Author Starting Point Rule
    # ----------------------------------------------------
    g10 = create_game(
        headers={
            "Event": "Chapter 07: The Discovered Attack - Mate Threat and Exchange Win",
            "Site": "California",
            "Date": "1993.??.??",
            "Round": "7.10",
            "White": "V.Kanzaveli",
            "Black": "J.Running",
            "Result": "1-0",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "7",
            "Section": "Theory",
            "Topic": "Discovered attack with mate threat winning exchange"
        },
        comment=(
            "Discovered attack with a mate threat that wins material."
        )
    )
    b10 = g10.board()
    n10 = g10
    n10, _ = add_san_move(n10, b10, "Nf3")
    n10, _ = add_san_move(n10, b10, "Nf6")
    n10, _ = add_san_move(n10, b10, "c4")
    n10, _ = add_san_move(n10, b10, "e6")
    n10, _ = add_san_move(n10, b10, "g3")
    n10, _ = add_san_move(n10, b10, "b6")
    n10, _ = add_san_move(n10, b10, "Bg2")
    n10, _ = add_san_move(n10, b10, "Bb7")
    n10, _ = add_san_move(n10, b10, "d4")
    n10, _ = add_san_move(n10, b10, "Be7")
    n10, _ = add_san_move(n10, b10, "O-O")
    n10, _ = add_san_move(n10, b10, "O-O")
    n10, _ = add_san_move(n10, b10, "Nc3")
    n10, _ = add_san_move(n10, b10, "Ne4")
    n10, _ = add_san_move(n10, b10, "Qc2")
    n10, _ = add_san_move(n10, b10, "Nxc3")
    n10, _ = add_san_move(n10, b10, "Qxc3")
    n10, _ = add_san_move(n10, b10, "d6")
    n10, _ = add_san_move(n10, b10, "Qc2")

    # Move 10 sideline: 10...f5
    v10_b = b10.copy()
    add_san_move(n10, v10_b, "f5", "This pawn advance was necessary to prevent Ng5.")

    n10, _ = add_san_move(n10, b10, "c5", "A decisive tactical mistake.", nags=[4])
    n10, _ = add_san_move(
        n10, b10, "Ng5",
        "Another typical tactical trick. White threatens mate on h7 while unmasking the bishop on g2 against b7.",
        csl=["Rg5", "Rg2"], cal=["c2h7", "g2b7"], nags=[1]
    )

    # Mate defense variation: 11...g6 12.Bxb7
    v_mate_b = b10.copy()
    v_mate_n, _ = add_san_move(n10, v_mate_b, "g6", "If Black parries the mate with a pawn move...")
    add_san_move(v_mate_n, v_mate_b, "Bxb7", "White wins a clean bishop.", nags=[18])

    n10, _ = add_san_move(n10, b10, "Bxg5", "Forced, to eliminate the checkmate threat.")
    n10, _ = add_san_move(n10, b10, "Bxb7", "White captures the bishop on b7.")
    n10, _ = add_san_move(n10, b10, "Bxc1", "Black removes the bishop on c1.")
    n10, _ = add_san_move(n10, b10, "Raxc1", "White recaptures.")
    n10, _ = add_san_move(n10, b10, "Nd7", "Black develops the knight.")
    n10, _ = add_san_move(n10, b10, "Bxa8", "White captures the rook, winning the exchange.")
    n10, _ = add_san_move(n10, b10, "Qxa8", "Black recaptures.")
    n10, _ = add_san_move(n10, b10, "Rfd1", "White has won the exchange and the game (1-0).", nags=[18])
    games.append(g10)

    return games


def build_ch07_book_exercises():
    games = []

    # ----------------------------------------------------
    # Ex 7-1: R.Fischer – B.Spassky, World Ch, Reykjavik (8) 1972
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Chapter 07: Book Exercise 7-1",
            "Site": "World Ch, Reykjavik (8)",
            "Date": "1972.??.??",
            "Round": "7.11",
            "White": "R.Fischer",
            "Black": "B.Spassky",
            "Result": "1-0",
            "FEN": "1r4k1/3nppbp/p2p2p1/q7/2b5/2N3P1/P2QPPBP/2RR2K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "7",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="1r4k1/3nppbp/p2p2p1/q7/2b5/2N3P1/P2QPPBP/2RR2K1 w - - 0 1",
        comment="Ex. 7-1 (1 point)\n\nWhite to move. Find the decisive discovered attack!",
        csl=["Gc3", "Gd2", "Gc4", "Ge7"],
        cal=["c3d5", "d2c4"]
    )
    b1 = g1.board()
    n1 = g1
    n1, _ = add_san_move(n1, b1, "Nd5", "Discovered attack unmasking White's queen against Black's c4-bishop while attacking e7 (1 point).", csl=["Rd5", "Rd2"], cal=["c3d5", "d2c4"], nags=[1])
    n1, _ = add_san_move(n1, b1, "Qxd2", "Black trades queens.")
    n1, _ = add_san_move(n1, b1, "Nxe7+", "Intermediate check winning a pawn!")
    n1, _ = add_san_move(n1, b1, "Kf8", "King moves.")
    n1, _ = add_san_move(n1, b1, "Rxd2", "Recapturing the queen.")
    n1, _ = add_san_move(n1, b1, "Kxe7", "King takes knight.")
    n1, _ = add_san_move(n1, b1, "Rxc4", "White wins a clean pawn with complete control.")
    n1, _ = add_san_move(n1, b1, "Rb1+", "Counter-check.")
    n1, _ = add_san_move(n1, b1, "Bf1", "White is a pawn ahead with a technically winning endgame (1-0).", nags=[18])
    games.append(g1)

    # ----------------------------------------------------
    # Ex 7-2: Urdis – Laiwa, Correspondence 1959
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Chapter 07: Book Exercise 7-2",
            "Site": "Correspondence",
            "Date": "1959.??.??",
            "Round": "7.12",
            "White": "Urdis",
            "Black": "Laiwa",
            "Result": "1-0",
            "FEN": "3kr1r1/ppp2p1p/2bp4/2nNPB2/2P2P2/1P6/P1QB1qPP/R6K w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "7",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="3kr1r1/ppp2p1p/2bp4/2nNPB2/2P2P2/1P6/P1QB1qPP/R6K w - - 0 1",
        comment="Ex. 7-2 (2 points)\n\nWhite to move. Find the defensive and offensive discovered motif!",
        csl=["Gd2", "Gc2", "Gg2", "Gc7"],
        cal=["d2a5", "c2g2"]
    )
    b2 = g2.board()
    n2 = g2

    # Sideline 1: 1.exd6??
    v_exd_b = b2.copy()
    v_exd_n, _ = add_san_move(n2, v_exd_b, "exd6", "This blunder allows immediate checkmate.", nags=[4])
    add_san_move(v_exd_n, v_exd_b, "Qxg2#", "Checkmate on g2!", nags=[1])

    # Sideline 2: 1.Be1??
    v_be1_b = b2.copy()
    v_be1_n, _ = add_san_move(n2, v_be1_b, "Be1", "This blunder allows back-rank mate.", nags=[4])
    add_san_move(v_be1_n, v_be1_b, "Qf1#", "Checkmate on f1!", nags=[1])

    n2, _ = add_san_move(
        n2, b2, "Ba5",
        "Discovered defence: unmasks White's queen on c2 to guard against mate on g2, while creating the threat of checkmate on c7 (2 points).",
        csl=["Ra5", "Rc2"], cal=["d2a5", "c2g2", "a5c7"], nags=[1]
    )

    # Variation: 1...Qxc2 2.Bxc7#
    v_qxc_b = b2.copy()
    v_qxc_n, _ = add_san_move(n2, v_qxc_b, "Qxc2", "Greedy queen capture falls into checkmate.")
    add_san_move(v_qxc_n, v_qxc_b, "Bxc7#", "Checkmate by bishop on c7!", nags=[1])

    # Mainline: 1...Bxd5 2.Qxf2 Bxg2+ 3.Qxg2 Rxg2 4.Kxg2
    m_b = b2.copy()
    m_n, _ = add_san_move(n2, m_b, "Bxd5", "Black removes the knight.")
    m_n, _ = add_san_move(m_n, m_b, "Qxf2", "White captures the black queen.")
    m_n, _ = add_san_move(m_n, m_b, "Bxg2+", "Desperado check.")
    m_n, _ = add_san_move(m_n, m_b, "Qxg2", "Queen takes bishop.")
    m_n, _ = add_san_move(m_n, m_b, "Rxg2", "Rook takes queen.")
    add_san_move(m_n, m_b, "Kxg2", "White is a rook ahead and wins easily (1-0).", nags=[18])

    games.append(g2)

    # ----------------------------------------------------
    # Ex 7-3: Ravinsch – Tamm, Tartu 1979
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Chapter 07: Book Exercise 7-3",
            "Site": "Tartu",
            "Date": "1979.??.??",
            "Round": "7.13",
            "White": "Ravinsch",
            "Black": "Tamm",
            "Result": "0-1",
            "FEN": "8/2p1kp2/1p6/2r5/4r1PK/P2R3P/4n3/4Q3 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "7",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="8/2p1kp2/1p6/2r5/4r1PK/P2R3P/4n3/4Q3 b - - 0 1",
        comment="Ex. 7-3 (2 points)\n\nBlack to move. Find the decoy and discovered attack combination!",
        csl=["Ge4", "Gh4", "Ge2", "Gc5", "Ge1"],
        cal=["e4h4", "e2f4", "c5e1"]
    )
    b3 = g3.board()
    n3 = g3
    n3, _ = add_san_move(n3, b3, "Rh5+", "A superb decoy sacrifice (1 point).", csl=["Rh5"], cal=["e4h5"], nags=[3])
    n3, _ = add_san_move(n3, b3, "Kxh5", "White is forced to capture the rook.")

    # Blunder variation: 2...Ng3+?? 3.Qxg3
    v_ng3_b = b3.copy()
    v_ng3_n, _ = add_san_move(n3, v_ng3_b, "Ng3+", "The wrong discovered attack.", nags=[4])
    add_san_move(v_ng3_n, v_ng3_b, "Qxg3", "White simply captures the knight with a winning position.", nags=[18])

    n3, _ = add_san_move(
        n3, b3, "Nf4+",
        "The correct discovered attack, unmasking the rook on c5 against White's queen on e1 (1 point). White resigned (0-1).",
        csl=["Rf4", "Rc5"], cal=["f4h5", "c5e1"], nags=[1]
    )

    # Sibling resignation refutation
    v_res_b3 = b3.copy()
    v_res_n3, _ = add_san_move(n3, v_res_b3, "Kg5", "King retreats.")
    v_res_n3, _ = add_san_move(v_res_n3, v_res_b3, "Ne6+", "Intermediate check!")
    v_res_n3, _ = add_san_move(v_res_n3, v_res_b3, "Kf5", "King steps forward.")
    add_san_move(v_res_n3, v_res_b3, "Rxe1", "Black wins White's queen and the game (0-1).", nags=[15])

    games.append(g3)

    # ----------------------------------------------------
    # Ex 7-4: P.Morphy – J.Loewenthal, London (12) 1858
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Chapter 07: Book Exercise 7-4",
            "Site": "London (12)",
            "Date": "1858.??.??",
            "Round": "7.14",
            "White": "P.Morphy",
            "Black": "J.Loewenthal",
            "Result": "1-0",
            "FEN": "r3k2r/pp1n1ppp/2p1b3/3pP3/3P1N2/q2BQ3/P1P3PP/R4RK1 w kq - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "7",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="r3k2r/pp1n1ppp/2p1b3/3pP3/3P1N2/q2BQ3/P1P3PP/R4RK1 w kq - 0 1",
        comment="Ex. 7-4 (1 point)\n\nWhite to move. Find the discovered attack that wins Black's queen!",
        csl=["Gd3", "Ge3", "Ga3", "Gf8"],
        cal=["f4e6", "d3g6", "e3a3"]
    )
    b4 = g4.board()
    n4 = g4
    n4, _ = add_san_move(n4, b4, "Nxe6", "Eliminating the defender of g6.")
    n4, _ = add_san_move(n4, b4, "fxe6", "Black recaptures.")
    n4, _ = add_san_move(
        n4, b4, "Bg6+",
        "Discovered attack with check! The bishop gives check on g6, unmasking White's queen on e3 to win Black's queen on a3 (1 point). Black resigned (1-0).",
        csl=["Rg6", "Re3"], cal=["g6e8", "e3a3"], nags=[1]
    )

    # Sibling resignation refutation
    v_res_b4 = b4.copy()
    v_res_n4, _ = add_san_move(n4, v_res_b4, "Kd8", "King steps aside.")
    add_san_move(v_res_n4, v_res_b4, "Qxa3", "White wins Black's queen with an overwhelming advantage (1-0).", nags=[18])

    games.append(g4)

    # ----------------------------------------------------
    # Ex 7-5: S.Tarrasch – J.Blackburne, Manchester 1890
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Chapter 07: Book Exercise 7-5",
            "Site": "Manchester",
            "Date": "1890.??.??",
            "Round": "7.15",
            "White": "S.Tarrasch",
            "Black": "J.Blackburne",
            "Result": "1-0",
            "FEN": "3rn2k/ppb2rpp/2ppqp2/5N2/2P1P3/1P5Q/PB3PPP/3RR1K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "7",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="3rn2k/ppb2rpp/2ppqp2/5N2/2P1P3/1P5Q/PB3PPP/3RR1K1 w - - 0 1",
        comment="Ex. 7-5 (2 points)\n\nWhite to move. Find the discovered attack on Black's queen!",
        csl=["Gf5", "Ge1", "Ge6", "Gf7"],
        cal=["f5h6", "e1e6", "h6f7"]
    )
    b5 = g5.board()
    n5 = g5
    n5, _ = add_san_move(n5, b5, "Nh6", "Discovered attack: the knight attacks f7 while unmasking White's rook on e1 against Black's queen on e6 (1 point).", csl=["Rh6", "Re1"], cal=["f5h6", "e1e6"], nags=[1])

    # Variation: 1...gxh6 2.Qxe6
    v1_b = b5.copy()
    v1_n, _ = add_san_move(n5, v1_b, "gxh6", "Recapturing the knight allows a direct queen capture.")
    add_san_move(v1_n, v1_b, "Qxe6", "White wins Black's queen (1-0).", nags=[18])

    # Variation: 1...Re7 2.Qxe6 Rxe6 3.Nf7+ Kg8 4.Nxd8
    v2_b = b5.copy()
    v2_n, _ = add_san_move(n5, v2_b, "Re7", "Defends the queen.")
    v2_n, _ = add_san_move(v2_n, v2_b, "Qxe6", "White trades queens.")
    v2_n, _ = add_san_move(v2_n, v2_b, "Rxe6", "Black recaptures.")
    v2_n, _ = add_san_move(v2_n, v2_b, "Nf7+", "Royal fork!")
    v2_n, _ = add_san_move(v2_n, v2_b, "Kg8", "King moves.")
    add_san_move(v2_n, v2_b, "Nxd8", "White wins the exchange (1-0).", nags=[18])

    # Main line: 1...Qxh3 2.Nxf7+ Kg8 3.gxh3 Kxf7 4.f4
    m_b = b5.copy()
    m_n, _ = add_san_move(n5, m_b, "Qxh3", "Black captures White's queen.")
    m_n, _ = add_san_move(m_n, m_b, "Nxf7+", "Intermediate fork picking up the rook!")
    m_n, _ = add_san_move(m_n, m_b, "Kg8", "King steps aside.")
    m_n, _ = add_san_move(m_n, m_b, "gxh3", "Recapturing Black's queen.")
    m_n, _ = add_san_move(m_n, m_b, "Kxf7", "King recaptures knight.")
    add_san_move(m_n, m_b, "f4", "White is an exchange and pawn ahead with a completely winning endgame (1 point).", nags=[18])

    games.append(g5)

    # ----------------------------------------------------
    # Ex 7-6: S.Tarrasch
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Chapter 07: Book Exercise 7-6",
            "Site": "Analysis",
            "Date": "1900.??.??",
            "Round": "7.16",
            "White": "Analysis",
            "Black": "S.Tarrasch",
            "Result": "0-1",
            "FEN": "r1b2rk1/ppp2ppp/1b1p1q2/3P4/BPPp4/8/PB1PQPPP/R4RK1 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "7",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="r1b2rk1/ppp2ppp/1b1p1q2/3P4/BPPp4/8/PB1PQPPP/R4RK1 b - - 0 1",
        comment="Ex. 7-6 (1 point)\n\nBlack to move. Find the pawn advance with a discovered attack!",
        csl=["Gd4", "Gb6", "Gb2", "Ge2"],
        cal=["d4d3", "b6b2"]
    )
    b6 = g6.board()
    n6 = g6
    n6, _ = add_san_move(n6, b6, "d3", "Discovered attack: the pawn attacks White's queen on e2 while unmasking Black's bishop on b6 against White's bishop on b2 (1 point).", csl=["Rd3", "Rb6"], cal=["d4d3", "b6b2"], nags=[1])

    # Variation: 2.Qxd3 Qxb2
    v_b = b6.copy()
    v_n, _ = add_san_move(n6, v_b, "Qxd3", "Recaptures the pawn.")
    add_san_move(v_n, v_b, "Qxb2", "Black wins the bishop on b2 and remains a piece ahead (0-1).", nags=[15])

    # Main line: 2.Bxf6 dxe2
    m_b = b6.copy()
    m_n, _ = add_san_move(n6, m_b, "Bxf6", "White captures the queen.")
    add_san_move(m_n, m_b, "dxe2", "Black captures White's queen with a winning position (0-1).", nags=[15])

    games.append(g6)

    # ----------------------------------------------------
    # Ex 7-7: Domuls – Kazhoks, Daugavpils 1980
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Chapter 07: Book Exercise 7-7",
            "Site": "Daugavpils",
            "Date": "1980.??.??",
            "Round": "7.17",
            "White": "Domuls",
            "Black": "Kazhoks",
            "Result": "1-0",
            "FEN": "r1b2rk1/2q2ppp/p1pppn2/8/Q1P5/B1PB4/P4PPP/R2R2K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "7",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="r1b2rk1/2q2ppp/p1pppn2/8/Q1P5/B1PB4/P4PPP/R2R2K1 w - - 0 1",
        comment="Ex. 7-7 (1 point)\n\nWhite to move. Find the combination that wins Black's queen!",
        csl=["Ga3", "Gd6", "Gd3", "Gh7", "Gd1"],
        cal=["a3d6", "d3h7", "d1d6"]
    )
    b7 = g7.board()
    n7 = g7
    n7, _ = add_san_move(
        n7, b7, "Bxd6",
        "White captures on d6 (1 point). Discovered attack threat wins Black's queen. Black resigned (1-0).",
        csl=["Rd6"], cal=["a3d6"], nags=[1]
    )

    # Sibling resignation refutation
    v_res_b7 = b7.copy()
    v_res_n7, _ = add_san_move(n7, v_res_b7, "Qxd6", "Black recaptures the bishop.")
    v_res_n7, _ = add_san_move(v_res_n7, v_res_b7, "Bxh7+", "Discovered attack with check! The bishop checks on h7 while unmasking White's rook on d1 against Black's queen on d6.", csl=["Rh7", "Rd1"], cal=["h7g8", "d1d6"], nags=[1])
    v_res_n7, _ = add_san_move(v_res_n7, v_res_b7, "Kxh7", "King captures bishop.")
    add_san_move(v_res_n7, v_res_b7, "Rxd6", "White wins Black's queen and the game (1-0).", nags=[18])

    games.append(g7)

    # ----------------------------------------------------
    # Ex 7-8: Bansdorf – Lipola, Helsinki 1957
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "Chapter 07: Book Exercise 7-8",
            "Site": "Helsinki",
            "Date": "1957.??.??",
            "Round": "7.18",
            "White": "Bansdorf",
            "Black": "Lipola",
            "Result": "1-0",
            "FEN": "Q1bk4/p5p1/6r1/3p4/8/2P5/2PK1P1P/R4B1q w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "7",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="Q1bk4/p5p1/6r1/3p4/8/2P5/2PK1P1P/R4B1q w - - 0 1",
        comment="Ex. 7-8 (1 point)\n\nWhite to move. Find the decoy sacrifice that wins Black's queen!",
        csl=["Ga8", "Gc8", "Gf1", "Gh3", "Ga1", "Gh1"],
        cal=["a8c8", "f1h3", "a1h1"]
    )
    b8 = g8.board()
    n8 = g8
    n8, _ = add_san_move(n8, b8, "Qxc8+", "Decoy sacrifice! White gives up the queen to force Black's king onto c8 (1 point).", csl=["Rc8"], cal=["a8c8"], nags=[3])
    n8, _ = add_san_move(n8, b8, "Kxc8", "Black is forced to recapture with the king.")
    n8, _ = add_san_move(
        n8, b8, "Bh3+",
        "Discovered attack with check! The bishop checks on h3 while unmasking White's rook on a1 to capture Black's queen on h1. Black resigned (1-0).",
        csl=["Rh3", "Ra1"], cal=["h3c8", "a1h1"], nags=[1]
    )

    # Sibling resignation refutation
    v_res_b8 = b8.copy()
    v_res_n8, _ = add_san_move(n8, v_res_b8, "Kd8", "King steps aside.")
    add_san_move(v_res_n8, v_res_b8, "Rxh1", "White captures Black's queen with complete material superiority (1-0).", nags=[18])

    games.append(g8)

    # ----------------------------------------------------
    # Ex 7-9: A.Tolush – V.Antoshin, Leningrad 1956
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "Chapter 07: Book Exercise 7-9",
            "Site": "Leningrad",
            "Date": "1956.??.??",
            "Round": "7.19",
            "White": "A.Tolush",
            "Black": "V.Antoshin",
            "Result": "0-1",
            "FEN": "4r1k1/pb4p1/1pq2nQp/8/2PB1P1R/3R4/P5PP/6K1 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "7",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="4r1k1/pb4p1/1pq2nQp/8/2PB1P1R/3R4/P5PP/6K1 b - - 0 1",
        comment="Ex. 7-9 (1 point)\n\nBlack to move. Find the combination that wins White's queen!",
        csl=["Ge8", "Ge1", "Gf6", "Ge4", "Gc6", "Gg6"],
        cal=["e8e1", "f6e4", "c6g6"]
    )
    b9 = g9.board()
    n9 = g9
    n9, _ = add_san_move(n9, b9, "Re1+", "Decisive check dragging White's king into the center.")
    n9, _ = add_san_move(n9, b9, "Kf2", "King moves.")
    n9, _ = add_san_move(n9, b9, "Ne4+", "Discovered attack with check! The knight checks on e4 while unmasking Black's queen on c6 against White's queen on g6 (1 point).", csl=["Re4", "Rc6"], cal=["e4f2", "c6g6"], nags=[1])
    n9, _ = add_san_move(n9, b9, "Kxe1", "King takes rook.")
    n9, _ = add_san_move(n9, b9, "Qxg6", "Black wins White's queen and the game (0-1).", nags=[15])
    games.append(g9)

    # ----------------------------------------------------
    # Ex 7-10: P.Votruba – A.Josephson, Stockholm 1980
    # ----------------------------------------------------
    g10 = create_game(
        headers={
            "Event": "Chapter 07: Book Exercise 7-10",
            "Site": "Stockholm",
            "Date": "1980.??.??",
            "Round": "7.20",
            "White": "P.Votruba",
            "Black": "A.Josephson",
            "Result": "1-0",
            "FEN": "r4rk1/ppqn1pbp/2n1b1p1/3pN3/N2P1B2/P7/1P2BPPP/R2Q1RK1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "7",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="r4rk1/ppqn1pbp/2n1b1p1/3pN3/N2P1B2/P7/1P2BPPP/R2Q1RK1 w - - 0 1",
        comment="Ex. 7-10 (1 point)\n\nWhite to move. Find the discovered attack on Black's queen!",
        csl=["Ge5", "Gf4", "Gc7", "Gg6"],
        cal=["e5g6", "f4c7"]
    )
    b10 = g10.board()
    n10 = g10
    n10, _ = add_san_move(
        n10, b10, "Nxg6",
        "Discovered attack: the knight takes on g6, unmasking White's bishop on f4 against Black's queen on c7 (1 point). Black resigned (1-0).",
        csl=["Rg6", "Rf4"], cal=["f4c7"], nags=[1]
    )

    # Sibling resignation refutation 1: 1...Qxf4 2.Nxe7#
    v1_b10 = b10.copy()
    v1_n10, _ = add_san_move(n10, v1_b10, "Qxf4", "If Black captures the bishop...")
    add_san_move(v1_n10, v1_b10, "Nxe7#", "Checkmate with the knight!", nags=[1])

    # Sibling resignation refutation 2: 1...fxg6 2.Bxc7
    v2_b10 = b10.copy()
    v2_n10, _ = add_san_move(n10, v2_b10, "fxg6", "If Black recaptures the knight...")
    add_san_move(v2_n10, v2_b10, "Bxc7", "White wins Black's queen (1-0).", nags=[18])

    games.append(g10)

    # ----------------------------------------------------
    # Ex 7-11: Biesbardis – Borisov, Correspondence 1982
    # ----------------------------------------------------
    g11 = create_game(
        headers={
            "Event": "Chapter 07: Book Exercise 7-11",
            "Site": "Correspondence",
            "Date": "1982.??.??",
            "Round": "7.21",
            "White": "Biesbardis",
            "Black": "Borisov",
            "Result": "1-0",
            "FEN": "2rr2k1/1b3ppp/ppqppb2/2n5/2P1P1Q1/1PN3P1/PB3PBP/3RR1K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "7",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="2rr2k1/1b3ppp/ppqppb2/2n5/2P1P1Q1/1PN3P1/PB3PBP/3RR1K1 w - - 0 1",
        comment="Ex. 7-11 (1 point)\n\nWhite to move. Find the discovered attack that wins material!",
        csl=["Gc3", "Gg4", "Gf6", "Gd5"],
        cal=["c3d5", "g4f6"]
    )
    b11 = g11.board()
    n11 = g11
    n11, _ = add_san_move(n11, b11, "Nd5", "Discovered attack: the knight jumps to d5, unmasking White's queen on g4 against Black's bishop on f6 while attacking the queen on c6 (1 point).", csl=["Rd5", "Rg4"], cal=["c3d5", "g4f6"], nags=[1])

    # Variation: 1...exd5 2.Bxf6 g6 3.exd5
    v_b = b11.copy()
    v_n, _ = add_san_move(n11, v_b, "exd5", "Captures the knight.")
    v_n, _ = add_san_move(v_n, v_b, "Bxf6", "White captures the bishop on f6.")
    v_n, _ = add_san_move(v_n, v_b, "g6", "Parrying the mate threat on g7.")
    add_san_move(v_n, v_b, "exd5", "White is a piece ahead with a winning attack (1-0).", nags=[18])

    # Main line: 1...Bxb2 2.Ne7+ Kf8 3.Nxc6
    m_b = b11.copy()
    m_n, _ = add_san_move(n11, m_b, "Bxb2", "Black captures White's bishop.")
    m_n, _ = add_san_move(m_n, m_b, "Ne7+", "Royal fork!")
    m_n, _ = add_san_move(m_n, m_b, "Kf8", "King steps aside.")
    add_san_move(m_n, m_b, "Nxc6", "White wins Black's queen and the game (1-0).", nags=[18])

    games.append(g11)

    # ----------------------------------------------------
    # Ex 7-12: P.Trifunovic – M.Aaron, Hoogovens Beverwijk 1962
    # ----------------------------------------------------
    g12 = create_game(
        headers={
            "Event": "Chapter 07: Book Exercise 7-12",
            "Site": "Hoogovens Beverwijk",
            "Date": "1962.??.??",
            "Round": "7.22",
            "White": "P.Trifunovic",
            "Black": "M.Aaron",
            "Result": "1-0",
            "FEN": "3r1q1k/p5b1/1r3p1p/1ppBpQpP/4P3/2P3P1/PP1R1PK1/3R4 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "7",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="3r1q1k/p5b1/1r3p1p/1ppBpQpP/4P3/2P3P1/PP1R1PK1/3R4 w - - 0 1",
        comment="Ex. 7-12 (1 point)\n\nWhite to move. Find the lethal discovered attack!",
        csl=["Gd5", "Gg8", "Gd2", "Gd8", "Gh7"],
        cal=["d5g8", "d2d8", "f5h7"]
    )
    b12 = g12.board()
    n12 = g12
    n12, _ = add_san_move(n12, b12, "Bg8", "Threatening both checkmate on h7 and unmasking White's rook on d2 against Black's rook on d8 (1 point).", csl=["Rg8", "Rd2"], cal=["f5h7", "d2d8"], nags=[1])

    # Variation 1: 1...Qxg8 2.Rxd8 Bf8 3.R1d7
    v1_b12 = b12.copy()
    v1_n12, _ = add_san_move(n12, v1_b12, "Qxg8", "Defends against immediate mate.")
    v1_n12, _ = add_san_move(v1_n12, v1_b12, "Rxd8", "White wins the rook.")
    v1_n12, _ = add_san_move(v1_n12, v1_b12, "Bf8", "Bishop blocks.")
    add_san_move(v1_n12, v1_b12, "R1d7", "White has a decisive material and positional advantage (1-0).", nags=[18])

    # Variation 2: 1...Kxg8 2.Rxd8
    v2_b12 = b12.copy()
    v2_n12, _ = add_san_move(n12, v2_b12, "Kxg8", "Captures the bishop.")
    add_san_move(v2_n12, v2_b12, "Rxd8", "White wins the queen due to the absolute pin (1-0).", nags=[18])

    # Main line: 1...Rxd2 2.Qh7#
    m_b12 = b12.copy()
    m_n12, _ = add_san_move(n12, m_b12, "Rxd2", "Black takes the rook.")
    add_san_move(m_n12, m_b12, "Qh7#", "Checkmate on h7!", nags=[1])

    games.append(g12)

    return games


def get_all_ch07_games():
    theory_games = build_ch07_theory()
    book_games = build_ch07_book_exercises()
    lichess_json = os.path.join(os.path.dirname(__file__), "..", "chapters", "Chapter07_The_discovered_attack", "lichess_exercises.json")
    lichess_games = process_lichess_exercises(lichess_json, 7, "The Discovered Attack")
    return theory_games, book_games, lichess_games


def main():
    print("Building Chapter 07 PGN Database...")
    theory = build_ch07_theory()
    print(f"Built {len(theory)} Theory games.")
    book = build_ch07_book_exercises()
    print(f"Built {len(book)} Book Exercise games.")
    lichess_json = os.path.join(os.path.dirname(__file__), "..", "chapters", "Chapter07_The_discovered_attack", "lichess_exercises.json")
    lichess = process_lichess_exercises(lichess_json, 7, "The Discovered Attack")
    print(f"Built {len(lichess)} Lichess Exercise games.")

    all_games = theory + book + lichess
    print(f"Total Chapter 07 games: {len(all_games)}")

    # 1. Output to chapter folder
    ch_pgn = os.path.join(os.path.dirname(__file__), "..", "chapters", "Chapter07_The_discovered_attack", "Chapter07_The_discovered_attack.pgn")
    save_pgn_file(all_games, ch_pgn)

    # 2. Output to PGN Database folder
    db_pgn = os.path.join(os.path.dirname(__file__), "..", "PGN Database", "Chapter07_The_discovered_attack.pgn")
    save_pgn_file(all_games, db_pgn)

    # 3. Output modular sub-databases
    modules_dir = os.path.join(os.path.dirname(__file__), "..", "PGN Database", "modules")
    save_pgn_file(theory, os.path.join(modules_dir, "Chapter07_Theory.pgn"))
    save_pgn_file(book, os.path.join(modules_dir, "Chapter07_Book_Exercises.pgn"))
    save_pgn_file(lichess, os.path.join(modules_dir, "Chapter07_Lichess_Exercises.pgn"))

    print("All Chapter 07 PGN files created and verified successfully!")


if __name__ == "__main__":
    main()
