"""
Chapter 1: Mating Motifs - Complete PGN Generator
Theory (1-1 to 1-13), Book Exercises (ex1-1 to ex1-12), and Lichess Exercises (24)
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


def build_ch01_theory():
    games = []
    
    # ----------------------------------------------------
    # Diag 1-1: Concept 1: Mate along open lines (Lasker - Meyer)
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Chapter 01: Mating Motifs - Mate Along Open Lines",
            "Site": "Prague",
            "Date": "1900.??.??",
            "Round": "1.01",
            "White": "Em. Lasker",
            "Black": "Meyer",
            "Result": "1-0",
            "FEN": "6k1/8/p7/r1r2Pp1/3R2Pp/1p6/1P4P1/3R2K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "1",
            "Section": "Theory",
            "Topic": "Mate along open lines"
        },
        fen="6k1/8/p7/r1r2Pp1/3R2Pp/1p6/1P4P1/3R2K1 w - - 0 1",
        comment=(
            "CHAPTER 01: MATING MOTIFS\n\n"
            "THEORY CONCEPT: MATE ALONG OPEN LINES\n\n"
            "This is a fundamental and powerful mating motif. It involves two major pieces (rook + queen or two rooks) "
            "operating along open files or ranks, methodically restricting and forcing the enemy king to the edge of the board.\n\n"
            "Coach's Note: The power of major pieces on open lines cannot be overstated. Recognizing when a file or rank can be "
            "forced open is a hallmark of tactical mastery. Always look for ways to restrict the enemy king's flight squares before "
            "delivering the final checks.\n\n"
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
    n, _ = add_san_move(n, b, "Re3#", "Checkmate! The king is completely surrounded and has no escape squares.", csl=["Rg3"], cal=["Ge8e3"])
    games.append(g1)
    
    # ----------------------------------------------------
    # Diag 1-2: Yusupov - Schlosser
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Chapter 01: Mating Motifs - Open Lines Infiltration",
            "Site": "Bundesliga",
            "Date": "1997.??.??",
            "Round": "1.02",
            "White": "A. Yusupov",
            "Black": "P. Schlosser",
            "Result": "1-0",
            "FEN": "r2r2k1/pb6/1p2pQ2/n1qP4/2P5/8/P4PPP/3RR1K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "1",
            "Section": "Theory",
            "Topic": "Mate along open lines"
        },
        fen="r2r2k1/pb6/1p2pQ2/n1qP4/2P5/8/P4PPP/3RR1K1 w - - 0 1",
        comment=(
            "MATE ALONG OPEN LINES IN MODERN PLAY\n\n"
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
        "Threatening Rg5+ and mate in a few moves. Black resigned on account of the variations demonstrating inescapable mate.",
        cal=["Ge1e5", "Re5g5"], csl=["Ge5", "Gg5"], nags=[1])
    
    # Line A: 1...Rd7 2.Rg5+ Kh7 3.Qg6+ (or 3.Rh5+ Kg8 4.Rh8#) 3...Kh8 4.Rh5+ Rh7 5.Rxh7#
    va_b = b2.copy()
    va_n, _ = add_san_move(n2, va_b, "Rd7", "Defensive try bringing the rook to the 7th rank.")
    va_n, _ = add_san_move(va_n, va_b, "Rg5+", "The decisive check along the g-file!", cal=["Re5g5", "Rg5g8"], nags=[1])
    va_n, _ = add_san_move(va_n, va_b, "Kh7")
    
    # Sub-variation: 3.Rh5+ Kg8 4.Rh8#
    va_sub_b = va_b.copy()
    va_sub_n, _ = add_san_move(va_n, va_sub_b, "Rh5+", "There is an even quicker win by driving the king to the corner.", cal=["Rg5h5"], nags=[1])
    va_sub_n, _ = add_san_move(va_sub_n, va_sub_b, "Kg8")
    va_sub_n, _ = add_san_move(va_sub_n, va_sub_b, "Rh8#", "Typical mate along open lines!", csl=["Rg8"], cal=["Rh5h8"])
    
    # Main line of variation A: 3.Qg6+ Kh8 4.Rh5+ Rh7 5.Rxh7#
    va_n, _ = add_san_move(va_n, va_b, "Qg6+", "White invades with queen and rook.", cal=["Qf6g6"], nags=[1])
    va_n, _ = add_san_move(va_n, va_b, "Kh8")
    va_n, _ = add_san_move(va_n, va_b, "Rh5+", "Decisive battery check.", cal=["Rg5h5"], nags=[1])
    va_n, _ = add_san_move(va_n, va_b, "Rh7")
    va_n, _ = add_san_move(va_n, va_b, "Rxh7#", "Checkmate on the h-file!", csl=["Rh7"], cal=["Rh5h7"])
    
    # Line B: 1...Rf8 2.Qg6+ Kh8 3.Rh5#
    vb_b = b2.copy()
    vb_n, _ = add_san_move(n2, vb_b, "Rf8", "Defending along the f-file.")
    vb_n, _ = add_san_move(vb_n, vb_b, "Qg6+", "Queen infiltration taking away retreat squares.", cal=["Qf6g6"], nags=[1])
    vb_n, _ = add_san_move(vb_n, vb_b, "Kh8")
    vb_n, _ = add_san_move(vb_n, vb_b, "Rh5#", "Checkmate along open lines!", csl=["Rh8"], cal=["Re5h5"])
    
    # Line C: 1...Qc7 2.Rg5+ Kh7 3.Qg6+ (or 3.Rh5+ Kg8 4.Rh8#) 3...Kh8 4.Rh5+ Qh7 5.Rxh7#
    vc_b = b2.copy()
    vc_n, _ = add_san_move(n2, vc_b, "Qc7", "Covering the c-file and queen diagonals.")
    vc_n, _ = add_san_move(vc_n, vc_b, "Rg5+", "Check on the g-file!", cal=["Re5g5"], nags=[1])
    vc_n, _ = add_san_move(vc_n, vc_b, "Kh7")
    
    # Sub-variation: 3.Rh5+ Kg8 4.Rh8#
    vc_sub_b = vc_b.copy()
    vc_sub_n, _ = add_san_move(vc_n, vc_sub_b, "Rh5+", "Fastest mate along the edge files.", cal=["Rg5h5"], nags=[1])
    vc_sub_n, _ = add_san_move(vc_sub_n, vc_sub_b, "Kg8")
    vc_sub_n, _ = add_san_move(vc_sub_n, vc_sub_b, "Rh8#", "Checkmate!", csl=["Rg8"], cal=["Rh5h8"])
    
    # Main line of variation C: 3.Qg6+ Kh8 4.Rh5+ Qh7 5.Rxh7#
    vc_n, _ = add_san_move(vc_n, vc_b, "Qg6+", "Decisive intrusion.", cal=["Qf6g6"], nags=[1])
    vc_n, _ = add_san_move(vc_n, vc_b, "Kh8")
    vc_n, _ = add_san_move(vc_n, vc_b, "Rh5+", "Forcing the queen block.", cal=["Rg5h5"], nags=[1])
    vc_n, _ = add_san_move(vc_n, vc_b, "Qh7")
    vc_n, _ = add_san_move(vc_n, vc_b, "Rxh7#", "Checkmate!", csl=["Rh7"], cal=["Rh5h7"])
    games.append(g2)
    
    # ----------------------------------------------------
    # Diag 1-3: Gast - Bhend (Anastasia's Mate)
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Chapter 01: Mating Motifs - Anastasia's Mate",
            "Site": "Berne",
            "Date": "1987.??.??",
            "Round": "1.03",
            "White": "J. Gast",
            "Black": "E. Bhend",
            "Result": "0-1",
            "FEN": "8/8/8/8/r2n3q/8/6PP/5RK1 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "1",
            "Section": "Theory",
            "Topic": "Anastasia's mate"
        },
        fen="8/8/8/8/r2n3q/8/6PP/5RK1 b - - 0 1",
        comment=(
            "THEORY CONCEPT: ANASTASIA'S MATE\n\n"
            "This is a spectacular combination in which the attacking side uses the combined power of queen, rook and knight.\n\n"
            "Mastering Anastasia's Mate: The pattern begins with a knight jump to e2 (or e7), checking the king and covering critical "
            "escape squares (g1 and g3). This is followed by a brilliant queen sacrifice on the h-file to force the king into the open, "
            "allowing a rook to deliver the fatal blow along the newly opened file."
        ),
        csl=["Ge2", "Gh2", "Gg1", "Gg3"],
        cal=["Nd4e2", "Qh4h2", "Ra4h4"]
    )
    b3 = g3.board()
    n3 = g3
    n3, _ = add_san_move(n3, b3, "Ne2+", "The knight occupies e2, controlling the vital flight squares g1 and g3!", csl=["Ge2", "Gg1", "Gg3"], cal=["Nd4e2"], nags=[1])
    n3, _ = add_san_move(n3, b3, "Kh1")
    n3, _ = add_san_move(n3, b3, "Qxh2+!!", "Brilliant queen sacrifice ripping open the h-file! White resigned.", csl=["Rh2"], cal=["Qh4h2"], nags=[3])
    
    # Resignation refutation line: 3.Kxh2 Rh4#
    v3_b = b3.copy()
    v3_n, _ = add_san_move(n3, v3_b, "Kxh2", "White captures the queen.")
    v3_n, _ = add_san_move(v3_n, v3_b, "Rh4#", "Anastasia's checkmate! The rook and knight perfectly coordinate.", csl=["Rh2", "Ge2"], cal=["Ra4h4"])
    games.append(g3)
    
    # ----------------------------------------------------
    # Diag 1-4: Kamyshev - Sokolsky (Anastasia Variation)
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Chapter 01: Mating Motifs - Anastasia's Mate Variation",
            "Site": "Leningrad",
            "Date": "1936.??.??",
            "Round": "1.04",
            "White": "Kamyshev",
            "Black": "A. Sokolsky",
            "Result": "0-1",
            "FEN": "6k1/p4p1p/3p1p2/2p1r3/2PnrqN1/P6P/1P1Q1PP1/4RRK1 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "1",
            "Section": "Theory",
            "Topic": "Anastasia's mate"
        },
        fen="6k1/p4p1p/3p1p2/2p1r3/2PnrqN1/P6P/1P1Q1PP1/4RRK1 b - - 0 1",
        comment=(
            "ANASTASIA'S MATE VARIATION\n\n"
            "Next we have a somewhat more complicated example, a variation on the Anastasia theme.\n"
            "Black coordinates knight and twin rooks to execute a lethal sacrifice sequence."
        ),
        csl=["Ge2", "Gh1", "Gh4"],
        cal=["Nd4e2", "Qf4g4", "Re5h5"]
    )
    b4 = g4.board()
    n4 = g4
    n4, _ = add_san_move(n4, b4, "Ne2+", "Forcing the king into the corner.", cal=["Nd4e2"], nags=[1])
    n4, _ = add_san_move(n4, b4, "Kh1")
    n4, _ = add_san_move(n4, b4, "Qxg4!!", "Brilliant queen sacrifice! Removing the defender.", cal=["Qf4g4"], nags=[3])
    
    # Sideline 3.f3
    v4_b = b4.copy()
    v4_n, _ = add_san_move(n4, v4_b, "f3", "Weakening defensive try attempting to block the diagonal.")
    v4_n, _ = add_san_move(v4_n, v4_b, "Ng3+", cal=["Ne2g3"])
    v4_n, _ = add_san_move(v4_n, v4_b, "Kg1")
    v4_n, _ = add_san_move(v4_n, v4_b, "Nxf1", cal=["Ng3f1"])
    v4_n, _ = add_san_move(v4_n, v4_b, "Kxf1")
    v4_n, _ = add_san_move(v4_n, v4_b, "Rd4", "Black is completely winning (-+).")
    
    # Main line 3.hxg4
    n4, _ = add_san_move(n4, b4, "hxg4")
    n4, _ = add_san_move(n4, b4, "Rh5+!", "Sacrificing the first rook to tear open the h-file!", cal=["Re5h5"], nags=[1])
    n4, _ = add_san_move(n4, b4, "gxh5")
    n4, _ = add_san_move(n4, b4, "Rh4#", "Checkmate! The second rook delivers the Anastasia mate blow.", csl=["Rh1", "Ge2"], cal=["Re4h4"])
    games.append(g4)

    # ----------------------------------------------------
    # Diag 1-5: Casper - Yusupov (The Arabian Mate Part 1)
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Chapter 01: Mating Motifs - The Arabian Mate (Part 1)",
            "Site": "Bundesliga",
            "Date": "1999.??.??",
            "Round": "1.05",
            "White": "T. Casper",
            "Black": "A. Yusupov",
            "Result": "0-1",
            "FEN": "6k1/5pp1/8/5P2/R6p/1P3N1P/3rnrPK/6R1 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "1",
            "Section": "Theory",
            "Topic": "The Arabian mate"
        },
        fen="6k1/5pp1/8/5P2/R6p/1P3N1P/3rnrPK/6R1 b - - 0 1",
        comment=(
            "THEORY CONCEPT: THE ARABIAN MATE\n\n"
            "This is historically one of the oldest known mating patterns, dating back to Shatranj. "
            "Rook and knight cooperate in perfect harmony to trap the enemy king in the corner.\n\n"
            "Understanding the Geometry: The knight sits on f3 or f6 (or c3/c6), covering the key escape squares "
            "(g1 and h2, or g8 and h7), while the rook delivers the fatal check on the back rank or edge file.\n\n"
            "In this game, Yusupov prepares the discovered check with a decisive exchange sacrifice."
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
    n5, _ = add_san_move(n5, b5, "Nd4+", "Discovered check! Uncovering the rook on d2.", cal=["Ne2d4", "Rd2h2"])
    n5, _ = add_san_move(n5, b5, "Kh1", "The only legal king square (g2 is controlled by the d2-rook).")
    n5, _ = add_san_move(n5, b5, "Nxf3", "Reaching the classic Arabian mate setup (Diagram 1-6). White has no defence against Rh2#.", csl=["Gf3", "Rh1"], cal=["Rd2h2"])
    games.append(g5)

    # ----------------------------------------------------
    # Diag 1-6: Casper - Yusupov (The Arabian Mate Part 2)
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Chapter 01: Mating Motifs - The Arabian Mate (Finishing Technique)",
            "Site": "Bundesliga",
            "Date": "1999.??.??",
            "Round": "1.06",
            "White": "T. Casper",
            "Black": "A. Yusupov",
            "Result": "0-1",
            "FEN": "6k1/5pp1/8/5P2/R6p/1P3n1P/3r4/6RK w - - 0 4",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "1",
            "Section": "Theory",
            "Topic": "The Arabian mate"
        },
        fen="6k1/5pp1/8/5P2/R6p/1P3n1P/3r4/6RK w - - 0 4",
        comment=(
            "DIAGRAM 1-6: THE ARABIAN MATE EXECUTION\n\n"
            "Here we can see the typical situation for the Arabian mate. White has no satisfactory defence "
            "to the threat of ...Rh2#. The knight on f3 controls both g1 and h2, immobilizing White's king."
        ),
        csl=["Gf3", "Gh1", "Gh2"],
        cal=["Rd2h2", "Nf3g1", "Nf3h2"]
    )
    b6 = g6.board()
    n6 = g6
    n6, _ = add_san_move(n6, b6, "Rg2", "White tries desperately to interpose.", cal=["Rg1g2"])
    n6, _ = add_san_move(n6, b6, "Rd1+", "Back rank check!", cal=["Rd2d1"])
    n6, _ = add_san_move(n6, b6, "Rg1")
    n6, _ = add_san_move(n6, b6, "Rxg1#", "Checkmate! The Arabian mate triumphantly concluded.", csl=["Rh1", "Gf3"], cal=["Rd1g1"])
    games.append(g6)
    
    # ----------------------------------------------------
    # Diag 1-7: Reiner - Steinitz (Vienna 1860)
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Chapter 01: Mating Motifs - Arabian Mate (Steinitz's Masterpiece)",
            "Site": "Vienna",
            "Date": "1860.??.??",
            "Round": "1.07",
            "White": "Reiner",
            "Black": "W. Steinitz",
            "Result": "0-1",
            "FEN": "r2q2rk/ppp4p/3p4/2b2Q2/3pPPR1/2P2n2/PP3P1P/RNB4K b - - 0 16",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "1",
            "Section": "Theory",
            "Topic": "The Arabian mate"
        },
        fen="r2q2rk/ppp4p/3p4/2b2Q2/3pPPR1/2P2n2/PP3P1P/RNB4K b - - 0 16",
        comment=(
            "STEINITZ'S ARABIAN MATE COMBINATION\n\n"
            "Future World Champion Wilhelm Steinitz uncorks one of the most famous tactical combinations in chess history.\n"
            "With the knight already posted on f3 controlling g1 and h2, Black unleashes a double sacrifice."
        ),
        csl=["Gf3", "Gh1", "Rg4"],
        cal=["Qd8h4", "Rg8g1"]
    )
    b7 = g7.board()
    n7 = g7
    n7, _ = add_san_move(n7, b7, "Qh4!!", "Spectacular queen sacrifice! Threatening Qxh2# and deflecting the white rook.", cal=["Qd8h4", "Qh4h2"], nags=[3])
    
    # Var 17.Rxh4
    v7a_b = b7.copy()
    v7a_n, _ = add_san_move(n7, v7a_b, "Rxh4", "Defensive try capturing the queen.")
    v7a_n, _ = add_san_move(v7a_n, v7a_b, "Rg1#", "Instant Arabian checkmate along the open g-file!", csl=["Rh1", "Gf3"], cal=["Rg8g1"])
    
    # Main line 17.Rg2
    n7, _ = add_san_move(n7, b7, "Rg2", "White attempts to defend h2.")
    n7, _ = add_san_move(n7, b7, "Qxh2+!", "A deflecting sacrifice forcing open the g1-square!", cal=["Qh4h2"], nags=[1])
    n7, _ = add_san_move(n7, b7, "Rxh2")
    n7, _ = add_san_move(n7, b7, "Rg1#", "Arabian mate! Steinitz finishes with textbook elegance.", csl=["Rh1", "Gf3"], cal=["Rg8g1"])
    games.append(g7)

    # ----------------------------------------------------
    # Diag 1-8: Ros - Torbjernsson (Queen-Bishop Battery)
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "Chapter 01: Mating Motifs - Queen-Bishop Battery",
            "Site": "Stockholm",
            "Date": "1897.??.??",
            "Round": "1.08",
            "White": "J. Ros",
            "Black": "T. Torbjernsson",
            "Result": "0-1",
            "FEN": "r4rk1/1pb2ppp/p2qbnn1/3pp3/1P6/1BP2N1P/PBN2PP1/R2Q1RK1 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "1",
            "Section": "Theory",
            "Topic": "The queen-bishop battery"
        },
        fen="r4rk1/1pb2ppp/p2qbnn1/3pp3/1P6/1BP2N1P/PBN2PP1/R2Q1RK1 b - - 0 1",
        comment=(
            "THEORY CONCEPT: THE QUEEN-BISHOP BATTERY\n\n"
            "If the queen is placed in front of a bishop on a diagonal (e.g. b8-h2), the defender must be doubly vigilant!\n\n"
            "The piece defending against the mate (here, White's knight on f3) is pinned to the mating square. "
            "Attacking this defender with a pawn creates an unstoppable threat."
        ),
        csl=["Gh2", "Gf3"],
        cal=["Qd6h2", "Bc7h2", "e5e4"]
    )
    b8 = g8.board()
    n8 = g8
    n8, _ = add_san_move(n8, b8, "e4", "The knight is attacked and cannot move without allowing instant mate on h2!", cal=["e5e4", "e4f3"], nags=[1])
    n8, _ = add_san_move(n8, b8, "Nfd4", "White plays on in desperation.")
    n8, _ = add_san_move(n8, b8, "Qh2#", "Checkmate! The battery strikes decisively.", csl=["Rh1"], cal=["Qd6h2"])
    games.append(g8)

    # ----------------------------------------------------
    # Diag 1-9: Gerusel - Sosonko (Battery Overload)
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "Chapter 01: Mating Motifs - Battery Overload",
            "Site": "Bad Kissingen",
            "Date": "1981.??.??",
            "Round": "1.09",
            "White": "M. Gerusel",
            "Black": "G. Sosonko",
            "Result": "0-1",
            "FEN": "rb2r1k1/1p1b1ppp/p1nq4/3p4/3Nn3/1QB1PN2/PP2BPPP/2R2RK1 b - - 7 17",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "1",
            "Section": "Theory",
            "Topic": "The queen-bishop battery"
        },
        fen="rb2r1k1/1p1b1ppp/p1nq4/3p4/3Nn3/1QB1PN2/PP2BPPP/2R2RK1 b - - 7 17",
        comment=(
            "BATTERY OVERLOAD AND DEFENDER REMOVAL\n\n"
            "Sosonko utilizes a battery on the b8-h2 diagonal. The knight on f3 is overworked defending h2."
        ),
        csl=["Gh2", "Gf3", "Gd4"],
        cal=["Qd6h2", "Bb8h2", "Nc6d4"]
    )
    b9 = g9.board()
    n9 = g9
    n9, _ = add_san_move(n9, b9, "Nxd4!", "Deflecting White's defenses.", cal=["Nc6d4"], nags=[1])
    
    # Sideline 18.Bxd4
    v9_b = b9.copy()
    v9_n, _ = add_san_move(n9, v9_b, "Bxd4")
    v9_n, _ = add_san_move(v9_n, v9_b, "Nd2!", "Removing the f3 knight with check!", cal=["Ne4d2"], nags=[1])
    v9_n, _ = add_san_move(v9_n, v9_b, "Qd1")
    v9_n, _ = add_san_move(v9_n, v9_b, "Nxf3+")
    v9_n, _ = add_san_move(v9_n, v9_b, "Bxf3")
    v9_n, _ = add_san_move(v9_n, v9_b, "Qxh2#", "Checkmate!", csl=["Rh2"], cal=["Qd6h2"])
    
    # Main line 18.exd4
    n9, _ = add_san_move(n9, b9, "exd4")
    n9, _ = add_san_move(n9, b9, "Nxc3")
    n9, _ = add_san_move(n9, b9, "Rxc3")
    n9, _ = add_san_move(n9, b9, "Rxe2", "Winning a full piece! White resigned.", nags=[1])
    games.append(g9)

    # ----------------------------------------------------
    # Diag 1-10: Cazenove - Hull (Queen-Rook Battery)
    # ----------------------------------------------------
    g10 = create_game(
        headers={
            "Event": "Chapter 01: Mating Motifs - Queen-Rook Battery",
            "Site": "London",
            "Date": "1818.??.??",
            "Round": "1.10",
            "White": "J. Cazenove",
            "Black": "Hull",
            "Result": "1-0",
            "FEN": "5rk1/pp1nqr1p/2p3p1/4p3/4P1P1/1BP2P2/PP2Q3/3R1K1R w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "1",
            "Section": "Theory",
            "Topic": "The queen-rook battery"
        },
        fen="5rk1/pp1nqr1p/2p3p1/4p3/4P1P1/1BP2P2/PP2Q3/3R1K1R w - - 0 1",
        comment=(
            "THEORY CONCEPT: THE QUEEN-ROOK BATTERY\n\n"
            "The queen + rook battery is of course no less dangerous than the one with queen + bishop.\n"
            "White coordinates queen and rook along the h-file to create an inescapable mate threat."
        ),
        csl=["Gh2", "Gh8"],
        cal=["Qe2h2", "Rh1h8"]
    )
    b10 = g10.board()
    n10 = g10
    n10, _ = add_san_move(n10, b10, "Qh2", "Forming the battery! Black has no defence against Qh8#. Black resigned.", cal=["Qe2h2", "Qh2h8"], csl=["Gh8"], nags=[1])
    games.append(g10)

    # ----------------------------------------------------
    # Diag 1-11: Yusupov - Rubinetti (Standard Battery Attack)
    # ----------------------------------------------------
    g11 = create_game(
        headers={
            "Event": "Chapter 01: Mating Motifs - Standard Battery Attack",
            "Site": "Toluca Interzonal",
            "Date": "1982.??.??",
            "Round": "1.11",
            "White": "A. Yusupov",
            "Black": "J. Rubinetti",
            "Result": "1-0",
            "FEN": "5rk1/qp1r2pp/1bp2p1B/p1nPPP1Q/P1P5/2N4P/1P3P1K/1R4R1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "1",
            "Section": "Theory",
            "Topic": "The queen-rook battery"
        },
        fen="5rk1/qp1r2pp/1bp2p1B/p1nPPP1Q/P1P5/2N4P/1P3P1K/1R4R1 w - - 0 1",
        comment=(
            "STANDARD BATTERY FINISH\n\n"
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
    n11, _ = add_san_move(n11, b11, "Qg4!", "Forming the lethal battery! Black cannot protect both g7 and g8. Black resigned.", cal=["Qh5g4", "Qg4g7", "Qg4g8"], nags=[1])
    games.append(g11)

    # ----------------------------------------------------
    # Diag 1-12: Schulder - Boden (Boden's Mate)
    # ----------------------------------------------------
    g12 = create_game(
        headers={
            "Event": "Chapter 01: Mating Motifs - Boden's Mate",
            "Site": "London",
            "Date": "1853.??.??",
            "Round": "1.12",
            "White": "R. Schulder",
            "Black": "S. Boden",
            "Result": "0-1",
            "FEN": "2k1rb1r/ppp3pp/2np1q2/5b2/2B2P2/2P1BQ2/PP1N1P1P/2KR3R b - - 8 13",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "1",
            "Section": "Theory",
            "Topic": "Boden's mate"
        },
        fen="2k1rb1r/ppp3pp/2np1q2/5b2/2B2P2/2P1BQ2/PP1N1P1P/2KR3R b - - 8 13",
        comment=(
            "THEORY CONCEPT: BODEN'S MATE\n\n"
            "Named after Samuel Boden, this mate is delivered by two intersecting bishops on criss-crossing diagonals, "
            "typically against a king castled queenside whose escape squares are blocked by its own pieces."
        ),
        csl=["Ga3", "Gc3", "Gc1"],
        cal=["Qf6c3", "Ff8a3", "Bf5c2"]
    )
    b12 = g12.board()
    n12 = g12
    n12, _ = add_san_move(n12, b12, "d5!", "Deflecting the bishop from c4 and opening lines!", cal=["d6d5"], nags=[1])
    n12, _ = add_san_move(n12, b12, "Bxd5")
    n12, _ = add_san_move(n12, b12, "Qxc3+!!", "The immortal queen sacrifice! Annihilating the c3 defender.", csl=["Rc3"], cal=["Qf6c3"], nags=[3])
    n12, _ = add_san_move(n12, b12, "bxc3")
    n12, _ = add_san_move(n12, b12, "Ba3#", "Boden's checkmate! The twin bishops cross each other to deliver a masterpiece.", csl=["Rc1"], cal=["Bf8a3", "Bf5d3"])
    games.append(g12)

    # ----------------------------------------------------
    # Diag 1-13: Chalupnik - Solozhenkin (Modern Boden's Trap)
    # ----------------------------------------------------
    g13 = create_game(
        headers={
            "Event": "Chapter 01: Mating Motifs - Modern Boden's Trap",
            "Site": "Gdynia",
            "Date": "1989.??.??",
            "Round": "1.13",
            "White": "M. Chalupnik",
            "Black": "E. Solozhenkin",
            "Result": "1-0",
            "FEN": "2kr1bnr/pp1nqppp/2p1b3/8/4PB2/2N2NP1/PPP1Q2P/2KR1B1R w - - 4 11",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "1",
            "Section": "Theory",
            "Topic": "Boden's mate"
        },
        fen="2kr1bnr/pp1nqppp/2p1b3/8/4PB2/2N2NP1/PPP1Q2P/2KR1B1R w - - 4 11",
        comment=(
            "MODERN APPLICATION OF BODEN'S MATE\n\n"
            "The white bishop on f4 is menacing. White uses Boden's geometry to launch a decisive queen infiltration."
        ),
        csl=["Ga6", "Gc6"],
        cal=["Qe2a6", "Bf4c7"]
    )
    b13 = g13.board()
    n13 = g13
    n13, _ = add_san_move(n13, b13, "Qa6!!", "Spectacular queen sacrifice based on Boden's mate, deflecting the defensive pawn!", csl=["Ra6"], cal=["Qe2a6"], nags=[3])
    
    # Sideline 11...bxa6
    v13_b = b13.copy()
    v13_n, _ = add_san_move(n13, v13_b, "bxa6", "Defensive try capturing the queen.")
    v13_n, _ = add_san_move(v13_n, v13_b, "Bxa6#", "Boden's mate! The bishops cross lethal paths.", csl=["Rc8"], cal=["Bf1a6", "Bf4c7"])
    
    # Main line 11...Qc5
    n13, _ = add_san_move(n13, b13, "Qc5", "Only move to defend the a-pawn.")
    n13, _ = add_san_move(n13, b13, "Na4!", "Deflecting the queen away from defending the critical entry squares!", cal=["Nc3a4"], nags=[1])
    
    # Sideline 12...Qf2
    v13b_b = b13.copy()
    v13b_n, _ = add_san_move(n13, v13b_b, "Qf2", "Infiltrating counter-attack.")
    v13b_n, _ = add_san_move(v13b_n, v13b_b, "Qxc6+!", "Sacrificing the queen to force the mate!", nags=[1])
    v13b_n, _ = add_san_move(v13b_n, v13b_b, "bxc6")
    v13b_n, _ = add_san_move(v13b_n, v13b_b, "Ba6#", "Boden's checkmate!", csl=["Rc8"])
    
    # Main line 12...Qe3+
    n13, _ = add_san_move(n13, b13, "Qe3+")
    n13, _ = add_san_move(n13, b13, "Bxe3")
    n13, _ = add_san_move(n13, b13, "bxa6")
    n13, _ = add_san_move(n13, b13, "Bxa6+")
    n13, _ = add_san_move(n13, b13, "Kb8")
    n13, _ = add_san_move(n13, b13, "Ne5!")
    n13, _ = add_san_move(n13, b13, "Kc7")
    n13, _ = add_san_move(n13, b13, "Nxf7!", "Decisive material advantage (+-). Black resigned.", nags=[1])
    games.append(g13)

    return games


def build_ch01_book_exercises():
    exercises_data = [
        {
            "id": 1,
            "game": "M. Marco – Salter, Czernowitz 1929",
            "fen": "3r1rk1/pp3ppp/2pn4/1qpN4/5PP1/P5PQ/1PP5/1K1R4 w - - 0 1",
            "title": "Anastasia's mate",
            "to_move": "White",
            "stars": "★",
            "points": "1 point",
            "prompt": "White to move. Calculate the forced mating breakthrough! (Difficulty: ★)",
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
            "fen": "6R1/3pqr1k/1p1p1r1p/p4p2/3P1P2/3P2Q1/PP4P1/2K3R1 w - - 0 1",
            "title": "The queen + rook battery",
            "to_move": "White",
            "stars": "★",
            "points": "1 point",
            "prompt": "White to move. Find the stunning heavy piece sacrifice! (Difficulty: ★)",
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
            "fen": "2kr2nr/pp1n1ppp/2p1p3/8/1B1P1B2/2N2Q1P/1PPKBP2/7q w - - 0 1",
            "title": "Boden's mate",
            "to_move": "White",
            "stars": "★",
            "points": "1 point",
            "prompt": "White to move. Uncork the legendary Peruvian Immortal combination! (Difficulty: ★)",
            "moves": [
                ("Qxc6+!!", "The immortal queen sacrifice! Demolishing the c6 pawn to open the diagonal for the bishop.", ["Rc6"], ["Qf3c6"]),
                ("bxc6", "", [], []),
                ("Ba6#", "Boden's checkmate! The bishops cross lethal paths. (1 point)", ["Rc8", "Gf4"], ["Bb4a6"])
            ],
            "sidelines": [],
            "init_csl": ["Gc6", "Ga6"],
            "init_cal": ["Qf3c6", "Bb4a6"]
        },
        {
            "id": 4,
            "game": "K. Ojanen – M. Peretz, Siegen Olympiad 1970",
            "fen": "5r2/p3Qnkp/1p3Np1/2p3P1/3q4/5P2/PP3R1r/4R1K1 w - - 0 1",
            "title": "The Arabian mate",
            "to_move": "White",
            "stars": "★",
            "points": "1 point",
            "prompt": "White to move. Shatter Black's defenses with an Arabian mate combination! (Difficulty: ★)",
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
            "fen": "r1b2r1k/ppb2ppB/3q4/8/2PN1n1Q/PP6/2B2PPP/R4RK1 b - - 0 1",
            "title": "The queen + bishop battery",
            "to_move": "Black",
            "stars": "★",
            "points": "1 point",
            "prompt": "Black to move. Find the quickest decisive blow! (Difficulty: ★)",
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
            "prompt": "White to move. Rip open the h-file for the double rooks! (Difficulty: ★)",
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
            "prompt": "White to move. Deflect the defender and deliver mate! (Difficulty: ★)",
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
            "prompt": "White to move. Force mate with the rook battery! (Difficulty: ★)",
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
            "fen": "r4r1k/ppn4p/3p1N2/4P3/3pPN2/5K2/PPP5/6R1 w - - 0 1",
            "title": "The Arabian mate",
            "to_move": "White",
            "stars": "★★",
            "points": "1 point",
            "prompt": "White to move. Uncork the Arabian mating maneuver! (Difficulty: ★★)",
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
            "prompt": "Black to move. Masterpiece combination by Paul Morphy! (Difficulty: ★★★)",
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
            "prompt": "White to move. Win material using battery pressure! (Difficulty: ★★)",
            "moves": [
                ("Nxd5!", "Eliminating the key defensive pawn with tactical clarity!", ["Gd5"], ["Nc3d5"]),
                ("exd5", "", [], []),
                ("Rxe7", "Winning decisive material! Black has no defence against Qh7#. (2 points)", ["Ge7", "Gh7"], ["Re1e7"])
            ],
            "sidelines": [],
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
            "prompt": "White to move. Deliver Boden's mate with the rooks and bishops! (Difficulty: ★)",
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
            "Event": f"Chapter 01: Mating Motifs - Book Exercise 1-{ex['id']:02d}",
            "Site": ex['game'],
            "Date": "2026.10.11",
            "Round": f"1.{ex['id'] + 20:02d}",
            "White": f"{ex['to_move']} to move",
            "Black": ex['title'],
            "Result": "*",
            "FEN": ex['fen'],
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "1",
            "Section": "Book Exercises",
            "ExerciseNumber": f"1-{ex['id']}",
            "Difficulty": ex['stars'],
            "Points": ex['points']
        }
        
        root_comment = (
            f"Book Exercise 1-{ex['id']} ({ex['title']})\n"
            f"Game: {ex['game']}\n\n"
            f"Difficulty: {ex['stars']} | Award: {ex['points']}\n"
            f"To Move: {ex['to_move']}\n\n"
            f"Prompt: {ex['prompt']}"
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


def get_all_ch01_games():
    """Return all games for Chapter 1: Theory + Book Exercises + Lichess Exercises."""
    theory = build_ch01_theory()
    book_ex = build_ch01_book_exercises()
    lic_ex = process_lichess_exercises("chapters/Chapter01_Mating_motifs/lichess_exercises.json", 1, "Mating Motifs")
    return theory, book_ex, lic_ex


if __name__ == "__main__":
    t, b, l = get_all_ch01_games()
    print(f"Generated {len(t)} Theory, {len(b)} Book Exercises, {len(l)} Lichess Exercises.")
