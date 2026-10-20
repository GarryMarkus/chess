"""
Chapter 13: Realizing a Material Advantage - Complete PGN Generator (Curriculum Standard Compliant)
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


def build_ch13_theory():
    games = []

    # ----------------------------------------------------
    # Diag 13-1: Minsk 1979
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Realizing a Material Advantage - Example 01",
            "Site": "Minsk",
            "Date": "1979.??.??",
            "Round": "13.01",
            "White": "White",
            "Black": "T. Georgadze",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Attacking Play"
        },
        fen="1r2r1k1/p4pp1/2p4p/2R1P3/4N2q/7P/P5P1/1B3QK1 w - - 0 1",
        comment=(
            "Realizing a Material Advantage: Attacking Play.\n"
            "Position given as a starting diagram.\n\n"
            "The side which has an advantage in material can employ one of two fundamentally different strategies: "
            "direct attacking play or simplification into a winning endgame.\n\n"
            "Whenever we possess more active minor pieces than our opponent, the best strategy is usually to play for an attack. "
            "Because we have superior forces, the opponent cannot muster enough defenders to protect all critical squares.\n\n"
            "White has a minor piece for a rook and pawn. In the middlegame, White's bishop and knight form a lethal attacking tandem."
        ),
        csl=["Gc2", "Gd3", "Gh7"],
        cal=["b1c2", "c2d3", "d3h7"]
    )
    b1 = g1.board()

    # Mainline: 1.Bc2! Re6 2.Qd3 g6 3.Bb3 Re7 4.Qd6 Rb4 5.Nf6+ 1-0
    n1_bc2, _ = add_san_move(
        g1, b1, "Bc2!",
        "Reorganizing the bishop along the lethal b1-h7 diagonal to prepare a direct king assault.",
        cal=["b1c2"], nags=[1]
    )
    n1_re6, _ = add_san_move(n1_bc2, b1, "Re6")
    n1_qd3, _ = add_san_move(
        n1_re6, b1, "Qd3",
        "Setting up battery threats against the black king.",
        csl=["Gh7"], cal=["d3h7"]
    )

    # Sideline 2...Rd8?
    b1_rd8 = n1_qd3.board()
    n_rd8, _ = add_san_move(n1_qd3, b1_rd8, "Rd8?", "Erroneous defense allowing an immediate knight jump.")
    add_san_move(n_rd8, b1_rd8, "Nf6+", "Decisive fork winning queen or delivering checkmate (+-).")

    n1_g6, _ = add_san_move(n1_qd3, b1, "g6")
    n1_bb3, _ = add_san_move(
        n1_g6, b1, "Bb3",
        "The black rook is harassed and forced onto an awkward square.",
        cal=["c2b3"]
    )
    n1_re7, _ = add_san_move(n1_bb3, b1, "Re7")
    n1_qd6, _ = add_san_move(
        n1_re7, b1, "Qd6!",
        "Dominating central penetration! Threatening knight jumps and pawn captures.",
        csl=["Gd6", "Gb8"], cal=["d6b8", "d6e7"], nags=[1]
    )

    # Sideline 4...Qe1+
    b1_qe1 = n1_qd6.board()
    n_qe1, _ = add_san_move(n1_qd6, b1_qe1, "Qe1+")
    n_qe1, _ = add_san_move(n_qe1, b1_qe1, "Kh2")
    n_qe1, _ = add_san_move(n_qe1, b1_qe1, "Qxe4")
    n_qe1, _ = add_san_move(n_qe1, b1_qe1, "Qxe7")
    n_qe1, _ = add_san_move(n_qe1, b1_qe1, "Qf4+")
    n_qe1, _ = add_san_move(n_qe1, b1_qe1, "Kg1")
    n_qe1, _ = add_san_move(n_qe1, b1_qe1, "Qe3+")
    add_san_move(n_qe1, b1_qe1, "Kh1", "White's king safely escapes all checks (+-).")

    # Sideline 4...Rbb7
    b1_rbb7 = n1_qd6.board()
    n_rbb7, _ = add_san_move(n1_qd6, b1_rbb7, "Rbb7")
    add_san_move(n_rbb7, b1_rbb7, "Qxg6+", "Shattering Black's king defense (+-).")

    n1_rb4, _ = add_san_move(n1_qd6, b1, "Rb4")
    add_san_move(
        n1_rb4, b1, "Nf6+",
        "Black resigned. After the king moves to g7, White takes the e7-rook with a decisive advantage (+-).",
        csl=["Ge7", "Gg7"], cal=["f6e7", "d6e7"], nags=[1]
    )

    games.append(g1)

    # ----------------------------------------------------
    # Diag 13-2: J. Capablanca vs. V. Ragozin, Moscow 1936 (Part 1)
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Realizing a Material Advantage - Example 02",
            "Site": "Moscow",
            "Date": "1936.??.??",
            "Round": "13.02",
            "White": "J. Capablanca",
            "Black": "V. Ragozin",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Playing to Simplify the Position"
        },
        fen="r3r1k1/Bbp2ppn/3b3p/7q/Q3P3/P1N2N1P/1P3PP1/R3R1K1 w - - 0 1",
        comment=(
            "Playing to Simplify the Position: J. Capablanca vs. V. Ragozin, Moscow 1936.\n"
            "Position given as a starting diagram.\n\n"
            "The second method consists of aiming for a simplification of the position. "
            "You try to swap off pieces and aim for the endgame. In the endgame, you can convert "
            "your advantage in material without having to worry too much about enemy counterplay.\n\n"
            "With fewer pieces on the board, the effectiveness of an extra pawn or piece is all the greater!"
        ),
        csl=["Gb5", "Gq4"],
        cal=["a4b5"]
    )
    b2 = g2.board()

    # Mainline: 1.Qb5! Qxb5 2.Nxb5 Rxe4 3.Rxe4 Bxe4 4.Nd2 Bd3 5.Nxd6 Rxa7 6.N6e4 Nf8 7.Nc5 Bf5 8.Nf3 Ne6 9.Rc1 Kf8 10.Nxe6+ Bxe6 1-0
    n2_qb5, _ = add_san_move(
        g2, b2, "Qb5!",
        "With two extra pawns, White forces queen simplification. Although White returns one pawn, White consolidates completely.",
        cal=["a4b5"], nags=[1]
    )

    # Sideline 1.Qd4?
    b2_qd4 = g2.board().copy()
    n_qd4, _ = add_san_move(g2, b2_qd4, "Qd4?", "Unpinning attempt runs into dynamic counterplay.")
    add_san_move(n_qd4, b2_qd4, "Qa5", "Black equalizes with counter-pressure (=+).")

    # Sideline 1.Nb5?!
    b2_nb5 = g2.board().copy()
    n_nb5, _ = add_san_move(g2, b2_nb5, "Nb5?!", "Inaccurate move.")
    n_nb5, _ = add_san_move(n_nb5, b2_nb5, "Bc6")
    n_nb5, _ = add_san_move(n_nb5, b2_nb5, "Nfd4")
    add_san_move(n_nb5, b2_nb5, "Rxa7", "Black regains the piece (=).")

    n2_qxb5, _ = add_san_move(n2_qb5, b2, "Qxb5")
    n2_nxb5, _ = add_san_move(n2_qxb5, b2, "Nxb5")
    n2_rxe4, _ = add_san_move(n2_nxb5, b2, "Rxe4")
    n2_rxe4, _ = add_san_move(n2_rxe4, b2, "Rxe4")
    n2_bxe4, _ = add_san_move(n2_rxe4, b2, "Bxe4")
    n2_nd2, _ = add_san_move(n2_bxe4, b2, "Nd2")
    n2_bd3, _ = add_san_move(n2_nd2, b2, "Bd3")
    n2_nxd6, _ = add_san_move(n2_bd3, b2, "Nxd6")

    # Sideline 5...cxd6
    b2_cxd6 = n2_nxd6.board()
    n_cxd6, _ = add_san_move(n2_nxd6, b2_cxd6, "cxd6", "Recapturing allows White connected passed pawns.")
    add_san_move(n_cxd6, b2_cxd6, "Bxb8", "White easily converts the outside passers (+-).")

    n2_rxa7, _ = add_san_move(n2_nxd6, b2, "Rxa7")
    n2_n6e4, _ = add_san_move(n2_rxa7, b2, "N6e4")
    n2_nf8, _ = add_san_move(n2_n6e4, b2, "Nf8")
    n2_nc5, _ = add_san_move(n2_nf8, b2, "Nc5")
    n2_bf5, _ = add_san_move(n2_nc5, b2, "Bf5")
    n2_nf3, _ = add_san_move(n2_bf5, b2, "Nf3")
    n2_ne6, _ = add_san_move(n2_nf3, b2, "Ne6")
    n2_rc1, _ = add_san_move(n2_ne6, b2, "Rc1")
    n2_kf8, _ = add_san_move(n2_rc1, b2, "Kf8")
    n2_nxe6, _ = add_san_move(n2_kf8, b2, "Nxe6+")
    add_san_move(n2_nxe6, b2, "Bxe6", "White transitions into a completely winning technical endgame (+-).")

    games.append(g2)

    # ----------------------------------------------------
    # Diag 13-3: J. Capablanca vs. V. Ragozin, Moscow 1936 (Part 2)
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Realizing a Material Advantage - Example 03",
            "Site": "Moscow",
            "Date": "1936.??.??",
            "Round": "13.03",
            "White": "J. Capablanca",
            "Black": "V. Ragozin",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Controlling the Board"
        },
        fen="5k2/r1p2pp1/4b2p/8/8/P4N1P/1P3PP1/2R3K1 w - - 0 1",
        comment=(
            "Controlling the Board: J. Capablanca vs. V. Ragozin, Moscow 1936.\n"
            "Position given as a starting diagram.\n\n"
            "Capablanca's plan: prevent the advance of the c-pawn (which would otherwise allow Black counterplay) "
            "and control the entire board as far as the 5th rank.\n\n"
            "Important Rule: The side with the advantage in material should try to exchange pieces, "
            "but avoid exchanging pawns! Many endgames with an extra piece but no pawns cannot be won."
        ),
        csl=["Gd4", "Gc7"],
        cal=["f3d4", "c1c7"]
    )
    b3 = g3.board()

    # Mainline: 11.Nd4! Rb7 12.b4 Bd7 13.f4 Ke7 14.Kf2 Ra7 15.Rc3 Kd6 16.Rd3 Ke7 17.Ke3 +-
    n3_nd4, _ = add_san_move(
        g3, b3, "Nd4!",
        "Dominating central post, cementing the clamp on the c-pawn.",
        cal=["f3d4"], nags=[1]
    )
    n3_rb7, _ = add_san_move(n3_nd4, b3, "Rb7")
    n3_b4, _ = add_san_move(n3_rb7, b3, "b4")
    n3_bd7, _ = add_san_move(n3_b4, b3, "Bd7")
    n3_f4, _ = add_san_move(n3_bd7, b3, "f4")
    n3_ke7, _ = add_san_move(n3_f4, b3, "Ke7")
    n3_kf2, _ = add_san_move(n3_ke7, b3, "Kf2")
    n3_ra7, _ = add_san_move(n3_kf2, b3, "Ra7")
    n3_rc3, _ = add_san_move(n3_ra7, b3, "Rc3")
    n3_kd6, _ = add_san_move(n3_rc3, b3, "Kd6")
    n3_rd3, _ = add_san_move(n3_kd6, b3, "Rd3")
    n3_ke7, _ = add_san_move(n3_rd3, b3, "Ke7")
    add_san_move(n3_ke7, b3, "Ke3", "White controls the board completely and will advance the queenside pawns (+-).")

    games.append(g3)

    # ----------------------------------------------------
    # Diag 13-4: Bundesliga 2001
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Realizing a Material Advantage - Example 04",
            "Site": "Bundesliga",
            "Date": "2001.??.??",
            "Round": "13.04",
            "White": "White",
            "Black": "U. Boensch",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "The Transition to a Won Pawn Ending"
        },
        fen="8/2R2pk1/6p1/8/2B1K1P1/8/5r2/8 w - - 0 1",
        comment=(
            "The Transition to a Won Pawn Ending: Bundesliga 2001.\n"
            "Position given as a starting diagram.\n\n"
            "One extremely reliable method of converting an extra piece is liquidating into a winning pawn ending. "
            "White prepares an exchanging combination that removes all remaining pieces."
        ),
        csl=["Gg5", "Gf7"],
        cal=["g4g5", "c7f7", "c4f7"]
    )
    b4 = g4.board()

    # Mainline: 1.g5! Rf5 2.Rxf7+! Rxf7 3.Bxf7 Kxf7 4.Kd5 +- 1-0
    n4_g5, _ = add_san_move(
        g4, b4, "g5!",
        "Fixing Black's pawns on dark squares before liquidating.",
        cal=["g4g5"], nags=[1]
    )
    n4_rf5, _ = add_san_move(n4_g5, b4, "Rf5")
    n4_rxf7, _ = add_san_move(
        n4_rf5, b4, "Rxf7+!",
        "Beginning the forcing liquidating combination!",
        cal=["c7f7"], nags=[1]
    )
    n4_rxf7_b, _ = add_san_move(n4_rxf7, b4, "Rxf7")
    n4_bxf7, _ = add_san_move(n4_rxf7_b, b4, "Bxf7")
    n4_kxf7, _ = add_san_move(n4_bxf7, b4, "Kxf7")
    add_san_move(
        n4_kxf7, b4, "Kd5",
        "White seizes the opposition and easily marches to win the remaining black pawns (+-). 1-0"
    )

    games.append(g4)

    # ----------------------------------------------------
    # Diag 13-5: Moscow 1992
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Realizing a Material Advantage - Example 05",
            "Site": "Moscow",
            "Date": "1992.??.??",
            "Round": "13.05",
            "White": "White",
            "Black": "A. Shirov",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Returning Part of the Material"
        },
        fen="4Q3/5p1k/p2p2pb/5r1N/2P1B3/7P/P3RPK1/1r2n3 w - - 0 1",
        comment=(
            "Returning Part of the Material Advantage: Moscow 1992.\n"
            "Position given as a starting diagram.\n\n"
            "Sometimes, in order to simplify our task and eliminate any counterplay, "
            "we can return part of our material advantage to enter a trivially won ending."
        ),
        csl=["Ge1", "Gf5"],
        cal=["e2e1", "e4f5"]
    )
    b5 = g5.board()

    # Mainline: 1.Rxe1!? Rxe1 2.Bxf5 Rxe8 3.Nf6+ Kg7 4.Nxe8+ Kf8 5.Bd7 +- 1-0
    n5_rxe1, _ = add_san_move(
        g5, b5, "Rxe1",
        "Returning the exchange to eliminate Black's advanced knight and counter-threats.",
        cal=["e2e1"], nags=[1]
    )

    # Sideline 1.Kg3
    b5_kg3 = g5.board().copy()
    add_san_move(g5, b5_kg3, "Kg3", "Also completely winning, but requiring sharper calculations.")

    n5_rxe1, _ = add_san_move(n5_rxe1, b5, "Rxe1")
    n5_bxf5, _ = add_san_move(n5_rxe1, b5, "Bxf5")
    n5_rxe8, _ = add_san_move(n5_bxf5, b5, "Rxe8")
    n5_nf6, _ = add_san_move(
        n5_rxe8, b5, "Nf6+",
        "A devastating royal fork recovering the queen with a winning minor piece advantage!",
        csl=["Gg7", "Ge8"], cal=["f6g7", "f6e8"], nags=[1]
    )

    # Sideline 3...Kh8
    b5_kh8 = n5_nf6.board()
    n_kh8, _ = add_san_move(n5_nf6, b5_kh8, "Kh8")
    n_kh8, _ = add_san_move(n_kh8, b5_kh8, "Nxe8")
    n_kh8, _ = add_san_move(n_kh8, b5_kh8, "gxf5")
    n_kh8, _ = add_san_move(n_kh8, b5_kh8, "Nxd6")
    n_kh8, _ = add_san_move(n_kh8, b5_kh8, "Bf8")
    add_san_move(n_kh8, b5_kh8, "c5", "White's passed c-pawn decides easily (+-).")

    n5_kg7, _ = add_san_move(n5_nf6, b5, "Kg7")
    n5_nxe8, _ = add_san_move(n5_kg7, b5, "Nxe8+")
    n5_kf8, _ = add_san_move(n5_nxe8, b5, "Kf8")
    add_san_move(
        n5_kf8, b5, "Bd7",
        "Black resigned. White retains an extra piece and dominates the position (+-)."
    )

    games.append(g5)

    # ----------------------------------------------------
    # Diag 13-6: S. Gligoric vs. V. Smyslov, Zurich 1953 (Part 1)
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Realizing a Material Advantage - Example 06",
            "Site": "Zurich",
            "Date": "1953.??.??",
            "Round": "13.06",
            "White": "S. Gligoric",
            "Black": "V. Smyslov",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Smyslov's Technique (Part 1)"
        },
        fen="2r2rk1/p4ppp/1p2pn2/4p3/2P1P3/1PN3P1/P2R1PK1/R7 b - - 0 1",
        comment=(
            "Allow No Counterplay: S. Gligoric vs. V. Smyslov, Zurich 1953.\n"
            "Position given as a starting diagram.\n\n"
            "As soon as they have acquired an advantage in material, some players make a great mistake: "
            "they think they have already won the game, their concentration lapses, and they simply wait for the opponent to resign.\n\n"
            "Such behaviour is often punished! In such situations we must play with even greater care and allow no counterplay."
        ),
        csl=["Gd8", "Gd2"],
        cal=["f8d8", "d8d2"]
    )
    b6 = g6.board()

    # Mainline: 1...Rfd8! 2.Rad1 Rxd2 3.Rxd2 Kf8 4.f3 Ke7 5.Kf2
    n6_rfd8, _ = add_san_move(
        g6, b6, "Rfd8!",
        "The exchange of rooks will limit the opponent's counter-chances.",
        cal=["f8d8"], nags=[1]
    )
    n6_rad1, _ = add_san_move(n6_rfd8, b6, "Rad1")
    n6_rxd2, _ = add_san_move(
        n6_rad1, b6, "Rxd2",
        "White has fewer chances with one rook than with two."
    )
    n6_rxd2_w, _ = add_san_move(n6_rxd2, b6, "Rxd2")
    n6_kf8, _ = add_san_move(
        n6_rxd2_w, b6, "Kf8",
        "The king heads for the centre to protect the squares on the d-file."
    )
    n6_f3, _ = add_san_move(n6_kf8, b6, "f3")
    add_san_move(n6_f3, b6, "Ke7", "Black has neutralized White's counterplay on the d-file (-+).")

    games.append(g6)

    # ----------------------------------------------------
    # Diag 13-7: S. Gligoric vs. V. Smyslov, Zurich 1953 (Part 2)
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Realizing a Material Advantage - Example 07",
            "Site": "Zurich",
            "Date": "1953.??.??",
            "Round": "13.07",
            "White": "S. Gligoric",
            "Black": "V. Smyslov",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Smyslov's Technique (Part 2)"
        },
        fen="2r5/p3kppp/1p2pn2/4p3/2P1P3/1PN2PP1/P2R1K2/8 b - - 2 1",
        comment=(
            "Flank Expansion: S. Gligoric vs. V. Smyslov, Zurich 1953.\n"
            "Position given as a starting diagram.\n\n"
            "White is strong on the queenside, Black on the kingside. "
            "So Black attacks on the kingside, where he has superior forces, methodically improving without haste."
        ),
        csl=["Gh5", "Gg5"],
        cal=["h7h5", "g7g5"]
    )
    b7 = g7.board()

    # Mainline: 5...h5! 6.Ke3 g5 7.Rh2 Rd8! 8.Rh1 g4! 9.fxg4 Nxg4+ 10.Ke2 Nf6 11.Ke3 Rd4 12.Rf1 Ng4+ 13.Ke2
    n7_h5, _ = add_san_move(
        g7, b7, "h5!",
        "Beginning kingside expansion where Black has more forces.",
        cal=["h7h5"], nags=[1]
    )
    n7_ke3, _ = add_san_move(n7_h5, b7, "Ke3")
    n7_g5, _ = add_san_move(n7_ke3, b7, "g5")
    n7_rh2, _ = add_san_move(n7_g5, b7, "Rh2")
    n7_rd8, _ = add_san_move(
        n7_rh2, b7, "Rd8!",
        "Black methodically improves his position, without haste.",
        cal=["c8d8"], nags=[1]
    )
    n7_rh1, _ = add_san_move(n7_rd8, b7, "Rh1")
    n7_g4, _ = add_san_move(
        n7_rh1, b7, "g4!",
        "Fixing White's kingside weaknesses.",
        cal=["g5g4"], nags=[1]
    )
    n7_fxg4, _ = add_san_move(n7_g4, b7, "fxg4")
    n7_nxg4, _ = add_san_move(n7_fxg4, b7, "Nxg4+")
    n7_ke2, _ = add_san_move(n7_nxg4, b7, "Ke2")
    n7_nf6, _ = add_san_move(n7_ke2, b7, "Nf6")
    n7_ke3, _ = add_san_move(n7_nf6, b7, "Ke3")
    n7_rd4, _ = add_san_move(n7_ke3, b7, "Rd4", "Targeting the weak e4-pawn.")
    n7_rf1, _ = add_san_move(n7_rd4, b7, "Rf1")
    n7_ng4, _ = add_san_move(n7_rf1, b7, "Ng4+")
    add_san_move(n7_ng4, b7, "Ke2", "Black maintains full control and prepares the next stage (-+).")

    games.append(g7)

    # ----------------------------------------------------
    # Diag 13-8: S. Gligoric vs. V. Smyslov, Zurich 1953 (Part 3)
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "Realizing a Material Advantage - Example 08",
            "Site": "Zurich",
            "Date": "1953.??.??",
            "Round": "13.08",
            "White": "S. Gligoric",
            "Black": "V. Smyslov",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Smyslov's Technique (Part 3)"
        },
        fen="8/p3kp2/1p2p3/4p2p/2PrP1n1/1PN3P1/P3K3/5R2 b - - 7 1",
        comment=(
            "King Transfer: S. Gligoric vs. V. Smyslov, Zurich 1953.\n"
            "Position given as a starting diagram.\n\n"
            "Black has found a logical plan: transferring the king to the kingside to support the passed pawns.\n\n"
            "In the endgame, you should attempt to coordinate the pieces, create a passed pawn, "
            "support it, and escort it to the queening square."
        ),
        csl=["Gf8", "Gg7"],
        cal=["e7f8", "f8g7"]
    )
    b8 = g8.board()

    # Mainline: 13...Kf8! 14.Rf3 Kg7 15.Rd3
    n8_kf8, _ = add_san_move(
        g8, b8, "Kf8!",
        "Transferring the king to the kingside to escort the pawns.",
        cal=["e7f8"], nags=[1]
    )
    n8_rf3, _ = add_san_move(n8_kf8, b8, "Rf3")
    n8_kg7, _ = add_san_move(n8_rf3, b8, "Kg7")
    add_san_move(n8_kg7, b8, "Rd3", "White challenges the d4-rook, leading to the decisive liquidation (-+).")

    games.append(g8)

    # ----------------------------------------------------
    # Diag 13-9: S. Gligoric vs. V. Smyslov, Zurich 1953 (Part 4)
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "Realizing a Material Advantage - Example 09",
            "Site": "Zurich",
            "Date": "1953.??.??",
            "Round": "13.09",
            "White": "S. Gligoric",
            "Black": "V. Smyslov",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Smyslov's Technique (Part 4)"
        },
        fen="8/p4pk1/1p2p3/4p2p/2PrP1n1/1PNR2P1/P3K3/8 b - - 11 1",
        comment=(
            "The Winning Liquidation: S. Gligoric vs. V. Smyslov, Zurich 1953.\n"
            "Position given as a starting diagram.\n\n"
            "White tries to get counterplay on the queenside, so Black changes the route of the king: "
            "advancing to f6 to seize the central e5-square after rooks are traded."
        ),
        csl=["Gf6", "Ge5"],
        cal=["g7f6", "f6e5"]
    )
    b9 = g9.board()

    # Mainline: 15...Kf6! 16.Rxd4 exd4 17.Nb5 Ke5 18.Nxa7 Kxe4 19.Nc8 d3+ 20.Kd2 Kd4 21.c5 bxc5 22.Nd6 Ne5 0-1
    n9_kf6, _ = add_san_move(
        g9, b9, "Kf6!",
        "Seizing the central e5-square after rooks are exchanged.",
        cal=["g7f6"], nags=[1]
    )

    # Sideline 15...Kg6
    b9_kg6 = g9.board().copy()
    n_kg6, _ = add_san_move(g9, b9_kg6, "Kg6", "Less precise king retreat.")
    n_kg6, _ = add_san_move(n_kg6, b9_kg6, "Rxd4")
    n_kg6, _ = add_san_move(n_kg6, b9_kg6, "exd4")
    n_kg6, _ = add_san_move(n_kg6, b9_kg6, "Nb5")
    n_kg6, _ = add_san_move(n_kg6, b9_kg6, "e5")
    add_san_move(n_kg6, b9_kg6, "Nxa7", "White obtains queenside counterplay (+=).")

    n9_rxd4, _ = add_san_move(n9_kf6, b9, "Rxd4")
    n9_exd4, _ = add_san_move(n9_rxd4, b9, "exd4")
    n9_nb5, _ = add_san_move(n9_exd4, b9, "Nb5")
    n9_ke5, _ = add_san_move(
        n9_nb5, b9, "Ke5",
        "The black king dominates the center and escorts the d-pawn."
    )
    n9_nxa7, _ = add_san_move(n9_ke5, b9, "Nxa7")
    n9_kxe4, _ = add_san_move(n9_nxa7, b9, "Kxe4")
    n9_nc8, _ = add_san_move(n9_kxe4, b9, "Nc8")

    # Sideline 19.Nb5
    b9_nb5 = n9_kxe4.board().copy()
    n_nb5, _ = add_san_move(n9_kxe4, b9_nb5, "Nb5", "If White tries to check.")
    n_nb5, _ = add_san_move(n_nb5, b9_nb5, "d3+")
    n_nb5, _ = add_san_move(n_nb5, b9_nb5, "Kd2")
    add_san_move(n_nb5, b9_nb5, "Ne5", "Black easily wins with king infiltration (-+).")

    # Blunder sideline 19...e5??
    b9_e5 = n9_nc8.board().copy()
    n_e5, _ = add_san_move(n9_nc8, b9_e5, "e5??", "A blunder allowing an unexpected checkmate!")
    add_san_move(n_e5, b9_e5, "Nd6#", "A stunning smothered mate checkmate!")

    n9_d3, _ = add_san_move(
        n9_nc8, b9, "d3+!",
        "Driving the white king backwards.",
        cal=["d4d3"], nags=[1]
    )
    n9_kd2, _ = add_san_move(n9_d3, b9, "Kd2")
    n9_kd4, _ = add_san_move(n9_kd2, b9, "Kd4")
    n9_c5, _ = add_san_move(n9_kd4, b9, "c5")

    # Sideline 21.Nxb6
    b9_nxb6 = n9_kd4.board().copy()
    n_nxb6, _ = add_san_move(n9_kd4, b9_nxb6, "Nxb6")
    n_nxb6, _ = add_san_move(n_nxb6, b9_nxb6, "Nf6")
    n_nxb6, _ = add_san_move(n_nxb6, b9_nxb6, "Na4")
    n_nxb6, _ = add_san_move(n_nxb6, b9_nxb6, "Ne4+")
    n_nxb6, _ = add_san_move(n_nxb6, b9_nxb6, "Kd1")
    add_san_move(n_nxb6, b9_nxb6, "Nxg3", "Black dominates completely (-+).")

    n9_bxc5, _ = add_san_move(n9_c5, b9, "bxc5")
    n9_nd6, _ = add_san_move(n9_bxc5, b9, "Nd6")
    add_san_move(
        n9_nd6, b9, "Ne5",
        "White resigned. Black's passed pawns and dominant king are unstoppable (-+). 0-1"
    )

    games.append(g9)

    return games


def build_ch13_book_exercises():
    games = []

    # ----------------------------------------------------
    # Ex 13-1: J. Capablanca vs. V. Ragozin, Moscow 1936
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Realizing a Material Advantage - Exercise 01",
            "Site": "Moscow",
            "Date": "1936.??.??",
            "Round": "13.10",
            "White": "White to move",
            "Black": "Exercise 13-01",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="8/2pb1p2/r2k2pp/8/1P1K1P2/P3R2P/4N1P1/8 w - - 0 1",
        comment=(
            "EXERCISE 13-1 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n"
            "Target: Fix the queenside pawns and dominate the board!"
        )
    )
    b1 = g1.board()

    # Mainline: 1.Nc3! f5 2.b5! Ra8 3.Kc4! Be6+ 4.Kb4 c5+ 5.bxc6 Bg8 6.Nb5+ Kxc6 +- (2 points)
    n1_nc3, _ = add_san_move(
        g1, b1, "Nc3!",
        "Fixing the queenside pawns and activating the knight! (2 points).",
        cal=["e2c3"], nags=[1]
    )
    n1_f5, _ = add_san_move(n1_nc3, b1, "f5")
    n1_b5, _ = add_san_move(
        n1_f5, b1, "b5!",
        "Restricting the black rook and fixing the queenside.",
        cal=["b4b5"], nags=[1]
    )

    # Sideline 2...Rxa3
    b1_rxa3 = n1_b5.board()
    n_rxa3, _ = add_san_move(n1_b5, b1_rxa3, "Rxa3")
    n_rxa3, _ = add_san_move(n_rxa3, b1_rxa3, "Ne4+")
    n_rxa3, _ = add_san_move(n_rxa3, b1_rxa3, "fxe4")
    add_san_move(n_rxa3, b1_rxa3, "Rxa3", "White wins the exchange with a decisive endgame (+-).")

    n1_ra8, _ = add_san_move(n1_b5, b1, "Ra8")

    # Inaccurate candidate 3.a4?!
    b1_a4 = n1_ra8.board()
    n_a4, _ = add_san_move(n1_ra8, b1_a4, "a4", "Inaccurate move.")
    add_san_move(n_a4, b1_a4, "Be6", "Black activates the bishop with defensive counterplay (=).")

    n1_kc4, _ = add_san_move(
        n1_ra8, b1, "Kc4!",
        "King march forward to support the passed pawns!",
        cal=["d4c4"], nags=[1]
    )
    n1_be6, _ = add_san_move(n1_kc4, b1, "Be6+")
    n1_kb4, _ = add_san_move(n1_be6, b1, "Kb4")
    n1_c5, _ = add_san_move(n1_kb4, b1, "c5+")
    n1_bxc6, _ = add_san_move(n1_c5, b1, "bxc6")
    n1_bg8, _ = add_san_move(n1_bxc6, b1, "Bg8")
    n1_nb5, _ = add_san_move(n1_bg8, b1, "Nb5+")
    add_san_move(n1_nb5, b1, "Kxc6", "White retains a dominating position and extra pawn (+-).")

    games.append(g1)

    # ----------------------------------------------------
    # Ex 13-2: M. Glienke vs. Black, Bremen 1998
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Realizing a Material Advantage - Exercise 02",
            "Site": "Bremen",
            "Date": "1998.??.??",
            "Round": "13.11",
            "White": "Black to move",
            "Black": "Exercise 13-02",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="8/8/6p1/pp1k1p1p/3p3P/1P4P1/P1R1KP2/3r4 b - - 0 1",
        comment=(
            "EXERCISE 13-2 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "Black to move and win.\n"
            "Target: Transition to a won pawn ending!"
        )
    )
    b2 = g2.board()

    # Mainline: 1...d3+! 2.Kxd1 dxc2+ 3.Kxc2 Ke4 4.Kd2 Kf3 5.Ke1 f4! 6.gxf4 Kxf4 7.Ke2 Kg4 8.Ke3 Kxh4 -+ (2 points)
    n2_d3, _ = add_san_move(
        g2, b2, "d3+!",
        "Deflecting the white king and liquidating all pieces! (1 point).",
        cal=["d4d3"], nags=[1]
    )

    # Sideline 1...Rg1
    b2_rg1 = g2.board().copy()
    n_rg1, _ = add_san_move(g2, b2_rg1, "Rg1", "Inaccurate rook move.")
    add_san_move(n_rg1, b2_rg1, "Rc3", "White consolidates the defense (=).")

    n2_kxd1, _ = add_san_move(n2_d3, b2, "Kxd1")
    n2_dxc2, _ = add_san_move(n2_kxd1, b2, "dxc2+")
    n2_kxc2, _ = add_san_move(n2_dxc2, b2, "Kxc2")
    n2_ke4, _ = add_san_move(n2_kxc2, b2, "Ke4", "Centralizing the king toward White's kingside pawns.")
    n2_kd2, _ = add_san_move(n2_ke4, b2, "Kd2")
    n2_kf3, _ = add_san_move(n2_kd2, b2, "Kf3")
    n2_ke1, _ = add_san_move(n2_kf3, b2, "Ke1")
    n2_f4, _ = add_san_move(
        n2_ke1, b2, "f4!",
        "Breaching White's pawn chain! (1 point).",
        cal=["f5f4"], nags=[1]
    )
    n2_gxf4, _ = add_san_move(n2_f4, b2, "gxf4")
    n2_kxf4, _ = add_san_move(n2_gxf4, b2, "Kxf4")
    n2_ke2, _ = add_san_move(n2_kxf4, b2, "Ke2")
    n2_kg4, _ = add_san_move(n2_ke2, b2, "Kg4")
    n2_ke3, _ = add_san_move(n2_kg4, b2, "Ke3")
    add_san_move(n2_ke3, b2, "Kxh4", "Black scoops up the h4-pawn and wins easily (-+).")

    games.append(g2)

    # ----------------------------------------------------
    # Ex 13-3: White vs. N. Short, Linares 1992
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Realizing a Material Advantage - Exercise 03",
            "Site": "Linares",
            "Date": "1992.??.??",
            "Round": "13.12",
            "White": "White to move",
            "Black": "Exercise 13-03",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="7k/6p1/7p/4RN1r/5K2/6P1/8/8 w - - 0 1",
        comment=(
            "EXERCISE 13-3 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n"
            "Target: Force the correct piece exchange!"
        )
    )
    b3 = g3.board()

    # Mainline: 1.Nh4! +- (2 points)
    n3_nh4, _ = add_san_move(
        g3, b3, "Nh4!",
        "Forcing the correct exchange! Black's rook has nowhere to run. (2 points).",
        csl=["Gh4", "Gh5"], cal=["f5h4", "h4h5"], nags=[1]
    )

    # Sideline 1...Rxe5
    b3_rxe5 = n3_nh4.board().copy()
    n_rxe5, _ = add_san_move(n3_nh4, b3_rxe5, "Rxe5")
    n_rxe5, _ = add_san_move(n_rxe5, b3_rxe5, "Kxe5")
    n_rxe5, _ = add_san_move(n_rxe5, b3_rxe5, "g5")
    n_rxe5, _ = add_san_move(n_rxe5, b3_rxe5, "Nf3")
    n_rxe5, _ = add_san_move(n_rxe5, b3_rxe5, "Kg7")
    n_rxe5, _ = add_san_move(n_rxe5, b3_rxe5, "Kf5")
    n_rxe5, _ = add_san_move(n_rxe5, b3_rxe5, "Kf7")
    n_rxe5, _ = add_san_move(n_rxe5, b3_rxe5, "g4")
    n_rxe5, _ = add_san_move(n_rxe5, b3_rxe5, "Kg7")
    add_san_move(n_rxe5, b3_rxe5, "Nd4", "White wins easily in the pawn ending (+-).")

    # Sideline 1...g5+
    b3_g5 = n3_nh4.board().copy()
    n_g5, _ = add_san_move(n3_nh4, b3_g5, "g5+")
    add_san_move(n_g5, b3_g5, "Kg4", "White wins the pinned rook (+-).")

    # Sideline 1...Rxh4+
    b3_rxh4 = n3_nh4.board().copy()
    n_rxh4, _ = add_san_move(n3_nh4, b3_rxh4, "Rxh4+")
    n_rxh4, _ = add_san_move(n_rxh4, b3_rxh4, "gxh4")
    add_san_move(n_rxh4, b3_rxh4, "Kh7", "White's king infiltrates and wins the endgame (+-).")

    games.append(g3)

    # ----------------------------------------------------
    # Ex 13-4: White vs. N. Short, Dubai Olympiad 1986
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Realizing a Material Advantage - Exercise 04",
            "Site": "Dubai Olympiad",
            "Date": "1986.??.??",
            "Round": "13.13",
            "White": "White to move",
            "Black": "Exercise 13-04",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="3r3k/7p/1pr2b2/p2p4/8/P6Q/1P5P/5R1K w - - 0 1",
        comment=(
            "EXERCISE 13-4 (1 point)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n"
            "Target: Penetrate along the f-file and back rank!"
        )
    )
    b4 = g4.board()

    # Mainline: 1.Qh6! +- (1 point)
    n4_qh6, _ = add_san_move(
        g4, b4, "Qh6!",
        "Pinning the bishop and threatening back-rank mate with rook penetration! (1 point).",
        csl=["Gf6", "Gf8"], cal=["h3h6", "f1f8"], nags=[1]
    )

    # Sideline 1...Be7
    b4_be7 = n4_qh6.board()
    n_be7, _ = add_san_move(n4_qh6, b4_be7, "Be7")
    n_be7, _ = add_san_move(n_be7, b4_be7, "Rf8+!")
    n_be7, _ = add_san_move(n_be7, b4_be7, "Bxf8")
    add_san_move(n_be7, b4_be7, "Qxf8#", "Checkmate on the back rank!")

    # Sideline 1...Bg7
    b4_bg7 = n4_qh6.board().copy()
    n_bg7, _ = add_san_move(n4_qh6, b4_bg7, "Bg7")
    add_san_move(n_bg7, b4_bg7, "Qxc6", "White wins the undefended rook (+-).")

    games.append(g4)

    # ----------------------------------------------------
    # Ex 13-5: Zhuravlev Study
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Realizing a Material Advantage - Exercise 05",
            "Site": "Study",
            "Date": "2008.??.??",
            "Round": "13.14",
            "White": "White to move",
            "Black": "Exercise 13-05",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="7k/1b5p/2q3p1/5p2/2P4P/8/1P3Q2/2R3K1 w - - 0 1",
        comment=(
            "EXERCISE 13-5 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n"
            "Target: Return part of the material to stifle counterplay!"
        )
    )
    b5 = g5.board()

    # Mainline: 1.Qd4+ Kg8 2.Qd5+! Qxd5 3.cxd5 Bxd5 4.b4! Kf8 5.b5 Ke7 6.b6 Ke6 7.Rc7! +- (2 points)
    n5_qd4, _ = add_san_move(g5, b5, "Qd4+", "Centralizing queen check.", cal=["f2d4"])
    n5_kg8, _ = add_san_move(n5_qd4, b5, "Kg8")
    n5_qd5, _ = add_san_move(
        n5_kg8, b5, "Qd5+!",
        "Returning the queen to force liquidation into a won rook ending! (2 points).",
        cal=["d4d5"], nags=[1]
    )
    n5_qxd5, _ = add_san_move(n5_qd5, b5, "Qxd5")
    n5_cxd5, _ = add_san_move(n5_qxd5, b5, "cxd5")
    n5_bxd5, _ = add_san_move(n5_cxd5, b5, "Bxd5")
    n5_b4, _ = add_san_move(n5_bxd5, b5, "b4!", "Launching the outside passed b-pawn.", nags=[1])
    n5_kf8, _ = add_san_move(n5_b4, b5, "Kf8")
    n5_b5, _ = add_san_move(n5_kf8, b5, "b5")
    n5_ke7, _ = add_san_move(n5_b5, b5, "Ke7")
    n5_b6, _ = add_san_move(n5_ke7, b5, "b6")

    # Sideline 6...Kd6
    b5_kd6 = n5_b6.board()
    n_kd6, _ = add_san_move(n5_b6, b5_kd6, "Kd6")
    n_kd6, _ = add_san_move(n_kd6, b5_kd6, "Rd1!")
    n_kd6, _ = add_san_move(n_kd6, b5_kd6, "Kc6")
    add_san_move(n_kd6, b5_kd6, "Rxd5!", "Decisive rook sacrifice clearing the queening path (+-).")

    n5_ke6, _ = add_san_move(n5_b6, b5, "Ke6")
    add_san_move(
        n5_ke6, b5, "Rc7!",
        "Cutting off the black king and securing the b-pawn's promotion (+-).",
        cal=["c1c7"], nags=[1]
    )

    games.append(g5)

    # ----------------------------------------------------
    # Ex 13-6: J. Capablanca vs. V. Ragozin, Moscow 1936
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Realizing a Material Advantage - Exercise 06",
            "Site": "Moscow",
            "Date": "1936.??.??",
            "Round": "13.15",
            "White": "White to move",
            "Black": "Exercise 13-06",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="r5b1/8/2k3pp/1N3p2/1K3P2/P3R2P/6P1/8 w - - 0 1",
        comment=(
            "EXERCISE 13-6 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n"
            "Target: Advance methodically without rushing!"
        )
    )
    b6 = g6.board()

    # Mainline: 1.Rd3! g5 2.Rd6+ Kb7 3.fxg5! hxg5 4.Rg6 Rf8 5.Rxg5 +- (2 points)
    n6_rd3, _ = add_san_move(
        g6, b6, "Rd3!",
        "Seizing the open d-file with tempo! White does not rush. (2 points).",
        cal=["e3d3"], nags=[1]
    )
    n6_g5, _ = add_san_move(n6_rd3, b6, "g5")
    n6_rd6, _ = add_san_move(n6_g5, b6, "Rd6+")
    n6_kb7, _ = add_san_move(n6_rd6, b6, "Kb7")
    n6_fxg5, _ = add_san_move(
        n6_kb7, b6, "fxg5!",
        "Precise pawn trade opening paths for the rook.",
        nags=[1]
    )

    # Sideline 3.Rxh6?!
    b6_rxh6 = n6_kb7.board()
    n_rxh6, _ = add_san_move(n6_kb7, b6_rxh6, "Rxh6?!")
    n_rxh6, _ = add_san_move(n_rxh6, b6_rxh6, "gxf4")
    add_san_move(n_rxh6, b6_rxh6, "Nd4", "Less precise than the main line.")

    n6_hxg5, _ = add_san_move(n6_fxg5, b6, "hxg5")
    n6_rg6, _ = add_san_move(n6_hxg5, b6, "Rg6")
    n6_rf8, _ = add_san_move(n6_rg6, b6, "Rf8")
    add_san_move(n6_rf8, b6, "Rxg5", "White has won a second pawn and easily converts the ending (+-).")

    games.append(g6)

    # ----------------------------------------------------
    # Ex 13-7: White vs. G. Timoschenko, Ashkhabad 1978
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Realizing a Material Advantage - Exercise 07",
            "Site": "Ashkhabad",
            "Date": "1978.??.??",
            "Round": "13.16",
            "White": "White to move",
            "Black": "Exercise 13-07",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="8/k1q2p1p/8/1QN5/8/8/P4PPP/4b1K1 w - - 0 1",
        comment=(
            "EXERCISE 13-7 (1 point)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n"
            "Target: Force queen simplification!"
        )
    )
    b7 = g7.board()

    # Mainline: 1.Qd7! Kb6 2.Qxc7+ Kxc7 3.Kf1 Ba5 4.Ke2 Kc6 5.Ne4 Bd8 6.f4 h6 7.g4 Kd5 8.Ng3 +- (1 point)
    n7_qd7, _ = add_san_move(
        g7, b7, "Qd7!",
        "Simplifying the position by forcing a queen exchange! (1 point).",
        cal=["b5d7"], nags=[1]
    )
    n7_kb6, _ = add_san_move(n7_qd7, b7, "Kb6")
    n7_qxc7, _ = add_san_move(n7_kb6, b7, "Qxc7+")
    n7_kxc7, _ = add_san_move(n7_qxc7, b7, "Kxc7")
    n7_kf1, _ = add_san_move(n7_kxc7, b7, "Kf1")
    n7_ba5, _ = add_san_move(n7_kf1, b7, "Ba5")
    n7_ke2, _ = add_san_move(n7_ba5, b7, "Ke2")
    n7_kc6, _ = add_san_move(n7_ke2, b7, "Kc6")
    n7_ne4, _ = add_san_move(n7_kc6, b7, "Ne4")
    n7_bd8, _ = add_san_move(n7_ne4, b7, "Bd8")
    n7_f4, _ = add_san_move(n7_bd8, b7, "f4")
    n7_h6, _ = add_san_move(n7_f4, b7, "h6")
    n7_g4, _ = add_san_move(n7_h6, b7, "g4")
    n7_kd5, _ = add_san_move(n7_g4, b7, "Kd5")
    add_san_move(n7_kd5, b7, "Ng3", "White's extra piece easily decides the ending (+-).")

    games.append(g7)

    # ----------------------------------------------------
    # Ex 13-8: B. Smith vs. Black, Cherry Hill 2002
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "Realizing a Material Advantage - Exercise 08",
            "Site": "Cherry Hill",
            "Date": "2002.??.??",
            "Round": "13.17",
            "White": "Black to move",
            "Black": "Exercise 13-08",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="8/5p2/4p1p1/3nP1Nk/pr3P2/R2K2P1/8/8 b - - 0 1",
        comment=(
            "EXERCISE 13-8 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "Black to move and win.\n"
            "Target: Find the decisive tactical liquidation!"
        )
    )
    b8 = g8.board()

    # Mainline: 1...Nxf4+! 2.gxf4 Rxf4 -+ (2 points)
    n8_nxf4, _ = add_san_move(
        g8, b8, "Nxf4+!",
        "Decisive tactical liquidation destroying White's kingside pawns! (2 points).",
        cal=["d5f4"], nags=[1]
    )

    # Sideline 1...Kg4
    b8_kg4 = g8.board().copy()
    n_kg4, _ = add_san_move(g8, b8_kg4, "Kg4")
    add_san_move(n_kg4, b8_kg4, "Kd2", "White defends stubbornly.")

    n8_gxf4, _ = add_san_move(n8_nxf4, b8, "gxf4")
    add_san_move(
        n8_gxf4, b8, "Rxf4",
        "White resigned due to the simultaneous threats against the white knight and king (-+)."
    )

    games.append(g8)

    # ----------------------------------------------------
    # Ex 13-9: D. Pirrot vs. Black, Saarbrucken 2002
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "Realizing a Material Advantage - Exercise 09",
            "Site": "Saarbruecken",
            "Date": "2002.??.??",
            "Round": "13.18",
            "White": "Black to move",
            "Black": "Exercise 13-09",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="8/5Rbk/4p3/3pP2P/1P5p/3r4/3n4/6RK b - - 0 1",
        comment=(
            "EXERCISE 13-9 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "Black to move and win.\n"
            "Target: Trade rooks to eliminate all counterplay!"
        )
    )
    b9 = g9.board()

    # Mainline: 1...Rh3+! 2.Kg2 Rg3+! 3.Kh1 Rxg1+ 4.Kxg1 Kh6! 5.b5 Bxe5 6.b6 Bd4+ 7.Kg2 Bxb6 8.Rf6+ Kxh5 -+ (2 points)
    n9_rh3, _ = add_san_move(
        g9, b9, "Rh3+!",
        "Beginning the forcing rook liquidation! (1 point).",
        cal=["d3h3"], nags=[1]
    )
    n9_kg2, _ = add_san_move(n9_rh3, b9, "Kg2")
    n9_rg3, _ = add_san_move(
        n9_kg2, b9, "Rg3+!",
        "Forcing the trade of major pieces.",
        cal=["h3g3"], nags=[1]
    )
    n9_kh1, _ = add_san_move(n9_rg3, b9, "Kh1")
    n9_rxg1, _ = add_san_move(n9_kh1, b9, "Rxg1+")
    n9_kxg1, _ = add_san_move(n9_rxg1, b9, "Kxg1")
    n9_kh6, _ = add_san_move(
        n9_kxg1, b9, "Kh6!",
        "Quiet king centralization collecting White's pawns! (1 point).",
        cal=["h7h6"], nags=[1]
    )
    n9_b5, _ = add_san_move(n9_kh6, b9, "b5")
    n9_bxe5, _ = add_san_move(n9_b5, b9, "Bxe5")
    n9_b6, _ = add_san_move(n9_bxe5, b9, "b6")
    n9_bd4, _ = add_san_move(n9_b6, b9, "Bd4+")
    n9_kg2_2, _ = add_san_move(n9_bd4, b9, "Kg2")
    n9_bxb6, _ = add_san_move(n9_kg2_2, b9, "Bxb6")
    n9_rf6, _ = add_san_move(n9_bxb6, b9, "Rf6+")
    add_san_move(n9_rf6, b9, "Kxh5", "Black easily wins with extra minor pieces (-+).")

    games.append(g9)

    # ----------------------------------------------------
    # Ex 13-10: White vs. I. Nemet, Swiss Team Ch 2001
    # ----------------------------------------------------
    g10 = create_game(
        headers={
            "Event": "Realizing a Material Advantage - Exercise 10",
            "Site": "Swiss Team Ch",
            "Date": "2001.??.??",
            "Round": "13.19",
            "White": "White to move",
            "Black": "Exercise 13-10",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="4Q3/4p1k1/4Pb2/5Pp1/8/5qNK/5P2/8 w - - 0 1",
        comment=(
            "EXERCISE 13-10 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n"
            "Target: Force queen trade to snuff out counterplay!"
        )
    )
    b10 = g10.board()

    # Mainline: 1.Qg6+! Kh8 2.Qh5+! Qxh5+ 3.Nxh5 Bd4 4.f6! +- (2 points)
    n10_qg6, _ = add_san_move(
        g10, b10, "Qg6+",
        "Checking the king into the corner! (1 point).",
        cal=["e8g6"], nags=[1]
    )

    # Alternative candidate 1.Qf7+
    b10_qf7 = g10.board().copy()
    n_qf7, _ = add_san_move(g10, b10_qf7, "Qf7+", "Equally good first move giving full credit.")
    n_qf7, _ = add_san_move(n_qf7, b10_qf7, "Kh8")
    add_san_move(n_qf7, b10_qf7, "Qh5+", "Transposing to the queen liquidation.")

    n10_kh8, _ = add_san_move(n10_qg6, b10, "Kh8")
    n10_qh5, _ = add_san_move(
        n10_kh8, b10, "Qh5+!",
        "Offering the decisive queen exchange! (1 point).",
        cal=["g6h5"], nags=[1]
    )
    n10_qxh5, _ = add_san_move(n10_qh5, b10, "Qxh5+")
    n10_nxh5, _ = add_san_move(n10_qxh5, b10, "Nxh5")
    n10_bd4, _ = add_san_move(n10_nxh5, b10, "Bd4")
    add_san_move(
        n10_bd4, b10, "f6!",
        "Decisive passed pawn push securing victory (+-).",
        cal=["f5f6"], nags=[1]
    )

    games.append(g10)

    # ----------------------------------------------------
    # Ex 13-11: White vs. E. Lobron, Stockholm 2003
    # ----------------------------------------------------
    g11 = create_game(
        headers={
            "Event": "Realizing a Material Advantage - Exercise 11",
            "Site": "Stockholm",
            "Date": "2003.??.??",
            "Round": "13.20",
            "White": "White to move",
            "Black": "Exercise 13-11",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="4b1k1/1p3p1p/2r1pp2/p7/1P6/P7/B1n2PPP/2R1R1K1 w - - 0 1",
        comment=(
            "EXERCISE 13-11 (1 point)\n"
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n"
            "Target: Trap the advanced knight!"
        )
    )
    b11 = g11.board()

    # Mainline: 1.b5! Rc3 2.Bb1! +- (1 point)
    n11_b5, _ = add_san_move(
        g11, b11, "b5!",
        "Deflecting the rook and paving the way to trap the knight! (1 point).",
        cal=["b4b5"], nags=[1]
    )

    # Blunder sideline 1.Re4?
    b11_re4 = g11.board().copy()
    n_re4, _ = add_san_move(g11, b11_re4, "Re4?", "Blunder allowing counterplay.")
    n_re4, _ = add_san_move(n_re4, b11_re4, "axb4")
    n_re4, _ = add_san_move(n_re4, b11_re4, "axb4")
    add_san_move(n_re4, b11_re4, "Nxb4!", "Black equalizes with tactics (-+).")

    n11_rc3, _ = add_san_move(n11_b5, b11, "Rc3")

    # Sideline 1...Rc7
    b11_rc7 = n11_b5.board()
    n_rc7, _ = add_san_move(n11_b5, b11_rc7, "Rc7")
    n_rc7, _ = add_san_move(n_rc7, b11_rc7, "Bb1!")
    n_rc7, _ = add_san_move(n_rc7, b11_rc7, "Nxe1")
    n_rc7, _ = add_san_move(n_rc7, b11_rc7, "Rxc7")
    n_rc7, _ = add_san_move(n_rc7, b11_rc7, "Bxb5")
    add_san_move(n_rc7, b11_rc7, "Rc3!", "White wins a clean piece (+-).")

    add_san_move(
        n11_rc3, b11, "Bb1!",
        "Pinning and winning the c2-knight along the file (+-)!",
        csl=["Gc2"], cal=["b1c2", "c1c2"], nags=[1]
    )

    games.append(g11)

    # ----------------------------------------------------
    # Ex 13-12: S. Djuric vs. Black, Sarajevo 1984
    # ----------------------------------------------------
    g12 = create_game(
        headers={
            "Event": "Realizing a Material Advantage - Exercise 12",
            "Site": "Sarajevo",
            "Date": "1984.??.??",
            "Round": "13.21",
            "White": "Black to move",
            "Black": "Exercise 13-12",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="8/8/8/8/1R1P4/2P2kb1/7r/6K1 b - - 0 1",
        comment=(
            "EXERCISE 13-12 (2 points)\n"
            "Position given as a starting diagram.\n\n"
            "Black to move and win.\n"
            "Target: Construct an inescapable mating net!\n\n"
            "Scoring Guide:\n"
            "Maximum score: 21 points.\n"
            "18-21 points: Excellent.\n"
            "15-17 points: Good.\n"
            "11-14 points: Pass mark.\n"
            "If you scored less than 11 points, review the theory and retry the exercises."
        )
    )
    b12 = g12.board()

    # Mainline: 1...Rh8! 2.Rb2 Re8! -+ (2 points)
    n12_rh8, _ = add_san_move(
        g12, b12, "Rh8!",
        "Setting up back-rank mating threats! (1 point).",
        csl=["Gh1"], cal=["h2h8"], nags=[1]
    )
    n12_rb2, _ = add_san_move(n12_rh8, b12, "Rb2")
    add_san_move(
        n12_rb2, b12, "Re8!",
        "White resigned due to the unstoppable back-rank checkmate threats! (1 point).",
        csl=["Ge1"], cal=["e8e1"], nags=[1]
    )

    games.append(g12)

    return games


def get_all_ch13_games():
    theory = build_ch13_theory()
    book = build_ch13_book_exercises()
    lichess = process_lichess_exercises(
        "chapters/yusupov_fundamentals_1/Chapter13_Realizing_a_material_advantage/lichess_exercises.json",
        13,
        "Realizing a Material Advantage"
    )
    return theory, book, lichess


def main():
    print("Generating Chapter 13 PGNs...")
    theory, book, lichess = get_all_ch13_games()
    all_games = theory + book + lichess
    print(f"Chapter 13: {len(theory)} Theory + {len(book)} Book + {len(lichess)} Lichess = {len(all_games)} Total")

    ch_dir = "chapters/yusupov_fundamentals_1/Chapter13_Realizing_a_material_advantage"
    pgn_db = "PGN Database/yusupov_fundamentals_1"
    mod_db = os.path.join(pgn_db, "modules")

    os.makedirs(ch_dir, exist_ok=True)
    os.makedirs(mod_db, exist_ok=True)

    # 1. Chapter PGN
    ch_pgn_path = os.path.join(ch_dir, "Chapter13_Realizing_a_material_advantage.pgn")
    save_pgn_file(all_games, ch_pgn_path)
    print(f"Wrote {len(all_games)} games to {ch_pgn_path}")

    # 2. Database PGN
    db_pgn_path = os.path.join(pgn_db, "Chapter13_Realizing_a_material_advantage.pgn")
    save_pgn_file(all_games, db_pgn_path)
    print(f"Wrote {len(all_games)} games to {db_pgn_path}")

    # 3. Theory Module
    th_path = os.path.join(mod_db, "Chapter13_Theory.pgn")
    save_pgn_file(theory, th_path)
    print(f"Wrote {len(theory)} games to {th_path}")

    # 4. Book Exercises Module
    bk_path = os.path.join(mod_db, "Chapter13_Book_Exercises.pgn")
    save_pgn_file(book, bk_path)
    print(f"Wrote {len(book)} games to {bk_path}")

    # 5. Lichess Exercises Module
    lic_path = os.path.join(mod_db, "Chapter13_Lichess_Exercises.pgn")
    save_pgn_file(lichess, lic_path)
    print(f"Wrote {len(lichess)} games to {lic_path}")

    print("ALL CHAPTER 13 PGN FILES SYNCHRONIZED SUCCESSFULLY!")


if __name__ == "__main__":
    main()
