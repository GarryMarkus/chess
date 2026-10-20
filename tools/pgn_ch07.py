"""
Chapter 7: The Discovered Attack - Complete PGN Generator
Theory (7-1 to 7-10), Book Exercises (7-1 to 7-12), and Lichess Exercises (24)
Fully aligned with Curriculum Standards:
- Zero moves in comments (all lines branched as real PGN variations)
- Standardized headers (no Chapter tags, no author names, no Chapter XX: prefixes)
- Root comments with clear pedagogy and starting diagram notices for FEN games
- Games starting from Move 1 wherever full scores are available
- Takeaways at the conclusion of illustrative games
- Standardized visual annotations (%cal, %csl)
- Mainline moves added first so solution moves are always the mainline
- Synchronized output across all 5 target PGN files
"""

import os
import sys
import chess
import chess.pgn

# Add tools to path if running directly
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pgn_utils import create_game, add_san_move, process_lichess_exercises


def build_ch07_theory():
    games = []

    # ----------------------------------------------------
    # Diag 7-1: Example 1 (French Defence Trap) - Starts from Move 1
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "The Discovered Attack - Example 01",
            "Site": "Opening Analysis",
            "Date": "2008.??.??",
            "Round": "7.01",
            "White": "White",
            "Black": "Black",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "The discovered attack"
        },
        comment=(
            "The discovered attack: French Defence Trap.\n\n"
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
    n1_nxe5, _ = add_san_move(
        n1, b1, "Nxe5!",
        "This typical discovered attack can easily be overlooked. By capturing in the center, the knight unmasks the c8-h3 diagonal battery against White's bishop, while simultaneously attacking the bishop itself! Black wins a pawn.",
        csl=["Re5", "Rd7"], cal=["d7b5", "e5b5"], nags=[1]
    )

    # Mainline: 7.Bxd7+ Nxd7
    n1_bxd7, _ = add_san_move(n1_nxe5, b1, "Bxd7+", "White trades bishops.")
    n1, _ = add_san_move(
        n1_bxd7, b1, "Nxd7",
        "Black remains a healthy pawn ahead with a superior position.\n\n"
        "Takeaway: Before developing a piece to an apparently active square, verify whether an opponent can uncover a latent attack against it with tempo.",
        nags=[15]
    )

    # Variation: 7.Nxe5 Bxb5
    v1_b = n1_nxe5.board()
    v1_n, _ = add_san_move(n1_nxe5, v1_b, "Nxe5", "White recaptures the knight.")
    v1_n, _ = add_san_move(v1_n, v1_b, "Bxb5", "Black captures the bishop on b5 and remains a pawn ahead (-+).", nags=[15])

    games.append(g1)

    # ----------------------------------------------------
    # Diag 7-2: Karff – Graf-Stivenson, Moscow 1955 - Starts from Move 1
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "The Discovered Attack - Example 02",
            "Site": "Moscow",
            "Date": "1955.??.??",
            "Round": "7.02",
            "White": "Mona May Karff",
            "Black": "Graf-Stivenson",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Opening rank for discovered attack"
        },
        comment=(
            "Opening a rank for a discovered attack: Karff vs. Graf-Stivenson, Moscow 1955.\n\n"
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
    n2_qa5, _ = add_san_move(n2, b2, "Qa5")

    # Move 7 sidelines under 6...Qa5
    v7_b1 = n2_qa5.board()
    v7_n1, _ = add_san_move(n2_qa5, v7_b1, "cxd5", "A safer capture for White.")

    v7_b2 = n2_qa5.board()
    v7_n2, _ = add_san_move(n2_qa5, v7_b2, "Nd2", "Also a solid alternative.")

    n2_qc2, _ = add_san_move(n2_qa5, b2, "Qc2?!", "Careless queen development.", nags=[6])
    n2_ne4, _ = add_san_move(n2_qc2, b2, "Ne4", "Black immediately targets the pinned c3-knight and g5-bishop.")

    # Move 8 sideline: 8.cxd5 Bb4!
    v8_b = n2_ne4.board()
    v8_n, _ = add_san_move(n2_ne4, v8_b, "cxd5", "This central capture was required.")
    v8_n, _ = add_san_move(v8_n, v8_b, "Bb4", "Black maintains strong pressure (-+).", nags=[15])

    n2_bd3, _ = add_san_move(n2_ne4, b2, "Bd3??", "A fatal blunder.", nags=[4])
    n2_nxg5, _ = add_san_move(n2_bd3, b2, "Nxg5", "Eliminating the bishop.")
    n2_nxg5_w, _ = add_san_move(n2_nxg5, b2, "Nxg5", "Recapturing.")
    n2_dxc4, _ = add_san_move(
        n2_nxg5_w, b2, "dxc4!",
        "This discovered attack unmasks the black queen along the fifth rank to strike the knight on g5, while simultaneously attacking the bishop on d3 with the pawn.",
        csl=["Ra5", "Rc4"], cal=["a5g5", "c4d3"], nags=[1]
    )
    n2_bxc4, _ = add_san_move(n2_dxc4, b2, "Bxc4", "White recaptures the pawn.")
    n2, _ = add_san_move(
        n2_bxc4, b2, "Qxg5",
        "White has lost a piece and resigned.\n\n"
        "Takeaway: Unmasking a horizontal line of attack along a rank can be just as deadly as opening a file or diagonal.",
        nags=[15]
    )

    games.append(g2)

    # ----------------------------------------------------
    # Diag 7-3: Milner-Barry Gambit (Opening Trap) - Starts from Move 1
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "The Discovered Attack - Example 03",
            "Site": "Opening Analysis",
            "Date": "2008.??.??",
            "Round": "7.03",
            "White": "White",
            "Black": "Black",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Discovered attack with check"
        },
        comment=(
            "Discovered check: Milner-Barry Gambit Trap.\n\n"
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
    n3_cxd4, _ = add_san_move(n3, b3, "cxd4")

    # Move 7 sideline: 7...Bd7 8.O-O
    v7_b = n3_cxd4.board()
    v7_n, _ = add_san_move(n3_cxd4, v7_b, "Bd7", "Black should prepare the threat with this bishop move; castling leads to the Milner-Barry Gambit.")
    v7_n, _ = add_san_move(v7_n, v7_b, "O-O", "White sacrifices the d4-pawn for rapid development.")

    n3_nxd4, _ = add_san_move(n3_cxd4, b3, "Nxd4??", "A typical mistake. Black grabs the pawn prematurely.", nags=[4])
    n3_nxd4_w, _ = add_san_move(n3_nxd4, b3, "Nxd4", "White removes the knight.")
    n3_qxd4, _ = add_san_move(n3_nxd4_w, b3, "Qxd4?", "Black captures on d4, walking into a fatal discovered check.", nags=[2])
    n3_bb5, _ = add_san_move(
        n3_qxd4, b3, "Bb5+!",
        "Discovered check! The bishop checks the enemy king while unmasking the d-file battery against Black's unprotected queen. White wins the queen!",
        csl=["Rb5", "Rd1"], cal=["b5e8", "d1d4"], nags=[1]
    )

    # Mainline continuation
    n3_bd7, _ = add_san_move(n3_bb5, b3, "Bd7", "Black blocks the check.")
    n3_bxd7, _ = add_san_move(n3_bd7, b3, "Bxd7+", "White trades.")
    n3_kxd7, _ = add_san_move(n3_bxd7, b3, "Kxd7", "King recaptures.")
    n3, _ = add_san_move(
        n3_kxd7, b3, "Qxd4",
        "White captures the queen with a decisive material advantage.\n\n"
        "Takeaway: A discovered check leaves the defender zero time to save an unprotected piece because parrying the check is legally mandatory.",
        nags=[18]
    )

    games.append(g3)

    # ----------------------------------------------------
    # Diag 7-4: T. Ghitescu – R. Fischer, Leipzig Olympiad 1960 - Starts from Move 1
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "The Discovered Attack - Example 04",
            "Site": "Leipzig Olympiad",
            "Date": "1960.??.??",
            "Round": "7.04",
            "White": "Theodor Ghitescu",
            "Black": "Robert James Fischer",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Discovered attack with check winning queen"
        },
        comment=(
            "Discovered attack with check: T. Ghitescu vs. R. Fischer, Leipzig Olympiad 1960.\n\n"
            "Even an experienced grandmaster can sometimes commit a beginner's mistake when lines open unexpectedly."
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
    n4, _ = add_san_move(n4, b4, "exd4!", "A strong intermediate move.", nags=[1])
    n4, _ = add_san_move(n4, b4, "exd4")
    n4, _ = add_san_move(n4, b4, "bxc6")
    n4, _ = add_san_move(n4, b4, "Bg5")
    n4, _ = add_san_move(n4, b4, "Re8")
    n4, _ = add_san_move(n4, b4, "Qd3")
    n4, _ = add_san_move(n4, b4, "c5!", "Challenging White's center.", nags=[1])
    n4, _ = add_san_move(n4, b4, "dxc5??", "A shocking oversight.", nags=[4])
    n4_bxh2, _ = add_san_move(
        n4, b4, "Bxh2+!",
        "Another typical discovered attack with check. The bishop gives check on the kingside while unmasking the queen battery along the open d-file. White resigned immediately.",
        csl=["Rh2", "Rd8"], cal=["h2g1", "d8d3"], nags=[1]
    )

    # Resignation continuation
    v_res_b = n4_bxh2.board()
    v_res_n, _ = add_san_move(n4_bxh2, v_res_b, "Nxh2", "If White recaptures the bishop...")
    v_res_n, _ = add_san_move(
        v_res_n, v_res_b, "Qxd3",
        "Black takes the queen with a decisive advantage (-+).\n\n"
        "Takeaway: Unprotected major pieces on open files are tactical accidents waiting to happen. Always watch for sacrificial discovered checks that expose them.",
        nags=[15]
    )

    games.append(g4)

    # ----------------------------------------------------
    # Diag 7-5: J. Zukertort – J. Blackburne, London 1883
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "The Discovered Attack - Example 05",
            "Site": "London",
            "Date": "1883.??.??",
            "Round": "7.05",
            "White": "Johannes Zukertort",
            "Black": "Joseph Henry Blackburne",
            "Result": "1-0",
            "FEN": "5k2/pb2q3/1p6/2rPB3/4Q3/1P2R3/P1r3PP/6K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Decoy tactics and queen win"
        },
        fen="5k2/pb2q3/1p6/2rPB3/4Q3/1P2R3/P1r3PP/6K1 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Decoy tactics and winning the queen: J. Zukertort vs. J. Blackburne, London 1883.\n\n"
            "White finds a stunning discovered attack to crown one of the greatest attacking masterpieces in chess history."
        ),
        csl=["Ge5", "Gf8", "Ge4", "Ge7"],
        cal=["e5g7", "e4e7"]
    )
    b5 = g5.board()
    n5 = g5
    n5_bg7, _ = add_san_move(n5, b5, "Bg7+!", "This discovered attack wins White the queen and the game.", csl=["Rg7", "Re4"], cal=["g7f8", "e4e7"], nags=[1])

    # Mainline FIRST: 1...Kg8 2.Qxe7
    n5_kg8, _ = add_san_move(n5_bg7, b5, "Kg8", "Black avoids immediate mate.")
    n5, _ = add_san_move(
        n5_kg8, b5, "Qxe7",
        "White captures the queen with an overwhelming advantage. Black resigned.\n\n"
        "Takeaway: When setting up a discovered attack, examine candidate moves that deliver check while uncovering an attack on a high-value piece.",
        nags=[18]
    )

    # Variation: 1...Qxg7 2.Qe8#
    v1_b = n5_bg7.board()
    v1_n, _ = add_san_move(n5_bg7, v1_b, "Qxg7", "Taking the bishop falls into instant mate.")
    v1_n, _ = add_san_move(v1_n, v1_b, "Qe8#", "Checkmate on the back rank!", nags=[1])

    # Variation: 1...Kxg7 2.Qxe7+
    v2_b = n5_bg7.board()
    v2_n, _ = add_san_move(n5_bg7, v2_b, "Kxg7", "Taking the bishop allows a simple queen capture with check.")
    v2_n, _ = add_san_move(v2_n, v2_b, "Qxe7+", "White wins the queen with check (+-).", nags=[18])

    games.append(g5)

    # ----------------------------------------------------
    # Diag 7-6: S. Reshevsky – R. Byrne, USA Ch, Chicago 1973
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "The Discovered Attack - Example 06",
            "Site": "Chicago",
            "Date": "1973.??.??",
            "Round": "7.06",
            "White": "Samuel Reshevsky",
            "Black": "Robert Byrne",
            "Result": "0-1",
            "FEN": "6rk/p5bp/1p1Q4/2p1B3/2P5/1P2R2P/q5PK/8 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Decoy queen sacrifice into discovered check"
        },
        fen="6rk/p5bp/1p1Q4/2p1B3/2P5/1P2R2P/q5PK/8 b - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Decoy queen sacrifice into discovered check: S. Reshevsky vs. R. Byrne, Chicago 1973.\n\n"
            "Black prepares a devastating discovered attack through a brilliant queen sacrifice on g2!"
        ),
        csl=["Ga2", "Gg2", "Gg8", "Gd6"],
        cal=["a2g2", "g7e5", "g8g2"]
    )
    b6 = g6.board()
    n6 = g6

    # Mainline FIRST: 1...Qxg2+!! 2.Kxg2 Bxe5+!
    n6_qxg2, _ = add_san_move(n6, b6, "Qxg2+!!", "Black sacrifices the queen to lure the white king onto g2!", csl=["Rg2"], cal=["a2g2"], nags=[3])
    n6_kxg2, _ = add_san_move(n6_qxg2, b6, "Kxg2", "White is forced to capture the queen.")
    n6_bxe5, _ = add_san_move(
        n6_kxg2, b6, "Bxe5+!",
        "Discovered check! The bishop unmasks the g-file rook against White's queen while delivering check! Black regains the queen with interest! White resigned.",
        csl=["Re5", "Rg8"], cal=["e5g2", "g8d6"], nags=[1]
    )

    # Resignation refutations
    v_res1_b = n6_bxe5.board()
    v_res1_n, _ = add_san_move(n6_bxe5, v_res1_b, "Kh1", "King steps aside.")
    v_res1_n, _ = add_san_move(
        v_res1_n, v_res1_b, "Bxd6",
        "Black wins the queen with an easy win (-+).\n\n"
        "Takeaway: When calculating discovered attacks, consider bold decoy sacrifices that pull the opposing king onto an unmasked diagonal or file.",
        nags=[15]
    )

    v_res2_b = n6_bxe5.board()
    v_res2_n, _ = add_san_move(n6_bxe5, v_res2_b, "Rg3", "White blocks with the rook.")
    v_res2_n, _ = add_san_move(v_res2_n, v_res2_b, "Bxd6", "Black wins the queen (-+).", nags=[15])

    # Sideline 1...Bxe5? under start
    v_bad_b = g6.board()
    v_bad_n, _ = add_san_move(g6, v_bad_b, "Bxe5?", "Recapturing immediately on e5 is bad on account of White's counter-check.", nags=[2])
    v_bad_n, _ = add_san_move(v_bad_n, v_bad_b, "Qxe5+", "Counter-check!")
    v_bad_n, _ = add_san_move(v_bad_n, v_bad_b, "Rg7", "Forced.")
    v_bad_n, _ = add_san_move(v_bad_n, v_bad_b, "Rg3", "White wins (+-).", nags=[18])

    games.append(g6)

    # ----------------------------------------------------
    # Diag 7-7: F. Ferraro – T. Navarro, Cascavel 1996 - Starts from Move 1
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "The Discovered Attack - Example 07",
            "Site": "Cascavel",
            "Date": "1996.??.??",
            "Round": "7.07",
            "White": "F. Ferraro",
            "Black": "T. Navarro",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "The discovered attack threatens mate and material"
        },
        comment=(
            "Discovered attack threatens mate & material: F. Ferraro vs. T. Navarro, Cascavel 1996.\n\n"
            "A discovered attack is particularly effective if it is linked to a threat of mate, "
            "or if a very valuable piece is simultaneously attacked."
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
    n7, _ = add_san_move(n7, b7, "d4!?", "An enterprising central thrust.", nags=[5])
    n7, _ = add_san_move(n7, b7, "cxd4")
    n7_bf4, _ = add_san_move(n7, b7, "Bf4")

    # Move 9 sideline: 9...Qb6
    v9_b = n7_bf4.board()
    v9_n, _ = add_san_move(n7_bf4, v9_b, "Qb6", "Better is this theoretical queen move.")

    n7_e6, _ = add_san_move(n7_bf4, b7, "e6?", "This advance walks into a discovered attack.", nags=[2])
    n7, _ = add_san_move(
        n7_e6, b7, "Ng6!",
        "A typical discovered attack. White unmasks the dark-squared bishop against Black's queen, while the jumping knight simultaneously forks the corner rook. Black resigned.\n\n"
        "Takeaway: Discovered attacks that combine threats against the queen with secondary captures leave the defender with no good escape.",
        csl=["Rg6", "Rf4"], cal=["f4c7", "g6h8"], nags=[1]
    )

    # Resignation continuation
    v_res_b7 = n7.board()
    v_res_n7, _ = add_san_move(n7, v_res_b7, "Bd6", "Desperation defense.")
    v_res_n7, _ = add_san_move(v_res_n7, v_res_b7, "Bxd6", "White trades.")
    v_res_n7, _ = add_san_move(v_res_n7, v_res_b7, "Qxd6", "Recapturing.")
    v_res_n7, _ = add_san_move(v_res_n7, v_res_b7, "Nxh8", "White wins the exchange and the game (+-).", nags=[18])

    games.append(g7)

    # ----------------------------------------------------
    # Diag 7-8: Medor – Zunker, 1973 - Starts from Move 1
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "The Discovered Attack - Example 08",
            "Site": "Correspondence",
            "Date": "1973.??.??",
            "Round": "7.08",
            "White": "Medor",
            "Black": "Zunker",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Discovered attack with mate threat"
        },
        comment=(
            "Discovered attack with double threat of mate and queen: Medor vs. Zunker, 1973.\n\n"
            "White executes a crushing discovered attack where the unmasked piece threatens mate and the leaping piece wins the queen."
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
    n8, _ = add_san_move(n8, b8, "Rd8?!", "This rook move is slightly inaccurate.", nags=[6])
    n8, _ = add_san_move(n8, b8, "Bh6")
    n8_bh8, _ = add_san_move(n8, b8, "Bh8??", "A blunder that allows a crushing tactical blow.", nags=[4])
    n8, _ = add_san_move(
        n8_bh8, b8, "Nd5!",
        "With the double threat of knight checkmate and winning the queen. Black cannot meet both threats at once. Black resigned.\n\n"
        "Takeaway: Whenever an enemy queen ventures to an unprotected square on the flank, look for central knight jumps that unmask lines against it while threatening checkmate.",
        csl=["Rd5", "Rd2"], cal=["d5e7", "d2a5"], nags=[1]
    )

    # Resignation refutations
    v1_b8 = n8.board()
    v1_n8, _ = add_san_move(n8, v1_b8, "Qxd2", "If Black takes the queen...")
    v1_n8, _ = add_san_move(v1_n8, v1_b8, "Nxe7#", "Checkmate with the knight!", nags=[1])

    v2_b8 = n8.board()
    v2_n8, _ = add_san_move(n8, v2_b8, "Re8", "If Black defends e7...")
    v2_n8, _ = add_san_move(v2_n8, v2_b8, "Qxa5", "White simply captures the queen (+-).", nags=[18])

    games.append(g8)

    # ----------------------------------------------------
    # Diag 7-9: I. Von Popiel – G. Marco, Monte Carlo 1902
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "The Discovered Attack - Example 09",
            "Site": "Monte Carlo",
            "Date": "1902.??.??",
            "Round": "7.09",
            "White": "Ignatz von Popiel",
            "Black": "Georg Marco",
            "Result": "0-1",
            "FEN": "7k/1b1r2p1/p6p/1p2qN2/3bP3/3Q4/P5PP/1B1R3K b - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Discovered attack with double threat of mate and queen"
        },
        fen="7k/1b1r2p1/p6p/1p2qN2/3bP3/3Q4/P5PP/1B1R3K b - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Overlooked discovered attack: I. von Popiel vs. G. Marco, Monte Carlo 1902.\n\n"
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
        n9, b9, "Bg1!!",
        "A stunning discovered attack! After this brilliant move there are two unstoppable threats: winning White's queen along the open file, and forced checkmate against the white king! White resigned.\n\n"
        "Takeaway: Never assume a piece is lost just because it is pinned. Look for active discovered counter-strikes that create threats larger than the pin.",
        csl=["Rg1", "Rd7"], cal=["d7d3", "e5h2"], nags=[3]
    )

    # Resignation refutations
    v1_b9 = n9.board()
    v1_n9, _ = add_san_move(n9, v1_b9, "Kxg1", "If White takes the bishop...")
    v1_n9, _ = add_san_move(v1_n9, v1_b9, "Rxd3", "Black captures the queen (-+).", nags=[15])

    v2_b9 = n9.board()
    v2_n9, _ = add_san_move(n9, v2_b9, "Qh3", "If White defends h2 with the queen...")
    v2_n9, _ = add_san_move(v2_n9, v2_b9, "Rxd1", "Black wins the rook and remains completely winning (-+).", nags=[15])

    v3_b9 = n9.board()
    v3_n9, _ = add_san_move(n9, v3_b9, "Qg3", "If White offers a queen trade...")
    v3_n9, _ = add_san_move(v3_n9, v3_b9, "Qxg3", "Black takes the queen (-+).", nags=[15])

    games.append(g9)

    # ----------------------------------------------------
    # Diag 7-10: V. Kanzaveli – J. Running, California 1993 - Starts from Move 1
    # ----------------------------------------------------
    g10 = create_game(
        headers={
            "Event": "The Discovered Attack - Example 10",
            "Site": "California",
            "Date": "1993.??.??",
            "Round": "7.10",
            "White": "V. Kanzaveli",
            "Black": "J. Running",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Discovered attack with mate threat winning exchange"
        },
        comment=(
            "Discovered attack with mate threat: V. Kanzaveli vs. J. Running, California 1993.\n\n"
            "White demonstrates a classical discovered trick, creating an unstoppable checkmate threat that wins decisive material."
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
    n10_qc2, _ = add_san_move(n10, b10, "Qc2")

    # Move 10 sideline: 10...f5
    v10_b = n10_qc2.board()
    v10_n, _ = add_san_move(n10_qc2, v10_b, "f5", "This pawn advance was necessary to prevent White's knight from leaping to g5.")

    n10_c5, _ = add_san_move(n10_qc2, b10, "c5??", "A decisive tactical mistake.", nags=[4])
    n10_ng5, _ = add_san_move(
        n10_c5, b10, "Ng5!",
        "Another typical tactical trick. White creates a mating threat along the b1-h7 diagonal while unmasking the fianchettoed bishop against Black's queenside bishop.",
        csl=["Rg5", "Rg2"], cal=["c2h7", "g2b7"], nags=[1]
    )

    # Mate defense variation: 11...g6 12.Bxb7
    v_mate_b = n10_ng5.board()
    v_mate_n, _ = add_san_move(n10_ng5, v_mate_b, "g6", "If Black parries the mate with a pawn move...")
    v_mate_n, _ = add_san_move(v_mate_n, v_mate_b, "Bxb7", "White wins a clean bishop (+-).", nags=[18])

    n10_bxg5, _ = add_san_move(n10_ng5, b10, "Bxg5", "Forced, to eliminate the checkmate threat.")
    n10_bxb7, _ = add_san_move(n10_bxg5, b10, "Bxb7", "White captures the bishop on b7.")
    n10_bxc1, _ = add_san_move(n10_bxb7, b10, "Bxc1", "Black removes the bishop on c1.")
    n10_raxc1, _ = add_san_move(n10_bxc1, b10, "Raxc1", "White recaptures.")
    n10_nd7, _ = add_san_move(n10_raxc1, b10, "Nd7", "Black develops the knight.")
    n10_bxa8, _ = add_san_move(n10_nd7, b10, "Bxa8", "White captures the rook, winning the exchange.")
    n10_qxa8, _ = add_san_move(n10_bxa8, b10, "Qxa8", "Black recaptures.")
    n10, _ = add_san_move(
        n10_qxa8, b10, "Rfd1",
        "White has won the exchange and the game.\n\n"
        "Takeaway: Aligning your queen and bishop in a battery while unmasking another diagonal is a lethal double threat that wins decisive material.",
        nags=[18]
    )

    games.append(g10)

    return games


def build_ch07_book_exercises():
    games = []

    # ----------------------------------------------------
    # Ex 7-1: R. Fischer – B. Spassky, World Ch, Reykjavik (8) 1972
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "The Discovered Attack - Book Exercise 01",
            "Site": "Reykjavik",
            "Date": "1972.??.??",
            "Round": "7.11",
            "White": "Robert James Fischer",
            "Black": "Boris Spassky",
            "Result": "1-0",
            "FEN": "1r4k1/3nppbp/p2p2p1/q7/2b5/2N3P1/P2QPPBP/2RR2K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Discovered attack winning material",
            "Difficulty": "★",
            "Points": "1 point"
        },
        fen="1r4k1/3nppbp/p2p2p1/q7/2b5/2N3P1/P2QPPBP/2RR2K1 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★ | Pass Mark: 1 point\n"
            "Topic: Discovered attack winning material.\n\n"
            "Find the decisive discovered attack that unmasks the white queen and wins material!"
        ),
        csl=["Gc3", "Gd2", "Gc4", "Ge7"],
        cal=["c3d5", "d2c4"]
    )
    b1 = g1.board()
    n1 = g1
    n1, _ = add_san_move(n1, b1, "Nd5!", "1 point! Discovered attack unmasking White's queen against Black's c4-bishop while attacking e7.", csl=["Rd5", "Rd2"], cal=["c3d5", "d2c4"], nags=[1])
    n1, _ = add_san_move(n1, b1, "Qxd2", "Black trades queens.")
    n1, _ = add_san_move(n1, b1, "Nxe7+", "Intermediate check winning a pawn!")
    n1, _ = add_san_move(n1, b1, "Kf8", "King moves.")
    n1, _ = add_san_move(n1, b1, "Rxd2", "Recapturing the queen.")
    n1, _ = add_san_move(n1, b1, "Kxe7", "King takes knight.")
    n1, _ = add_san_move(n1, b1, "Rxc4", "White wins a clean pawn with complete control.")
    n1, _ = add_san_move(n1, b1, "Rb1+", "Counter-check.")
    n1, _ = add_san_move(n1, b1, "Bf1", "White is a pawn ahead with a technically winning endgame.", nags=[18])
    games.append(g1)

    # ----------------------------------------------------
    # Ex 7-2: Urdis – Laiwa, Correspondence 1959
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "The Discovered Attack - Book Exercise 02",
            "Site": "Correspondence",
            "Date": "1959.??.??",
            "Round": "7.12",
            "White": "Urdis",
            "Black": "Laiwa",
            "Result": "1-0",
            "FEN": "3kr1r1/ppp2p1p/2bp4/2nNPB2/2P2P2/1P6/P1QB1qPP/R6K w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Discovered defense and mating threat",
            "Difficulty": "★★",
            "Points": "2 points"
        },
        fen="3kr1r1/ppp2p1p/2bp4/2nNPB2/2P2P2/1P6/P1QB1qPP/R6K w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★★ | Pass Mark: 2 points\n"
            "Topic: Discovered defense and mating threat.\n\n"
            "White's king is under mortal threat. Find the simultaneous defensive and offensive discovered motif!"
        ),
        csl=["Gd2", "Gc2", "Gg2", "Gc7"],
        cal=["d2a5", "c2g2"]
    )
    b2 = g2.board()
    n2 = g2

    # Mainline FIRST: 1.Ba5! Bxd5 2.Qxf2 Bxg2+ 3.Qxg2 Rxg2 4.Kxg2
    n2_ba5, _ = add_san_move(
        n2, b2, "Ba5!",
        "2 points! Discovered defence: unmasks White's queen along the second rank to guard against mate, while simultaneously creating a deadly checkmating threat of White's own.",
        csl=["Ra5", "Rc2"], cal=["d2a5", "c2g2", "a5c7"], nags=[1]
    )
    n2_bxd5, _ = add_san_move(n2_ba5, b2, "Bxd5", "Black removes the knight.")
    n2_qxf2, _ = add_san_move(n2_bxd5, b2, "Qxf2", "White captures the black queen.")
    n2_bxg2, _ = add_san_move(n2_qxf2, b2, "Bxg2+", "Desperado check.")
    n2_qxg2, _ = add_san_move(n2_bxg2, b2, "Qxg2", "Queen takes bishop.")
    n2_rxg2, _ = add_san_move(n2_qxg2, b2, "Rxg2", "Rook takes queen.")
    n2, _ = add_san_move(n2_rxg2, b2, "Kxg2", "White is a rook ahead and wins easily.", nags=[18])

    # Sideline 1...Qxc2 under 1.Ba5!
    v_qxc_b = n2_ba5.board()
    v_qxc_n, _ = add_san_move(n2_ba5, v_qxc_b, "Qxc2", "Greedy queen capture falls into checkmate.")
    v_qxc_n, _ = add_san_move(v_qxc_n, v_qxc_b, "Bxc7#", "Checkmate by bishop on c7!", nags=[1])

    # Sideline 1: 1.exd6?? under start
    v_exd_b = g2.board()
    v_exd_n, _ = add_san_move(g2, v_exd_b, "exd6??", "This blunder allows immediate checkmate.", nags=[4])
    v_exd_n, _ = add_san_move(v_exd_n, v_exd_b, "Qxg2#", "Checkmate on g2!", nags=[1])

    # Sideline 2: 1.Be1?? under start
    v_be1_b = g2.board()
    v_be1_n, _ = add_san_move(g2, v_be1_b, "Be1??", "This blunder allows back-rank mate.", nags=[4])
    v_be1_n, _ = add_san_move(v_be1_n, v_be1_b, "Qf1#", "Checkmate on f1!", nags=[1])

    games.append(g2)

    # ----------------------------------------------------
    # Ex 7-3: Ravinsch – Tamm, Tartu 1979
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "The Discovered Attack - Book Exercise 03",
            "Site": "Tartu",
            "Date": "1979.??.??",
            "Round": "7.13",
            "White": "Ravinsch",
            "Black": "Tamm",
            "Result": "0-1",
            "FEN": "8/2p1kp2/1p6/2r5/4r1PK/P2R3P/4n3/4Q3 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Decoy and discovered attack combination",
            "Difficulty": "★★",
            "Points": "2 points"
        },
        fen="8/2p1kp2/1p6/2r5/4r1PK/P2R3P/4n3/4Q3 b - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Black to move and win.\n\n"
            "Difficulty: ★★ | Pass Mark: 2 points (1 point for the initial decoy sacrifice, 1 point for the discovered check)\n"
            "Topic: Decoy and discovered attack combination.\n\n"
            "Find the forced sequence that wins White's queen!"
        ),
        csl=["Ge4", "Gh4", "Ge2", "Gc5", "Ge1"],
        cal=["e4h4", "e2f4", "c5e1"]
    )
    b3 = g3.board()
    n3 = g3
    n3_rh5, _ = add_san_move(n3, b3, "Rh5+!", "1 point! A superb decoy sacrifice.", csl=["Rh5"], cal=["e4h5"], nags=[3])
    n3_kxh5, _ = add_san_move(n3_rh5, b3, "Kxh5", "White is forced to capture the rook.")
    n3_nf4, _ = add_san_move(
        n3_kxh5, b3, "Nf4+!",
        "1 point! The correct discovered attack, unmasking the rook on c5 against White's queen on e1. White resigned.",
        csl=["Rf4", "Rc5"], cal=["f4h5", "c5e1"], nags=[1]
    )

    # Resignation refutation
    v_res_b3 = n3_nf4.board()
    v_res_n3, _ = add_san_move(n3_nf4, v_res_b3, "Kg5", "King retreats.")
    v_res_n3, _ = add_san_move(v_res_n3, v_res_b3, "Ne6+", "Intermediate check!")
    v_res_n3, _ = add_san_move(v_res_n3, v_res_b3, "Kf5", "King steps forward.")
    v_res_n3, _ = add_san_move(v_res_n3, v_res_b3, "Rxe1", "Black wins White's queen and the game (-+).", nags=[15])

    # Blunder variation: 2...Ng3+?? 3.Qxg3 under 2.Kxh5
    v_ng3_b = n3_kxh5.board()
    v_ng3_n, _ = add_san_move(n3_kxh5, v_ng3_b, "Ng3+??", "The wrong discovered attack.", nags=[4])
    v_ng3_n, _ = add_san_move(v_ng3_n, v_ng3_b, "Qxg3", "White simply captures the knight with a winning position (+-).", nags=[18])

    games.append(g3)

    # ----------------------------------------------------
    # Ex 7-4: P. Morphy – J. Loewenthal, London (12) 1858
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "The Discovered Attack - Book Exercise 04",
            "Site": "London",
            "Date": "1858.??.??",
            "Round": "7.14",
            "White": "Paul Morphy",
            "Black": "Johann Loewenthal",
            "Result": "1-0",
            "FEN": "r3k2r/pp1n1ppp/2p1b3/3pP3/3P1N2/q2BQ3/P1P3PP/R4RK1 w kq - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Discovered attack with check winning queen",
            "Difficulty": "★",
            "Points": "1 point"
        },
        fen="r3k2r/pp1n1ppp/2p1b3/3pP3/3P1N2/q2BQ3/P1P3PP/R4RK1 w kq - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★ | Pass Mark: 1 point\n"
            "Topic: Discovered attack with check winning queen.\n\n"
            "Find the discovered attack that wins Black's queen!"
        ),
        csl=["Gd3", "Ge3", "Ga3", "Gf8"],
        cal=["f4e6", "d3g6", "e3a3"]
    )
    b4 = g4.board()
    n4 = g4
    n4_nxe6, _ = add_san_move(n4, b4, "Nxe6", "Eliminating the defender of g6.")
    n4_fxe6, _ = add_san_move(n4_nxe6, b4, "fxe6", "Black recaptures.")
    n4_bg6, _ = add_san_move(
        n4_fxe6, b4, "Bg6+!",
        "1 point! Discovered attack with check! The bishop delivers check, unmasking White's queen to capture Black's unprotected queen. Black resigned.",
        csl=["Rg6", "Re3"], cal=["g6e8", "e3a3"], nags=[1]
    )

    # Resignation refutation
    v_res_b4 = n4_bg6.board()
    v_res_n4, _ = add_san_move(n4_bg6, v_res_b4, "Kd8", "King steps aside.")
    v_res_n4, _ = add_san_move(v_res_n4, v_res_b4, "Qxa3", "White wins Black's queen with an overwhelming advantage (+-).", nags=[18])

    games.append(g4)

    # ----------------------------------------------------
    # Ex 7-5: S. Tarrasch – J. Blackburne, Manchester 1890
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "The Discovered Attack - Book Exercise 05",
            "Site": "Manchester",
            "Date": "1890.??.??",
            "Round": "7.15",
            "White": "Siegbert Tarrasch",
            "Black": "Joseph Henry Blackburne",
            "Result": "1-0",
            "FEN": "3rn2k/ppb2rpp/2ppqp2/5N2/2P1P3/1P5Q/PB3PPP/3RR1K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Discovered attack on the queen",
            "Difficulty": "★★",
            "Points": "2 points"
        },
        fen="3rn2k/ppb2rpp/2ppqp2/5N2/2P1P3/1P5Q/PB3PPP/3RR1K1 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★★ | Pass Mark: 2 points (1 point for the initial jump, 1 point for the intermediate check)\n"
            "Topic: Discovered attack on the queen.\n\n"
            "Find the tactical strike that unmasks White's rook against Black's queen!"
        ),
        csl=["Gf5", "Ge1", "Ge6", "Gf7"],
        cal=["f5h6", "e1e6", "h6f7"]
    )
    b5 = g5.board()
    n5 = g5

    n5_nh6, _ = add_san_move(n5, b5, "Nh6!", "1 point! Discovered attack: the knight attacks the rook while unmasking White's e-file rook against Black's queen.", csl=["Rh6", "Re1"], cal=["f5h6", "e1e6"], nags=[1])

    # Mainline FIRST: 1...Qxh3 2.Nxf7+ Kg8 3.gxh3 Kxf7 4.f4
    n5_qxh3, _ = add_san_move(n5_nh6, b5, "Qxh3", "Black captures White's queen.")
    n5_nxf7, _ = add_san_move(n5_qxh3, b5, "Nxf7+!", "1 point! Intermediate fork picking up the rook!")
    n5_kg8, _ = add_san_move(n5_nxf7, b5, "Kg8", "King steps aside.")
    n5_gxh3, _ = add_san_move(n5_kg8, b5, "gxh3", "Recapturing Black's queen.")
    n5_kxf7, _ = add_san_move(n5_gxh3, b5, "Kxf7", "King recaptures knight.")
    n5, _ = add_san_move(n5_kxf7, b5, "f4", "White is an exchange and pawn ahead with a completely winning endgame.", nags=[18])

    # Variation: 1...gxh6 2.Qxe6 under 1.Nh6!
    v1_b = n5_nh6.board()
    v1_n, _ = add_san_move(n5_nh6, v1_b, "gxh6", "Recapturing the knight allows a direct queen capture.")
    v1_n, _ = add_san_move(v1_n, v1_b, "Qxe6", "White wins Black's queen (+-).", nags=[18])

    # Variation: 1...Re7 2.Qxe6 Rxe6 3.Nf7+ Kg8 4.Nxd8 under 1.Nh6!
    v2_b = n5_nh6.board()
    v2_n, _ = add_san_move(n5_nh6, v2_b, "Re7", "Defends the queen.")
    v2_n, _ = add_san_move(v2_n, v2_b, "Qxe6", "White trades queens.")
    v2_n, _ = add_san_move(v2_n, v2_b, "Rxe6", "Black recaptures.")
    v2_n, _ = add_san_move(v2_n, v2_b, "Nf7+", "Royal fork!")
    v2_n, _ = add_san_move(v2_n, v2_b, "Kg8", "King moves.")
    v2_n, _ = add_san_move(v2_n, v2_b, "Nxd8", "White wins the exchange (+-).", nags=[18])

    games.append(g5)

    # ----------------------------------------------------
    # Ex 7-6: S. Tarrasch Analysis
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "The Discovered Attack - Book Exercise 06",
            "Site": "Analysis",
            "Date": "1900.??.??",
            "Round": "7.16",
            "White": "White",
            "Black": "Siegbert Tarrasch",
            "Result": "0-1",
            "FEN": "r1b2rk1/ppp2ppp/1b1p1q2/3P4/BPPp4/8/PB1PQPPP/R4RK1 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Discovered attack with pawn push",
            "Difficulty": "★",
            "Points": "1 point"
        },
        fen="r1b2rk1/ppp2ppp/1b1p1q2/3P4/BPPp4/8/PB1PQPPP/R4RK1 b - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Black to move and win.\n\n"
            "Difficulty: ★ | Pass Mark: 1 point\n"
            "Topic: Discovered attack with pawn push.\n\n"
            "Find the pawn advance with an unmasking discovered attack!"
        ),
        csl=["Gd4", "Gb6", "Gb2", "Ge2"],
        cal=["d4d3", "b6b2"]
    )
    b6 = g6.board()
    n6 = g6
    n6_d3, _ = add_san_move(n6, b6, "d3!", "1 point! Discovered attack: the pawn attacks White's queen while unmasking the dark-squared bishop against White's bishop.", csl=["Rd3", "Rb6"], cal=["d4d3", "b6b2"], nags=[1])

    # Mainline FIRST: 2.Bxf6 dxe2
    n6_bxf6, _ = add_san_move(n6_d3, b6, "Bxf6", "White captures the queen.")
    n6, _ = add_san_move(n6_bxf6, b6, "dxe2", "Black captures White's queen with a winning position (-+).", nags=[15])

    # Variation: 2.Qxd3 Qxb2 under 1...d3!
    v_b = n6_d3.board()
    v_n, _ = add_san_move(n6_d3, v_b, "Qxd3", "Recaptures the pawn.")
    v_n, _ = add_san_move(v_n, v_b, "Qxb2", "Black wins the bishop on b2 and remains a piece ahead (-+).", nags=[15])

    games.append(g6)

    # ----------------------------------------------------
    # Ex 7-7: Domuls – Kazhoks, Daugavpils 1980
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "The Discovered Attack - Book Exercise 07",
            "Site": "Daugavpils",
            "Date": "1980.??.??",
            "Round": "7.17",
            "White": "Domuls",
            "Black": "Kazhoks",
            "Result": "1-0",
            "FEN": "r1b2rk1/2q2ppp/p1pppn2/8/Q1P5/B1PB4/P4PPP/R2R2K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Discovered attack with check winning queen",
            "Difficulty": "★",
            "Points": "1 point"
        },
        fen="r1b2rk1/2q2ppp/p1pppn2/8/Q1P5/B1PB4/P4PPP/R2R2K1 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★ | Pass Mark: 1 point\n"
            "Topic: Discovered attack with check winning queen.\n\n"
            "Find the combination that wins Black's queen!"
        ),
        csl=["Ga3", "Gd6", "Gd3", "Gh7", "Gd1"],
        cal=["a3d6", "d3h7", "d1d6"]
    )
    b7 = g7.board()
    n7 = g7
    n7_bxd6, _ = add_san_move(
        n7, b7, "Bxd6!",
        "1 point! White captures on d6. Discovered attack threat wins Black's queen. Black resigned.",
        csl=["Rd6"], cal=["a3d6"], nags=[1]
    )

    # Resignation refutation
    v_res_b7 = n7_bxd6.board()
    v_res_n7, _ = add_san_move(n7_bxd6, v_res_b7, "Qxd6", "Black recaptures the bishop.")
    v_res_n7, _ = add_san_move(v_res_n7, v_res_b7, "Bxh7+!", "Discovered attack with check! The bishop checks with a sacrifice, unmasking White's open-file rook against Black's queen.", csl=["Rh7", "Rd1"], cal=["h7g8", "d1d6"], nags=[1])
    v_res_n7, _ = add_san_move(v_res_n7, v_res_b7, "Kxh7", "King captures bishop.")
    v_res_n7, _ = add_san_move(v_res_n7, v_res_b7, "Rxd6", "White wins Black's queen and the game (+-).", nags=[18])

    games.append(g7)

    # ----------------------------------------------------
    # Ex 7-8: Bansdorf – Lipola, Helsinki 1957
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "The Discovered Attack - Book Exercise 08",
            "Site": "Helsinki",
            "Date": "1957.??.??",
            "Round": "7.18",
            "White": "Bansdorf",
            "Black": "Lipola",
            "Result": "1-0",
            "FEN": "Q1bk4/p5p1/6r1/3p4/8/2P5/2PK1P1P/R4B1q w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Decoy sacrifice into discovered check",
            "Difficulty": "★",
            "Points": "1 point"
        },
        fen="Q1bk4/p5p1/6r1/3p4/8/2P5/2PK1P1P/R4B1q w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★ | Pass Mark: 1 point\n"
            "Topic: Decoy sacrifice into discovered check.\n\n"
            "Find the decoy sacrifice that wins Black's queen!"
        ),
        csl=["Ga8", "Gc8", "Gf1", "Gh3", "Ga1", "Gh1"],
        cal=["a8c8", "f1h3", "a1h1"]
    )
    b8 = g8.board()
    n8 = g8
    n8, _ = add_san_move(n8, b8, "Qxc8+!", "1 point! Decoy sacrifice! White gives up the queen to force Black's king onto c8.", csl=["Rc8"], cal=["a8c8"], nags=[3])
    n8, _ = add_san_move(n8, b8, "Kxc8", "Black is forced to recapture with the king.")
    n8_bh3, _ = add_san_move(
        n8, b8, "Bh3+!",
        "Discovered attack with check! The bishop delivers check, unmasking White's corner rook to capture Black's undefended queen. Black resigned.",
        csl=["Rh3", "Ra1"], cal=["h3c8", "a1h1"], nags=[1]
    )

    # Resignation refutation
    v_res_b8 = n8_bh3.board()
    v_res_n8, _ = add_san_move(n8_bh3, v_res_b8, "Kd8", "King steps aside.")
    v_res_n8, _ = add_san_move(v_res_n8, v_res_b8, "Rxh1", "White captures Black's queen with complete material superiority (+-).", nags=[18])

    games.append(g8)

    # ----------------------------------------------------
    # Ex 7-9: A. Tolush – V. Antoshin, Leningrad 1956
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "The Discovered Attack - Book Exercise 09",
            "Site": "Leningrad",
            "Date": "1956.??.??",
            "Round": "7.19",
            "White": "Alexander Tolush",
            "Black": "Vladimir Antoshin",
            "Result": "0-1",
            "FEN": "4r1k1/pb4p1/1pq2nQp/8/2PB1P1R/3R4/P5PP/6K1 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Discovered attack with check winning queen",
            "Difficulty": "★",
            "Points": "1 point"
        },
        fen="4r1k1/pb4p1/1pq2nQp/8/2PB1P1R/3R4/P5PP/6K1 b - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Black to move and win.\n\n"
            "Difficulty: ★ | Pass Mark: 1 point\n"
            "Topic: Discovered attack with check winning queen.\n\n"
            "Find the combination that wins White's queen!"
        ),
        csl=["Ge8", "Ge1", "Gf6", "Ge4", "Gc6", "Gg6"],
        cal=["e8e1", "f6e4", "c6g6"]
    )
    b9 = g9.board()
    n9 = g9
    n9, _ = add_san_move(n9, b9, "Re1+", "Decisive check dragging White's king into the center.")
    n9, _ = add_san_move(n9, b9, "Kf2", "King moves.")
    n9, _ = add_san_move(n9, b9, "Ne4+!", "1 point! Discovered attack with check! The knight delivers check while unmasking Black's queen along the rank against White's queen.", csl=["Re4", "Rc6"], cal=["e4f2", "c6g6"], nags=[1])
    n9, _ = add_san_move(n9, b9, "Kxe1", "King takes rook.")
    n9, _ = add_san_move(n9, b9, "Qxg6", "Black wins White's queen and the game (-+).", nags=[15])
    games.append(g9)

    # ----------------------------------------------------
    # Ex 7-10: P. Votruba – A. Josephson, Stockholm 1980
    # ----------------------------------------------------
    g10 = create_game(
        headers={
            "Event": "The Discovered Attack - Book Exercise 10",
            "Site": "Stockholm",
            "Date": "1980.??.??",
            "Round": "7.20",
            "White": "Pavel Votruba",
            "Black": "A. Josephson",
            "Result": "1-0",
            "FEN": "r4rk1/ppqn1pbp/2n1b1p1/3pN3/N2P1B2/P7/1P2BPPP/R2Q1RK1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Discovered attack threatening mate and queen",
            "Difficulty": "★",
            "Points": "1 point"
        },
        fen="r4rk1/ppqn1pbp/2n1b1p1/3pN3/N2P1B2/P7/1P2BPPP/R2Q1RK1 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★ | Pass Mark: 1 point\n"
            "Topic: Discovered attack threatening mate and queen.\n\n"
            "Find the discovered attack on Black's queen!"
        ),
        csl=["Ge5", "Gf4", "Gc7", "Gg6"],
        cal=["e5g6", "f4c7"]
    )
    b10 = g10.board()
    n10 = g10
    n10_nxg6, _ = add_san_move(
        n10, b10, "Nxg6!",
        "1 point! Discovered attack: the knight captures with check threats, unmasking White's bishop against Black's queen. Black resigned.",
        csl=["Rg6", "Rf4"], cal=["f4c7"], nags=[1]
    )

    # Mainline continuation 1...Qxf4 2.Nxe7#
    v1_b10 = n10_nxg6.board()
    v1_n10, _ = add_san_move(n10_nxg6, v1_b10, "Qxf4", "If Black captures the bishop...")
    v1_n10, _ = add_san_move(v1_n10, v1_b10, "Nxe7#", "Checkmate with the knight!", nags=[1])

    # Sibling resignation refutation 2: 1...fxg6 2.Bxc7
    v2_b10 = n10_nxg6.board()
    v2_n10, _ = add_san_move(n10_nxg6, v2_b10, "fxg6", "If Black recaptures the knight...")
    v2_n10, _ = add_san_move(v2_n10, v2_b10, "Bxc7", "White wins Black's queen (+-).", nags=[18])

    games.append(g10)

    # ----------------------------------------------------
    # Ex 7-11: Biesbardis – Borisov, Correspondence 1982
    # ----------------------------------------------------
    g11 = create_game(
        headers={
            "Event": "The Discovered Attack - Book Exercise 11",
            "Site": "Correspondence",
            "Date": "1982.??.??",
            "Round": "7.21",
            "White": "Biesbardis",
            "Black": "Borisov",
            "Result": "1-0",
            "FEN": "2rr2k1/1b3ppp/ppqppb2/2n5/2P1P1Q1/1PN3P1/PB3PBP/3RR1K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Discovered attack with tactical jump",
            "Difficulty": "★",
            "Points": "1 point"
        },
        fen="2rr2k1/1b3ppp/ppqppb2/2n5/2P1P1Q1/1PN3P1/PB3PBP/3RR1K1 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★ | Pass Mark: 1 point\n"
            "Topic: Discovered attack with tactical jump.\n\n"
            "Find the discovered attack that wins material!"
        ),
        csl=["Gc3", "Gg4", "Gf6", "Gd5"],
        cal=["c3d5", "g4f6"]
    )
    b11 = g11.board()
    n11 = g11
    n11_nd5, _ = add_san_move(n11, b11, "Nd5!", "1 point! Discovered attack: the knight leaps to the center, unmasking White's queen against Black's bishop while attacking the enemy queen.", csl=["Rd5", "Rg4"], cal=["c3d5", "g4f6"], nags=[1])

    # Mainline FIRST: 1...Bxb2 2.Ne7+ Kf8 3.Nxc6
    n11_bxb2, _ = add_san_move(n11_nd5, b11, "Bxb2", "Black captures White's bishop.")
    n11_ne7, _ = add_san_move(n11_bxb2, b11, "Ne7+!", "Royal fork!")
    n11_kf8, _ = add_san_move(n11_ne7, b11, "Kf8", "King steps aside.")
    n11, _ = add_san_move(n11_kf8, b11, "Nxc6", "White wins Black's queen and the game.", nags=[18])

    # Variation: 1...exd5 2.Bxf6 g6 3.exd5 under 1.Nd5!
    v_b = n11_nd5.board()
    v_n, _ = add_san_move(n11_nd5, v_b, "exd5", "Captures the knight.")
    v_n, _ = add_san_move(v_n, v_b, "Bxf6", "White captures the bishop on f6.")
    v_n, _ = add_san_move(v_n, v_b, "g6", "Parrying the mate threat on g7.")
    v_n, _ = add_san_move(v_n, v_b, "exd5", "White is a piece ahead with a winning attack (+-).", nags=[18])

    games.append(g11)

    # ----------------------------------------------------
    # Ex 7-12: P. Trifunovic – M. Aaron, Hoogovens Beverwijk 1962
    # ----------------------------------------------------
    g12 = create_game(
        headers={
            "Event": "The Discovered Attack - Book Exercise 12",
            "Site": "Beverwijk",
            "Date": "1962.??.??",
            "Round": "7.22",
            "White": "Petar Trifunovic",
            "Black": "Manuel Aaron",
            "Result": "1-0",
            "FEN": "3r1q1k/p5b1/1r3p1p/1ppBpQpP/4P3/2P3P1/PP1R1PK1/3R4 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Discovered attack with mate and rook threat",
            "Difficulty": "★",
            "Points": "1 point"
        },
        fen="3r1q1k/p5b1/1r3p1p/1ppBpQpP/4P3/2P3P1/PP1R1PK1/3R4 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★ | Pass Mark: 1 point\n"
            "Topic: Discovered attack with mate and rook threat.\n\n"
            "Find the lethal discovered attack that threatens checkmate and wins material!"
        ),
        csl=["Gd5", "Gg8", "Gd2", "Gd8", "Gh7"],
        cal=["d5g8", "d2d8", "f5h7"]
    )
    b12 = g12.board()
    n12 = g12
    n12_bg8, _ = add_san_move(n12, b12, "Bg8!", "1 point! Threatening both checkmate on the kingside and unmasking White's doubled rooks along the d-file against Black's rook.", csl=["Rg8", "Rd2"], cal=["f5h7", "d2d8"], nags=[1])

    # Mainline FIRST: 1...Rxd2 2.Qh7#
    n12_rxd2, _ = add_san_move(n12_bg8, b12, "Rxd2", "Black takes the rook.")
    n12, _ = add_san_move(n12_rxd2, b12, "Qh7#", "Checkmate on h7!", nags=[1])

    # Variation 1: 1...Qxg8 2.Rxd8 Bf8 3.R1d7 under 1.Bg8!
    v1_b12 = n12_bg8.board()
    v1_n12, _ = add_san_move(n12_bg8, v1_b12, "Qxg8", "Defends against immediate mate.")
    v1_n12, _ = add_san_move(v1_n12, v1_b12, "Rxd8", "White wins the rook.")
    v1_n12, _ = add_san_move(v1_n12, v1_b12, "Bf8", "Bishop blocks.")
    v1_n12, _ = add_san_move(v1_n12, v1_b12, "R1d7", "White has a decisive material and positional advantage (+-).", nags=[18])

    # Variation 2: 1...Kxg8 2.Rxd8 under 1.Bg8!
    v2_b12 = n12_bg8.board()
    v2_n12, _ = add_san_move(n12_bg8, v2_b12, "Kxg8", "Captures the bishop.")
    v2_n12, _ = add_san_move(v2_n12, v2_b12, "Rxd8", "White wins the queen due to the absolute pin (+-).", nags=[18])

    games.append(g12)

    return games


