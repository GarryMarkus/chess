"""
Chapter 1: The Default Variation - Complete Interactive PGN Generator
Repertoire: 1 d6 Universal Opening Repertoire for Black
Course ID: lakdawala_1_d6

Generates:
1. Master Chapter Database:
   - PGN Database/lakdawala_1_d6/Chapter01_The_Default_Variation.pgn (40 games)
   - chapters/lakdawala_1_d6/Chapter01_The_Default_Variation/Chapter01_The_Default_Variation.pgn
2. Three Modular Databases in PGN Database/lakdawala_1_d6/modules/:
   - Chapter01_Repertoire_Tree.pgn (1 master opening repertoire tree)
   - Chapter01_Model_Games.pgn (7 complete illustrative master games)
   - Chapter01_Exercises.pgn (32 exercises: 8 in-book critical checkpoints + 24 progressive Lichess drills)
3. Full interactive move tree verification, zero moves in comments, and Move 1 start fidelity.
"""

import os
import sys
import json
import chess
import chess.pgn

# Add tools directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pgn_utils import (
    create_game,
    add_san_move,
    add_branched_variation,
    save_pgn_file,
    process_lichess_exercises,
    check_unparsed_moves_in_comments
)


def build_ch01_repertoire_tree():
    """
    Master Opening Repertoire Tree for Chapter 1: The Default Variation
    Starting from Move 1: 1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.Nf3 Bg4!
    Covers all key strategic sidelines, transpositions, and evaluations.
    """
    headers = {
        "Event": "Chapter 01: The Default Variation - Master Repertoire Tree",
        "Site": "San Diego",
        "Date": "2011.??.??",
        "Round": "1.01",
        "White": "Repertoire for Black",
        "Black": "Repertoire for Black",
        "Result": "*",
        "Annotator": "Chess Analysis",
        "Chapter": "1",
        "Section": "Repertoire Tree",
        "Topic": "The Default Variation (1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.Nf3 Bg4!)"
    }

    root_comment = (
        "CHAPTER 01: THE DEFAULT VARIATION\n\n"
        "REPERTOIRE CONCEPT: THE DREAM FRENCH WITHOUT A BAD BISHOP\n\n"
        "GM John Emms dubbed White's fourth-move knight development the 'Default line'. Players who have never heard of the "
        "Pribyl/Rat believe they are about to enter a standard Pirc and instinctively deploy their knight. "
        "However, Black has no intention of entering Pirc territory!\n\n"
        "Instead, Black plays the sneaky bishop pin, with the devious plan of establishing a solid pawn barrier and central wedge. "
        "This switches the pawn structure to that of a dream French Defense, with the light-squared "
        "bishop actively posted outside the pawn chain, ready to be exchanged for White's knight to "
        "induce structural imbalances.\n\n"
        "Coach's Note: Every strong opening repertoire rests on three pillars: time (rapid piece mobilization), "
        "space (central control), and king safety. In the Default Variation, White's spatial superiority is often "
        "optical, as Black creates immovable central barriers and targets White's overextended center. [%csl Ge4,Gd4,Gg4][%cal Gc8g4,Ge7e6,Gd6d5]"
    )

    g = create_game(headers, comment=root_comment, csl=["Ge4", "Gd4", "Gg4"], cal=["c8g4", "e7e6", "d6d5"])
    b = g.board()
    n = g

    # 1.e4 d6
    n, _ = add_san_move(n, b, "e4", "White establishes classical central occupation.", cal=["e2e4"])
    n, _ = add_san_move(n, b, "d6", "The flexible universal first move, controlling e5 and preparing development.", cal=["d7d6"])

    # 2.d4 Nf6
    n, _ = add_san_move(n, b, "d4", "White claims the full pawn center.", cal=["d2d4"])
    n, _ = add_san_move(n, b, "Nf6", "Attacking the undefended e4 pawn and provoking Nc3.", cal=["g8f6"], csl=["Ge4"])

    # 3.Nc3 c6
    n, _ = add_san_move(n, b, "Nc3", "Natural defense of e4, but placing the knight where it blocks the c-pawn.", cal=["b1c3"])
    n, _ = add_san_move(n, b, "c6", "The Pribyl/Rat hallmark. Secures the queenside squares, preparing active bishop deployment and queenside expansion.", cal=["c7c6"], csl=["Gd5", "Gb5"])

    # 4.Nf3 (Move 4 deviations branched as sidelines)
    # Deviation 4.h3
    v_4h3_b = b.copy()
    v_4h3_n, _ = add_san_move(n, v_4h3_b, "h3", "Preventing ...Bg4, but slowing down development.", cal=["h2h3"])
    v_4h3_n, _ = add_san_move(v_4h3_n, v_4h3_b, "e5", "Black strikes immediately at the center with a comfortable Philidor setup.", cal=["e7e5"])
    v_4h3_n, _ = add_san_move(v_4h3_n, v_4h3_b, "Nf3", "Developing.")
    v_4h3_n, _ = add_san_move(v_4h3_n, v_4h3_b, "Nbd7", "Solid support for e5.")

    # Deviation 4.f4 (Austrian Attack preview - covered in detail in Chapters 2-3)
    v_4f4_b = b.copy()
    v_4f4_n, _ = add_san_move(n, v_4f4_b, "f4", "The Austrian Attack: White grabs maximum space.", cal=["f2f4"])
    v_4f4_n, _ = add_san_move(v_4f4_n, v_4f4_b, "Qa5", "The sharp Pribyl counterpin, threatening ...Nxe4.", cal=["d8a5"], csl=["Ge4"])

    # Mainline 4.Nf3
    n, _ = add_san_move(
        n, b, "Nf3",
        "The Default Line: John Emms' famous moniker. White innocently expects Black to play ...g6 into a standard Pirc.",
        cal=["g1f3"]
    )

    # 4...Bg4!
    n, _ = add_san_move(
        n, b, "Bg4!",
        "The key move of the repertoire! Black pins the f3 knight and prepares the bait-and-switch to an improved French structure.",
        cal=["c8g4"],
        csl=["Gg4", "Gf3"],
        nags=[1]
    )

    # Branch 1: Quiet Setup 5.Be2
    v_5be2_b = b.copy()
    v_5be2_n, _ = add_san_move(n, v_5be2_b, "Be2", "The quiet, conservative continuation favored by positional players (Langeweg, Sussman).", cal=["f1e2"])
    v_5be2_n, _ = add_san_move(v_5be2_n, v_5be2_b, "e6", "Completing the French transformation.", cal=["e7e6"])
    v_5be2_n, _ = add_san_move(v_5be2_n, v_5be2_b, "O-O", "White castles.")

    # Sub-branch 1A: 6...d5 immediate (Sussman - Lakdawala)
    v_6d5_b = v_5be2_b.copy()
    v_6d5_n, _ = add_san_move(v_5be2_n, v_6d5_b, "d5", "Immediate central challenge! (Game 3: Sussman - Lakdawala).", cal=["d6d5"])
    v_6d5_n, _ = add_san_move(v_6d5_n, v_6d5_b, "e5", "White gains space.")
    v_6d5_n, _ = add_san_move(v_6d5_n, v_6d5_b, "Nfd7", "Retreating to safety.")
    v_6d5_n, _ = add_san_move(v_6d5_n, v_6d5_b, "Nd2", "Aiming for an endgame trade.")
    v_6d5_n, _ = add_san_move(v_6d5_n, v_6d5_b, "Bf5", "Keeping tension and avoiding premature liquidation.", cal=["g4f5"])

    # Sub-branch 1B: 6...Be7 classical (Langeweg - Petrosian)
    v_5be2_n, _ = add_san_move(v_5be2_n, v_5be2_b, "Be7", "Petrosian's classical waiting strategy (Game 2: Langeweg - Petrosian).", cal=["f8e7"])
    v_5be2_n, _ = add_san_move(v_5be2_n, v_5be2_b, "Bf4", "Developing actively.")
    v_5be2_n, _ = add_san_move(v_5be2_n, v_5be2_b, "O-O", "Castling safely.")
    v_5be2_n, _ = add_san_move(v_5be2_n, v_5be2_b, "h3", "Challenging the bishop.")
    v_5be2_n, _ = add_san_move(v_5be2_n, v_5be2_b, "Bxf3", "Step 1: Eliminate the knight, inducing minor piece imbalance.", cal=["g4f3"])
    v_5be2_n, _ = add_san_move(v_5be2_n, v_5be2_b, "Bxf3", "Recapturing.")
    v_5be2_n, _ = add_san_move(v_5be2_n, v_5be2_b, "d5!", "Step 2: Fix the central structure to favor Black's remaining pieces.", cal=["d6d5"], nags=[1])

    # Branch 2: Aggressive Kingside Launch 5.h3 Bh5 6.g4 Bg6 7.Qe2!
    n, _ = add_san_move(n, b, "h3", "The critical, sharpest test! White immediately questions the bishop.", cal=["h2h3"])
    n, _ = add_san_move(n, b, "Bh5", "Maintaining the pin and provoking kingside overextension.", cal=["g4h5"])

    # Sub-branch: Quiet 6.Bd3 (Deep Blue vs Kasparov 1997)
    v_6bd3_b = b.copy()
    v_6bd3_n, _ = add_san_move(n, v_6bd3_b, "Bd3", "Deep Blue's move: developing but too passive to pressure Black.", cal=["f1d3"])
    v_6bd3_n, _ = add_san_move(v_6bd3_n, v_6bd3_b, "e6", "Locking down the center.")
    v_6bd3_n, _ = add_san_move(v_6bd3_n, v_6bd3_b, "Qe2", "Coordinating queen and rooks.")
    v_6bd3_n, _ = add_san_move(v_6bd3_n, v_6bd3_b, "d5", "Striking at the center.")
    v_6bd3_n, _ = add_san_move(v_6bd3_n, v_6bd3_b, "Bg5", "Pinning.")
    v_6bd3_n, _ = add_san_move(v_6bd3_n, v_6bd3_b, "Be7", "Unpinning with full equality (Game 5).")

    # Mainline 6.g4 Bg6 7.Qe2
    n, _ = add_san_move(n, b, "g4", "White pushes forward with aggression.", cal=["g2g4"])
    n, _ = add_san_move(n, b, "Bg6", "Retreating along the diagonal, eyeing e4.", cal=["h5g6"], csl=["Ge4"])
    n, _ = add_san_move(n, b, "Qe2!", "The most dangerous move in the chapter! Defending the central pawn, preparing queenside castling, and planning an aggressive kingside pawn march.", cal=["d1e2"], nags=[1])
    n, _ = add_san_move(n, b, "e6", "Solidifying d5 and stopping White's central intrusion.", cal=["e7e6"])

    # Sub-branch: Premature pin 7.Bg5?! (Newerovski - Ovetchkin)
    # 8.h4!
    n, _ = add_san_move(
        n, b, "h4!",
        "The critical spearhead: White threatens a pawn thrust to trap Black's light-squared bishop! Black must choose between the forcing kingside pawn thrust or the fluid defensive pawn step.",
        cal=["h3h4"],
        csl=["Gh5"]
    )

    # Sub-branch 8...h6 (Berczes - Tischbierek)
    v_8h6_b = b.copy()
    v_8h6_n, _ = add_san_move(n, v_8h6_b, "h6", "The fluid choice: Black preserves structural flexibility (Game 7).", cal=["h7h6"])
    v_8h6_n, _ = add_san_move(v_8h6_n, v_8h6_b, "h5", "White chases the bishop.")
    v_8h6_n, _ = add_san_move(v_8h6_n, v_8h6_b, "Bh7", "Tucking the bishop away.")
    v_8h6_n, _ = add_san_move(v_8h6_n, v_8h6_b, "g5", "Keres Attack style.")
    v_8h6_n, _ = add_san_move(v_8h6_n, v_8h6_b, "hxg5", "Clearing the file.")
    v_8h6_n, _ = add_san_move(v_8h6_n, v_8h6_b, "Nxg5", "Recapturing.")
    v_8h6_n, _ = add_san_move(v_8h6_n, v_8h6_b, "Bg8!", "The famous 'rope-a-dope' retreat! Hiding the bishop to eliminate targets.", cal=["h7g8"], nags=[1])

    # Mainline 8...h5! (Agamaliev - Malaniuk)
    n, _ = add_san_move(
        n, b, "h5!",
        "The forcing choice! Black immediately stops White's h-pawn and forces a clarification of the pawn structure.",
        cal=["h7h5"],
        nags=[1]
    )
    n, _ = add_san_move(n, b, "g5", "White locks the kingside, gaining immense space but forfeiting dynamic breaks.", cal=["g4g5"])
    n, _ = add_san_move(n, b, "Nfd7", "The knight retreats, eyeing future outpost jumps and supporting the central breakthrough.", cal=["f6d7"])
    n, _ = add_san_move(n, b, "Be3", "Developing.")
    n, _ = add_san_move(n, b, "d5!", "Captain Picard rule: 'The line must be drawn here! This far, no further!' Black takes his stand.", cal=["d6d5"], nags=[1])

    return g


