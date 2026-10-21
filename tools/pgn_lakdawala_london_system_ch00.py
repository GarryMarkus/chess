"""
Chapter 00: Introduction & Blackburne Attack - Interactive PGN Generator
Repertoire: The London System (Play the London System)
Course ID: lakdawala_london_system

Generates:
1. Master Chapter Database:
   - PGN Database/lakdawala_london_system/Chapter00_Introduction_and_Blackburne_Attack.pgn
   - chapters/lakdawala_london_system/Chapter00_Introduction_and_Blackburne_Attack/Chapter00_Introduction_and_Blackburne_Attack.pgn
2. Three Modular Databases in PGN Database/lakdawala_london_system/modules/:
   - Chapter00_Repertoire_Tree.pgn (1 master opening repertoire tree)
   - Chapter00_Model_Games.pgn (1 illustrative master game with complete historical branch)
   - Chapter00_Exercises.pgn (28 exercises: 4 checkpoint exercises + 24 progressive Lichess drills)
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
    add_branched_variation,
    save_pgn_file,
    process_lichess_exercises,
    check_unparsed_moves_in_comments
)

def step(san, comment="", cal=None, csl=None, nags=None):
    return (san, comment, csl, cal, nags)


def build_ch00_repertoire_tree():
    """
    Master Opening Repertoire Tree for Chapter 00: Introduction & Blackburne Attack
    Starting from Move 1: 1.d4 d5 2.Bf4
    """
    headers = {
        "Event": "Introduction & Blackburne Attack - Master Repertoire Tree",
        "Site": "London",
        "Date": "2026.10.22",
        "Round": "0.01",
        "White": "Repertoire for White",
        "Black": "Repertoire for White",
        "Result": "*",
        "Annotator": "Chess Analysis",
        "Section": "Repertoire Tree",
        "Topic": "The London System Classical Architecture & Blackburne Attack"
    }

    root_comment = (
        "THE LONDON SYSTEM: CLASSICAL ARCHITECTURE & THE BLACKBURNE ATTACK\n\n"
        "REPERTOIRE PHILOSOPHY: THE GRANITE PYRAMID\n\n"
        "The London System is one of the soundest and most versatile methods of handling the White pieces. "
        "Essentially, White constructs a solid Slav-like pawn wall, developing the dark-squared bishop "
        "outside the pawn chain before locking the center. This preordained granite architecture stands ready against all comers.\n\n"
        "Far from being purely defensive, the London begins with quiet strategic pressure and often erupts into a lethal kingside mating assault. "
        "Rather than relying on fragile computer memorization, success in the London rests upon a deep conceptual understanding of pawn structures, "
        "key central knight outposts, and thematic attacking motifs pioneered by 19th-century masters like Joseph Henry Blackburne."
    )

    game = create_game(headers, comment=root_comment)
    b = game.board()

    # 1.Nf3
    m1, _ = add_san_move(game, b, "Nf3",
                         comment="White begins flexibly, developing the king's knight toward the center.",
                         csl=["Gf3"], cal=["Gg1f3"])

    # 1...d5
    m1_b, _ = add_san_move(m1, b, "d5",
                           comment="The orthodox classical response, establishing equal central territory.",
                           csl=["Gd5"])

    # 2.d4
    m2, _ = add_san_move(m1_b, b, "d4",
                         comment="White stakes a claim in the center, establishing the foundation of the London pyramid.",
                         csl=["Gd4"], cal=["Gd2d4"])

    # 2...Nf6
    m2_b, _ = add_san_move(m2, b, "Nf6",
                           comment="Natural piece development, controlling e4 and preparing kingside castling.",
                           csl=["Gf6"])

    # 3.Bf4
    m3, _ = add_san_move(m2_b, b, "Bf4",
                         comment="The hallmark of the London System. The bishop activates outside the pawn chain before e2-e3 is played.",
                         csl=["Gf4"], cal=["Gc1f4"], nags=[chess.pgn.NAG_GOOD_MOVE])

    # 3...e6
    m3_b, _ = add_san_move(m3, b, "e6",
                           comment="Black adopts a solid classical Queen's Gambit Declined formation, locking the light-squared bishop behind the pawn barrier.",
                           csl=["Ge6"])

    # 4.e3
    m4, _ = add_san_move(m3_b, b, "e3",
                         comment="White solidifies the d4-point and opens diagonals for the king's bishop and queen.",
                         csl=["Ge3", "Gd4"], cal=["Ge2e3"])

    # 4...Be7
    m4_b, _ = add_san_move(m4, b, "Be7",
                           comment="Quiet development preparing kingside safety.",
                           csl=["Ge7"])

    # 5.Bd3
    m5, _ = add_san_move(m4_b, b, "Bd3",
                         comment="The bishop aims along the critical b1-h7 attacking diagonal, eyeing the enemy kingside.",
                         csl=["Gd3"], cal=["Gf1d3", "Rd3h7"], nags=[chess.pgn.NAG_GOOD_MOVE])

    # 5...O-O
    m5_b, _ = add_san_move(m5, b, "O-O",
                           comment="Black castles into the target zone, giving White an invitation to mobilize attacking forces.",
                           csl=["Gg8"])

    # 6.Nbd2
    m6, _ = add_san_move(m5_b, b, "Nbd2",
                         comment="Flexible knight deployment, keeping the c-pawn free to bolster the center while eyeing e4 and c4.",
                         csl=["Gd2"], cal=["Gb1d2"])

    # 6...b6
    m6_b, _ = add_san_move(m6, b, "b6",
                           comment="Black prepares to develop the light-squared bishop via b7 or a6 to contest the diagonal.",
                           csl=["Gb6"])

    # 7.Ne5
    m7, _ = add_san_move(m6_b, b, "Ne5",
                         comment="The ideal London outpost! The knight anchors itself on e5, radiating power across the enemy position.",
                         csl=["Ge5"], cal=["Gf3e5", "Re5c6", "Re5g6"], nags=[chess.pgn.NAG_GOOD_MOVE])

    # 7...Bb7
    m7_b, _ = add_san_move(m7, b, "Bb7",
                           comment="Black places the bishop on the long diagonal, defending the central squares.",
                           csl=["Gb7"])

    # 8.Qf3!
    m8, _ = add_san_move(m7_b, b, "Qf3",
                         comment="The Blackburne Queen maneuver! White prepares to shift the queen to h3, creating severe tactical pressure on h7.",
                         csl=["Gf3"], cal=["Gd1f3", "Rf3h3", "Rh3h7"], nags=[chess.pgn.NAG_GOOD_MOVE])

    # 8...c5
    m8_b, _ = add_san_move(m8, b, "c5",
                           comment="Black challenges the central pawn barrier, seeking counterplay on the queenside.",
                           csl=["Gc5"])

    # 9.c3
    m9, _ = add_san_move(m8_b, b, "c3",
                         comment="Completing the granite pyramid. White secures an unshakeable central fortress.",
                         csl=["Gc3", "Gd4", "Ge3"])

    # 9...Nbd7
    m9_b, _ = add_san_move(m9, b, "Nbd7",
                           comment="Black develops the queen's knight to challenge White's e5 outpost.",
                           csl=["Gd7"])

    # 10.Qh3!
    m10, _ = add_san_move(m9_b, b, "Qh3",
                          comment="The queen lands on h3, fixing Black's kingside defenses and threatening destructive sacrifices.",
                          csl=["Gh3"], cal=["Gh3h7"], nags=[chess.pgn.NAG_GOOD_MOVE])

    # Sidelined variations:
    # 1...Nf6
    var_1_nf6 = [
        step("Nf6", comment="Flexible move order avoiding an immediate commitment in the center."),
        step("d4", comment="White stakes a claim in the center.", csl=["Gd4"]),
        step("e6", comment="Black prepares to contest the center with pawn breaks."),
        step("Bf4", comment="White continues with the standard London bishop development.", csl=["Gf4"])
    ]
    add_branched_variation(m1, m1.board(), var_1_nf6)

    # 3...c5
    var_3_c5 = [
        step("c5", comment="Black strikes immediately at White's d4-pawn.", csl=["Gc5"]),
        step("e3", comment="Solidifying d4 and opening diagonals for the king's bishop.", csl=["Ge3", "Gd4"]),
        step("Nc6", comment="Developing with pressure on d4.", csl=["Gc6"]),
        step("c3", comment="Maintaining the solid granite pyramid.", csl=["Gc3", "Gd4"])
    ]
    add_branched_variation(m3, m3.board(), var_3_c5)

    return game


def build_ch00_model_games():
    """
    Model Game 1: J.H. Blackburne vs M. Harmonist (Breslau 1889)
    Includes illustrative sub-game Tu Hoang Thong vs Pham Hoa (Hanoi 2009).
    """
    headers = {
        "Event": "Introduction & Blackburne Attack - Model Game 1",
        "Site": "Breslau GER",
        "Date": "1889.??.??",
        "Round": "0.02",
        "White": "J. Blackburne",
        "Black": "M. Harmonist",
        "Result": "1-0",
        "Annotator": "Chess Analysis",
        "Section": "Model Games",
        "Topic": "The Prototype Blackburne Attack & Destructive Kingside Sacrifices"
    }

    root_comment = (
        "MODEL GAME 1: J. BLACKBURNE vs M. HARMONIST (Breslau 1889)\n\n"
        "HISTORICAL FOUNDATION: THE ORIGINAL BLACKBURNE ATTACK\n\n"
        "Joseph Henry Blackburne was one of the foremost attacking geniuses of the 19th century. "
        "Here he crafts the quintessential attacking blueprint for the London System. "
        "White establishes the central pyramid, anchors a knight on the dominant central outpost, "
        "swings the queen along the attacking kingside files, and detonates Black's defensive barrier "
        "with a thematic piece sacrifice followed by a majestic queen sacrifice on move 42."
    )

    game = create_game(headers, comment=root_comment)
    b = game.board()

    moves = [
        ("Nf3", "White begins flexibly, developing the knight to its natural post.", ["Nf3"], []),
        ("d5", "Black establishes a central pawn foothold.", [], []),
        ("d4", "Transitioning into the London System pawn structure.", ["d4"], []),
        ("Nf6", "Developing symmetrically.", [], []),
        ("Bf4", "The signature London bishop development outside the pawn structure.", ["Bf4"], []),
        ("e6", "Solidifying d5 while locking the light-squared bishop.", [], []),
        ("e3", "Reinforcing d4 and opening lines for the king's bishop.", ["e3"], []),
        ("Be7", "Black develops conservatively.", [], []),
        ("Bd3", "Active post eyeing the enemy kingside along the b1-h7 diagonal.", ["Bd3"], []),
        ("O-O", "Black commits the king to the kingside castle.", [], []),
        ("Nbd2", "Flexible knight mobilization, keeping the c-pawn mobile.", ["Nbd2"], []),
        ("b6", "Preparing to develop the queen's bishop on the long diagonal.", [], []),
        ("Ne5", "Anchoring a knight on the premier e5 outpost.", ["Ne5"], []),
        ("Bb7", "Developing the bishop to contest the diagonal.", [], []),
        ("Qf3", "The Blackburne Queen maneuver! White prepares to switch to the h-file.", ["Qf3"], [chess.pgn.NAG_GOOD_MOVE]),
        ("c5", "Challenging the white pawn center.", [], []),
        ("c3", "Cementing the solid granite pawn pyramid.", ["c3"], []),
        ("Nbd7", "Developing the queen's knight to challenge e5.", [], []),
        ("Qh3", "The queen arrives on h3, fixing Black's defense and targeting h7.", ["Qh3"], [chess.pgn.NAG_GOOD_MOVE]),
        ("Re8", "Black attempts to vacate f8 for defensive pieces.", [], []),
    ]

    current_node = game
    for san, comm, cal, nags in moves:
        current_node, _ = add_san_move(current_node, b, san, comment=comm, cal=cal, nags=nags)

    # Attach sub-variation under move 10...Re8: Tu Hoang Thong vs Pham Hoa (Hanoi 2009)
    tu_hoang_thong_var = [
        step("c4", comment="Black attempts to chase the bishop with queenside tempo.", csl=["Gc4"]),
        step("Bc2", comment="The bishop retreats along the diagonal while maintaining pressure on h7.", csl=["Gc2"]),
        step("b5", comment="Black tries to generate queenside counterplay.", csl=["Gb5"]),
        step("O-O", comment="White safely castles before unleashing the attack.", csl=["Gg1"]),
        step("Re8", comment="Preparing defensive prophylaxis.", csl=["Ge8"]),
        step("Ndf3", comment="Bringing the second knight into the attack.", csl=["Gf3"]),
        step("Nxe5", comment="Black exchanges one of the dangerous knights.", csl=["Ge5"]),
        step("Nxe5", comment="Recapturing with the second knight, preserving the dominant outpost.", csl=["Ge5"]),
        step("h6", comment="Weakening the kingside dark squares to prevent knight intrusions.", csl=["Rh6"]),
        step("f3", comment="Blunting Black's counterplay and preparing central breaks.", csl=["Gf3"]),
        step("Bf8", comment="Defending the back rank.", csl=["Gf8"]),
        step("Rae1", comment="Mobilizing the heavy pieces into the assault.", csl=["Ge1"]),
        step("a5", comment="Flank pawn thrust.", csl=["Ga5"]),
        step("g4!", comment="The pawn avalanche begins, breaking open the king's shelter.", csl=["Gg4"], nags=[chess.pgn.NAG_GOOD_MOVE]),
        step("g5", comment="Black tries in vain to block the advance.", csl=["Rg5"]),
        step("Bg3", comment="Calm retreat keeping the bishop active.", csl=["Gg3"]),
        step("Bg7", comment="Fianchetto defense.", csl=["Gg7"]),
        step("f4", comment="Pawn lever shattering the dark-square barrier.", csl=["Gf4"]),
        step("Bc8", comment="Passive retreat.", csl=["Gc8"]),
        step("fxg5", comment="Opening the f-file.", csl=["Gg5"]),
        step("hxg5", comment="Recapturing.", csl=["Gg5"]),
        step("Rxf6!", comment="Destructive rook sacrifice eliminating the chief defender.", csl=["Rf6"], nags=[chess.pgn.NAG_BRILLIANT_MOVE]),
        step("Qxf6", comment="Forced recapture.", csl=["Gf6"]),
        step("Qh7+", comment="The queen penetrates decisively.", csl=["Gh7"]),
        step("Kf8", comment="Only move.", csl=["Kf8"]),
        step("Rf1", comment="Decisive pin on the f-file. White wins material and the game (Tu Hoang Thong vs Pham Hoa, Hanoi 2009).", csl=["Rf1"], nags=[chess.pgn.NAG_GOOD_MOVE])
    ]
    # Add variation branching off 10...Re8 (node at 10.Qh3)
    add_branched_variation(current_node.parent, current_node.parent.board(), tu_hoang_thong_var)

    # Continue Blackburne mainline:
    # 11.Ndf3!
    m11, _ = add_san_move(current_node, b, "Ndf3",
                          comment="White mobilizes the second knight, threatening destructive leaps into f7 and g5.",
                          csl=["Gf3"], cal=["Gf3g5", "Gf3e5"], nags=[chess.pgn.NAG_GOOD_MOVE])

    # Sideline 11...h6
    var_11_h6 = [
        step("h6", comment="Defending against the knight leap, but creating a fatal target.", csl=["Rh6"]),
        step("g4!", comment="White launches the kingside pawn storm, threatening g4-g5 with a crushing attack.", csl=["Gg4"], nags=[chess.pgn.NAG_GOOD_MOVE])
    ]
    add_branched_variation(m11, m11.board(), var_11_h6)

    # 11...Ne4
    m11_b, _ = add_san_move(m11, b, "Ne4",
                            comment="Black seeks relief by anchoring a knight in the center.",
                            csl=["Ge4"])

    # 12.Nxd7 Qxd7
    m12, _ = add_san_move(m11_b, b, "Nxd7", comment="Eliminating a potential defender.", csl=["Gd7"])
    m12_b, _ = add_san_move(m12, b, "Qxd7", comment="Recapturing with the queen.", csl=["Gd7"])

    # 13.Ne5 Qd8
    m13, _ = add_san_move(m12_b, b, "Ne5", comment="The knight re-occupies the dominant central outpost with tempo.", csl=["Ge5"])
    m13_b, _ = add_san_move(m13, b, "Qd8", comment="The queen is forced to retreat.", csl=["Gd8"])

    # 14.f3 Nf6
    m14, _ = add_san_move(m13_b, b, "f3", comment="Kicking the black knight away from its central perch.", csl=["Gf3"])
    m14_b, _ = add_san_move(m14, b, "Nf6", comment="The knight retreats to f6.", csl=["Gf6"])

    # 15.Ng4!
    m15, _ = add_san_move(m14_b, b, "Ng4",
                          comment="Re-routing the knight toward h6 and f6 to exert unbearable pressure on Black's castled position.",
                          csl=["Gg4"], cal=["Gg4h6"], nags=[chess.pgn.NAG_GOOD_MOVE])

    # Sideline 15...h6
    var_15_h6 = [
        step("h6", comment="Attempting to challenge the knight.", csl=["Rh6"]),
        step("Bxh6!", comment="Shattering the defensive barrier.", csl=["Gh6"], nags=[chess.pgn.NAG_GOOD_MOVE]),
        step("gxh6", comment="Recapturing.", csl=["Gh6"]),
        step("Qxh6", comment="The white queen invades decisively with an unstoppable mating attack.", csl=["Gh6"])
    ]
    add_branched_variation(m15, m15.board(), var_15_h6)

    # 15...g6
    m15_b, _ = add_san_move(m15, b, "g6",
                            comment="Weakening the dark squares in an effort to hold the kingside.",
                            csl=["Rg6"])

    # 16.Bb5!
    m16, _ = add_san_move(m15_b, b, "Bb5",
                          comment="Pinning and attacking the rook on e8.",
                          csl=["Gb5"], cal=["Gb5e8"], nags=[chess.pgn.NAG_GOOD_MOVE])

    # Sideline 16...Rf8
    var_16_rf8 = [
        step("Rf8", comment="Passive rook retreat.", csl=["Gf8"]),
        step("Bh6", comment="White picks off the exchange with a decisive positional advantage.", csl=["Gh6"], cal=["Gh6f8"])
    ]
    add_branched_variation(m16, m16.board(), var_16_rf8)

    # 16...Nd7
    m16_b, _ = add_san_move(m16, b, "Nd7", comment="Interposing the knight.", csl=["Gd7"])

    # 17.Nh6+ Kg7
    m17, _ = add_san_move(m16_b, b, "Nh6+", comment="The knight check drives the black king into the firing line.", csl=["Gh6"])
    m17_b, _ = add_san_move(m17, b, "Kg7", comment="King moves to g7.", csl=["Gg7"])

    # 18.Nxf7!
    m18, _ = add_san_move(m17_b, b, "Nxf7",
                          comment="A stunning tactical sacrifice, blowing open Black's defensive shell completely!",
                          csl=["Gf7"], cal=["Gh6f7"], nags=[chess.pgn.NAG_BRILLIANT_MOVE])

    # Sideline 18...Kxf7 refutation
    var_18_kxf7 = [
        step("Kxf7", comment="Accepting the sacrifice leads to a forced mate.", csl=["Gf7"]),
        step("Qxh7+", comment="The queen delivers check, driving the king into the open.", csl=["Gh7"]),
        step("Kf6", comment="King forced forward.", csl=["Gf6"]),
        step("Bg5+", comment="Decisive deflection check.", csl=["Gg5"]),
        step("Kxg5", comment="King captures the bishop.", csl=["Gg5"]),
        step("Qxg6+", comment="Relentless queen checks.", csl=["Gg6"]),
        step("Kh4", comment="Only flight square.", csl=["Gh4"]),
        step("Qh6#", comment="Checkmate! The king is completely trapped on the edge of the board.", csl=["Gh6"], nags=[chess.pgn.NAG_GOOD_MOVE])
    ]
    add_branched_variation(m18, m18.board(), var_18_kxf7)

    # 18...Bh4+ 19.Bg3 Kxf7 20.Bxh4 Qc8 21.Bg3 Kg8 22.O-O a6 23.Bd3
    m18_b, _ = add_san_move(m18, b, "Bh4+", comment="Desperation check to trade bishops.", csl=["Gh4"])
    m19, _ = add_san_move(m18_b, b, "Bg3", comment="Interposing the bishop.", csl=["Gg3"])
    m19_b, _ = add_san_move(m19, b, "Kxf7", comment="Black captures the knight.", csl=["Gf7"])
    m20, _ = add_san_move(m19_b, b, "Bxh4", comment="White recaptures, leaving Black's king critically vulnerable.", csl=["Gh4"])
    m20_b, _ = add_san_move(m20, b, "Qc8", comment="Defending the queen.", csl=["Gc8"])
    m21, _ = add_san_move(m20_b, b, "Bg3", comment="The bishop drops back safely.", csl=["Gg3"])
    m21_b, _ = add_san_move(m21, b, "Kg8", comment="King retreats.", csl=["Gg8"])
    m22, _ = add_san_move(m21_b, b, "O-O", comment="White safely castles.", csl=["Gg1"])
    m22_b, _ = add_san_move(m22, b, "a6", comment="Attacking the bishop.", csl=["Ga6"])
    m23, _ = add_san_move(m22_b, b, "Bd3", comment="Bishop retreats along the active diagonal.", csl=["Gd3"])

    # Sideline 23.Bxd7!
    var_23_bxd7 = [
        step("Bxd7", comment="Simplifying cleanly.", csl=["Gd7"]),
        step("Qxd7", comment="Recapturing.", csl=["Gd7"]),
        step("Be5", comment="Dominating the long diagonal with an overwhelming initiative.", csl=["Ge5"])
    ]
    add_branched_variation(m22_b, m22_b.board(), var_23_bxd7)

    # Moves 23...e5 to 41...b5
    main_rest = [
        ("e5", "Black attempts a central break.", ["Ge5"]),
        ("Rae1", "Bringing the rook into the center.", ["Ge1"]),
        ("Qc6", "Queen coordinates along the rank.", ["Gc6"]),
        ("e4", "White strikes in the center.", ["Ge4"]),
        ("cxd4", "Pawn trade.", ["Gd4"]),
        ("exd5", "Recapturing with attack.", ["Gd5"]),
        ("Qc8", "Queen retreats.", ["Gc8"]),
        ("cxd4", "White maintains control of the open d-file.", ["Gd4"]),
        ("Bxd5", "Bishop captures.", ["Gd5"]),
        ("dxe5", "Opening the center completely.", ["Ge5"]),
        ("Qc5+", "Spite check.", ["Gc5"]),
        ("Bf2", "Blocking with tempo.", ["Gf2"]),
        ("Qe7", "Queen repositioning.", ["Ge7"]),
        ("f4", "Advancing the kingside majority.", ["Gf4"]),
        ("Bxa2", "Black snatches a meaningless wing pawn.", ["Ga2"]),
        ("Bh4", "Repositioning the bishop with threats on e7.", ["Gh4"]),
        ("Qg7", "Queen forced to defend.", ["Gg7"]),
        ("Bc2", "Preparing to set up batteries on the long diagonal.", ["Gc2"]),
        ("Rac8", "Mobilizing the queen's rook.", ["Gc8"]),
        ("Bb3+", "Skewering the black pieces with check.", ["Gb3"]),
        ("Bxb3", "Exchanging bishops.", ["Gb3"]),
        ("Qxb3+", "Recapturing with queen check.", ["Gb3"]),
        ("Kh8", "King steps aside.", ["Gh8"]),
        ("Rd1", "Seizing the open d-file.", ["Gd1"]),
        ("h6", "Weakening move.", ["Gh6"]),
        ("Qh3", "The queen returns to the killer outpost on h3.", ["Gh3"]),
        ("Rc7", "Doubling defense.", ["Gc7"]),
        ("Rd6", "Infiltrating deeply into the black camp.", ["Gd6"]),
        ("Kh7", "King moves into defense.", ["Gh7"]),
        ("Rfd1", "Doubling rooks on the d-file.", ["Gd1"]),
        ("Nf8", "Knight defense.", ["Gf8"]),
        ("Bf6", "Dominating dark-squared outpost pinning the queen.", ["Gf6"]),
        ("Qf7", "Queen steps aside.", ["Gf7"]),
        ("R6d3", "Setting up heavy piece batteries along the third rank.", ["Gd3"]),
        ("Qe6", "Queen attempts counter-threats.", ["Ge6"]),
        ("g4", "The final pawn thrust creating decisive mating nets.", ["Gg4"]),
        ("b5", "Desperation flank move.", ["Gb5"])
    ]

    curr = m23
    for san, comm, csl in main_rest:
        curr, _ = add_san_move(curr, b, san, comment=comm, csl=csl)

    # 42.Qxh6+!
    m42, _ = add_san_move(curr, b, "Qxh6+",
                          comment="The crowning tactical blow! White sacrifices the queen to force immediate checkmate next move.",
                          csl=["Gh6"], cal=["Gh3h6"], nags=[chess.pgn.NAG_BRILLIANT_MOVE])

    # Sibling resignation refutation line: 42...Kxh6 43.Rh3#
    var_42_resignation = [
        step("Kxh6", comment="Forced capture of the queen.", csl=["Gh6"]),
        step("Rh3#", comment="Checkmate! The white rook delivers the final blow along the open h-file.", csl=["Rh3"], cal=["Gd3h3"], nags=[chess.pgn.NAG_GOOD_MOVE])
    ]
    add_branched_variation(m42, m42.board(), var_42_resignation)

    return game


def build_ch00_book_exercises():
    """
    4 In-book Checkpoint Exercises based on Model Game 1.
    """
    exercises = []

    # Ex 0-1: Move 10 White to play (10.Qh3!)
    b1 = chess.Board()
    for m in '1.Nf3 d5 2.d4 Nf6 3.Bf4 e6 4.e3 Be7 5.Bd3 O-O 6.Nbd2 b6 7.Ne5 Bb7 8.Qf3 c5 9.c3 Nbd7'.split():
        if '.' in m: m = m.split('.')[-1]
        b1.push_san(m)
    fen1 = b1.fen()
    h1 = {
        "Event": "Introduction & Blackburne Attack - Exercise 01",
        "Site": "Breslau GER",
        "Date": "1889.??.??",
        "Round": "0.03",
        "White": "White to move",
        "Black": "Exercise 01",
        "Result": "*",
        "FEN": fen1,
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Exercises",
        "Topic": "The Blackburne Queen Battery"
    }
    comm1 = (
        "CHECKPOINT EXERCISE 0-1\n"
        "Position given as a starting diagram.\n\n"
        "White to move and launch the kingside attack.\n\n"
        "Task: Find White's key queen maneuver that fixes Black's defense on h7."
    )
    g1 = create_game(h1, fen=fen1, comment=comm1, cal=["Gf3h3"], csl=["Gh3", "Rh7"])
    n1, _ = add_san_move(g1, g1.board(), "Qh3",
                         comment="The queen transfer establishes the famous Blackburne battery, tying Black's pieces down to the defense of the vulnerable h-pawn.",
                         csl=["Gh3"], cal=["Gh3h7"], nags=[chess.pgn.NAG_GOOD_MOVE])
    exercises.append(g1)

    # Ex 0-2: Move 11 White to play (11.Ndf3!)
    b2 = b1.copy()
    b2.push_san("Qh3")
    b2.push_san("Re8")
    fen2 = b2.fen()
    h2 = {
        "Event": "Introduction & Blackburne Attack - Exercise 02",
        "Site": "Breslau GER",
        "Date": "1889.??.??",
        "Round": "0.04",
        "White": "White to move",
        "Black": "Exercise 02",
        "Result": "*",
        "FEN": fen2,
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Exercises",
        "Topic": "Knight Mobilization for the Assault"
    }
    comm2 = (
        "CHECKPOINT EXERCISE 0-2\n"
        "Position given as a starting diagram.\n\n"
        "White to move and intensify the pressure.\n\n"
        "Task: Mobilize White's remaining knight to prepare destructive leaps into f7 and g5."
    )
    g2 = create_game(h2, fen=fen2, comment=comm2, cal=["Gd2f3"], csl=["Gf3"])
    n2, _ = add_san_move(g2, g2.board(), "Ndf3",
                         comment="White activates the remaining knight, threatening destructive leaps toward the enemy king.",
                         csl=["Gf3"], cal=["Gf3g5", "Gf3e5"], nags=[chess.pgn.NAG_GOOD_MOVE])
    exercises.append(g2)

    # Ex 0-3: Move 18 White to play (18.Nxf7!)
    b3 = chess.Board()
    moves_to_18 = ('1.Nf3 d5 2.d4 Nf6 3.Bf4 e6 4.e3 Be7 5.Bd3 O-O 6.Nbd2 b6 7.Ne5 Bb7 8.Qf3 c5 9.c3 Nbd7 '
                   '10.Qh3 Re8 11.Ndf3 Ne4 12.Nxd7 Qxd7 13.Ne5 Qd8 14.f3 Nf6 15.Ng4 g6 16.Bb5 Nd7 '
                   '17.Nh6+ Kg7').split()
    for m in moves_to_18:
        if '.' in m: m = m.split('.')[-1]
        b3.push_san(m)
    fen3 = b3.fen()
    h3 = {
        "Event": "Introduction & Blackburne Attack - Exercise 03",
        "Site": "Breslau GER",
        "Date": "1889.??.??",
        "Round": "0.05",
        "White": "White to move",
        "Black": "Exercise 03",
        "Result": "*",
        "FEN": fen3,
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Exercises",
        "Topic": "Tactical Destruction on f7"
    }
    comm3 = (
        "CHECKPOINT EXERCISE 0-3\n"
        "Position given as a starting diagram.\n\n"
        "White to move and shatter Black's kingside shelter.\n\n"
        "Task: Calculate the crushing tactical breakthrough on f7."
    )
    g3 = create_game(h3, fen=fen3, comment=comm3, cal=["Gh6f7"], csl=["Rf7"])
    n3, _ = add_san_move(g3, g3.board(), "Nxf7",
                         comment="The knight sacrifice shatters Black's king barrier, winning decisively as accepting leads to a forced mating net.",
                         csl=["Gf7"], cal=["Gh6f7"], nags=[chess.pgn.NAG_BRILLIANT_MOVE])
    exercises.append(g3)

    # Ex 0-4: Move 42 White to play (42.Qxh6+!)
    b4 = chess.Board()
    moves_to_42 = ('1.Nf3 d5 2.d4 Nf6 3.Bf4 e6 4.e3 Be7 5.Bd3 O-O 6.Nbd2 b6 7.Ne5 Bb7 8.Qf3 c5 9.c3 Nbd7 '
                   '10.Qh3 Re8 11.Ndf3 Ne4 12.Nxd7 Qxd7 13.Ne5 Qd8 14.f3 Nf6 15.Ng4 g6 16.Bb5 Nd7 '
                   '17.Nh6+ Kg7 18.Nxf7 Bh4+ 19.Bg3 Kxf7 20.Bxh4 Qc8 21.Bg3 Kg8 22.O-O a6 23.Bd3 e5 '
                   '24.Rae1 Qc6 25.e4 cxd4 26.exd5 Qc8 27.cxd4 Bxd5 28.dxe5 Qc5+ 29.Bf2 Qe7 30.f4 Bxa2 '
                   '31.Bh4 Qg7 32.Bc2 Rac8 33.Bb3+ Bxb3 34.Qxb3+ Kh8 35.Rd1 h6 36.Qh3 Rc7 37.Rd6 Kh7 '
                   '38.Rfd1 Nf8 39.Bf6 Qf7 40.R6d3 Qe6 41.g4 b5').split()
    for m in moves_to_42:
        if '.' in m: m = m.split('.')[-1]
        b4.push_san(m)
    fen4 = b4.fen()
    h4 = {
        "Event": "Introduction & Blackburne Attack - Exercise 04",
        "Site": "Breslau GER",
        "Date": "1889.??.??",
        "Round": "0.06",
        "White": "White to move",
        "Black": "Exercise 04",
        "Result": "*",
        "FEN": fen4,
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Exercises",
        "Topic": "The Decisive Queen Deflection Sacrifice"
    }
    comm4 = (
        "CHECKPOINT EXERCISE 0-4\n"
        "Position given as a starting diagram.\n\n"
        "White to move and finish the game.\n\n"
        "Task: Deliver the decisive queen sacrifice forcing immediate checkmate."
    )
    g4 = create_game(h4, fen=fen4, comment=comm4, cal=["Gh3h6"], csl=["Rh6"])
    n4, _ = add_san_move(g4, g4.board(), "Qxh6+",
                         comment="The queen sacrifice forces immediate resignation, since capturing the queen allows checkmate next move by the rook.",
                         csl=["Gh6"], cal=["Gh3h6"], nags=[chess.pgn.NAG_BRILLIANT_MOVE])
    exercises.append(g4)

    return exercises


def main():
    print("=== Generating Chapter 00: Play the London System ===")
    rep_tree = build_ch00_repertoire_tree()
    model_game = build_ch00_model_games()
    book_exercises = build_ch00_book_exercises()

    lic_json = "chapters/lakdawala_london_system/Chapter00_Introduction_and_Blackburne_Attack/lichess_exercises.json"
    lic_exercises = process_lichess_exercises(lic_json, "0", "Introduction & Blackburne Attack")

    all_exercises = book_exercises + lic_exercises
    all_games = [rep_tree, model_game] + all_exercises

    print(f"Total games assembled: {len(all_games)} (1 Tree, 1 Model Game, {len(all_exercises)} Exercises)")

    # Target file paths
    ch_dir = "chapters/lakdawala_london_system/Chapter00_Introduction_and_Blackburne_Attack"
    pgn_db_dir = "PGN Database/lakdawala_london_system"
    mod_dir = os.path.join(pgn_db_dir, "modules")
    os.makedirs(ch_dir, exist_ok=True)
    os.makedirs(mod_dir, exist_ok=True)

    master_ch_pgn = os.path.join(ch_dir, "Chapter00_Introduction_and_Blackburne_Attack.pgn")
    db_ch_pgn = os.path.join(pgn_db_dir, "Chapter00_Introduction_and_Blackburne_Attack.pgn")
    mod_tree_pgn = os.path.join(mod_dir, "Chapter00_Repertoire_Tree.pgn")
    mod_games_pgn = os.path.join(mod_dir, "Chapter00_Model_Games.pgn")
    mod_ex_pgn = os.path.join(mod_dir, "Chapter00_Exercises.pgn")

    # Save files
    save_pgn_file(all_games, master_ch_pgn)
    save_pgn_file(all_games, db_ch_pgn)
    save_pgn_file([rep_tree], mod_tree_pgn)
    save_pgn_file([model_game], mod_games_pgn)
    save_pgn_file(all_exercises, mod_ex_pgn)

    print("All PGN files for London Chapter 00 successfully generated and saved.")

if __name__ == "__main__":
    main()
