#!/usr/bin/env python3
"""
tools/generate_ch12_pgn.py - Generate Chapter 12: Decoy PGN for the Workbook course.
Strictly complies with Curriculum Standards, docs/validate_pgn.py, and WorkbookBuilder source fidelity.
PGN destination is strictly inside 'My Courses PGN Database/giannatos_workbook/'.
"""

import os
import chess
import chess.pgn

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUTPUT_PGN = os.path.join(REPO_ROOT, "My Courses PGN Database", "giannatos_workbook", "Chapter12_Decoy.pgn")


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

    # 1. Theory 01 - Deflection Concept & Guided Practice Example
    games.append(make_game(
        event="Decoy - Deflection Concept",
        round_num="12.01",
        result="1-0",
        fen="3R4/6k1/6q1/8/6Q1/6K1/8/8 w - - 0 1",
        topic="Deflection Fundamentals",
        section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "A decoy tactic involves distracting or luring an enemy defender away from its defensive duty. "
            "There are two forms of decoy tactics: deflection and attraction. A deflection is a sacrifice designed to lure a piece away from the defense of another piece or against a threat.\n\n"
            "Here White attacks the black queen on g6, which is guarded solely by the king on g7. "
            "Guided Practice: White to move. Find the rook sacrifice that skewers the king and queen and deflects the defender. [%csl Rg7,Yq6][%cal Gd8g8,Gg4g6]"
        ),
        mainline_moves=[
            ("Rg8+", "White sacrifices the rook on g8, skewering the black king and queen and forcing the king away from g7. [%csl Rg8,Rg7][%cal Rd8g8,Gg8g6]"),
            ("Kxg8", "Black's king is deflected to the eighth rank, leaving the queen on g6 undefended."),
            ("Qxg6+", "White captures the queen with check, winning a full queen for a rook. [%csl Gg6][%cal Gg4g6]")
        ]
    ))

    # 2. Theory 02 - Attraction Concept
    games.append(make_game(
        event="Decoy - Attraction Concept",
        round_num="12.02",
        result="1-0",
        fen="1k6/pp6/6q1/5N2/8/8/P5PK/2R5 w - - 0 1",
        topic="Attraction Fundamentals",
        section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "In an attraction tactic, the attacker lures an enemy piece onto a specific square where it becomes vulnerable to a subsequent tactical motif such as a fork or checkmate.\n\n"
            "Here White recognizes that if Black's king stood on c8 instead of b8, the knight on f5 could leap to e7 to fork the king and the queen on g6. "
            "White to move and execute the attraction sacrifice. [%csl Rc8,Yg6][%cal Gc1c8,Gf5e7]"
        ),
        mainline_moves=[
            ("Rc8+", "An alarming sacrifice! White attracts Black's king onto the vulnerable c8-square. [%csl Gc8][%cal Rc1c8]"),
            ("Kxc8", "Black must capture the rook, stepping onto the target square."),
            ("Ne7+", "Royal fork! The knight checks the king on c8 and simultaneously attacks the queen on g6. [%csl Gc8,Rg6][%cal Gf5e7,Ge7c8,Ge7g6]"),
            ("Kd7", "Black's king steps out of check."),
            ("Nxg6", "White captures the queen, emerging a knight ahead after the attraction sequence. [%csl Gg6][%cal Ge7g6]")
        ]
    ))

    # 3. Exercise 01 (Book Exercise 304)
    games.append(make_game(
        event="Decoy - Exercise 01",
        round_num="12.21",
        result="1-0",
        fen="3R4/5r1k/4p1pq/8/1P2P2Q/6K1/5P2/8 w - - 0 1",
        topic="Decoy",
        section="Book Exercises",
        initial_comment=(
            "Exercise 304. White to move.\n"
            "Black's king on h7 is the sole defender of the queen on h6. Distract the king away from the queen. [%csl Rh7,Yq6][%cal Gd8h8,Gh4h6]"
        ),
        mainline_moves=[
            ("Rh8+", "White sacrifices the rook on h8, forcing the king off the seventh rank and away from the queen. [%csl Rh8,Rh7][%cal Gd8h8]"),
            ("Kxh8", "The king captures the rook and abandons the defense of h6."),
            ("Qxh6+", "White captures the queen with check, gaining a queen for a rook with a winning position. Award 1 point. [%csl Gh6][%cal Gh4h6]")
        ]
    ))

    # 4. Exercise 02 (Book Exercise 305)
    games.append(make_game(
        event="Decoy - Exercise 02",
        round_num="12.22",
        result="0-1",
        fen="7k/6p1/7p/8/5PKP/5QP1/6q1/8 b - - 0 1",
        topic="Decoy",
        section="Book Exercises",
        initial_comment=(
            "Exercise 305. Black to move.\n"
            "Only White's king on g4 defends the queen on f3. Find a way to distract the king away from f3. [%csl Rg4,Yf3][%cal Gh6h5,Gg2f3]"
        ),
        mainline_moves=[
            ("h5+", "Black thrusts the pawn forward with check, forcing White's king out of range of the queen. [%csl Gh5,Rg4][%cal Gh6h5]"),
            ("Kxh5", "White's king must capture the pawn."),
            ("Qxf3+", "Black captures the undefended queen with check, emerging a full queen ahead. Award 1 point. [%csl Gf3][%cal Gg2f3]")
        ]
    ))

    # 5. Exercise 03 (Book Exercise 306)
    games.append(make_game(
        event="Decoy - Exercise 03",
        round_num="12.23",
        result="1-0",
        fen="rnQqkbnr/pp2p1pp/2p5/4p3/2BpP3/8/PPPP1PPP/R1B1K2R w KQkq - 0 1",
        topic="Decoy",
        section="Book Exercises",
        initial_comment=(
            "Exercise 306. White to move.\n"
            "Black's king on e8 guards the queen on d8. Deflect the king away from the queen. [%csl Re8,Yd8][%cal Gc4f7,Gc8d8]"
        ),
        mainline_moves=[
            ("Bf7+", "White sacrifices the bishop on f7, forcing Black's king away from the defense of d8. [%csl Gf7,Re8][%cal Gc4f7]"),
            ("Kxf7", "The black king captures on f7 and loses contact with the queen."),
            ("Qxd8", "White captures Black's queen, winning a queen for a bishop. Award 1 point. [%csl Gd8][%cal Gc8d8]")
        ]
    ))

    # 6. Exercise 04 (Book Exercise 307)
    games.append(make_game(
        event="Decoy - Exercise 04",
        round_num="12.24",
        result="1-0",
        fen="4r3/1pqn1kp1/2p2p2/p2b4/3P3p/BP1BQP2/P5PP/5RK1 w - - 0 1",
        topic="Decoy",
        section="Book Exercises",
        initial_comment=(
            "Exercise 307. White to move.\n"
            "The king on f7 guards the rook on e8. Use a bishop sacrifice to deflect the king and win the rook. [%csl Rf7,Ye8][%cal Gd3g6,Ge3e8]"
        ),
        mainline_moves=[
            ("Bg6+", "A skewer-distraction tactic! Black must capture the bishop to avoid losing the rook for nothing. [%csl Gg6,Rf7,Ye8][%cal Gd3g6,Gg6e8]"),
            ("Kxg6", "Black's king captures on g6, leaving e8 unguarded."),
            ("Qxe8+", "White captures the rook with check, winning the exchange with a decisive advantage. Award 1 point. [%csl Ge8][%cal Ge3e8]")
        ]
    ))

    # 7. Exercise 05 (Book Exercise 308)
    games.append(make_game(
        event="Decoy - Exercise 05",
        round_num="12.25",
        result="1-0",
        fen="r1r3k1/4pp1p/6p1/p1q5/P2R3P/2Q5/5PP1/4R1K1 w - - 0 1",
        topic="Decoy",
        section="Book Exercises",
        initial_comment=(
            "Exercise 308. White to move.\n"
            "The black rook on c8 guards the queen on c5. Distract the rook away from the c-file. [%csl Rc8,Yc5][%cal Gd4d8,Gc3c5]"
        ),
        mainline_moves=[
            ("Rd8+", "White sacrifices the rook on the eighth rank with check, forcing Black's defending rook to abandon c5. [%csl Gd8,Rc8][%cal Gd4d8]"),
            ("Rxd8", "Black's rook captures on d8, dropping protection of the queen."),
            ("Qxc5", "White captures the queen on c5, winning a queen for a rook. Award 1 point. [%csl Gc5][%cal Gc3c5]")
        ]
    ))

    # 8. Exercise 06 (Book Exercise 309)
    games.append(make_game(
        event="Decoy - Exercise 06",
        round_num="12.26",
        result="1-0",
        fen="5rk1/1pp1n1p1/p2q3p/3p4/8/3B1Q1P/PP3PP1/4R1K1 w - - 0 1",
        topic="Decoy",
        section="Book Exercises",
        initial_comment=(
            "Exercise 309. White to move.\n"
            "Black's king on g8 guards the rook on f8. Distract the king away from f8. [%csl Rg8,Yf8][%cal Gd3h7,Gf3f8]"
        ),
        mainline_moves=[
            ("Bh7+", "White checks on h7, forcing the black king to capture and abandon the f8-rook. [%csl Gh7,Rg8][%cal Gd3h7]"),
            ("Kxh7", "Black's king captures the bishop."),
            ("Qxf8", "White captures the undefended rook on f8, winning the exchange. Award 1 point. [%csl Gf8][%cal Gf3f8]")
        ]
    ))

    # 9. Exercise 07 (Book Exercise 310)
    games.append(make_game(
        event="Decoy - Exercise 07",
        round_num="12.27",
        result="1-0",
        fen="1r1qnrk1/1pbb1ppp/p7/3pP3/1Q1P4/P1NB4/1P1N1PPP/R4RK1 w - - 0 1",
        topic="Decoy",
        section="Book Exercises",
        initial_comment=(
            "Exercise 310. White to move.\n"
            "White's queen eyes f8 along the open diagonal, but Black's king defends the rook. Deflect the king first. [%csl Rg8,Yf8][%cal Gd3h7,Gb4f8]"
        ),
        mainline_moves=[
            ("Bxh7+", "The classic Greek Gift-style deflection! Black's king is forced off g8. [%csl Gh7,Rg8][%cal Gd3h7]"),
            ("Kxh7", "Black captures the bishop, leaving the f8-rook unprotected."),
            ("Qxf8", "White captures the rook on f8, winning the exchange and a pawn. Award 1 point. [%csl Gf8][%cal Gb4f8]")
        ]
    ))

    # 10. Exercise 08 (Book Exercise 311)
    games.append(make_game(
        event="Decoy - Exercise 08",
        round_num="12.28",
        result="0-1",
        fen="r4k2/7p/5p1p/1B6/4b3/1PP3P1/1Q3q1P/2KR4 b - - 0 1",
        topic="Decoy",
        section="Book Exercises",
        initial_comment=(
            "Exercise 311. Black to move.\n"
            "White's queen on b2 guards the mating square c2. Deflect the queen away from its defensive post to force checkmate. [%csl Rb2,Yc2][%cal Ga8a1,Gf2c2]"
        ),
        mainline_moves=[
            ("Ra1+", "Black sacrifices the rook on a1, forcing White's queen away from the defense of c2. [%csl Ga1,Rb2][%cal Ga8a1]"),
            ("Qxa1", "White's queen is deflected to the corner."),
            ("Qc2#", "Checkmate! With the queen lured away, Black delivers mate on c2, supported by the e4-bishop. Award 1 point. [%csl Gc2,Rc1][%cal Gf2c2,Ye4c2]")
        ]
    ))

    # 11. Exercise 09 (Book Exercise 312)
    games.append(make_game(
        event="Decoy - Exercise 09",
        round_num="12.29",
        result="0-1",
        fen="6k1/5p1p/2q5/7p/p1P5/5QP1/P1R2PK1/3r4 b - - 0 1",
        topic="Decoy",
        section="Book Exercises",
        initial_comment=(
            "Exercise 312. Black to move.\n"
            "White's king on g2 defends the queen on f3. Distract the king away from the queen. [%csl Rg2,Yf3][%cal Gd1g1,Gc6f3]"
        ),
        mainline_moves=[
            ("Rg1+", "Black checks on g1 with the rook, compelling the king to leave the protection of f3. [%csl Gg1,Rg2][%cal Gd1g1]"),
            ("Kxg1", "White's king captures the rook."),
            ("Qxf3", "Black captures the undefended queen, winning a queen for a rook. Award 1 point. [%csl Gf3][%cal Gc6f3]")
        ]
    ))

    # 12. Exercise 10 (Book Exercise 313)
    games.append(make_game(
        event="Decoy - Exercise 10",
        round_num="12.30",
        result="1-0",
        fen="6k1/1pn2qpp/p1b5/3p4/1B3Q2/1P1B1P1P/P5P1/6K1 w - - 0 1",
        topic="Decoy",
        section="Book Exercises",
        initial_comment=(
            "Exercise 313. White to move.\n"
            "Black's king on g8 is the only defender of the queen on f7. Deflect the king away from f7. [%csl Rg8,Yf7][%cal Gd3h7,Gf4f7]"
        ),
        mainline_moves=[
            ("Bxh7+", "White sacrifices the bishop on h7 with check, distracting the king from the queen. [%csl Gh7,Rg8][%cal Gd3h7]"),
            ("Kxh7", "Black's king takes the bishop."),
            ("Qxf7", "White captures the queen on f7, securing a decisive material advantage. Award 1 point. [%csl Gf7][%cal Gf4f7]")
        ]
    ))

    # 13. Exercise 11 (Book Exercise 314)
    games.append(make_game(
        event="Decoy - Exercise 11",
        round_num="12.31",
        result="1-0",
        fen="3Qqk2/ppp5/5r2/8/8/1P2Pr2/P1PP4/2K3R1 w - - 0 1",
        topic="Decoy",
        section="Book Exercises",
        initial_comment=(
            "Exercise 314. White to move.\n"
            "White's queen attacks Black's queen on e8, guarded by the king on f8. Find the skewer-distraction sacrifice. [%csl Rf8,Ye8][%cal Gg1g8,Gd8e8]"
        ),
        mainline_moves=[
            ("Rg8+", "A skewer-distraction tactic! Black must capture the rook or lose the queen immediately. [%csl Gg8,Rf8,Ye8][%cal Gg1g8,Gg8e8]"),
            ("Kxg8", "Black's king captures on g8, leaving the e8-queen unprotected."),
            ("Qxe8+", "White captures the queen with check, emerging with a queen and two pawns against two rooks. Award 1 point. [%csl Ge8][%cal Gd8e8]")
        ]
    ))

    # 14. Exercise 12 (Book Exercise 315)
    games.append(make_game(
        event="Decoy - Exercise 12",
        round_num="12.32",
        result="0-1",
        fen="2b3k1/1pp5/7p/3Rp3/2PpP3/1PbPqQP1/6K1/1R6 b - - 0 1",
        topic="Decoy",
        section="Book Exercises",
        initial_comment=(
            "Exercise 315. Black to move.\n"
            "White's king on g2 protects the queen on f3. Use the dark-squared bishop to distract the king. [%csl Rg2,Yf3][%cal Gc8h3,Ge3f3]"
        ),
        mainline_moves=[
            ("Bh3+", "Black checks on h3, forcing White's king away from the f3-square. [%csl Gh3,Rg2][%cal Gc8h3]"),
            ("Kxh3", "White's king must take the bishop."),
            ("Qxf3", "Black captures the queen on f3, gaining a queen and bishop for two rooks. Award 1 point. [%csl Gf3][%cal Ge3f3]")
        ]
    ))

    # 15. Exercise 13 (Book Exercise 316)
    games.append(make_game(
        event="Decoy - Exercise 13",
        round_num="12.33",
        result="1-0",
        fen="1k3r1r/pp3q2/2p1NpQ1/4p1Pp/1P5P/1PP5/5n2/2KR3R w - - 0 1",
        topic="Decoy",
        section="Book Exercises",
        initial_comment=(
            "Exercise 316. White to move.\n"
            "Black's rook on f8 guards the queen on f7. Force the rook off the f-file to leave the queen undefended. [%csl Rf8,Yf7][%cal Gd1d8,Gg6f7]"
        ),
        mainline_moves=[
            ("Rd8+", "White checks on d8, forcing the f8-rook to capture and abandon the defense of f7. [%csl Gd8,Rf8][%cal Gd1d8]"),
            ("Rxd8", "Black's rook takes on d8."),
            ("Qxf7", "White captures the queen on f7, winning a queen for a rook. Award 1 point. [%csl Gf7][%cal Gg6f7]")
        ]
    ))

    # 16. Exercise 14 (Book Exercise 317)
    games.append(make_game(
        event="Decoy - Exercise 14",
        round_num="12.34",
        result="1-0",
        fen="4r1k1/1p3p2/p2p1Bp1/3P1bP1/8/6KP/1P6/4R3 w - - 0 1",
        topic="Decoy",
        section="Book Exercises",
        initial_comment=(
            "Exercise 317. White to move.\n"
            "Black's king on g8 guards the rook on e8. Distract the king away from e8. [%csl Rg8,Ye8][%cal Gf6g7,Ge1e8]"
        ),
        mainline_moves=[
            ("Bg7+", "White checks on g7 with the bishop, luring the king away from the protection of the e8-rook. [%csl Gg7,Rg8][%cal Gf6g7]"),
            ("Kxg7", "Black's king captures the bishop."),
            ("Rxe8", "White captures the undefended rook on e8, winning the exchange. Award 1 point. [%csl Ge8][%cal Ge1e8]")
        ]
    ))

    # 17. Exercise 15 (Book Exercise 318)
    games.append(make_game(
        event="Decoy - Exercise 15",
        round_num="12.35",
        result="0-1",
        fen="8/5k2/p7/r7/2R2K2/8/2p5/8 b - - 0 1",
        topic="Decoy",
        section="Book Exercises",
        initial_comment=(
            "Exercise 318. Black to move.\n"
            "White's rook on c4 controls the c-file and blocks promotion. Offer the rook along the fourth rank to decoy White's rook away from c4. [%csl Rc4,Gc2][%cal Ga5a4,Gc2c1]"
        ),
        mainline_moves=[
            ("Ra4", "Black offers the rook on a4, pinning White's rook against the king on f4 while vacating the c-file blockade. [%csl Ga4,Rc4,Yf4][%cal Ga5a4,Ga4f4]"),
            ("Rxa4", "White's rook captures on a4, abandoning the c-file."),
            ("c1=Q+", "Black promotes the pawn to a queen with check, emerging with a winning endgame. Award 1 point. [%csl Gc1][%cal Gc2c1]")
        ]
    ))

    # 18. Exercise 16 (Book Exercise 319)
    games.append(make_game(
        event="Decoy - Exercise 16",
        round_num="12.36",
        result="0-1",
        fen="6k1/5pp1/7p/3b4/1p1P4/pP4PP/P4P2/2NqQK2 b - - 0 1",
        topic="Decoy",
        section="Book Exercises",
        initial_comment=(
            "Exercise 319. Black to move.\n"
            "White's king on f1 guards the queen on e1. Distract the king away from the first rank. [%csl Rf1,Ye1][%cal Gd5g2,Gd1e1]"
        ),
        mainline_moves=[
            ("Bg2+", "Black checks on g2 with the bishop, forcing the white king to leave the queen undefended. [%csl Gg2,Rf1][%cal Gd5g2]"),
            ("Kxg2", "White's king captures on g2."),
            ("Qxe1", "Black captures the queen on e1, winning a queen for a minor piece. Award 1 point. [%csl Ge1][%cal Gd1e1]")
        ]
    ))

    # 19. Exercise 17 (Book Exercise 320)
    games.append(make_game(
        event="Decoy - Exercise 17",
        round_num="12.37",
        result="1-0",
        fen="4r1k1/6pp/p1pQ2b1/3pq3/7P/6N1/PP4P1/5R1K w - - 0 1",
        topic="Decoy",
        section="Book Exercises",
        initial_comment=(
            "Exercise 320. White to move.\n"
            "Black's rook on e8 defends the queen on e5. Deflect the rook away from the e-file. [%csl Re8,Ye5][%cal Gf1f8,Gd6e5]"
        ),
        mainline_moves=[
            ("Rf8+", "White checks on f8, compelling Black's rook to capture and drop the defense of e5. [%csl Gf8,Re8][%cal Gf1f8]"),
            ("Rxf8", "Black's rook captures on f8."),
            ("Qxe5", "White captures the queen on e5, winning a queen for a rook. Award 1 point. [%csl Ge5][%cal Gd6e5]")
        ]
    ))

    # 20. Exercise 18 (Book Exercise 321)
    games.append(make_game(
        event="Decoy - Exercise 18",
        round_num="12.38",
        result="0-1",
        fen="5rk1/7p/1p1N1p2/2p1p2P/2P1P1b1/P2P1P2/4K3/R1BQ2q1 b - - 0 1",
        topic="Decoy",
        section="Book Exercises",
        initial_comment=(
            "Exercise 321. Black to move.\n"
            "White's king on e2 protects the queen on d1. Use a skewer-distraction check to win the queen. [%csl Re2,Yd1][%cal Gg4f3,Gg1d1]"
        ),
        mainline_moves=[
            ("Bxf3+", "A skewer-distraction tactic! White must capture on f3 or lose the queen for nothing. [%csl Gf3,Re2,Yd1][%cal Gg4f3,Gf3d1]"),
            ("Kxf3", "White's king captures the bishop, abandoning the d1-queen."),
            ("Qxd1+", "Black captures the queen with check and secures a decisive material advantage. Award 1 point. [%csl Gd1][%cal Gg1d1]")
        ]
    ))

    # 21. Exercise 19 (Book Exercise 322)
    games.append(make_game(
        event="Decoy - Exercise 19",
        round_num="12.39",
        result="1-0",
        fen="r1bqkb1r/ppp1nppp/8/3B4/4n3/2p2N2/PPP2PPP/R1BQR1K1 w kq - 0 1",
        topic="Decoy",
        section="Book Exercises",
        initial_comment=(
            "Exercise 322. White to move.\n"
            "Black's king on e8 guards the queen on d8. Deflect the king away from the queen. [%csl Re8,Yd8][%cal Gd5f7,Gd1d8]"
        ),
        mainline_moves=[
            ("Bxf7+", "White sacrifices the bishop on f7 with check, deflecting Black's king away from d8. [%csl Gf7,Re8][%cal Gd5f7]"),
            ("Kxf7", "Black's king is forced to capture on f7."),
            ("Qxd8", "White captures the undefended queen on d8 with a huge material advantage. Award 1 point. [%csl Gd8][%cal Gd1d8]")
        ]
    ))

    # 22. Exercise 20 (Book Exercise 323)
    games.append(make_game(
        event="Decoy - Exercise 20",
        round_num="12.40",
        result="0-1",
        fen="7k/1p4p1/1P5p/8/pBPR2b1/P2P2Pn/3N1r1P/7K b - - 0 1",
        topic="Decoy",
        section="Book Exercises",
        initial_comment=(
            "Exercise 323. Black to move.\n"
            "White's knight on d2 guards the critical f3-square. Distract the knight from its defensive post to deliver checkmate. [%csl Rd2,Yf3][%cal Gf2f1,Gg4f3]"
        ),
        mainline_moves=[
            ("Rf1+", "Black sacrifices the rook on f1, distracting the knight from guarding f3. [%csl Gf1,Rd2][%cal Gf2f1]"),
            ("Nxf1", "White's knight captures the rook, abandoning f3."),
            ("Bf3#", "Checkmate! With the knight deflected, the light-squared bishop delivers mate on f3. Award 1 point. [%csl Gf3,Rh1][%cal Gg4f3]")
        ],
        sidelines=[
            (0, [
                ("Kg2", "Stepping out of check with the king does not prevent checkmate either."),
                ("Rg1#", "Checkmate! The rook swings to g1, sealed in by the knight on h3. [%csl Gg1,Rh1][%cal Gf2g1]")
            ])
        ]
    ))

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