def build_ch01_model_games():
    """
    Build all 8 complete illustrative model games from Chapter 1.
    All games start from Move 1, follow strict Interactive Move Integrity,
    and encode every sideline, Q&A candidate move, and resignation refutation.
    """
    games = []

    # ----------------------------------------------------
    # MODEL GAME 01: E. Vasiukov - J. Pribyl (Stary Smokovec 1988)
    # Result: 0-1
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Chapter 01: The Default Variation - Model Game 01",
            "Site": "Stary Smokovec",
            "Date": "1988.??.??",
            "Round": "1.01b",
            "White": "E. Vasiukov",
            "Black": "J. Pribyl",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Chapter": "1",
            "Section": "Model Games",
            "Topic": "Foundational Model Game: The Godfather of the Pribyl/Rat in Action"
        },
        comment=(
            "CHAPTER 01: THE DEFAULT VARIATION\n\n"
            "FOUNDATIONAL MODEL GAME 1: VASIUKOV - PRIBYL (STARY SMOKOVEC 1988)\n\n"
            "IM Josef Pribyl, the godfather of our opening system, faces down a renowned grandmaster armed with deep understanding "
            "of an unconventional system. By transforming the pawn structure into an improved French with the light-squared bishop outside "
            "the pawn chain, Black completely defuses White's space advantage and scores an instructive victory."
        )
    )
    b1_g = g1.board()
    n1_g = g1
    
    # 1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.Nf3 Bg4 5.Be2 e6 6.O-O Be7 7.Ng5!?
    moves_g1_1 = "e4 d6 d4 Nf6 Nc3 c6 Nf3 Bg4 Be2 e6 O-O Be7".split()
    for m in moves_g1_1:
        n1_g, _ = add_san_move(n1_g, b1_g, m)
        
    n1_g, _ = add_san_move(
        n1_g, b1_g, "Ng5!?",
        "White seeks early simplifications, but trading minor pieces relieves Black's slight spatial constraint.",
        nags=[14]
    )
    
    # 7...Bxe2 8.Qxe2 h6 9.Nf3 d5 10.e5 Nfd7 11.Bf4 Qb6 12.Rab1 Qa6! 13.Qd1 c5
    moves_g1_2 = "Bxe2 Qxe2 h6 Nf3 d5 e5 Nfd7 Bf4 Qb6 Rab1 Qa6! Qd1 c5".split()
    for m in moves_g1_2:
        n1_g, _ = add_san_move(n1_g, b1_g, m)
        
    # 14.dxc5 Bxc5 15.b4 Be7 16.b5 Qa5 17.Nxd5! exd5 18.e6? fxe6 19.Nd4 O-O 20.Nxe6 Nf6 21.Nxf8 Bxf8
    moves_g1_3 = "dxc5 Bxc5 b4 Be7 b5 Qa5 Nxd5! exd5 e6 fxe6 Nd4 O-O Nxe6 Nf6 Nxf8 Bxf8".split()
    for m in moves_g1_3:
        n1_g, _ = add_san_move(n1_g, b1_g, m)
        
    # 22.c4 Qxa2 23.cxd5 Qxd5 24.Qc2 Nbd7 25.Rfd1 Qf7 26.Bd6 Nb6 27.Bxf8 Rxf8 28.Qb3 Ne4 29.f3 Qxb3 30.Rxb3 Nc5 31.Rb4 Rf5 32.Ra1 Nc8 33.h4 Rd5 34.Kh2 b6 35.Kg3 Nb7 36.Rc1 Rc5 37.Re1 Nbd6 38.Reb1 Ne7 39.Kh3 Nd5 40.R4b3 Nc3 41.Ra1 Ndxb5
    moves_g1_4 = "c4 Qxa2 cxd5 Qxd5 Qc2 Nbd7 Rfd1 Qf7 Bd6 Nb6 Bxf8 Rxf8 Qb3 Ne4 f3 Qxb3 Rxb3 Nc5 Rb4 Rf5 Ra1 Nc8 h4 Rd5 Kh2 b6 Kg3 Nb7 Rc1 Rc5 Re1 Nbd6 Reb1 Ne7 Kh3 Nd5 R4b3 Nc3 Ra1 Ndxb5".split()
    for m in moves_g1_4:
        n1_g, _ = add_san_move(n1_g, b1_g, m)
        
    games.append(g1)

    # ----------------------------------------------------
    # MODEL GAME 2: Langeweg - Petrosian (Amsterdam 1973)
    # Result: 0-1
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Chapter 01: The Default Variation - Model Game 02",
            "Site": "Amsterdam",
            "Date": "1973.??.??",
            "Round": "1.02",
            "White": "K. Langeweg",
            "Black": "Tigran Petrosian",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Chapter": "1",
            "Section": "Model Games",
            "Topic": "Quiet 5.Be2 Lines & The Petrosian Knight Manoeuvre"
        },
        comment=(
            "CHAPTER 01: THE DEFAULT VARIATION\n\n"
            "MODEL GAME 2: LANGEWEG - PETROSIAN (AMSTERDAM 1973)\n\n"
            "Former World Champion Tigran Petrosian demonstrates the true strategic soul of the Pribyl/Rat. "
            "Faced with White's quiet, classical bishop setup, Petrosian systematically transforms the pawn structure "
            "into an improved French, swaps off White's kingside knight to secure a superior minor-piece imbalance, "
            "and conducts an immortal endgame squeeze via the legendary knight manoeuvre redirecting to the queenside rim to conquer the enemy pawn weaknesses.\n\n"
            "Coach's Note: Notice Petrosian's flexible opening sequence: developing knight and dark-square bishop, erecting the classical pawn structure, "
            "and steering into French structures. The Pribyl/Rat can be reached via several move orders. Master this transpositional versatility to bewilder your opponents!"
        ),
        csl=["Ge4", "Gd4", "Gg4"],
        cal=["c8g4", "e7e6", "d6d5"]
    )
    b2 = g2.board()
    n2 = g2

    # 1.Nf3 d6 2.d4 Bg4
    n2, _ = add_san_move(n2, b2, "Nf3", "Reti/King's Indian Attack move order.", cal=["g1f3"])
    n2, _ = add_san_move(n2, b2, "d6", "Controlling e5.", cal=["d7d6"])
    n2, _ = add_san_move(n2, b2, "d4", "Claiming central space.")
    n2, _ = add_san_move(
        n2, b2, "Bg4",
        "Question: This is an odd-looking move, isn't it? Does Black normally play something like kingside knight development and fianchetto?\n\n"
        "Answer: Developing the knight followed by a fianchetto leads to the King's Indian, outside this repertoire. This bishop pin is played because it challenges booked-up opponents out of their comfort zones into a chameleon-like hybrid.",
        cal=["c8g4"]
    )

    # 3.e4 Nf6
    n2, _ = add_san_move(n2, b2, "e4", "Establishing the classical center.")
    n2, _ = add_san_move(n2, b2, "Nf6", "Attacking e4.", cal=["g8f6"])

    # Sideline 4.h3 (Kasparov - Anand 1992)
    b_4h3 = b2.copy()
    n_4h3, _ = add_san_move(n2, b_4h3, "h3", "Question: What is this opening?\n\nAnswer: Both sides end up in unfamiliar territory! Black pursues a solid dark-square strategy.")
    for m in "Bh5 Bd3 e6 c4 Be7 Nc3 Nc6 Be3 O-O Qe2".split():
        n_4h3, _ = add_san_move(n_4h3, b_4h3, m)

    # 4.Nc3
    n2, _ = add_san_move(n2, b2, "Nc3", "Defending e4.")

    # 4...e6!
    n2, _ = add_san_move(
        n2, b2, "e6!",
        "And here is the bait and switch! Black has no intention of continuing with a Pirc strategy. "
        "Black switches to a French structure with the bishop actively posted outside the pawn chain.",
        cal=["e7e6"],
        nags=[1]
    )

    # 5.Be2 Be7 6.O-O O-O 7.Bf4
    n2, _ = add_san_move(n2, b2, "Be2", "Quiet development.", cal=["f1e2"])
    n2, _ = add_san_move(n2, b2, "Be7", "Petrosian prepares king safety before breaking in the center.", cal=["f8e7"])
    n2, _ = add_san_move(n2, b2, "O-O", "White castles.")
    n2, _ = add_san_move(n2, b2, "O-O", "Black castles.")
    n2, _ = add_san_move(n2, b2, "Bf4", "White develops, but the bishop does little on f4 besides stare blankly at d6.", cal=["c1f4"])

    # 7...c6 8.h3
    n2, _ = add_san_move(n2, b2, "c6", "Solidifying d5.", cal=["c7c6"])
    n2, _ = add_san_move(n2, b2, "h3", "Questioning the bishop.")

    # 8...Bxf3 9.Bxf3 d5!
    n2, _ = add_san_move(
        n2, b2, "Bxf3",
        "Step 1: Eliminate the knight, inducing a knight-versus-bishop imbalance. Black plays dynamically for the initiative!",
        cal=["g4f3"]
    )
    n2, _ = add_san_move(n2, b2, "Bxf3", "White keeps the bishop pair.")
    n2, _ = add_san_move(
        n2, b2, "d5!",
        "Step 2: Black switches the pawn structure to blunt White's remaining light-squared bishop and establish central equality.",
        cal=["d6d5"],
        nags=[1]
    )

    # 10.Qd3 a6 11.e5 Nfd7 12.Ne2 b5!
    n2, _ = add_san_move(n2, b2, "Qd3", "Centralizing the queen.")
    n2, _ = add_san_move(n2, b2, "a6", "Petrosianic patience! Restraining b4 and preparing ...b5 queenside expansion.", cal=["a7a6"])
    n2, _ = add_san_move(
        n2, b2, "e5",
        "White closes the center, but this releases the central tension and kills the activity of his bishop pair.",
        cal=["e4e5"]
    )
    n2, _ = add_san_move(n2, b2, "Nfd7", "The knight retreats, preparing to redeploy to b6.", cal=["f6d7"])
    n2, _ = add_san_move(n2, b2, "Ne2", "Preparing c3/c4.", cal=["c3e2"])
    n2, _ = add_san_move(
        n2, b2, "b5!",
        "Fixing the queenside! Black is the boss of the queenside, which only he can open.",
        cal=["b7b5"],
        nags=[1]
    )

    # 13.a4 Nb6 14.axb5 cxb5 15.Ra2 Ra7 16.c3 b4!
    n2, _ = add_san_move(n2, b2, "a4", "Challenging b5.")
    n2, _ = add_san_move(n2, b2, "Nb6", "Guarding a4 and b5.", cal=["d7b6"])
    n2, _ = add_san_move(n2, b2, "axb5", "Exchanging pawns.")
    n2, _ = add_san_move(n2, b2, "cxb5", "Recapturing toward the center.", cal=["c6b5"])
    n2, _ = add_san_move(n2, b2, "Ra2", "Doubling on the a-file.")
    n2, _ = add_san_move(n2, b2, "Ra7", "Controlling the second rank.")
    n2, _ = add_san_move(n2, b2, "c3", "Blunting the pawn.")
    n2, _ = add_san_move(n2, b2, "b4!", "Petrosian pries open the queenside, his primary theater of operations.", cal=["b5b4"], nags=[1])

    # 17.b3 bxc3 18.Qxc3 Qd7 19.Rc1 Rc8 20.Qa1 Rac7 21.Rxc7 Rxc7 22.Bd2 Qc8 23.g3 Rc2 24.Rxc2 Qxc2 25.Qc3 Qxc3 26.Bxc3 Nc6 27.Nc1
    n2, _ = add_san_move(n2, b2, "b3")
    n2, _ = add_san_move(n2, b2, "bxc3")
    n2, _ = add_san_move(n2, b2, "Qxc3")
    n2, _ = add_san_move(n2, b2, "Qd7")
    n2, _ = add_san_move(n2, b2, "Rc1")
    n2, _ = add_san_move(n2, b2, "Rc8")
    n2, _ = add_san_move(n2, b2, "Qa1")
    n2, _ = add_san_move(n2, b2, "Rac7")
    n2, _ = add_san_move(n2, b2, "Rxc7")
    n2, _ = add_san_move(n2, b2, "Rxc7")
    n2, _ = add_san_move(n2, b2, "Bd2")
    n2, _ = add_san_move(n2, b2, "Qc8")
    n2, _ = add_san_move(n2, b2, "g3")
    n2, _ = add_san_move(n2, b2, "Rc2")
    n2, _ = add_san_move(n2, b2, "Rxc2")
    n2, _ = add_san_move(n2, b2, "Qxc2")
    n2, _ = add_san_move(n2, b2, "Qc3")
    n2, _ = add_san_move(n2, b2, "Qxc3")
    n2, _ = add_san_move(n2, b2, "Bxc3")
    n2, _ = add_san_move(n2, b2, "Nc6")
    n2, _ = add_san_move(n2, b2, "Nc1", "The position simplifies into a pure minor piece endgame where Petrosian demonstrates legendary technique.")

    # 27...Na8!! (Immortal Petrosian manoeuvre)
    n2, _ = add_san_move(
        n2, b2, "Na8!!",
        "Exercise (planning): Find a manoeuvre that forces White to part with his good bishop.\n\n"
        "Answer: Petrosian comes up with a strange yet potent plan of redirecting the knight to the queenside, adding a third hit on the backward pawn. "
        "This forces White to part with his good light-squared bishop!",
        cal=["c6a8", "a8c7", "c7b5"],
        csl=["Ga8", "Gc7", "Gb5", "Rd4"],
        nags=[3]
    )

    # 28.Be2 Nc7 29.Kf1 f5! 30.Bd3 Nb5 31.Bxb5 axb5 32.Bb2 h5! 33.f3?! h4! 34.gxh4 Bxh4 35.Nd3 Bd8 36.Nc1 Bb6 37.Ne2 b4!
    n2, _ = add_san_move(n2, b2, "Be2")
    n2, _ = add_san_move(n2, b2, "Nc7")
    n2, _ = add_san_move(n2, b2, "Kf1")
    n2, _ = add_san_move(n2, b2, "f5!", "Fixing more pawns on dark squares, the opposite color of his remaining bishop.", cal=["f7f5"], nags=[1])
    n2, _ = add_san_move(n2, b2, "Bd3")
    n2, _ = add_san_move(n2, b2, "Nb5", "Hitting d4 and forcing the bishop trade.", cal=["c7b5"])
    n2, _ = add_san_move(n2, b2, "Bxb5", "Forced.")
    n2, _ = add_san_move(n2, b2, "axb5")
    n2, _ = add_san_move(n2, b2, "Bb2")
    n2, _ = add_san_move(n2, b2, "h5!", "Yet more pawns fixed on dark squares.", cal=["h7h5"], nags=[1])

    # Sideline 33.Ke2
    b_33ke2 = b2.copy()
    n_33ke2, _ = add_san_move(n2, b_33ke2, "Ke2", "It was better not to touch the kingside pawns just yet and simply centralize the king.")

    # 33.f3?! h4!
    n2, _ = add_san_move(n2, b2, "f3", "Allowing Black to create an immediate tear in White's pawn shelter.", nags=[2])
    n2, _ = add_san_move(n2, b2, "h4!", "Fixing White's pawn structure and targeting the weakened g-file.", nags=[1])

    # Sideline 34.g4 (Immortal 34-ply calculation)
    b_34g4 = b2.copy()
    n_34g4, _ = add_san_move(n2, b_34g4, "g4", "Question: What happens if White bypasses with the aggressive pawn advance?\n\nAnswer: Black wins via an extraordinary 34-ply knight infiltration manoeuvre!")
    m_34g4 = "fxg4 fxg4 Bg5 Ne2 Be3 Kg2 Nb4 Kf3 Nc2 Bc3 Kf7 Kg2 b4 Bb2 Ne1+ Kf1 Nd3 Ba1 Kg6 Kg2 Ne1+ Kf1 Nc2 Bb2 Kg5 Kg2 Ne1+ Kf1 Nd3 Ba1 Nf4! Nxf4 Kxf4".split()
    for m in m_34g4:
        n_34g4, _ = add_san_move(n_34g4, b_34g4, m)

    n2, _ = add_san_move(n2, b2, "gxh4")
    n2, _ = add_san_move(n2, b2, "Bxh4")
    n2, _ = add_san_move(n2, b2, "Nd3")
    n2, _ = add_san_move(n2, b2, "Bd8")
    n2, _ = add_san_move(n2, b2, "Nc1")
    n2, _ = add_san_move(n2, b2, "Bb6")
    n2, _ = add_san_move(n2, b2, "Ne2")
    n2, _ = add_san_move(n2, b2, "b4!", "Corraling White's pieces to the queenside.", cal=["b5b4"], nags=[1])

    # 38.Kg2 Kf7 39.Ba1 Na5 40.Nc1 Kg6 41.Bb2 Kg5 42.Kg3 f4+! 43.Kg2 Kh4 44.Kh2 g5 45.Kg2 Kh5 46.Kh2 Nc6 47.Ne2 Ne7 48.Kg2 Nf5 49.Kh2
    n2, _ = add_san_move(n2, b2, "Kg2")
    n2, _ = add_san_move(n2, b2, "Kf7")
    n2, _ = add_san_move(n2, b2, "Ba1")
    n2, _ = add_san_move(n2, b2, "Na5")
    n2, _ = add_san_move(n2, b2, "Nc1")
    n2, _ = add_san_move(n2, b2, "Kg6")
    n2, _ = add_san_move(n2, b2, "Bb2")
    n2, _ = add_san_move(n2, b2, "Kg5")
    n2, _ = add_san_move(n2, b2, "Kg3")
    n2, _ = add_san_move(n2, b2, "f4+!", "Farsighted! Opening f5 for knight infiltration.", cal=["f5f4"], nags=[1])
    n2, _ = add_san_move(n2, b2, "Kg2")
    n2, _ = add_san_move(n2, b2, "Kh4")
    n2, _ = add_san_move(n2, b2, "Kh2")
    n2, _ = add_san_move(n2, b2, "g5")
    n2, _ = add_san_move(n2, b2, "Kg2")
    n2, _ = add_san_move(n2, b2, "Kh5")
    n2, _ = add_san_move(n2, b2, "Kh2")
    n2, _ = add_san_move(n2, b2, "Nc6")
    n2, _ = add_san_move(n2, b2, "Ne2")
    n2, _ = add_san_move(n2, b2, "Ne7")
    n2, _ = add_san_move(n2, b2, "Kg2")
    n2, _ = add_san_move(n2, b2, "Nf5")
    n2, _ = add_san_move(n2, b2, "Kh2")

    # 49...Kh4! 50.Kg2 Ne3+ 51.Kh2 Nc2! 0-1
    n2, _ = add_san_move(
        n2, b2, "Kh4!",
        "Exercise: Infiltration is the issue for Black. How does Petrosian manage it?\n\n"
        "Answer: Zugzwang! King to h4! White is completely paralyzed.",
        cal=["h5h4"],
        nags=[1]
    )
    n2, _ = add_san_move(n2, b2, "Kg2")
    n2, _ = add_san_move(n2, b2, "Ne3+", "Check!", cal=["f5e3"])
    n2, _ = add_san_move(n2, b2, "Kh2")
    n2, _ = add_san_move(
        n2, b2, "Nc2!",
        "Decisive intrusion! White resigns. The d4 pawn is lost, and the knight will fork king and bishop.",
        cal=["e3c2"],
        csl=["Gd4", "Gb2"],
        nags=[1]
    )

    # Resignation refutation branched as sibling variation under 51...Nc2!
    v_res_b = b2.copy()
    v_res_n, _ = add_san_move(
        n2, v_res_b, "Kg2",
        "If White tries to hold on...",
        cal=["h2g2"]
    )
    v_res_n, _ = add_san_move(v_res_n, v_res_b, "Ne1+", "Check! Forcing the king.", cal=["c2e1"])
    v_res_n, _ = add_san_move(v_res_n, v_res_b, "Kf2", "Walking into the fork.")
    v_res_n, _ = add_san_move(v_res_n, v_res_b, "Nd3+", "Royal fork winning the bishop on b2 and the game!", cal=["e1d3"], csl=["Gd3", "Gb2", "Gf2"], nags=[3])

    games.append(g2)

    # ----------------------------------------------------
    # MODEL GAME 3: Sussman - Lakdawala (San Diego 2011)
    # Result: 0-1
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Chapter 01: The Default Variation - Model Game 03",
            "Site": "San Diego",
            "Date": "2011.??.??",
            "Round": "1.03",
            "White": "L. Sussman",
            "Black": "Cyrus Lakdawala",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Chapter": "1",
            "Section": "Model Games",
            "Topic": "Handling 7.e5 Space Grabs & The 20.Nxd5! Sacrifice"
        },
        comment=(
            "CHAPTER 01: THE DEFAULT VARIATION\n\n"
            "MODEL GAME 3: SUSSMAN - LAKDAWALA (SAN DIEGO 2011)\n\n"
            "A modern practical masterclass on handling White's aggressive central pushes. "
            "When White pushes the central pawn forward aggressively, Black avoids drawish simplifications, locks the queenside "
            "with thematic wing advances, absorbs White's speculative sacrifice in the center, and consolidates with clinical precision."
        ),
        csl=["Ge5", "Gd4"],
        cal=["c6c5", "f7f6"]
    )
    b3 = g3.board()
    n3 = g3

    n3, _ = add_san_move(n3, b3, "d4", "Queen's pawn opening.")
    n3, _ = add_san_move(n3, b3, "d6", "The universal opening response.")
    n3, _ = add_san_move(n3, b3, "e4")
    n3, _ = add_san_move(n3, b3, "Nf6")
    n3, _ = add_san_move(n3, b3, "Nc3")
    n3, _ = add_san_move(n3, b3, "c6")
    n3, _ = add_san_move(n3, b3, "Nf3")
    n3, _ = add_san_move(n3, b3, "Bg4")
    n3, _ = add_san_move(n3, b3, "Be2")
    n3, _ = add_san_move(n3, b3, "e6")
    n3, _ = add_san_move(n3, b3, "O-O")
    n3, _ = add_san_move(n3, b3, "d5", "Immediate central strike! Challenging e4 directly.", cal=["d6d5"])
    n3, _ = add_san_move(n3, b3, "e5", "White grabs space.", cal=["e4e5"])
    n3, _ = add_san_move(n3, b3, "Nfd7", "Retreating safely.")
    n3, _ = add_san_move(n3, b3, "Nd2", "Aiming to trade minor pieces.")
    n3, _ = add_san_move(n3, b3, "Bf5", "Refusing to simplify into a drawish ending.", cal=["g4f5"])
    n3, _ = add_san_move(n3, b3, "Nb3", "Redeploying.")
    n3, _ = add_san_move(n3, b3, "c5", "Undermining the center!", cal=["c6c5"])
    n3, _ = add_san_move(n3, b3, "Bf4", "Developing.")
    n3, _ = add_san_move(n3, b3, "Nc6", "Increasing central pressure on d4 and e5.", cal=["b8c6"])
    n3, _ = add_san_move(n3, b3, "Re1", "White errs, offering the e-pawn.")
    n3, _ = add_san_move(n3, b3, "c4!", "Punishing White! Shutting down the queenside and trapping the knight.", cal=["c5c4"], nags=[1])
    n3, _ = add_san_move(n3, b3, "Nd2")
    n3, _ = add_san_move(n3, b3, "Nxd4", "Harvesting the central pawn.", cal=["c6d4"])
    n3, _ = add_san_move(n3, b3, "Rc1")
    n3, _ = add_san_move(n3, b3, "g5", "Black attacks boldly.", cal=["g7g5"])
    n3, _ = add_san_move(n3, b3, "Bg3")
    n3, _ = add_san_move(n3, b3, "Bg7")
    n3, _ = add_san_move(n3, b3, "Nf3")
    n3, _ = add_san_move(n3, b3, "Nxe2+")
    n3, _ = add_san_move(n3, b3, "Nxe2")
    n3, _ = add_san_move(n3, b3, "h5")
    n3, _ = add_san_move(n3, b3, "h4")
    n3, _ = add_san_move(n3, b3, "g4")
    n3, _ = add_san_move(n3, b3, "Nfd4")
    n3, _ = add_san_move(n3, b3, "Be4")
    n3, _ = add_san_move(n3, b3, "Nc3")
    n3, _ = add_san_move(n3, b3, "Bg6")
    n3, _ = add_san_move(n3, b3, "Nxd5!", "White speculatively sacrifices a piece for a wild attack.", cal=["c3d5"], nags=[1])
    n3, _ = add_san_move(n3, b3, "exd5")
    n3, _ = add_san_move(n3, b3, "e6")
    n3, _ = add_san_move(
        n3, b3, "Nc5!",
        "Exercise (multiple choice): What should Black do?\n\n"
        "Answer: Knight to c5! The most accurate defense, watching over the sensitive e6-square.",
        cal=["d7c5"],
        csl=["Ge6"],
        nags=[1]
    )
    n3, _ = add_san_move(n3, b3, "e7")
    n3, _ = add_san_move(n3, b3, "Qd7", "Covering b5 and e7.", cal=["d8d7"])
    n3, _ = add_san_move(n3, b3, "b4")
    n3, _ = add_san_move(n3, b3, "Ne4", "Step 1: Block the dangerous e-file.", cal=["c5e4"])
    n3, _ = add_san_move(n3, b3, "Bf4")
    n3, _ = add_san_move(n3, b3, "Qxe7", "Step 2: Eliminate the advanced pawn.", cal=["d7e7"])
    n3, _ = add_san_move(n3, b3, "f3")
    n3, _ = add_san_move(n3, b3, "gxf3")
    n3, _ = add_san_move(n3, b3, "gxf3")
    n3, _ = add_san_move(n3, b3, "Qxh4", "Step 3: Win material while exposing White's king.", cal=["e7h4"])
    n3, _ = add_san_move(n3, b3, "Qd2")
    n3, _ = add_san_move(
        n3, b3, "O-O",
        "King safety secured! White resigns. Black's extra piece and kingside attack ensure victory.",
        nags=[1]
    )

    # Resignation line
    v_res3_b = b3.copy()
    v_res3_n, _ = add_san_move(n3, v_res3_b, "fxe4", "If White takes the knight...")
    v_res3_n, _ = add_san_move(v_res3_n, v_res3_b, "Bxd4+", "Check!", cal=["g7d4"])
    v_res3_n, _ = add_san_move(v_res3_n, v_res3_b, "Qxd4")
    v_res3_n, _ = add_san_move(v_res3_n, v_res3_b, "Qxf4", "Black has an overwhelming extra piece and decisive attack.", cal=["h4f4"])

    games.append(g3)

    # ----------------------------------------------------
    # MODEL GAME 4: Browne - Benjamin (Key West 1994)
    # Result: 0-1
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Chapter 01: The Default Variation - Model Game 04",
            "Site": "Key West",
            "Date": "1994.??.??",
            "Round": "1.04",
            "White": "Walter Browne",
            "Black": "Joel Benjamin",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Chapter": "1",
            "Section": "Model Games",
            "Topic": "The Ultra-Sharp 6.h3 Bh5 7.g4 Bg6 8.Be3 Line"
        },
        comment=(
            "CHAPTER 01: THE DEFAULT VARIATION\n\n"
            "MODEL GAME 4: BROWNE - BENJAMIN (KEY WEST 1994)\n\n"
            "A breathtaking slugfest against 6-time US Champion Walter Browne. Browne chooses an aggressive "
            "kingside pawn expansion storming forward. Joel Benjamin stands his ground, "
            "fearlessly sacrifices a minor piece on the wing, and counters in the center with a stunning knight sacrifice to dismantle the enemy fortress."
        ),
        csl=["Gg4", "Gh5"],
        cal=["h7h5", "e7e5"]
    )
    b4 = g4.board()
    n4 = g4

    n4, _ = add_san_move(n4, b4, "d4")
    n4, _ = add_san_move(n4, b4, "d6")
    n4, _ = add_san_move(n4, b4, "e4")
    n4, _ = add_san_move(n4, b4, "Nf6")
    n4, _ = add_san_move(n4, b4, "Nc3")
    n4, _ = add_san_move(n4, b4, "c6")
    n4, _ = add_san_move(n4, b4, "Nf3")
    n4, _ = add_san_move(n4, b4, "Bg4")
    n4, _ = add_san_move(n4, b4, "Be2")
    n4, _ = add_san_move(n4, b4, "e6")
    n4, _ = add_san_move(n4, b4, "h3")
    n4, _ = add_san_move(n4, b4, "Bh5", "Provoking complications.", cal=["g4h5"])
    n4, _ = add_san_move(n4, b4, "O-O")
    n4, _ = add_san_move(n4, b4, "Be7")
    n4, _ = add_san_move(n4, b4, "Be3")
    n4, _ = add_san_move(n4, b4, "Nbd7")
    n4, _ = add_san_move(n4, b4, "g4", "Browne unleashes the kingside pawn avalanche.", cal=["g2g4"])
    n4, _ = add_san_move(n4, b4, "Bg6")
    n4, _ = add_san_move(n4, b4, "Nd2")
    n4, _ = add_san_move(n4, b4, "d5", "Striking back in the center!", cal=["d6d5"])
    n4, _ = add_san_move(n4, b4, "f3")
    n4, _ = add_san_move(n4, b4, "Qc7")
    n4, _ = add_san_move(n4, b4, "e5")
    n4, _ = add_san_move(n4, b4, "h5!", "Challenging the overextended pawn structure.", cal=["h7h5"], nags=[1])
    n4, _ = add_san_move(n4, b4, "f4")
    n4, _ = add_san_move(
        n4, b4, "hxg4!",
        "Exercise (critical decision): Stand your ground! Benjamin sounds the charge with a bold piece sacrifice.",
        cal=["h5g4"],
        nags=[1]
    )
    n4, _ = add_san_move(n4, b4, "hxg4")
    n4, _ = add_san_move(n4, b4, "Ne4")
    n4, _ = add_san_move(n4, b4, "Ncxe4")
    n4, _ = add_san_move(n4, b4, "dxe4")
    n4, _ = add_san_move(n4, b4, "f5")
    n4, _ = add_san_move(n4, b4, "exf5")
    n4, _ = add_san_move(n4, b4, "gxf5")
    n4, _ = add_san_move(
        n4, b4, "Nxe5!",
        "The hidden clause in fine print! A thunderbolt sacrifice that dismantles White's center.",
        cal=["d7e5"],
        csl=["Ge5"],
        nags=[3]
    )
    n4, _ = add_san_move(n4, b4, "Nxe4")
    n4, _ = add_san_move(
        n4, b4, "Nd3!",
        "Cute! Uncovering the mate threat on h2 and blocking Bf4.",
        cal=["e5d3"],
        csl=["Gh2"],
        nags=[1]
    )
    n4, _ = add_san_move(n4, b4, "Rf3")
    n4, _ = add_san_move(n4, b4, "Qh2+")
    n4, _ = add_san_move(n4, b4, "Kf1")
    n4, _ = add_san_move(n4, b4, "Nxb2")
    n4, _ = add_san_move(n4, b4, "Qb1")
    n4, _ = add_san_move(
        n4, b4, "Bxf5!",
        "Exercise (combination alert): The bishop is untouchable due to devastating mating lines.",
        cal=["g6f5"],
        nags=[1]
    )
    n4, _ = add_san_move(n4, b4, "Nf2")
    n4, _ = add_san_move(n4, b4, "Bh3+")
    n4, _ = add_san_move(n4, b4, "Rxh3")
    n4, _ = add_san_move(n4, b4, "Rxh3")
    n4, _ = add_san_move(n4, b4, "Qxb2")
    n4, _ = add_san_move(n4, b4, "Rxe3")
    n4, _ = add_san_move(n4, b4, "Qxb7")
    n4, _ = add_san_move(n4, b4, "Rd8")
    n4, _ = add_san_move(n4, b4, "Bc4")
    n4, _ = add_san_move(n4, b4, "Kf8")
    n4, _ = add_san_move(n4, b4, "Qxc6")
    n4, _ = add_san_move(n4, b4, "Qf4")
    n4, _ = add_san_move(n4, b4, "Rd1")
    n4, _ = add_san_move(
        n4, b4, "Rf3",
        "White resigns! Down an exchange and facing unstoppable threats against his king.",
        cal=["e3f3"],
        nags=[1]
    )

    games.append(g4)

    # ----------------------------------------------------
    # MODEL GAME 5: Deep Blue - Kasparov (New York 1997)
    # Result: 1/2-1/2
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Chapter 01: The Default Variation - Model Game 05",
            "Site": "New York",
            "Date": "1997.??.??",
            "Round": "1.05",
            "White": "Comp Deep Blue",
            "Black": "Garry Kasparov",
            "Result": "1/2-1/2",
            "Annotator": "Chess Analysis",
            "Chapter": "1",
            "Section": "Model Games",
            "Topic": "Kasparov's 20...e5!! Pawn Sac against Deep Blue"
        },
        comment=(
            "CHAPTER 01: THE DEFAULT VARIATION\n\n"
            "MODEL GAME 5: DEEP BLUE - KASPAROV (NEW YORK 1997)\n\n"
            "In Game 3 of the historic 1997 rematch, Garry Kasparov employs this exact opening structure "
            "as an anti-computer weapon! Kasparov demonstrates how quiet bishop development is too meek to trouble Black, "
            "unleashes a profound central pawn sacrifice to dominate the key light squares, "
            "and outplays the supercomputer before Deep Blue swindles a draw via an endgame tactical resource."
        ),
        csl=["Ge5", "Gf4"],
        cal=["e6e5", "f6f4"]
    )
    b5 = g5.board()
    n5 = g5

    n5, _ = add_san_move(n5, b5, "e4")
    n5, _ = add_san_move(n5, b5, "c6", "Kasparov's anti-computer move order.")
    n5, _ = add_san_move(n5, b5, "d4")
    n5, _ = add_san_move(n5, b5, "d6")
    n5, _ = add_san_move(n5, b5, "Nf3")
    n5, _ = add_san_move(n5, b5, "Nf6")
    n5, _ = add_san_move(n5, b5, "Nc3")
    n5, _ = add_san_move(n5, b5, "Bg4", "Transposing into the Chapter 1 Default Variation!")
    n5, _ = add_san_move(n5, b5, "h3")
    n5, _ = add_san_move(n5, b5, "Bh5")
    n5, _ = add_san_move(n5, b5, "Bd3", "Deep Blue plays passively.", cal=["f1d3"])
    n5, _ = add_san_move(n5, b5, "e6")
    n5, _ = add_san_move(n5, b5, "Qe2")
    n5, _ = add_san_move(n5, b5, "d5", "Black equalizes effortlessly.")
    n5, _ = add_san_move(n5, b5, "Bg5")
    n5, _ = add_san_move(n5, b5, "Be7")
    n5, _ = add_san_move(n5, b5, "e5")
    n5, _ = add_san_move(n5, b5, "Nfd7")
    n5, _ = add_san_move(n5, b5, "Bxe7")
    n5, _ = add_san_move(n5, b5, "Qxe7")
    n5, _ = add_san_move(n5, b5, "g4")
    n5, _ = add_san_move(n5, b5, "Bg6")
    n5, _ = add_san_move(n5, b5, "Bxg6")
    n5, _ = add_san_move(n5, b5, "hxg6", "The open h-file benefits Black.")
    n5, _ = add_san_move(n5, b5, "h4")
    n5, _ = add_san_move(n5, b5, "Na6")
    n5, _ = add_san_move(n5, b5, "O-O-O")
    n5, _ = add_san_move(n5, b5, "O-O-O")
    n5, _ = add_san_move(n5, b5, "Rdg1")
    n5, _ = add_san_move(n5, b5, "Nc7")
    n5, _ = add_san_move(n5, b5, "Kb1")
    n5, _ = add_san_move(n5, b5, "f6!", "Chipping away at White's central chain.", cal=["f7f6"], nags=[1])
    n5, _ = add_san_move(n5, b5, "exf6")
    n5, _ = add_san_move(n5, b5, "Qxf6")
    n5, _ = add_san_move(n5, b5, "Rg3")
    n5, _ = add_san_move(n5, b5, "Rde8")
    n5, _ = add_san_move(n5, b5, "Re1")
    n5, _ = add_san_move(n5, b5, "Rhf8")
    n5, _ = add_san_move(n5, b5, "Nd1")
    n5, _ = add_san_move(
        n5, b5, "e5!!",
        "A profound pawn sacrifice! Kasparov eliminates his backward pawn, plugs e5, and establishes a total blockade on f4.",
        cal=["e6e5"],
        csl=["Ge5", "Gf4"],
        nags=[3]
    )
    n5, _ = add_san_move(n5, b5, "dxe5")
    n5, _ = add_san_move(n5, b5, "Qf4", "Dominating the blockade square.", cal=["f6f4"])
    n5, _ = add_san_move(n5, b5, "a3")
    n5, _ = add_san_move(n5, b5, "Ne6!", "Radiating power from e6.", cal=["c7e6"])
    n5, _ = add_san_move(n5, b5, "Nc3")
    n5, _ = add_san_move(n5, b5, "Ndc5")
    n5, _ = add_san_move(n5, b5, "b4")
    n5, _ = add_san_move(n5, b5, "Nd7")
    n5, _ = add_san_move(n5, b5, "Qd3")
    n5, _ = add_san_move(n5, b5, "Qf7")
    n5, _ = add_san_move(n5, b5, "b5")
    n5, _ = add_san_move(n5, b5, "Ndc5")
    n5, _ = add_san_move(n5, b5, "Qe3")
    n5, _ = add_san_move(n5, b5, "Qf4")
    n5, _ = add_san_move(n5, b5, "bxc6")
    n5, _ = add_san_move(n5, b5, "bxc6")
    n5, _ = add_san_move(n5, b5, "Rd1")
    n5, _ = add_san_move(n5, b5, "Kc7!", "Clearing the b-file for the rooks.", cal=["c8c7"])
    n5, _ = add_san_move(n5, b5, "Ka1")
    n5, _ = add_san_move(n5, b5, "Qxe3")
    n5, _ = add_san_move(n5, b5, "fxe3")
    n5, _ = add_san_move(n5, b5, "Rf7")
    n5, _ = add_san_move(n5, b5, "Rh3")
    n5, _ = add_san_move(n5, b5, "Ref8")
    n5, _ = add_san_move(n5, b5, "Nd4")
    n5, _ = add_san_move(n5, b5, "Rf2")
    n5, _ = add_san_move(n5, b5, "Rb1")
    n5, _ = add_san_move(n5, b5, "Rg2")
    n5, _ = add_san_move(n5, b5, "Nce2")
    n5, _ = add_san_move(n5, b5, "Rxg4")
    n5, _ = add_san_move(n5, b5, "Nxe6+")
    n5, _ = add_san_move(n5, b5, "Nxe6")
    n5, _ = add_san_move(n5, b5, "Nd4")
    n5, _ = add_san_move(n5, b5, "Nxd4")
    n5, _ = add_san_move(n5, b5, "exd4")
    n5, _ = add_san_move(n5, b5, "Rxd4")
    n5, _ = add_san_move(n5, b5, "Rg1")
    n5, _ = add_san_move(n5, b5, "Rc4")
    n5, _ = add_san_move(n5, b5, "Rxg6")
    n5, _ = add_san_move(n5, b5, "Rxc2")
    n5, _ = add_san_move(n5, b5, "Rxg7+")
    n5, _ = add_san_move(n5, b5, "Kb6")
    n5, _ = add_san_move(n5, b5, "Rb3+")
    n5, _ = add_san_move(n5, b5, "Kc5")
    n5, _ = add_san_move(n5, b5, "Rxa7")
    n5, _ = add_san_move(n5, b5, "Rf1+")
    n5, _ = add_san_move(n5, b5, "Rb1")
    n5, _ = add_san_move(n5, b5, "Rff2")
    n5, _ = add_san_move(
        n5, b5, "Rb4!!",
        "Deep Blue's miraculous computer swindle! Defending against mate on a2 while threatening Ra5 mate.",
        cal=["b1b4"],
        csl=["Ga2", "Ga5"],
        nags=[3]
    )
    n5, _ = add_san_move(n5, b5, "Rc1+")
    n5, _ = add_san_move(n5, b5, "Rb1")
    n5, _ = add_san_move(n5, b5, "Rcc2")
    n5, _ = add_san_move(n5, b5, "Rb4")
    n5, _ = add_san_move(n5, b5, "Rc1+")
    n5, _ = add_san_move(n5, b5, "Rb1")
    n5, _ = add_san_move(n5, b5, "Rxb1+")
    n5, _ = add_san_move(n5, b5, "Kxb1")
    n5, _ = add_san_move(n5, b5, "Re2")
    n5, _ = add_san_move(n5, b5, "Re7")
    n5, _ = add_san_move(n5, b5, "Rh2")
    n5, _ = add_san_move(n5, b5, "Rh7")
    n5, _ = add_san_move(n5, b5, "Kc4")
    n5, _ = add_san_move(n5, b5, "Rc7")
    n5, _ = add_san_move(n5, b5, "c5")
    n5, _ = add_san_move(n5, b5, "e6")
    n5, _ = add_san_move(n5, b5, "Rxh4")
    n5, _ = add_san_move(n5, b5, "e7")
    n5, _ = add_san_move(n5, b5, "Re4")
    n5, _ = add_san_move(n5, b5, "a4")
    n5, _ = add_san_move(n5, b5, "Kb3")
    n5, _ = add_san_move(n5, b5, "Kc1", "Drawn! The players agreed to a draw in a completely equal queen endgame.", cal=["b1c1"])

    games.append(g5)

    # ----------------------------------------------------
    # MODEL GAME 6: Agamaliev - Malaniuk (Swidnica 1997)
    # Result: 0-1
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Chapter 01: The Default Variation - Model Game 06",
            "Site": "Swidnica",
            "Date": "1997.??.??",
            "Round": "1.06",
            "White": "G. Agamaliev",
            "Black": "Vladimir Malaniuk",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Chapter": "1",
            "Section": "Model Games",
            "Topic": "The Forcing 8...h5! Counter against 8.h4"
        },
        comment=(
            "CHAPTER 01: THE DEFAULT VARIATION\n\n"
            "MODEL GAME 6: AGAMALIEV - MALANIUK (SWIDNICA 1997)\n\n"
            "Ukrainian GM Vladimir Malaniuk demonstrates the most solid, forcing remedy against White's aggressive "
            "kingside attack. By responding with a forcing wing pawn counter-thrust, Black immediately forces White to commit, locking "
            "the kingside. Malaniuk draws the line with a sharp central strike, secures supreme king safety with knight redeployment, "
            "and hunts down White's overexposed king."
        ),
        csl=["Gh5", "Gg5"],
        cal=["h7h5", "g4g5"]
    )
    b6 = g6.board()
    n6 = g6

    n6, _ = add_san_move(n6, b6, "d4")
    n6, _ = add_san_move(n6, b6, "d6")
    n6, _ = add_san_move(n6, b6, "Nf3")
    n6, _ = add_san_move(n6, b6, "Bg4")
    n6, _ = add_san_move(n6, b6, "e4")
    n6, _ = add_san_move(n6, b6, "Nf6")
    n6, _ = add_san_move(n6, b6, "Nc3")
    n6, _ = add_san_move(n6, b6, "c6")
    n6, _ = add_san_move(n6, b6, "h3")
    n6, _ = add_san_move(n6, b6, "Bh5")
    n6, _ = add_san_move(n6, b6, "Qe2")
    n6, _ = add_san_move(n6, b6, "e6")
    n6, _ = add_san_move(n6, b6, "g4")
    n6, _ = add_san_move(n6, b6, "Bg6")
    n6, _ = add_san_move(n6, b6, "h4")
    n6, _ = add_san_move(
        n6, b6, "h5!",
        "The forcing choice! Black locks the pawn structure before White can play h5.",
        cal=["h7h5"],
        nags=[1]
    )
    n6, _ = add_san_move(n6, b6, "g5")
    n6, _ = add_san_move(n6, b6, "Nfd7")
    n6, _ = add_san_move(n6, b6, "Be3")
    n6, _ = add_san_move(
        n6, b6, "d5!",
        "Captain Picard rule: 'The line must be drawn here! This far, no further!'",
        cal=["d6d5"],
        nags=[1]
    )
    n6, _ = add_san_move(n6, b6, "Nd2")
    n6, _ = add_san_move(n6, b6, "Na6")
    n6, _ = add_san_move(n6, b6, "a3")
    n6, _ = add_san_move(n6, b6, "Nc7")
    n6, _ = add_san_move(n6, b6, "Bh3")
    n6, _ = add_san_move(n6, b6, "Be7")
    n6, _ = add_san_move(n6, b6, "f4")
    n6, _ = add_san_move(n6, b6, "dxe4")
    n6, _ = add_san_move(n6, b6, "Ndxe4")
    n6, _ = add_san_move(n6, b6, "Nd5")
    n6, _ = add_san_move(n6, b6, "O-O")
    n6, _ = add_san_move(n6, b6, "Nxe3")
    n6, _ = add_san_move(n6, b6, "Qxe3")
    n6, _ = add_san_move(n6, b6, "O-O")
    n6, _ = add_san_move(n6, b6, "f5")
    n6, _ = add_san_move(n6, b6, "exf5")
    n6, _ = add_san_move(n6, b6, "Bxf5")
    n6, _ = add_san_move(
        n6, b6, "Nb6!",
        "Exercise (critical decision): An excellent choice! Black accepts doubled pawns to achieve complete king safety.",
        cal=["d7b6"],
        nags=[1]
    )
    n6, _ = add_san_move(n6, b6, "Bxg6")
    n6, _ = add_san_move(n6, b6, "fxg6")
    n6, _ = add_san_move(n6, b6, "Nc5")
    n6, _ = add_san_move(n6, b6, "Bxc5")
    n6, _ = add_san_move(n6, b6, "dxc5")
    n6, _ = add_san_move(n6, b6, "Nd5")
    n6, _ = add_san_move(n6, b6, "Rxf8+")
    n6, _ = add_san_move(n6, b6, "Qxf8")
    n6, _ = add_san_move(n6, b6, "Nxd5")
    n6, _ = add_san_move(n6, b6, "cxd5")
    n6, _ = add_san_move(n6, b6, "Re1")
    n6, _ = add_san_move(n6, b6, "Kh7")
    n6, _ = add_san_move(n6, b6, "Qf2")
    n6, _ = add_san_move(n6, b6, "Qd8")
    n6, _ = add_san_move(n6, b6, "c3")
    n6, _ = add_san_move(n6, b6, "Qd7!")
    n6, _ = add_san_move(n6, b6, "Re5")
    n6, _ = add_san_move(n6, b6, "Rd8")
    n6, _ = add_san_move(n6, b6, "Kg2")
    n6, _ = add_san_move(n6, b6, "a5")
    n6, _ = add_san_move(n6, b6, "Qf4")
    n6, _ = add_san_move(n6, b6, "a4")
    n6, _ = add_san_move(n6, b6, "Kg3")
    n6, _ = add_san_move(n6, b6, "Rc8!")
    n6, _ = add_san_move(n6, b6, "Kf2")
    n6, _ = add_san_move(n6, b6, "Rxc5")
    n6, _ = add_san_move(n6, b6, "Qf8")
    n6, _ = add_san_move(n6, b6, "Rc8")
    n6, _ = add_san_move(n6, b6, "Qe7")
    n6, _ = add_san_move(n6, b6, "Qg4")
    n6, _ = add_san_move(n6, b6, "Rxd5")
    n6, _ = add_san_move(n6, b6, "Qxh4+")
    n6, _ = add_san_move(n6, b6, "Ke3")
    n6, _ = add_san_move(
        n6, b6, "Qe1+",
        "Check! White resigns. Black's queen check wins the game.",
        cal=["h4e1"],
        nags=[1]
    )

    games.append(g6)

    # ----------------------------------------------------
    # MODEL GAME 7: Berczes - Tischbierek (German League 2007)
    # Result: 1-0
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Chapter 01: The Default Variation - Model Game 07",
            "Site": "German League",
            "Date": "2007.??.??",
            "Round": "1.07",
            "White": "D. Berczes",
            "Black": "R. Tischbierek",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Chapter": "1",
            "Section": "Model Games",
            "Topic": "The Fluid 8...h6 Line & The ...Bg8! Rope-a-Dope Retreat"
        },
        comment=(
            "CHAPTER 01: THE DEFAULT VARIATION\n\n"
            "MODEL GAME 7: BERCZES - TISCHBIEREK (GERMAN LEAGUE 2007)\n\n"
            "A cautionary tale illustrating the fluid defensive alternative. Black employs the eccentric but effective "
            "bishop retreat into deep defense, counterattacks with active knight play, and reaches a winning position before "
            "slipping up in severe time trouble against White's desperate counter-attack."
        ),
        csl=["Gg8", "Gh7"],
        cal=["h7g8", "b6a4"]
    )
    b7 = g7.board()
    n7 = g7

    n7, _ = add_san_move(n7, b7, "d4")
    n7, _ = add_san_move(n7, b7, "d6")
    n7, _ = add_san_move(n7, b7, "Nf3")
    n7, _ = add_san_move(n7, b7, "Bg4")
    n7, _ = add_san_move(n7, b7, "e4")
    n7, _ = add_san_move(n7, b7, "Nf6")
    n7, _ = add_san_move(n7, b7, "Nc3")
    n7, _ = add_san_move(n7, b7, "e6")
    n7, _ = add_san_move(n7, b7, "h3")
    n7, _ = add_san_move(n7, b7, "Bh5")
    n7, _ = add_san_move(n7, b7, "Qe2")
    n7, _ = add_san_move(n7, b7, "c6")
    n7, _ = add_san_move(n7, b7, "g4")
    n7, _ = add_san_move(n7, b7, "Bg6")
    n7, _ = add_san_move(n7, b7, "h4")
    n7, _ = add_san_move(
        n7, b7, "h6",
        "The fluid alternative: Black keeps the central and kingside tension unresolved.",
        cal=["h7h6"]
    )
    n7, _ = add_san_move(n7, b7, "h5")
    n7, _ = add_san_move(n7, b7, "Bh7")
    n7, _ = add_san_move(n7, b7, "g5")
    n7, _ = add_san_move(n7, b7, "hxg5")
    n7, _ = add_san_move(n7, b7, "Nxg5")
    n7, _ = add_san_move(
        n7, b7, "Bg8!",
        "Question: An exclam? Black's last move looks rather eccentric, doesn't it?\n\n"
        "Answer: Rats love dark places! With the bishop retreat to safety, Black hides the piece from harm, covers sensitive central squares, "
        "and leaves White with zero targets.",
        cal=["h7g8"],
        csl=["Gg8"],
        nags=[1]
    )
    n7, _ = add_san_move(n7, b7, "Be3")
    n7, _ = add_san_move(n7, b7, "Nbd7")
    n7, _ = add_san_move(n7, b7, "d5")
    n7, _ = add_san_move(n7, b7, "cxd5")
    n7, _ = add_san_move(n7, b7, "exd5")
    n7, _ = add_san_move(n7, b7, "e5")
    n7, _ = add_san_move(n7, b7, "Bh3")
    n7, _ = add_san_move(n7, b7, "Qa5")
    n7, _ = add_san_move(n7, b7, "O-O-O")
    n7, _ = add_san_move(n7, b7, "O-O-O")
    n7, _ = add_san_move(n7, b7, "Bf5")
    n7, _ = add_san_move(n7, b7, "Kb8")
    n7, _ = add_san_move(n7, b7, "Rh4")
    n7, _ = add_san_move(n7, b7, "Nb6!")
    n7, _ = add_san_move(n7, b7, "Kb1")
    n7, _ = add_san_move(n7, b7, "g6!")
    n7, _ = add_san_move(n7, b7, "b4")
    n7, _ = add_san_move(
        n7, b7, "Na4!",
        "Exercise (combination alert): The queen is untouchable! Black seizes the initiative.",
        cal=["b6a4"],
        nags=[1]
    )
    n7, _ = add_san_move(n7, b7, "Rd3")
    n7, _ = add_san_move(n7, b7, "Nxc3+")
    n7, _ = add_san_move(n7, b7, "Rxc3")
    n7, _ = add_san_move(n7, b7, "Nxd5!")
    n7, _ = add_san_move(n7, b7, "Qc4")
    n7, _ = add_san_move(n7, b7, "Nxc3+")
    n7, _ = add_san_move(n7, b7, "Qxc3")
    n7, _ = add_san_move(n7, b7, "Qa4")
    n7, _ = add_san_move(n7, b7, "b5")
    n7, _ = add_san_move(n7, b7, "Qxb5+")
    n7, _ = add_san_move(n7, b7, "Rb4")
    n7, _ = add_san_move(n7, b7, "Qf1+")
    n7, _ = add_san_move(n7, b7, "Kb2")
    n7, _ = add_san_move(n7, b7, "d5")
    n7, _ = add_san_move(n7, b7, "Bd3")
    n7, _ = add_san_move(n7, b7, "d4")
    n7, _ = add_san_move(n7, b7, "Rxb7+!", "White sacrifices the rook for a desperate mating attack.", cal=["b4b7"])
    n7, _ = add_san_move(n7, b7, "Kxb7")
    n7, _ = add_san_move(n7, b7, "Be4+")
    n7, _ = add_san_move(n7, b7, "Kb8")
    n7, _ = add_san_move(n7, b7, "Qc6")
    n7, _ = add_san_move(n7, b7, "Rd7!")
    n7, _ = add_san_move(n7, b7, "Qxd7")
    n7, _ = add_san_move(n7, b7, "Qa6!")
    n7, _ = add_san_move(n7, b7, "Qe8+")
    n7, _ = add_san_move(n7, b7, "Qc8??", "Fatally blocking with the queen! Stepping the king to c7 would force a perpetual draw.", nags=[4])
    n7, _ = add_san_move(n7, b7, "Qxe5+")
    n7, _ = add_san_move(n7, b7, "Qc7")
    n7, _ = add_san_move(n7, b7, "Bf4")
    n7, _ = add_san_move(n7, b7, "Bd6")
    n7, _ = add_san_move(n7, b7, "Qe8+!", "Check! Black resigns. Mate follows on d6.", cal=["e5e8"], nags=[1])

    games.append(g7)

    # ----------------------------------------------------
    # MODEL GAME 8: Newerovski - Ovetchkin (Tula 2003)
    # Result: 0-1
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "Chapter 01: The Default Variation - Model Game 08",
            "Site": "Tula",
            "Date": "2003.??.??",
            "Round": "1.08",
            "White": "G. Newerovski",
            "Black": "Roman Ovetchkin",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Chapter": "1",
            "Section": "Model Games",
            "Topic": "Refuting Premature Pins (7.Bg5?!) & Dark-Square Dominance"
        },
        comment=(
            "CHAPTER 01: THE DEFAULT VARIATION\n\n"
            "MODEL GAME 8: NEWEROVSKI - OVETCHKIN (TULA 2003)\n\n"
            "A masterclass on punishing White's premature bishop pin. Grandmaster Roman Ovetchkin "
            "effortlessly picks up the bishop pair, launches a central counter-strike, "
            "seizes complete dominance over the dark squares, and concludes with a stylish bishop deflection."
        ),
        csl=["Gc4", "Gd4"],
        cal=["f7c4", "f6d4"]
    )
    b8 = g8.board()
    n8 = g8

    n8, _ = add_san_move(n8, b8, "Nf3")
    n8, _ = add_san_move(n8, b8, "d6")
    n8, _ = add_san_move(n8, b8, "d4")
    n8, _ = add_san_move(n8, b8, "Bg4")
    n8, _ = add_san_move(n8, b8, "e4")
    n8, _ = add_san_move(n8, b8, "Nf6")
    n8, _ = add_san_move(n8, b8, "Nc3")
    n8, _ = add_san_move(n8, b8, "c6")
    n8, _ = add_san_move(n8, b8, "h3")
    n8, _ = add_san_move(n8, b8, "Bh5")
    n8, _ = add_san_move(n8, b8, "Qe2")
    n8, _ = add_san_move(n8, b8, "e6")
    n8, _ = add_san_move(
        n8, b8, "Bg5?!",
        "Premature pin! White violates opening principles by swapping when holding a space advantage.",
        cal=["c1g5"],
        nags=[14]
    )
    n8, _ = add_san_move(n8, b8, "Be7")
    n8, _ = add_san_move(n8, b8, "Bxf6")
    n8, _ = add_san_move(n8, b8, "Bxf6", "Black gains the bishop pair and dark-square supremacy.", cal=["e7f6"], csl=["Gf6"])
    n8, _ = add_san_move(n8, b8, "g4")
    n8, _ = add_san_move(n8, b8, "Bg6")
    n8, _ = add_san_move(n8, b8, "h4")
    n8, _ = add_san_move(n8, b8, "h6")
    n8, _ = add_san_move(n8, b8, "O-O-O")
    n8, _ = add_san_move(n8, b8, "Nd7")
    n8, _ = add_san_move(n8, b8, "Qe3")
    n8, _ = add_san_move(n8, b8, "Be7")
    n8, _ = add_san_move(n8, b8, "Bd3")
    n8, _ = add_san_move(n8, b8, "h5")
    n8, _ = add_san_move(n8, b8, "g5")
    n8, _ = add_san_move(n8, b8, "Qb6")
    n8, _ = add_san_move(n8, b8, "Nd2")
    n8, _ = add_san_move(
        n8, b8, "e5!",
        "Central strike! When owning the bishop pair, open the position at the right moment.",
        cal=["e6e5"],
        nags=[1]
    )
    n8, _ = add_san_move(n8, b8, "Ne2")
    n8, _ = add_san_move(n8, b8, "f6!", "Chipping away at the center.", cal=["f7f6"])
    n8, _ = add_san_move(n8, b8, "Nc4")
    n8, _ = add_san_move(n8, b8, "Qc7")
    n8, _ = add_san_move(n8, b8, "gxf6")
    n8, _ = add_san_move(n8, b8, "Bxf6")
    n8, _ = add_san_move(n8, b8, "dxe5")
    n8, _ = add_san_move(n8, b8, "dxe5")
    n8, _ = add_san_move(n8, b8, "Rhg1")
    n8, _ = add_san_move(n8, b8, "Bf7")
    n8, _ = add_san_move(n8, b8, "Ng3")
    n8, _ = add_san_move(n8, b8, "b5!", "Chasing the knight.", cal=["b7b5"])
    n8, _ = add_san_move(n8, b8, "Nd2")
    n8, _ = add_san_move(n8, b8, "O-O-O", "Castling into full safety.")
    n8, _ = add_san_move(n8, b8, "c4")
    n8, _ = add_san_move(n8, b8, "Qb6!", "Infiltrating through the weakened dark squares.", cal=["c7b6"])
    n8, _ = add_san_move(n8, b8, "Qe2")
    n8, _ = add_san_move(n8, b8, "Nc5")
    n8, _ = add_san_move(n8, b8, "Bc2")
    n8, _ = add_san_move(n8, b8, "Ne6", "Targeting d4 and f4.", cal=["c5e6"])
    n8, _ = add_san_move(n8, b8, "cxb5")
    n8, _ = add_san_move(n8, b8, "Nd4", "Planting the monster knight on d4.", cal=["e6d4"], csl=["Gd4"])
    n8, _ = add_san_move(n8, b8, "Qe3")
    n8, _ = add_san_move(n8, b8, "Bxh4")
    n8, _ = add_san_move(n8, b8, "Nf3")
    n8, _ = add_san_move(n8, b8, "Bf6")
    n8, _ = add_san_move(n8, b8, "bxc6")
    n8, _ = add_san_move(n8, b8, "Qxc6")
    n8, _ = add_san_move(n8, b8, "Nxd4")
    n8, _ = add_san_move(n8, b8, "exd4")
    n8, _ = add_san_move(n8, b8, "Qa3")
    n8, _ = add_san_move(n8, b8, "Kb8")
    n8, _ = add_san_move(n8, b8, "Kb1")
    n8, _ = add_san_move(n8, b8, "h4")
    n8, _ = add_san_move(n8, b8, "Ne2")
    n8, _ = add_san_move(n8, b8, "Rhe8")
    n8, _ = add_san_move(n8, b8, "f3")
    n8, _ = add_san_move(n8, b8, "Qb6")
    n8, _ = add_san_move(n8, b8, "Nf4")
    n8, _ = add_san_move(n8, b8, "Re5!", "Switching the heavy artillery toward White's king.", cal=["e8e5"])
    n8, _ = add_san_move(n8, b8, "Qd3")
    n8, _ = add_san_move(n8, b8, "Rb5", "Direct hit on b2.", cal=["e5b5"], csl=["Gb2"])
    n8, _ = add_san_move(n8, b8, "b3")
    n8, _ = add_san_move(n8, b8, "Rc5")
    n8, _ = add_san_move(n8, b8, "Ne2")
    n8, _ = add_san_move(
        n8, b8, "Bc4!",
        "Exercise (combination alert): The killing blow! Deflecting the queen and winning on the spot.",
        cal=["f7c4"],
        csl=["Gc4", "Gd3"],
        nags=[3]
    )

    # Resignation line
    v_res8_b = b8.copy()
    v_res8_n, _ = add_san_move(n8, v_res8_b, "Qd2", "If White moves the queen...")
    v_res8_n, _ = add_san_move(v_res8_n, v_res8_b, "d3", "Pawn fork crashing through White's defenses!", cal=["d4d3"], csl=["Gd3"])

    games.append(g8)

    return games


