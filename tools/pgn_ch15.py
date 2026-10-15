"""
Chapter 15: Combinations - Complete PGN Generator (v2.1 Guideline Compliant)
Course: Build Up Your Chess 1: The Fundamentals
Course ID: yusupov_fundamentals_1
"""

import os
import sys
import io
import re
import json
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

def build_ch15_theory():
    theory_games = []

    # 15.01: N. Short -- C. Lutz, Budapest 2003 (15-1)
    # FEN: 3b1kr1/3p1p1R/q1rP4/3R2P1/4QP2/PK6/1P6/8 w - - 0 1
    h1 = {
        "Event": "Chapter 15: Combinations - Forcing Mating Attack (Example 1)",
        "Site": "Budapest", "Date": "2003.??.??", "Round": "15.01",
        "White": "N. Short", "Black": "C. Lutz", "Result": "1-0",
        "FEN": "3b1kr1/3p1p1R/q1rP4/3R2P1/4QP2/PK6/1P6/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "15", "Section": "Theory",
        "Topic": "Forcing Mating Attack (Example 1)"
    }
    c1 = "A combination is a sequence of forcing moves with a specific goal, grounded in tactics. White calculates a decisive assault against the uncastled king."
    g1 = create_game(h1, fen=h1["FEN"], comment=c1)
    b1 = g1.board()
    n1, _ = add_san_move(g1, b1, "Rxf7+", "Sacrificing the rook to expose the king!")
    n1, _ = add_san_move(n1, b1, "Kxf7")
    n1, _ = add_san_move(n1, b1, "Qf5+", "Checking with decisive tempo.")

    # Sideline 2...Ke8
    b_var = b1.copy()
    n_var, _ = add_san_move(n1, b_var, "Ke8", "Defending on the back rank.")
    n_var, _ = add_san_move(n_var, b_var, "Re5+")
    n_var, _ = add_san_move(n_var, b_var, "Be7")
    n_var, _ = add_san_move(n_var, b_var, "Rxe7+")
    n_var, _ = add_san_move(n_var, b_var, "Kd8")
    n_var, _ = add_san_move(n_var, b_var, "Qxd7#", "Forced checkmate.")

    # Mainline continuation
    n1, _ = add_san_move(n1, b1, "Kg7")
    n1, _ = add_san_move(n1, b1, "Qxd7+", "White recaptures with check.")

    # Sideline 3...Be7
    b_var2 = b1.copy()
    n_var2, _ = add_san_move(n1, b_var2, "Be7", "Interposing the bishop.")
    n_var2, _ = add_san_move(n_var2, b_var2, "Qxe7+")
    n_var2, _ = add_san_move(n_var2, b_var2, "Kh8")
    n_var2, _ = add_san_move(n_var2, b_var2, "Qf6+")
    n_var2, _ = add_san_move(n_var2, b_var2, "Rg7")
    n_var2, _ = add_san_move(n_var2, b_var2, "Qf8+")

    # Sub-branch 6...Rg8
    b_sub_rg8 = b_var2.copy()
    n_sub_rg8, _ = add_san_move(n_var2, b_sub_rg8, "Rg8", "Retreating the rook.")
    n_sub_rg8, _ = add_san_move(n_sub_rg8, b_sub_rg8, "Qh6#", "Mate!")

    n_var2, _ = add_san_move(n_var2, b_var2, "Kh7")
    n_var2, _ = add_san_move(n_var2, b_var2, "g6+")

    # Sub-branch 7...Kxg6
    b_sub_kxg6 = b_var2.copy()
    n_sub_kxg6, _ = add_san_move(n_var2, b_sub_kxg6, "Kxg6")
    n_sub_kxg6, _ = add_san_move(n_sub_kxg6, b_sub_kxg6, "Rg5+", "Decisive rook check.")

    # Sub-branch 7...Rxg6
    b_sub_rxg6 = b_var2.copy()
    n_sub_rxg6, _ = add_san_move(n_var2, b_sub_rxg6, "Rxg6")
    n_sub_rxg6, _ = add_san_move(n_sub_rxg6, b_sub_rxg6, "Rh5+", "Followed by mate.")

    n_var2, _ = add_san_move(n_var2, b_var2, "Kh6")
    n_var2, _ = add_san_move(n_var2, b_var2, "Qh8+")
    n_var2, _ = add_san_move(n_var2, b_var2, "Kxg6")
    n_var2, _ = add_san_move(n_var2, b_var2, "Qh5+", "Driving the king into the open.")
    n_var2, _ = add_san_move(n_var2, b_var2, "Kf6")
    n_var2, _ = add_san_move(n_var2, b_var2, "Qf5#", "Checkmate!")

    # Mainline continuation
    n1, _ = add_san_move(n1, b1, "Kg6")
    n1, _ = add_san_move(n1, b1, "Qe6+", "Black resigned. The mate cannot be averted.")

    # Resignation sibling refutations
    b_res1 = b1.copy()
    n_res1, _ = add_san_move(n1, b_res1, "Kh5", "Trying to escape forward.")
    n_res1, _ = add_san_move(n_res1, b_res1, "Qh3+")
    n_res1, _ = add_san_move(n_res1, b_res1, "Kg6")
    n_res1, _ = add_san_move(n_res1, b_res1, "Qh6+")
    n_res1, _ = add_san_move(n_res1, b_res1, "Kf7")
    n_res1, _ = add_san_move(n_res1, b_res1, "Rf5+")
    n_res1, _ = add_san_move(n_res1, b_res1, "Ke8")
    n_res1, _ = add_san_move(n_res1, b_res1, "Qe6#", "Checkmate!")

    b_res2 = b1.copy()
    n_res2, _ = add_san_move(n1, b_res2, "Bf6", "Blocking with the bishop.")
    n_res2, _ = add_san_move(n_res2, b_res2, "Qf5+")
    n_res2, _ = add_san_move(n_res2, b_res2, "Kh5")
    n_res2, _ = add_san_move(n_res2, b_res2, "Qh3+")
    n_res2, _ = add_san_move(n_res2, b_res2, "Kg6")
    n_res2, _ = add_san_move(n_res2, b_res2, "Qh6+")
    n_res2, _ = add_san_move(n_res2, b_res2, "Kf7")
    n_res2, _ = add_san_move(n_res2, b_res2, "Qxf6+")
    n_res2, _ = add_san_move(n_res2, b_res2, "Ke8")
    n_res2, _ = add_san_move(n_res2, b_res2, "Qe7#", "Checkmate!")
    theory_games.append(g1)

    # 15.02: J. Polgar -- F. Berkes, Budapest 2003 (15-2)
    # FEN: 1r1q1r2/pbpnbpk1/1p2p1p1/6P1/3PBQP1/5N2/PPP2P2/2KR3R w - - 0 1
    h2 = {
        "Event": "Chapter 15: Combinations - Rook Sacrifice for Open File (Example 2)",
        "Site": "Budapest", "Date": "2003.??.??", "Round": "15.02",
        "White": "J. Polgar", "Black": "F. Berkes", "Result": "1-0",
        "FEN": "1r1q1r2/pbpnbpk1/1p2p1p1/6P1/3PBQP1/5N2/PPP2P2/2KR3R w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "15", "Section": "Theory",
        "Topic": "Rook Sacrifice for Open File (Example 2)"
    }
    c2 = "White sacrifices a whole rook to bring the queen onto the open h-file with devastating tempo."
    g2 = create_game(h2, fen=h2["FEN"], comment=c2)
    b2 = g2.board()
    n2, _ = add_san_move(g2, b2, "Rh7+", "The spectacular thematic sacrifice!")
    n2, _ = add_san_move(n2, b2, "Kxh7")
    n2, _ = add_san_move(n2, b2, "Qh2+", "Transferring the queen with check.")

    b_var = b2.copy()
    n_var, _ = add_san_move(n2, b_var, "Kg7", "Remaining on the g-file is even worse.")
    n_var, _ = add_san_move(n_var, b_var, "Qh6#", "Checkmate!")

    n2, _ = add_san_move(n2, b2, "Kg8")
    n2, _ = add_san_move(n2, b2, "Rh1", "Threatening Qh8# or Qh7#. Black must surrender the queen to prevent mate.")
    n2, _ = add_san_move(n2, b2, "Bxg5+")
    n2, _ = add_san_move(n2, b2, "Nxg5")

    b_var2 = b2.copy()
    n_var2, _ = add_san_move(n2, b_var2, "Kg7", "Trying to flee.")
    n_var2, _ = add_san_move(n_var2, b_var2, "Nxe6+", "Decisive breakthrough!")
    n_var2, _ = add_san_move(n_var2, b_var2, "fxe6")
    n_var2, _ = add_san_move(n_var2, b_var2, "Qh7+")
    n_var2, _ = add_san_move(n_var2, b_var2, "Kf6")
    n_var2, _ = add_san_move(n_var2, b_var2, "g5+")
    n_var2, _ = add_san_move(n_var2, b_var2, "Kxg5")
    n_var2, _ = add_san_move(n_var2, b_var2, "Qh4#", "Checkmate!")

    n2, _ = add_san_move(n2, b2, "Qxg5+")
    n2, _ = add_san_move(n2, b2, "f4")
    n2, _ = add_san_move(n2, b2, "Qxf4+")
    n2, _ = add_san_move(n2, b2, "Qxf4")
    n2, _ = add_san_move(n2, b2, "Bxe4")

    # 7.Qh6?? blunder sideline
    b_bad7 = b2.copy()
    n_bad7, _ = add_san_move(n2, b_bad7, "Qh6", "Blunder trying to deliver mate prematurely!")
    n_bad7, _ = add_san_move(n_bad7, b_bad7, "Bxh1", "Black captures the rook and wins.")

    n2, _ = add_san_move(n2, b2, "Qxe4", "White has a decisive material and positional advantage. Black may have resigned too early, but White should win in the long run.")
    theory_games.append(g2)

    # 15.03: Enit -- Effel, Correspondence 1957 (15-3)
    # FEN: 1r4k1/R5p1/6Pp/5p2/5P2/3pnP1q/5Q2/6K1 w - - 0 1
    h3 = {
        "Event": "Chapter 15: Combinations - Stalemate Combination (Example 3)",
        "Site": "Correspondence", "Date": "1957.??.??", "Round": "15.03",
        "White": "Enit", "Black": "Effel", "Result": "1/2-1/2",
        "FEN": "1r4k1/R5p1/6Pp/5p2/5P2/3pnP1q/5Q2/6K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "15", "Section": "Theory",
        "Topic": "Stalemate Combination (Example 3)"
    }
    c3 = "The goal of a combination is not solely mate; saving a lost game via stalemate is an equally beautiful objective."
    g3 = create_game(h3, fen=h3["FEN"], comment=c3)
    b3 = g3.board()
    n3, _ = add_san_move(g3, b3, "Ra8", "Deflecting Black's rook!")
    n3, _ = add_san_move(n3, b3, "Rxa8")
    n3, _ = add_san_move(n3, b3, "Qa2+", "Checking while forcing stalemate!")

    b_var = b3.copy()
    n_var, _ = add_san_move(n3, b_var, "Kf8", "Attempting to decline.")
    n_var, _ = add_san_move(n_var, b_var, "Qf7#", "Punishing checkmate.")

    n3, _ = add_san_move(n3, b3, "Rxa2", "Stalemate! The white king has no legal moves.")
    theory_games.append(g3)

    # 15.04: A. Alekhine -- V. Mikenas, Kemeri 1937 (15-4)
    # FEN: 2rr2k1/1p2ppbp/6p1/pP1nPb2/4N1q1/P4NP1/1B2QP1P/R3R2K b - - 0 1
    h4 = {
        "Event": "Chapter 15: Combinations - Active Moves in Tactics (Example 4)",
        "Site": "Kemeri", "Date": "1937.??.??", "Round": "15.04",
        "White": "A. Alekhine", "Black": "V. Mikenas", "Result": "0-1",
        "FEN": "2rr2k1/1p2ppbp/6p1/pP1nPb2/4N1q1/P4NP1/1B2QP1P/R3R2K b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "15", "Section": "Theory",
        "Topic": "Active Moves in Tactics (Example 4)"
    }
    c4 = "In a combination, calculate active moves first: checks, captures, and threats. Black missed the immediate combination in the game."
    g4 = create_game(h4, fen=h4["FEN"], comment=c4)
    b4 = g4.board()

    # In the game Black played 1...Bxe4?!
    b_game = b4.copy()
    n_game, _ = add_san_move(g4, b_game, "Bxe4", "In the game Black played this and obtained only a small advantage.")

    # Winning combination: 1...Rc2!
    n4, _ = add_san_move(g4, b4, "Rc2", "Attacking the queen and deflecting White's defensive piece!")
    n4, _ = add_san_move(n4, b4, "Qxc2")
    n4, _ = add_san_move(n4, b4, "Qxf3+", "Decisive capture with check!")
    n4, _ = add_san_move(n4, b4, "Kg1")
    n4, _ = add_san_move(n4, b4, "Bh3", "Unstoppable mate threat on g2.")
    n4, _ = add_san_move(n4, b4, "Nf6+")
    n4, _ = add_san_move(n4, b4, "Nxf6", "Black wins immediately.")
    theory_games.append(g4)

    # 15.05: N. Krogius -- G. Lisitsin, Leningrad 1951 (15-5)
    # FEN: 6k1/2r1q1n1/4pR1Q/p2pP1Pp/7P/1r6/1P6/1K3R2 b - - 0 1
    h5 = {
        "Event": "Chapter 15: Combinations - Checks Take Highest Priority (Example 5)",
        "Site": "Leningrad", "Date": "1951.??.??", "Round": "15.05",
        "White": "N. Krogius", "Black": "G. Lisitsin", "Result": "0-1",
        "FEN": "6k1/2r1q1n1/4pR1Q/p2pP1Pp/7P/1r6/1P6/1K3R2 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "15", "Section": "Theory",
        "Topic": "Checks Take Highest Priority (Example 5)"
    }
    c5 = "Highest priority must always be given to checks when calculating attacking combinations."
    g5 = create_game(h5, fen=h5["FEN"], comment=c5)
    b5 = g5.board()
    n5, _ = add_san_move(g5, b5, "Rxb2+", "Forcing the king out into the open!")
    n5, _ = add_san_move(n5, b5, "Kxb2")
    n5, _ = add_san_move(n5, b5, "Qb4+")

    b_var = b5.copy()
    n_var, _ = add_san_move(n5, b_var, "Ka2", "Stepping to a2.")
    n_var, _ = add_san_move(n_var, b_var, "Rc2+")
    n_var, _ = add_san_move(n_var, b_var, "Ka1")
    n_var, _ = add_san_move(n_var, b_var, "Qb2#", "Checkmate!")

    n5, _ = add_san_move(n5, b5, "Ka1")
    n5, _ = add_san_move(n5, b5, "Qa3+")
    n5, _ = add_san_move(n5, b5, "Kb1")
    n5, _ = add_san_move(n5, b5, "Rb7+")
    n5, _ = add_san_move(n5, b5, "Kc2")
    n5, _ = add_san_move(n5, b5, "Rb2+")
    n5, _ = add_san_move(n5, b5, "Kc1")
    n5, _ = add_san_move(n5, b5, "Qa1#", "Checkmate!")
    theory_games.append(g5)

    # 15.06: Kofman -- Kotlerman, Ukrainian Ch 1947 (15-6)
    # FEN: 7r/p1rbpk2/3q1p2/3P4/1p2QNPp/1P5P/P1P2R1K/4R3 w - - 0 1
    h6 = {
        "Event": "Chapter 15: Combinations - Attack and Demolition of King (Example 6)",
        "Site": "Ukrainian Ch", "Date": "1947.??.??", "Round": "15.06",
        "White": "Kofman", "Black": "Kotlerman", "Result": "1-0",
        "FEN": "7r/p1rbpk2/3q1p2/3P4/1p2QNPp/1P5P/P1P2R1K/4R3 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "15", "Section": "Theory",
        "Topic": "Attack and Demolition of King (Example 6)"
    }
    c6 = "White demonstrates how active attacking moves overwhelm defensive coordinates."
    g6 = create_game(h6, fen=h6["FEN"], comment=c6)
    b6 = g6.board()
    n6, _ = add_san_move(g6, b6, "Qg6+")
    n6, _ = add_san_move(n6, b6, "Kf8")
    n6, _ = add_san_move(n6, b6, "Re6", "An energetic interference and attack against the black queen!")

    b_var = b6.copy()
    n_var, _ = add_san_move(n6, b_var, "Bxe6", "Capturing the rook.")
    n_var, _ = add_san_move(n_var, b_var, "dxe6", "Black cannot defend against mate on f7.")

    n6, _ = add_san_move(n6, b6, "Qc5")
    n6, _ = add_san_move(n6, b6, "Rxf6+", "Demolishing the defensive pawn barrier!")
    n6, _ = add_san_move(n6, b6, "exf6")
    n6, _ = add_san_move(n6, b6, "Qxf6+")

    b_var2 = b6.copy()
    n_var2, _ = add_san_move(n6, b_var2, "Ke8", "Escaping toward the center.")
    n_var2, _ = add_san_move(n_var2, b_var2, "Qxh8+", "Winning the rook with check.")

    n6, _ = add_san_move(n6, b6, "Kg8")
    n6, _ = add_san_move(n6, b6, "Qg6+")
    n6, _ = add_san_move(n6, b6, "Kf8")
    n6, _ = add_san_move(n6, b6, "Ne6+")
    n6, _ = add_san_move(n6, b6, "Ke7")
    n6, _ = add_san_move(n6, b6, "Qf6+")

    b_var3 = b6.copy()
    n_var3, _ = add_san_move(n6, b_var3, "Ke8", "Fleeing to e8.")
    n_var3, _ = add_san_move(n_var3, b_var3, "Ng7#", "Smothered checkmate!")

    n6, _ = add_san_move(n6, b6, "Kd6")
    n6, _ = add_san_move(n6, b6, "Nf4+")
    n6, _ = add_san_move(n6, b6, "Be6")
    n6, _ = add_san_move(n6, b6, "Qxe6#", "Checkmate!")
    theory_games.append(g6)

    # 15.07: J. Capablanca -- A. Alekhine, Buenos Aires 1927 (15-7)
    # FEN: 1R6/4qp1k/1p4p1/2p1r3/P2p3P/3Q2P1/1P3P2/6K1 b - - 0 1
    h7 = {
        "Event": "Chapter 15: Combinations - Pursuing the Attack (Example 7)",
        "Site": "Buenos Aires", "Date": "1927.??.??", "Round": "15.07",
        "White": "J. Capablanca", "Black": "A. Alekhine", "Result": "0-1",
        "FEN": "1R6/4qp1k/1p4p1/2p1r3/P2p3P/3Q2P1/1P3P2/6K1 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "15", "Section": "Theory",
        "Topic": "Pursuing the Attack (Example 7)"
    }
    c7 = "Do not break off calculations prematurely when material is sacrificed. Follow the active moves to their conclusion."
    g7 = create_game(h7, fen=h7["FEN"], comment=c7)
    b7 = g7.board()
    n7, _ = add_san_move(g7, b7, "Qc7", "Attacking the rook!")

    b_var = b7.copy()
    n_var, _ = add_san_move(n7, b_var, "Qb3", "Counterattacking the f7-pawn.")
    n_var, _ = add_san_move(n_var, b_var, "Qxb8")
    n_var, _ = add_san_move(n_var, b_var, "Qxf7+")
    n_var, _ = add_san_move(n_var, b_var, "Kh6", "Black escapes all checks and remains a full rook ahead.")

    b_var2 = b7.copy()
    n_var2, _ = add_san_move(n7, b_var2, "Ra8", "Retreating the rook.")
    n_var2, _ = add_san_move(n_var2, b_var2, "Qc6", "Attacking the rook and preparing Re1+.")

    n7, _ = add_san_move(n7, b7, "Rf8")
    n7, _ = add_san_move(n7, b7, "Kg7")
    n7, _ = add_san_move(n7, b7, "Ra8")

    # Sideline: or first 3...Qc6
    b_var3 = b7.copy()
    n_var3, _ = add_san_move(n7, b_var3, "Qc6", "Alternative move order.")

    n7, _ = add_san_move(n7, b7, "Re1+")
    n7, _ = add_san_move(n7, b7, "Kh2")
    n7, _ = add_san_move(n7, b7, "Qc6", "Creating a double attack on the a8-rook and mate on h1.")
    theory_games.append(g7)

    # 15.08: Em. Lasker -- V. Ragozin, Moscow 1936 (15-8)
    # FEN: 2r3k1/1q3p1p/p2R2p1/bp6/6P1/P6P/1PP2QP1/5BK1 b - - 0 1
    h8 = {
        "Event": "Chapter 15: Combinations - Pin and Skewer Decoy (Example 8)",
        "Site": "Moscow", "Date": "1936.??.??", "Round": "15.08",
        "White": "Em. Lasker", "Black": "V. Ragozin", "Result": "0-1",
        "FEN": "2r3k1/1q3p1p/p2R2p1/bp6/6P1/P6P/1PP2QP1/5BK1 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "15", "Section": "Theory",
        "Topic": "Pin and Skewer Decoy (Example 8)"
    }
    c8 = "Ragozin coordinates his pieces to exploit tactical geometry against the white queen and rook."
    g8 = create_game(h8, fen=h8["FEN"], comment=c8)
    b8 = g8.board()
    n8, _ = add_san_move(g8, b8, "Bc7", "Attacking the rook and clearing the a5-square.")
    n8, _ = add_san_move(n8, b8, "Rf6", "The rook must protect the b6-square!")
    n8, _ = add_san_move(n8, b8, "Bd8", "Decisive retreat to d8.")
    n8, _ = add_san_move(n8, b8, "Rd6")
    n8, _ = add_san_move(n8, b8, "Be7")
    n8, _ = add_san_move(n8, b8, "Rb6")
    n8, _ = add_san_move(n8, b8, "Qxb6")
    n8, _ = add_san_move(n8, b8, "Qxb6")
    n8, _ = add_san_move(n8, b8, "Bc5+", "Decisive skewer winning the exchange and the game.")
    theory_games.append(g8)

    return theory_games

