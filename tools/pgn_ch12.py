"""
Chapter 12: The Double Attack - Complete PGN Generator (Curriculum Standard Compliant)
Course: Build Up Your Chess 1: The Fundamentals
Course ID: yusupov_fundamentals_1
Total Games: 45 (9 Theory Examples + 12 Book Exercises + 24 Lichess Exercises)
"""

import os
import sys
import json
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


def build_ch12_theory():
    games = []

    # ----------------------------------------------------
    # Diag 12-1: T. Petrosian vs. V. Simagin, Moscow 1956
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "The Double Attack - Example 01",
            "Site": "Moscow",
            "Date": "1956.??.??",
            "Round": "12.01",
            "White": "T. Petrosian",
            "Black": "V. Simagin",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Three Consecutive Double Attacks (Part 1)"
        },
        fen="5k2/p4r1p/3q4/2p1p1N1/P1P5/8/6QB/7K w - - 0 1",
        comment=(
            "The Double Attack: Three Consecutive Double Attacks.\n"
            "Position given as a starting diagram.\n\n"
            "An attack on two or more pieces with a single move is called a double attack. "
            "The most common form is the fork, but there is also the skewer, where two pieces lie on the same line "
            "and the second is attacked through the first.\n\n"
            "A double attack is a very important and effective tactic. It often leads to an immediate win of material, "
            "because the opponent is not able to fend off several threats simultaneously.\n\n"
            "White initiates a brilliant tactical combination featuring three consecutive double attacks."
        ),
        csl=["Gf7", "Gf8"],
        cal=["a8f8", "a8f7"]
    )
    b1 = g1.board()

    # Mainline: 1.Qa8+! Kg7 2.Bxe5+! Qxe5 3.Qh8+! +-
    n1_qa8, _ = add_san_move(
        g1, b1, "Qa8+",
        "The first double attack: checking the black king and simultaneously attacking the unprotected f7-rook!",
        csl=["Gf8", "Gf7"], cal=["a8f8", "a8f7"], nags=[1]
    )

    # Sideline 1...Ke7
    b1_ke7 = n1_qa8.board()
    n_ke7, _ = add_san_move(n1_qa8, b1_ke7, "Ke7", "Stepping forward into immediate queen checks.")
    add_san_move(n_ke7, b1_ke7, "Qxa7+", "White captures the pawn with decisive threats (+-).")

    n1_kg7, _ = add_san_move(n1_qa8, b1, "Kg7")
    n1_bxe5, _ = add_san_move(
        n1_kg7, b1, "Bxe5+!",
        "The second double attack! A bishop fork simultaneously striking king and queen!",
        csl=["Gg7", "Ge5"], cal=["e5g7", "e5d6"], nags=[1]
    )
    n1_qxe5, _ = add_san_move(n1_bxe5, b1, "Qxe5")
    n1_qh8, _ = add_san_move(
        n1_qxe5, b1, "Qh8+!",
        "A lethal queen skewer compelling the black king onto the fatal fork square!",
        csl=["Gh8"], cal=["h8h8"], nags=[3]
    )

    # Resignation branch 3...Kxh8
    b1_kxh8 = n1_qh8.board()
    n_kxh8, _ = add_san_move(n1_qh8, b1_kxh8, "Kxh8")
    add_san_move(
        n_kxh8, b1_kxh8, "Nxf7+",
        "The third and final double attack: a royal fork winning the queen back with a knight advantage (+-)."
    )

    games.append(g1)

    # ----------------------------------------------------
    # Diag 12-2: T. Petrosian vs. V. Simagin (concluded)
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "The Double Attack - Example 02",
            "Site": "Moscow",
            "Date": "1956.??.??",
            "Round": "12.02",
            "White": "T. Petrosian",
            "Black": "V. Simagin",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Three Consecutive Double Attacks (Part 2)"
        },
        fen="7Q/p4rkp/3q4/2p1q1N1/P1P5/8/8/7K b - - 1 3",
        comment=(
            "The Decisive Fork: Moscow 1956.\n"
            "Position given as a starting diagram.\n\n"
            "This position illustrates the skewer setting up the final knight fork."
        ),
        csl=["Gf7", "Ge5", "Gh8"],
        cal=["g5f7", "f7h8", "f7e5"]
    )
    b2 = g2.board()

    # Mainline: 3...Kxh8 4.Nxf7+ Kg7 5.Nxe5 +-
    n2_kxh8, _ = add_san_move(g2, b2, "Kxh8", "Forced capture of the checking queen.")
    n2_nxf7, _ = add_san_move(
        n2_kxh8, b2, "Nxf7+",
        "The third and final double attack: a royal fork against the king and queen!",
        csl=["Gh8", "Ge5"], cal=["f7h8", "f7e5"], nags=[1]
    )
    n2_kg7, _ = add_san_move(n2_nxf7, b2, "Kg7")
    add_san_move(n2_kg7, b2, "Nxe5", "White emerges a full knight ahead in a completely winning endgame (+-).")

    games.append(g2)

    # ----------------------------------------------------
    # Diag 12-3: H. Rinck Study 1903
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "The Double Attack - Example 03",
            "Site": "Study",
            "Date": "1903.??.??",
            "Round": "12.03",
            "White": "H. Rinck",
            "Black": "Study",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Geometric Attacks Against the Queen"
        },
        fen="6q1/6p1/2k4p/R6B/p7/8/2P3P1/2K5 w - - 0 1",
        comment=(
            "Geometric Attacks Against the Queen: H. Rinck 1903.\n"
            "Position given as a starting diagram.\n\n"
            "Because of the queen's vast power, it is also vulnerable to geometric double attacks "
            "and skewers whenever it lacks comfortable retreat squares. "
            "White wins the opposing queen by a startling array of skewers and double attacks."
        ),
        csl=["Gg8", "Gc6"],
        cal=["a5a8", "a8c8"]
    )
    b3 = g3.board()

    # Mainline: 1.Ra8!! Qa2 2.Rxa4! Qg8 3.Ra8 Qh7 4.Bg6!! Qxg6 5.Ra6+ +-
    n3_ra8, _ = add_san_move(
        g3, b3, "Ra8!!",
        "Setting up geometric traps against the black queen!",
        cal=["a5a8"], nags=[3]
    )

    # Sideline 1...Qxa8
    b3_qxa8 = n3_ra8.board()
    n_qxa8, _ = add_san_move(n3_ra8, b3_qxa8, "Qxa8", "Capturing the rook allows an immediate skewer.")
    add_san_move(n_qxa8, b3_qxa8, "Bf3+", "Diagonal skewer winning the queen (+-).", nags=[1])

    # Sideline 1...Qe6
    b3_qe6 = n3_ra8.board()
    n_qe6, _ = add_san_move(n3_ra8, b3_qe6, "Qe6")
    add_san_move(n_qe6, b3_qe6, "Ra6+", "Horizontal skewer winning the queen (+-).", nags=[1])

    # Sideline 1...Qd5
    b3_qd5 = n3_ra8.board()
    n_qd5, _ = add_san_move(n3_ra8, b3_qd5, "Qd5")
    add_san_move(n_qd5, b3_qd5, "Bf3", "Pinning and winning the queen (+-).")

    # Sideline 1...Qc4
    b3_qc4 = n3_ra8.board()
    n_qc4, _ = add_san_move(n3_ra8, b3_qc4, "Qc4")
    add_san_move(n_qc4, b3_qc4, "Rc8+", "Skewer winning the queen (+-).", nags=[1])

    # Sideline 1...Qh7
    b3_qh7 = n3_ra8.board()
    n_qh7, _ = add_san_move(n3_ra8, b3_qh7, "Qh7")
    n_qh7, _ = add_san_move(n_qh7, b3_qh7, "Bg6!!", "Decoy deflection!")
    n_qh7, _ = add_san_move(n_qh7, b3_qh7, "Qxg6")
    add_san_move(n_qh7, b3_qh7, "Ra6+", "Winning the queen (+-).")

    n3_qa2, _ = add_san_move(n3_ra8, b3, "Qa2", "The only square not immediately losing to a skewer.")
    n3_rxa4, _ = add_san_move(n3_qa2, b3, "Rxa4!", "Clearing the 4th rank and setting up further traps.", nags=[1])

    # Sideline 2...Qxa4
    b3_qxa4 = n3_rxa4.board()
    n_qxa4, _ = add_san_move(n3_rxa4, b3_qxa4, "Qxa4")
    add_san_move(n_qxa4, b3_qxa4, "Be8+", "Skewering the king and queen (+-).", nags=[1])

    n3_qg8, _ = add_san_move(n3_rxa4, b3, "Qg8")
    n3_ra8_2, _ = add_san_move(n3_qg8, b3, "Ra8", "Pursuing the trapped queen.")
    n3_qh7_2, _ = add_san_move(n3_ra8_2, b3, "Qh7")
    n3_bg6, _ = add_san_move(
        n3_qh7_2, b3, "Bg6!!",
        "A brilliant decoy double attack deflecting the queen!",
        cal=["h5g6"], nags=[3]
    )
    n3_qxg6, _ = add_san_move(n3_bg6, b3, "Qxg6")
    add_san_move(n3_qxg6, b3, "Ra6+", "The final skewer wins the black queen and the game (+-).", nags=[1])

    games.append(g3)

    # ----------------------------------------------------
    # Diag 12-4: King Double Attack Defense (Theoretical Study)
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "The Double Attack - Example 04",
            "Site": "Theoretical Study",
            "Date": "2008.??.??",
            "Round": "12.04",
            "White": "White",
            "Black": "Theoretical Study",
            "Result": "1/2-1/2",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "King Double Attack Defense"
        },
        fen="8/8/2k5/8/6K1/8/6pP/4b3 w - - 0 1",
        comment=(
            "King Double Attack Defense: Theoretical Study.\n"
            "Position given as a starting diagram.\n\n"
            "Even the king can execute a saving double attack in the endgame! "
            "White to move secures a draw through king activity and a double attack."
        ),
        csl=["Gg4", "Ge1", "Gg1"],
        cal=["g4h3", "h3g2"]
    )
    b4 = g4.board()

    # Mainline: 1.Kh3! g1=N+! 2.Kg2 Ne2 3.Kf1! =
    n4_kh3, _ = add_san_move(
        g4, b4, "Kh3!",
        "White aims for stalemate defenses!",
        cal=["g4h3"], nags=[1]
    )

    # Sideline 1...g1=Q
    b4_q = n4_kh3.board()
    add_san_move(n4_kh3, b4_q, "g1=Q", "Stalemate! The white king has no legal moves (=).")

    # Sideline 1...g1=R
    b4_r = n4_kh3.board()
    add_san_move(n4_kh3, b4_r, "g1=R", "Stalemate (=).")

    # Sideline 1...g1=B
    b4_b = n4_kh3.board()
    n_b, _ = add_san_move(n4_kh3, b4_b, "g1=B")
    add_san_move(n_b, b4_b, "Kg2", "Two opposite-coloured bishops lead only to an easy theoretical draw (=).")

    n4_g1n, _ = add_san_move(
        n4_kh3, b4, "g1=N+!",
        "Underpromotion to knight is the only try to avoid stalemate.",
        nags=[1]
    )
    n4_kg2, _ = add_san_move(n4_g1n, b4, "Kg2")
    n4_ne2, _ = add_san_move(n4_kg2, b4, "Ne2")
    add_san_move(
        n4_ne2, b4, "Kf1!",
        "A double attack by the king against both minor pieces simultaneously! Black cannot protect both, securing the draw (=).",
        csl=["Ge2", "Ge1"], cal=["f1e2", "f1e1"], nags=[1]
    )

    games.append(g4)

    # ----------------------------------------------------
    # Diag 12-5: Altenkirchen 1999 (Part 1)
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "The Double Attack - Example 05",
            "Site": "Altenkirchen",
            "Date": "1999.??.??",
            "Round": "12.05",
            "White": "White",
            "Black": "M. Holzhauer",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Attack on the Castled King (Part 1)"
        },
        fen="r4rk1/1p1qnpp1/p2bbn1p/3p4/3P4/P1N1B1NP/1PBQ1PP1/R4RK1 w - - 0 1",
        comment=(
            "Attack on the Castled King: Altenkirchen 1999.\n"
            "Position given as a starting diagram.\n\n"
            "A double attack often forms part of a combination. "
            "White initiates a standard sacrifice designed to break open the castled position."
        ),
        csl=["Gh6", "Gg7"],
        cal=["e3h6", "d2h6"]
    )
    b5 = g5.board()

    # Mainline: 1.Bxh6! gxh6 2.Qxh6 Ng6 3.f4! +-
    n5_bxh6, _ = add_san_move(
        g5, b5, "Bxh6!",
        "A standard sacrifice designed to break open the castled position.",
        cal=["e3h6"], nags=[1]
    )

    # Sideline 2...Bxg3
    b5_bxg3 = n5_bxh6.board()
    n_bxg3, _ = add_san_move(n5_bxh6, b5_bxg3, "gxh6")
    n_bxg3, _ = add_san_move(n_bxg3, b5_bxg3, "Qxh6")
    n_bxg3, _ = add_san_move(n_bxg3, b5_bxg3, "Bxg3")
    n_bxg3, _ = add_san_move(n_bxg3, b5_bxg3, "fxg3")
    n_bxg3, _ = add_san_move(n_bxg3, b5_bxg3, "Ne4")
    n_bxg3, _ = add_san_move(n_bxg3, b5_bxg3, "Bxe4")
    n_bxg3, _ = add_san_move(n_bxg3, b5_bxg3, "dxe4")
    n_bxg3, _ = add_san_move(n_bxg3, b5_bxg3, "Qg5+")
    n_bxg3, _ = add_san_move(n_bxg3, b5_bxg3, "Kh7")
    n_bxg3, _ = add_san_move(n_bxg3, b5_bxg3, "d5")
    n_bxg3, _ = add_san_move(n_bxg3, b5_bxg3, "Nxd5")
    n_bxg3, _ = add_san_move(n_bxg3, b5_bxg3, "Rad1")
    n_bxg3, _ = add_san_move(n_bxg3, b5_bxg3, "f5")
    n_bxg3, _ = add_san_move(n_bxg3, b5_bxg3, "Nxd5")
    n_bxg3, _ = add_san_move(n_bxg3, b5_bxg3, "Bxd5")
    add_san_move(n_bxg3, b5_bxg3, "Rf4", "White's attack breaks through (+-).")

    n5_gxh6, _ = add_san_move(n5_bxh6, b5, "gxh6")
    n5_qxh6, _ = add_san_move(n5_gxh6, b5, "Qxh6")
    n5_ng6, _ = add_san_move(n5_qxh6, b5, "Ng6")
    add_san_move(
        n5_ng6, b5, "f4!",
        "An important move preparing the threat of a pawn fork with f4-f5!",
        csl=["Gf5"], cal=["f4f5"], nags=[1]
    )

    games.append(g5)

    # ----------------------------------------------------
    # Diag 12-6: Altenkirchen 1999 (Part 2)
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "The Double Attack - Example 06",
            "Site": "Altenkirchen",
            "Date": "1999.??.??",
            "Round": "12.06",
            "White": "White",
            "Black": "M. Holzhauer",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Attack on the Castled King (Part 2)"
        },
        fen="r4rk1/1p1q1p2/p2bbnnQ/3p4/3P1P2/P1N3NP/1PB3P1/R4RK1 b - - 0 3",
        comment=(
            "Preparing the Pawn Fork: Altenkirchen 1999.\n"
            "Position given as a starting diagram.\n\n"
            "White prepares the central pawn advance to fork the bishop and knight. "
            "Pawns are the most efficient forkers in chess: because pawns cost only one point, "
            "a pawn fork against two enemy minor pieces is almost invariably decisive."
        ),
        csl=["Ge6", "Gg6", "Gf5"],
        cal=["f4f5"]
    )
    b6 = g6.board()

    # Sideline 3...Rac8
    b6_rac8 = b6.copy()
    n_rac8, _ = add_san_move(g6, b6_rac8, "Rac8")
    n_rac8, _ = add_san_move(n_rac8, b6_rac8, "f5!")
    n_rac8, _ = add_san_move(n_rac8, b6_rac8, "Bxg3")
    n_rac8, _ = add_san_move(n_rac8, b6_rac8, "fxe6")
    n_rac8, _ = add_san_move(n_rac8, b6_rac8, "Qxe6")
    add_san_move(n_rac8, b6_rac8, "Bxg6", "White wins (+-).")

    # Mainline: 3...Qc7 4.Nge2! Rfe8 5.f5! +-
    n6_qc7, _ = add_san_move(g6, b6, "Qc7")
    n6_nge2, _ = add_san_move(
        n6_qc7, b6, "Nge2!",
        "Precise preparation: preventing Black's counter-resource with the bishop check on f4 before executing the fork!",
        nags=[1]
    )

    # Sideline 4...Bd7
    b6_bd7 = n6_nge2.board()
    n_bd7, _ = add_san_move(n6_nge2, b6_bd7, "Bd7")
    n_bd7, _ = add_san_move(n_bd7, b6_bd7, "f5")
    n_bd7, _ = add_san_move(n_bd7, b6_bd7, "Ne7")
    add_san_move(n_bd7, b6_bd7, "Qxf6", "White wins decisive material (+-).")

    n6_rfe8, _ = add_san_move(n6_nge2, b6, "Rfe8")
    add_san_move(
        n6_rfe8, b6, "f5!",
        "The pawn fork arrives with crushing force, attacking the e6-bishop and g6-knight simultaneously (+-)!",
        csl=["Ge6", "Gg6"], cal=["f5e6", "f5g6"], nags=[1]
    )

    games.append(g6)

    # ----------------------------------------------------
    # Diag 12-7: Altenkirchen 1999 (Part 3)
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "The Double Attack - Example 07",
            "Site": "Altenkirchen",
            "Date": "1999.??.??",
            "Round": "12.07",
            "White": "White",
            "Black": "M. Holzhauer",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Attack on the Castled King (Part 3)"
        },
        fen="r3r1k1/1pq2p2/p2bbnnQ/3p1P2/3P4/P1N4P/1PB1N1P1/R4RK1 b - - 0 5",
        comment=(
            "Converting the Pawn Fork: Altenkirchen 1999.\n"
            "Position given as a starting diagram.\n\n"
            "The pawn fork on f5 breaks all resistance. White converts the material advantage."
        ),
        csl=["Ge6", "Gg6"],
        cal=["f5e6", "f5g6"]
    )
    b7 = g7.board()

    # Mainline: 5...Bf8 6.Qg5 Nh7 7.Qd2 Nh4 8.fxe6! +-
    n7_bf8, _ = add_san_move(g7, b7, "Bf8")
    n7_qg5, _ = add_san_move(n7_bf8, b7, "Qg5")
    n7_nh7, _ = add_san_move(n7_qg5, b7, "Nh7")
    n7_qd2, _ = add_san_move(n7_nh7, b7, "Qd2")
    n7_nh4, _ = add_san_move(n7_qd2, b7, "Nh4")
    add_san_move(
        n7_nh4, b7, "fxe6!",
        "White wins a full minor piece and maintains a decisive attack (+-).",
        nags=[1]
    )

    games.append(g7)

    # ----------------------------------------------------
    # Diag 12-8: L. Kubbel 1909
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "The Double Attack - Example 08",
            "Site": "Study",
            "Date": "1909.??.??",
            "Round": "12.08",
            "White": "L. Kubbel",
            "Black": "Study",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Trapping with Double Attacks"
        },
        fen="8/1p6/1k1P4/8/3N4/1P6/8/1b1K4 w - - 0 1",
        comment=(
            "Trapping with Double Attacks: L. Kubbel 1909.\n"
            "Position given as a starting diagram.\n\n"
            "A double attack is particularly effective if one of the pieces under attack is the king. "
            "After White's first move, the black bishop cannot find a safe square on the diagonal "
            "and becomes the inevitable victim of a double attack."
        ),
        csl=["Gb1", "Gb6"],
        cal=["d1c1", "d4c6"]
    )
    b8 = g8.board()

    # Mainline: 1.Kc1! Bd3 2.d7 Kc7 3.Ne6+ Kxd7 4.Nc5+! +-
    n8_kc1, _ = add_san_move(
        g8, b8, "Kc1!",
        "After this quiet king move, the bishop has no safe square on the diagonal!",
        cal=["d1c1"], nags=[1]
    )

    # Candidate blunder 1.d7?
    b8_d7 = g8.board().copy()
    n_d7, _ = add_san_move(g8, b8_d7, "d7?", "Premature pawn push lets Black escape.")
    n_d7, _ = add_san_move(n_d7, b8_d7, "Kc7")
    n_d7, _ = add_san_move(n_d7, b8_d7, "Kc1")
    n_d7, _ = add_san_move(n_d7, b8_d7, "Ba2!")
    n_d7, _ = add_san_move(n_d7, b8_d7, "Kb2")
    add_san_move(n_d7, b8_d7, "Bxb3", "Black holds the draw (=).")

    # Sideline 1...Ba2
    b8_ba2 = n8_kc1.board()
    n_ba2, _ = add_san_move(n8_kc1, b8_ba2, "Ba2")
    add_san_move(n_ba2, b8_ba2, "Kb2", "Trapping the bishop on the edge (+-).")

    # Sideline 1...Be4
    b8_be4 = n8_kc1.board()
    n_be4, _ = add_san_move(n8_kc1, b8_be4, "Be4")
    n_be4, _ = add_san_move(n_be4, b8_be4, "d7")
    n_be4, _ = add_san_move(n_be4, b8_be4, "Kc7")
    n_be4, _ = add_san_move(n_be4, b8_be4, "Ne6+")
    n_be4, _ = add_san_move(n_be4, b8_be4, "Kxd7")
    add_san_move(n_be4, b8_be4, "Nc5+", "Fork winning the bishop (+-).")

    # Sideline 1...Bg6
    b8_bg6 = n8_kc1.board()
    n_bg6, _ = add_san_move(n8_kc1, b8_bg6, "Bg6")
    n_bg6, _ = add_san_move(n_bg6, b8_bg6, "d7")
    n_bg6, _ = add_san_move(n_bg6, b8_bg6, "Kc7")
    n_bg6, _ = add_san_move(n_bg6, b8_bg6, "Ne6+")
    n_bg6, _ = add_san_move(n_bg6, b8_bg6, "Kxd7")
    add_san_move(n_bg6, b8_bg6, "Nf8+", "Fork winning the bishop (+-).")

    # Sideline 1...Bh7
    b8_bh7 = n8_kc1.board()
    n_bh7, _ = add_san_move(n8_kc1, b8_bh7, "Bh7")
    n_bh7, _ = add_san_move(n_bh7, b8_bh7, "d7")
    n_bh7, _ = add_san_move(n_bh7, b8_bh7, "Kc7")
    n_bh7, _ = add_san_move(n_bh7, b8_bh7, "Ne6+")
    n_bh7, _ = add_san_move(n_bh7, b8_bh7, "Kxd7")
    add_san_move(n_bh7, b8_bh7, "Nf8+", "Fork winning the bishop (+-).")

    n8_bd3, _ = add_san_move(n8_kc1, b8, "Bd3")
    n8_d7, _ = add_san_move(n8_bd3, b8, "d7")
    n8_kc7, _ = add_san_move(n8_d7, b8, "Kc7")
    n8_ne6, _ = add_san_move(n8_kc7, b8, "Ne6+")
    n8_kxd7, _ = add_san_move(n8_ne6, b8, "Kxd7")
    add_san_move(
        n8_kxd7, b8, "Nc5+!",
        "The royal knight fork captures the bishop on d3 (+-)!",
        csl=["Gd7", "Gd3"], cal=["c5d7", "c5d3"], nags=[1]
    )

    games.append(g8)

    # ----------------------------------------------------
    # Diag 12-9: V. Bagirov vs. Black, Leningrad 1975
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "The Double Attack - Example 09",
            "Site": "Leningrad",
            "Date": "1975.??.??",
            "Round": "12.09",
            "White": "V. Bagirov",
            "Black": "Black",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Tactical Counter-Tricks"
        },
        fen="3r2k1/p1b2ppp/bp3q2/3pN3/P2P1P2/1Q6/1P3RPP/1B4K1 w - - 0 1",
        comment=(
            "Tactical Counter-Tricks: Leningrad 1975.\n"
            "Position given as a starting diagram.\n\n"
            "Double attacks are dangerous, but they do not always win by default! "
            "Before launching a double attack, ensure your opponent does not possess a stronger counter-strike.\n\n"
            "To protect yourself against double attacks by your opponent, try not to leave any pieces unprotected. "
            "Opposing pieces which have no defenders are the natural targets for double attacks!"
        ),
        csl=["Gc7", "Gh7"],
        cal=["b3c2", "c2h7", "c2c7"]
    )
    b9 = g9.board()

    # Mainline: 1.Qc2? g6! 2.Qxc7 Rc8! 3.Qxa7 Rc1+ -+
    n9_qc2, _ = add_san_move(
        g9, b9, "Qc2?",
        "A double attack on the c7-bishop and the h7-pawn, but Black parries with a devastating tactical counter-blow!",
        csl=["Gc7", "Gh7"], cal=["c2c7", "c2h7"]
    )

    # Sideline 1.Bd3
    b9_bd3 = g9.board().copy()
    add_san_move(g9, b9_bd3, "Bd3", "Simple and sound, preserving equality (=).")

    n9_g6, _ = add_san_move(
        n9_qc2, b9, "g6!",
        "Parrying the checkmate threat on h7 and setting up a counter-attack on the c-file!",
        csl=["Gh7"], nags=[1]
    )
    n9_qxc7, _ = add_san_move(n9_g6, b9, "Qxc7", "White falls into the tactical trap.")
    n9_rc8, _ = add_san_move(
        n9_qxc7, b9, "Rc8!",
        "Attacking the queen and exploiting the undefended white back rank!",
        csl=["Gc1"], cal=["c8c1"], nags=[1]
    )
    n9_qxa7, _ = add_san_move(n9_rc8, b9, "Qxa7")
    add_san_move(
        n9_qxa7, b9, "Rc1+",
        "White loses a full rook and resigns (-+).",
        cal=["c8c1"], nags=[1]
    )

    games.append(g9)

    return games


