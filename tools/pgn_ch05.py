"""
Chapter 5: Double Check - Complete PGN Generator
Theory (5-1 to 5-10), Book Exercises (ex5-1 to ex5-12), and Lichess Exercises (24)
Fully aligned with Curriculum Standards:
- Zero moves in comments (all lines branched as real PGN variations)
- Standardized headers (no Chapter tags, no author names, no Chapter XX: prefixes)
- Root comments with clear pedagogy and starting diagram notices for FEN games
- Games starting from Move 1 wherever full scores are available
- Takeaways at the conclusion of illustrative games
- Standardized visual annotations (%cal, %csl)
- Mainline moves added first so solution moves are always the mainline
"""

import os
import sys
import chess
import chess.pgn

# Add tools to path if running directly
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pgn_utils import create_game, add_san_move, process_lichess_exercises


def build_ch05_theory():
    games = []

    # ----------------------------------------------------
    # Diag 5-1: A. Meek – N.N., USA 1855 (Starts from Move 1)
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Double Check - Example 01",
            "Site": "USA",
            "Date": "1855.??.??",
            "Round": "5.01",
            "White": "A. Meek",
            "Black": "N.N.",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Mate by double check"
        },
        comment=(
            "Mate by double check.\n\n"
            "Double check is a simultaneous attack in which two pieces check the opposing king. "
            "This form of double attack can only be achieved via a discovered check: one piece moves, "
            "delivering check itself, while simultaneously unmasking the line of a second friendly piece "
            "(a queen, rook, or bishop) that also checks the king.\n\n"
            "A double check is particularly dangerous for your opponent: the only move he can make is a king move! "
            "It is impossible to block the check or capture the checking piece, because no single defensive move "
            "can deal with two attackers on different lines at once."
        ),
        csl=["Ge2", "Ge4", "Ge8"],
        cal=["e2e8", "e4f6"]
    )
    b1 = g1.board()
    n1 = g1

    n1, _ = add_san_move(n1, b1, "e4")
    n1, _ = add_san_move(n1, b1, "e5")
    n1, _ = add_san_move(n1, b1, "f4")
    n1, _ = add_san_move(n1, b1, "exf4")
    n1, _ = add_san_move(n1, b1, "Nf3")
    n1, _ = add_san_move(n1, b1, "d5")
    n1, _ = add_san_move(n1, b1, "Nc3")
    n1, _ = add_san_move(n1, b1, "dxe4")
    n1, _ = add_san_move(n1, b1, "Nxe4")
    n1, _ = add_san_move(n1, b1, "Bg4")
    n1, _ = add_san_move(n1, b1, "Qe2", "White sets a deadly trap along the e-file.", csl=["Ge2"], cal=["e2e8"])
    n1, _ = add_san_move(n1, b1, "Bxf3", "Black misses the danger and captures the knight.", nags=[4])
    n1, _ = add_san_move(
        n1, b1, "Nf6#",
        "Double check and mate! The knight delivers check from f6 while unmasking the queen on the e-file. "
        "Black's king is struck from two angles and has no escape squares.\n\n"
        "Takeaway: A double check cannot be blocked and the checking piece cannot be captured. If all king flight squares are covered, it is checkmate immediately.",
        csl=["Rf6", "Re2"],
        cal=["f6e8", "e2e8"]
    )
    games.append(g1)

    # ----------------------------------------------------
    # Diag 5-2: H. Lohmann – R. Teschner, West German Ch 1950 (Starts from Move 1)
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Double Check - Example 02",
            "Site": "West German Ch",
            "Date": "1950.??.??",
            "Round": "5.02",
            "White": "H. Lohmann",
            "Black": "R. Teschner",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Opening trap with double check"
        },
        comment=(
            "Opening trap with double check.\n\n"
            "A typical mistake: White was obviously only expecting a queen move, "
            "neglecting the lethal discovered line along the e-file."
        ),
        csl=["Ge8", "Ge7", "Ge1"],
        cal=["e7b4", "e8e1"]
    )
    b2 = g2.board()
    n2 = g2

    n2, _ = add_san_move(n2, b2, "e4")
    n2, _ = add_san_move(n2, b2, "e6")
    n2, _ = add_san_move(n2, b2, "d4")
    n2, _ = add_san_move(n2, b2, "d5")
    n2, _ = add_san_move(n2, b2, "Nc3")
    n2, _ = add_san_move(n2, b2, "dxe4")
    n2, _ = add_san_move(n2, b2, "Nxe4")
    n2, _ = add_san_move(n2, b2, "Nd7")
    n2, _ = add_san_move(n2, b2, "Nf3")
    n2, _ = add_san_move(n2, b2, "Ngf6")
    n2, _ = add_san_move(n2, b2, "Nfg5")
    n2, _ = add_san_move(n2, b2, "Be7")
    n2, _ = add_san_move(n2, b2, "Nxf7")
    n2, _ = add_san_move(n2, b2, "Kxf7")
    n2, _ = add_san_move(n2, b2, "Ng5+")
    n2, _ = add_san_move(n2, b2, "Kg8")
    n2, _ = add_san_move(n2, b2, "Nxe6")
    n2, _ = add_san_move(n2, b2, "Qe8")
    n2, _ = add_san_move(n2, b2, "Nxc7", "Greedily attacking the queen and rook, but walking into a mating pin.", nags=[4])
    n2, _ = add_san_move(
        n2, b2, "Bb4#",
        "Double check and checkmate! The bishop checks from b4 while unmasking the black queen on the e-file.\n\n"
        "Takeaway: Never lose sight of open lines toward your king when calculating captures. A double check overrides all normal defensive calculations.",
        csl=["Rb4", "Re8"],
        cal=["b4e1", "e8e1"]
    )
    games.append(g2)

    # ----------------------------------------------------
    # Diag 5-3: L. Maczuski – I. Kolisch, Paris 1864 (Starts from Move 1)
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Double Check - Example 03",
            "Site": "Paris",
            "Date": "1864.??.??",
            "Round": "5.03",
            "White": "Ladislas Maczuski",
            "Black": "Ignatz von Kolisch",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Decoy queen sacrifice into double check"
        },
        comment=(
            "Mating combinations & decoy sacrifices.\n\n"
            "The double check is often an important part of a mating combination. "
            "Since the opponent must move his king, this speeds up the attack decisively. "
            "You can even put one of the pieces giving check en prise! "
            "A frequent tactical technique is to sacrifice the queen to decoy the enemy king onto a lethal square."
        ),
        csl=["Gd8", "Gd1"],
        cal=["d4d8", "d1d8"]
    )
    b3 = g3.board()
    n3 = g3

    n3, _ = add_san_move(n3, b3, "e4")
    n3, _ = add_san_move(n3, b3, "e5")
    n3, _ = add_san_move(n3, b3, "Nf3")
    n3, _ = add_san_move(n3, b3, "Nc6")
    n3, _ = add_san_move(n3, b3, "d4")
    n3, _ = add_san_move(n3, b3, "exd4")
    n3, _ = add_san_move(n3, b3, "Nxd4")
    n3, _ = add_san_move(n3, b3, "Qh4")
    n3, _ = add_san_move(n3, b3, "Nc3")
    n3, _ = add_san_move(n3, b3, "Bb4")
    n3, _ = add_san_move(n3, b3, "Qd3")
    n3, _ = add_san_move(n3, b3, "Nf6")
    n3, _ = add_san_move(n3, b3, "Nxc6")
    n3, _ = add_san_move(n3, b3, "dxc6")
    n3, _ = add_san_move(n3, b3, "Bd2")
    n3, _ = add_san_move(n3, b3, "Bxc3")
    n3, _ = add_san_move(n3, b3, "Bxc3")
    n3, _ = add_san_move(n3, b3, "Nxe4")
    n3, _ = add_san_move(n3, b3, "Qd4")
    n3, _ = add_san_move(n3, b3, "Qe7")
    n3, _ = add_san_move(n3, b3, "O-O-O")
    n3, _ = add_san_move(n3, b3, "Qg5+")
    n3, _ = add_san_move(n3, b3, "f4")
    n3, _ = add_san_move(n3, b3, "Qxf4+")
    n3, _ = add_san_move(n3, b3, "Bd2")
    n3, _ = add_san_move(n3, b3, "Qg4", "Featured starting position.")
    n3, _ = add_san_move(n3, b3, "Qd8+!!", "A typical decoy sacrifice, enticing the black king onto the fatal d-file.", csl=["Rd8"], cal=["d4d8"], nags=[3])
    n3, _ = add_san_move(n3, b3, "Kxd8", "Forced capture.", cal=["e8d8"])
    n3, _ = add_san_move(n3, b3, "Bg5+", "Double check! Bishop checks from g5 while unmasking the rook on d1.", csl=["Rg5", "Rd1"], cal=["g5d8", "d1d8"])
    n3, _ = add_san_move(n3, b3, "Ke8", "The only retreat square.", cal=["d8e8"])
    n3, _ = add_san_move(
        n3, b3, "Rd8#",
        "Checkmate!\n\n"
        "Takeaway: The queen sacrifice on d8 is a classic tactical pattern that forces the king onto the d-file, perfectly setting up a double check and mate.",
        csl=["Rd8"],
        cal=["d1d8"]
    )
    games.append(g3)

    # ----------------------------------------------------
    # Diag 5-4: P. Frydman – V. Vukovic, Podjebrad 1936
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Double Check - Example 04",
            "Site": "Podjebrad",
            "Date": "1936.??.??",
            "Round": "5.04",
            "White": "Paulino Frydman",
            "Black": "Vladimir Vukovic",
            "Result": "1-0",
            "FEN": "r2q3k/pp3rp1/1np4p/3pBb2/3P4/4PP1P/PPQ4K/1B2R1R1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Consecutive double checks"
        },
        fen="r2q3k/pp3rp1/1np4p/3pBb2/3P4/4PP1P/PPQ4K/1B2R1R1 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Consecutive double checks: P. Frydman vs. V. Vukovic, Podjebrad 1936.\n\n"
            "White launches a decisive mating assault by breaking open the long diagonal e5-h8, "
            "leading to two consecutive double checks."
        ),
        csl=["Gg7", "Ge5"],
        cal=["g1g7", "e5h8"]
    )
    b4 = g4.board()
    n4 = g4

    # Main line: 1.Rxg7!!
    n4_rxg7, _ = add_san_move(n4, b4, "Rxg7!!", "Breaking open the e5-h8 diagonal!", csl=["Rg7"], cal=["g1g7"], nags=[3])
    n4_bxc2, _ = add_san_move(n4_rxg7, b4, "Bxc2", "Black captures the queen.", cal=["f5c2"])
    n4_rg6, _ = add_san_move(n4_bxc2, b4, "Rg6+!", "Discovered check!", cal=["g7g6"], nags=[1])
    n4_kh7, _ = add_san_move(n4_rg6, b4, "Kh7", "The king must step forward.", cal=["h8h7"])
    n4_bxc2_w, _ = add_san_move(n4_kh7, b4, "Bxc2!", "Eliminating the bishop. Black has no defence against the upcoming double checks.", cal=["b1c2"], nags=[1])
    n4_nc4, _ = add_san_move(n4_bxc2_w, b4, "Nc4", "White now unleashes two consecutive double checks!", cal=["b6c4"])
    n4_rg7_2, _ = add_san_move(n4_nc4, b4, "Rg7+", "First double check! Rook checks from g7 and bishop from c2.", csl=["Rg7", "Rc2"], cal=["g7h7", "c2h7"])
    n4_kh8_2, _ = add_san_move(n4_rg7_2, b4, "Kh8", "Forced.", cal=["h7h8"])
    n4_rh7, _ = add_san_move(n4_kh8_2, b4, "Rh7+", "Second double check! Rook checks from h7 and bishop from c2.", csl=["Rh7", "Rc2"], cal=["h7h8", "c2h7"])
    n4_kg8, _ = add_san_move(n4_rh7, b4, "Kg8", "Forced.", cal=["h8g8"])
    n4, _ = add_san_move(
        n4_kg8, b4, "Rh8#",
        "Checkmate!\n\n"
        "Takeaway: Consecutive double checks can hunt the king into the corner with absolute force, leaving the defender with zero defensive alternatives.",
        csl=["Rh8"],
        cal=["h7h8"]
    )

    # Sideline 1.Qxf5 under start
    v_qxf5_b = g4.board()
    v_qxf5_n, _ = add_san_move(g4, v_qxf5_b, "Qxf5", "Alternative queen capture, which is less forcing.")
    v_qxf5_n, _ = add_san_move(v_qxf5_n, v_qxf5_b, "Rxf5")
    v_qxf5_n, _ = add_san_move(v_qxf5_n, v_qxf5_b, "Bxf5")
    v_qxf5_n, _ = add_san_move(v_qxf5_n, v_qxf5_b, "Qf8", "Black stays solid.")

    # Sideline 1...Rxg7 under 1.Rxg7!!
    v_rxg7_b = n4_rxg7.board()
    v_rxg7_n, _ = add_san_move(n4_rxg7, v_rxg7_b, "Rxg7", "If Black recaptures the rook.")
    v_rxg7_n, _ = add_san_move(v_rxg7_n, v_rxg7_b, "Qxf5", "White has a decisive advantage (+-).")

    # Sideline 2.Rxf7+ under 1...Bxc2
    v_rxf7_b = n4_bxc2.board()
    v_rxf7_n, _ = add_san_move(n4_bxc2, v_rxf7_b, "Rxf7+", "Less accurate discovered check.")
    v_rxf7_n, _ = add_san_move(v_rxf7_n, v_rxf7_b, "Kg8")
    v_rxf7_n, _ = add_san_move(v_rxf7_n, v_rxf7_b, "Rg7+")
    v_rxf7_n, _ = add_san_move(v_rxf7_n, v_rxf7_b, "Kf8")
    v_rxf7_n, _ = add_san_move(v_rxf7_n, v_rxf7_b, "Bxc2")

    # Sideline 2...Rf6 under 2.Rg6+!
    v_rf6_b = n4_rg6.board()
    v_rf6_n, _ = add_san_move(n4_rg6, v_rf6_b, "Rf6", "Desperation block.")
    v_rf6_n, _ = add_san_move(v_rf6_n, v_rf6_b, "Bxf6+")
    v_rf6_n, _ = add_san_move(v_rf6_n, v_rf6_b, "Kh7")
    v_rf6_n, _ = add_san_move(v_rf6_n, v_rf6_b, "Bxc2!", "White wins (+-).")

    # Sideline 3...h5 under 3.Bxc2!
    v_h5_b = n4_bxc2_w.board()
    v_h5_n, _ = add_san_move(n4_bxc2_w, v_h5_b, "h5", "Pawn advance try.")
    v_h5_n, _ = add_san_move(v_h5_n, v_h5_b, "Reg1", "White wins decisively (+-).")

    games.append(g4)

    # ----------------------------------------------------
    # Diag 5-5: L. Engels – R. Cardoso, Ribeirao Preto 1949
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Double Check - Example 05",
            "Site": "Ribeirao Preto",
            "Date": "1949.??.??",
            "Round": "5.05",
            "White": "Ludwig Engels",
            "Black": "R. Cardoso",
            "Result": "1-0",
            "FEN": "2r1b1k1/p1q1brp1/1p2p1QB/4p3/4N3/2PBR3/P4PPP/6K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Decoy queen sacrifice into double check"
        },
        fen="2r1b1k1/p1q1brp1/1p2p1QB/4p3/4N3/2PBR3/P4PPP/6K1 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Forced mate in six: L. Engels vs. R. Cardoso, Ribeirao Preto 1949.\n\n"
            "White has found a forced mate in six moves starting with a queen sacrifice on h7."
        )
    )
    b5 = g5.board()
    n5 = g5

    # Main line: 1.Qh7+!!
    n5_qh7, _ = add_san_move(n5, b5, "Qh7+!!", "Enticing the king onto the fatal d3-h7 diagonal.", csl=["Rh7"], cal=["g6h7"], nags=[3])
    n5_kxh7, _ = add_san_move(n5_qh7, b5, "Kxh7", "Forced.", cal=["g8h7"])
    n5_nf6, _ = add_san_move(n5_kxh7, b5, "Nf6+", "Double check! Knight on f6 and bishop on d3.", csl=["Rf6", "Rd3"], cal=["f6h7", "d3h7"], nags=[1])
    n5_kh8, _ = add_san_move(n5_nf6, b5, "Kh8", "Retreating.", cal=["h7h8"])
    n5_bxg7, _ = add_san_move(n5_kh8, b5, "Bxg7+!", "Decisive clearance sacrifice.", cal=["h6g7"], nags=[1])
    n5_kxg7, _ = add_san_move(n5_bxg7, b5, "Kxg7", "Recapture with king.", cal=["h8g7"])
    n5_rg3, _ = add_san_move(n5_kxg7, b5, "Rg3+!", "Bringing the rook into the mating net.", cal=["e3g3"], nags=[1])
    n5_kxf6, _ = add_san_move(n5_rg3, b5, "Kxf6", "King has no choice.", cal=["g7f6"])
    n5, _ = add_san_move(
        n5_kxf6, b5, "Rg6#",
        "Checkmate!\n\n"
        "Takeaway: Sacrificing your queen on the corner square (h7/h2) can tear open the defending king's position and guarantee checkmate via double check.",
        csl=["Rg6"],
        cal=["g3g6"]
    )

    # Sideline 1...Kf8 under 1.Qh7+!!
    v_kf8_b = n5_qh7.board()
    v_kf8_n, _ = add_san_move(n5_qh7, v_kf8_b, "Kf8", "Declining the queen.")
    v_kf8_n, _ = add_san_move(v_kf8_n, v_kf8_b, "Qh8#", "Checkmate!")

    # Sideline 2...Kxh6 under 2.Nf6+
    v_kxh6_b = n5_nf6.board()
    v_kxh6_n, _ = add_san_move(n5_nf6, v_kxh6_b, "Kxh6", "Capturing the bishop.")
    v_kxh6_n, _ = add_san_move(v_kxh6_n, v_kxh6_b, "Rh3+")
    v_kxh6_n, _ = add_san_move(v_kxh6_n, v_kxh6_b, "Kg5")
    v_kxh6_n_rg3, _ = add_san_move(v_kxh6_n, v_kxh6_b, "Rg3+")
    v_kxh6_n, _ = add_san_move(v_kxh6_n_rg3, v_kxh6_b, "Kxf6")
    v_kxh6_n, _ = add_san_move(v_kxh6_n, v_kxh6_b, "Rg6#", "Checkmate!")

    # Sub-variations under 4...
    v_kh4_b = v_kxh6_n_rg3.board()
    v_kh4_n, _ = add_san_move(v_kxh6_n_rg3, v_kh4_b, "Kh4")
    v_kh4_n, _ = add_san_move(v_kh4_n, v_kh4_b, "Rg4#", "Checkmate!")

    v_kf4_b = v_kxh6_n_rg3.board()
    v_kf4_n, _ = add_san_move(v_kxh6_n_rg3, v_kf4_b, "Kf4")
    v_kf4_n, _ = add_san_move(v_kf4_n, v_kf4_b, "Rg4#", "Checkmate!")

    # Sideline 3...Rxg7 under 3.Bxg7+!
    v_rxg7_b = n5_bxg7.board()
    v_rxg7_n, _ = add_san_move(n5_bxg7, v_rxg7_b, "Rxg7", "Capturing with the rook.")
    v_rxg7_n, _ = add_san_move(v_rxg7_n, v_rxg7_b, "Rh3+")
    v_rxg7_n, _ = add_san_move(v_rxg7_n, v_rxg7_b, "Bh5")
    v_rxg7_n, _ = add_san_move(v_rxg7_n, v_rxg7_b, "Rxh5+")
    v_rxg7_n, _ = add_san_move(v_rxg7_n, v_rxg7_b, "Rh7")
    v_rxg7_n, _ = add_san_move(v_rxg7_n, v_rxg7_b, "Rxh7#", "Checkmate!")

    # Sidelines under 4...
    v_kf8_2_b = n5_rg3.board()
    v_kf8_2_n, _ = add_san_move(n5_rg3, v_kf8_2_b, "Kf8")
    v_kf8_2_n, _ = add_san_move(v_kf8_2_n, v_kf8_2_b, "Rg8#", "Checkmate!")

    v_kh8_2_b = n5_rg3.board()
    v_kh8_2_n, _ = add_san_move(n5_rg3, v_kh8_2_b, "Kh8")
    v_kh8_2_n, _ = add_san_move(v_kh8_2_n, v_kh8_2_b, "Rg8#", "Checkmate!")

    v_kh6_2_b = n5_rg3.board()
    v_kh6_2_n, _ = add_san_move(n5_rg3, v_kh6_2_b, "Kh6")
    v_kh6_2_n, _ = add_san_move(v_kh6_2_n, v_kh6_2_b, "Rg6#", "Checkmate!")

    games.append(g5)

    # ----------------------------------------------------
    # Diag 5-6: Sugar – Vegh, Hungary 1979
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Double Check - Example 06",
            "Site": "Hungary",
            "Date": "1979.??.??",
            "Round": "5.06",
            "White": "Sugar",
            "Black": "Vegh",
            "Result": "0-1",
            "FEN": "8/5k2/2R1bnpp/2q2p2/5P2/4PB2/3R1KPP/8 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "King hunt concluding in double check mate"
        },
        fen="8/5k2/2R1bnpp/2q2p2/5P2/4PB2/3R1KPP/8 b - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "King hunt combination: Sugar vs. Vegh, Hungary 1979.\n\n"
            "Black launches an imaginative, forcing mating attack that draws the white king out."
        )
    )
    b6 = g6.board()
    n6 = g6

    # Main line: 1...Ng4+!
    n6_ng4, _ = add_san_move(n6, b6, "Ng4+!", "Beginning the combination.", cal=["f6g4"], nags=[1])
    n6_kg3, _ = add_san_move(n6_ng4, b6, "Kg3", "King steps up.", cal=["f2g3"])
    n6_qxe3, _ = add_san_move(n6_kg3, b6, "Qxe3", "Attacking the rook.", cal=["c5e3"])
    n6_re2, _ = add_san_move(n6_qxe3, b6, "Re2", "Guarding the rook.", cal=["d2e2"])
    n6_qxf4, _ = add_san_move(n6_re2, b6, "Qxf4+!!", "What has Black been preparing? A spectacular queen sacrifice!", csl=["Rf4"], cal=["e3f4"], nags=[3])
    n6_kxf4, _ = add_san_move(n6_qxf4, b6, "Kxf4", "Forced capture.", cal=["g3f4"])
    n6_g5, _ = add_san_move(n6_kxf4, b6, "g5+", "Driving the white king further.", cal=["g6g5"])
    n6_kg3_2, _ = add_san_move(n6_g5, b6, "Kg3", "Retreat.", cal=["f4g3"])
    n6_f4, _ = add_san_move(n6_kg3_2, b6, "f4+", "Closing the net.", cal=["f5f4"])
    n6_kh3, _ = add_san_move(n6_f4, b6, "Kh3", "Forced.", cal=["g3h3"])
    n6, _ = add_san_move(
        n6_kh3, b6, "Nf2#",
        "Double check and mate! The knight checks from f2 and the bishop checks from e6.\n\n"
        "Takeaway: A double check can strike from unexpected angles. Here the knight checks from f2 while unmasking the bishop along the c8-h3 diagonal.",
        csl=["Rf2", "Re6"],
        cal=["f2h3", "e6h3"]
    )

    # Sideline 2.Bxg4 under 1...Ng4+!
    v_bxg4_b = n6_ng4.board()
    v_bxg4_n, _ = add_san_move(n6_ng4, v_bxg4_b, "Bxg4", "If White captures the knight.")
    v_bxg4_n, _ = add_san_move(v_bxg4_n, v_bxg4_b, "Qxc6", "Black wins decisive material (-+).")

    games.append(g6)

    # ----------------------------------------------------
    # Diag 5-7: Casual Game
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Double Check - Example 07",
            "Site": "Casual",
            "Date": "1990.??.??",
            "Round": "5.07",
            "White": "White",
            "Black": "Black",
            "Result": "1-0",
            "FEN": "r4r1k/1bp4p/p3Pp1B/1pb2P1Q/7N/1P2p1PK/P6P/q7 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Defending against attack with double check"
        },
        fen="r4r1k/1bp4p/p3Pp1B/1pb2P1Q/7N/1P2p1PK/P6P/q7 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Counter-attack with double check: Casual game.\n\n"
            "White initiates a breakthrough with a knight sacrifice, preparing a double-check mating combination while under heavy attack."
        )
    )
    b7 = g7.board()
    n7 = g7

    # Main line: 1.Ng6+!!
    n7_ng6, _ = add_san_move(n7, b7, "Ng6+!!", "The threat is now a discovered check followed by checkmate.", csl=["Rg6"], cal=["h4g6"], nags=[3])
    n7_hxg6, _ = add_san_move(n7_ng6, b7, "hxg6", "Forced capture.", cal=["h7g6"])
    n7_fxg6, _ = add_san_move(n7_hxg6, b7, "fxg6", "Threatening discovered check and mate.", cal=["f5g6"])
    n7_qf1, _ = add_san_move(n7_fxg6, b7, "Qf1+", "Black tries to counterattack.", cal=["a1f1"])
    n7_kh4, _ = add_san_move(n7_qf1, b7, "Kh4", "King escapes.", cal=["h3h4"])
    n7_qf3, _ = add_san_move(n7_kh4, b7, "Qf3", "Black attacks the queen, but White replies with a double check!", cal=["f1f3"])
    n7_bg7, _ = add_san_move(n7_qf3, b7, "Bg7+!!", "Double check! Bishop checks from g7 and queen from h5.", csl=["Rg7", "Rh5"], cal=["g7h8", "h5h8"], nags=[3])
    n7_kxg7, _ = add_san_move(n7_bg7, b7, "Kxg7", "King must take.", cal=["h8g7"])
    n7, _ = add_san_move(
        n7_kxg7, b7, "Qh7#",
        "Checkmate!\n\n"
        "Takeaway: Even when your opponent threatens your queen, a double check can seize the initiative instantly because the opponent must move their king.",
        csl=["Rh7"],
        cal=["h5h7"]
    )

    # Sideline 2.Bg7+ under 1...hxg6
    v_bg7_b = n7_hxg6.board()
    v_bg7_n, _ = add_san_move(n7_hxg6, v_bg7_b, "Bg7+", "Premature discovered check.")
    v_bg7_n, _ = add_san_move(v_bg7_n, v_bg7_b, "Kxg7")
    v_bg7_n, _ = add_san_move(v_bg7_n, v_bg7_b, "Qxg6+")
    v_bg7_n, _ = add_san_move(v_bg7_n, v_bg7_b, "Kh8")
    v_bg7_n, _ = add_san_move(v_bg7_n, v_bg7_b, "Qh6+")
    v_bg7_n, _ = add_san_move(v_bg7_n, v_bg7_b, "Kg8")
    v_bg7_n, _ = add_san_move(v_bg7_n, v_bg7_b, "Qg6+", "Draw by perpetual check (=).", nags=[10])

    games.append(g7)

    # ----------------------------------------------------
    # Diag 5-8: Distl – F. Rozsypal, Prague 1900 (Starts from Move 1)
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "Double Check - Example 08",
            "Site": "Prague",
            "Date": "1900.??.??",
            "Round": "5.08",
            "White": "Distl",
            "Black": "Filip Rozsypal",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Beware of double check"
        },
        comment=(
            "Beware of the double check: Distl vs. F. Rozsypal, Prague 1900.\n\n"
            "Black greedily grabs queenside pawns while neglecting the open central file, "
            "walking straight into a decisive queen decoy sacrifice."
        )
    )
    b8 = g8.board()
    n8 = g8

    n8, _ = add_san_move(n8, b8, "e4")
    n8, _ = add_san_move(n8, b8, "e5")
    n8, _ = add_san_move(n8, b8, "Nf3")
    n8, _ = add_san_move(n8, b8, "Nc6")
    n8, _ = add_san_move(n8, b8, "d4")
    n8, _ = add_san_move(n8, b8, "exd4")
    n8, _ = add_san_move(n8, b8, "Nxd4")
    n8, _ = add_san_move(n8, b8, "Nxd4", "Inaccurate move bringing White's queen to the center.", nags=[2])
    n8, _ = add_san_move(n8, b8, "Qxd4")
    n8, _ = add_san_move(n8, b8, "Ne7")
    n8, _ = add_san_move(n8, b8, "Bc4")
    n8, _ = add_san_move(n8, b8, "c6")
    n8, _ = add_san_move(n8, b8, "Nc3")
    n8, _ = add_san_move(n8, b8, "d6")
    n8, _ = add_san_move(n8, b8, "Bg5")
    n8, _ = add_san_move(n8, b8, "Qb6")
    n8, _ = add_san_move(n8, b8, "Qxd6")
    n8, _ = add_san_move(n8, b8, "Qxb2")
    n8_rd1, _ = add_san_move(n8, b8, "Rd1!", "Featured starting position. Threatening immediate checkmate with the queen.", cal=["a1d1"], nags=[1])
    n8_qxc3, _ = add_san_move(n8_rd1, b8, "Qxc3+", "Greedily grabbing the knight.", cal=["b2c3"])
    n8_bd2, _ = add_san_move(n8_qxc3, b8, "Bd2!", "Blocking the check and setting up the trap.", cal=["c1d2"], nags=[1])
    n8_qxc4, _ = add_san_move(n8_bd2, b8, "Qxc4", "Black does not spot the trap with which we are already familiar!", cal=["c3c4"], nags=[4])
    n8_qd8, _ = add_san_move(n8_qxc4, b8, "Qd8+!!", "The classic queen sacrifice!", csl=["Rd8"], cal=["d6d8"], nags=[3])
    n8_kxd8, _ = add_san_move(n8_qd8, b8, "Kxd8", "Forced capture.", cal=["e8d8"])
    n8_ba5, _ = add_san_move(n8_kxd8, b8, "Ba5+", "Double check! Bishop on a5 and rook on d1.", csl=["Ra5", "Rd1"], cal=["a5d8", "d1d8"])
    n8_ke8, _ = add_san_move(n8_ba5, b8, "Ke8", "The only move.", cal=["d8e8"])
    n8, _ = add_san_move(
        n8_ke8, b8, "Rd8#",
        "Checkmate!\n\n"
        "Takeaway: This double check pattern is an instant checkmate. Always consider opponent discovered checks before grabbing loose material.",
        csl=["Rd8"],
        cal=["d1d8"]
    )

    # Sideline 1...Bg4 under 1.Rd1!
    v_bg4_b = n8_rd1.board()
    v_bg4_n, _ = add_san_move(n8_rd1, v_bg4_b, "Bg4", "Better resistance developing a piece.")

    # Sideline 2...Nd5 under 2.Bd2!
    v_nd5_b = n8_bd2.board()
    v_nd5_n, _ = add_san_move(n8_bd2, v_nd5_b, "Nd5", "Black avoids the trap.")
    v_nd5_n, _ = add_san_move(v_nd5_n, v_nd5_b, "Bxc3")
    v_nd5_n, _ = add_san_move(v_nd5_n, v_nd5_b, "Bxd6")
    v_nd5_n, _ = add_san_move(v_nd5_n, v_nd5_b, "exd5", "White has a clear advantage (+-).")

    games.append(g8)

    # ----------------------------------------------------
    # Diag 5-9: A. Dreev – Black, Moscow 2003
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "Double Check - Example 09",
            "Site": "Moscow",
            "Date": "2003.??.??",
            "Round": "5.09",
            "White": "Alexey Dreev",
            "Black": "Black",
            "Result": "1-0",
            "FEN": "2r4k/4Q1pp/3P4/8/3q4/1B6/P4nPP/5RK1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Surviving double check"
        },
        fen="2r4k/4Q1pp/3P4/8/3q4/1B6/P4nPP/5RK1 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Surviving double check: A. Dreev vs. Black, Aeroflot Open, Moscow 2003 (Variation from the game).\n\n"
            "Although a double check is a dangerous weapon, it does not always win! "
            "White demonstrates that precise king defense can survive and win against an unsound double check."
        )
    )
    b9 = g9.board()
    n9 = g9

    # Main line: 1.g3!
    n9_g3, _ = add_san_move(n9, b9, "g3!", "Accurate defense parrying the threats!", cal=["g2g3"], nags=[1])
    n9_nh3, _ = add_san_move(n9_g3, b9, "Nh3+", "Delivering double check.", cal=["f2h3"])
    n9, _ = add_san_move(
        n9_nh3, b9, "Kg2",
        "White king steps safely aside and White wins (+-).\n\n"
        "Takeaway: A double check does not automatically win. Always verify whether the defending king can safely step to an unattacked square.",
        cal=["g1g2"]
    )

    # Sideline 1.h3?! under start
    v_h3_b = g9.board()
    v_h3_n, _ = add_san_move(g9, v_h3_b, "h3?!", "Less good pawn push.", nags=[14])
    v_h3_n, _ = add_san_move(v_h3_n, v_h3_b, "Ne4+")
    v_h3_n, _ = add_san_move(v_h3_n, v_h3_b, "Kh2")
    v_h3_n, _ = add_san_move(v_h3_n, v_h3_b, "Qxd6+")
    v_h3_n, _ = add_san_move(v_h3_n, v_h3_b, "Qxd6")
    v_h3_n, _ = add_san_move(v_h3_n, v_h3_b, "Nxd6", "White's advantage is reduced.")

    # Sideline 1.d7?? under start
    v_d7_b = g9.board()
    v_d7_n, _ = add_san_move(g9, v_d7_b, "d7??", "A fatal blunder walking into smothered mate!", nags=[4])
    v_d7_n, _ = add_san_move(v_d7_n, v_d7_b, "Nh3+")
    v_d7_n, _ = add_san_move(v_d7_n, v_d7_b, "Kh1")
    v_d7_n, _ = add_san_move(v_d7_n, v_d7_b, "Qg1+")
    v_d7_n, _ = add_san_move(v_d7_n, v_d7_b, "Rxg1")
    v_d7_n, _ = add_san_move(v_d7_n, v_d7_b, "Nf2#", "Smothered checkmate!")

    # Sideline 1.Rxf2?? under start
    v_rxf2_b = g9.board()
    v_rxf2_n, _ = add_san_move(g9, v_rxf2_b, "Rxf2??", "Blunder losing back rank.", nags=[4])
    v_rxf2_n, _ = add_san_move(v_rxf2_n, v_rxf2_b, "Rc1+", "Black wins (-+).")

    # Sideline 1...Ne4+ under 1.g3!
    v_ne4_b = n9_g3.board()
    v_ne4_n, _ = add_san_move(n9_g3, v_ne4_b, "Ne4+", "Alternative discovered check.")
    v_ne4_n, _ = add_san_move(v_ne4_n, v_ne4_b, "Kh1")
    v_ne4_n, _ = add_san_move(v_ne4_n, v_ne4_b, "Nf6")
    v_ne4_n, _ = add_san_move(v_ne4_n, v_ne4_b, "Kg2", "White is winning (+-).")

    games.append(g9)

    # ----------------------------------------------------
    # Diag 5-10: Double-Check Mating Motif
    # ----------------------------------------------------
    g10 = create_game(
        headers={
            "Event": "Double Check - Example 10",
            "Site": "London",
            "Date": "1998.??.??",
            "Round": "5.10",
            "White": "White",
            "Black": "Black",
            "Result": "0-1",
            "FEN": "r5k1/pb1p2pp/1p2p3/1N1nn3/P2N4/5qP1/1P3P1P/R2Q1RK1 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Double-check mating motif"
        },
        fen="r5k1/pb1p2pp/1p2p3/1N1nn3/P2N4/5qP1/1P3P1P/R2Q1RK1 b - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Double-check mating motif.\n\n"
            "A queen sacrifice onto g2 decoys the white king into a lethal double check from both knight and bishop."
        ),
        csl=["Gg2", "Gb7", "Ge5"],
        cal=["f3g2", "b7g2", "e5f3"]
    )
    b10 = g10.board()
    n10 = g10

    n10, _ = add_san_move(n10, b10, "Qg2+!!", "Brilliant decoy sacrifice onto the firing line of the b7 bishop!", csl=["Rg2"], cal=["f3g2"], nags=[3])
    n10, _ = add_san_move(n10, b10, "Kxg2", "Forced capture.", cal=["g1g2"])
    n10, _ = add_san_move(n10, b10, "Nf4+", "Double check! Knight on f4 and bishop on b7.", csl=["Rf4", "Rb7"], cal=["f4g2", "b7g2"])
    n10, _ = add_san_move(n10, b10, "Kg1", "The king must retreat.", cal=["g2g1"])
    n10, _ = add_san_move(
        n10, b10, "Nh3#",
        "Checkmate!\n\n"
        "Takeaway: Decoying the enemy king with a queen sacrifice onto g2 sets up an unstoppable double check and mate on h3.",
        csl=["Rh3"],
        cal=["f4h3"]
    )
    games.append(g10)

    return games


