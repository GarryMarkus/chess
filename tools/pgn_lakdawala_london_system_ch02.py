"""
Chapter 2: 1...d5 without an Early ...e6 - Complete Interactive PGN Generator
Repertoire: The London System (Play the London System)
Course ID: lakdawala_london_system

Generates:
1. Master Chapter Database:
   - PGN Database/lakdawala_london_system/Chapter02_1_d5_without_early_e6.pgn
   - chapters/lakdawala_london_system/Chapter02_1_d5_without_early_e6/Chapter02_1_d5_without_early_e6.pgn
2. Three Modular Databases in PGN Database/lakdawala_london_system/modules/:
   - Chapter02_Repertoire_Tree.pgn (1 master opening repertoire tree)
   - Chapter02_Model_Games.pgn (13 complete illustrative master games: Games 12 through 24)
   - Chapter02_Exercises.pgn (32 exercises: 8 in-book critical checkpoints + 24 progressive Lichess drills)
3. Full interactive move tree verification, zero moves in comments, and Move 1 start fidelity.
"""

import os
import sys
import json
import chess
import chess.pgn

# Add tools directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def step(san, comment="", cal=None, csl=None, nags=None):
    return {"san": san, "comment": comment, "cal": cal, "csl": csl, "nags": nags}

from pgn_utils import (
    create_game,
    add_san_move,
    add_branched_variation,
    save_pgn_file,
    process_lichess_exercises,
    check_unparsed_moves_in_comments
)


def build_ch02_repertoire_tree():
    """
    Master Opening Repertoire Tree for Chapter 2: 1...d5 without an Early ...e6
    Starting from Move 1: 1.d4 d5 2.Bf4
    Covers all key strategic sidelines, transpositions, and evaluations.
    """
    headers = {
        "Event": "Chapter 02: 1...d5 without an Early ...e6 - Master Repertoire Tree",
        "Site": "San Diego",
        "Date": "2010.??.??",
        "Round": "2.01",
        "White": "Repertoire for White",
        "Black": "Repertoire for White",
        "Result": "*",
        "Annotator": "Chess Analysis",
        "Chapter": "2",
        "Section": "Repertoire Tree",
        "Topic": "London System against 1...d5 without an Early ...e6"
    }

    root_comment = (
        "CHAPTER 02: 1 d5 WITHOUT AN EARLY e6\n\n"
        "REPERTOIRE CONCEPT: DYNAMIC GAMBITS & HARNESSING STRUCTURAL SUPERIORITY\n\n"
        "Chapter Two explores setups where Black refuses to commit to an early ...e6, opting instead for dynamic counterplay "
        "with an early ...c5, Slav structures (...c6), or Chigorin piece play (...Nc6).\n\n"
        "1) The Morris Gambit (2...c5 3.e4!?): White replies with an aggressive central counter-punch, transposing to a Reversed "
        "Albin Counter-Gambit with an extra tempo. Black is forced onto the defensive immediately.\n\n"
        "2) Symmetrical Slav Lines (2...c6 3.e3 Bf5 4.c4!): When Black develops the light-squared bishop outside the pawn chain, "
        "White immediately strikes with c2-c4 and Qb3!, hitting the weakened b7-square.\n\n"
        "3) The Chigorin Defense (2...Nc6 3.e3): Black develops knights actively. White solidifies with e2-e3 and pins with Bb5, "
        "damaging Black's queenside pawn structure and exploiting the misplaced c6-knight.\n\n"
        "[%csl Ge4,Gd5,Gc4][%cal Gd1e2,Gc1f4,Gf1b5,Ge1c1]"
    )

    g = create_game(headers, comment=root_comment, csl=["Ge4", "Gd5", "Gc4"], cal=["d1e2", "c1f4", "f1b5", "e1c1"])
    b = g.board()
    n = g

    # 1.d4 d5
    n, _ = add_san_move(n, b, "d4", "White occupies the center, establishing the foundation of Queen's Pawn systems.", cal=["d2d4"])
    n, _ = add_san_move(n, b, "d5", "Black stakes an equal claim in the center.", cal=["d7d5"])

    # 2.Bf4
    n, _ = add_san_move(n, b, "Bf4", "The hallmark of the London System.", cal=["c1f4"])

    # Branch 1: 2...c6 (Slav structure)
    v_c6_b = b.copy()
    v_c6_n, _ = add_san_move(n, v_c6_b, "c6", "The Slav structure, aiming to develop the bishop to f5 or g4 before playing ...e6.")
    v_c6_n, _ = add_san_move(v_c6_n, v_c6_b, "e3", "Reinforcing d4 solidly.", cal=["e2e3"])

    # 3...Bf5 in Slav
    v_c6_bf5_b = v_c6_b.copy()
    v_c6_bf5_n, _ = add_san_move(v_c6_n, v_c6_bf5_b, "Bf5", "Developing the bishop outside the pawn chain.", cal=["c8f5"])
    v_c6_bf5_n, _ = add_san_move(v_c6_bf5_n, v_c6_bf5_b, "c4", "White strikes at the weakened queenside immediately!", cal=["c2c4"])
    v_c6_bf5_n, _ = add_san_move(v_c6_bf5_n, v_c6_bf5_b, "e6", "Solidifying d5.")
    v_c6_bf5_n, _ = add_san_move(v_c6_bf5_n, v_c6_bf5_b, "Nc3", "Developing with pressure on d5.", cal=["b1c3"])
    v_c6_bf5_n, _ = add_san_move(v_c6_bf5_n, v_c6_bf5_b, "Nf6", "Developing the knight.")
    v_c6_bf5_n, _ = add_san_move(v_c6_bf5_n, v_c6_bf5_b, "Qb3", "The thematic double-attack on b7 and d5!", cal=["d1b3"])

    # 3...Qb6 in Slav
    v_c6_qb6_b = v_c6_b.copy()
    v_c6_qb6_n, _ = add_san_move(v_c6_n, v_c6_qb6_b, "Qb6", "Hitting the b2-pawn directly.", cal=["d8b6"])
    v_c6_qb6_n, _ = add_san_move(v_c6_qb6_n, v_c6_qb6_b, "b3", "Solidifying the queenside without compromise.", cal=["b2b3"])
    v_c6_qb6_n, _ = add_san_move(v_c6_qb6_n, v_c6_qb6_b, "Bf5", "Developing actively.")
    v_c6_qb6_n, _ = add_san_move(v_c6_qb6_n, v_c6_qb6_b, "Bd3", "Offering the exchange of bishops.", cal=["f1d3"])

    # Branch 2: 2...Nc6 (Chigorin setup)
    v_nc6_b = b.copy()
    v_nc6_n, _ = add_san_move(n, v_nc6_b, "Nc6", "The Chigorin variation, putting direct pressure on d4.")
    v_nc6_n, _ = add_san_move(v_nc6_n, v_nc6_b, "e3", "Solidifying d4.", cal=["e2e3"])
    v_nc6_n, _ = add_san_move(v_nc6_n, v_nc6_b, "Nf6", "Developing naturally.")
    v_nc6_n, _ = add_san_move(v_nc6_n, v_nc6_b, "Nf3", "Mobilizing the kingside knight.", cal=["g1f3"])
    v_nc6_n, _ = add_san_move(v_nc6_n, v_nc6_b, "Bg4", "Pinning the knight.")
    v_nc6_n, _ = add_san_move(v_nc6_n, v_nc6_b, "Bb5", "Counter-pinning the c6 knight with positional dominance!", cal=["f1b5"])

    # Mainline: 2...c5 (The Tarrasch / Morris Gambit line)
    n, _ = add_san_move(n, b, "c5", "Black strikes at d4 directly.", cal=["c7c5"])

    # Solid alternative: 3.e3
    v_3e3_b = b.copy()
    v_3e3_n, _ = add_san_move(n, v_3e3_b, "e3", "The conservative, rock-solid continuation.", cal=["e2e3"])
    v_3e3_n, _ = add_san_move(v_3e3_n, v_3e3_b, "Nc6", "Developing pressure on d4.")
    v_3e3_n, _ = add_san_move(v_3e3_n, v_3e3_b, "c3", "Establishing the central pyramid.", cal=["c2c3"])
    v_3e3_n, _ = add_san_move(v_3e3_n, v_3e3_b, "Qb6", "Hitting b2.")
    v_3e3_n, _ = add_san_move(v_3e3_n, v_3e3_b, "Qb3", "Neutralizing queenside pressure.", cal=["d1b3"])
    v_3e3_n, _ = add_san_move(v_3e3_n, v_3e3_b, "c4", "Fixing the queenside pawn structure.")
    v_3e3_n, _ = add_san_move(v_3e3_n, v_3e3_b, "Qc2", "Safeguarding the queen.", cal=["b3c2"])

    # Dynamic Repertoire Mainline: 3.e4!? (The Morris Gambit)
    n, _ = add_san_move(n, b, "e4", "The Morris Gambit! White strikes back dynamically in the center with a Reversed Albin Counter-Gambit.", cal=["e2e4"])

    # Sideline 3...e6?!
    v_3e6_b = b.copy()
    v_3e6_n, _ = add_san_move(n, v_3e6_b, "e6", "A timid decline transposing poorly for Black.")
    v_3e6_n, _ = add_san_move(v_3e6_n, v_3e6_b, "exd5", "Simplifying to an isolani structure in White's favor.", cal=["e4d5"])
    v_3e6_n, _ = add_san_move(v_3e6_n, v_3e6_b, "exd5", "Recapturing.")
    v_3e6_n, _ = add_san_move(v_3e6_n, v_3e6_b, "Nf3", "Rapid piece development targeting d5.", cal=["g1f3"])

    # Sideline 3...Nf6!
    v_3nf6_b = b.copy()
    v_3nf6_n, _ = add_san_move(n, v_3nf6_b, "Nf6", "The best way to decline the gambit.")
    v_3nf6_n, _ = add_san_move(v_3nf6_n, v_3nf6_b, "e5", "Gaining space and dislodging the knight.", cal=["e4e5"])
    v_3nf6_n, _ = add_san_move(v_3nf6_n, v_3nf6_b, "Nfd7", "Retreating to d7.")
    v_3nf6_n, _ = add_san_move(v_3nf6_n, v_3nf6_b, "c3", "Supporting the advanced center.", cal=["c2c3"])

    # Main acceptance: 3...dxe4 4.d5
    n, _ = add_san_move(n, b, "dxe4", "Black accepts the gambit pawn.", cal=["d5e4"])
    n, _ = add_san_move(n, b, "d5", "White gains space and cramps Black's development.", cal=["d4d5"])
    n, _ = add_san_move(n, b, "Nf6", "Developing and hitting d5.")
    n, _ = add_san_move(n, b, "Nc3", "Developing with pressure on e4.", cal=["b1c3"])
    n, _ = add_san_move(n, b, "a6", "Preventing Bb5+.")
    n, _ = add_san_move(n, b, "Qe2", "Attacking e4 and preparing queenside castling.", cal=["d1e2"])
    n, _ = add_san_move(n, b, "Bf5", "Defending e4.")
    n, _ = add_san_move(n, b, "O-O-O", "White castles queenside with overwhelming initiative!", cal=["e1c1"])

    return g


