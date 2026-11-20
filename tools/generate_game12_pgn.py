#!/usr/bin/env python3
"""
tools/generate_game12_pgn.py - Generate Game 12: Pitschak vs. Flohr PGN for Chernev's Logical Chess.
Complies strictly with Curriculum Standards, docs/validate_pgn.py, and GameCollectionBuilder standards.
Outputs to:
  - 'My Courses PGN Database/chernev_logical_chess/Part01_Game12_Pitschak_vs_Flohr.pgn'
  - 'My Courses PGN Database/chernev_logical_chess/modules/Part01_Game12_Pitschak_vs_Flohr.pgn'
"""

import os
import chess
import chess.pgn

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUTPUT_PGN = os.path.join(REPO_ROOT, "My Courses PGN Database", "chernev_logical_chess", "Part01_Game12_Pitschak_vs_Flohr.pgn")
MODULES_PGN = os.path.join(REPO_ROOT, "My Courses PGN Database", "chernev_logical_chess", "modules", "Part01_Game12_Pitschak_vs_Flohr.pgn")


def build_game_12():
    game = chess.pgn.Game()
    game.headers["Event"] = "Liebwerda"
    game.headers["Site"] = "Liebwerda CSR"
    game.headers["Date"] = "1934.??.??"
    game.headers["Round"] = "12"
    game.headers["White"] = "Pitschak"
    game.headers["Black"] = "Flohr"
    game.headers["Result"] = "0-1"
    game.headers["ECO"] = "A20"
    game.headers["Annotator"] = "Chess Analysis"

    game.comment = (
        "Game 12: Pitschak - Flohr, Liebwerda 1934 (English Opening). "
        "An instructive masterclass in seizing the initiative against flank openings. "
        "Black establishes a solid central pawn wedge, systematically neutralizes White's queenside expansion, "
        "sacrifices a pawn to blast open the kingside defenses, and concludes with a devastating mating invasion."
    )

    board = game.board()

    # Move 1: 1.c4
    m1_node = game.add_main_variation(
        board.parse_san("c4"),
        comment=(
            "The English Opening. Unlike central pawn pushes that liberate two pieces, this flank thrust frees only one piece initially, "
            "yet remains one of the most flexible strategic weapons in White's repertoire. "
            "By exerting diagonal control over the central d5-square from the flank, White delays defining the central pawn structure "
            "and prepares to strike at enemy outposts from a distance. [%cal Gc2c4,Gc4d5][%csl Rd5]"
        )
    )
    board.push_san("c4")

    # Move 1...: 1...e5
    m1b_node = m1_node.add_main_variation(
        board.parse_san("e5"),
        comment=(
            "Black stakes an immediate claim in the center, liberating two pieces at once for rapid mobilization and establishing classical central presence. [%cal Ge7e5,Gf8c5,Gd8h4][%csl Re5]"
        )
    )
    board.push_san("e5")

    # Sidelines after 1...e5:
    # Alt A: 2.d4 exd4 3.Qxd4 Nc6
    v_d4_b = board.copy()
    v_d4 = m1b_node.add_variation(
        v_d4_b.parse_san("d4"),
        comment="Attempting an immediate central opening costs White time, as Black develops with gain of tempo against the exposed queen. [%cal Gd2d4,Gd4e5]"
    )
    v_d4_b.push_san("d4")
    v_d4_n2 = v_d4.add_main_variation(
        v_d4_b.parse_san("exd4"),
        comment="Liquidating the central pawn forces White's queen into the open prematurely. [%cal Ge5d4]"
    )
    v_d4_b.push_san("exd4")
    v_d4_n3 = v_d4_n2.add_main_variation(
        v_d4_b.parse_san("Qxd4"),
        comment="Recapturing with the queen exposes the most valuable piece to rapid enemy minor-piece development. [%cal Gd1d4]"
    )
    v_d4_b.push_san("Qxd4")
    v_d4_n3.add_main_variation(
        v_d4_b.parse_san("Nc6"),
        comment="Developing the queen's knight attacks the queen and gains a decisive developmental tempo. [%cal Gb8c6,Gc6d4][%csl Rd4]"
    )

    # Alt B: 2.e4
    v_e4_b = board.copy()
    m1b_node.add_variation(
        v_e4_b.parse_san("e4"),
        comment="Advancing the king's pawn blocks the light-squared bishop and creates a chronic backward d-pawn on an open file. [%cal Ge2e4,Gd2d3][%csl Rd3]"
    )

    # Move 2: 2.Nc3
    m2_node = m1b_node.add_main_variation(
        board.parse_san("Nc3"),
        comment=(
            "Developing a knight toward the center, increasing control over the vital d5- and e4-squares before advancing center pawns. [%cal Gb1c3,Gc3d5,Gc3e4][%csl Rd5,Re4]"
        )
    )
    board.push_san("Nc3")

    # Move 2...: 2...Nf6
    m2b_node = m2_node.add_main_variation(
        board.parse_san("Nf6"),
        comment=(
            "Black develops the king's knight to its optimal square, counterbalancing White's pressure on d5 and preparing kingside castling. [%cal Gg8f6,Gf6d5][%csl Rd5]"
        )
    )
    board.push_san("Nf6")

    # Move 3: 3.g3
    m3_node = m2b_node.add_main_variation(
        board.parse_san("g3"),
        comment=(
            "Preparing to fianchetto the light-squared bishop onto the long diagonal, reinforcing pressure against d5 from a distance. [%cal Gg2g3,Gf1g2,Gg2d5]"
        )
    )
    board.push_san("g3")

    # Move 3...: 3...d5!
    m3b_node = m3_node.add_main_variation(
        board.parse_san("d5"),
        comment=(
            "Black strikes in the center, opening paths for the queenside pieces and challenging White's flank pawn directly. [%cal Gd7d5,Gd5c4][%csl Rc4]"
        )
    )
    board.push_san("d5")

    # Move 4: 4.cxd5
    m4_node = m3b_node.add_main_variation(
        board.parse_san("cxd5"),
        comment=(
            "Exchanging a flank pawn for a central pawn, simultaneously opening the c-file for future operations by the queen's rook. [%cal Gc4d5,Ga1c1]"
        )
    )
    board.push_san("cxd5")

    # Move 4...: 4...Nxd5
    m4b_node = m4_node.add_main_variation(
        board.parse_san("Nxd5"),
        comment=(
            "Recapturing towards the center. Black maintains active piece presence in the middle of the board. [%cal Gf6d5,Gd5c3]"
        )
    )
    board.push_san("Nxd5")

    # Move 5: 5.Bg2
    m5_node = m4b_node.add_main_variation(
        board.parse_san("Bg2"),
        comment=(
            "Developing the bishop along the long diagonal with tempo, attacking the centralized knight on d5. [%cal Gf1g2,Gg2d5][%csl Rd5]"
        )
    )
    board.push_san("Bg2")

    # Sideline after 5.Bg2: 5...Be6 6.Nf3 Nc6 7.O-O Be7 8.d4
    v_be6_b = board.copy()
    v_be6 = m5_node.add_variation(
        v_be6_b.parse_san("Be6"),
        comment="Protecting the knight with the bishop is a traditional approach, but it permits White rapid central counter-pressure. [%cal Gc8e6,Ge6d5]"
    )
    v_be6_b.push_san("Be6")
    v_be6_n2 = v_be6.add_main_variation(
        v_be6_b.parse_san("Nf3"),
        comment="Developing with a threat against e5. [%cal Gg1f3,Gf3e5]"
    )
    v_be6_b.push_san("Nf3")
    v_be6_n3 = v_be6_n2.add_main_variation(
        v_be6_b.parse_san("Nc6"),
        comment="Guarding the e-pawn naturally. [%cal Gb8c6,Gc6e5]"
    )
    v_be6_b.push_san("Nc6")
    v_be6_n4 = v_be6_n3.add_main_variation(
        v_be6_b.parse_san("O-O"),
        comment="Castling kingside secures the king. [%cal Gg1h1,Gf1e1]"
    )
    v_be6_b.push_san("O-O")
    v_be6_n5 = v_be6_n4.add_main_variation(
        v_be6_b.parse_san("Be7"),
        comment="Preparing castling for Black. [%cal Gf8e7]"
    )
    v_be6_b.push_san("Be7")
    v_be6_n5.add_main_variation(
        v_be6_b.parse_san("d4"),
        comment="Striking in the center while Black's king remains uncastled gives White the initiative. [%cal Gd2d4,Gd4e5][%csl Re5]"
    )

    # Move 5...: 5...Nb6!
    m5b_node = m5_node.add_main_variation(
        board.parse_san("Nb6"),
        comment=(
            "An energetic retreat! The knight avoids exchange, vacates the d-file, and crucially maintains Black's grip on the d4-square, "
            "preventing White from achieving a free central pawn push. [%cal Gd5b6,Gb6d4][%csl Rd4]"
        )
    )
    board.push_san("Nb6")

    # Move 6: 6.Nf3
    m6_node = m5b_node.add_main_variation(
        board.parse_san("Nf3"),
        comment=(
            "Developing the king's knight with tempo, creating an immediate threat against Black's undefended e5-pawn. [%cal Gg1f3,Gf3e5][%csl Re5]"
        )
    )
    board.push_san("Nf3")

    # Move 6...: 6...Nc6
    m6b_node = m6_node.add_main_variation(
        board.parse_san("Nc6"),
        comment=(
            "Natural and harmonious defense. Black develops the queen's knight to its most active central post, safeguarding e5 while controlling key central squares. [%cal Gb8c6,Gc6e5,Gc6d4]"
        )
    )
    board.push_san("Nc6")

    # Move 7: 7.O-O
    m7_node = m6b_node.add_main_variation(
        board.parse_san("O-O"),
        comment=(
            "Tucking the king safely away into the castled corner and activating the king's rook along the f-file. [%cal Gg1h1,Gf1e1]"
        )
    )
    board.push_san("O-O")

    # Move 7...: 7...Be7
    m7b_node = m7_node.add_main_variation(
        board.parse_san("Be7"),
        comment=(
            "A modest, flexible placement for the dark-squared bishop. "
            "From e7, the bishop covers key entry points, prevents unpleasant pins, and prepares kingside castling. [%cal Gf8e7,Ge7d6,Ge7g5]"
        )
    )
    board.push_san("Be7")

    # Move 8: 8.d3
    m8_node = m7b_node.add_main_variation(
        board.parse_san("d3"),
        comment=(
            "Carving a path for the dark-squared bishop while supporting the knight on c3 and restraining any central pawn leaps. [%cal Gd2d3,Gc1e3]"
        )
    )
    board.push_san("d3")

    # Move 8...: 8...O-O
    m8b_node = m8_node.add_main_variation(
        board.parse_san("O-O"),
        comment=(
            "Black completes kingside mobilization, securing the monarch and bringing the king's rook into active play. [%cal Gg8h1,Gf8e8]"
        )
    )
    board.push_san("O-O")

    # Move 9: 9.Be3
    m9_node = m8b_node.add_main_variation(
        board.parse_san("Be3"),
        comment=(
            "Developing the queen's bishop to oversee the queenside diagonal and preparing central counterplay. [%cal Gc1e3,Ge3d4]"
        )
    )
    board.push_san("Be3")

    # Move 9...: 9...Bg4!
    m9b_node = m9_node.add_main_variation(
        board.parse_san("Bg4"),
        comment=(
            "A strong restraining deployment. The bishop pins down White's kingside knight and prevents the anticipated central advance. [%cal Gc8g4,Gg4f3][%csl Rf3]"
        )
    )
    board.push_san("Bg4")

    # Sidelines after 9...Bg4:
    # Line A: 10.d4 Nc4 11.Nxe5 N6xe5 12.dxe5 Nxe3 13.fxe3
    v_d4_9_b = board.copy()
    v_d4_9 = m9b_node.add_variation(
        v_d4_9_b.parse_san("d4"),
        comment="Attempting to force an immediate central breakout allows Black to invade on the dark squares. [%cal Gd3d4,Gd4e5]"
    )
    v_d4_9_b.push_san("d4")
    v_d4_9_n2 = v_d4_9.add_main_variation(
        v_d4_9_b.parse_san("Nc4"),
        comment="The knight leaps into White's camp, targeting the undefended bishop on e3 and b2-pawn. [%cal Gb6c4,Gc4e3,Gc4b2][%csl Re3,Rb2]"
    )
    v_d4_9_b.push_san("Nc4")
    v_d4_9_n3 = v_d4_9_n2.add_main_variation(
        v_d4_9_b.parse_san("Nxe5"),
        comment="Capturing the e-pawn opens the center. [%cal Gf3e5]"
    )
    v_d4_9_b.push_san("Nxe5")
    v_d4_9_n4 = v_d4_9_n3.add_main_variation(
        v_d4_9_b.parse_san("N6xe5"),
        comment="Recapturing towards the center keeps the knight outpost intact. [%cal Gc6e5]"
    )
    v_d4_9_b.push_san("N6xe5")
    v_d4_9_n5 = v_d4_9_n4.add_main_variation(
        v_d4_9_b.parse_san("dxe5"),
        comment="White recaptures, but now concedes the bishop pair. [%cal Gd4e5]"
    )
    v_d4_9_b.push_san("dxe5")
    v_d4_9_n6 = v_d4_9_n5.add_main_variation(
        v_d4_9_b.parse_san("Nxe3"),
        comment="Eliminating the bishop permanently fractures White's pawn structure. [%cal Gc4e3]"
    )
    v_d4_9_b.push_san("Nxe3")
    v_d4_9_n6.add_main_variation(
        v_d4_9_b.parse_san("fxe3"),
        comment="White is saddled with three crippled, isolated pawns along the e-file. [%csl Re2,Re3,Re5]"
    )

    # Line B: 10.d4 Nc4 11.Qc1 Nxe3 12.Qxe3 exd4 13.Qe4 Bxf3 14.Bxf3 dxc3
    v_qc1_b = board.copy()
    v_qc1_b.push_san("d4")
    v_qc1_b.push_san("Nc4")
    v_qc1 = v_d4_9_n2.add_variation(
        v_qc1_b.parse_san("Qc1"),
        comment="Guarding the b-pawn with the queen fails tactically to a sequence of captures. [%cal Gd1c1,Gc1b2]"
    )
    v_qc1_b.push_san("Qc1")
    v_qc1_n2 = v_qc1.add_main_variation(
        v_qc1_b.parse_san("Nxe3"),
        comment="Removing the bishop forces the queen into an awkward recapture. [%cal Gc4e3]"
    )
    v_qc1_b.push_san("Nxe3")
    v_qc1_n3 = v_qc1_n2.add_main_variation(
        v_qc1_b.parse_san("Qxe3"),
        comment="Recapturing leaves the d4-pawn pinned and vulnerable. [%cal Gc1e3]"
    )
    v_qc1_b.push_san("Qxe3")
    v_qc1_n4 = v_qc1_n3.add_main_variation(
        v_qc1_b.parse_san("exd4"),
        comment="Striking at the pinned knight on c3. [%cal Ge5d4,Gd4c3]"
    )
    v_qc1_b.push_san("exd4")
    v_qc1_n5 = v_qc1_n4.add_main_variation(
        v_qc1_b.parse_san("Qe4"),
        comment="The queen counter-attacks the bishop on g4. [%cal Ge3e4,Ge4g4]"
    )
    v_qc1_b.push_san("Qe4")
    v_qc1_n6 = v_qc1_n5.add_main_variation(
        v_qc1_b.parse_san("Bxf3"),
        comment="Removing the defensive knight first. [%cal Gg4f3]"
    )
    v_qc1_b.push_san("Bxf3")
    v_qc1_n7 = v_qc1_n6.add_main_variation(
        v_qc1_b.parse_san("Bxf3"),
        comment="Recapturing with the bishop. [%cal Gg2f3]"
    )
    v_qc1_b.push_san("Bxf3")
    v_qc1_n7.add_main_variation(
        v_qc1_b.parse_san("dxc3"),
        comment="Winning a full piece for Black with an overwhelmingly won position. [%cal Gd4c3]"
    )

    # Line C: 10.Na4
    v_na4_b = board.copy()
    m9b_node.add_variation(
        v_na4_b.parse_san("Na4"),
        comment="White's soundest plan is to redirect the knight toward c5 to gain a queenside foothold. [%cal Gc3a4,Ga4c5][%csl Rc5]"
    )

    # Move 10: 10.h3
    m10_node = m9b_node.add_main_variation(
        board.parse_san("h3"),
        comment=(
            "Put to the question. Impelled by an instinct to dislodge the pin, but weakening the castled pawn shield. "
            "Every pawn move near the king creates permanent targets. [%cal Gh2h3,Gh3g4][%csl Rh3,Rg3]"
        )
    )
    board.push_san("h3")

    # Sideline after 10.h3: 10...Be6
    v_be6_10_b = board.copy()
    m10_node.add_variation(
        v_be6_10_b.parse_san("Be6"),
        comment="A retreat to e6 is less aggressive, allowing White to consolidate without kingside anxiety. [%cal Gg4e6]"
    )

    # Move 10...: 10...Bh5
    m10b_node = m10_node.add_main_variation(
        board.parse_san("Bh5"),
        comment=(
            "The bishop retreats along the diagonal, sustaining the pin and maintaining unrelenting psychological and tactical pressure on White's kingside. [%cal Gg4h5,Gh5f3]"
        )
    )
    board.push_san("Bh5")

    # Sideline before 11.Rc1: 11.Qb3 Qd7 12.Rad1
    v_qb3_b = board.copy()
    v_qb3 = m10b_node.add_variation(
        v_qb3_b.parse_san("Qb3"),
        comment="Seeking counterplay in the center with queen and rook coordination is a constructive alternative, as central action remains the best antidote to flank pressure. [%cal Gd1b3,Gb3d5]"
    )
    v_qb3_b.push_san("Qb3")
    v_qb3_n2 = v_qb3.add_main_variation(
        v_qb3_b.parse_san("Qd7"),
        comment="Black connects the rooks and maintains pressure along the c8-h3 diagonal. [%cal Gd8d7]"
    )
    v_qb3_b.push_san("Qd7")
    v_qb3_n3 = v_qb3_n2.add_main_variation(
        v_qb3_b.parse_san("Rad1"),
        comment="Coordinating rooks to prepare the central pawn advance d3-d4. [%cal Ga1d1,Gd1d4]"
    )
    v_qb3_b.push_san("Rad1")
    v_qb3_n4 = v_qb3_n3.add_main_variation(
        v_qb3_b.parse_san("Rad8"),
        comment="Black places a rook on the d-file to oppose the coming breakthrough. [%cal Ga8d8]"
    )
    v_qb3_b.push_san("Rad8")
    v_qb3_n4.add_main_variation(
        v_qb3_b.parse_san("d4"),
        comment="White achieves the central advance, opening the d-file with active play. [%cal Gd3d4,Gd4e5]"
    )

    # Move 11: 11.Rc1
    m11_node = m10b_node.add_main_variation(
        board.parse_san("Rc1"),
        comment=(
            "Mobilizing the rook along the open c-file to create queenside threats. [%cal Ga1c1,Gc1c7]"
        )
    )
    board.push_san("Rc1")

    # Move 11...: 11...Qd7
    m11b_node = m11_node.add_main_variation(
        board.parse_san("Qd7"),
        comment=(
            "A multi-purpose queen step: Black connects the rooks, clears the back rank, and trains the queen along the c8-h3 diagonal directly targeting the weakened h3-pawn. [%cal Gd8d7,Gd7h3][%csl Rh3]"
        )
    )
    board.push_san("Qd7")

    # Sideline before 12.Na4: 12.Kh2 f5
    v_kh2_b = board.copy()
    v_kh2 = m11b_node.add_variation(
        v_kh2_b.parse_san("Kh2"),
        comment="A purely defensive stance steps the king aside, but concedes the initiative completely. [%cal Gg1h2]"
    )
    v_kh2_b.push_san("Kh2")
    v_kh2.add_main_variation(
        v_kh2_b.parse_san("f5"),
        comment="Black launches an immediate kingside pawn storm, aiming to rip open the defenses around White's monarch. [%cal Gf7f5,Gf5f4][%csl Rf4]"
    )

    # Move 12: 12.Na4
    m12_node = m11b_node.add_main_variation(
        board.parse_san("Na4"),
        comment=(
            "Aiming for the outpost on c5 to generate queenside counter-threats, but abandoning the kingside at the critical hour. [%cal Gc3a4,Ga4c5][%csl Rc5]"
        )
    )
    board.push_san("Na4")

    # Move 12...: 12...Bxf3
    m12b_node = m12_node.add_main_variation(
        board.parse_san("Bxf3"),
        comment=(
            "The tactical detonation begins! Black forces White into a ruinous dilemma: recapture with the pawn and shatter the pawn skeleton, "
            "or recapture with the bishop and drop the h3-pawn immediately. [%cal Gh5f3,Gf3d1]"
        )
    )
    board.push_san("Bxf3")

    # Move 13: 13.Bxf3
    m13_node = m12b_node.add_main_variation(
        board.parse_san("Bxf3"),
        comment=(
            "White surrenders the h3-pawn, hoping that rapid queenside liquidation will yield sufficient material compensation. [%cal Gg2f3,Gf3c6]"
        )
    )
    board.push_san("Bxf3")

    # Move 13...: 13...Qxh3
    m13b_node = m13_node.add_main_variation(
        board.parse_san("Qxh3"),
        comment=(
            "Material reward! Black eliminates the pawn barrier shielding White's monarch, establishing a dominant queen post with crushing attacking potential. [%cal Gd7h3,Gh3h2][%csl Rh3,Rg3]"
        )
    )
    board.push_san("Qxh3")

    # Sideline before 14.Bxc6: 14.Bg2 Qh5
    v_bg2_b = board.copy()
    v_bg2 = m13b_node.add_variation(
        v_bg2_b.parse_san("Bg2"),
        comment="Banishing the queen with the bishop preserves defensive integrity, though Black retains a healthy pawn advantage and the initiative. [%cal Gf3g2,Gh3h5]"
    )
    v_bg2_b.push_san("Bg2")
    v_bg2.add_main_variation(
        v_bg2_b.parse_san("Qh5"),
        comment="The queen retreats safely while maintaining pressure on the kingside. [%cal Gh3h5]"
    )

    # Move 14: 14.Bxc6
    m14_node = m13b_node.add_main_variation(
        board.parse_san("Bxc6"),
        comment=(
            "Eliminating the defending knight and preparing to scoop up the c6-pawn. [%cal Gf3c6,Gc6b7]"
        )
    )
    board.push_san("Bxc6")

    # Move 14...: 14...bxc6
    m14b_node = m14_node.add_main_variation(
        board.parse_san("bxc6"),
        comment=(
            "Forced recapturing, but Black gladly eliminates White's powerful fianchettoed bishop while opening the b-file. [%cal Gb7c6,Gb8b2]"
        )
    )
    board.push_san("bxc6")

    # Move 15: 15.Rxc6
    m15_node = m14b_node.add_main_variation(
        board.parse_san("Rxc6"),
        comment=(
            "White restores material parity, but the king's pawn shelter has been completely stripped away while White's rooks are far from the defense. [%cal Gc1c6,Gc6e6]"
        )
    )
    board.push_san("Rxc6")

    # Move 15...: 15...Nd5!
    m15b_node = m15_node.add_main_variation(
        board.parse_san("Nd5"),
        comment=(
            "A magnificent central outpost! The knight dominates the board, threatening a decisive knight capture on e3 followed by queen checks that demolish White's king, "
            "or a rapid knight swing to f6 and g4 delivering checkmate on h2. [%cal Gb6d5,Gd5e3,Gd5f6][%csl Re3,Rf6,Rh2]"
        )
    )
    board.push_san("Nd5")

    # Sidelines after 15...Nd5:
    # Alt A: 16.Bc5 Bxc5 17.Rxc5 Nf6 18.e3 Ng4
    v_bc5_b = board.copy()
    v_bc5 = m15b_node.add_variation(
        v_bc5_b.parse_san("Bc5"),
        comment="Attempting to trade off the dark-squared bishops leaves White entirely defenseless against the knight leap to g4. [%cal Ge3c5,Gc5e7]"
    )
    v_bc5_b.push_san("Bc5")
    v_bc5_n2 = v_bc5.add_main_variation(
        v_bc5_b.parse_san("Bxc5"),
        comment="Black accepts the trade to clear lines for the kingside offensive. [%cal Ge7c5]"
    )
    v_bc5_b.push_san("Bxc5")
    v_bc5_n3 = v_bc5_n2.add_main_variation(
        v_bc5_b.parse_san("Rxc5"),
        comment="Recapturing with the rook. [%cal Gc6c5]"
    )
    v_bc5_b.push_san("Rxc5")
    v_bc5_n4 = v_bc5_n3.add_main_variation(
        v_bc5_b.parse_san("Nf6"),
        comment="The knight pivots toward g4 with unstoppable mating threats on h2. [%cal Gd5f6,Gf6g4][%csl Rg4,Rh2]"
    )
    v_bc5_b.push_san("Nf6")
    v_bc5_n5 = v_bc5_n4.add_main_variation(
        v_bc5_b.parse_san("e3"),
        comment="Attempting to make luft for the king fails to prevent the disaster. [%cal Ge2e3]"
    )
    v_bc5_b.push_san("e3")
    v_bc5_n5.add_main_variation(
        v_bc5_b.parse_san("Ng4"),
        comment="Decisive invasion threatening immediate checkmate on h2. [%cal Gf6g4,Gh3h2#][%csl Rh2]"
    )

    # Alt B: 16.Qd2 Nxe3 17.fxe3 Qxg3+ 18.Kh1 Qh3+ 19.Kg1 Qg4+ 20.Kf2 Qxa4
    v_qd2_b = board.copy()
    v_qd2 = m15b_node.add_variation(
        v_qd2_b.parse_san("Qd2"),
        comment="Centralizing the queen does not solve the tactical crisis on the kingside. [%cal Gd1d2]"
    )
    v_qd2_b.push_san("Qd2")
    v_qd2_n2 = v_qd2.add_main_variation(
        v_qd2_b.parse_san("Nxe3"),
        comment="Removing the bishop strips the g3-pawn of its primary defender. [%cal Gd5e3]"
    )
    v_qd2_b.push_san("Nxe3")
    v_qd2_n3 = v_qd2_n2.add_main_variation(
        v_qd2_b.parse_san("fxe3"),
        comment="Forced recapture opening the f-file. [%cal Gf2e3]"
    )
    v_qd2_b.push_san("fxe3")
    v_qd2_n4 = v_qd2_n3.add_main_variation(
        v_qd2_b.parse_san("Qxg3+"),
        comment="Queen check collects the pawn and leaves White's king defenseless. [%cal Gh3g3,Gg3g1]"
    )
    v_qd2_b.push_san("Qxg3+")
    v_qd2_n5 = v_qd2_n4.add_main_variation(
        v_qd2_b.parse_san("Kh1"),
        comment="The king retreats into the corner. [%cal Gg1h1]"
    )
    v_qd2_b.push_san("Kh1")
    v_qd2_n6 = v_qd2_n5.add_main_variation(
        v_qd2_b.parse_san("Qh3+"),
        comment="Repeating check to reposition the queen with maximum effect. [%cal Gg3h3]"
    )
    v_qd2_b.push_san("Qh3+")
    v_qd2_n7 = v_qd2_n6.add_main_variation(
        v_qd2_b.parse_san("Kg1"),
        comment="Forced king step. [%cal Gh1g1]"
    )
    v_qd2_b.push_san("Kg1")
    v_qd2_n8 = v_qd2_n7.add_main_variation(
        v_qd2_b.parse_san("Qg4+"),
        comment="Forking king and the hanging knight on a4. [%cal Gh3g4,Gg4a4][%csl Ra4]"
    )
    v_qd2_b.push_san("Qg4+")
    v_qd2_n9 = v_qd2_n8.add_main_variation(
        v_qd2_b.parse_san("Kf2"),
        comment="The king steps out into the crossfire. [%cal Gg1f2]"
    )
    v_qd2_b.push_san("Kf2")
    v_qd2_n9.add_main_variation(
        v_qd2_b.parse_san("Qxa4"),
        comment="Collecting the knight nets a decisive material advantage with ongoing attack. [%cal Gg4a4]"
    )

    # Move 16: 16.Re1
    m16_node = m15b_node.add_main_variation(
        board.parse_san("Re1"),
        comment=(
            "A desperate defensive measure. White must guard the e3-bishop and vacate f1 to defend against queen penetration on g3, "
            "but it ties the rook to passive survival. [%cal Gf1e1,Ge1e2]"
        )
    )
    board.push_san("Re1")

    # Sideline before 16...f5: 16...Nf6 17.f3
    v_nf6_b = board.copy()
    v_nf6 = m16_node.add_variation(
        v_nf6_b.parse_san("Nf6"),
        comment="An immediate knight leap is prematurely blocked, showing why the f-pawn advance must precede it. [%cal Gd5f6,Gf6g4]"
    )
    v_nf6_b.push_san("Nf6")
    v_nf6.add_main_variation(
        v_nf6_b.parse_san("f3"),
        comment="White erects a temporary barrier against the knight invasion. [%cal Gf2f3,Gf3g4]"
    )

    # Move 16...: 16...f5!
    m16b_node = m16_node.add_main_variation(
        board.parse_san("f5"),
        comment=(
            "The final battering ram! Black mobilizes the f-pawn to demolish White's last kingside barrier on g3, "
            "while opening the f-file for the rook to swing via f5 to h5. [%cal Gf7f5,Gf5f4,Gf8f5][%csl Rf4,Rf5,Rh5]"
        )
    )
    board.push_san("f5")

    # Alt B: 17.Nc3 Nf6 18.f3 Nh5 19.Bf2 Bh4 20.gxh4 Nf4
    v_nc3_b = board.copy()
    v_nc3 = m16b_node.add_variation(
        v_nc3_b.parse_san("Nc3"),
        comment="Attempting to challenge the knight allows Black to systematically strip every kingside guardian and force mate on g2. [%cal Ga4c3,Gc3d5]"
    )
    v_nc3_b.push_san("Nc3")
    v_nc3_n2 = v_nc3.add_main_variation(
        v_nc3_b.parse_san("Nf6"),
        comment="The knight pivots toward the weakened kingside squares. [%cal Gd5f6,Gf6g4]"
    )
    v_nc3_b.push_san("Nf6")
    v_nc3_n3 = v_nc3_n2.add_main_variation(
        v_nc3_b.parse_san("f3"),
        comment="White desperately guards g4. [%cal Gf2f3]"
    )
    v_nc3_b.push_san("f3")
    v_nc3_n4 = v_nc3_n3.add_main_variation(
        v_nc3_b.parse_san("Nh5"),
        comment="Concentrating fire on the vulnerable g3-pawn. [%cal Gf6h5,Gh5g3][%csl Rg3]"
    )
    v_nc3_b.push_san("Nh5")
    v_nc3_n5 = v_nc3_n4.add_main_variation(
        v_nc3_b.parse_san("Bf2"),
        comment="White adds a second defender to the g3-pawn. [%cal Ge3f2,Gf2g3]"
    )
    v_nc3_b.push_san("Bf2")
    v_nc3_n6 = v_nc3_n5.add_main_variation(
        v_nc3_b.parse_san("Bh4"),
        comment="Removing the defender of g3 by pinning and attacking it directly. [%cal Ge7h4,Gh4f2]"
    )
    v_nc3_b.push_san("Bh4")
    v_nc3_n7 = v_nc3_n6.add_main_variation(
        v_nc3_b.parse_san("gxh4"),
        comment="Accepting the piece opens the g-file completely. [%cal Gg3h4]"
    )
    v_nc3_b.push_san("gxh4")
    v_nc3_n7.add_main_variation(
        v_nc3_b.parse_san("Nf4"),
        comment="The knight leaps into f4, creating an unstoppable checkmate on g2. [%cal Gf4g2#][%csl Rg2]"
    )

    # Move 17: 17.Bc5
    m17_node = m16b_node.add_main_variation(
        board.parse_san("Bc5"),
        comment=(
            "Attempting to trade off Black's defending bishop and contest the central diagonals. [%cal Ge3c5,Gc5e7]"
        )
    )
    board.push_san("Bc5")

    # Move 17...: 17...f4!
    m17b_node = m17_node.add_main_variation(
        board.parse_san("f4"),
        comment=(
            "The thematic demolition! Black rips open the g-file and clears the path for the king's rook to participate directly in the mating assault. [%cal Gf5f4,Gf4g3][%csl Rg3]"
        )
    )
    board.push_san("f4")

    # Sidelines after 17...f4:
    # Alt A: 18.g4 f3 19.exf3 Nf4
    v_g4_b = board.copy()
    v_g4 = m17b_node.add_variation(
        v_g4_b.parse_san("g4"),
        comment="Pushing past to keep lines closed only accelerates the tactical collapse. [%cal Gg3g4]"
    )
    v_g4_b.push_san("g4")
    v_g4_n2 = v_g4.add_main_variation(
        v_g4_b.parse_san("f3"),
        comment="The wedge pawn threatens immediate mate on g2. [%cal Gf4f3,Gf3g2][%csl Rg2]"
    )
    v_g4_b.push_san("f3")
    v_g4_n3 = v_g4_n2.add_main_variation(
        v_g4_b.parse_san("exf3"),
        comment="Forced capture. [%cal Ge2f3]"
    )
    v_g4_b.push_san("exf3")
    v_g4_n3.add_main_variation(
        v_g4_b.parse_san("Nf4"),
        comment="The knight leaps into f4, renewing the unstoppable mating net on g2. [%cal Gf4g2#][%csl Rg2]"
    )

    # Alt B: 18.g4 Qxg4+ 19.Kh2 f3 20.Rg1 Qh4#
    v_qxg4_b = board.copy()
    v_qxg4_b.push_san("g4")
    v_qxg4 = v_g4.add_variation(
        v_qxg4_b.parse_san("Qxg4+"),
        comment="Capturing the pawn immediately leads to a direct hunting of the exposed king. [%cal Gh3g4,Gg4g1]"
    )
    v_qxg4_b.push_san("Qxg4+")
    v_qxg4_n2 = v_qxg4.add_main_variation(
        v_qxg4_b.parse_san("Kh2"),
        comment="The king retreats to h2. [%cal Gg1h2]"
    )
    v_qxg4_b.push_san("Kh2")
    v_qxg4_n3 = v_qxg4_n2.add_main_variation(
        v_qxg4_b.parse_san("f3"),
        comment="Advancing the pawn shuts down White's defense. [%cal Gf4f3]"
    )
    v_qxg4_b.push_san("f3")
    v_qxg4_n4 = v_qxg4_n3.add_main_variation(
        v_qxg4_b.parse_san("Rg1"),
        comment="Desperately challenging the queen along the g-file. [%cal Ge1g1,Gg1g4]"
    )
    v_qxg4_b.push_san("Rg1")
    v_qxg4_n4.add_main_variation(
        v_qxg4_b.parse_san("Qh4#"),
        comment="Checkmate! The queen drops back to deliver the final blow. [%cal Gg4h4#][%csl Rh4]"
    )

    # Move 18: 18.Bxe7
    m18_node = m17b_node.add_main_variation(
        board.parse_san("Bxe7"),
        comment=(
            "Desperately eliminating Black's bishop, hoping to reduce the besieging army. [%cal Gc5e7,Ge7d8]"
        )
    )
    board.push_san("Bxe7")

    # Move 18...: 18...fxg3!
    m18b_node = m18_node.add_main_variation(
        board.parse_san("fxg3"),
        comment=(
            "Decisive! Ignoring the recapture, Black crushes the defensive pawn shield with an immediate threat of checkmate on h2. [%cal Gf4g3,Gh3h2#][%csl Rh2]"
        )
    )
    board.push_san("fxg3")

    # Move 19: 19.fxg3
    m19_node = m18b_node.add_main_variation(
        board.parse_san("fxg3"),
        comment=(
            "The only legal move to avoid immediate checkmate. [%cal Gf2g3,Gg3h4]"
        )
    )
    board.push_san("fxg3")

    # Move 19...: 19...Ne3!
    m19b_node = m19_node.add_main_variation(
        board.parse_san("Ne3"),
        comment=(
            "The crowning coup de grâce! The centralized knight lands on e3, cutting off the queen's defense and creating an unstoppable threat of checkmate on g2. "
            "White is entirely without resource and immediately resigns. [%cal Ge3g2#,Ge3d1][%csl Rg2]"
        )
    )
    board.push_san("Ne3")

    # Sideline after 19...Ne3: 20.Bxf8 Rxf8 21.Rf1 Qxg3+ 22.Kh1 Qg2#
    v_res_b = board.copy()
    v_res = m19b_node.add_variation(
        v_res_b.parse_san("Bxf8"),
        comment="Surrendering the exchange is completely futile; checkmate on the light squares cannot be averted. [%cal Ge7f8,Gf8e3]"
    )
    v_res_b.push_san("Bxf8")
    v_res_n2 = v_res.add_main_variation(
        v_res_b.parse_san("Rxf8"),
        comment="Recapturing with the rook seals the mating net along the f-file. [%cal Ga8f8]"
    )
    v_res_b.push_san("Rxf8")
    v_res_n3 = v_res_n2.add_main_variation(
        v_res_b.parse_san("Rf1"),
        comment="A futile defensive try trying to control the first rank. [%cal Ge1f1]"
    )
    v_res_b.push_san("Rf1")
    v_res_n4 = v_res_n3.add_main_variation(
        v_res_b.parse_san("Qxg3+"),
        comment="The queen penetrates decisively. [%cal Gh3g3,Gg3h1]"
    )
    v_res_b.push_san("Qxg3+")
    v_res_n5 = v_res_n4.add_main_variation(
        v_res_b.parse_san("Kh1"),
        comment="Forced king retreat. [%cal Gg1h1]"
    )
    v_res_b.push_san("Kh1")
    v_res_n5.add_main_variation(
        v_res_b.parse_san("Qg2#"),
        comment="Checkmate! The queen and knight coordinate to deliver the final strike. [%cal Gg3g2#][%csl Rg2]"
    )

    return game


def main():
    os.makedirs(os.path.dirname(OUTPUT_PGN), exist_ok=True)
    os.makedirs(os.path.dirname(MODULES_PGN), exist_ok=True)

    game = build_game_12()

    # Write to primary output
    with open(OUTPUT_PGN, "w", encoding="utf-8") as f:
        exporter = chess.pgn.FileExporter(f)
        game.accept(exporter)
    print(f"Written PGN to {OUTPUT_PGN}")

    # Write to modules output
    with open(MODULES_PGN, "w", encoding="utf-8") as f:
        exporter = chess.pgn.FileExporter(f)
        game.accept(exporter)
    print(f"Written PGN to {MODULES_PGN}")


if __name__ == "__main__":
    main()
