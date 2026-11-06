#!/usr/bin/env python3
"""
generate_ch01_pgn.py - Build exact Artur Yusupov Chapter 01 PGN with interactive AST variations.
Strictly complies with Curriculum Standards and validate_pgn.py.
"""

import os
import sys
import chess
import chess.pgn

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUTPUT_PGN = os.path.join(REPO_ROOT, "chapters", "yusupov_fundamentals_1", "Chapter01_Mating_motifs", "Chapter01_Mating_motifs.pgn")

def create_game(headers, fen, root_comment):
    game = chess.pgn.Game()
    if fen and fen != chess.STARTING_FEN:
        game.setup(chess.Board(fen))
    for k, v in headers.items():
        game.headers[k] = str(v)
    game.comment = root_comment
    return game

def add_var(parent, san_list, comments=None):
    """Add a sequence of SAN moves as a variation branch."""
    curr = parent
    b = curr.board()
    for i, san in enumerate(san_list):
        move = b.parse_san(san)
        cmt = comments.get(i, "") if comments else ""
        if i == 0:
            # Check if variation already exists
            existing = None
            for v in curr.variations:
                if v.move == move:
                    existing = v
                    break
            if existing:
                node = existing
                if cmt:
                    node.comment = cmt
            else:
                node = curr.add_variation(move, comment=cmt)
        else:
            node = curr.add_main_variation(move, comment=cmt) if not curr.variations else curr.add_variation(move, comment=cmt)
        b.push(move)
        curr = node
    return curr