def build_ch05_book_exercises():
    games = []

    # ----------------------------------------------------
    # Ex 5-1: I. Nei – T. Petrosian, USSR 1960
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Double Check - Book Exercise 01",
            "Site": "USSR",
            "Date": "1960.??.??",
            "Round": "5.11",
            "White": "I. Nei",
            "Black": "Tigran Petrosian",
            "Result": "1-0",
            "FEN": "3r1n1k/3P3p/pp3q2/2pQp3/P1P3B1/3b2R1/1P5P/6K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Decoy sacrifice into double check",
            "Difficulty": "★",
            "Points": "1 point"
        },
        fen="3r1n1k/3P3p/pp3q2/2pQp3/P1P3B1/3b2R1/1P5P/6K1 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★ | Pass Mark: 1 point\n"
            "Topic: Decoy sacrifice into double check.\n\n"
            "Find the queen sacrifice that forces a lethal double check!"
        ),
        csl=["Gg8", "Ge6"],
        cal=["d5g8"]
    )
    b1 = g1.board()
    n1 = g1

    n1, _ = add_san_move(n1, b1, "Qg8+!!", "1 point! Drawing the king onto the g-file.", csl=["Rg8"], cal=["d5g8"], nags=[3])
    n1, _ = add_san_move(n1, b1, "Kxg8", "Forced capture.", cal=["h8g8"])
    n1, _ = add_san_move(n1, b1, "Be6+", "Double check! Bishop on e6 and rook on g3.", csl=["Re6", "Rg3"], cal=["e6g8", "g3g8"])
    n1, _ = add_san_move(n1, b1, "Kh8", "Forced.", cal=["g8h8"])
    n1, _ = add_san_move(n1, b1, "Rg8#", "Checkmate!", csl=["Rg8"], cal=["g3g8"])
    games.append(g1)

    # ----------------------------------------------------
    # Ex 5-2: Kondrakov – Gluhouski, USSR 1965
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Double Check - Book Exercise 02",
            "Site": "USSR",
            "Date": "1965.??.??",
            "Round": "5.12",
            "White": "Kondrakov",
            "Black": "Gluhouski",
            "Result": "0-1",
            "FEN": "r4rk1/8/p5n1/1p3b2/2q5/P1N1B1Q1/1PPR2PP/5RK1 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Decoy queen sacrifice into double check",
            "Difficulty": "★",
            "Points": "1 point"
        },
        fen="r4rk1/8/p5n1/1p3b2/2q5/P1N1B1Q1/1PPR2PP/5RK1 b - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Black to move and win.\n\n"
            "Difficulty: ★ | Pass Mark: 1 point\n"
            "Topic: Decoy queen sacrifice into double check.\n\n"
            "How does Black dismantle White's back-rank defense?"
        ),
        csl=["Gf1", "Gd3"],
        cal=["c4f1"]
    )
    b2 = g2.board()
    n2 = g2

    n2, _ = add_san_move(n2, b2, "Qxf1+!!", "1 point! Enticing the king onto the f-file.", csl=["Rf1"], cal=["c4f1"], nags=[3])
    n2, _ = add_san_move(n2, b2, "Kxf1", "Forced capture.", cal=["g1f1"])
    n2_bd3, _ = add_san_move(n2, b2, "Bd3+", "Double check! Bishop on d3 and rook on f8.", csl=["Rd3", "Rf8"], cal=["d3f1", "f8f1"])
    n2_ke1, _ = add_san_move(n2_bd3, b2, "Ke1", "King tries to escape.", cal=["f1e1"])
    n2, _ = add_san_move(n2_ke1, b2, "Rf1#", "Checkmate!", csl=["Rf1"], cal=["f8f1"])

    # Sideline 3.Kg1 under 2...Bd3+
    v_kg1_b = n2_bd3.board()
    v_kg1_n, _ = add_san_move(n2_bd3, v_kg1_b, "Kg1", "Alternative king retreat.")
    v_kg1_n, _ = add_san_move(v_kg1_n, v_kg1_b, "Rf1#", "Checkmate!")

    games.append(g2)

    # ----------------------------------------------------
    # Ex 5-3: M. Djurkovic – L. Cserna, Wolfsberg 1986
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Double Check - Book Exercise 03",
            "Site": "Wolfsberg",
            "Date": "1986.??.??",
            "Round": "5.13",
            "White": "M. Djurkovic",
            "Black": "L. Cserna",
            "Result": "1-0",
            "FEN": "r4nkr/p3b2p/1pp1p1qB/5Q2/2BP4/2P3P1/P4P1P/4R1K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Line-clearance sacrifice for double check",
            "Difficulty": "★",
            "Points": "1 point"
        },
        fen="r4nkr/p3b2p/1pp1p1qB/5Q2/2BP4/2P3P1/P4P1P/4R1K1 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★ | Pass Mark: 1 point\n"
            "Topic: Line-clearance sacrifice for double check.\n\n"
            "White's bishop and queen eye the enemy king. Find the clearance blow!"
        ),
        csl=["Ge6", "Gg6"],
        cal=["e1e6"]
    )
    b3 = g3.board()
    n3 = g3

    # Main line: 1.Rxe6!!
    n3_rxe6, _ = add_san_move(n3, b3, "Rxe6!!", "1 point! Opening up the c4-g8 diagonal!", csl=["Re6"], cal=["e1e6"], nags=[3])
    n3_qxf5, _ = add_san_move(n3_rxe6, b3, "Qxf5", "Black takes the queen.", cal=["g6f5"])
    n3, _ = add_san_move(n3_qxf5, b3, "Rg6#", "Mate by double check! Rook checks from g6 and bishop from c4.", csl=["Rg6", "Rc4"], cal=["g6g8", "c4g8"])

    # Sideline 1...Qf7 under 1.Rxe6!!
    v_qf7_b = n3_rxe6.board()
    v_qf7_n, _ = add_san_move(n3_rxe6, v_qf7_b, "Qf7", "Defensive queen retreat.")
    v_qf7_n, _ = add_san_move(v_qf7_n, v_qf7_b, "Rg6+")
    v_qf7_n, _ = add_san_move(v_qf7_n, v_qf7_b, "hxg6")
    v_qf7_n, _ = add_san_move(v_qf7_n, v_qf7_b, "Qxf7#", "Checkmate!")

    # Sideline 1...Nxe6 under 1.Rxe6!!
    v_nxe6_b = n3_rxe6.board()
    v_nxe6_n, _ = add_san_move(n3_rxe6, v_nxe6_b, "Nxe6", "Knight capture.")
    v_nxe6_n, _ = add_san_move(v_nxe6_n, v_nxe6_b, "Bxe6+", "White has a decisive advantage (+-).")

    games.append(g3)

    # ----------------------------------------------------
    # Ex 5-4: S. Witkowski – Blaschack, Poland 1953
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Double Check - Book Exercise 04",
            "Site": "Poland",
            "Date": "1953.??.??",
            "Round": "5.14",
            "White": "S. Witkowski",
            "Black": "Blaschack",
            "Result": "1-0",
            "FEN": "6r1/p4rkp/3RQ1n1/1pp1p1B1/2p1P3/2P3R1/P4qPK/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Consecutive double checks",
            "Difficulty": "★★",
            "Points": "2 points"
        },
        fen="6r1/p4rkp/3RQ1n1/1pp1p1B1/2p1P3/2P3R1/P4qPK/8 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★★ | Pass Mark: 2 points (1 point for the initial sacrifice, 1 point for the checkmate)\n"
            "Topic: Consecutive double checks.\n\n"
            "White can execute a brilliant double-check mating attack!"
        ),
        csl=["Ge5", "Gf6", "Gg7"],
        cal=["e6e5"]
    )
    b4 = g4.board()
    n4 = g4

    # Main line: 1.Qxe5+!! FIRST!
    n4_qxe5, _ = add_san_move(n4, b4, "Qxe5+!!", "1 point! Sacrificing the queen to force lines open!", csl=["Re5"], cal=["e6e5"], nags=[3])
    n4_nxe5, _ = add_san_move(n4_qxe5, b4, "Nxe5", "Knight takes queen.", cal=["g6e5"])
    n4_bf6, _ = add_san_move(n4_nxe5, b4, "Bf6+!", "First double check!", csl=["Rf6", "Rd6"], cal=["f6g7", "d6g6"], nags=[1])
    n4_kh6, _ = add_san_move(n4_bf6, b4, "Kh6", "King runs to h6.", cal=["g7h6"])
    n4_bg7, _ = add_san_move(n4_kh6, b4, "Bg7+!!", "Second double check! Bishop on g7 and rook on g3.", csl=["Rg7", "Rg3"], cal=["g7h6", "g3g6"], nags=[3])
    n4_kh5, _ = add_san_move(n4_bg7, b4, "Kh5", "The only retreat.", cal=["h6h5"])
    n4, _ = add_san_move(n4_kh5, b4, "Rh6#", "1 point! Checkmate!", csl=["Rh6"], cal=["d6h6"])

    # Sideline 1.Rd7! (Alternative solution, also earns 1 point)
    v_rd7_b = g4.board()
    v_rd7_node, _ = add_san_move(g4, v_rd7_b, "Rd7!", "Also very good, earning 1 point.", nags=[1])
    
    # 1.Rd7 Rgf8 2.Rf3
    v_rgf8_b = v_rd7_node.board()
    v_rgf8_n, _ = add_san_move(v_rd7_node, v_rgf8_b, "Rgf8")
    v_rf3_n, _ = add_san_move(v_rgf8_n, v_rgf8_b, "Rf3", "White wins (+-).")

    # Sub-variation 1...Rxd7 under 1.Rd7!
    v_rxd7_b = v_rd7_node.board()
    v_rxd7_n, _ = add_san_move(v_rd7_node, v_rxd7_b, "Rxd7")
    v_rxd7_n, _ = add_san_move(v_rxd7_n, v_rxd7_b, "Qxd7+")
    v_rxd7_n, _ = add_san_move(v_rxd7_n, v_rxd7_b, "Qf7")
    v_rxd7_n, _ = add_san_move(v_rxd7_n, v_rxd7_b, "Bh6+", "Decisive advantage (+-).")

    # Sideline 1...Kf8 under 1.Qxe5+!!
    v_kf8_b = n4_qxe5.board()
    v_kf8_n, _ = add_san_move(n4_qxe5, v_kf8_b, "Kf8", "Declining the queen.")
    v_kf8_n, _ = add_san_move(v_kf8_n, v_kf8_b, "Rd8#", "Checkmate!")

    # Sideline 1...Rf6 under 1.Qxe5+!!
    v_rf6_b = n4_qxe5.board()
    v_rf6_n, _ = add_san_move(n4_qxe5, v_rf6_b, "Rf6", "Rook block.")
    v_rf6_n, _ = add_san_move(v_rf6_n, v_rf6_b, "Bxf6+", "White wins decisive material (+-).")

    # Sideline 2.Bh6+? under 1...Nxe5
    v_bh6_b = n4_nxe5.board()
    v_bh6_n, _ = add_san_move(n4_nxe5, v_bh6_b, "Bh6+?", "Inaccurate discovered check.")
    v_bh6_n, _ = add_san_move(v_bh6_n, v_bh6_b, "Kh8", "Black defends successfully.")

    # Sideline 2...Kf8 under 2.Bf6+!
    v_kf8_2_b = n4_bf6.board()
    v_kf8_2_n, _ = add_san_move(n4_bf6, v_kf8_2_b, "Kf8", "King steps to f8.")
    v_kf8_2_n, _ = add_san_move(v_kf8_2_n, v_kf8_2_b, "Rd8#", "Checkmate!")

    games.append(g4)

    # ----------------------------------------------------
    # Ex 5-5: O. Linder – A. Kruglikov, Moscow 1965 (Starts from Move 1)
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Double Check - Book Exercise 05",
            "Site": "Moscow",
            "Date": "1965.??.??",
            "Round": "5.15",
            "White": "O. Linder",
            "Black": "A. Kruglikov",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Decoy sacrifice into double check",
            "Difficulty": "★",
            "Points": "1 point"
        },
        comment=(
            "White to move and win.\n\n"
            "Difficulty: ★ | Pass Mark: 1 point\n"
            "Topic: Decoy sacrifice into double check.\n\n"
            "White has lured Black into grabbing pawns on the queenside. Find the tactical knockout!"
        ),
        csl=["Gd8", "Ga5"],
        cal=["d5d8", "d1d8"]
    )
    b5 = g5.board()
    n5 = g5

    n5, _ = add_san_move(n5, b5, "e4")
    n5, _ = add_san_move(n5, b5, "Nf6")
    n5, _ = add_san_move(n5, b5, "Nc3")
    n5, _ = add_san_move(n5, b5, "d5")
    n5, _ = add_san_move(n5, b5, "e5")
    n5, _ = add_san_move(n5, b5, "d4")
    n5, _ = add_san_move(n5, b5, "exf6")
    n5, _ = add_san_move(n5, b5, "dxc3")
    n5, _ = add_san_move(n5, b5, "fxg7")
    n5, _ = add_san_move(n5, b5, "cxd2+")
    n5, _ = add_san_move(n5, b5, "Bxd2")
    n5, _ = add_san_move(n5, b5, "Bxg7")
    n5, _ = add_san_move(n5, b5, "Qh5")
    n5, _ = add_san_move(n5, b5, "Qd4")
    n5, _ = add_san_move(n5, b5, "Nf3")
    n5, _ = add_san_move(n5, b5, "Qxb2")
    n5, _ = add_san_move(n5, b5, "Rd1")
    n5, _ = add_san_move(n5, b5, "Qxc2")
    n5, _ = add_san_move(n5, b5, "Qd5")
    n5, _ = add_san_move(n5, b5, "c6", "Featured exercise position.")
    n5, _ = add_san_move(n5, b5, "Qd8+!!", "1 point! A brilliant decoy sacrifice! Black resigned in view of the forced mate.", csl=["Rd8"], cal=["d5d8"], nags=[3])
    n5, _ = add_san_move(n5, b5, "Kxd8", "Forced capture.", cal=["e8d8"])
    n5, _ = add_san_move(n5, b5, "Ba5+", "Double check! Bishop on a5 and rook on d1.", csl=["Ra5", "Rd1"], cal=["a5d8", "d1d8"])
    n5, _ = add_san_move(n5, b5, "Ke8", "The only move.", cal=["d8e8"])
    n5, _ = add_san_move(n5, b5, "Rd8#", "Checkmate!", csl=["Rd8"], cal=["d1d8"])
    games.append(g5)

    # ----------------------------------------------------
    # Ex 5-6: R. Ponomarev – Pugacev, USSR 1989
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Double Check - Book Exercise 06",
            "Site": "USSR",
            "Date": "1989.??.??",
            "Round": "5.16",
            "White": "R. Ponomarev",
            "Black": "Pugacev",
            "Result": "0-1",
            "FEN": "r2r2k1/5p2/3p2p1/1N2p1q1/2P2n1p/4N1n1/5RPP/3RQBK1 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Decoy and line-opening sacrifice",
            "Difficulty": "★",
            "Points": "1 point"
        },
        fen="r2r2k1/5p2/3p2p1/1N2p1q1/2P2n1p/4N1n1/5RPP/3RQBK1 b - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Black to move and win.\n\n"
            "Difficulty: ★ | Pass Mark: 1 point\n"
            "Topic: Decoy and line-opening sacrifice.\n\n"
            "How does Black blast open White's kingside shelter?"
        ),
        csl=["Gh3", "Ge2"],
        cal=["f4h3"]
    )
    b6 = g6.board()
    n6 = g6

    n6, _ = add_san_move(n6, b6, "Nh3+!!", "1 point! Decoy and line-opening sacrifice!", csl=["Rh3"], cal=["f4h3"], nags=[3])
    n6, _ = add_san_move(n6, b6, "gxh3", "Forced capture.", cal=["g2h3"])
    n6, _ = add_san_move(n6, b6, "Ne2+", "Double check! Knight on e2 checks and unmasks queen on g5 along the open g-file.", csl=["Re2", "Rg5"], cal=["e2g1", "g5g1"])
    n6, _ = add_san_move(n6, b6, "Kh1", "Forced retreat.", cal=["g1h1"])
    n6, _ = add_san_move(n6, b6, "Qg1#", "Checkmate!", csl=["Rg1"], cal=["g5g1"])
    games.append(g6)

    # ----------------------------------------------------
    # Ex 5-7: Mabs – Alexander, London 1961
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Double Check - Book Exercise 07",
            "Site": "London",
            "Date": "1961.??.??",
            "Round": "5.17",
            "White": "Mabs",
            "Black": "Alexander",
            "Result": "1-0",
            "FEN": "r1b2r1k/pp3p1p/2n2NpB/q2pQ3/8/7P/PPP3P1/2K4R w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "King hunt with double check",
            "Difficulty": "★★",
            "Points": "2 points"
        },
        fen="r1b2r1k/pp3p1p/2n2NpB/q2pQ3/8/7P/PPP3P1/2K4R w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★★ | Pass Mark: 2 points (1 point for the initial bishop sacrifice, 1 point for the decisive check)\n"
            "Topic: King hunt with double check.\n\n"
            "Find the forced mating attack!"
        ),
        csl=["Gg7", "Ge8"],
        cal=["h6g7"]
    )
    b7 = g7.board()
    n7 = g7

    # Main line: 1.Bg7+!!
    n7_bg7, _ = add_san_move(n7, b7, "Bg7+!!", "1 point! Decoy sacrifice!", csl=["Rg7"], cal=["h6g7"], nags=[3])
    n7_kxg7, _ = add_san_move(n7_bg7, b7, "Kxg7", "Forced.", cal=["h8g7"])
    n7_ne8, _ = add_san_move(n7_kxg7, b7, "Ne8+", "Double check! Knight on e8 and queen on e5.", csl=["Re8", "Re5"], cal=["e8g7", "e5g7"])
    n7_kh6, _ = add_san_move(n7_ne8, b7, "Kh6", "King steps to h6.", cal=["g7h6"])
    n7_qf4, _ = add_san_move(n7_kh6, b7, "Qf4+", "Continuing the king hunt.", cal=["e5f4"])
    n7_g5, _ = add_san_move(n7_qf4, b7, "g5", "Desperation block.", cal=["g6g5"])
    n7_qf6, _ = add_san_move(n7_g5, b7, "Qf6+", "Driving the king into the open.", cal=["f4f6"])
    n7_kh5, _ = add_san_move(n7_qf6, b7, "Kh5", "Forced.", cal=["h6h5"])
    n7_ng7, _ = add_san_move(n7_kh5, b7, "Ng7+!", "1 point! Decisive check. Black resigned.", cal=["e8g7"], nags=[1])

    # Resignation continuation branch off 5.Ng7+!
    v_res_b = n7_ng7.board()
    v_res_n, _ = add_san_move(n7_ng7, v_res_b, "Kh4", "Black's only legal reply.")
    v_res_n, _ = add_san_move(v_res_n, v_res_b, "Qf2#", "Checkmate!")

    # Sideline 2...Kg8 under 2.Ne8+
    v_kg8_b = n7_ne8.board()
    v_kg8_n, _ = add_san_move(n7_ne8, v_kg8_b, "Kg8")
    v_kg8_n, _ = add_san_move(v_kg8_n, v_kg8_b, "Qg7#", "Checkmate!")

    # Sideline 3...Kh5 under 3.Qf4+
    v_kh5_b = n7_qf4.board()
    v_kh5_n, _ = add_san_move(n7_qf4, v_kh5_b, "Kh5")
    v_kh5_n, _ = add_san_move(v_kh5_n, v_kh5_b, "Nf6#", "Checkmate!")

    games.append(g7)

    # ----------------------------------------------------
    # Ex 5-8: R. Reti – S. Tartakower, Vienna 1910 (Starts from Move 1)
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "Double Check - Book Exercise 08",
            "Site": "Vienna",
            "Date": "1910.??.??",
            "Round": "5.18",
            "White": "Richard Reti",
            "Black": "Savielly Tartakower",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Immortal double-check combination",
            "Difficulty": "★",
            "Points": "1 point"
        },
        comment=(
            "White to move and win.\n\n"
            "Difficulty: ★ | Pass Mark: 1 point\n"
            "Topic: Immortal double-check combination.\n\n"
            "A famous position, but shocking all the same! Find the decisive double-check combination."
        ),
        csl=["Gd8", "Gg5"],
        cal=["d3d8"]
    )
    b8 = g8.board()
    n8 = g8

    n8, _ = add_san_move(n8, b8, "e4")
    n8, _ = add_san_move(n8, b8, "c6")
    n8, _ = add_san_move(n8, b8, "d4")
    n8, _ = add_san_move(n8, b8, "d5")
    n8, _ = add_san_move(n8, b8, "Nc3")
    n8, _ = add_san_move(n8, b8, "dxe4")
    n8, _ = add_san_move(n8, b8, "Nxe4")
    n8, _ = add_san_move(n8, b8, "Nf6")
    n8_qd3, _ = add_san_move(n8, b8, "Qd3")
    n8_e5, _ = add_san_move(n8_qd3, b8, "e5?!", "Black strikes in the center prematurely.", nags=[6])
    n8, _ = add_san_move(n8_e5, b8, "dxe5")
    n8, _ = add_san_move(n8, b8, "Qa5+")
    n8, _ = add_san_move(n8, b8, "Bd2")
    n8, _ = add_san_move(n8, b8, "Qxe5")
    n8_o_o_o, _ = add_san_move(n8, b8, "O-O-O!", "Rapid mobilization with castling!", cal=["e1c1"], nags=[1])
    n8, _ = add_san_move(n8_o_o_o, b8, "Nxe4??", "Featured exercise position. Black takes the knight and walks into immortal mate.", nags=[4])
    n8_qd8, _ = add_san_move(n8, b8, "Qd8+!!", "The immortal queen sacrifice!", csl=["Rd8"], cal=["d3d8"], nags=[3])
    n8_kxd8, _ = add_san_move(n8_qd8, b8, "Kxd8", "Forced capture.", cal=["e8d8"])
    n8_bg5, _ = add_san_move(n8_kxd8, b8, "Bg5+", "1 point! Double check! Black resigned.", csl=["Rg5", "Rd1"], cal=["g5d8", "d1d8"], nags=[1])

    # Resignation branch 1: 10...Kc7 11.Bd8#
    v_kc7_b = n8_bg5.board()
    v_kc7_n, _ = add_san_move(n8_bg5, v_kc7_b, "Kc7")
    v_kc7_n, _ = add_san_move(v_kc7_n, v_kc7_b, "Bd8#", "Checkmate!")

    # Resignation branch 2: 10...Ke8 11.Rd8#
    v_ke8_b = n8_bg5.board()
    v_ke8_n, _ = add_san_move(n8_bg5, v_ke8_b, "Ke8")
    v_ke8_n, _ = add_san_move(v_ke8_n, v_ke8_b, "Rd8#", "Checkmate!")

    # Sideline 5...Nxe4 under 5.Qd3
    v_nxe4_b = n8_qd3.board()
    v_nxe4_n, _ = add_san_move(n8_qd3, v_nxe4_b, "Nxe4")
    v_nxe4_n, _ = add_san_move(v_nxe4_n, v_nxe4_b, "Qxe4")
    v_nxe4_n, _ = add_san_move(v_nxe4_n, v_nxe4_b, "Qd5", "Equal position (=).")

    # Sideline 8...Qxe4 under 8.O-O-O!
    v_qxe4_b = n8_o_o_o.board()
    v_qxe4_n, _ = add_san_move(n8_o_o_o, v_qxe4_b, "Qxe4")
    v_qxe4_n, _ = add_san_move(v_qxe4_n, v_qxe4_b, "Re1", "White pins the queen and wins (+-).")

    # Sideline 8...Be7 under 8.O-O-O!
    v_be7_b = n8_o_o_o.board()
    v_be7_n, _ = add_san_move(n8_o_o_o, v_be7_b, "Be7", "Black develops safely.")

    games.append(g8)

    # ----------------------------------------------------
    # Ex 5-9: V. Vukovic – Deutsch, Zagreb 1920
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "Double Check - Book Exercise 09",
            "Site": "Zagreb",
            "Date": "1920.??.??",
            "Round": "5.19",
            "White": "Vladimir Vukovic",
            "Black": "Deutsch",
            "Result": "1-0",
            "FEN": "r1b1k2r/ppp3pp/1qp5/2b1Pp2/3Qn3/5N2/PPPBNPPP/3RK2R w Kkq - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Decoy queen sacrifice into double check",
            "Difficulty": "★★",
            "Points": "2 points"
        },
        fen="r1b1k2r/ppp3pp/1qp5/2b1Pp2/3Qn3/5N2/PPPBNPPP/3RK2R w Kkq - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★★ | Pass Mark: 2 points (1 point for the initial double check, 1 point for the line-opening pawn sacrifice)\n"
            "Topic: Decoy queen sacrifice into double check.\n\n"
            "You should know this pattern by now! Find the complete mating net."
        ),
        csl=["Gd8", "Gg5", "Ge6"],
        cal=["d4d8"]
    )
    b9 = g9.board()
    n9 = g9

    # Main line: 1.Qd8+!!
    n9_qd8, _ = add_san_move(n9, b9, "Qd8+!!", "Decoy sacrifice!", csl=["Rd8"], cal=["d4d8"], nags=[3])
    n9_kxd8, _ = add_san_move(n9_qd8, b9, "Kxd8", "Forced.", cal=["e8d8"])
    n9_bg5, _ = add_san_move(n9_kxd8, b9, "Bg5+", "1 point! Double check!", csl=["Rg5", "Rd1"], cal=["g5d8", "d1d8"])
    n9_ke8, _ = add_san_move(n9_bg5, b9, "Ke8", "Retreat.", cal=["d8e8"])
    n9_rd8, _ = add_san_move(n9_ke8, b9, "Rd8+", "Driving the king into the open.", cal=["d1d8"])
    n9_kf7, _ = add_san_move(n9_rd8, b9, "Kf7", "Only move.", cal=["e8f7"])
    n9_e6, _ = add_san_move(n9_kf7, b9, "e6+!", "1 point! Sacrificing the pawn to open lines!", cal=["e5e6"], nags=[1])
    n9_kxe6, _ = add_san_move(n9_e6, b9, "Kxe6", "King captures.", cal=["f7e6"])
    n9_nf4, _ = add_san_move(n9_kxe6, b9, "Nf4+", "Checking the exposed king.", cal=["e2f4"])
    n9_kf7_2, _ = add_san_move(n9_nf4, b9, "Kf7", "Forced.", cal=["e6f7"])
    n9, _ = add_san_move(n9_kf7_2, b9, "Ne5#", "Checkmate!", csl=["Re5"], cal=["f3e5"])

    # Sideline 1...Kf7 under 1.Qd8+!!
    v_kf7_b = n9_qd8.board()
    v_kf7_n, _ = add_san_move(n9_qd8, v_kf7_b, "Kf7", "King runs.")
    v_kf7_e6_n, _ = add_san_move(v_kf7_n, v_kf7_b, "e6+")

    # 2...Kxe6 under 1...Kf7 2.e6+
    v_kxe6_b = v_kf7_e6_n.board()
    v_kxe6_n, _ = add_san_move(v_kf7_e6_n, v_kxe6_b, "Kxe6")
    v_kxe6_n, _ = add_san_move(v_kxe6_n, v_kxe6_b, "Nf4+")
    v_kxe6_n, _ = add_san_move(v_kxe6_n, v_kxe6_b, "Kf7")
    v_kxe6_n, _ = add_san_move(v_kxe6_n, v_kxe6_b, "Ne5#", "Checkmate!")

    # Sub-variations under 2.e6+:
    # 2...Bxe6 3.Ne5#
    v_bxe6_b = v_kf7_e6_n.board()
    v_bxe6_n, _ = add_san_move(v_kf7_e6_n, v_bxe6_b, "Bxe6")
    v_bxe6_n, _ = add_san_move(v_bxe6_n, v_bxe6_b, "Ne5#", "Checkmate!")

    # 2...Kg6 3.Nf4+ Kh6 4.Qh4#
    v_kg6_b = v_kf7_e6_n.board()
    v_kg6_n, _ = add_san_move(v_kf7_e6_n, v_kg6_b, "Kg6")
    v_kg6_n, _ = add_san_move(v_kg6_n, v_kg6_b, "Nf4+")
    v_kg6_n, _ = add_san_move(v_kg6_n, v_kg6_b, "Kh6")
    v_kg6_n, _ = add_san_move(v_kg6_n, v_kg6_b, "Qh4#", "Checkmate!")

    # Sideline 4...Kg6 under 4.e6+!
    v_kg6_2_b = n9_e6.board()
    v_kg6_2_n, _ = add_san_move(n9_e6, v_kg6_2_b, "Kg6")
    v_kg6_2_n, _ = add_san_move(v_kg6_2_n, v_kg6_2_b, "Nf4#", "Checkmate!")

    # Sideline 4...Bxe6 under 4.e6+!
    v_bxe6_2_b = n9_e6.board()
    v_bxe6_2_n, _ = add_san_move(n9_e6, v_bxe6_2_b, "Bxe6")
    v_bxe6_2_n, _ = add_san_move(v_bxe6_2_n, v_bxe6_2_b, "Ne5#", "Checkmate!")

    games.append(g9)

    # ----------------------------------------------------
    # Ex 5-10: A. Chistiakov – W. Kogan, Moscow - Zagreb 1933
    # ----------------------------------------------------
    g10 = create_game(
        headers={
            "Event": "Double Check - Book Exercise 10",
            "Site": "Moscow - Zagreb",
            "Date": "1933.??.??",
            "Round": "5.20",
            "White": "A. Chistiakov",
            "Black": "W. Kogan",
            "Result": "0-1",
            "FEN": "3rk2r/pp3p1p/6n1/2Qnp3/8/P1Pq4/R3NPPP/2B1K2R b Kk - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Decoy queen sacrifice into double check",
            "Difficulty": "★",
            "Points": "1 point"
        },
        fen="3rk2r/pp3p1p/6n1/2Qnp3/8/P1Pq4/R3NPPP/2B1K2R b Kk - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Black to move and win.\n\n"
            "Difficulty: ★ | Pass Mark: 1 point\n"
            "Topic: Decoy queen sacrifice into double check.\n\n"
            "White's king is stranded on e1. Deliver the decisive blow!"
        ),
        csl=["Gd1", "Ge3"],
        cal=["d3d1"]
    )
    b10 = g10.board()
    n10 = g10

    n10_qd1, _ = add_san_move(n10, b10, "Qd1+!!", "1 point! White resigned in view of the forced mate.", csl=["Rd1"], cal=["d3d1"], nags=[3])

    # Resignation refutation branch off 1...Qd1+!!
    v_kxd1_b = n10_qd1.board()
    v_kxd1_n, _ = add_san_move(n10_qd1, v_kxd1_b, "Kxd1", "Forced capture.")
    v_kxd1_n, _ = add_san_move(v_kxd1_n, v_kxd1_b, "Ne3+", "Double check! Knight on e3 and rook on d8.", csl=["Re3", "Rd8"], cal=["e3d1", "d8d1"])
    v_kxd1_n, _ = add_san_move(v_kxd1_n, v_kxd1_b, "Ke1", "Only retreat.")
    v_kxd1_n, _ = add_san_move(v_kxd1_n, v_kxd1_b, "Rxd1#", "Checkmate!", csl=["Rd1"], cal=["d8d1"])

    games.append(g10)

    # ----------------------------------------------------
    # Ex 5-11: A. Cramer – P. Zilverberg, Leeuwarden 1992
    # ----------------------------------------------------
    g11 = create_game(
        headers={
            "Event": "Double Check - Book Exercise 11",
            "Site": "Leeuwarden",
            "Date": "1992.??.??",
            "Round": "5.21",
            "White": "A. Cramer",
            "Black": "P. Zilverberg",
            "Result": "1-0",
            "FEN": "r2q1rk1/pb3pbp/np4pQ/3p4/1P1N4/P2BP3/1B3PPP/R3K2R w KQ - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Decoy sacrifice into double check",
            "Difficulty": "★",
            "Points": "1 point"
        },
        fen="r2q1rk1/pb3pbp/np4pQ/3p4/1P1N4/P2BP3/1B3PPP/R3K2R w KQ - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★ | Pass Mark: 1 point\n"
            "Topic: Decoy sacrifice into double check.\n\n"
            "White's bishop battery points directly at Black's castled king. Execute the mating net!"
        ),
        csl=["Gg7", "Gf5"],
        cal=["h6g7"]
    )
    b11 = g11.board()
    n11 = g11

    n11, _ = add_san_move(n11, b11, "Qxg7+!!", "1 point! The queen is surrendered in a brilliant decoy sacrifice!", csl=["Rg7"], cal=["h6g7"], nags=[3])
    n11, _ = add_san_move(n11, b11, "Kxg7", "Forced.", cal=["g8g7"])
    n11, _ = add_san_move(n11, b11, "Nf5+", "Double check! Knight on f5 and bishop on b2.", csl=["Rf5", "Rb2"], cal=["f5g7", "b2g7"])
    n11, _ = add_san_move(n11, b11, "Kg8", "Only legal move.", cal=["g7g8"])
    n11, _ = add_san_move(n11, b11, "Nh6#", "Checkmate!", csl=["Rh6"], cal=["f5h6"])
    games.append(g11)

    # ----------------------------------------------------
    # Ex 5-12: S. Tarrasch – A. Alekhine, Bad Pistyan 1922
    # ----------------------------------------------------
    g12 = create_game(
        headers={
            "Event": "Double Check - Book Exercise 12",
            "Site": "Bad Pistyan",
            "Date": "1922.??.??",
            "Round": "5.22",
            "White": "Siegbert Tarrasch",
            "Black": "Alexander Alekhine",
            "Result": "0-1",
            "FEN": "3r3k/6p1/3b4/2pb2qp/8/1P2Pr1P/PB1pQPP1/R2N1NK1 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Triple double-check mating sequence",
            "Difficulty": "★★",
            "Points": "2 points"
        },
        fen="3r3k/6p1/3b4/2pb2qp/8/1P2Pr1P/PB1pQPP1/R2N1NK1 b - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Black to move and win.\n\n"
            "Difficulty: ★★ | Pass Mark: 2 points (1 point for the initial sacrifice, 1 point for the triple check sequence)\n"
            "Topic: Triple double-check mating sequence.\n\n"
            "Black has overwhelming piece pressure. Unleash the triple double check!"
        ),
        csl=["Gg2", "Gg3"],
        cal=["g5g2"]
    )
    b12 = g12.board()
    n12 = g12

    n12, _ = add_san_move(n12, b12, "Qxg2+!!", "1 point! Drawing the king to the centre of attention!", csl=["Rg2"], cal=["g5g2"], nags=[3])
    n12, _ = add_san_move(n12, b12, "Kxg2", "Forced.", cal=["g1g2"])
    n12, _ = add_san_move(n12, b12, "Rg3+", "First double check! Rook on g3 and bishop on d5.", csl=["Rg3", "Rd5"], cal=["g3g2", "d5g2"])
    n12, _ = add_san_move(n12, b12, "Kh2", "Forced.", cal=["g2h2"])
    n12, _ = add_san_move(n12, b12, "Rg2+", "Second double check! Rook on g2 and bishop on d6.", csl=["Rg2", "Rd6"], cal=["g2h2", "d6h2"])
    n12, _ = add_san_move(n12, b12, "Kh1", "Forced.", cal=["h2h1"])
    n12, _ = add_san_move(n12, b12, "Rh2+", "Third double check! Rook on h2 and bishop on d5.", csl=["Rh2", "Rd5"], cal=["h2h1", "d5h1"])
    n12, _ = add_san_move(n12, b12, "Kg1", "Forced.", cal=["h1g1"])
    n12, _ = add_san_move(n12, b12, "Rh1#", "1 point! Checkmate!", csl=["Rh1"], cal=["h2h1"])
    games.append(g12)

    return games


