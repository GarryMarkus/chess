#!/usr/bin/env python3
"""
tools/generate_game11_pgn.py - Generate Game 11: Flohr vs. Pitschak PGN for Chernev's Logical Chess.
Complies strictly with Curriculum Standards, docs/validate_pgn.py, and GameCollectionBuilder standards.
Outputs to:
  - 'My Courses PGN Database/chernev_logical_chess/Part01_Game11_Flohr_vs_Pitschak.pgn'
  - 'My Courses PGN Database/chernev_logical_chess/modules/Part01_Game11_Flohr_vs_Pitschak.pgn'
"""

import os
import chess
import chess.pgn

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUTPUT_PGN = os.path.join(REPO_ROOT, "My Courses PGN Database", "chernev_logical_chess", "Part01_Game11_Flohr_vs_Pitschak.pgn")
MODULES_PGN = os.path.join(REPO_ROOT, "My Courses PGN Database", "chernev_logical_chess", "modules", "Part01_Game11_Flohr_vs_Pitschak.pgn")


def build_game_11():
    game = chess.pgn.Game()
    game.headers["Event"] = "Bilin"
    game.headers["Site"] = "Bilin CSR"
    game.headers["Date"] = "1930.??.??"
    game.headers["Round"] = "11"
    game.headers["White"] = "Flohr"
    game.headers["Black"] = "Pitschak"
    game.headers["Result"] = "0-1"
    game.headers["ECO"] = "D05"
    game.headers["Annotator"] = "Chess Analysis"

    game.comment = (
        "Game 11: Flohr - Pitschak, Bilin 1930 (Colle System). "
        "An instructive demonstration of active central counterplay against the Colle System. "
        "Black systematically targets White's light-squared bishop, breaks open the center to seize the initiative, "
        "provokes kingside pawn weaknesses, and finishes with a brilliant queen offer forcing immediate resignation."
    )

    board = game.board()

    # Move 1: 1.d4
    m1_node = game.add_main_variation(
        board.parse_san("d4"),
        comment=(
            "White anchors a pawn firmly in the center and immediately releases paths for both the queen and the dark-squared bishop. "
            "Sound opening strategy requires placing at least one pawn in the center, developing knights before bishops, and prioritizing aggressive mobilization over passive maneuvers. [%cal Gd2d4,Gd1d4,Gc1f4]"
        )
    )
    board.push_san("d4")

    # Move 1...: 1...Nf6
    m1b_node = m1_node.add_main_variation(
        board.parse_san("Nf6"),
        comment=(
            "Black brings the king's knight to its most natural and flexible outpost, exerting immediate control over e4 and preventing White from establishing a second central pawn with an immediate pawn push. [%cal Gg8f6,Gf6e4][%csl Re4]"
        )
    )
    board.push_san("Nf6")

    # Move 2: 2.Nf3
    m2_node = m1b_node.add_main_variation(
        board.parse_san("Nf3"),
        comment=(
            "Adhering to classical principles by developing the king's knight prior to committing the bishops. "
            "As Wilhelm Steinitz observed, a player knows where the knight belongs with certainty, whereas the bishop's ideal post depends on how the opponent structures their central pawns. [%cal Gg1f3,Gf3e5,Gf3d4]"
        )
    )
    board.push_san("Nf3")

    # Move 2...: 2...e6
    m2b_node = m2_node.add_main_variation(
        board.parse_san("e6"),
        comment=(
            "Postpones committing the queen's pawn forward, keeping defensive options open while preparing diagonal development for the dark-squared bishop. [%cal Ge7e6,Gf8e7]"
        )
    )
    board.push_san("e6")

    # Move 3: 3.Nbd2
    m3_node = m2b_node.add_main_variation(
        board.parse_san("Nbd2"),
        comment=(
            "A standard knight maneuver in the Colle setup: White reinforces the critical e4-square while intentionally avoiding any blockade of the c-file. [%cal Gb1d2,Gd2e4]"
        )
    )
    board.push_san("Nbd2")

    # Move 3...: 3...c5
    m3b_node = m3_node.add_main_variation(
        board.parse_san("c5"),
        comment=(
            "Strikes directly at White's d4-pawn to dispute central supremacy. "
            "This flank advance is virtually compulsory against queen's pawn setups, threatening to exchange on d4 and eliminate White's central spearhead. [%cal Gc7c5,Gc5d4][%csl Rd4]"
        )
    )
    board.push_san("c5")

    # Move 4: 4.e3
    m4_node = m3b_node.add_main_variation(
        board.parse_san("e3"),
        comment=(
            "Snores up the central d4-pawn and opens an active diagonal for the light-squared bishop. [%cal Ge2e3,Gf1d3]"
        )
    )
    board.push_san("e3")

    # Move 4...: 4...b6
    m4b_node = m4_node.add_main_variation(
        board.parse_san("b6"),
        comment=(
            "Reinforces the advanced c-pawn and prepares a long-range fianchetto of the light-squared bishop along the great diagonal. [%cal Gb7b6,Gc8b7]"
        )
    )
    board.push_san("b6")

    # Move 5: 5.Bd3
    m5_node = m4b_node.add_main_variation(
        board.parse_san("Bd3"),
        comment=(
            "The hallmark piece placement of the Colle System: the bishop trains its sights on e4 to support an eventual central advance, while also aiming menacingly toward Black's kingside. [%cal Gf1d3,Gd3e4,Gd3h7][%csl Rh7]"
        )
    )
    board.push_san("Bd3")

    # Move 5...: 5...Bb7
    m5b_node = m5_node.add_main_variation(
        board.parse_san("Bb7"),
        comment=(
            "Solves the eternal challenge of the light-squared bishop in closed openings. "
            "From b7, the bishop sweeps the long diagonal and vigorously contests the pivotal e4-square. [%cal Gc8b7,Gb7e4][%csl Re4]"
        )
    )
    board.push_san("Bb7")

    # Move 6: 6.O-O
    m6_node = m5b_node.add_main_variation(
        board.parse_san("O-O"),
        comment=(
            "White shepherds the king into safety behind an intact pawn barrier while mobilizing the king's rook closer to central action. [%cal Ge1g1,Gf1e1]"
        )
    )
    board.push_san("O-O")

    # Move 6...: 6...Be7
    m6b_node = m6_node.add_main_variation(
        board.parse_san("Be7"),
        comment=(
            "A modest yet energetic deployment: the bishop remains near the king for defense while retaining flexibility to shift toward an aggressive post when needed. [%cal Gf8e7]"
        )
    )
    board.push_san("Be7")

    # Move 7: 7.c4
    m7_node = m6b_node.add_main_variation(
        board.parse_san("c4"),
        comment=(
            "White stakes out queenside territory to deny Black the use of d5 as a central outpost. "
            "However, more in keeping with the Colle formation was quiet reinforcement of the center with a c-pawn support move. [%cal Gc2c4,Gc4d5]"
        )
    )
    # Sideline 7.c3
    v_c3 = m6b_node.add_variation(
        board.parse_san("c3"),
        comment=(
            "More harmonious with typical Colle strategy: the pawn supports d4 securely, leaving the e-pawn free to spearhead an attack."
        )
    )
    v_c3_b = board.copy()
    v_c3_b.push_san("c3")
    v_c3_node2 = v_c3.add_main_variation(v_c3_b.parse_san("O-O"), comment="Black castles safely into kingside shelter.")
    v_c3_b.push_san("O-O")
    v_c3_node2.add_main_variation(v_c3_b.parse_san("e4"), comment="White achieves the central breakthrough characteristic of the Colle Attack.")

    board.push_san("c4")

    # Move 7...: 7...O-O
    m7b_node = m7_node.add_main_variation(
        board.parse_san("O-O"),
        comment=(
            "Black completes basic kingside mobilization, transferring the king into safety and activating the rook along the back rank. [%cal Ge8g8,Gf8e8]"
        )
    )
    board.push_san("O-O")

    # Move 8: 8.b3
    m8_node = m7b_node.add_main_variation(
        board.parse_san("b3"),
        comment=(
            "Prepares a queenside fianchetto of the dark-squared bishop, diverging from standard Colle practice in search of long-diagonal counter-pressure. [%cal Gb2b3,Gc1b2]"
        )
    )
    board.push_san("b3")

    # Move 8...: 8...d5
    m8b_node = m8_node.add_main_variation(
        board.parse_san("d5"),
        comment=(
            "Black seizes the opportunity to challenge central control directly. "
            "With knight, bishop, and pawn combining against e4, White's contemplated e-pawn advance is halted completely. [%cal Gd7d5,Gd5e4][%csl Re4]"
        )
    )
    board.push_san("d5")

    # Move 9: 9.Qc2
    m9_node = m8b_node.add_main_variation(
        board.parse_san("Qc2"),
        comment=(
            "White tries to exert control over e4, but placing the queen on c2 allows Black to take over the initiative. "
            "Developing the dark-squared bishop at b2 as previously prepared was considerably more solid. [%cal Gd1c2,Gc2e4]"
        )
    )
    # Sideline 9.Bb2
    v_bb2 = m8b_node.add_variation(
        board.parse_san("Bb2"),
        comment=(
            "Simple, natural development on the diagonal preserves parity without exposing the queen to harassment."
        )
    )
    v_bb2_b = board.copy()
    v_bb2_b.push_san("Bb2")
    v_bb2.add_main_variation(v_bb2_b.parse_san("Nc6"), comment="Black continues harmonious piece development toward the center.")

    board.push_san("Qc2")

    # Move 9...: 9...Nc6
    m9b_node = m9_node.add_main_variation(
        board.parse_san("Nc6"),
        comment=(
            "A formidable multi-purpose move combining rapid mobilization, aggressive intent, and prophylaxis. "
            "The knight threatens a disruptive leap to b4 against queen and bishop, while ruling out White's central thrust. [%cal Gb8c6,Gc6b4][%csl Rb4]"
        )
    )
    board.push_san("Nc6")

    # Sideline: if White plays 10.e4?
    v_e4 = m9b_node.add_variation(
        board.parse_san("e4"),
        comment=(
            "Attempting to push the central pawn fails tactically to an immediate knight fork."
        )
    )
    v_e4_b = board.copy()
    v_e4_b.push_san("e4")
    v_e4_n1 = v_e4.add_main_variation(v_e4_b.parse_san("Nb4"), comment="Attacking the queen on c2 and the bishop on d3 simultaneously.")
    v_e4_b.push_san("Nb4")
    v_e4_n2 = v_e4_n1.add_main_variation(v_e4_b.parse_san("Qc3"), comment="The queen steps aside.")
    v_e4_b.push_san("Qc3")
    v_e4_n3 = v_e4_n2.add_main_variation(v_e4_b.parse_san("Nxd3"), comment="Eliminating White's dangerous attacking bishop.")
    v_e4_b.push_san("Nxd3")
    v_e4_n4 = v_e4_n3.add_main_variation(v_e4_b.parse_san("Qxd3"), comment="White recaptures with the queen.")
    v_e4_b.push_san("Qxd3")
    v_e4_n4.add_main_variation(
        v_e4_b.parse_san("dxe4"),
        comment="Black forks the queen and knight with the pawn, winning a piece cleanly. [%csl Qd3,Nf3][%cal Re4d3,Re4f3]"
    )

    # Move 10: 10.a3
    m10_node = m9b_node.add_main_variation(
        board.parse_san("a3"),
        comment=(
            "White covers b4 to preserve the prized light-squared bishop, but spending time on a defensive pawn move concedes valuable tempi. [%cal Ga2a3,Ga3b4]"
        )
    )
    board.push_san("a3")

    # Move 10...: 10...cxd4
    m10b_node = m10_node.add_main_variation(
        board.parse_san("cxd4"),
        comment=(
            "Black initiates exchanges to clarify the central structure and open the semi-open c-file for the queenside rook. [%cal Gc5d4,Ga8c8]"
        )
    )
    board.push_san("cxd4")

    # Move 11: 11.cxd5
    m11_node = m10b_node.add_main_variation(
        board.parse_san("cxd5"),
        comment=(
            "White captures toward the center. The alternative recapture with the e-pawn left the center exposed to uncomfortable pressure along the c-file, while recapturing with the knight allowed a queen trap. [%cal Gc4d5,Gd5e6]"
        )
    )
    # Sideline 11.exd4
    v_exd4 = m10b_node.add_variation(
        board.parse_san("exd4"),
        comment="Recapturing with the pawn allows Black to exert uncomfortable pressure against White's center."
    )
    v_exd4_b = board.copy()
    v_exd4_b.push_san("exd4")
    v_exd4_n1 = v_exd4.add_main_variation(v_exd4_b.parse_san("dxc4"), comment="Black captures the c-pawn, undermining the center.")
    v_exd4_b.push_san("dxc4")
    v_exd4_n2 = v_exd4_n1.add_main_variation(v_exd4_b.parse_san("Qxc4"), comment="Recapturing with the queen is forced to protect the d-pawn.")
    v_exd4_b.push_san("Qxc4")
    v_exd4_n2.add_main_variation(v_exd4_b.parse_san("Rc8"), comment="Black seizes the open c-file with severe pressure against the white queen.")

    # Sideline 11.Nxd4
    v_nxd4 = m10b_node.add_variation(
        board.parse_san("Nxd4"),
        comment="Recapturing with the knight walks into a deep tactical trap that ensnares the white queen."
    )
    v_nxd4_b = board.copy()
    v_nxd4_b.push_san("Nxd4")
    v_nxd4_n1 = v_nxd4.add_main_variation(v_nxd4_b.parse_san("Nxd4"), comment="Liquidating knights in the center.")
    v_nxd4_b.push_san("Nxd4")
    v_nxd4_n2 = v_nxd4_n1.add_main_variation(v_nxd4_b.parse_san("exd4"), comment="White recaptures with the pawn.")
    v_nxd4_b.push_san("exd4")
    v_nxd4_n3 = v_nxd4_n2.add_main_variation(v_nxd4_b.parse_san("dxc4"), comment="Black eliminates the c-pawn.")
    v_nxd4_b.push_san("dxc4")
    v_nxd4_n4 = v_nxd4_n3.add_main_variation(v_nxd4_b.parse_san("Qxc4"), comment="Recapturing to defend the d-pawn.")
    v_nxd4_b.push_san("Qxc4")
    v_nxd4_n5 = v_nxd4_n4.add_main_variation(v_nxd4_b.parse_san("Rc8"), comment="Skewering along the c-file.")
    v_nxd4_b.push_san("Rc8")
    v_nxd4_n6 = v_nxd4_n5.add_main_variation(v_nxd4_b.parse_san("Qa4"), comment="The queen retreats to the edge.")
    v_nxd4_b.push_san("Qa4")
    v_nxd4_n7 = v_nxd4_n6.add_main_variation(v_nxd4_b.parse_san("Bc6"), comment="Attacking the queen anew.")
    v_nxd4_b.push_san("Bc6")
    # Sub-variation 15.Qc4
    v_qc4 = v_nxd4_n7.add_variation(v_nxd4_b.parse_san("Qc4"), comment="Retreating back to the c-file concedes material immediately.")
    v_qc4_b = v_nxd4_b.copy()
    v_qc4_b.push_san("Qc4")
    v_qc4.add_main_variation(v_qc4_b.parse_san("Bxg2"), comment="Black wins easily after picking up the kingside pawn.")
    # Main trap: 15.Qxa7
    v_nxd4_n8 = v_nxd4_n7.add_main_variation(v_nxd4_b.parse_san("Qxa7"), comment="The queen grabs a poisoned edge pawn.")
    v_nxd4_b.push_san("Qxa7")
    v_nxd4_n8.add_main_variation(
        v_nxd4_b.parse_san("Ra8"),
        comment="Black traps the white queen cleanly on the rim. [%csl Qa7][%cal Ra8a7]"
    )

    board.push_san("cxd5")

    # Move 11...: 11...Qxd5
    m11b_node = m11_node.add_main_variation(
        board.parse_san("Qxd5"),
        comment=(
            "Recapturing with the queen nets an extra pawn and hands Black complete command of the initiative. "
            "Because White's forces lag in development, Black's centralized queen is completely safe from harassment. [%cal Gd8d5,Gd5g2][%csl Rg2]"
        )
    )
    board.push_san("Qxd5")

    # Move 12: 12.exd4
    m12_node = m11b_node.add_main_variation(
        board.parse_san("exd4"),
        comment=(
            "White clears central lines in hopes of generating counterplay along the e-file and establishing a pivot square for pieces at e4. [%cal Ge3d4,Gf1e1]"
        )
    )
    # Sideline 12.e4
    v_e4_12 = m11b_node.add_variation(
        board.parse_san("e4"),
        comment="The tempting advance blocks e4 with a pawn while leaving Black with an extra passed pawn on the d-file."
    )
    v_e4_12_b = board.copy()
    v_e4_12_b.push_san("e4")
    v_e4_12.add_main_variation(v_e4_12_b.parse_san("Qh5"), comment="The queen relocates to an ideal attacking square on the kingside.")

    board.push_san("exd4")

    # Move 12...: 12...Nxd4
    m12b_node = m12_node.add_main_variation(
        board.parse_san("Nxd4"),
        comment=(
            "Harvests the isolated central pawn with gain of tempo by directly attacking White's queen on c2. [%cal Gc6d4,Gd4c2][%csl Rc2]"
        )
    )
    board.push_san("Nxd4")

    # Move 13: 13.Qb1
    m13_node = m12b_node.add_main_variation(
        board.parse_san("Qb1"),
        comment=(
            "White's safest retreat. Capturing on d4 walked into immediate checkmate on g2, while other queen retreats lose material quickly. [%cal Gc2b1,Gb1a2]"
        )
    )
    # Sideline 13.Nxd4?
    v_nxd4_13 = m12b_node.add_variation(
        board.parse_san("Nxd4"),
        comment="Recapturing with the knight allows immediate checkmate on the long diagonal."
    )
    v_nxd4_13_b = board.copy()
    v_nxd4_13_b.push_san("Nxd4")
    v_nxd4_13.add_main_variation(
        v_nxd4_13_b.parse_san("Qxg2#"),
        comment="Black delivers instantaneous checkmate. [%csl Kg1][%cal Rd5g2]"
    )

    # Sideline 13.Qb2
    v_qb2 = m12b_node.add_variation(
        board.parse_san("Qb2"),
        comment="Retreating to b2 loses a piece after an immediate capture on f3."
    )
    v_qb2_b = board.copy()
    v_qb2_b.push_san("Qb2")
    v_qb2_n1 = v_qb2.add_main_variation(v_qb2_b.parse_san("Nxf3+"), comment="Trading knights with check.")
    v_qb2_b.push_san("Nxf3+")
    v_qb2_n2 = v_qb2_n1.add_main_variation(v_qb2_b.parse_san("Nxf3"), comment="White recaptures.")
    v_qb2_b.push_san("Nxf3")
    v_qb2_n2.add_main_variation(v_qb2_b.parse_san("Qxd3"), comment="Black captures the undefended bishop, remaining a piece ahead.")

    # Sideline 13.Qc3
    v_qc3 = m12b_node.add_variation(
        board.parse_san("Qc3"),
        comment="Centralizing the queen on the c-file leaves it exposed to rapid rook pins."
    )
    v_qc3_b = board.copy()
    v_qc3_b.push_san("Qc3")
    v_qc3.add_main_variation(v_qc3_b.parse_san("Rfd8"), comment="Black seizes the d-file, preparing an irresistible follow-up.")

    board.push_san("Qb1")

    # Move 13...: 13...Rfd8
    m13b_node = m13_node.add_main_variation(
        board.parse_san("Rfd8"),
        comment=(
            "Black brings the king's rook to the open d-file, increasing the pressure against the bishop on d3. "
            "Black directly threatens to liquidate with a knight trade on f3 followed by capturing the pinned bishop. [%cal Gf8d8,Gd8d3][%csl Rd3]"
        )
    )
    board.push_san("Rfd8")

    # Move 14: 14.Ne1
    m14_node = m13b_node.add_main_variation(
        board.parse_san("Ne1"),
        comment=(
            "White retreats the knight to e1 to shield the vulnerable g2-square and guard the king's shelter. [%cal Gf3e1,Ge1g2]"
        )
    )
    # Sideline 14.Bc2
    v_bc2 = m13b_node.add_variation(
        board.parse_san("Bc2"),
        comment="Retreating the bishop to c2 permits a sparkling mating combination."
    )
    v_bc2_b = board.copy()
    v_bc2_b.push_san("Bc2")
    v_bc2_n1 = v_bc2.add_main_variation(v_bc2_b.parse_san("Ne2+"), comment="A discovered check unseating White's king.")
    v_bc2_b.push_san("Ne2+")
    v_bc2_n2 = v_bc2_n1.add_main_variation(v_bc2_b.parse_san("Kh1"), comment="The king must flee into the corner.")
    v_bc2_b.push_san("Kh1")
    v_bc2_n3 = v_bc2_n2.add_main_variation(v_bc2_b.parse_san("Ba6"), comment="Attacking the rook on f1.")
    v_bc2_b.push_san("Ba6")
    v_bc2_n4 = v_bc2_n3.add_main_variation(v_bc2_b.parse_san("Re1"), comment="The rook steps aside.")
    v_bc2_b.push_san("Re1")
    v_bc2_n5 = v_bc2_n4.add_main_variation(v_bc2_b.parse_san("Ng4"), comment="Bringing another attacker toward the kingside.")
    v_bc2_b.push_san("Ng4")
    v_bc2_n6 = v_bc2_n5.add_main_variation(v_bc2_b.parse_san("Ne4"), comment="White attempts to block the diagonal.")
    v_bc2_b.push_san("Ne4")
    v_bc2_n7 = v_bc2_n6.add_main_variation(v_bc2_b.parse_san("Qxe4"), comment="A decisive sacrifice removing the defender.")
    v_bc2_b.push_san("Qxe4")
    v_bc2_n8 = v_bc2_n7.add_main_variation(v_bc2_b.parse_san("Bxe4"), comment="White captures the queen.")
    v_bc2_b.push_san("Bxe4")
    v_bc2_n8.add_main_variation(
        v_bc2_b.parse_san("Nxf2#"),
        comment="Smothered checkmate! The knight delivers mate while the king is hemmed in by its own forces. [%csl Kh1,Nf2][%cal Rf2h1]"
    )

    board.push_san("Ne1")

    # Move 14...: 14...Qh5
    m14b_node = m14_node.add_main_variation(
        board.parse_san("Qh5"),
        comment=(
            "The queen shifts decisively toward the kingside to spearhead an attack against White's pawn fortress. "
            "Black plans to coordinate with a minor piece to force weaknesses in White's defensive shelter. [%cal Gd5h5,Gh5h2][%csl Rh2]"
        )
    )
    board.push_san("Qh5")

    # Move 15: 15.Bb2
    m15_node = m14b_node.add_main_variation(
        board.parse_san("Bb2"),
        comment=(
            "White continues piece mobilization, but Black's dynamic pieces are poised to deliver a decisive assault. [%cal Gc1b2,Gb2d4]"
        )
    )
    board.push_san("Bb2")

    # Move 15...: 15...Bd6
    m15b_node = m15_node.add_main_variation(
        board.parse_san("Bd6"),
        comment=(
            "Creates an unmistakable mating threat on h2, forcing a permanent weakening of White's defensive structure. [%cal Ge7d6,Gd6h2][%csl Rh2]"
        )
    )
    board.push_san("Bd6")

    # Sideline 16.Nef3
    v_nef3 = m15b_node.add_variation(
        board.parse_san("Nef3"),
        comment="Interposing the knight allows a flurry of captures leading to immediate checkmate."
    )
    v_nef3_b = board.copy()
    v_nef3_b.push_san("Nef3")
    v_nef3_n1 = v_nef3.add_main_variation(v_nef3_b.parse_san("Nxf3+"), comment="Removing the defending knight with check.")
    v_nef3_b.push_san("Nxf3+")
    v_nef3_n2 = v_nef3_n1.add_main_variation(v_nef3_b.parse_san("Nxf3"), comment="White recaptures.")
    v_nef3_b.push_san("Nxf3")
    v_nef3_n3 = v_nef3_n2.add_main_variation(v_nef3_b.parse_san("Bxf3"), comment="Eliminating the final defender.")
    v_nef3_b.push_san("Bxf3")
    v_nef3_n4 = v_nef3_n3.add_main_variation(v_nef3_b.parse_san("gxf3"), comment="Forced recapture.")
    v_nef3_b.push_san("gxf3")
    v_nef3_n4.add_main_variation(
        v_nef3_b.parse_san("Qxh2#"),
        comment="Checkmate along the h-file. [%csl Kh1][%cal Rh5h2]"
    )

    # Sideline 16.f4
    v_f4 = m15b_node.add_variation(
        board.parse_san("f4"),
        comment="Pushing the f-pawn opens deadly diagonals leading directly to the white monarch."
    )
    v_f4_b = board.copy()
    v_f4_b.push_san("f4")
    v_f4_n1 = v_f4.add_main_variation(v_f4_b.parse_san("Bc5"), comment="Pinning White's kingside pieces along the diagonal.")
    v_f4_b.push_san("Bc5")
    v_f4_n2 = v_f4_n1.add_main_variation(v_f4_b.parse_san("Kh1"), comment="The king steps out of the pin.")
    v_f4_b.push_san("Kh1")
    v_f4_n3 = v_f4_n2.add_main_variation(v_f4_b.parse_san("Ng4"), comment="Renewing the lethal mate threat on h2.")
    v_f4_b.push_san("Ng4")
    v_f4_n4 = v_f4_n3.add_main_variation(v_f4_b.parse_san("h3"), comment="White pushes the h-pawn to deflect the queen.")
    v_f4_b.push_san("h3")
    v_f4_n5 = v_f4_n4.add_main_variation(v_f4_b.parse_san("Qxh3+"), comment="A decisive sacrifice shattering the remaining shelter.")
    v_f4_b.push_san("Qxh3+")
    v_f4_n6 = v_f4_n5.add_main_variation(v_f4_b.parse_san("Kg1"), comment="The only legal retreat.")
    v_f4_b.push_san("Kg1")
    v_f4_n6.add_main_variation(v_f4_b.parse_san("Qh2#"), comment="Black delivers checkmate on the edge.")

    # Sideline 16.h3
    v_h3 = m15b_node.add_variation(
        board.parse_san("h3"),
        comment="Pushing the h-pawn fails to stem the tide of attackers."
    )
    v_h3_b = board.copy()
    v_h3_b.push_san("h3")
    v_h3_n1 = v_h3.add_main_variation(v_h3_b.parse_san("Qe5"), comment="Renewing the mate threat at h2.")
    v_h3_b.push_san("Qe5")
    v_h3_n2 = v_h3_n1.add_main_variation(v_h3_b.parse_san("g3"), comment="Forced weakening.")
    v_h3_b.push_san("g3")
    v_h3_n3 = v_h3_n2.add_main_variation(v_h3_b.parse_san("Qd5"), comment="Shifting diagonals with a renewed mate threat on h1.")
    v_h3_b.push_san("Qd5")
    v_h3_n4 = v_h3_n3.add_main_variation(v_h3_b.parse_san("f3"), comment="Desperation defense.")
    v_h3_b.push_san("f3")
    v_h3_n4.add_main_variation(v_h3_b.parse_san("Qg5"), comment="Black breaks through with overwhelming material and positional dominance.")

    # Move 16: 16.g3
    m16_node = m15b_node.add_main_variation(
        board.parse_san("g3"),
        comment=(
            "The sole practical defense against immediate mate on h2, but pushing the pawn creates irreversible weaknesses on the dark squares. [%cal Gg2g3,Gg3h4]"
        )
    )
    board.push_san("g3")

    # Move 16...: 16...Ng4
    m16b_node = m16_node.add_main_variation(
        board.parse_san("Ng4"),
        comment=(
            "Black immediately exploits the loosened structure, creating another lethal threat against h2 and compelling White's h-pawn forward. [%cal Gf6g4,Gg4h2][%csl Rh2]"
        )
    )
    board.push_san("Ng4")

    # Move 17: 17.h4
    m17_node = m16b_node.add_main_variation(
        board.parse_san("h4"),
        comment=(
            "Forced in order to prevent checkmate, but advancing the pawn allows a stunning final tactical combination. [%cal Gh2h4,Gh4g5]"
        )
    )
    board.push_san("h4")

    # Move 17...: 17...Qxh4!
    m17b_node = m17_node.add_main_variation(
        board.parse_san("Qxh4"),
        comment=(
            "A magnificent queen sacrifice that brings the systematic destruction of White's kingside to a brilliant climax. "
            "Black introduces two unstoppable threats of mate in one: on h1 and on h2. White resigns immediately. [%csl Kh1,Qh4][%cal Rh4h1,Rh4h2]"
        )
    )
    board.push_san("Qxh4")

    # Sideline 18.gxh4
    v_gxh4 = m17b_node.add_variation(
        board.parse_san("gxh4"),
        comment="Accepting the queen leads to immediate checkmate."
    )
    v_gxh4_b = board.copy()
    v_gxh4_b.push_san("gxh4")
    v_gxh4.add_main_variation(
        v_gxh4_b.parse_san("Bh2#"),
        comment="The bishop delivers an elegant final checkmate. [%csl Kh1,Bh2][%cal Rd6h2]"
    )

    return game


def main():
    os.makedirs(os.path.dirname(OUTPUT_PGN), exist_ok=True)
    os.makedirs(os.path.dirname(MODULES_PGN), exist_ok=True)

    game = build_game_11()

    # Write master PGN
    with open(OUTPUT_PGN, "w", encoding="utf-8") as f:
        exporter = chess.pgn.FileExporter(f)
        game.accept(exporter)
        f.write("\n\n")

    # Write modules PGN
    with open(MODULES_PGN, "w", encoding="utf-8") as f:
        exporter = chess.pgn.FileExporter(f)
        game.accept(exporter)
        f.write("\n\n")

    print(f"Successfully generated Game 11 PGN into:\n  {OUTPUT_PGN}\n  {MODULES_PGN}")


if __name__ == "__main__":
    main()
