"""
Chapter 1: Mating Motifs - Complete PGN Generator
Theory (Examples 01 to 13), Book Exercises (Exercises 01 to 12), and Practice Exercises (Practice 01 to 24).
Includes complete self-contained theory, coach's notes, takeaways, variations, and visual board annotations.
Strictly adheres to Rules A-F (No moves in comments, Move 1 / FEN rules, clean headers, no author voice).
"""

import os
import sys
import chess
import chess.pgn

# Add tools directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pgn_utils import create_game, add_san_move, process_lichess_exercises


def build_ch01_theory():
    games = []

    # ----------------------------------------------------
    # Example 01: Mate along open lines (Lasker - Meyer)
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Mating Motifs - Example 01",
            "Site": "Prague",
            "Date": "1900.??.??",
            "Round": "1.01",
            "White": "Em. Lasker",
            "Black": "Meyer",
            "Result": "1-0",
            "FEN": "6k1/8/p7/r1r2Pp1/3R2Pp/1p6/1P4P1/3R2K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Mate along open lines"
        },
        fen="6k1/8/p7/r1r2Pp1/3R2Pp/1p6/1P4P1/3R2K1 w - - 0 1",
        comment=(
            "THEORY CONCEPT: MATE ALONG OPEN LINES\n\n"
            "Position given as a starting diagram.\n\n"
            "Mate along open lines is a fundamental and powerful mating motif. It involves two major pieces (rook and queen, or two rooks) "
            "operating along open files or ranks, methodically restricting the enemy king and forcing it to the edge of the board where it is mated.\n\n"
            "Coach's Note: The power of major pieces on open lines cannot be overstated. When hunting for a mate along open lines, evaluate the enemy king's safety: "
            "look for restricted mobility, files or ranks pointing directly towards the king, and forcing checks that eliminate flight squares. "
            "Recognizing when a file or rank can be forced open—even at the cost of a sacrifice—is a hallmark of tactical mastery.\n\n"
            "In this position, White coordinates both rooks along the open d-file and 7th/8th ranks to construct an inescapable mating net."
        ),
        csl=["Gg8", "Rd4", "Rd1"],
        cal=["Gd4d8", "Gd1d7"]
    )
    b = g1.board()
    n = g1
    n, _ = add_san_move(n, b, "Rd8+", "White finds a forced mate, driving the king away from the back rank.", cal=["Gd4d8", "Rd8g8"], nags=[1])
    n, _ = add_san_move(n, b, "Kg7")
    n, _ = add_san_move(n, b, "R1d7+", "The second rook invades the 7th rank, taking away escape squares.", cal=["Gd1d7", "Rd7g7"], nags=[1])

    # Sideline 2...Kh6 3.Rh8#
    var2_b = b.copy()
    v2_n, _ = add_san_move(n, var2_b, "Kh6", "Defensive try stepping into the corner.", csl=["Rh6"])
    v2_n, _ = add_san_move(v2_n, var2_b, "Rh8#", "Checkmate along the h-file!", csl=["Rh6"], cal=["Gd8h8"])

    # Main line 2...Kf6
    n, _ = add_san_move(n, b, "Kf6")
    n, _ = add_san_move(n, b, "Rf8+", "Pushing the king further into the open.", cal=["Gd8f8", "Rf8f6"], nags=[1])
    n, _ = add_san_move(n, b, "Ke5")
    n, _ = add_san_move(n, b, "Re8+", "Cutting off the e-file.", cal=["Gd7e8", "Re8e5"], nags=[1])

    # Sideline 4...Kf6 5.Re6#
    var4_b = b.copy()
    v4_n, _ = add_san_move(n, var4_b, "Kf6", "Alternative king retreat into the center.")
    v4_n, _ = add_san_move(v4_n, var4_b, "Re6#", "Checkmate with the supported rook!", csl=["Rf6"], cal=["Ge8e6"])

    # Main line 4...Kf4
    n, _ = add_san_move(n, b, "Kf4")
    n, _ = add_san_move(n, b, "Rd4+", "Weaving the final mating net around the king.", cal=["Gd7d4"], nags=[1])
    n, _ = add_san_move(n, b, "Kg3")
    n, _ = add_san_move(n, b, "Re3#", "Checkmate! The king is completely surrounded and has no escape squares. Takeaway: Two active rooks on open files restrict the king completely and force mate even with limited remaining material.", csl=["Rg3"], cal=["Ge8e3"])
    games.append(g1)

    # ----------------------------------------------------
    # Example 02: Open lines infiltration (Bundesliga 1997)
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Mating Motifs - Example 02",
            "Site": "Bundesliga",
            "Date": "1997.??.??",
            "Round": "1.02",
            "White": "White",
            "Black": "P. Schlosser",
            "Result": "1-0",
            "FEN": "r2r2k1/pb6/1p2pQ2/n1qP4/2P5/8/P4PPP/3RR1K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Mate along open lines"
        },
        fen="r2r2k1/pb6/1p2pQ2/n1qP4/2P5/8/P4PPP/3RR1K1 w - - 0 1",
        comment=(
            "MATE ALONG OPEN LINES IN MODERN PLAY\n\n"
            "Position given as a starting diagram.\n\n"
            "This theme remains just as lethal in grandmaster practice. "
            "White's pieces are ideally mobilized to exploit the open e-file and transfer heavy artillery toward the black king."
        ),
        csl=["Ge5", "Gg5"],
        cal=["Ge1e5", "Qf6e5"]
    )
    b2 = g2.board()
    n2 = g2

    # The actual game move: Black resigned right after 1.Re5!
    n2, _ = add_san_move(n2, b2, "Re5", 
        "Threatening rook check on the g-file and mate in a few moves. Black resigned on account of inescapable mating lines. Takeaway: Invading open files with heavy pieces creates unstoppable threats when the defender's pieces are disconnected.",
        cal=["Ge1e5", "Re5g5"], csl=["Ge5", "Gg5"], nags=[1])

    # Variation A: 1...Rd7 2.Rg5+ Kh7 3.Qg6+ (or 3.Rh5+ Kg8 4.Rh8#) 3...Kh8 4.Rh5+ Rh7 5.Rxh7#
    va_b = b2.copy()
    va_n, _ = add_san_move(n2, va_b, "Rd7", "Defensive try bringing the rook to the 7th rank.")
    va_n, _ = add_san_move(va_n, va_b, "Rg5+", "The decisive check along the g-file!", cal=["Re5g5", "Rg5g8"], nags=[1])
    va_n, _ = add_san_move(va_n, va_b, "Kh7")

    # Sub-variation: 3.Rh5+ Kg8 4.Rh8#
    va_sub_b = va_b.copy()
    va_sub_n, _ = add_san_move(va_n, va_sub_b, "Rh5+", "There is an even quicker win by driving the king to the corner.", cal=["Rg5h5"], nags=[1])
    va_sub_n, _ = add_san_move(va_sub_n, va_sub_b, "Kg8")
    va_sub_n, _ = add_san_move(va_sub_n, va_sub_b, "Rh8#", "Typical mate along open lines!", csl=["Rg8"], cal=["Rh5h8"])

    # Main branch of variation A: 3.Qg6+ Kh8 4.Rh5+ Rh7 5.Rxh7#
    va_n, _ = add_san_move(va_n, va_b, "Qg6+", "White invades with queen and rook.", cal=["Qf6g6"], nags=[1])
    va_n, _ = add_san_move(va_n, va_b, "Kh8")
    va_n, _ = add_san_move(va_n, va_b, "Rh5+", "Decisive battery check.", cal=["Rg5h5"], nags=[1])
    va_n, _ = add_san_move(va_n, va_b, "Rh7")
    va_n, _ = add_san_move(va_n, va_b, "Rxh7#", "Checkmate on the h-file!", csl=["Rh7"], cal=["Rh5h7"])

    # Variation B: 1...Rf8 2.Qg6+ Kh8 3.Rh5#
    vb_b = b2.copy()
    vb_n, _ = add_san_move(n2, vb_b, "Rf8", "Defending along the f-file.")
    vb_n, _ = add_san_move(vb_n, vb_b, "Qg6+", "Queen infiltration taking away retreat squares.", cal=["Qf6g6"], nags=[1])
    vb_n, _ = add_san_move(vb_n, vb_b, "Kh8")
    vb_n, _ = add_san_move(vb_n, vb_b, "Rh5#", "Checkmate along open lines!", csl=["Rh8"], cal=["Re5h5"])

    # Variation C: 1...Qc7 2.Rg5+ Kh7 3.Qg6+ (or 3.Rh5+ Kg8 4.Rh8#) 3...Kh8 4.Rh5+ Qh7 5.Rxh7#
    vc_b = b2.copy()
    vc_n, _ = add_san_move(n2, vc_b, "Qc7", "Covering the c-file and queen diagonals.")
    vc_n, _ = add_san_move(vc_n, vc_b, "Rg5+", "Check on the g-file!", cal=["Re5g5"], nags=[1])
    vc_n, _ = add_san_move(vc_n, vc_b, "Kh7")

    # Sub-variation: 3.Rh5+ Kg8 4.Rh8#
    vc_sub_b = vc_b.copy()
    vc_sub_n, _ = add_san_move(vc_n, vc_sub_b, "Rh5+", "Fastest mate along the edge files.", cal=["Rg5h5"], nags=[1])
    vc_sub_n, _ = add_san_move(vc_sub_n, vc_sub_b, "Kg8")
    vc_sub_n, _ = add_san_move(vc_sub_n, vc_sub_b, "Rh8#", "Checkmate!", csl=["Rg8"], cal=["Rh5h8"])

    # Main branch of variation C: 3.Qg6+ Kh8 4.Rh5+ Qh7 5.Rxh7#
    vc_n, _ = add_san_move(vc_n, vc_b, "Qg6+", "Decisive intrusion.", cal=["Qf6g6"], nags=[1])
    vc_n, _ = add_san_move(vc_n, vc_b, "Kh8")
    vc_n, _ = add_san_move(vc_n, vc_b, "Rh5+", "Forcing the queen block.", cal=["Rg5h5"], nags=[1])
    vc_n, _ = add_san_move(vc_n, vc_b, "Qh7")
    vc_n, _ = add_san_move(vc_n, vc_b, "Rxh7#", "Checkmate!", csl=["Rh7"], cal=["Rh5h7"])
    games.append(g2)

    # ----------------------------------------------------
    # Example 03: Anastasia's Mate (Gast - Bhend)
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Mating Motifs - Example 03",
            "Site": "Berne",
            "Date": "1987.??.??",
            "Round": "1.03",
            "White": "J. Gast",
            "Black": "E. Bhend",
            "Result": "0-1",
            "FEN": "1q3rbk/Q5pp/8/3P4/1r3n2/R3N3/2B2PPP/5RK1 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Anastasia's mate"
        },
        fen="1q3rbk/Q5pp/8/3P4/1r3n2/R3N3/2B2PPP/5RK1 b - - 0 1",
        comment=(
            "THEORY CONCEPT: ANASTASIA'S MATE\n\n"
            "Position given as a starting diagram.\n\n"
            "Anastasia's mate is a spectacular combination in which the attacking side uses the combined power of queen, rook, and knight.\n\n"
            "Mastering Anastasia's Mate: The pattern typically begins with a knight checking the king and covering critical escape squares "
            "on the adjacent file (such as the g-file flight squares). This is followed by a brilliant queen sacrifice on the rook file to force the king into the open, "
            "allowing a rook to deliver the fatal blow along the newly opened file."
        ),
        csl=["Ge2", "Gh2", "Gg1", "Gg3"],
        cal=["Nf4e2", "Qb8h2", "Rb4h4"]
    )
    b3 = g3.board()
    n3 = g3
    n3, _ = add_san_move(n3, b3, "Ne2+", "For this mating motif it is essential that the knight occupies the e2-square, taking away flight squares.", csl=["Ge2", "Gg1", "Gg3"], cal=["Nf4e2"], nags=[1])
    n3, _ = add_san_move(n3, b3, "Kh1")
    n3, _ = add_san_move(n3, b3, "Qxh2+!!", "Brilliant queen sacrifice ripping open the h-file! White resigned. Takeaway: Anastasia's mate combines a knight outpost denying escape squares with an open h-file rook delivery.", csl=["Rh2"], cal=["Qb8h2"], nags=[3])

    # Resignation refutation line: 3.Kxh2 Rh4#
    v3_b = b3.copy()
    v3_n, _ = add_san_move(n3, v3_b, "Kxh2", "White captures the queen.")
    v3_n, _ = add_san_move(v3_n, v3_b, "Rh4#", "Anastasia's checkmate! The rook and knight perfectly coordinate.", csl=["Rh2", "Ge2"], cal=["Rb4h4"])
    games.append(g3)

    # ----------------------------------------------------
    # Example 04: Anastasia's Mate Variation (Kamyshev - Sokolsky)
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Mating Motifs - Example 04",
            "Site": "Leningrad",
            "Date": "1936.??.??",
            "Round": "1.04",
            "White": "Kamyshev",
            "Black": "A. Sokolsky",
            "Result": "0-1",
            "FEN": "6k1/p4p1p/3p1p2/2p1r3/2PnrqN1/P6P/1P1Q1PP1/3R1RK1 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Anastasia's mate"
        },
        fen="6k1/p4p1p/3p1p2/2p1r3/2PnrqN1/P6P/1P1Q1PP1/3R1RK1 b - - 0 1",
        comment=(
            "ANASTASIA'S MATE: SACRIFICIAL VARIATION\n\n"
            "Position given as a starting diagram.\n\n"
            "This is a more complex variation on the Anastasia theme. "
            "Black coordinates the knight and twin rooks to execute a lethal sacrifice sequence."
        ),
        csl=["Ge2", "Gh1", "Gh4"],
        cal=["Nd4e2", "Qf4g4", "Re5h5"]
    )
    b4 = g4.board()
    n4 = g4
    n4, _ = add_san_move(n4, b4, "Ne2+", "Forcing the king into the corner.", cal=["Nd4e2"], nags=[1])
    n4, _ = add_san_move(n4, b4, "Kh1")
    n4, _ = add_san_move(n4, b4, "Qxg4!!", "Brilliant queen sacrifice removing the g4 defender!", cal=["Qf4g4"], nags=[3])

    # Sideline 3.f3
    v4_b = b4.copy()
    v4_n, _ = add_san_move(n4, v4_b, "f3", "Defensive try attempting to block the diagonal.")
    v4_n, _ = add_san_move(v4_n, v4_b, "Ng3+", cal=["Ne2g3"])
    v4_n, _ = add_san_move(v4_n, v4_b, "Kg1")
    v4_n, _ = add_san_move(v4_n, v4_b, "Nxf1", cal=["Ng3f1"])

    # Sub-variation 5.Kxf1 Qf4-+
    v4_sub_b = v4_b.copy()
    v4_sub_n, _ = add_san_move(v4_n, v4_sub_b, "Kxf1", "King recaptures the knight.")
    v4_sub_n, _ = add_san_move(v4_sub_n, v4_sub_b, "Qf4", "Black is completely winning (-+).")

    # Main branch of 3.f3: 5.Rxf1 Rd4
    v4_n, _ = add_san_move(v4_n, v4_b, "Rxf1", "Rook captures the knight.")
    v4_n, _ = add_san_move(v4_n, v4_b, "Rd4", "Black is completely winning (-+).")

    # Main line 3.hxg4
    n4, _ = add_san_move(n4, b4, "hxg4")
    n4, _ = add_san_move(n4, b4, "Rh5+!", "Sacrificing the first rook to tear open the h-file!", cal=["Re5h5"], nags=[1])
    n4, _ = add_san_move(n4, b4, "gxh5")
    n4, _ = add_san_move(n4, b4, "Rh4#", "Checkmate! The second rook delivers the Anastasia blow. Takeaway: Queen and rook sacrifices are fully justified when they clear the final barrier for the mating piece.", csl=["Rh1", "Ge2"], cal=["Re4h4"])
    games.append(g4)

    # ----------------------------------------------------
    # Example 05: The Arabian Mate Part 1 (Bundesliga 1999)
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Mating Motifs - Example 05",
            "Site": "Bundesliga",
            "Date": "1999.??.??",
            "Round": "1.05",
            "White": "T. Casper",
            "Black": "Black",
            "Result": "0-1",
            "FEN": "6k1/5pp1/8/5P2/R6p/1P3N1P/3rnrPK/6R1 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "The Arabian mate"
        },
        fen="6k1/5pp1/8/5P2/R6p/1P3N1P/3rnrPK/6R1 b - - 0 1",
        comment=(
            "THEORY CONCEPT: THE ARABIAN MATE\n\n"
            "Position given as a starting diagram.\n\n"
            "The Arabian mate is one of the oldest known mating motifs in chess, where rook and knight coordinate to trap and mate the enemy king in the corner.\n\n"
            "Geometry of the Pattern: The knight sits on an advanced outpost (such as f6 or f3), covering key escape squares and protecting the rook, while the rook delivers the fatal check on the edge of the board.\n\n"
            "In this encounter, an exchange sacrifice prepares the decisive discovered check."
        ),
        csl=["Gf3", "Gh1"],
        cal=["Rf2f3", "Ne2d4"]
    )
    b5 = g5.board()

    # Sideline 1...Nxg1
    v5_b = b5.copy()
    v5_n, _ = add_san_move(g5, v5_b, "Nxg1", "Grabbing the rook immediately accomplishes nothing.")
    v5_n, _ = add_san_move(v5_n, v5_b, "Nxd2", "White recaptures the rook, maintaining the material edge.")

    # Main line 1...Rxf3!!
    n5 = g5
    n5, _ = add_san_move(n5, b5, "Rxf3!!", "This exchange sacrifice prepares the discovered check!", cal=["Rf2f3"], nags=[3])
    n5, _ = add_san_move(n5, b5, "gxf3")
    n5, _ = add_san_move(n5, b5, "Nd4+", "Discovered check uncovering the rook on d2.", cal=["Ne2d4", "Rd2h2"])
    n5, _ = add_san_move(n5, b5, "Kh1", "The only legal king square (g2 is controlled by the d2-rook).")
    n5, _ = add_san_move(n5, b5, "Nxf3", "Reaching the classic Arabian mate setup. White has no defence against the rook checkmate on h2. Takeaway: The knight on the 6th/3rd rank controls flight squares, allowing the rook to deliver checkmate on the edge.", csl=["Gf3", "Rh1"], cal=["Rd2h2"])
    games.append(g5)

    # ----------------------------------------------------
    # Example 06: The Arabian Mate Part 2 (Finishing Technique)
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Mating Motifs - Example 06",
            "Site": "Bundesliga",
            "Date": "1999.??.??",
            "Round": "1.06",
            "White": "T. Casper",
            "Black": "Black",
            "Result": "0-1",
            "FEN": "6k1/5pp1/8/5P2/R6p/1P3n1P/3r4/6RK w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "The Arabian mate"
        },
        fen="6k1/5pp1/8/5P2/R6p/1P3n1P/3r4/6RK w - - 0 1",
        comment=(
            "THE ARABIAN MATE: FINISHING TECHNIQUE\n\n"
            "Position given as a starting diagram.\n\n"
            "Here we see the typical finishing position for the Arabian mate. White has no satisfactory defence "
            "to the mating threat. The knight controls all flight squares, immobilizing the king."
        ),
        csl=["Gf3", "Gh1", "Gh2"],
        cal=["Rd2h2", "Nf3g1", "Nf3h2"]
    )
    b6 = g6.board()
    n6 = g6
    n6, _ = add_san_move(n6, b6, "Rg2", "White tries desperately to interpose.", cal=["Rg1g2"])
    n6, _ = add_san_move(n6, b6, "Rd1+", "Back rank check!", cal=["Rd2d1"])
    n6, _ = add_san_move(n6, b6, "Rg1")
    n6, _ = add_san_move(n6, b6, "Rxg1#", "Checkmate! The Arabian mate triumphantly concluded. Takeaway: When king escapes are sealed by the knight, back-rank checks force decisive deflection.", csl=["Rh1", "Gf3"], cal=["Rd1g1"])
    games.append(g6)

    # ----------------------------------------------------
    # Example 07: Steinitz's Masterpiece (Reiner - Steinitz)
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Mating Motifs - Example 07",
            "Site": "Vienna",
            "Date": "1860.??.??",
            "Round": "1.07",
            "White": "Reiner",
            "Black": "W. Steinitz",
            "Result": "0-1",
            "FEN": "r2q2rk/ppp4p/3p4/2b2Q2/3pPPR1/2P2n2/PP3P1P/RNB4K b - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "The Arabian mate"
        },
        fen="r2q2rk/ppp4p/3p4/2b2Q2/3pPPR1/2P2n2/PP3P1P/RNB4K b - - 0 1",
        comment=(
            "STEINITZ'S ARABIAN MATE COMBINATION\n\n"
            "Position given as a starting diagram.\n\n"
            "Wilhelm Steinitz uncorks one of the most famous tactical combinations in chess history.\n"
            "With the knight already posted controlling flight squares, Black unleashes a double sacrifice."
        ),
        csl=["Gf3", "Gh1", "Rg4"],
        cal=["Qd8h4", "Rg8g1"]
    )
    b7 = g7.board()
    n7 = g7
    n7, _ = add_san_move(n7, b7, "Qh4!!", "Spectacular queen sacrifice! Threatening queen checkmate on h2 and deflecting the white rook.", cal=["Qd8h4", "Qh4h2"], nags=[3])

    # Sideline 2.Rxh4
    v7a_b = b7.copy()
    v7a_n, _ = add_san_move(n7, v7a_b, "Rxh4", "Defensive try capturing the queen.")
    v7a_n, _ = add_san_move(v7a_n, v7a_b, "Rg1#", "Instant Arabian checkmate along the open g-file!", csl=["Rh1", "Gf3"], cal=["Rg8g1"])

    # Sideline 2.Kg2
    v7b_b = b7.copy()
    v7b_n, _ = add_san_move(n7, v7b_b, "Kg2", "King steps away trying to escape.")
    v7b_n, _ = add_san_move(v7b_n, v7b_b, "Rxg4+", cal=["Rg8g4"])
    v7b_n, _ = add_san_move(v7b_n, v7b_b, "Kxf3")
    v7b_n, _ = add_san_move(v7b_n, v7b_b, "Qh3+", cal=["Qh4h3"])
    v7b_n, _ = add_san_move(v7b_n, v7b_b, "Ke2")
    v7b_n, _ = add_san_move(v7b_n, v7b_b, "d3+", cal=["d4d3"])
    v7b_n, _ = add_san_move(v7b_n, v7b_b, "Kd2")
    v7b_n, _ = add_san_move(v7b_n, v7b_b, "Bxf2", "Black is completely winning (-+).")

    # Main line 2.Rg2
    n7, _ = add_san_move(n7, b7, "Rg2", "White attempts to defend h2.")
    n7, _ = add_san_move(n7, b7, "Qxh2+!", "A deflecting sacrifice forcing open the g1-square!", cal=["Qh4h2"], nags=[1])
    n7, _ = add_san_move(n7, b7, "Rxh2")
    n7, _ = add_san_move(n7, b7, "Rg1#", "Arabian mate! Black finishes with textbook elegance. Takeaway: Even an undeveloped army can be overwhelmed when knight and queen coordinate against an exposed king.", csl=["Rh1", "Gf3"], cal=["Rg8g1"])
    games.append(g7)

    # ----------------------------------------------------
    # Example 08: Queen-Bishop Battery (Ros - Torbjernsson)
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "Mating Motifs - Example 08",
            "Site": "Stockholm",
            "Date": "1897.??.??",
            "Round": "1.08",
            "White": "J. Ros",
            "Black": "T. Torbjernsson",
            "Result": "0-1",
            "FEN": "r4rk1/1pb2ppp/p2qbnn1/3pp3/1P6/1BP2N1P/PBN2PP1/R2Q1RK1 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "The queen-bishop battery"
        },
        fen="r4rk1/1pb2ppp/p2qbnn1/3pp3/1P6/1BP2N1P/PBN2PP1/R2Q1RK1 b - - 0 1",
        comment=(
            "THEORY CONCEPT: THE QUEEN-BISHOP BATTERY\n\n"
            "Position given as a starting diagram.\n\n"
            "When a queen is placed in front of a bishop along an open diagonal (such as b1-h7), the battery creates a lethal mating threat that the defender must respect.\n\n"
            "The piece defending against the mate is pinned to the mating square. Attacking this defender with a pawn creates an unstoppable threat."
        ),
        csl=["Gh2", "Gf3"],
        cal=["Qd6h2", "Bc7h2", "e5e4"]
    )
    b8 = g8.board()
    n8 = g8
    n8, _ = add_san_move(n8, b8, "e4", "The knight is attacked and cannot move without allowing instant mate on h2!", cal=["e5e4", "e4f3"], nags=[1])
    n8, _ = add_san_move(n8, b8, "Nfd4", "White plays on in desperation.")
    n8, _ = add_san_move(n8, b8, "Qh2#", "Checkmate! The battery strikes decisively. Takeaway: A queen-bishop battery creates an immediate mating threat that severely restricts the opponent's counterplay.", csl=["Rh1"], cal=["Qd6h2"])
    games.append(g8)

    # ----------------------------------------------------
    # Example 09: Battery Overload (Gerusel - Sosonko)
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "Mating Motifs - Example 09",
            "Site": "Bad Lauterberg",
            "Date": "1977.??.??",
            "Round": "1.09",
            "White": "M. Gerusel",
            "Black": "G. Sosonko",
            "Result": "0-1",
            "FEN": "rb2r1k1/1p1b1ppp/p1nq4/3p4/3Nn3/1QB1PN2/PP2BPPP/2R2RK1 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "The queen-bishop battery"
        },
        fen="rb2r1k1/1p1b1ppp/p1nq4/3p4/3Nn3/1QB1PN2/PP2BPPP/2R2RK1 b - - 0 1",
        comment=(
            "BATTERY OVERLOAD AND DEFENDER REMOVAL\n\n"
            "Position given as a starting diagram.\n\n"
            "The piece which is defending against the queen-bishop battery can also be eliminated or deflected. "
            "Black uses tactical overloading to win material."
        ),
        csl=["Gh2", "Gf3", "Gd4"],
        cal=["Qd6h2", "Bb8h2", "Nc6d4"]
    )
    b9 = g9.board()
    n9 = g9
    n9, _ = add_san_move(n9, b9, "Nxd4!", "Deflecting White's defenses and removing the guard.", cal=["Nc6d4"], nags=[1])

    # Sideline 2.Bxd4
    v9_b = b9.copy()
    v9_n, _ = add_san_move(n9, v9_b, "Bxd4", "Recapturing with the bishop.")
    v9_n, _ = add_san_move(v9_n, v9_b, "Nd2!", "Decisive jump deflecting the knight or queen!", cal=["Ne4d2"], nags=[1])

    # Sub-variation 3.Nxd2
    v9_sub_b = v9_b.copy()
    v9_sub_n, _ = add_san_move(v9_n, v9_sub_b, "Nxd2", "White captures the knight, abandoning h2.")
    v9_sub_n, _ = add_san_move(v9_sub_n, v9_sub_b, "Qxh2#", "Checkmate on the battery diagonal!", csl=["Rh2"], cal=["Qd6h2"])

    # Main branch of 2.Bxd4: 3.Qd1
    v9_n, _ = add_san_move(v9_n, v9_b, "Qd1", "Queen steps aside.")
    v9_n, _ = add_san_move(v9_n, v9_b, "Nxf3+", "Removing the final defender of h2!", cal=["Nd2f3"])
    v9_n, _ = add_san_move(v9_n, v9_b, "Bxf3")
    v9_n, _ = add_san_move(v9_n, v9_b, "Qxh2#", "Checkmate along the battery diagonal!", csl=["Rh2"], cal=["Qd6h2"])

    # Main line 2.exd4
    n9, _ = add_san_move(n9, b9, "exd4")
    n9, _ = add_san_move(n9, b9, "Nxc3")
    n9, _ = add_san_move(n9, b9, "Rxc3")
    n9, _ = add_san_move(n9, b9, "Rxe2", "Winning a full piece! White resigned. Takeaway: Deflecting or eliminating the piece guarding the battery diagonal instantly breaks through.", nags=[1])
    games.append(g9)

    # ----------------------------------------------------
    # Example 10: Queen-Rook Battery (Cazenove - Hull)
    # ----------------------------------------------------
    g10 = create_game(
        headers={
            "Event": "Mating Motifs - Example 10",
            "Site": "London",
            "Date": "1818.??.??",
            "Round": "1.10",
            "White": "J. Cazenove",
            "Black": "Hull",
            "Result": "1-0",
            "FEN": "5rk1/pp1nqrp1/2p3p1/4p3/4P1P1/1BP2P2/PP2Q3/3RK2R w K - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "The queen-rook battery"
        },
        fen="5rk1/pp1nqrp1/2p3p1/4p3/4P1P1/1BP2P2/PP2Q3/3RK2R w K - 0 1",
        comment=(
            "THEORY CONCEPT: THE QUEEN-ROOK BATTERY\n\n"
            "Position given as a starting diagram.\n\n"
            "The queen and rook battery along an open file is no less dangerous than the queen and bishop battery. "
            "Operating along the h-file or g-file, it often forces decisive concessions or unstoppable checkmate."
        ),
        csl=["Gh2", "Gh8"],
        cal=["Qe2h2", "Rh1h8"]
    )
    b10 = g10.board()
    n10 = g10
    n10, _ = add_san_move(n10, b10, "Qh2", "Forming the battery! Black has no defence against the queen checkmate on h8. Black resigned. Takeaway: Battery infiltration on the h-file leaves the defending king with no escape.", cal=["Qe2h2", "Qh2h8"], csl=["Gh8"], nags=[1])
    games.append(g10)

    # ----------------------------------------------------
    # Example 11: Standard Battery Attack (Toluca Interzonal 1982)
    # ----------------------------------------------------
    g11 = create_game(
        headers={
            "Event": "Mating Motifs - Example 11",
            "Site": "Toluca Interzonal",
            "Date": "1982.??.??",
            "Round": "1.11",
            "White": "White",
            "Black": "J. Rubinetti",
            "Result": "1-0",
            "FEN": "5rk1/qp1r2pp/1bpp1p1B/p1nPpP1Q/P1P1P3/2N4P/1P3P1K/1R4R1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "The queen-rook battery"
        },
        fen="5rk1/qp1r2pp/1bpp1p1B/p1nPpP1Q/P1P1P3/2N4P/1P3P1K/1R4R1 w - - 0 1",
        comment=(
            "STANDARD BATTERY ATTACK\n\n"
            "Position given as a starting diagram.\n\n"
            "In this position White carries out a standard battery attack along the g-file and h6-diagonal."
        ),
        csl=["Gg7", "Gg8"],
        cal=["Bh6g7", "Rg1g7", "Qh5g4"]
    )
    b11 = g11.board()

    # Sideline 1.Rxg7+
    v11a_b = b11.copy()
    v11a_n, _ = add_san_move(g11, v11a_b, "Rxg7+", "Alternative capture smashing open lines.", cal=["Rg1g7"], nags=[1])
    v11a_n, _ = add_san_move(v11a_n, v11a_b, "Rxg7")
    v11a_n, _ = add_san_move(v11a_n, v11a_b, "Bxg7", "White has a decisive attack (+-).")

    # Main line: 1.Bxg7!
    n11 = g11
    n11, _ = add_san_move(n11, b11, "Bxg7!", "Smashing through Black's defense!", cal=["Bh6g7"], nags=[1])
    n11, _ = add_san_move(n11, b11, "Rxg7")
    n11, _ = add_san_move(n11, b11, "Rxg7+")
    n11, _ = add_san_move(n11, b11, "Kxg7")
    n11, _ = add_san_move(n11, b11, "Rg1+")
    n11, _ = add_san_move(n11, b11, "Kh8")

    # Sideline 4.Qh6?
    v11b_b = b11.copy()
    v11b_n, _ = add_san_move(n11, v11b_b, "Qh6?", "Premature queen move allowing Black to defend.", nags=[2])
    v11b_n, _ = add_san_move(v11b_n, v11b_b, "Rf7", "Black successfully parries the threat!")

    # Main line 4.Qg4!
    n11, _ = add_san_move(n11, b11, "Qg4!", "Forming the lethal battery! Black cannot protect both g7 and g8. Black resigned. Takeaway: Battery pressure forces defensive collapse on the adjacent file squares.", cal=["Qh5g4", "Qg4g7", "Qg4g8"], nags=[1])
    games.append(g11)

    # ----------------------------------------------------
    # Example 12: Boden's Mate (Schulder - Boden)
    # ----------------------------------------------------
    g12 = create_game(
        headers={
            "Event": "Mating Motifs - Example 12",
            "Site": "London",
            "Date": "1860.??.??",
            "Round": "1.12",
            "White": "R. Schulder",
            "Black": "S. Boden",
            "Result": "0-1",
            "FEN": "2k1rb1r/ppp3pp/2np1q2/5b2/2B2P2/2P1BQ2/PP1N1P1P/2KR3R b - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Boden's mate"
        },
        fen="2k1rb1r/ppp3pp/2np1q2/5b2/2B2P2/2P1BQ2/PP1N1P1P/2KR3R b - - 0 1",
        comment=(
            "THEORY CONCEPT: BODEN'S MATE\n\n"
            "Position given as a starting diagram.\n\n"
            "Named after Samuel Boden, this mate is delivered by two cooperating bishops on intersecting, criss-crossing diagonals, "
            "typically against an enemy king castled queenside whose escape squares are obstructed by friendly pieces.\n\n"
            "Cooperation of the Bishops: After the queen sacrifice, the second bishop enters the attack with devastating force."
        ),
        csl=["Ga3", "Gc3", "Gc1"],
        cal=["Qf6c3", "Bf8a3", "Bf5c2"]
    )
    b12 = g12.board()
    n12 = g12
    n12, _ = add_san_move(n12, b12, "d5!", "Deflecting the bishop from c4 and opening lines!", cal=["d6d5"], nags=[1])
    n12, _ = add_san_move(n12, b12, "Bxd5")
    n12, _ = add_san_move(n12, b12, "Qxc3+!!", "The immortal queen sacrifice! Annihilating the c3 defender.", csl=["Rc3"], cal=["Qf6c3"], nags=[3])
    n12, _ = add_san_move(n12, b12, "bxc3")
    n12, _ = add_san_move(n12, b12, "Ba3#", "Boden's checkmate! The twin bishops cross each other to deliver a masterpiece. Takeaway: In Boden's mate, criss-crossing bishops slice through the queenside pawn shield after a line-opening sacrifice.", csl=["Rc1"], cal=["Bf8a3", "Bf5d3"])
    games.append(g12)

    # ----------------------------------------------------
    # Example 13: Modern Boden's Trap (Chalupnik - Solozhenkin)
    # ----------------------------------------------------
    g13 = create_game(
        headers={
            "Event": "Mating Motifs - Example 13",
            "Site": "Gdynia",
            "Date": "1989.??.??",
            "Round": "1.13",
            "White": "M. Chalupnik",
            "Black": "E. Solozhenkin",
            "Result": "1-0",
            "FEN": "2kr1bnr/pp1nqppp/2p1b3/8/4PB2/2N2NP1/PPP1Q2P/2KR1B1R w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Boden's mate"
        },
        fen="2kr1bnr/pp1nqppp/2p1b3/8/4PB2/2N2NP1/PPP1Q2P/2KR1B1R w - - 0 1",
        comment=(
            "MODERN APPLICATION OF BODEN'S MATE\n\n"
            "Position given as a starting diagram.\n\n"
            "The white bishop on the f4-b8 diagonal is very dangerous. "
            "White uses Boden's idea in order to bring the queen into the attack."
        ),
        csl=["Ga6", "Gc6"],
        cal=["Qe2a6", "Bf4c7"]
    )
    b13 = g13.board()
    n13 = g13
    n13, _ = add_san_move(n13, b13, "Qa6!!", "Spectacular queen sacrifice based on Boden's mate, deflecting the defensive pawn!", csl=["Ra6"], cal=["Qe2a6"], nags=[3])

    # Sideline 1...bxa6 2.Bxa6#
    v13a_b = b13.copy()
    v13a_n, _ = add_san_move(n13, v13a_b, "bxa6", "Defensive try capturing the queen.")
    v13a_n, _ = add_san_move(v13a_n, v13a_b, "Bxa6#", "Boden's mate! The bishops cross lethal paths.", csl=["Rc8"], cal=["Bf1a6", "Bf4c7"])

    # Sideline 1...Ne5 2.Rxd8+
    v13c_b = b13.copy()
    v13c_n, _ = add_san_move(n13, v13c_b, "Ne5", "Defensive try attempting to block the diagonal.")
    v13c_n, _ = add_san_move(v13c_n, v13c_b, "Rxd8+", "Decisive exchange!", cal=["Rd1d8"])

    # Sub-variation 2...Kxd8 3.Qa5+
    v13c1_b = v13c_b.copy()
    v13c1_n, _ = add_san_move(v13c_n, v13c1_b, "Kxd8", "King captures.")
    v13c1_n, _ = add_san_move(v13c1_n, v13c1_b, "Qa5+", "Decisive check winning material (+-).", cal=["Qa6a5"])

    # Sub-variation 2...Qxd8 3.Nxe5
    v13c2_b = v13c_b.copy()
    v13c2_n, _ = add_san_move(v13c_n, v13c2_b, "Qxd8", "Queen recaptures.")
    v13c2_n, _ = add_san_move(v13c2_n, v13c2_b, "Nxe5", "White captures the knight with a winning position.")
    v13c2_n, _ = add_san_move(v13c2_n, v13c2_b, "bxa6")
    v13c2_n, _ = add_san_move(v13c2_n, v13c2_b, "Bxa6+")
    v13c2_n, _ = add_san_move(v13c2_n, v13c2_b, "Kc7")
    v13c2_n, _ = add_san_move(v13c2_n, v13c2_b, "Nxf7+", "Winning decisive material (+-).")

    # Main line 1...Qc5
    n13, _ = add_san_move(n13, b13, "Qc5", "The only way to protect the a-pawn.")
    n13, _ = add_san_move(n13, b13, "Na4!", "Deflecting the queen away from defending the critical entry squares!", cal=["Nc3a4"], nags=[1])

    # Sideline 2...Qf2
    v13b_b = b13.copy()
    v13b_n, _ = add_san_move(n13, v13b_b, "Qf2", "Infiltrating counter-attack.")
    v13b_n, _ = add_san_move(v13b_n, v13b_b, "Qxc6+!", "Sacrificing the queen to force the mate!", nags=[1])
    v13b_n, _ = add_san_move(v13b_n, v13b_b, "bxc6")
    v13b_n, _ = add_san_move(v13b_n, v13b_b, "Ba6#", "Boden's checkmate!", csl=["Rc8"])

    # Main line 2...Qe3+
    n13, _ = add_san_move(n13, b13, "Qe3+")
    n13, _ = add_san_move(n13, b13, "Bxe3")
    n13, _ = add_san_move(n13, b13, "bxa6")
    n13, _ = add_san_move(n13, b13, "Bxa6+")

    # Sideline 4...Kc7 5.Bf4+ +-
    v13d_b = b13.copy()
    v13d_n, _ = add_san_move(n13, v13d_b, "Kc7", "King tries the c7 square.")
    v13d_n, _ = add_san_move(v13d_n, v13d_b, "Bf4+", "Decisive check winning on the spot (+-).")

    # Main line 4...Kb8
    n13, _ = add_san_move(n13, b13, "Kb8")
    n13, _ = add_san_move(n13, b13, "Ne5!")
    n13, _ = add_san_move(n13, b13, "Kc7")
    n13, _ = add_san_move(n13, b13, "Nxf7!", "Decisive attack! Black resigned. Takeaway: Infiltration on the flank can exploit the geometry of criss-crossing diagonals to win decisive material or mate.", nags=[1])

    # Resignation refutation line: 6...Bxf7 7.Bf4+ Ne5 8.Bxe5+ Rd6 9.Rxd6 Bxd6 10.Bxg7 +-
    v13e_b = b13.copy()
    v13e_n, _ = add_san_move(n13, v13e_b, "Bxf7", "Black recaptures the knight.")
    v13e_n, _ = add_san_move(v13e_n, v13e_b, "Bf4+", "Check along the diagonal!")
    v13e_n, _ = add_san_move(v13e_n, v13e_b, "Ne5")
    v13e_n, _ = add_san_move(v13e_n, v13e_b, "Bxe5+")

    # Sub-variation 8...Bd6 9.Rxd6 Rxd6 10.Rd1 +-
    v13e_sub_b = v13e_b.copy()
    v13e_sub_n, _ = add_san_move(v13e_n, v13e_sub_b, "Bd6", "Alternative block with the bishop.")
    v13e_sub_n, _ = add_san_move(v13e_sub_n, v13e_sub_b, "Rxd6", "White captures on d6.")
    v13e_sub_n, _ = add_san_move(v13e_sub_n, v13e_sub_b, "Rxd6")
    v13e_sub_n, _ = add_san_move(v13e_sub_n, v13e_sub_b, "Rd1", "White wins decisive material (+-).")

    # Main branch of 8.Bxe5+: 8...Rd6
    v13e_n, _ = add_san_move(v13e_n, v13e_b, "Rd6", "Rook interposes.")
    v13e_n, _ = add_san_move(v13e_n, v13e_b, "Rxd6")
    v13e_n, _ = add_san_move(v13e_n, v13e_b, "Bxd6")
    v13e_n, _ = add_san_move(v13e_n, v13e_b, "Bxg7", "White emerges with a completely winning endgame (+-).")

    games.append(g13)

    return games


