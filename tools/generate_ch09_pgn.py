#!/usr/bin/env python3
"""
tools/generate_ch09_pgn.py - Generate Chapter 09: Discovered Check and Double Check PGN.
Strictly complies with Curriculum Standards and docs/validate_pgn.py.
"""

import os
import chess
import chess.pgn

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUTPUT_PGN_DB = os.path.join(REPO_ROOT, "My Courses PGN Database", "giannatos_workbook", "Chapter09_Discovered_check.pgn")
OUTPUT_PGN_CH = os.path.join(REPO_ROOT, "chapters", "giannatos_workbook", "Chapter09_Discovered_check", "Chapter09_Discovered_check.pgn")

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
            if branch_idx == -1:
                parent_node = game
                b_var = game.board()
            else:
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

    # 1. Theory 01 - Discovered Check Basic Concept
    g1 = make_game(
        event="Discovered Check - Basic Concept",
        round_num="9.01",
        result="1-0",
        fen="1k2B1R1/p7/1pp5/8/3b4/6P1/2r2PKP/8 w - - 0 1",
        topic="Discovered Check Fundamentals",
        section="Theory",
        initial_comment=(
            "A discovered check occurs when a piece moves out of the way, uncovering an attack on the opposing king from another friendly piece. "
            "Because the opponent is in check, they must respond immediately to defend their king, leaving little or no time to address any secondary threat created by the moving piece.\n\n"
            "Guided Practice: White to move. Move the bishop to deliver a discovered check from the rook while simultaneously attacking Black's rook on c2. [%csl Gg8,Rc2][%cal Ge8g6,Gg8b8,Gg6c2]"
        ),
        mainline_moves=[
            ("Bg6+", "White moves the bishop to g6, delivering a discovered check from the rook on g8 to the king on b8 while directly attacking the rook on c2. [%csl Kb8,Rc2][%cal Rg8b8,Rg6c2]"),
            ("Kb7", "The king steps out of check, but Black cannot save the attacked rook on c2."),
            ("Bxc2", "White captures the rook and secures a decisive material advantage. Award 1 point.")
        ],
        sidelines=[
            (0, [
                ("Kc7", "Stepping to c7 fails to defend the rook on c2."),
                ("Bxc2", "White captures the rook with an easily winning position.")
            ])
        ]
    )
    games.append(g1)

    # 2. Theory 02 - Double Check Basic Concept
    g2 = make_game(
        event="Double Check - Basic Concept",
        round_num="9.02",
        result="1-0",
        fen="3rkn2/3p4/8/8/4B3/8/8/2K1R3 w - - 0 1",
        topic="Double Check Fundamentals",
        section="Theory",
        initial_comment=(
            "A double check occurs when both the moving piece and the newly uncovered piece attack the enemy king simultaneously. "
            "A double check is exceptionally powerful because the defender cannot block two checking lines at once or capture two pieces in a single turn; the king MUST move.\n\n"
            "Guided Practice: White to move. Find a bishop move that delivers double check and instantly ends the game. [%csl Ge8][%cal Ge4g6,Ge1e8]"
        ),
        mainline_moves=[
            ("Bg6#", "Double check and checkmate! The bishop delivers check along the diagonal while the rook delivers check along the open e-file. Because neither piece can be captured nor both lines blocked, and Black's king has no legal retreat squares, the game is over. [%csl Ke8,Gg6,Ge1][%cal Rg6e8,Re1e8]")
        ],
        sidelines=[
            (-1, [
                ("Bc6+", "A single discovered check allows Black defensive resources."),
                ("Ne6", "Black simply interposes the knight on e6 to shield the king, parrying the single check.")
            ])
        ]
    )
    games.append(g2)

    # 3. Exercise 01 (Book Ex. 239)
    g3 = make_game(
        event="Discovered Check - Exercise 01",
        round_num="9.21",
        result="0-1",
        fen="5k2/5p1p/8/Q7/pP2PP2/1b4P1/2r5/3K4 b - - 0 1",
        topic="Discovered Check Fundamentals",
        section="Book Exercises",
        initial_comment=(
            "Guided Exercise 9-1 (Book Ex. 239): Black to move. The bishop on b3 aligns with White's king on d1. "
            "Move the rook with check to round up the queen on a5. [%csl Gd1,Qa5][%cal Gc2c5,Gb3d1,Gc5a5]"
        ),
        mainline_moves=[
            ("Rc5+", "Black moves the rook to c5, delivering a discovered check from the bishop on b3 while attacking the queen on a5. [%csl Kd1,Qa5][%cal Rb3d1,Rc5a5]"),
            ("Ke1", "White steps the king out of check, but the queen is lost."),
            ("Rxa5", "Black captures the queen and holds a decisive material lead. Award 1 point.")
        ],
        sidelines=[
            (0, [
                ("Kd2", "Stepping toward the center does not prevent the queen capture."),
                ("Rxa5", "Black captures the queen with an overwhelming advantage.")
            ])
        ]
    )
    games.append(g3)

    # 4. Exercise 02 (Book Ex. 240)
    g4 = make_game(
        event="Discovered Check - Exercise 02",
        round_num="9.22",
        result="1-0",
        fen="8/1R1B1k1p/2P2pp1/4b3/8/5pPP/2r5/5K2 w - - 0 1",
        topic="Discovered Check Fundamentals",
        section="Book Exercises",
        initial_comment=(
            "Exercise 9-2 (Book Ex. 240): White to move. White's rook on b7 targets Black's king on f7 along the seventh rank. "
            "Find a discovered check that snares Black's active rook on c2. [%csl Kf7,Rc2][%cal Gd7f5,Gb7f7,Gf5c2]"
        ),
        mainline_moves=[
            ("Bf5+", "By moving the bishop to f5, White delivers a discovered check along the seventh rank and directly attacks the rook on c2. [%csl Kf7,Rc2][%cal Rb7f7,Rf5c2]"),
            ("Kf8", "Black's king retreats from the check."),
            ("Bxc2", "White captures the rook and secures a winning position. Award 1 point.")
        ],
        sidelines=[
            (0, [
                ("Ke8", "Retreating toward the center leaves the c2-rook completely unguarded."),
                ("Bxc2", "White secures the full rook.")
            ])
        ]
    )
    games.append(g4)

    # 5. Exercise 03 (Book Ex. 241)
    g5 = make_game(
        event="Discovered Check - Exercise 03",
        round_num="9.23",
        result="0-1",
        fen="8/6p1/8/PK2R3/2r4P/1k4P1/4bP2/8 b - - 0 1",
        topic="Discovered Check Fundamentals",
        section="Book Exercises",
        initial_comment=(
            "Exercise 9-3 (Book Ex. 241): Black to move. The dark-squared bishop on e2 lines up against White's king on b5. "
            "Unleash a discovered check while attacking White's rook on e5. [%csl Kb5,Re5][%cal Gc4e4,Ge2b5,Ge4e5]"
        ),
        mainline_moves=[
            ("Re4+", "Black swings the rook to e4, shielding the bishop, delivering a discovered check, and counterattacking the rook on e5. [%csl Kb5,Re5][%cal Re2b5,Re4e5]"),
            ("Kc6", "The king moves out of check."),
            ("Rxe5", "Black captures the rook and converts the material advantage easily. Award 1 point.")
        ],
        sidelines=[
            (0, [
                ("Kb6", "Stepping back to b6 fails to save the exposed rook."),
                ("Rxe5", "Black captures the rook cleanly.")
            ])
        ]
    )
    games.append(g5)

    # 6. Exercise 04 (Book Ex. 242)
    g6 = make_game(
        event="Discovered Check - Exercise 04",
        round_num="9.24",
        result="0-1",
        fen="1r3k1r/p4pp1/P3p3/2Bp2P1/B7/8/1P4Pb/R4R1K b - - 0 1",
        topic="Discovered Check Fundamentals",
        section="Book Exercises",
        initial_comment=(
            "Exercise 9-4 (Book Ex. 242): Black to move. White has just checked Black's king with the bishop on c5. "
            "Block the check with a counter-discovered check of your own! [%csl Kh1,Bc5][%cal Gh2d6,Rh8h1,Gd6c5]"
        ),
        mainline_moves=[
            ("Bd6+", "Blocking the check with the bishop while unleashing a discovered check from the rook on h8 against White's king on h1. [%csl Kh1,Bc5][%cal Rh8h1,Rd6c5]"),
            ("Kg1", "White's king must step aside to break the check."),
            ("Bxc5+", "Black captures the bishop on c5 with another tempo, maintaining a winning material advantage. Award 1 point.")
        ]
    )
    games.append(g6)

    # 7. Exercise 05 (Book Ex. 243)
    g7 = make_game(
        event="Discovered Check - Exercise 05",
        round_num="9.25",
        result="0-1",
        fen="7r/4N3/3p4/3P2pk/4P3/4q1P1/1P4P1/5Q1K b - - 0 1",
        topic="Discovered Check Fundamentals",
        section="Book Exercises",
        initial_comment=(
            "Exercise 9-5 (Book Ex. 243): Black to move. A rare aesthetic geometry where a king advance delivers discovered checkmate! [%csl Kh1][%cal Gh5g4,Rh8h1]"
        ),
        mainline_moves=[
            ("Kg4#", "A rare situation where stepping the king forward causes discovered checkmate! The rook on h8 checks the king along the h-file, while Black's queen covers all escape routes. [%csl Kh1,Gg4][%cal Rh8h1]")
        ]
    )
    games.append(g7)

    # 8. Exercise 06 (Book Ex. 244)
    g8 = make_game(
        event="Discovered Check - Exercise 06",
        round_num="9.26",
        result="0-1",
        fen="2b5/p4p2/2p1rPkp/P1R3PN/1p2p1K1/1P1p4/3R1P2/8 b - - 0 1",
        topic="Discovered Check Fundamentals",
        section="Book Exercises",
        initial_comment=(
            "Exercise 9-6 (Book Ex. 244): Black to move. The light-squared bishop on c8 points directly toward White's king on g4. "
            "Use a discovered check to harvest the rook on c5. [%csl Kg4,Rc5][%cal Ge6e5,Gc8g4,Ge5c5]"
        ),
        mainline_moves=[
            ("Re5+", "Black shifts the rook to e5 with discovered check from the bishop, simultaneously attacking the rook on c5. [%csl Kg4,Rc5][%cal Rc8g4,Re5c5]"),
            ("Kf4", "White steps out of check."),
            ("Rxc5", "Black captures the rook, dismantling White's initiative. Award 1 point.")
        ],
        sidelines=[
            (0, [
                ("Kh4", "Stepping into the corner leaves the c5-rook undefended."),
                ("Rxc5", "Black takes the rook cleanly.")
            ])
        ]
    )
    games.append(g8)

    # 9. Exercise 07 (Book Ex. 245)
    g9 = make_game(
        event="Discovered Check - Exercise 07",
        round_num="9.27",
        result="1-0",
        fen="4r3/1k5p/p2p4/2pN4/P1P2P1q/5Q1P/1P5K/8 w - - 0 1",
        topic="Discovered Check Fundamentals",
        section="Book Exercises",
        initial_comment=(
            "Exercise 9-7 (Book Ex. 245): White to move. White's queen on f3 aligns with Black's king on b7 along the long diagonal. "
            "Unleash a discovered check with the knight to win material. [%csl Kb7,Re8][%cal Gd5f6,Gf3b7,Gf6e8]"
        ),
        mainline_moves=[
            ("Nf6+", "White springs the knight to f6, uncovering a diagonal check from the queen to Black's king while attacking the rook on e8. [%csl Kb7,Re8][%cal Rf3b7,Rf6e8]"),
            ("Kc8", "Black's king moves out of check."),
            ("Nxe8", "White captures the rook and remains up a full piece with a winning position. Award 1 point.")
        ],
        sidelines=[
            (0, [
                ("Kb8", "Fleeing to b8 does not save the rook on e8."),
                ("Nxe8", "White wins the rook cleanly.")
            ])
        ]
    )
    games.append(g9)

    # 10. Exercise 08 (Book Ex. 246)
    g10 = make_game(
        event="Discovered Check - Exercise 08",
        round_num="9.28",
        result="0-1",
        fen="r1b1k1nr/pp2qpbp/4p1p1/2pP2N1/2Bn4/2NP4/PPP2PPP/R1BQK2R b KQkq - 0 1",
        topic="Discovered Check Fundamentals",
        section="Book Exercises",
        initial_comment=(
            "Exercise 9-8 (Book Ex. 246): Black to move. Black's queen on e7 looks through the pawn on e6 toward White's king on e1. "
            "Capture in the center with a discovered check to win a minor piece. [%csl Ke1,Bc4][%cal Ge6d5,Ge7e1,Gd5c4]"
        ),
        mainline_moves=[
            ("exd5+", "Black captures the pawn, opening the e-file with discovered check while attacking the bishop on c4. [%csl Ke1,Bc4][%cal Re7e1,Rd5c4]"),
            ("Be3", "White blocks the check with the bishop."),
            ("dxc4", "Black captures the bishop on c4, winning a clean minor piece. Award 1 point.")
        ],
        sidelines=[
            (0, [
                ("Ne2", "Interposing the knight also drops the unprotected bishop."),
                ("dxc4", "Black wins the bishop and enjoys a completely winning position.")
            ])
        ]
    )
    games.append(g10)

    # 11. Exercise 09 (Book Ex. 247)
    g11 = make_game(
        event="Discovered Check - Exercise 09",
        round_num="9.29",
        result="1-0",
        fen="8/5p1k/b1p2q1p/2b3pP/2P1Pp2/6P1/P1Q3K1/5R2 w - - 0 1",
        topic="Discovered Check Fundamentals",
        section="Book Exercises",
        initial_comment=(
            "Exercise 9-9 (Book Ex. 247): White to move. White's queen on c2 shares the c2-h7 diagonal with Black's king on h7. "
            "Advance the pawn with discovered check to harvest the queen. [%csl Kh7,Qf6][%cal Ge4e5,Gc2h7,Ge5f6]"
        ),
        mainline_moves=[
            ("e5+", "White pushes the pawn to e5, delivering a discovered check along the diagonal while attacking the queen on f6. [%csl Kh7,Qf6][%cal Rc2h7,Re5f6]"),
            ("Kg8", "The king retreats to avoid the check."),
            ("exf6", "White captures the queen for nothing, guaranteeing an easy technical victory. Award 1 point.")
        ],
        sidelines=[
            (0, [
                ("Qg6", "Attempting to shield the king by interposing the queen fails completely."),
                ("hxg6+", "White captures the queen with check, winning comfortably.")
            ])
        ]
    )
    games.append(g11)

    # 12. Exercise 10 (Book Ex. 248)
    g12 = make_game(
        event="Discovered Check - Exercise 10",
        round_num="9.30",
        result="0-1",
        fen="r1bq1rk1/pppp1ppp/1bn5/3Pp3/2B1P3/N1P2N2/PP1Q1nPP/R1B2RK1 b - - 0 1",
        topic="Discovered Check Fundamentals",
        section="Book Exercises",
        initial_comment=(
            "Exercise 9-10 (Book Ex. 248): Black to move. The bishop on b6 targets White's king on g1. "
            "Move the f2-knight with discovered check to round up the queen on d2. [%csl Kg1,Qd2][%cal Gf2e4,Gb6g1,Ge4d2]"
        ),
        mainline_moves=[
            ("Nxe4+", "Black leaps the knight to e4, uncovering a discovered check from the bishop on b6 while directly attacking the queen on d2. [%csl Kg1,Qd2][%cal Rb6g1,Re4d2]"),
            ("Kh1", "White's king ducks into the corner."),
            ("Nxd2", "Black captures the queen, establishing a decisive advantage. Award 1 point.")
        ]
    )
    games.append(g12)

    # 13. Exercise 11 (Book Ex. 249)
    g13 = make_game(
        event="Discovered Check - Exercise 11",
        round_num="9.31",
        result="0-1",
        fen="5rk1/4b1pp/2Ppb3/2p2p1n/4N3/3QP2P/3PN1P1/B4K1R b - - 0 1",
        topic="Discovered Check Fundamentals",
        section="Book Exercises",
        initial_comment=(
            "Exercise 9-11 (Book Ex. 249): Black to move. Black's rook on f8 lines up against White's king on f1. "
            "Pawn capture uncovers a discovered check that claims the queen on d3. [%csl Kf1,Qd3][%cal Gf5e4,Gf8f1,Ge4d3]"
        ),
        mainline_moves=[
            ("fxe4+", "Black captures on e4 with a pawn, opening the f-file with discovered check and attacking the queen on d3. [%csl Kf1,Qd3][%cal Rf8f1,Re4d3]"),
            ("Kg1", "White's king steps to g1 to escape check."),
            ("exd3", "Black captures the queen and holds an overwhelming material superiority. Award 1 point.")
        ]
    )
    games.append(g13)

    # 14. Exercise 12 (Book Ex. 250)
    g14 = make_game(
        event="Discovered Check - Exercise 12",
        round_num="9.32",
        result="0-1",
        fen="3r2k1/p4p2/1pQ3p1/2p2b1p/7P/1P6/P1r3P1/1K3R2 b - - 0 1",
        topic="Discovered Check Fundamentals",
        section="Book Exercises",
        initial_comment=(
            "Exercise 9-12 (Book Ex. 250): Black to move. The bishop on f5 points toward White's king on b1. "
            "Unleash a discovered check with the c2-rook to capture White's rook on f1. [%csl Kb1,Rf1][%cal Gc2f2,Gf5b1,Gf2f1]"
        ),
        mainline_moves=[
            ("Rf2+", "Black shifts the rook to f2, delivering a discovered check from the bishop on f5 while attacking the rook on f1. [%csl Kb1,Rf1][%cal Rf5b1,Rf2f1]"),
            ("Kc1", "White's king flees to c1."),
            ("Rxf1+", "Black captures the rook on f1 with check, giving Black two rooks, a bishop, and pawns for the queen. Award 1 point.")
        ],
        sidelines=[
            (0, [
                ("Ka1", "Stepping into the corner changes nothing."),
                ("Rxf1+", "Black still captures the rook on f1 with check.")
            ])
        ]
    )
    games.append(g14)

    # 15. Exercise 13 (Book Ex. 251)
    g15 = make_game(
        event="Discovered Check - Exercise 13",
        round_num="9.33",
        result="1-0",
        fen="3r3k/p3qp1p/3bpNpP/1p6/4pP1Q/2B2P2/PP5P/7K w - - 0 1",
        topic="Discovered Check Fundamentals",
        section="Book Exercises",
        initial_comment=(
            "Exercise 9-13 (Book Ex. 251): White to move. White's bishop on c3 points toward Black's king on h8. "
            "Discover a check with the knight to claim Black's queen on e7. [%csl Kh8,Qe7][%cal Gf6d5,Gc3h8,Gd5e7]"
        ),
        mainline_moves=[
            ("Nd5+", "White leaps the knight to d5, uncovering a discovered check from the bishop on c3 while attacking the queen on e7. [%csl Kh8,Qe7][%cal Rc3h8,Rd5e7]"),
            ("Kg8", "Black's king steps away from the diagonal check."),
            ("Nxe7+", "White captures the queen with check, winning the game comfortably. Award 1 point.")
        ],
        sidelines=[
            (0, [
                ("Be5", "Interposing the bishop on the long diagonal drops the queen immediately."),
                ("Qxe7", "White captures the queen and retains an overwhelming attack.")
            ]),
            (0, [
                ("e5", "Pushing the e-pawn to block the bishop leaves the queen defenseless."),
                ("Nxe7+", "White collects the queen with check.")
            ])
        ]
    )
    games.append(g15)

    # 16. Exercise 14 (Book Ex. 252)
    g16 = make_game(
        event="Discovered Check - Exercise 14",
        round_num="9.34",
        result="0-1",
        fen="8/pp6/1bpR4/4P3/1P2kP1R/P3r3/5K2/8 b - - 0 1",
        topic="Discovered Check Fundamentals",
        section="Book Exercises",
        initial_comment=(
            "Exercise 9-14 (Book Ex. 252): Black to move. The bishop on b6 lines up with White's king on f2. "
            "Swing the rook with discovered check to win the rook on h4. [%csl Kf2,Rh4][%cal Ge3h3,Gb6f2,Gh3h4]"
        ),
        mainline_moves=[
            ("Rh3+", "Black swings the rook to h3, giving a discovered check from the bishop on b6 and attacking the rook on h4. [%csl Kf2,Rh4][%cal Rb6f2,Rh3h4]"),
            ("Ke2", "White steps the king out of check."),
            ("Rxh4", "Black captures the rook and converts the piece advantage without difficulty. Award 1 point.")
        ],
        sidelines=[
            (0, [
                ("Kg2", "Moving toward the kingside does not protect the rook."),
                ("Rxh4", "Black captures the rook cleanly.")
            ])
        ]
    )
    games.append(g16)

    # 17. Exercise 15 (Book Ex. 253)
    g17 = make_game(
        event="Discovered Check - Exercise 15",
        round_num="9.35",
        result="1-0",
        fen="r3k2r/3bnR1p/2pp1p2/1p3P1B/p2P4/8/PP3P2/2K3R1 w - - 0 1",
        topic="Discovered Check Fundamentals",
        section="Book Exercises",
        initial_comment=(
            "Exercise 9-15 (Book Ex. 253): White to move. White's bishop on h5 aligns with Black's king on e8. "
            "Use a discovered check along the seventh rank to win the corner rook on h8. [%csl Ke8,Rh8][%cal Gf7h7,Gh5e8,Gh7h8]"
        ),
        mainline_moves=[
            ("Rxh7+", "White captures the pawn on h7, uncovering a discovered check from the bishop on h5 and attacking the rook on h8. [%csl Ke8,Rh8][%cal Rh5e8,Rh7h8]"),
            ("Kd8", "The king retreats to d8 to escape the check."),
            ("Rxh8+", "White captures the rook with check, winning significant material. Award 1 point.")
        ],
        sidelines=[
            (0, [
                ("Kf8", "Stepping toward the rook also fails to prevent the capture."),
                ("Rxh8+", "White wins the rook with check.")
            ])
        ]
    )
    games.append(g17)

    # 18. Exercise 16 (Book Ex. 254)
    g18 = make_game(
        event="Discovered Check - Exercise 16",
        round_num="9.36",
        result="1-0",
        fen="r1bq1rk1/pppp2pp/3b1p2/5p2/2PP3B/PQP1PN2/5PPP/R3K2R w KQ - 0 1",
        topic="Discovered Check Fundamentals",
        section="Book Exercises",
        initial_comment=(
            "Exercise 9-16 (Book Ex. 254): White to move. White's queen on b3 shares the diagonal with Black's king on g8. "
            "Push the pawn with discovered check to win a minor piece. [%csl Kg8,Bd6][%cal Gc4c5,Gb3g8,Gc5d6]"
        ),
        mainline_moves=[
            ("c5+", "White pushes the pawn to c5, uncovering a discovered check from the queen on b3 while attacking the bishop on d6. [%csl Kg8,Bd6][%cal Rb3g8,Rc5d6]"),
            ("Kh8", "The king ducks into the corner."),
            ("cxd6", "White captures the bishop, establishing a winning material superiority. Award 1 point.")
        ],
        sidelines=[
            (0, [
                ("Rf7", "Interposing the rook does not save the bishop on d6."),
                ("cxd6", "White wins the minor piece cleanly.")
            ])
        ]
    )
    games.append(g18)

    # 19. Exercise 17 (Book Ex. 255)
    g19 = make_game(
        event="Discovered Check - Exercise 17",
        round_num="9.37",
        result="1-0",
        fen="3r2k1/5Rbp/1n4p1/8/2B5/2n5/5PPP/4R1K1 w - - 0 1",
        topic="Discovered Check Fundamentals",
        section="Book Exercises",
        initial_comment=(
            "Exercise 9-17 (Book Ex. 255): White to move. White's bishop on c4 aligns with Black's king on g8. "
            "Deliver a discovered check with the rook to round up the d8-rook. [%csl Kg8,Rd8][%cal Gf7d7,Gc4g8,Gd7d8]"
        ),
        mainline_moves=[
            ("Rd7+", "White moves the rook to d7, uncovering a diagonal check from the bishop on c4 while attacking the rook on d8. [%csl Kg8,Rd8][%cal Rc4g8,Rd7d8]"),
            ("Nxc4", "Black eliminates the checking bishop as the best defense."),
            ("Rxd8+", "White captures the rook with check, securing a winning material balance. Award 1 point.")
        ],
        sidelines=[
            (0, [
                ("Kh8", "Stepping into the corner walks into an instant checkmate."),
                ("Rxd8#", "White checkmates the black king.")
            ])
        ]
    )
    games.append(g19)

    # 20. Exercise 18 (Book Ex. 256)
    g20 = make_game(
        event="Discovered Check - Exercise 18",
        round_num="9.38",
        result="0-1",
        fen="1r1q1rk1/p4ppp/b3p3/2N5/2nP3P/P1N1P1b1/2P1K1P1/1RBQ3R b - - 0 1",
        topic="Discovered Check Fundamentals",
        section="Book Exercises",
        initial_comment=(
            "Exercise 9-18 (Book Ex. 256): Black to move. The bishop on a6 lines up with White's king on e2. "
            "Choose the correct knight move to deliver discovered check and snare White's queen. [%csl Ke2,Qd1][%cal Gc4b2,Ga6e2,Gb2d1]"
        ),
        mainline_moves=[
            ("Nb2+", "Black leaps the knight to b2, uncovering a discovered check from the bishop on a6 while attacking the queen on d1. [%csl Ke2,Qd1][%cal Ra6e2,Rb2d1]"),
            ("Nxa6", "White captures the bishop on a6 with the knight."),
            ("Nxd1", "Black captures the queen and holds a decisive material lead. Award 1 point.")
        ],
        sidelines=[
            (-1, [
                ("Nxe3+", "Delivering check by capturing the e3-pawn is ineffective because White's king can capture the knight while escaping check."),
                ("Kxe3", "White simply captures the knight with the king, escaping danger.")
            ])
        ]
    )
    games.append(g20)

    # 21. Exercise 19 (Book Ex. 257)
    g21 = make_game(
        event="Discovered Check - Exercise 19",
        round_num="9.39",
        result="1-0",
        fen="r4b1r/p2knp2/1ppNq2p/4p1p1/8/P4N1P/1PP2PP1/R2QK2R w KQ - 0 1",
        topic="Discovered Check Fundamentals",
        section="Book Exercises",
        initial_comment=(
            "Exercise 9-19 (Book Ex. 257): White to move. White's queen on d1 looks directly up the d-file at Black's king on d7. "
            "Capture with discovered check to claim the rook in the corner. [%csl Kd7,Rh8][%cal Gd6f7,Gd1d7,Gf7h8]"
        ),
        mainline_moves=[
            ("Nxf7+", "White captures on f7 with the knight, opening the d-file with discovered check while attacking the rook on h8. [%csl Kd7,Rh8][%cal Rd1d7,Rf7h8]"),
            ("Kc7", "Black's king moves to safety."),
            ("Nxh8", "White captures the rook, winning material and a dominant position. Award 1 point.")
        ],
        sidelines=[
            (0, [
                ("Ke8", "Retreating to the eighth rank also fails to protect the rook on h8."),
                ("Nxh8", "White claims the rook with an easily winning position.")
            ])
        ]
    )
    games.append(g21)

    # 22. Exercise 20 (Book Ex. 258)
    g22 = make_game(
        event="Discovered Check - Exercise 20",
        round_num="9.40",
        result="0-1",
        fen="r1b1kb1N/ppppq1pp/2n5/8/2Bpn3/8/PPP2PPP/RNBQK2R b KQq - 0 1",
        topic="Discovered Check Fundamentals",
        section="Book Exercises",
        initial_comment=(
            "Exercise 9-20 (Book Ex. 258): Black to move. Black's queen on e7 looks directly down the e-file at White's king on e1. "
            "Spring the knight with discovered check to win White's queen. [%csl Ke1,Qd1][%cal Ge4c3,Ge7e1,Gc3d1]"
        ),
        mainline_moves=[
            ("Nc3+", "Black leaps the knight to c3, uncovering a discovered check from the queen on e7 while attacking the queen on d1. [%csl Ke1,Qd1][%cal Re7e1,Rc3d1]"),
            ("Be2", "White interposes the bishop to block the check."),
            ("Nxd1", "Black captures the queen and holds a winning advantage. Award 1 point.")
        ],
        sidelines=[
            (0, [
                ("Qe2", "Interposing the queen does not save it since the c3-knight covers e2."),
                ("Nxe2", "Black captures the queen directly.")
            ])
        ]
    )
    games.append(g22)

    # 23. Exercise 21 (Book Ex. 259)
    g23 = make_game(
        event="Double Check - Exercise 21",
        round_num="9.41",
        result="1-0",
        fen="1k1N2R1/1pp4n/p2p4/7r/2P1p3/P4p2/1KP5/8 w - - 0 1",
        topic="Double Check Fundamentals",
        section="Book Exercises",
        initial_comment=(
            "Exercise 9-21 (Book Ex. 259): White to move. Notice that the rook on g8 is ready to deliver a discovered check along the eighth rank. "
            "Find a double check to end the game immediately. [%csl Kb8][%cal Gd8c6,Gg8b8]"
        ),
        mainline_moves=[
            ("Nc6#", "Double check and checkmate! The knight attacks the king from c6 while uncovering the rook's attack from g8 along the eighth rank. Black cannot block both threats, and all escape squares are covered. [%csl Kb8,Gc6,Gg8][%cal Rc6b8,Rg8b8]")
        ]
    )
    games.append(g23)

    # 24. Exercise 22 (Book Ex. 260)
    g24 = make_game(
        event="Double Check - Exercise 22",
        round_num="9.42",
        result="0-1",
        fen="rnb1qknr/ppp1bppp/8/3N4/2PP4/5N2/PP3PPP/R1BQKB1R b KQ - 0 1",
        topic="Double Check Fundamentals",
        section="Book Exercises",
        initial_comment=(
            "Exercise 9-22 (Book Ex. 260): Black to move. The queen on e8 looks down the e-file at White's king on e1. "
            "Deliver a double check that produces instant checkmate. [%csl Ke1][%cal Ge7b4,Ge8e1]"
        ),
        mainline_moves=[
            ("Bb4#", "Double check and checkmate! The bishop attacks the king along the diagonal while the queen strikes down the e-file. White has no legal king moves and cannot parry two checks at once. [%csl Ke1,Gb4,Ge8][%cal Rb4e1,Re8e1]")
        ]
    )
    games.append(g24)

    # 25. Exercise 23 (Book Ex. 261)
    g25 = make_game(
        event="Double Check - Exercise 23",
        round_num="9.43",
        result="0-1",
        fen="4r1k1/p2q1ppp/5n2/4b3/8/2N5/PPP2PPP/R1BQKB1R b KQ - 0 1",
        topic="Double Check Fundamentals",
        section="Book Exercises",
        initial_comment=(
            "Exercise 9-23 (Book Ex. 261): Black to move. Black's rook on e8 aligns with White's king on e1. "
            "Capture on c3 with double check to deliver checkmate in one move. [%csl Ke1][%cal Ge5c3,Ge8e1]"
        ),
        mainline_moves=[
            ("Bxc3#", "Double check and checkmate! The bishop delivers check from c3 while the rook delivers check down the e-file. White has zero legal moves to escape. [%csl Ke1,Gc3,Ge8][%cal Rc3e1,Re8e1]")
        ]
    )
    games.append(g25)

    # 26. Exercise 24 (Book Ex. 262)
    g26 = make_game(
        event="Double Check - Exercise 24",
        round_num="9.44",
        result="1-0",
        fen="1r6/3r2pp/p3np1k/1p2p2P/6P1/1P2Nb2/P4P2/2B1R1K1 w - - 0 1",
        topic="Double Check Fundamentals",
        section="Book Exercises",
        initial_comment=(
            "Exercise 9-24 (Book Ex. 262): White to move. White's bishop on c1 looks along the diagonal toward Black's king on h6. "
            "Find the decisive knight leap that delivers double check and checkmate. [%csl Kh6][%cal Ge3f5,Gc1h6]"
        ),
        mainline_moves=[
            ("Nf5#", "Double check and checkmate! The knight leaps to f5 to check the king while uncovering the bishop on c1 along the long diagonal. The king has no flight squares. [%csl Kh6,Gf5,Gc1][%cal Rf5h6,Rc1h6]")
        ]
    )
    games.append(g26)

    # 27. Exercise 25 (Book Ex. 263)
    g27 = make_game(
        event="Double Check - Exercise 25",
        round_num="9.45",
        result="0-1",
        fen="2krr3/ppp1bppp/2n5/8/8/PBN2P2/1PP4P/R1B1KR2 b - - 0 1",
        topic="Double Check Fundamentals",
        section="Book Exercises",
        initial_comment=(
            "Exercise 9-25 (Book Ex. 263): Black to move. Black's rooks dominate the d- and e-files. "
            "Deliver double check and checkmate in one move with the bishop. [%csl Ke1][%cal Ge7h4,Ge8e1]"
        ),
        mainline_moves=[
            ("Bh4#", "Double check and checkmate! The bishop checks along the diagonal while the e8-rook checks along the e-file. The d8-rook seals the d-file, leaving White with no escape. [%csl Ke1,Gh4,Ge8][%cal Rh4e1,Re8e1]")
        ]
    )
    games.append(g27)

    return games

def main():
    games = build_all_games()
    print(f"Built {len(games)} games for Chapter 09.")

    os.makedirs(os.path.dirname(OUTPUT_PGN_DB), exist_ok=True)
    os.makedirs(os.path.dirname(OUTPUT_PGN_CH), exist_ok=True)

    for out_path in [OUTPUT_PGN_DB, OUTPUT_PGN_CH]:
        with open(out_path, "w", encoding="utf-8") as f:
            for g in games:
                exporter = chess.pgn.FileExporter(f)
                g.accept(exporter)
                f.write("\n\n")
        print(f"Exported to {out_path}")

if __name__ == "__main__":
    main()