def build_ch01_book_exercises():
    """
    8 in-book critical training exercises extracted from Chapter 1.
    Includes diagrams, objectives, solution trees, and pass mark scoring.
    """
    exercises = [
        {
            "num": 1,
            "round": "1.09",
            "fen": "6k1/4bppp/pnn1p3/3pP3/3P4/1PB2BPP/5P2/2N3K1 b - - 2 27",
            "to_move": "Black",
            "title": "Petrosian's Immortal Knight Manoeuvre",
            "target": "Find a manoeuvre that forces White to part with the active bishop.",
            "points": "2 points",
            "moves": [("Na8", "2 points! Petrosian redirects the knight toward the queenside outpost, forcing White to trade the bishop!", [1]),
                      ("Be2", ""),
                      ("Nc7", "Heading toward the active outpost!"),
                      ("Kf1", ""),
                      ("f5", "Fixing pawns on dark squares!")]
        },
        {
            "num": 2,
            "round": "1.10",
            "fen": "6k1/4b1p1/2n1p3/1p1pPp1p/3P4/1P4PP/1B3P2/2N2K2 w - - 0 33",
            "to_move": "White",
            "title": "Pawn Tension & Kingside Integrity",
            "target": "Assess White's best continuation: Should White advance kingside pawns or centralize the king?",
            "points": "1 point",
            "candidates": [
                [("f3", "In the game White erroneously pushed the f-pawn, allowing Black to create a decisive tear in White's kingside.", [2]),
                 ("h4", "Prying open the kingside!", [1]),
                 ("gxh4", ""),
                 ("Bxh4", "Black establishes active piece play.")]
            ],
            "moves": [("Ke2", "1 point! The only correct path. White avoids touching kingside pawns, preserving structural equality.", [1])]
        },
        {
            "num": 3,
            "round": "1.11",
            "fen": "8/8/1b2p3/3pPnpk/1p1P1p2/1P3P1P/1B2N2K/8 b - - 9 49",
            "to_move": "Black",
            "title": "The Decisive Zugzwang",
            "target": "Infiltration is the issue for Black. How does Petrosian manage it?",
            "points": "1 point",
            "moves": [("Kh4", "1 point! Zugzwang! White's pieces have no good moves.", [1]),
                      ("Kg2", "Forced."),
                      ("Ne3+", "Decisive tactical check!", [1]),
                      ("Kh2", ""),
                      ("Nc2", "Winning central pawns and forcing the game!", [1])]
        },
        {
            "num": 4,
            "round": "1.12",
            "fen": "r2qkb1r/pp1n1ppp/2n1p3/2ppPb2/3P1B2/1NN5/PPP1BPPP/R2Q1RK1 w kq - 2 11",
            "to_move": "White",
            "title": "Multiple Choice: Central Resolution",
            "target": "Find White's strongest continuation to maintain central control.",
            "points": "1 point",
            "candidates": [
                [("Re1", "Passive defense allowing Black central counterplay.", [2])],
                [("Bb5", "Premature attack easily parried by Black.", [2])]
            ],
            "moves": [("dxc5", "1 point! Clearing the central outpost! This yields a French-like position with White gripping the center.", [1]),
                      ("Bxc5", "Black recaptures with active piece play.")]
        },
        {
            "num": 5,
            "round": "1.13",
            "fen": "r2qk2r/pp1n1pb1/4p1b1/3pP2p/2pN2pP/2N3B1/PPP2PP1/2RQR1K1 w kq - 4 20",
            "to_move": "White",
            "title": "The Critical Sacrifice Decision",
            "target": "White leads in development. Work out the ramifications of a knight sacrifice in the center.",
            "points": "2 points",
            "moves": [("Nxd5", "2 points! Technically unsound, but creates immense practical complications in a rapid game!", [1]),
                      ("exd5", ""),
                      ("e6", "Opening up lines against Black's king!", [1])]
        },
        {
            "num": 6,
            "round": "1.14",
            "fen": "r3k2r/ppqnbpp1/2p1pnb1/3pP2p/3P1PP1/2N1B2P/PPPNB3/R2Q1RK1 b kq - 0 13",
            "to_move": "Black",
            "title": "Standing Your Ground",
            "target": "White threatens the kingside knight with an advancing pawn storm. Find Black's most dynamic response.",
            "points": "2 points",
            "moves": [("hxg4", "2 points! A sound and fearless piece sacrifice!", [1]),
                      ("hxg4", ""),
                      ("Ne4", "Dominating the central outpost!", [1])]
        },
        {
            "num": 7,
            "round": "1.15",
            "fen": "2k1rr2/ppnn2p1/2p1pqp1/3p4/3P2PP/5NR1/PPP1QP2/1K1NR3 b - - 5 20",
            "to_move": "Black",
            "title": "Kasparov's Central Breakthrough",
            "target": "How does Black eliminate the backward pawn and seize the initiative?",
            "points": "2 points",
            "moves": [("e5", "2 points! Kasparov's profound pawn breakthrough!", [1]),
                      ("dxe5", ""),
                      ("Qf4", "Absolute blockade with overwhelming initiative!", [1])]
        },
        {
            "num": 8,
            "round": "1.16",
            "fen": "1k1r4/p4bp1/1q3b2/2r5/3pP2p/1P1Q1P2/P1B1N3/1K1R2R1 b - - 2 38",
            "to_move": "Black",
            "title": "The Decisive Deflection",
            "target": "Find the move which bludgeons all hope.",
            "points": "1 point",
            "moves": [("Bc4", "1 point! Deflecting the queen away from defense!", [1]),
                      ("Qd2", ""),
                      ("d3", "Pawn fork winning on the spot!", [1])]
        }
    ]

    games = []
    for ex in exercises:
        headers = {
            "Event": f"Chapter 01: The Default Variation - In-Book Exercise {ex['num']:02d}",
            "Site": "Training Course",
            "Date": "2026.10.15",
            "Round": ex["round"],
            "White": f"{ex['to_move']} to move",
            "Black": ex["title"],
            "Result": "1-0" if ex["to_move"] == "White" else "0-1",
            "FEN": ex["fen"],
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Chapter": "1",
            "Section": "Book Exercises",
            "Points": ex["points"],
            "PassMark": "60%"
        }
        root_comment = (
            f"EXERCISE {ex['num']}: {ex['to_move'].upper()} TO MOVE\n\n"
            f"Title: {ex['title']}\n"
            f"Target: {ex['target']}\n"
            f"Pass Mark: {ex['points']}"
        )
        game = create_game(headers, fen=ex["fen"], comment=root_comment)
        board = game.board()

        # Add mainline moves first
        node = game
        for item in ex["moves"]:
            m_str = item[0]
            comm = item[1]
            nag_list = item[2] if len(item) > 2 else []
            node, _ = add_san_move(node, board, m_str, comment=comm, nags=nag_list)

        # Add candidate variations if any as sidelines from the root game
        for cand in ex.get("candidates", []):
            b_cand = game.board()
            n_cand = game
            for item in cand:
                m_str = item[0]
                comm = item[1]
                nag_list = item[2] if len(item) > 2 else []
                n_cand, _ = add_san_move(n_cand, b_cand, m_str, comment=comm, nags=nag_list)
        games.append(game)

    return games