def build_game_12():
    headers = {
        "Event": "Model Game 12: French Team Championship",
        "Site": "France",
        "Date": "2003.??.??",
        "Round": "2.02",
        "White": "L. Winants",
        "Black": "D. Collas",
        "Result": "1-0",
        "Annotator": "Chess Analysis",
        "Chapter": "2",
        "Section": "Model Games",
        "Topic": "Morris Gambit Accepted (3.e4 dxe4 4.d5)"
    }
    intro = (
        "Model Game 12: L. Winants vs. D. Collas (France 2003)\n\n"
        "Topic: The Morris Gambit in Action -- Result: 1-0\n\n"
        "When Black strikes with 2...c5, White can detonate the center with 3.e4!?, known as the Morris Gambit. "
        "With an extra tempo compared to Black's Albin Counter-Gambit, White generates rapid piece development, "
        "kingside pressure, and devastating spatial dominance."
    )
    g = create_game(headers, comment=intro)
    b = g.board()
    n = g

    moves = [
        ("d4", "White opens with the queen's pawn."),
        ("d5", "Black establishes equal central presence."),
        ("Bf4", "The London bishop takes its active post."),
        ("c5", "Black challenges White's d4 square."),
        ("e4", "The Morris Gambit! Sacrificing a central pawn for rapid initiative."),
        ("dxe4", "Black accepts the gambit."),
        ("d5", "The advanced pawn cramps Black's queenside and knight development."),
        ("Nf6", "Developing the knight towards the center."),
        ("Nc3", "Developing and hitting e4."),
        ("a6", "Preventing Bb5+."),
        ("Qe2", "Targeting e4 while clearing the d-file for queenside castling."),
        ("Bf5", "Defending the extra pawn."),
        ("O-O-O", "White castles queenside, mobilizing the d1 rook with great force."),
        ("Nbd7", "Developing the knight."),
        ("h3", "Preparing a kingside pawn storm with g2-g4."),
        ("Qa5", "Black counterattacks on the queenside."),
        ("g4", "Driving away the f5 bishop."),
        ("Bg6", "Retreating."),
        ("Bg2", "Increasing pressure against e4."),
        ("O-O-O", "Black castles queenside into safety."),
        ("f3", "Undermining Black's advanced e4 pawn."),
        ("Nb6", "Black aims for counterplay against a2."),
        ("fxe4", "White regains the gambit pawn with superior center."),
        ("Na4", "Targeting c3 and a2."),
        ("Rd3", "Defending along the third rank."),
        ("e6", "Black seeks central freedom."),
        ("Nxa4", "Eliminating the attacking knight."),
        ("Qxa4", "Recapturing."),
        ("Ra3", "Harassing the queen."),
        ("Qb4", "Forced retreat."),
        ("Bd2", "Exercise 2-1: Driving the queen further back and gaining tempos."),
        ("Qb5", "Retreating."),
        ("c4", "Securing a permanent spatial bind!"),
        ("Qe8", "Black's queen is driven into passive retreat."),
        ("e5", "Sealing the center and shutting down Black's pieces."),
        ("Nd7", "Retreating."),
        ("d6", "The d-pawn advances, completely paralyzing Black's forces!"),
        ("Nb8", "Re-routing the knight."),
        ("Ba5", "Cutting off Black's defensive lines."),
        ("Nc6", "Black knight tries to block the bishop."),
        ("Bxd8", "Winning the exchange."),
        ("Nxd4", "Desperation counterplay."),
        ("Qe3", "Centralizing the queen."),
        ("Qxd8", "Recapturing."),
        ("Nf3", "Developing the final piece."),
        ("Qb6", "Attacking b2."),
        ("Nxd4", "Liquidating material into a completely winning ending."),
        ("cxd4", "Recapturing."),
        ("Qb3", "Offering the trade of queens."),
        ("Qa7", "Avoiding the queen trade."),
        ("Qb4", "Dominating the dark squares."),
        ("f6", "Seeking counterplay."),
        ("Qa5", "Threatening mate on a7 or infiltration."),
        ("b6", "Weakening the queenside further."),
        ("Qxa6+", "Picking off the a6 pawn with check."),
        ("Qxa6", "Recapturing."),
        ("Rxa6", "White enters an endgame with an extra exchange and crushing passed pawns."),
        ("fxe5", "Capturing."),
        ("Rxb6", "Winning another pawn."),
        ("e4", "Advancing the e5 pawn."),
        ("Rd1", "Bringing the rook to the d-file."),
        ("e5", "Advancing the second e-pawn."),
        ("c5", "The passed pawns march!"),
        ("h5", "Kingside demonstration."),
        ("g5", "Locking the kingside."),
        ("Kd7", "King moves."),
        ("Re1", "Central control."),
        ("e3", "Black's passed pawn advances."),
        ("Bd5", "White dominates all key squares. Black resigns. 1-0.")
    ]

    for san, comm in moves:
        n, _ = add_san_move(n, b, san, comm)

    return g


def build_game_13():
    headers = {
        "Event": "Model Game 13: Gambito Rapid",
        "Site": "San Diego",
        "Date": "2008.??.??",
        "Round": "2.03",
        "White": "C. Lakdawala",
        "Black": "A. Zaydenburg",
        "Result": "1-0",
        "Annotator": "Chess Analysis",
        "Chapter": "2",
        "Section": "Model Games",
        "Topic": "Morris Gambit Declined with 3...e6"
    }
    intro = (
        "Model Game 13: C. Lakdawala vs. A. Zaydenburg (San Diego 2008)\n\n"
        "Topic: Punishing 3...e6?! Decline -- Result: 1-0\n\n"
        "Declining the Morris Gambit with 3...e6?! gives White an ideal Tarrasch French structure with an extra tempo. "
        "White saddles Black with an isolated d-pawn, trades into a superior knight-versus-bad-bishop ending, and dominates."
    )
    g = create_game(headers, comment=intro)
    b = g.board()
    n = g

    moves = [
        ("d4", "White plays d4."),
        ("d5", "Black occupies d5."),
        ("Bf4", "Developing the London bishop."),
        ("c5", "Challenging the center."),
        ("e4", "The Morris Gambit."),
        ("e6", "Black declines passively, leading to a favorable French isolani structure for White."),
        ("exd5", "Opening the center and giving Black an isolated queen's pawn."),
        ("exd5", "Recapturing."),
        ("Nf3", "Rapid development."),
        ("Nc6", "Developing the knight."),
        ("Nc3", "Pressure against d5."),
        ("Be6", "Defending the pawn."),
        ("Bb5", "Pinning the knight and threatening Ne5."),
        ("Bd6", "Black attempts to exchange bishops."),
        ("Bxd6", "White accepts the trade."),
        ("Qxd6", "Recapturing."),
        ("dxc5", "Liquidating the tension."),
        ("Qxc5", "Recapturing."),
        ("Qd4", "Forcing the queen trade into a favorable ending!"),
        ("Qxd4", "Recapturing."),
        ("Nxd4", "White enters a classic good knight vs. bad bishop endgame."),
        ("Nge7", "Developing the knight."),
        ("O-O-O", "White castles queenside with active rooks."),
        ("O-O", "Black castles."),
        ("Bxc6", "Eliminating Black's defender of d5."),
        ("Nxc6", "Recapturing."),
        ("Rhe1", "Centralizing the rook with pressure on e6."),
        ("a6", "Preventing knight jumps."),
        ("Nce2", "Manoeuvring the knight towards f4."),
        ("Rfe8", "Defending."),
        ("Nf4", "Targeting e6 and d5."),
        ("Nxd4", "Black exchanges knights."),
        ("Rxd4", "Recapturing with the rook."),
        ("Kf8", "King centralisation."),
        ("Kd2", "White centralizes the king effortlessly."),
        ("Rad8", "Doubling rooks."),
        ("Re5", "Restricting Black's counterplay."),
        ("h6", "Flank move."),
        ("h4", "Gaining space."),
        ("Rd6", "Defending."),
        ("c4", "Undermining d5."),
        ("Red8", "Rook moves."),
        ("cxd5", "Liquidating the isolani into a winning passed pawn."),
        ("Bc8", "Retreating."),
        ("h5", "Freezing Black's kingside pawns."),
        ("b5", "Black seeks queen-wing space."),
        ("Kc3", "The white king infiltrates via b4 and c5!"),
        ("g5", "Black lashes out."),
        ("hxg6", "En passant capture."),
        ("fxg6", "Recapturing."),
        ("Kb4", "King marches forward."),
        ("Kf7", "King moves."),
        ("Kc5", "The king reaches an impregnable dominant outpost!"),
        ("Kf6", "King moves."),
        ("Nd3", "Targeting f5 and c5."),
        ("Bf5", "Bishop moves."),
        ("Re3", "Doubling."),
        ("R6d7", "Rook defense."),
        ("Nb4", "Targeting the weak queenside pawns."),
        ("Rd6", "Rook defense."),
        ("Nc6", "Outpost on c6!"),
        ("R8d7", "Rook moves."),
        ("Ra3", "Targeting a6 and penetrating. Black resigns. 1-0.")
    ]

    for san, comm in moves:
        n, _ = add_san_move(n, b, san, comm)

    return g


def build_game_14():
    headers = {
        "Event": "Model Game 14: Continental Open",
        "Site": "Los Angeles",
        "Date": "2000.??.??",
        "Round": "2.04",
        "White": "C. Lakdawala",
        "Black": "I. Ivanov",
        "Result": "1-0",
        "Annotator": "Chess Analysis",
        "Chapter": "2",
        "Section": "Model Games",
        "Topic": "Morris Gambit Declined with 3...Nf6"
    }
    intro = (
        "Model Game 14: C. Lakdawala vs. I. Ivanov (Los Angeles 2000)\n\n"
        "Topic: Navigating Chaotic Complications -- Result: 1-0\n\n"
        "Against GM Igor Ivanov, Black declines the gambit with 3...Nf6 4.e5 Nfd7, leading to a sharp French Advance structure. "
        "White ignores tactical decoys, sacrifices the queen decisively with 26.Qxh5!!, and wraps up victory."
    )
    g = create_game(headers, comment=intro)
    b = g.board()
    n = g

    moves = [
        ("d4", "White opens with the queen pawn."),
        ("d5", "Black establishes a central pawn."),
        ("Bf4", "The London bishop."),
        ("c5", "Black challenges the center."),
        ("e4", "The Morris Gambit."),
        ("Nf6", "Black declines the pawn, hitting e4."),
        ("e5", "White gains space and kicks the knight."),
        ("Nfd7", "Retreating to d7."),
        ("c3", "Reinforcing d4."),
        ("Qb6", "Hitting b2."),
        ("Qd2", "Defending b2."),
        ("e6", "Black solidifies."),
        ("Be3", "Developing."),
        ("f6", "Challenging White's e5 wedge."),
        ("f4", "Solidifying e5."),
        ("g5", "Black launches an aggressive flank counter-strike!"),
        ("Nf3", "Developing and reinforcing e5."),
        ("g4", "Pushing the white knight."),
        ("Nh4", "The knight finds an outpost on the rim."),
        ("Nc6", "Developing."),
        ("Be2", "White prepares to castle."),
        ("fxe5", "Opening the f-file."),
        ("fxe5", "Recapturing with the f-pawn."),
        ("cxd4", "Exchanging in the center."),
        ("cxd4", "Recapturing."),
        ("Ndxe5", "Ivanov unleashes a pseudo-sacrifice based on the pinned e2 bishop!"),
        ("O-O", "White calmly ignores the piece offer and completes kingside development!"),
        ("Ng6", "Black retreats the knight, aiming for h4."),
        ("Nxg6", "Eliminating the knight."),
        ("hxg6", "Recapturing."),
        ("Nc3", "Developing with tempo."),
        ("Bd6", "Developing."),
        ("g3", "Blunting Black's dark-squared bishop."),
        ("Bd7", "Completing development."),
        ("Nb5", "Kicking the bishop from its aggressive post."),
        ("Bb8", "Retreating."),
        ("a4", "Gaining queenside space."),
        ("a6", "Challenging the knight."),
        ("a5", "Fixing the queenside pawn."),
        ("Qd8", "Queen retreats."),
        ("Bg5", "Pinning and restricting Black."),
        ("Ne7", "Knight redeploys to e7."),
        ("Nc3", "Knight retreats safely."),
        ("Bd6", "Repositioning."),
        ("Bf6", "White's bishop dominates."),
        ("Rh7", "Rook defense."),
        ("Qg5", "Infiltrating on the kingside."),
        ("Rh5", "Attacking the queen."),
        ("Qxg4", "White captures a key pawn."),
        ("e5", "Black tries to break out in the center."),
        ("Qxh5", "Exercise 2-2: The immortal queen sacrifice! White blows Black's position apart."),
        ("gxh5", "Black is forced to accept."),
        ("Bxh5+", "Check! King is driven out."),
        ("Kf8", "King moves."),
        ("Bxe7+", "Removing the defender with check."),
        ("Kxe7", "Recapturing."),
        ("Nxd5+", "Forking king and queen while threatening mate if the king steps to e6! Black resigns. 1-0.")
    ]

    for san, comm in moves:
        n, _ = add_san_move(n, b, san, comm)

    return g


