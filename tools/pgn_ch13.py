"""
Chapter 13: Realizing a Material Advantage - Complete PGN Generator (v2.1 Guideline Compliant)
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
        if "material advantage" in w.lower():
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
    return text.strip()

def build_ch13_theory():
    theory_games = []

    # 13.01: Simplification (13-1)
    # FEN: 1r2r1k1/p4pp1/2p4p/2R1P3/4N2q/7P/P5P1/1B3QK1 w - - 0 1
    h1 = {
        "Event": "Chapter 13: Realizing a Material Advantage - Simplification (Example 1)",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "13.01",
        "White": "Theory Example", "Black": "Theory Example", "Result": "1-0",
        "FEN": "1r2r1k1/p4pp1/2p4p/2R1P3/4N2q/7P/P5P1/1B3QK1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "13", "Section": "Theory",
        "Topic": "Simplification (Example 1)"
    }
    c1 = "With a material advantage, the simplest route to victory is systematic simplification."
    g1 = create_game(h1, fen=h1["FEN"], comment=c1)
    b1 = g1.board()
    n1, _ = add_san_move(g1, b1, "Nd6", "White creates a fork against f7 and e8 while threatening the queen.")
    n1, _ = add_san_move(n1, b1, "Qd4+")
    n1, _ = add_san_move(n1, b1, "Qf2", "Offering queen trade.")
    n1, _ = add_san_move(n1, b1, "Qxf2+")
    n1, _ = add_san_move(n1, b1, "Kxf2")
    n1, _ = add_san_move(n1, b1, "Rxb1")
    n1, _ = add_san_move(n1, b1, "Nxe8", "White captures the rook and secures a trivial technical win.")
    theory_games.append(g1)

    # 13.02: Capablanca -- Ragozin, Moscow 1936 (13-2)
    # FEN: r3r1k1/Bbp2ppn/3b3p/7q/Q3P3/P1N2N1P/1P3PP1/R3R1K1 w - - 0 1
    h2 = {
        "Event": "Chapter 13: Realizing a Material Advantage - Trading Queens (Part 1)",
        "Site": "Moscow 1936", "Date": "2008.??.??", "Round": "13.02",
        "White": "J. Capablanca -- V. Ragozin", "Black": "Theory Example", "Result": "1-0",
        "FEN": "r3r1k1/Bbp2ppn/3b3p/7q/Q3P3/P1N2N1P/1P3PP1/R3R1K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "13", "Section": "Theory",
        "Topic": "Trading Queens (Part 1)"
    }
    c2 = "Capablanca demonstrates the principle: with two extra pawns, White aims for total simplification."
    g2 = create_game(h2, fen=h2["FEN"], comment=c2)
    b2 = g2.board()
    n2, _ = add_san_move(g2, b2, "Qb5", "Offering a queen exchange that eliminates Black's active chances.")
    n2, _ = add_san_move(n2, b2, "Qxb5")
    n2, _ = add_san_move(n2, b2, "Nxb5")
    n2, _ = add_san_move(n2, b2, "Bf4")
    n2, _ = add_san_move(n2, b2, "Be3", "Neutralizing the bishop pair.")
    n2, _ = add_san_move(n2, b2, "Bxe3")
    n2, _ = add_san_move(n2, b2, "Rxe3", "White's central pawns are completely secure.")
    theory_games.append(g2)

    # 13.03: Capablanca -- Ragozin, Moscow 1936 (13-3)
    # FEN: 5k2/r1p2pp1/4b2p/8/8/P4N1P/1P3PP1/2R3K1 w - - 0 1
    h3 = {
        "Event": "Chapter 13: Realizing a Material Advantage - Restricting Counterplay (Part 2)",
        "Site": "Moscow 1936", "Date": "2008.??.??", "Round": "13.03",
        "White": "J. Capablanca -- V. Ragozin", "Black": "Theory Example", "Result": "1-0",
        "FEN": "5k2/r1p2pp1/4b2p/8/8/P4N1P/1P3PP1/2R3K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "13", "Section": "Theory",
        "Topic": "Restricting Counterplay (Part 2)"
    }
    c3 = "White's plan consists of preventing the activation of Black's pieces."
    g3 = create_game(h3, fen=h3["FEN"], comment=c3)
    b3 = g3.board()
    n3, _ = add_san_move(g3, b3, "Nd4", "Centralizing the knight and taking away active squares.")
    n3, _ = add_san_move(n3, b3, "Bd7")
    n3, _ = add_san_move(n3, b3, "Rc3")
    n3, _ = add_san_move(n3, b3, "Ke7")
    n3, _ = add_san_move(n3, b3, "b4", "Expanding on the queenside to fix Black's backward c-pawn.")
    n3, _ = add_san_move(n3, b3, "Kd6")
    n3, _ = add_san_move(n3, b3, "f4", "Solidifying central control.")
    theory_games.append(g3)

    # 13.04: Theoretical Endgame (13-4)
    # FEN: 8/2R2pk1/6p1/8/2B1K1P1/8/5r2/8 w - - 0 1
    h4 = {
        "Event": "Chapter 13: Realizing a Material Advantage - Retaining Pawns in Endgames",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "13.04",
        "White": "Theoretical Endgame", "Black": "Theory Example", "Result": "1-0",
        "FEN": "8/2R2pk1/6p1/8/2B1K1P1/8/5r2/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "13", "Section": "Theory",
        "Topic": "Retaining Pawns in Endgames"
    }
    c4 = "Exchange pieces, but avoid exchanging pawns! Retaining pawns guarantees winning chances."
    g4 = create_game(h4, fen=h4["FEN"], comment=c4)
    b4 = g4.board()
    n4, _ = add_san_move(g4, b4, "g5", "Fixing Black's pawns on dark squares.")
    n4, _ = add_san_move(n4, b4, "Rf5")
    n4, _ = add_san_move(n4, b4, "Rxf7+", "Trading into a known winning pawn ending.")
    n4, _ = add_san_move(n4, b4, "Rxf7")
    n4, _ = add_san_move(n4, b4, "Bxf7")
    n4, _ = add_san_move(n4, b4, "Kxf7")
    n4, _ = add_san_move(n4, b4, "Kd5", "White seizes the opposition and wins trivially.")
    theory_games.append(g4)

    # 13.05: Yusupov -- Shirov, Moscow 1992 (13-5)
    # FEN: 4Q3/5p1k/p2p2pb/5r1N/2P1B3/7P/P3RPK1/1r2n3 w - - 0 1
    h5 = {
        "Event": "Chapter 13: Realizing a Material Advantage - Returning Material to Defuse Threats",
        "Site": "Moscow 1992", "Date": "2008.??.??", "Round": "13.05",
        "White": "A. Yusupov -- A. Shirov", "Black": "Theory Example", "Result": "1-0",
        "FEN": "4Q3/5p1k/p2p2pb/5r1N/2P1B3/7P/P3RPK1/1r2n3 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "13", "Section": "Theory",
        "Topic": "Returning Material to Defuse Threats"
    }
    c5 = "Returning a portion of extra material can extinguish all enemy counterplay."
    g5 = create_game(h5, fen=h5["FEN"], comment=c5)
    b5 = g5.board()
    n5, _ = add_san_move(g5, b5, "Rxe1", "Eliminating Black's dangerous passed knight.")
    n5, _ = add_san_move(n5, b5, "Rxe1")
    n5, _ = add_san_move(n5, b5, "Bxf5", "Winning the exchange.")
    n5, _ = add_san_move(n5, b5, "Rxe8")
    n5, _ = add_san_move(n5, b5, "Nf6+")
    n5, _ = add_san_move(n5, b5, "Kg7")
    n5, _ = add_san_move(n5, b5, "Nxe8+")
    n5, _ = add_san_move(n5, b5, "Kf8")
    n5, _ = add_san_move(n5, b5, "Bd7", "Black resigned due to decisive material deficit.")
    theory_games.append(g5)

    # 13.06: Gligoric -- Smyslov, Zurich 1953 (13-6)
    # FEN: 2r2rk1/p4ppp/1p2pn2/4p3/2P1P3/1PN3P1/P2R1PK1/R7 b - - 0 1
    h6 = {
        "Event": "Chapter 13: Realizing a Material Advantage - Smyslov's Technique (Part 1)",
        "Site": "Zurich 1953", "Date": "2008.??.??", "Round": "13.06",
        "White": "S. Gligoric -- V. Smyslov", "Black": "Theory Example", "Result": "0-1",
        "FEN": "2r2rk1/p4ppp/1p2pn2/4p3/2P1P3/1PN3P1/P2R1PK1/R7 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "13", "Section": "Theory",
        "Topic": "Smyslov's Technique (Part 1)"
    }
    c6 = "Smyslov demonstrates how methodical trading limits counter-chances."
    g6 = create_game(h6, fen=h6["FEN"], comment=c6)
    b6 = g6.board()
    n6, _ = add_san_move(g6, b6, "Rfd8", "Contesting the open d-file.")
    n6, _ = add_san_move(n6, b6, "Rad1")
    n6, _ = add_san_move(n6, b6, "Rxd2", "White has fewer chances with one pair of rooks exchanged.")
    n6, _ = add_san_move(n6, b6, "Rxd2")
    n6, _ = add_san_move(n6, b6, "Kf8", "Centralizing the king in the endgame.")
    n6, _ = add_san_move(n6, b6, "f3")
    n6, _ = add_san_move(n6, b6, "Ke7")
    theory_games.append(g6)

    # 13.07: Gligoric -- Smyslov, Zurich 1953 (13-7)
    # FEN: 2r5/p3kppp/1p2pn2/4p3/2P1P3/1PN2PP1/P2R1K2/8 b - - 2 1
    h7 = {
        "Event": "Chapter 13: Realizing a Material Advantage - Smyslov's Technique (Part 2)",
        "Site": "Zurich 1953", "Date": "2008.??.??", "Round": "13.07",
        "White": "S. Gligoric -- V. Smyslov", "Black": "Theory Example", "Result": "0-1",
        "FEN": "2r5/p3kppp/1p2pn2/4p3/2P1P3/1PN2PP1/P2R1K2/8 b - - 2 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "13", "Section": "Theory",
        "Topic": "Smyslov's Technique (Part 2)"
    }
    c7 = "Black advances on the kingside while keeping White contained on the queenside."
    g7 = create_game(h7, fen=h7["FEN"], comment=c7)
    b7 = g7.board()
    n7, _ = add_san_move(g7, b7, "h5")
    n7, _ = add_san_move(n7, b7, "Ke3")
    n7, _ = add_san_move(n7, b7, "g5")
    n7, _ = add_san_move(n7, b7, "Rh2")
    n7, _ = add_san_move(n7, b7, "Rd8", "Black methodically improves his position without haste.")
    n7, _ = add_san_move(n7, b7, "Rh1")
    n7, _ = add_san_move(n7, b7, "g4", "Fixing White's kingside pawn structure.")
    theory_games.append(g7)

    # 13.08: Gligoric -- Smyslov, Zurich 1953 (13-8)
    # FEN: 8/p3kp2/1p2p3/4p2p/2PrP1n1/1PN3P1/P3K3/5R2 b - - 7 1
    h8 = {
        "Event": "Chapter 13: Realizing a Material Advantage - Smyslov's Technique (Part 3)",
        "Site": "Zurich 1953", "Date": "2008.??.??", "Round": "13.08",
        "White": "S. Gligoric -- V. Smyslov", "Black": "Theory Example", "Result": "0-1",
        "FEN": "8/p3kp2/1p2p3/4p2p/2PrP1n1/1PN3P1/P3K3/5R2 b - - 7 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "13", "Section": "Theory",
        "Topic": "Smyslov's Technique (Part 3)"
    }
    c8 = "Black transfers the king to safety to unburden his pieces."
    g8 = create_game(h8, fen=h8["FEN"], comment=c8)
    b8 = g8.board()
    n8, _ = add_san_move(g8, b8, "Kf8", "Heading toward g7 and f6.")
    n8, _ = add_san_move(n8, b8, "Rd1")
    n8, _ = add_san_move(n8, b8, "Ke7")
    n8, _ = add_san_move(n8, b8, "Rxd4")
    n8, _ = add_san_move(n8, b8, "exd4")
    n8, _ = add_san_move(n8, b8, "Nb5")
    n8, _ = add_san_move(n8, b8, "a6")
    theory_games.append(g8)

    # 13.09: Gligoric -- Smyslov, Zurich 1953 (13-9)
    # FEN: 8/p4pk1/1p2p3/4p2p/2PrP1n1/1PNR2P1/P3K3/8 b - - 11 1
    h9 = {
        "Event": "Chapter 13: Realizing a Material Advantage - Smyslov's Technique (Part 4)",
        "Site": "Zurich 1953", "Date": "2008.??.??", "Round": "13.09",
        "White": "S. Gligoric -- V. Smyslov", "Black": "Theory Example", "Result": "0-1",
        "FEN": "8/p4pk1/1p2p3/4p2p/2PrP1n1/1PNR2P1/P3K3/8 b - - 11 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "13", "Section": "Theory",
        "Topic": "Smyslov's Technique (Part 4)"
    }
    c9 = "The final technical stage: trading off White's active rook."
    g9 = create_game(h9, fen=h9["FEN"], comment=c9)
    b9 = g9.board()
    n9, _ = add_san_move(g9, b9, "Kf6", "Protecting the pawn and driving away White's pieces.")
    n9, _ = add_san_move(n9, b9, "Nb5")
    n9, _ = add_san_move(n9, b9, "Rxd3")
    n9, _ = add_san_move(n9, b9, "Kxd3")
    n9, _ = add_san_move(n9, b9, "a5", "Fixing the queenside pawns and winning with outside pawn advances.")
    theory_games.append(g9)

    return theory_games

def build_ch13_exercises(source_games=None):
    exercises = []

    # 13.E01: Ex 13-1 (2 points)
    fen1 = "8/2pb1p2/r2k2pp/8/1P1K1P2/P3R2P/4N1P1/8 w - - 0 1"
    h1 = {
        "Event": "Exercise 13-1: J. Capablanca -- V. Ragozin",
        "Site": "Moscow 1936", "Date": "2008.??.??", "Round": "13.E01",
        "White": "J. Capablanca -- V. Ragozin", "Black": "Exercise (2 points)",
        "Result": "1-0", "FEN": fen1, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "13", "Section": "Book Exercises", "Topic": "Exercise 13-1"
    }
    c1 = "Exercise 13-1 (2 points). White to move. Activate the queenside pawn majority!"
    g1 = create_game(h1, fen=fen1, comment=c1)
    b1 = g1.board()
    n1, _ = add_san_move(g1, b1, "Nc3", "2 points. Centralizing the knight and activating the queenside pawn majority.")

    # Candidate variation 1.g4
    b_g4 = g1.board().copy()
    add_san_move(g1, b_g4, "g4", "1 point. Playable on the kingside, but advancing on the queenside is more logical.")

    # Candidate variation 1.h4
    b_h4 = g1.board().copy()
    add_san_move(g1, b_h4, "h4", "1 point. Less focused than centralizing.")

    # Mainline
    n1, _ = add_san_move(n1, b1, "f5")
    n1, _ = add_san_move(n1, b1, "b5")

    # Defense sideline 2...Rxa3
    b_rxa3 = b1.copy()
    n_rxa3, _ = add_san_move(n1, b_rxa3, "Rxa3")
    n_rxa3, _ = add_san_move(n_rxa3, b_rxa3, "Ne4+")
    n_rxa3, _ = add_san_move(n_rxa3, b_rxa3, "fxe4")
    n_rxa3, _ = add_san_move(n_rxa3, b_rxa3, "Rxa3")
    n_rxa3, _ = add_san_move(n_rxa3, b_rxa3, "Bxb5")
    n_rxa3, _ = add_san_move(n_rxa3, b_rxa3, "Rg3")
    n_rxa3, _ = add_san_move(n_rxa3, b_rxa3, "c5+")
    n_rxa3, _ = add_san_move(n_rxa3, b_rxa3, "Kxe4")
    n_rxa3, _ = add_san_move(n_rxa3, b_rxa3, "Bc6+")
    add_san_move(n_rxa3, b_rxa3, "Kd3", "White wins decisive material (+-).")

    # Mainline continuation
    n1, _ = add_san_move(n1, b1, "Ra8")

    # Inaccurate push 3.a4
    b_a4 = b1.copy()
    n_a4, _ = add_san_move(n1, b_a4, "a4")
    add_san_move(n_a4, b_a4, "Be6", "Black coordinates defensively.")

    # Mainline continuation
    n1, _ = add_san_move(n1, b1, "Kc4")
    n1, _ = add_san_move(n1, b1, "Be6+")
    n1, _ = add_san_move(n1, b1, "Kb4")
    n1, _ = add_san_move(n1, b1, "c5+")
    n1, _ = add_san_move(n1, b1, "bxc6")
    n1, _ = add_san_move(n1, b1, "Bg8")
    n1, _ = add_san_move(n1, b1, "Nb5+")
    add_san_move(n1, b1, "Kxc6", "White retains a dominating advantage (+-).")
    exercises.append((g1, "ex13-1", "Exercise 13-1", "J. Capablanca -- V. Ragozin", fen1, r"\(\star\star\)"))

    # 13.E02: Ex 13-2 (2 points)
    fen2 = "8/8/6p1/pp1k1p1p/3p3P/1P4P1/P1R1KP2/3r4 b - - 0 1"
    h2 = {
        "Event": "Exercise 13-2: M. Glienke -- A. Yusupov",
        "Site": "Bremen 1998", "Date": "2008.??.??", "Round": "13.E02",
        "White": "M. Glienke -- A. Yusupov", "Black": "Exercise (2 points)",
        "Result": "0-1", "FEN": fen2, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "13", "Section": "Book Exercises", "Topic": "Exercise 13-2"
    }
    c2 = "Exercise 13-2 (2 points). Black to move. Force a winning pawn endgame!"
    g2 = create_game(h2, fen=fen2, comment=c2)
    b2 = g2.board()
    n2, _ = add_san_move(g2, b2, "d3+", "1 point. Forcing a liquidation into a trivially won king-and-pawn ending (-+).")

    # Inaccurate try 1...Rg1
    b_rg1 = g2.board().copy()
    n_rg1, _ = add_san_move(g2, b_rg1, "Rg1")
    add_san_move(n_rg1, b_rg1, "Kd3", "White centralizes the king and resists.")

    # Inaccurate try 1...Rb1
    b_rb1 = g2.board().copy()
    n_rb1, _ = add_san_move(g2, b_rb1, "Rb1")
    add_san_move(n_rb1, b_rb1, "Kd3", "White's king reaches the center.")

    # Mainline continuation
    n2, _ = add_san_move(n2, b2, "Kxd1")
    n2, _ = add_san_move(n2, b2, "dxc2+")
    n2, _ = add_san_move(n2, b2, "Kxc2")
    n2, _ = add_san_move(n2, b2, "Ke4")
    n2, _ = add_san_move(n2, b2, "Kd2")
    n2, _ = add_san_move(n2, b2, "Kf3")
    n2, _ = add_san_move(n2, b2, "Ke1")
    n2, _ = add_san_move(n2, b2, "f4", "1 point. Breaching White's pawn structure (-+).")
    n2, _ = add_san_move(n2, b2, "gxf4")
    n2, _ = add_san_move(n2, b2, "Kxf4")
    n2, _ = add_san_move(n2, b2, "Ke2")
    n2, _ = add_san_move(n2, b2, "Kg4")
    n2, _ = add_san_move(n2, b2, "Ke3")
    n2, _ = add_san_move(n2, b2, "Kxh4")
    n2, _ = add_san_move(n2, b2, "Kf4")
    n2, _ = add_san_move(n2, b2, "Kh3")
    n2, _ = add_san_move(n2, b2, "Kg5")
    n2, _ = add_san_move(n2, b2, "Kg2")
    n2, _ = add_san_move(n2, b2, "f4")
    n2, _ = add_san_move(n2, b2, "Kg3")
    n2, _ = add_san_move(n2, b2, "Kxg6")
    n2, _ = add_san_move(n2, b2, "Kxf4")
    n2, _ = add_san_move(n2, b2, "Kxh5")
    n2, _ = add_san_move(n2, b2, "Ke3")
    n2, _ = add_san_move(n2, b2, "Kg5")
    n2, _ = add_san_move(n2, b2, "Kd3")
    n2, _ = add_san_move(n2, b2, "Kf5")
    n2, _ = add_san_move(n2, b2, "Kc3")
    n2, _ = add_san_move(n2, b2, "Ke5")
    n2, _ = add_san_move(n2, b2, "b4")
    n2, _ = add_san_move(n2, b2, "Kd5")
    add_san_move(n2, b2, "Kb2", "Black easily collects the remaining pawns and wins (-+).")
    exercises.append((g2, "ex13-2", "Exercise 13-2", "M. Glienke -- A. Yusupov", fen2, r"\(\star\star\)"))

    # 13.E03: Ex 13-3 (2 points)
    fen3 = "7k/6p1/7p/4RN1r/5K2/6P1/8/8 w - - 0 1"
    h3 = {
        "Event": "Exercise 13-3: A. Yusupov -- N. Short",
        "Site": "Linares 1992", "Date": "2008.??.??", "Round": "13.E03",
        "White": "A. Yusupov -- N. Short", "Black": "Exercise (2 points)",
        "Result": "1-0", "FEN": fen3, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "13", "Section": "Book Exercises", "Topic": "Exercise 13-3"
    }
    c3 = "Exercise 13-3 (2 points). White to move. Force the correct piece exchange!"
    g3 = create_game(h3, fen=fen3, comment=c3)
    b3 = g3.board()
    n3, _ = add_san_move(g3, b3, "Nh4", "2 points. Forcing an advantageous exchange of pieces while retaining the winning pawns (+-).")

    # Variation B: 1...g5+
    b_g5 = b3.copy()
    n_g5, _ = add_san_move(n3, b_g5, "g5+")
    add_san_move(n_g5, b_g5, "Kg4", "White's king steps forward with a decisive win (+-).")

    # Variation A: 1...Rxe5
    b_rxe5 = b3.copy()
    n_a, _ = add_san_move(n3, b_rxe5, "Rxe5")
    n_a, _ = add_san_move(n_a, b_rxe5, "Kxe5")

    # Sub-variation 2...Kh7
    b_kh7 = b_rxe5.copy()
    n_kh7, _ = add_san_move(n_a, b_kh7, "Kh7")
    n_kh7, _ = add_san_move(n_kh7, b_kh7, "Kf5")
    n_kh7, _ = add_san_move(n_kh7, b_kh7, "Kg8")
    n_kh7, _ = add_san_move(n_kh7, b_kh7, "Kg6")
    n_kh7, _ = add_san_move(n_kh7, b_kh7, "Kf8")
    add_san_move(n_kh7, b_kh7, "Nf5", "White wins easily (+-).")

    # Main branch of Variation A
    n_a, _ = add_san_move(n_a, b_rxe5, "g5")
    n_a, _ = add_san_move(n_a, b_rxe5, "Nf3")
    n_a, _ = add_san_move(n_a, b_rxe5, "Kg7")
    n_a, _ = add_san_move(n_a, b_rxe5, "Kf5")
    n_a, _ = add_san_move(n_a, b_rxe5, "Kf7")
    n_a, _ = add_san_move(n_a, b_rxe5, "g4")
    n_a, _ = add_san_move(n_a, b_rxe5, "Kg7")

    # Sub-variation 6.Nxg5
    b_nxg5 = b_rxe5.copy()
    add_san_move(n_a, b_nxg5, "Nxg5", "Winning the pawn directly (+-).")

    # Main continuation
    n_a, _ = add_san_move(n_a, b_rxe5, "Nd4")
    n_a, _ = add_san_move(n_a, b_rxe5, "Kf7")
    n_a, _ = add_san_move(n_a, b_rxe5, "Ne2")
    n_a, _ = add_san_move(n_a, b_rxe5, "Kg7")
    n_a, _ = add_san_move(n_a, b_rxe5, "Ng3")
    n_a, _ = add_san_move(n_a, b_rxe5, "Kf7")
    add_san_move(n_a, b_rxe5, "Nh5", "White completely dominates the board (+-).")
    exercises.append((g3, "ex13-3", "Exercise 13-3", "A. Yusupov -- N. Short", fen3, r"\(\star\star\)"))

    # 13.E04: Ex 13-4 (1 point)
    fen4 = "3r3k/7p/1pr2b2/p2p4/8/P6Q/1P5P/5R1K w - - 0 1"
    h4 = {
        "Event": "Exercise 13-4: A. Yusupov -- N. Short",
        "Site": "Dubai 1986", "Date": "2008.??.??", "Round": "13.E04",
        "White": "A. Yusupov -- N. Short", "Black": "Exercise (1 point)",
        "Result": "1-0", "FEN": fen4, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "13", "Section": "Book Exercises", "Topic": "Exercise 13-4"
    }
    c4 = "Exercise 13-4 (1 point). White to move. Find the paralyzing queen move!"
    g4 = create_game(h4, fen=fen4, comment=c4)
    b4 = g4.board()
    add_san_move(g4, b4, "Qh6", "1 point. Complete paralysis of Black's pieces leaves them helpless against dual threats (+-).")
    exercises.append((g4, "ex13-4", "Exercise 13-4", "A. Yusupov -- N. Short", fen4, r"\(\star\)"))

    # 13.E05: Ex 13-5 (2 points)
    fen5 = "7k/1b5p/2q3p1/5p2/2P4P/8/1P3Q2/2R3K1 w - - 0 1"
    h5 = {
        "Event": "Exercise 13-5: Zhuravlev",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "13.E05",
        "White": "Zhuravlev", "Black": "Exercise (2 points)",
        "Result": "1-0", "FEN": fen5, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "13", "Section": "Book Exercises", "Topic": "Exercise 13-5"
    }
    c5 = "Exercise 13-5 (2 points). White to move. Return material to stifle counterplay!"
    g5 = create_game(h5, fen=fen5, comment=c5)
    b5 = g5.board()
    n5, _ = add_san_move(g5, b5, "Qd4+")
    n5, _ = add_san_move(n5, b5, "Kg8")
    n5, _ = add_san_move(n5, b5, "Qd5+", "2 points. Returning material to simplify into an easily converted endgame (+-).")
    n5, _ = add_san_move(n5, b5, "Qxd5")
    n5, _ = add_san_move(n5, b5, "cxd5")
    n5, _ = add_san_move(n5, b5, "Bxd5")
    n5, _ = add_san_move(n5, b5, "b4")
    n5, _ = add_san_move(n5, b5, "Kf8")
    n5, _ = add_san_move(n5, b5, "b5")
    n5, _ = add_san_move(n5, b5, "Ke7")
    n5, _ = add_san_move(n5, b5, "b6")

    # Sideline 6...Kd6
    b_kd6_6 = b5.copy()
    n_kd6_6, _ = add_san_move(n5, b_kd6_6, "Kd6")
    n_kd6_6, _ = add_san_move(n_kd6_6, b_kd6_6, "Rd1")
    n_kd6_6, _ = add_san_move(n_kd6_6, b_kd6_6, "Kc6")
    add_san_move(n_kd6_6, b_kd6_6, "Rxd5", "Decisive pin tactic winning the piece (+-).")

    # Mainline
    n5, _ = add_san_move(n5, b5, "Ke6")
    n5, _ = add_san_move(n5, b5, "Rc7")

    # Sideline 7...Kd6
    b_kd6_7 = b5.copy()
    n_kd6_7, _ = add_san_move(n5, b_kd6_7, "Kd6")
    n_kd6_7, _ = add_san_move(n_kd6_7, b_kd6_7, "Rxh7")
    n_kd6_7, _ = add_san_move(n_kd6_7, b_kd6_7, "Kc6")
    add_san_move(n_kd6_7, b_kd6_7, "b7", "The passed pawn queens (+-).")

    # Mainline
    n5, _ = add_san_move(n5, b5, "h6")
    n5, _ = add_san_move(n5, b5, "b7")
    n5, _ = add_san_move(n5, b5, "Bxb7")
    n5, _ = add_san_move(n5, b5, "Rxb7")
    n5, _ = add_san_move(n5, b5, "Ke5")
    n5, _ = add_san_move(n5, b5, "Rb6")
    n5, _ = add_san_move(n5, b5, "g5")
    n5, _ = add_san_move(n5, b5, "Rxh6")
    n5, _ = add_san_move(n5, b5, "gxh4")
    add_san_move(n5, b5, "Rxh4", "White wins with an extra rook (+-).")
    exercises.append((g5, "ex13-5", "Exercise 13-5", "Zhuravlev", fen5, r"\(\star\star\)"))

    # 13.E06: Ex 13-6 (2 points)
    fen6 = "r5b1/8/2k3pp/1N3p2/1K3P2/P3R2P/6P1/8 w - - 0 1"
    h6 = {
        "Event": "Exercise 13-6: J. Capablanca -- V. Ragozin",
        "Site": "Moscow 1936", "Date": "2008.??.??", "Round": "13.E06",
        "White": "J. Capablanca -- V. Ragozin", "Black": "Exercise (2 points)",
        "Result": "1-0", "FEN": fen6, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "13", "Section": "Book Exercises", "Topic": "Exercise 13-6"
    }
    c6 = "Exercise 13-6 (2 points). White to move. Apply the principle of two weaknesses!"
    g6 = create_game(h6, fen=fen6, comment=c6)
    b6 = g6.board()
    n6, _ = add_san_move(g6, b6, "Rd3", "2 points. Invoking the principle of two weaknesses by attacking the kingside pawns (+-).")
    n6, _ = add_san_move(n6, b6, "g5")
    n6, _ = add_san_move(n6, b6, "Rd6+")
    n6, _ = add_san_move(n6, b6, "Kb7")

    # Inaccurate try 3.Rxh6
    b_rxh6 = b6.copy()
    n_rxh6, _ = add_san_move(n6, b_rxh6, "Rxh6")
    n_rxh6, _ = add_san_move(n_rxh6, b_rxh6, "gxf4")
    add_san_move(n_rxh6, b_rxh6, "Rf6", "Less precise than the game continuation.")

    # Mainline
    n6, _ = add_san_move(n6, b6, "fxg5")
    n6, _ = add_san_move(n6, b6, "hxg5")
    n6, _ = add_san_move(n6, b6, "Rg6")
    n6, _ = add_san_move(n6, b6, "Rf8")
    add_san_move(n6, b6, "Rxg5", "White wins a second pawn and converts easily (+-).")
    exercises.append((g6, "ex13-6", "Exercise 13-6", "J. Capablanca -- V. Ragozin", fen6, r"\(\star\star\)"))

    # 13.E07: Ex 13-7 (1 point)
    fen7 = "8/k1q2p1p/8/1QN5/8/8/P4PPP/4b1K1 w - - 0 1"
    h7 = {
        "Event": "Exercise 13-7: A. Yusupov -- G. Timoschenko",
        "Site": "Ashkhabad 1978", "Date": "2008.??.??", "Round": "13.E07",
        "White": "A. Yusupov -- G. Timoschenko", "Black": "Exercise (1 point)",
        "Result": "1-0", "FEN": fen7, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "13", "Section": "Book Exercises", "Topic": "Exercise 13-7"
    }
    c7 = "Exercise 13-7 (1 point). White to move. Force the winning simplification!"
    g7 = create_game(h7, fen=fen7, comment=c7)
    b7 = g7.board()
    n7, _ = add_san_move(g7, b7, "Qd7", "1 point. Forcing a queen trade into a completely won ending (+-).")
    n7, _ = add_san_move(n7, b7, "Kb6")
    n7, _ = add_san_move(n7, b7, "Qxc7+")
    n7, _ = add_san_move(n7, b7, "Kxc7")
    n7, _ = add_san_move(n7, b7, "Kf1")
    n7, _ = add_san_move(n7, b7, "Ba5")
    n7, _ = add_san_move(n7, b7, "Ke2")
    n7, _ = add_san_move(n7, b7, "Kc6")
    n7, _ = add_san_move(n7, b7, "Ne4")
    n7, _ = add_san_move(n7, b7, "Bd8")
    n7, _ = add_san_move(n7, b7, "f4")
    n7, _ = add_san_move(n7, b7, "h6")
    n7, _ = add_san_move(n7, b7, "g4")
    n7, _ = add_san_move(n7, b7, "Kd5")
    n7, _ = add_san_move(n7, b7, "Ng3")
    n7, _ = add_san_move(n7, b7, "Bf6")
    n7, _ = add_san_move(n7, b7, "Kf3")
    n7, _ = add_san_move(n7, b7, "Ke6")
    n7, _ = add_san_move(n7, b7, "Ke4")
    n7, _ = add_san_move(n7, b7, "Bc3")
    n7, _ = add_san_move(n7, b7, "Nf5")
    n7, _ = add_san_move(n7, b7, "h5")
    n7, _ = add_san_move(n7, b7, "gxh5")
    n7, _ = add_san_move(n7, b7, "Kf6")
    n7, _ = add_san_move(n7, b7, "Ne3")
    n7, _ = add_san_move(n7, b7, "Kg7")
    n7, _ = add_san_move(n7, b7, "Ng4")
    n7, _ = add_san_move(n7, b7, "Ba5")
    add_san_move(n7, b7, "f5", "White's kingside pawns advance decisively (+-).")
    exercises.append((g7, "ex13-7", "Exercise 13-7", "A. Yusupov -- G. Timoschenko", fen7, r"\(\star\)"))

    # 13.E08: Ex 13-8 (2 points)
    fen8 = "8/5p2/4p1p1/3nP1Nk/pr3P2/R2K2P1/8/8 b - - 0 1"
    h8 = {
        "Event": "Exercise 13-8: B. Smith -- A. Yusupov",
        "Site": "Cherry Hill 2002", "Date": "2008.??.??", "Round": "13.E08",
        "White": "B. Smith -- A. Yusupov", "Black": "Exercise (2 points)",
        "Result": "0-1", "FEN": fen8, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "13", "Section": "Book Exercises", "Topic": "Exercise 13-8"
    }
    c8 = "Exercise 13-8 (2 points). Black to move. Find the decisive knight sacrifice!"
    g8 = create_game(h8, fen=fen8, comment=c8)
    b8 = g8.board()
    n8, _ = add_san_move(g8, b8, "Nxf4+", "2 points. Decisive knight sacrifice winning the rook endgame (-+).")

    # Inaccurate try 1...Kg4
    b_kg4 = g8.board().copy()
    n_kg4, _ = add_san_move(g8, b_kg4, "Kg4")
    add_san_move(n_kg4, b_kg4, "Kd2", "1 point. Less forceful, allowing White to reorganize.")

    # Inaccurate liquidation 1...Rb3+
    b_rb3 = g8.board().copy()
    n_rb3, _ = add_san_move(g8, b_rb3, "Rb3+")
    n_rb3, _ = add_san_move(n_rb3, b_rb3, "Rxb3")
    n_rb3, _ = add_san_move(n_rb3, b_rb3, "axb3")
    add_san_move(n_rb3, b_rb3, "Nxf7", "White retains defensive drawing chances due to reduced material.")

    # Mainline
    n8, _ = add_san_move(n8, b8, "gxf4")
    n8, _ = add_san_move(n8, b8, "Rxf4")

    # Resignation refutation 3.Nh3
    b_nh3 = b8.copy()
    n_nh3, _ = add_san_move(n8, b_nh3, "Nh3")
    n_nh3, _ = add_san_move(n_nh3, b_nh3, "Rf3+")
    n_nh3, _ = add_san_move(n_nh3, b_nh3, "Ke2")
    add_san_move(n_nh3, b_nh3, "Rxh3", "Black remains a clear rook ahead (-+).")
    exercises.append((g8, "ex13-8", "Exercise 13-8", "B. Smith -- A. Yusupov", fen8, r"\(\star\star\)"))

    # 13.E09: Ex 13-9 (2 points)
    fen9 = "8/5Rbk/4p3/3pP2P/1P5p/3r4/3n4/6RK b - - 0 1"
    h9 = {
        "Event": "Exercise 13-9: D. Pirrot -- A. Yusupov",
        "Site": "Saarbrücken 2002", "Date": "2008.??.??", "Round": "13.E09",
        "White": "D. Pirrot -- A. Yusupov", "Black": "Exercise (2 points)",
        "Result": "0-1", "FEN": fen9, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "13", "Section": "Book Exercises", "Topic": "Exercise 13-9"
    }
    c9 = "Exercise 13-9 (2 points). Black to move. Eliminate counterplay through forced trades!"
    g9 = create_game(h9, fen=fen9, comment=c9)
    b9 = g9.board()
    n9, _ = add_san_move(g9, b9, "Rh3+", "2 points. Forcing the exchange of rooks to extinguish all counterplay (-+).")

    # Less forcing 1...Rg3
    b_rg3 = g9.board().copy()
    n_rg3, _ = add_san_move(g9, b_rg3, "Rg3")
    add_san_move(n_rg3, b_rg3, "Rxg3", "1 point. Less forcing than checking the king.")

    # Mainline
    n9, _ = add_san_move(n9, b9, "Kg2")
    n9, _ = add_san_move(n9, b9, "Rg3+")
    n9, _ = add_san_move(n9, b9, "Kh1")
    n9, _ = add_san_move(n9, b9, "Rxg1+")
    n9, _ = add_san_move(n9, b9, "Kxg1")
    n9, _ = add_san_move(n9, b9, "Kh6")
    n9, _ = add_san_move(n9, b9, "b5")
    n9, _ = add_san_move(n9, b9, "Bxe5")

    # Sub-variation 6.Kg2
    b_kg2 = b9.copy()
    n_kg2, _ = add_san_move(n9, b_kg2, "Kg2")
    n_kg2, _ = add_san_move(n_kg2, b_kg2, "Ne4")
    n_kg2, _ = add_san_move(n_kg2, b_kg2, "Re7")
    n_kg2, _ = add_san_move(n_kg2, b_kg2, "Ng5")
    n_kg2, _ = add_san_move(n_kg2, b_kg2, "b6")
    n_kg2, _ = add_san_move(n_kg2, b_kg2, "Kxh5")
    n_kg2, _ = add_san_move(n_kg2, b_kg2, "b7")
    n_kg2, _ = add_san_move(n_kg2, b_kg2, "h3+")
    n_kg2, _ = add_san_move(n_kg2, b_kg2, "Kg1")
    n_kg2, _ = add_san_move(n_kg2, b_kg2, "Kg4")
    n_kg2, _ = add_san_move(n_kg2, b_kg2, "Re8")
    n_kg2, _ = add_san_move(n_kg2, b_kg2, "d4")
    n_kg2, _ = add_san_move(n_kg2, b_kg2, "b8=Q")
    n_kg2, _ = add_san_move(n_kg2, b_kg2, "Bxb8")
    n_kg2, _ = add_san_move(n_kg2, b_kg2, "Rxb8")
    add_san_move(n_kg2, b_kg2, "e5", "Black wins easily with connected passed pawns (-+).")

    # Mainline continuation
    n9, _ = add_san_move(n9, b9, "b6")
    n9, _ = add_san_move(n9, b9, "Bd4+")
    n9, _ = add_san_move(n9, b9, "Kg2")
    n9, _ = add_san_move(n9, b9, "Bxb6")
    n9, _ = add_san_move(n9, b9, "Rf6+")
    n9, _ = add_san_move(n9, b9, "Kxh5")
    n9, _ = add_san_move(n9, b9, "Rxe6")
    add_san_move(n9, b9, "Nc4", "Black secures a decisive knight and passed pawns (-+).")
    exercises.append((g9, "ex13-9", "Exercise 13-9", "D. Pirrot -- A. Yusupov", fen9, r"\(\star\star\)"))

    # 13.E10: Ex 13-10 (2 points)
    fen10 = "4Q3/4p1k1/4Pb2/5Pp1/8/5qNK/5P2/8 w - - 0 1"
    h10 = {
        "Event": "Exercise 13-10: A. Yusupov -- I. Nemet",
        "Site": "Swiss Team Ch 2001", "Date": "2008.??.??", "Round": "13.E10",
        "White": "A. Yusupov -- I. Nemet", "Black": "Exercise (2 points)",
        "Result": "1-0", "FEN": fen10, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "13", "Section": "Book Exercises", "Topic": "Exercise 13-10"
    }
    c10 = "Exercise 13-10 (2 points). White to move. Force the queen exchange!"
    g10 = create_game(h10, fen=fen10, comment=c10)
    b10 = g10.board()
    n10, _ = add_san_move(g10, b10, "Qg6+", "1 point. Forcing the trade of queens (+-).")

    # Candidate 1.Qf7+
    b_qf7 = g10.board().copy()
    n_qf7, _ = add_san_move(g10, b_qf7, "Qf7+", "1 point. Equally decisive transposition.")
    n_qf7, _ = add_san_move(n_qf7, b_qf7, "Kh8")
    add_san_move(n_qf7, b_qf7, "Qh5+", "Transposing to the queen exchange (+-).")

    # Mainline continuation
    n10, _ = add_san_move(n10, b10, "Kh8")
    n10, _ = add_san_move(n10, b10, "Qh5+", "1 point.")
    n10, _ = add_san_move(n10, b10, "Qxh5+")
    n10, _ = add_san_move(n10, b10, "Nxh5")
    n10, _ = add_san_move(n10, b10, "Bd4")
    add_san_move(n10, b10, "f6", "White's advanced pawn guarantees victory (+-).")
    exercises.append((g10, "ex13-10", "Exercise 13-10", "A. Yusupov -- I. Nemet", fen10, r"\(\star\star\)"))

    # 13.E11: Ex 13-11 (1 point)
    fen11 = "4b1k1/1p3p1p/2r1pp2/p7/1P6/P7/B1n2PPP/2R1R1K1 w - - 0 1"
    h11 = {
        "Event": "Exercise 13-11: A. Yusupov -- E. Lobron",
        "Site": "Stockholm 2003", "Date": "2008.??.??", "Round": "13.E11",
        "White": "A. Yusupov -- E. Lobron", "Black": "Exercise (1 point)",
        "Result": "1-0", "FEN": fen11, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "13", "Section": "Book Exercises", "Topic": "Exercise 13-11"
    }
    c11 = "Exercise 13-11 (1 point). White to move. Dislodge the rook and trap the knight!"
    g11 = create_game(h11, fen=fen11, comment=c11)
    b11 = g11.board()

    # Flawed try 1.Re4
    b_re4 = g11.board().copy()
    n_re4, _ = add_san_move(g11, b_re4, "Re4", "Premature move allowing counterplay.")
    n_re4, _ = add_san_move(n_re4, b_re4, "axb4")
    n_re4, _ = add_san_move(n_re4, b_re4, "axb4")
    add_san_move(n_re4, b_re4, "Nxb4", "Black wins back material.")

    # Mainline 1.b5
    n11, _ = add_san_move(g11, b11, "b5", "1 point. Driving the black rook away from its active outpost (+-).")

    # Sideline 1...Rc7
    b_rc7 = b11.copy()
    n_rc7, _ = add_san_move(n11, b_rc7, "Rc7")
    n_rc7, _ = add_san_move(n_rc7, b_rc7, "Bb1")
    n_rc7, _ = add_san_move(n_rc7, b_rc7, "Nxe1")
    n_rc7, _ = add_san_move(n_rc7, b_rc7, "Rxc7")
    n_rc7, _ = add_san_move(n_rc7, b_rc7, "Bxb5")
    add_san_move(n_rc7, b_rc7, "Rc3", "White wins a piece (+-).")

    # Mainline 1...Rc3
    n11, _ = add_san_move(n11, b11, "Rc3")

    # Inaccurate try 2.Re2
    b_re2 = b11.copy()
    n_re2, _ = add_san_move(n11, b_re2, "Re2")
    add_san_move(n_re2, b_re2, "Nd4", "Black finds tactical counterplay.")

    # Mainline 2.Bb1
    n11, _ = add_san_move(n11, b11, "Bb1", "Trapping the knight against the back rank (+-).")

    # Resignation refutation 2...Nxe1
    b_res = b11.copy()
    n_res, _ = add_san_move(n11, b_res, "Nxe1")
    n_res, _ = add_san_move(n_res, b_res, "Rxc3")
    n_res, _ = add_san_move(n_res, b_res, "Bxb5")
    add_san_move(n_res, b_res, "Re3", "White wins a clean minor piece (+-).")
    exercises.append((g11, "ex13-11", "Exercise 13-11", "A. Yusupov -- E. Lobron", fen11, r"\(\star\)"))

    # 13.E12: Ex 13-12 (2 points)
    fen12 = "8/8/8/8/1R1P4/2P2kb1/7r/6K1 b - - 0 1"
    h12 = {
        "Event": "Exercise 13-12: S. Djuric -- A. Yusupov",
        "Site": "Sarajevo 1984", "Date": "2008.??.??", "Round": "13.E12",
        "White": "S. Djuric -- A. Yusupov", "Black": "Exercise (2 points)",
        "Result": "0-1", "FEN": fen12, "SetUp": "1", "Annotator": "Chess Analysis",
        "Chapter": "13", "Section": "Book Exercises", "Topic": "Exercise 13-12"
    }
    c12 = "Exercise 13-12 (2 points). Black to move. Create unstoppable mating threats!"
    g12 = create_game(h12, fen=fen12, comment=c12)
    b12 = g12.board()
    n12, _ = add_san_move(g12, b12, "Rh8", "1 point. Setting up unstoppable mating threats with the bishop and rook (-+).")

    # Equally strong try 1...Rh7
    b_rh7 = g12.board().copy()
    add_san_move(g12, b_rh7, "Rh7", "Equally effective winning continuation.")

    # Mainline continuation
    n12, _ = add_san_move(n12, b12, "Rb2")

    # Alternative try 2...Ra8
    b_ra8 = b12.copy()
    add_san_move(n12, b_ra8, "Ra8", "Just as strong and decisive (-+).")

    # Mainline 2...Re8
    n12, _ = add_san_move(n12, b12, "Re8", "1 point. Penetrating along the open file with decisive mating threats.")

    # Resignation refutation 3.Rb1
    b_mate = b12.copy()
    n_mate, _ = add_san_move(n12, b_mate, "Rb1")
    n_mate, _ = add_san_move(n_mate, b_mate, "Bf2+")
    n_mate, _ = add_san_move(n_mate, b_mate, "Kf1")
    n_mate, _ = add_san_move(n_mate, b_mate, "Rh8")
    n_mate, _ = add_san_move(n_mate, b_mate, "d5")
    add_san_move(n_mate, b_mate, "Rh1#", "Checkmate on the back rank!")
    exercises.append((g12, "ex13-12", "Exercise 13-12", "S. Djuric -- A. Yusupov", fen12, r"\(\star\star\)"))

    return exercises

def main():
    print("Loading source games for Chapter 13...")
    source_games = load_source_games()
    print(f"Found {len(source_games)} source games.")

    theory_games = build_ch13_theory()
    print(f"Built {len(theory_games)} theory games.")

    book_ex_tuples = build_ch13_exercises(source_games)
    book_ex_games = [t[0] for t in book_ex_tuples]
    print(f"Built {len(book_ex_games)} book exercise games.")

    lic_json = "chapters/yusupov_fundamentals_1/Chapter13_Realizing_a_material_advantage/lichess_exercises.json"
    lichess_games = process_lichess_exercises(lic_json, 13, "Realizing a Material Advantage")
    print(f"Built {len(lichess_games)} lichess exercise games.")

    all_games = theory_games + book_ex_games + lichess_games
    print(f"Total Chapter 13 games: {len(all_games)}")

    for g in all_games:
        warnings = check_unparsed_moves_in_comments(g)
        if warnings:
            print(f"Warning in {g.headers.get('Event')}: {warnings}")

    ch_dir = "chapters/yusupov_fundamentals_1/Chapter13_Realizing_a_material_advantage"
    pgn_db = "PGN Database/yusupov_fundamentals_1"
    mod_db = os.path.join(pgn_db, "modules")

    os.makedirs(ch_dir, exist_ok=True)
    os.makedirs(mod_db, exist_ok=True)

    ch_pgn_path = os.path.join(ch_dir, "Chapter13_Realizing_a_material_advantage.pgn")
    save_pgn_file(all_games, ch_pgn_path)
    print(f"Saved: {ch_pgn_path}")

    db_pgn_path = os.path.join(pgn_db, "Chapter13_Realizing_a_material_advantage.pgn")
    save_pgn_file(all_games, db_pgn_path)
    print(f"Saved: {db_pgn_path}")

    th_path = os.path.join(mod_db, "Chapter13_Theory.pgn")
    save_pgn_file(theory_games, th_path)
    print(f"Saved: {th_path}")

    bk_path = os.path.join(mod_db, "Chapter13_Book_Exercises.pgn")
    save_pgn_file(book_ex_games, bk_path)
    print(f"Saved: {bk_path}")

    lic_path = os.path.join(mod_db, "Chapter13_Lichess_Exercises.pgn")
    save_pgn_file(lichess_games, lic_path)
    print(f"Saved: {lic_path}")

    ini_path = os.path.join(pgn_db, "Chapter13_Realizing_a_material_advantage.ini")
    with open(ini_path, "w", encoding="utf-8") as f:
        f.write("[InternetShortcut]\n")
        f.write(f"URL=file:///{os.path.abspath(db_pgn_path).replace(os.sep, '/')}\n")
    print(f"Saved: {ini_path}")

    diagrams = {}
    theory_diagrams_meta = [
        ("13-1", "Chapter 13: Realizing a Material Advantage - Simplification (Example 1)", "1r2r1k1/p4pp1/2p4p/2R1P3/4N2q/7P/P5P1/1B3QK1 w - - 0 1", "White", "Theory Example", "Simplification (Example 1)"),
        ("13-2", "Chapter 13: Realizing a Material Advantage - Trading Queens (Part 1)", "r3r1k1/Bbp2ppn/3b3p/7q/Q3P3/P1N2N1P/1P3PP1/R3R1K1 w - - 0 1", "White", "J. Capablanca -- V. Ragozin", "Trading Queens (Part 1)"),
        ("13-3", "Chapter 13: Realizing a Material Advantage - Restricting Counterplay (Part 2)", "5k2/r1p2pp1/4b2p/8/8/P4N1P/1P3PP1/2R3K1 w - - 0 1", "White", "J. Capablanca -- V. Ragozin", "Restricting Counterplay (Part 2)"),
        ("13-4", "Chapter 13: Realizing a Material Advantage - Retaining Pawns in Endgames", "8/2R2pk1/6p1/8/2B1K1P1/8/5r2/8 w - - 0 1", "White", "Theoretical Endgame", "Retaining Pawns in Endgames"),
        ("13-5", "Chapter 13: Realizing a Material Advantage - Returning Material to Defuse Threats", "4Q3/5p1k/p2p2pb/5r1N/2P1B3/7P/P3RPK1/1r2n3 w - - 0 1", "White", "A. Yusupov -- A. Shirov", "Returning Material to Defuse Threats"),
        ("13-6", "Chapter 13: Realizing a Material Advantage - Smyslov's Technique (Part 1)", "2r2rk1/p4ppp/1p2pn2/4p3/2P1P3/1PN3P1/P2R1PK1/R7 b - - 0 1", "Black", "S. Gligoric -- V. Smyslov", "Smyslov's Technique (Part 1)"),
        ("13-7", "Chapter 13: Realizing a Material Advantage - Smyslov's Technique (Part 2)", "2r5/p3kppp/1p2pn2/4p3/2P1P3/1PN2PP1/P2R1K2/8 b - - 2 1", "Black", "S. Gligoric -- V. Smyslov", "Smyslov's Technique (Part 2)"),
        ("13-8", "Chapter 13: Realizing a Material Advantage - Smyslov's Technique (Part 3)", "8/p3kp2/1p2p3/4p2p/2PrP1n1/1PN3P1/P3K3/5R2 b - - 7 1", "Black", "S. Gligoric -- V. Smyslov", "Smyslov's Technique (Part 3)"),
        ("13-9", "Chapter 13: Realizing a Material Advantage - Smyslov's Technique (Part 4)", "8/p4pk1/1p2p3/4p2p/2PrP1n1/1PNR2P1/P3K3/8 b - - 11 1", "Black", "S. Gligoric -- V. Smyslov", "Smyslov's Technique (Part 4)"),
    ]
    for diag_id, title, fen, to_move, src, cap in theory_diagrams_meta:
        diagrams[diag_id] = {
            "title": title,
            "fen": fen,
            "to_move": to_move,
            "source": src,
            "caption": cap
        }

    for g, diag_id, title, white_hdr, fen, stars in book_ex_tuples:
        board = chess.Board(fen)
        to_move = "White" if board.turn == chess.WHITE else "Black"
        diagrams[diag_id] = {
            "title": f"Chapter 13: Realizing a Material Advantage - {title}",
            "fen": fen,
            "to_move": to_move,
            "source": white_hdr,
            "caption": title
        }

    with open(lic_json, "r", encoding="utf-8") as f:
        lic_data = json.load(f)
    for idx, p in enumerate(lic_data, 1):
        diagrams[f"lic-{idx}"] = {
            "title": f"Chapter 13: Realizing a Material Advantage - Lichess Exercise {idx:02d}",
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