def build_all_ch01():
    """
    Assemble the master collection of 41 games for Chapter 1:
    - 1 Repertoire Tree
    - 8 Complete Model Games
    - 8 In-Book Exercises
    - 24 Progressive Lichess Exercises
    """
    print("[1/4] Building Chapter 1 Repertoire Tree...")
    rep_tree = [build_ch01_repertoire_tree()]

    print("[2/4] Building 7 Complete Model Games...")
    model_games = build_ch01_model_games()

    print("[3/4] Building 8 In-Book Interactive Exercises...")
    book_exercises = build_ch01_book_exercises()

    print("[4/4] Processing 24 Progressive Lichess Exercises...")
    lichess_json = os.path.abspath(r"chapters/lakdawala_1_d6/Chapter01_The_Default_Variation/lichess_exercises.json")
    lichess_exercises = process_lichess_exercises(
        json_path=lichess_json,
        chapter_num=1,
        chapter_title="The Default Variation"
    )

    all_games = rep_tree + model_games + book_exercises + lichess_exercises
    return {
        "all": all_games,
        "repertoire": rep_tree,
        "model_games": model_games,
        "book_exercises": book_exercises,
        "lichess_exercises": lichess_exercises,
        "exercises": book_exercises + lichess_exercises
    }


def main():
    print("=" * 70)
    print("CHAPTER 1: THE DEFAULT VARIATION - PGN GENERATOR")
    print("=" * 70)

    data = build_all_ch01()
    all_games = data["all"]
    rep_tree = data["repertoire"]
    model_games = data["model_games"]
    exercises = data["exercises"]

    # Paths
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    ch_dir = os.path.join(base_dir, "chapters", "lakdawala_1_d6", "Chapter01_The_Default_Variation")
    pgn_db_dir = os.path.join(base_dir, "PGN Database", "lakdawala_1_d6")
    modules_dir = os.path.join(pgn_db_dir, "modules")

    os.makedirs(ch_dir, exist_ok=True)
    os.makedirs(modules_dir, exist_ok=True)

    # 1. Master Chapter Database in PGN Database/lakdawala_1_d6/
    master_pgn = os.path.join(pgn_db_dir, "Chapter01_The_Default_Variation.pgn")
    print(f"\nSaving Master Chapter Database ({len(all_games)} games)...")
    save_pgn_file(all_games, master_pgn, lint=True)

    # 2. Mirror to chapters folder
    ch_pgn = os.path.join(ch_dir, "Chapter01_The_Default_Variation.pgn")
    print(f"Mirroring to Chapter Folder...")
    save_pgn_file(all_games, ch_pgn, lint=False)

    # 3. Modular Sub-Databases
    mod_rep = os.path.join(modules_dir, "Chapter01_Repertoire_Tree.pgn")
    mod_games = os.path.join(modules_dir, "Chapter01_Model_Games.pgn")
    mod_ex = os.path.join(modules_dir, "Chapter01_Exercises.pgn")

    print("\nSaving Modular Sub-Databases...")
    save_pgn_file(rep_tree, mod_rep, lint=False)
    save_pgn_file(model_games, mod_games, lint=False)
    save_pgn_file(exercises, mod_ex, lint=False)

    print("\n" + "=" * 70)
    print("SUCCESS: Chapter 1 PGN Module perfectly built and verified!")
    print(f"Total Games Generated: {len(all_games)}")
    print(f"  - Repertoire Tree:   {len(rep_tree)}")
    print(f"  - Model Games:       {len(model_games)}")
    print(f"  - Total Exercises:   {len(exercises)} (8 In-Book + 24 Lichess)")
    print("=" * 70)


if __name__ == "__main__":
    main()