def get_all_ch07_games():
    theory = build_ch07_theory()
    book = build_ch07_book_exercises()
    lichess = process_lichess_exercises(
        "chapters/yusupov_fundamentals_1/Chapter07_The_discovered_attack/lichess_exercises.json",
        7,
        "The Discovered Attack"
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
    theory, book_ex, lic_ex = get_all_ch07_games()
    all_games = theory + book_ex + lic_ex

    print(f"Chapter 7: {len(theory)} Theory + {len(book_ex)} Book + {len(lic_ex)} Lichess = {len(all_games)} Total")
    assert len(theory) == 10, f"Expected 10 theory, got {len(theory)}"
    assert len(book_ex) == 12, f"Expected 12 book, got {len(book_ex)}"
    assert len(lic_ex) == 24, f"Expected 24 lichess, got {len(lic_ex)}"
    assert len(all_games) == 46, f"Expected 46 total, got {len(all_games)}"

    # 1. Master Chapter PGN in chapters/
    write_pgn_file("chapters/yusupov_fundamentals_1/Chapter07_The_discovered_attack/Chapter07_The_discovered_attack.pgn", all_games)

    # 2. Database Chapter PGN
    write_pgn_file("PGN Database/yusupov_fundamentals_1/Chapter07_The_discovered_attack.pgn", all_games)

    # 3. Submodule: Theory
    write_pgn_file("PGN Database/yusupov_fundamentals_1/modules/Chapter07_Theory.pgn", theory)

    # 4. Submodule: Book Exercises
    write_pgn_file("PGN Database/yusupov_fundamentals_1/modules/Chapter07_Book_Exercises.pgn", book_ex)

    # 5. Submodule: Lichess Exercises
    write_pgn_file("PGN Database/yusupov_fundamentals_1/modules/Chapter07_Lichess_Exercises.pgn", lic_ex)

    print("ALL CHAPTER 7 PGN FILES SYNCHRONIZED SUCCESSFULLY!")
