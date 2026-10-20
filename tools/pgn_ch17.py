"""
Chapter 17: Stalemate Motifs - Complete PGN Generator (Curriculum Standard Compliant)
Course: Build Up Your Chess 1: The Fundamentals
Course ID: yusupov_fundamentals_1
Total Games: 46 (10 Theory Examples + 12 Book Exercises + 24 Practice Exercises)
Strictly adheres to Curriculum Standards:
- Zero hidden moves in comments (all variations playable)
- Mainline-first rule on all games and exercises
- Standard headers (no 'Chapter XX:' prefix, no [Chapter] tag)
- Author names replaced neutrally
- Rich pedagogical theory and 15-point scoring guide on Exercise 12
"""

import os
import sys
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

    # ----------------------------------------------------
    # Diag 17-1: Example 1 - V. Kosyrev 1978
    # ----------------------------------------------------
    h1 = {
        "Event": "Stalemate Motifs - Example 01",
        "Site": "Analysis",
        "Date": "1978.??.??",
        "Round": "17.01",
        "White": "V. Kosyrev",
        "Black": "Study",
        "Result": "1/2-1/2",
        "FEN": "3KQ3/8/1k2b3/4q3/8/8/8/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Queen Sacrifice for Stalemate"
    }
    c1 = (
        "Stalemate Motifs: Queen Sacrifice for Stalemate.\n"
        "Position given as a starting diagram.\n\n"
        "When defending a seemingly hopeless position, do not surrender prematurely. "
        "A final defensive resource is frequently available: saving the game with a stalemate combination. "
        "White saves the game with an immediate queen sacrifice."
    )
    g1 = create_game(h1, fen=h1["FEN"], comment=c1, csl=["Ge6", "Gd8"], cal=["e8e6", "e5e6"])
    b1 = g1.board()

    # Mainline Move 1
    n1, _ = add_san_move(g1, b1, "Qxe6+", "White sacrifices the queen to force stalemate.", cal=["e8e6"])

    # Sidelines under Move 1
    # Line A: 1.Ke7? Bd5+ 2.Kd8 Qc7# (2.Kf8 Qf6+)
    b_a = g1.board().copy()
    na, _ = add_san_move(g1, b_a, "Ke7", "Fails to save White.")
    na, _ = add_san_move(na, b_a, "Bd5+")
    b_a2 = b_a.copy()
    na2, _ = add_san_move(na, b_a, "Kd8")
    add_san_move(na2, b_a, "Qc7#")
    na3, _ = add_san_move(na, b_a2, "Kf8")
    add_san_move(na3, b_a2, "Qf6+")

    # Line B: 1.Qg6? Qd6+ 2.Ke8 Bd7+ 3.Kf7 Be8+
    b_b = g1.board().copy()
    nb, _ = add_san_move(g1, b_b, "Qg6")
    nb, _ = add_san_move(nb, b_b, "Qd6+")
    nb, _ = add_san_move(nb, b_b, "Ke8")
    nb, _ = add_san_move(nb, b_b, "Bd7+")
    nb, _ = add_san_move(nb, b_b, "Kf7")
    add_san_move(nb, b_b, "Be8+")

    # Line C: 1.Qa4? Qf6+ 2.Ke8 Qf7+ 3.Kd8 Qf8+ 4.Qe8 Qd6+
    b_c = g1.board().copy()
    nc, _ = add_san_move(g1, b_c, "Qa4")
    nc, _ = add_san_move(nc, b_c, "Qf6+")
    nc, _ = add_san_move(nc, b_c, "Ke8")
    nc, _ = add_san_move(nc, b_c, "Qf7+")
    nc, _ = add_san_move(nc, b_c, "Kd8")
    nc, _ = add_san_move(nc, b_c, "Qf8+")
    nc, _ = add_san_move(nc, b_c, "Qe8")
    add_san_move(nc, b_c, "Qd6+")

    # Line D: 1.Qf8? Qc7+ 2.Ke8 Qd7#
    b_d = g1.board().copy()
    nd, _ = add_san_move(g1, b_d, "Qf8")
    nd, _ = add_san_move(nd, b_d, "Qc7+")
    nd, _ = add_san_move(nd, b_d, "Ke8")
    add_san_move(nd, b_d, "Qd7#")

    # Mainline continuation 1...Qxe6 stalemate
    add_san_move(n1, b1, "Qxe6", "Stalemate! The white king has no legal moves.", csl=["Rd8", "Re8"])
    theory_games.append(g1)

    # ----------------------------------------------------
    # Diag 17-2: Example 2 - The Desperado Rook
    # ----------------------------------------------------
    h2 = {
        "Event": "Stalemate Motifs - Example 02",
        "Site": "Analysis",
        "Date": "2008.??.??",
        "Round": "17.02",
        "White": "Theoretical Endgame",
        "Black": "Theory Example",
        "Result": "1/2-1/2",
        "FEN": "8/8/8/8/8/k2q4/1R6/2K5 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "The Desperado Rook"
    }
    c2 = (
        "Stalemate Motifs: The Desperado Rook.\n"
        "Position given as a starting diagram.\n\n"
        "White utilizes the stalemate motif to achieve a draw against Black's queen. "
        "Because White's king is completely immobilized on c1, White's rook can sacrifice itself repeatedly with impunity."
    )
    g2 = create_game(h2, fen=h2["FEN"], comment=c2, csl=["Gc1"], cal=["b2a2"])
    b2 = g2.board()

    # Mainline Move 1
    n2, _ = add_san_move(g2, b2, "Ra2+", "Checking along the rank and offering the rook.", cal=["b2a2"])

    # Sideline under Move 1: 1.Rb3+??
    b_err = g2.board().copy()
    ne, _ = add_san_move(g2, b_err, "Rb3+?", "A blunder.", cal=["b2b3"])
    add_san_move(ne, b_err, "Qxb3")

    # Move 1 Black Mainline: 1...Kb4
    n_kb4, _ = add_san_move(n2, b2, "Kb4", "Black king steps forward to evade.")

    # Sideline on 1...Kb3
    b_kb3 = n2.board().copy()
    nkb3, _ = add_san_move(n2, b_kb3, "Kb3", "King steps closer to the rook.")
    nkb3, _ = add_san_move(nkb3, b_kb3, "Ra3+!", "Offering the rook; capturing leads to stalemate.", cal=["a2a3"])
    add_san_move(nkb3, b_kb3, "Kxa3", "Stalemate! The white king has no legal moves.", csl=["Rc1"])

    # Move 2 White Mainline: 2.Rb2+
    n_rb2, _ = add_san_move(n_kb4, b2, "Rb2+", "Continuing to harass the king.", cal=["a2b2"])

    # Move 2 Black Mainline: 2...Kc4
    n_kc4, _ = add_san_move(n_rb2, b2, "Kc4", "Seeking shelter on the c-file.")

    # Sideline on 2...Kc3
    b_kc3 = n_rb2.board().copy()
    nkc3, _ = add_san_move(n_rb2, b_kc3, "Kc3")
    nkc3, _ = add_san_move(nkc3, b_kc3, "Rb3+!", "Desperado rook sacrifice.", cal=["b2b3"])
    add_san_move(nkc3, b_kc3, "Kxb3", "Stalemate!", csl=["Rc1"])

    # Mainline 3.Rc2+ Kd4 4.Rd2
    n_rc2, _ = add_san_move(n_kc4, b2, "Rc2+", "Checking along the c-file.", cal=["b2c2"])
    n_kd4, _ = add_san_move(n_rc2, b2, "Kd4", "There is no other way for Black to escape the checks.")
    add_san_move(n_kd4, b2, "Rd2", "Pinning the queen and securing an immediate theoretical draw.", cal=["c2d2", "d2d3"])
    theory_games.append(g2)

    # ----------------------------------------------------
    # Diag 17-3: Example 3 - M. Chigorin vs S. Tarrasch 1905
    # ----------------------------------------------------
    h3 = {
        "Event": "Stalemate Motifs - Example 03",
        "Site": "Ostend",
        "Date": "1905.??.??",
        "Round": "17.03",
        "White": "M. Chigorin",
        "Black": "S. Tarrasch",
        "Result": "1/2-1/2",
        "FEN": "8/6pp/5p2/5PP1/4k1KP/8/8/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Pawn Ending Fortress and Stalemate"
    }
    c3 = (
        "Stalemate Motifs: Pawn Ending Fortress and Stalemate.\n"
        "Position given as a starting diagram.\n\n"
        "The black king is exceptionally active, but White constructs an impenetrable fortress using a stalemate barrier."
    )
    g3 = create_game(h3, fen=h3["FEN"], comment=c3, csl=["Gg6", "Gh5"], cal=["g5g6", "g4h5"])
    b3 = g3.board()

    # Mainline Move 1 White: 1.g6!
    n3, _ = add_san_move(g3, b3, "g6", "Fixing the pawn structure and establishing the fortress.", cal=["g5g6"])

    # Sideline Move 1 White: 1.h5?
    b_h5 = g3.board().copy()
    nh5, _ = add_san_move(g3, b_h5, "h5?", "Fails to create the stalemate barrier.")
    add_san_move(nh5, b_h5, "h6", "Black fixes White's pawns and wins easily.")

    # Mainline Move 1 Black: 1...h6
    n_h6, _ = add_san_move(n3, b3, "h6", "Black keeps the kingside closed.")

    # Sideline Move 1 Black: 1...hxg6
    b_hxg = n3.board().copy()
    nhxg, _ = add_san_move(n3, b_hxg, "hxg6")
    nhxg, _ = add_san_move(nhxg, b_hxg, "fxg6")
    nhxg, _ = add_san_move(nhxg, b_hxg, "f5+")
    nhxg, _ = add_san_move(nhxg, b_hxg, "Kg5")
    nhxg, _ = add_san_move(nhxg, b_hxg, "f4")
    nhxg, _ = add_san_move(nhxg, b_hxg, "h5")
    nhxg, _ = add_san_move(nhxg, b_hxg, "f3")
    add_san_move(nhxg, b_hxg, "h6", "Both pawns promote simultaneously, leading to a draw.")

    # Mainline Move 2 White: 2.Kh5!
    n_kh5, _ = add_san_move(n_h6, b3, "Kh5", "Stepping into the corner. Black cannot capture the f5-pawn because of stalemate!", cal=["g4h5"])

    # Subvariation 2...Kxf5 stalemate
    b_kxf = n_kh5.board().copy()
    add_san_move(n_kh5, b_kxf, "Kxf5", "Stalemate! The white king and pawns are completely locked.", csl=["Rh5"])
    theory_games.append(g3)

    # ----------------------------------------------------
    # Diag 17-4: Example 4 - A. Selesniev 1930
    # ----------------------------------------------------
    h4 = {
        "Event": "Stalemate Motifs - Example 04",
        "Site": "Analysis",
        "Date": "1930.??.??",
        "Round": "17.04",
        "White": "A. Selesniev",
        "Black": "Study",
        "Result": "1/2-1/2",
        "FEN": "8/p7/8/Pp6/4k3/2K5/8/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Pawn Stalemate Trap"
    }
    c4 = (
        "Stalemate Motifs: Pawn Stalemate Trap in King and Pawn Ending.\n"
        "Position given as a starting diagram.\n\n"
        "A classic stalemate defense in a pawn ending. White deliberately boxes his own king into the corner to enforce a draw."
    )
    g4 = create_game(h4, fen=h4["FEN"], comment=c4, csl=["Ga6", "Ga5"], cal=["a5a6", "c3b4", "b4a5"])
    b4 = g4.board()

    n4, _ = add_san_move(g4, b4, "a6", "Fixing the a7-pawn and establishing the stalemate corner.", cal=["a5a6"])
    n4, _ = add_san_move(n4, b4, "Kd5")
    n_kb4, _ = add_san_move(n4, b4, "Kb4", "Attacking the b5-pawn.", cal=["c3b4"])

    # Sideline 2...Kd4
    b_kd4 = n_kb4.board().copy()
    nkd4, _ = add_san_move(n_kb4, b_kd4, "Kd4")
    nkd4, _ = add_san_move(nkd4, b_kd4, "Kxb5")
    nkd4, _ = add_san_move(nkd4, b_kd4, "Kd5")
    nkd4, _ = add_san_move(nkd4, b_kd4, "Kb4")
    nkd4, _ = add_san_move(nkd4, b_kd4, "Kc6")
    add_san_move(nkd4, b_kd4, "Ka5", "Reaches the same stalemate draw.")

    n4, _ = add_san_move(n_kb4, b4, "Kc6", "Defending the pawn.")
    n4, _ = add_san_move(n4, b4, "Ka5", "Stepping into the corner! White deliberately corners his own king.", cal=["b4a5"])
    add_san_move(n4, b4, "Kc5", "Stalemate! White has no legal moves with king or pawn.", csl=["Ra5"])
    theory_games.append(g4)

    # ----------------------------------------------------
    # Diag 17-5: Example 5 - R. Huebner vs A. Adorjan 1980
    # ----------------------------------------------------
    h5 = {
        "Event": "Stalemate Motifs - Example 05",
        "Site": "Bad Lauterberg",
        "Date": "1980.??.??",
        "Round": "17.05",
        "White": "R. Huebner",
        "Black": "A. Adorjan",
        "Result": "1/2-1/2",
        "FEN": "8/p7/1p3k2/1P4RK/7p/2r4P/8/8 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Endgame Stalemate Blunder"
    }
    c5 = (
        "Stalemate Motifs: Endgame Stalemate Blunder.\n"
        "Position given as a starting diagram.\n\n"
        "When little material remains, extraordinary care is required against stalemate traps. "
        "Black has an easily winning advantage, but falls into a sudden stalemate trap by seeking to simplify."
    )
    g5 = create_game(h5, fen=h5["FEN"], comment=c5, csl=["Gh5", "Gc5"], cal=["c3c5", "g5g6"])
    b5 = g5.board()

    # Mainline Move 1 Black: 1...Rc5??
    n5, _ = add_san_move(g5, b5, "Rc5", "A catastrophic blunder. Intending to force an exchange of rooks into an easily won pawn ending, Black completely overlooks the stalemate resource.", cal=["c3c5"])

    # Sideline: 1...Rxh3 wins effortlessly
    b_win = g5.board().copy()
    add_san_move(g5, b_win, "Rxh3", "Wins effortlessly for Black, capturing White's remaining pawn and maintaining complete control.", cal=["c3h3"])

    # Mainline continuation
    n5, _ = add_san_move(n5, b5, "Kxh4", "Accepting the trade under ideal stalemate terms.", cal=["h5h4"])
    add_san_move(n5, b5, "Rxg5", "Stalemate! The white king has no legal moves and neither pawn can advance.", csl=["Rh4"])
    theory_games.append(g5)

    # ----------------------------------------------------
    # Diag 17-6: Example 6 - C. Schlechter vs H. Wolf 1906
    # ----------------------------------------------------
    h6 = {
        "Event": "Stalemate Motifs - Example 06",
        "Site": "Nuremberg",
        "Date": "1906.??.??",
        "Round": "17.06",
        "White": "C. Schlechter",
        "Black": "H. Wolf",
        "Result": "1/2-1/2",
        "FEN": "8/8/8/8/1P4p1/r3k1P1/7P/1R4K1 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Desperado Rook Trap"
    }
    c6 = (
        "Stalemate Motifs: Desperado Rook Trap.\n"
        "Position given as a starting diagram.\n\n"
        "In a lost position, Black sets a crafty final trap. If White pushes carelessly, Black's rook sacrifices itself to seal a stalemate draw."
    )
    g6 = create_game(h6, fen=h6["FEN"], comment=c6, csl=["Ge3", "Ge1"], cal=["e3f3", "a3e3"])
    b6 = g6.board()

    n6, _ = add_san_move(g6, b6, "Kf3", "Stepping toward the white king.", cal=["e3f3"])
    n6, _ = add_san_move(n6, b6, "b5", "Pushing the passed pawn.", cal=["b4b5"])
    n6, _ = add_san_move(n6, b6, "Re3", "Preparing the desperado sacrifice.", cal=["a3e3"])

    # Move 3 Mainline: 3.b6??
    n_b6, _ = add_san_move(n6, b6, "b6", "A fatal blunder. White pushes the pawn without watching the back rank.", cal=["b5b6"])

    # Sideline on Move 3 White: 3.Kf1!
    b_cor = n6.board().copy()
    nc, _ = add_san_move(n6, b_cor, "Kf1", "Winning for White. Securing the back rank and neutralizing Black's stalemate threats.", cal=["g1f1"])
    nc, _ = add_san_move(nc, b_cor, "Ra3")
    nc, _ = add_san_move(nc, b_cor, "b6")
    nc, _ = add_san_move(nc, b_cor, "Ra8")
    nc, _ = add_san_move(nc, b_cor, "b7")
    add_san_move(nc, b_cor, "Rb8")

    n_re1, _ = add_san_move(n_b6, b6, "Re1+", "The desperado rook check! White has no alternative but to capture.", cal=["e3e1"])
    add_san_move(n_re1, b6, "Rxe1", "Stalemate! Black's king has no moves and Black's pawn on g4 is blocked.", csl=["Rf3"])
    theory_games.append(g6)

    # ----------------------------------------------------
    # Diag 17-7: Example 7 - R. Reti 1922
    # ----------------------------------------------------
    h7 = {
        "Event": "Stalemate Motifs - Example 07",
        "Site": "Analysis",
        "Date": "1922.??.??",
        "Round": "17.07",
        "White": "R. Reti",
        "Black": "Study",
        "Result": "1/2-1/2",
        "FEN": "8/8/8/B1p5/2K5/k1N5/1p6/8 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Underpromotion Stalemate Trap"
    }
    c7 = (
        "Stalemate Motifs: Underpromotion Stalemate Trap in Endgame Studies.\n"
        "Position given as a starting diagram.\n\n"
        "Endgame studies present rich illustrations of elegant piece sacrifices to enforce stalemate. "
        "Here Black promotes, and then lures White into a stalemate dilemma."
    )
    g7 = create_game(h7, fen=h7["FEN"], comment=c7, csl=["Ga3", "Ga4"], cal=["b2b1", "a3a4"])
    b7 = g7.board()

    n7, _ = add_san_move(g7, b7, "b1=Q", "Promoting to a queen to force the knight capture.", cal=["b2b1"])
    n7, _ = add_san_move(n7, b7, "Nxb1+", "Forced capture with check.", cal=["c3b1"])
    n_ka4, _ = add_san_move(n7, b7, "Ka4", "A stunning move! Black attacks the bishop and completely boxes his own king.", cal=["a3a4"])

    # Mainline 3.Be1 stalemate
    add_san_move(n_ka4, b7, "Be1", "Stalemate! The black king has no moves and the c5-pawn is blocked.", csl=["Ra4"])

    # Sidelines on Move 3 White:
    b_bd2 = n_ka4.board().copy()
    add_san_move(n_ka4, b_bd2, "Bd2", "Stalemate! White cannot move without sealing Black's king.", csl=["Ra4"])

    b_bc7 = n_ka4.board().copy()
    add_san_move(n_ka4, b_bc7, "Bc7", "Stalemate!", csl=["Ra4"])

    b_bb6 = n_ka4.board().copy()
    add_san_move(n_ka4, b_bb6, "Bb6", "Stalemate!", csl=["Ra4"])

    b_nc3 = n_ka4.board().copy()
    nnc3, _ = add_san_move(n_ka4, b_nc3, "Nc3+")
    add_san_move(nnc3, b_nc3, "Kxa5", "Draw.")
    theory_games.append(g7)

    # ----------------------------------------------------
    # Diag 17-8: Example 8 - G. Nadareishvili 1973
    # ----------------------------------------------------
    h8 = {
        "Event": "Stalemate Motifs - Example 08",
        "Site": "Analysis",
        "Date": "1973.??.??",
        "Round": "17.08",
        "White": "G. Nadareishvili",
        "Black": "Study",
        "Result": "1/2-1/2",
        "FEN": "8/8/1k6/pP6/K7/Pn6/3B4/2b5 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Bishop Sacrifice Stalemate"
    }
    c8 = (
        "Stalemate Motifs: Bishop Sacrifice Stalemate.\n"
        "Position given as a starting diagram.\n\n"
        "The only way for White to draw is a remarkable bishop sacrifice that neutralizes Black's mating network."
    )
    g8 = create_game(h8, fen=h8["FEN"], comment=c8, csl=["Gb4", "Ga4"], cal=["d2b4", "a5b4"])
    b8 = g8.board()

    # Move 1 White Mainline: 1.Bb4!!
    n8, _ = add_san_move(g8, b8, "Bb4", "The stunning drawing resource! White sacrifices the bishop to deflect the a5-pawn.", cal=["d2b4"])

    # Sideline 1: 1.Kxb3?
    b_kxb = g8.board().copy()
    nk, _ = add_san_move(g8, b_kxb, "Kxb3?")
    add_san_move(nk, b_kxb, "Bxd2", "Winning easily for Black.")

    # Sideline 2: 1.Bxc1?
    b_bxc = g8.board().copy()
    nb, _ = add_san_move(g8, b_bxc, "Bxc1?", "Seems obvious, but runs into checkmate.")
    b_bxc2 = b_bxc.copy()
    add_san_move(nb, b_bxc, "Nc5#", "Checkmate! The knight delivers an abrupt mate.", cal=["b3c5"])
    add_san_move(nb, b_bxc2, "Nxc1", "Stalemate.")

    # Move 1 Black Mainline: 1...axb4
    n_axb, _ = add_san_move(n8, b8, "axb4", "Black accepts the sacrifice.")

    # Move 2 White Mainline: 2.axb4!
    n_axb2, _ = add_san_move(n_axb, b8, "axb4", "White recaptures with the pawn, maintaining the stalemate shield.", cal=["a3b4"])

    # Sideline 2.Kxb3?
    b_k2 = n_axb.board().copy()
    nk2, _ = add_san_move(n_axb, b_k2, "Kxb3?")
    add_san_move(nk2, b_k2, "Bxa3", "Winning for Black.")

    # Move 2 Black Mainline: 2...Nd4
    add_san_move(n_axb2, b8, "Nd4", "Stalemate! Either the knight falls or White is stalemated.", csl=["Ra4"])
    theory_games.append(g8)

    # ----------------------------------------------------
    # Diag 17-9: Example 9 - Karaksoni vs Borbeli 1948
    # ----------------------------------------------------
    h9 = {
        "Event": "Stalemate Motifs - Example 09",
        "Site": "Oradja",
        "Date": "1948.??.??",
        "Round": "17.09",
        "White": "Karaksoni",
        "Black": "Borbeli",
        "Result": "1/2-1/2",
        "FEN": "8/1Q6/4kpn1/5N2/3PP3/6P1/5PKP/4q3 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Middlegame Stalemate Sacrifices"
    }
    c9 = (
        "Stalemate Motifs: Middlegame Stalemate Sacrifices.\n"
        "Position given as a starting diagram.\n\n"
        "While rare in the middlegame, stalemate combinations can be extraordinarily powerful "
        "when the defending king is trapped and all remaining mobile pieces can be sacrificed."
    )
    g9 = create_game(h9, fen=h9["FEN"], comment=c9, csl=["Ge6", "Gf4"], cal=["g6f4", "e1f2"])
    b9 = g9.board()

    # Move 1 Black Mainline: 1...Nf4+!
    n9, _ = add_san_move(g9, b9, "Nf4+", "Sacrificing the knight to begin the clearing combination.", cal=["g6f4"])

    # Move 2 White Mainline: 2.gxf4
    n_gxf4, _ = add_san_move(n9, b9, "gxf4", "White accepts the knight sacrifice.")

    # Sideline on Move 2 White: 2.Kf3
    b_kf3 = n9.board().copy()
    nkf3, _ = add_san_move(n9, b_kf3, "Kf3")
    nkf3, _ = add_san_move(nkf3, b_kf3, "Qe2+")
    nkf3, _ = add_san_move(nkf3, b_kf3, "Kxf4")
    nkf3, _ = add_san_move(nkf3, b_kf3, "Qf3+")
    add_san_move(nkf3, b_kf3, "Kxf3", "Stalemate!", csl=["Re6"])

    # Move 2 Black Mainline: 2...Qxf2+!
    n_qxf2, _ = add_san_move(n_gxf4, b9, "Qxf2+", "Sacrificing the queen on the f2-square!", cal=["e1f2"])

    # Sideline on Move 2 Black: 2...Qh1+!
    b_qh1 = n_gxf4.board().copy()
    nqh1, _ = add_san_move(n_gxf4, b_qh1, "Qh1+", "Alternative queen sacrifice.")
    add_san_move(nqh1, b_qh1, "Kxh1", "Stalemate!", csl=["Re6"])

    # Move 3 White Mainline: 3.Kh3
    n_kh3, _ = add_san_move(n_qxf2, b9, "Kh3", "The king tries to flee.")

    # Move 3 Black Mainline: 3...Qxh2+!
    n_qxh2, _ = add_san_move(n_kh3, b9, "Qxh2+", "Offering the queen again on h2!", cal=["f2h2"])

    # Sideline on Move 3 Black: 3...Qg2+!
    b_qg2 = n_kh3.board().copy()
    nqg2, _ = add_san_move(n_kh3, b_qg2, "Qg2+")
    add_san_move(nqg2, b_qg2, "Kxg2", "Stalemate!", csl=["Re6"])

    # Move 4 White Mainline: 4.Kg4
    n_kg4, _ = add_san_move(n_qxh2, b9, "Kg4", "The king continues running.")

    # Move 4 Black Mainline: 4...Qh3+!
    n_qh3, _ = add_san_move(n_kg4, b9, "Qh3+", "A final queen sacrifice that forces capture!", cal=["h2h3"])

    # Move 5 White Mainline: 5.Kxh3
    add_san_move(n_qh3, b9, "Kxh3", "Stalemate! Black's king has no legal moves.", csl=["Re6"])
    theory_games.append(g9)

    # ----------------------------------------------------
    # Diag 17-10: Example 10 - H. Reefschlaeger vs R. Seppeur 1983
    # ----------------------------------------------------
    h10 = {
        "Event": "Stalemate Motifs - Example 10",
        "Site": "Bundesliga",
        "Date": "1983.??.??",
        "Round": "17.10",
        "White": "H. Reefschlaeger",
        "Black": "R. Seppeur",
        "Result": "1/2-1/2",
        "FEN": "1Qq5/7k/3p1p1p/2rPpNpP/4P1P1/5P2/8/1R4K1 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Theory",
        "Topic": "Double Piece Sacrifice for Stalemate"
    }
    c10 = (
        "Stalemate Motifs: Double Piece Sacrifice for Stalemate.\n"
        "Position given as a starting diagram.\n\n"
        "If Black did not have his rook and queen, he would have no legal moves. "
        "Black finds a sensational stalemate combination by sacrificing both heavy pieces."
    )
    g10 = create_game(h10, fen=h10["FEN"], comment=c10, csl=["Gh7", "Gc1"], cal=["c5c1", "c8c2"])
    b10 = g10.board()

    # Move 1 Black Mainline: 1...Rc1+!
    n10, _ = add_san_move(g10, b10, "Rc1+", "Desperado rook check along the first rank.", cal=["c5c1"])

    # Sideline on Move 1 Black: 1...Qxb8
    b_qxb = g10.board().copy()
    nq, _ = add_san_move(g10, b_qxb, "Qxb8")
    nq, _ = add_san_move(nq, b_qxb, "Rxb8")
    nq, _ = add_san_move(nq, b_qxb, "Rc1+")
    nq, _ = add_san_move(nq, b_qxb, "Kf2")
    nq, _ = add_san_move(nq, b_qxb, "Rc2+")
    nq, _ = add_san_move(nq, b_qxb, "Ke3")
    nq, _ = add_san_move(nq, b_qxb, "Rc3+")
    nq, _ = add_san_move(nq, b_qxb, "Kd2")
    add_san_move(nq, b_qxb, "Rc2+", "Perpetual check secures the draw.")

    # Move 2 White Mainline: 2.Kh2
    n_kh2, _ = add_san_move(n10, b10, "Kh2", "White avoids the immediate rook exchange.")

    # Sideline on Move 2 White: 2.Rxc1
    b_rxc = n10.board().copy()
    nr, _ = add_san_move(n10, b_rxc, "Rxc1")
    nr, _ = add_san_move(nr, b_rxc, "Qxc1+")
    nr, _ = add_san_move(nr, b_rxc, "Kg2")
    add_san_move(nr, b_rxc, "Qg1+", "Perpetual check or stalemate after capture.")

    # Move 2 Black Mainline: 2...Qc2+
    n_qc2, _ = add_san_move(n_kh2, b10, "Qc2+", "Checking along the second rank.", cal=["c8c2"])

    # Move 3 White Mainline: 3.Kh3
    n_kh3_10, _ = add_san_move(n_qc2, b10, "Kh3", "King steps to the h3-square.")

    # Move 3 Black Mainline: 3...Rh1+!
    n_rh1, _ = add_san_move(n_kh3_10, b10, "Rh1+", "The brilliant rook sacrifice!", cal=["c1h1"])

    # Sidelines on Move 3 Black:
    # Subvariation 3...Qg2+!
    b_qg2 = n_kh3_10.board().copy()
    nq2, _ = add_san_move(n_kh3_10, b_qg2, "Qg2+")
    nq2, _ = add_san_move(nq2, b_qg2, "Kxg2")
    nq2, _ = add_san_move(nq2, b_qg2, "Rc2+")
    nq2, _ = add_san_move(nq2, b_qg2, "Kf1")
    nq2, _ = add_san_move(nq2, b_qg2, "Rc1+")
    nq2, _ = add_san_move(nq2, b_qg2, "Ke2")
    nq2, _ = add_san_move(nq2, b_qg2, "Rc2+")
    nq2, _ = add_san_move(nq2, b_qg2, "Kd3")
    add_san_move(nq2, b_qg2, "Rc3+", "Draw.")

    # Subvariation 3...Rxb1?
    b_rxb = n_kh3_10.board().copy()
    nrb, _ = add_san_move(n_kh3_10, b_rxb, "Rxb1?")
    nrb, _ = add_san_move(nrb, b_rxb, "Qa7+")
    nrb, _ = add_san_move(nrb, b_rxb, "Kh8")
    add_san_move(nrb, b_rxb, "Qg7#", "Checkmate! Careless play loses.")

    # Move 4 White Mainline: 4.Rxh1
    n_rxh1, _ = add_san_move(n_rh1, b10, "Rxh1", "White must capture.")

    # Move 4 Black Mainline: 4...Qg2+!
    n_qg2_fin, _ = add_san_move(n_rxh1, b10, "Qg2+", "The final queen deflection!", cal=["c2g2"])

    # Move 5 White Mainline: 5.Kxg2
    add_san_move(n_qg2_fin, b10, "Kxg2", "Stalemate! The black king and pawns are completely locked.", csl=["Rh7"])
    theory_games.append(g10)

    return theory_games


