#!/usr/bin/env python3
"""
tools/generate_ch08_pgn.py - Generate Chapter 08: Discovered Attack PGN for Peter Giannatos's Workbook.
Strictly complies with Curriculum Standards and docs/validate_pgn.py.
"""

import os
import chess
import chess.pgn

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUTPUT_PGN = os.path.join(REPO_ROOT, "My Courses PGN Database", "giannatos_workbook", "Chapter08_Discovered_attack.pgn")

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

    # 1. Theory / Basic Concept
    g1 = make_game(
        event="Discovered Attack - Basic Concept",
        round_num="8.01",
        result="1-0",
        fen="1k6/4b2p/8/7r/4B3/7P/6P1/4R1K1 w - - 0 1",
        topic="Discovered Attack Fundamentals",
        section="Theory",
        initial_comment=(
            "A discovery, or discovered attack, occurs when one piece moves out of the way, "
            "revealing an attack from another friendly piece. Here White's rook on e1 is aligned "
            "with Black's bishop on e7 along the open e-file; only White's bishop on e4 separates them. "
            "Any retreat by the bishop exposes Black's e7-bishop to capture, but a specific move creates an overwhelming double threat.\n\n"
            "Guided Practice: White to move. Move the bishop out of the way to uncover the rook's attack while "
            "simultaneously attacking another enemy piece. [%csl Ge7,Rh5][%cal Ge1e7,Ge4f3,Gf3h5]"
        ),
        mainline_moves=[
            ("Bf3", (
                "Moving the bishop to f3 unleashes a discovered attack along the e-file against the bishop on e7 "
                "while directly attacking the rook on h5. Black cannot defend both attacked pieces at once. [%csl Ge7,Rh5][%cal Re1e7,Rf3h5]"
            )),
            ("Ra5", "Black saves the rook by swinging it away from the bishop's attack, but the e7-bishop remains doomed."),
            ("Rxe7", "White captures the exposed bishop, securing a decisive material advantage. Award 1 point.")
        ],
        sidelines=[
            (-1, [
                # Sideline on move 1 for Black: 1...Bc5+
                # branch_idx -1 is after 1.Bf3 (0th move)
            ])
        ]
    )
    games.append(g1)

    # 2. Exercise 01 (Book Ex. 219)
    g2 = make_game(
        event="Discovered Attack - Exercise 01",
        round_num="8.21",
        result="1-0",
        fen="8/2B4p/4kp2/8/5Pp1/4K1b1/6P1/8 w - - 0 1",
        topic="Discovered Attack Fundamentals",
        section="Book Exercises",
        initial_comment=(
            "Guided Exercise 8-1 (Book Ex. 219): White to move. Find a pawn advance that puts Black's king in check "
            "while unleashing a discovered attack from the bishop on c7 against Black's dark-squared bishop. [%csl Gf5,Rg3][%cal Gf4f5,Gc7g3]"
        ),
        mainline_moves=[
            ("f5+", "White pushes the pawn with check, simultaneously opening the diagonal for the bishop on c7 to strike the bishop on g3. [%csl Kf5,Rg3][%cal Rc7g3]"),
            ("Kxf5", "The black king captures the checking pawn, but the bishop on g3 remains unprotected."),
            ("Bxg3", "White captures the bishop and enters a winning endgame, needing only to nurse the g-pawn to victory. Award 1 point.")
        ]
    )
    games.append(g2)

    # 3. Exercise 02 (Book Ex. 220)
    g3 = make_game(
        event="Discovered Attack - Exercise 02",
        round_num="8.22",
        result="0-1",
        fen="rn2kb1r/pp2pppp/8/3Q4/4n3/8/PPPPN1qP/RNBK2R1 b kq - 0 1",
        topic="Discovered Attack Fundamentals",
        section="Book Exercises",
        initial_comment=(
            "Guided Exercise 8-2 (Book Ex. 220): Black to move. Check White's king with the knight to uncover "
            "a discovered attack on White's exposed queen. [%csl Gf2,Rd5][%cal Ge4f2,Gg2d5]"
        ),
        mainline_moves=[
            ("Nf2+", "Checking the white king on f2 while unleashing a discovered attack from the queen on g2 against White's queen on d5. [%csl Kd1,Rd5][%cal Rg2d5]"),
            ("Ke1", "White's king steps away from check, unable to prevent the loss of the queen."),
            ("Qxd5", "Black captures the queen and remains a huge amount of material ahead with an easy win. Award 1 point.")
        ]
    )
    games.append(g3)

    # 4. Exercise 03 (Book Ex. 221)
    g4 = make_game(
        event="Discovered Attack - Exercise 03",
        round_num="8.23",
        result="0-1",
        fen="r1b2rk1/1pq1bppp/p2p1n2/2nNp3/4P2N/1B6/PPP2PPP/R1BQR1K1 b - - 0 1",
        topic="Discovered Attack Fundamentals",
        section="Book Exercises",
        initial_comment=(
            "Guided Exercise 8-3 (Book Ex. 221): Black to move. Trade knights on d5 while discovering an attack on "
            "White's unprotected knight on h4. [%csl Gd5,Rh4][%cal Gf6d5,Ge7h4]"
        ),
        mainline_moves=[
            ("Nxd5", "Capturing White's knight on d5 removes the defender and uncovers a discovered attack from the bishop on e7 against the knight on h4. [%csl Gd5,Rh4][%cal Re7h4]"),
            ("Bxd5", "White recaptures on d5 with the bishop, leaving the h4-knight en prise."),
            ("Bxh4", "Black captures the hanging knight, winning a minor piece and heading into a won middlegame. Award 1 point.")
        ],
        sidelines=[
            (0, [
                ("Nf3", "Retreating the attacked knight also leaves White a minor piece down."),
                ("Nf6", "Black retreats the knight to safety, retaining a decisive piece advantage.")
            ])
        ]
    )
    games.append(g4)

    # 5. Exercise 04 (Book Ex. 222)
    g5 = make_game(
        event="Discovered Attack - Exercise 04",
        round_num="8.24",
        result="0-1",
        fen="4r1k1/4r1bp/p5p1/P2P4/1NP5/1P2nRP1/2B2K1P/4R3 b - - 0 1",
        topic="Discovered Attack Fundamentals",
        section="Book Exercises",
        initial_comment=(
            "Guided Exercise 8-4 (Book Ex. 222): Black to move. Check White's king to unleash Black's doubled rooks "
            "down the e-file against the white rook on e1. [%csl Gg4,Re1][%cal Ge3g4,Ge7e1]"
        ),
        mainline_moves=[
            ("Ng4+", "Checking the king while clearing the e-file for Black's doubled rook battery. [%csl Kf2,Re1][%cal Re7e1]"),
            ("Kg2", "White's king evades check, but the rook on e1 remains unprotected."),
            ("Rxe1", "Black captures the rook cleanly, enjoying a commanding material lead. Award 1 point.")
        ]
    )
    games.append(g5)

    # 6. Exercise 05 (Book Ex. 223)
    g6 = make_game(
        event="Discovered Attack - Exercise 05",
        round_num="8.25",
        result="1-0",
        fen="r1b2r1k/p4ppp/2pqp3/3p4/5N2/1B4Q1/PbP2PPP/4RRK1 w - - 0 1",
        topic="Discovered Attack Fundamentals",
        section="Book Exercises",
        initial_comment=(
            "Guided Exercise 8-5 (Book Ex. 223): White to move. Sacrifice the knight with check to open up the diagonal "
            "from the queen on g3 against Black's queen on d6. [%csl Gg6,Rd6][%cal Gf4g6,Gg3d6]"
        ),
        mainline_moves=[
            ("Ng6+", "Sacrificing the knight with check forces Black to respond, uncovering the queen's attack along the diagonal against Black's queen on d6. [%csl Kh8,Rd6][%cal Rg3d6]"),
            ("hxg6", "Black takes the knight to remove the check."),
            ("Qxd6", "White captures the queen, emerging ahead by a queen for a minor piece in a completely winning position. Award 1 point.")
        ]
    )
    games.append(g6)

    # 7. Exercise 06 (Book Ex. 224)
    g7 = make_game(
        event="Discovered Attack - Exercise 06",
        round_num="8.26",
        result="0-1",
        fen="5rk1/1p3pp1/5n1p/1qb1Q3/p3P3/5B1P/P4PP1/2R2RK1 b - - 0 1",
        topic="Discovered Attack - Test",
        section="Book Exercises",
        initial_comment=(
            "Test Exercise 8-6 (Book Ex. 224): Black to move. Sacrifice the bishop with check to uncover an attack "
            "from Black's queen on b5 against White's queen on e5. [%csl Gf2,Re5][%cal Gc5f2,Gb5e5]"
        ),
        mainline_moves=[
            ("Bxf2+", "Sacrificing the bishop with check strips White of tempo and opens the fifth rank for Black's queen to attack White's queen on e5. [%csl Kg1,Re5][%cal Rb5e5]"),
            ("Rxf2", "The rook captures the bishop to eliminate check."),
            ("Qxe5", "Black takes the undefended queen, winning a queen and pawn for a rook with an easily winning position. Award 1 point.")
        ]
    )
    games.append(g7)

    # 8. Exercise 07 (Book Ex. 225)
    g8 = make_game(
        event="Discovered Attack - Exercise 07",
        round_num="8.27",
        result="0-1",
        fen="r3r1k1/pppq1ppp/2nb4/3Q4/3P4/P4N2/1P3PPP/R1B2RK1 b - - 0 1",
        topic="Discovered Attack - Test",
        section="Book Exercises",
        initial_comment=(
            "Test Exercise 8-7 (Book Ex. 225): Black to move. Deliver check by sacrificing the bishop to uncover "
            "an attack on White's queen on d5. [%csl Gh2,Rd5][%cal Gd6h2,Gd7d5]"
        ),
        mainline_moves=[
            ("Bxh2+", "The bishop sacrifice checks the king and reveals a discovered attack from the queen on d7 against White's queen on d5. [%csl Kg1,Rd5][%cal Rd7d5]"),
            ("Kxh2", "White takes the bishop to escape check."),
            ("Qxd5", "Black scoops up the queen, enjoying a decisive material superiority. Award 1 point.")
        ]
    )
    games.append(g8)

    # 9. Exercise 08 (Book Ex. 226)
    g9 = make_game(
        event="Discovered Attack - Exercise 08",
        round_num="8.28",
        result="1-0",
        fen="4k2r/1b3ppp/p4p2/1p2pn2/8/2qBQ2P/P4PP1/3R1R1K w k - 0 1",
        topic="Discovered Attack - Test",
        section="Book Exercises",
        initial_comment=(
            "Test Exercise 8-8 (Book Ex. 226): White to move. Sacrifice the bishop with check on b5 to unleash the "
            "queen on e3 against Black's queen on c3. [%csl Gb5,Rc3][%cal Gd3b5,Ge3c3]"
        ),
        mainline_moves=[
            ("Bxb5+", "Checking the king while opening the third rank for the white queen to capture Black's queen on c3. [%csl Ke8,Rc3][%cal Re3c3]"),
            ("axb5", "Black captures the bishop to escape check."),
            ("Qxc3", "White takes the queen, establishing an overwhelming lead in material. Award 1 point.")
        ]
    )
    games.append(g9)

    # 10. Exercise 09 (Book Ex. 227)
    g10 = make_game(
        event="Discovered Attack - Exercise 09",
        round_num="8.29",
        result="0-1",
        fen="3krr2/p2pb1pp/2p4n/q4p1N/5Bb1/2P3P1/PP3PBP/R3QRK1 b - - 0 1",
        topic="Discovered Attack - Test",
        section="Book Exercises",
        initial_comment=(
            "Test Exercise 8-9 (Book Ex. 227): Black to move. Capture White's bishop on g5 to discover an attack along "
            "the e-file against White's queen on e1. [%csl Gg5,Re1][%cal Ge7g5,Ge8e1]"
        ),
        mainline_moves=[
            ("Bxg5", "Black captures the bishop on g5 while unleashing a discovered attack down the open e-file against White's queen on e1. White must attend to the queen, leaving Black a piece ahead. Award 1 point.")
        ]
    )
    games.append(g10)

    # 11. Exercise 10 (Book Ex. 228)
    g11 = make_game(
        event="Discovered Attack - Exercise 10",
        round_num="8.30",
        result="0-1",
        fen="r1bq2k1/ppp3pp/3p3p/3P2r1/7Q/2N4P/PP2BPP1/R4RK1 b - - 0 1",
        topic="Discovered Attack - Test",
        section="Book Exercises",
        initial_comment=(
            "Test Exercise 8-10 (Book Ex. 228): Black to move. Sacrifice the rook on g2 with check to reveal an attack "
            "on White's queen on h4. [%csl Gg2,Rh4][%cal Gg5g2,Gd8h4]"
        ),
        mainline_moves=[
            ("Rxg2+", "Delivering check on g2 unleashes the black queen along the diagonal against White's queen on h4. [%csl Kg1,Rh4][%cal Rd8h4]"),
            ("Kxg2", "White captures the checking rook."),
            ("Qxh4", "Black captures the white queen, securing an easy victory. Award 1 point.")
        ]
    )
    games.append(g11)

    # 12. Exercise 11 (Book Ex. 229)
    g12 = make_game(
        event="Discovered Attack - Exercise 11",
        round_num="8.31",
        result="1-0",
        fen="8/3n3k/3Bp1pp/r1p5/4P3/5P1P/6P1/3R2K1 w - - 0 1",
        topic="Discovered Attack - Test",
        section="Book Exercises",
        initial_comment=(
            "Test Exercise 8-11 (Book Ex. 229): White to move. Move the bishop to attack the black rook on a5 while "
            "discovering an attack from the rook on d1 against Black's knight on d7. [%csl Gc7,Rd7][%cal Gd6c7,Gd1d7]"
        ),
        mainline_moves=[
            ("Bc7", "Attacking the rook on a5 while unleashing a discovered attack down the d-file against the knight on d7. [%csl Ra5,Rd7][%cal Rc7a5,Rd1d7]"),
            ("Ra7", "Black attempts to save the rook and pin the bishop."),
            ("Rxd7+", "White takes the knight with check, simultaneously defending the bishop on c7 and securing a winning endgame. Award 1 point.")
        ]
    )
    games.append(g12)

    # 13. Exercise 12 (Book Ex. 230)
    g13 = make_game(
        event="Discovered Attack - Exercise 12",
        round_num="8.32",
        result="0-1",
        fen="4r2k/5pp1/2p3rp/4p1q1/6Q1/P4P1P/1PR3P1/R5K1 b - - 0 1",
        topic="Discovered Attack - Test",
        section="Book Exercises",
        initial_comment=(
            "Test Exercise 8-12 (Book Ex. 230): Black to move. Check White's king with the queen to uncover a discovered "
            "attack on White's queen on g4. [%csl Ge3,Rg4][%cal Gg5e3,Gg6g4]"
        ),
        mainline_moves=[
            ("Qe3+", "Checking the white king while uncovering the rook on g6 to strike White's queen on g4. [%csl Kg1,Rg4][%cal Rg6g4]"),
            ("Kh1", "The white king sidesteps to the corner."),
            ("Rxg4", "Black captures the queen, establishing a completely winning position. Award 1 point.")
        ]
    )
    games.append(g13)

    # 14. Exercise 13 (Book Ex. 231)
    g14 = make_game(
        event="Discovered Attack - Exercise 13",
        round_num="8.33",
        result="1-0",
        fen="r2q1rk1/1b4p1/7p/p7/P1pQp3/5pPB/1P3P1P/3RR1K1 w - - 0 1",
        topic="Discovered Attack - Test",
        section="Book Exercises",
        initial_comment=(
            "Test Exercise 8-13 (Book Ex. 231): White to move. Capture the pawn on c4 with check, discovering an attack "
            "on Black's queen on d8. [%csl Gc4,Rd8][%cal Gd4c4,Gd1d8]"
        ),
        mainline_moves=[
            ("Qxc4+", "Capturing on c4 checks the black king while opening the d-file for White's rook to attack the queen on d8. [%csl Kg8,Rd8][%cal Rd1d8]"),
            ("Kh8", "Black moves the king out of check."),
            ("Rxd8", "White captures the queen, establishing a decisive material advantage. Award 1 point.")
        ]
    )
    games.append(g14)

    # 15. Exercise 14 (Book Ex. 232)
    g15 = make_game(
        event="Discovered Attack - Exercise 14",
        round_num="8.34",
        result="1-0",
        fen="r2q1r2/pp2ppkp/6p1/1B6/4P1b1/8/PPPQ2PP/2KR3R w - - 0 1",
        topic="Discovered Attack - Test",
        section="Book Exercises",
        initial_comment=(
            "Test Exercise 8-14 (Book Ex. 232): White to move. Deliver check on c3 to uncover an attack down the "
            "d-file against Black's queen on d8. [%csl Gc3,Rd8][%cal Gd2c3,Gd1d8]"
        ),
        mainline_moves=[
            ("Qc3+", "Checking Black's king while opening the d-file for White's rook to capture the queen on d8. [%csl Kg8,Rd8][%cal Rd1d8]"),
            ("Kg8", "The black king dodges check."),
            ("Rxd8", "White wins Black's queen and enters a winning game. Award 1 point.")
        ]
    )
    games.append(g15)

    # 16. Exercise 15 (Book Ex. 233)
    g16 = make_game(
        event="Discovered Attack - Exercise 15",
        round_num="8.35",
        result="1-0",
        fen="r6r/pp3kpp/3p1n2/2p1q3/8/4Q3/PPP3PP/3RR1K1 w - - 0 1",
        topic="Discovered Attack - Test",
        section="Book Exercises",
        initial_comment=(
            "Test Exercise 8-15 (Book Ex. 233): White to move. Deliver check on b3 to uncover an attack down the "
            "e-file against Black's queen on e5. [%csl Gb3,Re5][%cal Ge3b3,Ge1e5]"
        ),
        mainline_moves=[
            ("Qb3+", "Checking Black's king while unleashing the rook on e1 against Black's queen on e5. [%csl Kf7,Re5][%cal Re1e5]"),
            ("Kg6", "Black moves the king away from check."),
            ("Rxe5", "White captures the queen, securing a winning endgame. Award 1 point.")
        ]
    )
    games.append(g16)

    # 17. Exercise 16 (Book Ex. 234)
    g17 = make_game(
        event="Discovered Attack - Exercise 16",
        round_num="8.36",
        result="0-1",
        fen="3b4/4k1p1/2R1p3/1R6/1P2p2K/4P3/5P2/6r1 b - - 0 1",
        topic="Discovered Attack - Test",
        section="Book Exercises",
        initial_comment=(
            "Test Exercise 8-16 (Book Ex. 234): Black to move. Step the king to d7 to attack White's rook on c6 "
            "while revealing a discovered check against White's king on h4. [%csl Gd7,Rh4][%cal Ge7d7,Gg1h4]"
        ),
        mainline_moves=[
            ("Kd7+", "Moving the king to d7 attacks White's rook on c6 and unleashes the rook on g1 to check White's king on h4. [%csl Kh4,Rc6][%cal Rg1h4,Kd7c6]"),
            ("Kh3", "White's king evades check."),
            ("Kxc6", "Black captures the exposed rook, remaining a bishop ahead in a straightforward endgame win. Award 1 point.")
        ]
    )
    games.append(g17)

    # 18. Exercise 17 (Book Ex. 235)
    g18 = make_game(
        event="Discovered Attack - Exercise 17",
        round_num="8.37",
        result="0-1",
        fen="4r1k1/ppp2p1p/5p1B/3qn3/6bN/1P2Q3/P1P2PPK/R7 b - - 0 1",
        topic="Discovered Attack - Test",
        section="Book Exercises",
        initial_comment=(
            "Test Exercise 8-17 (Book Ex. 235): Black to move. Jump the knight to f3 with check, discovering an attack "
            "on White's queen on e3. [%csl Gf3,Re3][%cal Ge5f3,Gd5e3]"
        ),
        mainline_moves=[
            ("Nf3+", "Checking White's king while opening the diagonal for Black's queen on d5 to strike White's queen on e3. [%csl Kh2,Re3][%cal Rd5e3]"),
            ("gxf3", "White takes the knight with the g-pawn."),
            ("Rxe3", "Black captures the queen, retaining a decisive material advantage. Award 1 point.")
        ],
        sidelines=[
            (0, [
                ("Qxf3", "Capturing with the queen similarly concedes decisive material."),
                ("Bxf3", "Black takes the queen, remaining far ahead in material.")
            ])
        ]
    )
    games.append(g18)

    # 19. Exercise 18 (Book Ex. 236)
    g19 = make_game(
        event="Discovered Attack - Exercise 18",
        round_num="8.38",
        result="0-1",
        fen="r2q1rk1/2p2pp1/p2b3p/B1PR4/4p3/8/PP3PPP/4QRK1 b - - 0 1",
        topic="Discovered Attack - Test",
        section="Book Exercises",
        initial_comment=(
            "Test Exercise 8-18 (Book Ex. 236): Black to move. Sacrifice the bishop on h2 with check to reveal an attack "
            "on White's rook on d5. [%csl Gh2,Rd5][%cal Gd6h2,Gd8d5]"
        ),
        mainline_moves=[
            ("Bxh2+", "Sacrificing the bishop with check uncovers the black queen's attack against the rook on d5. [%csl Kg1,Rd5][%cal Rd8d5]"),
            ("Kxh2", "White takes the bishop to escape check."),
            ("Qxd5", "Black captures the rook, winning the exchange and a pawn with an easily winning position. Award 1 point.")
        ]
    )
    games.append(g19)

    # 20. Exercise 19 (Book Ex. 237)
    g20 = make_game(
        event="Discovered Attack - Exercise 19",
        round_num="8.39",
        result="1-0",
        fen="1k6/pp2qpp1/2p1p2p/2N4n/PQ6/8/1PP5/1K6 w - - 0 1",
        topic="Discovered Attack - Test",
        section="Book Exercises",
        initial_comment=(
            "Test Exercise 8-19 (Book Ex. 237): White to move. Jump the knight to a6 with check, uncovering an attack "
            "from White's queen on b4 against Black's queen on e7. [%csl Ga6,Re7][%cal Gc5a6,Gb4e7]"
        ),
        mainline_moves=[
            ("Na6+", "Checking Black's king while uncovering the white queen's attack against Black's queen on e7. [%csl Kb8,Re7][%cal Rb4e7]"),
            ("Kc8", "Black's king steps away from check."),
            ("Qxe7", "White captures the queen, establishing a completely winning advantage. Award 1 point.")
        ]
    )
    games.append(g20)

    # 21. Exercise 20 (Book Ex. 238)
    g21 = make_game(
        event="Discovered Attack - Exercise 20",
        round_num="8.40",
        result="1-0",
        fen="1r4k1/1p3rpp/2p2p2/p2P2q1/P3PRP1/3P2Q1/7P/1R4K1 w - - 0 1",
        topic="Discovered Attack - Test",
        section="Book Exercises",
        initial_comment=(
            "Test Exercise 8-20 (Book Ex. 238): White to move. Attack Black's queen with the rook to unleash a "
            "discovered attack from White's queen on g3 against the black rook on b8. [%csl Gf5,Rb8][%cal Gf4f5,Gg3b8]"
        ),
        mainline_moves=[
            ("Rf5", "Attacking the queen on g5 while unleashing a discovered diagonal attack from the queen on g3 against the rook on b8. [%csl Qg5,Rb8][%cal Rf5g5,Rg3b8]"),
            ("Qg6", "Black retreats the queen to g6 to escape the rook attack."),
            ("Qxb8+", "White captures the rook with check, securing a decisive rook advantage and an effortless win. Award 1 point.")
        ]
    )
    games.append(g21)

    return games

def main():
    os.makedirs(os.path.dirname(OUTPUT_PGN), exist_ok=True)
    games = build_all_games()
    with open(OUTPUT_PGN, "w", encoding="utf-8") as f:
        exporter = chess.pgn.FileExporter(f)
        for g in games:
            g.accept(exporter)
            f.write("\n\n")
    print(f"Successfully generated {len(games)} games into {OUTPUT_PGN}")

if __name__ == "__main__":
    main()