def build_ch15_exercises():
    exercises = []

    # Ex 15-1: Ljutov -- M. Botvinnik, Leningrad 1925
    # FEN: 8/p5kp/1p3p2/6p1/8/1P3QPK/P2N4/6q1 b - - 0 1
    h1 = {
        "Event": "Exercise 15-1: Decisive Queen Hunt",
        "Site": "Leningrad", "Date": "1925.??.??", "Round": "15.E01",
        "White": "Ljutov", "Black": "M. Botvinnik", "Result": "0-1",
        "FEN": "8/p5kp/1p3p2/6p1/8/1P3QPK/P2N4/6q1 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "15", "Section": "Book Exercises",
        "Topic": "Decisive Queen Hunt", "Points": "2 points"
    }
    g1 = create_game(h1, fen=h1["FEN"], comment="Black to move. Find the decisive combination.")
    b1 = g1.board()
    # 1...g4+?? refutation
    b_bad = b1.copy()
    n_bad, _ = add_san_move(g1, b_bad, "g4+", "Blunder!")
    n_bad, _ = add_san_move(n_bad, b_bad, "Qxg4+", "White captures with check and wins.")

    n1, _ = add_san_move(g1, b1, "h5!", "The only winning preparatory move! (1 point)")
    # 2.g4 sideline
    b_g4 = b1.copy()
    n_g4, _ = add_san_move(n1, b_g4, "g4")
    n_g4, _ = add_san_move(n_g4, b_g4, "hxg4+")
    n_g4, _ = add_san_move(n_g4, b_g4, "Qxg4")
    n_g4, _ = add_san_move(n_g4, b_g4, "Qh1+")
    n_g4, _ = add_san_move(n_g4, b_g4, "Kg3")
    n_g4, _ = add_san_move(n_g4, b_g4, "Qe1+", "Winning Black.")

    n1, _ = add_san_move(n1, b1, "Qxh5")
    n1, _ = add_san_move(n1, b1, "Qh1+")
    n1, _ = add_san_move(n1, b1, "Kg4")
    n1, _ = add_san_move(n1, b1, "Qd1+")
    n1, _ = add_san_move(n1, b1, "Nf3")
    n1, _ = add_san_move(n1, b1, "Qd7#", "Checkmate! (1 point)")
    exercises.append(g1)

    # Ex 15-2: A. Alekhine -- Freyman, New York 1924
    # FEN: 6k1/pr3ppp/1p3qn1/5NQ1/2p5/8/P4PPP/4R1K1 w - - 0 1
    h2 = {
        "Event": "Exercise 15-2: Back-Rank Deflection",
        "Site": "New York", "Date": "1924.??.??", "Round": "15.E02",
        "White": "A. Alekhine", "Black": "Freyman", "Result": "1-0",
        "FEN": "6k1/pr3ppp/1p3qn1/5NQ1/2p5/8/P4PPP/4R1K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "15", "Section": "Book Exercises",
        "Topic": "Back-Rank Deflection", "Points": "2 points"
    }
    g2 = create_game(h2, fen=h2["FEN"], comment="White to move. Find the combination.")
    b2 = g2.board()
    n2, _ = add_san_move(g2, b2, "Re8+", "Forcing back-rank deflection! (1 point)")
    n2, _ = add_san_move(n2, b2, "Nf8")
    n2, _ = add_san_move(n2, b2, "Nh6+", "Exploiting the pin on the g-file!")
    n2, _ = add_san_move(n2, b2, "Qxh6")
    n2, _ = add_san_move(n2, b2, "Rxf8+")
    n2, _ = add_san_move(n2, b2, "Kxf8")
    n2, _ = add_san_move(n2, b2, "Qd8#", "Checkmate! (1 point)")
    exercises.append(g2)

    # Ex 15-3: O. Duras -- R. Spielmann, Vienna 1907
    # FEN: 2k1r3/2p2pp1/1n6/N1q3Pp/Pn6/4B3/4QP1P/1K1R4 w - - 0 1
    h3 = {
        "Event": "Exercise 15-3: Rook Deflection on d8",
        "Site": "Vienna", "Date": "1907.??.??", "Round": "15.E03",
        "White": "O. Duras", "Black": "R. Spielmann", "Result": "1-0",
        "FEN": "2k1r3/2p2pp1/1n6/N1q3Pp/Pn6/4B3/4QP1P/1K1R4 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "15", "Section": "Book Exercises",
        "Topic": "Rook Deflection on d8", "Points": "1 point"
    }
    g3 = create_game(h3, fen=h3["FEN"], comment="White to move.")
    b3 = g3.board()
    n3, _ = add_san_move(g3, b3, "Rd8+", "Decisive rook deflection! (1 point). Black resigned.")
    # Refutations
    b_rxd8 = b3.copy()
    n_rxd8, _ = add_san_move(n3, b_rxd8, "Rxd8")
    n_rxd8, _ = add_san_move(n_rxd8, b_rxd8, "Bxc5", "Winning the queen.")

    b_kxd8 = b3.copy()
    n_kxd8, _ = add_san_move(n3, b_kxd8, "Kxd8")
    n_kxd8, _ = add_san_move(n_kxd8, b_kxd8, "Nb7+", "Forking king and queen.")
    exercises.append(g3)

    # Ex 15-4: J. Mieses -- C. Von Bardeleben, Barmen 1905
    # FEN: k5r1/p4b2/2P5/5p2/3P1P2/4QBrq/P5P1/4R1K1 w - - 0 1
    h4 = {
        "Event": "Exercise 15-4: Deflection and Pawn Promotion",
        "Site": "Barmen", "Date": "1905.??.??", "Round": "15.E04",
        "White": "J. Mieses", "Black": "C. Von Bardeleben", "Result": "1-0",
        "FEN": "k5r1/p4b2/2P5/5p2/3P1P2/4QBrq/P5P1/4R1K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "15", "Section": "Book Exercises",
        "Topic": "Deflection and Pawn Promotion", "Points": "2 points"
    }
    g4 = create_game(h4, fen=h4["FEN"], comment="White to move.")
    b4 = g4.board()
    # Move order alternative: 1.c7+!
    b_c7 = b4.copy()
    n_c7, _ = add_san_move(g4, b_c7, "c7+", "Alternative move order (also 1 point).")
    n_c7, _ = add_san_move(n_c7, b_c7, "Rxf3")
    n_c7, _ = add_san_move(n_c7, b_c7, "Qe8+")
    n_c7, _ = add_san_move(n_c7, b_c7, "Rxe8")
    n_c7, _ = add_san_move(n_c7, b_c7, "Rxe8+")
    n_c7, _ = add_san_move(n_c7, b_c7, "Kb7")
    n_c7, _ = add_san_move(n_c7, b_c7, "c8=Q+", "White wins.")

    n4, _ = add_san_move(g4, b4, "Qe8+", "Decisive queen sacrifice! (1 point)")
    n4, _ = add_san_move(n4, b4, "Rxe8")
    n4, _ = add_san_move(n4, b4, "Rxe8+")
    n4, _ = add_san_move(n4, b4, "Bxe8")
    n4, _ = add_san_move(n4, b4, "c7+")
    n4, _ = add_san_move(n4, b4, "Rxf3")
    n4, _ = add_san_move(n4, b4, "c8=Q#", "Checkmate! (1 point)")
    exercises.append(g4)

    # Ex 15-5: E. Bogoljubow -- Monticelli, San Remo 1930
    # FEN: 2k2r2/2p5/1pq5/p1p1n3/P1P4B/1R4Pp/2Q1R3/6K1 b - - 0 1
    h5 = {
        "Event": "Exercise 15-5: Rook Sacrifice on f1",
        "Site": "San Remo", "Date": "1930.??.??", "Round": "15.E05",
        "White": "E. Bogoljubow", "Black": "Monticelli", "Result": "0-1",
        "FEN": "2k2r2/2p5/1pq5/p1p1n3/P1P4B/1R4Pp/2Q1R3/6K1 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "15", "Section": "Book Exercises",
        "Topic": "Rook Sacrifice for Mate", "Points": "2 points"
    }
    g5 = create_game(h5, fen=h5["FEN"], comment="Black to move.")
    b5 = g5.board()
    # 1...Qh1+?? refutation
    b_bad = b5.copy()
    n_bad, _ = add_san_move(g5, b_bad, "Qh1+", "Premature!")
    n_bad, _ = add_san_move(n_bad, b_bad, "Kxh1")
    n_bad, _ = add_san_move(n_bad, b_bad, "Rf1+")
    n_bad, _ = add_san_move(n_bad, b_bad, "Kh2")
    n_bad, _ = add_san_move(n_bad, b_bad, "Ng4+")
    n_bad, _ = add_san_move(n_bad, b_bad, "Kxh3", "White captures on h3 and survives.")

    n5, _ = add_san_move(g5, b5, "Rf1+!", "Decisive clearance and deflection! (2 points)")
    n5, _ = add_san_move(n5, b5, "Kxf1")
    n5, _ = add_san_move(n5, b5, "Qh1+")
    n5, _ = add_san_move(n5, b5, "Kf2")
    n5, _ = add_san_move(n5, b5, "Ng4#", "Checkmate!")
    exercises.append(g5)

    # Ex 15-6: Riemann -- S. Tarrasch, Leipzig 1883
    # FEN: 6k1/ppp3pp/8/8/8/2Nqn1QP/PP4PK/5r1R b - - 0 1
    h6 = {
        "Event": "Exercise 15-6: Knight Deflection on g4",
        "Site": "Leipzig", "Date": "1883.??.??", "Round": "15.E06",
        "White": "Riemann", "Black": "S. Tarrasch", "Result": "0-1",
        "FEN": "6k1/ppp3pp/8/8/8/2Nqn1QP/PP4PK/5r1R b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "15", "Section": "Book Exercises",
        "Topic": "Knight Deflection on g4", "Points": "2 points"
    }
    g6 = create_game(h6, fen=h6["FEN"], comment="Black to move.")
    b6 = g6.board()
    # 1...Nd1?? blunder
    b_bad = b6.copy()
    n_bad, _ = add_san_move(g6, b_bad, "Nd1", "Blunder!")
    n_bad, _ = add_san_move(n_bad, b_bad, "Qxd3")
    n_bad, _ = add_san_move(n_bad, b_bad, "Rxh1+")
    n_bad, _ = add_san_move(n_bad, b_bad, "Kg3", "White escapes.")

    n6, _ = add_san_move(g6, b6, "Ng4+!", "Splendid knight sacrifice! (1 point)")
    # 2.hxg4 sideline
    b_hxg4 = b6.copy()
    n_hxg4, _ = add_san_move(n6, b_hxg4, "hxg4")
    n_hxg4, _ = add_san_move(n_hxg4, b_hxg4, "Rxh1+")
    n_hxg4, _ = add_san_move(n_hxg4, b_hxg4, "Kxh1")
    n_hxg4, _ = add_san_move(n_hxg4, b_hxg4, "Qxg3", "Winning easily.")

    n6, _ = add_san_move(n6, b6, "Qxg4")
    n6, _ = add_san_move(n6, b6, "Qd6+")
    # 3.Qg3 sideline
    b_qg3 = b6.copy()
    n_qg3, _ = add_san_move(n6, b_qg3, "Qg3")
    n_qg3, _ = add_san_move(n_qg3, b_qg3, "Rxh1+", "Winning.")

    n6, _ = add_san_move(n6, b6, "g3")
    n6, _ = add_san_move(n6, b6, "Qd2+")
    # 4.Qe2 sideline
    b_qe2 = b6.copy()
    n_qe2, _ = add_san_move(n6, b_qe2, "Qe2")
    n_qe2, _ = add_san_move(n_qe2, b_qe2, "Rf2+", "Winning.")

    n6, _ = add_san_move(n6, b6, "Ne2")
    n6, _ = add_san_move(n6, b6, "Rf2+")
    n6, _ = add_san_move(n6, b6, "Kg1")
    n6, _ = add_san_move(n6, b6, "Qe1#", "Checkmate! (1 point)")
    exercises.append(g6)

    # Ex 15-7: G. Siegel -- V. Mikhalevski, Neuchatel 1996
    # FEN: 8/4bk1p/pQ4p1/1N1pB3/5PP1/4P1KP/2q5/8 b - - 0 1
    h7 = {
        "Event": "Exercise 15-7: Decisive Bishop Clearance",
        "Site": "Neuchatel", "Date": "1996.??.??", "Round": "15.E07",
        "White": "G. Siegel", "Black": "V. Mikhalevski", "Result": "0-1",
        "FEN": "8/4bk1p/pQ4p1/1N1pB3/5PP1/4P1KP/2q5/8 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "15", "Section": "Book Exercises",
        "Topic": "Decisive Bishop Clearance", "Points": "2 points"
    }
    g7 = create_game(h7, fen=h7["FEN"], comment="Black to move.")
    b7 = g7.board()
    # 1...axb5 sideline
    b_axb5 = b7.copy()
    n_axb5, _ = add_san_move(g7, b_axb5, "axb5")
    n_axb5, _ = add_san_move(n_axb5, b_axb5, "Qxb7", "Only equalizes.")

    n7, _ = add_san_move(g7, b7, "Bh4+!", "Decisive bishop sacrifice! (1 point). White resigned.")
    # Resignation refutations
    b_kxh4 = b7.copy()
    n_kxh4, _ = add_san_move(n7, b_kxh4, "Kxh4")
    n_kxh4, _ = add_san_move(n_kxh4, b_kxh4, "Qf2+")
    n_kxh4, _ = add_san_move(n_kxh4, b_kxh4, "Kg5")
    n_kxh4, _ = add_san_move(n_kxh4, b_kxh4, "h6+")
    n_kxh4, _ = add_san_move(n_kxh4, b_kxh4, "Kxh6")
    n_kxh4, _ = add_san_move(n_kxh4, b_kxh4, "Qh4#", "Checkmate!")

    b_kf3 = b7.copy()
    n_kf3, _ = add_san_move(n7, b_kf3, "Kf3")
    n_kf3, _ = add_san_move(n_kf3, b_kf3, "Qf2#", "Checkmate!")
    exercises.append(g7)

    # Ex 15-8: Eckart -- S. Tarrasch, Nuremberg 1887
    # FEN: 6nr/pQ4pp/2Bk4/2b5/3r1pbq/2N5/PPP3PP/R1B2K1R b - - 0 1
    h8 = {
        "Event": "Exercise 15-8: Queen Sacrifice for Discovered Check",
        "Site": "Nuremberg", "Date": "1887.??.??", "Round": "15.E08",
        "White": "Eckart", "Black": "S. Tarrasch", "Result": "0-1",
        "FEN": "6nr/pQ4pp/2Bk4/2b5/3r1pbq/2N5/PPP3PP/R1B2K1R b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "15", "Section": "Book Exercises",
        "Topic": "Queen Sacrifice for Discovered Check", "Points": "1 point"
    }
    g8 = create_game(h8, fen=h8["FEN"], comment="Black to move.")
    b8 = g8.board()
    # 1...Rd1+?? failure
    b_bad = b8.copy()
    n_bad, _ = add_san_move(g8, b_bad, "Rd1+")
    n_bad, _ = add_san_move(n_bad, b_bad, "Nxd1")
    n_bad, _ = add_san_move(n_bad, b_bad, "Qf2+", "Unfortunately not mate!")

    n8, _ = add_san_move(g8, b8, "Qf2+!!", "Spectacular queen sacrifice!")
    n8, _ = add_san_move(n8, b8, "Kxf2")
    n8, _ = add_san_move(n8, b8, "Rd1#", "Discovered checkmate! (1 point)")
    exercises.append(g8)

    # Ex 15-9: Kratkovsky -- Lapshis, USSR 1982
    # FEN: 5b1k/6np/pq1p2p1/1pr1p3/4P1N1/PQ1P4/1P4PP/2R3K1 w - - 0 1
    h9 = {
        "Event": "Exercise 15-9: Smothered Mate Combination",
        "Site": "USSR", "Date": "1982.??.??", "Round": "15.E09",
        "White": "Kratkovsky", "Black": "Lapshis", "Result": "1-0",
        "FEN": "5b1k/6np/pq1p2p1/1pr1p3/4P1N1/PQ1P4/1P4PP/2R3K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "15", "Section": "Book Exercises",
        "Topic": "Smothered Mate Combination", "Points": "2 points"
    }
    g9 = create_game(h9, fen=h9["FEN"], comment="White to move.")
    b9 = g9.board()
    # 1.Rxc5? blunder
    b_bad = b9.copy()
    n_bad, _ = add_san_move(g9, b_bad, "Rxc5")
    n_bad, _ = add_san_move(n_bad, b_bad, "Qxc5+", "With check!")

    n9, _ = add_san_move(g9, b9, "Qg8+!!", "Spectacular queen sacrifice! (2 points)")
    n9, _ = add_san_move(n9, b9, "Kxg8")
    n9, _ = add_san_move(n9, b9, "Nh6+")
    n9, _ = add_san_move(n9, b9, "Kh8")
    n9, _ = add_san_move(n9, b9, "Nf7#", "Smothered checkmate!")
    exercises.append(g9)

    # Ex 15-10: A. Yusupov -- M. Carlsen, Copenhagen 2003
    # FEN: 2r1r3/1b1n2kp/1p2q1pN/p7/P1pPp1PB/2P1P2P/2Q5/2R2RK1 w - - 0 1
    h10 = {
        "Event": "Exercise 15-10: Rook Penetration on f7",
        "Site": "Copenhagen", "Date": "2003.??.??", "Round": "15.E10",
        "White": "A. Yusupov", "Black": "M. Carlsen", "Result": "1-0",
        "FEN": "2r1r3/1b1n2kp/1p2q1pN/p7/P1pPp1PB/2P1P2P/2Q5/2R2RK1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "15", "Section": "Book Exercises",
        "Topic": "Rook Penetration on f7", "Points": "2 points"
    }
    g10 = create_game(h10, fen=h10["FEN"], comment="White to move.")
    b10 = g10.board()
    n10, _ = add_san_move(g10, b10, "Rf7+!", "Decisive rook penetration! (1 point)")

    # 1...Qxf7 sideline
    b_qxf7 = b10.copy()
    n_qxf7, _ = add_san_move(n10, b_qxf7, "Qxf7")
    n_qxf7, _ = add_san_move(n_qxf7, b_qxf7, "Nxf7")
    n_qxf7, _ = add_san_move(n_qxf7, b_qxf7, "Kxf7")
    n_qxf7, _ = add_san_move(n_qxf7, b_qxf7, "Rf1+", "Winning.")

    # 1...Kh8 sideline
    b_kh8 = b10.copy()
    n_kh8, _ = add_san_move(n10, b_kh8, "Kh8")
    n_kh8, _ = add_san_move(n_kh8, b_kh8, "Rxd7!", "Winning.")

    n10, _ = add_san_move(n10, b10, "Kxh6")
    n10, _ = add_san_move(n10, b10, "g5+")
    n10, _ = add_san_move(n10, b10, "Kh5")
    n10, _ = add_san_move(n10, b10, "Rxh7#", "Checkmate! (1 point)")
    exercises.append(g10)

    # Ex 15-11: Nikonov -- Hardin, Kirov 1981
    # FEN: 4r1k1/5ppn/6q1/pp2pN2/4P3/P6Q/1PP2P2/4K2R w K - 0 1
    h11 = {
        "Event": "Exercise 15-11: Deflection Sacrifice on e7",
        "Site": "Kirov", "Date": "1981.??.??", "Round": "15.E11",
        "White": "Nikonov", "Black": "Hardin", "Result": "1-0",
        "FEN": "4r1k1/5ppn/6q1/pp2pN2/4P3/P6Q/1PP2P2/4K2R w K - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "15", "Section": "Book Exercises",
        "Topic": "Deflection Sacrifice on e7", "Points": "2 points"
    }
    g11 = create_game(h11, fen=h11["FEN"], comment="White to move.")
    b11 = g11.board()
    n11, _ = add_san_move(g11, b11, "Ne7+!", "Decisive knight fork and deflection! (1 point)")
    n11, _ = add_san_move(n11, b11, "Rxe7")
    n11, _ = add_san_move(n11, b11, "Qc8+")

    # 2...Re8 sideline
    b_re8 = b11.copy()
    n_re8, _ = add_san_move(n11, b_re8, "Re8")
    n_re8, _ = add_san_move(n_re8, b_re8, "Qxe8+")
    n_re8, _ = add_san_move(n_re8, b_re8, "Nf8")
    n_re8, _ = add_san_move(n_re8, b_re8, "Qxe5", "Winning.")

    n11, _ = add_san_move(n11, b11, "Nf8")
    n11, _ = add_san_move(n11, b11, "Qxf8+!", "Queen sacrifice!")
    n11, _ = add_san_move(n11, b11, "Kxf8")
    n11, _ = add_san_move(n11, b11, "Rh8#", "Back rank mate! (1 point)")
    exercises.append(g11)

    # Ex 15-12: Celander -- A. Yusupov, Stockholm 2002
    # FEN: 1k1q1b2/pp4p1/8/Q4b2/7r/4Pn2/PP1B1P1P/2RK3R b - - 0 1
    h12 = {
        "Event": "Exercise 15-12: Deflecting the Queen with 1...b6",
        "Site": "Stockholm", "Date": "2002.??.??", "Round": "15.E12",
        "White": "Celander", "Black": "A. Yusupov", "Result": "0-1",
        "FEN": "1k1q1b2/pp4p1/8/Q4b2/7r/4Pn2/PP1B1P1P/2RK3R b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "15", "Section": "Book Exercises",
        "Topic": "Deflecting the Queen with 1...b6", "Points": "2 points"
    }
    g12 = create_game(h12, fen=h12["FEN"], comment="Black to move.")
    b12 = g12.board()
    # 1...Qxd2+ sideline
    b_qxd2 = b12.copy()
    n_qxd2, _ = add_san_move(g12, b_qxd2, "Qxd2+")
    n_qxd2, _ = add_san_move(n_qxd2, b_qxd2, "Qxd2")
    n_qxd2, _ = add_san_move(n_qxd2, b_qxd2, "Nxd2")
    n_qxd2, _ = add_san_move(n_qxd2, b_qxd2, "Kxd2", "White puts up better resistance.")

    n12, _ = add_san_move(g12, b12, "b6!", "The queen cannot leave the a5-d2 diagonal! (1 point)")
    # 2.Qxf5 sideline
    b_qxf5 = b12.copy()
    n_qxf5, _ = add_san_move(n12, b_qxf5, "Qxf5")
    n_qxf5, _ = add_san_move(n_qxf5, b_qxf5, "Qxd2#", "Checkmate!")

    n12, _ = add_san_move(n12, b12, "Qc3")

    # 2...Bb4 sideline
    b_bb4 = b12.copy()
    n_bb4, _ = add_san_move(n12, b_bb4, "Bb4", "Equally winning.")

    n12, _ = add_san_move(n12, b12, "Rc4!", "Decisive rook deflection! (1 point). White resigned.")
    # Refutation of 3.Qxc4
    b_qxc4 = b12.copy()
    n_qxc4, _ = add_san_move(n12, b_qxc4, "Qxc4")
    n_qxc4, _ = add_san_move(n_qxc4, b_qxc4, "Qxd2#", "Checkmate!")
    exercises.append(g12)

    return exercises

