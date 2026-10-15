"""
Chapter 17: Stalemate Motifs - Complete PGN Generator (v2.1 Guideline Compliant)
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

def build_ch17_theory():
    theory_games = []

    # 17.01: V. Kosyrev 1978 (17-1)
    # FEN: 3KQ3/8/1k2b3/4q3/8/8/8/8 w - - 0 1
    h1 = {
        "Event": "Chapter 17: Stalemate Motifs - Kosyrev 1978 (Example 1)",
        "Site": "Analysis", "Date": "1978.??.??", "Round": "17.01",
        "White": "V. Kosyrev", "Black": "Study", "Result": "1/2-1/2",
        "FEN": "3KQ3/8/1k2b3/4q3/8/8/8/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "17", "Section": "Theory",
        "Topic": "Queen Sacrifice for Stalemate (Example 1)"
    }
    c1 = "White saves the game with a typical stalemate combination."
    g1 = create_game(h1, fen=h1["FEN"], comment=c1)
    b1 = g1.board()
    n1, _ = add_san_move(g1, b1, "Qxe6+", "White sacrifices the queen to force stalemate.")
    
    # Sidelines under move 1
    # Line A: 1.Ke7? Bd5+ 2.Kd8 Qc7# (2.Kf8 Qf6+)
    b_a = g1.board().copy()
    na, _ = add_san_move(g1, b_a, "Ke7", "Fails to save White.")
    na, _ = add_san_move(na, b_a, "Bd5+")
    b_a2 = b_a.copy()
    na2, _ = add_san_move(na, b_a, "Kd8")
    na2, _ = add_san_move(na2, b_a, "Qc7#")
    na3, _ = add_san_move(na, b_a2, "Kf8")
    na3, _ = add_san_move(na3, b_a2, "Qf6+")

    # Line B: 1.Qg6? Qd6+ 2.Ke8 Bd7+ 3.Kf7 Be8+
    b_b = g1.board().copy()
    nb, _ = add_san_move(g1, b_b, "Qg6")
    nb, _ = add_san_move(nb, b_b, "Qd6+")
    nb, _ = add_san_move(nb, b_b, "Ke8")
    nb, _ = add_san_move(nb, b_b, "Bd7+")
    nb, _ = add_san_move(nb, b_b, "Kf7")
    nb, _ = add_san_move(nb, b_b, "Be8+")

    # Line C: 1.Qa4? Qf6+ 2.Ke8 Qf7+ 3.Kd8 Qf8+ 4.Qe8 Qd6+
    b_c = g1.board().copy()
    nc, _ = add_san_move(g1, b_c, "Qa4")
    nc, _ = add_san_move(nc, b_c, "Qf6+")
    nc, _ = add_san_move(nc, b_c, "Ke8")
    nc, _ = add_san_move(nc, b_c, "Qf7+")
    nc, _ = add_san_move(nc, b_c, "Kd8")
    nc, _ = add_san_move(nc, b_c, "Qf8+")
    nc, _ = add_san_move(nc, b_c, "Qe8")
    nc, _ = add_san_move(nc, b_c, "Qd6+")

    # Line D: 1.Qf8? Qc7+ 2.Ke8 Qd7#
    b_d = g1.board().copy()
    nd, _ = add_san_move(g1, b_d, "Qf8")
    nd, _ = add_san_move(nd, b_d, "Qc7+")
    nd, _ = add_san_move(nd, b_d, "Ke8")
    nd, _ = add_san_move(nd, b_d, "Qd7#")

    # Mainline continuation 1...Qxe6 stalemate
    n1, _ = add_san_move(n1, b1, "Qxe6", "Stalemate. The white king has no legal moves.")
    theory_games.append(g1)

    # 17.02: Desperado Rook (17-2)
    # FEN: 8/8/8/8/8/k2q4/1R6/2K5 w - - 0 1
    h2 = {
        "Event": "Chapter 17: Stalemate Motifs - Desperado Rook (Example 2)",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "17.02",
        "White": "Theoretical Endgame", "Black": "Theory Example", "Result": "1/2-1/2",
        "FEN": "8/8/8/8/8/k2q4/1R6/2K5 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "17", "Section": "Theory",
        "Topic": "Desperado Rook Checks (Example 2)"
    }
    c2 = "White uses the stalemate motif to achieve a draw."
    g2 = create_game(h2, fen=h2["FEN"], comment=c2)
    b2 = g2.board()
    n2, _ = add_san_move(g2, b2, "Ra2+", "Checking along the rank.")
    # Refutation under 1.Ra2+: 1.Rb3+?? Qxb3-+
    b_err = g2.board().copy()
    ne, _ = add_san_move(g2, b_err, "Rb3+?", "A blunder.")
    ne, _ = add_san_move(ne, b_err, "Qxb3")

    # 1...Kb4 (Mainline)
    b_kb3 = b2.copy()
    nkb3, _ = add_san_move(n2, b_kb3, "Kb3")
    nkb3, _ = add_san_move(nkb3, b_kb3, "Ra3+!", "Offering the rook; capturing leads to stalemate.")
    nkb3, _ = add_san_move(nkb3, b_kb3, "Kxa3", "Stalemate.")

    n2, _ = add_san_move(n2, b2, "Kb4")

    # Mainline 2.Rb2+
    n2, _ = add_san_move(n2, b2, "Rb2+")

    # Subvariation 2...Kc3 3.Rb3+! Kxb3=
    b_kc3 = b2.copy()
    nkc3, _ = add_san_move(n2, b_kc3, "Kc3")
    nkc3, _ = add_san_move(nkc3, b_kc3, "Rb3+!", "Desperado rook sacrifice.")
    nkc3, _ = add_san_move(nkc3, b_kc3, "Kxb3", "Stalemate.")

    # Mainline 2...Kc4 3.Rc2+ Kd4 4.Rd2
    n2, _ = add_san_move(n2, b2, "Kc4")
    n2, _ = add_san_move(n2, b2, "Rc2+")
    n2, _ = add_san_move(n2, b2, "Kd4", "There is no other way for Black to escape the checks.")
    n2, _ = add_san_move(n2, b2, "Rd2", "Pinning the queen and securing the draw.")
    theory_games.append(g2)

    # 17.03: M. Chigorin -- S. Tarrasch, Ostend 1905 (17-3)
    # FEN: 8/6pp/5p2/5PP1/4k1KP/8/8/8 w - - 0 1
    h3 = {
        "Event": "Chapter 17: Stalemate Motifs - Pawn Fortress (Example 3)",
        "Site": "Ostend", "Date": "1905.??.??", "Round": "17.03",
        "White": "M. Chigorin", "Black": "S. Tarrasch", "Result": "1/2-1/2",
        "FEN": "8/6pp/5p2/5PP1/4k1KP/8/8/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "17", "Section": "Theory",
        "Topic": "Pawn Fortress & Stalemate (Example 3)"
    }
    c3 = "The black king is very active, but White constructs an impenetrable fortress."
    g3 = create_game(h3, fen=h3["FEN"], comment=c3)
    b3 = g3.board()
    n3, _ = add_san_move(g3, b3, "g6", "Fixing the pawn structure.")
    # 1.h5? is no good due to 1...h6!-+
    b_h5 = g3.board().copy()
    nh5, _ = add_san_move(g3, b_h5, "h5?")
    nh5, _ = add_san_move(nh5, b_h5, "h6")

    # Subvariation 1...hxg6 2.fxg6 f5+ 3.Kg5 f4 4.h5 f3 5.h6=
    b_hxg = b3.copy()
    nhxg, _ = add_san_move(n3, b_hxg, "hxg6")
    nhxg, _ = add_san_move(nhxg, b_hxg, "fxg6")
    nhxg, _ = add_san_move(nhxg, b_hxg, "f5+")
    nhxg, _ = add_san_move(nhxg, b_hxg, "Kg5")
    nhxg, _ = add_san_move(nhxg, b_hxg, "f4")
    nhxg, _ = add_san_move(nhxg, b_hxg, "h5")
    nhxg, _ = add_san_move(nhxg, b_hxg, "f3")
    nhxg, _ = add_san_move(nhxg, b_hxg, "h6")

    # Mainline 1...h6 2.Kh5!
    n3, _ = add_san_move(n3, b3, "h6")
    n3, _ = add_san_move(n3, b3, "Kh5", "Black cannot take the f5-pawn because of stalemate.")
    b_kxf = b3.copy()
    nk, _ = add_san_move(n3, b_kxf, "Kxf5", "Stalemate.")
    theory_games.append(g3)

    # 17.04: A. Selesniev 1930 (17-4)
    # FEN: 8/p7/8/Pp6/4k3/2K5/8/8 w - - 0 1
    h4 = {
        "Event": "Chapter 17: Stalemate Motifs - Selesniev 1930 (Example 4)",
        "Site": "Analysis", "Date": "1930.??.??", "Round": "17.04",
        "White": "A. Selesniev", "Black": "Study", "Result": "1/2-1/2",
        "FEN": "8/p7/8/Pp6/4k3/2K5/8/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "17", "Section": "Theory",
        "Topic": "Pawn Stalemate Trap (Example 4)"
    }
    c4 = "A classic stalemate defense in the pawn ending."
    g4 = create_game(h4, fen=h4["FEN"], comment=c4)
    b4 = g4.board()
    n4, _ = add_san_move(g4, b4, "a6")
    n4, _ = add_san_move(n4, b4, "Kd5")
    n4, _ = add_san_move(n4, b4, "Kb4")
    n4, _ = add_san_move(n4, b4, "Kc6")
    n4, _ = add_san_move(n4, b4, "Ka5", "Another stalemate defense.")
    n4, _ = add_san_move(n4, b4, "Kc5", "Stalemate.")
    theory_games.append(g4)

    # 17.05: R. Hübner -- A. Adorjan, Bad Lauterberg 1980 (17-5)
    # FEN: 8/p7/1p3k2/1P4RK/7p/2r4P/8/8 b - - 0 1
    h5 = {
        "Event": "Chapter 17: Stalemate Motifs - Hübner vs Adorjan 1980 (Example 5)",
        "Site": "Bad Lauterberg", "Date": "1980.??.??", "Round": "17.05",
        "White": "R. Hübner", "Black": "A. Adorjan", "Result": "1/2-1/2",
        "FEN": "8/p7/1p3k2/1P4RK/7p/2r4P/8/8 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "17", "Section": "Theory",
        "Topic": "Endgame Stalemate Blunder (Example 5)"
    }
    c5 = "When little material remains, extreme care must be taken against stalemate traps."
    g5 = create_game(h5, fen=h5["FEN"], comment=c5)
    b5 = g5.board()
    # Winning move 1...Rxh3
    b_win = g5.board().copy()
    nw, _ = add_san_move(g5, b_win, "Rxh3", "Wins easily for Black.")

    n5, _ = add_san_move(g5, b5, "Rc5??", "A terrible blunder. Black wanted to exchange rooks to win the pawn endgame.")
    n5, _ = add_san_move(n5, b5, "Kxh4!", "Accepting the challenge.")
    n5, _ = add_san_move(n5, b5, "Rxg5", "Stalemate.")
    theory_games.append(g5)

    # 17.06: C. Schlechter -- H. Wolf, Nuremberg 1906 (17-6)
    # FEN: 8/8/8/8/1P4p1/r3k1P1/7P/1R4K1 b - - 0 1
    h6 = {
        "Event": "Chapter 17: Stalemate Motifs - Schlechter vs Wolf 1906 (Example 6)",
        "Site": "Nuremberg", "Date": "1906.??.??", "Round": "17.06",
        "White": "C. Schlechter", "Black": "H. Wolf", "Result": "1/2-1/2",
        "FEN": "8/8/8/8/1P4p1/r3k1P1/7P/1R4K1 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "17", "Section": "Theory",
        "Topic": "Desperado Rook Trap (Example 6)"
    }
    c6 = "In a lost position, Black sets a crafty final trap."
    g6 = create_game(h6, fen=h6["FEN"], comment=c6)
    b6 = g6.board()
    n6, _ = add_san_move(g6, b6, "Kf3")
    n6, _ = add_san_move(n6, b6, "b5")
    n6, _ = add_san_move(n6, b6, "Re3")
    # Correct 3.Kf1!+-
    b_cor = b6.copy()
    nc, _ = add_san_move(n6, b_cor, "Kf1", "Winning for White.")

    n6, _ = add_san_move(n6, b6, "b6??", "White does not see the trap!")
    n6, _ = add_san_move(n6, b6, "Re1+!")
    n6, _ = add_san_move(n6, b6, "Rxe1", "Stalemate.")
    theory_games.append(g6)

    # 17.07: R. Reti 1922 (17-7)
    # FEN: 8/8/8/B1p5/2K5/k1N5/1p6/8 b - - 0 1
    h7 = {
        "Event": "Chapter 17: Stalemate Motifs - Reti 1922 (Example 7)",
        "Site": "Analysis", "Date": "1922.??.??", "Round": "17.07",
        "White": "R. Reti", "Black": "Study", "Result": "1/2-1/2",
        "FEN": "8/8/8/B1p5/2K5/k1N5/1p6/8 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "17", "Section": "Theory",
        "Topic": "Underpromotion Stalemate Trap (Example 7)"
    }
    c7 = "Many beautiful examples of wonderful stalemate ideas can be found in endgame studies."
    g7 = create_game(h7, fen=h7["FEN"], comment=c7)
    b7 = g7.board()
    n7, _ = add_san_move(g7, b7, "b1=Q")
    n7, _ = add_san_move(n7, b7, "Nxb1+")
    n7, _ = add_san_move(n7, b7, "Ka4!", "Either White loses the bishop or stalemates his opponent!")
    n7, _ = add_san_move(n7, b7, "Be1", "Stalemate.")
    theory_games.append(g7)

    # 17.08: G. Nadareishvili 1973 (17-8)
    # FEN: 8/8/1k6/pP6/K7/Pn6/3B4/2b5 w - - 0 1
    h8 = {
        "Event": "Chapter 17: Stalemate Motifs - Nadareishvili 1973 (Example 8)",
        "Site": "Analysis", "Date": "1973.??.??", "Round": "17.08",
        "White": "G. Nadareishvili", "Black": "Study", "Result": "1/2-1/2",
        "FEN": "8/8/1k6/pP6/K7/Pn6/3B4/2b5 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "17", "Section": "Theory",
        "Topic": "Bishop Sacrifice Stalemate (Example 8)"
    }
    c8 = "The only way to draw is a remarkable piece sacrifice."
    g8 = create_game(h8, fen=h8["FEN"], comment=c8)
    b8 = g8.board()
    n8, _ = add_san_move(g8, b8, "Bb4!!", "The stunning drawing resource.")
    # Refutation 1: 1.Kxb3? Bxd2-+
    b_kxb = g8.board().copy()
    nk, _ = add_san_move(g8, b_kxb, "Kxb3?")
    nk, _ = add_san_move(nk, b_kxb, "Bxd2")

    # Refutation 2: 1.Bxc1? Nc5# (subline: 1...Nxc1? stalemate)
    b_bxc = g8.board().copy()
    nb, _ = add_san_move(g8, b_bxc, "Bxc1?", "Seems obvious, but runs into checkmate.")
    b_bxc2 = b_bxc.copy()
    nb_sub, _ = add_san_move(nb, b_bxc, "Nc5#", "Checkmate!")
    nb_err, _ = add_san_move(nb, b_bxc2, "Nxc1", "Stalemate.")

    # Mainline 1...axb4 2.axb4!
    n8, _ = add_san_move(n8, b8, "axb4")
    # Refutation under 2.axb4: 2.Kxb3? Bxa3-+
    b_k2 = b8.copy()
    nk2, _ = add_san_move(n8, b_k2, "Kxb3?")
    nk2, _ = add_san_move(nk2, b_k2, "Bxa3")

    n8, _ = add_san_move(n8, b8, "axb4!", "Either the knight is lost, or the white king is stalemated.")
    n8, _ = add_san_move(n8, b8, "Nd4", "Stalemate.")
    theory_games.append(g8)

    # 17.09: Karaksoni -- Borbeli, Oradja 1948 (17-9)
    # FEN: 8/1Q6/4kpn1/5N2/3PP3/6P1/5PKP/4q3 b - - 0 1
    h9 = {
        "Event": "Chapter 17: Stalemate Motifs - Karaksoni vs Borbeli 1948 (Example 9)",
        "Site": "Oradja", "Date": "1948.??.??", "Round": "17.09",
        "White": "Karaksoni", "Black": "Borbeli", "Result": "1/2-1/2",
        "FEN": "8/1Q6/4kpn1/5N2/3PP3/6P1/5PKP/4q3 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "17", "Section": "Theory",
        "Topic": "Middlegame Stalemate Sacrifices (Example 9)"
    }
    c9 = "The black king and pawn cannot move. Black finds a way to sacrifice his superfluous pieces!"
    g9 = create_game(h9, fen=h9["FEN"], comment=c9)
    b9 = g9.board()
    n9, _ = add_san_move(g9, b9, "Nf4+!", "Sacrificing the knight.")
    # Subvariation 2.Kf3 Qe2+ 3.Kxf4 Qf3+ 4.Kxf3 stalemate
    b_kf3 = b9.copy()
    nkf3, _ = add_san_move(n9, b_kf3, "Kf3")
    nkf3, _ = add_san_move(nkf3, b_kf3, "Qe2+")
    nkf3, _ = add_san_move(nkf3, b_kf3, "Kxf4")
    nkf3, _ = add_san_move(nkf3, b_kf3, "Qf3+")
    nkf3, _ = add_san_move(nkf3, b_kf3, "Kxf3", "Stalemate.")

    # Mainline 2.gxf4
    n9, _ = add_san_move(n9, b9, "gxf4")
    # Subvariation 2...Qh1+!
    b_qh1 = b9.copy()
    nqh1, _ = add_san_move(n9, b_qh1, "Qh1+!")

    # Mainline 2...Qxf2+! 3.Kh3
    n9, _ = add_san_move(n9, b9, "Qxf2+!")
    n9, _ = add_san_move(n9, b9, "Kh3")
    # Subvariation 3...Qg2+!
    b_qg2 = b9.copy()
    nqg2, _ = add_san_move(n9, b_qg2, "Qg2+!")

    # Mainline 3...Qxh2+! 4.Kg4 Qh3+! 5.Kxh3
    n9, _ = add_san_move(n9, b9, "Qxh2+!")
    n9, _ = add_san_move(n9, b9, "Kg4")
    n9, _ = add_san_move(n9, b9, "Qh3+!")
    n9, _ = add_san_move(n9, b9, "Kxh3", "Stalemate.")
    theory_games.append(g9)

    # 17.10: H. Reefschläger -- R. Seppeur, Bundesliga 1983 (17-10)
    # FEN: 1Qq5/7k/3p1p1p/2rPpNpP/4P1P1/5P2/8/1R4K1 b - - 0 1
    h10 = {
        "Event": "Chapter 17: Stalemate Motifs - Reefschläger vs Seppeur 1983 (Example 10)",
        "Site": "Bundesliga", "Date": "1983.??.??", "Round": "17.10",
        "White": "H. Reefschläger", "Black": "R. Seppeur", "Result": "1/2-1/2",
        "FEN": "1Qq5/7k/3p1p1p/2rPpNpP/4P1P1/5P2/8/1R4K1 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "17", "Section": "Theory",
        "Topic": "Double Piece Sacrifice for Stalemate (Example 10)"
    }
    c10 = "Black finds a stalemate idea: without rook and queen, Black has no legal moves!"
    g10 = create_game(h10, fen=h10["FEN"], comment=c10)
    b10 = g10.board()
    # Line 1...Qxb8 2.Rxb8 Rc1+ 3.Kf2 Rc2+ 4.Ke3 Rc3+ 5.Kd2 Rc2+=
    b_qxb = g10.board().copy()
    nq, _ = add_san_move(g10, b_qxb, "Qxb8")
    nq, _ = add_san_move(nq, b_qxb, "Rxb8")
    nq, _ = add_san_move(nq, b_qxb, "Rc1+")
    nq, _ = add_san_move(nq, b_qxb, "Kf2")
    nq, _ = add_san_move(nq, b_qxb, "Rc2+")
    nq, _ = add_san_move(nq, b_qxb, "Ke3")
    nq, _ = add_san_move(nq, b_qxb, "Rc3+")
    nq, _ = add_san_move(nq, b_qxb, "Kd2")
    nq, _ = add_san_move(nq, b_qxb, "Rc2+=")

    n10, _ = add_san_move(g10, b10, "Rc1+!", "Desperado rook check.")
    # Subvariation 2.Rxc1 Qxc1+ 3.Kg2 Qg1+!=
    b_rxc = b10.copy()
    nr, _ = add_san_move(n10, b_rxc, "Rxc1")
    nr, _ = add_san_move(nr, b_rxc, "Qxc1+")
    nr, _ = add_san_move(nr, b_rxc, "Kg2")
    nr, _ = add_san_move(nr, b_rxc, "Qg1+!=")

    # Mainline 2.Kh2 Qc2+ 3.Kh3 Rh1+!
    n10, _ = add_san_move(n10, b10, "Kh2")
    n10, _ = add_san_move(n10, b10, "Qc2+")
    n10, _ = add_san_move(n10, b10, "Kh3")

    # Subvariation 3...Qg2+! 4.Kxg2 Rc2+ 5.Kf1 Rc1+ 6.Ke2 Rc2+ 7.Kd3 Rc3+!=
    b_qg2 = b10.copy()
    nq2, _ = add_san_move(n10, b_qg2, "Qg2+!")
    nq2, _ = add_san_move(nq2, b_qg2, "Kxg2")
    nq2, _ = add_san_move(nq2, b_qg2, "Rc2+")
    nq2, _ = add_san_move(nq2, b_qg2, "Kf1")
    nq2, _ = add_san_move(nq2, b_qg2, "Rc1+")
    nq2, _ = add_san_move(nq2, b_qg2, "Ke2")
    nq2, _ = add_san_move(nq2, b_qg2, "Rc2+")
    nq2, _ = add_san_move(nq2, b_qg2, "Kd3")
    nq2, _ = add_san_move(nq2, b_qg2, "Rc3+!=")

    # Subvariation 3...Rxb1? 4.Qa7+ Kh8 5.Qg7#
    b_rxb = b10.copy()
    nrb, _ = add_san_move(n10, b_rxb, "Rxb1?")
    nrb, _ = add_san_move(nrb, b_rxb, "Qa7+")
    nrb, _ = add_san_move(nrb, b_rxb, "Kh8")
    nrb, _ = add_san_move(nrb, b_rxb, "Qg7#")

    # Mainline 3...Rh1+! 4.Rxh1 Qg2+! 5.Kxg2 stalemate
    n10, _ = add_san_move(n10, b10, "Rh1+!")
    n10, _ = add_san_move(n10, b10, "Rxh1")
    n10, _ = add_san_move(n10, b10, "Qg2+!")
    n10, _ = add_san_move(n10, b10, "Kxg2", "Stalemate.")
    theory_games.append(g10)

    return theory_games


def build_ch17_book_exercises():
    exercises = []

    # Ex 17-1: Reti 1927
    h1 = {
        "Event": "Chapter 17: Exercise 17-1", "Site": "Quality Chess", "Date": "1927.??.??", "Round": "17.11",
        "White": "R. Reti", "Black": "Exercise 17-1", "Result": "1/2-1/2",
        "FEN": "6K1/3nkP2/8/5P2/8/2b5/8/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "17", "Section": "Exercises",
        "Topic": "Exercise 17-1 [**]"
    }
    g1 = create_game(h1, fen=h1["FEN"], comment="White to move and draw [**]. Maximum 2 points.")
    b = g1.board()
    # Refutation 1.f6+? Nxf6+!
    b_err = g1.board().copy()
    ne, _ = add_san_move(g1, b_err, "f6+?")
    ne, _ = add_san_move(ne, b_err, "Nxf6+!")

    n, _ = add_san_move(g1, b, "f8=Q+", "1 point. Promoting with check is required.")
    n, _ = add_san_move(n, b, "Nxf8")
    n, _ = add_san_move(n, b, "f6+", "Deflecting the bishop or king.")

    # Subvariation 2...Bxf6 stalemate
    b_bxf = b.copy()
    nb, _ = add_san_move(n, b_bxf, "Bxf6", "Stalemate.")

    n, _ = add_san_move(n, b, "Ke8")
    n, _ = add_san_move(n, b, "f7+", "1 point. Forcing stalemate.")
    n, _ = add_san_move(n, b, "Ke7", "Stalemate.")
    exercises.append(g1)

    # Ex 17-2: Rinck 1902
    h2 = {
        "Event": "Chapter 17: Exercise 17-2", "Site": "Quality Chess", "Date": "1902.??.??", "Round": "17.12",
        "White": "H. Rinck", "Black": "Exercise 17-2", "Result": "1/2-1/2",
        "FEN": "8/3N3p/8/b6K/4p3/7k/8/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "17", "Section": "Exercises",
        "Topic": "Exercise 17-2 [*]"
    }
    g2 = create_game(h2, fen=h2["FEN"], comment="White to move and draw [*]. 1 point.")
    b = g2.board()
    n, _ = add_san_move(g2, b, "Nf6")
    n, _ = add_san_move(n, b, "e3")
    n, _ = add_san_move(n, b, "Nd5")

    # Subvariation 2...e2 3.Nf4+ and 4.Nxe2=
    b_e2 = b.copy()
    ne2, _ = add_san_move(n, b_e2, "e2")
    ne2, _ = add_san_move(ne2, b_e2, "Nf4+")
    ne2, _ = add_san_move(ne2, b_e2, "Kg3")
    ne2, _ = add_san_move(ne2, b_e2, "Nxe2=")

    n, _ = add_san_move(n, b, "Bd2")
    n, _ = add_san_move(n, b, "Nxe3")
    n, _ = add_san_move(n, b, "Bxe3", "1 point. Stalemate.")
    exercises.append(g2)

    # Ex 17-3: Bron 1979
    h3 = {
        "Event": "Chapter 17: Exercise 17-3", "Site": "Quality Chess", "Date": "1979.??.??", "Round": "17.13",
        "White": "V. Bron", "Black": "Exercise 17-3", "Result": "1/2-1/2",
        "FEN": "6bB/3P4/5K2/7k/8/8/8/7q w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "17", "Section": "Exercises",
        "Topic": "Exercise 17-3 [*]"
    }
    g3 = create_game(h3, fen=h3["FEN"], comment="White to move and draw [*]. 1 point.")
    b = g3.board()
    n, _ = add_san_move(g3, b, "d8=Q")
    n, _ = add_san_move(n, b, "Qh4+")
    n, _ = add_san_move(n, b, "Kg7")
    n, _ = add_san_move(n, b, "Qxd8", "1 point. Stalemate.")
    exercises.append(g3)

    # Ex 17-4: Afek 1983
    h4 = {
        "Event": "Chapter 17: Exercise 17-4", "Site": "Quality Chess", "Date": "1983.??.??", "Round": "17.14",
        "White": "Y. Afek", "Black": "Exercise 17-4", "Result": "1/2-1/2",
        "FEN": "8/r4KP1/6Pk/8/8/8/8/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "17", "Section": "Exercises",
        "Topic": "Exercise 17-4 [**]"
    }
    g4 = create_game(h4, fen=h4["FEN"], comment="White to move and draw [**]. Maximum 2 points.")
    b = g4.board()
    n, _ = add_san_move(g4, b, "Kg8", "1 point.")
    # Subvariation 1...Kxg6 2.Kh8! Rxg7 stalemate
    b_kxg = b.copy()
    nk, _ = add_san_move(n, b_kxg, "Kxg6")
    nk, _ = add_san_move(nk, b_kxg, "Kh8!")
    nk, _ = add_san_move(nk, b_kxg, "Rxg7", "Stalemate.")

    n, _ = add_san_move(n, b, "Rxg7+")
    n, _ = add_san_move(n, b, "Kh8")
    # Subvariation 2...Kxg6 stalemate; 2...Rxg6 stalemate
    b_ra7 = b.copy()
    n_kxg2, _ = add_san_move(n, b_ra7, "Kxg6", "Stalemate.")

    n, _ = add_san_move(n, b, "Ra7")
    n, _ = add_san_move(n, b, "g7", "1 point.")
    n, _ = add_san_move(n, b, "Rxg7", "Stalemate.")
    exercises.append(g4)

    # Ex 17-5: Rinck 1911
    h5 = {
        "Event": "Chapter 17: Exercise 17-5", "Site": "Quality Chess", "Date": "1911.??.??", "Round": "17.15",
        "White": "H. Rinck", "Black": "Exercise 17-5", "Result": "1/2-1/2",
        "FEN": "8/8/3p4/7p/6pP/6K1/4P3/7k w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "17", "Section": "Exercises",
        "Topic": "Exercise 17-5 [*]"
    }
    g5 = create_game(h5, fen=h5["FEN"], comment="White to move and draw [*]. 1 point.")
    b = g5.board()
    n, _ = add_san_move(g5, b, "e4")
    n, _ = add_san_move(n, b, "Kg1")
    n, _ = add_san_move(n, b, "e5")
    n, _ = add_san_move(n, b, "dxe5", "1 point. Stalemate.")
    exercises.append(g5)

    # Ex 17-6: Tomovic -- Vidmar, Ljubljana 1945
    h6 = {
        "Event": "Chapter 17: Exercise 17-6", "Site": "Ljubljana", "Date": "1945.??.??", "Round": "17.16",
        "White": "Tomovic", "Black": "M. Vidmar", "Result": "1/2-1/2",
        "FEN": "8/R4p2/3K3k/4PPp1/6P1/8/8/4r3 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "17", "Section": "Exercises",
        "Topic": "Exercise 17-6 [*]"
    }
    g6 = create_game(h6, fen=h6["FEN"], comment="Black to move and draw [*]. 1 point.")
    b = g6.board()
    n, _ = add_san_move(g6, b, "Rxe5")

    # Subvariation 2.Rxf7 Rd5+!= desperado rook
    b_rxf = b.copy()
    nr, _ = add_san_move(n, b_rxf, "Rxf7")
    nr, _ = add_san_move(nr, b_rxf, "Rd5+!=")

    n, _ = add_san_move(n, b, "Kxe5")
    n, _ = add_san_move(n, b, "f6+", "1 point. Stalemate.")
    exercises.append(g6)

    # Ex 17-7: Chigorin -- Schlechter, Ostend 1905
    h7 = {
        "Event": "Chapter 17: Exercise 17-7", "Site": "Ostend", "Date": "1905.??.??", "Round": "17.17",
        "White": "M. Chigorin", "Black": "C. Schlechter", "Result": "1/2-1/2",
        "FEN": "1k6/2q2p2/1Q3p2/KP3P1p/P6P/8/8/8 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "17", "Section": "Exercises",
        "Topic": "Exercise 17-7 [*]"
    }
    g7 = create_game(h7, fen=h7["FEN"], comment="Black to move and draw [*]. 1 point.")
    b = g7.board()
    n, _ = add_san_move(g7, b, "Ka8", "1 point. Draws immediately.")
    # Subvariation 2.Ka6 Qc8+ 3.Ka5 Qc7!=
    b_ka6 = b.copy()
    nk, _ = add_san_move(n, b_ka6, "Ka6")
    nk, _ = add_san_move(nk, b_ka6, "Qc8+")
    nk, _ = add_san_move(nk, b_ka6, "Ka5")
    nk, _ = add_san_move(nk, b_ka6, "Qc7!=")
    # Subvariation 2.Qxc7 stalemate
    b_qxc = b.copy()
    nq, _ = add_san_move(n, b_qxc, "Qxc7", "Stalemate.")
    exercises.append(g7)

    # Ex 17-8: Stolberg -- Pimenov, Rostov on Don 1941
    h8 = {
        "Event": "Chapter 17: Exercise 17-8", "Site": "Rostov on Don", "Date": "1941.??.??", "Round": "17.18",
        "White": "Stolberg", "Black": "Pimenov", "Result": "1/2-1/2",
        "FEN": "1R6/4Q1pk/2p5/5p1p/4pPqP/8/3r4/1R5K w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "17", "Section": "Exercises",
        "Topic": "Exercise 17-8 [*]"
    }
    g8 = create_game(h8, fen=h8["FEN"], comment="White to move and draw [*]. 1 point.")
    b = g8.board()
    # Refutation 1.Qg5?? Qf3+ 2.Kg1 Qf2+ 3.Kh1 Qh2#
    b_err = g8.board().copy()
    ne, _ = add_san_move(g8, b_err, "Qg5??")
    ne, _ = add_san_move(ne, b_err, "Qf3+")
    ne, _ = add_san_move(ne, b_err, "Kg1")
    ne, _ = add_san_move(ne, b_err, "Qf2+")
    ne, _ = add_san_move(ne, b_err, "Kh1")
    ne, _ = add_san_move(ne, b_err, "Qh2#")

    n, _ = add_san_move(g8, b, "Rh8+", "1 point. White must sacrifice both rooks and queen.")
    # Subvariation 1...Kg6?? 2.Qe6#
    b_kg6 = b.copy()
    nkg, _ = add_san_move(n, b_kg6, "Kg6??")
    nkg, _ = add_san_move(nkg, b_kg6, "Qe6#")

    n, _ = add_san_move(n, b, "Kxh8")
    n, _ = add_san_move(n, b, "Rb8+")
    n, _ = add_san_move(n, b, "Kh7")
    n, _ = add_san_move(n, b, "Rh8+")
    n, _ = add_san_move(n, b, "Kxh8")
    n, _ = add_san_move(n, b, "Qxg7+")
    n, _ = add_san_move(n, b, "Kxg7", "Stalemate.")
    exercises.append(g8)

    # Ex 17-9: V. Titenko -- J. Murey, Moscow 1963
    h9 = {
        "Event": "Chapter 17: Exercise 17-9", "Site": "Moscow", "Date": "1963.??.??", "Round": "17.19",
        "White": "V. Titenko", "Black": "J. Murey", "Result": "1/2-1/2",
        "FEN": "2Q5/8/p3R3/P5pP/3p2P1/3k4/3q4/6K1 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "17", "Section": "Exercises",
        "Topic": "Exercise 17-9 [*]"
    }
    g9 = create_game(h9, fen=h9["FEN"], comment="Black to move and draw [*]. 1 point.")
    b = g9.board()
    # Refutation 1...Qh2+?? 2.Kf1 d3 3.Qxd3+-
    b_err = g9.board().copy()
    ne, _ = add_san_move(g9, b_err, "Qh2+??", "Does not lead to stalemate as Kd2 is available.")
    ne, _ = add_san_move(ne, b_err, "Kf1")

    n, _ = add_san_move(g9, b, "Qc1+!=", "1 point. Forcing stalemate after White recaptures.")
    n, _ = add_san_move(n, b, "Qxc1", "Stalemate.")
    exercises.append(g9)

    # Ex 17-10: G. Lisitsin -- I. Bondarevsky, Leningrad 1950
    h10 = {
        "Event": "Chapter 17: Exercise 17-10", "Site": "Leningrad", "Date": "1950.??.??", "Round": "17.20",
        "White": "G. Lisitsin", "Black": "I. Bondarevsky", "Result": "1/2-1/2",
        "FEN": "8/4R3/8/3k1p2/3np3/4K3/r5B1/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "17", "Section": "Exercises",
        "Topic": "Exercise 17-10 [**]"
    }
    g10 = create_game(h10, fen=h10["FEN"], comment="White to move and draw [**]. Maximum 2 points.")
    b = g10.board()
    # Refutation 1.Re5+?? Kxe5 2.Bxe4 Re2+ 3.Kf4 fxe4-+
    b_err = g10.board().copy()
    ne, _ = add_san_move(g10, b_err, "Re5+?")
    ne, _ = add_san_move(ne, b_err, "Kxe5")
    ne, _ = add_san_move(ne, b_err, "Bxe4")
    ne, _ = add_san_move(ne, b_err, "Re2+")
    ne, _ = add_san_move(ne, b_err, "Kd3")
    ne, _ = add_san_move(ne, b_err, "fxe4", "Black does not take the bishop, winning easily.")

    n, _ = add_san_move(g10, b, "Bxe4+", "1 point.")
    n, _ = add_san_move(n, b, "fxe4")
    n, _ = add_san_move(n, b, "Re5+", "1 point.")

    # Subvariation 2...Kxe5 stalemate
    b_kxe = b.copy()
    nk, _ = add_san_move(n, b_kxe, "Kxe5", "Stalemate.")

    n, _ = add_san_move(n, b, "Kd6")
    n, _ = add_san_move(n, b, "Rxe4", "Theoretical draw (Rook vs Rook and Knight).")
    exercises.append(g10)

    # Ex 17-11: W. Pietzsch -- R. Fuchs, Berlin 1963
    h11 = {
        "Event": "Chapter 17: Exercise 17-11", "Site": "Berlin", "Date": "1963.??.??", "Round": "17.21",
        "White": "W. Pietzsch", "Black": "R. Fuchs", "Result": "1/2-1/2",
        "FEN": "6k1/8/2q1n3/2p1BK1Q/p1Pp4/P2P4/1P6/8 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "17", "Section": "Exercises",
        "Topic": "Exercise 17-11 [*]"
    }
    g11 = create_game(h11, fen=h11["FEN"], comment="Black to move and draw [*]. 1 point.")
    b = g11.board()
    n, _ = add_san_move(g11, b, "Ng7+")
    n, _ = add_san_move(n, b, "Bxg7")
    n, _ = add_san_move(n, b, "Qg6+!=", "1 point.")
    n, _ = add_san_move(n, b, "Kxg6", "Stalemate.")
    exercises.append(g11)

    # Ex 17-12: Rodriguez -- Weisman, Bucharest 1974
    h12 = {
        "Event": "Chapter 17: Exercise 17-12", "Site": "Bucharest", "Date": "1974.??.??", "Round": "17.22",
        "White": "Rodriguez", "Black": "Weisman", "Result": "1/2-1/2",
        "FEN": "8/8/2PQ4/4p2k/4P1qP/4Bp1n/8/5B1K b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "17", "Section": "Exercises",
        "Topic": "Exercise 17-12 [*]"
    }
    g12 = create_game(h12, fen=h12["FEN"], comment="Black to move and draw [*]. 1 point.")
    b = g12.board()
    # Refutation 2.Kh2?? Qxh4+ 3.Kg1 Qg3+-+
    b_kh2 = g12.board().copy()
    n_kh2, _ = add_san_move(g12, b_kh2, "Nf2+")
    nk, _ = add_san_move(n_kh2, b_kh2, "Kh2??")
    nk, _ = add_san_move(nk, b_kh2, "Qxh4+")
    nk, _ = add_san_move(nk, b_kh2, "Kg1")
    nk, _ = add_san_move(nk, b_kh2, "Qg3+-+")

    n, _ = add_san_move(g12, b, "Nf2+")
    n, _ = add_san_move(n, b, "Bxf2")
    n, _ = add_san_move(n, b, "Qh3+", "1 point.")

    # Subvariation 3.Bxh3 stalemate
    b_bxh = b.copy()
    nb, _ = add_san_move(n, b_bxh, "Bxh3", "Stalemate.")

    n, _ = add_san_move(n, b, "Kg1")
    n, _ = add_san_move(n, b, "Qg4+")

    # Subvariation 4.Bg3 Qxg3+ 5.Kh1 Qxh4+ 6.Kg1 Qg3+=
    b_bg3 = b.copy()
    nbg, _ = add_san_move(n, b_bg3, "Bg3")
    nbg, _ = add_san_move(nbg, b_bg3, "Qxg3+")
    nbg, _ = add_san_move(nbg, b_bg3, "Kh1")
    nbg, _ = add_san_move(nbg, b_bg3, "Qxh4+")
    nbg, _ = add_san_move(nbg, b_bg3, "Kg1")
    nbg, _ = add_san_move(nbg, b_bg3, "Qg3+")

    n, _ = add_san_move(n, b, "Kh2")
    n, _ = add_san_move(n, b, "Qh3+", "Perpetual check or stalemate.")
    exercises.append(g12)

    return exercises


def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    pgn_mod_dir = os.path.join(base_dir, "PGN Database", "yusupov_fundamentals_1", "modules")
    pgn_root_dir = os.path.join(base_dir, "PGN Database", "yusupov_fundamentals_1")
    ch_dir = os.path.join(base_dir, "chapters", "yusupov_fundamentals_1", "Chapter17_Stalemate_motifs")
    os.makedirs(pgn_mod_dir, exist_ok=True)
    os.makedirs(ch_dir, exist_ok=True)

    print("Building Chapter 17 Theory PGN...")
    theory_games = build_ch17_theory()
    save_pgn_file(theory_games, os.path.join(pgn_mod_dir, "Chapter17_Theory.pgn"))

    print("Building Chapter 17 Book Exercises PGN...")
    book_exercises = build_ch17_book_exercises()
    save_pgn_file(book_exercises, os.path.join(pgn_mod_dir, "Chapter17_Book_Exercises.pgn"))

    print("Processing Chapter 17 Lichess Exercises PGN...")
    lic_json = os.path.join(ch_dir, "lichess_exercises.json")
    lichess_games = process_lichess_exercises(
        lic_json,
        chapter_num=17,
        chapter_title="Stalemate Motifs"
    )
    save_pgn_file(lichess_games, os.path.join(pgn_mod_dir, "Chapter17_Lichess_Exercises.pgn"))

    print("Building combined Chapter 17 PGN...")
    all_games = theory_games + book_exercises + lichess_games
    master_pgn = os.path.join(pgn_root_dir, "Chapter17_Stalemate_motifs.pgn")
    ch_pgn = os.path.join(ch_dir, "Chapter17_Stalemate_motifs.pgn")
    save_pgn_file(all_games, master_pgn)
    save_pgn_file(all_games, ch_pgn)

    print(f"Chapter 17 PGN generation complete: {len(all_games)} total games/positions.")

if __name__ == "__main__":
    main()
