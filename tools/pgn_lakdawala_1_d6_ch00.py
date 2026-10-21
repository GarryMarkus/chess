"""
Chapter 00: Introduction & Format - Interactive PGN Generator
Repertoire: Universal 1...d6 Repertoire for Black (1 d6 Move by Move)
Course ID: lakdawala_1_d6

Generates:
1. Master Chapter Database:
   - PGN Database/lakdawala_1_d6/Chapter00_Introduction_and_Format.pgn
   - chapters/lakdawala_1_d6/Chapter00_Introduction_and_Format/Chapter00_Introduction_and_Format.pgn
2. Three Modular Databases in PGN Database/lakdawala_1_d6/modules/:
   - Chapter00_Repertoire_Tree.pgn (1 master opening repertoire tree)
   - Chapter00_Model_Games.pgn (1 illustrative master game with full variation tree)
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
    Master Opening Repertoire Tree for Chapter 00: Introduction & Format
    Starting from Move 1: 1.e4 d6
    """
    headers = {
        "Event": "Introduction & Format - Master Repertoire Tree",
        "Site": "San Diego",
        "Date": "2026.10.22",
        "Round": "0.01",
        "White": "Repertoire for Black",
        "Black": "Repertoire for Black",
        "Result": "*",
        "Annotator": "Chess Analysis",
        "Section": "Repertoire Tree",
        "Topic": "The Universal Opening System & Move by Move Pedagogical Philosophy"
    }

    root_comment = (
        "THE UNIVERSAL OPENING SYSTEM & MOVE BY MOVE PEDAGOGY\n\n"
        "REPERTOIRE CONCEPT: A CHAMELEON-LIKE WEAPON AGAINST ALL OPENINGS\n\n"
        "This repertoire is a universal system designed to contest virtually any opening setup from White. "
        "Historically pioneered by Josef Pribyl and Robert Wade, it provides Black with an immediate theoretical and "
        "practical advantage. Opponents expecting a passive Pirc Defence are caught off balance when Black constructs "
        "an unorthodox setup, uncoiling the light-squared bishop outside the pawn chain before transitioning into a "
        "favorable French or Caro-Kann pawn formation.\n\n"
        "The instructional format emphasizes active engagement, rigorous candidate calculation, and deep strategic planning."
    )

    game = create_game(headers, comment=root_comment)
    b = game.board()

    # Move 1: 1.e4
    m1, _ = add_san_move(game, b, "e4",
                         comment="White claims central space with the king's pawn.",
                         csl=["Ge4"], cal=["Ge2e4"])

    # 1...d6
    m1_b, _ = add_san_move(m1, b, "d6",
                           comment="The foundation of our universal repertoire. Black controls e5 and c5 while maintaining maximum strategic flexibility.",
                           csl=["Gd6"], cal=["Gd7d6"])

    # 2.d4
    m2, _ = add_san_move(m1_b, b, "d4",
                         comment="White establishes the classical dual pawn center.",
                         csl=["Gd4"], cal=["Gd2d4"])

    # 2...Nf6
    m2_b, _ = add_san_move(m2, b, "Nf6",
                           comment="Developing with a direct attack against the unprotected e4-pawn, compelling White to react.",
                           csl=["Gf6"], cal=["Gg8f6", "Rf6e4"])

    # 3.Nc3
    m3, _ = add_san_move(m2_b, b, "Nc3",
                         comment="White naturally defends e4 with the knight.",
                         csl=["Gc3"], cal=["Gb1c3"])

    # 3...c6
    m3_b, _ = add_san_move(m3, b, "c6",
                           comment="The hallmark of the Pribyl/Rat system. Black blunts White's knight jumps while preparing queen sorties and pawn breaks.",
                           csl=["Gc6"], cal=["Gc7c6"], nags=[chess.pgn.NAG_GOOD_MOVE])

    # 4.Nf3
    m4, _ = add_san_move(m3_b, b, "Nf3",
                         comment="The Default line. White develops routinely, expecting a transition to the Pirc Defence.",
                         csl=["Gf3"], cal=["Gg1f3"])

    # 4...Bg4!
    m4_b, _ = add_san_move(m4, b, "Bg4",
                           comment="The key idea! Black pins the f3-knight, preparing to develop the light-squared bishop outside the pawn chain before locking the center.",
                           csl=["Gg4"], cal=["Gc8g4"], nags=[chess.pgn.NAG_GOOD_MOVE])

    # 5.Be2
    m5, _ = add_san_move(m4_b, b, "Be2",
                         comment="Quiet development breaking the pin.",
                         csl=["Ge2"])

    # 5...e6
    m5_b, _ = add_san_move(m5, b, "e6",
                           comment="Constructing the Dream French structure. The formerly problematic light-squared bishop is happily developed on the outside.",
                           csl=["Ge6"], cal=["Ge7e6"])

    # 6.O-O
    m6, _ = add_san_move(m5_b, b, "O-O", comment="White castles kingside.", csl=["Gg1"])

    # 6...Be7
    m6_b, _ = add_san_move(m6, b, "Be7", comment="Completing kingside development.", csl=["Ge7"])

    # 7.h3
    m7, _ = add_san_move(m6_b, b, "h3", comment="White puts the question to the bishop.", csl=["Gh3"])

    # 7...Bxf3
    m7_b, _ = add_san_move(m7, b, "Bxf3",
                           comment="Black parts with the bishop to create a favorable knight-versus-bad-bishop imbalance.",
                           csl=["Gf3"])

    # 8.Bxf3
    m8, _ = add_san_move(m7_b, b, "Bxf3", comment="White recaptures with the bishop.", csl=["Gf3"])

    # 8...d5!
    m8_b, _ = add_san_move(m8, b, "d5",
                           comment="The decisive central advance! Black establishes an unyielding granite barrier on light squares.",
                           csl=["Gd5"], cal=["Gd6d5"], nags=[chess.pgn.NAG_GOOD_MOVE])

    # Branch 1: 1.d4 d6
    var_1_d4 = [
        step("d4", comment="Queen's pawn opening.", csl=["Gd4"]),
        step("d6", comment="Black maintains our universal repertoire.", csl=["Gd6"]),
        step("c4", comment="White establishes space on the queenside.", csl=["Gc4"]),
        step("e5", comment="Dynamic central counter-strike challenging the center.", csl=["Ge5"])
    ]
    add_branched_variation(game, game.board(), var_1_d4)

    # Branch 2: 4.f4 (Austrian Attack)
    var_4_f4 = [
        step("f4", comment="The aggressive Austrian Attack, attempting to overwhelm Black with a three-pawn front.", csl=["Gf4"]),
        step("Qb6", comment="Dynamic queen sortie putting immediate pressure on b2 and d4.", csl=["Gb6"])
    ]
    add_branched_variation(m3_b, m3_b.board(), var_4_f4)

    return game


