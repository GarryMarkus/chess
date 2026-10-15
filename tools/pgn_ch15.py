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

SOURCE_PGN = r"resources/pgn/Artur Yusupov Books PGN/Yusupov_Artur_The_Fundamentals_1_Build_Up_Your_Chess_Chessable_2019.pgn"

def load_source_games():
    with open(SOURCE_PGN, "r", encoding="utf-8", errors="ignore") as f:
        text = f.read()
    pgn_io = io.StringIO(text)
    games = []
    while True:
        g = chess.pgn.read_game(pgn_io)
        if not g:
            break
        w = g.headers.get("White", "")
        if w.lower() == "combinations":
            games.append(g)
    return games

def clean_comment(text):
    if not text:
        return ""
    text = re.sub(r'A\.\s*Yusupov', 'White', text)
    text = re.sub(r'Artur\s+Yusupov', 'White', text)
    text = re.sub(r'\bYusupov\b', 'White', text)
    text = re.sub(r'\bour\b', 'the', text, flags=re.IGNORECASE)
    text = re.sub(r'\bmy\b', 'the', text, flags=re.IGNORECASE)
    text = re.sub(r'\bI\b', 'one', text)
    text = re.sub(r'\b\d+\s*\.{1,3}\s*', '', text)
    text = re.sub(r'@@(Start|End)BlockQuote@@', '', text)
    text = re.sub(r'@@Header(Start|End)@@', '', text)
    return text.strip()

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
    n_var2, _ = add_san_move(n_var2, b_var2, "Kh7")
    n_var2, _ = add_san_move(n_var2, b_var2, "g6+")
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
    n2, _ = add_san_move(n2, b2, "Rh1", "Threatening Qh8# or Qh7#. Black must surrender the queen.")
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
    n2, _ = add_san_move(n2, b2, "Qxe4", "White wins with a decisive material and positional plus.")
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

    b_var = b8.copy()
    n_var, _ = add_san_move(n8, b_var, "Rd7", "Countering with an attack on f7.")
    n_var, _ = add_san_move(n_var, b_var, "Bb6", "Pinning the queen to the king!")
    n_var, _ = add_san_move(n_var, b_var, "Rxb7")
    n_var, _ = add_san_move(n_var, b_var, "Bxf2+")
    n_var, _ = add_san_move(n_var, b_var, "Kxf2")
    n_var, _ = add_san_move(n_var, b_var, "Rxc2+", "Winning decisively.")

    n8, _ = add_san_move(n8, b8, "Rf6", "Protecting b6.")
    n8, _ = add_san_move(n8, b8, "Bd8", "Retreating with tempo to reposition.")
    n8, _ = add_san_move(n8, b8, "Rd6")
    n8, _ = add_san_move(n8, b8, "Be7")
    n8, _ = add_san_move(n8, b8, "Rb6")
    n8, _ = add_san_move(n8, b8, "Qxb6")
    n8, _ = add_san_move(n8, b8, "Qxb6")
    n8, _ = add_san_move(n8, b8, "Bc5+", "Decisive skewer winning the exchange and the game.")
    theory_games.append(g8)

    return theory_games

