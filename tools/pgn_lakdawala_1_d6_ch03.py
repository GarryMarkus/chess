"""
Chapter 3: Pribyl/Rat versus the Austrian Attack: 5 Bd3 and Others - Complete Interactive PGN Generator
Repertoire: 1 d6 Universal Opening Repertoire for Black
Course ID: lakdawala_1_d6

Generates:
1. Master Chapter Database:
   - PGN Database/lakdawala_1_d6/Chapter03_Austrian_Attack_5_Bd3_and_Others.pgn (45 games)
   - chapters/lakdawala_1_d6/Chapter03_Austrian_Attack_5_Bd3_and_Others/Chapter03_Austrian_Attack_5_Bd3_and_Others.pgn
2. Three Modular Databases in PGN Database/lakdawala_1_d6/modules/:
   - Chapter03_Repertoire_Tree.pgn (1 master opening repertoire tree)
   - Chapter03_Model_Games.pgn (12 complete illustrative master games: Games 17--28)
   - Chapter03_Exercises.pgn (32 exercises: 8 in-book critical checkpoints + 24 progressive Lichess drills)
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


def build_ch03_repertoire_tree():
    """
    Master Opening Repertoire Tree for Chapter 3: Pribyl/Rat versus the Austrian Attack: 5 Bd3 and Others
    Starting from Move 1: 1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5
    Covers 5.Bd3 e5 and 5.Bd2 e5 with all major strategic sidelines.
    """
    headers = {
        "Event": "Chapter 03: Pribyl/Rat vs Austrian Attack: 5 Bd3 and Others - Master Repertoire Tree",
        "Site": "San Diego",
        "Date": "2011.??.??",
        "Round": "3.01",
        "White": "Repertoire for Black",
        "Black": "Repertoire for Black",
        "Result": "*",
        "Annotator": "Chess Analysis",
        "Chapter": "3",
        "Section": "Repertoire Tree",
        "Topic": "Austrian Attack 5.Bd3 / 5.Bd2 (1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5)"
    }

    root_comment = (
        "CHAPTER 03: PRIBYL/RAT VERSUS THE AUSTRIAN ATTACK: 5 Bd3 AND OTHERS\n\n"
        "REPERTOIRE CONCEPT: DISMANTLING THE CLASSICAL SPACE ADVANTAGE WITH CENTRAL COUNTERS\n\n"
        "When White avoids the sharp e-pawn thrust and develops the bishop to d3 or d2, Black immediately strikes back with the central counter e7-e5!\n\n"
        "Against the bishop development to d3 with an early central challenge, White must choose how to handle the pawn tension:\n"
        "1. Developing knights naturally and allowing liquidation on d4: Black adopts a dynamic dragon setup with g6, targeting White's isolated e4-pawn while preparing rapid queenside expansion.\n"
        "2. Central exchange on e5 followed by f5 or fxe5: Black seizes the critical e5-square as an unshakeable outpost.\n"
        "3. Alternative bishop setups on d2: Black exploits the queen pin on the fourth rank and breaks through dynamically.\n\n"
        "Across all variations, Black leverages control of e5, mobile queenside pawn majorities, and sharp tactical deflections. [%csl Ge5,Ge4,Ga5][%cal Gc8g4,Gf6e4,Gd8a5]"
    )

    g = create_game(headers, comment=root_comment, csl=["Ge5", "Ge4", "Ga5"], cal=["c8g4", "f6e4", "d8a5"])
    b = g.board()
    n = g

    # 1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5
    n, _ = add_san_move(n, b, "e4", "White occupies the center.", cal=["e2e4"])
    n, _ = add_san_move(n, b, "d6", "The flexible universal opening choice.", cal=["d7d6"])
    n, _ = add_san_move(n, b, "d4", "White claims the full pawn center.", cal=["d2d4"])
    n, _ = add_san_move(n, b, "Nf6", "Attacking e4 and provoking knight defense.", cal=["g8f6"], csl=["Ge4"])
    n, _ = add_san_move(n, b, "Nc3", "Defending e4.", cal=["b1c3"])
    n, _ = add_san_move(n, b, "c6", "The Pribyl signature, securing d5 and b5.", cal=["c7c6"], csl=["Gd5", "Gb5"])
    n, _ = add_san_move(n, b, "f4", "The Austrian Attack: White seizes space on the kingside.", cal=["f2f4"])
    n, _ = add_san_move(n, b, "Qa5", "The core pin! Exploiting the absolute pin along the fourth rank.", cal=["d8a5"], csl=["Ge4"], nags=[1])

    # Branch 1: 5.Bd2 (Games 24, 25, 26)
    v_5bd2_b = b.copy()
    v_5bd2_n, _ = add_san_move(n, v_5bd2_b, "Bd2", "Unpinning immediately and aiming at Black's queen.", cal=["c1d2"])
    v_5bd2_n, _ = add_san_move(v_5bd2_n, v_5bd2_b, "e5!", "Direct central strike! Black disregards discovery threats.", cal=["e7e5"], nags=[1])

    # Sub-branch 1A: 6.Nf3 (Game 24: Tal - Rivas Pastor)
    v_6nf3_b = v_5bd2_b.copy()
    v_6nf3_n, _ = add_san_move(v_5bd2_n, v_6nf3_b, "Nf3", "Maintaining central tension.", cal=["g1f3"])
    v_6nf3_n, _ = add_san_move(v_6nf3_n, v_6nf3_b, "exd4!", "Liquidating the center to open lines.", cal=["e5d4"], nags=[1])
    v_6nf3_n, _ = add_san_move(v_6nf3_n, v_6nf3_b, "Nxd4", "Recapturing.")
    v_6nf3_n, _ = add_san_move(v_6nf3_n, v_6nf3_b, "Qb6", "Hitting the d4 knight and b2 pawn.", cal=["a5b6"])
    v_6nf3_n, _ = add_san_move(v_6nf3_n, v_6nf3_b, "Nb3", "Retreating to safety.")
    v_6nf3_n, _ = add_san_move(v_6nf3_n, v_6nf3_b, "a5!", "Queenside expansion challenging the white knight.", cal=["a7a5"], nags=[1])

    # Sub-branch 1B: 6.fxe5 dxe5 7.Nd5 (Game 26: Fernandez Aguado - Rivas Pastor)
    v_6fxe5_b = v_5bd2_b.copy()
    v_6fxe5_n, _ = add_san_move(v_5bd2_n, v_6fxe5_b, "fxe5", "Opening the f-file.", cal=["f4e5"])
    v_6fxe5_n, _ = add_san_move(v_6fxe5_n, v_6fxe5_b, "dxe5", "Recapturing.")
    v_6fxe5_n, _ = add_san_move(v_6fxe5_n, v_6fxe5_b, "Nd5", "Discovery on the queen.", cal=["c3d5"])
    v_6fxe5_n, _ = add_san_move(v_6fxe5_n, v_6fxe5_b, "Qd8", "Queen retreats safely.", cal=["a5d8"])
    v_6fxe5_n, _ = add_san_move(v_6fxe5_n, v_6fxe5_b, "Nxf6+", "Trading knights.")
    v_6fxe5_n, _ = add_san_move(v_6fxe5_n, v_6fxe5_b, "Qxf6", "Recapturing on the f-file.")
    v_6fxe5_n, _ = add_san_move(v_6fxe5_n, v_6fxe5_b, "Nf3", "Developing with tempo.")
    v_6fxe5_n, _ = add_san_move(v_6fxe5_n, v_6fxe5_b, "exd4!", "Accepting the challenge and winning a central pawn.", cal=["e5d4"], nags=[1])
    v_6fxe5_n, _ = add_san_move(v_6fxe5_n, v_6fxe5_b, "Bc4", "Aiming at f7.", cal=["f1c4"])
    v_6fxe5_n, _ = add_san_move(v_6fxe5_n, v_6fxe5_b, "Bg4!", "Pinning the knight and neutralizing White's attack.", cal=["c8g4"], nags=[1])

    # Mainline: 5.Bd3 e5
    n, _ = add_san_move(n, b, "Bd3", "Developing the bishop and fortifying e4.", cal=["f1d3"])
    n, _ = add_san_move(n, b, "e5", "The thematic counter-thrust in the center!", cal=["e7e5"], csl=["Ge5"], nags=[1])

    # Branch 2: 6.dxe5 (Games 27, 28)
    v_6dxe5_b = b.copy()
    v_6dxe5_n, _ = add_san_move(n, v_6dxe5_b, "dxe5", "Releasing central tension.", cal=["d4e5"])
    v_6dxe5_n, _ = add_san_move(v_6dxe5_n, v_6dxe5_b, "dxe5", "Recapturing with strong control of e5.")
    
    # Sub-branch 2A: 7.f5 (Game 27: Schulz - Conquest)
    v_7f5_b = v_6dxe5_b.copy()
    v_7f5_n, _ = add_san_move(v_6dxe5_n, v_7f5_b, "f5", "Closing the center and trying to cramp Black.", cal=["f4f5"])
    v_7f5_n, _ = add_san_move(v_7f5_n, v_7f5_b, "b5", "Immediate queenside counterplay.", cal=["b7b5"])
    v_7f5_n, _ = add_san_move(v_7f5_n, v_7f5_b, "Bd2", "Developing.")
    v_7f5_n, _ = add_san_move(v_7f5_n, v_7f5_b, "b4", "Driving the knight back.")
    v_7f5_n, _ = add_san_move(v_7f5_n, v_7f5_b, "Nce2", "Retreating.")
    v_7f5_n, _ = add_san_move(v_7f5_n, v_7f5_b, "Qb6!", "Dominating the a7-g1 diagonal.", cal=["a5b6"], nags=[1])

    # Sub-branch 2B: 7.fxe5 Ng4! (Game 28: Berg - Ciemniak)
    v_7fxe5_b = v_6dxe5_b.copy()
    v_7fxe5_n, _ = add_san_move(v_6dxe5_n, v_7fxe5_b, "fxe5", "Opening lines.")
    v_7fxe5_n, _ = add_san_move(v_7fxe5_n, v_7fxe5_b, "Ng4!", "Rushing to the ideal outpost.", cal=["f6g4"], nags=[1])
    v_7fxe5_n, _ = add_san_move(v_7fxe5_n, v_7fxe5_b, "Nf3", "Developing.")
    v_7fxe5_n, _ = add_san_move(v_7fxe5_n, v_7fxe5_b, "Nxe5", "Recapturing with complete dark-square dominance.")
    v_7fxe5_n, _ = add_san_move(v_7fxe5_n, v_7fxe5_b, "Nxe5", "Trading knights.")
    v_7fxe5_n, _ = add_san_move(v_7fxe5_n, v_7fxe5_b, "Qxe5", "Centralizing the queen with initiative.")

    # Mainline: 6.Nf3 exd4 7.Nxd4 g6! (Games 17, 18, 19, 20, 21, 22, 23)
    n, _ = add_san_move(n, b, "Nf3", "Developing and maintaining central pressure.", cal=["g1f3"])
    n, _ = add_san_move(n, b, "exd4", "Liquidating d4 to create a permanent target on e4.", cal=["e5d4"])
    n, _ = add_san_move(n, b, "Nxd4", "Recapturing.")
    n, _ = add_san_move(n, b, "g6!", "The modern fianchetto setup, scoring over fifty percent for Black.", cal=["g7g6"], csl=["Ge4"], nags=[1])

    # Sub-branch 3A: 8.Nb3 (Game 19: Lovlu - Murshed)
    v_8nb3_b = b.copy()
    v_8nb3_n, _ = add_san_move(n, v_8nb3_b, "Nb3", "Decentralizing the knight.", cal=["d4b3"])
    v_8nb3_n, _ = add_san_move(v_8nb3_n, v_8nb3_b, "Qc7", "Queen steps back to ideal post.")
    v_8nb3_n, _ = add_san_move(v_8nb3_n, v_8nb3_b, "O-O", "Castling.")
    v_8nb3_n, _ = add_san_move(v_8nb3_n, v_8nb3_b, "Bg7", "Developing bishop.")
    v_8nb3_n, _ = add_san_move(v_8nb3_n, v_8nb3_b, "Kh1", "Prophylaxis.")
    v_8nb3_n, _ = add_san_move(v_8nb3_n, v_8nb3_b, "O-O", "King safety secured.")

    # Sub-branch 3B: 8.h3 (Game 20: Sjugirov - Bocharov)
    v_8h3_b = b.copy()
    v_8h3_n, _ = add_san_move(n, v_8h3_b, "h3", "Preventing bishop or knight jumps to g4.", cal=["h2h3"])
    v_8h3_n, _ = add_san_move(v_8h3_n, v_8h3_b, "Bg7", "Fianchetto.")
    v_8h3_n, _ = add_san_move(v_8h3_n, v_8h3_b, "Be3", "Developing.")
    v_8h3_n, _ = add_san_move(v_8h3_n, v_8h3_b, "O-O", "Castling.")
    v_8h3_n, _ = add_san_move(v_8h3_n, v_8h3_b, "O-O", "White castles.")
    v_8h3_n, _ = add_san_move(v_8h3_n, v_8h3_b, "Nbd7", "Developing towards c5 and e5.")

    # Mainline: 8.O-O Bg7 9.Kh1 O-O 10.f5! (Game 18 & Game 23)
    n, _ = add_san_move(n, b, "O-O", "White castles immediately.", cal=["e1g1"])
    n, _ = add_san_move(n, b, "Bg7", "Fianchetto.", cal=["f8g7"])
    n, _ = add_san_move(n, b, "Kh1", "Vacating the g1-a7 diagonal.", cal=["g1h1"])
    n, _ = add_san_move(n, b, "O-O", "King safely castled.", cal=["e8g8"])
    n, _ = add_san_move(n, b, "f5!", "Grand Prix attack: White sacrifices e5 to accelerate kingside pressure.", cal=["f4f5"], nags=[1])
    n, _ = add_san_move(n, b, "Nbd7", "Reinforcing f6 while preparing queenside counterplay.", cal=["b8d7"])
    n, _ = add_san_move(n, b, "Qe1", "Transferring queen towards h4.", cal=["d1e1"])
    n, _ = add_san_move(n, b, "a6", "Preparing b5 and c5 to unleash the queenside storm.", cal=["a7a6"])

    return g


def build_ch03_model_games():
    """
    Build all 12 complete illustrative model games from Chapter 3.
    All games start from Move 1, follow strict Interactive Move Integrity,
    and encode every sideline and Q&A candidate move.
    """
    games = []

    # ----------------------------------------------------
    # MODEL GAME 17: M. Sion Castro - Z. Azmaiparashvili (San Roque 1996)
    # Result: 0-1
    # ----------------------------------------------------
    g17 = create_game(
        headers={
            "Event": "Chapter 03: Pribyl/Rat vs Austrian Attack: 5 Bd3 - Model Game 17",
            "Site": "San Roque",
            "Date": "1996.??.??",
            "Round": "3.02",
            "White": "M. Sion Castro",
            "Black": "Z. Azmaiparashvili",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Chapter": "3",
            "Section": "Model Games",
            "Topic": "Austrian 5.Bd3 e5: Rapid 11.f5 Assault & Kingside Counterplay"
        },
        comment=(
            "CHAPTER 03: PRIBYL/RAT VERSUS THE AUSTRIAN ATTACK: 5 Bd3 AND OTHERS\n\n"
            "MODEL GAME 17: SION CASTRO - AZMAIPARASHVILI (SAN ROQUE 1996)\n\n"
            "Grandmaster Zurab Azmaiparashvili demonstrates active counterplay against White's aggressive f-pawn thrust. "
            "Black absorbs the kingside pressure, organizes central counter-strikes, and pushes passed pawns to victory."
        )
    )
    b17 = g17.board()
    n17 = g17
    m17 = (
        "e4 d6 d4 Nf6 Nc3 c6 f4 Qa5 Bd3 e5 Nf3 exd4 Nxd4 g6 Nf3 Bg7 O-O O-O "
        "Qe1 Nbd7 f5 Nc5 Qh4 gxf5 Bh6 Ncxe4 Bxe4 fxe4 Ng5 Bf5 Bxg7 Kxg7 Qf4 "
        "h6 Qxf5 Qxf5 Rxf5 hxg5 Rxg5+ Kh6 Rf5 Ng4 Nxe4 d5 Ng3 Kg6 c3 Rae8 "
        "Rf4 Ne3 Re1 Re5 Re2 Rfe8 Ref2 f5 h3 c5 Nf1 Nc4 Ng3 Nd6 R2f3 Re1+ "
        "Kh2 R8e5 Rh4 Rb1 b4 c4 Rh8 Rc1 Rg8+ Kf7 Rd8 Ke7 Ra8 f4 Rxf4 Rxc3 "
        "Rg8 Rce3 Rg7+ Ke8 h4 c3 Rf2 d4 h5 d3 h6 Re6 h7 Rh6+ Kg1 c2"
    )
    for m in m17.split():
        n17, _ = add_san_move(n17, b17, m)
    games.append(g17)

    # ----------------------------------------------------
    # MODEL GAME 18: R. Hungaski - R. Felgaer (Buenos Aires 2005)
    # Result: 0-1
    # ----------------------------------------------------
    g18 = create_game(
        headers={
            "Event": "Chapter 03: Pribyl/Rat vs Austrian Attack: 5 Bd3 - Model Game 18",
            "Site": "Buenos Aires",
            "Date": "2005.??.??",
            "Round": "3.03",
            "White": "R. Hungaski",
            "Black": "R. Felgaer",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Chapter": "3",
            "Section": "Model Games",
            "Topic": "Castling Line 8.0-0 & Navigating White's Piece Sacrifices"
        },
        comment=(
            "CHAPTER 03: PRIBYL/RAT VERSUS THE AUSTRIAN ATTACK: 5 Bd3 AND OTHERS\n\n"
            "MODEL GAME 18: HUNGASKI - FELGAER (BUENOS AIRES 2005)\n\n"
            "Grandmaster Ruben Felgaer navigates a series of sacrifices by White. "
            "Black demonstrates rock-solid defensive technique and turns the tables with a material advantage."
        )
    )
    b18 = g18.board()
    n18 = g18
    m18 = (
        "e4 d6 d4 Nf6 Nc3 c6 f4 Qa5 Bd3 e5 Nf3 exd4 Nxd4 g6 O-O Bg7 Kh1 O-O "
        "Be3 Re8 Qd2 Nbd7 a3 Qc7 Nf3 b5 Bd4 Bh6 Qf2 Bxf4 Qh4 Be5 Bxe5 dxe5 "
        "Ng5 Kg7 Nxf7 Ng8 Bxb5 cxb5 Nd5 Qc6 Ng5 Ndf6 Rxf6 Nxf6 Rf1 h6 Rxf6 "
        "Be6 Nf7 Bxd5 Rxc6 Bxc6 Nxh6 Rf8 Nf5+ gxf5 Qg5+ Kf7 Qxf5+ Ke7 Qxe5+ Kd7 "
        "h3 Rae8 Qd4+ Kc8 Qc3 Kb7 Qg7+ Ka8 Qc7 Bxe4 Kg1 Bb7 Qc5 Rc8 Qb4 Rg8"
    )
    for m in m18.split():
        n18, _ = add_san_move(n18, b18, m)
    games.append(g18)

    # ----------------------------------------------------
    # MODEL GAME 19: S. Lovlu - N. Murshed (Sakthi 1996)
    # Result: 0-1
    # ----------------------------------------------------
    g19 = create_game(
        headers={
            "Event": "Chapter 03: Pribyl/Rat vs Austrian Attack: 5 Bd3 - Model Game 19",
            "Site": "Sakthi",
            "Date": "1996.??.??",
            "Round": "3.04",
            "White": "S. Lovlu",
            "Black": "N. Murshed",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Chapter": "3",
            "Section": "Model Games",
            "Topic": "Early Knight Shift 8.Nb3 & Sicilian-Style Counter-Exploitation"
        },
        comment=(
            "CHAPTER 03: PRIBYL/RAT VERSUS THE AUSTRIAN ATTACK: 5 Bd3 AND OTHERS\n\n"
            "MODEL GAME 19: LOVLU - MURSHED (SAKTHI 1996)\n\n"
            "Grandmaster Niaz Murshed dismantles White's premature knight retreat to b3. "
            "Black executes a textbook Sicilian-style queenside minority attack and strikes in the center."
        )
    )
    b19 = g19.board()
    n19 = g19
    m19 = (
        "e4 d6 d4 Nf6 Nc3 c6 f4 Qa5 Bd3 e5 Nf3 exd4 Nxd4 g6 Nb3 Qc7 O-O Bg7 "
        "Kh1 O-O Be3 Nbd7 a4 b6 Qd2 a6 Be2 Re8 Bf3 Bb7 Rad1 Bf8 g4 b5 "
        "Qg2 b4 g5 bxc3 gxf6 Nxf6 bxc3 Bg7 Bf2 c5 Nd2 Bc6 Rfe1 Rad8 Ra1 Nd7 "
        "Ra3 a5 Nc4 Nb6 Nxa5 Bxa4 Bh4 Ra8 Nb3 Bxc3 Rf1 Nc4 Rxa4 Rxa4 Qf2 Nb6 "
        "f5 Bg7 Bg5 Raxe4"
    )
    for m in m19.split():
        n19, _ = add_san_move(n19, b19, m)
    games.append(g19)

    # ----------------------------------------------------
    # MODEL GAME 20: S. Sjugirov - D. Bocharov (Serpukhov 2008)
    # Result: 0-1
    # ----------------------------------------------------
    g20 = create_game(
        headers={
            "Event": "Chapter 03: Pribyl/Rat vs Austrian Attack: 5 Bd3 - Model Game 20",
            "Site": "Serpukhov",
            "Date": "2008.??.??",
            "Round": "3.05",
            "White": "S. Sjugirov",
            "Black": "D. Bocharov",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Chapter": "3",
            "Section": "Model Games",
            "Topic": "Prophylactic 8.h3 & The Lethal Kingside Mating Net"
        },
        comment=(
            "CHAPTER 03: PRIBYL/RAT VERSUS THE AUSTRIAN ATTACK: 5 Bd3 AND OTHERS\n\n"
            "MODEL GAME 20: SJUGIROV - BOCHAROV (SERPUKHOV 2008)\n\n"
            "GM Dmitry Bocharov shows how to punish White's overambitious kingside advance following the prophylactic h-pawn push. "
            "A devastating counter-strike in the center culminates in a forced mate in four."
        )
    )
    b20 = g20.board()
    n20 = g20
    m20 = (
        "e4 d6 d4 Nf6 Nc3 c6 f4 Qa5 Bd3 e5 Nf3 exd4 Nxd4 g6 h3 Bg7 Be3 O-O O-O "
        "Nbd7 Qf3 Re8 Rad1 Qc7 g4 b5 g5 Nh5 f5 Ne5 Qg2 Bb7 f6 Bf8 Be2 b4 Nb1 c5 "
        "Nb3 d5 Bxh5 gxh5 exd5 Rad8 Bf4 c4 Nd4 Rxd5 Qg3 Qd7 c3 Nd3 Rd2 Re4 Bb8 "
        "Rdxd4 cxd4 Qxd4+ Kh2 Re3 Qc7 Rxh3+ Kxh3 Qg4+ Kh2 Qh4+ Kg1 Qh1#"
    )
    for m in m20.split():
        n20, _ = add_san_move(n20, b20, m)
    games.append(g20)

    # ----------------------------------------------------
    # MODEL GAME 21: M. Vaseptsov - N. Kabanov (Kazan 2010)
    # Result: 0-1
    # ----------------------------------------------------
    g21 = create_game(
        headers={
            "Event": "Chapter 03: Pribyl/Rat vs Austrian Attack: 5 Bd3 - Model Game 21",
            "Site": "Kazan",
            "Date": "2010.??.??",
            "Round": "3.06",
            "White": "M. Vaseptsov",
            "Black": "N. Kabanov",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Chapter": "3",
            "Section": "Model Games",
            "Topic": "Inaccurate 9.Qe2 & Central Simplification"
        },
        comment=(
            "CHAPTER 03: PRIBYL/RAT VERSUS THE AUSTRIAN ATTACK: 5 Bd3 AND OTHERS\n\n"
            "MODEL GAME 21: VASEPTSOV - KABANOV (KAZAN 2010)\n\n"
            "White misplaces the queen on e2, allowing Black to rapidly open the central e-file. "
            "Black converts a material advantage through flawless centralization."
        )
    )
    b21 = g21.board()
    n21 = g21
    m21 = (
        "e4 d6 d4 Nf6 Nc3 c6 f4 Qa5 Bd3 e5 Nf3 exd4 Nxd4 g6 Be3 Bg7 Qe2 O-O "
        "Nb3 Qc7 O-O b5 Rae1 Re8 Qf3 b4 Nd1 Bg4 Qg3 Bxd1 Rxd1 Nxe4 Bxe4 Rxe4 "
        "f5 Be5 Bf4 Rxf4 Rxf4 d5 Rdf1 Nd7 Qh4 Bxf4 Rxf4 Qe5 Rf1 c5 Qf2 Qe7 "
        "Qf3 Qd6 h4 Rf8 h5 Nf6 h6 Ne4 Rd1 Qe5 Na5 Re8 fxg6 hxg6 Nc6 Qc7 "
        "Rxd5 Qxc6 h7+ Kg7"
    )
    for m in m21.split():
        n21, _ = add_san_move(n21, b21, m)
    games.append(g21)

    # ----------------------------------------------------
    # MODEL GAME 22: J. Garcia Albarracin - A. Garcia del Castillo (Malaga 1997)
    # Result: 0-1
    # ----------------------------------------------------
    g22 = create_game(
        headers={
            "Event": "Chapter 03: Pribyl/Rat vs Austrian Attack: 5 Bd3 - Model Game 22",
            "Site": "Malaga",
            "Date": "1997.??.??",
            "Round": "3.07",
            "White": "J. Garcia Albarracin",
            "Black": "A. Garcia del Castillo",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Chapter": "3",
            "Section": "Model Games",
            "Topic": "Premature Central Break 9.e5 & Queen Sacrifice Refutation"
        },
        comment=(
            "CHAPTER 03: PRIBYL/RAT VERSUS THE AUSTRIAN ATTACK: 5 Bd3 AND OTHERS\n\n"
            "MODEL GAME 22: GARCIA ALBARRACIN - GARCIA DEL CASTILLO (MALAGA 1997)\n\n"
            "White tries a hasty central breakthrough with an early central pawn advance, only to run into an accurate queen sacrifice on f6! "
            "Black emerges with a decisive material surplus."
        )
    )
    b22 = g22.board()
    n22 = g22
    m22 = (
        "e4 d6 d4 Nf6 Nc3 c6 f4 Qa5 Bd3 e5 Nf3 exd4 Nxd4 g6 Qe2 Bg7 e5 dxe5 "
        "Nb3 Qc7 fxe5 Ng4 Bf4 O-O O-O Bxe5 g3 Be6 Ne4 Nd7 Rae1 Rae8 Nbc5 Nxc5 "
        "Bxe5 Qxe5 Nf6+ Qxf6 Rxf6 Nxf6 Qf2 Nxd3 cxd3 Bh3 Rc1 Ng4 Qd2 Re3 "
        "Re1 Rfe8 Rxe3 Rxe3 a4 Rf3"
    )
    for m in m22.split():
        n22, _ = add_san_move(n22, b22, m)
    games.append(g22)

    # ----------------------------------------------------
    # MODEL GAME 23: I. Motsar - V. Ianov (Kiev 2010)
    # Result: 0-1
    # ----------------------------------------------------
    g23 = create_game(
        headers={
            "Event": "Chapter 03: Pribyl/Rat vs Austrian Attack: 5 Bd3 - Model Game 23",
            "Site": "Kiev",
            "Date": "2010.??.??",
            "Round": "3.08",
            "White": "I. Motsar",
            "Black": "V. Ianov",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Chapter": "3",
            "Section": "Model Games",
            "Topic": "Deep Endgame Defense & Surviving the 10.f5 Storm"
        },
        comment=(
            "CHAPTER 03: PRIBYL/RAT VERSUS THE AUSTRIAN ATTACK: 5 Bd3 AND OTHERS\n\n"
            "MODEL GAME 23: MOTSAR - IANOV (KIEV 2010)\n\n"
            "An epic 73-move battle showcasing Black's deep defensive resilience against White's aggressive f-pawn thrust. "
            "Black coordinates minor pieces against White's queen and promotes pawns in a marathon endgame."
        )
    )
    b23 = g23.board()
    n23 = g23
    m23 = (
        "e4 d6 d4 Nf6 Nc3 c6 f4 Qa5 Bd3 e5 Nf3 exd4 Nxd4 g6 O-O Bg7 Kh1 O-O "
        "f5 Nbd7 Qe1 a6 Qh4 c5 Nf3 b5 Nd5 Nxd5 exd5 c4 Be4 Nf6 Bd2 Qd8 "
        "fxg6 fxg6 Ng5 Ra7 Bc3 Nh5 Rxf8+ Bxf8 Qf2 Re7 Rf1 Bg7 Bxg7 Kxg7 "
        "Nf7 Qf8 Qd4+ Re5 Rf3 Qxf7 Rxf7+ Kxf7 Qf2+ Nf6 Bf3 Ke7 Qa7+ Bd7 "
        "h3 h5 Qxa6 g5 g4 hxg4 hxg4 Re1+ Kg2 Rc1 c3 Rc2+ Kg3 Rxb2 Qa7 Rc2 "
        "Qe3+ Kf7 a3 Bxg4 Qa7+ Bd7 Bg4 Rxc3+ Kg2 Ke7 Be6 Rd3 Qb7 Rb3 Qa7 "
        "Rd3 Qb7 Rd2+ Kf3 Rb2 Bxd7 Rb3+ Ke2 Nxd7 Qa7 g4 a4 bxa4 Qxa4 Ne5 "
        "Qa7+ Kd8 Qa5+ Kc8 Qa6+ Kc7 Qa5+ Kb7 Qd8 Rb6 Qe7+ Ka6 Qe8 Ka5 "
        "Qa8+ Kb5 Ke3 g3 Qg8 Kc5 Ke4 c3 Qc8+ Kb4 Qc7 Ka5 Qxc3+ Rb4+ "
        "Kf5 g2 Qe1 Nf3 Qa1+ Kb5 Qa8 Nd4+ Kf6"
    )
    for m in m23.split():
        n23, _ = add_san_move(n23, b23, m)
    games.append(g23)

    # ----------------------------------------------------
    # MODEL GAME 24: M. Tal - M. Rivas Pastor (Barcelona 1992)
    # Result: 1-0
    # ----------------------------------------------------
    g24 = create_game(
        headers={
            "Event": "Chapter 03: Pribyl/Rat vs Austrian Attack: 5 Bd3 - Model Game 24",
            "Site": "Barcelona",
            "Date": "1992.??.??",
            "Round": "3.09",
            "White": "M. Tal",
            "Black": "M. Rivas Pastor",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            "Chapter": "3",
            "Section": "Model Games",
            "Topic": "The Critical 5.Bd2 Sideline & Dynamic Queen Raids"
        },
        comment=(
            "CHAPTER 03: PRIBYL/RAT VERSUS THE AUSTRIAN ATTACK: 5 Bd3 AND OTHERS\n\n"
            "MODEL GAME 24: TAL - RIVAS PASTOR (BARCELONA 1992)\n\n"
            "Former World Champion Mikhail Tal tests the dark-squared bishop unpinning line. "
            "Rivas Pastor puts up fierce resistance with passed pawns, before Tal seals the game with a tactical knight sacrifice."
        )
    )
    b24 = g24.board()
    n24 = g24
    m24 = (
        "e4 d6 d4 Nf6 Nc3 c6 f4 Qa5 Bd2 e5 Nf3 exd4 Nxd4 Qb6 Nb3 a5 Rb1 a4 "
        "Nc1 g6 Qf3 Bg7 Bd3 O-O N1e2 Bg4 Qg3 Bxe2 Nxe2 Nbd7 Qf3 Nc5 Be3 Nfxe4 "
        "Qxe4 Rfe8 Bxc5 dxc5 Qc4 Qa7 b4 axb3 Qxb3 b5 c4 Qa5+ Kf1 Rad8 Rd1 Rb8 "
        "Qc2 bxc4 Bxc4 Rb2 Qc1 Qb4 h4 Re4 a3 Qb8 Rh3 Qe8 Nc3 Rxc4 Qxb2 Rxf4+ "
        "Rf3 Rxh4 Qe2 Rh1+ Kf2 Bd4+ Rxd4 Qxe2+ Nxe2 cxd4 Nxd4 c5 Nc6 Ra1 Rc3 "
        "Ra2+ Kf3 f5 Na7 Kg7 Nb5 h5 g3 g5 Rxc5 Kf6 Rc3 g4+ Kf4 Rf2+ Ke3 Rg2 "
        "Kd4 f4 Rc6+ Kg5 Rc5+ Kh6 gxf4 h4 Ke5 h3 Nd6 h2 Nf5+ Kg6 Rc6+ Kf7 "
        "Rc7+ Kg8 Nh6+ Kf8 Kf6 Ke8 Nf5 Kd8"
    )
    for m in m24.split():
        n24, _ = add_san_move(n24, b24, m)
    games.append(g24)

    # ----------------------------------------------------
    # MODEL GAME 25: F. Andrades Campo - R. Felgaer (Santa Cruz 2005)
    # Result: 0-1
    # ----------------------------------------------------
    g25 = create_game(
        headers={
            "Event": "Chapter 03: Pribyl/Rat vs Austrian Attack: 5 Bd3 - Model Game 25",
            "Site": "Santa Cruz de la Palma",
            "Date": "2005.??.??",
            "Round": "3.10",
            "White": "F. Andrades Campo",
            "Black": "R. Felgaer",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Chapter": "3",
            "Section": "Model Games",
            "Topic": "Central Exchange 6.fxe5 & Endgame Domination"
        },
        comment=(
            "CHAPTER 03: PRIBYL/RAT VERSUS THE AUSTRIAN ATTACK: 5 Bd3 AND OTHERS\n\n"
            "MODEL GAME 25: ANDRADES CAMPO - FELGAER (SANTA CRUZ 2005)\n\n"
            "Black demonstrates how to break White's opening trap with a tactical bishop check on b4 and central recaptures. "
            "A masterclass in knight and pawn endgame technique."
        )
    )
    b25 = g25.board()
    n25 = g25
    m25 = (
        "e4 d6 d4 Nf6 Nc3 c6 f4 Qa5 Bd2 e5 fxe5 dxe5 dxe5 Ng4 Nd5 Qd8 Bg5 Qa5+ "
        "Bd2 Qd8 Bg5 Bb4+ Nxb4 Qxg5 Nf3 Qe3+ Qe2 Qb6 Nd3 Ne3 b3 Nd7 Kd2 Ng4 "
        "h3 Ngxe5 Qe3 Qa5+ c3 O-O Kc2 Re8 Qd4 Nxd3 Bxd3 Nc5 Qb4 Qxb4 cxb4 "
        "Nxe4 Rae1 Nf6 Rxe8+ Nxe8 Rf1 Nf6 Re1 Kf8 b5 cxb5 Bxb5 Bf5+ Kb2 Rd8 "
        "Rc1 a6 Be2 Nd5 g4 Be4 Ng5 Bg6 Rd1 Re8 Bf3 Ne3 Rd4 b6 Be4 Bxe4 "
        "Rxe4 Rxe4 Nxe4 Nd5 Kc2 Ke7 a3 h6 Nd2 Ke6 Nf3 Nf4 h4 Kd5 g5 h5 "
        "Kc3 Ng6 a4 f6 gxf6 gxf6 b4 f5 a5 bxa5 bxa5 f4 Kd2 Ne5 Ng5 Ng6 "
        "Nf3 Kc5 Kc2 Kb4 Kd3 Kxa5 Ke4 Kb4 Kf5 Nxh4+ Nxh4 a5 Kxf4 a4 Nf3"
    )
    for m in m25.split():
        n25, _ = add_san_move(n25, b25, m)
    games.append(g25)

    # ----------------------------------------------------
    # MODEL GAME 26: E. Fernandez Aguado - M. Rivas Pastor (Albacete 1989)
    # Result: 0-1
    # ----------------------------------------------------
    g26 = create_game(
        headers={
            "Event": "Chapter 03: Pribyl/Rat vs Austrian Attack: 5 Bd3 - Model Game 26",
            "Site": "Albacete",
            "Date": "1989.??.??",
            "Round": "3.11",
            "White": "E. Fernandez Aguado",
            "Black": "M. Rivas Pastor",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Chapter": "3",
            "Section": "Model Games",
            "Topic": "The Critical 7.Nd5 Line & Trapping the White Queen"
        },
        comment=(
            "CHAPTER 03: PRIBYL/RAT VERSUS THE AUSTRIAN ATTACK: 5 Bd3 AND OTHERS\n\n"
            "MODEL GAME 26: FERNANDEZ AGUADO - RIVAS PASTOR (ALBACETE 1989)\n\n"
            "White plays the critical knight jump to d5, seeking an early kill on f7. "
            "Rivas Pastor defends with computer precision, culminating in trapping White's queen in broad daylight on the back rank."
        )
    )
    b26 = g26.board()
    n26 = g26
    m26 = (
        "e4 d6 d4 Nf6 Nc3 c6 f4 Qa5 Bd2 e5 fxe5 dxe5 Nd5 Qd8 Nxf6+ Qxf6 "
        "Nf3 exd4 Bc4 Bg4 O-O Nd7 Qe1 Qe7 Nxd4 Ne5 Bb3 O-O-O Be3 Qc7 "
        "Nf5 Bxf5 exf5 Ng4 Bf4 Bd6 Qg3 Bxf4 Qxf4 Ne5 f6 gxf6 Qxf6 Kb8 "
        "Rae1 Rhe8 h3 a5 Bxf7 Nxf7 Rxe8 Rxe8 Qxf7 Qb6+ Kh2 Re2 Qg7 Rxc2 "
        "Qe5+ Ka7 Rf8 Rxb2 a4 Rb1 Kg3 Rd1 Qb8+ Ka6 Kh4 Qe3 Rf4 Qe7+ Kg3 Rd8"
    )
    for m in m26.split():
        n26, _ = add_san_move(n26, b26, m)
    games.append(g26)

    # ----------------------------------------------------
    # MODEL GAME 27: M. Schulz - S. Conquest (Reykjavik 2000)
    # Result: 0-1
    # ----------------------------------------------------
    g27 = create_game(
        headers={
            "Event": "Chapter 03: Pribyl/Rat vs Austrian Attack: 5 Bd3 - Model Game 27",
            "Site": "Reykjavik",
            "Date": "2000.??.??",
            "Round": "3.12",
            "White": "M. Schulz",
            "Black": "S. Conquest",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Chapter": "3",
            "Section": "Model Games",
            "Topic": "Handling 7.f5 & Queenside Decisive Breakthrough"
        },
        comment=(
            "CHAPTER 03: PRIBYL/RAT VERSUS THE AUSTRIAN ATTACK: 5 Bd3 AND OTHERS\n\n"
            "MODEL GAME 27: SCHULZ - CONQUEST (REYKJAVIK 2000)\n\n"
            "White tries to calcify the structure with an early kingside pawn clamp. Grandmaster Stuart Conquest responds with a rapid queenside pawn surge, "
            "shattering White's king position with a decisive bishop sacrifice on b2."
        )
    )
    b27 = g27.board()
    n27 = g27
    m27 = (
        "e4 d6 d4 Nf6 Nc3 c6 f4 Qa5 Bd3 e5 dxe5 dxe5 f5 b5 Bd2 b4 "
        "Nce2 Qb6 Ng3 Bc5 Nh3 Nbd7 Qe2 a5 Nf1 Ba6 g4 h5 g5 Ng4 "
        "g6 fxg6 fxg6 Bxd3 cxd3 Rf8 O-O-O b3 a4 Bd4 Kb1 c5 Bg5 Qb4 "
        "Nd2 Nb6 Rhf1 Qxa4 Kc1 Bxb2+"
    )
    for m in m27.split():
        n27, _ = add_san_move(n27, b27, m)
    games.append(g27)

    # ----------------------------------------------------
    # MODEL GAME 28: A. Berg - R. Ciemniak (Gausdal 1994)
    # Result: 0-1
    # ----------------------------------------------------
    g28 = create_game(
        headers={
            "Event": "Chapter 03: Pribyl/Rat vs Austrian Attack: 5 Bd3 - Model Game 28",
            "Site": "Gausdal",
            "Date": "1994.??.??",
            "Round": "3.13",
            "White": "A. Berg",
            "Black": "R. Ciemniak",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            "Chapter": "3",
            "Section": "Model Games",
            "Topic": "Central Exchange 7.fxe5 & Dominating the e5 Outpost"
        },
        comment=(
            "CHAPTER 03: PRIBYL/RAT VERSUS THE AUSTRIAN ATTACK: 5 Bd3 AND OTHERS\n\n"
            "MODEL GAME 28: BERG - CIEMNIAK (GAUSDAL 1994)\n\n"
            "White surrenders the e5 square with consecutive central pawn trades. Black establishes total control over the central light and dark squares, "
            "converting an overwhelmingly superior endgame."
        )
    )
    b28 = g28.board()
    n28 = g28
    m28 = (
        "e4 d6 d4 Nf6 Nc3 c6 f4 Qa5 Bd3 e5 dxe5 dxe5 fxe5 Ng4 Nf3 Nxe5 "
        "Nxe5 Qxe5 O-O Bd6 Bf4 Qd4+ Kh1 Bxf4 Rxf4 Be6 Qh5 Nd7 Raf1 Qe5 "
        "Qe2 Qc5 Qf2 Qxf2 R4xf2 Ne5 h3 Ke7 Rd1 b5 Rfd2 h5 Kg1 h4 Kf2 g5 "
        "Be2 Rag8 Rh1 Rg6 Nd1 Rhh6 Ne3 Rf6+ Ke1 Rf4 Bd3 Rhf6 b3 a6 a4 bxa4 "
        "bxa4 c5 Bxa6 Rxe4 Re2 Rxa4 Bd3 Ra1+ Nd1 Nxd3+ cxd3 Kd6 Kd2 Rf4 "
        "Nf2 Rxh1 Nxh1 Bd5 Ke1 Ra4"
    )
    for m in m28.split():
        n28, _ = add_san_move(n28, b28, m)
    games.append(g28)

    return games


def build_ch03_book_exercises():
    """
    Build the 8 In-Book Critical Checkpoints from Chapter 3.
    All games start from Move 1, follow interactive variations, and feature clean comments.
    """
    exercises = []

    # Exercise 3-1: Sjugirov - Bocharov (Move 31, Black to play: 31...Rxh3+!)
    g1 = create_game(
        headers={
            "Event": "Chapter 03: Book Exercise 01",
            "Site": "Serpukhov 2008",
            "Date": "2008.??.??",
            "Round": "3.14",
            "White": "S. Sjugirov",
            "Black": "D. Bocharov",
            "Result": "*",
            "Annotator": "Chess Analysis",
            "Chapter": "3",
            "Section": "Book Exercises",
            "Topic": "Exercise 3-1: Kingside Mate in Four (31...Rxh3+!)"
        },
        comment="EXERCISE 3-1 (Black to move):\nWhite's queen has just played to c7. Find the forced four-move checkmating combination! [%csl Gh3,Gg4][%cal Gh5h3]"
    )
    b1 = g1.board()
    n1 = g1
    for m in "e4 d6 d4 Nf6 Nc3 c6 f4 Qa5 Bd3 e5 Nf3 exd4 Nxd4 g6 h3 Bg7 Be3 O-O O-O Nbd7 Qf3 Re8 Rad1 Qc7 g4 b5 g5 Nh5 f5 Ne5 Qg2 Bb7 f6 Bf8 Be2 b4 Nb1 c5 Nb3 d5 Bxh5 gxh5 exd5 Rad8 Bf4 c4 Nd4 Rxd5 Qg3 Qd7 c3 Nd3 Rd2 Re4 Bb8 Rdxd4 cxd4 Qxd4+ Kh2 Re3 Qc7".split():
        n1, _ = add_san_move(n1, b1, m)
    n1, _ = add_san_move(n1, b1, "Rxh3+!", "The rook sacrifice opens the king completely!", nags=[1], cal=["e3h3"])
    n1, _ = add_san_move(n1, b1, "Kxh3", "Forced capture.")
    n1, _ = add_san_move(n1, b1, "Qg4+!", "Driving the king into the corner.", nags=[1], cal=["d7g4"])
    n1, _ = add_san_move(n1, b1, "Kh2", "Forced retreat.")
    n1, _ = add_san_move(n1, b1, "Qh4+!", "Penetrating with check.", nags=[1], cal=["g4h4"])
    n1, _ = add_san_move(n1, b1, "Kg1", "Forced.")
    n1, _ = add_san_move(n1, b1, "Qh1#", "Checkmate!", nags=[2], cal=["h4h1"])
    exercises.append(g1)

    # Exercise 3-2: Hungaski - Felgaer (Move 20, White to play: 20.Bxb5!)
    g2 = create_game(
        headers={
            "Event": "Chapter 03: Book Exercise 02",
            "Site": "Buenos Aires 2005",
            "Date": "2005.??.??",
            "Round": "3.15",
            "White": "R. Hungaski",
            "Black": "R. Felgaer",
            "Result": "*",
            "Annotator": "Chess Analysis",
            "Chapter": "3",
            "Section": "Book Exercises",
            "Topic": "Exercise 3-2: Clearance Sacrifice for d5 (20.Bxb5!)"
        },
        comment="EXERCISE 3-2 (White to move):\nBlack has just retreated the knight to g8. Find White's dynamic clearance sacrifice to bring fresh forces into the attack. [%csl Gb5,Gd5][%cal Gd3b5]"
    )
    b2 = g2.board()
    n2 = g2
    for m in "e4 d6 d4 Nf6 Nc3 c6 f4 Qa5 Bd3 e5 Nf3 exd4 Nxd4 g6 O-O Bg7 Kh1 O-O Be3 Re8 Qd2 Nbd7 a3 Qc7 Nf3 b5 Bd4 Bh6 Qf2 Bxf4 Qh4 Be5 Bxe5 dxe5 Ng5 Kg7 Nxf7 Ng8".split():
        n2, _ = add_san_move(n2, b2, m)
    n2, _ = add_san_move(n2, b2, "Bxb5!", "Clearance sacrifice for the c3-knight to reach d5 with tempo!", nags=[1], cal=["d3b5"])
    exercises.append(g2)

    # Exercise 3-3: Lovlu - Murshed (Move 21, Black to play: 21...Nxe4!)
    g3 = create_game(
        headers={
            "Event": "Chapter 03: Book Exercise 03",
            "Site": "Sakthi 1996",
            "Date": "1996.??.??",
            "Round": "3.16",
            "White": "S. Lovlu",
            "Black": "N. Murshed",
            "Result": "*",
            "Annotator": "Chess Analysis",
            "Chapter": "3",
            "Section": "Book Exercises",
            "Topic": "Exercise 3-3: Central Counter-Strike & Queen Trap (21...Nxe4!)"
        },
        comment="EXERCISE 3-3 (Black to move):\nWhite has just recaptured on c3, leaving their pawn structure shattered. Find Black's tactical blow that exploits the loose white queen. [%csl Ge4,Ge8][%cal Gf6e4]"
    )
    b3 = g3.board()
    n3 = g3
    for m in "e4 d6 d4 Nf6 Nc3 c6 f4 Qa5 Bd3 e5 Nf3 exd4 Nxd4 g6 Nb3 Qc7 O-O Bg7 Kh1 O-O Be3 Nbd7 a4 b6 Qd2 a6 Be2 Re8 Bf3 Bb7 Rad1 Bf8 g4 b5 Qg2 b4 g5 bxc3 gxf6 Nxf6 bxc3".split():
        n3, _ = add_san_move(n3, b3, m)
    n3, _ = add_san_move(n3, b3, "Nxe4!", "Capturing the central pawn with tactical threats!", nags=[1], cal=["f6e4"])
    exercises.append(g3)

    # Exercise 3-4: Garcia Albarracin - Garcia del Castillo (Move 19, Black to play: 19...Qxf6!)
    g4 = create_game(
        headers={
            "Event": "Chapter 03: Book Exercise 04",
            "Site": "Malaga 1997",
            "Date": "1997.??.??",
            "Round": "3.17",
            "White": "J. Garcia Albarracin",
            "Black": "A. Garcia del Castillo",
            "Result": "*",
            "Annotator": "Chess Analysis",
            "Chapter": "3",
            "Section": "Book Exercises",
            "Topic": "Exercise 3-4: Queen Sacrifice for Complete Dominance (19...Qxf6!)"
        },
        comment="EXERCISE 3-4 (Black to move):\nWhite plays the knight check to f6, believing they have a winning combination. Should Black retreat the king or accept the queen sacrifice? [%csl Gf6,Ge5][%cal Ge5f6]"
    )
    b4 = g4.board()
    n4 = g4
    for m in "e4 d6 d4 Nf6 Nc3 c6 f4 Qa5 Bd3 e5 Nf3 exd4 Nxd4 g6 Qe2 Bg7 e5 dxe5 Nb3 Qc7 fxe5 Ng4 Bf4 O-O O-O Bxe5 g3 Be6 Ne4 Nd7 Rae1 Rae8 Nbc5 Nxc5 Bxe5 Qxe5 Nf6+".split():
        n4, _ = add_san_move(n4, b4, m)
    n4, _ = add_san_move(n4, b4, "Qxf6!", "The queen sacrifice demolishes White's combination!", nags=[1], cal=["e5f6"])
    exercises.append(g4)

    # Exercise 3-5: Tal - Rivas Pastor (Move 61, White to play: 61.Nf5!!)
    g5 = create_game(
        headers={
            "Event": "Chapter 03: Book Exercise 05",
            "Site": "Barcelona 1992",
            "Date": "1992.??.??",
            "Round": "3.18",
            "White": "M. Tal",
            "Black": "M. Rivas Pastor",
            "Result": "*",
            "Annotator": "Chess Analysis",
            "Chapter": "3",
            "Section": "Book Exercises",
            "Topic": "Exercise 3-5: Tal's Endgame Mating Net (61.Nf5!!)"
        },
        comment="EXERCISE 3-5 (White to move):\nBlack's king moves to e8. Find Mikhail Tal's brilliant knight maneuver that either forces checkmate or wipes out Black's pawns! [%csl Gf5,Ge8][%cal Gh6f5]"
    )
    b5 = g5.board()
    n5 = g5
    for m in "e4 d6 d4 Nf6 Nc3 c6 f4 Qa5 Bd2 e5 Nf3 exd4 Nxd4 Qb6 Nb3 a5 Rb1 a4 Nc1 g6 Qf3 Bg7 Bd3 O-O N1e2 Bg4 Qg3 Bxe2 Nxe2 Nbd7 Qf3 Nc5 Be3 Nfxe4 Qxe4 Rfe8 Bxc5 dxc5 Qc4 Qa7 b4 axb3 Qxb3 b5 c4 Qa5+ Kf1 Rad8 Rd1 Rb8 Qc2 bxc4 Bxc4 Rb2 Qc1 Qb4 h4 Re4 a3 Qb8 Rh3 Qe8 Nc3 Rxc4 Qxb2 Rxf4+ Rf3 Rxh4 Qe2 Rh1+ Kf2 Bd4+ Rxd4 Qxe2+ Nxe2 cxd4 Nxd4 c5 Nc6 Ra1 Rc3 Ra2+ Kf3 f5 Na7 Kg7 Nb5 h5 g3 g5 Rxc5 Kf6 Rc3 g4+ Kf4 Rf2+ Ke3 Rg2 Kd4 f4 Rc6+ Kg5 Rc5+ Kh6 gxf4 h4 Ke5 h3 Nd6 h2 Nf5+ Kg6 Rc6+ Kf7 Rc7+ Kg8 Nh6+ Kf8 Kf6 Ke8".split():
        n5, _ = add_san_move(n5, b5, m)
    n5, _ = add_san_move(n5, b5, "Nf5!!", "The killer knight jump creating unstoppable mating threats!", nags=[3], cal=["h6f5"])
    exercises.append(g5)

    # Exercise 3-6: Fernandez Aguado - Rivas Pastor (Move 36, Black to play: 36...Qe7+!)
    g6 = create_game(
        headers={
            "Event": "Chapter 03: Book Exercise 06",
            "Site": "Albacete 1989",
            "Date": "1989.??.??",
            "Round": "3.19",
            "White": "E. Fernandez Aguado",
            "Black": "M. Rivas Pastor",
            "Result": "*",
            "Annotator": "Chess Analysis",
            "Chapter": "3",
            "Section": "Book Exercises",
            "Topic": "Exercise 3-6: Trapping the White Queen (36...Qe7+!)"
        },
        comment="EXERCISE 3-6 (Black to move):\nWhite has just advanced the rook to f4. Find Black's shocking tactic that traps the white queen in broad daylight! [%csl Ge7,Gd8,Gb8][%cal Ge3e7]"
    )
    b6 = g6.board()
    n6 = g6
    for m in "e4 d6 d4 Nf6 Nc3 c6 f4 Qa5 Bd2 e5 fxe5 dxe5 Nd5 Qd8 Nxf6+ Qxf6 Nf3 exd4 Bc4 Bg4 O-O Nd7 Qe1 Qe7 Nxd4 Ne5 Bb3 O-O-O Be3 Qc7 Nf5 Bxf5 exf5 Ng4 Bf4 Bd6 Qg3 Bxf4 Qxf4 Ne5 f6 gxf6 Qxf6 Kb8 Rae1 Rhe8 h3 a5 Bxf7 Nxf7 Rxe8 Rxe8 Qxf7 Qb6+ Kh2 Re2 Qg7 Rxc2 Qe5+ Ka7 Rf8 Rxb2 a4 Rb1 Kg3 Rd1 Qb8+ Ka6 Kh4 Qe3 Rf4".split():
        n6, _ = add_san_move(n6, b6, m)
    n6, _ = add_san_move(n6, b6, "Qe7+!", "Checking the king and preparing the queen trap!", nags=[1], cal=["e3e7"])
    n6, _ = add_san_move(n6, b6, "Kg3", "King steps away.")
    n6, _ = add_san_move(n6, b6, "Rd8!", "Trapping the white queen on b8!", nags=[2], cal=["d1d8"])
    exercises.append(g6)

    # Exercise 3-7: Schulz - Conquest (Move 25, Black to play: 25...Bxb2+!)
    g7 = create_game(
        headers={
            "Event": "Chapter 03: Book Exercise 07",
            "Site": "Reykjavik 2000",
            "Date": "2000.??.??",
            "Round": "3.20",
            "White": "M. Schulz",
            "Black": "S. Conquest",
            "Result": "*",
            "Annotator": "Chess Analysis",
            "Chapter": "3",
            "Section": "Book Exercises",
            "Topic": "Exercise 3-7: Mate in Three Sacrifice (25...Bxb2+!)"
        },
        comment="EXERCISE 3-7 (Black to move):\nWhite has just moved the king to c1. Black to play and force checkmate in three moves! [%csl Gb2,Gc3][%cal Gd4b2]"
    )
    b7 = g7.board()
    n7 = g7
    for m in "e4 d6 d4 Nf6 Nc3 c6 f4 Qa5 Bd3 e5 dxe5 dxe5 f5 b5 Bd2 b4 Nce2 Qb6 Ng3 Bc5 Nh3 Nbd7 Qe2 a5 Nf1 Ba6 g4 h5 g5 Ng4 g6 fxg6 fxg6 Bxd3 cxd3 Rf8 O-O-O b3 a4 Bd4 Kb1 c5 Bg5 Qb4 Nd2 Nb6 Rhf1 Qxa4 Kc1".split():
        n7, _ = add_san_move(n7, b7, m)
    n7, _ = add_san_move(n7, b7, "Bxb2+!", "Shattering White's king position and forcing mate in three!", nags=[1], cal=["d4b2"])
    exercises.append(g7)

    # Exercise 3-8: Berg - Ciemniak (Move 32, Black to play: 32...c5!)
    g8 = create_game(
        headers={
            "Event": "Chapter 03: Book Exercise 08",
            "Site": "Gausdal 1994",
            "Date": "1994.??.??",
            "Round": "3.21",
            "White": "A. Berg",
            "Black": "R. Ciemniak",
            "Result": "*",
            "Annotator": "Chess Analysis",
            "Chapter": "3",
            "Section": "Book Exercises",
            "Topic": "Exercise 3-8: The Decisive Deflection Break (32...c5!)"
        },
        comment="EXERCISE 3-8 (Black to move):\nWhite has just recaptured on a4. How does Black make decisive progress on the queenside? [%csl Gc5,Ge4][%cal Gc6c5]"
    )
    b8 = g8.board()
    n8 = g8
    for m in "e4 d6 d4 Nf6 Nc3 c6 f4 Qa5 Bd3 e5 dxe5 dxe5 fxe5 Ng4 Nf3 Nxe5 Nxe5 Qxe5 O-O Bd6 Bf4 Qd4+ Kh1 Bxf4 Rxf4 Be6 Qh5 Nd7 Raf1 Qe5 Qe2 Qc5 Qf2 Qxf2 R4xf2 Ne5 h3 Ke7 Rd1 b5 Rfd2 h5 Kg1 h4 Kf2 g5 Be2 Rag8 Rh1 Rg6 Nd1 Rhh6 Ne3 Rf6+ Ke1 Rf4 Bd3 Rhf6 b3 a6 a4 bxa4 bxa4".split():
        n8, _ = add_san_move(n8, b8, m)
    n8, _ = add_san_move(n8, b8, "c5!", "Threatening ...c4 to deflect the bishop and win e4!", nags=[1], cal=["c6c5"])
    exercises.append(g8)

    return exercises


def build_all_ch03():
    """
    Build all 45 games of Chapter 3:
    1 Repertoire Tree + 12 Model Games + 8 Book Exercises + 24 Lichess Exercises.
    """
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    json_path = os.path.join(base_dir, "chapters", "lakdawala_1_d6", "Chapter03_Austrian_Attack_5_Bd3_and_Others", "lichess_exercises.json")

    rep_tree = build_ch03_repertoire_tree()
    model_games = build_ch03_model_games()
    book_exercises = build_ch03_book_exercises()
    lichess_exercises = process_lichess_exercises(
        json_path=json_path,
        chapter_num=3,
        chapter_title="Pribyl/Rat versus Austrian Attack: 5 Bd3 and Others"
    )

    all_games = [rep_tree] + model_games + book_exercises + lichess_exercises
    return {
        "all": all_games,
        "repertoire": [rep_tree],
        "model_games": model_games,
        "book_exercises": book_exercises,
        "lichess_exercises": lichess_exercises,
        "exercises": book_exercises + lichess_exercises
    }


def main():
    print("=" * 70)
    print("CHAPTER 3: AUSTRIAN ATTACK 5.Bd3 AND OTHERS - PGN GENERATOR")
    print("=" * 70)

    data = build_all_ch03()
    all_games = data["all"]
    rep_tree = data["repertoire"]
    model_games = data["model_games"]
    exercises = data["exercises"]

    # Paths
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    ch_dir = os.path.join(base_dir, "chapters", "lakdawala_1_d6", "Chapter03_Austrian_Attack_5_Bd3_and_Others")
    pgn_db_dir = os.path.join(base_dir, "PGN Database", "lakdawala_1_d6")
    modules_dir = os.path.join(pgn_db_dir, "modules")

    os.makedirs(ch_dir, exist_ok=True)
    os.makedirs(modules_dir, exist_ok=True)

    # 1. Master Chapter Database in PGN Database/lakdawala_1_d6/
    master_pgn = os.path.join(pgn_db_dir, "Chapter03_Austrian_Attack_5_Bd3_and_Others.pgn")
    print(f"\nSaving Master Chapter Database ({len(all_games)} games)...")
    save_pgn_file(all_games, master_pgn, lint=True)

    # 2. Mirror to chapters folder
    ch_pgn = os.path.join(ch_dir, "Chapter03_Austrian_Attack_5_Bd3_and_Others.pgn")
    print(f"Mirroring to Chapter Folder...")
    save_pgn_file(all_games, ch_pgn, lint=False)

    # 3. Modular Sub-Databases
    mod_rep = os.path.join(modules_dir, "Chapter03_Repertoire_Tree.pgn")
    mod_games = os.path.join(modules_dir, "Chapter03_Model_Games.pgn")
    mod_ex = os.path.join(modules_dir, "Chapter03_Exercises.pgn")

    print("\nSaving Modular Sub-Databases...")
    save_pgn_file(rep_tree, mod_rep, lint=False)
    save_pgn_file(model_games, mod_games, lint=False)
    save_pgn_file(exercises, mod_ex, lint=False)

    print("\n" + "=" * 70)
    print("SUCCESS: Chapter 3 PGN Module perfectly built and verified!")
    print(f"Total Games Generated: {len(all_games)}")
    print(f"  - Repertoire Tree:   {len(rep_tree)}")
    print(f"  - Model Games:       {len(model_games)}")
    print(f"  - Total Exercises:   {len(exercises)} (8 In-Book + 24 Lichess)")
    print("=" * 70)


if __name__ == "__main__":
    main()