def build_ch00_model_games():
    """
    Model Game 1: E. Vasiukov vs J. Pribyl (Stary Smokovec 1988)
    Demonstrating the strategic soul of the 1...d6 system.
    """
    headers = {
        "Event": "Introduction & Format - Model Game 1",
        "Site": "Stary Smokovec CSR",
        "Date": "1988.??.??",
        "Round": "0.02",
        "White": "E. Vasiukov",
        "Black": "J. Pribyl",
        "Result": "0-1",
        "Annotator": "Chess Analysis",
        "Section": "Model Games",
        "Topic": "The Dream French and Dynamic Knight Coordination"
    }

    root_comment = (
        "MODEL GAME 1: E. VASIUKOV vs J. PRIBYL (Stary Smokovec 1988)\n\n"
        "THE FOUNDATIONAL MASTERPIECE OF THE SYSTEM\n\n"
        "Josef Pribyl, one of the primary architects of this opening complex, faces a seasoned Grandmaster. "
        "Black demonstrates the immense practical strength of this unorthodox opening. "
        "By uncoiling the light-squared bishop early and establishing a French pawn structure without the customary "
        "bad bishop handicap, Black neutralizes White's attacking ambition, wins material following an unsound piece sacrifice, "
        "and executes an instructive endgame knight coordination masterclass."
    )

    game = create_game(headers, comment=root_comment)
    b = game.board()

    moves = [
        ("e4", "White opens with the king's pawn.", ["e4"], []),
        ("d6", "The universal first move for Black.", [], []),
        ("d4", "Establishing the dual pawn center.", ["d4"], []),
        ("Nf6", "Developing and attacking e4.", [], []),
        ("Nc3", "Defending the central pawn.", ["Nc3"], []),
        ("c6", "The flexible Pribyl move, preparing queen sorties and pawn breaks.", [], []),
        ("Nf3", "The Default development.", ["Nf3"], []),
        ("Bg4", "The crucial pin, resolving the problem of the light-squared bishop before locking the center.", ["Bg4"], [chess.pgn.NAG_GOOD_MOVE]),
        ("Be2", "Unpinning the knight quietly.", ["Be2"], []),
        ("e6", "Forming the Dream French structure.", [], []),
        ("O-O", "White castles kingside.", ["O-O"], []),
        ("Be7", "Developing the dark-squared bishop.", [], []),
        ("Ng5", "White attempts an exchange of pieces to alleviate tension.", ["Ng5"], []),
        ("Bxe2", "Black willingly trades bishops.", [], []),
        ("Qxe2", "Recapturing with the queen.", ["Qxe2"], []),
        ("h6", "Asking the knight to declare its intentions.", [], []),
        ("Nf3", "Knight retreats.", ["Nf3"], []),
        ("d5", "Thematic central advance, fixing the structure.", ["d5"], [chess.pgn.NAG_GOOD_MOVE]),
        ("e5", "White closes the center, gaining space but blunting the remaining bishop.", ["e5"], []),
        ("Nfd7", "The knight retreats to its ideal French defensive square.", [], []),
        ("Bf4", "White develops the dark-squared bishop.", ["Bf4"], []),
        ("Qb6", "Active queen sortie targeting b2 and the d4-point.", ["Qb6"], []),
        ("Rab1", "Defending b2 passively.", ["Rab1"], []),
        ("Qa6", "Thematic queen maneuver offering an exchange that would strip White of attacking chances.", ["Qa6"], [chess.pgn.NAG_GOOD_MOVE]),
        ("Qd1", "White refuses the queen trade, losing valuable time.", ["Qd1"], []),
        ("c5", "The crucial wing pawn break against White's center.", ["c5"], [chess.pgn.NAG_GOOD_MOVE]),
        ("dxc5", "White opens the position.", ["dxc5"], []),
        ("Bxc5", "Active bishop development eyeing f2.", ["Bxc5"], []),
        ("b4", "White seeks tactical counterplay on the queenside.", ["b4"], []),
        ("Be7", "The bishop drops back safely.", ["Be7"], []),
        ("b5", "Continuing to harass Black's queen.", ["b5"], []),
        ("Qa5", "The queen steps aside while keeping White's pieces tied down.", ["Qa5"], []),
    ]

    curr = game
    for san, comm, cal, nags in moves:
        curr, _ = add_san_move(curr, b, san, comment=comm, cal=cal, nags=nags)

    # 17.Nxd5!
    m17, _ = add_san_move(curr, b, "Nxd5",
                          comment="White lashes out with a piece sacrifice, burning bridges to avoid strategic paralysis.",
                          csl=["Gd5"], cal=["Gc3d5"], nags=[chess.pgn.NAG_SPECULATIVE_MOVE])

    # 17...exd5
    m17_b, _ = add_san_move(m17, b, "exd5", comment="Accepting the piece.", csl=["Gd5"])

    # 18.e6? (Mistake - correct was 18.Qxd5)
    m18, _ = add_san_move(m17_b, b, "e6",
                          comment="Premature aggression that squanders compensation.",
                          csl=["Re6"], nags=[chess.pgn.NAG_MISTAKE])

    # Sideline 18.Qxd5!
    var_18_qxd5 = [
        step("Qxd5", comment="The correct tactical follow-up, keeping White's development initiative alive.", csl=["Gd5"], nags=[chess.pgn.NAG_GOOD_MOVE]),
        step("Qc7", comment="Defending the bishop.", csl=["Gc7"]),
        step("Rfe1", comment="Centralizing the rook with persistent pressure.", csl=["Ge1"])
    ]
    add_branched_variation(m17_b, m17_b.board(), var_18_qxd5)

    # Moves 18...fxe6 to 35.Kg3
    rest_moves = [
        ("fxe6", "Black eliminates the advanced pawn.", []),
        ("Nd4", "Centralizing the knight.", ["Nd4"]),
        ("O-O", "Black secures the king before White can organize threats.", ["O-O"]),
        ("Nxe6", "White recovers an exchange.", ["Nxe6"]),
        ("Nf6", "Offering White the choice of rooks while activating pieces.", ["Nf6"]),
        ("Nxf8", "White captures the rook.", ["Nxf8"]),
        ("Bxf8", "Recapturing. Black's two minor pieces vastly outweigh White's rook.", ["Bxf8"]),
        ("c4", "White tries to break open lines for the remaining pieces.", ["c4"]),
        ("Qxa2", "Snatching a vital passed pawn on the queenside.", ["Qxa2"]),
        ("cxd5", "Pawn trade.", ["Gd5"]),
        ("Qxd5", "Recapturing with centralization.", ["Qxd5"]),
        ("Qc2", "Queen steps out of the pin.", ["Qc2"]),
        ("Nbd7", "Developing the queen's knight into play.", ["Nd7"]),
        ("Rfd1", "Centralizing rooks.", ["Rfd1"]),
        ("Qf7", "Queen retreats safely.", ["Qf7"]),
        ("Bd6", "Bishop probes forward.", ["Bd6"]),
        ("Nb6", "Consolidating the knight.", ["Nb6"]),
        ("Bxf8", "Trading bishops.", ["Bxf8"]),
        ("Rxf8", "Black recaptures with the rook.", ["Bxf8"]),
        ("Qb3", "White offers a queen trade to relieve defensive tension.", ["Qb3"]),
        ("Ne4", "Centralizing the knight.", ["Ne4"]),
        ("f3", "Attacking the knight.", ["f3"]),
        ("Qxb3", "Black happily accepts the queen exchange into a winning endgame.", ["Qxb3"]),
        ("Rxb3", "Recapturing with the rook.", ["Rxb3"]),
        ("Nc5", "Knight repositions with tempo.", ["Nc5"]),
        ("Rb4", "Rook retreats.", ["Rb4"]),
        ("Rf5", "Guarding the rank and pressuring White.", ["Rf5"]),
        ("Ra1", "Attacking a7.", ["Ra1"]),
        ("Nc8", "Defending the wing pawn with impeccable technique.", ["Nc8"]),
        ("h4", "Flank advance.", ["Gh4"]),
        ("Rd5", "Central rook placement.", ["Gd5"]),
        ("Kh2", "King steps forward.", ["Gh2"]),
        ("b6", "Solidifying the queenside structure.", ["Gb6"]),
        ("Kg3", "White king marches forward.", ["Gg3"]),
    ]

    curr_node = m18
    for san, comm, cal in rest_moves:
        curr_node, _ = add_san_move(curr_node, b, san, comment=comm, cal=cal)

    # 35...Nb7!
    m35_b, _ = add_san_move(curr_node, b, "Nb7",
                            comment="A sublime knight maneuver! Black routes the knight toward d6 to win the overextended b5-pawn.",
                            csl=["Gb7"], cal=["Gc8b7", "Gb7d6"], nags=[chess.pgn.NAG_GOOD_MOVE])

    # Moves 36 to 40
    endgame_moves = [
        ("Rc1", "White challenges the open file.", ["Rc1"]),
        ("Rc5", "Black doubles control along the fifth rank.", ["Rc5"]),
        ("Re1", "Rook centralizes.", ["Re1"]),
        ("Nbd6", "Forcing White's rooks into passive defense of b5.", ["Nbd6"], [chess.pgn.NAG_GOOD_MOVE]),
        ("Reb1", "Guarding b5.", ["Reb1"]),
        ("Ne7", "The second knight joins the hunt.", ["Ne7"]),
        ("Kh3", "King retreats.", ["Kh3"]),
        ("Nd5", "Centralizing with tempo.", ["Nd5"]),
        ("R4b3", "Defending the third rank.", ["R4b3"]),
    ]

    curr_end = m35_b
    for san, comm, cal, *extra in [(m[0], m[1], m[2], m[3] if len(m) > 3 else []) for m in endgame_moves]:
        nags = extra[0] if extra else []
        curr_end, _ = add_san_move(curr_end, b, san, comment=comm, cal=cal, nags=nags)

    # 40...Nc3!
    m40_b, _ = add_san_move(curr_end, b, "Nc3",
                            comment="The decisive tactical strike! Black forks White's rooks and wins the b5-pawn cleanly.",
                            csl=["Gc3"], cal=["Gd5c3", "Rc3b1", "Rc3e1"], nags=[chess.pgn.NAG_BRILLIANT_MOVE])

    # Final moves to resignation: 41.Re1 to 57...a4
    finish_moves = [
        ("Re1", "Rook steps aside.", ["Re1"]),
        ("Kf7", "Centralizing the king in the endgame.", ["Kf7"]),
        ("g4", "Desperation advance.", ["Gg4"]),
        ("Ndxb5", "Black takes the first passed pawn.", ["Ndxb5"]),
        ("Rb4", "Rook repositioning.", ["Rb4"]),
        ("Nd5", "Knight returns.", ["Nd5"]),
        ("Rbe4", "Doubling on the e-file.", ["Rbe4"]),
        ("Nd6", "Blocking the file.", ["Nd6"]),
        ("Rd4", "Probing.", ["Rd4"]),
        ("Nc8", "Recycling the knight.", ["Nc8"]),
        ("h5", "Pawn advance.", ["Gh5"]),
        ("Nce7", "Knight harmony.", ["Nce7"]),
        ("Kg3", "King centralization.", ["Gg3"]),
        ("b5", "Rolling the queenside passed pawns.", ["Gb5"]),
        ("Re5", "Attacking.", ["Re5"]),
        ("a5", "The pawns march forward unstoppably.", ["Ga5"]),
        ("Rf4+", "Check.", ["Gf4"]),
        ("Ke8", "King steps aside safely.", ["Ke8"]),
        ("g5", "Desperation pawn break.", ["Gg5"]),
        ("Rc1", "Rook invasion along the first rank.", ["Rc1"]),
        ("gxh6", "Pawn exchange.", ["Gh6"]),
        ("gxh6", "Recapturing cleanly.", ["Gh6"]),
        ("Rd4", "Rook moves.", ["Rd4"]),
        ("Rc5", "Controlling the c-file.", ["Rc5"]),
        ("Rde4", "Doubling rooks.", ["Rde4"]),
        ("Kd7", "King moves forward.", ["Kd7"]),
        ("Rg4", "Attacking g7.", ["Rg4"]),
        ("b4", "The pawns are unstoppable.", ["Gb4"]),
        ("Rg6", "Rook check threat.", ["Rg6"]),
        ("b3", "Pawn reaches the third rank.", ["Gb3"]),
        ("Rb6", "Attacking the knight.", ["Rb6"]),
        ("Nxb6", "Exchanging rook for knight.", ["Nxb6"]),
        ("Rxc5", "Recapturing.", ["Rxc5"]),
        ("a4", "Connected passed pawns guarantee decisive promotion. White resigned.", ["Ga4"], [chess.pgn.NAG_GOOD_MOVE])
    ]

    final_node = m40_b
    for san, comm, cal, *extra in [(m[0], m[1], m[2], m[3] if len(m) > 3 else []) for m in finish_moves]:
        nags = extra[0] if extra else []
        final_node, _ = add_san_move(final_node, b, san, comment=comm, cal=cal, nags=nags)

    # Resignation refutation variation off 57...a4: 58.Rxc8 b2 59.Rb8 a3 60.Ke3 a2
    var_resignation = [
        step("Rxc8", comment="White captures the remaining knight.", csl=["Gc8"]),
        step("b2", comment="The b-pawn advances to the brink of promotion.", csl=["Gb2"]),
        step("Rb8", comment="White tries desperately to halt the pawn.", csl=["Gb8"]),
        step("a3", comment="The twin passed pawn marches forward.", csl=["Ga3"]),
        step("Kf2", comment="King moves in vain.", csl=["Gf2"]),
        step("a2", comment="Decisive promotion cannot be stopped.", csl=["Ga2"])
    ]
    add_branched_variation(final_node, final_node.board(), var_resignation)

    return game


