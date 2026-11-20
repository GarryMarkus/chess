#!/usr/bin/env python3
"""
tools/generate_ch10_pgn.py - Generate Chapter 10: Removing the Guard PGN for Peter Giannatos's Workbook.
Strictly complies with Curriculum Standards, docs/validate_pgn.py, and WorkbookBuilder source fidelity.
PGN destination is strictly inside 'My Courses PGN Database/giannatos_workbook/'.
"""

import os
import chess
import chess.pgn

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUTPUT_PGN = os.path.join(REPO_ROOT, "My Courses PGN Database", "giannatos_workbook", "Chapter10_Removing_the_guard.pgn")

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
    node_map = {}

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

    # 1. Theory 01 - Removing the Guard Basic Concept & Guided Practice
    g1 = make_game(
        event="Removing the Guard - Basic Concept",
        round_num="10.01",
        result="1-0",
        fen="8/3k4/R2b4/8/1r6/R1K5/8/8 w - - 0 1",
        topic="Removing the Guard Fundamentals",
        section="Theory",
        initial_comment=(
            "Sometimes referred to as 'removing the defender', removing the guard is another essential tactical concept. "
            "It involves capturing or deflecting an enemy piece that defends a piece or protects against a critical threat.\n\n"
            "In this position, White would like to capture the black rook on b4 with the king, but Black's bishop on d6 defends the rook. "
            "However, White's rook on a6 can capture the bishop on d6, eliminating the guard of the rook.\n\n"
            "Guided Practice: White to move. Execute the tactical sequence that removes the defender and wins material. [%csl Gd6,Rb4][%cal Ga6d6,Gc3b4]"
        ),
        mainline_moves=[
            ("Rxd6+", "White captures the defending bishop on d6 with check, eliminating the guard of the rook on b4. [%csl Kd7,Rb4][%cal Ra6d6]"),
            ("Kxd6", "Black must respond to the check by recapturing the rook with the king."),
            ("Kxb4", "White captures the undefended rook on b4. When the dust settles, White is up a rook and holds a completely winning endgame. Award 1 point. [%csl Kb4]")
        ]
    )
    games.append(g1)

    # 2. Exercise 01 (Book Exercise 264)
    g2 = make_game(
        event="Removing the Guard - Exercise 01",
        round_num="10.21",
        result="1-0",
        fen="8/R4p2/4b1kp/3p4/8/7r/P3R1K1/8 w - - 0 1",
        topic="Removing the Guard",
        section="Book Exercises",
        initial_comment=(
            "Exercise 264. White to move.\n"
            "Hint: The rook on h3 is attacked by the king. Find the piece defending it and eliminate the guard. [%csl Rh3,Ge6][%cal Gg2h3,Ge6h3]"
        ),
        mainline_moves=[
            ("Rxe6+", "White removes the guard of the rook on h3 by capturing the bishop on e6 with check. [%csl Kg6,Rh3][%cal Re2e6]"),
            ("fxe6", "Black recaptures the rook with the pawn, but the rook on h3 is now left completely unguarded."),
            ("Kxh3", "White captures the undefended rook on h3. White is up a rook and wins the endgame. Award 1 point. [%csl Kh3]")
        ]
    )
    games.append(g2)

    # 3. Exercise 02 (Book Exercise 265)
    g3 = make_game(
        event="Removing the Guard - Exercise 02",
        round_num="10.22",
        result="1-0",
        fen="r1bqkb1r/ppp2ppp/2np3n/4p2Q/2B1P3/3P4/PPP2PPP/RNB1K1NR w KQkq - 0 1",
        topic="Removing the Guard",
        section="Book Exercises",
        initial_comment=(
            "Exercise 265. White to move.\n"
            "Hint: White is threatening checkmate on f7. There is only one defensive piece stopping it. [%csl Rf7,Gh6][%cal Gh5f7,Gh6f7]"
        ),
        mainline_moves=[
            ("Bxh6", "White captures the knight on h6, removing the sole defender of the f7 square. Black can prevent immediate checkmate with pawn moves, but White has won a minor piece and holds a decisive advantage. Award 1 point. [%csl Rf7][%cal Rh6f8,Qh5f7]")
        ]
    )
    games.append(g3)

    # 4. Exercise 03 (Book Exercise 266)
    g4 = make_game(
        event="Removing the Guard - Exercise 03",
        round_num="10.23",
        result="0-1",
        fen="r3k1nr/ppp1q1pp/2npp3/2b1p1N1/4P3/2NPB2P/PPP2PP1/R2QK2R b KQkq - 0 1",
        topic="Removing the Guard",
        section="Book Exercises",
        initial_comment=(
            "Exercise 266. Black to move.\n"
            "Hint: The knight on g5 is only protected by the bishop. Win material by removing the guard. [%csl Rg5,Ge3][%cal Gc5e3,Ge3g5]"
        ),
        mainline_moves=[
            ("Bxe3", "Black removes the guard of the knight on g5 by capturing the bishop on e3. [%csl Rg5][%cal Rc5e3]"),
            ("fxe3", "White recaptures the bishop with the f-pawn."),
            ("Qxg5", "Black captures the undefended knight on g5, winning a minor piece and securing a winning position. Award 1 point. [%csl Qg5][%cal Re7g5]")
        ]
    )
    games.append(g4)

    # 5. Exercise 04 (Book Exercise 267)
    g5 = make_game(
        event="Removing the Guard - Exercise 04",
        round_num="10.24",
        result="0-1",
        fen="r1b2k1r/pp2nppp/1q2p3/1BbpP3/1P1N4/2P5/P4PPP/RN1QK2R b KQ - 0 1",
        topic="Removing the Guard",
        section="Book Exercises",
        initial_comment=(
            "Exercise 267. Black to move.\n"
            "Hint: White's bishop on b5 is only protected by the knight on d4. Use removing the guard to win material. [%csl Rb5,Gd4][%cal Gc5d4,Gd4b5]"
        ),
        mainline_moves=[
            ("Bxd4", "Black captures the knight on d4, removing the defender of the bishop on b5. [%csl Rb5][%cal Rc5d4]"),
            ("Qxd4", "White recaptures on d4 with the queen."),
            ("Qxb5", "Black captures the undefended bishop on b5, winning a piece with an easily winning position. Award 1 point. [%csl Qb5][%cal Rb6b5]")
        ]
    )
    games.append(g5)

    # 6. Exercise 05 (Book Exercise 268)
    g6 = make_game(
        event="Removing the Guard - Exercise 05",
        round_num="10.25",
        result="0-1",
        fen="rn2k2r/1p3ppp/p2b1n2/2p1q2b/2P5/2NP1N1P/PP2BPP1/R1BQR1K1 b kq - 0 1",
        topic="Removing the Guard",
        section="Book Exercises",
        initial_comment=(
            "Exercise 268. Black to move.\n"
            "Hint: Black's queen and bishop battery is pointed at the white king. Only one piece prevents checkmate on h2. [%csl Rh2,Gf3][%cal Ge5h2,Gd6h2,Gf3h2]"
        ),
        mainline_moves=[
            ("Bxf3", "Black removes the knight defending h2. White may avert immediate checkmate with pawn thrusts such as g3, but Black has won a piece and maintains a decisive attack. Award 1 point. [%csl Rh2][%cal Rh5f3,Re5h2]")
        ]
    )
    games.append(g6)

    # 7. Exercise 06 (Book Exercise 269)
    g7 = make_game(
        event="Removing the Guard - Exercise 06",
        round_num="10.26",
        result="0-1",
        fen="7k/1pp2r1p/p7/4b3/8/2P3qP/PP4P1/3QRN1K b - - 0 1",
        topic="Removing the Guard",
        section="Book Exercises",
        initial_comment=(
            "Exercise 269. Black to move.\n"
            "Identify the piece shielding the critical h2 mating square and remove it decisively. [%csl Rh2,Gf1][%cal Gg3h2,Ge5h2,Gf1h2]"
        ),
        mainline_moves=[
            ("Rxf1+", "Black removes the knight on f1 with check, eliminating the guard of the h2 square. [%csl Kh1,Rh2][%cal Rf7f1]"),
            ("Rxf1", "White is forced to recapture the rook."),
            ("Qh2#", "Black delivers checkmate on h2 supported by the bishop on e5. Award 1 point. [%csl Kh1][%cal Rg3h2,Re5h2]")
        ]
    )
    games.append(g7)

    # 8. Exercise 07 (Book Exercise 270)
    g8 = make_game(
        event="Removing the Guard - Exercise 07",
        round_num="10.27",
        result="0-1",
        fen="2k5/ppN4p/8/8/2P1b1p1/6B1/Pr2nPPP/3R3K b - - 0 1",
        topic="Removing the Guard",
        section="Book Exercises",
        initial_comment=(
            "Exercise 270. Black to move.\n"
            "White's knight on c7 is defended only by the bishop on g3. Remove the defender to win material. [%csl Rc7,Gg3][%cal Gg3c7,Ge2g3]"
        ),
        mainline_moves=[
            ("Nxg3+", "Black captures the bishop on g3 with check, removing the sole defender of the knight on c7. [%csl Kh1,Rc7][%cal Re2g3]"),
            ("hxg3", "White recaptures the knight with the pawn."),
            ("Kxc7", "Black captures the undefended knight on c7 with the king. Black is up a minor piece and wins comfortably. Award 1 point. [%csl Kc7][%cal Rc8c7]")
        ]
    )
    games.append(g8)

    # 9. Exercise 08 (Book Exercise 271)
    g9 = make_game(
        event="Removing the Guard - Exercise 08",
        round_num="10.28",
        result="0-1",
        fen="r2qr1k1/ppp1bppp/5n2/8/3BP1b1/3P1NP1/PP3PBP/R2Q1RK1 b - - 0 1",
        topic="Removing the Guard",
        section="Book Exercises",
        initial_comment=(
            "Exercise 271. Black to move.\n"
            "White's bishop on d4 is guarded only by the knight on f3. Find the removal of the guard. [%csl Rd4,Gf3][%cal Gf3d4,Gg4f3]"
        ),
        mainline_moves=[
            ("Bxf3", "Black captures the knight on f3, eliminating the guard of the bishop on d4. [%csl Rd4][%cal Rg4f3]"),
            ("Qxf3", "White recaptures the bishop with the queen."),
            ("Qxd4", "Black captures the undefended bishop on d4, winning a minor piece with a clear technical advantage. Award 1 point. [%csl Qd4][%cal Rd8d4]")
        ]
    )
    games.append(g9)

    # 10. Exercise 09 (Book Exercise 272)
    g10 = make_game(
        event="Removing the Guard - Exercise 09",
        round_num="10.29",
        result="0-1",
        fen="8/p1p3b1/2p5/1pPk4/1P2R1pP/P5P1/3r1NK1/8 b - - 0 1",
        topic="Removing the Guard",
        section="Book Exercises",
        initial_comment=(
            "Exercise 272. Black to move.\n"
            "White's rook on e4 is defended by the knight on f2. Remove the guard to win material. [%csl Re4,Gf2][%cal Gf2e4,Gd2f2]"
        ),
        mainline_moves=[
            ("Rxf2+", "Black captures the knight on f2 with check, eliminating the defender of the rook on e4. [%csl Kg2,Re4][%cal Rd2f2]"),
            ("Kxf2", "White recaptures the rook with the king."),
            ("Kxe4", "Black captures the undefended rook on e4. Black is up a bishop and wins the endgame. Award 1 point. [%csl Ke4][%cal Rd5e4]")
        ]
    )
    games.append(g10)

    # 11. Exercise 10 (Book Exercise 273)
    g11 = make_game(
        event="Removing the Guard - Exercise 10",
        round_num="10.30",
        result="1-0",
        fen="r1b1kbnr/ppB1pppp/2n5/8/8/8/P1P3BP/qN1QK1NR w Kkq - 0 1",
        topic="Removing the Guard",
        section="Book Exercises",
        initial_comment=(
            "Exercise 273. White to move.\n"
            "Black's knight on c6 guards against checkmate on d8. Eliminate the defender. [%csl Rd8,Gc6][%cal Gd1d8,Gc6d8,Gg2c6]"
        ),
        mainline_moves=[
            ("Bxc6+", "White captures the knight on c6 with check, removing the defender of the d8 square. [%csl Ke8,Rd8][%cal Rg2c6]"),
            ("bxc6", "Black recaptures with the b-pawn, but the d8 mating square is left completely unguarded."),
            ("Qd8#", "White delivers checkmate along the open d-file. Award 1 point. [%csl Ke8][%cal Rd1d8]")
        ],
        sidelines=[
            (0, [
                ("Bd7", "Interposing the bishop on d7 fails to save Black."),
                ("Qxd7#", "White delivers checkmate on d7 immediately. Award 1 point. [%csl Ke8][%cal Rd1d7]")
            ])
        ]
    )
    games.append(g11)

    # 12. Exercise 11 (Book Exercise 274)
    g12 = make_game(
        event="Removing the Guard - Exercise 11",
        round_num="10.31",
        result="1-0",
        fen="5rk1/pp1rbpp1/2p2n1p/8/2B1N3/4R3/PPP2P1P/3RK3 w - - 0 1",
        topic="Removing the Guard",
        section="Book Exercises",
        initial_comment=(
            "Exercise 274. White to move.\n"
            "Black's rook on d7 is protected by the knight on f6. Remove the defender. [%csl Rd7,Gf6][%cal Gf6d7,Ge4f6]"
        ),
        mainline_moves=[
            ("Nxf6+", "White captures the defending knight on f6 with check, eliminating the guard of the d7 rook. [%csl Kg8,Rd7][%cal Re4f6]"),
            ("Bxf6", "Black recaptures with the bishop."),
            ("Rxd7", "White captures the undefended rook on d7, winning a full rook. Award 1 point. [%csl Rd7][%cal Rd1d7]")
        ]
    )
    games.append(g12)

    # 13. Exercise 12 (Book Exercise 275)
    g13 = make_game(
        event="Removing the Guard - Exercise 12",
        round_num="10.32",
        result="0-1",
        fen="rn3rk1/pp2ppbp/2pp1np1/q5B1/2PPP1b1/2N2N1P/PP2BPP1/R2Q1RK1 b - - 0 1",
        topic="Removing the Guard",
        section="Book Exercises",
        initial_comment=(
            "Exercise 275. Black to move.\n"
            "White's bishop on g5 is defended by the knight on f3. Remove the guard to win a minor piece. [%csl Rg5,Gf3][%cal Gf3g5,Gg4f3]"
        ),
        mainline_moves=[
            ("Bxf3", "Black captures the knight on f3, eliminating the defender of the bishop on g5. [%csl Rg5][%cal Rg4f3]"),
            ("Bxf3", "White recaptures on f3 with the bishop."),
            ("Qxg5", "Black captures the undefended bishop on g5 along the fifth rank, securing a winning piece advantage. Award 1 point. [%csl Qg5][%cal Ra5g5]")
        ],
        sidelines=[
            (0, [
                ("Bxf6", "White attempts an in-between counter-capture on f6."),
                ("Bxe2", "Black captures the queen on e2, maintaining the decisive piece advantage. Award 1 point. [%csl Qe2][%cal Rf3e2]")
            ])
        ]
    )
    games.append(g13)

    # 14. Exercise 13 (Book Exercise 276)
    g14 = make_game(
        event="Removing the Guard - Exercise 13",
        round_num="10.33",
        result="1-0",
        fen="r2q1rk1/ppp1bppp/2np1n2/4p1B1/2B1P1b1/2PP2Q1/PP3PPP/RN2K1NR w KQ - 0 1",
        topic="Removing the Guard",
        section="Book Exercises",
        initial_comment=(
            "Exercise 276. White to move.\n"
            "Black's bishop on g4 is guarded only by the knight on f6. Eliminate the defender. [%csl Rg4,Gf6][%cal Gf6g4,Gg5f6]"
        ),
        mainline_moves=[
            ("Bxf6", "White captures the knight on f6, removing the guard of the g4 bishop. [%csl Rg4][%cal Rg5f6]"),
            ("Bxf6", "Black recaptures with the bishop from e7."),
            ("Qxg4", "White captures the undefended bishop on g4, winning a piece and securing a decisive advantage. Award 1 point. [%csl Qg4][%cal Rg3g4]")
        ]
    )
    games.append(g14)

    # 15. Exercise 14 (Book Exercise 277)
    g15 = make_game(
        event="Removing the Guard - Exercise 14",
        round_num="10.34",
        result="1-0",
        fen="4r3/p1p1r1pk/3b3p/1p3p2/1nN2Pq1/1PQ1P1P1/P1P4P/R1B2RK1 w - - 0 1",
        topic="Removing the Guard",
        section="Book Exercises",
        initial_comment=(
            "Exercise 277. White to move.\n"
            "Black's knight on b4 is defended by the bishop on d6. Remove the defender. [%csl Rb4,Gd6][%cal Gd6b4,GcNd6]"
        ),
        mainline_moves=[
            ("Nxd6", "White captures the bishop on d6, eliminating the guard of the knight on b4. [%csl Rb4][%cal Rc4d6]"),
            ("cxd6", "Black recaptures with the c-pawn."),
            ("Qxb4", "White captures the undefended knight on b4. White is up a bishop with a decisive advantage. Award 1 point. [%csl Qb4][%cal Rc3b4]")
        ]
    )
    games.append(g15)

    # 16. Exercise 15 (Book Exercise 278)
    g16 = make_game(
        event="Removing the Guard - Exercise 15",
        round_num="10.35",
        result="1-0",
        fen="8/2P5/3nRr1k/7p/6p1/8/7P/6K1 w - - 0 1",
        topic="Removing the Guard",
        section="Book Exercises",
        initial_comment=(
            "Exercise 278. White to move.\n"
            "Black's knight on d6 controls the c8 promotion square. Remove the guard to queen the pawn. [%csl Rc8,Gd6][%cal Gd6c8,Ge6d6]"
        ),
        mainline_moves=[
            ("Rxd6", "White captures the knight on d6, removing the guard of the c8 promotion square. [%csl Rc8][%cal Re6d6]"),
            ("Rxd6", "Black recaptures White's rook."),
            ("c8=Q", "White promotes the pawn to a queen and converts easily. Award 1 point. [%csl Qc8][%cal Rc7c8]")
        ]
    )
    games.append(g16)

    # 17. Exercise 16 (Book Exercise 279)
    g17 = make_game(
        event="Removing the Guard - Exercise 16",
        round_num="10.36",
        result="1-0",
        fen="r6r/pp4pp/3bkn2/4p2q/8/3P4/PPP1Q1PP/R4R1K w - - 0 1",
        topic="Removing the Guard",
        section="Book Exercises",
        initial_comment=(
            "Exercise 279. White to move.\n"
            "Black's queen on h5 is defended by the knight on f6. Remove the guard with check. [%csl Rh5,Gf6][%cal Gf6h5,Gf1f6]"
        ),
        mainline_moves=[
            ("Rxf6+", "White captures the knight on f6 with check, removing the defender of the queen on h5. [%csl Ke6,Rh5][%cal Rf1f6]"),
            ("gxf6", "Black recaptures the rook to escape check."),
            ("Qxh5", "White captures the undefended queen on h5, winning material with a safer king. Award 1 point. [%csl Qh5][%cal Re2h5]")
        ]
    )
    games.append(g17)

    # 18. Exercise 17 (Book Exercise 280)
    g18 = make_game(
        event="Removing the Guard - Exercise 17",
        round_num="10.37",
        result="1-0",
        fen="rn1qkb1r/ppp1pppp/5n2/8/4N1b1/5Q2/PPPP1PPP/R1B1KBNR w KQkq - 0 1",
        topic="Removing the Guard",
        section="Book Exercises",
        initial_comment=(
            "Exercise 280. White to move.\n"
            "Black's bishop on g4 is defended by the knight on f6. Remove the guard with check. [%csl Rg4,Gf6][%cal Gf6g4,Ge4f6]"
        ),
        mainline_moves=[
            ("Nxf6+", "White captures the knight on f6 with check, removing the defender of the bishop on g4. [%csl Ke8,Rg4][%cal Re4f6]"),
            ("exf6", "Black recaptures with the pawn to answer the check."),
            ("Qxg4", "White captures the undefended bishop on g4, winning a minor piece. Award 1 point. [%csl Qg4][%cal Rf3g4]")
        ]
    )
    games.append(g18)

    # 19. Exercise 18 (Book Exercise 281)
    g19 = make_game(
        event="Removing the Guard - Exercise 18",
        round_num="10.38",
        result="1-0",
        fen="r3k1nr/ppp1ppbp/2n3p1/4P3/3q4/5B2/PPP3PP/RNBQK2R w KQkq - 0 1",
        topic="Removing the Guard",
        section="Book Exercises",
        initial_comment=(
            "Exercise 281. White to move.\n"
            "Black's queen on d4 is guarded by the knight on c6. Remove the defender with check. [%csl Rd4,Gc6][%cal Gc6d4,Gf3c6]"
        ),
        mainline_moves=[
            ("Bxc6+", "White captures the knight on c6 with check, removing the guard of the d4 queen. [%csl Ke8,Rd4][%cal Rf3c6]"),
            ("bxc6", "Black recaptures the bishop with the b-pawn."),
            ("Qxd4", "White captures the undefended queen on d4, winning the queen for free. Award 1 point. [%csl Qd4][%cal Rd1d4]")
        ]
    )
    games.append(g19)

    # 20. Exercise 19 (Book Exercise 282)
    g20 = make_game(
        event="Removing the Guard - Exercise 19",
        round_num="10.39",
        result="0-1",
        fen="r2qkb1r/n2b1ppp/4p3/p2pPnN1/Pp1P4/1P2B3/3NBPPP/2RQ1RK1 b kq - 0 1",
        topic="Removing the Guard",
        section="Book Exercises",
        initial_comment=(
            "Exercise 282. Black to move.\n"
            "White's knight on g5 is defended by the bishop on e3. Eliminate the defender to win material. [%csl Rg5,Ge3][%cal Ge3g5,Gf5e3]"
        ),
        mainline_moves=[
            ("Nxe3", "Black captures the bishop on e3 with the knight, removing the guard of the g5 knight. [%csl Rg5][%cal Rf5e3]"),
            ("fxe3", "White recaptures with the f-pawn."),
            ("Qxg5", "Black captures the undefended knight on g5 with the queen along the open diagonal, winning a minor piece. Award 1 point. [%csl Qg5][%cal Rd8g5]")
        ]
    )
    games.append(g20)

    # 21. Exercise 20 (Book Exercise 283)
    g21 = make_game(
        event="Removing the Guard - Exercise 20",
        round_num="10.40",
        result="0-1",
        fen="r3kb1r/p2n2pp/2p5/1p2B3/1q2Q3/1P2PP1P/P3N1P1/R4K1R b kq - 0 1",
        topic="Removing the Guard",
        section="Book Exercises",
        initial_comment=(
            "Exercise 283. Black to move.\n"
            "White's bishop on e5 is defended by the queen on e4. Trade queens to remove the guard. [%csl Re5,Ge4][%cal Ge4e5,Gb4e4]"
        ),
        mainline_moves=[
            ("Qxe4", "Black trades queens on e4, eliminating the defender of the bishop on e5. [%csl Re5][%cal Rb4e4]"),
            ("fxe4", "White is forced to recapture the queen."),
            ("Nxe5", "Black captures the undefended bishop on e5, winning a minor piece. Award 1 point. [%csl Ne5][%cal Rd7e5]")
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
