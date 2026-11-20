#!/usr/bin/env python3
"""
tools/generate_ch11_pgn.py - Generate Chapter 11: In-Between Move PGN for Peter Giannatos's Workbook.
Strictly complies with Curriculum Standards, docs/validate_pgn.py, and WorkbookBuilder source fidelity.
PGN destination is strictly inside 'My Courses PGN Database/giannatos_workbook/'.
"""

import os
import chess
import chess.pgn

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUTPUT_PGN = os.path.join(REPO_ROOT, "My Courses PGN Database", "giannatos_workbook", "Chapter11_In_between_move.pgn")

def make_game(event, round_num, result, fen, topic, section, initial_comment, mainline_moves, sidelines=None):
    game = chess.pgn.Game()
    game.setup(chess.Board(fen))
    game.headers["Event"] = event
    game.headers["Site"] = "Charlotte, NC"
    game.headers["Date"] = "2021.??.??"
    game.headers["Round"] = round_num
    game.headers["White"] = "White"
    game.headers["Black"] = "Black"
    game.headers["Result"] = result
    game.headers["Annotator"] = "Chess Analysis"
    game.headers["Section"] = section
    game.headers["Topic"] = topic
    game.comment = initial_comment

    curr = game
    board = game.board()
    node_map = {-1: (game, game.board().copy())}

    for i, (san, cmt) in enumerate(mainline_moves):
        move = board.parse_san(san)
        curr = curr.add_main_variation(move, comment=cmt)
        board.push(move)
        node_map[i] = (curr, board.copy())

    if sidelines:
        for branch_idx, line in sidelines:
            if not line:
                continue
            parent_node, branch_board = node_map[branch_idx]
            b_var = branch_board.copy()
            var_curr = parent_node
            for j, (v_san, v_cmt) in enumerate(line):
                v_move = b_var.parse_san(v_san)
                if j == 0:
                    var_curr = var_curr.add_variation(v_move, comment=v_cmt)
                else:
                    var_curr = var_curr.add_main_variation(v_move, comment=v_cmt)
                b_var.push(v_move)

    return game

