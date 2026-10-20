"""
Chapter 2: Mating Motifs 2 - Complete PGN Generator
Theory (2-1 to 2-15), Book Exercises (ex2-1 to ex2-12), and Lichess Exercises (24)
Includes full explanations, coach's notes, variations, and visual board arrows.
Strictly adheres to Interactive Move Integrity (zero moves in comments).
"""

import os
import sys
import chess
import chess.pgn

# Add tools to path if running directly
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pgn_utils import create_game, add_san_move, process_lichess_exercises


def build_ch02_theory():
    games = []

    # ----------------------------------------------------
    # Diag 2-1: Legal's Mate (Classic Opening Trap)
    # Starts from Move 1 (Author discusses opening moves from move 1)
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Mating motifs 2 - Legal's Mate",
            "Site": "Paris",
            "Date": "1750.??.??",
            "Round": "2.01",
            "White": "Kermur de Legal",
            "Black": "Saint-Brie",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            
            "Section": "Theory",
            "Topic": "Legal's mate"
        },
        comment=(
            ""
            "THEORY CONCEPT: LEGAL'S MATE\n\n"
            "This famous combination was first discovered by Sire de Legal and now bears his name. "
            "Perhaps it is more typically the defender who sacrifices material by moving a pinned piece. "
            "Such moves are very effective and easy to overlook—after all, who expects an opponent to give away their strongest piece!\n\n"
            "Coach's Note: A rare and magnificent example of cooperation between three minor pieces. "
            "The lesson to learn from this variation is that even a pinned piece can still move, as long as it is not protecting the king!"
        ),
        csl=["Ge5", "Gf7", "Gd5"],
        cal=["Nf3e5", "Bc4f7", "Nc3d5"]
    )
    b1 = g1.board()
    n1 = g1
    n1, _ = add_san_move(n1, b1, "e4")
    n1, _ = add_san_move(n1, b1, "e5")
    n1, _ = add_san_move(n1, b1, "Nf3")
    n1, _ = add_san_move(n1, b1, "Nc6")
    n1, _ = add_san_move(n1, b1, "Bc4")
    n1, _ = add_san_move(n1, b1, "d6")
    n1, _ = add_san_move(n1, b1, "Nc3")
    n1, _ = add_san_move(n1, b1, "Bg4?!", "Inaccurate pin before castling.", nags=[6])
    
    # Move 5: White plays h3
    # Sideline 5.Nxe5? is premature
    v1_5b = b1.copy()
    v1_5n, _ = add_san_move(n1, v1_5b, "Nxe5?", "Premature combination! Black refutes it immediately.", nags=[2])
    v1_5n, _ = add_san_move(v1_5n, v1_5b, "Nxe5!", "White loses a full piece (-+).", nags=[1])

    n1, _ = add_san_move(n1, b1, "h3", "Challenging the bishop.", cal=["h2h3"])
    
    # Sideline 5...Be6
    v1_5be = b1.copy()
    v1_5ben, _ = add_san_move(n1, v1_5be, "Be6", "Better to develop cleanly and neutralize White's light-squared bishop.")

    n1, _ = add_san_move(n1, b1, "Bh5?", "Falling directly into Legal's trap!", nags=[2])
    n1, _ = add_san_move(n1, b1, "Nxe5!!", "The legendary queen sacrifice! Dynamic unpinning.", csl=["Ge5"], cal=["Nf3e5"], nags=[3])
    
    # Sideline 6...Nxe5
    v1_b = b1.copy()
    v1_n, _ = add_san_move(n1, v1_b, "Nxe5", "Better to capture the knight, but White wins a clean pawn.")
    v1_n, _ = add_san_move(v1_n, v1_b, "Qxh5", cal=["Qd1h5"])
    v1_n, _ = add_san_move(v1_n, v1_b, "Nxc4")
    v1_n, _ = add_san_move(v1_n, v1_b, "Qb5+", "Forking king and knight!", cal=["Qh5b5"])
    v1_n, _ = add_san_move(v1_n, v1_b, "c6")
    v1_n, _ = add_san_move(v1_n, v1_b, "Qxc4", "White remains a healthy pawn up with an active position (+-).")
    
    # Main line 6...Bxd1
    n1, _ = add_san_move(n1, b1, "Bxd1?", "Greedily grabbing the queen allows a brilliant forced mate!", nags=[2])
    n1, _ = add_san_move(n1, b1, "Bxf7+", "Check! Forcing the black king forward.", csl=["Rf7"], cal=["Bc4f7"], nags=[1])
    n1, _ = add_san_move(n1, b1, "Ke7")
    n1, _ = add_san_move(n1, b1, "Nd5#", "Checkmate! The three minor pieces weave a perfect net.", csl=["Re7"], cal=["Nc3d5", "Ne5d7"])
    games.append(g1)

    # ----------------------------------------------------
    # Diag 2-2: Berliner - Rott (Modern Dynamic Unpinning)
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Mating motifs 2 - Dynamic Unpinning",
            "Site": "Canadian Open, Montreal",
            "Date": "1956.??.??",
            "Round": "2.02",
            "White": "H. Berliner",
            "Black": "Rott",
            "Result": "1-0",
            "FEN": "r2qkb1r/ppp1pppp/1n6/3Pn3/4P1b1/2N2N2/PP3PPP/R1BQKB1R w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            
            "Section": "Theory",
            "Topic": "Legal's mate"
        },
        fen="r2qkb1r/ppp1pppp/1n6/3Pn3/4P1b1/2N2N2/PP3PPP/R1BQKB1R w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "DYNAMIC UNPINNING IN MODERN PRACTICE\n\n"
            "This example by Correspondence World Champion Hans Berliner illustrates another typical dynamic unpinning sacrifice.\n\n"
            "Coach's Note: A common mistake beginners make when trying to execute a pin or unpin is forgetting about intermediate moves "
            "(zwischenzugs). Always calculate forcing moves like checks, captures, and threats before committing your pieces."
        ),
        csl=["Ge5", "Gb5"],
        cal=["Nf3e5", "Bf1b5"]
    )
    b2 = g2.board()
    n2 = g2
    n2, _ = add_san_move(n2, b2, "Nxe5!", "Unpinning with tempo and attacking the g4 bishop!", cal=["Nf3e5"], nags=[1])
    n2, _ = add_san_move(n2, b2, "Bxd1")
    n2, _ = add_san_move(n2, b2, "Bb5+", "Intermediate check!", cal=["Bf1b5"], nags=[1])
    
    # Sideline 2...Nd7
    v2_nd7_b = b2.copy()
    v2_nd7_n, _ = add_san_move(n2, v2_nd7_b, "Nd7", "Defensive interposition.")
    v2_nd7_n, _ = add_san_move(v2_nd7_n, v2_nd7_b, "Bxd7+", cal=["Bb5d7"])
    v2_nd7_n, _ = add_san_move(v2_nd7_n, v2_nd7_b, "Qxd7")
    v2_nd7_n, _ = add_san_move(v2_nd7_n, v2_nd7_b, "Nxd7", "White wins decisive material (+-).")

    n2, _ = add_san_move(n2, b2, "c6")
    n2, _ = add_san_move(n2, b2, "dxc6", "Threatening discovered check and promotion! Black is helpless.", cal=["d5c6"], nags=[1])
    
    # Sideline 3...a6
    v2_b = b2.copy()
    v2_n, _ = add_san_move(n2, v2_b, "a6", "Alternative defense attempting to kick the bishop.")
    v2_n, _ = add_san_move(v2_n, v2_b, "c7+", "Discovered check and queen attack!", cal=["c6c7"])
    v2_n, _ = add_san_move(v2_n, v2_b, "axb5")
    v2_n, _ = add_san_move(v2_n, v2_b, "cxd8=Q+")
    v2_n, _ = add_san_move(v2_n, v2_b, "Kxd8")
    v2_n, _ = add_san_move(v2_n, v2_b, "Nxd1", "White emerges with a decisive material advantage (+-).")
    
    # Main line 3...Qc7
    n2, _ = add_san_move(n2, b2, "Qc7")
    n2, _ = add_san_move(n2, b2, "cxb7+", "Discovered check from the b5 bishop!", cal=["c6b7", "Bb5e8"], nags=[1])
    
    # Sideline 4...Nd7
    v2_nd7b_b = b2.copy()
    v2_nd7b_n, _ = add_san_move(n2, v2_nd7b_b, "Nd7", "Desperate block.")
    v2_nd7b_n, _ = add_san_move(v2_nd7b_n, v2_nd7b_b, "bxa8=Q+", "White promotes with decisive advantage (+-).")

    n2, _ = add_san_move(n2, b2, "Kd8")
    n2, _ = add_san_move(n2, b2, "Nxf7#", "Checkmate! Legal's mating geometry triumphantly realized.", csl=["Re8", "Gb5"], cal=["Ne5f7"])
    games.append(g2)

    # ----------------------------------------------------
    # Diag 2-3: Baburin - Adianto (Damiano's Mate Preparation)
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Mating motifs 2 - Damiano's Mate (Preparation)",
            "Site": "Liechtenstein",
            "Date": "1993.??.??",
            "Round": "2.03",
            "White": "A. Baburin",
            "Black": "U. Adianto",
            "Result": "0-1",
            "FEN": "q1r1k2r/1b3pp1/p3pn2/P1b5/1pN1P2p/3B1P2/1P2Q1PP/R1B2R1K b - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            
            "Section": "Theory",
            "Topic": "Damiano's mate"
        },
        fen="q1r1k2r/1b3pp1/p3pn2/P1b5/1pN1P2p/3B1P2/1P2Q1PP/R1B2R1K b - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "THEORY CONCEPT: DAMIANO'S MATE\n\n"
            "Damiano's mate is one of the oldest patterns in chess literature, published by Pedro Damiano in 1512. "
            "It features heavy piece sacrifices along the h-file (or a-file) followed by queen infiltration supported by a pawn.\n\n"
            "In this position, Black aims to forcibly pry open the h-file against White's castled king."
        ),
        csl=["Gh5", "Gg3"],
        cal=["Nf6h5", "Nh5g3"]
    )
    b3 = g3.board()
    n3 = g3
    n3, _ = add_san_move(n3, b3, "Nh5!", "Black prepares to force open the h-file with a knight check on g3.", cal=["Nf6h5"], nags=[1])
    n3, _ = add_san_move(n3, b3, "Be3")
    games.append(g3)

    # ----------------------------------------------------
    # Diag 2-4: Baburin - Adianto (Damiano's Breakthrough)
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Mating motifs 2 - Damiano's Mate (The Breakthrough)",
            "Site": "Liechtenstein",
            "Date": "1993.??.??",
            "Round": "2.04",
            "White": "A. Baburin",
            "Black": "U. Adianto",
            "Result": "0-1",
            "FEN": "q1r1k2r/1b3pp1/p3p3/P1b4n/1pN1P2p/3BBP2/1P2Q1PP/R4R1K b - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            
            "Section": "Theory",
            "Topic": "Damiano's mate"
        },
        fen="q1r1k2r/1b3pp1/p3p3/P1b4n/1pN1P2p/3BBP2/1P2Q1PP/R4R1K b - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "DAMIANO'S MATE: OPENING THE CORRIDOR\n\n"
            "Adianto detonates the kingside defense with a knight sacrifice that completely opens the h-file."
        ),
        csl=["Gg3", "Gh1"],
        cal=["Nh5g3", "Rh8h1"]
    )
    b4 = g4.board()
    n4 = g4
    n4, _ = add_san_move(n4, b4, "Ng3+!", "Knight sacrifice shattering the pawn wall!", cal=["Nh5g3"], nags=[1])
    n4, _ = add_san_move(n4, b4, "hxg3")
    n4, _ = add_san_move(n4, b4, "hxg3")
    n4, _ = add_san_move(n4, b4, "Kg1")
    n4, _ = add_san_move(n4, b4, "Ke7", "Connecting rooks and preparing the double rook sacrifice along the h-file!", cal=["Ke8e7"])
    
    # Sideline 5.Rfe1
    v4_b = b4.copy()
    v4_n, _ = add_san_move(n4, v4_b, "Rfe1", "If White tries to create an escape square on f1...")
    v4_n, _ = add_san_move(v4_n, v4_b, "Rh1+!!", "The first rook sacrifice!", nags=[3])
    v4_n, _ = add_san_move(v4_n, v4_b, "Kxh1")
    v4_n, _ = add_san_move(v4_n, v4_b, "Rh8+")
    v4_n, _ = add_san_move(v4_n, v4_b, "Kg1")
    v4_n, _ = add_san_move(v4_n, v4_b, "Rh1+!!", "The second rook sacrifice!", nags=[3])
    v4_n, _ = add_san_move(v4_n, v4_b, "Kxh1")
    v4_n, _ = add_san_move(v4_n, v4_b, "Qh8+")
    v4_n, _ = add_san_move(v4_n, v4_b, "Kg1")
    v4_n, _ = add_san_move(v4_n, v4_b, "Qh2+")
    v4_n, _ = add_san_move(v4_n, v4_b, "Kf1")
    v4_n, _ = add_san_move(v4_n, v4_b, "Qh1+")
    v4_n, _ = add_san_move(v4_n, v4_b, "Bg1")
    v4_n, _ = add_san_move(v4_n, v4_b, "Qxg1#", "Checkmate!")

    n4, _ = add_san_move(n4, b4, "Qe1")
    games.append(g4)

    # ----------------------------------------------------
    # Diag 2-5: Baburin - Adianto (The Double Rook Sacrifice)
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Mating motifs 2 - Damiano's Mate (Double Rook Sacrifice)",
            "Site": "Liechtenstein",
            "Date": "1993.??.??",
            "Round": "2.05",
            "White": "A. Baburin",
            "Black": "U. Adianto",
            "Result": "0-1",
            "FEN": "q1r4r/1b2kpp1/p3p3/P1b5/1pN1P3/3BBPp1/1P4P1/R3QRK1 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            
            "Section": "Theory",
            "Topic": "Damiano's mate"
        },
        fen="q1r4r/1b2kpp1/p3p3/P1b5/1pN1P3/3BBPp1/1P4P1/R3QRK1 b - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "THE DOUBLE ROOK SACRIFICE (DAMIANO FINISH)\n\n"
            "Black delivers the fatal rook sacrifice on h1, dragging the white king into the corridor of death."
        ),
        csl=["Gh1", "Gh2"],
        cal=["Rh8h1", "Qa8h8"]
    )
    b5 = g5.board()
    n5 = g5
    n5, _ = add_san_move(n5, b5, "Rh1+!!", "White resigned! The classic Damiano sequence is unstoppable.", csl=["Rh1"], cal=["Rh8h1"], nags=[3])
    
    # Sibling variation branching off 5...Rh1+!! (Resignation refutation)
    v5_b = b5.copy()
    v5_n, _ = add_san_move(n5, v5_b, "Kxh1", "The refutation sequence follows:")
    v5_n, _ = add_san_move(v5_n, v5_b, "Rh8+", cal=["Rc8h8"])
    v5_n, _ = add_san_move(v5_n, v5_b, "Kg1")
    v5_n, _ = add_san_move(v5_n, v5_b, "Rh1+!!", "The second rook sacrifice!", cal=["Rh8h1"], nags=[3])
    v5_n, _ = add_san_move(v5_n, v5_b, "Kxh1")
    v5_n, _ = add_san_move(v5_n, v5_b, "Qh8+", cal=["Qa8h8"])
    v5_n, _ = add_san_move(v5_n, v5_b, "Kg1")
    v5_n, _ = add_san_move(v5_n, v5_b, "Qh2#", "Checkmate! Damiano's mate fulfilled.", csl=["Rh2", "Gg3"], cal=["Qh8h2"])
    games.append(g5)

    # ----------------------------------------------------
    # Diag 2-6: Model - Goldberg (Leningrad 1932)
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Mating motifs 2 - Damiano's Mate in Action",
            "Site": "Leningrad",
            "Date": "1932.??.??",
            "Round": "2.06",
            "White": "A. Model",
            "Black": "G. Goldberg",
            "Result": "0-1",
            "FEN": "2r2k1r/pB3pp1/4p3/Q1p1P3/3P2p1/2P1q3/PP3RP1/R5K1 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            
            "Section": "Theory",
            "Topic": "Damiano's mate"
        },
        fen="2r2k1r/pB3pp1/4p3/Q1p1P3/3P2p1/2P1q3/PP3RP1/R5K1 b - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "CLASSIC DAMIANO COMBINATION\n\n"
            "Black paves the way with a crucial pawn wedge before executing the rook deflection."
        ),
        csl=["Gg3", "Gh1", "Gh2"],
        cal=["g4g3", "Rh8h1", "Qe3h6"]
    )
    b6 = g6.board()
    n6 = g6
    n6, _ = add_san_move(n6, b6, "g3!", "Pawn thrust threatening mate on h2 or f2!", cal=["g4g3"], nags=[1])
    n6, _ = add_san_move(n6, b6, "Raf1")
    
    # Sideline 2...Qh6?
    v6_b = b6.copy()
    v6_n, _ = add_san_move(n6, v6_b, "Qh6?", "Black must speed up his attack! Attempting to bring the queen directly is too slow.", nags=[2])
    v6_n, _ = add_san_move(v6_n, v6_b, "Rxf7+", cal=["Rf2f7"])
    v6_n, _ = add_san_move(v6_n, v6_b, "Kg8")
    v6_n, _ = add_san_move(v6_n, v6_b, "Rf8+", cal=["Rf7f8"])
    v6_n, _ = add_san_move(v6_n, v6_b, "Rxf8")
    v6_n, _ = add_san_move(v6_n, v6_b, "Rxf8+")
    v6_n, _ = add_san_move(v6_n, v6_b, "Kxf8")
    v6_n, _ = add_san_move(v6_n, v6_b, "Qd8+")
    v6_n, _ = add_san_move(v6_n, v6_b, "Kf7")
    v6_n, _ = add_san_move(v6_n, v6_b, "Qd7+", "White secures perpetual check (=).")

    n6, _ = add_san_move(n6, b6, "Rh1+!!", "The stunning rook deflection sacrifice!", csl=["Rh1"], cal=["Rh8h1"], nags=[3])
    n6, _ = add_san_move(n6, b6, "Kxh1")
    n6, _ = add_san_move(n6, b6, "Qh6+", "The queen enters along the open h-file with check!", cal=["Qe3h6"])
    n6, _ = add_san_move(n6, b6, "Kg1")
    n6, _ = add_san_move(n6, b6, "Qh2#", "Checkmate! Damiano's mate supported by the g3 wedge pawn.", csl=["Rh2", "Gg3"], cal=["Qh6h2"])
    games.append(g6)

    # ----------------------------------------------------
    # Diag 2-7: N.N. - Greco (Rome 1620)
    # Starts from Move 1 (Author discusses opening moves from move 1)
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Mating motifs 2 - Greco's Mate",
            "Site": "Rome",
            "Date": "1620.??.??",
            "Round": "2.07",
            "White": "N.N.",
            "Black": "Gioachino Greco",
            "Result": "0-1",
            "Annotator": "Chess Analysis",
            
            "Section": "Theory",
            "Topic": "Greco's mate"
        },
        comment=(
            "THEORY CONCEPT: GRECO'S MATE\n\n"
            "Recorded by Gioachino Greco in 1620. A classic combination showcasing the coordinated power "
            "of the active bishop, kingside knight, and attacking queen."
        ),
        csl=["Gf2", "Gg1", "Gh1"],
        cal=["Qh4f2", "Qg1f2", "Bc5f2"]
    )
    b7 = g7.board()
    n7 = g7
    n7, _ = add_san_move(n7, b7, "e4")
    n7, _ = add_san_move(n7, b7, "e5")
    n7, _ = add_san_move(n7, b7, "Nf3")
    n7, _ = add_san_move(n7, b7, "Nc6")
    n7, _ = add_san_move(n7, b7, "Bc4")
    n7, _ = add_san_move(n7, b7, "Bc5")
    n7, _ = add_san_move(n7, b7, "O-O")
    n7, _ = add_san_move(n7, b7, "Nf6")
    
    # Sideline 5.d3
    v7_5d3_b = b7.copy()
    v7_5d3_n, _ = add_san_move(n7, v7_5d3_b, "d3", "Safer is to solidify the center with the d-pawn.")

    n7, _ = add_san_move(n7, b7, "Re1")
    n7, _ = add_san_move(n7, b7, "O-O")
    n7, _ = add_san_move(n7, b7, "c3")
    
    # Sideline 6...Nxe4!
    v7_6n_b = b7.copy()
    v7_6n_node, _ = add_san_move(n7, v7_6n_b, "Nxe4!", "A stronger central break.", nags=[1])
    v7_6n_node, _ = add_san_move(v7_6n_node, v7_6n_b, "Rxe4")
    v7_6n_node, _ = add_san_move(v7_6n_node, v7_6n_b, "d5", "Forking bishop and rook!")

    n7, _ = add_san_move(n7, b7, "Qe7")
    
    # Sideline 7.h3!?
    v7_7h3_b = b7.copy()
    v7_7h3_n, _ = add_san_move(n7, v7_7h3_b, "h3!?", "Alternative test of Black's intentions.")
    v7_7h3_n, _ = add_san_move(v7_7h3_n, v7_7h3_b, "Bxf2+")
    v7_7h3_n, _ = add_san_move(v7_7h3_n, v7_7h3_b, "Kxf2")
    v7_7h3_n, _ = add_san_move(v7_7h3_n, v7_7h3_b, "Qc5+")
    v7_7h3_n, _ = add_san_move(v7_7h3_n, v7_7h3_b, "d4")
    v7_7h3_n, _ = add_san_move(v7_7h3_n, v7_7h3_b, "Qxc4")
    v7_7h3_n, _ = add_san_move(v7_7h3_n, v7_7h3_b, "Bg5", "Unclear tactical struggle.")

    n7, _ = add_san_move(n7, b7, "d4")
    n7, _ = add_san_move(n7, b7, "exd4")
    
    # Sideline 8.cxd4
    v7_8c_b = b7.copy()
    v7_8c_n, _ = add_san_move(n7, v7_8c_b, "cxd4", "Recapturing with the c-pawn is better.")
    v7_8c_n, _ = add_san_move(v7_8c_n, v7_8c_b, "Bb4")
    v7_8c_n, _ = add_san_move(v7_8c_n, v7_8c_b, "Nc3", "White keeps a slight advantage (+/-).")

    n7, _ = add_san_move(n7, b7, "e5")
    n7, _ = add_san_move(n7, b7, "Ng4")
    n7, _ = add_san_move(n7, b7, "cxd4")
    n7, _ = add_san_move(n7, b7, "Nxd4", "A lovely deflecting sacrifice!", nags=[1])
    n7, _ = add_san_move(n7, b7, "Nxd4")
    n7, _ = add_san_move(n7, b7, "Qh4", "Greco has achieved his dream attacking setup!", cal=["Qe7h4"])
    
    # Sideline 11.Be3
    v7_11_b = b7.copy()
    v7_11_n, _ = add_san_move(n7, v7_11_b, "Be3", "More resilient defense.")
    v7_11_n, _ = add_san_move(v7_11_n, v7_11_b, "Qxh2+")
    v7_11_n, _ = add_san_move(v7_11_n, v7_11_b, "Kf1")
    v7_11_n, _ = add_san_move(v7_11_n, v7_11_b, "Qh1+")
    v7_11_n, _ = add_san_move(v7_11_n, v7_11_b, "Ke2")
    v7_11_n, _ = add_san_move(v7_11_n, v7_11_b, "Qxg2", "Black maintains a winning assault.")

    n7, _ = add_san_move(n7, b7, "Nf3", "Reaching the critical attacking tabiya.")
    n7, _ = add_san_move(n7, b7, "Qxf2+!", "Queen sacrifice forcing the king into the corner!", cal=["Qh4f2"], nags=[1])
    n7, _ = add_san_move(n7, b7, "Kh1")
    n7, _ = add_san_move(n7, b7, "Qg1+!!", "The queen sacrifice deflecting the knight!", csl=["Rg1"], cal=["Qf2g1"], nags=[3])
    n7, _ = add_san_move(n7, b7, "Nxg1")
    n7, _ = add_san_move(n7, b7, "Nf2#", "Smothered checkmate! A true immortal miniature.", csl=["Rh1"], cal=["Ng4f2"])
    games.append(g7)

    # ----------------------------------------------------
    # Diag 2-8: Greco - N.N. (The Attack)
    # Starts from Move 1 (Author discusses opening moves from move 1)
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "Mating motifs 2 - Greco's Mate (The Attack)",
            "Site": "Europe",
            "Date": "1620.??.??",
            "Round": "2.08",
            "White": "Gioachino Greco",
            "Black": "N.N.",
            "Result": "1-0",
            "Annotator": "Chess Analysis",
            
            "Section": "Theory",
            "Topic": "Greco's mate"
        },
        comment=(
            "GRECO'S MATE: SACRIFICE AND LAUNCH\n\n"
            "White unleashes a thematic exchange sacrifice to rapidly mobilize pieces against the enemy king."
        ),
        csl=["Ge4", "Gg5", "Gh5"],
        cal=["Re1e4", "Nf3g5", "Qd1h5"]
    )
    b8 = g8.board()
    n8 = g8
    n8, _ = add_san_move(n8, b8, "e4")
    n8, _ = add_san_move(n8, b8, "e5")
    n8, _ = add_san_move(n8, b8, "Nf3")
    n8, _ = add_san_move(n8, b8, "Nc6")
    n8, _ = add_san_move(n8, b8, "Bc4")
    n8, _ = add_san_move(n8, b8, "Bc5")
    n8, _ = add_san_move(n8, b8, "c3")
    
    # Sideline 4...Nf6
    v8_4n_b = b8.copy()
    v8_4n_node, _ = add_san_move(n8, v8_4n_b, "Nf6", "Developing the kingside knight is better.")

    n8, _ = add_san_move(n8, b8, "d6")
    n8, _ = add_san_move(n8, b8, "d4")
    n8, _ = add_san_move(n8, b8, "exd4")
    n8, _ = add_san_move(n8, b8, "cxd4")
    n8, _ = add_san_move(n8, b8, "Bb4+")
    n8, _ = add_san_move(n8, b8, "Nc3")
    n8, _ = add_san_move(n8, b8, "Nf6")
    
    # Sideline 8.Bg5!?
    v8_8bg_b = b8.copy()
    v8_8bg_n, _ = add_san_move(n8, v8_8bg_b, "Bg5!?", "Developing the bishop with an active pin is stronger.", nags=[5])

    n8, _ = add_san_move(n8, b8, "O-O")
    n8, _ = add_san_move(n8, b8, "Bxc3")
    n8, _ = add_san_move(n8, b8, "bxc3")
    n8, _ = add_san_move(n8, b8, "Nxe4")
    n8, _ = add_san_move(n8, b8, "Re1")
    n8, _ = add_san_move(n8, b8, "d5", "Striking in the center to challenge White's pawn structure.")
    
    # Sideline 11.Qb3
    v8_11qb_b = b8.copy()
    v8_11qb_n, _ = add_san_move(n8, v8_11qb_b, "Qb3", "Alternative approach.")
    v8_11qb_n, _ = add_san_move(v8_11qb_n, v8_11qb_b, "O-O")
    v8_11qb_n, _ = add_san_move(v8_11qb_n, v8_11qb_b, "Bxd5")
    v8_11qb_n, _ = add_san_move(v8_11qb_n, v8_11qb_b, "Na5", "Equal game (=).")

    n8, _ = add_san_move(n8, b8, "Rxe4+!?", "Risky exchange sacrifice that sparks a decisive attack! Fortune favoured the brave.", cal=["Re1e4"], nags=[5])
    n8, _ = add_san_move(n8, b8, "dxe4")
    n8, _ = add_san_move(n8, b8, "Ng5!", "Attacking f7 and preparing the queen transfer to h5.", cal=["Nf3g5"], nags=[1])
    
    # Sideline 12...Ne5!
    v8_12ne_b = b8.copy()
    v8_12ne_n, _ = add_san_move(n8, v8_12ne_b, "Ne5!", "The correct move, forcing White to prove compensation.", nags=[1])

    n8, _ = add_san_move(n8, b8, "O-O?", "Castling directly into the mating attack! Centralizing the knight was correct.", nags=[2])
    n8, _ = add_san_move(n8, b8, "Qh5", "Infiltrating the kingside! Creating dual threats against f7 and h7.", cal=["Qd1h5", "Qh5h7", "Qh5f7"])
    games.append(g8)

    # ----------------------------------------------------
    # Diag 2-9: Greco - N.N. (The Finish)
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "Mating motifs 2 - Greco's Mate (The Finish)",
            "Site": "Europe",
            "Date": "1620.??.??",
            "Round": "2.09",
            "White": "Gioachino Greco",
            "Black": "N.N.",
            "Result": "1-0",
            "FEN": "r1bq1rk1/ppp2ppp/2n5/6NQ/2BPp3/2P5/P4PPP/R1B3K1 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            
            "Section": "Theory",
            "Topic": "Greco's mate"
        },
        fen="r1bq1rk1/ppp2ppp/2n5/6NQ/2BPp3/2P5/P4PPP/R1B3K1 b - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "GRECO'S MATE: INESCAPABLE MATING NET\n\n"
            "Black has no sensible defence left. The f7- and h7-squares cannot both be protected at the same time."
        ),
        csl=["Gh7", "Gf7"],
        cal=["Qh5h7", "Ng5f7", "Bc4f7"]
    )
    b9 = g9.board()
    n9 = g9
    n9, _ = add_san_move(n9, b9, "h6")
    
    # Sideline 14.Bxf7+
    v9_14b_b = b9.copy()
    v9_14b_n, _ = add_san_move(n9, v9_14b_b, "Bxf7+", "Alternative capture.")
    v9_14b_n, _ = add_san_move(v9_14b_n, v9_14b_b, "Rxf7")
    v9_14b_n, _ = add_san_move(v9_14b_n, v9_14b_b, "Nxf7", "White has a clear advantage (+/-).")

    n9, _ = add_san_move(n9, b9, "Nxf7", cal=["Ng5f7"])
    
    # Sideline 14...Rxf7
    v9_14r_b = b9.copy()
    v9_14r_n, _ = add_san_move(n9, v9_14r_b, "Rxf7", "Defensive sacrifice.")
    v9_14r_n, _ = add_san_move(v9_14r_n, v9_14r_b, "Bxf7+")
    
    # Sub-variation 15...Kh8
    v9_15kh_b = v9_14r_b.copy()
    v9_15kh_n, _ = add_san_move(v9_14r_n, v9_15kh_b, "Kh8")
    v9_15kh_n, _ = add_san_move(v9_15kh_n, v9_15kh_b, "Bxh6", "White wins decisively (+-).")
    
    v9_14r_n, _ = add_san_move(v9_14r_n, v9_14r_b, "Kf8")
    v9_14r_n, _ = add_san_move(v9_14r_n, v9_14r_b, "Ba3+")
    v9_14r_n, _ = add_san_move(v9_14r_n, v9_14r_b, "Ne7")
    v9_14r_n, _ = add_san_move(v9_14r_n, v9_14r_b, "Bb3")
    v9_14r_n, _ = add_san_move(v9_14r_n, v9_14r_b, "Qe8")
    v9_14r_n, _ = add_san_move(v9_14r_n, v9_14r_b, "Qd5", "The threat of checkmate on g8 decides (+-).")

    n9, _ = add_san_move(n9, b9, "Qf6")
    n9, _ = add_san_move(n9, b9, "Nxh6+", "Discovered check!", cal=["Nf7h6"])
    n9, _ = add_san_move(n9, b9, "Kh8")
    n9, _ = add_san_move(n9, b9, "Nf7+", cal=["Nh6f7"])
    n9, _ = add_san_move(n9, b9, "Kg8")
    n9, _ = add_san_move(n9, b9, "Qh8#", "Checkmate! Greco's motif perfectly realized.", csl=["Rg8"], cal=["Qh5h8"])
    games.append(g9)

    # ----------------------------------------------------
    # Diag 2-10: Lolli's Mate (Queen's Gambit Variation)
    # ----------------------------------------------------
    g10 = create_game(
        headers={
            "Event": "Mating motifs 2 - Lolli's Mate",
            "Site": "Analysis",
            "Date": "1763.??.??",
            "Round": "2.10",
            "White": "Giambattista Lolli",
            "Black": "Theoretical Variation",
            "Result": "1-0",
            "FEN": "r1b2r1k/pp3p1p/4pPp1/3q4/3N1Q2/8/P4PPP/2R3KR w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            
            "Section": "Theory",
            "Topic": "Lolli's mate"
        },
        fen="r1b2r1k/pp3p1p/4pPp1/3q4/3N1Q2/8/P4PPP/2R3KR w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "THEORY CONCEPT: LOLLI'S MATE\n\n"
            "First studied by Giambattista Lolli in 1763. It features an advanced sixth-rank wedge pawn wedged into "
            "the enemy castled shelter, serving as an anchor for the queen or rook to deliver checkmate."
        ),
        csl=["Gf6", "Gh6", "Gg7"],
        cal=["Qf4h6", "Nf3g5", "Qh6g7"]
    )
    b10 = g10.board()
    n10 = g10
    n10, _ = add_san_move(n10, b10, "Qh6", "Invading the weakened dark squares around the black king!", cal=["Qf4h6"], nags=[1])
    n10, _ = add_san_move(n10, b10, "Rg8")
    
    # Sideline 2.Rc3
    v10_2r_b = b10.copy()
    v10_2r_n, _ = add_san_move(n10, v10_2r_b, "Rc3", "Premature rook lift.")
    v10_2r_n, _ = add_san_move(v10_2r_n, v10_2r_b, "e5!", "Black refutes White's attack with a timely central thrust.")

    n10, _ = add_san_move(n10, b10, "Nf3!", "The knight joins the assault. An immediate rook lift would be refuted by a central pawn thrust.", cal=["Nd4f3"], nags=[1])
    
    # Sideline 2...g5
    v10_2g_b = b10.copy()
    v10_2g_n, _ = add_san_move(n10, v10_2g_b, "g5", "Desperate attempt to block.")
    v10_2g_n, _ = add_san_move(v10_2g_n, v10_2g_b, "h4!", nags=[1])

    # Sub-variation 3...Rg6
    v10_3rg_b = v10_2g_b.copy()
    v10_3rg_n, _ = add_san_move(v10_2g_n, v10_3rg_b, "Rg6", "If Black attacks the queen...")
    v10_3rg_n, _ = add_san_move(v10_3rg_n, v10_3rg_b, "Qf8+")
    v10_3rg_n, _ = add_san_move(v10_3rg_n, v10_3rg_b, "Rg8")
    v10_3rg_n, _ = add_san_move(v10_3rg_n, v10_3rg_b, "Qxf7", "White wins decisively (+-).")

    v10_2g_n, _ = add_san_move(v10_2g_n, v10_2g_b, "Qf5")
    v10_2g_n, _ = add_san_move(v10_2g_n, v10_2g_b, "hxg5")
    v10_2g_n, _ = add_san_move(v10_2g_n, v10_2g_b, "e5")
    v10_2g_n, _ = add_san_move(v10_2g_n, v10_2g_b, "g6")
    v10_2g_n, _ = add_san_move(v10_2g_n, v10_2g_b, "Qxg6")
    v10_2g_n, _ = add_san_move(v10_2g_n, v10_2g_b, "Ng5")
    v10_2g_n, _ = add_san_move(v10_2g_n, v10_2g_b, "Qd3")
    v10_2g_n, _ = add_san_move(v10_2g_n, v10_2g_b, "Qxh7+!!", nags=[3])
    v10_2g_n, _ = add_san_move(v10_2g_n, v10_2g_b, "Qxh7")
    v10_2g_n, _ = add_san_move(v10_2g_n, v10_2g_b, "Nxf7#", "Checkmate!")

    n10, _ = add_san_move(n10, b10, "Qh5", "Black queen seeks to defend along the h-file.")
    n10, _ = add_san_move(n10, b10, "Ng5!!", "Spectacular sacrifice! Threatening a smothered checkmate on f7.", csl=["Rg5"], cal=["Nf3g5"], nags=[3])
    n10, _ = add_san_move(n10, b10, "Qxh6")
    n10, _ = add_san_move(n10, b10, "Nxf7#", "Checkmate! The knight delivers mate thanks to the f6 wedge pawn.", csl=["Rh8", "Gf6"], cal=["Nd4f7"])
    games.append(g10)

    # ----------------------------------------------------
    # Diag 2-11: Heintze - Gratias (Blackburne's Mate 1)
    # ----------------------------------------------------
    g11 = create_game(
        headers={
            "Event": "Mating motifs 2 - Blackburne's Mate",
            "Site": "Frankfurt/Oder",
            "Date": "1977.??.??",
            "Round": "2.11",
            "White": "M. Heintze",
            "Black": "S. Gratias",
            "Result": "1-0",
            "FEN": "6rk/1b3pnp/ppqp1BpQ/n4P2/P1p1r3/3P1R2/BPP3PP/R6K w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            
            "Section": "Theory",
            "Topic": "Blackburne's mate"
        },
        fen="6rk/1b3pnp/ppqp1BpQ/n4P2/P1p1r3/3P1R2/BPP3PP/R6K w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "THEORY CONCEPT: BLACKBURNE'S MATE\n\n"
            "Named after the great British attacking player Joseph Henry Blackburne. "
            "A knight and two bishops coordinate to execute checkmate against a castled king whose rook has moved."
        ),
        csl=["Gg7", "Gh7", "Gf6"],
        cal=["Bf6g7", "Qh6h7", "Rf3h3"]
    )
    b11 = g11.board()
    n11 = g11
    
    # Sideline 1.dxe4
    v11_1d_b = b11.copy()
    v11_1d_n, _ = add_san_move(n11, v11_1d_b, "dxe4", "Capturing the rook is also winning.")
    
    # Sideline 1.Rh3??
    v11_1rh_b = b11.copy()
    v11_1rh_n, _ = add_san_move(n11, v11_1rh_b, "Rh3??", "Blunder! Black counters with checkmate.", nags=[4])
    v11_1rh_n, _ = add_san_move(v11_1rh_n, v11_1rh_b, "Re1+!", nags=[1])
    v11_1rh_n, _ = add_san_move(v11_1rh_n, v11_1rh_b, "Rxe1")
    v11_1rh_n, _ = add_san_move(v11_1rh_n, v11_1rh_b, "Qxg2#", "Black checkmates!")

    n11, _ = add_san_move(n11, b11, "Bxg7+", "Shattering Black's king fortress!", cal=["Bf6g7"], nags=[1])
    n11, _ = add_san_move(n11, b11, "Rxg7")
    n11, _ = add_san_move(n11, b11, "f6!", "Cutting off the black queen's defense!", cal=["f5f6"], nags=[1])
    n11, _ = add_san_move(n11, b11, "Rg8")
    n11, _ = add_san_move(n11, b11, "Qxh7+!", "The decisive queen sacrifice opening the h-file! Black resigned.", csl=["Rh7"], cal=["Qh6h7"], nags=[3])
    
    # Clickable sibling variation branching off 3.Qxh7+! (Resignation refutation)
    v11_b = b11.copy()
    v11_n, _ = add_san_move(n11, v11_b, "Kxh7", "The forced mating sequence follows:")
    v11_n, _ = add_san_move(v11_n, v11_b, "Rh3+", cal=["Rf3h3"])
    v11_n, _ = add_san_move(v11_n, v11_b, "Rh4")
    v11_n, _ = add_san_move(v11_n, v11_b, "Rxh4#", "Checkmate along the open h-file!", csl=["Rh7"], cal=["Rh3h4"])
    games.append(g11)

    # ----------------------------------------------------
    # Diag 2-12: White - Scheeren (Plovdiv 1983)
    # ----------------------------------------------------
    g12 = create_game(
        headers={
            "Event": "Mating motifs 2 - Double Bishop Sacrifice",
            "Site": "Plovdiv European Team Ch",
            "Date": "1983.??.??",
            "Round": "2.12",
            "White": "White",
            "Black": "P. Scheeren",
            "Result": "1-0",
            "FEN": "2r2rk1/1b1qbp1n/p3p1p1/1p1p2Np/7Q/1P1BP3/PBP2PPP/3R1RK1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            
            "Section": "Theory",
            "Topic": "Blackburne's mate"
        },
        fen="2r2rk1/1b1qbp1n/p3p1p1/1p1p2Np/7Q/1P1BP3/PBP2PPP/3R1RK1 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "DOUBLE-BISHOP ATTACK MOTIF\n\n"
            "White uncorks a queen sacrifice based on Blackburne's mating geometry."
        ),
        csl=["Gh5", "Gh7", "Gg6"],
        cal=["Qh4h5", "Bd3h7", "Bb2g7"]
    )
    b12 = g12.board()
    n12 = g12
    n12, _ = add_san_move(n12, b12, "Qxh5!!", "Queen sacrifice! Black cannot accept the queen due to forced mating nets along the h-file and back rank.", csl=["Rh5"], cal=["Qh4h5"], nags=[3])
    
    # Sidelines off 1.Qxh5!!
    v12_g_b = b12.copy()
    v12_g_n, _ = add_san_move(n12, v12_g_b, "gxh5", "If Black captures the queen...")
    v12_g_n, _ = add_san_move(v12_g_n, v12_g_b, "Bxh7#", "Checkmate with the light-squared bishop!", csl=["Rh7"], cal=["Bd3h7"])

    v12_n_b = b12.copy()
    v12_n_n, _ = add_san_move(n12, v12_n_b, "Nxg5", "If Black captures the knight...")
    v12_n_n, _ = add_san_move(v12_n_n, v12_n_b, "Qh8#", "Checkmate on the back rank!", csl=["Rh8"], cal=["Qh5h8"])

    n12, _ = add_san_move(n12, b12, "Bxg5")
    n12, _ = add_san_move(n12, b12, "Bxg6!", "Second sacrifice opening the kingside!", cal=["Bd3g6"], nags=[1])
    n12, _ = add_san_move(n12, b12, "f6")
    n12, _ = add_san_move(n12, b12, "f4")
    n12, _ = add_san_move(n12, b12, "Qg7")
    n12, _ = add_san_move(n12, b12, "fxg5")
    n12, _ = add_san_move(n12, b12, "Nxg5")
    n12, _ = add_san_move(n12, b12, "h4")
    
    # Sideline 5...Nh7
    v12_5n_b = b12.copy()
    v12_5n_n, _ = add_san_move(n12, v12_5n_b, "Nh7", "If Black retreats the knight...")
    v12_5n_n, _ = add_san_move(v12_5n_n, v12_5n_b, "Rd4!", nags=[1])
    v12_5n_n, _ = add_san_move(v12_5n_n, v12_5n_b, "f5")
    v12_5n_n, _ = add_san_move(v12_5n_n, v12_5n_b, "Bxh7+")
    v12_5n_n, _ = add_san_move(v12_5n_n, v12_5n_b, "Qxh7")
    v12_5n_n, _ = add_san_move(v12_5n_n, v12_5n_b, "Rg4+!", nags=[1])
    v12_5n_n, _ = add_san_move(v12_5n_n, v12_5n_b, "fxg4")
    v12_5n_n, _ = add_san_move(v12_5n_n, v12_5n_b, "Qg5+", "White has a decisive advantage (+-).")

    n12, _ = add_san_move(n12, b12, "Ne4")
    n12, _ = add_san_move(n12, b12, "Bxe4")
    n12, _ = add_san_move(n12, b12, "dxe4")
    n12, _ = add_san_move(n12, b12, "Rf4!", "Threatening a decisive rook transfer to g4. Black resigned.", cal=["Rf1f4"], nags=[1])
    
    # Clickable sibling variation off 7.Rf4! (Resignation refutation)
    v12_7r_b = b12.copy()
    v12_7r_n, _ = add_san_move(n12, v12_7r_b, "Qh7", "Black's best defense...")
    v12_7r_n, _ = add_san_move(v12_7r_n, v12_7r_b, "Qxh7+")
    v12_7r_n, _ = add_san_move(v12_7r_n, v12_7r_b, "Kxh7")
    v12_7r_n, _ = add_san_move(v12_7r_n, v12_7r_b, "Rd7+", "White wins decisive material (+-).")
    games.append(g12)

    # ----------------------------------------------------
    # Diag 2-13: Olesen - Buehl (US Open 1992)
    # ----------------------------------------------------
    g13 = create_game(
        headers={
            "Event": "Mating motifs 2 - Blackburne's Mate in Action",
            "Site": "US Open",
            "Date": "1992.??.??",
            "Round": "2.13",
            "White": "M. Olesen",
            "Black": "W. Buehl",
            "Result": "1-0",
            "FEN": "3b1rk1/p1q2p1p/bp2pnp1/4NnN1/2P5/7Q/PB3PPP/1BR3K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            
            "Section": "Theory",
            "Topic": "Blackburne's mate"
        },
        fen="3b1rk1/p1q2p1p/bp2pnp1/4NnN1/2P5/7Q/PB3PPP/1BR3K1 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "BLACKBURNE'S MATE: PURE GEOMETRY\n\n"
            "White exploits the diagonal coordination between the b2-bishop and kingside knights."
        ),
        csl=["Gh7", "Gh6", "Gg4"],
        cal=["Ne5g4", "Qh3h5", "Ng4h6"]
    )
    b13 = g13.board()
    n13 = g13
    n13, _ = add_san_move(n13, b13, "Ng4!", "Threatening checkmate on h7!", cal=["Ne5g4"], nags=[1])
    
    # Sideline 1...Nxg4
    v13_1n_b = b13.copy()
    v13_1n_n, _ = add_san_move(n13, v13_1n_b, "Nxg4?", "Greedy capture loses immediately.", nags=[2])
    v13_1n_n, _ = add_san_move(v13_1n_n, v13_1n_b, "Qxh7#", "Checkmate!")

    n13, _ = add_san_move(n13, b13, "Nh5")
    n13, _ = add_san_move(n13, b13, "Qxh5!!", "Stunning queen sacrifice!", csl=["Rh5"], cal=["Qh3h5"], nags=[3])
    
    # Sideline 2...Bxg5
    v13_2b_b = b13.copy()
    v13_2b_n, _ = add_san_move(n13, v13_2b_b, "Bxg5", "Alternative defense.")
    v13_2b_n, _ = add_san_move(v13_2b_n, v13_2b_b, "Qxg5", "White has a decisive advantage (+-).")

    n13, _ = add_san_move(n13, b13, "gxh5")
    n13, _ = add_san_move(n13, b13, "Nh6+!", "Blackburne's checkmate! Black resigned.", csl=["Rh8", "Gb2"], cal=["Ng4h6"], nags=[1])
    
    # Clickable sibling variation off 3.Nh6+! (Resignation refutation)
    v13_3n_b = b13.copy()
    v13_3n_n, _ = add_san_move(n13, v13_3n_b, "Nxh6", "If Black captures the knight...")
    v13_3n_n, _ = add_san_move(v13_3n_n, v13_3n_b, "Bxh7#", "Checkmate! The bishop delivers mate on h7.", csl=["Rh7", "Gb2"], cal=["Bb1h7"])
    games.append(g13)

    # ----------------------------------------------------
    # Diag 2-14: Pillsbury - Lee (London 1899)
    # ----------------------------------------------------
    g14 = create_game(
        headers={
            "Event": "Mating motifs 2 - Pillsbury's Mate",
            "Site": "London",
            "Date": "1899.??.??",
            "Round": "2.14",
            "White": "H. Pillsbury",
            "Black": "F. Lee",
            "Result": "1-0",
            "FEN": "r4rk1/p1pn1p1p/1p3p1B/8/3P4/4P3/PP3PqP/R2QK2R w KQ - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            
            "Section": "Theory",
            "Topic": "Pillsbury's mate"
        },
        fen="r4rk1/p1pn1p1p/1p3p1B/8/3P4/4P3/PP3PqP/R2QK2R w KQ - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "THEORY CONCEPT: PILLSBURY'S MATE\n\n"
            "Named after Harry Nelson Pillsbury. A rook delivers mate on the open g-file (or h-file), "
            "with a bishop cutting off the king's retreat along the long diagonal."
        ),
        csl=["Gf3", "Gg1", "Gh8"],
        cal=["Qd1f3", "Ra1g1", "Bh6g7"]
    )
    b14 = g14.board()
    n14 = g14
    
    # Sideline 1.Kd2
    v14_1k_b = b14.copy()
    v14_1k_n, _ = add_san_move(n14, v14_1k_b, "Kd2", "Alternative winning plan.")
    v14_1k_n, _ = add_san_move(v14_1k_n, v14_1k_b, "Qxf2+")
    v14_1k_n, _ = add_san_move(v14_1k_n, v14_1k_b, "Kc3", "White threatens decisive checks on g4 and g1 with a crushing attack.")

    n14, _ = add_san_move(n14, b14, "Qf3!!", "Brilliant deflecting queen sacrifice!", csl=["Rf3"], cal=["Qd1f3"], nags=[3])
    
    # Sideline 1...Qg6
    v14_1qg_b = b14.copy()
    v14_1qg_n, _ = add_san_move(n14, v14_1qg_b, "Qg6", "Attempting to flee.")
    v14_1qg_n, _ = add_san_move(v14_1qg_n, v14_1qg_b, "Bxf8")
    v14_1qg_n, _ = add_san_move(v14_1qg_n, v14_1qg_b, "Rxf8")
    v14_1qg_n, _ = add_san_move(v14_1qg_n, v14_1qg_b, "O-O-O", "White is a clean exchange up with complete domination (+-).")

    n14, _ = add_san_move(n14, b14, "Qxf3")
    n14, _ = add_san_move(n14, b14, "Rg1+", "The open g-file is claimed!", cal=["Rh1g1"], nags=[1])
    n14, _ = add_san_move(n14, b14, "Kh8")
    n14, _ = add_san_move(n14, b14, "Bg7+", "Driving the king into the corner.", cal=["Bh6g7"])
    n14, _ = add_san_move(n14, b14, "Kg8")
    n14, _ = add_san_move(n14, b14, "Bxf6+", "Discovered check!", cal=["Bg7f6"])
    n14, _ = add_san_move(n14, b14, "Qg4")
    n14, _ = add_san_move(n14, b14, "Rxg4#", "Pillsbury's checkmate! Textbook execution.", csl=["Rh8", "Gf6"], cal=["Rg1g4"])
    games.append(g14)

    # ----------------------------------------------------
    # Diag 2-15: Euwe - Romanovsky (Leningrad 1934)
    # ----------------------------------------------------
    g15 = create_game(
        headers={
            "Event": "Mating motifs 2 - Pillsbury Theme in Tactical Defense",
            "Site": "Leningrad",
            "Date": "1934.??.??",
            "Round": "2.15",
            "White": "M. Euwe",
            "Black": "P. Romanovsky",
            "Result": "0-1",
            "FEN": "r4rk1/2p1qpp1/p1p5/2Ppn2b/2PQ1N1p/4P3/PB3PPP/R4RK1 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            
            "Section": "Theory",
            "Topic": "Pillsbury's mate"
        },
        fen="r4rk1/2p1qpp1/p1p5/2Ppn2b/2PQ1N1p/4P3/PB3PPP/R4RK1 b - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "PILLSBURY'S MATE TACTICAL CONVERSION\n\n"
            "Sometimes mating motifs do not lead to immediate mate, but force a decisive win of material."
        ),
        csl=["Gf3", "Gg2", "Gg5"],
        cal=["Ne5f3", "Qe7g5", "Bh5f3"]
    )
    b15 = g15.board()
    n15 = g15
    n15, _ = add_san_move(n15, b15, "Nf3+!!", "Knight sacrifice ripping open the white king!", cal=["Ne5f3"], nags=[3])
    n15, _ = add_san_move(n15, b15, "gxf3")
    n15, _ = add_san_move(n15, b15, "Qg5+", cal=["Qe7g5"])
    
    # Sideline 3.Kh1
    v15_3k_b = b15.copy()
    v15_3k_n, _ = add_san_move(n15, v15_3k_b, "Kh1", "If White steps into the corner...")
    v15_3k_n, _ = add_san_move(v15_3k_n, v15_3k_b, "Bxf3#", "Checkmate on f3!")

    n15, _ = add_san_move(n15, b15, "Ng2")
    n15, _ = add_san_move(n15, b15, "h3", "Piling on the pressure! White loses a full piece.", cal=["h4h3"], nags=[1])
    n15, _ = add_san_move(n15, b15, "Qxg7+")
    n15, _ = add_san_move(n15, b15, "Qxg7")
    n15, _ = add_san_move(n15, b15, "Bxg7")
    n15, _ = add_san_move(n15, b15, "hxg2", "Black wins decisive material (-+). White resigned.", nags=[1])
    
    # Clickable sibling variation off 5...hxg2 (Resignation refutation)
    v15_6b_b = b15.copy()
    v15_6b_n, _ = add_san_move(n15, v15_6b_b, "Bxf8", "If White takes the rook...")
    v15_6b_n, _ = add_san_move(v15_6b_n, v15_6b_b, "gxf1=Q+")
    v15_6b_n, _ = add_san_move(v15_6b_n, v15_6b_b, "Kxf1")
    v15_6b_n, _ = add_san_move(v15_6b_n, v15_6b_b, "Kxf8", "Black is a clean piece ahead (-+).")
    games.append(g15)

    return games