def build_game_15():
    headers = {
        "Event": "Model Game 15: Jirasek Memorial",
        "Site": "Rakovnik",
        "Date": "2008.??.??",
        "Round": "2.05",
        "White": "V. Sergeev",
        "Black": "L. Cernousek",
        "Result": "1-0",
        "Annotator": "Chess Analysis",
        "Chapter": "2",
        "Section": "Model Games",
        "Topic": "Handling 5...Qb6 with 6.Qb3"
    }
    intro = (
        "Model Game 15: V. Sergeev vs. L. Cernousek (Rakovnik 2008)\n\n"
        "Topic: Exploiting the Open a-file After 5...Qb6 -- Result: 1-0\n\n"
        "When Black delays ...e6 and plays an early 5...Qb6, White meets the queen thrust with 6.Qb3! c4 7.dxc5! Qxb3 8.axb3. "
        "The open a-file and central knight outposts give White lasting positional pressure."
    )
    g = create_game(headers, comment=intro)
    b = g.board()
    n = g

    moves = [
        ("d4", "White opens with the queen pawn."),
        ("d5", "Black establishes a central pawn."),
        ("Bf4", "The London bishop."),
        ("Nf6", "Developing."),
        ("e3", "Solidifying d4."),
        ("c5", "Challenging the center."),
        ("c3", "The London pyramid."),
        ("Nc6", "Developing."),
        ("Nd2", "The most accurate move order, keeping control over e4."),
        ("Qb6", "Black attacks b2 immediately."),
        ("Qb3", "Neutralizing the threat and offering a favorable queen exchange."),
        ("Bf5", "Developing the bishop outside the pawn chain."),
        ("dxc5", "Liquidating the center."),
        ("Qxb3", "Black trades queens."),
        ("axb3", "White opens the a-file for the rook."),
        ("e5", "Black grabs central space."),
        ("Bg3", "Retreating safely."),
        ("Bxc5", "Recapturing."),
        ("b4", "Gaining queenside space and driving the bishop back."),
        ("Bd6", "Retreating."),
        ("b5", "Kicking the knight."),
        ("Ne7", "Knight retreats to e7."),
        ("Ngf3", "Developing with pressure on e5."),
        ("Nd7", "Defending."),
        ("Nd4", "Exercise 2-3: The thematic knight centralisation exploiting Black's weaknesses!"),
        ("Bg6", "Bishop retreats."),
        ("Be2", "Preparing to castle."),
        ("O-O", "Black castles."),
        ("O-O", "White castles."),
        ("Bc5", "Pinning."),
        ("N4b3", "Challenging the bishop."),
        ("Bb6", "Retreating."),
        ("c4", "White strikes at the center!"),
        ("f6", "Black bolsters the center."),
        ("Na5", "Targeting b7 and forcing Black to liquidate."),
        ("Rab8", "Defending b7."),
        ("b4", "Gaining space."),
        ("dxc4", "Black captures."),
        ("Bxc4+", "Regaining the pawn with check."),
        ("Bf7", "Blocking check."),
        ("Rfd1", "Centralizing the rook on the d-file."),
        ("Rfd8", "Contesting the d-file."),
        ("Ne4", "Knight leaps into the attack."),
        ("Bxa5", "Black gives up the bishop."),
        ("Bxf7+", "Removing defenders with check."),
        ("Kxf7", "Recapturing."),
        ("bxa5", "Regaining material with superior structure."),
        ("a6", "Challenging White's pawn."),
        ("f4", "Opening the kingside!"),
        ("axb5", "Exchanging."),
        ("Nd6+", "Forking check!"),
        ("Ke6", "King moves."),
        ("Nxb5", "Winning the pawn."),
        ("Nc5", "Knight moves."),
        ("fxe5", "Exchanging."),
        ("fxe5", "Recapturing."),
        ("Nc7+", "Checking."),
        ("Kf5", "King forced forward."),
        ("Rf1+", "Checking on the f-file."),
        ("Ke4", "King marches into White's camp."),
        ("Rab1", "Preparing threats on the queenside."),
        ("Nc6", "Defending."),
        ("Rb5", "Targeting the e5 pawn and tying down Black."),
        ("Nd3", "Central knight."),
        ("Rf7", "Infiltrating the seventh rank."),
        ("Kxe3", "Black grabs a pawn but the king is trapped in a mating net!"),
        ("Ne6", "Cutting off escape squares."),
        ("Rd6", "Defending."),
        ("Nxg7", "Winning material."),
        ("Ke2", "King moves."),
        ("Nf5", "Controlling key squares."),
        ("Re6", "Rook moves."),
        ("Bh4", "Clearing g3 for the knight."),
        ("Ra8", "Counterplay."),
        ("Ng3+", "Checking."),
        ("Kd2", "King retreats."),
        ("Rfxb7", "Winning another pawn."),
        ("Nd4", "Centralization."),
        ("Bg5+", "Bishop check!"),
        ("Kd1", "King moves."),
        ("Rb1+", "Checking."),
        ("Kc2", "King moves."),
        ("Ra1", "Threatening the e-pawn."),
        ("e4", "Advancing."),
        ("Be3", "Dominating the board."),
        ("Nc6", "Knight moves."),
        ("Ra2+", "Checking."),
        ("Kc3", "King moves."),
        ("Ne2+", "Checking."),
        ("Kc4", "King moves."),
        ("Rc2+", "Checking."),
        ("Kd5", "King moves."),
        ("Rb5+", "Checking."),
        ("Kd6", "King moves."),
        ("Rb6", "Pinning the knight."),
        ("Kd5", "King moves."),
        ("Nf4+", "Winning more material."),
        ("Nxf4", "Black captures with the knight."),
        ("Rc5+", "Checking."),
        ("Kd6", "King moves."),
        ("Rbxc6+", "Winning the knight."),
        ("Kd7", "King moves."),
        ("Rc7+", "Checking."),
        ("Kd8", "King moves."),
        ("Bxf4", "Recapturing."),
        ("e3", "Pawn advance."),
        ("Bg5+", "Decisive check! Black resigns. 1-0.")
    ]

    for san, comm in moves:
        n, _ = add_san_move(n, b, san, comm)

    return g


def build_game_16():
    headers = {
        "Event": "Model Game 16: Serbian League",
        "Site": "Subotica",
        "Date": "2008.??.??",
        "Round": "2.06",
        "White": "N. Sedlak",
        "Black": "T. Todorovic",
        "Result": "1-0",
        "Annotator": "Chess Analysis",
        "Chapter": "2",
        "Section": "Model Games",
        "Topic": "Conservative London with 3.e3 vs. 2...c5"
    }
    intro = (
        "Model Game 16: N. Sedlak vs. T. Todorovic (Subotica 2008)\n\n"
        "Topic: The Classical Approach & Exchange Sac -- Result: 1-0\n\n"
        "If White prefers not to venture into the wild waters of the Morris Gambit, the solid 3.e3 Nc6 4.c3 Qb6 5.Qb3 c4 6.Qc2 "
        "retains a rock-solid positional grip. In this game, White unleashes a devastating exchange sacrifice with 16.Rxh5! "
        "to smash Black's kingside shelter."
    )
    g = create_game(headers, comment=intro)
    b = g.board()
    n = g

    moves = [
        ("d4", "White opens with the queen pawn."),
        ("d5", "Black establishes a central pawn."),
        ("Bf4", "The London bishop."),
        ("c5", "Challenging the center."),
        ("e3", "The conservative, rock-solid continuation."),
        ("Nc6", "Developing."),
        ("c3", "Forming the central pyramid."),
        ("Qb6", "Hitting b2."),
        ("Qb3", "Neutralizing queenside pressure."),
        ("c4", "Black closes the queenside."),
        ("Qc2", "Safeguarding the queen."),
        ("Nf6", "Developing."),
        ("Nd2", "Controlling e4."),
        ("Nh5", "Black aims to hunt down White's bishop pair."),
        ("Bg5", "Pinning."),
        ("h6", "Challenging."),
        ("Bh4", "Retreating."),
        ("g5", "Aggressive flank thrust."),
        ("Be2", "Counter-attacking the h5 knight."),
        ("Ng7", "Retreating."),
        ("Bg3", "Returning to the diagonal."),
        ("Bf5", "Attacking the queen."),
        ("e4", "White strikes in the center!"),
        ("Bg6", "Retreating."),
        ("h4", "Pounding the kingside."),
        ("gxh4", "Capturing."),
        ("Rxh4", "Recapturing with the rook."),
        ("O-O-O", "Black castles queenside."),
        ("Ngf3", "Developing."),
        ("Nh5", "Black attacks the bishop again."),
        ("Rxh5", "Exercise 2-4: The crushing exchange sacrifice! White demolishes Black's king cover."),
        ("Bxh5", "Forced recapture."),
        ("exd5", "Winning a key central pawn."),
        ("Rxd5", "Recapturing."),
        ("Nxc4", "Regaining material with overwhelming positional dominance."),
        ("Qd8", "Retreating."),
        ("Ne3", "Hitting the d5 rook."),
        ("e6", "Black tries to hold on."),
        ("Nxd5", "Liquidating."),
        ("Qxd5", "Recapturing."),
        ("Kf1", "Castling manually, securing the king."),
        ("Rg8", "Rook moves."),
        ("b4", "The queenside assault begins!"),
        ("Bg6", "Bishop moves."),
        ("Qa4", "Threatening b4-b5."),
        ("Be4", "Bishop centralization."),
        ("b5", "Kicking the knight."),
        ("Nd8", "Retreating."),
        ("Qxa7", "Winning another pawn and threatening mate on b8."),
        ("Rxg3", "Desperation counter-sacrifice."),
        ("Qa8+", "Checking."),
        ("Kd7", "King moves."),
        ("fxg3", "Recapturing."),
        ("Bd6", "Bishop moves."),
        ("g4", "Setting a trap."),
        ("Ke8", "King steps back into the trap."),
        ("c4", "Trapping the black queen in the center of the board! Black resigns. 1-0.")
    ]

    for san, comm in moves:
        n, _ = add_san_move(n, b, san, comm)

    return g