def build_ch12_book_exercises():
    games = []

    # ----------------------------------------------------
    # Ex 12-1: A. Chernin vs. I. Stohl, Hungarian Team Ch 1997
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "The Double Attack - Exercise 01",
            "Site": "Hungarian Team Ch",
            "Date": "1997.??.??",
            "Round": "12.10",
            "White": "Black to move",
            "Black": "Exercise 12-01",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="4B1k1/5p1p/5pp1/p2Pn3/3QP3/7P/5PPK/1q6 b - - 0 1",
        comment=(
            "EXERCISE 12-1 (1 point)\n"
            "Position given as a starting diagram.\n\n"
            "Black to move and win.\n"
            "Target: Find the double attack threat!"
        )
    )
    b1 = g1.board()

    # Mainline: 1...Qb8! -+ (1 point)
    add_san_move(
        g1, b1, "Qb8!",
        "A decisive double attack on the e8-bishop and threatening discovered check along the diagonal! (1 point).",
        csl=["Ge8", "Gh2"], cal=["b1e8", "b1h7"], nags=[1]
    )
    games.append(g1)

    # ----------------------------------------------------
    # Ex 12-2: E. Hansen vs. A. Nimzowitsch, Copenhagen 1928
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "The Double Attack - Exercise 02",
            "Site": "Copenhagen",
            "Date": "1928.??.??",
            "Round": "12.11",
            "White": "Black to move",
            "Black": "Exercise 12-02",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="8/B3kppp/4p3/3nP3/4RPK1/P1r5/7P/8 b - - 0 1",
        comment=(
            "EXERCISE 12-2 (1 point)\n"
            "Position given as a starting diagram.\n\n"
            "Black to move and win.\n"
            "Target: Win material with a double attack!"
        )
    )
    b2 = g2.board()

    # Mainline: 1...f5+! 2.exf6+ Nxf6+! -+ (1 point)
    n2_f5, _ = add_san_move(
        g2, b2, "f5+!",
        "Deflecting the white e-pawn to clear the f6-square! (1 point).",
        cal=["f7f5"], nags=[1]
    )
    n2_exf6, _ = add_san_move(n2_f5, b2, "exf6+")
    add_san_move(
        n2_exf6, b2, "Nxf6+!",
        "The royal knight fork simultaneously attacks the white king and the unprotected e4-rook (-+)!",
        csl=["Gg4", "Ge4"], cal=["f6g4", "f6e4"], nags=[1]
    )
    games.append(g2)

    # ----------------------------------------------------
    # Ex 12-3: M. Gurevich vs. Black, Moscow 1988
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "The Double Attack - Exercise 03",
            "Site": "Moscow",
            "Date": "1988.??.??",
            "Round": "12.12",
            "White": "Black to move",
            "Black": "Exercise 12-03",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="6k1/p4p2/1p1bq1p1/2p5/4n3/2BQ2PP/PP1N1PK1/8 b - - 0 1",
        comment=(
            "EXERCISE 12-3 (1 point)\n"
            "Position given as a starting diagram.\n\n"
            "Black to move and win.\n"
            "Target: Spot the tactical blow!"
        )
    )
    b3 = g3.board()

    # Mainline: 1...Qxh3+! 2.Kf3 Qf5+ 3.Ke3 Nxc3 4.bxc3 Qe6+ -+
    n3_qxh3, _ = add_san_move(
        g3, b3, "Qxh3+!",
        "A brilliant queen sacrifice setting up a decisive knight fork! (1 point).",
        csl=["Gh3"], cal=["e6h3"], nags=[3]
    )

    # Resignation branch 2.Kxh3
    b3_kxh3 = n3_qxh3.board()
    n_kxh3, _ = add_san_move(n3_qxh3, b3_kxh3, "Kxh3")
    add_san_move(
        n_kxh3, b3_kxh3, "Nxf2+",
        "The knight fork recovers the queen with an extra piece (-+).",
        csl=["Gh3", "Gd3"], cal=["f2h3", "f2d3"]
    )

    n3_kf3, _ = add_san_move(n3_qxh3, b3, "Kf3")
    n3_qf5, _ = add_san_move(n3_kf3, b3, "Qf5+")
    n3_ke3, _ = add_san_move(n3_qf5, b3, "Ke3")
    n3_nxc3, _ = add_san_move(n3_ke3, b3, "Nxc3")
    n3_bxc3, _ = add_san_move(n3_nxc3, b3, "bxc3")
    add_san_move(n3_bxc3, b3, "Qe6+", "Black remains a healthy pawn ahead with a dominating queen (-+).")

    games.append(g3)

    # ----------------------------------------------------
    # Ex 12-4: M. Wahls vs. E. Rozentalis, Bundesliga 1992
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "The Double Attack - Exercise 04",
            "Site": "Bundesliga",
            "Date": "1992.??.??",
            "Round": "12.13",
            "White": "White to move",
            "Black": "Exercise 12-04",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="1n1q2k1/5p1p/1p4p1/1B1PN3/2QP1r2/r7/P4PP1/5RK1 w - - 0 1",
        comment=(
            "EXERCISE 12-4 (1 point)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n"
            "Target: Double attack the loose pieces!"
        )
    )
    b4 = g4.board()

    # Mainline: 1.Qc1! +- (1 point)
    add_san_move(
        g4, b4, "Qc1!",
        "A double attack targeting both the undefended a3-rook and the unprotected f4-rook! (1 point).",
        csl=["Ga3", "Gf4"], cal=["c1a3", "c1f4"], nags=[1]
    )
    games.append(g4)

    # ----------------------------------------------------
    # Ex 12-5: J. Pinter vs. H. Hurme, Helsinki 1983
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "The Double Attack - Exercise 05",
            "Site": "Helsinki",
            "Date": "1983.??.??",
            "Round": "12.14",
            "White": "Black to move",
            "Black": "Exercise 12-05",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="r1b1r1k1/pp2qppp/2n2n2/4p1B1/2Pp4/P3PN2/1PQ1BPPP/3RK2R b K - 0 1",
        comment=(
            "EXERCISE 12-5 (1 point)\n"
            "Position given as a starting diagram.\n\n"
            "Black to move and win.\n"
            "Target: Create a pawn fork!"
        )
    )
    b5 = g5.board()

    # Mainline: 1...d3! 2.Bxd3 e4! -+ (1 point)
    n5_d3, _ = add_san_move(
        g5, b5, "d3!",
        "Deflecting the white bishop to set up the central pawn fork! (1 point).",
        cal=["d4d3"], nags=[1]
    )
    n5_bxd3, _ = add_san_move(n5_d3, b5, "Bxd3")
    n5_e4, _ = add_san_move(
        n5_bxd3, b5, "e4!",
        "The pawn fork simultaneously attacks the d3-bishop and the f3-knight, winning a piece (-+)!",
        csl=["Gd3", "Gf3"], cal=["e4d3", "e4f3"], nags=[1]
    )

    # Sideline 3.Bxf6
    b5_bxf6 = n5_e4.board()
    n_bxf6, _ = add_san_move(n5_e4, b5_bxf6, "Bxf6")
    add_san_move(n_bxf6, b5_bxf6, "exd3", "Eliminating the white queen first before recapturing on f6 (-+).")

    # Mainline 3.Be2
    n5_be2, _ = add_san_move(n5_e4, b5, "Be2")
    n5_exf3, _ = add_san_move(n5_be2, b5, "exf3")
    n5_gxf3, _ = add_san_move(n5_exf3, b5, "gxf3")
    n5_qe5, _ = add_san_move(n5_gxf3, b5, "Qe5")
    n5_f4, _ = add_san_move(n5_qe5, b5, "f4")
    add_san_move(n5_f4, b5, "Qa5+", "Black maintains a decisive material advantage (-+).")

    games.append(g5)

    # ----------------------------------------------------
    # Ex 12-6: B. Jansson vs. K. Pytel, Stockholm 1975
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "The Double Attack - Exercise 06",
            "Site": "Stockholm",
            "Date": "1975.??.??",
            "Round": "12.15",
            "White": "White to move",
            "Black": "Exercise 12-06",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="5rk1/6pp/8/p1qp1N2/1p4n1/1P4P1/P3P2P/3Q1R1K w - - 0 1",
        comment=(
            "EXERCISE 12-6 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n"
            "Target: Find the geometric triple attack!"
        )
    )
    b6 = g6.board()

    # Mainline: 1.Qd4! +- (2 points)
    n6_qd4, _ = add_san_move(
        g6, b6, "Qd4!",
        "A devastating triple attack creating simultaneous threats against queen, knight, and king! (2 points).",
        csl=["Gc5", "Gg4", "Gg7"], cal=["d4c5", "d4g4", "d4g7"], nags=[1]
    )

    # Resignation branch 1: 1...Qxd4
    b6_qxd4 = n6_qd4.board()
    n_qxd4, _ = add_san_move(n6_qd4, b6_qxd4, "Qxd4")
    n_qxd4, _ = add_san_move(n_qxd4, b6_qxd4, "Ne7+")
    n_qxd4, _ = add_san_move(n_qxd4, b6_qxd4, "Kh8")
    add_san_move(n_qxd4, b6_qxd4, "Rxf8#", "Back-rank checkmate!")

    # Resignation branch 2: 1...Rxf5
    b6_rxf5 = n6_qd4.board()
    n_rxf5, _ = add_san_move(n6_qd4, b6_rxf5, "Rxf5")
    n_rxf5, _ = add_san_move(n_rxf5, b6_rxf5, "Qxc5")
    n_rxf5, _ = add_san_move(n_rxf5, b6_rxf5, "Rxf1+")
    n_rxf5, _ = add_san_move(n_rxf5, b6_rxf5, "Kg2")
    n_rxf5, _ = add_san_move(n_rxf5, b6_rxf5, "Rf2+")
    add_san_move(n_rxf5, b6_rxf5, "Kg1", "White emerges with a decisive material advantage (+-).")

    # Candidate blunder 1.Qxd5+??
    b6_can1 = g6.board().copy()
    n_can1, _ = add_san_move(g6, b6_can1, "Qxd5+?", "Blunder! Exposing the white king to a lethal counter-check.")
    add_san_move(n_can1, b6_can1, "Qxd5+", "Black wins the queen with check (-+).")

    # Candidate error 1.e4?
    b6_can2 = g6.board().copy()
    n_can2, _ = add_san_move(g6, b6_can2, "e4", "Inaccurate move.")
    add_san_move(n_can2, b6_can2, "Nf2+", "Black forks king and queen (-+).")

    games.append(g6)

    # ----------------------------------------------------
    # Ex 12-7: G. Szamoskozi vs. K. Nagyroczei, Budapest 2001
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "The Double Attack - Exercise 07",
            "Site": "Budapest",
            "Date": "2001.??.??",
            "Round": "12.16",
            "White": "White to move",
            "Black": "Exercise 12-07",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="1rb1k1nr/p1qp1p1p/2p1p1p1/4b3/2B1NB2/8/PPP1QPPP/R4RK1 w k - 0 1",
        comment=(
            "EXERCISE 12-7 (1 point)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n"
            "Target: Unleash tactical double threats!"
        )
    )
    b7 = g7.board()

    # Mainline: 1.Nf6+! Nxf6 2.Bxe5! +- (1 point)
    n7_nf6, _ = add_san_move(
        g7, b7, "Nf6+!",
        "Deflecting the defender! (1 point).",
        cal=["e4f6"], nags=[1]
    )

    # Sideline 1...Bxf6
    b7_bxf6 = n7_nf6.board()
    n_bxf6, _ = add_san_move(n7_nf6, b7_bxf6, "Bxf6")
    add_san_move(n_bxf6, b7_bxf6, "Bxc7", "Winning the black queen (+-).")

    n7_nxf6, _ = add_san_move(n7_nf6, b7, "Nxf6")
    n7_bxe5, _ = add_san_move(
        n7_nxf6, b7, "Bxe5!",
        "A double attack against the c7-queen and the b8-rook!",
        csl=["Gc7", "Gb8"], cal=["e5c7", "e5b8"], nags=[1]
    )

    # Sideline 2...Qd8
    b7_qd8 = n7_bxe5.board()
    n_qd8, _ = add_san_move(n7_bxe5, b7_qd8, "Qd8")
    add_san_move(n_qd8, b7_qd8, "Bxb8", "Nets White a rook (+-).")

    n7_d6, _ = add_san_move(n7_bxe5, b7, "d6")
    add_san_move(n7_d6, b7, "Bxf6", "White wins a full minor piece (+-).")

    games.append(g7)

    # ----------------------------------------------------
    # Ex 12-8: M. Chigorin vs. D. Janowski, Paris 1900
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "The Double Attack - Exercise 08",
            "Site": "Paris",
            "Date": "1900.??.??",
            "Round": "12.17",
            "White": "White to move",
            "Black": "Exercise 12-08",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="3R4/pp3pkp/2p1rpq1/5b2/8/2Q3N1/PPP3PP/6K1 w - - 0 1",
        comment=(
            "EXERCISE 12-8 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n"
            "Target: Find the decisive double attack!"
        )
    )
    b8 = g8.board()

    # Mainline: 1.Qc5! +- (2 points)
    add_san_move(
        g8, b8, "Qc5!",
        "A lethal double attack threatening both the f5-bishop and checkmate on f8! (2 points).",
        csl=["Gf5", "Gf8"], cal=["c5f5", "c5f8"], nags=[1]
    )

    # Candidate variation 1.Qb4
    b8_qb4 = g8.board().copy()
    add_san_move(g8, b8_qb4, "Qb4", "Attacking a queenside pawn rather than the bishop gives 1 point.")

    # Candidate variation 1.Qa3
    b8_qa3 = g8.board().copy()
    add_san_move(g8, b8_qa3, "Qa3", "Attacking the a-pawn gives 1 point. Targeting stronger pieces directly is superior.")

    games.append(g8)

    # ----------------------------------------------------
    # Ex 12-9: T. Paehtz vs. Fernandez, Albena 1989
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "The Double Attack - Exercise 09",
            "Site": "Albena",
            "Date": "1989.??.??",
            "Round": "12.18",
            "White": "White to move",
            "Black": "Exercise 12-09",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="6k1/1b4pp/1B3p2/4p3/1Pr5/5P2/5QPP/r4BK1 w - - 0 1",
        comment=(
            "EXERCISE 12-9 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n"
            "Target: Defend the back rank with a pin and fork!"
        )
    )
    b9 = g9.board()

    # Mainline: 1.Qa2!! Rxa2 2.Bxc4+ +- (2 points)
    n9_qa2, _ = add_san_move(
        g9, b9, "Qa2!",
        "Pinning the rook along the a2-g8 diagonal to neutralize back-rank threats! (2 points).",
        csl=["Gc4", "Gg8"], cal=["a2g8"], nags=[3]
    )

    # Sideline 1...Rac1
    b9_rac1 = n9_qa2.board()
    n_rac1, _ = add_san_move(n9_qa2, b9_rac1, "Rac1")
    add_san_move(n_rac1, b9_rac1, "Qxc4+", "White trades into a completely winning endgame (+-).")

    # Mainline continuation
    n9_rxa2, _ = add_san_move(n9_qa2, b9, "Rxa2")
    add_san_move(
        n9_rxa2, b9, "Bxc4+",
        "White wins the rook with a decisive bishop fork (+-)!",
        csl=["Ga2", "Gg8"], cal=["c4g8", "c4a2"], nags=[1]
    )

    # Candidate variation 1.Qd2
    b9_qd2 = g9.board().copy()
    add_san_move(g9, b9_qd2, "Qd2", "Intending queen penetration gives 1 point, though less precise.")

    games.append(g9)

    # ----------------------------------------------------
    # Ex 12-10: Y. Seirawan vs. B. Kogan, Philadelphia 1986
    # ----------------------------------------------------
    g10 = create_game(
        headers={
            "Event": "The Double Attack - Exercise 10",
            "Site": "Philadelphia",
            "Date": "1986.??.??",
            "Round": "12.19",
            "White": "White to move",
            "Black": "Exercise 12-10",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="1n6/2qb1kp1/1p2pp1p/1P1p4/1Q1P1N2/4P1PB/5P1P/6K1 w - - 0 1",
        comment=(
            "EXERCISE 12-10 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n"
            "Target: Break through with a combination!"
        )
    )
    b10 = g10.board()

    # Mainline: 1.Bxe6+! Bxe6 2.Qf8+! Kxf8 3.Nxe6+ Ke7 4.Nxc7 Kd6 5.Ne8+ Ke7 6.Nxg7 +- (2 points)
    n10_bxe6, _ = add_san_move(
        g10, b10, "Bxe6+",
        "Shattering the defensive barrier! (2 points).",
        cal=["h3e6"], nags=[1]
    )
    n10_bxe6_b, _ = add_san_move(n10_bxe6, b10, "Bxe6")
    n10_qf8, _ = add_san_move(
        n10_bxe6_b, b10, "Qf8+!",
        "The queen sacrifice deflecting the black king onto the fork square!",
        cal=["b4f8"], nags=[3]
    )
    n10_kxf8, _ = add_san_move(n10_qf8, b10, "Kxf8")
    n10_nxe6, _ = add_san_move(
        n10_kxf8, b10, "Nxe6+",
        "The royal knight fork recovers the queen with interest!",
        csl=["Gf8", "Gc7"], cal=["e6f8", "e6c7"], nags=[1]
    )
    n10_ke7, _ = add_san_move(n10_nxe6, b10, "Ke7")
    n10_nxc7, _ = add_san_move(n10_ke7, b10, "Nxc7")
    n10_kd6, _ = add_san_move(n10_nxc7, b10, "Kd6")
    n10_ne8, _ = add_san_move(n10_kd6, b10, "Ne8+")
    n10_ke7_2, _ = add_san_move(n10_ne8, b10, "Ke7")
    add_san_move(n10_ke7_2, b10, "Nxg7", "White emerges two pawns ahead in a completely winning endgame (+-).")

    games.append(g10)

    # ----------------------------------------------------
    # Ex 12-11: Theoretical Combination
    # ----------------------------------------------------
    g11 = create_game(
        headers={
            "Event": "The Double Attack - Exercise 11",
            "Site": "Theoretical Study",
            "Date": "2008.??.??",
            "Round": "12.20",
            "White": "White to move",
            "Black": "Exercise 12-11",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="r1bq1rk1/p1p1bppp/1p2pn2/6B1/3P4/3B1N2/PPP1QPPP/R3K2R w KQ - 0 1",
        comment=(
            "EXERCISE 12-11 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n"
            "Target: Launch the double attack!"
        )
    )
    b11 = g11.board()

    # Mainline: 1.Bxf6! Bxf6 2.Qe4! +- (2 points)
    n11_bxf6, _ = add_san_move(
        g11, b11, "Bxf6!",
        "Eliminating the defensive knight! (2 points).",
        cal=["g5f6"], nags=[1]
    )
    n11_bxf6_b, _ = add_san_move(n11_bxf6, b11, "Bxf6")
    n11_qe4, _ = add_san_move(
        n11_bxf6_b, b11, "Qe4!",
        "A decisive double attack creating dual threats against h7 and the unprotected rook on a8 (+-)!",
        csl=["Gh7", "Ga8"], cal=["e4h7", "e4a8"], nags=[1]
    )

    # Candidate variation 2.Bxh7+
    b11_bxh7 = n11_bxf6_b.board().copy()
    n_bxh7, _ = add_san_move(n11_bxf6_b, b11_bxh7, "Bxh7+", "1 point for this check.")
    n_bxh7, _ = add_san_move(n_bxh7, b11_bxh7, "Kxh7")
    n_bxh7, _ = add_san_move(n_bxh7, b11_bxh7, "Qe4+")
    n_bxh7, _ = add_san_move(n_bxh7, b11_bxh7, "Kg8")
    add_san_move(n_bxh7, b11_bxh7, "Qxa8", "White wins an exchange, though the main line wins more decisively.")

    games.append(g11)

    # ----------------------------------------------------
    # Ex 12-12: T. Petrosian vs. B. Spassky, Moscow 1966
    # ----------------------------------------------------
    g12 = create_game(
        headers={
            "Event": "The Double Attack - Exercise 12",
            "Site": "Moscow",
            "Date": "1966.??.??",
            "Round": "12.21",
            "White": "White to move",
            "Black": "Exercise 12-12",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="6k1/5r1p/p2N4/nppP2q1/2P5/1P2N3/PQ5P/7K w - - 0 1",
        comment=(
            "EXERCISE 12-12 (1 point)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n"
            "Target: Deflect the king into a fork!\n\n"
            "Scoring Guide:\n"
            "Maximum score: 17 points.\n"
            "15 points and above: Excellent.\n"
            "13 points and above: Good.\n"
            "10 points: Pass mark.\n"
            "If you scored less than 10 points, review the theory and retry the exercises."
        )
    )
    b12 = g12.board()

    # Mainline: 1.Qh8+! +- (1 point)
    n12_qh8, _ = add_san_move(
        g12, b12, "Qh8+!",
        "A stunning queen sacrifice deflecting the black king onto the fork square! (1 point).",
        csl=["Gh8"], cal=["b2h8"], nags=[3]
    )

    # Resignation refutation 1...Kxh8
    b12_kxh8 = n12_qh8.board()
    n_kxh8, _ = add_san_move(n12_qh8, b12_kxh8, "Kxh8")
    n_kxh8, _ = add_san_move(n_kxh8, b12_kxh8, "Nxf7+")
    n_kxh8, _ = add_san_move(n_kxh8, b12_kxh8, "Kg7")
    add_san_move(n_kxh8, b12_kxh8, "Nxg5", "White emerges a clean piece ahead in a winning endgame (+-).")

    games.append(g12)

    return games


def get_all_ch12_games():
    theory = build_ch12_theory()
    book = build_ch12_book_exercises()
    lichess = process_lichess_exercises(
        "chapters/yusupov_fundamentals_1/Chapter12_The_double_attack/lichess_exercises.json",
        12,
        "The Double Attack"
    )
    return theory, book, lichess


def main():
    print("Generating Chapter 12 PGNs...")
    theory, book, lichess = get_all_ch12_games()
    all_games = theory + book + lichess
    print(f"Chapter 12: {len(theory)} Theory + {len(book)} Book + {len(lichess)} Lichess = {len(all_games)} Total")

    ch_dir = "chapters/yusupov_fundamentals_1/Chapter12_The_double_attack"
    pgn_db = "PGN Database/yusupov_fundamentals_1"
    mod_db = os.path.join(pgn_db, "modules")

    os.makedirs(ch_dir, exist_ok=True)
    os.makedirs(mod_db, exist_ok=True)

    # 1. Chapter PGN
    ch_pgn_path = os.path.join(ch_dir, "Chapter12_The_double_attack.pgn")
    save_pgn_file(all_games, ch_pgn_path)
    print(f"Wrote {len(all_games)} games to {ch_pgn_path}")

    # 2. Database PGN
    db_pgn_path = os.path.join(pgn_db, "Chapter12_The_double_attack.pgn")
    save_pgn_file(all_games, db_pgn_path)
    print(f"Wrote {len(all_games)} games to {db_pgn_path}")

    # 3. Theory Module
    th_path = os.path.join(mod_db, "Chapter12_Theory.pgn")
    save_pgn_file(theory, th_path)
    print(f"Wrote {len(theory)} games to {th_path}")

    # 4. Book Exercises Module
    bk_path = os.path.join(mod_db, "Chapter12_Book_Exercises.pgn")
    save_pgn_file(book, bk_path)
    print(f"Wrote {len(book)} games to {bk_path}")

    # 5. Lichess Exercises Module
    lic_path = os.path.join(mod_db, "Chapter12_Lichess_Exercises.pgn")
    save_pgn_file(lichess, lic_path)
    print(f"Wrote {len(lichess)} games to {lic_path}")

    print("ALL CHAPTER 12 PGN FILES SYNCHRONIZED SUCCESSFULLY!")


if __name__ == "__main__":
    main()