def build_ch17_book_exercises():
    exercises = []

    # ----------------------------------------------------
    # Ex 17-1: Reti 1927
    # ----------------------------------------------------
    h1 = {
        "Event": "Stalemate Motifs - Exercise 01",
        "Site": "Quality Chess",
        "Date": "1927.??.??",
        "Round": "17.11",
        "White": "R. Reti",
        "Black": "Exercise 17-01",
        "Result": "1/2-1/2",
        "FEN": "6K1/3nkP2/8/5P2/8/2b5/8/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Pawn Promotion and Stalemate"
    }
    c1 = (
        "Exercise 17-01 (2 Stars / 2 Points)\n"
        "Position given as a starting diagram.\n\n"
        "White to move and draw. Maximum 2 points."
    )
    g1 = create_game(h1, fen=h1["FEN"], comment=c1, csl=["Gf8", "Gf6"], cal=["f7f8", "f5f6"])
    b = g1.board()

    # Move 1 White Mainline: 1.f8=Q+!
    n, _ = add_san_move(g1, b, "f8=Q+", "1 point. Promoting with check is required.", cal=["f7f8"])

    # Sideline 1.f6+?
    b_err = g1.board().copy()
    ne, _ = add_san_move(g1, b_err, "f6+?", "Fails to save White.")
    add_san_move(ne, b_err, "Nxf6+", "Winning easily for Black.")

    # Move 1 Black Mainline: 1...Nxf8
    n, _ = add_san_move(n, b, "Nxf8", "Black must capture the newly promoted queen.")

    # Move 2 White Mainline: 2.f6+!
    n, _ = add_san_move(n, b, "f6+", "Deflecting the bishop or king.", cal=["f5f6"])

    # Move 2 Black Mainline: 2...Ke8
    n_ke8, _ = add_san_move(n, b, "Ke8", "King retreats to e8.")

    # Sideline 2...Bxf6
    b_bxf = n.board().copy()
    add_san_move(n, b_bxf, "Bxf6", "Stalemate! Black captures the pawn and seals the draw immediately.", csl=["Rg8"])

    # Move 3 White Mainline: 3.f7+!
    n_f7, _ = add_san_move(n_ke8, b, "f7+", "1 point. Pushing the pawn to force stalemate.", cal=["f6f7"])

    # Move 3 Black Mainline: 3...Ke7
    add_san_move(n_f7, b, "Ke7", "Stalemate! White has no legal moves.", csl=["Rg8"])
    exercises.append(g1)

    # ----------------------------------------------------
    # Ex 17-2: Rinck 1902
    # ----------------------------------------------------
    h2 = {
        "Event": "Stalemate Motifs - Exercise 02",
        "Site": "Quality Chess",
        "Date": "1902.??.??",
        "Round": "17.12",
        "White": "H. Rinck",
        "Black": "Exercise 17-02",
        "Result": "1/2-1/2",
        "FEN": "8/3N3p/8/b6K/4p3/7k/8/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Knight Sacrifice Stalemate"
    }
    c2 = (
        "Exercise 17-02 (1 Star / 1 Point)\n"
        "Position given as a starting diagram.\n\n"
        "White to move and draw. 1 point."
    )
    g2 = create_game(h2, fen=h2["FEN"], comment=c2, csl=["Gf6", "Gd5", "Ge3"], cal=["d7f6", "f6d5", "d5e3"])
    b = g2.board()

    n, _ = add_san_move(g2, b, "Nf6", "Maneuvering the knight toward the passed pawn.", cal=["d7f6"])
    n, _ = add_san_move(n, b, "e3", "Pushing the pawn forward.")
    n, _ = add_san_move(n, b, "Nd5", "Targeting the e3-pawn.", cal=["f6d5"])

    # Move 2 Black Mainline: 2...Bd2
    n_bd2, _ = add_san_move(n, b, "Bd2", "Black defends the pawn.")

    # Sideline 2...e2
    b_e2 = n.board().copy()
    ne2, _ = add_san_move(n, b_e2, "e2")
    ne2, _ = add_san_move(ne2, b_e2, "Nf4+")
    ne2, _ = add_san_move(ne2, b_e2, "Kg3")
    add_san_move(ne2, b_e2, "Nxe2", "Eliminating the pawn and securing the draw.")

    # Move 3 Mainline
    n_nxe3, _ = add_san_move(n_bd2, b, "Nxe3", "1 point. Sacrificing the knight for the pawn.", cal=["d5e3"])
    add_san_move(n_nxe3, b, "Bxe3", "Stalemate! The white king is immobilized on h5 with pawns locked.", csl=["Rh5"])
    exercises.append(g2)

    # ----------------------------------------------------
    # Ex 17-3: Bron 1979
    # ----------------------------------------------------
    h3 = {
        "Event": "Stalemate Motifs - Exercise 03",
        "Site": "Quality Chess",
        "Date": "1979.??.??",
        "Round": "17.13",
        "White": "V. Bron",
        "Black": "Exercise 17-03",
        "Result": "1/2-1/2",
        "FEN": "6bB/3P4/5K2/7k/8/8/8/7q w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Queen Promotion Stalemate"
    }
    c3 = (
        "Exercise 17-03 (1 Star / 1 Point)\n"
        "Position given as a starting diagram.\n\n"
        "White to move and draw. 1 point."
    )
    g3 = create_game(h3, fen=h3["FEN"], comment=c3, csl=["Gd8", "Gg7"], cal=["d7d8", "f6g7"])
    b = g3.board()

    n, _ = add_san_move(g3, b, "d8=Q", "Promoting the pawn to a queen.", cal=["d7d8"])
    n, _ = add_san_move(n, b, "Qh4+", "Checking the king along the diagonal.")
    n_kg7, _ = add_san_move(n, b, "Kg7", "Stepping to g7, offering the queen.", cal=["f6g7"])

    # Move 2 Black Mainline: 2...Qxd8
    add_san_move(n_kg7, b, "Qxd8", "1 point. Stalemate! The white king and bishop have no legal moves.", csl=["Rg7"])

    # Sideline 2...Qg5+
    b_qg5 = n_kg7.board().copy()
    nqg5, _ = add_san_move(n_kg7, b_qg5, "Qg5+")
    add_san_move(nqg5, b_qg5, "Kf8", "White escapes the checks.")
    exercises.append(g3)

    # ----------------------------------------------------
    # Ex 17-4: Afek 1983
    # ----------------------------------------------------
    h4 = {
        "Event": "Stalemate Motifs - Exercise 04",
        "Site": "Quality Chess",
        "Date": "1983.??.??",
        "Round": "17.14",
        "White": "Y. Afek",
        "Black": "Exercise 17-04",
        "Result": "1/2-1/2",
        "FEN": "8/r4KP1/6Pk/8/8/8/8/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Corner Stalemate Defense"
    }
    c4 = (
        "Exercise 17-04 (2 Stars / 2 Points)\n"
        "Position given as a starting diagram.\n\n"
        "White to move and draw. Maximum 2 points."
    )
    g4 = create_game(h4, fen=h4["FEN"], comment=c4, csl=["Gg8", "Gh8"], cal=["f7g8", "g8h8"])
    b = g4.board()

    # Move 1 White Mainline: 1.Kg8!
    n_kg8, _ = add_san_move(g4, b, "Kg8", "1 point. Stepping to the corner.", cal=["f7g8"])

    # Move 1 Black Mainline: 1...Rxg7+
    n_rxg7, _ = add_san_move(n_kg8, b, "Rxg7+", "Black captures the pawn with check.")

    # Sideline 1...Kxg6
    b_kxg = n_kg8.board().copy()
    nk, _ = add_san_move(n_kg8, b_kxg, "Kxg6")
    nk, _ = add_san_move(nk, b_kxg, "Kh8")
    add_san_move(nk, b_kxg, "Rxg7", "Stalemate!", csl=["Rh8"])

    # Move 2 White Mainline: 2.Kh8!
    n_kh8, _ = add_san_move(n_rxg7, b, "Kh8", "Stepping into the corner square h8.", cal=["g8h8"])

    # Move 2 Black Mainline: 2...Ra7
    n_ra7, _ = add_san_move(n_kh8, b, "Ra7", "Black rook retreats along the seventh rank.")

    # Sidelines on Move 2 Black:
    b_kxg2 = n_kh8.board().copy()
    add_san_move(n_kh8, b_kxg2, "Kxg6", "Stalemate!", csl=["Rh8"])

    b_rxg6 = n_kh8.board().copy()
    add_san_move(n_kh8, b_rxg6, "Rxg6", "Stalemate!", csl=["Rh8"])

    # Move 3 Mainline
    n_g7, _ = add_san_move(n_ra7, b, "g7", "1 point. Advancing the pawn to enforce stalemate.", cal=["g6g7"])
    add_san_move(n_g7, b, "Rxg7", "Stalemate! The white king has no legal moves.", csl=["Rh8"])
    exercises.append(g4)

    # ----------------------------------------------------
    # Ex 17-5: Rinck 1911
    # ----------------------------------------------------
    h5 = {
        "Event": "Stalemate Motifs - Exercise 05",
        "Site": "Quality Chess",
        "Date": "1911.??.??",
        "Round": "17.15",
        "White": "H. Rinck",
        "Black": "Exercise 17-05",
        "Result": "1/2-1/2",
        "FEN": "8/8/3p4/7p/6pP/6K1/4P3/7k w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Pawn Break Stalemate"
    }
    c5 = (
        "Exercise 17-05 (1 Star / 1 Point)\n"
        "Position given as a starting diagram.\n\n"
        "White to move and draw. 1 point."
    )
    g5 = create_game(h5, fen=h5["FEN"], comment=c5, csl=["Ge4", "Ge5"], cal=["e2e4", "e4e5"])
    b = g5.board()

    n, _ = add_san_move(g5, b, "e4", "Opening the way for the e-pawn advance.", cal=["e2e4"])
    n, _ = add_san_move(n, b, "Kg1", "The black king steps out.")
    n, _ = add_san_move(n, b, "e5", "Pushing the pawn to force Black's capture.", cal=["e4e5"])
    add_san_move(n, b, "dxe5", "1 point. Stalemate! White has no legal moves.", csl=["Rg3"])
    exercises.append(g5)

    # ----------------------------------------------------
    # Ex 17-6: Tomovic vs Vidmar 1945
    # ----------------------------------------------------
    h6 = {
        "Event": "Stalemate Motifs - Exercise 06",
        "Site": "Ljubljana",
        "Date": "1945.??.??",
        "Round": "17.16",
        "White": "Tomovic",
        "Black": "M. Vidmar",
        "Result": "1/2-1/2",
        "FEN": "8/R4p2/3K3k/4PPp1/6P1/8/8/4r3 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Rook Sacrifice Stalemate"
    }
    c6 = (
        "Exercise 17-06 (1 Star / 1 Point)\n"
        "Position given as a starting diagram.\n\n"
        "Black to move and draw. 1 point."
    )
    g6 = create_game(h6, fen=h6["FEN"], comment=c6, csl=["Ge5", "Gf6"], cal=["e1e5", "f7f6"])
    b = g6.board()

    # Move 1 Black Mainline: 1...Rxe5!
    n_re5, _ = add_san_move(g6, b, "Rxe5", "Sacrificing the rook on e5.", cal=["e1e5"])

    # Move 2 White Mainline: 2.Kxe5
    n_kxe5, _ = add_san_move(n_re5, b, "Kxe5", "White accepts the sacrifice.")

    # Sideline 2.Rxf7
    b_rxf = n_re5.board().copy()
    nr, _ = add_san_move(n_re5, b_rxf, "Rxf7", "Alternative rook capture.")
    n_rd5, _ = add_san_move(nr, b_rxf, "Rd5+", "Desperado rook sacrifice!", cal=["e5d5"])
    add_san_move(n_rd5, b_rxf, "Kxd5", "Stalemate! Capturing the rook leaves Black with no legal moves.", csl=["Rh6"])

    # Move 2 Black Mainline: 2...f6+!
    n_f6, _ = add_san_move(n_kxe5, b, "f6+", "1 point. Advancing the pawn with check. If captured, Black is stalemated.", cal=["f7f6"])

    # Move 3 White Mainline: 3.Kxf6
    add_san_move(n_f6, b, "Kxf6", "Stalemate! Black's king has no legal moves and pawns are immobilized.", csl=["Rh6"])

    # Sideline 3.Ke4
    b_ke4 = n_f6.board().copy()
    add_san_move(n_f6, b_ke4, "Ke4", "Stalemate! Black has no legal moves regardless of where the white king moves.", csl=["Rh6"])
    exercises.append(g6)

    # ----------------------------------------------------
    # Ex 17-7: Chigorin vs Schlechter 1905
    # ----------------------------------------------------
    h7 = {
        "Event": "Stalemate Motifs - Exercise 07",
        "Site": "Ostend",
        "Date": "1905.??.??",
        "Round": "17.17",
        "White": "M. Chigorin",
        "Black": "C. Schlechter",
        "Result": "1/2-1/2",
        "FEN": "1k6/2q2p2/1Q3p2/KP3P1p/P6P/8/8/8 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "King Corner Stalemate Refuge"
    }
    c7 = (
        "Exercise 17-07 (1 Star / 1 Point)\n"
        "Position given as a starting diagram.\n\n"
        "Black to move and draw. 1 point."
    )
    g7 = create_game(h7, fen=h7["FEN"], comment=c7, csl=["Ga8"], cal=["b8a8"])
    b = g7.board()

    # Move 1 Black Mainline: 1...Ka8!
    n_ka8, _ = add_san_move(g7, b, "Ka8", "1 point. Draws immediately by stepping into the corner.", cal=["b8a8"])

    # Move 2 White Mainline: 2.Qxc7
    add_san_move(n_ka8, b, "Qxc7", "Stalemate! The black king has no moves and pawns are blocked.", csl=["Ra8"])

    # Sideline 2.Ka6
    b_ka6 = n_ka8.board().copy()
    nk, _ = add_san_move(n_ka8, b_ka6, "Ka6")
    nk, _ = add_san_move(nk, b_ka6, "Qc8+")
    nk, _ = add_san_move(nk, b_ka6, "Ka5")
    add_san_move(nk, b_ka6, "Qc7", "White cannot escape the pin; draw by repetition.")
    exercises.append(g7)

    # ----------------------------------------------------
    # Ex 17-8: Stolberg vs Pimenov 1941
    # ----------------------------------------------------
    h8 = {
        "Event": "Stalemate Motifs - Exercise 08",
        "Site": "Rostov on Don",
        "Date": "1941.??.??",
        "Round": "17.18",
        "White": "Stolberg",
        "Black": "Pimenov",
        "Result": "1/2-1/2",
        "FEN": "1R6/4Q1pk/2p5/5p1p/4pPqP/8/3r4/1R5K w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Double Rook and Queen Sacrifice"
    }
    c8 = (
        "Exercise 17-08 (1 Star / 1 Point)\n"
        "Position given as a starting diagram.\n\n"
        "White to move and draw. 1 point."
    )
    g8 = create_game(h8, fen=h8["FEN"], comment=c8, csl=["Gh8", "Gb8", "Gg7"], cal=["b8h8", "b1b8", "e7g7"])
    b = g8.board()

    # Move 1 White Mainline: 1.Rh8+!
    n_rh8, _ = add_san_move(g8, b, "Rh8+", "1 point. White initiates a forced sequence of piece sacrifices.", cal=["b8h8"])

    # Sideline 1.Qg5??
    b_err = g8.board().copy()
    ne, _ = add_san_move(g8, b_err, "Qg5?", "Careless play loses immediately.")
    ne, _ = add_san_move(ne, b_err, "Qf3+")
    ne, _ = add_san_move(ne, b_err, "Kg1")
    ne, _ = add_san_move(ne, b_err, "Qf2+")
    ne, _ = add_san_move(ne, b_err, "Kh1")
    add_san_move(ne, b_err, "Qh2#", "Checkmate!")

    # Move 1 Black Mainline: 1...Kxh8
    n_kxh8, _ = add_san_move(n_rh8, b, "Kxh8", "Black must capture the rook.")

    # Sideline 1...Kg6??
    b_kg6 = n_rh8.board().copy()
    nkg, _ = add_san_move(n_rh8, b_kg6, "Kg6?")
    add_san_move(nkg, b_kg6, "Qe6#", "Checkmate!")

    # Move 2 White Mainline: 2.Rb8+!
    n_rb8, _ = add_san_move(n_kxh8, b, "Rb8+", "Sacrificing the second rook!", cal=["b1b8"])

    # Move 2 Black Mainline: 2...Kh7
    n_kh7, _ = add_san_move(n_rb8, b, "Kh7", "King retreats to h7.")

    # Move 3 White Mainline: 3.Rh8+!
    n_rh8_3, _ = add_san_move(n_kh7, b, "Rh8+", "Offering the rook again on h8!", cal=["b8h8"])

    # Move 3 Black Mainline: 3...Kxh8
    n_kxh8_3, _ = add_san_move(n_rh8_3, b, "Kxh8", "Forced capture.")

    # Move 4 White Mainline: 4.Qxg7+!
    n_qxg7, _ = add_san_move(n_kxh8_3, b, "Qxg7+", "Sacrificing the queen on g7!", cal=["e7g7"])

    # Move 4 Black Mainline: 4...Kxg7
    add_san_move(n_qxg7, b, "Kxg7", "Stalemate! White has no legal moves.", csl=["Rh1"])
    exercises.append(g8)

    # ----------------------------------------------------
    # Ex 17-9: Titenko vs Murey 1963
    # ----------------------------------------------------
    h9 = {
        "Event": "Stalemate Motifs - Exercise 09",
        "Site": "Moscow",
        "Date": "1963.??.??",
        "Round": "17.19",
        "White": "V. Titenko",
        "Black": "J. Murey",
        "Result": "1/2-1/2",
        "FEN": "2Q5/8/p3R3/P5pP/3p2P1/3k4/3q4/6K1 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Queen Check Stalemate Sacrifice"
    }
    c9 = (
        "Exercise 17-09 (1 Star / 1 Point)\n"
        "Position given as a starting diagram.\n\n"
        "Black to move and draw. 1 point."
    )
    g9 = create_game(h9, fen=h9["FEN"], comment=c9, csl=["Gc1", "Gd3"], cal=["d2c1"])
    b = g9.board()

    # Move 1 Black Mainline: 1...Qc1+!
    n_qc1, _ = add_san_move(g9, b, "Qc1+", "1 point. Forcing stalemate after White recaptures.", cal=["d2c1"])

    # Sideline 1...Qh2+?
    b_err = g9.board().copy()
    ne, _ = add_san_move(g9, b_err, "Qh2+?", "Fails to save Black because the white king escapes to the second rank.")
    ne, _ = add_san_move(ne, b_err, "Kf1")
    ne, _ = add_san_move(ne, b_err, "Qf4+")
    add_san_move(ne, b_err, "Ke1", "Winning easily for White.")

    # Move 2 White Mainline: 2.Qxc1
    add_san_move(n_qc1, b, "Qxc1", "Stalemate! The black king has no legal moves.", csl=["Rd3"])
    exercises.append(g9)

    # ----------------------------------------------------
    # Ex 17-10: Lisitsin vs Bondarevsky 1950
    # ----------------------------------------------------
    h10 = {
        "Event": "Stalemate Motifs - Exercise 10",
        "Site": "Leningrad",
        "Date": "1950.??.??",
        "Round": "17.20",
        "White": "G. Lisitsin",
        "Black": "I. Bondarevsky",
        "Result": "1/2-1/2",
        "FEN": "8/4R3/8/3k1p2/3np3/4K3/r5B1/8 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Bishop and Rook Stalemate Defense"
    }
    c10 = (
        "Exercise 17-10 (2 Stars / 2 Points)\n"
        "Position given as a starting diagram.\n\n"
        "White to move and draw. Maximum 2 points."
    )
    g10 = create_game(h10, fen=h10["FEN"], comment=c10, csl=["Ge4", "Ge5"], cal=["g2e4", "e7e5"])
    b = g10.board()

    # Move 1 White Mainline: 1.Bxe4+!
    n_bxe4, _ = add_san_move(g10, b, "Bxe4+", "1 point. Sacrificing the bishop to eliminate the dangerous e4-pawn.", cal=["g2e4"])

    # Sideline 1.Re5+?
    b_err = g10.board().copy()
    ne, _ = add_san_move(g10, b_err, "Re5+?")
    ne, _ = add_san_move(ne, b_err, "Kxe5")
    ne, _ = add_san_move(ne, b_err, "Bxe4")
    ne, _ = add_san_move(ne, b_err, "Re2+")
    ne, _ = add_san_move(ne, b_err, "Kd3")
    add_san_move(ne, b_err, "fxe4", "Black does not take the bishop, winning easily.")

    # Move 1 Black Mainline: 1...fxe4
    n_fxe4, _ = add_san_move(n_bxe4, b, "fxe4", "Black recaptures with the pawn.")

    # Move 2 White Mainline: 2.Re5+!
    n_re5_10, _ = add_san_move(n_fxe4, b, "Re5+", "1 point. Checking the king and offering the rook.", cal=["e7e5"])

    # Move 2 Black Mainline: 2...Kd6
    n_kd6, _ = add_san_move(n_re5_10, b, "Kd6", "King retreats to d6.")

    # Sideline 2...Kxe5
    b_kxe = n_re5_10.board().copy()
    add_san_move(n_re5_10, b_kxe, "Kxe5", "Stalemate! White has no legal moves.", csl=["Re3"])

    # Move 3 White Mainline: 3.Rxe4
    add_san_move(n_kd6, b, "Rxe4", "Recapturing the knight and reaching a theoretical draw (Rook vs Rook and Knight).", cal=["e5e4"])
    exercises.append(g10)

    # ----------------------------------------------------
    # Ex 17-11: Pietzsch vs Fuchs 1963
    # ----------------------------------------------------
    h11 = {
        "Event": "Stalemate Motifs - Exercise 11",
        "Site": "Berlin",
        "Date": "1963.??.??",
        "Round": "17.21",
        "White": "W. Pietzsch",
        "Black": "R. Fuchs",
        "Result": "1/2-1/2",
        "FEN": "6k1/8/2q1n3/2p1BK1Q/p1Pp4/P2P4/1P6/8 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Queen Sacrifice Under King Threat"
    }
    c11 = (
        "Exercise 17-11 (1 Star / 1 Point)\n"
        "Position given as a starting diagram.\n\n"
        "Black to move and draw. 1 point."
    )
    g11 = create_game(h11, fen=h11["FEN"], comment=c11, csl=["Gg7", "Gg6"], cal=["e6g7", "c6g6"])
    b = g11.board()

    n, _ = add_san_move(g11, b, "Ng7+", "Checking the white king.", cal=["e6g7"])
    n, _ = add_san_move(n, b, "Bxg7", "White captures the knight.")
    n_qg6, _ = add_san_move(n, b, "Qg6+", "1 point. The stunning queen sacrifice on g6!", cal=["c6g6"])

    # Move 3 White Mainline: 3.Kxg6
    add_san_move(n_qg6, b, "Kxg6", "Stalemate! Black's king has no legal moves.", csl=["Rg8"])

    # Sideline 3.Qxg6
    b_qxg6 = n_qg6.board().copy()
    add_san_move(n_qg6, b_qxg6, "Qxg6", "Stalemate!", csl=["Rg8"])
    exercises.append(g11)

    # ----------------------------------------------------
    # Ex 17-12: Rodriguez vs Weisman 1974
    # ----------------------------------------------------
    h12 = {
        "Event": "Stalemate Motifs - Exercise 12",
        "Site": "Bucharest",
        "Date": "1974.??.??",
        "Round": "17.22",
        "White": "Rodriguez",
        "Black": "Weisman",
        "Result": "1/2-1/2",
        "FEN": "8/8/2PQ4/4p2k/4P1qP/4Bp1n/8/5B1K b - - 0 1",
        "SetUp": "1",
        "Annotator": "Chess Analysis",
        "Section": "Book Exercises",
        "Topic": "Perpetual Check and Stalemate"
    }
    c12 = (
        "Exercise 17-12 (1 Star / 1 Point)\n"
        "Position given as a starting diagram.\n\n"
        "Black to move and draw. 1 point.\n\n"
        "Scoring Guide:\n"
        "Maximum score: 15 points.\n"
        "- 13-15 points: Excellent\n"
        "- 11-12 points: Good\n"
        "- 8-10 points: Pass mark\n"
        "If you scored less than 8 points, review the theory and retry the exercises."
    )
    g12 = create_game(h12, fen=h12["FEN"], comment=c12, csl=["Gf2", "Gh3"], cal=["h3f2", "g4h3"])
    b = g12.board()

    # Move 1 Black Mainline: 1...Nf2+!
    n_nf2, _ = add_san_move(g12, b, "Nf2+", "Knight fork check.", cal=["h3f2"])

    # Move 2 White Mainline: 2.Bxf2
    n_bxf2, _ = add_san_move(n_nf2, b, "Bxf2", "White captures the knight.")

    # Sideline 2.Kh2??
    b_kh2 = n_nf2.board().copy()
    nk, _ = add_san_move(n_nf2, b_kh2, "Kh2?")
    nk, _ = add_san_move(nk, b_kh2, "Qxh4+")
    nk, _ = add_san_move(nk, b_kh2, "Kg1")
    add_san_move(nk, b_kh2, "Qg3+", "Winning for Black.")

    # Move 2 Black Mainline: 2...Qh3+!
    n_qh3, _ = add_san_move(n_bxf2, b, "Qh3+", "1 point. Offering the queen directly to the bishop.", cal=["g4h3"])

    # Move 3 White Mainline: 3.Kg1
    n_kg1, _ = add_san_move(n_qh3, b, "Kg1", "White king retreats to g1.")

    # Sideline 3.Bxh3
    b_bxh = n_qh3.board().copy()
    add_san_move(n_qh3, b_bxh, "Bxh3", "Stalemate! The black king has no moves.", csl=["Rh5"])

    # Move 3 Black Mainline: 3...Qg4+
    n_qg4, _ = add_san_move(n_kg1, b, "Qg4+", "Checking on g4.", cal=["h3g4"])

    # Move 4 White Mainline: 4.Kh2
    n_kh2_4, _ = add_san_move(n_qg4, b, "Kh2", "King moves to h2.")

    # Sideline 4.Bg3
    b_bg3 = n_qg4.board().copy()
    nbg, _ = add_san_move(n_qg4, b_bg3, "Bg3")
    nbg, _ = add_san_move(nbg, b_bg3, "Qxg3+")
    nbg, _ = add_san_move(nbg, b_bg3, "Kh1")
    nbg, _ = add_san_move(nbg, b_bg3, "Qxh4+")
    nbg, _ = add_san_move(nbg, b_bg3, "Kg1")
    add_san_move(nbg, b_bg3, "Qg3+", "Perpetual check.")

    # Move 4 Black Mainline: 4...Qh3+
    add_san_move(n_kh2_4, b, "Qh3+", "Perpetual check or stalemate!", cal=["g4h3"])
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

    print("Processing Chapter 17 Practice Exercises PGN...")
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