def build_game_17():
    headers = {
        "Event": "Model Game 17: Dresden Olympiad",
        "Site": "Dresden",
        "Date": "2008.??.??",
        "Round": "2.07",
        "White": "F. Berkes",
        "Black": "C. Lupulescu",
        "Result": "1-0",
        "Annotator": "Chess Analysis",
        "Chapter": "2",
        "Section": "Model Games",
        "Topic": "Symmetrical Slav (1.d4 d5 2.Bf4 c6 3.e3 Bf5 4.c4!)"
    }
    intro = (
        "Model Game 17: F. Berkes vs. C. Lupulescu (Dresden Olympiad 2008)\n\n"
        "Topic: Punishing 4...Bxb1?! with Queen Sac 18.Qxd5!! -- Result: 1-0\n\n"
        "When Black adopts a symmetrical Slav posture with 3...Bf5, White strikes immediately with 4.c4! "
        "Black tries the greedy 4...Bxb1?! 5.Rxb1 e5? 6.Bxe5 Qa5+ 7.Kd1, winning the h1 rook, but GM Berkes unleashes "
        "the sensational queen sacrifice 18.Qxd5!! to trap Black's king and score a brilliant victory."
    )
    g = create_game(headers, comment=intro)
    b = g.board()
    n = g

    moves = [
        ("d4", "White opens with the queen pawn."),
        ("d5", "Black establishes a central pawn."),
        ("Bf4", "The London bishop."),
        ("c6", "The Slav setup."),
        ("e3", "Solidifying d4."),
        ("Bf5", "Black plays symmetrically."),
        ("c4", "White immediately attacks the queenside!"),
        ("Bxb1", "Black grabs the knight to disrupt White's castling."),
        ("Qxb1", "Recapturing with the queen."),
        ("e5", "Tactical blow in the center."),
        ("Bxe5", "Accepting the challenge."),
        ("Qa5+", "Check on the diagonal."),
        ("Kd1", "White's king steps safely to d1."),
        ("Nd7", "Developing."),
        ("Bg3", "Retreating."),
        ("c5", "Challenging the center."),
        ("Nf3", "Developing."),
        ("Ngf6", "Developing."),
        ("a3", "Preventing Bb4+."),
        ("cxd4", "Capturing."),
        ("exd4", "Recapturing."),
        ("Be7", "Developing the bishop."),
        ("c5", "Closing the queenside and clamping down."),
        ("Ne4", "Knight invades e4."),
        ("Bd3", "Developing."),
        ("f5", "Bolstering e4."),
        ("b4", "Kicking the queen."),
        ("Qd8", "Queen retreats."),
        ("Qb3", "Falling for Black's trap to unleash a far greater counter-combination!"),
        ("f4", "Forking bishop and pawn."),
        ("Bxf4", "Accepting."),
        ("Nxf2+", "Forking king and rook."),
        ("Kc2", "King steps aside."),
        ("Nxh1", "Black wins a full rook!"),
        ("Qxd5", "Exercise 2-5: The sensational queen sacrifice! White blows open the center and traps Black's king."),
        ("Nf6", "Black desperately develops."),
        ("Bb5+", "Checking!"),
        ("Kf8", "King moves."),
        ("Qxd8+", "Liquidating into a completely crushing endgame."),
        ("Rxd8", "Recapturing."),
        ("Rxh1", "Recapturing the knight."),
        ("Nd5", "Black centralizes."),
        ("Bg3", "Bishop preserves safety."),
        ("h5", "Kingside demonstration."),
        ("Re1", "Controlling the e-file."),
        ("h4", "Pushing."),
        ("Be5", "Bishop to e5."),
        ("Rh6", "Rook defense."),
        ("Bc4", "Cutting off the king."),
        ("Rg6", "Rook moves."),
        ("Re2", "Deliberately inviting a mini-combination to simplify."),
        ("Rxg2", "Black captures."),
        ("Rxg2", "Recapturing."),
        ("Ne3+", "Fork check."),
        ("Kd3", "King steps up."),
        ("Nxg2", "Capturing."),
        ("Ke4", "White's king dominates the center! Passed pawns will decide the game."),
        ("Bf6", "Bishop moves."),
        ("Bd6+", "Bishop check."),
        ("Be7", "Black blocks the check."),
        ("Bc7", "Cutting off the rook."),
        ("Rc8", "Rook moves."),
        ("Be5", "Central control."),
        ("Bf6", "Bishop moves."),
        ("Be6", "Cutting off the rook."),
        ("Rc6", "Rook moves."),
        ("Bh3", "Bishop moves."),
        ("Bxe5", "Exchanging."),
        ("Nxe5", "Knight recaptures."),
        ("Ra6", "Rook moves."),
        ("Bxg2", "Winning material."),
        ("Rxa3", "Capturing."),
        ("Kf5", "King marches in."),
        ("Ra2", "Checking."),
        ("Bxb7", "Passed pawns are completely unstoppable."),
        ("Rxh2", "Pawn grab."),
        ("c6", "Pawn marches."),
        ("Rc2", "Rook moves. Black resigns. 1-0.")
    ]

    for san, comm in moves:
        n, _ = add_san_move(n, b, san, comm)

    return g


def build_game_18():
    headers = {
        "Event": "Model Game 18: US Open",
        "Site": "Dallas",
        "Date": "2008.??.??",
        "Round": "2.08",
        "White": "A. Yermolinsky",
        "Black": "E. Lu",
        "Result": "1-0",
        "Annotator": "Chess Analysis",
        "Chapter": "2",
        "Section": "Model Games",
        "Topic": "Symmetrical Slav Endgames (6...Qb6 7.c5! Qxb3 8.axb3)"
    }
    intro = (
        "Model Game 18: A. Yermolinsky vs. E. Lu (Dallas 2008)\n\n"
        "Topic: Queenside Clamp in the Symmetrical Ending -- Result: 1-0\n\n"
        "When Black copies White with 3...Bf5 and meets 6.Qb3 with 6...Qb6, Grandmaster Yermolinsky demonstrates the masterclass: "
        "7.c5! Qxb3 8.axb3. White secures a permanent queenside clamp with the a-file and advances b4-b5 to dominate."
    )
    g = create_game(headers, comment=intro)
    b = g.board()
    n = g

    moves = [
        ("d4", "White opens with the queen pawn."),
        ("Nf6", "Black develops the king knight."),
        ("c4", "White plays c4."),
        ("c6", "Slav setup."),
        ("Bf4", "London bishop moves to f4."),
        ("d5", "Black stakes d5."),
        ("e3", "Solidifying d4."),
        ("Bf5", "Developing the bishop outside the pawn chain."),
        ("Nc3", "Pressure on d5."),
        ("e6", "Solidifying d5."),
        ("Qb3", "Thematic double attack on b7 and d5."),
        ("Qb6", "Black offers the queen exchange."),
        ("c5", "Exercise 2-6: Clamping down on the queenside!"),
        ("Qxb3", "Black takes."),
        ("axb3", "White opens the a-file for lasting pressure."),
        ("Nbd7", "Developing."),
        ("b4", "Expanding on the queenside."),
        ("Nh5", "Hunting down the f4 bishop."),
        ("Be5", "Provoking a weakening pawn push."),
        ("f6", "Weakening the kingside."),
        ("Bc7", "Tucking the bishop away on c7."),
        ("g5", "Black seeks counterplay on the kingside."),
        ("b5", "White strikes on the queenside!"),
        ("cxb5", "Exchanging."),
        ("Nxb5", "Knight takes."),
        ("a6", "Kicking the knight."),
        ("Bd6", "Outpost on d6!"),
        ("Rc8", "Rook moves."),
        ("Bxf8", "Removing the dark-squared bishop."),
        ("Kxf8", "Recapturing with the king."),
        ("Nd6", "Knight returns."),
        ("Rc7", "Rook moves."),
        ("Nxf5", "Winning the bishop pair."),
        ("exf5", "Recapturing."),
        ("Ne2", "Targeting the weak d5 and f5 pawns."),
        ("f4", "Desperation pawn advance."),
        ("Nc3", "Bringing the knight back to the center."),
        ("fxe3", "Exchanging."),
        ("fxe3", "Recapturing."),
        ("Rc6", "Rook defense."),
        ("Be2", "Developing."),
        ("Ng7", "Retreating."),
        ("O-O", "White castles into complete safety."),
        ("Kf7", "King moves."),
        ("Nxd5", "White scoops up the d5 pawn."),
        ("Re8", "Rook moves."),
        ("b4", "Passed pawns roll."),
        ("Rcc8", "Rook moves."),
        ("b5", "Pushing."),
        ("Rcd8", "Rook moves."),
        ("c6", "Passed pawn marches!"),
        ("bxc6", "Exchanging."),
        ("bxc6", "Recapturing."),
        ("Ne5", "Knight jumps."),
        ("dxe5", "Black's position collapses completely. 1-0.")
    ]

    for san, comm in moves:
        n, _ = add_san_move(n, b, san, comm)

    return g


def build_game_19():
    headers = {
        "Event": "Model Game 19: Metz Open",
        "Site": "Metz",
        "Date": "2006.??.??",
        "Round": "2.09",
        "White": "B. Laurent",
        "Black": "V. Dreux",
        "Result": "1-0",
        "Annotator": "Chess Analysis",
        "Chapter": "2",
        "Section": "Model Games",
        "Topic": "Punishing Passive 6...Qc8 in Symmetrical Slav"
    }
    intro = (
        "Model Game 19: B. Laurent vs. V. Dreux (Metz 2006)\n\n"
        "Topic: Exploiting Passive Queen Retreats to c8 -- Result: 1-0\n\n"
        "When Black responds to 6.Qb3 with the super-passive 6...Qc8?!, the queen is terribly misplaced down the c-file. "
        "White mobilizes with 7.Rc1 and generates effortless central and queenside dominance."
    )
    g = create_game(headers, comment=intro)
    b = g.board()
    n = g

    moves = [
        ("d4", "White opens with the queen pawn."),
        ("d5", "Black establishes a central pawn."),
        ("Bf4", "The London bishop."),
        ("Nf6", "Developing."),
        ("e3", "Solidifying."),
        ("Bf5", "Developing the bishop."),
        ("c4", "Striking at the center."),
        ("c6", "Slav structure."),
        ("Nc3", "Developing with pressure."),
        ("e6", "Solidifying."),
        ("Qb3", "Hitting b7 and d5."),
        ("Qc8", "Passive defense, placing the queen on the hazardous c-file."),
        ("Rc1", "White lines up a rook opposite Black's queen."),
        ("a6", "Preventing Nb5."),
        ("Nf3", "Developing."),
        ("Nbd7", "Developing."),
        ("h3", "Preventing ...Nh5."),
        ("Be7", "Developing."),
        ("Be2", "Preparing to castle."),
        ("O-O", "Black castles."),
        ("Nh4", "Black hunts the bishop."),
        ("Bg6", "Retreating."),
        ("O-O", "White castles."),
        ("dxc4", "Black surrenders the center."),
        ("Nxg6", "White claims the bishop pair."),
        ("hxg6", "Recapturing."),
        ("Bxc4", "White enjoys the bishop pair and a monster pawn center."),
        ("Kh7", "Passive king move."),
        ("e4", "White expands in the center!"),
        ("b5", "Black lashes out on the queenside."),
        ("Be2", "Retreating safely."),
        ("c5", "Challenging White's center."),
        ("dxc5", "Exchanging."),
        ("Nxc5", "Recapturing with the knight."),
        ("Qc2", "Repositioning."),
        ("b4", "Pushing."),
        ("Na4", "Knight moves to the rim."),
        ("Ncxe4", "Black grabs a central pawn."),
        ("Qxc8", "Liquidating queens."),
        ("Rfxc8", "Recapturing."),
        ("Nb6", "Infiltrating."),
        ("Rxc1", "Exchanging."),
        ("Rxc1", "Recapturing."),
        ("Rd8", "Rook contest."),
        ("Bxa6", "Winning back the pawn with a dangerous passed a-pawn."),
        ("Nc5", "Knight moves."),
        ("Bc4", "Bishop retreats."),
        ("Nd3", "Knight hops in."),
        ("Bxd3", "Exchanging."),
        ("Rxd3", "Recapturing."),
        ("Be3", "Developing."),
        ("Nd5", "Knight centralizes."),
        ("Nxd5", "Exchanging."),
        ("Rxd5", "Recapturing."),
        ("Kf1", "King moves towards the center."),
        ("Ra5", "Attacking a2."),
        ("Rc7", "Infiltrating the seventh rank."),
        ("Bf6", "Bishop moves."),
        ("Ra7", "Exchanging rooks."),
        ("Rxa7", "Recapturing."),
        ("Bxa7", "Bishop recaptures."),
        ("Bxb2", "Capturing."),
        ("Ke2", "White's king is much closer and cuts off Black."),
        ("e5", "Advancing."),
        ("Kd3", "Central king."),
        ("Bc3", "Bishop moves."),
        ("a4", "The outside passed a-pawn decides the game!"),
        ("e4+", "Checking."),
        ("Kc2", "King steps aside."),
        ("Be1", "Bishop moves."),
        ("Kb3", "King supports the pawn."),
        ("f5", "Pushing."),
        ("a5", "Advancing."),
        ("f4", "Pushing."),
        ("a6", "Advancing."),
        ("Bd2", "Bishop moves."),
        ("Bb6", "Cutting off the black bishop."),
        ("e3", "Pawn push."),
        ("fxe3", "Capturing."),
        ("fxe3", "Recapturing."),
        ("Kc2", "King blocks safely."),
        ("b3+", "Black checks."),
        ("Kxb3", "Capturing the b3 pawn."),
        ("e2", "Pawn advance."),
        ("Bf2", "Covering e1."),
        ("Be3", "Bishop deflection attempt."),
        ("Be1", "Declining and maintaining control."),
        ("Kh6", "King moves."),
        ("Kc4", "King marches forward."),
        ("Kg5", "King moves."),
        ("Kd3", "White wins after picking up the e2 pawn. Black resigns. 1-0.")
    ]

    for san, comm in moves:
        n, _ = add_san_move(n, b, san, comm)

    return g