def build_ch00_book_exercises():
    """
    4 In-book Checkpoint Exercises based on Model Game 1 (Vasiukov vs Pribyl).
    """
    exercises = []

    # Ex 0-1: Move 12 Black to play (12...Qa6!)
    b1 = chess.Board()
    moves_to_12 = ('1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.Nf3 Bg4 5.Be2 e6 6.O-O Be7 7.Ng5 Bxe2 8.Qxe2 h6 '
                   '9.Nf3 d5 10.e5 Nfd7 11.Bf4 Qb6 12.Rab1').split()
    for m in moves_to_12:
        if '.' in m: m = m.split('.')[-1]
        b1.push_san(m)
    fen1 = b1.fen()
    h1 = {
        "Event": "Introduction & Format - Exercise 01",
        "Site": "Stary Smokovec CSR",
        "Date": "1988.??.??",
        "Round": "0.03",
        "White": "Black to move",
        "Black": "Exercise 01",
        "Result": "*",
        "FEN": fen1,
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Exercises",
        "Topic": "The Strategic Queen Offer"
    }
    comm1 = (
        "CHECKPOINT EXERCISE 0-1\n"
        "Position given as a starting diagram.\n\n"
        "Black to move and neutralize White's spatial initiative.\n\n"
        "Task: Find Black's thematic queen maneuver that challenges White's attacking setup."
    )
    g1 = create_game(h1, fen=fen1, comment=comm1, cal=["Gb6a6"], csl=["Ga6"])
    n1, _ = add_san_move(g1, g1.board(), "Qa6",
                         comment="The queen offer neutralizes White's attacking potential. Declining the exchange costs White valuable time.",
                         csl=["Ga6"], cal=["Gb6a6"], nags=[chess.pgn.NAG_GOOD_MOVE])
    exercises.append(g1)

    # Ex 0-2: Move 16 White to play (17.Nxd5!)
    b2 = b1.copy()
    moves_to_16 = '12...Qa6 13.Qd1 c5 14.dxc5 Bxc5 15.b4 Be7 16.b5 Qa5'.split()
    for m in moves_to_16:
        if '.' in m: m = m.split('.')[-1]
        b2.push_san(m)
    fen2 = b2.fen()
    h2 = {
        "Event": "Introduction & Format - Exercise 02",
        "Site": "Stary Smokovec CSR",
        "Date": "1988.??.??",
        "Round": "0.04",
        "White": "White to move",
        "Black": "Exercise 02",
        "Result": "*",
        "FEN": fen2,
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Exercises",
        "Topic": "Critical Sacrifice Calculation"
    }
    comm2 = (
        "CHECKPOINT EXERCISE 0-2\n"
        "Position given as a starting diagram.\n\n"
        "White to move and choose between passive defense and dynamic sacrifice.\n\n"
        "Task: Calculate the energetic central knight sacrifice."
    )
    g2 = create_game(h2, fen=fen2, comment=comm2, cal=["Gc3d5"], csl=["Gd5"])
    n2, _ = add_san_move(g2, g2.board(), "Nxd5",
                         comment="White chooses the aggressive path, sacrificing a knight to prevent Black from consolidating strategic supremacy.",
                         csl=["Gd5"], cal=["Gc3d5"], nags=[chess.pgn.NAG_SPECULATIVE_MOVE])
    exercises.append(g2)

    # Ex 0-3: Move 35 Black to play (35...Nb7!)
    b3 = chess.Board()
    moves_to_35 = ('1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.Nf3 Bg4 5.Be2 e6 6.O-O Be7 7.Ng5 Bxe2 8.Qxe2 h6 '
                   '9.Nf3 d5 10.e5 Nfd7 11.Bf4 Qb6 12.Rab1 Qa6 13.Qd1 c5 14.dxc5 Bxc5 15.b4 Be7 '
                   '16.b5 Qa5 17.Nxd5 exd5 18.e6 fxe6 19.Nd4 O-O 20.Nxe6 Nf6 21.Nxf8 Bxf8 22.c4 Qxa2 '
                   '23.cxd5 Qxd5 24.Qc2 Nbd7 25.Rfd1 Qf7 26.Bd6 Nb6 27.Bxf8 Rxf8 28.Qb3 Ne4 '
                   '29.f3 Qxb3 30.Rxb3 Nc5 31.Rb4 Rf5 32.Ra1 Nc8 33.h4 Rd5 34.Kh2 b6 35.Kg3').split()
    for m in moves_to_35:
        if '.' in m: m = m.split('.')[-1]
        b3.push_san(m)
    fen3 = b3.fen()
    h3 = {
        "Event": "Introduction & Format - Exercise 03",
        "Site": "Stary Smokovec CSR",
        "Date": "1988.??.??",
        "Round": "0.05",
        "White": "Black to move",
        "Black": "Exercise 03",
        "Result": "*",
        "FEN": fen3,
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Exercises",
        "Topic": "Endgame Knight Regrouping Plan"
    }
    comm3 = (
        "CHECKPOINT EXERCISE 0-3\n"
        "Position given as a starting diagram.\n\n"
        "Black to move and initiate the decisive endgame plan.\n\n"
        "Task: Find the instructive knight route to target White's isolated queenside pawn."
    )
    g3 = create_game(h3, fen=fen3, comment=comm3, cal=["Gc8b7", "Gb7d6"], csl=["Gb7", "Rb5"])
    n3, _ = add_san_move(g3, g3.board(), "Nb7",
                         comment="The knight sets off on a journey toward the central outpost to surround and capture White's weakness.",
                         csl=["Gb7"], cal=["Gc8b7", "Gb7d6"], nags=[chess.pgn.NAG_GOOD_MOVE])
    exercises.append(g3)

    # Ex 0-4: Move 40 Black to play (40...Nc3!)
    b4 = b3.copy()
    moves_to_40 = '35...Nb7 36.Rc1 Rc5 37.Re1 Nbd6 38.Reb1 Ne7 39.Kh3 Nd5 40.R4b3'.split()
    for m in moves_to_40:
        if '.' in m: m = m.split('.')[-1]
        b4.push_san(m)
    fen4 = b4.fen()
    h4 = {
        "Event": "Introduction & Format - Exercise 04",
        "Site": "Stary Smokovec CSR",
        "Date": "1988.??.??",
        "Round": "0.06",
        "White": "Black to move",
        "Black": "Exercise 04",
        "Result": "*",
        "FEN": fen4,
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Exercises",
        "Topic": "Decisive Tactical Strike"
    }
    comm4 = (
        "CHECKPOINT EXERCISE 0-4\n"
        "Position given as a starting diagram.\n\n"
        "Black to move and break through.\n\n"
        "Task: Deliver the tactical strike that cleanly wins the queenside pawn."
    )
    g4 = create_game(h4, fen=fen4, comment=comm4, cal=["Gd5c3"], csl=["Gc3", "Rb5"])
    n4, _ = add_san_move(g4, g4.board(), "Nc3",
                         comment="The knight fork settles the battle, picking off the defender and securing connected passed pawns for Black.",
                         csl=["Gc3"], cal=["Gd5c3"], nags=[chess.pgn.NAG_BRILLIANT_MOVE])
    exercises.append(g4)

    return exercises