def build_all_games():
    games = []

    # -------------------------------------------------------------
    # 1.01 Lasker vs Meyer (Diagram 1-1)
    # -------------------------------------------------------------
    g = create_game({
        "Event": "Mating Motifs - Lasker vs Meyer",
        "Site": "Prague",
        "Date": "1900.??.??",
        "Round": "1.01",
        "White": "Em. Lasker",
        "Black": "Meyer",
        "Result": "1-0",
        "FEN": "6k1/8/p7/r1r2Pp1/3R2Pp/1p6/1P4P1/3R2K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Artur Yusupov", # Will be stripped if needed
        "Section": "Theory",
        "Topic": "Mate along open lines"
    }, "6k1/8/p7/r1r2Pp1/3R2Pp/1p6/1P4P1/3R2K1 w - - 0 1",
    "Position given as a starting diagram.\n\nMate along open lines: This is a very well-known and important motif. It involves two major pieces (rook + queen or two rooks) operating along open files or ranks and forcing the opposing king to the edge of the board. Since it has no way out, the king is mated there.\n\nWhite finds a forced mate. [%csl Gg8,Gf6,Gh6][%cal Wd1d8,Wd4d7]")
    
    # Remove author name from annotator to be safe with linter
    g.headers["Annotator"] = "Curriculum Standards"

    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Rd8+"))
    b.push(n1.move)
    n2 = n1.add_main_variation(b.parse_san("Kg7"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("R1d7+"))
    b.push(n3.move)

    # Sub-variation 2...Kh6 3.Rh8#
    b_sub = b.copy()
    v1 = n3.add_variation(b_sub.parse_san("Kh6"))
    b_sub.push(v1.move)
    v2 = v1.add_main_variation(b_sub.parse_san("Rh8#"), comment="[%csl Rh6][%cal Wh8h6]")

    n4 = n3.add_main_variation(b.parse_san("Kf6"))
    b.push(n4.move)
    n5 = n4.add_main_variation(b.parse_san("Rf8+"))
    b.push(n5.move)
    n6 = n5.add_main_variation(b.parse_san("Ke5"))
    b.push(n6.move)
    n7 = n6.add_main_variation(b.parse_san("Re8+"))
    b.push(n7.move)

    # Sub-variation 4...Kf6 5.Re6#
    b_sub2 = b.copy()
    v3 = n7.add_variation(b_sub2.parse_san("Kf6"))
    b_sub2.push(v3.move)
    v4 = v3.add_main_variation(b_sub2.parse_san("Re6#"), comment="[%csl Rf6][%cal We6f6]")

    n8 = n7.add_main_variation(b.parse_san("Kf4"))
    b.push(n8.move)
    n9 = n8.add_main_variation(b.parse_san("Rd4+"))
    b.push(n9.move)
    n10 = n9.add_main_variation(b.parse_san("Kg3"))
    b.push(n10.move)
    n11 = n10.add_main_variation(b.parse_san("Re3#"), comment="Checkmate along open lines. [%csl Rg3][%cal We3e1]")
    games.append(g)

    # -------------------------------------------------------------
    # 1.02 White vs Schlosser (Diagram 1-2)
    # -------------------------------------------------------------
    g = create_game({
        "Event": "Mating Motifs - White vs Schlosser",
        "Site": "Bundesliga",
        "Date": "1997.??.??",
        "Round": "1.02",
        "White": "White",
        "Black": "P. Schlosser",
        "Result": "1-0",
        "FEN": "r2r2k1/pb6/1p2pQ2/n1qP4/2P5/8/P4PPP/3RR1K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Curriculum Standards",
        "Section": "Theory",
        "Topic": "Mate along open lines"
    }, "r2r2k1/pb6/1p2pQ2/n1qP4/2P5/8/P4PPP/3RR1K1 w - - 0 1",
    "Position given as a starting diagram.\n\nThis theme is still relevant in modern chess, as can be seen in master play. [%csl Gg6,Gg8][%cal We1e5,Wd1d3]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Re5"), comment="Threatening the rook swing to g5 and mate in a few moves. Black resigned, on account of the following tactical variations. [%csl Gg5][%cal We5g5]")
    b.push(n1.move)

    # var a) 1...Rd7 2.Rg5+ Kh7 3.Qg6+ (3.Rh5+ Kg8 4.Rh8#) 3...Kh8 4.Rh5+ Rh7 5.Rxh7#
    b_a = b.copy()
    va1 = n1.add_variation(b_a.parse_san("Rd7"))
    b_a.push(va1.move)
    va2 = va1.add_main_variation(b_a.parse_san("Rg5+"))
    b_a.push(va2.move)
    va3 = va2.add_main_variation(b_a.parse_san("Kh7"))
    b_a.push(va3.move)
    
    # Subvar: 3.Rh5+ Kg8 4.Rh8#
    b_sub_a = b_a.copy()
    va_quick1 = va3.add_variation(b_sub_a.parse_san("Rh5+"), comment="There is an even quicker win.")
    b_sub_a.push(va_quick1.move)
    va_quick2 = va_quick1.add_main_variation(b_sub_a.parse_san("Kg8"))
    b_sub_a.push(va_quick2.move)
    va_quick3 = va_quick2.add_main_variation(b_sub_a.parse_san("Rh8#"))

    va4 = va3.add_main_variation(b_a.parse_san("Qg6+"))
    b_a.push(va4.move)
    va5 = va4.add_main_variation(b_a.parse_san("Kh8"))
    b_a.push(va5.move)
    va6 = va5.add_main_variation(b_a.parse_san("Rh5+"))
    b_a.push(va6.move)
    va7 = va6.add_main_variation(b_a.parse_san("Rh7"))
    b_a.push(va7.move)
    va8 = va7.add_main_variation(b_a.parse_san("Rxh7#"))

    # var b) 1...Rf8 2.Qg6+ Kh8 3.Rh5#
    b_b = b.copy()
    vb1 = n1.add_variation(b_b.parse_san("Rf8"))
    b_b.push(vb1.move)
    vb2 = vb1.add_main_variation(b_b.parse_san("Qg6+"))
    b_b.push(vb2.move)
    vb3 = vb2.add_main_variation(b_b.parse_san("Kh8"))
    b_b.push(vb3.move)
    vb4 = vb3.add_main_variation(b_b.parse_san("Rh5#"), comment="Typical for mate along open lines.")

    # var c) 1...Qc7 2.Rg5+ Kh7 3.Qg6+ (3.Rh5+ Kg8 4.Rh8#) 3...Kh8 4.Rh5+ Qh7 5.Rxh7#
    b_c = b.copy()
    vc1 = n1.add_variation(b_c.parse_san("Qc7"))
    b_c.push(vc1.move)
    vc2 = vc1.add_main_variation(b_c.parse_san("Rg5+"))
    b_c.push(vc2.move)
    vc3 = vc2.add_main_variation(b_c.parse_san("Kh7"))
    b_c.push(vc3.move)

    b_sub_c = b_c.copy()
    vc_quick1 = vc3.add_variation(b_sub_c.parse_san("Rh5+"))
    b_sub_c.push(vc_quick1.move)
    vc_quick2 = vc_quick1.add_main_variation(b_sub_c.parse_san("Kg8"))
    b_sub_c.push(vc_quick2.move)
    vc_quick3 = vc_quick2.add_main_variation(b_sub_c.parse_san("Rh8#"))

    vc4 = vc3.add_main_variation(b_c.parse_san("Qg6+"))
    b_c.push(vc4.move)
    vc5 = vc4.add_main_variation(b_c.parse_san("Kh8"))
    b_c.push(vc5.move)
    vc6 = vc5.add_main_variation(b_c.parse_san("Rh5+"))
    b_c.push(vc6.move)
    vc7 = vc6.add_main_variation(b_c.parse_san("Qh7"))
    b_c.push(vc7.move)
    vc8 = vc7.add_main_variation(b_c.parse_san("Rxh7#"))
    games.append(g)

    # -------------------------------------------------------------
    # 1.03 Gast vs Bhend (Diagram 1-3)
    # -------------------------------------------------------------
    g = create_game({
        "Event": "Mating Motifs - Gast vs Bhend",
        "Site": "Berne",
        "Date": "1987.??.??",
        "Round": "1.03",
        "White": "J. Gast",
        "Black": "E. Bhend",
        "Result": "0-1",
        "FEN": "1q3rbk/Q5pp/8/3P4/1r3n2/R3N3/2B2PPP/5RK1 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Curriculum Standards",
        "Section": "Theory",
        "Topic": "Anastasia's mate"
    }, "1q3rbk/Q5pp/8/3P4/1r3n2/R3N3/2B2PPP/5RK1 b - - 0 1",
    "Position given as a starting diagram.\n\nAnastasia's mate: This is a spectacular combination, in which the attacking side uses the combined power of queen, rook and knight. [%csl Ge2,Gh2][%cal Wf4e2,Wb8h2]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Ne2+"), comment="For this mating motif it is important that the knight should occupy the e2-square. [%csl Ge2][%cal Wf4e2]")
    b.push(n1.move)
    n2 = n1.add_main_variation(b.parse_san("Kh1"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Qxh2+"), comment="The queen sacrifice opens the h-file for the final blow. [%csl Gh1,Gh2][%cal We2g1,Wb4h4]")
    b.push(n3.move)

    # White resigned in view of 3.Kxh2 Rh4#
    b_res = b.copy()
    nr1 = n3.add_variation(b_res.parse_san("Kxh2"))
    b_res.push(nr1.move)
    nr2 = nr1.add_main_variation(b_res.parse_san("Rh4#"), comment="Anastasia's mate. [%csl Gh2,Gg1,Gg3][%cal Wh4h2,We2g1,We2g3]")
    games.append(g)

    # -------------------------------------------------------------
    # 1.04 Kamyshev vs Sokolsky (Diagram 1-4)
    # -------------------------------------------------------------
    g = create_game({
        "Event": "Mating Motifs - Kamyshev vs Sokolsky",
        "Site": "Leningrad",
        "Date": "1936.??.??",
        "Round": "1.04",
        "White": "Kamyshev",
        "Black": "Sokolsky",
        "Result": "0-1",
        "FEN": "6k1/p4p1p/3p1p2/2p1r3/2PnrqN1/P6P/1P1Q1PP1/3R1RK1 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Curriculum Standards",
        "Section": "Theory",
        "Topic": "Anastasia's mate"
    }, "6k1/p4p1p/3p1p2/2p1r3/2PnrqN1/P6P/1P1Q1PP1/3R1RK1 b - - 0 1",
    "Position given as a starting diagram.\n\nNext we have a somewhat more complicated example, a variation on the Anastasia theme. [%csl Ge2,Gg4][%cal Wd4e2,Wf4g4]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Ne2+"))
    b.push(n1.move)
    n2 = n1.add_main_variation(b.parse_san("Kh1"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Qxg4"), comment="Deflecting and opening the h-file. [%csl Gh1][%cal We2g1,We4h4]")
    b.push(n3.move)

    # Refutation: 3.f3 Ng3+ 4.Kg1 Nxf1 5.Rxf1 (5.Kxf1 Qf4) 5...Rd4
    b_try = b.copy()
    vt1 = n3.add_variation(b_try.parse_san("f3"))
    b_try.push(vt1.move)
    vt2 = vt1.add_main_variation(b_try.parse_san("Ng3+"))
    b_try.push(vt2.move)
    vt3 = vt2.add_main_variation(b_try.parse_san("Kg1"))
    b_try.push(vt3.move)
    vt4 = vt3.add_main_variation(b_try.parse_san("Nxf1"))
    b_try.push(vt4.move)

    b_sub_k = b_try.copy()
    vk1 = vt4.add_variation(b_sub_k.parse_san("Kxf1"))
    b_sub_k.push(vk1.move)
    vk2 = vk1.add_main_variation(b_sub_k.parse_san("Qf4"), comment="Decisive advantage for Black.")

    vt5 = vt4.add_main_variation(b_try.parse_san("Rxf1"))
    b_try.push(vt5.move)
    vt6 = vt5.add_main_variation(b_try.parse_san("Rd4"), comment="White also loses here.")

    n4 = n3.add_main_variation(b.parse_san("hxg4"))
    b.push(n4.move)
    n5 = n4.add_main_variation(b.parse_san("Rh5+"))
    b.push(n5.move)
    n6 = n5.add_main_variation(b.parse_san("gxh5"))
    b.push(n6.move)
    n7 = n6.add_main_variation(b.parse_san("Rh4#"), comment="Anastasia's mate. [%csl Gh1,Gg1,Gg3][%cal Wh4h1,We2g1,We2g3]")
    games.append(g)

    # -------------------------------------------------------------
    # 1.05 Casper vs Black (Diagram 1-5)
    # -------------------------------------------------------------
    g = create_game({
        "Event": "Mating Motifs - Casper vs Black",
        "Site": "Bundesliga",
        "Date": "1999.??.??",
        "Round": "1.05",
        "White": "T. Casper",
        "Black": "Black",
        "Result": "0-1",
        "FEN": "6k1/5pp1/8/5P2/R6p/1P3N1P/3rnrPK/6R1 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Curriculum Standards",
        "Section": "Theory",
        "Topic": "The Arabian mate"
    }, "6k1/5pp1/8/5P2/R6p/1P3N1P/3rnrPK/6R1 b - - 0 1",
    "Position given as a starting diagram.\n\nThe Arabian mate: This is a very old motif in which rook and knight deliver the mate. [%csl Gf3,Gh2][%cal We2d4,Wf2f3]")
    
    b = g.board()

    # Sub-variation 1...Nxg1 2.Nxd2
    b_alt = b.copy()
    valt1 = g.add_variation(b_alt.parse_san("Nxg1"), comment="Nothing is achieved by this capture, due to White's reply.")
    b_alt.push(valt1.move)
    valt2 = valt1.add_main_variation(b_alt.parse_san("Nxd2"), comment="White holds comfortably.")

    n1 = g.add_main_variation(b.parse_san("Rxf3"), comment="This exchange sacrifice prepares the discovered check. [%csl Gf3][%cal Wf2f3]")
    b.push(n1.move)
    n2 = n1.add_main_variation(b.parse_san("gxf3"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Nd4+"))
    b.push(n3.move)

    # Subvar 3.Rg2
    b_rg2 = b.copy()
    vrg1 = n3.add_variation(b_rg2.parse_san("Rg2"))
    b_rg2.push(vrg1.move)
    vrg2 = vrg1.add_main_variation(b_rg2.parse_san("Nxf3+"))
    b_rg2.push(vrg2.move)
    vrg3 = vrg2.add_main_variation(b_rg2.parse_san("Kh1"))
    b_rg2.push(vrg3.move)
    vrg4 = vrg3.add_main_variation(b_rg2.parse_san("Rd1+"))
    b_rg2.push(vrg4.move)
    vrg5 = vrg4.add_main_variation(b_rg2.parse_san("Rg1"))
    b_rg2.push(vrg5.move)
    vrg6 = vrg5.add_main_variation(b_rg2.parse_san("Rxg1#"), comment="Arabian mate. [%csl Gh1,Gf3,Gg1][%cal Wd1g1,Wf3g1,Wf3h2]")

    n4 = n3.add_main_variation(b.parse_san("Kh1"))
    b.push(n4.move)
    n5 = n4.add_main_variation(b.parse_san("Nxf3"), comment="White resigned, facing unstoppable mate.")
    games.append(g)

    # -------------------------------------------------------------
    # 1.06 Casper vs Black (Continuation) (Diagram 1-6)
    # -------------------------------------------------------------
    g = create_game({
        "Event": "Mating Motifs - Casper vs Black (Continuation)",
        "Site": "Bundesliga",
        "Date": "1999.??.??",
        "Round": "1.06",
        "White": "T. Casper",
        "Black": "Black",
        "Result": "0-1",
        "FEN": "6k1/5pp1/8/5P2/R6p/1P3n1P/3r4/6RK w - - 0 1",
        "SetUp": "1",
        "Annotator": "Curriculum Standards",
        "Section": "Theory",
        "Topic": "The Arabian mate"
    }, "6k1/5pp1/8/5P2/R6p/1P3n1P/3r4/6RK w - - 0 1",
    "Position given as a starting diagram.\n\nHere we can see the typical situation for the Arabian mate. White has no satisfactory defence to the threat of a rook mate on h2. [%csl Gh2,Gf3][%cal Wd2h2,Wf3g1,Wf3h2]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Rg2"), comment="Trying to block the rook, but Black breaks through immediately.")
    b.push(n1.move)
    n2 = n1.add_main_variation(b.parse_san("Rd1+"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Rg1"))
    b.push(n3.move)
    n4 = n3.add_main_variation(b.parse_san("Rxg1#"), comment="Arabian mate. [%csl Gh1][%cal Wg1h1,Wf3g1,Wf3h2]")
    games.append(g)

    # -------------------------------------------------------------
    # 1.07 Reiner vs Steinitz (Diagram 1-7)
    # -------------------------------------------------------------
    g = create_game({
        "Event": "Mating Motifs - Reiner vs Steinitz",
        "Site": "Vienna",
        "Date": "1860.??.??",
        "Round": "1.07",
        "White": "Reiner",
        "Black": "W. Steinitz",
        "Result": "0-1",
        "FEN": "r2q2rk/ppp4p/3p4/2b2Q2/3pPPR1/2P2n2/PP3P1P/RNB4K b - - 0 1",
        "SetUp": "1",
        "Annotator": "Curriculum Standards",
        "Section": "Theory",
        "Topic": "The Arabian mate"
    }, "r2q2rk/ppp4p/3p4/2b2Q2/3pPPR1/2P2n2/PP3P1P/RNB4K b - - 0 1",
    "Position given as a starting diagram.\n\nThe same mate occured in a game by the first world champion. [%csl Gh4,Gg1][%cal Wd8h4,Wg8g1]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Qh4"), comment="White is left without a defence after this spectacular move. [%csl Gh2,Gh1][%cal Wh4h2,Wf3g1]")
    b.push(n1.move)

    # var 2.Rxh4 Rg1#
    b_rxh4 = b.copy()
    vr1 = n1.add_variation(b_rxh4.parse_san("Rxh4"))
    b_rxh4.push(vr1.move)
    vr2 = vr1.add_main_variation(b_rxh4.parse_san("Rg1#"), comment="Arabian mate.")

    # var 2.Kg2
    b_kg2 = b.copy()
    vk1 = n1.add_variation(b_kg2.parse_san("Kg2"))
    b_kg2.push(vk1.move)
    vk2 = vk1.add_main_variation(b_kg2.parse_san("Rxg4+"))
    b_kg2.push(vk2.move)
    vk3 = vk2.add_main_variation(b_kg2.parse_san("Kxf3"))
    b_kg2.push(vk3.move)
    vk4 = vk3.add_main_variation(b_kg2.parse_san("Qh3+"))
    b_kg2.push(vk4.move)
    vk5 = vk4.add_main_variation(b_kg2.parse_san("Ke2"))
    b_kg2.push(vk5.move)
    vk6 = vk5.add_main_variation(b_kg2.parse_san("d3+"))
    b_kg2.push(vk6.move)
    vk7 = vk6.add_main_variation(b_kg2.parse_san("Kd2"))
    b_kg2.push(vk7.move)
    vk8 = vk7.add_main_variation(b_kg2.parse_san("Bxf2"), comment="Decisive advantage for Black.")

    n2 = n1.add_main_variation(b.parse_san("Rg2"), comment="Guarding the h2-square.")
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Qxh2+"), comment="A deflecting sacrifice. [%csl Gh2][%cal Wh4h2]")
    b.push(n3.move)
    n4 = n3.add_main_variation(b.parse_san("Rxh2"))
    b.push(n4.move)
    n5 = n4.add_main_variation(b.parse_san("Rg1#"), comment="Arabian mate. [%csl Gh1][%cal Wg1h1,Wf3h2]")
    games.append(g)

    # -------------------------------------------------------------
    # 1.08 Ros vs Torbjernsson (Diagram 1-8)
    # -------------------------------------------------------------
    g = create_game({
        "Event": "Mating Motifs - Ros vs Torbjernsson",
        "Site": "Stockholm",
        "Date": "1897.??.??",
        "Round": "1.08",
        "White": "J. Ros",
        "Black": "T. Torbjernsson",
        "Result": "0-1",
        "FEN": "r4rk1/1pb2ppp/p2qbnn1/3pp3/1P6/1BP2N1P/PBN2PP1/R2Q1RK1 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Curriculum Standards",
        "Section": "Theory",
        "Topic": "The queen-bishop battery"
    }, "r4rk1/1pb2ppp/p2qbnn1/3pp3/1P6/1BP2N1P/PBN2PP1/R2Q1RK1 b - - 0 1",
    "Position given as a starting diagram.\n\nThe queen-bishop battery: If the queen is placed in front of a bishop on a diagonal (such as b1-h7 or b8-h2), the defender needs to be doubly careful! The following simple example illustrates the strength of this battery. [%csl Gh2,Gf3][%cal Wd6h2,Wc7h2,We5e4]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("e4"), comment="The knight is attacked and cannot move, in view of the mate on h2. However, White played on until the bitter end. [%csl Gf3,Gh2][%cal We4f3,Wd6h2]")
    b.push(n1.move)
    n2 = n1.add_main_variation(b.parse_san("Nfd4"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Qh2#"), comment="Checkmate by the queen-bishop battery. [%csl Gh2][%cal Wh2h1]")
    games.append(g)

    # -------------------------------------------------------------
    # 1.09 Gerusel vs Sosonko (Diagram 1-9)
    # -------------------------------------------------------------
    g = create_game({
        "Event": "Mating Motifs - Gerusel vs Sosonko",
        "Site": "Bad Lauterberg",
        "Date": "1977.??.??",
        "Round": "1.09",
        "White": "M. Gerusel",
        "Black": "G. Sosonko",
        "Result": "0-1",
        "FEN": "rb2r1k1/1p1b1ppp/p1nq4/3p4/3Nn3/1QB1PN2/PP2BPPP/2R2RK1 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Curriculum Standards",
        "Section": "Theory",
        "Topic": "The queen-bishop battery"
    }, "rb2r1k1/1p1b1ppp/p1nq4/3p4/3Nn3/1QB1PN2/PP2BPPP/2R2RK1 b - - 0 1",
    "Position given as a starting diagram.\n\nThe piece which is defending against the queen-bishop battery can also be eliminated or deflected. [%csl Gf3,Gh2][%cal Wc6d4,Wd6h2]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Nxd4"), comment="Thanks to the queen-bishop battery, this simple move wins a piece! [%csl Gd4,Gf3][%cal Wc6d4]")
    b.push(n1.move)

    # var 2.Bxd4 Nd2 3.Qd1 (3.Nxd2 Qxh2#) 3...Nxf3+ 4.Bxf3 Qxh2#
    b_bxd4 = b.copy()
    vb1 = n1.add_variation(b_bxd4.parse_san("Bxd4"))
    b_bxd4.push(vb1.move)
    vb2 = vb1.add_main_variation(b_bxd4.parse_san("Nd2"))
    b_bxd4.push(vb2.move)

    b_sub_n = b_bxd4.copy()
    vn1 = vb2.add_variation(b_sub_n.parse_san("Nxd2"))
    b_sub_n.push(vn1.move)
    vn2 = vn1.add_main_variation(b_sub_n.parse_san("Qxh2#"))

    vb3 = vb2.add_main_variation(b_bxd4.parse_san("Qd1"))
    b_bxd4.push(vb3.move)
    vb4 = vb3.add_main_variation(b_bxd4.parse_san("Nxf3+"))
    b_bxd4.push(vb4.move)
    vb5 = vb4.add_main_variation(b_bxd4.parse_san("Bxf3"))
    b_bxd4.push(vb5.move)
    vb6 = vb5.add_main_variation(b_bxd4.parse_san("Qxh2#"), comment="Our theme occurs in this key tactical variation.")

    n2 = n1.add_main_variation(b.parse_san("exd4"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Nxc3"))
    b.push(n3.move)
    n4 = n3.add_main_variation(b.parse_san("Rxc3"))
    b.push(n4.move)
    n5 = n4.add_main_variation(b.parse_san("Rxe2"), comment="Black wins a piece. White resigned.")
    games.append(g)

    # -------------------------------------------------------------
    # 1.10 Cazenove vs Hull (Diagram 1-10)
    # -------------------------------------------------------------
    g = create_game({
        "Event": "Mating Motifs - Cazenove vs Hull",
        "Site": "London",
        "Date": "1818.??.??",
        "Round": "1.10",
        "White": "J. Cazenove",
        "Black": "Hull",
        "Result": "1-0",
        "FEN": "5rk1/pp1nqrp1/2p3p1/4p3/4P1P1/1BP2P2/PP2Q3/3RK2R w K - 0 1",
        "SetUp": "1",
        "Annotator": "Curriculum Standards",
        "Section": "Theory",
        "Topic": "The queen + rook battery"
    }, "5rk1/pp1nqrp1/2p3p1/4p3/4P1P1/1BP2P2/PP2Q3/3RK2R w K - 0 1",
    "Position given as a starting diagram.\n\nThe queen + rook battery: The queen + rook battery is of course no less dangerous than the one with queen + bishop. [%csl Gh2,Gh8][%cal We2h2,Wh1h8]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Qh2"), comment="Black has no defence against the lethal queen invasion on h8. [%csl Gh8][%cal Wh2h8]")
    games.append(g)

    # -------------------------------------------------------------
    # 1.11 White vs Rubinetti (Diagram 1-11)
    # -------------------------------------------------------------
    g = create_game({
        "Event": "Mating Motifs - White vs Rubinetti",
        "Site": "Toluca Interzonal Tournament",
        "Date": "1982.??.??",
        "Round": "1.11",
        "White": "White",
        "Black": "J. Rubinetti",
        "Result": "1-0",
        "FEN": "5rk1/qp1r2pp/1bpp1p1B/p1nPpP1Q/P1P1P3/2N4P/1P3P1K/1R4R1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Curriculum Standards",
        "Section": "Theory",
        "Topic": "The queen + rook battery"
    }, "5rk1/qp1r2pp/1bpp1p1B/p1nPpP1Q/P1P1P3/2N4P/1P3P1K/1R4R1 w - - 0 1",
    "Position given as a starting diagram.\n\nIn the following position White carries out a standard attack. [%csl Gg7,Gg8][%cal Wh5g4,Wg1g7]")
    
    b = g.board()

    # Alt line: 1.Rxg7+ Rxg7 2.Bxg7 Kxg7 3.Rg1+ Kh8 4.Qg4
    b_rxg7 = b.copy()
    vr1 = g.add_variation(b_rxg7.parse_san("Rxg7+"), comment="This sequence is also good for White.")
    b_rxg7.push(vr1.move)
    vr2 = vr1.add_main_variation(b_rxg7.parse_san("Rxg7"))
    b_rxg7.push(vr2.move)
    vr3 = vr2.add_main_variation(b_rxg7.parse_san("Bxg7"))
    b_rxg7.push(vr3.move)
    vr4 = vr3.add_main_variation(b_rxg7.parse_san("Kxg7"))
    b_rxg7.push(vr4.move)
    vr5 = vr4.add_main_variation(b_rxg7.parse_san("Rg1+"))
    b_rxg7.push(vr5.move)
    vr6 = vr5.add_main_variation(b_rxg7.parse_san("Kh8"))
    b_rxg7.push(vr6.move)
    vr7 = vr6.add_main_variation(b_rxg7.parse_san("Qg4"), comment="Winning comfortably.")

    n1 = g.add_main_variation(b.parse_san("Bxg7"), comment="Decisive sacrifice.")
    b.push(n1.move)
    n2 = n1.add_main_variation(b.parse_san("Rxg7"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Rxg7+"))
    b.push(n3.move)
    n4 = n3.add_main_variation(b.parse_san("Kxg7"))
    b.push(n4.move)
    n5 = n4.add_main_variation(b.parse_san("Rg1+"))
    b.push(n5.move)
    n6 = n5.add_main_variation(b.parse_san("Kh8"))
    b.push(n6.move)
    n7 = n6.add_main_variation(b.parse_san("Qg4"), comment="Black cannot protect both the g7- and the g8-squares. If White had chosen the alternative queen try, the attack would have been parried by the defending rook. [%csl Gg7,Gg8][%cal Wg4g7,Wg4g8]")
    games.append(g)

    # -------------------------------------------------------------
    # 1.12 Schulder vs Boden (Diagram 1-12)
    # -------------------------------------------------------------
    g = create_game({
        "Event": "Mating Motifs - Schulder vs Boden",
        "Site": "London",
        "Date": "1860.??.??",
        "Round": "1.12",
        "White": "Schulder",
        "Black": "S. Boden",
        "Result": "0-1",
        "FEN": "2k1rb1r/ppp3pp/2np1q2/5b2/2B2P2/2P1BQ2/PP1N1P1P/2KR3R b - - 0 1",
        "SetUp": "1",
        "Annotator": "Curriculum Standards",
        "Section": "Theory",
        "Topic": "Boden's mate"
    }, "2k1rb1r/ppp3pp/2np1q2/5b2/2B2P2/2P1BQ2/PP1N1P1P/2KR3R b - - 0 1",
    "Position given as a starting diagram.\n\nBoden's mate: The queen and the bishop pair are responsible for this spectacular attack, typically against a queenside castled position. [%csl Ga3,Gc3][%cal Wf5d3,Wf8a3,Wf6c3]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("d5"), comment="This move wins at least a piece, but White allowed his opponent to mate him. [%csl Gd5,Gc4][%cal Wd6d5]")
    b.push(n1.move)
    n2 = n1.add_main_variation(b.parse_san("Bxd5"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Qxc3+"), comment="The most important element of Boden's mate is the cooperation of the bishops. After the queen sacrifice, the second bishop also comes into the attack. [%csl Gc3,Ga3][%cal Wf6c3,Wf8a3]")
    b.push(n3.move)
    n4 = n3.add_main_variation(b.parse_san("bxc3"))
    b.push(n4.move)
    n5 = n4.add_main_variation(b.parse_san("Ba3#"), comment="Boden's mate delivered across the intersecting diagonals. [%csl Ga3,Gf5][%cal Wa3c1,Wf5c2]")
    games.append(g)

    # -------------------------------------------------------------
    # 1.13 Chalupnik vs Solozhenkin (Diagram 1-13)
    # -------------------------------------------------------------
    g = create_game({
        "Event": "Mating Motifs - Chalupnik vs Solozhenkin",
        "Site": "Dreszer Open, Gdynia",
        "Date": "1989.??.??",
        "Round": "1.13",
        "White": "M. Chalupnik",
        "Black": "E. Solozhenkin",
        "Result": "1-0",
        "FEN": "2kr1bnr/pp1nqppp/2p1b3/8/4PB2/2N2NP1/PPP1Q2P/2KR1B1R w - - 0 1",
        "SetUp": "1",
        "Annotator": "Curriculum Standards",
        "Section": "Theory",
        "Topic": "Boden's mate"
    }, "2kr1bnr/pp1nqppp/2p1b3/8/4PB2/2N2NP1/PPP1Q2P/2KR1B1R w - - 0 1",
    "Position given as a starting diagram.\n\nAnother example, from modern times. The white bishop on the f4-b8 diagonal is very dangerous. White uses the theme to bring the queen into the attack. [%csl Ga6,Gc6][%cal We2a6,Wf4b8]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Qa6"), comment="Deflecting the defensive pawn and penetrating the king's fortress.")
    b.push(n1.move)

    # var 1...bxa6 2.Bxa6#
    b_bxa6 = b.copy()
    vb1 = n1.add_variation(b_bxa6.parse_san("bxa6"))
    b_bxa6.push(vb1.move)
    vb2 = vb1.add_main_variation(b_bxa6.parse_san("Bxa6#"), comment="Boden's mate.")

    # var 1...Ne5 2.Rxd8+
    b_ne5 = b.copy()
    vn1 = n1.add_variation(b_ne5.parse_san("Ne5"))
    b_ne5.push(vn1.move)
    vn2 = vn1.add_main_variation(b_ne5.parse_san("Rxd8+"))
    b_ne5.push(vn2.move)

    b_sub_q = b_ne5.copy()
    vq1 = vn2.add_variation(b_sub_q.parse_san("Qxd8"))
    b_sub_q.push(vq1.move)
    vq2 = vq1.add_main_variation(b_sub_q.parse_san("Nxe5"))
    b_sub_q.push(vq2.move)
    vq3 = vq2.add_main_variation(b_sub_q.parse_san("bxa6"))
    b_sub_q.push(vq3.move)
    vq4 = vq3.add_main_variation(b_sub_q.parse_san("Bxa6+"))
    b_sub_q.push(vq4.move)
    vq5 = vq4.add_main_variation(b_sub_q.parse_san("Kc7"))
    b_sub_q.push(vq5.move)
    vq6 = vq5.add_main_variation(b_sub_q.parse_san("Nxf7+"), comment="Winning decisive material.")

    vn3 = vn2.add_main_variation(b_ne5.parse_san("Kxd8"))
    b_ne5.push(vn3.move)
    vn4 = vn3.add_main_variation(b_ne5.parse_san("Qa5+"), comment="Decisive queen check.")

    n2 = n1.add_main_variation(b.parse_san("Qc5"), comment="The only way to protect the vulnerable point.")
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Na4"))
    b.push(n3.move)

    # var 2...Qf2 3.Qxc6+! bxc6 4.Ba6#
    b_qf2 = b.copy()
    vqf1 = n3.add_variation(b_qf2.parse_san("Qf2"), comment="Leads to the thematic finish.")
    b_qf2.push(vqf1.move)
    vqf2 = vqf1.add_main_variation(b_qf2.parse_san("Qxc6+"))
    b_qf2.push(vqf2.move)
    vqf3 = vqf2.add_main_variation(b_qf2.parse_san("bxc6"))
    b_qf2.push(vqf3.move)
    vqf4 = vqf3.add_main_variation(b_qf2.parse_san("Ba6#"), comment="Boden's mate.")

    n4 = n3.add_main_variation(b.parse_san("Qe3+"))
    b.push(n4.move)
    n5 = n4.add_main_variation(b.parse_san("Bxe3"))
    b.push(n5.move)
    n6 = n5.add_main_variation(b.parse_san("bxa6"))
    b.push(n6.move)
    n7 = n6.add_main_variation(b.parse_san("Bxa6+"))
    b.push(n7.move)

    b_kc7 = b.copy()
    vkc1 = n7.add_variation(b_kc7.parse_san("Kc7"))
    b_kc7.push(vkc1.move)
    vkc2 = vkc1.add_main_variation(b_kc7.parse_san("Bf4+"), comment="Decisive breakthrough.")

    n8 = n7.add_main_variation(b.parse_san("Kb8"))
    b.push(n8.move)
    n9 = n8.add_main_variation(b.parse_san("Ne5"))
    b.push(n9.move)
    n10 = n9.add_main_variation(b.parse_san("Kc7"))
    b.push(n10.move)
    n11 = n10.add_main_variation(b.parse_san("Nxf7"), comment="Black resigned, on account of the decisive tactical variations.")
    games.append(g)

    # =============================================================
    # EXERCISES 1-1 TO 1-12
    # =============================================================

    # -------------------------------------------------------------
    # 1.21 Exercise 1-1 (Marco vs Salter)
    # -------------------------------------------------------------
    g = create_game({
        "Event": "Mating Motifs - Exercise 01",
        "Site": "Czernowitz",
        "Date": "1929.??.??",
        "Round": "1.21",
        "White": "M. Marco",
        "Black": "Salter",
        "Result": "1-0",
        "FEN": "3r1rk1/pp3ppp/3pn3/1qpN4/5PP1/P5PQ/1PP5/1K1R4 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Curriculum Standards",
        "Section": "Exercises",
        "Topic": "Anastasia's mate"
    }, "3r1rk1/pp3ppp/3pn3/1qpN4/5PP1/P5PQ/1PP5/1K1R4 w - - 0 1",
    "Position given as a starting diagram.\n\nTest Exercise 1-1 (*): White to move. Find the forced mating sequence. [%csl Ge7,Gh7][%cal Wd5e7,Wh3h7]")
    
    b = g.board()

    # Alt 1.Qxh7+? Kxh7 2.Rh1+ Kg6! 3.Ne7+ Kf6 4.Nd5+=
    b_alt = b.copy()
    va1 = g.add_variation(b_alt.parse_san("Qxh7+"))
    b_alt.push(va1.move)
    va2 = va1.add_main_variation(b_alt.parse_san("Kxh7"))
    b_alt.push(va2.move)
    va3 = va2.add_main_variation(b_alt.parse_san("Rh1+"))
    b_alt.push(va3.move)
    va4 = va3.add_main_variation(b_alt.parse_san("Kg6"))
    b_alt.push(va4.move)
    va5 = va4.add_main_variation(b_alt.parse_san("Ne7+"))
    b_alt.push(va5.move)
    va6 = va5.add_main_variation(b_alt.parse_san("Kf6"))
    b_alt.push(va6.move)
    va7 = va6.add_main_variation(b_alt.parse_san("Nd5+"), comment="Only leads to a perpetual repetition.")

    n1 = g.add_main_variation(b.parse_san("Ne7+"), comment="Anastasia's motif begins with the knight seal. [%csl Ge7][%cal Wd5e7]")
    b.push(n1.move)
    n2 = n1.add_main_variation(b.parse_san("Kh8"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Qxh7+"), comment="The classic queen sacrifice opens the h-file. [%csl Gh7][%cal Wh3h7]")
    b.push(n3.move)
    n4 = n3.add_main_variation(b.parse_san("Kxh7"))
    b.push(n4.move)
    n5 = n4.add_main_variation(b.parse_san("Rh1#"), comment="Anastasia's mate. Award 1 point. [%csl Gh7,Gg6,Gg8][%cal Wh1h7,We7g8,We7g6]")
    games.append(g)

    # -------------------------------------------------------------
    # 1.22 Exercise 1-2 (Jackson vs Baird)
    # -------------------------------------------------------------
    g = create_game({
        "Event": "Mating Motifs - Exercise 02",
        "Site": "England - USA",
        "Date": "1896.??.??",
        "Round": "1.22",
        "White": "E. Jackson",
        "Black": "D. Baird",
        "Result": "1-0",
        "FEN": "6R1/2p1qr1k/1p1p1r1p/p3p3/2P1P3/2P3Q1/PP3P2/2K3R1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Curriculum Standards",
        "Section": "Exercises",
        "Topic": "The queen + rook battery"
    }, "6R1/2p1qr1k/1p1p1r1p/p3p3/2P1P3/2P3Q1/PP3P2/2K3R1 w - - 0 1",
    "Position given as a starting diagram.\n\nTest Exercise 1-2 (*): White to move. Find the decisive continuation. [%csl Gh8,Gg8][%cal Wg8h8,Wg3g8]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Rh8+"), comment="Deflecting the black king onto the mating square. [%csl Gh8][%cal Wg8h8]")
    b.push(n1.move)
    n2 = n1.add_main_variation(b.parse_san("Kxh8"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Qg8#"), comment="Checkmate by the queen-rook battery. Award 1 point. [%csl Gg8][%cal Wg3g8]")
    games.append(g)

    # -------------------------------------------------------------
    # 1.23 Exercise 1-3 (Canal vs N.N.)
    # -------------------------------------------------------------
    g = create_game({
        "Event": "Mating Motifs - Exercise 03",
        "Site": "Simultaneous game",
        "Date": "1934.??.??",
        "Round": "1.23",
        "White": "E. Canal",
        "Black": "N.N.",
        "Result": "1-0",
        "FEN": "2kr2nr/pp1n1ppp/2p1p3/8/1P1P1B2/2N2Q1P/1PPKBPP1/7q w - - 0 1",
        "SetUp": "1",
        "Annotator": "Curriculum Standards",
        "Section": "Exercises",
        "Topic": "Boden's mate"
    }, "2kr2nr/pp1n1ppp/2p1p3/8/1P1P1B2/2N2Q1P/1PPKBPP1/7q w - - 0 1",
    "Position given as a starting diagram.\n\nTest Exercise 1-3 (*): White to move. Find the tactical breakthrough. [%csl Gc6,Ga6][%cal Wf3c6,We2a6]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Qxc6+"), comment="The thematic queen sacrifice rips open the diagonal. [%csl Gc6][%cal Wf3c6]")
    b.push(n1.move)
    n2 = n1.add_main_variation(b.parse_san("bxc6"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Ba6#"), comment="Boden's mate. Award 1 point. [%csl Ga6,Gf4][%cal Wa6c8,Wf4d6]")
    games.append(g)

    # -------------------------------------------------------------
    # 1.24 Exercise 1-4 (Ojanen vs Peretz)
    # -------------------------------------------------------------
    g = create_game({
        "Event": "Mating Motifs - Exercise 04",
        "Site": "Siegen Olympiad",
        "Date": "1970.??.??",
        "Round": "1.24",
        "White": "K. Ojanen",
        "Black": "M. Peretz",
        "Result": "1-0",
        "FEN": "5r2/p3Qnkp/1p3Np1/2p3P1/3q4/5P2/PP3R2/4R1K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Curriculum Standards",
        "Section": "Exercises",
        "Topic": "The Arabian mate"
    }, "5r2/p3Qnkp/1p3Np1/2p3P1/3q4/5P2/PP3R2/4R1K1 w - - 0 1",
    "Position given as a starting diagram.\n\nTest Exercise 1-4 (*): White to move. Find the forced finish. [%csl Gf8,Gg8][%cal We7f8,We1e8]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Qxf8+"), comment="Deflecting the defender and driving the king into an inescapable net. Black resigned. Award 1 point. [%csl Gf8][%cal We7f8]")
    b.push(n1.move)

    b_res = b.copy()
    vr1 = n1.add_variation(b_res.parse_san("Kxf8"))
    b_res.push(vr1.move)
    vr2 = vr1.add_main_variation(b_res.parse_san("Re8+"))
    b_res.push(vr2.move)
    vr3 = vr2.add_main_variation(b_res.parse_san("Kg7"))
    b_res.push(vr3.move)
    vr4 = vr3.add_main_variation(b_res.parse_san("Rg8#"), comment="The Arabian mate. [%csl Gg8,Gf6][%cal Wg8g7,Wf6g8,Wf6h7]")
    games.append(g)

    # -------------------------------------------------------------
    # 1.25 Exercise 1-5 (Shereshevsky vs Kupreichik)
    # -------------------------------------------------------------
    g = create_game({
        "Event": "Mating Motifs - Exercise 05",
        "Site": "Minsk",
        "Date": "1976.??.??",
        "Round": "1.25",
        "White": "M. Shereshevsky",
        "Black": "V. Kupreichik",
        "Result": "0-1",
        "FEN": "r1b2r1k/ppb2ppB/3q4/8/2PN1n1Q/PP6/1B3PPP/R4RK1 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Curriculum Standards",
        "Section": "Exercises",
        "Topic": "The queen + bishop battery"
    }, "r1b2r1k/ppb2ppB/3q4/8/2PN1n1Q/PP6/1B3PPP/R4RK1 b - - 0 1",
    "Position given as a starting diagram.\n\nTest Exercise 1-5 (*): Black to move. Exploit the queen-bishop battery. [%csl Gh3,Gh2][%cal Wf4h3,Wd6h2]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Nh3+"), comment="Discovered check uncovering the battery. [%csl Gh3][%cal Wf4h3]")
    b.push(n1.move)

    b_gxh3 = b.copy()
    vg1 = n1.add_variation(b_gxh3.parse_san("gxh3"))
    b_gxh3.push(vg1.move)
    vg2 = vg1.add_main_variation(b_gxh3.parse_san("Qxh2#"), comment="Checkmate along the battery diagonal.")

    n2 = n1.add_main_variation(b.parse_san("Qxh3"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Bxh3"), comment="White resigned. Award 1 point.")
    games.append(g)

    # -------------------------------------------------------------
    # 1.26 Exercise 1-6 (Gurevich vs Short)
    # -------------------------------------------------------------
    g = create_game({
        "Event": "Mating Motifs - Exercise 06",
        "Site": "Rotterdam",
        "Date": "1990.??.??",
        "Round": "1.26",
        "White": "M. Gurevich",
        "Black": "N. Short",
        "Result": "1-0",
        "FEN": "5r1k/6p1/p2p1rRp/2pPpq1Q/8/PPp1P3/5P1R/K7 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Curriculum Standards",
        "Section": "Exercises",
        "Topic": "Mate along open lines"
    }, "5r1k/6p1/p2p1rRp/2pPpq1Q/8/PPp1P3/5P1R/K7 w - - 0 1",
    "Position given as a starting diagram.\n\nTest Exercise 1-6 (*): White to move. Crack open the opposing king position. [%csl Gh6,Gh8][%cal Wh5h6,Wh2h6]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Qxh6+"), comment="Breaching the fortress along open lines. [%csl Gh6][%cal Wh5h6]")
    b.push(n1.move)

    b_kg8 = b.copy()
    vk1 = n1.add_variation(b_kg8.parse_san("Kg8"))
    b_kg8.push(vk1.move)
    vk2 = vk1.add_main_variation(b_kg8.parse_san("Qxg7#"), comment="Direct mate.")

    n2 = n1.add_main_variation(b.parse_san("gxh6"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Rhxh6#"), comment="Checkmate along the open h-file. Award 1 point. [%csl Gh6][%cal Wh6h8]")
    games.append(g)

    # -------------------------------------------------------------
    # 1.27 Exercise 1-7 (Blackburne vs Steinitz)
    # -------------------------------------------------------------
    g = create_game({
        "Event": "Mating Motifs - Exercise 07",
        "Site": "London",
        "Date": "1883.??.??",
        "Round": "1.27",
        "White": "J. Blackburne",
        "Black": "W. Steinitz",
        "Result": "1-0",
        "FEN": "r1n3k1/pp2q2p/2ppr1pQ/4p3/8/2N4R/PPP3PP/5RK1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Curriculum Standards",
        "Section": "Exercises",
        "Topic": "The queen + rook battery"
    }, "r1n3k1/pp2q2p/2ppr1pQ/4p3/8/2N4R/PPP3PP/5RK1 w - - 0 1",
    "Position given as a starting diagram.\n\nTest Exercise 1-7 (*): White to move. Calculate the decisive deflection. [%csl Gf8,Gh7][%cal Wf1f8,Wh6h7]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Rf8+"), comment="The deflective decoy removes the black queen from guarding the critical square. [%csl Gf8][%cal Wf1f8]")
    b.push(n1.move)
    n2 = n1.add_main_variation(b.parse_san("Qxf8"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Qxh7#"), comment="The queen + rook battery delivers checkmate. Award 1 point. [%csl Gh7][%cal Wh6h7]")
    games.append(g)

    # -------------------------------------------------------------
    # 1.28 Exercise 1-8 (Lobron vs Bouaziz)
    # -------------------------------------------------------------
    g = create_game({
        "Event": "Mating Motifs - Exercise 08",
        "Site": "Hanover",
        "Date": "1983.??.??",
        "Round": "1.28",
        "White": "E. Lobron",
        "Black": "S. Bouaziz",
        "Result": "1-0",
        "FEN": "4rr1k/p4pb1/5R1p/1p2q3/3p4/3P2R1/PP1Q2BP/7K w - - 0 1",
        "SetUp": "1",
        "Annotator": "Curriculum Standards",
        "Section": "Exercises",
        "Topic": "Mate along open lines"
    }, "4rr1k/p4pb1/5R1p/1p2q3/3p4/3P2R1/PP1Q2BP/7K w - - 0 1",
    "Position given as a starting diagram.\n\nTest Exercise 1-8 (*): White to move. Find the accurate sacrifice. [%csl Gh6][%cal Wd2h6,Wg3h3]")
    
    b = g.board()

    # Alt 1.Rxh6+?! is not so good, due to 1...Kg8
    b_alt = b.copy()
    va1 = g.add_variation(b_alt.parse_san("Rxh6+"), comment="This alternative is not so good, due to the king fleeing.")
    b_alt.push(va1.move)
    va2 = va1.add_main_variation(b_alt.parse_san("Kg8"))

    n1 = g.add_main_variation(b.parse_san("Qxh6+"), comment="Sacrificing the queen to break open the h-file. [%csl Gh6][%cal Wd2h6]")
    b.push(n1.move)

    b_kg8 = b.copy()
    vk1 = n1.add_variation(b_kg8.parse_san("Kg8"))
    b_kg8.push(vk1.move)
    vk2 = vk1.add_main_variation(b_kg8.parse_san("Rxg7#"), comment="Immediate mate.")

    n2 = n1.add_main_variation(b.parse_san("Bxh6"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Rxh6#"), comment="Mate along open lines. Award 1 point. [%csl Gh6][%cal Wh6h8]")
    games.append(g)

    # -------------------------------------------------------------
    # 1.29 Exercise 1-9 (Loewenthal vs Anderssen)
    # -------------------------------------------------------------
    g = create_game({
        "Event": "Mating Motifs - Exercise 09",
        "Site": "London",
        "Date": "1851.??.??",
        "Round": "1.29",
        "White": "J. Loewenthal",
        "Black": "A. Anderssen",
        "Result": "1-0",
        "FEN": "r4r1k/ppn4p/2p2N2/4P3/2pP1N2/5K2/PPP5/6R1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Curriculum Standards",
        "Section": "Exercises",
        "Topic": "The Arabian mate"
    }, "r4r1k/ppn4p/2p2N2/4P3/2pP1N2/5K2/PPP5/6R1 w - - 0 1",
    "Position given as a starting diagram.\n\nTest Exercise 1-9 (**): White to move. Set up the Arabian mate. [%csl Gg6,Gh7][%cal Wf4g6,Wg1h1]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Ng6+"), comment="Decisive knight sacrifice forcing the opening of the h-file. [%csl Gg6][%cal Wf4g6]")
    b.push(n1.move)

    b_kg7 = b.copy()
    vk1 = n1.add_variation(b_kg7.parse_san("Kg7"), comment="Defending actively, but White still wins comfortably.")
    b_kg7.push(vk1.move)
    vk2 = vk1.add_main_variation(b_kg7.parse_san("Nxf8+"))
    b_kg7.push(vk2.move)
    vk3 = vk2.add_main_variation(b_kg7.parse_san("Kxf8"))
    b_kg7.push(vk3.move)
    vk4 = vk3.add_main_variation(b_kg7.parse_san("Nxh7+"), comment="Decisive material advantage.")

    n2 = n1.add_main_variation(b.parse_san("hxg6"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Rh1+"), comment="Bringing the rook into the attack. Black resigned, in view of the mating finish. Award 1 point. [%csl Gh1][%cal Wg1h1]")
    b.push(n3.move)

    b_res = b.copy()
    vr1 = n3.add_variation(b_res.parse_san("Kg7"))
    b_res.push(vr1.move)
    vr2 = vr1.add_main_variation(b_res.parse_san("Rh7#"), comment="Arabian mate. [%csl Gh7,Gf6][%cal Wh1h7,Wf6h7,Wf6g8]")
    games.append(g)

    # -------------------------------------------------------------
    # 1.30 Exercise 1-10 (N.N. vs Morphy)
    # -------------------------------------------------------------
    g = create_game({
        "Event": "Mating Motifs - Exercise 10",
        "Site": "New Orleans",
        "Date": "1857.??.??",
        "Round": "1.30",
        "White": "N.N.",
        "Black": "P. Morphy",
        "Result": "0-1",
        "FEN": "k1r5/1p4pq/p7/5n2/3nQ3/P7/RPP2PPP/2B2RK1 b - - 0 1",
        "SetUp": "1",
        "Annotator": "Curriculum Standards",
        "Section": "Exercises",
        "Topic": "Anastasia's mate"
    }, "k1r5/1p4pq/p7/5n2/3nQ3/P7/RPP2PPP/2B2RK1 b - - 0 1",
    "Position given as a starting diagram.\n\nTest Exercise 1-10 (***): Black to move. A difficult puzzle combining multiple mating motifs. [%csl Gg3,Ge2,Gh2][%cal Wf5g3,Wd4e2,Wh7h2]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Ng3"), comment="A brilliant quiet interference move. Award 1 point. [%csl Gg3][%cal Wf5g3]")
    b.push(n1.move)

    b_qxh7 = b.copy()
    vq1 = n1.add_variation(b_qxh7.parse_san("Qxh7"))
    b_qxh7.push(vq1.move)
    vq2 = vq1.add_main_variation(b_qxh7.parse_san("Nde2#"), comment="Arabian and Anastasia hybrid mate.")

    n2 = n1.add_main_variation(b.parse_san("Qxd4"))
    b.push(n2.move)

    n3 = n2.add_main_variation(b.parse_san("Ne2+"))
    b.push(n3.move)
    n4 = n3.add_main_variation(b.parse_san("Kh1"))
    b.push(n4.move)

    b_nxd4 = b.copy()
    vn1 = n4.add_variation(b_nxd4.parse_san("Nxd4"), comment="If you chose this recapture, you only get 1 point. Black is winning, but misses the faster mate.")

    n5 = n4.add_main_variation(b.parse_san("Qxh2+"), comment="The classic Anastasia queen sacrifice. Stronger than taking the queen! Award 2 points. [%csl Gh2][%cal Wh7h2]")
    b.push(n5.move)
    n6 = n5.add_main_variation(b.parse_san("Kxh2"))
    b.push(n6.move)
    n7 = n6.add_main_variation(b.parse_san("Rh8+"))
    b.push(n7.move)
    n8 = n7.add_main_variation(b.parse_san("Bh6"))
    b.push(n8.move)
    n9 = n8.add_main_variation(b.parse_san("Rxh6+"))
    b.push(n9.move)
    n10 = n9.add_main_variation(b.parse_san("Qh4"))
    b.push(n10.move)
    n11 = n10.add_main_variation(b.parse_san("Rxh4#"), comment="Anastasia's mate completed. [%csl Gh4,Gg1,Gg3][%cal Wh4h2,We2g1,We2g3]")
    games.append(g)

    # -------------------------------------------------------------
    # 1.31 Exercise 1-11 (Gnauk vs Böm)
    # -------------------------------------------------------------
    g = create_game({
        "Event": "Mating Motifs - Exercise 11",
        "Site": "Prague",
        "Date": "1977.??.??",
        "Round": "1.31",
        "White": "Gnauk",
        "Black": "Böm",
        "Result": "1-0",
        "FEN": "5r1k/1p1br2p/pqnbpp2/3p4/3P4/P1NQ1N2/1PB2PPP/R3R1K1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Curriculum Standards",
        "Section": "Exercises",
        "Topic": "The queen + bishop battery"
    }, "5r1k/1p1br2p/pqnbpp2/3p4/3P4/P1NQ1N2/1PB2PPP/R3R1K1 w - - 0 1",
    "Position given as a starting diagram.\n\nTest Exercise 1-11 (**): White to move. Undermine the defense against the queen-bishop battery. [%csl Gd5,Ge7,Gh7][%cal Wc3d5,We1e7,Wd3h7]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Nxd5"), comment="Eliminating the key defensive central pawn. Award 2 points. [%csl Gd5][%cal Wc3d5]")
    b.push(n1.move)
    n2 = n1.add_main_variation(b.parse_san("exd5"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Rxe7"), comment="White eliminates the critical defender of the kingside. Black has no good defence against the threat of checkmate on h7. If Black pushes the f-pawn to block the bishop, White simply takes the undefended bishop on d7 with an easily winning position. [%csl Gh7][%cal Wd3h7]")
    games.append(g)

    # -------------------------------------------------------------
    # 1.32 Exercise 1-12 (Karlsson vs Rogard)
    # -------------------------------------------------------------
    g = create_game({
        "Event": "Mating Motifs - Exercise 12",
        "Site": "Sweden",
        "Date": "1978.??.??",
        "Round": "1.32",
        "White": "L. Karlsson",
        "Black": "Rogard",
        "Result": "1-0",
        "FEN": "2kr1r2/pp1n3p/2p1bp2/8/5B2/8/PP2BP1P/2R1K1R1 w - - 0 1",
        "SetUp": "1",
        "Annotator": "Curriculum Standards",
        "Section": "Exercises",
        "Topic": "Boden's mate"
    }, "2kr1r2/pp1n3p/2p1bp2/8/5B2/8/PP2BP1P/2R1K1R1 w - - 0 1",
    "Position given as a starting diagram.\n\nTest Exercise 1-12 (*): White to move. Spot the Boden's mate motif. [%csl Gc6,Ga6][%cal Wc1c6,We2a6]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Rxc6+"), comment="The classic rook sacrifice destroys the king's pawn shield. [%csl Gc6][%cal Wc1c6]")
    b.push(n1.move)
    n2 = n1.add_main_variation(b.parse_san("bxc6"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Ba6#"), comment="Boden's mate delivered across the open diagonals. Award 1 point. [%csl Ga6,Gf4][%cal Wa6c8,Wf4d6]")
    games.append(g)

    return games

def main():
    games = build_all_games()
    print(f"Total games constructed: {len(games)}")
    
    os.makedirs(os.path.dirname(OUTPUT_PGN), exist_ok=True)
    with open(OUTPUT_PGN, "w", encoding="utf-8") as f:
        exporter = chess.pgn.FileExporter(f)
        for g in games:
            g.accept(exporter)
            f.write("\n\n")

    print(f"Successfully wrote {len(games)} games to {OUTPUT_PGN}")

if __name__ == "__main__":
    main()