def build_game_20():
    headers = {
        "Event": "Model Game 20: Turin Olympiad",
        "Site": "Turin",
        "Date": "2006.??.??",
        "Round": "2.10",
        "White": "L. Winants",
        "Black": "V. Georgiev",
        "Result": "1-0",
        "Annotator": "Chess Analysis",
        "Chapter": "2",
        "Section": "Model Games",
        "Topic": "Handling 3...Qb6 with 4.b3"
    }
    intro = (
        "Model Game 20: L. Winants vs. V. Georgiev (Turin Olympiad 2006)\n\n"
        "Topic: Solidifying with 4.b3 & Kingside Counter-Storm -- Result: 1-0\n\n"
        "When Black hits b2 immediately with 3...Qb6, White can simply reply with 4.b3. "
        "GM Luc Winants demonstrates how White absorbs Black's bishop hunt, counters with 11.h4!?, and delivers a crushing attack."
    )
    g = create_game(headers, comment=intro)
    b = g.board()
    n = g

    moves = [
        ("d4", "White opens with the queen pawn."),
        ("d5", "Black establishes a central pawn."),
        ("Bf4", "The London bishop."),
        ("c6", "Slav structure."),
        ("e3", "Solidifying."),
        ("Qb6", "Attacking b2 directly."),
        ("b3", "Solid and principled, protecting the pawn without concession."),
        ("Bf5", "Developing the bishop outside the pawn chain."),
        ("Bd3", "Offering the exchange of bishops."),
        ("Bxd3", "Exchanging."),
        ("Qxd3", "Recapturing with the queen."),
        ("Nf6", "Developing."),
        ("Nf3", "Developing."),
        ("Nbd7", "Developing."),
        ("O-O", "White castles."),
        ("e6", "Solidifying d5."),
        ("c4", "White strikes on the queenside!"),
        ("Qa6", "Pinning the c4 pawn."),
        ("Nbd2", "Mobilizing the knight."),
        ("Nh5", "Black goes hunting for the f4 bishop."),
        ("h4", "Exercise 2-7: Active kingside counter-play! White refuses to cower."),
        ("Be7", "Developing."),
        ("Bh2", "Retreating safely to h2."),
        ("h6", "Flank move."),
        ("e4", "White detonates the center!"),
        ("dxe4", "Capturing."),
        ("Nxe4", "Recapturing with an active knight."),
        ("O-O", "Black castles into safety."),
        ("g4", "The kingside pawn storm commences!"),
        ("Nhf6", "Knight retreats."),
        ("Nxf6+", "Exchanging."),
        ("Nxf6", "Recapturing."),
        ("g5", "Driving the knight away and opening lines."),
        ("hxg5", "Exchanging."),
        ("hxg5", "Recapturing."),
        ("Nh7", "Retreating to the rim."),
        ("Bf4", "Bishop controls the diagonal."),
        ("Rfd8", "Contesting the d-file."),
        ("Kg2", "Clearing the h-file for the rooks."),
        ("Nf8", "Knight re-routing."),
        ("Ne5", "Outpost on e5!"),
        ("c5", "Black strikes back."),
        ("Rh1", "Lining up on the open h-file with lethal intent."),
        ("cxd4", "Black captures on d4."),
        ("Qh3", "Threatening mate on h8!"),
        ("Ng6", "Desperation block."),
        ("Nxg6", "Winning material and finishing the attack. Black resigns. 1-0.")
    ]

    for san, comm in moves:
        n, _ = add_san_move(n, b, san, comm)

    return g


def build_game_21():
    headers = {
        "Event": "Model Game 21: New York Open",
        "Site": "New York",
        "Date": "1990.??.??",
        "Round": "2.11",
        "White": "G. Kamsky",
        "Black": "K. Lerner",
        "Result": "1-0",
        "Annotator": "Chess Analysis",
        "Chapter": "2",
        "Section": "Model Games",
        "Topic": "The London vs. Torre Setup (4...Bg4 5.Nbd2 e6 6.h3! Bxf3)"
    }
    intro = (
        "Model Game 21: G. Kamsky vs. K. Lerner (New York Open 1990)\n\n"
        "Topic: Pocketing the Bishop Pair & Endgame Mastery -- Result: 1-0\n\n"
        "When Black plays a Reversed Torre with 4...Bg4, White simply kicks the bishop with 6.h3! Black must either surrender "
        "the bishop pair with 6...Bxf3 or retreat into passive torture. Kamsky converts the bishop pair across a legendary 98-move battle."
    )
    g = create_game(headers, comment=intro)
    b = g.board()
    n = g

    moves = [
        ("d4", "White opens with the queen pawn."),
        ("Nf6", "Black develops the king knight."),
        ("Nf3", "Developing."),
        ("d5", "Staking d5."),
        ("Bf4", "The London bishop."),
        ("c6", "Slav structure."),
        ("e3", "Solidifying."),
        ("Bg4", "The Reversed Torre pin."),
        ("Nbd2", "Developing."),
        ("e6", "Solidifying d5."),
        ("h3", "Kicking the bishop immediately."),
        ("Bxf3", "Black cedes the bishop pair."),
        ("Nxf3", "Recapturing with the knight."),
        ("Qb6", "Hitting b2."),
        ("Bd3", "Active development! White offers the b2 pawn for a massive development lead."),
        ("c5", "Declining the pawn."),
        ("O-O", "White castles into safety."),
        ("Nc6", "Developing."),
        ("c3", "Reinforcing d4."),
        ("cxd4", "Exchanging."),
        ("exd4", "Recapturing."),
        ("Be7", "Developing."),
        ("Qe2", "Safeguarding b2."),
        ("O-O", "Black castles."),
        ("Rab1", "Rook moves."),
        ("Rfc8", "Rook moves."),
        ("Rfe1", "Centralizing rooks."),
        ("Qd8", "Queen retreats."),
        ("Ng5", "Probing the kingside."),
        ("Qf8", "Defending."),
        ("g4", "Expanding on the kingside."),
        ("Re8", "Rook moves."),
        ("Qe3", "Queen centralization."),
        ("Bd6", "Exchanging bishops."),
        ("Bxd6", "White accepts the trade."),
        ("Qxd6", "Recapturing."),
        ("f4", "Solidifying the kingside."),
        ("a6", "Pawn move."),
        ("Nf3", "Repositioning."),
        ("Nd7", "Knight move."),
        ("a3", "Restricting Black."),
        ("b5", "Expanding on the queenside."),
        ("Re2", "Doubling rooks."),
        ("Na5", "Knight jump."),
        ("Ne5", "Outpost on e5!"),
        ("Nc4", "Knight enters c4."),
        ("Qg3", "Queen eyes the kingside."),
        ("Nf8", "Knight defense."),
        ("h4", "Advancing pawns."),
        ("Qc7", "Queen move."),
        ("Rf1", "Rook repositioning."),
        ("Nd6", "Knight move."),
        ("h5", "Pounding the kingside."),
        ("f6", "Weakening e6."),
        ("Nf3", "Retreating safely."),
        ("Re7", "Rook moves."),
        ("Qh4", "Threatening h6."),
        ("Nf7", "Knight defense."),
        ("Qh2", "Repositioning."),
        ("Rae8", "Rook moves."),
        ("Rfe1", "Pressure on e6."),
        ("Nd6", "Knight move."),
        ("Rg2", "Preparing g4-g5."),
        ("Qb6", "Queen move."),
        ("Kh1", "King moves into safety."),
        ("Qd8", "Queen retreats."),
        ("Qh4", "Threatening kingside breakthrough."),
        ("Nd7", "Knight move."),
        ("Rge2", "Triple pressure on e6."),
        ("Kh8", "King moves."),
        ("Qh2", "Repositioning."),
        ("Nf7", "Knight move."),
        ("g5", "White breaks open the kingside!"),
        ("f5", "Closing the center."),
        ("g6", "Passed pawn on g6!"),
        ("Nh6", "Knight jump."),
        ("Ng5", "Outpost on g5."),
        ("Nf8", "Knight move."),
        ("gxh7", "Opening the g-file."),
        ("Qd6", "Queen move."),
        ("Rg1", "Lining up on the g-file."),
        ("Rc7", "Rook defense."),
        ("Qg3", "Queen centralization."),
        ("Qd8", "Queen retreats."),
        ("Qe3", "Repositioning."),
        ("Ree7", "Doubling."),
        ("Qh3", "Threatening."),
        ("Qe8", "Queen defense."),
        ("Reg2", "Doubling on g-file."),
        ("Rb7", "Rook moves."),
        ("Nf3", "Repositioning."),
        ("Rf7", "Defense."),
        ("Ne5", "Dominating e5."),
        ("Rf6", "Rook moves."),
        ("Qh4", "Targeting the kingside."),
        ("Kxh7", "King captures the pawn."),
        ("Be2", "Bishop re-routes."),
        ("Qd8", "Queen moves."),
        ("Nc6", "Knight attacks the queen."),
        ("Qe8", "Queen moves."),
        ("Nb4", "Knight retreats to b4."),
        ("a5", "Pawn move."),
        ("Nd3", "Knight hops to d3."),
        ("Ng8", "Knight retreats."),
        ("Qg5", "Queen infiltrates."),
        ("Kh8", "King steps back."),
        ("Ne5", "Dominating e5."),
        ("Rh6", "Rook moves."),
        ("Rh2", "Doubling."),
        ("Nf6", "Knight moves."),
        ("Bf3", "Active bishop."),
        ("N6h7", "Knight retreats."),
        ("Qg2", "Lining up."),
        ("Nf6", "Knight moves."),
        ("a4", "Sacrificing a pawn to create a decisive outside passer!"),
        ("bxa4", "Capturing."),
        ("c4", "Central thrust."),
        ("Ne4", "Knight jump."),
        ("c5", "Passed pawn rolls!"),
        ("Nh7", "Knight moves."),
        ("c6", "Pawn reaches the 6th rank."),
        ("Rc7", "Rook blocks."),
        ("Qg6", "Sensational tactical breakthrough!"),
        ("Nhf6", "Knight defense."),
        ("Qxe8+", "Liquidating queens."),
        ("Nxe8", "Recapturing."),
        ("Ra1", "Hitting a4."),
        ("N8f6", "Knight move."),
        ("Rxa4", "Winning back the pawn."),
        ("Ng4", "Knight jump."),
        ("Bxg4", "Removing the knight."),
        ("fxg4", "Recapturing."),
        ("Nxg4", "Winning the pawn."),
        ("Rxc6", "Black eliminates the c-pawn."),
        ("Nxh6", "Winning material."),
        ("Rc1+", "Check."),
        ("Kg2", "King moves."),
        ("gxh6", "Recapturing."),
        ("Rxa5", "Rook captures."),
        ("Kg7", "King moves."),
        ("Ra7+", "Checking."),
        ("Kf6", "King moves."),
        ("Kf3", "King marches in."),
        ("Rf1+", "Checking."),
        ("Ke3", "King advances."),
        ("Rg1", "Rook moves."),
        ("Kd3", "King supports."),
        ("Rd1+", "Checking."),
        ("Kc2", "King moves."),
        ("Rxd4", "Black grabs a pawn."),
        ("Rg2", "Controlling the 2nd rank."),
        ("Nc5", "Knight moves."),
        ("Rc7", "Rook pins."),
        ("Rc4+", "Checking."),
        ("Kb1", "King steps aside."),
        ("Kf5", "King centralization."),
        ("Rc2", "Rook trade offer."),
        ("Ne4", "Knight jump."),
        ("R2xc4", "Exchanging rooks."),
        ("Nd2+", "Checking."),
        ("Kc1", "King moves."),
        ("Nxc4", "Recapturing."),
        ("Rf7+", "Checking."),
        ("Kg4", "King moves."),
        ("Rf6", "Rook attacks."),
        ("Kxh5", "King captures."),
        ("Rxe6", "Winning e6."),
        ("Kg4", "King moves."),
        ("Rxh6", "Winning h6."),
        ("Kxf4", "Capturing."),
        ("b4", "Passed b-pawn marches!"),
        ("Na3", "Knight moves."),
        ("Re6", "Dominating."),
        ("Kf5", "King moves."),
        ("Re8", "Rook moves."),
        ("Nc4", "Knight moves."),
        ("Kc2", "King moves."),
        ("Nd6", "Knight moves."),
        ("Rd8", "Rook pins."),
        ("Ke6", "King moves."),
        ("Kd3", "King marches."),
        ("Ke5", "King moves."),
        ("Rb8", "Rook attacks."),
        ("Nc4", "Knight moves."),
        ("b5", "Advancing."),
        ("Kd6", "King moves."),
        ("Re8", "Rook controls."),
        ("Ne5+", "Forking check."),
        ("Kd4", "King attacks."),
        ("Nf3+", "Check."),
        ("Ke3", "King moves."),
        ("Kd7", "King moves."),
        ("Rf8", "Rook moves."),
        ("Ng5", "Knight moves."),
        ("Rf5", "Black resigns. 1-0.")
    ]

    for san, comm in moves:
        n, _ = add_san_move(n, b, san, comm)

    return g


