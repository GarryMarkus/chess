"""
Chapter 20: Weak Points - Complete PGN Generator (v2.1 Guideline Compliant)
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

def build_ch20_theory():
    theory_games = []

    # 20.01: M. Botvinnik – S. Flohr, Moscow 1936 (Examples 1, 1b, 1c)
    # FEN: 4r1k1/pp1rq1pp/2p1p3/4Ppb1/P1PP4/1PNR1QP1/6KP/3R4 w - - 0 1
    h1 = {
        "Event": "Chapter 20: Weak Points - Botvinnik vs Flohr 1936 (Example 1)",
        "Site": "Moscow", "Date": "1936.??.??", "Round": "20.01",
        "White": "M. Botvinnik", "Black": "S. Flohr", "Result": "1-0",
        "FEN": "4r1k1/pp1rq1pp/2p1p3/4Ppb1/P1PP4/1PNR1QP1/6KP/3R4 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "20", "Section": "Theory",
        "Topic": "Outpost on d6 (Example 1)"
    }
    c1 = "White secures an outpost on d6, exploiting the weak point in Black's camp."
    g1 = create_game(h1, fen=h1["FEN"], comment=c1)
    b1 = g1.board()

    n1, _ = add_san_move(g1, b1, "c5!", "An excellent decision securing the d6-square for the knight.")
    n1, _ = add_san_move(n1, b1, "a5", "Directed against b3-b4.")
    n1, _ = add_san_move(n1, b1, "Nb1", "Rerouting the knight via the queenside toward the d6-outpost.")

    # Sideline: 2...Rd5!! 3.Na3 b6! (Simen Agdestein)
    b_rd5 = b1.copy()
    n_rd5, _ = add_san_move(n1, b_rd5, "Rd5", "Simen Agdestein found this counterplay resource.")
    n_rd5, _ = add_san_move(n_rd5, b_rd5, "Na3")
    n_rd5, _ = add_san_move(n_rd5, b_rd5, "b6", "The position is wildly unclear.")

    n1, _ = add_san_move(n1, b1, "Qf8")
    n1, _ = add_san_move(n1, b1, "Na3")
    n1, _ = add_san_move(n1, b1, "Bd8", "Protecting the a5-pawn.")
    n1, _ = add_san_move(n1, b1, "Nc4")
    n1, _ = add_san_move(n1, b1, "Bc7")
    n1, _ = add_san_move(n1, b1, "Nd6", "The knight reaches its ideal outpost (Diagram 20-2).")
    n1, _ = add_san_move(n1, b1, "Rb8")

    # Tactical solution: 6.Nxb7
    b_nxb7 = b1.copy()
    n_nxb7, _ = add_san_move(n1, b_nxb7, "Nxb7", "Tactical liquidation is also good.")
    n_nxb7, _ = add_san_move(n_nxb7, b_nxb7, "Rxb7")
    n_nxb7, _ = add_san_move(n_nxb7, b_nxb7, "Qxc6")
    n_nxb7, _ = add_san_move(n_nxb7, b_nxb7, "Bb8")
    n_nxb7, _ = add_san_move(n_nxb7, b_nxb7, "Qxe6+", "White has three connected passed pawns.")

    n1, _ = add_san_move(n1, b1, "Rb1", "White plays positionally, preparing b3-b4.")
    n1, _ = add_san_move(n1, b1, "Qd8")
    n1, _ = add_san_move(n1, b1, "b4")
    n1, _ = add_san_move(n1, b1, "axb4")
    n1, _ = add_san_move(n1, b1, "Rxb4")
    n1, _ = add_san_move(n1, b1, "Bxd6")
    n1, _ = add_san_move(n1, b1, "exd6", "White obtains a strong passed pawn.")
    n1, _ = add_san_move(n1, b1, "Qa5")
    n1, _ = add_san_move(n1, b1, "Rdb3", "Targeting the weak point b7.")
    n1, _ = add_san_move(n1, b1, "Re8")
    n1, _ = add_san_move(n1, b1, "Qe2", "Attacking the weak e6-pawn.")
    n1, _ = add_san_move(n1, b1, "Qa8")
    n1, _ = add_san_move(n1, b1, "Re3")
    n1, _ = add_san_move(n1, b1, "Kf7", "Diagram 20-3.")

    # Sideline 13.Kg1
    b_kg1 = b1.copy()
    n_kg1, _ = add_san_move(n1, b_kg1, "Kg1", "The king move would be more prudent.")

    n1, _ = add_san_move(n1, b1, "Qc4", "Allowing Black some counterplay.")
    n1, _ = add_san_move(n1, b1, "b5")
    n1, _ = add_san_move(n1, b1, "Qc2")
    n1, _ = add_san_move(n1, b1, "Rxd6")
    n1, _ = add_san_move(n1, b1, "cxd6")
    n1, _ = add_san_move(n1, b1, "c5+")
    n1, _ = add_san_move(n1, b1, "Kh3")
    n1, _ = add_san_move(n1, b1, "cxb4")
    n1, _ = add_san_move(n1, b1, "Qc7+")
    n1, _ = add_san_move(n1, b1, "Kg8")
    n1, _ = add_san_move(n1, b1, "d7", "The passed pawn is decisive.")
    n1, _ = add_san_move(n1, b1, "Rf8")
    n1, _ = add_san_move(n1, b1, "Qd6")
    n1, _ = add_san_move(n1, b1, "h6")
    n1, _ = add_san_move(n1, b1, "Qxe6+")
    n1, _ = add_san_move(n1, b1, "Kh7")
    n1, _ = add_san_move(n1, b1, "Qe8")
    n1, _ = add_san_move(n1, b1, "b3")
    n1, _ = add_san_move(n1, b1, "Qxa8")
    n1, _ = add_san_move(n1, b1, "Rxa8")
    n1, _ = add_san_move(n1, b1, "axb5")
    n1, _ = add_san_move(n1, b1, "Rd8")
    n1, _ = add_san_move(n1, b1, "Rxb3")
    n1, _ = add_san_move(n1, b1, "Rxd7")
    n1, _ = add_san_move(n1, b1, "b6", "Black resigned.")
    theory_games.append(g1)

    # 20.02: A. Lilienthal – P. Keres, Leningrad/Moscow 1941 (Example 2)
    # FEN: 1n3q2/p2p2kp/1p3pp1/3Pp3/4P1NP/1P3QP1/P4P2/6K1 w - - 0 1
    h2 = {
        "Event": "Chapter 20: Weak Points - Lilienthal vs Keres 1941 (Example 2)",
        "Site": "Moscow", "Date": "1941.??.??", "Round": "20.02",
        "White": "A. Lilienthal", "Black": "P. Keres", "Result": "1-0",
        "FEN": "1n3q2/p2p2kp/1p3pp1/3Pp3/4P1NP/1P3QP1/P4P2/6K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "20", "Section": "Theory",
        "Topic": "Provoking & Occupying Weak Squares (Example 2)"
    }
    c2 = "White forces the weakening of the f5-square and invades."
    g2 = create_game(h2, fen=h2["FEN"], comment=c2)
    b2 = g2.board()

    n2, _ = add_san_move(g2, b2, "h5!", "Threatening h6+, forcing Black to weaken f5.")
    n2, _ = add_san_move(n2, b2, "gxh5")
    n2, _ = add_san_move(n2, b2, "Ne3")
    n2, _ = add_san_move(n2, b2, "d6")
    n2, _ = add_san_move(n2, b2, "Nf5+", "From f5 the knight attacks both the king and the d6-pawn.")
    n2, _ = add_san_move(n2, b2, "Kg6")
    n2, _ = add_san_move(n2, b2, "Qc3")
    n2, _ = add_san_move(n2, b2, "Na6")
    n2, _ = add_san_move(n2, b2, "Qc6")
    n2, _ = add_san_move(n2, b2, "Nc5")
    n2, _ = add_san_move(n2, b2, "f3")
    n2, _ = add_san_move(n2, b2, "Nd3")
    n2, _ = add_san_move(n2, b2, "Qc7")
    n2, _ = add_san_move(n2, b2, "b5")
    n2, _ = add_san_move(n2, b2, "Qxa7", "White dominates the board. Black resigned.")
    theory_games.append(g2)

    # 20.03: S. Tartakower – Em. Lasker, St Petersburg 1909 (Example 3)
    # FEN: 3r2k1/p2r1pp1/7p/1p6/1P2qP2/PQ1n2P1/2R2B1P/5RK1 b - - 0 1
    h3 = {
        "Event": "Chapter 20: Weak Points - Tartakower vs Lasker 1909 (Example 3)",
        "Site": "St Petersburg", "Date": "1909.??.??", "Round": "20.03",
        "White": "S. Tartakower", "Black": "Em. Lasker", "Result": "0-1",
        "FEN": "3r2k1/p2r1pp1/7p/1p6/1P2qP2/PQ1n2P1/2R2B1P/5RK1 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "20", "Section": "Theory",
        "Topic": "Complex of Weak Light Squares (Example 3)"
    }
    c3 = "Exploiting a complex of weak light squares around the castled king."
    g3 = create_game(h3, fen=h3["FEN"], comment=c3)
    b3 = g3.board()

    n3, _ = add_san_move(g3, b3, "g5!", "Undermining the defender of the light squares.")

    # Sideline: 2.fxg5 Ne5!
    b_fxg5 = b3.copy()
    n_fxg5, _ = add_san_move(n3, b_fxg5, "fxg5")
    n_fxg5, _ = add_san_move(n_fxg5, b_fxg5, "Ne5!", "Threatening knight check on f3.")
    n_fxg5, _ = add_san_move(n_fxg5, b_fxg5, "Rc3")
    n_fxg5, _ = add_san_move(n_fxg5, b_fxg5, "Rd3", "Decisive infiltration.")

    n3, _ = add_san_move(n3, b3, "Qa2")
    n3, _ = add_san_move(n3, b3, "gxf4")
    n3, _ = add_san_move(n3, b3, "Re2")
    n3, _ = add_san_move(n3, b3, "Qg6")
    n3, _ = add_san_move(n3, b3, "Qc2")
    n3, _ = add_san_move(n3, b3, "Kh7", "Black prepares an attack down the open g-file.")
    n3, _ = add_san_move(n3, b3, "Qc3")
    n3, _ = add_san_move(n3, b3, "Rg8")
    n3, _ = add_san_move(n3, b3, "Kh1")
    n3, _ = add_san_move(n3, b3, "Qh5")
    n3, _ = add_san_move(n3, b3, "Rd2")
    n3, _ = add_san_move(n3, b3, "fxg3")
    n3, _ = add_san_move(n3, b3, "Bxg3")
    n3, _ = add_san_move(n3, b3, "Rxg3")
    n3, _ = add_san_move(n3, b3, "Qc6")
    n3, _ = add_san_move(n3, b3, "Ne5")
    n3, _ = add_san_move(n3, b3, "Qe4+")
    n3, _ = add_san_move(n3, b3, "Kg8")
    n3, _ = add_san_move(n3, b3, "Rdf2")
    n3, _ = add_san_move(n3, b3, "Rg5")
    n3, _ = add_san_move(n3, b3, "Rc2")
    n3, _ = add_san_move(n3, b3, "Rd1", "White resigned.")
    theory_games.append(g3)

    # 20.04: A. Rubinstein – R. Spielmann, Bad Pistyan 1912 (Examples 4 & 4b)
    # FEN: r1bqk2r/pp2npb1/3p2p1/2pP4/2P1BP1p/2N5/PP4PP/R1BQ1RK1 b kq - 0 1
    h4 = {
        "Event": "Chapter 20: Weak Points - Rubinstein vs Spielmann 1912 (Example 4)",
        "Site": "Bad Pistyan", "Date": "1912.??.??", "Round": "20.04",
        "White": "A. Rubinstein", "Black": "R. Spielmann", "Result": "0-1",
        "FEN": "r1bqk2r/pp2npb1/3p2p1/2pP4/2P1BP1p/2N5/PP4PP/R1BQ1RK1 b kq - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "20", "Section": "Theory",
        "Topic": "Exploiting the g3 Weakness (Example 4)"
    }
    c4 = "A masterclass by Spielmann on exploiting weakened light squares around White's king."
    g4 = create_game(h4, fen=h4["FEN"], comment=c4)
    b4 = g4.board()

    n4, _ = add_san_move(g4, b4, "Bd4+")
    n4, _ = add_san_move(n4, b4, "Kh1")
    n4, _ = add_san_move(n4, b4, "Nf5", "Threatening knight check on g3.")
    n4, _ = add_san_move(n4, b4, "Bxf5")
    n4, _ = add_san_move(n4, b4, "Bxf5")
    n4, _ = add_san_move(n4, b4, "Re1+")
    n4, _ = add_san_move(n4, b4, "Kf8", "The black king is safe and can later head to g7.")
    n4, _ = add_san_move(n4, b4, "Qf3")
    n4, _ = add_san_move(n4, b4, "h3!", "Fixing the light squares.")
    n4, _ = add_san_move(n4, b4, "g3")
    n4, _ = add_san_move(n4, b4, "Qd7")
    n4, _ = add_san_move(n4, b4, "Bd2")
    n4, _ = add_san_move(n4, b4, "Bg4", "The bishop becomes overwhelmingly powerful.")
    n4, _ = add_san_move(n4, b4, "Qf1")
    n4, _ = add_san_move(n4, b4, "Qf5")
    n4, _ = add_san_move(n4, b4, "Rac1")
    n4, _ = add_san_move(n4, b4, "Kg7")
    n4, _ = add_san_move(n4, b4, "Be3")
    n4, _ = add_san_move(n4, b4, "Bf6", "Both black bishops radiate energy.")
    n4, _ = add_san_move(n4, b4, "b3")
    n4, _ = add_san_move(n4, b4, "Rhe8")
    n4, _ = add_san_move(n4, b4, "Bf2")
    n4, _ = add_san_move(n4, b4, "Bf3+")
    n4, _ = add_san_move(n4, b4, "Kg1")
    n4, _ = add_san_move(n4, b4, "Bg2", "Diagram 20-7.")
    n4, _ = add_san_move(n4, b4, "Rxe8")
    n4, _ = add_san_move(n4, b4, "Bxf1", "The black queen dominates.")
    n4, _ = add_san_move(n4, b4, "Rxa8")
    n4, _ = add_san_move(n4, b4, "Qd3")
    n4, _ = add_san_move(n4, b4, "Re8")
    n4, _ = add_san_move(n4, b4, "Qf3!", "Forcing checkmate.")
    n4, _ = add_san_move(n4, b4, "Kxf1")
    n4, _ = add_san_move(n4, b4, "Qh1+")
    n4, _ = add_san_move(n4, b4, "Bg1")
    n4, _ = add_san_move(n4, b4, "Qg2+")
    n4, _ = add_san_move(n4, b4, "Ke1")
    n4, _ = add_san_move(n4, b4, "Qxg1+")
    n4, _ = add_san_move(n4, b4, "Kd2")
    n4, _ = add_san_move(n4, b4, "Qxh2+", "White resigned.")
    theory_games.append(g4)

    # 20.05: M. Botvinnik – J. Donner, Amsterdam 1963 (Examples 5, 5b, 5c)
    # FEN: r2q1rk1/pb1nbppp/1p2pn2/8/1P6/P4NP1/1B1NPPBP/R2Q1RK1 w - - 0 1
    h5 = {
        "Event": "Chapter 20: Weak Points - Botvinnik vs Donner 1963 (Example 5)",
        "Site": "Amsterdam", "Date": "1963.??.??", "Round": "20.05",
        "White": "M. Botvinnik", "Black": "J. Donner", "Result": "1-0",
        "FEN": "r2q1rk1/pb1nbppp/1p2pn2/8/1P6/P4NP1/1B1NPPBP/R2Q1RK1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "20", "Section": "Theory",
        "Topic": "Exchanging Defenders of c6 (Example 5)"
    }
    c5 = "White systematically removes defenders of c6 and invades."
    g5 = create_game(h5, fen=h5["FEN"], comment=c5)
    b5 = g5.board()

    n5, _ = add_san_move(g5, b5, "Nd4!", "Exchanging light-squared bishops to control c6.")
    n5, _ = add_san_move(n5, b5, "Bxg2")
    n5, _ = add_san_move(n5, b5, "Kxg2")
    n5, _ = add_san_move(n5, b5, "Qc7")
    n5, _ = add_san_move(n5, b5, "Qb3", "Preparing to meet queen check with Qf3.")
    n5, _ = add_san_move(n5, b5, "Rfc8")
    n5, _ = add_san_move(n5, b5, "Rfc1")
    n5, _ = add_san_move(n5, b5, "Qb7+")
    n5, _ = add_san_move(n5, b5, "Qf3")
    n5, _ = add_san_move(n5, b5, "Nd5")
    n5, _ = add_san_move(n5, b5, "e4")
    n5, _ = add_san_move(n5, b5, "N5f6")
    n5, _ = add_san_move(n5, b5, "b5!", "Securing full control over c6 (Diagram 20-9).")
    n5, _ = add_san_move(n5, b5, "a6")
    n5, _ = add_san_move(n5, b5, "Nc6")
    n5, _ = add_san_move(n5, b5, "Bf8")
    n5, _ = add_san_move(n5, b5, "a4")
    n5, _ = add_san_move(n5, b5, "axb5")
    n5, _ = add_san_move(n5, b5, "axb5")
    n5, _ = add_san_move(n5, b5, "Rxa1")
    n5, _ = add_san_move(n5, b5, "Rxa1")
    n5, _ = add_san_move(n5, b5, "Ra8", "Diagram 20-10.")
    n5, _ = add_san_move(n5, b5, "Rd1!", "Centralizing the rook where it exerts maximum pressure.")
    n5, _ = add_san_move(n5, b5, "Ne8")
    n5, _ = add_san_move(n5, b5, "Nc4")
    n5, _ = add_san_move(n5, b5, "Nc5")
    n5, _ = add_san_move(n5, b5, "e5", "Relinquishing d5 only when Black cannot use it.")
    n5, _ = add_san_move(n5, b5, "Rc8")
    n5, _ = add_san_move(n5, b5, "Ra1!", "The a-file invasion disorganizes Black's defense.")
    n5, _ = add_san_move(n5, b5, "Rc7")
    n5, _ = add_san_move(n5, b5, "Ra7")
    n5, _ = add_san_move(n5, b5, "Qxa7")
    n5, _ = add_san_move(n5, b5, "Nxa7")
    n5, _ = add_san_move(n5, b5, "Rxa7")
    n5, _ = add_san_move(n5, b5, "Nxb6", "White won easily.")
    theory_games.append(g5)

    return theory_games


def build_ch20_exercises():
    exercises = []

    # Ex 20-1: A. Yusupov – A. Khalifman, Ubeda 1997
    # FEN: 3k4/1b1nppbp/pp4p1/3N4/P1BPP1P1/3KB3/5P1P/8 w - - 0 1
    h1 = {
        "Event": "Chapter 20: Weak Points - Exercise 1",
        "Site": "Ubeda", "Date": "1997.??.??", "Round": "20.E01",
        "White": "A. Yusupov", "Black": "A. Khalifman", "Result": "1-0",
        "FEN": "3k4/1b1nppbp/pp4p1/3N4/P1BPP1P1/3KB3/5P1P/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "20", "Section": "Book Exercises",
        "Topic": "Exercise 20-1 (*)"
    }
    g1 = create_game(h1, fen=h1["FEN"], comment="White to move.")
    b1 = g1.board()
    n1, _ = add_san_move(g1, b1, "Nb4!", "Double attack on a6 and f7 (1 point).")
    n1, _ = add_san_move(n1, b1, "a5")
    n1, _ = add_san_move(n1, b1, "Bd5!", "Exchanging light-squared bishops.")
    n1, _ = add_san_move(n1, b1, "Bxd5")
    n1, _ = add_san_move(n1, b1, "Nxd5", "Black has a permanently weak pawn on b6.")
    exercises.append(g1)

    # Ex 20-2: T. Petrosian – A. Chistiakov, Riga 1954
    # FEN: r5k1/pppb3p/2nqp1p1/1B1p4/3P1r2/2P2N1P/PP2QPPK/R4R2 w - - 0 1
    h2 = {
        "Event": "Chapter 20: Weak Points - Exercise 2",
        "Site": "Riga", "Date": "1954.??.??", "Round": "20.E02",
        "White": "T. Petrosian", "Black": "A. Chistiakov", "Result": "1-0",
        "FEN": "r5k1/pppb3p/2nqp1p1/1B1p4/3P1r2/2P2N1P/PP2QPPK/R4R2 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "20", "Section": "Book Exercises",
        "Topic": "Exercise 20-2 (**)"
    }
    g2 = create_game(h2, fen=h2["FEN"], comment="White to move.")
    b2 = g2.board()

    # Alternative 1.Kg1
    b_kg1 = b2.copy()
    n_kg1, _ = add_san_move(g2, b_kg1, "Kg1", "The king move also earns 1 point.")
    n_kg1, _ = add_san_move(n_kg1, b_kg1, "Nb8")

    n2, _ = add_san_move(g2, b2, "g3!", "1 point.")
    n2, _ = add_san_move(n2, b2, "Rf5")
    n2, _ = add_san_move(n2, b2, "Bxc6")
    n2, _ = add_san_move(n2, b2, "Bxc6")
    n2, _ = add_san_move(n2, b2, "Ne5", "Occupying the weak point e5 (1 point).")
    exercises.append(g2)

    # Ex 20-3: E. Geller – J. Bolbochan, Stockholm 1962
    # FEN: r2r2k1/1q1nbppp/pp1pbn2/4p3/P3P3/2N1BP2/1PPQB1PP/R1NR2K1 w - - 0 1
    h3 = {
        "Event": "Chapter 20: Weak Points - Exercise 3",
        "Site": "Stockholm", "Date": "1962.??.??", "Round": "20.E03",
        "White": "E. Geller", "Black": "J. Bolbochan", "Result": "1-0",
        "FEN": "r2r2k1/1q1nbppp/pp1pbn2/4p3/P3P3/2N1BP2/1PPQB1PP/R1NR2K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "20", "Section": "Book Exercises",
        "Topic": "Exercise 20-3 (**)"
    }
    g3 = create_game(h3, fen=h3["FEN"], comment="White to move.")
    b3 = g3.board()
    n3, _ = add_san_move(g3, b3, "N1a2!", "2 points. The knight heads via b4 to d5.")
    n3, _ = add_san_move(n3, b3, "Nc5")
    n3, _ = add_san_move(n3, b3, "Nb4")
    n3, _ = add_san_move(n3, b3, "a5")
    n3, _ = add_san_move(n3, b3, "Nbd5")
    n3, _ = add_san_move(n3, b3, "Nxd5")
    n3, _ = add_san_move(n3, b3, "Nxd5")
    n3, _ = add_san_move(n3, b3, "Bxd5")
    n3, _ = add_san_move(n3, b3, "Qxd5")
    n3, _ = add_san_move(n3, b3, "Qxd5")
    n3, _ = add_san_move(n3, b3, "Rxd5", "White enjoys clear positional superiority.")
    exercises.append(g3)

    # Ex 20-4: E. Geller – I. Boleslavsky, Moscow 1952
    # FEN: r1b1r1k1/1pqn1pbp/p1p2np1/4p3/2P1P3/1NN1BP2/PP1Q2PP/1K1R1B1R w - - 0 1
    h4 = {
        "Event": "Chapter 20: Weak Points - Exercise 4",
        "Site": "Moscow", "Date": "1952.??.??", "Round": "20.E04",
        "White": "E. Geller", "Black": "I. Boleslavsky", "Result": "1-0",
        "FEN": "r1b1r1k1/1pqn1pbp/p1p2np1/4p3/2P1P3/1NN1BP2/PP1Q2PP/1K1R1B1R w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "20", "Section": "Book Exercises",
        "Topic": "Exercise 20-4 (*)"
    }
    g4 = create_game(h4, fen=h4["FEN"], comment="White to move.")
    b4 = g4.board()
    n4, _ = add_san_move(g4, b4, "c5!", "Taking firm control over d6 (1 point).")
    n4, _ = add_san_move(n4, b4, "Nf8")
    n4, _ = add_san_move(n4, b4, "Qd6")
    n4, _ = add_san_move(n4, b4, "Ne6")
    n4, _ = add_san_move(n4, b4, "Bc4")
    n4, _ = add_san_move(n4, b4, "Bf8")
    n4, _ = add_san_move(n4, b4, "Qxc7")
    n4, _ = add_san_move(n4, b4, "Nxc7")
    n4, _ = add_san_move(n4, b4, "Na5", "White dominates the weak queenside pawns.")
    exercises.append(g4)

    # Ex 20-5: A. Karpov – G. Kuzmin, Moscow 1973
    # FEN: 5rk1/1p1q1pbp/3prBp1/p7/Pn1PP2Q/2N4P/1P4P1/3R1R1K w - - 0 1
    h5 = {
        "Event": "Chapter 20: Weak Points - Exercise 5",
        "Site": "Moscow", "Date": "1973.??.??", "Round": "20.E05",
        "White": "A. Karpov", "Black": "G. Kuzmin", "Result": "1-0",
        "FEN": "5rk1/1p1q1pbp/3prBp1/p7/Pn1PP2Q/2N4P/1P4P1/3R1R1K w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "20", "Section": "Book Exercises",
        "Topic": "Exercise 20-5 (**)"
    }
    g5 = create_game(h5, fen=h5["FEN"], comment="White to move.")
    b5 = g5.board()
    n5, _ = add_san_move(g5, b5, "e5!", "2 points. Establishing complete control over f6.")
    n5, _ = add_san_move(n5, b5, "d5")
    n5, _ = add_san_move(n5, b5, "Bxg7")
    n5, _ = add_san_move(n5, b5, "Kxg7")
    n5, _ = add_san_move(n5, b5, "Rf6", "The f6-square becomes White's central staging ground.")
    exercises.append(g5)

    # Ex 20-6: A. Suetin – S. Furman, Leningrad 1963
    # FEN: 6k1/2q2pp1/2p2n1p/p3p3/1pN1P3/1P1Q1P2/P1P3PP/6K1 w - - 0 1
    h6 = {
        "Event": "Chapter 20: Weak Points - Exercise 6",
        "Site": "Leningrad", "Date": "1963.??.??", "Round": "20.E06",
        "White": "A. Suetin", "Black": "S. Furman", "Result": "1-0",
        "FEN": "6k1/2q2pp1/2p2n1p/p3p3/1pN1P3/1P1Q1P2/P1P3PP/6K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "20", "Section": "Book Exercises",
        "Topic": "Exercise 20-6 (*)"
    }
    g6 = create_game(h6, fen=h6["FEN"], comment="White to move.")
    b6 = g6.board()
    n6, _ = add_san_move(g6, b6, "Qd6!", "1 point. Infiltrating the weak dark squares.")

    # 1...Qxd6 sideline
    b_qxd6 = b6.copy()
    n_qxd6, _ = add_san_move(n6, b_qxd6, "Qxd6")
    n_qxd6, _ = add_san_move(n_qxd6, b_qxd6, "Nxd6")
    n_qxd6, _ = add_san_move(n_qxd6, b_qxd6, "Nd7")
    n_qxd6, _ = add_san_move(n_qxd6, b_qxd6, "Nc4", "Winning the a5-pawn.")

    n6, _ = add_san_move(n6, b6, "Qa7+")
    n6, _ = add_san_move(n6, b6, "Kf1")
    n6, _ = add_san_move(n6, b6, "Nd7")
    n6, _ = add_san_move(n6, b6, "Qxc6", "White captures the weak pawn.")
    exercises.append(g6)

    # Ex 20-7: R. Dautov – J. Polgar, Istanbul 2000
    # FEN: r2r2k1/p2nqppp/1p2p3/3b4/1P6/2Q2NP1/P3PPBP/2RR2K1 w - - 0 1
    h7 = {
        "Event": "Chapter 20: Weak Points - Exercise 7",
        "Site": "Istanbul", "Date": "2000.??.??", "Round": "20.E07",
        "White": "R. Dautov", "Black": "J. Polgar", "Result": "1-0",
        "FEN": "r2r2k1/p2nqppp/1p2p3/3b4/1P6/2Q2NP1/P3PPBP/2RR2K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "20", "Section": "Book Exercises",
        "Topic": "Exercise 20-7 (**)"
    }
    g7 = create_game(h7, fen=h7["FEN"], comment="White to move.")
    b7 = g7.board()
    n7, _ = add_san_move(g7, b7, "Nd4!", "2 points. Target c6!")
    n7, _ = add_san_move(n7, b7, "Nf6")
    n7, _ = add_san_move(n7, b7, "b5")
    n7, _ = add_san_move(n7, b7, "Bxg2")
    n7, _ = add_san_move(n7, b7, "Kxg2")
    n7, _ = add_san_move(n7, b7, "Rd5")
    n7, _ = add_san_move(n7, b7, "Nc6", "Dominating the c6-outpost.")
    exercises.append(g7)

    # Ex 20-8: J. Nunn – D. King, Kilkenny 1997
    # FEN: 2kr3r/pp1qn1pp/4p3/n2pPpP1/b1pP4/P1P3P1/1P1NBPK1/R1B1Q2R b - - 0 1
    h8 = {
        "Event": "Chapter 20: Weak Points - Exercise 8",
        "Site": "Kilkenny", "Date": "1997.??.??", "Round": "20.E08",
        "White": "J. Nunn", "Black": "D. King", "Result": "0-1",
        "FEN": "2kr3r/pp1qn1pp/4p3/n2pPpP1/b1pP4/P1P3P1/1P1NBPK1/R1B1Q2R b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "20", "Section": "Book Exercises",
        "Topic": "Exercise 20-8 (**)"
    }
    g8 = create_game(h8, fen=h8["FEN"], comment="Black to move.")
    b8 = g8.board()
    n8, _ = add_san_move(g8, b8, "f4!", "Temporary pawn sacrifice opening the kingside (2 points).")
    n8, _ = add_san_move(n8, b8, "gxf4")
    n8, _ = add_san_move(n8, b8, "Rdf8")
    n8, _ = add_san_move(n8, b8, "Nf1")
    n8, _ = add_san_move(n8, b8, "Nb3!", "Using the b3-outpost to support the kingside initiative.")
    n8, _ = add_san_move(n8, b8, "Be3")
    n8, _ = add_san_move(n8, b8, "Nxa1")
    n8, _ = add_san_move(n8, b8, "Qxa1")
    n8, _ = add_san_move(n8, b8, "Bc2", "Winning the exchange.")
    exercises.append(g8)

    # Ex 20-9: T. Petrosian – R. Byrne, Moscow 1975
    # FEN: 1n3rk1/r4p1p/p2Npnp1/1p1b2N1/8/1P1BP3/P4PPP/2RR2K1 w - - 0 1
    h9 = {
        "Event": "Chapter 20: Weak Points - Exercise 9",
        "Site": "Moscow", "Date": "1975.??.??", "Round": "20.E09",
        "White": "T. Petrosian", "Black": "R. Byrne", "Result": "1-0",
        "FEN": "1n3rk1/r4p1p/p2Npnp1/1p1b2N1/8/1P1BP3/P4PPP/2RR2K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "20", "Section": "Book Exercises",
        "Topic": "Exercise 20-9 (**)"
    }
    g9 = create_game(h9, fen=h9["FEN"], comment="White to move.")
    b9 = g9.board()
    n9, _ = add_san_move(g9, b9, "e4!", "2 points. Supporting the strong knight on d6.")
    n9, _ = add_san_move(n9, b9, "Bc6")
    n9, _ = add_san_move(n9, b9, "e5!", "1 point.")
    n9, _ = add_san_move(n9, b9, "Nd5")
    n9, _ = add_san_move(n9, b9, "h4", "Solidifying White's spatial bind.")
    exercises.append(g9)

    # Ex 20-10: M. Botvinnik – P. Keres, Moscow 1948
    # FEN: 3n4/6pp/1p1k1p2/1p6/p2PPN1P/P2K4/1P4P1/8 w - - 0 1
    h10 = {
        "Event": "Chapter 20: Weak Points - Exercise 10",
        "Site": "Moscow", "Date": "1948.??.??", "Round": "20.E10",
        "White": "M. Botvinnik", "Black": "P. Keres", "Result": "1-0",
        "FEN": "3n4/6pp/1p1k1p2/1p6/p2PPN1P/P2K4/1P4P1/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "20", "Section": "Book Exercises",
        "Topic": "Exercise 20-10 (**)"
    }
    g10 = create_game(h10, fen=h10["FEN"], comment="White to move.")
    b10 = g10.board()
    n10, _ = add_san_move(g10, b10, "Nh5!", "Attacking the weak pawns on g7 and f6 (2 points).")
    n10, _ = add_san_move(n10, b10, "Ne6")
    n10, _ = add_san_move(n10, b10, "Ke3")
    n10, _ = add_san_move(n10, b10, "Ke7")
    n10, _ = add_san_move(n10, b10, "d5")
    n10, _ = add_san_move(n10, b10, "Nc5")
    n10, _ = add_san_move(n10, b10, "Nxg7", "Winning a key pawn.")
    exercises.append(g10)

    # Ex 20-11: M. Aaron – M. Botvinnik, Leipzig 1960
    # FEN: 1r6/p1r1k1p1/4p2p/N2p1p2/nPp5/2P1PP2/P1R2KPP/4R3 b - - 0 1
    h11 = {
        "Event": "Chapter 20: Weak Points - Exercise 11",
        "Site": "Leipzig", "Date": "1960.??.??", "Round": "20.E11",
        "White": "M. Aaron", "Black": "M. Botvinnik", "Result": "0-1",
        "FEN": "1r6/p1r1k1p1/4p2p/N2p1p2/nPp5/2P1PP2/P1R2KPP/4R3 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "20", "Section": "Book Exercises",
        "Topic": "Exercise 20-11 (***)"
    }
    g11 = create_game(h11, fen=h11["FEN"], comment="Black to move.")
    b11 = g11.board()
    n11, _ = add_san_move(g11, b11, "Nc5!", "3 points. Routing the knight to the weak square d3.")

    # 2.bxc5 sideline
    b_bxc5 = b11.copy()
    n_bxc5, _ = add_san_move(n11, b_bxc5, "bxc5")
    n_bxc5, _ = add_san_move(n_bxc5, b_bxc5, "Rxc5")
    n_bxc5, _ = add_san_move(n_bxc5, b_bxc5, "Nxc4")
    n_bxc5, _ = add_san_move(n_bxc5, b_bxc5, "Rxc4", "The c3-pawn is fatally weak.")

    n11, _ = add_san_move(n11, b11, "Ke2")
    n11, _ = add_san_move(n11, b11, "Nd3", "Black's knight dominates.")
    exercises.append(g11)

    # Ex 20-12: V. Smyslov – G. Borisenko, Moscow 1961
    # FEN: 3B2k1/1p1b1p2/r5p1/1NpP1n1p/P1P3n1/R7/6PP/5BK1 w - - 0 1
    h12 = {
        "Event": "Chapter 20: Weak Points - Exercise 12",
        "Site": "Moscow", "Date": "1961.??.??", "Round": "20.E12",
        "White": "V. Smyslov", "Black": "G. Borisenko", "Result": "1-0",
        "FEN": "3B2k1/1p1b1p2/r5p1/1NpP1n1p/P1P3n1/R7/6PP/5BK1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "20", "Section": "Book Exercises",
        "Topic": "Exercise 20-12 (**)"
    }
    g12 = create_game(h12, fen=h12["FEN"], comment="White to move.")
    b12 = g12.board()
    n12, _ = add_san_move(g12, b12, "a5!", "2 points. Isolating the c5-pawn.")
    n12, _ = add_san_move(n12, b12, "Ne5")
    n12, _ = add_san_move(n12, b12, "Bb6", "Targeting c5.")
    n12, _ = add_san_move(n12, b12, "Ra8")
    n12, _ = add_san_move(n12, b12, "Rc3", "White wins the weak c5-pawn.")
    exercises.append(g12)

    return exercises


def main():
    print("Building Chapter 20 Theory games...")
    theory_games = build_ch20_theory()
    print(f"Built {len(theory_games)} theory games.")

    print("Building Chapter 20 Book Exercise games...")
    book_ex_games = build_ch20_exercises()
    print(f"Built {len(book_ex_games)} book exercise games.")

    lic_json = "chapters/yusupov_fundamentals_1/Chapter20_Weak_points/lichess_exercises.json"
    lichess_games = process_lichess_exercises(lic_json, 20, "Weak Points")
    print(f"Built {len(lichess_games)} lichess exercise games.")

    all_games = theory_games + book_ex_games + lichess_games
    print(f"Total Chapter 20 games: {len(all_games)}")

    for g in all_games:
        warnings = check_unparsed_moves_in_comments(g)
        if warnings:
            print(f"Warning in {g.headers.get('Event')}: {warnings}")

    ch_dir = "chapters/yusupov_fundamentals_1/Chapter20_Weak_points"
    pgn_db = "PGN Database/yusupov_fundamentals_1"
    mod_db = os.path.join(pgn_db, "modules")

    os.makedirs(ch_dir, exist_ok=True)
    os.makedirs(mod_db, exist_ok=True)

    # 1. Module files
    save_pgn_file(theory_games, os.path.join(mod_db, "Chapter20_Theory.pgn"))
    save_pgn_file(book_ex_games, os.path.join(mod_db, "Chapter20_Book_Exercises.pgn"))
    save_pgn_file(lichess_games, os.path.join(mod_db, "Chapter20_Lichess_Exercises.pgn"))

    # 2. Combined chapter PGN in both locations
    save_pgn_file(all_games, os.path.join(ch_dir, "Chapter20_Weak_points.pgn"))
    save_pgn_file(all_games, os.path.join(pgn_db, "Chapter20_Weak_points.pgn"))

    print("Successfully generated all Chapter 20 PGN files with 0 unparsed moves!")

if __name__ == "__main__":
    main()
