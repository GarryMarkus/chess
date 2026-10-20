"""
Chapter 02: Pawn Weaknesses - Complete PGN Generator (v2.1 Guideline Compliant)
Course: Boost Your Chess 1: The Fundamentals
Course ID: yusupov_boost_1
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


def build_boost_ch02_theory():
    theory_games = []

    # ----------------------------------------------------
    # 2.01: Y. Averbakh - M. Taimanov, Moscow 1948
    # ----------------------------------------------------
    h1 = {
        "Event": "Pawn weaknesses - Averbakh 1948",
        "Site": "Moscow",
        "Date": "1948.??.??",
        "Round": "2.01",
        "White": "Y. Averbakh",
        "Black": "M. Taimanov",
        "Result": "1-0",
        "FEN": "4kn2/3pn2p/1pr5/5p2/5N2/P2RB3/5PPP/3K4 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Pawn Islands in the Endgame"
    }
    c1 = (
        "Position given as a starting diagram.\n\n"
        "Black has four pawn islands to worry about, whereas White has only two. "
        "White's pawn structure is considerably better, enabling an attack against each opposing pawn "
        "weakness in turn. This advantage is simplest to exploit in the endgame, where the opponent "
        "enjoys less counterplay."
    )
    g1 = create_game(h1, fen=h1["FEN"], comment=c1, csl=["Gb6", "Gd7", "Gf5", "Gh7"], cal=["Wd3b3"])
    b1 = g1.board()

    # Move 1 White: 1.Rb3
    n1_1, _ = add_san_move(g1, b1, "Rb3", "Targeting the weak queenside pawn on b6.")
    # Move 1 Black: 1...Nc8
    n1_2, _ = add_san_move(n1_1, b1, "Nc8")

    # Move 2 White: 2.Rb5
    n1_3, _ = add_san_move(n1_2, b1, "Rb5", "Switching targets to pressure another isolated pawn.")

    # Move 2 Black Mainline FIRST: 2...Rc3
    b_pre2b = b1.copy()
    n1_4, _ = add_san_move(n1_3, b1, "Rc3", "Seeking counterplay against White's queenside.")

    # Move 2 Black Sideline: 2...Rf6
    b_rf6 = b_pre2b.copy()
    n_rf6, _ = add_san_move(n1_3, b_rf6, "Rf6", "Passive defence holds out no prospects.")
    n_rf6, _ = add_san_move(n_rf6, b_rf6, "Nd5")
    n_rf6, _ = add_san_move(n_rf6, b_rf6, "Rd6")
    n_rf6, _ = add_san_move(n_rf6, b_rf6, "Ke2")
    n_rf6, _ = add_san_move(n_rf6, b_rf6, "Na7")
    n_rf6, _ = add_san_move(n_rf6, b_rf6, "Nc7+", "Tactical check driving the king into danger.")
    n_rf6, _ = add_san_move(n_rf6, b_rf6, "Kd8")
    add_san_move(n_rf6, b_rf6, "Rxf5", "Decisive material advantage for White.")

    # Move 3 White: 3.Re5+!
    n1_5, _ = add_san_move(n1_4, b1, "Re5+!", "A useful intermediate check disrupting Black's defensive coordination.", nags=[1])

    # Move 3 Black Mainline FIRST: 3...Ne6
    b_pre3b = b1.copy()
    n1_6, _ = add_san_move(n1_5, b1, "Ne6")

    # Move 3 Black Sideline: 3...Kd8
    b_kd8 = b_pre3b.copy()
    n_kd8, _ = add_san_move(n1_5, b_kd8, "Kd8", "Bad for Black due to the knight threat.")
    add_san_move(n_kd8, b_kd8, "Nd5", "Threatening a decisive bishop check on the dark diagonal.")

    # Move 4 White: 4.Nxe6
    n1_7, _ = add_san_move(n1_6, b1, "Nxe6")
    n1_8, _ = add_san_move(n1_7, b1, "dxe6")
    n1_9, _ = add_san_move(n1_8, b1, "Rxe6+")
    n1_10, _ = add_san_move(n1_9, b1, "Kf7")

    # Move 6 White: 6.Rh6
    n1_11, _ = add_san_move(n1_10, b1, "Rh6", "Another point of attack is quickly found.")

    # Move 6 Black Mainline FIRST: 6...Kg8
    b_pre6b = b1.copy()
    n1_12, _ = add_san_move(n1_11, b1, "Kg8")

    # Move 6 Black Sideline: 6...Kg7
    b_kg7 = b_pre6b.copy()
    n_kg7, _ = add_san_move(n1_11, b_kg7, "Kg7")
    n_kg7, _ = add_san_move(n_kg7, b_kg7, "Bd4+")
    n_kg7, _ = add_san_move(n_kg7, b_kg7, "Kxh6")
    add_san_move(n_kg7, b_kg7, "Bxc3", "Leads to a simple winning endgame as the queenside pawns fall.")

    # Continuation
    n1_13, _ = add_san_move(n1_12, b1, "Rf6")
    n1_14, _ = add_san_move(n1_13, b1, "Rxa3")
    n1_15, _ = add_san_move(n1_14, b1, "Bh6", "Creating decisive mating threats. Immediate rook capture on f5 is also winning.")
    n1_16, _ = add_san_move(n1_15, b1, "Rd3+")
    n1_17, _ = add_san_move(n1_16, b1, "Ke2")
    n1_18, _ = add_san_move(n1_17, b1, "Rd8")
    n1_19, _ = add_san_move(n1_18, b1, "Rxf5")
    n1_20, _ = add_san_move(n1_19, b1, "Nd6")
    n1_21, _ = add_san_move(n1_20, b1, "Rf4")
    n1_22, _ = add_san_move(n1_21, b1, "b5")
    n1_23, _ = add_san_move(n1_22, b1, "h4")
    n1_24, _ = add_san_move(n1_23, b1, "Nc4")
    n1_25, _ = add_san_move(n1_24, b1, "h5")
    n1_26, _ = add_san_move(n1_25, b1, "Rb8")
    n1_27, _ = add_san_move(n1_26, b1, "Kd3")
    n1_28, _ = add_san_move(n1_27, b1, "Ne5+")
    n1_29, _ = add_san_move(n1_28, b1, "Kd4")
    n1_30, _ = add_san_move(n1_29, b1, "Nd7")
    n1_31, _ = add_san_move(n1_30, b1, "Kc3")
    n1_32, _ = add_san_move(n1_31, b1, "b4+")
    n1_33, _ = add_san_move(n1_32, b1, "Kb2")
    n1_34, _ = add_san_move(n1_33, b1, "Rb6")
    n1_35, _ = add_san_move(n1_34, b1, "Rg4+")
    n1_36, _ = add_san_move(n1_35, b1, "Kf7")
    n1_37, _ = add_san_move(n1_36, b1, "Rg7+")
    n1_38, _ = add_san_move(n1_37, b1, "Ke6")
    n1_39, _ = add_san_move(n1_38, b1, "Rxh7")
    n1_40, _ = add_san_move(n1_39, b1, "Rb5")
    n1_41, _ = add_san_move(n1_40, b1, "Bg7")
    n1_42, _ = add_san_move(n1_41, b1, "b3")
    n1_43, _ = add_san_move(n1_42, b1, "Bd4")
    n1_44, _ = add_san_move(n1_43, b1, "Rd5")
    n1_45, _ = add_san_move(n1_44, b1, "Be3")
    n1_46, _ = add_san_move(n1_45, b1, "Rb5")
    n1_47, _ = add_san_move(n1_46, b1, "Bd4")
    n1_48, _ = add_san_move(n1_47, b1, "Rd5")
    n1_49, _ = add_san_move(n1_48, b1, "Bc3")
    n1_50, _ = add_san_move(n1_49, b1, "Rb5")
    n1_51, _ = add_san_move(n1_50, b1, "Rxd7")
    n1_52, _ = add_san_move(n1_51, b1, "Kxd7")
    n1_53, _ = add_san_move(n1_52, b1, "g4")
    n1_54, _ = add_san_move(n1_53, b1, "Ke6")
    n1_55, _ = add_san_move(n1_54, b1, "h6")
    n1_56, _ = add_san_move(n1_55, b1, "Rb7")
    n1_57, _ = add_san_move(n1_56, b1, "f4")
    n1_58, _ = add_san_move(n1_57, b1, "Kd5")
    n1_59, _ = add_san_move(n1_58, b1, "Bg7")
    n1_60, _ = add_san_move(n1_59, b1, "Kc4")
    n1_61, _ = add_san_move(n1_60, b1, "h7")
    n1_62, _ = add_san_move(n1_61, b1, "Re7")
    n1_63, _ = add_san_move(n1_62, b1, "h8=Q")
    n1_64, _ = add_san_move(n1_63, b1, "Re2+")
    add_san_move(n1_64, b1, "Kc1", "Black resigns as White queens a second pawn.")

    theory_games.append(g1)

    # ----------------------------------------------------
    # 2.02: B. Spassky - Y. Averbakh, Kharkov 1963
    # ----------------------------------------------------
    h2 = {
        "Event": "Pawn weaknesses - Spassky vs Averbakh",
        "Site": "Kharkov",
        "Date": "1963.??.??",
        "Round": "2.02",
        "White": "B. Spassky",
        "Black": "Y. Averbakh",
        "Result": "1-0",
        "FEN": "r1bq1rk1/3n1ppp/p2p1b2/1p4B1/3pP3/5N1P/PPB2PP1/R2QR1K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Fixing and Attacking the Backward Pawn"
    }
    c2 = (
        "Position given as a starting diagram.\n\n"
        "White wins back the pawn and is better placed, since Black has more pawn islands. "
        "The backward pawn on d6 is particularly weak. White directs major pieces against "
        "the pawn weakness while preventing enemy counterplay."
    )
    g2 = create_game(h2, fen=h2["FEN"], comment=c2, csl=["Gd6"], cal=["Wd1d4", "We1e8"])
    b2 = g2.board()

    # Move 1 White: 1.Bxf6
    n2_1, _ = add_san_move(g2, b2, "Bxf6")
    n2_2, _ = add_san_move(n2_1, b2, "Qxf6")

    # Move 2 White Mainline FIRST: 2.Nxd4!
    b_pre2w = b2.copy()
    n2_3, _ = add_san_move(n2_2, b2, "Nxd4", "Recapturing with the knight preserves superior central control.")

    # Move 2 White Sideline: 2.Qxd4?!
    b_qxd4 = b_pre2w.copy()
    n_qxd4, _ = add_san_move(n2_2, b_qxd4, "Qxd4", "The queen recapture allows Black to keep queens on the board.")
    add_san_move(n_qxd4, b_qxd4, "Ne5", "Black gains central activity and avoids exchanging.")

    # Move 2 Black Mainline FIRST: 2...Ne5
    b_pre2b = b2.copy()
    n2_4, _ = add_san_move(n2_3, b2, "Ne5")

    # Move 2 Black Sideline 1: 2...Nc5
    b_nc5 = b_pre2b.copy()
    n_nc5, _ = add_san_move(n2_3, b_nc5, "Nc5")
    n_nc5, _ = add_san_move(n_nc5, b_nc5, "b4")
    n_nc5, _ = add_san_move(n_nc5, b_nc5, "Ne6")
    n_nc5, _ = add_san_move(n_nc5, b_nc5, "Nf5")
    n_nc5, _ = add_san_move(n_nc5, b_nc5, "Nf4")
    add_san_move(n_nc5, b_nc5, "Qf3", "White stands clearly better.")

    # Move 2 Black Sideline 2: 2...Bb7
    b_bb7 = b_pre2b.copy()
    n_bb7, _ = add_san_move(n2_3, b_bb7, "Bb7")
    n_bb7, _ = add_san_move(n_bb7, b_bb7, "Nf5")
    n_bb7, _ = add_san_move(n_bb7, b_bb7, "Qxb2")
    add_san_move(n_bb7, b_bb7, "Nxd6", "White secures a magnificent outpost on d6.")

    # Move 3 White: 3.Bb3
    n2_5, _ = add_san_move(n2_4, b2, "Bb3")
    # Move 3 Black: 3...Bd7
    n2_6, _ = add_san_move(n2_5, b2, "Bd7", "Developing to control the central outposts.")

    # Move 4 White Mainline FIRST: 4.Rc1
    b_pre4w = b2.copy()
    n2_7, _ = add_san_move(n2_6, b2, "Rc1")

    # Move 4 White Sideline: 4.Qd2
    b_qd2 = b_pre4w.copy()
    add_san_move(n2_6, b_qd2, "Qd2", "Somewhat more precise move order.")

    # Move 4 Black: 4...Rac8
    n2_8, _ = add_san_move(n2_7, b2, "Rac8")
    # Move 5 White: 5.Qd2
    n2_9, _ = add_san_move(n2_8, b2, "Qd2")

    # Move 5 Black Mainline FIRST: 5...Ng6
    b_pre5b = b2.copy()
    n2_10, _ = add_san_move(n2_9, b2, "Ng6")

    # Move 5 Black Sideline: 5...Rxc1
    b_rxc1 = b_pre5b.copy()
    n_rxc1, _ = add_san_move(n2_9, b_rxc1, "Rxc1")
    n_rxc1, _ = add_san_move(n_rxc1, b_rxc1, "Rxc1")
    n_rxc1, _ = add_san_move(n_rxc1, b_rxc1, "Rc8")
    n_rxc1, _ = add_san_move(n_rxc1, b_rxc1, "Rd1")
    n_rxc1, _ = add_san_move(n_rxc1, b_rxc1, "Qg6")
    n_rxc1, _ = add_san_move(n_rxc1, b_rxc1, "Qe3")
    n_rxc1, _ = add_san_move(n_rxc1, b_rxc1, "Nc4")
    n_rxc1, _ = add_san_move(n_rxc1, b_rxc1, "Bxc4")
    n_rxc1, _ = add_san_move(n_rxc1, b_rxc1, "bxc4")
    n_rxc1, _ = add_san_move(n_rxc1, b_rxc1, "Ne2")
    n_rxc1, _ = add_san_move(n_rxc1, b_rxc1, "Bc6")
    n_rxc1, _ = add_san_move(n_rxc1, b_rxc1, "Ng3")
    n_rxc1, _ = add_san_move(n_rxc1, b_rxc1, "Re8")
    n_rxc1, _ = add_san_move(n_rxc1, b_rxc1, "Qb6")
    n_rxc1, _ = add_san_move(n_rxc1, b_rxc1, "Bxe4")
    add_san_move(n_rxc1, b_rxc1, "Rxd6", "White wins the weakness and retains a solid plus.")

    # Move 6 White: 6.Rcd1!
    n2_11, _ = add_san_move(n2_10, b2, "Rcd1!", "Maintaining pressure down the d-file.")

    # Move 6 Black Mainline FIRST: 6...Ne5
    b_pre6b = b2.copy()
    n2_12, _ = add_san_move(n2_11, b2, "Ne5")

    # Move 6 Black Sideline: 6...Nf4
    b_nf4 = b_pre6b.copy()
    n_nf4, _ = add_san_move(n2_11, b_nf4, "Nf4")
    add_san_move(n_nf4, b_nf4, "Ne2", "Driving the piece back with advantage.")

    # Move 7 White: 7.f4
    n2_13, _ = add_san_move(n2_12, b2, "f4", "Driving away the active knight.")
    n2_14, _ = add_san_move(n2_13, b2, "Nc4")
    n2_15, _ = add_san_move(n2_14, b2, "Bxc4")

    # Move 8 Black Mainline FIRST: 8...bxc4
    b_pre8b = b2.copy()
    n2_16, _ = add_san_move(n2_15, b2, "bxc4")

    # Move 8 Black Sideline: 8...Rxc4
    b_rxc4 = b_pre8b.copy()
    n_rxc4, _ = add_san_move(n2_15, b_rxc4, "Rxc4")
    n_rxc4, _ = add_san_move(n_rxc4, b_rxc4, "b3")
    n_rxc4, _ = add_san_move(n_rxc4, b_rxc4, "Rc7")
    n_rxc4, _ = add_san_move(n_rxc4, b_rxc4, "Nf3")
    n_rxc4, _ = add_san_move(n_rxc4, b_rxc4, "Rc6")
    add_san_move(n_rxc4, b_rxc4, "e5", "White breaks in the centre and wins the pawn.")

    # Move 9 White: 9.Ne2!
    n2_17, _ = add_san_move(n2_16, b2, "Ne2!", "A profound regrouping. White brings the knight to the c3-square to guard the central e-pawn, keeps the d-file open, and fixes the backward pawn on the d-file.", nags=[1])
    n2_18, _ = add_san_move(n2_17, b2, "Ba4")
    n2_19, _ = add_san_move(n2_18, b2, "Rc1")
    n2_20, _ = add_san_move(n2_19, b2, "Rfd8")
    n2_21, _ = add_san_move(n2_20, b2, "Nc3")
    n2_22, _ = add_san_move(n2_21, b2, "Bc6")
    n2_23, _ = add_san_move(n2_22, b2, "Rcd1")

    # Move 12 Black Mainline FIRST: 12...h6
    b_pre12b = b2.copy()
    n2_24, _ = add_san_move(n2_23, b2, "h6")

    # Move 12 Black Sideline: 12...Rb8
    b_rb8 = b_pre12b.copy()
    n_rb8, _ = add_san_move(n2_23, b_rb8, "Rb8")
    add_san_move(n_rb8, b_rb8, "Re2", "Transposes directly to the game continuation.")

    # Continuation
    n2_25, _ = add_san_move(n2_24, b2, "Qe3")
    n2_26, _ = add_san_move(n2_25, b2, "Rb8")
    n2_27, _ = add_san_move(n2_26, b2, "Re2")
    n2_28, _ = add_san_move(n2_27, b2, "Rbc8")
    n2_29, _ = add_san_move(n2_28, b2, "Rd4")
    n2_30, _ = add_san_move(n2_29, b2, "Bb7")
    n2_31, _ = add_san_move(n2_30, b2, "Red2")
    n2_32, _ = add_san_move(n2_31, b2, "Qe7")
    n2_33, _ = add_san_move(n2_32, b2, "Qg3!", "Provoking further concessions on the kingside.")
    n2_34, _ = add_san_move(n2_33, b2, "Kf8")
    n2_35, _ = add_san_move(n2_34, b2, "f5")

    # Move 18 Black Mainline FIRST: 18...Re8
    b_pre18b = b2.copy()
    n2_36, _ = add_san_move(n2_35, b2, "Re8")

    # Move 18 Black Sideline: 18...Rc6
    b_rc6 = b_pre18b.copy()
    n_rc6, _ = add_san_move(n2_35, b_rc6, "Rc6")
    add_san_move(n_rc6, b_rc6, "e5!", "Decisive central breakthrough.")

    # Move 19 White: 19.Rxd6
    n2_37, _ = add_san_move(n2_36, b2, "Rxd6", "White harvests the weak pawn.")

    # Move 19 Black Mainline FIRST: 19...Qe5
    b_pre19b = b2.copy()
    n2_38, _ = add_san_move(n2_37, b2, "Qe5")

    # Move 19 Black Sideline: 19...Bxe4
    b_bxe4 = b_pre19b.copy()
    n_bxe4, _ = add_san_move(n2_37, b_bxe4, "Bxe4")
    n_bxe4, _ = add_san_move(n_bxe4, b_bxe4, "f6")
    n_bxe4, _ = add_san_move(n_bxe4, b_bxe4, "gxf6")
    n_bxe4, _ = add_san_move(n_bxe4, b_bxe4, "Re2")
    n_bxe4, _ = add_san_move(n_bxe4, b_bxe4, "Rcd8")
    n_bxe4, _ = add_san_move(n_bxe4, b_bxe4, "Rxd8")
    n_bxe4, _ = add_san_move(n_bxe4, b_bxe4, "Qxd8")
    n_bxe4, _ = add_san_move(n_bxe4, b_bxe4, "Rxe4")
    n_bxe4, _ = add_san_move(n_bxe4, b_bxe4, "Rxe4")
    n_bxe4, _ = add_san_move(n_bxe4, b_bxe4, "Nxe4")
    n_bxe4, _ = add_san_move(n_bxe4, b_bxe4, "Qd4+")
    add_san_move(n_bxe4, b_bxe4, "Nf2", "White remains a full piece ahead and easily wins.")

    # Endgame conversion
    n2_39, _ = add_san_move(n2_38, b2, "Qxe5")
    n2_40, _ = add_san_move(n2_39, b2, "Rxe5")
    n2_41, _ = add_san_move(n2_40, b2, "R2d4")
    n2_42, _ = add_san_move(n2_41, b2, "a5")
    n2_43, _ = add_san_move(n2_42, b2, "Rb6")
    n2_44, _ = add_san_move(n2_43, b2, "Ba8")
    n2_45, _ = add_san_move(n2_44, b2, "Ra6")
    n2_46, _ = add_san_move(n2_45, b2, "Ke8")
    n2_47, _ = add_san_move(n2_46, b2, "Kf2")
    n2_48, _ = add_san_move(n2_47, b2, "Kf8")
    n2_49, _ = add_san_move(n2_48, b2, "Ke3")
    n2_50, _ = add_san_move(n2_49, b2, "Rec5")
    n2_51, _ = add_san_move(n2_50, b2, "Rd7")
    n2_52, _ = add_san_move(n2_51, b2, "Bc6")
    n2_53, _ = add_san_move(n2_52, b2, "Rda7")
    n2_54, _ = add_san_move(n2_53, b2, "a4")
    n2_55, _ = add_san_move(n2_54, b2, "Kd4")
    n2_56, _ = add_san_move(n2_55, b2, "Be8")
    n2_57, _ = add_san_move(n2_56, b2, "Rb6")
    n2_58, _ = add_san_move(n2_57, b2, "h5")
    n2_59, _ = add_san_move(n2_58, b2, "g4")
    n2_60, _ = add_san_move(n2_59, b2, "h4")
    n2_61, _ = add_san_move(n2_60, b2, "Rbb7")
    n2_62, _ = add_san_move(n2_61, b2, "R5c6")
    n2_63, _ = add_san_move(n2_62, b2, "Nd5")
    n2_64, _ = add_san_move(n2_63, b2, "Rd8")
    n2_65, _ = add_san_move(n2_64, b2, "g5")
    n2_66, _ = add_san_move(n2_65, b2, "Rcd6")
    n2_67, _ = add_san_move(n2_66, b2, "Kxc4")
    n2_68, _ = add_san_move(n2_67, b2, "Rc6+")
    n2_69, _ = add_san_move(n2_68, b2, "Kd4")
    n2_70, _ = add_san_move(n2_69, b2, "Rc2")
    n2_71, _ = add_san_move(n2_70, b2, "Ke5")
    n2_72, _ = add_san_move(n2_71, b2, "Rc4")
    n2_73, _ = add_san_move(n2_72, b2, "g6")
    n2_74, _ = add_san_move(n2_73, b2, "f6+")
    n2_75, _ = add_san_move(n2_74, b2, "Nxf6")
    n2_76, _ = add_san_move(n2_75, b2, "gxf6+")
    n2_77, _ = add_san_move(n2_76, b2, "Kxf6")
    n2_78, _ = add_san_move(n2_77, b2, "Rc6+")
    add_san_move(n2_78, b2, "Kg5", "Black resigns as the king and passed pawns decide the game.")

    theory_games.append(g2)

    # ----------------------------------------------------
    # 2.03: E. Eger - M. Taimanov, Luxembourg 1963
    # ----------------------------------------------------
    h3 = {
        "Event": "Pawn weaknesses - Eger vs Taimanov",
        "Site": "Luxembourg",
        "Date": "1963.??.??",
        "Round": "2.03",
        "White": "E. Eger",
        "Black": "M. Taimanov",
        "Result": "0-1",
        "FEN": "r1qr2k1/1pp2pb1/2n1bnpp/p3p3/4P3/1PP2NPP/PBQN1PBK/R2R4 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Shattering the Opponent's Pawn Structure"
    }
    c3 = (
        "Position given as a starting diagram.\n\n"
        "Black demonstrates how to obtain a superior pawn structure by provoking structural "
        "damage on the enemy queenside."
    )
    g3 = create_game(h3, fen=h3["FEN"], comment=c3, csl=["Ga5", "Gb3"], cal=["Ba5a4"])
    b3 = g3.board()

    # Move 1 Black: 1...a4!
    n3_1, _ = add_san_move(g3, b3, "a4!", "Pawn sacrifice forcing White into irreversible pawn weakness.", nags=[1])

    # Move 2 White Mainline FIRST: 2.bxa4?!
    b_pre2w = b3.copy()
    n3_2, _ = add_san_move(n3_1, b3, "bxa4?!", "Accepting leaves the queenside heavily compromised.", nags=[4])

    # Move 2 White Sideline 1: 2.Rac1
    b_rac1 = b_pre2w.copy()
    n_rac1, _ = add_san_move(n3_1, b_rac1, "Rac1")
    n_rac1, _ = add_san_move(n_rac1, b_rac1, "a3")
    add_san_move(n_rac1, b_rac1, "Ba1", "White's pieces are awkward but the structure remains intact.")

    # Move 2 White Sideline 2: 2.Nf1
    b_nf1 = b_pre2w.copy()
    n_nf1, _ = add_san_move(n3_1, b_nf1, "Nf1")
    n_nf1, _ = add_san_move(n_nf1, b_nf1, "a3")
    n_nf1, _ = add_san_move(n_nf1, b_nf1, "Rxd8+")
    n_nf1, _ = add_san_move(n_nf1, b_nf1, "Qxd8")
    n_nf1, _ = add_san_move(n_nf1, b_nf1, "Bc1")
    n_nf1, _ = add_san_move(n_nf1, b_nf1, "Qd6")
    n_nf1, _ = add_san_move(n_nf1, b_nf1, "Be3")
    add_san_move(n_nf1, b_nf1, "Rd8", "Black seizes total control over the open file.")

    # Move 2 Black: 2...Nd7
    n3_3, _ = add_san_move(n3_2, b3, "Nd7", "Preparing to recover the pawn with superior piece play.")
    # Move 3 White: 3.Nb3
    n3_4, _ = add_san_move(n3_3, b3, "Nb3")

    # Move 3 Black Mainline FIRST: 3...Bf8!?
    b_pre3b = b3.copy()
    n3_5, _ = add_san_move(n3_4, b3, "Bf8!?", nags=[5])

    # Move 3 Black Sideline 1: 3...Nb6
    b_nb6 = b_pre3b.copy()
    n_nb6, _ = add_san_move(n3_4, b_nb6, "Nb6")
    add_san_move(n_nb6, b_nb6, "Nc5", "Allowing White's knight to establish an active post.")

    # Move 3 Black Sideline 2: 3...Rxa4
    b_ra4 = b_pre3b.copy()
    n_ra4, _ = add_san_move(n3_4, b_ra4, "Rxa4")
    n_ra4, _ = add_san_move(n_ra4, b_ra4, "Nbd4")
    n_ra4, _ = add_san_move(n_ra4, b_ra4, "exd4")
    n_ra4, _ = add_san_move(n_ra4, b_ra4, "Qxa4")
    n_ra4, _ = add_san_move(n_ra4, b_ra4, "dxc3")
    n_ra4, _ = add_san_move(n_ra4, b_ra4, "Ba3")
    add_san_move(n_ra4, b_ra4, "Qa8", "Black wins decisive material.")

    # Continuation
    n3_6, _ = add_san_move(n3_5, b3, "a5")
    n3_7, _ = add_san_move(n3_6, b3, "Nxa5")
    n3_8, _ = add_san_move(n3_7, b3, "Nxa5")
    n3_9, _ = add_san_move(n3_8, b3, "Rxa5")
    n3_10, _ = add_san_move(n3_9, b3, "c4")
    n3_11, _ = add_san_move(n3_10, b3, "Bg7")
    n3_12, _ = add_san_move(n3_11, b3, "Bf1")
    n3_13, _ = add_san_move(n3_12, b3, "Qa8", "First Black takes aim at the backward a-pawn.")
    n3_14, _ = add_san_move(n3_13, b3, "Bc3")
    n3_15, _ = add_san_move(n3_14, b3, "Ra3")
    n3_16, _ = add_san_move(n3_15, b3, "Qb2")
    n3_17, _ = add_san_move(n3_16, b3, "Qa7")
    n3_18, _ = add_san_move(n3_17, b3, "Rd2")
    n3_19, _ = add_san_move(n3_18, b3, "Ra8")
    n3_20, _ = add_san_move(n3_19, b3, "Ne1")

    # Move 11 Black Mainline FIRST: 11...Qb6!
    b_pre11b = b3.copy()
    n3_21, _ = add_san_move(n3_20, b3, "Qb6!", "Forcing a transition into an endgame where weaknesses are readily exploited.", nags=[1])

    # Move 11 Black Sideline: 11...Nb6
    b_nb6_11 = b_pre11b.copy()
    n_nb6_11, _ = add_san_move(n3_20, b_nb6_11, "Nb6")
    n_nb6_11, _ = add_san_move(n_nb6_11, b_nb6_11, "Bxe5")
    n_nb6_11, _ = add_san_move(n_nb6_11, b_nb6_11, "Bxe5")
    n_nb6_11, _ = add_san_move(n_nb6_11, b_nb6_11, "Qxe5")
    n_nb6_11, _ = add_san_move(n_nb6_11, b_nb6_11, "Nxc4")
    n_nb6_11, _ = add_san_move(n_nb6_11, b_nb6_11, "Bxc4")
    n_nb6_11, _ = add_san_move(n_nb6_11, b_nb6_11, "Bxc4")
    add_san_move(n_nb6_11, b_nb6_11, "Rad1", "With the tactical threat of an invasion on the back rank.")

    # Move 12 White: 12.Qxb6
    n3_22, _ = add_san_move(n3_21, b3, "Qxb6")
    n3_23, _ = add_san_move(n3_22, b3, "Nxb6", "Targeting the backward pawn on c4.")

    # Move 13 White: 13.c5!
    n3_24, _ = add_san_move(n3_23, b3, "c5!", nags=[1])

    # Move 13 Black Mainline FIRST: 13...Rxc3
    b_pre13b = b3.copy()
    n3_25, _ = add_san_move(n3_24, b3, "Rxc3")

    # Move 13 Black Sideline: 13...Nd7
    b_nd7_13 = b_pre13b.copy()
    n_nd7_13, _ = add_san_move(n3_24, b_nd7_13, "Nd7")
    n_nd7_13, _ = add_san_move(n_nd7_13, b_nd7_13, "Bb4")
    add_san_move(n_nd7_13, b_nd7_13, "Rxa2", "Also very good for Black.")

    # Continuation
    n3_26, _ = add_san_move(n3_25, b3, "cxb6")
    n3_27, _ = add_san_move(n3_26, b3, "cxb6")
    n3_28, _ = add_san_move(n3_27, b3, "Rb2")

    # Move 15 Black Mainline FIRST: 15...Rca3
    b_pre15b = b3.copy()
    n3_29, _ = add_san_move(n3_28, b3, "Rca3")

    # Move 15 Black Sideline: 15...Bf8
    b_bf8_15 = b_pre15b.copy()
    n_bf8_15, _ = add_san_move(n3_28, b_bf8_15, "Bf8")
    add_san_move(n_bf8_15, b_bf8_15, "Nd3")

    # Continuation
    n3_30, _ = add_san_move(n3_29, b3, "Rxb6")
    n3_31, _ = add_san_move(n3_30, b3, "Rxa2")

    # Move 17 White Mainline FIRST: 17.Rab1?
    b_pre17w = b3.copy()
    n3_32, _ = add_san_move(n3_31, b3, "Rab1?", "Weakens the kingside decisively.", nags=[2])

    # Move 17 White Sideline: 17.Rxa2
    b_ra2 = b_pre17w.copy()
    n_ra2, _ = add_san_move(n3_31, b_ra2, "Rxa2")
    n_ra2, _ = add_san_move(n_ra2, b_ra2, "Rxa2")
    n_ra2, _ = add_san_move(n_ra2, b_ra2, "Kg2")
    n_ra2, _ = add_san_move(n_ra2, b_ra2, "Ra1")
    n_ra2, _ = add_san_move(n_ra2, b_ra2, "Nf3")
    n_ra2, _ = add_san_move(n_ra2, b_ra2, "Ra7")
    add_san_move(n_ra2, b_ra2, "Ne1", "White holds out longer, though Black maintains an edge.")

    # Continuation
    n3_33, _ = add_san_move(n3_32, b3, "Rxf2+")
    n3_34, _ = add_san_move(n3_33, b3, "Kg1")
    n3_35, _ = add_san_move(n3_34, b3, "Rfa2")
    n3_36, _ = add_san_move(n3_35, b3, "Rxb7")
    n3_37, _ = add_san_move(n3_36, b3, "R8a3")
    n3_38, _ = add_san_move(n3_37, b3, "g4")
    n3_39, _ = add_san_move(n3_38, b3, "Bf6")
    n3_40, _ = add_san_move(n3_39, b3, "R1b2")
    n3_41, _ = add_san_move(n3_40, b3, "Rg3+")
    n3_42, _ = add_san_move(n3_41, b3, "Bg2")
    n3_43, _ = add_san_move(n3_42, b3, "Raa3", "The dark squares are shattered, allowing decisive piece penetration.")
    n3_44, _ = add_san_move(n3_43, b3, "Kh2")
    n3_45, _ = add_san_move(n3_44, b3, "Bg5")
    n3_46, _ = add_san_move(n3_45, b3, "Nc2")
    n3_47, _ = add_san_move(n3_46, b3, "Rac3")
    n3_48, _ = add_san_move(n3_47, b3, "Kg1")
    add_san_move(n3_48, b3, "Bc1", "White resigns as decisive material losses cannot be avoided.")

    theory_games.append(g3)

    return theory_games


def build_boost_ch02_book_exercises():
    exercises = []

    # ----------------------------------------------------
    # Ex 2-1: R. Fine - A. Alekhine, Margate 1937
    # ----------------------------------------------------
    h1 = {
        "Event": "Pawn weaknesses - Exercise 01",
        "Site": "Margate",
        "Date": "1937.??.??",
        "Round": "2.04",
        "White": "R. Fine",
        "Black": "A. Alekhine",
        "Result": "1-0",
        "FEN": "2r2q1k/4n1pp/2p5/3np3/NpQ5/4P1PP/1P3PB1/3R2K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 2-1 (*)"
    }
    c1 = (
        "Position given as a starting diagram.\n\n"
        "White to move.\n"
        "Exercise 2-1 (*)"
    )
    g1 = create_game(h1, fen=h1["FEN"], comment=c1, csl=["Gb4", "Gd5"], cal=["We3e4", "Wc4b4"])
    b1 = g1.board()

    # Move 1: 1.e4! (1 point)
    n1_1, _ = add_san_move(g1, b1, "e4!", "Driving away the active knight (1 point).", nags=[1])
    n1_2, _ = add_san_move(n1_1, b1, "Nf6")
    n1_3, _ = add_san_move(n1_2, b1, "Qxb4", "White wins the pawn cleanly.")

    # Game continuation:
    n1_4, _ = add_san_move(n1_3, b1, "Rd8")
    n1_5, _ = add_san_move(n1_4, b1, "Rxd8")
    n1_6, _ = add_san_move(n1_5, b1, "Qxd8")
    n1_7, _ = add_san_move(n1_6, b1, "Nc5")
    n1_8, _ = add_san_move(n1_7, b1, "Qd6")
    n1_9, _ = add_san_move(n1_8, b1, "Qc3")
    n1_10, _ = add_san_move(n1_9, b1, "h6")
    n1_11, _ = add_san_move(n1_10, b1, "Nd3")
    n1_12, _ = add_san_move(n1_11, b1, "Nd7")
    n1_13, _ = add_san_move(n1_12, b1, "h4")
    n1_14, _ = add_san_move(n1_13, b1, "Ng6")
    n1_15, _ = add_san_move(n1_14, b1, "Bh3")
    n1_16, _ = add_san_move(n1_15, b1, "Ngf8")
    n1_17, _ = add_san_move(n1_16, b1, "b4")
    n1_18, _ = add_san_move(n1_17, b1, "h5")
    n1_19, _ = add_san_move(n1_18, b1, "Nc5")
    n1_20, _ = add_san_move(n1_19, b1, "Nf6")
    n1_21, _ = add_san_move(n1_20, b1, "Qc4")
    n1_22, _ = add_san_move(n1_21, b1, "Qe7")
    n1_23, _ = add_san_move(n1_22, b1, "Nb3!", nags=[1])
    n1_24, _ = add_san_move(n1_23, b1, "Qd6")
    n1_25, _ = add_san_move(n1_24, b1, "Na5")
    n1_26, _ = add_san_move(n1_25, b1, "Qd2")
    n1_27, _ = add_san_move(n1_26, b1, "Nxc6")
    n1_28, _ = add_san_move(n1_27, b1, "Qe1+")
    n1_29, _ = add_san_move(n1_28, b1, "Bf1")
    n1_30, _ = add_san_move(n1_29, b1, "Nxe4")
    n1_31, _ = add_san_move(n1_30, b1, "Qe2")
    n1_32, _ = add_san_move(n1_31, b1, "Qxe2")
    n1_33, _ = add_san_move(n1_32, b1, "Bxe2")
    n1_34, _ = add_san_move(n1_33, b1, "g6")
    n1_35, _ = add_san_move(n1_34, b1, "Nxe5")
    n1_36, _ = add_san_move(n1_35, b1, "Nc3")
    n1_37, _ = add_san_move(n1_36, b1, "Bd3")
    n1_38, _ = add_san_move(n1_37, b1, "Kg7")
    n1_39, _ = add_san_move(n1_38, b1, "f4")
    n1_40, _ = add_san_move(n1_39, b1, "Nd5")
    n1_41, _ = add_san_move(n1_40, b1, "b5")
    n1_42, _ = add_san_move(n1_41, b1, "Kf6")
    n1_43, _ = add_san_move(n1_42, b1, "Kf2")
    n1_44, _ = add_san_move(n1_43, b1, "Nb6")
    n1_45, _ = add_san_move(n1_44, b1, "Ke3")
    n1_46, _ = add_san_move(n1_45, b1, "Na4")
    n1_47, _ = add_san_move(n1_46, b1, "Kd4")
    n1_48, _ = add_san_move(n1_47, b1, "Ne6+")
    n1_49, _ = add_san_move(n1_48, b1, "Kd5")
    n1_50, _ = add_san_move(n1_49, b1, "Nc7+")
    n1_51, _ = add_san_move(n1_50, b1, "Kc6")
    n1_52, _ = add_san_move(n1_51, b1, "Ne6")
    n1_53, _ = add_san_move(n1_52, b1, "b6")
    n1_54, _ = add_san_move(n1_53, b1, "Nd8+")
    n1_55, _ = add_san_move(n1_54, b1, "Kd7")
    n1_56, _ = add_san_move(n1_55, b1, "Ne6")
    n1_57, _ = add_san_move(n1_56, b1, "b7")
    n1_58, _ = add_san_move(n1_57, b1, "Nac5+")
    add_san_move(n1_58, b1, "Kc8", "Black resigns.")
    exercises.append(g1)

    # ----------------------------------------------------
    # Ex 2-2: A. Kotov - N. Kopylov, Moscow 1951
    # ----------------------------------------------------
    h2 = {
        "Event": "Pawn weaknesses - Exercise 02",
        "Site": "Moscow",
        "Date": "1951.??.??",
        "Round": "2.05",
        "White": "A. Kotov",
        "Black": "N. Kopylov",
        "Result": "1-0",
        "FEN": "3b1rk1/pp4p1/2np2qn/2pNpr2/2P1N2p/P2RPP1P/1P2QBPK/5R2 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 2-2 (*)"
    }
    c2 = (
        "Position given as a starting diagram.\n\n"
        "White to move.\n"
        "Exercise 2-2 (*)"
    )
    g2 = create_game(h2, fen=h2["FEN"], comment=c2, csl=["Gd6"], cal=["Wd5c3", "Wf1d1"])
    b2 = g2.board()

    # Move 1: 1.Ndc3! (1 point)
    n2_1, _ = add_san_move(g2, b2, "Ndc3!", "Attacking the weak backward pawn directly (1 point).", nags=[1])
    n2_2, _ = add_san_move(n2_1, b2, "Nf7")
    n2_3, _ = add_san_move(n2_2, b2, "Rfd1")
    n2_4, _ = add_san_move(n2_3, b2, "Be7")
    n2_5, _ = add_san_move(n2_4, b2, "Nb5")
    n2_6, _ = add_san_move(n2_5, b2, "Rd8")
    n2_7, _ = add_san_move(n2_6, b2, "Qd2", "Black can no longer protect the weak pawn.")

    # Move 4 Black Mainline FIRST: 4...Nd4
    b_pre4b = b2.copy()
    n2_8, _ = add_san_move(n2_7, b2, "Nd4", "Desperation piece sacrifice.")

    # Move 4 Black Sideline: 4...a6
    b_a6 = b_pre4b.copy()
    n_a6, _ = add_san_move(n2_7, b_a6, "a6")
    n_a6, _ = add_san_move(n_a6, b_a6, "Nbxd6")
    n_a6, _ = add_san_move(n_a6, b_a6, "Nxd6")
    n_a6, _ = add_san_move(n_a6, b_a6, "Nxd6")
    n_a6, _ = add_san_move(n_a6, b_a6, "Rxd6")
    n_a6, _ = add_san_move(n_a6, b_a6, "Rxd6")
    n_a6, _ = add_san_move(n_a6, b_a6, "Bxd6")
    n_a6, _ = add_san_move(n_a6, b_a6, "Qxd6")
    n_a6, _ = add_san_move(n_a6, b_a6, "Qxd6")
    add_san_move(n_a6, b_a6, "Rxd6", "White wins easily.")

    # Continuation
    n2_9, _ = add_san_move(n2_8, b2, "exd4")
    n2_10, _ = add_san_move(n2_9, b2, "exd4")
    n2_11, _ = add_san_move(n2_10, b2, "Nc7")
    n2_12, _ = add_san_move(n2_11, b2, "Ne5")
    n2_13, _ = add_san_move(n2_12, b2, "Nd5")
    n2_14, _ = add_san_move(n2_13, b2, "Qf7")
    n2_15, _ = add_san_move(n2_14, b2, "Qe1")
    n2_16, _ = add_san_move(n2_15, b2, "g5")
    n2_17, _ = add_san_move(n2_16, b2, "Rb3")
    n2_18, _ = add_san_move(n2_17, b2, "Nxc4")
    n2_19, _ = add_san_move(n2_18, b2, "Nxe7+")
    n2_20, _ = add_san_move(n2_19, b2, "Qxe7")
    n2_21, _ = add_san_move(n2_20, b2, "Nxg5!", nags=[1])

    # Move 11 Black Mainline FIRST: 11...Ne3
    b_pre11b = b2.copy()
    n2_22, _ = add_san_move(n2_21, b2, "Ne3")

    # Move 11 Black Sideline: 11...Qxg5
    b_qxg5 = b_pre11b.copy()
    n_qxg5, _ = add_san_move(n2_21, b_qxg5, "Qxg5")
    add_san_move(n_qxg5, b_qxg5, "Bxh4", "Winning easily.")

    # Continuation
    n2_23, _ = add_san_move(n2_22, b2, "Bxe3")
    n2_24, _ = add_san_move(n2_23, b2, "dxe3")
    n2_25, _ = add_san_move(n2_24, b2, "Ne4")
    n2_26, _ = add_san_move(n2_25, b2, "d5")
    n2_27, _ = add_san_move(n2_26, b2, "Rxe3")
    n2_28, _ = add_san_move(n2_27, b2, "dxe4")
    n2_29, _ = add_san_move(n2_28, b2, "Rxe4")
    n2_30, _ = add_san_move(n2_29, b2, "Rxd1")
    n2_31, _ = add_san_move(n2_30, b2, "Qxd1")
    n2_32, _ = add_san_move(n2_31, b2, "Re5")
    n2_33, _ = add_san_move(n2_32, b2, "Rg4+")
    n2_34, _ = add_san_move(n2_33, b2, "Kh8")
    n2_35, _ = add_san_move(n2_34, b2, "Qd2")
    n2_36, _ = add_san_move(n2_35, b2, "Re6")
    add_san_move(n2_36, b2, "Qc3+", "Black resigns.")
    exercises.append(g2)

    # ----------------------------------------------------
    # Ex 2-3: M. Taimanov - A. Suetin, Kiev 1954
    # ----------------------------------------------------
    h3 = {
        "Event": "Pawn weaknesses - Exercise 03",
        "Site": "Kiev",
        "Date": "1954.??.??",
        "Round": "2.06",
        "White": "M. Taimanov",
        "Black": "A. Suetin",
        "Result": "1-0",
        "FEN": "1rb1k2r/p2qb1pp/2p1np2/2p1p3/4N3/3PBNP1/PPQ1PP1P/2R1K2R w Kk - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 2-3 (**)"
    }
    c3 = (
        "Position given as a starting diagram.\n\n"
        "White to move.\n"
        "Exercise 2-3 (**)"
    )
    g3 = create_game(h3, fen=h3["FEN"], comment=c3, csl=["Gc5"], cal=["We4c5", "We3c5"])
    b3 = g3.board()

    # Move 1 White Mainline FIRST: 1.Nxc5! (1 point)
    b_pre1w = b3.copy()
    n3_1, _ = add_san_move(g3, b3, "Nxc5!", "Eliminating the defender of the weak c-pawn (1 point).", nags=[1])

    # Move 1 White Sideline: 1.b3?!
    b_b3 = b_pre1w.copy()
    n_b3, _ = add_san_move(g3, b_b3, "b3?!")
    add_san_move(n_b3, b_b3, "Nd4", "Black gets counterplay.")

    # Continuation
    n3_2, _ = add_san_move(n3_1, b3, "Bxc5")
    n3_3, _ = add_san_move(n3_2, b3, "Bxc5")
    n3_4, _ = add_san_move(n3_3, b3, "Nxc5")
    n3_5, _ = add_san_move(n3_4, b3, "Qxc5")
    n3_6, _ = add_san_move(n3_5, b3, "Rxb2")

    # Move 4 White Mainline FIRST: 4.Nxe5! (another 1 point)
    b_pre4w = b3.copy()
    n3_7, _ = add_san_move(n3_6, b3, "Nxe5!", "The tactical point of White's combination (another 1 point).", nags=[1])

    # Move 4 White Sideline: 4.Qxc6?
    b_qxc6 = b_pre4w.copy()
    n_qxc6, _ = add_san_move(n3_6, b_qxc6, "Qxc6?")
    n_qxc6, _ = add_san_move(n_qxc6, b_qxc6, "Qxc6")
    n_qxc6, _ = add_san_move(n_qxc6, b_qxc6, "Rxc6")
    n_qxc6, _ = add_san_move(n_qxc6, b_qxc6, "Bb7")
    n_qxc6, _ = add_san_move(n_qxc6, b_qxc6, "Rc7")
    n_qxc6, _ = add_san_move(n_qxc6, b_qxc6, "Kd8!")
    n_qxc6, _ = add_san_move(n_qxc6, b_qxc6, "Rc1")
    add_san_move(n_qxc6, b_qxc6, "Rxa2", "Black is already better.")

    # Move 4 Black Mainline FIRST: 4...Qe6
    b_pre4b = b3.copy()
    n3_8, _ = add_san_move(n3_7, b3, "Qe6")

    # Move 4 Black Sideline: 4...fxe5?
    b_fxe5 = b_pre4b.copy()
    n_fxe5, _ = add_san_move(n3_7, b_fxe5, "fxe5?")
    add_san_move(n_fxe5, b_fxe5, "Qxe5+", "Fork winning the rook.")

    # Continuation
    n3_9, _ = add_san_move(n3_8, b3, "Qxc6+")
    n3_10, _ = add_san_move(n3_9, b3, "Qxc6")
    n3_11, _ = add_san_move(n3_10, b3, "Nxc6")
    n3_12, _ = add_san_move(n3_11, b3, "Bh3")
    n3_13, _ = add_san_move(n3_12, b3, "f3")
    n3_14, _ = add_san_move(n3_13, b3, "O-O")
    n3_15, _ = add_san_move(n3_14, b3, "Kf2")
    n3_16, _ = add_san_move(n3_15, b3, "Re8")
    n3_17, _ = add_san_move(n3_16, b3, "Nd4")
    n3_18, _ = add_san_move(n3_17, b3, "Rxa2")
    n3_19, _ = add_san_move(n3_18, b3, "Ra1")
    n3_20, _ = add_san_move(n3_19, b3, "Rb2")
    add_san_move(n3_20, b3, "Rxa7", "White remains a pawn ahead with a technically winning endgame.")
    exercises.append(g3)

    # ----------------------------------------------------
    # Ex 2-4: A. Rubinstein - A. Alekhine, London 1922
    # ----------------------------------------------------
    h4 = {
        "Event": "Pawn weaknesses - Exercise 04",
        "Site": "London",
        "Date": "1922.??.??",
        "Round": "2.07",
        "White": "A. Rubinstein",
        "Black": "A. Alekhine",
        "Result": "0-1",
        "FEN": "8/6k1/5p2/3B1P1p/1p3P2/1P2p1P1/3n4/6K1 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 2-4 (**)"
    }
    c4 = (
        "Position given as a starting diagram.\n\n"
        "Black to move.\n"
        "Exercise 2-4 (**)"
    )
    g4 = create_game(h4, fen=h4["FEN"], comment=c4, csl=["Ge3", "Gb3"], cal=["Bg7f8", "Bf8e7"])
    b4 = g4.board()

    # Move 1: 1...Kf8! (2 points)
    n4_1, _ = add_san_move(g4, b4, "Kf8!", "The black king marches to d4 to support its passed pawn, then targets b3 (2 points).", nags=[1])
    n4_2, _ = add_san_move(n4_1, b4, "Kg2")
    n4_3, _ = add_san_move(n4_2, b4, "Ke7")
    n4_4, _ = add_san_move(n4_3, b4, "Bg8")
    n4_5, _ = add_san_move(n4_4, b4, "Kd6")
    n4_6, _ = add_san_move(n4_5, b4, "Bf7")
    n4_7, _ = add_san_move(n4_6, b4, "Kc5")
    n4_8, _ = add_san_move(n4_7, b4, "Bxh5")
    n4_9, _ = add_san_move(n4_8, b4, "Nxb3")

    # Move 6 White Mainline FIRST: 6.Kf3
    b_pre6w = b4.copy()
    n4_10, _ = add_san_move(n4_9, b4, "Kf3")

    # Move 6 White Sideline: 6.g4
    b_g4 = b_pre6w.copy()
    n_g4, _ = add_san_move(n4_9, b_g4, "g4")
    n_g4, _ = add_san_move(n_g4, b_g4, "Nd2")
    n_g4, _ = add_san_move(n_g4, b_g4, "Bf7")
    n_g4, _ = add_san_move(n_g4, b_g4, "b3")
    n_g4, _ = add_san_move(n_g4, b_g4, "Bxb3")
    n_g4, _ = add_san_move(n_g4, b_g4, "Nxb3")
    n_g4, _ = add_san_move(n_g4, b_g4, "g5")
    n_g4, _ = add_san_move(n_g4, b_g4, "Nd4")
    n_g4, _ = add_san_move(n_g4, b_g4, "gxf6")
    add_san_move(n_g4, b_g4, "Kd6", "Black wins easily.")

    # Continuation
    n4_11, _ = add_san_move(n4_10, b4, "Kd4")
    n4_12, _ = add_san_move(n4_11, b4, "Bf7")
    n4_13, _ = add_san_move(n4_12, b4, "Kd3!", "Infiltration seals the win.", nags=[1])
    n4_14, _ = add_san_move(n4_13, b4, "Bxb3")
    n4_15, _ = add_san_move(n4_14, b4, "Kd2")
    n4_16, _ = add_san_move(n4_15, b4, "Bc4")
    n4_17, _ = add_san_move(n4_16, b4, "b3")
    n4_18, _ = add_san_move(n4_17, b4, "Bxb3")
    add_san_move(n4_18, b4, "e2", "White resigns as Black promotes next move.")
    exercises.append(g4)

    # ----------------------------------------------------
    # Ex 2-5: M. Botvinnik - D. Bronstein, Moscow 1951
    # ----------------------------------------------------
    h5 = {
        "Event": "Pawn weaknesses - Exercise 05",
        "Site": "Moscow",
        "Date": "1951.??.??",
        "Round": "2.08",
        "White": "M. Botvinnik",
        "Black": "D. Bronstein",
        "Result": "1-0",
        "FEN": "8/1p1r1pbk/6p1/p2p3p/8/2P3PP/PPN2PK1/3R4 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 2-5 (**)"
    }
    c5 = (
        "Position given as a starting diagram.\n\n"
        "White to move.\n"
        "Exercise 2-5 (**)"
    )
    g5 = create_game(h5, fen=h5["FEN"], comment=c5, csl=["Gd5"], cal=["Wc2e3", "Wd1d5"])
    b5 = g5.board()

    # Move 1 White Mainline FIRST: 1.Ne3! (1 point)
    b_pre1w = b5.copy()
    n5_1, _ = add_san_move(g5, b5, "Ne3!", "Attacking the weak central pawn at once (1 point).", nags=[1])

    # Move 1 White Sideline: 1.a4? (Game continuation)
    b_a4 = b_pre1w.copy()
    n_a4, _ = add_san_move(g5, b_a4, "a4?", "Passive play allowing Black to hold.", nags=[2])
    n_a4, _ = add_san_move(n_a4, b_a4, "Rd8")
    n_a4, _ = add_san_move(n_a4, b_a4, "Kf3")
    n_a4, _ = add_san_move(n_a4, b_a4, "Bf6")
    n_a4, _ = add_san_move(n_a4, b_a4, "Nd4")
    n_a4, _ = add_san_move(n_a4, b_a4, "Kg7")
    n_a4, _ = add_san_move(n_a4, b_a4, "Nb5")
    n_a4, _ = add_san_move(n_a4, b_a4, "Kf8")
    n_a4, _ = add_san_move(n_a4, b_a4, "Nc7")
    n_a4, _ = add_san_move(n_a4, b_a4, "d4")
    n_a4, _ = add_san_move(n_a4, b_a4, "c4")
    n_a4, _ = add_san_move(n_a4, b_a4, "Be7")
    n_a4, _ = add_san_move(n_a4, b_a4, "Nd5")
    n_a4, _ = add_san_move(n_a4, b_a4, "Bc5")
    n_a4, _ = add_san_move(n_a4, b_a4, "Ke2")
    n_a4, _ = add_san_move(n_a4, b_a4, "Re8+")
    n_a4, _ = add_san_move(n_a4, b_a4, "Kd3")
    n_a4, _ = add_san_move(n_a4, b_a4, "b6")
    n_a4, _ = add_san_move(n_a4, b_a4, "g4")
    n_a4, _ = add_san_move(n_a4, b_a4, "Kg7")
    n_a4, _ = add_san_move(n_a4, b_a4, "Rh1")
    n_a4, _ = add_san_move(n_a4, b_a4, "h4")
    n_a4, _ = add_san_move(n_a4, b_a4, "g5")
    n_a4, _ = add_san_move(n_a4, b_a4, "Re5")
    n_a4, _ = add_san_move(n_a4, b_a4, "Rg1")
    n_a4, _ = add_san_move(n_a4, b_a4, "Kf8")
    n_a4, _ = add_san_move(n_a4, b_a4, "f3")
    n_a4, _ = add_san_move(n_a4, b_a4, "Kg7")
    n_a4, _ = add_san_move(n_a4, b_a4, "f4")
    n_a4, _ = add_san_move(n_a4, b_a4, "Re8")
    n_a4, _ = add_san_move(n_a4, b_a4, "Kd2")
    n_a4, _ = add_san_move(n_a4, b_a4, "Re6")
    n_a4, _ = add_san_move(n_a4, b_a4, "Re1")
    n_a4, _ = add_san_move(n_a4, b_a4, "Rxe1")
    n_a4, _ = add_san_move(n_a4, b_a4, "Kxe1")
    n_a4, _ = add_san_move(n_a4, b_a4, "Kf8")
    n_a4, _ = add_san_move(n_a4, b_a4, "Ke2")
    n_a4, _ = add_san_move(n_a4, b_a4, "Ke8")
    n_a4, _ = add_san_move(n_a4, b_a4, "Kd3")
    n_a4, _ = add_san_move(n_a4, b_a4, "Kd7")
    n_a4, _ = add_san_move(n_a4, b_a4, "Ke4")
    n_a4, _ = add_san_move(n_a4, b_a4, "Kd6")
    n_a4, _ = add_san_move(n_a4, b_a4, "Nf6")
    add_san_move(n_a4, b_a4, "Ke6", "Drawn.")

    # Continuation
    n5_2, _ = add_san_move(n5_1, b5, "d4")
    n5_3, _ = add_san_move(n5_2, b5, "Nc2")
    n5_4, _ = add_san_move(n5_3, b5, "d3")
    n5_5, _ = add_san_move(n5_4, b5, "Nd4!")
    n5_6, _ = add_san_move(n5_5, b5, "Bxd4")
    add_san_move(n5_6, b5, "Rxd3", "Pinning and winning the piece with a decisive advantage (another 1 point).")
    exercises.append(g5)

    # ----------------------------------------------------
    # Ex 2-6: White - Mankus, Moscow 1977
    # ----------------------------------------------------
    h6 = {
        "Event": "Pawn weaknesses - Exercise 06",
        "Site": "Moscow",
        "Date": "1977.??.??",
        "Round": "2.09",
        "White": "White",
        "Black": "Mankus",
        "Result": "1-0",
        "FEN": "1r2r3/1ppq1pkp/p2p2p1/Q4b2/2P5/1P2P1P1/P4PBP/R2R2K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 2-6 (*)"
    }
    c6 = (
        "Position given as a starting diagram.\n\n"
        "White to move.\n"
        "Exercise 2-6 (*)"
    )
    g6 = create_game(h6, fen=h6["FEN"], comment=c6, csl=["Gd6", "Gc5"], cal=["Wc4c5"])
    b6 = g6.board()

    # Move 1: 1.c5! (1 point)
    n6_1, _ = add_san_move(g6, b6, "c5!", "Weakening the enemy pawn structure (1 point).", nags=[1])
    n6_2, _ = add_san_move(n6_1, b6, "Qe7")
    n6_3, _ = add_san_move(n6_2, b6, "cxd6")
    n6_4, _ = add_san_move(n6_3, b6, "cxd6")
    n6_5, _ = add_san_move(n6_4, b6, "Qb6", "Black has three pawn islands and a chronic weakness on d6.")

    # Move 3 Black Mainline FIRST: 3...Red8 (textbook improvement)
    b_pre3b = b6.copy()
    n6_6, _ = add_san_move(n6_5, b6, "Red8", "More stubborn defense.")
    n6_7, _ = add_san_move(n6_6, b6, "Rd4")
    n6_8, _ = add_san_move(n6_7, b6, "Rd7")
    add_san_move(n6_8, b6, "Rc1", "Total control of open files for White.")

    # Move 3 Black Sideline: 3...Be4? (Game continuation)
    b_be4 = b_pre3b.copy()
    n_be4, _ = add_san_move(n6_5, b_be4, "Be4?", nags=[2])
    n_be4, _ = add_san_move(n_be4, b_be4, "Qd4+")
    n_be4, _ = add_san_move(n_be4, b_be4, "Kg8")
    n_be4, _ = add_san_move(n_be4, b_be4, "Bxe4")
    n_be4, _ = add_san_move(n_be4, b_be4, "Qxe4")
    n_be4, _ = add_san_move(n_be4, b_be4, "Qxe4")
    n_be4, _ = add_san_move(n_be4, b_be4, "Rxe4")
    add_san_move(n_be4, b_be4, "Rxd6", "White wins the weakness and the game.")
    exercises.append(g6)

    # ----------------------------------------------------
    # Ex 2-7: G. Iskov - Black, Esbjerg 1980
    # ----------------------------------------------------
    h7 = {
        "Event": "Pawn weaknesses - Exercise 07",
        "Site": "Esbjerg",
        "Date": "1980.??.??",
        "Round": "2.10",
        "White": "G. Iskov",
        "Black": "Black",
        "Result": "0-1",
        "FEN": "2r1k2r/5pbp/p2p4/4p3/4Pp2/N2p4/PP3PPP/3R1R1K b k - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 2-7 (**)"
    }
    c7 = (
        "Position given as a starting diagram.\n\n"
        "Black to move.\n"
        "Exercise 2-7 (**)"
    )
    g7 = create_game(h7, fen=h7["FEN"], comment=c7, csl=["Gd6", "Gd3"], cal=["Bd6d5"])
    b7 = g7.board()

    # Move 1 Black Mainline FIRST: 1...d5! (2 points)
    b_pre1b = b7.copy()
    n7_1, _ = add_san_move(g7, b7, "d5!", "Black sacrifices the backward pawn to support the advanced passed pawn on d3 (2 points).", nags=[1])

    # Move 1 Black Sideline: 1...f5 (only 1 point)
    b_f5 = b_pre1b.copy()
    n_f5, _ = add_san_move(g7, b_f5, "f5", "Only 1 point; allows White to capture the pawn with active play.")
    n_f5, _ = add_san_move(n_f5, b_f5, "Rxd3")
    n_f5, _ = add_san_move(n_f5, b_f5, "fxe4")
    add_san_move(n_f5, b_f5, "Rxd6", "White eliminates the weakness.")

    # Move 2 White Mainline FIRST: 2.exd5?!
    b_pre2w = b7.copy()
    n7_2, _ = add_san_move(n7_1, b7, "exd5?!")

    # Move 2 White Sideline 1: 2.f3
    b_f3 = b_pre2w.copy()
    n_f3, _ = add_san_move(n7_1, b_f3, "f3")
    n_f3, _ = add_san_move(n_f3, b_f3, "d4")
    n_f3, _ = add_san_move(n_f3, b_f3, "Rxd3")
    add_san_move(n_f3, b_f3, "Bf8", "Black has the initiative.")

    # Move 2 White Sideline 2: 2.Rxd3
    b_rxd3 = b_pre2w.copy()
    n_rxd3, _ = add_san_move(n7_1, b_rxd3, "Rxd3")
    n_rxd3, _ = add_san_move(n_rxd3, b_rxd3, "dxe4")
    n_rxd3, _ = add_san_move(n_rxd3, b_rxd3, "Rd6")
    add_san_move(n_rxd3, b_rxd3, "Ra8", "Black stands slightly better.")

    # Move 2 Black: 2...e4
    n7_3, _ = add_san_move(n7_2, b7, "e4")

    # Move 3 White Mainline FIRST: 3.b3
    b_pre3w = b7.copy()
    n7_4, _ = add_san_move(n7_3, b7, "b3")

    # Move 3 White Sideline: 3.Rfe1
    b_rfe1 = b_pre3w.copy()
    n_rfe1, _ = add_san_move(n7_3, b_rfe1, "Rfe1")
    n_rfe1, _ = add_san_move(n_rfe1, b_rfe1, "f5")
    n_rfe1, _ = add_san_move(n_rfe1, b_rfe1, "Rxd3")
    add_san_move(n_rfe1, b_rfe1, "Bxb2", "Black stands clearly better.")

    # Continuation
    n7_5, _ = add_san_move(n7_4, b7, "O-O")
    n7_6, _ = add_san_move(n7_5, b7, "Nc4")
    n7_7, _ = add_san_move(n7_6, b7, "Rcd8")
    n7_8, _ = add_san_move(n7_7, b7, "d6")
    n7_9, _ = add_san_move(n7_8, b7, "Bc3", "Intending to redeploy the bishop to b4.")
    n7_10, _ = add_san_move(n7_9, b7, "a3")
    n7_11, _ = add_san_move(n7_10, b7, "Rfe8")
    n7_12, _ = add_san_move(n7_11, b7, "g3")
    n7_13, _ = add_san_move(n7_12, b7, "e3!", "Decisive passed pawn advance.")
    n7_14, _ = add_san_move(n7_13, b7, "gxf4")
    n7_15, _ = add_san_move(n7_14, b7, "e2")
    n7_16, _ = add_san_move(n7_15, b7, "Rg1+")
    add_san_move(n7_16, b7, "Kf8", "White resigns.")
    exercises.append(g7)

    # ----------------------------------------------------
    # Ex 2-8: White - J. Eslon, Can Picafort 1981
    # ----------------------------------------------------
    h8 = {
        "Event": "Pawn weaknesses - Exercise 08",
        "Site": "Can Picafort",
        "Date": "1981.??.??",
        "Round": "2.11",
        "White": "White",
        "Black": "J. Eslon",
        "Result": "1-0",
        "FEN": "2rq1rk1/pb3ppp/1p2pn2/8/P2PP3/3B1N2/3Q1PPP/R3R1K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 2-8 (*)"
    }
    c8 = (
        "Position given as a starting diagram.\n\n"
        "White to move.\n"
        "Exercise 2-8 (*)"
    )
    g8 = create_game(h8, fen=h8["FEN"], comment=c8, csl=["Ga4", "Gb6"], cal=["Wa4a5"])
    b8 = g8.board()

    # Move 1: 1.a5! (1 point)
    n8_1, _ = add_san_move(g8, b8, "a5!", "Swapping off the potentially weak pawn while creating a permanent enemy weakness (1 point).", nags=[1])
    n8_2, _ = add_san_move(n8_1, b8, "Qc7")
    n8_3, _ = add_san_move(n8_2, b8, "axb6")
    n8_4, _ = add_san_move(n8_3, b8, "axb6")
    add_san_move(n8_4, b8, "Rec1", "Black is saddled with an isolated weakness on b6.")
    exercises.append(g8)

    # ----------------------------------------------------
    # Ex 2-9: G. Levenfish - V. Mikenas, Moscow 1940
    # ----------------------------------------------------
    h9 = {
        "Event": "Pawn weaknesses - Exercise 09",
        "Site": "Moscow",
        "Date": "1940.??.??",
        "Round": "2.12",
        "White": "G. Levenfish",
        "Black": "V. Mikenas",
        "Result": "0-1",
        "FEN": "r2n2k1/1p1q1ppp/2pb4/r7/2QP4/2N1B2P/PR3PP1/1R4K1 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 2-9 (*)"
    }
    c9 = (
        "Position given as a starting diagram.\n\n"
        "Black to move.\n"
        "Exercise 2-9 (*)"
    )
    g9 = create_game(h9, fen=h9["FEN"], comment=c9, csl=["Ga2", "Gb7"], cal=["Bb7b5"])
    b9 = g9.board()

    # Move 1: 1...b5! (1 point)
    n9_1, _ = add_san_move(g9, b9, "b5!", "Driving the enemy queen away to prepare queenside infiltration (1 point).", nags=[1])
    n9_2, _ = add_san_move(n9_1, b9, "Qe2")
    n9_3, _ = add_san_move(n9_2, b9, "Qe6", "Preparing to push the pawn to remove the knight's defense.")

    # Move 3 White Mainline FIRST: 3.Bc1
    b_pre3w = b9.copy()
    n9_4, _ = add_san_move(n9_3, b9, "Bc1")

    # Move 3 White Sideline: 3.d5?
    b_d5 = b_pre3w.copy()
    n_d5, _ = add_san_move(n9_3, b_d5, "d5?")
    add_san_move(n_d5, b_d5, "Qe5", "Double attack on the knight and threatening checkmate on h2.")

    # Move 3 Black: 3...b4
    n9_5, _ = add_san_move(n9_4, b9, "b4")

    # Move 4 White Mainline FIRST: 4.Ne4
    b_pre4w = b9.copy()
    n9_6, _ = add_san_move(n9_5, b9, "Ne4")

    # Move 4 White Sideline: 4.Qxe6
    b_qxe6 = b_pre4w.copy()
    n_qxe6, _ = add_san_move(n9_5, b_qxe6, "Qxe6")
    n_qxe6, _ = add_san_move(n_qxe6, b_qxe6, "Nxe6")
    n_qxe6, _ = add_san_move(n_qxe6, b_qxe6, "Ne4")
    add_san_move(n_qxe6, b_qxe6, "Be7", "Black easily wins the queenside pawns.")

    # Move 4 Black: 4...Rxa2
    n9_7, _ = add_san_move(n9_6, b9, "Rxa2")

    # Move 5 White Mainline FIRST: 5.Rxa2
    b_pre5w = b9.copy()
    n9_8, _ = add_san_move(n9_7, b9, "Rxa2")

    # Move 5 White Sideline: 5.Nxd6
    b_nxd6 = b_pre5w.copy()
    n_nxd6, _ = add_san_move(n9_7, b_nxd6, "Nxd6")
    add_san_move(n_nxd6, b_nxd6, "Qxe2", "Black wins a piece.")

    # Continuation
    n9_9, _ = add_san_move(n9_8, b9, "Rxa2")
    n9_10, _ = add_san_move(n9_9, b9, "Qf3")
    add_san_move(n9_10, b9, "Bf8", "Black retains a decisive material advantage.")
    exercises.append(g9)

    # ----------------------------------------------------
    # Ex 2-10: V. Simagin - P. Keres, Moscow 1963
    # ----------------------------------------------------
    h10 = {
        "Event": "Pawn weaknesses - Exercise 10",
        "Site": "Moscow",
        "Date": "1963.??.??",
        "Round": "2.13",
        "White": "V. Simagin",
        "Black": "P. Keres",
        "Result": "1-0",
        "FEN": "3b4/8/pNpk2p1/P1p3p1/6P1/2PK3P/1P6/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 2-10 (*)"
    }
    c10 = (
        "Position given as a starting diagram.\n\n"
        "White to move.\n"
        "Exercise 2-10 (*)"
    )
    g10 = create_game(h10, fen=h10["FEN"], comment=c10, csl=["Gc5"], cal=["Wd3c4"])
    b10 = g10.board()

    # Move 1: 1.Kc4! (1 point)
    n10_1, _ = add_san_move(g10, b10, "Kc4!", "The c5-pawn is weak; the white king marches to attack it (1 point).", nags=[1])
    n10_2, _ = add_san_move(n10_1, b10, "Bc7")
    n10_3, _ = add_san_move(n10_2, b10, "Na4!", nags=[1])
    n10_4, _ = add_san_move(n10_3, b10, "Bxa5")
    n10_5, _ = add_san_move(n10_4, b10, "Nxc5", "The weak a6-pawn now falls.")
    n10_6, _ = add_san_move(n10_5, b10, "Bb6")
    n10_7, _ = add_san_move(n10_6, b10, "Nxa6")
    n10_8, _ = add_san_move(n10_7, b10, "Be3")
    n10_9, _ = add_san_move(n10_8, b10, "Nb4")
    n10_10, _ = add_san_move(n10_9, b10, "Bc1")
    n10_11, _ = add_san_move(n10_10, b10, "b3")
    n10_12, _ = add_san_move(n10_11, b10, "Bf4")
    n10_13, _ = add_san_move(n10_12, b10, "Nc2")
    n10_14, _ = add_san_move(n10_13, b10, "Be5")
    n10_15, _ = add_san_move(n10_14, b10, "Nd4")
    n10_16, _ = add_san_move(n10_15, b10, "Bf6")
    n10_17, _ = add_san_move(n10_16, b10, "b4")
    n10_18, _ = add_san_move(n10_17, b10, "Be7")
    n10_19, _ = add_san_move(n10_18, b10, "Nf3")
    n10_20, _ = add_san_move(n10_19, b10, "Bf6")
    n10_21, _ = add_san_move(n10_20, b10, "Kd3")
    n10_22, _ = add_san_move(n10_21, b10, "c5")
    n10_23, _ = add_san_move(n10_22, b10, "b5")
    n10_24, _ = add_san_move(n10_23, b10, "Kd5")
    n10_25, _ = add_san_move(n10_24, b10, "c4+")
    n10_26, _ = add_san_move(n10_25, b10, "Ke6")
    n10_27, _ = add_san_move(n10_26, b10, "Ke4")
    n10_28, _ = add_san_move(n10_27, b10, "Kd6")
    n10_29, _ = add_san_move(n10_28, b10, "b6")
    n10_30, _ = add_san_move(n10_29, b10, "Kc6")
    n10_31, _ = add_san_move(n10_30, b10, "Ne5+", "Eyeing the kingside weakness.")

    # Move 16 Black Mainline FIRST: 16...Kb7
    b_pre16b = b10.copy()
    n10_32, _ = add_san_move(n10_31, b10, "Kb7")

    # Move 16 Black Sideline: 16...Kxb6
    b_kxb6 = b_pre16b.copy()
    n_kxb6, _ = add_san_move(n10_31, b_kxb6, "Kxb6")
    add_san_move(n_kxb6, b_kxb6, "Nd7+", "Royal fork winning the bishop.")

    # Continuation
    n10_33, _ = add_san_move(n10_32, b10, "Nd7")
    n10_34, _ = add_san_move(n10_33, b10, "Bd4")
    add_san_move(n10_34, b10, "Kd5", "Finally the weakness on c5 is rounded up; White wins easily.")
    exercises.append(g10)

    # ----------------------------------------------------
    # Ex 2-11: R. Kholmov - Goljak, Ashkhabad 1961
    # ----------------------------------------------------
    h11 = {
        "Event": "Pawn weaknesses - Exercise 11",
        "Site": "Ashkhabad",
        "Date": "1961.??.??",
        "Round": "2.14",
        "White": "R. Kholmov",
        "Black": "Goljak",
        "Result": "1-0",
        "FEN": "r3kb1r/5ppp/p1pqpn2/2p5/N1P5/4Q2P/PP1P1PP1/R1B1R1K1 w kq - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 2-11 (*)"
    }
    c11 = (
        "Position given as a starting diagram.\n\n"
        "White to move.\n"
        "Exercise 2-11 (*)"
    )
    g11 = create_game(h11, fen=h11["FEN"], comment=c11, csl=["Gc5"], cal=["Wb2b3", "Wc1a3"])
    b11 = g11.board()

    # Move 1: 1.b3! (1 point)
    n11_1, _ = add_san_move(g11, b11, "b3!", "Preparing the bishop development to a3 to target the weak c5-pawn (1 point).", nags=[1])
    n11_2, _ = add_san_move(n11_1, b11, "Be7")
    n11_3, _ = add_san_move(n11_2, b11, "Ba3")
    n11_4, _ = add_san_move(n11_3, b11, "Nd7")
    n11_5, _ = add_san_move(n11_4, b11, "Rad1!")

    # Move 3 Black Mainline FIRST: 3...e5
    b_pre3b = b11.copy()
    n11_6, _ = add_san_move(n11_5, b11, "e5")

    # Move 3 Black Sideline: 3...O-O
    b_oo = b_pre3b.copy()
    n_oo, _ = add_san_move(n11_5, b_oo, "O-O")
    add_san_move(n_oo, b_oo, "d4", "White opens the centre with advantage.")

    # Continuation
    n11_7, _ = add_san_move(n11_6, b11, "Nxc5!")
    n11_8, _ = add_san_move(n11_7, b11, "Nxc5")
    n11_9, _ = add_san_move(n11_8, b11, "d4")

    # Move 5 Black Mainline FIRST: 5...exd4
    b_pre5b = b11.copy()
    n11_10, _ = add_san_move(n11_9, b11, "exd4")

    # Move 5 Black Sideline: 5...Qc7
    b_qc7 = b_pre5b.copy()
    n_qc7, _ = add_san_move(n11_9, b_qc7, "Qc7")
    n_qc7, _ = add_san_move(n_qc7, b_qc7, "Bxc5")
    n_qc7, _ = add_san_move(n_qc7, b_qc7, "Bxc5")
    n_qc7, _ = add_san_move(n_qc7, b_qc7, "dxc5")
    n_qc7, _ = add_san_move(n_qc7, b_qc7, "f6")
    add_san_move(n_qc7, b_qc7, "f4", "Crushing bind for White.")

    # Continuation
    n11_11, _ = add_san_move(n11_10, b11, "Rxd4")
    n11_12, _ = add_san_move(n11_11, b11, "Qe6")
    n11_13, _ = add_san_move(n11_12, b11, "Qd2!")

    # Move 7 Black Mainline FIRST: 7...Qxe1+
    b_pre7b = b11.copy()
    n11_14, _ = add_san_move(n11_13, b11, "Qxe1+")

    # Move 7 Black Sideline: 7...Qf5
    b_qf5 = b_pre7b.copy()
    n_qf5, _ = add_san_move(n11_13, b_qf5, "Qf5")
    add_san_move(n_qf5, b_qf5, "g4", "Winning the queen.")

    # Continuation
    n11_15, _ = add_san_move(n11_14, b11, "Qxe1")
    n11_16, _ = add_san_move(n11_15, b11, "Ne6")
    n11_17, _ = add_san_move(n11_16, b11, "Qe4")
    n11_18, _ = add_san_move(n11_17, b11, "Rc8")
    add_san_move(n11_18, b11, "Bd6", "Decisive advantage for White.")
    exercises.append(g11)

    # ----------------------------------------------------
    # Ex 2-12: White - S. Hmadi, Tunis 1985
    # ----------------------------------------------------
    h12 = {
        "Event": "Pawn weaknesses - Exercise 12",
        "Site": "Tunis",
        "Date": "1985.??.??",
        "Round": "2.15",
        "White": "White",
        "Black": "S. Hmadi",
        "Result": "1-0",
        "FEN": "3r2k1/pb4pp/1p2p3/3p3q/4nr2/2PBRN2/PP2QPPP/5RK1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Exercise 2-12 (**)"
    }
    c12 = (
        "Position given as a starting diagram.\n\n"
        "White to move.\n"
        "Exercise 2-12 (**)\n\n"
        "SCORING RUBRIC:\n"
        "Total Maximum: 17 points\n"
        "- 15 to 17 points: Excellent (Outstanding strategic exploitation of pawn weaknesses)\n"
        "- 12 to 14 points: Good (Solid positional understanding)\n"
        "- 9 to 11 points: Pass mark (Adequate grasp of backward and isolated pawns)\n"
        "Below 9 points: Repeat the chapter and exercises."
    )
    g12 = create_game(h12, fen=h12["FEN"], comment=c12, csl=["Ge4", "Ge6"], cal=["Wf3d4"])
    b12 = g12.board()

    # Move 1 White Mainline FIRST: 1.Nd4! (2 points)
    b_pre1w = b12.copy()
    n12_1, _ = add_san_move(g12, b12, "Nd4!", "In the endgame it is easier to exploit opposing pawn weaknesses (2 points).", nags=[1])

    # Move 1 White Sideline 1: 1.Re1 (1 consolation point)
    b_re1 = b_pre1w.copy()
    n_re1, _ = add_san_move(g12, b_re1, "Re1", "Weaker, as the f-pawn still needs defense (1 consolation point).")

    # Move 1 White Sideline 2: 1.Bxe4 (1 consolation point)
    b_bxe4 = b_pre1w.copy()
    n_bxe4, _ = add_san_move(g12, b_bxe4, "Bxe4", "Inexact (1 consolation point).")
    n_bxe4, _ = add_san_move(n_bxe4, b_bxe4, "dxe4")
    n_bxe4, _ = add_san_move(n_bxe4, b_bxe4, "Nd4")
    n_bxe4, _ = add_san_move(n_bxe4, b_bxe4, "Qxe2")
    n_bxe4, _ = add_san_move(n_bxe4, b_bxe4, "Nxe2")
    n_bxe4, _ = add_san_move(n_bxe4, b_bxe4, "Rf7")
    n_bxe4, _ = add_san_move(n_bxe4, b_bxe4, "Ng3")
    add_san_move(n_bxe4, b_bxe4, "Rd2", "Black generates active counterplay.")

    # Move 1 Black Mainline FIRST: 1...Qxe2
    b_pre1b = b12.copy()
    n12_2, _ = add_san_move(n12_1, b12, "Qxe2")

    # Move 1 Black Sideline: 1...Qh6
    b_qh6 = b_pre1b.copy()
    n_qh6, _ = add_san_move(n12_1, b_qh6, "Qh6")
    n_qh6, _ = add_san_move(n_qh6, b_qh6, "f3")
    n_qh6, _ = add_san_move(n_qh6, b_qh6, "e5")
    add_san_move(n_qh6, b_qh6, "Nc2", "White stands clearly better.")

    # Continuation
    n12_3, _ = add_san_move(n12_2, b12, "Rxe2")
    n12_4, _ = add_san_move(n12_3, b12, "Rf6")
    n12_5, _ = add_san_move(n12_4, b12, "Rfe1", "Aiming directly at the backward pawn on e6.")
    n12_6, _ = add_san_move(n12_5, b12, "e5")

    # Move 4 White Mainline FIRST: 4.Nb3!
    b_pre4w = b12.copy()
    n12_7, _ = add_san_move(n12_6, b12, "Nb3!", "Positioning the knight accurately to target the weaknesses.", nags=[1])

    # Move 4 White Sideline: 4.Nc2?
    b_nc2 = b_pre4w.copy()
    n_nc2, _ = add_san_move(n12_6, b_nc2, "Nc2?")
    add_san_move(n_nc2, b_nc2, "Nc5", "Black obtains active counterplay.")

    # Continuation
    n12_8, _ = add_san_move(n12_7, b12, "a5")
    n12_9, _ = add_san_move(n12_8, b12, "f3")
    n12_10, _ = add_san_move(n12_9, b12, "a4")
    n12_11, _ = add_san_move(n12_10, b12, "Nc1")
    n12_12, _ = add_san_move(n12_11, b12, "Nd6")
    add_san_move(n12_12, b12, "Rxe5", "White collects the weak pawn and secures a winning technical ending.")
    exercises.append(g12)

    return exercises


def build_boost_ch02_lichess_exercises():
    lic_json = "chapters/yusupov_boost_1/Chapter02_Pawn_weaknesses/lichess_exercises.json"
    return process_lichess_exercises(lic_json, 2, "Pawn weaknesses")


def main():
    print("Building Chapter 02 PGNs...")
    theory = build_boost_ch02_theory()
    print(f"Theory games built: {len(theory)}")
    book_ex = build_boost_ch02_book_exercises()
    print(f"Book exercises built: {len(book_ex)}")
    lic_ex = build_boost_ch02_lichess_exercises()
    print(f"Lichess exercises built: {len(lic_ex)}")

    all_games = theory + book_ex + lic_ex
    print(f"Total games for Chapter 02: {len(all_games)}")

    # Check for unparsed moves in comments
    warnings_total = 0
    for g in all_games:
        w = check_unparsed_moves_in_comments(g)
        warnings_total += len(w)
        for warn in w:
            print(f"[PGN LINTER WARNING] {g.headers.get('Event')}: {warn}")

    print(f"Total linter warnings: {warnings_total}")

    # Output paths
    db_modules = "PGN Database/yusupov_boost_1/modules"
    db_dir = "PGN Database/yusupov_boost_1"
    ch_dir = "chapters/yusupov_boost_1/Chapter02_Pawn_weaknesses"

    os.makedirs(db_modules, exist_ok=True)
    os.makedirs(ch_dir, exist_ok=True)

    save_pgn_file(theory, os.path.join(db_modules, "Chapter02_Theory.pgn"))
    save_pgn_file(book_ex, os.path.join(db_modules, "Chapter02_Book_Exercises.pgn"))
    save_pgn_file(lic_ex, os.path.join(db_modules, "Chapter02_Lichess_Exercises.pgn"))
    save_pgn_file(all_games, os.path.join(db_dir, "Chapter02_Pawn_weaknesses.pgn"))
    save_pgn_file(all_games, os.path.join(ch_dir, "Chapter02_Pawn_weaknesses.pgn"))

    print("Chapter 02 PGN files saved successfully!")


if __name__ == "__main__":
    main()