def main():
    print("=== Generating Chapter 00: 1...d6 Move by Move ===")
    rep_tree = build_ch00_repertoire_tree()
    model_game = build_ch00_model_games()
    book_exercises = build_ch00_book_exercises()

    lic_json = "chapters/lakdawala_1_d6/Chapter00_Introduction_and_Format/lichess_exercises.json"
    lic_exercises = process_lichess_exercises(lic_json, "0", "Introduction & Format")

    all_exercises = book_exercises + lic_exercises
    all_games = [rep_tree, model_game] + all_exercises

    print(f"Total games assembled: {len(all_games)} (1 Tree, 1 Model Game, {len(all_exercises)} Exercises)")

    # Target file paths
    ch_dir = "chapters/lakdawala_1_d6/Chapter00_Introduction_and_Format"
    pgn_db_dir = "PGN Database/lakdawala_1_d6"
    mod_dir = os.path.join(pgn_db_dir, "modules")
    os.makedirs(ch_dir, exist_ok=True)
    os.makedirs(mod_dir, exist_ok=True)

    master_ch_pgn = os.path.join(ch_dir, "Chapter00_Introduction_and_Format.pgn")
    db_ch_pgn = os.path.join(pgn_db_dir, "Chapter00_Introduction_and_Format.pgn")
    mod_tree_pgn = os.path.join(mod_dir, "Chapter00_Repertoire_Tree.pgn")
    mod_games_pgn = os.path.join(mod_dir, "Chapter00_Model_Games.pgn")
    mod_ex_pgn = os.path.join(mod_dir, "Chapter00_Exercises.pgn")

    # Save files
    save_pgn_file(all_games, master_ch_pgn)
    save_pgn_file(all_games, db_ch_pgn)
    save_pgn_file([rep_tree], mod_tree_pgn)
    save_pgn_file([model_game], mod_games_pgn)
    save_pgn_file(all_exercises, mod_ex_pgn)

    print("All PGN files for 1...d6 Chapter 00 successfully generated and saved.")


if __name__ == "__main__":
    main()
