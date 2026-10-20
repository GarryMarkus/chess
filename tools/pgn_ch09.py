"""
Chapter 9: Mate in Two Moves - Complete PGN Generator
Theory (9-1 to 9-8), Book Exercises (9-1 to 9-12), and Lichess Exercises (24)
Fully aligned with Curriculum Standards:
- Zero moves in comments (all lines branched as real PGN variations)
- Standardized headers (no Chapter tags, no author names, no Chapter XX: prefixes)
- Root comments with clear pedagogy and starting diagram notices for FEN games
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


def build_ch09_theory():
    games = []

    # ----------------------------------------------------
    # Diag 9-1: S. Loyd 1859
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Mate in Two Moves - Example 01",
            "Site": "Chess Study",
            "Date": "1859.??.??",
            "Round": "9.01",
            "White": "S. Loyd",
            "Black": "Study",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Calculating Short Variations & Absolute Zugzwang"
        },
        fen="2brrb2/p7/p7/7Q/1p1kpPp1/1P1pN1P1/3K4/8 w - - 0 1",
        comment=(
            "Mate in Two Moves: Calculating Short Variations & Absolute Zugzwang. Composed by S. Loyd (1859).\n"
            "Position given as a starting diagram.\n\n"
            "The aim of this lesson is to improve your calculation of short variations. "
            "It is more important to find a lot of options in the first few moves than to calculate long variations. "
            "Most mistakes occur in the early moves in variations. What is the use of calculating a long and correct "
            "variation if your opponent has a much better reply on move one?\n\n"
            "You must develop your skill at calculating short variations, while at the same time taking into account "
            "the possibilities available to your opponent. This skill should reduce blunders. Exercises with mate in "
            "two moves are very well suited for training in the art of calculating short variations with great accuracy.\n\n"
            "In problems of mate in two moves, White often does not win by an immediate check. Instead, the solution "
            "frequently begins with a quiet, subtle key move that places the opponent into complete zugzwang."
        )
    )
    b1 = g1.board()
    n1_qa5, _ = add_san_move(
        g1, b1, "Qa5!",
        "White puts Black in absolute zugzwang! Black has no checks and every single legal move allows immediate mate on move two.",
        csl=["Ga5", "Rd4"], cal=["a5d5", "e3f5"], nags=[1]
    )

    # Mainline: 1...Bd7 2.Qd5#
    b1_main = b1.copy()
    n1_bd7, _ = add_san_move(n1_qa5, b1_main, "Bd7", "The bishop steps to d7.")
    n1_qd5, _ = add_san_move(
        n1_bd7, b1_main, "Qd5#",
        "Checkmate by the queen.\n\n"
        "Coach's Note: When calculating short variations, do not merely ask 'What is the threat?' "
        "Ask first: 'What can the opponent do in response?' In zugzwang positions, any move Black plays "
        "fatally surrenders control of a key square or opens a decisive line for White's pieces.",
        csl=["Rd4"]
    )

    # Sidelines for all remaining 14 legal moves:
    diag1_sidelines = [
        ("Be6", "Qe5#", "Blocking the e-file."),
        ("Bf5", "Nxf5#", "Counter-attacking the knight."),
        ("Bb7", "Nf5#", "Bishop to b7."),
        ("Be7", "Qe5#", "Bishop retreats to e7."),
        ("Bd6", "Qd5#", "Bishop to d6."),
        ("Bc5", "Qa1#", "Controlling the a1-h8 diagonal, but surrendering the long diagonal to White's queen."),
        ("Bg7", "Qxb4#", "Bishop steps to g7, surrendering defense of b4."),
        ("Bh6", "Qxb4#", "Bishop steps to h6, surrendering defense of b4."),
        ("Rd7", "Nf5#", "Rook steps to d7."),
        ("Rd6", "Qxb4#", "Rook steps to d6, removing guard from b4."),
        ("Rd5", "Qxd5#", "Interposing the rook on d5."),
        ("Re7", "Qxb4#", "Rook steps to e7."),
        ("Re6", "Nf5#", "Rook steps to e6."),
        ("Re5", "Qxe5#", "Interposing the rook on e5."),
    ]
    for b_move, w_move, expl in diag1_sidelines:
        b_sub = b1.copy()
        n_b, _ = add_san_move(n1_qa5, b_sub, b_move, expl)
        add_san_move(n_b, b_sub, w_move, "Checkmate.")

    games.append(g1)

    # ----------------------------------------------------
    # Diag 9-2: J. Abbott 1902
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Mate in Two Moves - Example 02",
            "Site": "Chess Study",
            "Date": "1902.??.??",
            "Round": "9.02",
            "White": "J. Abbott",
            "Black": "Study",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Cornering the King"
        },
        fen="8/7B/5Q2/6p1/6k1/8/5K2/8 w - - 0 1",
        comment=(
            "Cornering the King. Composed by J. Abbott (1902).\n"
            "Position given as a starting diagram.\n\n"
            "Positions with few pieces are basically simpler, but it often happens that, "
            "even after thinking for a long time, one does not see the solution. "
            "When that happens, you have to check out every possible move."
        )
    )
    b2 = g2.board()
    n2_qh8, _ = add_san_move(
        g2, b2, "Qh8!",
        "A quiet retreat to the far corner of the board! From h8, the queen covers the d4 escape "
        "while unleashing the bishop to seal the king's fate.",
        csl=["Gh8"], cal=["h8d4", "h7f5"], nags=[1]
    )

    # Mainline: 1...Kf4 2.Qd4#
    b2_main = b2.copy()
    n2_kf4, _ = add_san_move(n2_qh8, b2_main, "Kf4", "King ventures forward into the center.")
    n2_qd4, _ = add_san_move(n2_kf4, b2_main, "Qd4#", "Checkmate by the centralized queen.")

    # Sidelines:
    diag2_sidelines = [
        ("Kh5", "Bf5#", "King retreats to the h-file."),
        ("Kh3", "Bf5#", "King steps toward White's camp."),
        ("Kh4", "Bf5#", "King steps to h4."),
    ]
    for b_move, w_move, expl in diag2_sidelines:
        b_sub = b2.copy()
        n_b, _ = add_san_move(n2_qh8, b_sub, b_move, expl)
        add_san_move(n_b, b_sub, w_move, "Checkmate.")

    games.append(g2)

    # ----------------------------------------------------
    # Diag 9-3: Y. Afek 1978
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Mate in Two Moves - Example 03",
            "Site": "Chess Study",
            "Date": "1978.??.??",
            "Round": "9.03",
            "White": "Y. Afek",
            "Black": "Study",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Anticipating Underpromotion"
        },
        fen="8/8/8/4Q3/8/6R1/2n1pkBK/8 w - - 0 1",
        comment=(
            "Anticipating Underpromotion. Composed by Y. Afek (1978).\n"
            "Position given as a starting diagram.\n\n"
            "To find the solutions here, you need a little imagination (or a lot of patience). "
            "In tactical calculation, underpromotions to a knight or bishop are often the defender's stubbornest "
            "resource to deliver check or escape mate. A master calculator foresees and neutralizes every promotion "
            "option beforehand."
        )
    )
    b3 = g3.board()
    n3_rd3, _ = add_san_move(
        g3, b3, "Rd3!",
        "White controls the third rank and prepares mate against all replies, keeping an eye on the second rank.",
        csl=["Gd3"], cal=["d3d2", "e5g3"], nags=[1]
    )

    # Mainline: 1...Ke1 2.Qg3#
    b3_main = b3.copy()
    n3_ke1, _ = add_san_move(n3_rd3, b3_main, "Ke1", "King tries to escape to e1.")
    n3_qg3, _ = add_san_move(
        n3_ke1, b3_main, "Qg3#",
        "Checkmate by the queen.\n\n"
        "Coach's Note: Never assume your opponent will only promote to a queen! Foresee every underpromotion "
        "possibility beforehand."
    )

    # Sidelines:
    diag3_sidelines = [
        ("Ne3", "Qg3#", "Knight blocks e3."),
        ("e1=N", "Rd2#", "Tricky underpromotion to knight! White mates with the rook."),
        ("e1=Q", "Rf3#", "Promoting to queen allows rook mate."),
        ("e1=R", "Rf3#", "Underpromotion to rook allows rook mate."),
        ("e1=B", "Rf3#", "Underpromotion to bishop allows rook mate."),
    ]
    for b_move, w_move, expl in diag3_sidelines:
        b_sub = b3.copy()
        n_b, _ = add_san_move(n3_rd3, b_sub, b_move, expl)
        add_san_move(n_b, b_sub, w_move, "Checkmate.")

    games.append(g3)

    # ----------------------------------------------------
    # Diag 9-4: A. Gurvitch 1959
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Mate in Two Moves - Example 04",
            "Site": "Chess Study",
            "Date": "1959.??.??",
            "Round": "9.04",
            "White": "A. Gurvitch",
            "Black": "Study",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Discovered Batteries & King Unmasking"
        },
        fen="7R/K7/8/k7/Pp6/1r6/8/8 w - - 0 1",
        comment=(
            "Discovered Batteries & King Unmasking. Composed by A. Gurvitch (1959).\n"
            "Position given as a starting diagram.\n\n"
            "Unmasking batteries provide some of the most aesthetic and forceful checkmating patterns in chess. "
            "Moving a king or piece off a line unleashes decisive discovered checks from behind."
        )
    )
    b4 = g4.board()
    n4_ra8, _ = add_san_move(
        g4, b4, "Ra8!",
        "Setting up an unmasking file battery along the a-file.",
        csl=["Ga8"], cal=["h8a8", "a7b6", "a7b7"], nags=[1]
    )

    # Mainline: 1...Kxa4 2.Kb6#
    b4_main = b4.copy()
    n4_kxa4, _ = add_san_move(n4_ra8, b4_main, "Kxa4", "King captures the pawn.")
    n4_kb6, _ = add_san_move(
        n4_kxa4, b4_main, "Kb6#",
        "Discovered checkmate by the king unmasking the rook!\n\n"
        "Coach's Note: In endings and small-board tactics, the king is not merely a piece to be hidden; "
        "when positioned in front of a rook or queen, a single step by the king unmasks a devastating discovered battery."
    )

    # Sidelines:
    diag4_sidelines = [
        ("Rb1", "Kb7#", "Rook tries a distant retreat. White king steps to b7, unleashing discovered mate!"),
        ("Rb2", "Kb7#", "Rook moves along the second rank."),
        ("Rc3", "Kb7#", "Rook moves along the third rank."),
    ]
    for b_move, w_move, expl in diag4_sidelines:
        b_sub = b4.copy()
        n_b, _ = add_san_move(n4_ra8, b_sub, b_move, expl)
        add_san_move(n_b, b_sub, w_move, "Checkmate.")

    games.append(g4)

    # ----------------------------------------------------
    # Diag 9-5: V. Chepizhny 1987
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Mate in Two Moves - Example 05",
            "Site": "Chess Study",
            "Date": "1987.??.??",
            "Round": "9.05",
            "White": "V. Chepizhny",
            "Black": "Study",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "First-Rank Battery & Knight Domination"
        },
        fen="8/8/8/8/8/3n1N2/8/3Q1K1k w - - 0 1",
        comment=(
            "First-Rank Battery & Knight Domination. Composed by V. Chepizhny (1987).\n"
            "Position given as a starting diagram.\n\n"
            "White's queen on d1 and king on f1 form a unique horizontal battery. "
            "White can reposition the queen to unmask decisive checks."
        )
    )
    b5 = g5.board()
    n5_qb1, _ = add_san_move(
        g5, b5, "Qb1!",
        "White constructs a first-rank horizontal battery between queen and king! "
        "Black's knight is dominated: five moves allow discovered mate on the first rank, "
        "and three allow mate on the h-file.",
        csl=["Gb1", "Gf1"], cal=["d1b1", "f1f2", "b1h7"], nags=[1]
    )

    # Mainline: 1...Nf4 2.Kf2#
    b5_main = b5.copy()
    n5_nf4, _ = add_san_move(n5_qb1, b5_main, "Nf4", "Knight tries f4.")
    n5_kf2, _ = add_san_move(n5_nf4, b5_main, "Kf2#", "Discovered mate by the king unmasking the queen.")

    # Sidelines:
    diag5_sidelines = [
        ("Ne5", "Kf2#", "Knight tries e5."),
        ("Nc5", "Kf2#", "Knight tries c5."),
        ("Nb4", "Kf2#", "Knight tries b4."),
        ("Nf2", "Kxf2#", "Knight checks on f2, but king captures with mate."),
        ("Nb2", "Qh7#", "Knight interposes on b2, but allows mate on the h-file!"),
        ("Nc1", "Qh7#", "Knight interposes on c1."),
        ("Ne1", "Qh7#", "Knight interposes on e1."),
    ]
    for b_move, w_move, expl in diag5_sidelines:
        b_sub = b5.copy()
        n_b, _ = add_san_move(n5_qb1, b_sub, b_move, expl)
        add_san_move(n_b, b_sub, w_move, "Checkmate.")

    games.append(g5)

    # ----------------------------------------------------
    # Diag 9-6: S. Loyd 1881
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Mate in Two Moves - Example 06",
            "Site": "Chess Study",
            "Date": "1881.??.??",
            "Round": "9.06",
            "White": "S. Loyd",
            "Black": "Study",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Queen Triangulation"
        },
        fen="8/8/7p/4K1kb/8/7R/7Q/8 w - - 0 1",
        comment=(
            "Queen Triangulation. Composed by S. Loyd (1881).\n"
            "Position given as a starting diagram.\n\n"
            "Coordinating pieces across long distances often requires unexpected geometric shifts. "
            "The queen can switch diagonally or horizontally to construct devastating mating nets."
        )
    )
    b6 = g6.board()
    n6_qa2, _ = add_san_move(
        g6, b6, "Qa2!",
        "A stunning retreat to the long diagonal! From a2, the queen simultaneously targets the g8 and g2 mating squares.",
        csl=["Ga2"], cal=["h2a2", "a2g8", "a2g2"], nags=[1]
    )

    # Mainline: 1...Bg4 2.Qg8#
    b6_main = b6.copy()
    n6_bg4, _ = add_san_move(n6_qa2, b6_main, "Bg4", "Bishop blocks g4.")
    n6_qg8, _ = add_san_move(n6_bg4, b6_main, "Qg8#", "Checkmate on the back rank.")

    # Sidelines:
    diag6_sidelines = [
        ("Bf3", "Qg8#", "Bishop blocks f3."),
        ("Be2", "Qg8#", "Bishop blocks e2."),
        ("Bd1", "Qg8#", "Bishop retreats to d1."),
        ("Bg6", "Qg2#", "Bishop retreats to g6."),
        ("Bf7", "Qg2#", "Bishop retreats to f7."),
        ("Be8", "Qg2#", "Bishop retreats to e8."),
        ("Kg6", "Qg8#", "King steps to g6."),
        ("Kg4", "Qg2#", "King steps to g4."),
    ]
    for b_move, w_move, expl in diag6_sidelines:
        b_sub = b6.copy()
        n_b, _ = add_san_move(n6_qa2, b_sub, b_move, expl)
        add_san_move(n_b, b_sub, w_move, "Checkmate.")

    games.append(g6)

    # ----------------------------------------------------
    # Diag 9-7: S. Schett 1881
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Mate in Two Moves - Example 07",
            "Site": "Chess Study",
            "Date": "1881.??.??",
            "Round": "9.07",
            "White": "S. Schett",
            "Black": "Study",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Sacrificial Deflection"
        },
        fen="8/1Q6/8/1p6/Np6/Nk6/8/1K6 w - - 0 1",
        comment=(
            "Sacrificial Deflection. Composed by S. Schett (1881).\n"
            "Position given as a starting diagram.\n\n"
            "White offers the queen on an undefended square to shatter Black's pawn blockade."
        )
    )
    b7 = g7.board()
    n7_qa6, _ = add_san_move(
        g7, b7, "Qa6!",
        "White offers the queen to break the blockade! Whether Black takes the knight on a3, "
        "takes the queen, or takes on a4, checkmate is instant.",
        csl=["Ga6", "Ra3"], cal=["b7a6", "a4c5", "a6b5"], nags=[1]
    )

    # Mainline: 1...Kxa3 2.Nc5#
    b7_main = b7.copy()
    n7_kxa3, _ = add_san_move(n7_qa6, b7_main, "Kxa3", "King captures the knight.")
    n7_nc5, _ = add_san_move(n7_kxa3, b7_main, "Nc5#", "Checkmate by the discovered knight attack.")

    # Sidelines:
    diag7_sidelines = [
        ("bxa3", "Qxb5#", "Pawn takes queen, allowing queen mate on b5."),
        ("bxa4", "Qd3#", "Pawn takes knight, allowing queen mate on d3."),
    ]
    for b_move, w_move, expl in diag7_sidelines:
        b_sub = b7.copy()
        n_b, _ = add_san_move(n7_qa6, b_sub, b_move, expl)
        add_san_move(n_b, b_sub, w_move, "Checkmate.")

    games.append(g7)

    # ----------------------------------------------------
    # Diag 9-8: M. Lokker 1967
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "Mate in Two Moves - Example 08",
            "Site": "Chess Study",
            "Date": "1967.??.??",
            "Round": "9.08",
            "White": "M. Lokker",
            "Black": "Study",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Knight Domination & Test Instructions"
        },
        fen="8/8/8/k1P5/N6Q/8/2n1B3/7K w - - 0 1",
        comment=(
            "Knight Domination & Test Instructions. Composed by M. Lokker (1967).\n"
            "Position given as a starting diagram.\n\n"
            "White combines piece repositioning with complete domination of the opponent's counterplay.\n\n"
            "Test Instructions:\n"
            "In all the positions in the test, you have to find mate in two moves. There is only one single way "
            "to achieve mate in two moves. Check out all your opponent's replies with great care! In your solution "
            "you must calculate and write down all possible replies for your opponent.\n"
            "1. Scan Black's flight squares and counter-checks.\n"
            "2. Search for quiet key moves: zugzwang, battery setups, or unpins.\n"
            "3. Calculate every defensive reply.\n"
            "4. Verify legality and king safety."
        )
    )
    b8 = g8.board()
    n8_nb2, _ = add_san_move(
        g8, b8, "Nb2!",
        "White repositions the knight to cover critical escape squares while pinning down Black's defensive knight.",
        csl=["Gb2"], cal=["a4b2", "h4d8", "h4e1"], nags=[1]
    )

    # Mainline: 1...Nb4 2.Qd8#
    b8_main = b8.copy()
    n8_nb4, _ = add_san_move(n8_nb2, b8_main, "Nb4", "Knight moves to b4.")
    n8_qd8, _ = add_san_move(n8_nb4, b8_main, "Qd8#", "Checkmate on d8.")

    # Sidelines:
    diag8_sidelines = [
        ("Nd4", "Qe1#", "Knight moves to d4, allowing queen mate on e1."),
        ("Ne3", "Qa4#", "Knight moves to e3, allowing queen mate on a4."),
        ("Ne1", "Qa4#", "Knight moves to e1."),
        ("Na3", "Qa4#", "Knight moves to a3."),
        ("Na1", "Qa4#", "Knight moves to a1."),
    ]
    for b_move, w_move, expl in diag8_sidelines:
        b_sub = b8.copy()
        n_b, _ = add_san_move(n8_nb2, b_sub, b_move, expl)
        add_san_move(n_b, b_sub, w_move, "Checkmate.")

    games.append(g8)

    return games


def build_ch09_book_exercises():
    games = []

    # ----------------------------------------------------
    # Ex 9-1: A. Grin 1964
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Mate in Two Moves - Exercise 01",
            "Site": "Chess Study",
            "Date": "1964.??.??",
            "Round": "9.09",
            "White": "White to move",
            "Black": "Exercise 9-1",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="7Q/1b5P/8/8/6R1/8/8/K6k w - - 0 1",
        comment=(
            "EXERCISE 9-1 (1 point)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and mate in two moves.\n"
            "Target: Find the single correct key move and calculate all defensive replies."
        )
    )
    b1 = g1.board()
    n1_qa8, _ = add_san_move(
        g1, b1, "Qa8!",
        "Quiet queen retreat along the diagonal, pinning and dominating the bishop! (1 point).",
        csl=["Ga8"], cal=["h8a8", "h7h8"], nags=[1]
    )

    # Mainline: 1...Bg2 2.Qxg2#
    b1_main = b1.copy()
    n1_bg2, _ = add_san_move(n1_qa8, b1_main, "Bg2", "Bishop blocks g2.")
    add_san_move(n1_bg2, b1_main, "Qxg2#", "Checkmate.")

    # Sidelines:
    ex1_sidelines = [
        ("Bxa8", "h8=Q#", "Bishop captures queen, but the pawn promotes with mate."),
        ("Bc6", "h8=Q#", "Bishop retreats along diagonal."),
        ("Bd5", "h8=Q#", "Bishop retreats."),
        ("Be4", "h8=Q#", "Bishop steps to e4."),
        ("Bf3", "h8=Q#", "Bishop steps to f3."),
        ("Kh2", "h8=Q#", "King steps to h2."),
    ]
    for b_move, w_move, expl in ex1_sidelines:
        b_sub = b1.copy()
        n_b, _ = add_san_move(n1_qa8, b_sub, b_move, expl)
        add_san_move(n_b, b_sub, w_move, "Checkmate.")

    games.append(g1)

    # ----------------------------------------------------
    # Ex 9-2: L. Talaber 1932
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Mate in Two Moves - Exercise 02",
            "Site": "Chess Study",
            "Date": "1932.??.??",
            "Round": "9.10",
            "White": "White to move",
            "Black": "Exercise 9-2",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="8/8/3B4/8/8/3Pk1p1/2K3Q1/8 w - - 0 1",
        comment=(
            "EXERCISE 9-2 (1 point)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and mate in two moves.\n"
            "Target: Find the single correct key move and calculate all defensive replies."
        )
    )
    b2 = g2.board()
    n2_be7, _ = add_san_move(
        g2, b2, "Be7!",
        "Cutting off the king's retreat squares! (1 point).",
        csl=["Ge7"], cal=["d6e7", "g2e4"], nags=[1]
    )

    # Mainline: 1...Kf4 2.Qe4#
    b2_main = b2.copy()
    n2_kf4, _ = add_san_move(n2_be7, b2_main, "Kf4", "King tries to flee to f4.")
    add_san_move(n2_kf4, b2_main, "Qe4#", "Checkmate.")

    # Sideline:
    b_sub = b2.copy()
    n_b, _ = add_san_move(n2_be7, b_sub, "Kd4", "King tries to flee to d4.")
    add_san_move(n_b, b_sub, "Qe4#", "Checkmate.")

    games.append(g2)

    # ----------------------------------------------------
    # Ex 9-3: E. Szentgyörgyi 1928
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Mate in Two Moves - Exercise 03",
            "Site": "Chess Study",
            "Date": "1928.??.??",
            "Round": "9.11",
            "White": "White to move",
            "Black": "Exercise 9-3",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="8/8/8/8/8/2N1p1K1/6B1/2B1r1k1 w - - 0 1",
        comment=(
            "EXERCISE 9-3 (1 point)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and mate in two moves.\n"
            "Target: Find the single correct key move and calculate all defensive replies."
        )
    )
    b3 = g3.board()
    n3_ba3, _ = add_san_move(
        g3, b3, "Ba3!",
        "Unmasking the c1-square and preparing the mating net! (1 point).",
        csl=["Ga3"], cal=["c1a3", "a3c5"], nags=[1]
    )

    # Mainline: 1...e2 2.Bc5#
    b3_main = b3.copy()
    n3_e2, _ = add_san_move(n3_ba3, b3_main, "e2", "Pawn advance.")
    add_san_move(n3_e2, b3_main, "Bc5#", "Checkmate.")

    # Sidelines:
    ex3_sidelines = [
        ("Re2", "Nxe2#", "Rook steps to e2."),
        ("Rf1", "Ne2#", "Rook steps to f1."),
        ("Rc1", "Ne2#", "Rook captures bishop on c1."),
        ("Rb1", "Ne2#", "Rook moves along the first rank."),
        ("Ra1", "Ne2#", "Rook moves along the first rank."),
    ]
    for b_move, w_move, expl in ex3_sidelines:
        b_sub = b3.copy()
        n_b, _ = add_san_move(n3_ba3, b_sub, b_move, expl)
        add_san_move(n_b, b_sub, w_move, "Checkmate.")

    games.append(g3)

    # ----------------------------------------------------
    # Ex 9-4: T. Schönberger 1925
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Mate in Two Moves - Exercise 04",
            "Site": "Chess Study",
            "Date": "1925.??.??",
            "Round": "9.12",
            "White": "White to move",
            "Black": "Exercise 9-4",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="8/8/8/8/8/5K2/1QBk4/8 w - - 0 1",
        comment=(
            "EXERCISE 9-4 (1 point)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and mate in two moves.\n"
            "Target: Find the single correct key move and calculate all defensive replies."
        )
    )
    b4 = g4.board()
    n4_ba4, _ = add_san_move(
        g4, b4, "Ba4+!",
        "Discovered check driving the king! (1 point).",
        csl=["Ga4"], cal=["c2a4", "a4b5"], nags=[1]
    )

    # Mainline: 1...Kd3 2.Bb5#
    b4_main = b4.copy()
    n4_kd3, _ = add_san_move(n4_ba4, b4_main, "Kd3", "King steps to d3.")
    add_san_move(n4_kd3, b4_main, "Bb5#", "Checkmate.")

    # Sideline:
    b_sub = b4.copy()
    n_b, _ = add_san_move(n4_ba4, b_sub, "Ke1", "King steps to e1.")
    add_san_move(n_b, b_sub, "Qe2#", "Checkmate.")

    games.append(g4)

    # ----------------------------------------------------
    # Ex 9-5: A. Lebedev 1929
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Mate in Two Moves - Exercise 05",
            "Site": "Chess Study",
            "Date": "1929.??.??",
            "Round": "9.13",
            "White": "White to move",
            "Black": "Exercise 9-5",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="B1n5/5RK1/4k3/4p3/8/8/8/3R4 w - - 0 1",
        comment=(
            "EXERCISE 9-5 (1 point)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and mate in two moves.\n"
            "Target: Find the single correct key move and calculate all defensive replies."
        )
    )
    b5 = g5.board()
    n5_be4, _ = add_san_move(
        g5, b5, "Be4!",
        "Centralizing the bishop to seal the mating net! (1 point).",
        csl=["Ge4"], cal=["a8e4", "f7f6"], nags=[1]
    )

    # Mainline: 1...Ne7 2.Rf6#
    b5_main = b5.copy()
    n5_ne7, _ = add_san_move(n5_be4, b5_main, "Ne7", "Knight blocks on e7.")
    add_san_move(n5_ne7, b5_main, "Rf6#", "Checkmate.")

    # Sidelines:
    ex5_sidelines = [
        ("Nd6", "Bd5#", "Knight moves to d6."),
        ("Nb6", "Bf5#", "Knight moves to b6."),
        ("Na7", "Bf5#", "Knight moves to a7."),
    ]
    for b_move, w_move, expl in ex5_sidelines:
        b_sub = b5.copy()
        n_b, _ = add_san_move(n5_be4, b_sub, b_move, expl)
        add_san_move(n_b, b_sub, w_move, "Checkmate.")

    games.append(g5)

    # ----------------------------------------------------
    # Ex 9-6: D. Uljanov 1909
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Mate in Two Moves - Exercise 06",
            "Site": "Chess Study",
            "Date": "1909.??.??",
            "Round": "9.14",
            "White": "White to move",
            "Black": "Exercise 9-6",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="2nR4/Q3b3/8/1Pppk3/8/2P2K1B/8/8 w - - 0 1",
        comment=(
            "EXERCISE 9-6 (1 point)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and mate in two moves.\n"
            "Target: Find the single correct key move and calculate all defensive replies."
        )
    )
    b6 = g6.board()
    n6_rd6, _ = add_san_move(
        g6, b6, "Rd6!",
        "Decisive rook sacrifice threatening mate on e6! (1 point).",
        csl=["Gd6"], cal=["d8d6", "d6e6"], nags=[1]
    )

    # Mainline: 1...Nxa7 2.Re6#
    b6_main = b6.copy()
    n6_nxa7, _ = add_san_move(n6_rd6, b6_main, "Nxa7", "Knight captures queen.")
    add_san_move(n6_nxa7, b6_main, "Re6#", "Checkmate.")

    # Sidelines:
    ex6_sidelines = [
        ("Nb6", "Qxe7#", "Knight moves to b6."),
        ("Nxd6", "Qxe7#", "Knight captures rook."),
        ("Kxd6", "Qb8#", "King captures rook."),
        ("Bxd6", "Qg7#", "Bishop captures rook."),
        ("Bf6", "Re6#", "Bishop steps to f6."),
        ("Bd8", "Re6#", "Bishop steps to d8."),
        ("c4", "Re6#", "Pawn advance c4."),
        ("d4", "Qxc5#", "Pawn advance d4."),
    ]
    for b_move, w_move, expl in ex6_sidelines:
        b_sub = b6.copy()
        n_b, _ = add_san_move(n6_rd6, b_sub, b_move, expl)
        add_san_move(n_b, b_sub, w_move, "Checkmate.")

    games.append(g6)

    # ----------------------------------------------------
    # Ex 9-7: A. Bottachi 1921
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Mate in Two Moves - Exercise 07",
            "Site": "Chess Study",
            "Date": "1921.??.??",
            "Round": "9.15",
            "White": "White to move",
            "Black": "Exercise 9-7",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="k7/P7/1P1NpP2/1p2q3/4NR2/5B2/4K3/8 w - - 0 1",
        comment=(
            "EXERCISE 9-7 (1 point)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and mate in two moves.\n"
            "Target: Find the single correct key move and calculate all defensive replies."
        )
    )
    b7 = g7.board()
    n7_rg4, _ = add_san_move(
        g7, b7, "Rg4!",
        "Rook slides along the 4th rank, threatening mate on g8! (1 point).",
        csl=["Gg4"], cal=["f4g4", "g4g8"], nags=[1]
    )

    # Mainline: 1...b4 2.Rg8#
    b7_main = b7.copy()
    n7_b4, _ = add_san_move(n7_rg4, b7_main, "b4", "Pawn push b4.")
    add_san_move(n7_b4, b7_main, "Rg8#", "Checkmate.")

    # Sidelines (Queen defense options):
    ex7_sidelines = [
        ("Qd5", "Rg8#", "Queen to d5."),
        ("Qc5", "Nxc5#", "Queen to c5."),
        ("Qf5", "Rg8#", "Queen to f5."),
        ("Qg5", "Nxg5#", "Queen to g5."),
        ("Qh5", "Ng5#", "Queen to h5."),
        ("Qxd6", "Nxd6#", "Queen captures knight on d6."),
        ("Qxf6", "Nxf6#", "Queen captures pawn on f6."),
        ("Qf4", "Rg8#", "Queen to f4."),
        ("Qg3", "Nxg3#", "Queen to g3."),
        ("Qh2+", "Nf2#", "Queen check on h2."),
        ("Qxe4+", "Bxe4#", "Queen captures knight on e4."),
        ("Qd4", "Rg8#", "Queen to d4."),
        ("Qc3", "Nxc3#", "Queen to c3."),
        ("Qb2+", "Nd2#", "Queen check on b2."),
        ("Qa1", "Rg8#", "Queen to a1."),
    ]
    for b_move, w_move, expl in ex7_sidelines:
        b_sub = b7.copy()
        n_b, _ = add_san_move(n7_rg4, b_sub, b_move, expl)
        add_san_move(n_b, b_sub, w_move, "Checkmate.")

    games.append(g7)

    # ----------------------------------------------------
    # Ex 9-8: H. Bettman 1923
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "Mate in Two Moves - Exercise 08",
            "Site": "Chess Study",
            "Date": "1923.??.??",
            "Round": "9.16",
            "White": "White to move",
            "Black": "Exercise 9-8",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="br1n4/BkP2n2/2R5/3R4/8/K2B4/8/8 w - - 0 1",
        comment=(
            "EXERCISE 9-8 (1 point)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and mate in two moves.\n"
            "Target: Find the single correct key move and calculate all defensive replies."
        )
    )
    b8 = g8.board()
    n8_rd7, _ = add_san_move(
        g8, b8, "Rd7!",
        "Cutting off the black pieces and setting up promotion threats! (1 point).",
        csl=["Gd7"], cal=["d5d7", "c7b8"], nags=[1]
    )

    # Mainline: 1...Kxc6 2.cxb8=N#
    b8_main = b8.copy()
    n8_kxc6, _ = add_san_move(n8_rd7, b8_main, "Kxc6", "King captures rook.")
    add_san_move(n8_kxc6, b8_main, "cxb8=N#", "Underpromotion to knight delivers checkmate!")

    # Sidelines:
    ex8_sidelines = [
        ("Kc8", "cxd8=Q#", "King steps to c8."),
        ("Kxa7", "c8=N#", "King captures bishop."),
        ("Rc8", "cxd8=N#", "Rook interposes on c8."),
        ("Nxc6", "cxb8=Q#", "Knight captures rook."),
        ("Ne6", "c8=Q#", "Knight moves to e6."),
        ("Nh6", "c8=Q#", "Knight moves to h6."),
        ("Nd6", "cxd8=N#", "Knight moves to d6."),
    ]
    for b_move, w_move, expl in ex8_sidelines:
        b_sub = b8.copy()
        n_b, _ = add_san_move(n8_rd7, b_sub, b_move, expl)
        add_san_move(n_b, b_sub, w_move, "Checkmate.")

    games.append(g8)

    # ----------------------------------------------------
    # Ex 9-9: G. Wennik 1918
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "Mate in Two Moves - Exercise 09",
            "Site": "Chess Study",
            "Date": "1918.??.??",
            "Round": "9.17",
            "White": "White to move",
            "Black": "Exercise 9-9",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="5Q2/3N4/2K1k2r/7b/4P3/8/8/8 w - - 0 1",
        comment=(
            "EXERCISE 9-9 (1 point)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and mate in two moves.\n"
            "Target: Find the single correct key move and calculate all defensive replies."
        )
    )
    b9 = g9.board()
    n9_kc7, _ = add_san_move(
        g9, b9, "Kc7!",
        "King walks into the fray to create complete zugzwang! (1 point).",
        csl=["Gc7"], cal=["c6c7", "f8e8"], nags=[1]
    )

    # Mainline: 1...Bg4 2.Qe8#
    b9_main = b9.copy()
    n9_bg4, _ = add_san_move(n9_kc7, b9_main, "Bg4", "Bishop tries g4.")
    add_san_move(n9_bg4, b9_main, "Qe8#", "Checkmate.")

    # Sidelines:
    ex9_sidelines = [
        ("Bf3", "Qe8#", "Bishop tries f3."),
        ("Be2", "Qe8#", "Bishop tries e2."),
        ("Bd1", "Qe8#", "Bishop tries d1."),
        ("Be8", "Qxe8#", "Bishop steps to e8."),
        ("Bg6", "Qf6#", "Bishop retreats to g6."),
        ("Bf7", "Qd6#", "Bishop retreats to f7."),
        ("Rg6", "Qe8#", "Rook moves to g6."),
        ("Rf6", "Qxf6#", "Rook checks on f6."),
        ("Rh7", "Qf6#", "Rook steps to h7."),
        ("Rh8", "Qf6#", "Rook steps to h8."),
    ]
    for b_move, w_move, expl in ex9_sidelines:
        b_sub = b9.copy()
        n_b, _ = add_san_move(n9_kc7, b_sub, b_move, expl)
        add_san_move(n_b, b_sub, w_move, "Checkmate.")

    games.append(g9)

    # ----------------------------------------------------
    # Ex 9-10: W. Speckmann
    # ----------------------------------------------------
    g10 = create_game(
        headers={
            "Event": "Mate in Two Moves - Exercise 10",
            "Site": "Chess Study",
            "Date": "????.??.??",
            "Round": "9.18",
            "White": "White to move",
            "Black": "Exercise 9-10",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="4Q3/8/8/6rR/4N1k1/4K1p1/8/8 w - - 0 1",
        comment=(
            "EXERCISE 9-10 (1 point)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and mate in two moves.\n"
            "Target: Find the single correct key move and calculate all defensive replies."
        )
    )
    b10 = g10.board()
    n10_qg8, _ = add_san_move(
        g10, b10, "Qg8!",
        "Pinning the black rook along the g-file! (1 point).",
        csl=["Gg8"], cal=["e8g8", "h5g5"], nags=[1]
    )

    # Mainline: 1...Kf5 2.Rxg5#
    b10_main = b10.copy()
    n10_kf5, _ = add_san_move(n10_qg8, b10_main, "Kf5", "King tries f5.")
    add_san_move(n10_kf5, b10_main, "Rxg5#", "Checkmate.")

    # Sidelines:
    ex10_sidelines = [
        ("Kxh5", "Qxg5#", "King captures rook."),
        ("Rxg8", "Nf6#", "Rook captures queen."),
        ("Rg6", "Nf6#", "Rook retreats to g6."),
        ("Rg7", "Nf6#", "Rook retreats to g7."),
        ("g2", "Qxg5#", "Pawn advance."),
    ]
    for b_move, w_move, expl in ex10_sidelines:
        b_sub = b10.copy()
        n_b, _ = add_san_move(n10_qg8, b_sub, b_move, expl)
        add_san_move(n_b, b_sub, w_move, "Checkmate.")

    games.append(g10)

    # ----------------------------------------------------
    # Ex 9-11: S. Loyd 1885
    # ----------------------------------------------------
    g11 = create_game(
        headers={
            "Event": "Mate in Two Moves - Exercise 11",
            "Site": "Chess Study",
            "Date": "1885.??.??",
            "Round": "9.19",
            "White": "White to move",
            "Black": "Exercise 9-11",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="5Q2/5B1k/6r1/6p1/6N1/6K1/8/8 w - - 0 1",
        comment=(
            "EXERCISE 9-11 (1 point)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and mate in two moves.\n"
            "Target: Find the single correct key move and calculate all defensive replies."
        )
    )
    b11 = g11.board()
    n11_qa8, _ = add_san_move(
        g11, b11, "Qa8!",
        "Quiet retreat to create absolute zugzwang! (1 point).",
        csl=["Ga8"], cal=["f8a8", "a8h1"], nags=[1]
    )

    # Mainline: 1...Rg7 2.Qh1#
    b11_main = b11.copy()
    n11_rg7, _ = add_san_move(n11_qa8, b11_main, "Rg7", "Rook steps to g7.")
    add_san_move(n11_rg7, b11_main, "Qh1#", "Checkmate on the h-file.")

    # Sidelines:
    ex11_sidelines = [
        ("Rg8", "Qxg8#", "Rook steps to g8."),
        ("Kg7", "Qg8#", "King steps to g7."),
        ("Rf6", "Qg8#", "Rook steps to f6."),
        ("Re6", "Qg8#", "Rook steps to e6."),
        ("Rd6", "Qg8#", "Rook steps to d6."),
        ("Rc6", "Qg8#", "Rook steps to c6."),
        ("Rb6", "Qg8#", "Rook steps to b6."),
        ("Ra6", "Qg8#", "Rook steps to a6."),
        ("Rh6", "Qg8#", "Rook steps to h6."),
    ]
    for b_move, w_move, expl in ex11_sidelines:
        b_sub = b11.copy()
        n_b, _ = add_san_move(n11_qa8, b_sub, b_move, expl)
        add_san_move(n_b, b_sub, w_move, "Checkmate.")

    games.append(g11)

    # ----------------------------------------------------
    # Ex 9-12: N. Kosolapov 1963
    # ----------------------------------------------------
    g12 = create_game(
        headers={
            "Event": "Mate in Two Moves - Exercise 12",
            "Site": "Chess Study",
            "Date": "1963.??.??",
            "Round": "9.20",
            "White": "White to move",
            "Black": "Exercise 9-12",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="2K4Q/8/2N5/1k6/3B4/8/P6P/8 w - - 0 1",
        comment=(
            "EXERCISE 9-12 (1 point)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and mate in two moves.\n"
            "Target: Find the single correct key move and calculate all defensive replies.\n\n"
            "Scoring Guide:\n"
            "Maximum score: 12 points.\n"
            "11-12 points: Excellent.\n"
            "9-10 points: Good.\n"
            "6-8 points: Pass mark.\n"
            "If you scored less than 6 points, review the theory and retry the exercises."
        )
    )
    b12 = g12.board()
    n12_qh3, _ = add_san_move(
        g12, b12, "Qh3!",
        "Quiet queen retreat along the 3rd rank! (1 point).",
        csl=["Gh3"], cal=["h8h3", "h3d7"], nags=[1]
    )

    # Mainline: 1...Kxc6 2.Qd7#
    b12_main = b12.copy()
    n12_kxc6, _ = add_san_move(n12_qh3, b12_main, "Kxc6", "King captures knight.")
    add_san_move(n12_kxc6, b12_main, "Qd7#", "Checkmate.")

    # Sidelines:
    ex12_sidelines = [
        ("Ka4", "Qb3#", "King tries a4."),
        ("Ka6", "Qd3#", "King tries a6."),
        ("Kc4", "Qb3#", "King tries c4."),
    ]
    for b_move, w_move, expl in ex12_sidelines:
        b_sub = b12.copy()
        n_b, _ = add_san_move(n12_qh3, b_sub, b_move, expl)
        add_san_move(n_b, b_sub, w_move, "Checkmate.")

    games.append(g12)

    return games


def get_all_ch09_games():
    theory = build_ch09_theory()
    book = build_ch09_book_exercises()
    lichess = process_lichess_exercises(
        "chapters/yusupov_fundamentals_1/Chapter09_Mate_in_two_moves/lichess_exercises.json",
        9,
        "Mate in Two Moves"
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
    theory, book_ex, lic_ex = get_all_ch09_games()
    all_games = theory + book_ex + lic_ex

    print(f"Chapter 9: {len(theory)} Theory + {len(book_ex)} Book + {len(lic_ex)} Lichess = {len(all_games)} Total")
    assert len(theory) == 8, f"Expected 8 theory, got {len(theory)}"
    assert len(book_ex) == 12, f"Expected 12 book, got {len(book_ex)}"
    assert len(lic_ex) == 24, f"Expected 24 lichess, got {len(lic_ex)}"
    assert len(all_games) == 44, f"Expected 44 total, got {len(all_games)}"

    # 1. Master Chapter PGN in chapters/
    write_pgn_file("chapters/yusupov_fundamentals_1/Chapter09_Mate_in_two_moves/Chapter09_Mate_in_two_moves.pgn", all_games)

    # 2. Database Chapter PGN
    write_pgn_file("PGN Database/yusupov_fundamentals_1/Chapter09_Mate_in_two_moves.pgn", all_games)

    # 3. Submodule: Theory
    write_pgn_file("PGN Database/yusupov_fundamentals_1/modules/Chapter09_Theory.pgn", theory)

    # 4. Submodule: Book Exercises
    write_pgn_file("PGN Database/yusupov_fundamentals_1/modules/Chapter09_Book_Exercises.pgn", book_ex)

    # 5. Submodule: Lichess Exercises
    write_pgn_file("PGN Database/yusupov_fundamentals_1/modules/Chapter09_Lichess_Exercises.pgn", lic_ex)

    print("ALL CHAPTER 9 PGN FILES SYNCHRONIZED SUCCESSFULLY!")