def build_all_games():
    games = []

    # 1. Theory 01 - In-Between Move Basic Concept & Guided Practice
    g1 = make_game(
        event="In-Between Move - Basic Concept",
        round_num="11.01",
        result="1-0",
        fen="r1b2rk1/pp3ppp/2N5/8/2P1p3/P1q5/1P2BPPP/R4RK1 w - - 0 1",
        topic="In-Between Move Fundamentals",
        section="Theory",
        initial_comment=(
            "An in-between move, also known by the German term 'Zwischenzug' or 'intermezzo', occurs when a player inserts an unexpected intermediate move instead of playing the anticipated continuation.\n\n"
            "In this position, Black has just captured on c3 with the queen, expecting White to recapture immediately. "
            "However, White has a powerful intermediate check that changes the evaluation entirely.\n\n"
            "Guided Practice: White to move. Find the in-between check that allows White to win a piece. [%csl Qc3,Kg8][%cal Gc6e7]"
        ),
        mainline_moves=[
            ("Ne7+", "White delivers an in-between check with the knight, forcing Black's king to move before White deals with the queen on c3. [%csl Kg8][%cal Re6e7]"),
            ("Kh8", "Black must step out of check with the king."),
            ("bxc3", "Now White safely recaptures the queen on c3. Having saved the knight with check first, White emerges a knight ahead and wins easily. Award 1 point. [%csl c3][%cal Rb2c3]")
        ]
    )
    games.append(g1)

    # 2. Exercise 01 (Book Exercise 284)
    g2 = make_game(
        event="In-Between Move - Exercise 01",
        round_num="11.21",
        result="0-1",
        fen="2r1r1k1/pb3p1p/1p4p1/N1p1pP2/P3P1P1/2P4P/1P4BP/R1bR2K1 b - - 0 1",
        topic="In-Between Move",
        section="Book Exercises",
        initial_comment=(
            "Exercise 284. Black to move.\n"
            "White's knight has captured on a5 while White's rook attacks the bishop on c1. Save the bishop with check before capturing the knight. [%csl Na5,Bc1][%cal Gc1e3,Gb6a5]"
        ),
        mainline_moves=[
            ("Be3+", "Black saves the bishop with an in-between check. [%csl Kg1][%cal Rc1e3]"),
            ("Kf1", "White's king must step out of check."),
            ("bxa5", "Black captures the knight on a5, remaining a full bishop ahead. Award 1 point. [%csl a5][%cal Rb6a5]")
        ]
    )
    games.append(g2)

    # 3. Exercise 02 (Book Exercise 285)
    g3 = make_game(
        event="In-Between Move - Exercise 02",
        round_num="11.22",
        result="0-1",
        fen="3r2k1/p2n1p1p/3Q1bp1/P1p5/2P1q3/1P2PP1P/6P1/RN3RK1 b - - 0 1",
        topic="In-Between Move",
        section="Book Exercises",
        initial_comment=(
            "Exercise 285. Black to move.\n"
            "White has attacked Black's queen with the pawn push. Deliver an in-between check to save the queen and win the corner rook. [%csl Ra1,Qe4][%cal Ge4e3,Gf6a1]"
        ),
        mainline_moves=[
            ("Qxe3+", "Black delivers an in-between check, winning a pawn and saving the queen from attack. [%csl Kg1][%cal Re4e3]"),
            ("Kh1", "White's king steps into the corner to escape check."),
            ("Bxa1", "Black captures the undefended rook on a1, securing a decisive material advantage. Award 1 point. [%csl a1][%cal Rf6a1]")
        ]
    )
    games.append(g3)

    # 4. Exercise 03 (Book Exercise 286)
    g4 = make_game(
        event="In-Between Move - Exercise 03",
        round_num="11.23",
        result="1-0",
        fen="r3kb1r/ppp2ppp/3p1q2/8/3pP1b1/2NP4/PPP1BPPP/R2QK2R w KQkq - 0 1",
        topic="In-Between Move",
        section="Book Exercises",
        initial_comment=(
            "Exercise 286. White to move.\n"
            "Black has attacked White's knight on c3 with the pawn on d4 while pinning the bishop on e2. Find an in-between attack on Black's queen. [%csl Qf6,Bg4][%cal Gc3d5,Ge2g4]"
        ),
        mainline_moves=[
            ("Nd5", "White leaps the knight forward to attack Black's queen on f6, gaining a tempo. [%csl Qf6][%cal Rc3d5]"),
            ("Qd8", "Black's queen retreats to d8 to escape the knight's attack."),
            ("Bxg4", "White captures the bishop on g4, emerging a minor piece ahead. Award 1 point. [%csl g4][%cal Re2g4]")
        ],
        sidelines=[
            (0, [
                ("Bxe2", "Trading bishops allows an in-between check from White."),
                ("Nxf6+", "White captures the queen with check before recapturing on e2."),
                ("gxf6", "Black recaptures the knight."),
                ("Qxe2", "White emerges with a decisive material advantage.")
            ])
        ]
    )
    games.append(g4)

    # 5. Exercise 04 (Book Exercise 287)
    g5 = make_game(
        event="In-Between Move - Exercise 04",
        round_num="11.24",
        result="1-0",
        fen="r3kb1r/2pqpppp/ppn2n2/1B2p3/4P1Bb/2NQPN2/PPP2PPP/R3K2R w KQkq - 0 1",
        topic="In-Between Move",
        section="Book Exercises",
        initial_comment=(
            "Exercise 287. White to move.\n"
            "White's bishop on b5 is attacked by the pawn on a6. Instead of retreating the bishop, find an aggressive in-between fork. [%csl Qd7,Nf6][%cal Gf3e5]"
        ),
        mainline_moves=[
            ("Ne5", "White leaps the knight into the center, attacking the queen on d7 while adding an attacker to the pinned knight on c6. White wins decisive material. Award 1 point. [%csl Qd7,Nc6][%cal Rf3e5]")
        ]
    )
    games.append(g5)

    # 6. Exercise 05 (Book Exercise 288)
    g6 = make_game(
        event="In-Between Move - Exercise 05",
        round_num="11.25",
        result="1-0",
        fen="r1b2rk1/pp4pp/4pn2/3p1p2/3PN3/PP1B4/RBP2PPP/4qRK1 w - - 0 1",
        topic="In-Between Move",
        section="Book Exercises",
        initial_comment=(
            "Exercise 288. White to move.\n"
            "Black has penetrated with the queen to e1. Instead of immediately recapturing the queen, save the knight on e4 with check first. [%csl Kg8,Qe1][%cal Ge4f6]"
        ),
        mainline_moves=[
            ("Nxf6+", "White trades knights on f6 with check, removing the hanging piece before dealing with the queen. [%csl Kg8][%cal Re4f6]"),
            ("Rxf6", "Black recaptures the knight with the rook."),
            ("Rxe1", "White recaptures the queen on e1, remaining a clean minor piece ahead. Award 1 point. [%csl e1][%cal Rf1e1]")
        ]
    )
    games.append(g6)

    # 7. Exercise 06 (Book Exercise 289)
    g7 = make_game(
        event="In-Between Move - Exercise 06",
        round_num="11.26",
        result="0-1",
        fen="5rk1/1p4p1/7p/p1P5/r5P1/1K5P/1BB5/5R2 b - - 0 1",
        topic="In-Between Move",
        section="Book Exercises",
        initial_comment=(
            "Exercise 289. Black to move.\n"
            "White's king attacks the black rook on a4 while the rook on f1 is attacked by Black's rook on f8. Save the a4-rook with an in-between check. [%csl Kb3,Rf1][%cal Ga4b4,Gf8f1]"
        ),
        mainline_moves=[
            ("Rb4+", "Black saves the rook on a4 with an in-between check. [%csl Kb3][%cal Ra4b4]"),
            ("Ka3", "White's king must step out of check."),
            ("Rxf1", "Black captures the rook on f1. Having preserved the b4-rook, Black is up two full exchanges and winning. Award 1 point. [%csl f1][%cal Rf8f1]")
        ]
    )
    games.append(g7)

    # 8. Exercise 07 (Book Exercise 290)
    g8 = make_game(
        event="In-Between Move - Exercise 07",
        round_num="11.27",
        result="1-0",
        fen="6k1/4bp1p/6p1/8/3p1Pb1/Q2P2P1/2B1PK1P/1q6 w - - 0 1",
        topic="In-Between Move",
        section="Book Exercises",
        initial_comment=(
            "Exercise 290. White to move.\n"
            "Black has attacked White's bishop on c2 with the queen on b1. Save White's queen with check before taking Black's queen. [%csl Kg8,Qb1][%cal Ga3a8,Gc2b1]"
        ),
        mainline_moves=[
            ("Qa8+", "White saves the queen with an in-between check along the eighth rank. [%csl Kg8][%cal Ra3a8]"),
            ("Kg7", "Black's king is forced to step aside."),
            ("Bxb1", "White captures Black's queen on b1. White wins a full queen. Award 1 point. [%csl b1][%cal Rc2b1]")
        ],
        sidelines=[
            (-1, [
                ("Bxb1", "Capturing on b1 immediately leads to an equal queen trade."),
                ("Bxa3", "Black recaptures the queen on a3, keeping the game balanced.")
            ])
        ]
    )
    games.append(g8)

    # 9. Exercise 08 (Book Exercise 291)
    g9 = make_game(
        event="In-Between Move - Exercise 08",
        round_num="11.28",
        result="0-1",
        fen="3r2k1/p4p2/1Qp1p1p1/4P3/2P2P1p/P6P/6P1/3R2K1 b - - 0 1",
        topic="In-Between Move",
        section="Book Exercises",
        initial_comment=(
            "Exercise 291. Black to move.\n"
            "White has captured a piece on b6 with the queen. Capture White's rook with check before recapturing the queen. [%csl Kg1,Qb6][%cal Gd8d1,Ga7b6]"
        ),
        mainline_moves=[
            ("Rxd1+", "Black captures the rook on d1 with an in-between check. [%csl Kg1][%cal Rd8d1]"),
            ("Kf2", "White's king must step out of check."),
            ("axb6", "Black recaptures the queen on b6, remaining a full rook ahead in the endgame. Award 1 point. [%csl b6][%cal Ra7b6]")
        ]
    )
    games.append(g9)

    # 10. Exercise 09 (Book Exercise 292)
    g10 = make_game(
        event="In-Between Move - Exercise 09",
        round_num="11.29",
        result="0-1",
        fen="4b1k1/rp3pp1/2p4p/pPq2P2/P1P5/2RNpN1P/2nrQ1PK/5R2 b - - 0 1",
        topic="In-Between Move",
        section="Book Exercises",
        initial_comment=(
            "Exercise 292. Black to move.\n"
            "White has just offered a queen trade on e2. Save Black's queen with check before capturing on e2. [%csl Kh2,Qe2][%cal Gc5d6,Gd2e2]"
        ),
        mainline_moves=[
            ("Qd6+", "Black delivers an in-between check with the queen along the b8-h2 diagonal. [%csl Kh2][%cal Rc5d6]"),
            ("Kg1", "White's king must retreat to g1 to escape check."),
            ("Rxe2", "Black captures White's queen on e2, keeping Black's own queen safely alive and winning decisive material. Award 1 point. [%csl e2][%cal Rd2e2]")
        ],
        sidelines=[
            (-1, [
                ("Rxe2", "Capturing immediately allows White to capture Black's queen."),
                ("Nxc5", "White takes the queen on c5, resulting in a simple queen trade.")
            ])
        ]
    )
    games.append(g10)

    # 11. Exercise 10 (Book Exercise 293)
    g11 = make_game(
        event="In-Between Move - Exercise 10",
        round_num="11.30",
        result="0-1",
        fen="8/3r2k1/p2R4/P6K/2p5/2P5/1r3RPP/8 b - - 0 1",
        topic="In-Between Move",
        section="Book Exercises",
        initial_comment=(
            "Exercise 293. Black to move.\n"
            "White has attacked Black's rook on d7 while the rook on b2 is also attacked by White's rook on f2. Save the b2-rook with check first. [%csl Kh5,Rd6][%cal Gb2b5,Gd7d6]"
        ),
        mainline_moves=[
            ("Rb5+", "Black checks White's king along the fifth rank, saving the b2-rook. [%csl Kh5][%cal Rb2b5]"),
            ("Kh4", "White's king steps away from check."),
            ("Rxd6", "Black captures the rook on d6, emerging a full rook ahead. Award 1 point. [%csl d6][%cal Rd7d6]")
        ],
        sidelines=[
            (-1, [
                ("Rxd6", "Capturing on d6 immediately allows White to capture the rook on b2."),
                ("Rxb2", "White captures the rook, resulting in a rook trade.")
            ])
        ]
    )
    games.append(g11)

    # 12. Exercise 11 (Book Exercise 294)
    g12 = make_game(
        event="In-Between Move - Exercise 11",
        round_num="11.31",
        result="1-0",
        fen="r3r1k1/1b3ppp/p2bpn2/1p6/1P2N3/4PN1P/P1qBBPP1/2RR2K1 w - - 0 1",
        topic="In-Between Move",
        section="Book Exercises",
        initial_comment=(
            "Exercise 294. White to move.\n"
            "Black has attacked White's knight on e4 while Black's queen sits on c2. Trade knights with check before capturing the queen. [%csl Kg8,Qc2][%cal Ge4f6,Gc1c2]"
        ),
        mainline_moves=[
            ("Nxf6+", "White trades knights on f6 with check, avoiding the loss of the e4-knight. [%csl Kg8][%cal Re4f6]"),
            ("gxf6", "Black recaptures the knight with the g-pawn."),
            ("Rxc2", "White captures the queen on c2, remaining a clean minor piece ahead. Award 1 point. [%csl c2][%cal Rc1c2]")
        ],
        sidelines=[
            (-1, [
                ("Rxc2", "Capturing the queen immediately allows Black to capture the knight."),
                ("Bxe4", "Black captures the knight on e4, keeping the position equal.")
            ])
        ]
    )
    games.append(g12)

    # 13. Exercise 12 (Book Exercise 295)
    g13 = make_game(
        event="In-Between Move - Exercise 12",
        round_num="11.32",
        result="0-1",
        fen="r5k1/pp2bpp1/2p4p/4Pb2/2Br4/4BP2/P1R3PK/1N3R2 b - - 0 1",
        topic="In-Between Move",
        section="Book Exercises",
        initial_comment=(
            "Exercise 295. Black to move.\n"
            "White's bishop attacks Black's rook on d4 while Black's bishop attacks White's rook on c2. Deliver an in-between check to save the rook. [%csl Kh2,Rc2][%cal Gd4h4,Gf5c2]"
        ),
        mainline_moves=[
            ("Rh4+", "Black delivers an in-between check, saving the rook from capture. [%csl Kh2][%cal Rd4h4]"),
            ("Kg3", "White's king must move to escape the check."),
            ("Bxc2", "Black captures the rook on c2, winning the exchange and a winning position. Award 1 point. [%csl c2][%cal Rf5c2]")
        ],
        sidelines=[
            (-1, [
                ("Bxc2", "Capturing on c2 immediately allows White to capture Black's rook."),
                ("Bxd4", "White takes the rook on d4, resulting in a balanced trade.")
            ])
        ]
    )
    games.append(g13)

    # 14. Exercise 13 (Book Exercise 296)
    g14 = make_game(
        event="In-Between Move - Exercise 13",
        round_num="11.33",
        result="0-1",
        fen="4r3/8/p3pk1p/1p1R4/2r2pK1/P1P2P2/1P2RP2/8 b - - 0 1",
        topic="In-Between Move",
        section="Book Exercises",
        initial_comment=(
            "Exercise 296. Black to move.\n"
            "Black's pawn on e6 is pinned to the rook on e8. Break the pin with an in-between check before capturing the rook on d5. [%csl Kg4,Rd5][%cal Gc4g4,Ge6d5]"
        ),
        mainline_moves=[
            ("Rg8+", "Black delivers an in-between check along the g-file, stepping out of the pin. [%csl Kg4][%cal Rc4g8]"),
            ("Kh3", "White's king steps away to h3."),
            ("exd5", "Black captures the rook on d5, remaining a full rook ahead. Award 1 point. [%csl d5][%cal Re6d5]")
        ],
        sidelines=[
            (-1, [
                ("exd5", "Capturing immediately allows White to take Black's rook."),
                ("Rxe8", "White captures the rook on e8, leading to a simple trade.")
            ])
        ]
    )
    games.append(g14)

    # 15. Exercise 14 (Book Exercise 297)
    g15 = make_game(
        event="In-Between Move - Exercise 14",
        round_num="11.34",
        result="0-1",
        fen="rnbqk1nR/p2p1p2/2p2b2/1p2p3/4P3/2NP1Pp1/PPPQ1B2/R3KBN1 b Qq - 0 1",
        topic="In-Between Move",
        section="Book Exercises",
        initial_comment=(
            "Exercise 297. Black to move.\n"
            "White's rook has penetrated to h8 while Black's pawn on g3 attacks the bishop on f2. Capture the bishop with check before taking the rook. [%csl Ke1,Rh8][%cal Gg3f2,Gf6h8]"
        ),
        mainline_moves=[
            ("gxf2+", "Black captures the bishop on f2 with an in-between check. [%csl Ke1][%cal Rg3f2]"),
            ("Qxf2", "White's queen recaptures on f2 to escape check."),
            ("Bxh8", "Black captures the rook on h8, emerging an extra minor piece ahead. Award 1 point. [%csl h8][%cal Rf6h8]")
        ]
    )
    games.append(g15)

    # 16. Exercise 15 (Book Exercise 298)
    g16 = make_game(
        event="In-Between Move - Exercise 15",
        round_num="11.35",
        result="0-1",
        fen="6k1/p2R3p/1n1p2p1/2pP4/2P5/P3r1P1/4NK1P/8 b - - 0 1",
        topic="In-Between Move",
        section="Book Exercises",
        initial_comment=(
            "Exercise 298. Black to move.\n"
            "White's rook on d7 attacks Black's knight on b6 while Black's rook on e3 attacks White's knight on e2. Capture the knight with check first. [%csl Kf2,Rd7][%cal Ge3e2,Gb6d7]"
        ),
        mainline_moves=[
            ("Rxe2+", "Black captures the knight on e2 with an in-between check. [%csl Kf2][%cal Re3e2]"),
            ("Kxe2", "White's king recaptures the rook."),
            ("Nxd7", "Black captures the rook on d7, remaining a full knight ahead in the endgame. Award 1 point. [%csl d7][%cal Rb6d7]")
        ],
        sidelines=[
            (-1, [
                ("Nxd7", "Capturing the rook immediately allows White to capture Black's rook."),
                ("Kxe3", "White captures on e3, resulting in an even trade.")
            ])
        ]
    )
    games.append(g16)

    # 17. Exercise 16 (Book Exercise 299)
    g17 = make_game(
        event="In-Between Move - Exercise 16",
        round_num="11.36",
        result="1-0",
        fen="2krr3/1p1nbp2/p1p1p1p1/3NP1Bp/3P3P/P6N/1PP3P1/1K1RqB2 w - - 0 1",
        topic="In-Between Move",
        section="Book Exercises",
        initial_comment=(
            "Exercise 299. White to move.\n"
            "Black has penetrated with the queen to e1 while White's knight on d5 is attacked. Trade on e7 with check before recapturing the queen. [%csl Kc8,Qe1][%cal Gd5e7,Gd1e1]"
        ),
        mainline_moves=[
            ("Nxe7+", "White trades on e7 with an in-between check, saving the knight. [%csl Kc8][%cal Rd5e7]"),
            ("Rxe7", "Black recaptures the knight with the rook."),
            ("Rxe1", "White recaptures the queen on e1, skewering Black's rooks and winning a piece. Award 1 point. [%csl e1][%cal Rd1e1]")
        ]
    )
    games.append(g17)

    # 18. Exercise 17 (Book Exercise 300)
    g18 = make_game(
        event="In-Between Move - Exercise 17",
        round_num="11.37",
        result="1-0",
        fen="rnbq1rk1/ppp1bppp/3p4/4p1B1/4n3/3P1N2/PPP1BPPP/RN1Q1RK1 w - - 0 1",
        topic="In-Between Move",
        section="Book Exercises",
        initial_comment=(
            "Exercise 300. White to move.\n"
            "Black's knight on e4 attacks White's bishop on g5. Trade bishops first before capturing the knight. [%csl Qe7,Ne4][%cal Gg5e7,Gd3e4]"
        ),
        mainline_moves=[
            ("Bxe7", "White trades bishops on e7 first, preventing Black from capturing on g5. [%csl Qe8][%cal Rg5e7]"),
            ("Qxe7", "Black's queen recaptures the bishop."),
            ("dxe4", "White now safely captures the knight on e4, remaining a full minor piece ahead. Award 1 point. [%csl e4][%cal Rd3e4]")
        ],
        sidelines=[
            (-1, [
                ("dxe4", "Capturing on e4 immediately allows Black to capture the bishop."),
                ("Bxg5", "Black takes the bishop on g5, keeping material balanced.")
            ])
        ]
    )
    games.append(g18)

    # 19. Exercise 18 (Book Exercise 301)
    g19 = make_game(
        event="In-Between Move - Exercise 18",
        round_num="11.38",
        result="1-0",
        fen="8/1p6/p2p2k1/P1pb1p2/2r2P2/P1N1P3/4K3/2R5 w - - 0 1",
        topic="In-Between Move",
        section="Book Exercises",
        initial_comment=(
            "Exercise 301. White to move.\n"
            "Black's rook on c4 pins the knight on c3 to White's rook on c1. Escape the pin with check along the first rank before capturing the bishop on d5. [%csl Kg6,Bd5][%cal Gc1g1,Gc3d5]"
        ),
        mainline_moves=[
            ("Rg1+", "White moves the rook to g1 with check, escaping the pin along the c-file. [%csl Kg6][%cal Rc1g1]"),
            ("Kf7", "Black's king must step out of check."),
            ("Nxd5", "With the rook safely away, White captures the bishop on d5, winning a minor piece. Award 1 point. [%csl d5][%cal Rc3d5]")
        ]
    )
    games.append(g19)

    # 20. Exercise 19 (Book Exercise 302)
    g20 = make_game(
        event="In-Between Move - Exercise 19",
        round_num="11.39",
        result="1-0",
        fen="r4rk1/1p3ppp/1ppP4/8/3P1B1q/5P2/PPP2P1P/R2QRbK1 w - - 0 1",
        topic="In-Between Move",
        section="Book Exercises",
        initial_comment=(
            "Exercise 302. White to move.\n"
            "Black's bishop on f1 is attacked, but Black threatens White's bishop on f4. Attack the queen with an in-between retreat before capturing on f1. [%csl Qh4,Bf1][%cal Gf4g3,Ge1f1]"
        ),
        mainline_moves=[
            ("Bg3", "White retreats the bishop to g3, attacking Black's queen on h4. [%csl Qh4][%cal Rf4g3]"),
            ("Qh3", "Black's queen moves to h3 to avoid capture."),
            ("Rxf1", "White captures the undefended bishop on f1, remaining a full bishop ahead. Award 1 point. [%csl f1][%cal Re1f1]")
        ]
    )
    games.append(g20)

    # 21. Exercise 20 (Book Exercise 303)
    g21 = make_game(
        event="In-Between Move - Exercise 20",
        round_num="11.40",
        result="0-1",
        fen="8/8/6k1/7R/7K/1r3b2/8/8 b - - 0 1",
        topic="In-Between Move",
        section="Book Exercises",
        initial_comment=(
            "Exercise 303. Black to move.\n"
            "White's rook on h5 is attacked, but capturing it immediately allows stalemate! Check the king away first. [%csl Kh4,Rh5][%cal Gb3b4,Gf3h5]"
        ),
        mainline_moves=[
            ("Rb4+", "Black delivers an in-between check, driving the king away and busting the stalemate trap. [%csl Kh4][%cal Rb3b4]"),
            ("Kg3", "White's king must move to escape the check."),
            ("Bxh5", "Now Black safely captures the rook on h5. Black is up a rook and a bishop, winning easily. Award 1 point. [%csl h5][%cal Rf3h5]")
        ],
        sidelines=[
            (-1, [
                ("Bxh5", "Capturing the rook immediately looks winning, but White's king has no legal moves and is not in check: stalemate! [%csl Kh4]")
            ])
        ]
    )
    games.append(g21)

    return games

def main():
    os.makedirs(os.path.dirname(OUTPUT_PGN), exist_ok=True)
    games = build_all_games()
    with open(OUTPUT_PGN, "w", encoding="utf-8") as f:
        for g in games:
            exporter = chess.pgn.FileExporter(f)
            g.accept(exporter)
            f.write("\n\n")
    print(f"Successfully generated {len(games)} games into {OUTPUT_PGN}")

if __name__ == "__main__":
    main()