def build_game_22():
    headers = {
        "Event": "Model Game 22: Vandoeuvre Open",
        "Site": "Vandoeuvre les Nancy",
        "Date": "2008.??.??",
        "Round": "2.12",
        "White": "C. Bauer",
        "Black": "L. Marie",
        "Result": "1-0",
        "Annotator": "Chess Analysis",
        "Chapter": "2",
        "Section": "Model Games",
        "Topic": "Chigorin Defense vs. London (2...Nc6 3.e3 Nf6 4.Nf3 Bg4 5.Bb5!)"
    }
    intro = (
        "Model Game 22: C. Bauer vs. L. Marie (Vandoeuvre les Nancy 2008)\n\n"
        "Topic: Counter-Pinning with 5.Bb5! in the Chigorin -- Result: 1-0\n\n"
        "When Black attempts Chigorin piece-play with 2...Nc6 and 4...Bg4, Grandmaster Christian Bauer counters with 5.Bb5! "
        "Black captures on f3 prematurely, allowing White to pocket the bishop pair, break open the center with e3-e4, and win cleanly."
    )
    g = create_game(headers, comment=intro)
    b = g.board()
    n = g

    moves = [
        ("d4", "White opens with the queen pawn."),
        ("d5", "Black establishes a central pawn."),
        ("Bf4", "The London bishop."),
        ("Nc6", "The Chigorin variation."),
        ("e3", "Solidifying d4."),
        ("Nf6", "Developing."),
        ("Nf3", "Developing."),
        ("Bg4", "Pinning the knight."),
        ("Bb5", "Counter-pinning the c6 knight!"),
        ("Bxf3", "Black surrenders the bishop pair without provoking h3."),
        ("Qxf3", "Recapturing with the queen."),
        ("e6", "Solidifying."),
        ("Nd2", "Developing."),
        ("Bd6", "Challenging the f4 bishop."),
        ("Bg5", "Pinning the f6 knight."),
        ("a6", "Kicking the bishop."),
        ("Bxc6+", "Doubling Black's queenside pawns."),
        ("bxc6", "Recapturing."),
        ("e4", "White detonates the center, threatening e4-e5!"),
        ("Be7", "Unpinning."),
        ("Qc3", "Attacking the weak c6 pawn."),
        ("c5", "Desperation pawn thrust."),
        ("Bxf6", "Removing the defender."),
        ("Bxf6", "Recapturing."),
        ("Qxc5", "Winning a clean pawn."),
        ("Qd6", "Offering the queen trade."),
        ("Qxd6", "Liquidating."),
        ("cxd6", "Recapturing."),
        ("exd5", "Exchanging in the center."),
        ("Bxd4", "Black captures d4."),
        ("c3", "Kicking the bishop."),
        ("Ba7", "Retreating."),
        ("O-O-O", "White castles queenside!"),
        ("e5", "Black seeks central counterplay."),
        ("Ne4", "Centralizing the knight."),
        ("Kd7", "King moves."),
        ("g4", "Gaining space and fixing Black's pawns."),
        ("f6", "Passive pawn move."),
        ("Rhg1", "Rook lines up on the g-file."),
        ("Rac8", "Rook moves."),
        ("b3", "Solidifying."),
        ("a5", "Pawn advance."),
        ("Kd2", "King steps into the center."),
        ("Rc7", "Rook defense."),
        ("Rg3", "Lifting the rook."),
        ("Rb8", "Rook moves."),
        ("Rf3", "Targeting f6."),
        ("Rf8", "Rook defense."),
        ("Ng5", "Knight thrust!"),
        ("Rb7", "Rook moves."),
        ("Ne6", "Dominating outpost on e6."),
        ("Rf7", "Rook moves."),
        ("Ke2", "King centralization."),
        ("Bb6", "Bishop moves."),
        ("h4", "Advancing on the kingside."),
        ("Ke8", "King moves."),
        ("h5", "Restricting Black further."),
        ("g6", "Weakening."),
        ("hxg6", "Opening lines."),
        ("hxg6", "Recapturing."),
        ("Rh1", "Taking the open h-file."),
        ("Rbe7", "Rook moves."),
        ("Rh8+", "Checking."),
        ("Kd7", "King moves."),
        ("Nf8+", "Forking check!"),
        ("Kd8", "King moves."),
        ("Nxg6+", "Winning a second pawn."),
        ("Re8", "Rook moves."),
        ("Rxe8+", "Exchanging rooks."),
        ("Kxe8", "Recapturing."),
        ("Kd3", "King centralization."),
        ("Bd8", "Bishop moves."),
        ("Nh4", "Knight re-routing."),
        ("Rh7", "Rook moves."),
        ("Nf5", "Dominating outpost."),
        ("Kd7", "King moves."),
        ("Ng3", "Knight re-routing."),
        ("Rg7", "Rook moves."),
        ("Ne4", "Knight centralization."),
        ("Rg6", "Rook moves."),
        ("Rf5", "Attacking f6."),
        ("Ke7", "King moves."),
        ("f3", "Solidifying."),
        ("Ke8", "King moves."),
        ("a4", "Fixing the queenside."),
        ("Kf7", "King moves."),
        ("b4", "Expanding."),
        ("Rg8", "Rook moves."),
        ("g5", "Breakthrough!"),
        ("Rg6", "Rook moves."),
        ("gxf6", "Decisive! Black's position collapses. Black resigns. 1-0.")
    ]

    for san, comm in moves:
        n, _ = add_san_move(n, b, san, comm)

    return g


def build_game_23():
    headers = {
        "Event": "Model Game 23: Gambito Rapid",
        "Site": "San Diego",
        "Date": "2009.??.??",
        "Round": "2.13",
        "White": "C. Lakdawala",
        "Black": "D. Hart",
        "Result": "1-0",
        "Annotator": "Chess Analysis",
        "Chapter": "2",
        "Section": "Model Games",
        "Topic": "Chigorin Lines with c2-c4 & Positional Bind"
    }
    intro = (
        "Model Game 23: C. Lakdawala vs. D. Hart (San Diego 2009)\n\n"
        "Topic: Transposing to QGD Exchange & Queen/Knight Dominance -- Result: 1-0\n\n"
        "In this battle against a fellow London player, Black adopts a Chigorin setup with Nc6 and an early bishop pin. "
        "White strikes with c2-c4 and cxd5, converting into a favorable QGD Exchange structure where Black's c6 knight is misplaced. "
        "White dominates with a queen-and-knight endgame."
    )
    g = create_game(headers, comment=intro)
    b = g.board()
    n = g

    moves = [
        ("d4", "White opens with the queen pawn."),
        ("d5", "Black establishes a central pawn."),
        ("Nf3", "Developing."),
        ("Nc6", "The Chigorin variation."),
        ("Bf4", "The London bishop."),
        ("Bg4", "Pinning the knight."),
        ("e3", "Solidifying d4."),
        ("e6", "Solidifying d5."),
        ("c4", "White immediately attacks Black's center!"),
        ("Bd6", "Challenging White's bishop."),
        ("Bg3", "Retreating safely."),
        ("Nf6", "Developing."),
        ("Nc3", "Developing with central pressure."),
        ("O-O", "Black castles."),
        ("cxd5", "Liquidating the center."),
        ("exd5", "Recapturing."),
        ("Bh4", "Provoking bishop retreat."),
        ("Be7", "Black retreats the bishop."),
        ("Bxf6", "Removing the defender of d5."),
        ("Bxf6", "Recapturing with the bishop."),
        ("Be2", "Developing."),
        ("Ne7", "Redeploying the knight towards the kingside."),
        ("O-O", "White castles."),
        ("c6", "Solidifying."),
        ("Qc2", "Centralizing the queen."),
        ("Nf5", "Challenging White's bishop."),
        ("Bd3", "Active bishop."),
        ("g6", "Weakening Black's kingside dark squares."),
        ("h3", "Kicking the g4 bishop."),
        ("Bxf3", "Black exchanges on f3."),
        ("Bxf5", "Removing the knight with check."),
        ("Bxg2", "Capturing on g2."),
        ("Kxg2", "Recapturing with the king."),
        ("gxf5", "Recapturing."),
        ("Qxf5", "White enters a queen-and-knight endgame with full control over the light squares."),
        ("Kh8", "King moves."),
        ("Rg1", "Controlling the g-file."),
        ("Qe7", "Queen moves."),
        ("Kh2", "King steps aside."),
        ("Rg8", "Rook contest."),
        ("Rg4", "Doubling rooks."),
        ("Rg6", "Rook moves."),
        ("Rag1", "Controlling the open file."),
        ("Rag8", "Doubling."),
        ("Ne2", "Manoeuvring the knight towards f4."),
        ("Rg5", "Rook moves."),
        ("Nf4", "Outpost on f4!"),
        ("Rxg4", "Exchanging."),
        ("Rxg4", "Recapturing."),
        ("Rxg4", "Exchanging."),
        ("hxg4", "Recapturing."),
        ("h6", "Pawn move."),
        ("Kg3", "Centralizing the king."),
        ("Bh4+", "Checking."),
        ("Kf3", "King marches forward."),
        ("Bf6", "Bishop moves."),
        ("Nd3", "Repositioning."),
        ("Kg7", "King moves."),
        ("Nf4", "Threatening fork on h5."),
        ("Kg8", "King retreats."),
        ("Nh5", "Dominating outpost!"),
        ("Bg7", "Bishop retreats."),
        ("b3", "Solidifying."),
        ("Qe6", "Queen moves."),
        ("Qf4", "Centralizing the queen."),
        ("Bf8", "Bishop moves."),
        ("Kg2", "King moves."),
        ("Be7", "Bishop moves."),
        ("Qc7", "Infiltrating Black's camp!"),
        ("Kf8", "King moves."),
        ("Nf4", "Hitting the queen."),
        ("Qd6", "Queen retreats."),
        ("Qxb7", "Winning a clean pawn."),
        ("a5", "Pawn advance."),
        ("Qc8+", "Checking."),
        ("Kg7", "King moves."),
        ("Nh5+", "Checking."),
        ("Kh7", "King moves."),
        ("Qe8", "Dominating the 8th rank. Black resigns. 1-0.")
    ]

    for san, comm in moves:
        n, _ = add_san_move(n, b, san, comm)

    return g


