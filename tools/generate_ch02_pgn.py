#!/usr/bin/env python3
"""
generate_ch02_pgn.py - Build exact Chapter 02 PGN with interactive AST variations.
Strictly complies with Curriculum Standards and validate_pgn.py.
"""

import os
import sys
import chess
import chess.pgn

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUTPUT_PGN = os.path.join(REPO_ROOT, "My Courses PGN Database", "yusupov_fundamentals_1", "Chapter02_Mating_motifs_2.pgn")
OUTPUT_THEORY = os.path.join(REPO_ROOT, "My Courses PGN Database", "yusupov_fundamentals_1", "modules", "Chapter02_Theory.pgn")
OUTPUT_EXERCISES = os.path.join(REPO_ROOT, "My Courses PGN Database", "yusupov_fundamentals_1", "modules", "Chapter02_Book_Exercises.pgn")

def create_game(headers, fen, root_comment):
    game = chess.pgn.Game()
    if fen and fen != chess.STARTING_FEN:
        game.setup(chess.Board(fen))
    for k, v in headers.items():
        game.headers[k] = str(v)
    game.headers["Annotator"] = "Chess Analysis"
    game.comment = root_comment
    return game

def build_all_games():
    games = []

    # -------------------------------------------------------------
    # 2.01 Legal's Mate (Diagram 2-1)
    # -------------------------------------------------------------
    fen_2_1 = "r2qkbnr/ppp2ppp/2np4/4p2b/2B1P3/2N2N1P/PPPP1PP1/R1BQK2R w - - 0 1"
    g = create_game({
        "Event": "Mating Motifs 2 - Legal's Mate",
        "Site": "Opening Trap",
        "Date": "1750.??.??",
        "Round": "2.01",
        "White": "De Legal",
        "Black": "Saint Brie",
        "Result": "1-0",
        "FEN": fen_2_1,
        "SetUp": "1",
        "Section": "Theory",
        "Topic": "Legal's mate"
    }, fen_2_1,
    "Position given as a starting diagram.\n\nLegal's mate: This famous combination was first discovered by Legal and now bears this name. The defender sacrifices material by moving a pinned piece. After all, an opponent rarely expects the surrender of the strongest piece. [%csl Ge5,Gf7,Gd5][%cal Wc3d5,Wc4f7]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Nxe5"), comment="White unleashes the dynamic unpinning sacrifice, uncovering the bishop while attacking the pinned enemy bishop. [%csl Ge5,Gh5][%cal We5h5,Wd1h5]")
    b.push(n1.move)

    # Refutation variation if Black declines the queen: 6...Nxe5
    b_var = b.copy()
    v1 = n1.add_variation(b_var.parse_san("Nxe5"), comment="A safer choice for Black, avoiding immediate catastrophe. [%csl Ge5]")
    b_var.push(v1.move)
    v2 = v1.add_main_variation(b_var.parse_san("Qxh5"), comment="White captures the bishop with tempo. [%csl Gh5]")
    b_var.push(v2.move)
    v3 = v2.add_main_variation(b_var.parse_san("Nxc4"), comment="Black eliminates the dangerous light-squared bishop. [%csl Gc4]")
    b_var.push(v3.move)
    v4 = v3.add_main_variation(b_var.parse_san("Qb5+"), comment="White recovers the piece via a decisive double attack, securing an extra pawn and a commanding position. [%csl Gb5,Ge8,Gc4][%cal Wb5e8,Wb5c4]")

    # Mainline continuation 6...Bxd1
    n2 = n1.add_main_variation(b.parse_san("Bxd1"), comment="Black greedily accepts the queen sacrifice, stepping into forced mate. [%csl Gd1]")
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Bxf7+"), comment="Check with the bishop forces the black king onto the vulnerable central square. [%csl Gf7,Ge7][%cal Wc4f7]")
    b.push(n3.move)
    n4 = n3.add_main_variation(b.parse_san("Ke7"))
    b.push(n4.move)
    n5 = n4.add_main_variation(b.parse_san("Nd5#"), comment="A rare and picturesque checkmate delivered by three coordinated minor pieces. The lesson to learn is that even a pinned piece can move when not protecting the king. [%csl Gd5,Gf7,Ge5,Ge7][%cal Wd5e7,Wc3d5]")
    games.append(g)

    # -------------------------------------------------------------
    # 2.02 Dynamic Unpinning (Diagram 2-2)
    # -------------------------------------------------------------
    fen_2_2 = "r2qkb1r/ppp1pppp/1n6/3Pn3/4P1b1/2N2N2/PP3PPP/R1BQKB1R w - - 0 1"
    g = create_game({
        "Event": "Mating Motifs 2 - Dynamic Unpinning",
        "Site": "Canadian Open, Montreal",
        "Date": "1956.??.??",
        "Round": "2.02",
        "White": "H. Berliner",
        "Black": "Rott",
        "Result": "1-0",
        "FEN": fen_2_2,
        "SetUp": "1",
        "Section": "Theory",
        "Topic": "Legal's mate"
    }, fen_2_2,
    "Position given as a starting diagram.\n\nThe following example illustrates another typical dynamic unpinning sacrifice in practical play. [%csl Ge5,Gd5][%cal Wf3e5,Wd5c6]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Nxe5"), comment="White initiates the queen sacrifice. [%csl Ge5,Gg4][%cal We5g4]")
    b.push(n1.move)

    # Variation: 1...Qd7
    b_var = b.copy()
    v1 = n1.add_variation(b_var.parse_san("Bxd1"))
    b_var.push(v1.move)
    v2 = v1.add_main_variation(b_var.parse_san("Bb5+"))
    b_var.push(v2.move)
    v3 = v2.add_variation(b_var.parse_san("Qd7"), comment="Blocking with the queen allows White a completely winning endgame after piece liquidation. [%csl Gd7]")
    b_var.push(v3.move)
    v4 = v3.add_main_variation(b_var.parse_san("Bxd7+"))
    b_var.push(v4.move)
    v5 = v4.add_main_variation(b_var.parse_san("Nxd7"))
    b_var.push(v5.move)
    v6 = v5.add_main_variation(b_var.parse_san("Nxd7"), comment="White remains a clean piece ahead. [%csl Gd7]")

    # Main line: 1...Bxd1 2.Bb5+ c6 3.dxc6
    n2 = n1.add_main_variation(b.parse_san("Bxd1"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Bb5+"), comment="Forcing a pawn concession. [%csl Gb5,Ge8][%cal Wf1b5]")
    b.push(n3.move)
    n4 = n3.add_main_variation(b.parse_san("c6"))
    b.push(n4.move)
    n5 = n4.add_main_variation(b.parse_san("dxc6"), comment="Black is powerless against the dual discovered check threats on the c-file. [%csl Gc6,Gc7,Gb7][%cal Wc6c7,Wc6b7]")
    b.push(n5.move)

    # Variation: 3...a6 4.c7+ axb5 5.cxd8=Q+ Rxd8 6.Nxd1
    b_var2 = b.copy()
    w1 = n5.add_variation(b_var2.parse_san("a6"), comment="Attempting to dislodge the checking bishop fails to prevent disaster. [%csl Ga6]")
    b_var2.push(w1.move)
    w2 = w1.add_main_variation(b_var2.parse_san("c7+"))
    b_var2.push(w2.move)
    w3 = w2.add_main_variation(b_var2.parse_san("axb5"))
    b_var2.push(w3.move)
    w4 = w3.add_main_variation(b_var2.parse_san("cxd8=Q+"))
    b_var2.push(w4.move)
    w5 = w4.add_main_variation(b_var2.parse_san("Rxd8"))
    b_var2.push(w5.move)
    w6 = w5.add_main_variation(b_var2.parse_san("Nxd1"), comment="White emerges with decisive material superiority. [%csl Gd1]")

    # Main line: 3...Qc7 4.cxb7+ Kd8 5.Nxf7#
    n6 = n5.add_main_variation(b.parse_san("Qc7"))
    b.push(n6.move)

    # Sub-variation: 4...Nd7
    b_var3 = b.copy()
    x1 = n6.add_variation(b_var3.parse_san("cxb7+"))
    b_var3.push(x1.move)
    x2 = x1.add_variation(b_var3.parse_san("Nd7"), comment="Interposing the knight permits immediate queen promotion. [%csl Gd7]")
    b_var3.push(x2.move)
    x3 = x2.add_main_variation(b_var3.parse_san("bxa8=Q+"), comment="White promotes with devastating check. [%csl Ga8]")

    n7 = n6.add_main_variation(b.parse_san("cxb7+"), comment="Discovered check leaves Black with no survival. [%csl Gb7,Ge8][%cal Wb5e8]")
    b.push(n7.move)
    n8 = n7.add_main_variation(b.parse_san("Kd8"))
    b.push(n8.move)
    n9 = n8.add_main_variation(b.parse_san("Nxf7#"), comment="A beautiful final checkmate. [%csl Gf7,Gd8][%cal We5f7]")
    games.append(g)

    # -------------------------------------------------------------
    # 2.03 Damiano's Mate (Preparation) (Diagram 2-3)
    # -------------------------------------------------------------
    fen_2_3 = "q1r1k2r/1b3pp1/p3pn2/P1b5/1pN1P2p/3B1P2/1P2Q1PP/R1B2R1K b - - 0 1"
    g = create_game({
        "Event": "Mating Motifs 2 - Damiano's Mate (Preparation)",
        "Site": "Liechtenstein",
        "Date": "1993.??.??",
        "Round": "2.03",
        "White": "A. Baburin",
        "Black": "U. Adianto",
        "Result": "0-1",
        "FEN": fen_2_3,
        "SetUp": "1",
        "Section": "Theory",
        "Topic": "Damiano's mate"
    }, fen_2_3,
    "Position given as a starting diagram.\n\nDamiano's mate: For this mating motif it is important to control the critical squares near the opposing king, often by an advanced pawn or minor piece. The startling sacrifice of a rook or even two rooks serves to speed up the attack. [%csl Gh4,Gg3,Gh1][%cal Wf6h5,Wh4h3]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Nh5"), comment="Black wants to open the h-file forcibly for attacking heavy pieces. [%csl Gh5,Gg3][%cal Wh5g3]")
    b.push(n1.move)
    n2 = n1.add_main_variation(b.parse_san("Be3"), comment="White develops the bishop to contest the diagonal. [%csl Ge3]")
    games.append(g)

    # -------------------------------------------------------------
    # 2.04 Damiano's Mate (The Breakthrough) (Diagram 2-4)
    # -------------------------------------------------------------
    fen_2_4 = "q1r1k2r/1b3pp1/p3p3/P1b4n/1pN1P2p/3BBP2/1P2Q1PP/R4R1K b - - 0 1"
    g = create_game({
        "Event": "Mating Motifs 2 - Damiano's Mate (The Breakthrough)",
        "Site": "Liechtenstein",
        "Date": "1993.??.??",
        "Round": "2.04",
        "White": "A. Baburin",
        "Black": "U. Adianto",
        "Result": "0-1",
        "FEN": fen_2_4,
        "SetUp": "1",
        "Section": "Theory",
        "Topic": "Damiano's mate"
    }, fen_2_4,
    "Position given as a starting diagram.\n\nBlack executes the decisive tactical breakthrough to rip open the defending king's position. [%csl Gh1,Gg1,Gf1][%cal Wh5g3,Wh4g3]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Ng3+"), comment="The knight sacrifice forcefully breaches the defensive pawn cover. [%csl Gg3][%cal Wh5g3]")
    b.push(n1.move)
    n2 = n1.add_main_variation(b.parse_san("hxg3"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("hxg3+"), comment="Recapturing with check completely opens the h-file. [%csl Gg3,Gh1][%cal Wh8h1]")
    b.push(n3.move)
    n4 = n3.add_main_variation(b.parse_san("Kg1"))
    b.push(n4.move)
    n5 = n4.add_main_variation(b.parse_san("Ke7"), comment="Connecting the rooks to prepare the devastating entry of the second heavy piece. [%csl Ge7,Gc8,Gh8][%cal Wc8h8]")
    b.push(n5.move)

    # Variation: 5.Rfe1 Rh1+! 6.Kxh1 Rh8+ 7.Kg1 Rh1+! 8.Kxh1 Qh8+ 9.Kg1 Qh2+ 10.Kf1 Qh1+ 11.Bg1 Qxg1#
    b_var = b.copy()
    v1 = n5.add_variation(b_var.parse_san("Rfe1"), comment="Attempting to clear an escape route for the white king. [%csl Ge1]")
    b_var.push(v1.move)
    v2 = v1.add_main_variation(b_var.parse_san("Rh1+"), comment="The double rook sacrifice forces checkmate anyway. [%csl Gh1][%cal Wh8h1]")
    b_var.push(v2.move)
    v3 = v2.add_main_variation(b_var.parse_san("Kxh1"))
    b_var.push(v3.move)
    v4 = v3.add_main_variation(b_var.parse_san("Rh8+"))
    b_var.push(v4.move)
    v5 = v4.add_main_variation(b_var.parse_san("Kg1"))
    b_var.push(v5.move)
    v6 = v5.add_main_variation(b_var.parse_san("Rh1+"))
    b_var.push(v6.move)
    v7 = v6.add_main_variation(b_var.parse_san("Kxh1"))
    b_var.push(v7.move)
    v8 = v7.add_main_variation(b_var.parse_san("Qh8+"))
    b_var.push(v8.move)
    v9 = v8.add_main_variation(b_var.parse_san("Kg1"))
    b_var.push(v9.move)
    v10 = v9.add_main_variation(b_var.parse_san("Qh2+"))
    b_var.push(v10.move)
    v11 = v10.add_main_variation(b_var.parse_san("Kf1"))
    b_var.push(v11.move)
    v12 = v11.add_main_variation(b_var.parse_san("Qh1+"))
    b_var.push(v12.move)
    v13 = v12.add_main_variation(b_var.parse_san("Bg1"))
    b_var.push(v13.move)
    v14 = v13.add_main_variation(b_var.parse_san("Qxg1#"), comment="Damiano's pattern checkmate concluded. [%csl Gg1]")

    n6 = n5.add_main_variation(b.parse_san("Qe1"), comment="White cannot prevent the devastating combination that follows. The pieces on the first rank block the king's escape route. [%csl Ge1,Gf1]")
    games.append(g)

    # -------------------------------------------------------------
    # 2.05 Damiano's Mate (Double Rook Sacrifice) (Diagram 2-5)
    # -------------------------------------------------------------
    fen_2_5 = "q1r4r/1b2kpp1/p3p3/P1b5/1pN1P3/3BBPp1/1P4P1/R3QRK1 b - - 0 1"
    g = create_game({
        "Event": "Mating Motifs 2 - Damiano's Mate (Double Rook Sacrifice)",
        "Site": "Liechtenstein",
        "Date": "1993.??.??",
        "Round": "2.05",
        "White": "A. Baburin",
        "Black": "U. Adianto",
        "Result": "0-1",
        "FEN": fen_2_5,
        "SetUp": "1",
        "Section": "Theory",
        "Topic": "Damiano's mate"
    }, fen_2_5,
    "Position given as a starting diagram.\n\nBlack delivers the classic double rook sacrifice to force Damiano's mate. [%csl Gh1,Gh8,Gh2][%cal Wh8h1,Wc8h8]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Rh1+"), comment="White resigned in view of the forced continuation. [%csl Gh1][%cal Wh8h1]")
    b.push(n1.move)
    n2 = n1.add_main_variation(b.parse_san("Kxh1"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Rh8+"), comment="The second rook enters with check. [%csl Gh8,Gh1][%cal Wc8h8]")
    b.push(n3.move)
    n4 = n3.add_main_variation(b.parse_san("Kg1"))
    b.push(n4.move)
    n5 = n4.add_main_variation(b.parse_san("Rh1+"), comment="The second deflection rook sacrifice clears the file for the queen. [%csl Gh1][%cal Wh8h1]")
    b.push(n5.move)
    n6 = n5.add_main_variation(b.parse_san("Kxh1"))
    b.push(n6.move)
    n7 = n6.add_main_variation(b.parse_san("Qh8+"), comment="The queen arrives with decisive tempo. [%csl Gh8,Gh1][%cal Wa8h8]")
    b.push(n7.move)
    n8 = n7.add_main_variation(b.parse_san("Kg1"))
    b.push(n8.move)
    n9 = n8.add_main_variation(b.parse_san("Qh2#"), comment="Checkmate in pure Damiano style. [%csl Gh2,Gg3][%cal Wh8h2]")
    games.append(g)

    # -------------------------------------------------------------
    # 2.06 Damiano's Mate in Action (Diagram 2-6)
    # -------------------------------------------------------------
    fen_2_6 = "2r2k1r/pB3pp1/4p3/Q1p1P3/3P2p1/2P1q3/PP3RP1/R5K1 b - - 0 1"
    g = create_game({
        "Event": "Mating Motifs 2 - Damiano's Mate in Action",
        "Site": "Leningrad",
        "Date": "1932.??.??",
        "Round": "2.06",
        "White": "A. Model",
        "Black": "G. Goldberg",
        "Result": "0-1",
        "FEN": fen_2_6,
        "SetUp": "1",
        "Section": "Theory",
        "Topic": "Damiano's mate"
    }, fen_2_6,
    "Position given as a starting diagram.\n\nBlack must accelerate the attack before White's heavy pieces break through. [%csl Gg3,Gh1,Gh2][%cal Wg4g3,Wh8h1]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("g3"), comment="Establishing the pawn wedge on the kingside to seal the escape squares. [%csl Gg3,Gf2][%cal Wg4g3]")
    b.push(n1.move)
    n2 = n1.add_main_variation(b.parse_san("Raf1"), comment="White defends along the f-file. [%csl Gf1,Gf2]")
    b.push(n2.move)

    # Variation: 2...Qh6? is too slow
    b_var = b.copy()
    v1 = n2.add_variation(b_var.parse_san("Qh6"), comment="A premature queen transfer is too slow and squanders the win. [%csl Gh6]")
    b_var.push(v1.move)
    v2 = v1.add_main_variation(b_var.parse_san("Rxf7+"), comment="White counterattacks with check. [%csl Gf7,Gf8][%cal Wf2f7]")
    b_var.push(v2.move)
    v3 = v2.add_main_variation(b_var.parse_san("Kg8"))
    b_var.push(v3.move)
    v4 = v3.add_main_variation(b_var.parse_san("Rf8+"), comment="Decisive deflection check. [%csl Gf8]")
    b_var.push(v4.move)
    v5 = v4.add_main_variation(b_var.parse_san("Rxf8"))
    b_var.push(v5.move)
    v6 = v5.add_main_variation(b_var.parse_san("Rxf8+"))
    b_var.push(v6.move)
    v7 = v6.add_main_variation(b_var.parse_san("Kxf8"))
    b_var.push(v7.move)
    v8 = v7.add_main_variation(b_var.parse_san("Qd8+"))
    b_var.push(v8.move)
    v9 = v8.add_main_variation(b_var.parse_san("Kf7"))
    b_var.push(v9.move)
    v10 = v9.add_main_variation(b_var.parse_san("Qd7+"), comment="White secures equality by perpetual check. [%csl Gd7]")

    n3 = n2.add_main_variation(b.parse_san("Rh1+"), comment="The decisive rook sacrifice shatters the defense instantly. [%csl Gh1][%cal Wh8h1]")
    b.push(n3.move)
    n4 = n3.add_main_variation(b.parse_san("Kxh1"))
    b.push(n4.move)
    n5 = n4.add_main_variation(b.parse_san("Qh6+"), comment="Checking along the open diagonal with tempo. [%csl Gh6,Gh1][%cal We3h6]")
    b.push(n5.move)
    n6 = n5.add_main_variation(b.parse_san("Kg1"))
    b.push(n6.move)
    n7 = n6.add_main_variation(b.parse_san("Qh2#"), comment="Checkmate delivered supported by the advanced pawn wedge. [%csl Gh2,Gg3][%cal Wh6h2]")
    games.append(g)

    # -------------------------------------------------------------
    # 2.07 Greco's Mate (Diagram 2-7)
    # -------------------------------------------------------------
    fen_2_7 = "r1b2rk1/pppp1ppp/8/2b1P3/2B3nq/5N2/PP3PPP/RNBQR1K1 b - - 0 1"
    g = create_game({
        "Event": "Mating Motifs 2 - Greco's Mate",
        "Site": "Europe",
        "Date": "1620.??.??",
        "Round": "2.07",
        "White": "N.N.",
        "Black": "G. Greco",
        "Result": "0-1",
        "FEN": fen_2_7,
        "SetUp": "1",
        "Section": "Theory",
        "Topic": "Greco's mate"
    }, fen_2_7,
    "Position given as a starting diagram.\n\nGreco's mate: The combined power of the bishop on the diagonal, the advanced knight, and the aggressive queen creates an unstoppable mating attack. [%csl Gf2,Gg1,Gh1][%cal Wh4f2,Wc5f2,Wg4f2]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Qxf2+"), comment="The queen penetrates directly into the royal camp. [%csl Gf2,Gh1][%cal Wh4f2]")
    b.push(n1.move)
    n2 = n1.add_main_variation(b.parse_san("Kh1"))
    b.push(n2.move)

    # Sub-variation: 12.Be3
    b_var = b.copy()
    v1 = n2.add_variation(b_var.parse_san("d6"), comment="Alternative move order. [%csl Gd6]")

    n3 = n2.add_main_variation(b.parse_san("Qg1+"), comment="The legendary queen sacrifice forces the defending knight to block its own king. [%csl Gg1,Gh1][%cal Wf2g1]")
    b.push(n3.move)
    n4 = n3.add_main_variation(b.parse_san("Nxg1"))
    b.push(n4.move)
    n5 = n4.add_main_variation(b.parse_san("Nf2#"), comment="Smothered mate executed by the lone knight. [%csl Gf2,Gh1][%cal Wg4f2]")
    games.append(g)

    # -------------------------------------------------------------
    # 2.08 Greco's Mate (The Attack) (Diagram 2-8)
    # -------------------------------------------------------------
    fen_2_8 = "r1bqk2r/ppp2ppp/2n5/3p4/2BPn3/2P2N2/P4PPP/R1BQR1K1 w k - 0 1"
    g = create_game({
        "Event": "Mating Motifs 2 - Greco's Mate (The Attack)",
        "Site": "Europe",
        "Date": "1620.??.??",
        "Round": "2.08",
        "White": "G. Greco",
        "Black": "N.N.",
        "Result": "1-0",
        "FEN": fen_2_8,
        "SetUp": "1",
        "Section": "Theory",
        "Topic": "Greco's mate"
    }, fen_2_8,
    "Position given as a starting diagram.\n\nWhite launches a speculative exchange sacrifice to ignite an immediate offensive. [%csl Ge4,Gg5,Gh5][%cal We1e4,Wf3g5,Wd1h5]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Rxe4+"), comment="A risky sacrifice that leads to rapid tactical success. [%csl Ge4][%cal We1e4]")
    b.push(n1.move)
    n2 = n1.add_main_variation(b.parse_san("dxe4"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Ng5"), comment="Attacking the critical f7 and h7 sectors. [%csl Gg5,Gf7,Gh7][%cal Wg5f7,Wg5h7]")
    b.push(n3.move)

    # Defensive alternative: 12...Ne5!
    b_var = b.copy()
    v1 = n3.add_variation(b_var.parse_san("Ne5"), comment="The correct defense, requiring White to demonstrate the objective soundness of the exchange sacrifice. [%csl Ge5]")

    n4 = n3.add_main_variation(b.parse_san("O-O"), comment="Castling steps into the direct firing line. [%csl Gg8]")
    b.push(n4.move)
    n5 = n4.add_main_variation(b.parse_san("Qh5"), comment="Black has no sensible defense remaining as f7 and h7 cannot both be protected. [%csl Gh5,Gf7,Gh7][%cal Wh5h7,Wh5f7]")
    games.append(g)

    # -------------------------------------------------------------
    # 2.09 Greco's Mate (The Finish) (Diagram 2-9)
    # -------------------------------------------------------------
    fen_2_9 = "r1bq1rk1/ppp2ppp/2n5/6NQ/2BPp3/2P5/P4PPP/R1B3K1 b - - 0 1"
    g = create_game({
        "Event": "Mating Motifs 2 - Greco's Mate (The Finish)",
        "Site": "Europe",
        "Date": "1620.??.??",
        "Round": "2.09",
        "White": "G. Greco",
        "Black": "N.N.",
        "Result": "1-0",
        "FEN": fen_2_9,
        "SetUp": "1",
        "Section": "Theory",
        "Topic": "Greco's mate"
    }, fen_2_9,
    "Position given as a starting diagram.\n\nBlack is defenseless against the coordinated queen, bishop, and knight attack. [%csl Gh7,Gf7][%cal Wh5h7,Wc4f7]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("h6"), comment="Attempting to challenge the knight. [%csl Gh6]")
    b.push(n1.move)
    n2 = n1.add_main_variation(b.parse_san("Nxf7"), comment="The knight breaches the perimeter. [%csl Gf7,Gf6][%cal Wg5f7]")
    b.push(n2.move)

    # Variation: 14...Rxf7
    b_var = b.copy()
    v1 = n2.add_variation(b_var.parse_san("Rxf7"), comment="Giving up the exchange. [%csl Gf7]")
    b_var.push(v1.move)
    v2 = v1.add_main_variation(b_var.parse_san("Bxf7+"))
    b_var.push(v2.move)
    v3 = v2.add_main_variation(b_var.parse_san("Kh8"))
    b_var.push(v3.move)
    v4 = v3.add_main_variation(b_var.parse_san("Bxh6"), comment="Decisive advantage for White. [%csl Gh6]")

    # Variation: 14...Rxf7 15.Bxf7+ Kf8 16.Ba3+ Ne7 17.Bb3 Qe8 18.Qd5
    b_var2 = b.copy()
    w1 = n2.add_variation(b_var2.parse_san("Rxf7"))
    b_var2.push(w1.move)
    w2 = w1.add_main_variation(b_var2.parse_san("Bxf7+"))
    b_var2.push(w2.move)
    w3 = w2.add_variation(b_var2.parse_san("Kf8"))
    b_var2.push(w3.move)
    w4 = w3.add_main_variation(b_var2.parse_san("Ba3+"))
    b_var2.push(w4.move)
    w5 = w4.add_main_variation(b_var2.parse_san("Ne7"))
    b_var2.push(w5.move)
    w6 = w5.add_main_variation(b_var2.parse_san("Bb3"))
    b_var2.push(w6.move)
    w7 = w6.add_main_variation(b_var2.parse_san("Qe8"))
    b_var2.push(w7.move)
    w8 = w7.add_main_variation(b_var2.parse_san("Qd5"), comment="The unstoppable threat on the back rank decides. [%csl Gd5,Gg8][%cal Wd5g8]")

    # Main line: 14...Qf6 15.Nxh6+ Kh8 16.Nf7+ Kg8 17.Qh8#
    n3 = n2.add_main_variation(b.parse_san("Qf6"))
    b.push(n3.move)
    n4 = n3.add_main_variation(b.parse_san("Nxh6+"), comment="Double check exposes the king decisively. [%csl Gh6,Gh8][%cal Wf7h6,Wh5h6]")
    b.push(n4.move)
    n5 = n4.add_main_variation(b.parse_san("Kh8"))
    b.push(n5.move)
    n6 = n5.add_main_variation(b.parse_san("Nf7+"), comment="Discovered check forces the king back. [%csl Gf7,Gg8][%cal Wh5h8]")
    b.push(n6.move)
    n7 = n6.add_main_variation(b.parse_san("Kg8"))
    b.push(n7.move)
    n8 = n7.add_main_variation(b.parse_san("Qh8#"), comment="Checkmate along the h-file in classical Greco fashion. [%csl Gh8][%cal Wh5h8]")
    games.append(g)

    # -------------------------------------------------------------
    # 2.10 Lolli's Mate (Diagram 2-10)
    # -------------------------------------------------------------
    fen_2_10 = "r1b2r1k/pp3p1p/4pPp1/3q4/3N1Q2/8/P4PPP/2R3KR w - - 0 1"
    g = create_game({
        "Event": "Mating Motifs 2 - Lolli's Mate",
        "Site": "Queen's Gambit Variation",
        "Date": "1950.??.??",
        "Round": "2.10",
        "White": "Analysis",
        "Black": "Theory",
        "Result": "1-0",
        "FEN": fen_2_10,
        "SetUp": "1",
        "Section": "Theory",
        "Topic": "Lolli's mate"
    }, fen_2_10,
    "Position given as a starting diagram.\n\nLolli's mate: An advanced pawn on the sixth rank signals severe danger for the defender. Even if direct mate on the g-file is temporarily defended, the resistance collapses when another piece joins the assault. [%csl Gf6,Gg7,Gh6][%cal Wf4h6,Wd4f3]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Qh6"), comment="Queen establishes the battery with the advanced pawn wedge. [%csl Gh6,Gg7][%cal Wh6g7]")
    b.push(n1.move)
    n2 = n1.add_main_variation(b.parse_san("Rg8"))
    b.push(n2.move)

    # Variation: 2.Rc3 e5
    b_var = b.copy()
    v1 = n2.add_variation(b_var.parse_san("Rc3"), comment="Moving the rook to transfer across the third rank is inaccurate. [%csl Gc3,Gh3]")
    b_var.push(v1.move)
    v2 = v1.add_main_variation(b_var.parse_san("e5"), comment="Black seizes the opportunity to counterattack the central knight. [%csl Ge5,Gd4]")

    # Sub-variation: 2...g5 3.h4! e5 4.hxg5 Bf5 5.g6 Bxg6 6.Ng5 Qd3 7.Qxh7+!! Bxh7 8.Nxf7#
    b_var2 = b.copy()
    w1 = n2.add_variation(b_var2.parse_san("Nf3"))
    b_var2.push(w1.move)
    w2 = w1.add_variation(b_var2.parse_san("g5"), comment="Pushing the g-pawn fails to stem the attack. [%csl Gg5]")
    b_var2.push(w2.move)
    w3 = w2.add_main_variation(b_var2.parse_san("h4"), comment="Prying open the defensive file with tempo. [%csl Gh4]")
    b_var2.push(w3.move)
    w4 = w3.add_main_variation(b_var2.parse_san("e5"))
    b_var2.push(w4.move)
    w5 = w4.add_main_variation(b_var2.parse_san("hxg5"))
    b_var2.push(w5.move)
    w6 = w5.add_main_variation(b_var2.parse_san("Bf5"))
    b_var2.push(w6.move)
    w7 = w6.add_main_variation(b_var2.parse_san("g6"))
    b_var2.push(w7.move)
    w8 = w7.add_main_variation(b_var2.parse_san("Bxg6"))
    b_var2.push(w8.move)
    w9 = w8.add_main_variation(b_var2.parse_san("Ng5"))
    b_var2.push(w9.move)
    w10 = w9.add_main_variation(b_var2.parse_san("Qd3"))
    b_var2.push(w10.move)
    w11 = w10.add_main_variation(b_var2.parse_san("Qxh7+"), comment="Spectacular queen sacrifice. [%csl Gh7]")
    b_var2.push(w11.move)
    w12 = w11.add_main_variation(b_var2.parse_san("Bxh7"))
    b_var2.push(w12.move)
    w13 = w12.add_main_variation(b_var2.parse_san("Nxf7#"), comment="Lolli's knight checkmate. [%csl Gf7]")

    # Main line: 2.Nf3! Qh5 3.Ng5!! Qxh6 4.Nxf7#
    n3 = n2.add_main_variation(b.parse_san("Nf3"), comment="The knight joins the assault with decisive threats. [%csl Gf3,Gg5][%cal Wf3g5]")
    b.push(n3.move)
    n4 = n3.add_main_variation(b.parse_san("Qh5"))
    b.push(n4.move)
    n5 = n4.add_main_variation(b.parse_san("Ng5"), comment="Typical tactical sacrifice crashing through on the dark squares. [%csl Gg5,Gf7][%cal Wg5f7]")
    b.push(n5.move)
    n6 = n5.add_main_variation(b.parse_san("Qxh6"))
    b.push(n6.move)
    n7 = n6.add_main_variation(b.parse_san("Nxf7#"), comment="Lolli's checkmate delivered. [%csl Gf7,Gh8][%cal Wg5f7]")
    games.append(g)

    # -------------------------------------------------------------
    # 2.11 Lolli's Mate (Heintze vs Gratias) (Diagram 2-11)
    # -------------------------------------------------------------
    fen_2_11 = "6rk/1b3pnp/ppqp1BpQ/n4P2/P1p1r3/3P1R2/BPP3PP/R6K w - - 0 1"
    g = create_game({
        "Event": "Mating Motifs 2 - Lolli's Mate",
        "Site": "East German Women's Ch, Frankfurt/Oder",
        "Date": "1977.??.??",
        "Round": "2.11",
        "White": "M. Heintze",
        "Black": "S. Gratias",
        "Result": "1-0",
        "FEN": fen_2_11,
        "SetUp": "1",
        "Section": "Theory",
        "Topic": "Lolli's mate"
    }, fen_2_11,
    "Position given as a starting diagram.\n\nWhite exploits the pin along the long diagonal and the advanced wedge to force a finish. [%csl Gf6,Gg7,Gh6][%cal Wf6g7,Wf3h3]")
    
    b = g.board()

    # Variation: 1.dxe4
    b_var = b.copy()
    v1 = g.add_variation(b_var.parse_san("dxe4"), comment="Capturing the active rook is also winning, but less forcing than the direct combination. [%csl Ge4]")

    n1 = g.add_main_variation(b.parse_san("Bxg7+"), comment="White sacrifices the bishop to remove the key defender of the royal residence. [%csl Gg7][%cal Wf6g7]")
    b.push(n1.move)
    n2 = n1.add_main_variation(b.parse_san("Rxg7"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("f6"), comment="The pawn wedge paralyzes the defending rook completely. [%csl Gf6,Gg7][%cal Wf6g7]")
    b.push(n3.move)
    n4 = n3.add_main_variation(b.parse_san("Rg8"))
    b.push(n4.move)
    n5 = n4.add_main_variation(b.parse_san("Qxh7+"), comment="The queen sacrifice forces the king onto the open file. [%csl Gh7,Gh8][%cal Wh6h7]")
    b.push(n5.move)
    n6 = n5.add_main_variation(b.parse_san("Kxh7"))
    b.push(n6.move)
    n7 = n6.add_main_variation(b.parse_san("Rh3+"), comment="Transferring the rook with decisive check. [%csl Gh3,Gh7][%cal Wf3h3]")
    b.push(n7.move)
    n8 = n7.add_main_variation(b.parse_san("Rh4"))
    b.push(n8.move)
    n9 = n8.add_main_variation(b.parse_san("Rxh4#"), comment="Checkmate along the h-file completes the attack. [%csl Gh4,Gh7][%cal Wh3h4]")
    games.append(g)

    # -------------------------------------------------------------
    # 2.12 Blackburne's Mate (Diagram 2-12)
    # -------------------------------------------------------------
    fen_2_12 = "2r2rk1/1b1qbp1n/p3p1p1/1p1p2Np/7Q/1P1BP3/PBP2PPP/3R1RK1 w - - 0 1"
    g = create_game({
        "Event": "Mating Motifs 2 - Double Bishop Sacrifice",
        "Site": "European Team Ch, Plovdiv",
        "Date": "1983.??.??",
        "Round": "2.12",
        "White": "White",
        "Black": "P. Scheeren",
        "Result": "1-0",
        "FEN": fen_2_12,
        "SetUp": "1",
        "Section": "Theory",
        "Topic": "Blackburne's mate"
    }, fen_2_12,
    "Position given as a starting diagram.\n\nBlackburne's mate: In this motif the attacking side uses the power of the bishop pair and an active knight to execute a startling queen sacrifice. [%csl Gh7,Gg6,Gh5][%cal Wh4h5,Wd3h7,Wb2g7]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Qxh5"), comment="White offers a dazzling queen sacrifice. [%csl Gh5,Gh7][%cal Wh4h5]")
    b.push(n1.move)

    # Variation: 1...gxh5 2.Bxh7#
    b_var = b.copy()
    v1 = n1.add_variation(b_var.parse_san("gxh5"), comment="Accepting the queen allows an immediate mate. [%csl Gh5]")
    b_var.push(v1.move)
    v2 = v1.add_main_variation(b_var.parse_san("Bxh7#"), comment="Blackburne's mate delivered cleanly. [%csl Gh7,Gg8][%cal Wd3h7,Wb2a1]")

    # Variation: 1...Nxg5 2.Qh8#
    b_var2 = b.copy()
    w1 = n1.add_variation(b_var2.parse_san("Nxg5"), comment="Capturing the knight also leads to immediate mate. [%csl Gg5]")
    b_var2.push(w1.move)
    w2 = w1.add_main_variation(b_var2.parse_san("Qh8#"), comment="Checkmate on the back rank. [%csl Gh8][%cal Wh5h8]")

    # Mainline: 1...Bxg5 2.Bxg6!
    n2 = n1.add_main_variation(b.parse_san("Bxg5"), comment="Black captures the knight to eliminate the mating net. [%csl Gg5]")
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Bxg6"), comment="A second sacrifice offer which Black cannot accept due to rapid mate. [%csl Gg6,Gh7][%cal Wd3g6]")
    b.push(n3.move)
    n4 = n3.add_main_variation(b.parse_san("f6"))
    b.push(n4.move)
    n5 = n4.add_main_variation(b.parse_san("f4"), comment="White recovers the piece and keeps up the relentless assault. [%csl Gf4,Gg5][%cal Wf4g5]")
    b.push(n5.move)
    n6 = n5.add_main_variation(b.parse_san("Qg7"))
    b.push(n6.move)
    n7 = n6.add_main_variation(b.parse_san("fxg5"))
    b.push(n7.move)
    n8 = n7.add_main_variation(b.parse_san("Nxg5"))
    b.push(n8.move)
    n9 = n8.add_main_variation(b.parse_san("h4"), comment="Dislodging the knight. [%csl Gh4,Gg5]")
    b.push(n9.move)
    n10 = n9.add_main_variation(b.parse_san("Ne4"))
    b.push(n10.move)
    n11 = n10.add_main_variation(b.parse_san("Bxe4"))
    b.push(n11.move)
    n12 = n11.add_main_variation(b.parse_san("dxe4"))
    b.push(n12.move)
    n13 = n12.add_main_variation(b.parse_san("Rf4"), comment="Preparing decisive rook infiltration, leaving Black with no defense against the threats. [%csl Gf4,Gg4][%cal Wf4g4]")
    games.append(g)

    # -------------------------------------------------------------
    # 2.13 Blackburne's Mate Variation (Diagram 2-13)
    # -------------------------------------------------------------
    fen_2_13 = "3b1rk1/p1q2p1p/bp2pnp1/4NnN1/2P5/7Q/PB3PPP/1BR3K1 w - - 0 1"
    g = create_game({
        "Event": "Mating Motifs 2 - Blackburne's Mate in Action",
        "Site": "US Open",
        "Date": "1992.??.??",
        "Round": "2.13",
        "White": "M. Olesen",
        "Black": "W. Buehl",
        "Result": "1-0",
        "FEN": fen_2_13,
        "SetUp": "1",
        "Section": "Theory",
        "Topic": "Blackburne's mate"
    }, fen_2_13,
    "Position given as a starting diagram.\n\nAnother variation demonstrating the lethal power of the bishops aiming at the kingside. [%csl Gh7,Gg4,Gh5][%cal Wg5g4,Wh3h5,Wb1h7]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Ng4"), comment="Uncovering an attack on the kingside while vacating key lines. [%csl Gg4,Gf6][%cal Wg4f6]")
    b.push(n1.move)

    # Variation: 1...Nxg4 2.Qxh7#
    b_var = b.copy()
    v1 = n1.add_variation(b_var.parse_san("Nxg4"), comment="Capturing the knight permits immediate checkmate. [%csl Gg4]")
    b_var.push(v1.move)
    v2 = v1.add_main_variation(b_var.parse_san("Qxh7#"), comment="Checkmate delivered on h7. [%csl Gh7][%cal Wh3h7]")

    # Main line: 1...Nh5 2.Qxh5!! gxh5 3.Nh6+! Nxh6 4.Bxh7#
    n2 = n1.add_main_variation(b.parse_san("Nh5"), comment="Black attempts to block the battery with the knight. [%csl Gh5]")
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Qxh5"), comment="The stunning queen sacrifice dismantles Black's remaining guard. [%csl Gh5,Gh7][%cal Wh3h5]")
    b.push(n3.move)
    n4 = n3.add_main_variation(b.parse_san("gxh5"))
    b.push(n4.move)
    n5 = n4.add_main_variation(b.parse_san("Nh6+"), comment="Check from the second knight leaves Black no escape. [%csl Gh6,Gg8][%cal We5h6]")
    b.push(n5.move)
    n6 = n5.add_main_variation(b.parse_san("Nxh6"), comment="Black is forced to capture the checking piece. [%csl Gh6]")
    b.push(n6.move)
    n7 = n6.add_main_variation(b.parse_san("Bxh7#"), comment="The light-squared bishop strikes the final blow in classic Blackburne style. [%csl Gh7,Gg8][%cal Wb1h7]")
    games.append(g)

    # -------------------------------------------------------------
    # 2.14 Pillsbury's Mate (Diagram 2-14)
    # -------------------------------------------------------------
    fen_2_14 = "r4rk1/p1pn1p1p/1p3p1B/8/3P4/4P3/PP3PqP/R2QK2R w KQ - 0 1"
    g = create_game({
        "Event": "Mating Motifs 2 - Pillsbury's Mate",
        "Site": "London",
        "Date": "1899.??.??",
        "Round": "2.14",
        "White": "H. Pillsbury",
        "Black": "F. Lee",
        "Result": "1-0",
        "FEN": fen_2_14,
        "SetUp": "1",
        "Section": "Theory",
        "Topic": "Pillsbury's mate"
    }, fen_2_14,
    "Position given as a starting diagram.\n\nPillsbury's mate: In this motif, exploiting the combined force of bishop and rook along an open file proves decisive. [%csl Gg1,Gg7,Gg8][%cal Wh1g1,Wh6g7]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Qf3"), comment="Offering the queen sacrifice to seize immediate control of the critical file with tempo. [%csl Gf3,Gg2][%cal Wd1f3]")
    b.push(n1.move)

    # Variation: 1...Qg6
    b_var = b.copy()
    v1 = n1.add_variation(b_var.parse_san("Qg6"), comment="Declining the sacrifice does not stave off material loss. [%csl Gg6]")
    b_var.push(v1.move)
    v2 = v1.add_main_variation(b_var.parse_san("Bxf8"))
    b_var.push(v2.move)
    v3 = v2.add_main_variation(b_var.parse_san("Rxf8"))
    b_var.push(v3.move)
    v4 = v3.add_main_variation(b_var.parse_san("O-O-O"), comment="White maintains overwhelming advantage. [%csl Gc1]")

    # Main line: 1...Qxf3 2.Rg1+ Kh8 3.Bg7+ Kg8 4.Bxf6+ Qg4 5.Rxg4#
    n2 = n1.add_main_variation(b.parse_san("Qxf3"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Rg1+"), comment="The rook steps onto the open g-file with check. [%csl Gg1,Gg8][%cal Wh1g1]")
    b.push(n3.move)
    n4 = n3.add_main_variation(b.parse_san("Kh8"))
    b.push(n4.move)
    n5 = n4.add_main_variation(b.parse_san("Bg7+"), comment="The bishop delivers the discovered windmill check. [%csl Gg7,Gh8][%cal Wh6g7]")
    b.push(n5.move)
    n6 = n5.add_main_variation(b.parse_san("Kg8"))
    b.push(n6.move)
    n7 = n6.add_main_variation(b.parse_san("Bxf6+"), comment="Discovered check leaves Black only a futile interposition. [%csl Gf6,Gg8][%cal Wg1g8]")
    b.push(n7.move)
    n8 = n7.add_main_variation(b.parse_san("Qg4"))
    b.push(n8.move)
    n9 = n8.add_main_variation(b.parse_san("Rxg4#"), comment="Pillsbury's mate completed. [%csl Gg4,Gg8][%cal Wg1g4]")
    games.append(g)

    # -------------------------------------------------------------
    # 2.15 Pillsbury Theme in Tactical Defense (Diagram 2-15)
    # -------------------------------------------------------------
    fen_2_15 = "r4rk1/2p1qpp1/p1p5/2Ppn2b/2PQ1N1p/4P3/PB3PPP/R4RK1 b - - 0 1"
    g = create_game({
        "Event": "Mating Motifs 2 - Pillsbury Theme in Tactical Defense",
        "Site": "Leningrad",
        "Date": "1934.??.??",
        "Round": "2.15",
        "White": "M. Euwe",
        "Black": "P. Romanovsky",
        "Result": "0-1",
        "FEN": fen_2_15,
        "SetUp": "1",
        "Section": "Theory",
        "Topic": "Pillsbury's mate"
    }, fen_2_15,
    "Position given as a starting diagram.\n\nSometimes tactical combinations based on mating motifs do not lead directly to mate, but force a decisive gain of material. [%csl Gf3,Gg2,Gh3][%cal We5f3,We7g5]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Nf3+"), comment="Sacrificing the knight rips apart White's pawn fortress. [%csl Gf3,Gg1][%cal We5f3]")
    b.push(n1.move)
    n2 = n1.add_main_variation(b.parse_san("gxf3"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Qg5+"), comment="Checking along the vulnerable diagonal. [%csl Gg5,Gg1][%cal We7g5]")
    b.push(n3.move)

    # Variation: 3.Kh1 Bxf3#
    b_var = b.copy()
    v1 = n3.add_variation(b_var.parse_san("Kh1"), comment="Retreating into the corner runs into an immediate mate. [%csl Gh1]")
    b_var.push(v1.move)
    v2 = v1.add_main_variation(b_var.parse_san("Bxf3#"), comment="The dark-squared bishop delivers checkmate. [%csl Gf3,Gh1][%cal Wh5f3]")

    # Main line: 3.Ng2 h3 4.Qxg7+ Qxg7 5.Bxg7 hxg2
    n4 = n3.add_main_variation(b.parse_san("Ng2"), comment="Blocking the check with the knight. [%csl Gg2]")
    b.push(n4.move)
    n5 = n4.add_main_variation(b.parse_san("h3"), comment="Attacking the pinned knight with the advanced pawn. [%csl Gh3,Gg2][%cal Wh4h3]")
    b.push(n5.move)
    n6 = n5.add_main_variation(b.parse_san("Qxg7+"), comment="White gives up the queen to slow the attack. [%csl Gg7]")
    b.push(n6.move)
    n7 = n6.add_main_variation(b.parse_san("Qxg7"))
    b.push(n7.move)
    n8 = n7.add_main_variation(b.parse_san("Bxg7"))
    b.push(n8.move)
    n9 = n8.add_main_variation(b.parse_san("hxg2"), comment="Black emerges with a decisive material plus and easily wins. [%csl Gg2]")
    games.append(g)

    # -------------------------------------------------------------
    # 2.21 Exercise 2-1 (Koschtenko vs Lerner)
    # -------------------------------------------------------------
    fen_ex1 = "r1b2rk1/p1p2p1p/2p1pB2/8/3P4/P7/1PP2PqP/R2QK2R w - - 0 1"
    g = create_game({
        "Event": "Mating Motifs 2 - Exercise 01",
        "Site": "USSR",
        "Date": "1962.??.??",
        "Round": "2.21",
        "White": "Koschtenko",
        "Black": "Lerner",
        "Result": "1-0",
        "FEN": fen_ex1,
        "SetUp": "1",
        "Section": "Exercises",
        "Topic": "Pillsbury's mate"
    }, fen_ex1,
    "Position given as a starting diagram.\n\nTest Exercise 2-1 (*): White to move. Find the decisive mating motif. [%csl Gf3,Gg1,Gf6][%cal Wd1f3,Wa1g1]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Qf3"), comment="Offering the queen sacrifice seizes control of the vital file. Award 1 point. [%csl Gf3,Gg1][%cal Wd1f3]")
    b.push(n1.move)

    # Defense: 1...Qg6
    b_var = b.copy()
    v1 = n1.add_variation(b_var.parse_san("Qg6"), comment="A more stubborn try, but White refutes it systematically. [%csl Gg6]")
    b_var.push(v1.move)
    v2 = v1.add_main_variation(b_var.parse_san("Kd2"))
    b_var.push(v2.move)
    v3 = v2.add_main_variation(b_var.parse_san("Qh6+"))
    b_var.push(v3.move)
    v4 = v3.add_main_variation(b_var.parse_san("Kc3"))
    b_var.push(v4.move)
    v5 = v4.add_main_variation(b_var.parse_san("Re8"))
    b_var.push(v5.move)
    v6 = v5.add_main_variation(b_var.parse_san("Rhg1+"))
    b_var.push(v6.move)
    v7 = v6.add_main_variation(b_var.parse_san("Kf8"))
    b_var.push(v7.move)
    v8 = v7.add_main_variation(b_var.parse_san("Bg7+"))
    b_var.push(v8.move)
    v9 = v8.add_main_variation(b_var.parse_san("Qxg7"))
    b_var.push(v9.move)
    v10 = v9.add_main_variation(b_var.parse_san("Rxg7"))
    b_var.push(v10.move)
    v11 = v10.add_main_variation(b_var.parse_san("Kxg7"))
    b_var.push(v11.move)
    v12 = v11.add_main_variation(b_var.parse_san("Qxc6"), comment="White remains completely winning with decisive material superiority. [%csl Gc6]")

    # Main line: 1...Qxf3 2.Rg1+
    n2 = n1.add_main_variation(b.parse_san("Qxf3"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Rg1+"), comment="Check along the open file forces mate. 1-0. [%csl Gg1,Gg8][%cal Wa1g1]")
    games.append(g)

    # -------------------------------------------------------------
    # 2.22 Exercise 2-2 (Kynoch vs Jamieson)
    # -------------------------------------------------------------
    fen_ex2 = "rn3r1k/ppp3pp/8/4bP1Q/2BqN3/8/PP3p1P/2R2K1R w - - 0 1"
    g = create_game({
        "Event": "Mating Motifs 2 - Exercise 02",
        "Site": "Scotland",
        "Date": "1994.??.??",
        "Round": "2.22",
        "White": "R. Kynoch",
        "Black": "I. Jamieson",
        "Result": "1-0",
        "FEN": fen_ex2,
        "SetUp": "1",
        "Section": "Exercises",
        "Topic": "Greco's mate"
    }, fen_ex2,
    "Position given as a starting diagram.\n\nTest Exercise 2-2 (*): White to move. Exploit Greco's motif. [%csl Gg5,Gg6,Gh7][%cal We4g5,Wh5g6]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Ng5"), comment="The knight leaps into the attack, threatening immediate mate on the h-file. [%csl Gg5,Gh7][%cal Wg5h7,Wh5h7]")
    b.push(n1.move)
    n2 = n1.add_main_variation(b.parse_san("h6"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Qg6"), comment="The decisive queen intrusion. Black is completely lost in all lines. Award 1 point. [%csl Gg6,Gh7][%cal Wg6h7]")
    b.push(n3.move)

    # Sub-variation: 2...hxg5 3.Qh5#
    b_var = b.copy()
    v1 = n3.add_variation(b_var.parse_san("hxg5"), comment="Capturing the knight allows immediate mate. [%csl Gg5]")
    b_var.push(v1.move)
    v2 = v1.add_main_variation(b_var.parse_san("Qh5#"), comment="Checkmate on the h-file. [%csl Gh5,Gh8][%cal Wg6h5]")

    # Sub-variation: 2...Qxc4+ 3.Rxc4 hxg5 4.h4
    b_var2 = b.copy()
    w1 = n3.add_variation(b_var2.parse_san("Qxc4+"), comment="Desperation check. [%csl Gc4]")
    b_var2.push(w1.move)
    w2 = w1.add_main_variation(b_var2.parse_san("Rxc4"))
    b_var2.push(w2.move)
    w3 = w2.add_main_variation(b_var2.parse_san("hxg5"))
    b_var2.push(w3.move)
    w4 = w3.add_main_variation(b_var2.parse_san("h4"), comment="White remains completely winning. [%csl Gh4]")
    games.append(g)

    # -------------------------------------------------------------
    # 2.23 Exercise 2-3 (Kabatianski vs Atlas)
    # -------------------------------------------------------------
    fen_ex3 = "1q1r1r2/1bb2pk1/pN1pp3/4n1p1/1PPQP3/1N2BPp1/P5P1/2RR1B1K b - - 0 1"
    g = create_game({
        "Event": "Mating Motifs 2 - Exercise 03",
        "Site": "Roslavl",
        "Date": "1989.??.??",
        "Round": "2.23",
        "White": "A. Kabatianski",
        "Black": "R. Atlas",
        "Result": "0-1",
        "FEN": fen_ex3,
        "SetUp": "1",
        "Section": "Exercises",
        "Topic": "Damiano's mate"
    }, fen_ex3,
    "Position given as a starting diagram.\n\nTest Exercise 2-3 (*): Black to move. Spot the forced Damiano mating sequence. [%csl Gh8,Gh1,Gh2][%cal Wf8h8,Wd8h8]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Rh8+"), comment="The heavy artillery arrives on the open file. [%csl Gh8,Gh1][%cal Wf8h8]")
    b.push(n1.move)
    n2 = n1.add_main_variation(b.parse_san("Kg1"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Rh1+"), comment="The first deflection sacrifice. White resigned in view of the forced mate. Award 1 point. [%csl Gh1][%cal Wh8h1]")
    b.push(n3.move)
    n4 = n3.add_main_variation(b.parse_san("Kxh1"))
    b.push(n4.move)
    n5 = n4.add_main_variation(b.parse_san("Rh8+"), comment="The second rook enters. [%csl Gh8,Gh1][%cal Wd8h8]")
    b.push(n5.move)
    n6 = n5.add_main_variation(b.parse_san("Kg1"))
    b.push(n6.move)
    n7 = n6.add_main_variation(b.parse_san("Rh1+"), comment="Second deflection rook sacrifice. [%csl Gh1][%cal Wh8h1]")
    b.push(n7.move)
    n8 = n7.add_main_variation(b.parse_san("Kxh1"))
    b.push(n8.move)
    n9 = n8.add_main_variation(b.parse_san("Qh8+"), comment="The queen delivers the check. [%csl Gh8,Gh1][%cal Wb8h8]")
    b.push(n9.move)
    n10 = n9.add_main_variation(b.parse_san("Kg1"))
    b.push(n10.move)
    n11 = n10.add_main_variation(b.parse_san("Qh2#"), comment="Checkmate in pure Damiano style. [%csl Gh2,Gg3][%cal Wh8h2]")
    games.append(g)

    # -------------------------------------------------------------
    # 2.24 Exercise 2-4 (Bronstein vs Keres)
    # -------------------------------------------------------------
    fen_ex4 = "r4r1k/5p1p/p2p1Pp1/2p3Q1/q1P1P3/7P/1P4P1/1R3R1K w - - 0 1"
    g = create_game({
        "Event": "Mating Motifs 2 - Exercise 04",
        "Site": "Budapest",
        "Date": "1950.??.??",
        "Round": "2.24",
        "White": "D. Bronstein",
        "Black": "P. Keres",
        "Result": "1-0",
        "FEN": fen_ex4,
        "SetUp": "1",
        "Section": "Exercises",
        "Topic": "Lolli's mate"
    }, fen_ex4,
    "Position given as a starting diagram.\n\nTest Exercise 2-4 (***): White to move. Execute the Lolli breakthrough accurately. [%csl Gf4,Gh4,Gh6][%cal Wf1f4,Wf4h4,Wg5h6]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Rf4"), comment="The crucial preparatory lift along the fourth rank. Award 1 point. [%csl Gf4,Gh4][%cal Wf1f4,Wf4h4]")
    b.push(n1.move)

    # Sub-variation: 1...Rg8 2.Rh4
    b_var = b.copy()
    v1 = n1.add_variation(b_var.parse_san("Rg8"), comment="Defensive rook slide. [%csl Gg8]")
    b_var.push(v1.move)
    v2 = v1.add_main_variation(b_var.parse_san("Rh4"), comment="Threatening the decisive sacrifice followed by mate on the h-file. Award 1 bonus point for finding this variation. [%csl Gh4,Gh7][%cal Wh4h7]")

    # Main line: 1...Qc2 2.Qh6!!
    n2 = n1.add_main_variation(b.parse_san("Qc2"), comment="The best practical defense, attempting counterplay against the first rank. [%csl Gc2]")
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Qh6"), comment="The brilliant quiet move seals Black's fate. Award 1 point. [%csl Gh6,Gg7][%cal Wh6g7]")
    b.push(n3.move)
    n4 = n3.add_main_variation(b.parse_san("Qxb1+"))
    b.push(n4.move)
    n5 = n4.add_main_variation(b.parse_san("Kh2"))
    b.push(n5.move)
    n6 = n5.add_main_variation(b.parse_san("Rg8"))
    b.push(n6.move)
    n7 = n6.add_main_variation(b.parse_san("Qxh7+"), comment="The queen sacrifice shatters the barrier. [%csl Gh7,Gh8][%cal Wh6h7]")
    b.push(n7.move)
    n8 = n7.add_main_variation(b.parse_san("Kxh7"))
    b.push(n8.move)
    n9 = n8.add_main_variation(b.parse_san("Rh4#"), comment="Lolli's rook mate delivered. Total 3 points. [%csl Gh4,Gh7][%cal Wf4h4]")
    games.append(g)

    # -------------------------------------------------------------
    # 2.25 Exercise 2-5 (Swinarjow vs Jakobjanz)
    # -------------------------------------------------------------
    fen_ex5 = "1rb1nrk1/5p1p/p1q1p1p1/1pbp2N1/2P2P2/PP1BP3/1B4PP/1R1QK2R w K - 0 1"
    g = create_game({
        "Event": "Mating Motifs 2 - Exercise 05",
        "Site": "Zchakaja",
        "Date": "1982.??.??",
        "Round": "2.25",
        "White": "Swinarjow",
        "Black": "Jakobjanz",
        "Result": "1-0",
        "FEN": fen_ex5,
        "SetUp": "1",
        "Section": "Exercises",
        "Topic": "Blackburne's mate"
    }, fen_ex5,
    "Position given as a starting diagram.\n\nTest Exercise 2-5 (*): White to move. Find the Blackburne mating pattern. [%csl Gh5,Gh7][%cal Wd1h5,Wd3h7]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Qh5"), comment="White unleashes the decisive queen sacrifice. Award 1 point. [%csl Gh5,Gh7][%cal Wd1h5]")
    b.push(n1.move)

    # Variation: 1...Nf6
    b_var = b.copy()
    v1 = n1.add_variation(b_var.parse_san("Nf6"), comment="Interposing the knight fails to prevent collapse. [%csl Gf6]")
    b_var.push(v1.move)
    v2 = v1.add_main_variation(b_var.parse_san("Bxf6"), comment="White remains completely winning. [%csl Gf6]")

    # Variation: 1...h6
    b_var2 = b.copy()
    w1 = n1.add_variation(b_var2.parse_san("h6"))
    b_var2.push(w1.move)
    w2 = w1.add_main_variation(b_var2.parse_san("Qxh6"), comment="White crashes through with checkmate imminent. [%csl Gh6]")

    # Main line: 1...gxh5 2.Bxh7#
    n2 = n1.add_main_variation(b.parse_san("gxh5"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Bxh7#"), comment="Blackburne's mate executed by the coordinated bishop pair. [%csl Gh7,Gg8][%cal Wd3h7,Wb2a1]")
    games.append(g)

    # -------------------------------------------------------------
    # 2.26 Exercise 2-6 (Gaensmantel vs Eff)
    # -------------------------------------------------------------
    fen_ex6 = "r1bq1rk1/pp1pb1p1/2n1p3/4P1P1/3P4/2P5/P4PP1/R1BQK2R w KQ - 0 1"
    g = create_game({
        "Event": "Mating Motifs 2 - Exercise 06",
        "Site": "Eppingen",
        "Date": "1988.??.??",
        "Round": "2.26",
        "White": "A. Gaensmantel",
        "Black": "W. Eff",
        "Result": "1-0",
        "FEN": fen_ex6,
        "SetUp": "1",
        "Section": "Exercises",
        "Topic": "Damiano's mate"
    }, fen_ex6,
    "Position given as a starting diagram.\n\nTest Exercise 2-6 (**): White to move. Calculate the forced Damiano mating sequence. [%csl Gh8,Gh5,Gg6][%cal Wh1h8,Wd1h5]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Rh8+"), comment="The devastating rook sacrifice breaches all defenses. Award 2 points. [%csl Gh8,Gg8][%cal Wh1h8]")
    b.push(n1.move)
    n2 = n1.add_main_variation(b.parse_san("Kxh8"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Qh5+"), comment="The queen arrives with check. [%csl Gh5,Gh8][%cal Wd1h5]")
    b.push(n3.move)
    n4 = n3.add_main_variation(b.parse_san("Kg8"))
    b.push(n4.move)
    n5 = n4.add_main_variation(b.parse_san("g6"), comment="The advanced pawn wedge seals the king's fate. [%csl Gg6,Gh7][%cal Wh5h7]")
    b.push(n5.move)
    n6 = n5.add_main_variation(b.parse_san("Rf5"), comment="Desperation defense trying to give the king an exit. [%csl Gf5]")
    b.push(n6.move)
    n7 = n6.add_main_variation(b.parse_san("Qh7+"))
    b.push(n7.move)
    n8 = n7.add_main_variation(b.parse_san("Kf8"))
    b.push(n8.move)
    n9 = n8.add_main_variation(b.parse_san("Qh8#"), comment="Checkmate in pure Damiano style. [%csl Gh8,Gf8][%cal Wh7h8]")
    games.append(g)

    # -------------------------------------------------------------
    # 2.27 Exercise 2-7 (Spatz vs Lund)
    # -------------------------------------------------------------
    fen_ex7 = "r1bqk2r/ppp1nppp/2np4/2b1p3/2B1P3/2NP1N2/PPP2PPP/R1BQK2R w KQkq - 0 1"
    g = create_game({
        "Event": "Mating Motifs 2 - Exercise 07",
        "Site": "Bavaria",
        "Date": "1989.??.??",
        "Round": "2.27",
        "White": "H. Spatz",
        "Black": "A. Lund",
        "Result": "1-0",
        "FEN": fen_ex7,
        "SetUp": "1",
        "Section": "Exercises",
        "Topic": "Greco's mate"
    }, fen_ex7,
    "Position given as a starting diagram.\n\nTest Exercise 2-7 (*): White to move. Exploit the vulnerable f7 square. [%csl Gg5,Gf7,Gh5][%cal Wf3g5,Wd1h5]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Ng5"), comment="White initiates the assault against the f7 weakness. Award 1 point. [%csl Gg5,Gf7][%cal Wf3g5]")
    b.push(n1.move)
    n2 = n1.add_main_variation(b.parse_san("O-O"), comment="Castling immediately leads to a lost position. [%csl Gg8]")
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Qh5"), comment="Double attack against f7 and h7. [%csl Gh5,Gf7,Gh7][%cal Wh5h7,Wh5f7]")
    b.push(n3.move)
    n4 = n3.add_main_variation(b.parse_san("h6"))
    b.push(n4.move)
    n5 = n4.add_main_variation(b.parse_san("Nxf7"), comment="Breaching the shield. [%csl Gf7,Gf6]")
    b.push(n5.move)
    n6 = n5.add_main_variation(b.parse_san("Bxf2+"))
    b.push(n6.move)
    n7 = n6.add_main_variation(b.parse_san("Kd1"), comment="King calmly steps aside. White remains completely winning. [%csl Gd1]")
    games.append(g)

    # -------------------------------------------------------------
    # 2.28 Exercise 2-8 (Johelsson vs Belawenez)
    # -------------------------------------------------------------
    fen_ex8 = "6k1/1b5p/pp1pPqp1/2p1r3/8/8/PPQ2PPP/3R1RK1 b - - 0 1"
    g = create_game({
        "Event": "Mating Motifs 2 - Exercise 08",
        "Site": "Correspondence Olympiad",
        "Date": "1979.??.??",
        "Round": "2.28",
        "White": "Johelsson",
        "Black": "Belawenez",
        "Result": "0-1",
        "FEN": fen_ex8,
        "SetUp": "1",
        "Section": "Exercises",
        "Topic": "Pillsbury's mate"
    }, fen_ex8,
    "Position given as a starting diagram.\n\nTest Exercise 2-8 (**): Black to move. Find the decisive Pillsbury queen sacrifice. [%csl Gf3,Gg2,Gg5][%cal Wf6f3,We5g5]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Qf3"), comment="The queen sacrifice shatters White's defense. Award 2 points. [%csl Gf3,Gg2][%cal Wf6f3]")
    b.push(n1.move)
    n2 = n1.add_main_variation(b.parse_san("gxf3"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Rg5+"), comment="Checking along the open g-file. [%csl Gg5,Gg1][%cal We5g5]")
    b.push(n3.move)
    n4 = n3.add_main_variation(b.parse_san("Kh1"))
    b.push(n4.move)
    n5 = n4.add_main_variation(b.parse_san("Bxf3#"), comment="Pillsbury's checkmate delivered by the bishop along the long diagonal. [%csl Gf3,Gh1][%cal Wb7f3]")
    games.append(g)

    # -------------------------------------------------------------
    # 2.29 Exercise 2-9 (Svedenborg vs Berglund)
    # -------------------------------------------------------------
    fen_ex9 = "r1bq1rk1/ppn3bp/2p1p1p1/3pN1Nn/P2P1P1P/3B4/1PP3P1/R1BQK2R w - - 0 1"
    g = create_game({
        "Event": "Mating Motifs 2 - Exercise 09",
        "Site": "Norway",
        "Date": "1992.??.??",
        "Round": "2.29",
        "White": "P. Svedenborg",
        "Black": "A. Berglund",
        "Result": "1-0",
        "FEN": fen_ex9,
        "SetUp": "1",
        "Section": "Exercises",
        "Topic": "Blackburne's mate"
    }, fen_ex9,
    "Position given as a starting diagram.\n\nTest Exercise 2-9 (**): White to move. Execute Blackburne's mate forcefully. [%csl Gh5,Gh7,Gg6][%cal Wd1h5,Wd3h7]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Qxh5"), comment="The decisive queen sacrifice forces checkmate. Award 2 points. [%csl Gh5,Gh7][%cal Wd1h5]")
    b.push(n1.move)

    # Variation: 1...Bxe5 2.Qxh7#
    b_var = b.copy()
    v1 = n1.add_variation(b_var.parse_san("Bxe5"), comment="Eliminating the knight allows direct mate. [%csl Ge5]")
    b_var.push(v1.move)
    v2 = v1.add_main_variation(b_var.parse_san("Qxh7#"), comment="Mate on h7. [%csl Gh7]")

    # Variation: 1...h6 2.Qxg6
    b_var2 = b.copy()
    w1 = n1.add_variation(b_var2.parse_san("h6"))
    b_var2.push(w1.move)
    w2 = w1.add_main_variation(b_var2.parse_san("Qxg6"), comment="White remains completely winning. [%csl Gg6]")

    # Main line: 1...gxh5 2.Bxh7+ Kh8 3.Ng6#
    n2 = n1.add_main_variation(b.parse_san("gxh5"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Bxh7+"), comment="Check with the bishop forces the king into the corner. [%csl Gh7,Gh8][%cal Wd3h7]")
    b.push(n3.move)
    n4 = n3.add_main_variation(b.parse_san("Kh8"))
    b.push(n4.move)
    n5 = n4.add_main_variation(b.parse_san("Ng6#"), comment="Blackburne's checkmate delivered. [%csl Gg6,Gh8][%cal We5g6]")
    games.append(g)

    # -------------------------------------------------------------
    # 2.30 Exercise 2-10 (Buckley vs N.N.)
    # -------------------------------------------------------------
    fen_ex10 = "r2qkb1r/pp2nppp/3p4/2pNp1B1/2BnP1b1/3P1N2/PPP2PPP/R2QK2R w KQkq - 0 1"
    g = create_game({
        "Event": "Mating Motifs 2 - Exercise 10",
        "Site": "London",
        "Date": "1840.??.??",
        "Round": "2.30",
        "White": "G. Buckley",
        "Black": "N.N.",
        "Result": "1-0",
        "FEN": fen_ex10,
        "SetUp": "1",
        "Section": "Exercises",
        "Topic": "Legal's mate"
    }, fen_ex10,
    "Position given as a starting diagram.\n\nTest Exercise 2-10 (**): White to move. Find the Legal combination. [%csl Ge5,Gf6,Gf7][%cal Wf3e5,Wd5f6,Wc4f7]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Nxe5"), comment="White executes the unpinning sacrifice. Award 2 points. [%csl Ge5,Gg4][%cal Wf3e5]")
    b.push(n1.move)

    # Alternative try: 1.Nxd4! also wins
    b_var = g.board()
    v1 = g.add_variation(b_var.parse_san("Nxd4"), comment="Equally good is this piece sacrifice. Award 2 points. [%csl Gd4]")
    b_var.push(v1.move)
    v2 = v1.add_main_variation(b_var.parse_san("Bxd1"))
    b_var.push(v2.move)
    v3 = v2.add_main_variation(b_var.parse_san("Bb5+"))
    b_var.push(v3.move)
    v4 = v3.add_main_variation(b_var.parse_san("Qd7"))
    b_var.push(v4.move)
    v5 = v4.add_main_variation(b_var.parse_san("Bxd7+"))
    b_var.push(v5.move)
    v6 = v5.add_main_variation(b_var.parse_san("Kxd7"))
    b_var.push(v6.move)
    v7 = v6.add_main_variation(b_var.parse_san("Bxe7"))
    b_var.push(v7.move)
    v8 = v7.add_main_variation(b_var.parse_san("Bxe7"))
    b_var.push(v8.move)
    v9 = v8.add_main_variation(b_var.parse_san("Nf5"), comment="White remains a clean piece ahead. [%csl Gf5]")

    # Main line: 1...Bxd1 2.Nf6+! gxf6 3.Bxf7#
    n2 = n1.add_main_variation(b.parse_san("Bxd1"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Nf6+"), comment="Decisive deflection check. [%csl Gf6,Ge8][%cal Wd5f6]")
    b.push(n3.move)
    n4 = n3.add_main_variation(b.parse_san("gxf6"))
    b.push(n4.move)
    n5 = n4.add_main_variation(b.parse_san("Bxf7#"), comment="Legal's mate completed. [%csl Gf7,Ge8][%cal Wc4f7]")
    games.append(g)

    # -------------------------------------------------------------
    # 2.31 Exercise 2-11 (Jirovsky vs Adamek)
    # -------------------------------------------------------------
    fen_ex11 = "r1bq2rk/5p1p/2np1PpQ/pnp1p3/1p2P2N/2PP2P1/PP4BP/R2N1RK1 w - - 0 1"
    g = create_game({
        "Event": "Mating Motifs 2 - Exercise 11",
        "Site": "Mlada Boleslav",
        "Date": "1992.??.??",
        "Round": "2.31",
        "White": "P. Jirovsky",
        "Black": "Z. Adamek",
        "Result": "1-0",
        "FEN": fen_ex11,
        "SetUp": "1",
        "Section": "Exercises",
        "Topic": "Lolli's mate"
    }, fen_ex11,
    "Position given as a starting diagram.\n\nTest Exercise 2-11 (**): White to move. Find the Lolli combination. [%csl Gf3,Gg5,Gf7][%cal Wh4f3,Wf3g5]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Nf3"), comment="The knight moves to re-route decisively toward the kingside. Award 1 point. [%csl Gf3,Gg5][%cal Wh4f3]")
    b.push(n1.move)

    # Defense: 1...g5
    b_var = b.copy()
    v1 = n1.add_variation(b_var.parse_san("g5"), comment="Tougher resistance. [%csl Gg5]")
    b_var.push(v1.move)
    v2 = v1.add_main_variation(b_var.parse_san("Nxg5"))
    b_var.push(v2.move)
    v3 = v2.add_main_variation(b_var.parse_san("Rxg5"))
    b_var.push(v3.move)
    v4 = v3.add_main_variation(b_var.parse_san("Qxg5"), comment="White remains completely winning. [%csl Gg5]")

    # Main line: 1...Qf8 2.Ng5!!
    n2 = n1.add_main_variation(b.parse_san("Qf8"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Ng5"), comment="Black resigned due to forced mate. Award 1 point (total 2 points). [%csl Gg5,Gf7][%cal Wf3g5]")
    b.push(n3.move)
    n4 = n3.add_main_variation(b.parse_san("Qxh6"))
    b.push(n4.move)
    n5 = n4.add_main_variation(b.parse_san("Nxf7#"), comment="Lolli's checkmate delivered. [%csl Gf7,Gh8][%cal Wg5f7]")
    games.append(g)

    # -------------------------------------------------------------
    # 2.32 Exercise 2-12 (Horwitz vs Bledow)
    # -------------------------------------------------------------
    fen_ex12 = "r1bn1rk1/ppp1q1pp/1b1p1n2/3Pp1B1/4N2N/2P4P/PP2BPP1/R2QK2R b KQ - 0 1"
    g = create_game({
        "Event": "Mating Motifs 2 - Exercise 12",
        "Site": "Berlin",
        "Date": "1837.??.??",
        "Round": "2.32",
        "White": "B. Horwitz",
        "Black": "L. Bledow",
        "Result": "0-1",
        "FEN": fen_ex12,
        "SetUp": "1",
        "Section": "Exercises",
        "Topic": "Legal's mate"
    }, fen_ex12,
    "Position given as a starting diagram.\n\nTest Exercise 2-12 (**): Black to move. Unpin with decisive effect. [%csl Ge4,Gf2,Gg3][%cal Wf6e4,Wb6f2,We4g3]")
    
    b = g.board()
    n1 = g.add_main_variation(b.parse_san("Nxe4"), comment="The unpinning sacrifice turns the tables decisively. Award 2 points. [%csl Ge4,Gg5][%cal Wf6e4]")
    b.push(n1.move)
    n2 = n1.add_main_variation(b.parse_san("Bxe7"))
    b.push(n2.move)
    n3 = n2.add_main_variation(b.parse_san("Bxf2+"), comment="Check forces the king into the open. [%csl Gf2,Ge1][%cal Wb6f2]")
    b.push(n3.move)
    n4 = n3.add_main_variation(b.parse_san("Kf1"))
    b.push(n4.move)
    n5 = n4.add_main_variation(b.parse_san("Ng3#"), comment="Checkmate delivered in Legal style. [%csl Gg3,Gf1][%cal We4g3]")
    games.append(g)

    return games

def main():
    games = build_all_games()
    print(f"Total games constructed: {len(games)}")
    
    os.makedirs(os.path.dirname(OUTPUT_PGN), exist_ok=True)
    os.makedirs(os.path.dirname(OUTPUT_THEORY), exist_ok=True)
    
    # Write combined PGN
    with open(OUTPUT_PGN, "w", encoding="utf-8") as f:
        exporter = chess.pgn.FileExporter(f)
        for g in games:
            g.accept(exporter)
            f.write("\n\n")

    # Write modular sub-PGNs
    theory_games = [g for g in games if g.headers.get("Section") == "Theory"]
    exercise_games = [g for g in games if g.headers.get("Section") == "Exercises"]

    with open(OUTPUT_THEORY, "w", encoding="utf-8") as f:
        exporter = chess.pgn.FileExporter(f)
        for g in theory_games:
            g.accept(exporter)
            f.write("\n\n")

    with open(OUTPUT_EXERCISES, "w", encoding="utf-8") as f:
        exporter = chess.pgn.FileExporter(f)
        for g in exercise_games:
            g.accept(exporter)
            f.write("\n\n")

    print(f"Successfully wrote {len(games)} games to {OUTPUT_PGN}")
    print(f"Successfully wrote {len(theory_games)} games to {OUTPUT_THEORY}")
    print(f"Successfully wrote {len(exercise_games)} games to {OUTPUT_EXERCISES}")

if __name__ == "__main__":
    main()