def build_ch02_book_exercises():
    exercises_data = [
        {
            "id": 1,
            "fen": "r1b2rk1/p1p2p1p/2p1pB2/8/3P4/P7/1PP2PqP/R2QK2R w - - 0 1",
            "title": "Pillsbury's mate",
            "to_move": "White",
            "stars": "★",
            "points": "1 point",
            "prompt": "White to move. Win using Pillsbury's motif! (Difficulty: ★)",
            "moves": [
                ("Qf3!!", "Deflecting the black queen!", ["Rf3"], ["Qd1f3"]),
                ("Qxf3", "", [], []),
                ("Rg1", "Pinning and winning the queen, leading to mate! (1 point)", ["Rg1", "Gf6"], ["Rh1g1"])
            ],
            "sidelines": [
                {
                    "after_move_idx": -1,
                    "moves": [
                        ("Rf1", "Mistake.", [], ["Rh1f1"]),
                        ("Ba6", "Black equals (=+).", [], ["Bc8a6"])
                    ]
                },
                {
                    "after_move_idx": 0,
                    "moves": [
                        ("Qg6", "Stubborn try.", [], []),
                        ("Kd2", "", [], []),
                        ("Qh6+", "", [], []),
                        ("Kc3", "", [], []),
                        ("Re8", "", [], []),
                        ("Rag1+", "", [], []),
                        ("Kf8", "", [], []),
                        ("Bg7+", "", [], []),
                        ("Qxg7", "", [], []),
                        ("Rxg7", "", [], []),
                        ("Kxg7", "", [], []),
                        ("Qxc6", "Decisive advantage (+-).", [], [])
                    ]
                }
            ],
            "init_csl": ["Gf3", "Gg1"],
            "init_cal": ["Qd1f3", "Rh1g1"]
        },
        {
            "id": 2,
            "fen": "rn3r1k/ppp3pp/8/4bP1Q/2BqN3/8/PP3p1P/2R2K1R w - - 0 1",
            "title": "Greco's mate",
            "to_move": "White",
            "stars": "★",
            "points": "1 point",
            "prompt": "White to move. Find Greco's mating sequence! (Difficulty: ★)",
            "moves": [
                ("Ng5!", "Creating unstoppable mating threats along the h-file.", ["Gh7"], ["Ne4g5"]),
                ("h6", "", [], []),
                ("Qg6!", "Black resigned on account of unavoidable mate. (1 point)", ["Rg6", "Gh7"], ["Qh5g6"])
            ],
            "sidelines": [
                {
                    "after_move_idx": 1,
                    "moves": [
                        ("Nf7+?", "Not so convincing.", [], ["Ng5f7"]),
                        ("Rxf7", "", [], []),
                        ("Qxf7", "", [], []),
                        ("Nc6", "Black has counterplay (=+).", [], [])
                    ]
                },
                {
                    "after_move_idx": 2,
                    "moves": [
                        ("hxg5", "", [], []),
                        ("Qh5#", "Checkmate!", ["Rh5"], ["Qg6h5"])
                    ]
                },
                {
                    "after_move_idx": 2,
                    "moves": [
                        ("Qxc4+", "", [], []),
                        ("Rxc4", "", [], []),
                        ("hxg5", "", [], []),
                        ("h4", "Decisive advantage (+-).", [], [])
                    ]
                }
            ],
            "init_csl": ["Gg5", "Gh7"],
            "init_cal": ["Ne4g5", "Qh5h7"]
        },
        {
            "id": 3,
            "fen": "1q1r1r2/1bb2pk1/pN1pp3/4n1p1/1PPQP3/1N2BPp1/P5P1/2RR1B1K b - - 0 1",
            "title": "Damiano's mate",
            "to_move": "Black",
            "stars": "★",
            "points": "1 point",
            "prompt": "Black to move. Spot the Damiano finish! (Difficulty: ★)",
            "moves": [
                ("Rh8+", "Checking down the h-file!", [], ["Rf8h8"]),
                ("Kg1", "", [], []),
                ("Rh1+!!", "White resigned! (1 point)", ["Rh1"], ["Rh8h1"])
            ],
            "sidelines": [
                {
                    "after_move_idx": 2,
                    "moves": [
                        ("Kxh1", "", [], []),
                        ("Rh8+", "", [], ["Rd8h8"]),
                        ("Kg1", "", [], []),
                        ("Rh1+!!", "Second rook sacrifice!", ["Rh1"], ["Rh8h1"]),
                        ("Kxh1", "", [], []),
                        ("Qh8+", "", [], ["Qb8h8"]),
                        ("Kg1", "", [], []),
                        ("Qh2#", "Checkmate!", ["Rh2"], ["Qh8h2"])
                    ]
                }
            ],
            "init_csl": ["Gh8", "Gh1", "Gh2"],
            "init_cal": ["Rf8h8", "Rh8h1"]
        },
        {
            "id": 4,
            "fen": "r4r1k/5p1p/p2p1Pp1/2p3Q1/q1P1P3/7P/1P4P1/1R3R1K w - - 0 1",
            "title": "Lolli's mate",
            "to_move": "White",
            "stars": "★★",
            "points": "2 points",
            "prompt": "White to move. Prepare the unstoppable assault! (Difficulty: ★★)",
            "moves": [
                ("Rf4!", "Preparing to lift the rook to the h-file to force checkmate!", ["Gf4", "Gh4"], ["Rf1f4"]),
                ("Qc2", "Best defence.", [], []),
                ("Qh6!!", "Black resigned. (2 points)", ["Rh6", "Gh7"], ["Qg5h6"])
            ],
            "sidelines": [
                {
                    "after_move_idx": -1,
                    "moves": [
                        ("Qh6", "Premature attack.", [], ["Qg5h6"]),
                        ("Rg8", "", [], []),
                        ("Rf4", "", [], []),
                        ("g5!", "Black wards off White's threats.", [], [])
                    ]
                },
                {
                    "after_move_idx": 0,
                    "moves": [
                        ("Rg8", "Alternative defence.", [], []),
                        ("Rh4!", "Setting up a decisive mating net on the open h-file.", [], ["Rf4h4"])
                    ]
                },
                {
                    "after_move_idx": 2,
                    "moves": [
                        ("Qxb1+", "", [], []),
                        ("Kh2", "", [], []),
                        ("Rg8", "", [], []),
                        ("Qxh7+!", "Queen sacrifice!", ["Rh7"], ["Qh6h7"]),
                        ("Kxh7", "", [], []),
                        ("Rh4#", "Checkmate!", ["Rh4"], ["Rf4h4"])
                    ]
                }
            ],
            "init_csl": ["Gf4", "Gh6", "Gf6"],
            "init_cal": ["Rf1f4", "Qg5h6"]
        },
        {
            "id": 5,
            "fen": "1rb1nrk1/5p1p/p1q1p1p1/1pbp2N1/2P2P2/PP1BP3/1B4PP/1R1QK2R w K - 0 1",
            "title": "Blackburne's mate",
            "to_move": "White",
            "stars": "★",
            "points": "1 point",
            "prompt": "White to move. Strike decisively with Blackburne's motif! (Difficulty: ★)",
            "moves": [
                ("Qh5!!", "Threatening checkmate on h7.", ["Rh5", "Gh7"], ["Qd1h5"]),
                ("gxh5", "", [], []),
                ("Bxh7#", "Blackburne's checkmate! (1 point)", ["Rh8", "Gb2"], ["Bd3h7"])
            ],
            "sidelines": [
                {
                    "after_move_idx": 0,
                    "moves": [
                        ("Nf6", "Defensive try.", [], []),
                        ("Bxf6", "Decisive advantage (+-).", [], ["Bb2f6"])
                    ]
                },
                {
                    "after_move_idx": 0,
                    "moves": [
                        ("h6", "Defensive try.", [], []),
                        ("Qxh6", "Decisive advantage (+-).", [], ["Qh5h6"])
                    ]
                }
            ],
            "init_csl": ["Gh5", "Gh7"],
            "init_cal": ["Qd1h5", "Bd3h7"]
        },
        {
            "id": 6,
            "fen": "r1bq1rk1/pp1pb1p1/2n1p3/4P1P1/3P4/2P5/P4PP1/R1BQK2R w KQ - 0 1",
            "title": "Damiano's mate",
            "to_move": "White",
            "stars": "★",
            "points": "1 point",
            "prompt": "White to move. Rip open the h-file for checkmate! (Difficulty: ★)",
            "moves": [
                ("Rh8+!!", "Brilliant deflection rook sacrifice! (1 point)", ["Rh8"], ["Rh1h8"])
            ],
            "sidelines": [
                {
                    "after_move_idx": 0,
                    "moves": [
                        ("Kxh8", "", [], []),
                        ("Qh5+", "", [], ["Qd1h5"]),
                        ("Kg8", "", [], []),
                        ("g6", "Threatening checkmate on h7.", ["Gg6"], ["g5g6"]),
                        ("Re8", "", [], []),
                        ("Qh7#", "Checkmate!", ["Rh7"], ["Qh5h7"])
                    ]
                },
                {
                    "after_move_idx": 0,
                    "moves": [
                        ("Kf7", "", [], []),
                        ("Qh5+", "", [], ["Qd1h5"]),
                        ("g6", "", [], []),
                        ("Qh7+", "", [], ["Qh5h7"]),
                        ("Ke8", "", [], []),
                        ("Qxg6#", "Checkmate!", ["Re8"], ["Qh7g6"])
                    ]
                }
            ],
            "init_csl": ["Gh8", "Gh5", "Gg6"],
            "init_cal": ["Rh1h8", "Qd1h5"]
        },
        {
            "id": 7,
            "fen": "r1bqk2r/ppp1nppp/2np4/2b1p3/2B1P3/2NP1N2/PPP2PPP/R1BQK2R w KQkq - 0 1",
            "title": "Greco's mate",
            "to_move": "White",
            "stars": "★",
            "points": "1 point",
            "prompt": "White to move. Find the aggressive attacking jump! (Difficulty: ★)",
            "moves": [
                ("Ng5!", "Targeting f7 and h7! (1 point)", ["Gg5", "Gf7"], ["Nf3g5"])
            ],
            "sidelines": [
                {
                    "after_move_idx": 0,
                    "moves": [
                        ("O-O", "", [], []),
                        ("Qh5", "", [], ["Qd1h5"]),
                        ("h6", "", [], []),
                        ("Nxf7", "", [], ["Ng5f7"]),
                        ("Rxf7", "", [], []),
                        ("Bxf7+", "White wins decisive material (+-).", [], ["Bc4f7"])
                    ]
                },
                {
                    "after_move_idx": 0,
                    "moves": [
                        ("d5", "", [], []),
                        ("exd5", "", [], ["e4d5"]),
                        ("Na5", "", [], []),
                        ("Bb5+", "", [], ["Bc4b5"]),
                        ("c6", "", [], []),
                        ("dxc6", "", [], ["d5c6"]),
                        ("bxc6", "", [], []),
                        ("Qe2+", "White has a decisive advantage (+-).", [], ["Qd1e2"])
                    ]
                }
            ],
            "init_csl": ["Gg5", "Gf7"],
            "init_cal": ["Nf3g5", "Bc4f7"]
        },
        {
            "id": 8,
            "fen": "6k1/1b5p/pp1pPqp1/2p1r3/8/8/PPQ2PPP/3R1RK1 b - - 0 1",
            "title": "Pillsbury's mate",
            "to_move": "Black",
            "stars": "★★",
            "points": "2 points",
            "prompt": "Black to move. Beautiful queen sacrifice! (Difficulty: ★★)",
            "moves": [
                ("Qf3!!", "Threatening checkmate on g2.", ["Rf3", "Gg2"], ["Qf6f3"]),
                ("gxf3", "", [], []),
                ("Rg5+", "Check along the open g-file!", [], ["Re5g5"]),
                ("Kh1", "", [], []),
                ("Bxf3#", "Checkmate! Pillsbury's mate executed. (2 points)", ["Rh1", "Gb7"], ["Bb7f3"])
            ],
            "sidelines": [
                {
                    "after_move_idx": -1,
                    "moves": [
                        ("Bxg2", "Not as clean.", [], ["Bb7g2"]),
                        ("f4", "White defends (+-).", [], ["f2f4"])
                    ]
                }
            ],
            "init_csl": ["Gf3", "Gg2"],
            "init_cal": ["Qf6f3", "Re5g5"]
        },
        {
            "id": 9,
            "fen": "r1bq1rk1/ppn3bp/2p1p1p1/3pN1Nn/P2P1P1P/3B4/1PP3P1/R1BQK2R w - - 0 1",
            "title": "Blackburne's mate",
            "to_move": "White",
            "stars": "★★",
            "points": "2 points",
            "prompt": "White to move. Unstoppable mating combination! (Difficulty: ★★)",
            "moves": [
                ("Qxh5!!", "Queen sacrifice! Black resigned. (2 points)", ["Rh5", "Gh7"], ["Qd1h5"])
            ],
            "sidelines": [
                {
                    "after_move_idx": 0,
                    "moves": [
                        ("gxh5", "", [], []),
                        ("Bxh7+", "", [], ["Bd3h7"]),
                        ("Kh8", "", [], []),
                        ("Ng6#", "Blackburne's mate!", ["Rh8"], ["Ne5g6"])
                    ]
                },
                {
                    "after_move_idx": 0,
                    "moves": [
                        ("Bxe5", "", [], []),
                        ("Qxh7#", "Checkmate!", ["Rh7"], ["Qh5h7"])
                    ]
                },
                {
                    "after_move_idx": 0,
                    "moves": [
                        ("h6", "", [], []),
                        ("Qxg6", "Decisive advantage (+-).", [], ["Qh5g6"])
                    ]
                }
            ],
            "init_csl": ["Gh5", "Gh7"],
            "init_cal": ["Qd1h5", "Bd3h7"]
        },
        {
            "id": 10,
            "fen": "r2qkb1r/pp2nppp/3p4/2pNp1B1/2BnP1b1/3P1N2/PPP2PPP/R2QK2R w KQkq - 0 1",
            "title": "Legal's mate",
            "to_move": "White",
            "stars": "★★",
            "points": "2 points",
            "prompt": "White to move. Find the unpinning tactic! (Difficulty: ★★)",
            "moves": [
                ("Nxe5!", "The classic unpinning sacrifice!", ["Ge5"], ["Nf3e5"]),
                ("Bxd1?", "", [], []),
                ("Nf6+!", "Intermediate check forcing open the king!", ["Rf6"], ["Nd5f6"]),
                ("gxf6", "", [], []),
                ("Bxf7#", "Checkmate! Legal's motif triumphantly realized. (2 points)", ["Re8"], ["Bc4f7"])
            ],
            "sidelines": [
                {
                    "after_move_idx": -1,
                    "moves": [
                        ("Nxd4!", "Equally good unpinning knight move.", [], ["Nf3d4"]),
                        ("Bxd1", "", [], []),
                        ("Bb5+", "", [], ["Bc4b5"]),
                        ("Qd7", "", [], []),
                        ("Bxd7+", "", [], ["Bb5d7"]),
                        ("Kxd7", "", [], []),
                        ("Bxe7", "", [], ["Bg5e7"]),
                        ("Bxe7", "", [], []),
                        ("Kxd1", "White wins decisive material (+-).", [], ["Ke1d1"])
                    ]
                },
                {
                    "after_move_idx": 0,
                    "moves": [
                        ("dxe5", "More stubborn defense.", [], []),
                        ("Qxg4", "", [], ["Qd1g4"]),
                        ("Qd7", "White has an extra pawn in the endgame (+-).", [], [])
                    ]
                }
            ],
            "init_csl": ["Ge5", "Gf6", "Gf7"],
            "init_cal": ["Nf3e5", "Nd5f6", "Bc4f7"]
        },
        {
            "id": 11,
            "fen": "r1bq2rk/5p1p/2np1PpQ/pnp1p3/1p2P2N/2PP2P1/PP4BP/R2N1RK1 w - - 0 1",
            "title": "Lolli's mate",
            "to_move": "White",
            "stars": "★★",
            "points": "2 points",
            "prompt": "White to move. Calculate the decisive breakthrough! (Difficulty: ★★)",
            "moves": [
                ("Nf3!", "The knight races toward g5! (1 point)", ["Gf3", "Gg5"], ["Nd1f3"]),
                ("Qf8", "", [], []),
                ("Ng5!!", "Black resigned, in view of unstoppable mate. (2 points)", ["Rg5", "Gf7"], ["Nf3g5"])
            ],
            "sidelines": [
                {
                    "after_move_idx": 0,
                    "moves": [
                        ("g5", "", [], []),
                        ("Nxg5", "", [], ["Nf3g5"]),
                        ("Rxg5", "", [], []),
                        ("Qxg5", "Decisive advantage (+-).", [], ["Qh6g5"])
                    ]
                },
                {
                    "after_move_idx": 2,
                    "moves": [
                        ("Qxh6", "", [], []),
                        ("Nxf7#", "Lolli's checkmate!", ["Rh8"], ["Ng5f7"])
                    ]
                },
                {
                    "after_move_idx": 2,
                    "moves": [
                        ("Qe8", "", [], []),
                        ("Qxh7#", "Checkmate!", ["Rh7"], ["Qh6h7"])
                    ]
                }
            ],
            "init_csl": ["Gf6", "Gg5", "Gf7"],
            "init_cal": ["Nd1f3", "Nf3g5"]
        },
        {
            "id": 12,
            "fen": "r1bn1rk1/ppp1q1pp/1b1p1n2/3Pp1B1/4N2N/2P4P/PP2BPP1/R2QK2R b KQ - 0 1",
            "title": "Legal's mate",
            "to_move": "Black",
            "stars": "★★",
            "points": "2 points",
            "prompt": "Black to move. Find the unpinning combination! (Difficulty: ★★)",
            "moves": [
                ("Nxe4!!", "Unpinning knight sacrifice!", ["Ge4"], ["Nf6e4"]),
                ("Bxe7", "", [], []),
                ("Bxf2+", "Forcing the king!", [], ["Bb6f2"]),
                ("Kf1", "", [], []),
                ("Ng3#", "Checkmate! Cooperation between minor pieces. (2 points)", ["Rf1", "Gg3"], ["Ne4g3"])
            ],
            "sidelines": [
                {
                    "after_move_idx": -1,
                    "moves": [
                        ("Bxf2+?", "Premature check.", [], ["Bb6f2"]),
                        ("Nxf2", "White wins a piece (+-).", [], ["Ne4f2"])
                    ]
                }
            ],
            "init_csl": ["Ge4", "Gf2", "Gg3"],
            "init_cal": ["Nf6e4", "Bb6f2", "Ne4g3"]
        }
    ]

    games = []
    for ex in exercises_data:
        headers = {
            "Event": f"Mating motifs 2 - Book Exercise {ex['id']:02d}",
            "Site": "Training Course",
            "Date": "2026.10.11",
            "Round": f"2.{ex['id'] + 20:02d}",
            "White": f"{ex['to_move']} to move",
            "Black": f"Exercise {ex['id']:02d}",
            "Result": "*",
            "FEN": ex['fen'],
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            
            "Section": "Book Exercises",
            
            "Difficulty": ex['stars'],
            "Points": ex['points']
        }

        root_comment = (
            f"Position given as a starting diagram.\n\n"
            f"{ex['to_move']} to move and win.\n\n"
            f"Difficulty: {ex['stars']} | Pass Mark: {ex['points']}\n"
            f"Tactical Motif: {ex['title']}."
        )

        game = create_game(headers, fen=ex['fen'], comment=root_comment, csl=ex['init_csl'], cal=ex['init_cal'])
        board = game.board()
        node = game

        move_nodes = []
        for san_str, comment, csl, cal in ex['moves']:
            node, _ = add_san_move(node, board, san_str, comment=comment, csl=csl, cal=cal)
            move_nodes.append((node, board.copy()))

        for s in ex.get('sidelines', []):
            parent_idx = s['after_move_idx']
            if parent_idx == -1:
                var_node = game
                var_board = game.board()
                for v_san, v_com, v_csl, v_cal in s['moves']:
                    var_node, _ = add_san_move(var_node, var_board, v_san, comment=v_com, csl=v_csl, cal=v_cal)
            elif parent_idx < len(move_nodes):
                parent_node, parent_b = move_nodes[parent_idx]
                var_node = parent_node
                var_board = parent_b.copy()
                for v_san, v_com, v_csl, v_cal in s['moves']:
                    var_node, _ = add_san_move(var_node, var_board, v_san, comment=v_com, csl=v_csl, cal=v_cal)

        games.append(game)

    return games