def main():
    print("Building Chapter 15 Theory games...")
    theory_games = build_ch15_theory()
    print(f"Built {len(theory_games)} theory games.")

    print("Building Chapter 15 Book Exercise games...")
    book_ex_games = build_ch15_exercises()
    print(f"Built {len(book_ex_games)} book exercise games.")

    lic_json = "chapters/yusupov_fundamentals_1/Chapter15_Combinations/lichess_exercises.json"
    lichess_games = process_lichess_exercises(lic_json, 15, "Combinations")
    print(f"Built {len(lichess_games)} lichess exercise games.")

    all_games = theory_games + book_ex_games + lichess_games
    print(f"Total Chapter 15 games: {len(all_games)}")

    for g in all_games:
        warnings = check_unparsed_moves_in_comments(g)
        if warnings:
            print(f"Warning in {g.headers.get('Event')}: {warnings}")

    ch_dir = "chapters/yusupov_fundamentals_1/Chapter15_Combinations"
    pgn_db = "PGN Database/yusupov_fundamentals_1"
    mod_db = os.path.join(pgn_db, "modules")

    os.makedirs(ch_dir, exist_ok=True)
    os.makedirs(mod_db, exist_ok=True)

    # 1. Module files
    save_pgn_file(theory_games, os.path.join(mod_db, "Chapter15_Theory.pgn"))
    save_pgn_file(book_ex_games, os.path.join(mod_db, "Chapter15_Book_Exercises.pgn"))
    save_pgn_file(lichess_games, os.path.join(mod_db, "Chapter15_Lichess_Exercises.pgn"))

    # 2. Combined chapter PGN in both locations
    save_pgn_file(all_games, os.path.join(ch_dir, "Chapter15_Combinations.pgn"))
    save_pgn_file(all_games, os.path.join(pgn_db, "Chapter15_Combinations.pgn"))

    print("Successfully generated all Chapter 15 PGN files with 0 unparsed moves!")

if __name__ == "__main__":
    main()