def get_all_ch05_games():
    theory = build_ch05_theory()
    book = build_ch05_book_exercises()
    lichess = process_lichess_exercises(
        "chapters/yusupov_fundamentals_1/Chapter05_Double_check/lichess_exercises.json",
        5,
        "Double Check"
    )
    return theory, book, lichess


if __name__ == "__main__":
    theory, book_ex, lic_ex = get_all_ch05_games()
    all_games = theory + book_ex + lic_ex
    print(f"Chapter 5: {len(theory)} Theory + {len(book_ex)} Book + {len(lic_ex)} Lichess = {len(all_games)} Total")
    assert len(theory) == 10, f"Expected 10 theory, got {len(theory)}"
    assert len(book_ex) == 12, f"Expected 12 book, got {len(book_ex)}"
    assert len(lic_ex) == 24, f"Expected 24 lichess, got {len(lic_ex)}"
    assert len(all_games) == 46, f"Expected 46 total, got {len(all_games)}"

    # 1. Write Chapter Master in chapters/
    ch_path = "chapters/yusupov_fundamentals_1/Chapter05_Double_check/Chapter05_Double_check.pgn"
    with open(ch_path, "w", encoding="utf-8") as f:
        for g in all_games:
            f.write(str(g) + "\n\n")
    print(f"Wrote {len(all_games)} games to {ch_path}")

    # 2. Write Chapter Master in PGN Database/
    db_path = "PGN Database/yusupov_fundamentals_1/Chapter05_Double_check.pgn"
    with open(db_path, "w", encoding="utf-8") as f:
        for g in all_games:
            f.write(str(g) + "\n\n")
    print(f"Wrote {len(all_games)} games to {db_path}")

    # 3. Write modular sub-PGNs
    t_path = "PGN Database/yusupov_fundamentals_1/modules/Chapter05_Theory.pgn"
    with open(t_path, "w", encoding="utf-8") as f:
        for g in theory:
            f.write(str(g) + "\n\n")
    print(f"Wrote {len(theory)} games to {t_path}")

    b_path = "PGN Database/yusupov_fundamentals_1/modules/Chapter05_Book_Exercises.pgn"
    with open(b_path, "w", encoding="utf-8") as f:
        for g in book_ex:
            f.write(str(g) + "\n\n")
    print(f"Wrote {len(book_ex)} games to {b_path}")

    l_path = "PGN Database/yusupov_fundamentals_1/modules/Chapter05_Lichess_Exercises.pgn"
    with open(l_path, "w", encoding="utf-8") as f:
        for g in lic_ex:
            f.write(str(g) + "\n\n")
    print(f"Wrote {len(lic_ex)} games to {l_path}")

    print("ALL CHAPTER 5 PGN FILES SYNCHRONIZED SUCCESSFULLY!")