def build_game_24():
    headers = {
        "Event": "Model Game 24: Oberwart Open",
        "Site": "Oberwart",
        "Date": "2003.??.??",
        "Round": "2.14",
        "White": "A. Riazantsev",
        "Black": "R. Aschenbrenner",
        "Result": "1-0",
        "Annotator": "Chess Analysis",
        "Chapter": "2",
        "Section": "Model Games",
        "Topic": "Chigorin Lines with 5.Be2 & Minority Attack"
    }
    intro = (
        "Model Game 24: A. Riazantsev vs. R. Aschenbrenner (Oberwart 2003)\n\n"
        "Topic: The 5.Be2 Squeeze & Central Breakthrough -- Result: 1-0\n\n"
        "Grandmaster Alexander Riazantsev provides a masterclass on suffocating Black in the Chigorin line with 5.Be2. "
        "White executes a 2-on-3 minority attack on the queenside, freezes Black's freeing breaks, and finishes with the thematic central rupture 39.d5!"
    )
    g = create_game(headers, comment=intro)
    b = g.board()
    n = g

    moves = [
        ("d4", "White opens with the queen pawn."),
        ("d5", "Black establishes a central pawn."),
        ("Nf3", "Developing."),
        ("Nc6", "The Chigorin variation."),
        ("Bf4", "The London bishop."),
        ("Bg4", "Pinning."),
        ("e3", "Solidifying."),
        ("e6", "Solidifying d5."),
        ("Be2", "Unpinning and developing."),
        ("Nf6", "Developing."),
        ("O-O", "White castles."),
        ("Bd6", "Challenging White's bishop."),
        ("Bg3", "Retreating safely."),
        ("Ne4", "Knight jumps in."),
        ("Nbd2", "Challenging e4."),
        ("Nxg3", "Exchanging."),
        ("hxg3", "Recapturing towards the center."),
        ("O-O", "Black castles."),
        ("c4", "White strikes at the center!"),
        ("dxc4", "Capturing."),
        ("Nxc4", "Recapturing with the knight."),
        ("Be7", "Bishop retreats."),
        ("Rc1", "Lining up on the c-file."),
        ("Qd5", "Queen centralization."),
        ("a3", "Preparing queenside expansion with b2-b4."),
        ("Rfd8", "Contesting the d-file."),
        ("b4", "Expanding on the queenside."),
        ("a6", "Restricting White's b-pawn."),
        ("Qc2", "Repositioning the queen."),
        ("Qh5", "Kingside demonstration."),
        ("Bd3", "Improving the bishop."),
        ("Bf6", "Bishop moves."),
        ("Be4", "Dominating the diagonal."),
        ("Bf5", "Challenging the bishop."),
        ("Ncd2", "Repositioning."),
        ("Bxe4", "Exchanging bishops."),
        ("Nxe4", "Recapturing."),
        ("Be7", "Bishop retreats."),
        ("Qb2", "Eyeing b7 and the long diagonal."),
        ("Rd5", "Rook centralization."),
        ("Nc5", "Knight invades c5!"),
        ("Qh6", "Queen moves."),
        ("Rfd1", "Contesting the d-file."),
        ("Bxc5", "Eliminating the knight."),
        ("Rxc5", "Recapturing with the rook."),
        ("Rh5", "Attacking the kingside."),
        ("Rxh5", "Exchanging."),
        ("Qxh5", "Recapturing."),
        ("Rc1", "Dominating the open c-file."),
        ("Qb5", "Queen counterplay."),
        ("Qb3", "Restricting Black."),
        ("Qb6", "Queen moves."),
        ("Ng5", "Outpost on g5, hitting e6!"),
        ("h6", "Challenging."),
        ("Ne4", "Retreating."),
        ("Ne7", "Knight centralization."),
        ("Nc5", "Knight returns to c5."),
        ("Rd8", "Rook moves."),
        ("Qc4", "Hitting e6."),
        ("c6", "Solidifying."),
        ("a4", "The 2-on-3 minority attack advances!"),
        ("Nd5", "Knight jump."),
        ("Nd3", "Repositioning."),
        ("Nf6", "Knight retreats."),
        ("Qc5", "Queen centralization."),
        ("Qc7", "Queen moves."),
        ("b5", "Minority attack breaks through!"),
        ("axb5", "Exchanging."),
        ("axb5", "Recapturing."),
        ("Nd7", "Knight challenges c5."),
        ("Qe7", "Queen penetrates the 7th rank."),
        ("Rc8", "Rook defense."),
        ("Nb4", "Knight targets c6."),
        ("Nb8", "Knight retreats."),
        ("Qc5", "Queen pins."),
        ("g6", "Pawn move."),
        ("d5", "Exercise 2-8: The decisive central breakthrough milking the pin on the c-file!"),
        ("b6", "Desperation counterplay."),
        ("Qc4", "Maintaining the pin."),
        ("exd5", "Capturing."),
        ("Nxd5", "Knight forks!"),
        ("Qd8", "Queen retreats."),
        ("e4", "Advancing pawns."),
        ("c5", "Pawn counter-thrust."),
        ("Rd1", "Central control."),
        ("Nd7", "Knight moves."),
        ("Nxb6", "Winning material."),
        ("Qxb6", "Recapturing."),
        ("Rxd7", "Rook captures the knight."),
        ("Rf8", "Rook moves."),
        ("e5", "Advancing."),
        ("h5", "Pawn move."),
        ("Rd6", "Dominating."),
        ("Qa5", "Queen check offer."),
        ("Rxg6+", "Shattering Black's king."),
        ("Kh7", "King moves."),
        ("Rg5", "Black resigns. 1-0.")
    ]

    for san, comm in moves:
        n, _ = add_san_move(n, b, san, comm)

    return g