def get_all_ch02_games():
    """Return all games for Chapter 2: Theory + Book Exercises + Lichess Exercises."""
    theory = build_ch02_theory()
    book_ex = build_ch02_book_exercises()
    lic_ex = process_lichess_exercises("chapters/yusupov_fundamentals_1/Chapter02_Mating_motifs_2/lichess_exercises.json", 2, "Mating Motifs 2")
    return theory, book_ex, lic_ex

if __name__ == "__main__":
    theory, book_ex, lic_ex = get_all_ch02_games()
    all_games = theory + book_ex + lic_ex
    
    # 1. Write Chapter Master in chapters/
    ch_path = "chapters/yusupov_fundamentals_1/Chapter02_Mating_motifs_2/Chapter02_Mating_motifs_2.pgn"
    with open(ch_path, "w", encoding="utf-8") as f:
        for g in all_games:
            f.write(str(g) + "\n\n")
    print(f"Wrote {len(all_games)} games to {ch_path}")

    # 2. Write Chapter Master in PGN Database/
    db_path = "PGN Database/yusupov_fundamentals_1/Chapter02_Mating_motifs_2.pgn"
    with open(db_path, "w", encoding="utf-8") as f:
        for g in all_games:
            f.write(str(g) + "\n\n")
    print(f"Wrote {len(all_games)} games to {db_path}")

    # 3. Write modular sub-PGNs
    t_path = "PGN Database/yusupov_fundamentals_1/modules/Chapter02_Theory.pgn"
    with open(t_path, "w", encoding="utf-8") as f:
        for g in theory:
            f.write(str(g) + "\n\n")
    print(f"Wrote {len(theory)} games to {t_path}")

    b_path = "PGN Database/yusupov_fundamentals_1/modules/Chapter02_Book_Exercises.pgn"
    with open(b_path, "w", encoding="utf-8") as f:
        for g in book_ex:
            f.write(str(g) + "\n\n")
    print(f"Wrote {len(book_ex)} games to {b_path}")

    l_path = "PGN Database/yusupov_fundamentals_1/modules/Chapter02_Lichess_Exercises.pgn"
    with open(l_path, "w", encoding="utf-8") as f:
        for g in lic_ex:
            f.write(str(g) + "\n\n")
    print(f"Wrote {len(lic_ex)} games to {l_path}")