def build_ch01_book_exercises():
    exercises_data = [
        {
            "id": 1,
            "game": "M. Marco – Salter, Czernowitz 1929",
            "fen": "3r1rk1/pp3ppp/3pn3/1qpN4/5PP1/P5PQ/1PP5/1K1R4 w - - 0 1",
            "title": "Anastasia's mate",
            "to_move": "White",
            "stars": "★",
            "points": "1 point",
            "prompt": "White to move and win. Position given as a starting diagram. Calculate the forced mating breakthrough!",
            "moves": [
                ("Ne7+", "Cuts off escape squares and prepares the mating combination.", ["Gg8"], ["Nd5e7"]),
                ("Kh8", "", [], []),
                ("Qxh7+!!", "The classic queen sacrifice forces open the h-file!", ["Rh7"], ["Qh3h7"]),
                ("Kxh7", "", [], []),
                ("Rh1#", "Anastasia's checkmate! (1 point)", ["Rh7", "Ge7"], ["Rd1h1"])
            ],
            "sidelines": [
                {
                    "after_move_idx": -1,
                    "moves": [
                        ("Qxh7+?", "Premature sacrifice.", [], ["Qh3h7"]),
                        ("Kxh7", "", [], []),
                        ("Rh1+", "", [], ["Rd1h1"]),
                        ("Kg6!", "King escapes!", ["Gg6"], []),
                        ("Ne7+", "", [], ["Nd5e7"]),
                        ("Kf6", "", [], []),
                        ("Nd5+", "Perpetual check only (=).", [], ["Ne7d5"])
                    ]
                }
            ],
            "init_csl": ["Ge7", "Gh7", "Gg8"],
            "init_cal": ["Nd5e7", "Qh3h7", "Rd1h1"]
        },
        {
            "id": 2,
            "game": "E. Jackson – D. Baird, England – USA 1896",
            "fen": "6R1/2p1qr1k/1p1p1r1p/p3p3/2P1P3/2P3Q1/PP3P2/2K3R1 w - - 0 1",
            "title": "The queen + rook battery",
            "to_move": "White",
            "stars": "★",
            "points": "1 point",
            "prompt": "White to move and win. Position given as a starting diagram. Find the stunning heavy piece sacrifice!",
            "moves": [
                ("Rh8+!!", "Brilliant deflection sacrifice, forcing the king into the mating square!", ["Rh8"], ["Rg8h8"]),
                ("Kxh8", "", [], []),
                ("Qg8#", "Checkmate! Supported by the rook on g1. (1 point)", ["Rh8"], ["Qg3g8"])
            ],
            "sidelines": [],
            "init_csl": ["Gh8", "Gg8"],
            "init_cal": ["Rg8h8", "Qg3g8"]
        },
        {
            "id": 3,
            "game": "E. Canal – N.N., Simultaneous game 1934",
            "fen": "2kr2nr/pp1n1ppp/2p1p3/8/1P1P1B2/2N2Q1P/1PPKBPP1/7q w - - 0 1",
            "title": "Boden's mate",
            "to_move": "White",
            "stars": "★",
            "points": "1 point",
            "prompt": "White to move and win. Position given as a starting diagram. Uncork the legendary Peruvian Immortal combination!",
            "moves": [
                ("Qxc6+!!", "The immortal queen sacrifice! Demolishing the c6 pawn to open the diagonal for the bishop.", ["Rc6"], ["Qf3c6"]),
                ("bxc6", "", [], []),
                ("Ba6#", "Boden's checkmate! The bishops cross lethal paths. (1 point)", ["Rc8", "Gf4"], ["Be2a6"])
            ],
            "sidelines": [],
            "init_csl": ["Gc6", "Ga6"],
            "init_cal": ["Qf3c6", "Be2a6"]
        },
        {
            "id": 4,
            "game": "K. Ojanen – M. Peretz, Siegen Olympiad 1970",
            "fen": "5r2/p3Qnkp/1p3Np1/2p3P1/3q4/5P2/PP3R2/4R1K1 w - - 0 1",
            "title": "The Arabian mate",
            "to_move": "White",
            "stars": "★",
            "points": "1 point",
            "prompt": "White to move and win. Position given as a starting diagram. Shatter Black's defenses with an Arabian mate combination!",
            "moves": [
                ("Qxf8+!!", "White sacrifices the queen to force the king onto the back rank!", ["Rf8"], ["Qe7f8"]),
                ("Kxf8", "", [], []),
                ("Re8+", "Cutting off the king's retreat.", [], ["Re1e8"]),
                ("Kg7", "", [], []),
                ("Rg8#", "Arabian mate! Supported by the knight on f6. (1 point)", ["Rg7", "Gf6"], ["Re8g8"])
            ],
            "sidelines": [],
            "init_csl": ["Gf8", "Gg8"],
            "init_cal": ["Qe7f8", "Nf6g8"]
        },
        {
            "id": 5,
            "game": "M. Shereshevsky – V. Kupreichik, Minsk 1976",
            "fen": "r1b2r1k/ppb2ppB/3q4/8/2PN1n1Q/PP6/1B3PPP/R4RK1 b - - 0 1",
            "title": "The queen + bishop battery",
            "to_move": "Black",
            "stars": "★",
            "points": "1 point",
            "prompt": "Black to move and win. Position given as a starting diagram. Find the quickest decisive blow!",
            "moves": [
                ("Nh3+!", "Discovered attack along the b8-h2 diagonal! White resigned.", ["Gh1"], ["Nf4h3"])
            ],
            "sidelines": [
                {
                    "after_move_idx": 0,
                    "moves": [
                        ("gxh3", "Defensive try capturing with the pawn.", [], []),
                        ("Qxh2#", "Checkmate along the battery diagonal! (1 point)", ["Rh2"], ["Qd6h2"])
                    ]
                },
                {
                    "after_move_idx": 0,
                    "moves": [
                        ("Qxh3", "Defensive try giving up the queen.", [], []),
                        ("Bxh3", "Decisive material advantage (-+). (1 point)", [], ["Bc8h3"])
                    ]
                }
            ],
            "init_csl": ["Gh2", "Gh3"],
            "init_cal": ["Nf4h3", "Qd6h2"]
        },
        {
            "id": 6,
            "game": "M. Gurevich – N. Short, Rotterdam 1990",
            "fen": "5r1k/6p1/p2p1rRp/2pPpq1Q/8/PPp1P3/5P1R/K7 w - - 0 1",
            "title": "Mate along open lines",
            "to_move": "White",
            "stars": "★",
            "points": "1 point",
            "prompt": "White to move and win. Position given as a starting diagram. Rip open the h-file for the double rooks!",
            "moves": [
                ("Qxh6+!", "Ripping open the king's defensive shield! Black cannot survive.", ["Rh6"], ["Qh5h6"]),
                ("gxh6", "", [], []),
                ("Rhxh6#", "Checkmate along the h-file! (1 point)", ["Rh8"], ["Rh2h6"])
            ],
            "sidelines": [
                {
                    "after_move_idx": 0,
                    "moves": [
                        ("Kg8", "King tries to flee to the g-file.", [], []),
                        ("Rxg7#", "Checkmate on g7! (1 point)", ["Rg7"], ["Rg6g7"])
                    ]
                }
            ],
            "init_csl": ["Gh6", "Gg7"],
            "init_cal": ["Qh5h6", "Rh2h6"]
        },
        {
            "id": 7,
            "game": "J. Blackburne – W. Steinitz, London 1883",
            "fen": "r1n3k1/pp2q2p/2ppr1pQ/4p3/8/2N4R/PPP3PP/5RK1 w - - 0 1",
            "title": "The queen + rook battery",
            "to_move": "White",
            "stars": "★",
            "points": "1 point",
            "prompt": "White to move and win. Position given as a starting diagram. Deflect the defender and deliver mate!",
            "moves": [
                ("Rf8+!", "Deflecting the black queen away from defending h7!", ["Rf8"], ["Rf1f8"]),
                ("Qxf8", "", [], []),
                ("Qxh7#", "Checkmate on h7! Protected by the rook on h3. (1 point)", ["Rh7"], ["Qh6h7"])
            ],
            "sidelines": [],
            "init_csl": ["Gf8", "Gh7"],
            "init_cal": ["Rf1f8", "Qh6h7"]
        },
        {
            "id": 8,
            "game": "E. Lobron – S. Bouaziz, Hanover 1983",
            "fen": "4rr1k/p4pb1/5R1p/1p2q3/3p4/3P2R1/PP1Q2BP/7K w - - 0 1",
            "title": "Mate along open lines",
            "to_move": "White",
            "stars": "★",
            "points": "1 point",
            "prompt": "White to move and win. Position given as a starting diagram. Force mate with the rook battery!",
            "moves": [
                ("Qxh6+!", "Sacrificing the queen to tear apart the defensive barricade!", ["Rh6"], ["Qd2h6"]),
                ("Bxh6", "", [], []),
                ("Rh6#", "Checkmate! (1 point)", ["Rh6"], ["Rf6h6"])
            ],
            "sidelines": [
                {
                    "after_move_idx": -1,
                    "moves": [
                        ("Rxh6+?!", "Inaccurate capture allowing the king to slip away.", [], []),
                        ("Kg8", "The king escapes the mating net.", ["Gg8"], [])
                    ]
                },
                {
                    "after_move_idx": 0,
                    "moves": [
                        ("Kg8", "King attempts to flee.", [], []),
                        ("Rxg7#", "Checkmate! (1 point)", ["Rg7"], ["Rg3g7"])
                    ]
                }
            ],
            "init_csl": ["Gh6", "Gg7"],
            "init_cal": ["Qd2h6", "Rf6h6"]
        },
        {
            "id": 9,
            "game": "J. Loewenthal – A. Anderssen, London 1851",
            "fen": "r4r1k/ppn4p/2p2N2/4P3/2pP1N2/5K2/PPP5/6R1 w - - 0 1",
            "title": "The Arabian mate",
            "to_move": "White",
            "stars": "★★",
            "points": "1 point",
            "prompt": "White to move and win. Position given as a starting diagram. Uncork the Arabian mating maneuver!",
            "moves": [
                ("Ng6+!", "The knight jumps to g6 with check, opening the h-file!", ["Rg6"], ["Nf4g6"]),
                ("hxg6", "", [], []),
                ("Rh1+", "Checking along the open h-file!", [], ["Rg1h1"]),
                ("Kg7", "", [], []),
                ("Rh7#", "Checkmate! The rook and knight dominate the corner. (1 point)", ["Rh7", "Gf6"], ["Rh1h7"])
            ],
            "sidelines": [
                {
                    "after_move_idx": 0,
                    "moves": [
                        ("Kg7", "King attempts to flee to the g-file.", [], []),
                        ("Nxf8+", "Winning decisive material!", [], ["Nf4f8"]),
                        ("Kxf8", "", [], []),
                        ("Nxh7+", "White is completely winning.", [], ["Nf6h7"])
                    ]
                }
            ],
            "init_csl": ["Gg6", "Gh1", "Gh7"],
            "init_cal": ["Nf4g6", "Rg1h1"]
        },
        {
            "id": 10,
            "game": "N.N. – P. Morphy, New Orleans 1857",
            "fen": "k1r5/1p4pq/p7/5n2/3nQ3/P7/RPP2PPP/2B2RK1 b - - 0 1",
            "title": "Anastasia's mate",
            "to_move": "Black",
            "stars": "★★★",
            "points": "2 points",
            "prompt": "Black to move and win. Position given as a starting diagram. Masterpiece combination by Paul Morphy!",
            "moves": [
                ("Ng3!!", "Brilliant knight sacrifice deflecting White's queen away from the defense!", ["Gg3"], ["Nf5g3"]),
                ("Qxd4", "", [], []),
                ("Ne2+", "Forcing the king into the corner!", ["Rh1"], ["Nd4e2"]),
                ("Kh1", "", [], []),
                ("Qxh2+!!", "The immortal queen sacrifice!", ["Rh2"], ["Qh7h2"]),
                ("Kxh2", "", [], []),
                ("Rh8+", "Checking along the open file!", [], ["Rc8h8"]),
                ("Bh6", "", [], []),
                ("Rxh6+", "", [], ["Rh8h6"]),
                ("Qh4", "", [], []),
                ("Rxh4#", "Anastasia's checkmate! (2 points)", ["Rh2", "Ge2"], ["Rh6h4"])
            ],
            "sidelines": [
                {
                    "after_move_idx": 0,
                    "moves": [
                        ("Qxh7", "Defensive try capturing the black queen.", [], []),
                        ("Nde2#", "Checkmate with the second knight! (1 point)", ["Rh1"], ["Nd4e2"])
                    ]
                },
                {
                    "after_move_idx": 3,
                    "moves": [
                        ("Nxd4", "Taking the queen is good, but misses the forced checkmate! (1 point)", [], [])
                    ]
                }
            ],
            "init_csl": ["Gg3", "Ge2"],
            "init_cal": ["Nf5g3", "Qh7h2"]
        },
        {
            "id": 11,
            "game": "Gnauk – Böm, Prague 1977",
            "fen": "5r1k/1p1br2p/pqnbpp2/3p4/3P4/P1NQ1N2/1PB2PPP/R3R1K1 w - - 0 1",
            "title": "The queen + bishop battery",
            "to_move": "White",
            "stars": "★★",
            "points": "2 points",
            "prompt": "White to move and win. Position given as a starting diagram. Win material using battery pressure!",
            "moves": [
                ("Nxd5!", "Eliminating the key defensive pawn with tactical clarity!", ["Gd5"], ["Nc3d5"]),
                ("exd5", "", [], []),
                ("Rxe7", "Winning decisive material! Black has no defence against queen checkmate on h7. (2 points)", ["Ge7", "Gh7"], ["Re1e7"])
            ],
            "sidelines": [
                {
                    "after_move_idx": 2,
                    "moves": [
                        ("f5", "Attempting to shut the diagonal."),
                        ("Rxd7", "White simply takes the bishop on d7 with a completely winning position.")
                    ]
                }
            ],
            "init_csl": ["Gd5", "Ge7"],
            "init_cal": ["Nc3d5", "Re1e7"]
        },
        {
            "id": 12,
            "game": "L. Karlsson – Rogard, Sweden 1978",
            "fen": "2kr1r2/pp1n3p/2p1bp2/8/5B2/8/PP2BP1P/2R1K1R1 w - - 0 1",
            "title": "Boden's mate",
            "to_move": "White",
            "stars": "★",
            "points": "1 point",
            "prompt": "White to move and win. Position given as a starting diagram. Deliver Boden's mate with the rooks and bishops!",
            "moves": [
                ("Rxc6+!!", "Rook sacrifice shattering the c-pawn barrier!", ["Rc6"], ["Rc1c6"]),
                ("bxc6", "", [], []),
                ("Ba6#", "Boden's checkmate! (1 point)", ["Rc8", "Gf4"], ["Be2a6"])
            ],
            "sidelines": [],
            "init_csl": ["Gc6", "Ga6"],
            "init_cal": ["Rc1c6", "Be2a6"]
        }
    ]

    games = []
    for ex in exercises_data:
        headers = {
            "Event": f"Mating Motifs - Exercise {ex['id']:02d}",
            "Site": ex['game'],
            "Date": "2026.10.11",
            "Round": f"1.{ex['id'] + 20:02d}",
            "White": f"{ex['to_move']} to move",
            "Black": ex['title'],
            "Result": "*",
            "FEN": ex['fen'],
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "ExerciseNumber": f"1-{ex['id']}",
            "Difficulty": ex['stars'],
            "Points": ex['points']
        }

        root_comment = (
            f"BOOK EXERCISE 1-{ex['id']:02d}: {ex['title'].upper()}\n"
            f"Position given as a starting diagram.\n\n"
            f"{ex['prompt']}\n\n"
            f"Game: {ex['game']}\n"
            f"Difficulty: {ex['stars']} | Award: {ex['points']}"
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
                for item in s['moves']:
                    v_san = item[0]
                    v_com = item[1] if len(item) > 1 else ""
                    v_csl = item[2] if len(item) > 2 else []
                    v_cal = item[3] if len(item) > 3 else []
                    var_node, _ = add_san_move(var_node, var_board, v_san, comment=v_com, csl=v_csl, cal=v_cal)
            elif parent_idx < len(move_nodes):
                parent_node, parent_b = move_nodes[parent_idx]
                var_node = parent_node
                var_board = parent_b.copy()
                for item in s['moves']:
                    v_san = item[0]
                    v_com = item[1] if len(item) > 1 else ""
                    v_csl = item[2] if len(item) > 2 else []
                    v_cal = item[3] if len(item) > 3 else []
                    var_node, _ = add_san_move(var_node, var_board, v_san, comment=v_com, csl=v_csl, cal=v_cal)

        games.append(game)

    return games


def get_all_ch01_games():
    """Return all 49 games for Chapter 1: Theory + Book Exercises + Practice Exercises."""
    theory = build_ch01_theory()
    book_ex = build_ch01_book_exercises()
    practice_ex = process_lichess_exercises("chapters/yusupov_fundamentals_1/Chapter01_Mating_motifs/lichess_exercises.json", 1, "Mating Motifs")
    return theory, book_ex, practice_ex


def export_games_to_pgn(games, filepath):
    """Write list of chess.pgn.Game objects to a PGN file."""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        exporter = chess.pgn.FileExporter(f)
        for g in games:
            g.accept(exporter)
            f.write("\n\n")
    print(f"Exported {len(games):2d} games -> {filepath}")


def save_all_ch01_pgns():
    """Build and save all Chapter 1 PGN files across chapters/ and PGN Database/."""
    theory, book_ex, practice_ex = get_all_ch01_games()
    all_games = theory + book_ex + practice_ex

    # 1. Master Chapter PGN in chapters/
    ch_pgn_path = "chapters/yusupov_fundamentals_1/Chapter01_Mating_motifs/Chapter01_Mating_motifs.pgn"
    export_games_to_pgn(all_games, ch_pgn_path)

    # 2. Master Chapter PGN in PGN Database/
    db_pgn_path = "PGN Database/yusupov_fundamentals_1/Chapter01_Mating_motifs.pgn"
    export_games_to_pgn(all_games, db_pgn_path)

    # 3. Modular PGNs in PGN Database/modules/
    modules_dir = "PGN Database/yusupov_fundamentals_1/modules"
    export_games_to_pgn(theory, os.path.join(modules_dir, "Chapter01_Theory.pgn"))
    export_games_to_pgn(book_ex, os.path.join(modules_dir, "Chapter01_Book_Exercises.pgn"))
    export_games_to_pgn(practice_ex, os.path.join(modules_dir, "Chapter01_Lichess_Exercises.pgn"))

    print(f"Successfully updated all Chapter 1 PGN files ({len(all_games)} games total).")


if __name__ == "__main__":
    save_all_ch01_pgns()