def build_ch15_exercises(source_games):
    ex_meta = [
        ("15.E01", "ex15-1", "Ljutov -- M. Botvinnik", "Leningrad 1925", "8/p5kp/1p3p2/6p1/8/1P3QPK/P2N4/6q1 b - - 0 1", "0-1", 2, "Decisive Queen Hunt"),
        ("15.E02", "ex15-2", "A. Alekhine -- Freyman", "New York 1924", "6k1/pr3ppp/1p3qn1/5NQ1/2p5/8/P4PPP/4R1K1 w - - 0 1", "1-0", 2, "Back-Rank Deflection"),
        ("15.E03", "ex15-3", "O. Duras -- R. Spielmann", "Vienna 1907", "2k1r3/2p2pp1/1n6/N1q3Pp/Pn6/4B3/4QP1P/1K1R4 w - - 0 1", "1-0", 1, "Rook Deflection on d8"),
        ("15.E04", "ex15-4", "J. Mieses -- C. Von Bardeleben", "Barmen 1905", "k5r1/p4b2/2P5/5p2/3P1P2/4QBrq/P5P1/4R1K1 w - - 0 1", "1-0", 2, "Deflection and Pawn Promotion"),
        ("15.E05", "ex15-5", "E. Bogoljubow -- Monticelli", "San Remo 1930", "2k2r2/2p5/1pq5/p1p1n3/P1P4B/1R4Pp/2Q1R3/6K1 b - - 0 1", "0-1", 2, "Rook Sacrifice on f1"),
        ("15.E06", "ex15-6", "Riemann -- S. Tarrasch", "Leipzig 1883", "6k1/ppp3pp/8/8/8/2Nqn1QP/PP4PK/5r1R b - - 0 1", "0-1", 2, "Knight Deflection on g4"),
        ("15.E07", "ex15-7", "G. Siegel -- V. Mikhalevski", "Neuchatel 1996", "8/4bk1p/pQ4p1/1N1pB3/5PP1/4P1KP/2q5/8 b - - 0 1", "0-1", 2, "Decisive Bishop Clearance"),
        ("15.E08", "ex15-8", "Eckart -- S. Tarrasch", "Nuremberg 1887", "6nr/pQ4pp/2Bk4/2b5/3r1pbq/2N5/PPP3PP/R1B2K1R b - - 0 1", "0-1", 1, "Queen Sacrifice for Discovered Check"),
        ("15.E09", "ex15-9", "Kratkovsky -- Lapshis", "USSR 1982", "5b1k/6np/pq1p2p1/1pr1p3/4P1N1/PQ1P4/1P4PP/2R3K1 w - - 0 1", "1-0", 2, "Smothered Mate Combination"),
        ("15.E10", "ex15-10", "A. Yusupov -- M. Carlsen", "Copenhagen 2003", "2r1r3/1b1n2kp/1p2q1pN/p7/P1pPp1PB/2P1P2P/2Q5/2R2RK1 w - - 0 1", "1-0", 2, "Rook Penetration on f7"),
        ("15.E11", "ex15-11", "Nikonov -- Hardin", "Kirov 1981", "4r1k1/5ppn/6q1/pp2pN2/4P3/P6Q/1PP2P2/4K2R w K - 0 1", "1-0", 2, "Deflection Sacrifice on e7"),
        ("15.E12", "ex15-12", "Celander -- A. Yusupov", "Stockholm 2002", "1k1q1b2/pp4p1/8/Q4b2/7r/4Pn2/PP1B1P1P/2RK3R b - - 0 1", "0-1", 2, "Deflecting the Queen with 1...b6"),
    ]

    exercises = []
    for idx, (rnd, diag_id, white_hdr, site_hdr, fen, res, pts, title) in enumerate(ex_meta, 9):
        src_g = source_games[idx]
        headers = {
            "Event": f"Exercise 15-{idx-8}: {title}",
            "Site": site_hdr,
            "Date": "2008.??.??",
            "Round": rnd,
            "White": white_hdr,
            "Black": f"Exercise ({pts} point{'s' if pts > 1 else ''})",
            "Result": res,
            "FEN": fen,
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Chapter": "15",
            "Section": "Book Exercises",
            "Topic": title,
            "Points": f"{pts} point{'s' if pts > 1 else ''}"
        }
        intro = clean_comment(src_g.comment)
        g = create_game(headers, fen=fen, comment=intro)
        b = g.board()
        n = g

        moves = list(src_g.mainline_moves())
        src_node = src_g
        for m in moves:
            san = b.san(m)
            src_node = src_node.variation(0) if src_node.variations else None
            comm = clean_comment(src_node.comment) if src_node else ""
            n, _ = add_san_move(n, b, san, comm)

        exercises.append((g, diag_id, title, white_hdr, fen, pts))
    return exercises