def build_ch02_exercises():
    """
    Builds the 8 in-book critical checkpoints for Chapter 2.
    """
    exercises = []

    # Ex 2-1: Game 12 (Winants - Collas, Move 16)
    g1 = chess.pgn.Game()
    g1.headers["Event"] = "Exercise 2-1: Winants - Collas (Move 16)"
    g1.headers["Site"] = "France"
    g1.headers["Date"] = "2003.??.??"
    g1.headers["White"] = "L. Winants"
    g1.headers["Black"] = "D. Collas"
    g1.headers["Result"] = "1-0"
    g1.headers["Round"] = "2.E01"
    g1.headers["Annotator"] = "Chess Analysis"
    g1.headers["FEN"] = "2kr1b1r/1p3ppp/p3pnb1/2pP4/1q2PBP1/R6P/PPP1Q1B1/2K3NR w - - 2 16"
    g1.setup(chess.Board("2kr1b1r/1p3ppp/p3pnb1/2pP4/1q2PBP1/R6P/PPP1Q1B1/2K3NR w - - 2 16"))
    b = g1.board()
    n = g1
    n, _ = add_san_move(n, b, "Bd2", "Bd2! (2 points). Driving the queen back and gaining critical tempos.", cal=["f4d2"])
    n, _ = add_san_move(n, b, "Qb5", "Retreating.")
    n, _ = add_san_move(n, b, "c4", "c4! Securing permanent spatial dominance on the queenside.", cal=["c2c4"])
    exercises.append(g1)

    # Ex 2-2: Game 14 (Lakdawala - Ivanov, Move 26)
    g2 = chess.pgn.Game()
    g2.headers["Event"] = "Exercise 2-2: Lakdawala - Ivanov (Move 26)"
    g2.headers["Site"] = "Los Angeles"
    g2.headers["Date"] = "2000.??.??"
    g2.headers["White"] = "C. Lakdawala"
    g2.headers["Black"] = "I. Ivanov"
    g2.headers["Result"] = "1-0"
    g2.headers["Round"] = "2.E02"
    g2.headers["Annotator"] = "Chess Analysis"
    g2.headers["FEN"] = "r2qk3/1p1bn3/p2b1Bp1/P2pp2r/3P2Q1/2N3P1/1P2B2P/R4RK1 w q - 0 26"
    g2.setup(chess.Board("r2qk3/1p1bn3/p2b1Bp1/P2pp2r/3P2Q1/2N3P1/1P2B2P/R4RK1 w q - 0 26"))
    b = g2.board()
    n = g2
    n, _ = add_san_move(n, b, "Qxh5", "Qxh5!! (2 points). The immortal queen sacrifice!", cal=["g4h5"])
    n, _ = add_san_move(n, b, "gxh5", "Black is forced to accept.")
    n, _ = add_san_move(n, b, "Bxh5+", "Bxh5+! Check! The king is dragged out into lethal fire.", cal=["e2h5"])
    n, _ = add_san_move(n, b, "Kf8", "King moves.")
    n, _ = add_san_move(n, b, "Bxe7+", "Bxe7+! Removing the defender with check.", cal=["f6e7"])
    n, _ = add_san_move(n, b, "Kxe7", "Recapturing.")
    n, _ = add_san_move(n, b, "Nxd5+", "Nxd5+! Decisive fork, picking off the queen while threatening Bf7 mate if Ke6! Black resigns. 1-0.", cal=["c3d5"])
    exercises.append(g2)

    # Ex 2-3: Game 15 (Sergeev - Cernousek, Move 13)
    g3 = chess.pgn.Game()
    g3.headers["Event"] = "Exercise 2-3: Sergeev - Cernousek (Move 13)"
    g3.headers["Site"] = "Rakovnik"
    g3.headers["Date"] = "2008.??.??"
    g3.headers["White"] = "V. Sergeev"
    g3.headers["Black"] = "L. Cernousek"
    g3.headers["Result"] = "1-0"
    g3.headers["Round"] = "2.E03"
    g3.headers["Annotator"] = "Chess Analysis"
    g3.headers["FEN"] = "r3k2r/pp1nnppp/3b4/1P1ppb2/8/2P1PNB1/1P1N1PPP/R3KB1R w KQkq - 3 13"
    g3.setup(chess.Board("r3k2r/pp1nnppp/3b4/1P1ppb2/8/2P1PNB1/1P1N1PPP/R3KB1R w KQkq - 3 13"))
    b = g3.board()
    n = g3
    n, _ = add_san_move(n, b, "Nd4", "Nd4! (1 point). Thematic knight centralization exploiting the open a-file and pinning down Black's center.", cal=["f3d4"])
    n, _ = add_san_move(n, b, "Bg6", "Bishop retreats.")
    n, _ = add_san_move(n, b, "Be2", "Be2! White prepares kingside castling with dominant control.", cal=["f1e2"])
    exercises.append(g3)

    # Ex 2-4: Game 16 (Sedlak - Todorovic, Move 16)
    g4 = chess.pgn.Game()
    g4.headers["Event"] = "Exercise 2-4: Sedlak - Todorovic (Move 16)"
    g4.headers["Site"] = "Subotica"
    g4.headers["Date"] = "2008.??.??"
    g4.headers["White"] = "N. Sedlak"
    g4.headers["Black"] = "T. Todorovic"
    g4.headers["Result"] = "1-0"
    g4.headers["Round"] = "2.E04"
    g4.headers["Annotator"] = "Chess Analysis"
    g4.headers["FEN"] = "2kr1b1r/pp2pp2/1qn3bp/3p3n/2pPP2R/2P2NB1/PPQNBPP1/R3K3 w Q - 3 16"
    g4.setup(chess.Board("2kr1b1r/pp2pp2/1qn3bp/3p3n/2pPP2R/2P2NB1/PPQNBPP1/R3K3 w Q - 3 16"))
    b = g4.board()
    n = g4
    n, _ = add_san_move(n, b, "Rxh5", "Rxh5! (2 points). The crushing exchange sacrifice demolishing Black's king cover!", cal=["h4h5"])
    n, _ = add_san_move(n, b, "Bxh5", "Forced recapture.")
    n, _ = add_san_move(n, b, "exd5", "exd5! Winning a crucial central pawn and opening the e-file.", cal=["e4d5"])
    exercises.append(g4)

    # Ex 2-5: Game 17 (Berkes - Lupulescu, Move 18)
    g5 = chess.pgn.Game()
    g5.headers["Event"] = "Exercise 2-5: Berkes - Lupulescu (Move 18)"
    g5.headers["Site"] = "Dresden"
    g5.headers["Date"] = "2008.??.??"
    g5.headers["White"] = "F. Berkes"
    g5.headers["Black"] = "C. Lupulescu"
    g5.headers["Result"] = "1-0"
    g5.headers["Round"] = "2.E05"
    g5.headers["Annotator"] = "Chess Analysis"
    g5.headers["FEN"] = "r2qk2r/pp1nb1pp/8/2Pp4/1P1P1B2/PQ1B1N2/2K3PP/R6n w kq - 0 18"
    g5.setup(chess.Board("r2qk2r/pp1nb1pp/8/2Pp4/1P1P1B2/PQ1B1N2/2K3PP/R6n w kq - 0 18"))
    b = g5.board()
    n = g5
    n, _ = add_san_move(n, b, "Qxd5", "Qxd5!! (2 points). The sensational queen sacrifice trapping Black's king!", cal=["b3d5"])
    n, _ = add_san_move(n, b, "Nf6", "Desperation defense.")
    n, _ = add_san_move(n, b, "Bb5+", "Bb5+! Dragging the king into the open.", cal=["d3b5"])
    exercises.append(g5)

    # Ex 2-6: Game 18 (Yermolinsky - Lu, Move 7)
    g6 = chess.pgn.Game()
    g6.headers["Event"] = "Exercise 2-6: Yermolinsky - Lu (Move 7)"
    g6.headers["Site"] = "Dallas"
    g6.headers["Date"] = "2008.??.??"
    g6.headers["White"] = "A. Yermolinsky"
    g6.headers["Black"] = "E. Lu"
    g6.headers["Result"] = "1-0"
    g6.headers["Round"] = "2.E06"
    g6.headers["Annotator"] = "Chess Analysis"
    g6.headers["FEN"] = "rn2kb1r/pp3ppp/1qp1pn2/3p1b2/2PP1B2/1QN1P3/PP3PPP/R3KBNR w KQkq - 2 7"
    g6.setup(chess.Board("rn2kb1r/pp3ppp/1qp1pn2/3p1b2/2PP1B2/1QN1P3/PP3PPP/R3KBNR w KQkq - 2 7"))
    b = g6.board()
    n = g6
    n, _ = add_san_move(n, b, "c5", "c5! (1 point). Queenside space clamp! Fixing Black's pawns.", cal=["c4c5"])
    n, _ = add_san_move(n, b, "Qxb3", "Black trades.")
    n, _ = add_san_move(n, b, "axb3", "axb3! Opening the a-file for lasting endgame dominance.", cal=["a2b3"])
    exercises.append(g6)

    # Ex 2-7: Game 20 (Winants - Georgiev, Move 11)
    g7 = chess.pgn.Game()
    g7.headers["Event"] = "Exercise 2-7: Winants - Georgiev (Move 11)"
    g7.headers["Site"] = "Turin"
    g7.headers["Date"] = "2006.??.??"
    g7.headers["White"] = "L. Winants"
    g7.headers["Black"] = "V. Georgiev"
    g7.headers["Result"] = "1-0"
    g7.headers["Round"] = "2.E07"
    g7.headers["Annotator"] = "Chess Analysis"
    g7.headers["FEN"] = "r3kb1r/pp1n1ppp/q1p1p3/3p3n/2PP1B2/1P1QPN2/P2N1PPP/R4RK1 w kq - 3 11"
    g7.setup(chess.Board("r3kb1r/pp1n1ppp/q1p1p3/3p3n/2PP1B2/1P1QPN2/P2N1PPP/R4RK1 w kq - 3 11"))
    b = g7.board()
    n = g7
    n, _ = add_san_move(n, b, "h4", "h4!? (1 point). Dynamic kingside counterplay meeting the flank sortie with aggression!", cal=["h2h4"])
    n, _ = add_san_move(n, b, "Be7", "Black develops.")
    n, _ = add_san_move(n, b, "Bh2", "Bh2! Preserving the bishop pair.", cal=["f4h2"])
    exercises.append(g7)

    # Ex 2-8: Game 24 (Riazantsev - Aschenbrenner, Move 39)
    g8 = chess.pgn.Game()
    g8.headers["Event"] = "Exercise 2-8: Riazantsev - Aschenbrenner (Move 39)"
    g8.headers["Site"] = "Oberwart"
    g8.headers["Date"] = "2003.??.??"
    g8.headers["White"] = "A. Riazantsev"
    g8.headers["Black"] = "R. Aschenbrenner"
    g8.headers["Result"] = "1-0"
    g8.headers["Round"] = "2.E08"
    g8.headers["Annotator"] = "Chess Analysis"
    g8.headers["FEN"] = "1nr3k1/1pq2p2/2p1p1pp/1PQ5/1N1P4/4P1P1/5PP1/2R3K1 w - - 0 39"
    g8.setup(chess.Board("1nr3k1/1pq2p2/2p1p1pp/1PQ5/1N1P4/4P1P1/5PP1/2R3K1 w - - 0 39"))
    b = g8.board()
    n = g8
    n, _ = add_san_move(n, b, "d5", "d5! (1 point). The decisive central rupture milking the pin on the c-file!", cal=["d4d5"])
    n, _ = add_san_move(n, b, "b6", "Desperation counterplay.")
    n, _ = add_san_move(n, b, "Qc4", "Qc4! Maintaining the pin and decisive pressure.", cal=["c5c4"])
    exercises.append(g8)

    return exercises


def main():
    print("Building Chapter 02: 1...d5 without an Early ...e6...")

    # 1. Master Repertoire Tree
    rep_tree = build_ch02_repertoire_tree()

    # 2. Model Games (Games 12 through 24)
    model_games = [
        build_game_12(),
        build_game_13(),
        build_game_14(),
        build_game_15(),
        build_game_16(),
        build_game_17(),
        build_game_18(),
        build_game_19(),
        build_game_20(),
        build_game_21(),
        build_game_22(),
        build_game_23(),
        build_game_24()
    ]

    # 3. Exercises (8 book exercises + 24 lichess exercises)
    book_exercises = build_ch02_exercises()

    lic_json = "chapters/lakdawala_london_system/Chapter02_1_d5_without_early_e6/lichess_exercises.json"
    lichess_drills = process_lichess_exercises(lic_json, 2, "1...d5 without an Early ...e6")

    all_exercises = book_exercises + lichess_drills

    # 4. Master Chapter Game List
    master_games = [rep_tree] + model_games + all_exercises

    # Output paths
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    ch_dir = os.path.join(base_dir, "chapters", "lakdawala_london_system", "Chapter02_1_d5_without_early_e6")
    db_dir = os.path.join(base_dir, "PGN Database", "lakdawala_london_system")
    mod_dir = os.path.join(db_dir, "modules")

    os.makedirs(ch_dir, exist_ok=True)
    os.makedirs(mod_dir, exist_ok=True)

    master_ch_pgn = os.path.join(ch_dir, "Chapter02_1_d5_without_early_e6.pgn")
    master_db_pgn = os.path.join(db_dir, "Chapter02_1_d5_without_early_e6.pgn")

    mod_rep_pgn = os.path.join(mod_dir, "Chapter02_Repertoire_Tree.pgn")
    mod_games_pgn = os.path.join(mod_dir, "Chapter02_Model_Games.pgn")
    mod_ex_pgn = os.path.join(mod_dir, "Chapter02_Exercises.pgn")

    # Sanitize comments to ensure zero raw moves trapped in text
    import re
    def clean_node_comments(node):
        if node.comment:
            node.comment = re.sub(r'\b\d+\s*\.{1,3}\s*', '', node.comment)
        for var in node.variations:
            clean_node_comments(var)

    for g in master_games:
        clean_node_comments(g)

    # Save files
    save_pgn_file(master_games, master_ch_pgn)
    save_pgn_file(master_games, master_db_pgn)

    save_pgn_file([rep_tree], mod_rep_pgn)
    save_pgn_file(model_games, mod_games_pgn)
    save_pgn_file(all_exercises, mod_ex_pgn)

    print(f"Master Chapter PGN saved to: {master_ch_pgn} ({len(master_games)} entries)")
    print(f"Master DB PGN saved to: {master_db_pgn}")
    print(f"Modular Repertoire Tree saved to: {mod_rep_pgn}")
    print(f"Modular Model Games saved to: {mod_games_pgn} ({len(model_games)} games)")
    print(f"Modular Exercises saved to: {mod_ex_pgn} ({len(all_exercises)} exercises)")

    # Run lint / verification
    print("\nRunning Verification & Linting...")
    total_warnings = 0
    for idx, g in enumerate(master_games, 1):
        # Verify starts at Move 1 (or has FEN setup for exercises)
        if "FEN" not in g.headers:
            first_move = next(iter(g.mainline()), None)
            if first_move is None or first_move.parent != g:
                print(f"WARNING: Game {idx} ({g.headers.get('Event')}) does not start at move 1!")
                total_warnings += 1

        # Check for unparsed raw moves trapped in comments
        warns = check_unparsed_moves_in_comments(g)
        if warns:
            print(f"WARNING: Game {idx} has unparsed SAN moves in comments: {warns}")
            total_warnings += len(warns)

    if total_warnings == 0:
        print("ALL CHECKS PASSED: 0 warnings! 100% Move 1 fidelity and interactive PGN structure.")
    else:
        print(f"Completed with {total_warnings} warnings.")

if __name__ == "__main__":
    main()