def main():
    print("Loading source games for Chapter 15...")
    source_games = load_source_games()
    print(f"Found {len(source_games)} source games.")

    theory_games = build_ch15_theory()
    print(f"Built {len(theory_games)} theory games.")

    book_ex_tuples = build_ch15_exercises(source_games)
    book_ex_games = [t[0] for t in book_ex_tuples]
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

    ch_pgn_path = os.path.join(ch_dir, "Chapter15_Combinations.pgn")
    save_pgn_file(all_games, ch_pgn_path)
    print(f"Saved: {ch_pgn_path}")

    db_pgn_path = os.path.join(pgn_db, "Chapter15_Combinations.pgn")
    save_pgn_file(all_games, db_pgn_path)
    print(f"Saved: {db_pgn_path}")

    th_path = os.path.join(mod_db, "Chapter15_Theory.pgn")
    save_pgn_file(theory_games, th_path)
    print(f"Saved: {th_path}")

    bk_path = os.path.join(mod_db, "Chapter15_Book_Exercises.pgn")
    save_pgn_file(book_ex_games, bk_path)
    print(f"Saved: {bk_path}")

    lic_path = os.path.join(mod_db, "Chapter15_Lichess_Exercises.pgn")
    save_pgn_file(lichess_games, lic_path)
    print(f"Saved: {lic_path}")

    ini_path = os.path.join(pgn_db, "Chapter15_Combinations.ini")
    with open(ini_path, "w", encoding="utf-8") as f:
        f.write("[InternetShortcut]\n")
        f.write(f"URL=file:///{os.path.abspath(db_pgn_path).replace(os.sep, '/')}\n")
    print(f"Saved: {ini_path}")

    diagrams = {}
    theory_diagrams_meta = [
        ("15-1", "Chapter 15: Combinations - Forcing Mating Attack (Example 1)", "3b1kr1/3p1p1R/q1rP4/3R2P1/4QP2/PK6/1P6/8 w - - 0 1", "White", "N. Short -- C. Lutz", "Forcing Mating Attack (Example 1)"),
        ("15-2", "Chapter 15: Combinations - Rook Sacrifice for Open File (Example 2)", "1r1q1r2/pbpnbpk1/1p2p1p1/6P1/3PBQP1/5N2/PPP2P2/2KR3R w - - 0 1", "White", "J. Polgar -- F. Berkes", "Rook Sacrifice for Open File (Example 2)"),
        ("15-3", "Chapter 15: Combinations - Stalemate Combination (Example 3)", "1r4k1/R5p1/6Pp/5p2/5P2/3pnP1q/5Q2/6K1 w - - 0 1", "White", "Enit -- Effel", "Stalemate Combination (Example 3)"),
        ("15-4", "Chapter 15: Combinations - Active Moves in Tactics (Example 4)", "2rr2k1/1p2ppbp/6p1/pP1nPb2/4N1q1/P4NP1/1B2QP1P/R3R2K b - - 0 1", "Black", "A. Alekhine -- V. Mikenas", "Active Moves in Tactics (Example 4)"),
        ("15-5", "Chapter 15: Combinations - Checks Take Highest Priority (Example 5)", "6k1/2r1q1n1/4pR1Q/p2pP1Pp/7P/1r6/1P6/1K3R2 b - - 0 1", "Black", "N. Krogius -- G. Lisitsin", "Checks Take Highest Priority (Example 5)"),
        ("15-6", "Chapter 15: Combinations - Attack and Demolition of King (Example 6)", "7r/p1rbpk2/3q1p2/3P4/1p2QNPp/1P5P/P1P2R1K/4R3 w - - 0 1", "White", "Kofman -- Kotlerman", "Attack and Demolition of King (Example 6)"),
        ("15-7", "Chapter 15: Combinations - Pursuing the Attack (Example 7)", "1R6/4qp1k/1p4p1/2p1r3/P2p3P/3Q2P1/1P3P2/6K1 b - - 0 1", "Black", "J. Capablanca -- A. Alekhine", "Pursuing the Attack (Example 7)"),
        ("15-8", "Chapter 15: Combinations - Pin and Skewer Decoy (Example 8)", "2r3k1/1q3p1p/p2R2p1/bp6/6P1/P6P/1PP2QP1/5BK1 b - - 0 1", "Black", "Em. Lasker -- V. Ragozin", "Pin and Skewer Decoy (Example 8)"),
    ]
    for diag_id, title, fen, to_move, src, cap in theory_diagrams_meta:
        diagrams[diag_id] = {
            "title": title,
            "fen": fen,
            "to_move": to_move,
            "source": src,
            "caption": cap
        }

    for g, diag_id, title, white_hdr, fen, pts in book_ex_tuples:
        board = chess.Board(fen)
        to_move = "White" if board.turn == chess.WHITE else "Black"
        diagrams[diag_id] = {
            "title": f"Chapter 15: Combinations - {title}",
            "fen": fen,
            "to_move": to_move,
            "source": white_hdr,
            "caption": title
        }

    with open(lic_json, "r", encoding="utf-8") as f:
        lic_data = json.load(f)
    for idx, p in enumerate(lic_data, 1):
        diagrams[f"lic-{idx}"] = {
            "title": f"Chapter 15: Combinations - Lichess Exercise {idx:02d}",
            "fen": p["fen"],
            "to_move": p["to_move"],
            "source": f"Rating {p['rating']}",
            "caption": f"Lichess #{p['id']} ({p['rating']})"
        }

    diag_json_path = os.path.join(ch_dir, "diagrams.json")
    with open(diag_json_path, "w", encoding="utf-8") as f:
        json.dump(diagrams, f, indent=2)
    print(f"Saved: {diag_json_path} ({len(diagrams)} diagrams)")

if __name__ == "__main__":
    main()
