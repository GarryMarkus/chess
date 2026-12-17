#!/usr/bin/env python3
"""
tools/generate_ch05_pgn.py - Generate Chapter 05: Double check PGN for yusupov_fundamentals_1.
Strictly complies with Curriculum Standards, docs/validate_pgn.py, and WorkbookBuilder source fidelity.
PGN destination is strictly inside 'My Courses PGN Database/yusupov_fundamentals_1/'.
"""

import os
import chess
import chess.pgn

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUTPUT_PGN = os.path.join(REPO_ROOT, "My Courses PGN Database", "yusupov_fundamentals_1", "Chapter05_Double_check.pgn")


def make_game(event, site, date, round_num, white, black, result, fen, topic, section, initial_comment, mainline_moves, sidelines=None):
    game = chess.pgn.Game()
    if fen:
        game.setup(chess.Board(fen))
    game.headers["Event"] = event
    game.headers["Site"] = site
    game.headers["Date"] = date
    game.headers["Round"] = round_num
    game.headers["White"] = white
    game.headers["Black"] = black
    game.headers["Result"] = result
    game.headers["Annotator"] = "Chess Analysis"
    game.headers["Section"] = section
    game.headers["Topic"] = topic
    game.comment = initial_comment

    curr = game
    board = game.board()
    node_map = {-1: (game, game.board().copy())}

    for i, (san, cmt) in enumerate(mainline_moves):
        mv = board.parse_san(san)
        curr = curr.add_main_variation(mv, comment=cmt)
        board.push(mv)
        node_map[i] = (curr, board.copy())

    if sidelines:
        for branch_idx, line in sidelines:
            parent_node, branch_board = node_map[branch_idx]
            b_var = branch_board.copy()
            var_curr = parent_node
            for j, step in enumerate(line):
                v_san, v_cmt = step[0], step[1]
                sub_lines = step[2] if len(step) > 2 else None
                v_mv = b_var.parse_san(v_san)
                if j == 0:
                    var_curr = var_curr.add_variation(v_mv, comment=v_cmt)
                else:
                    var_curr = var_curr.add_main_variation(v_mv, comment=v_cmt)
                b_var.push(v_mv)
                if sub_lines:
                    for sub in sub_lines:
                        sb = b_var.copy()
                        scurr = var_curr
                        for k, (s_san, s_cmt) in enumerate(sub):
                            s_mv = sb.parse_san(s_san)
                            if k == 0:
                                scurr = scurr.add_variation(s_mv, comment=s_cmt)
                            else:
                                scurr = scurr.add_main_variation(s_mv, comment=s_cmt)
                            sb.push(s_mv)

    return game


def build_all_games():
    games = []

    # Theory 5-1: A. Meek - N.N. (USA 1855)
    games.append(make_game(
        event="Double Check - Mate by Double Check (Diagram 5-1)",
        site="USA", date="1855.??.??", round_num="5.T1",
        white="A. Meek", black="N.N.", result="1-0",
        fen=None,
        topic="Mate by double check", section="Theory",
        initial_comment=(
            "A double check is a simultaneous attack in which two pieces give check at the same time via a discovered check. "
            "Because the defending king must move, double checks frequently decide the game in a single stroke."
        ),
        mainline_moves=[
            ("e4", ""), ("e5", ""), ("f4", ""), ("exf4", ""),
            ("Nf3", ""), ("d5", ""), ("Nc3", ""), ("dxe4", ""),
            ("Nxe4", ""), ("Bg4", ""), ("Qe2", ""),
            ("Bxf3", "?? Critical mistake: Black overlooks the lethal discovered double check. [%csl Re8,Ye2][%cal Ge4f6,Ge2e8]"),
            ("Nf6#", "Mate by double check! Both the f6-knight and the e2-queen check the black king simultaneously. [%csl Re8][%cal Gf6e8,Ge2e8]")
        ]
    ))

    # Theory 5-2: H. Lohmann - R. Teschner (West German Ch 1950)
    games.append(make_game(
        event="Double Check - Decisive Counterstroke (Diagram 5-2)",
        site="West German Ch", date="1950.??.??", round_num="5.T2",
        white="H. Lohmann", black="R. Teschner", result="0-1",
        fen=None,
        topic="Mate by double check", section="Theory",
        initial_comment=(
            "Players expecting a routine queen retreat often fall victim to an unexpected double-check checkmate."
        ),
        mainline_moves=[
            ("e4", ""), ("e6", ""), ("d4", ""), ("d5", ""),
            ("Nc3", ""), ("dxe4", ""), ("Nxe4", ""), ("Nd7", ""),
            ("Nf3", ""), ("Ngf6", ""), ("Nfg5", ""), ("Be7", ""),
            ("Nxf7", ""), ("Kxf7", ""), ("Ng5+", ""), ("Kg8", ""),
            ("Nxe6", ""), ("Qe8", ""),
            ("Nxc7", "?? A classic mistake: White expects Black to move the attacked queen. [%csl Re1,Ye8][%cal Gf8b4,Ge8e1]"),
            ("Bb4#", "Checkmate by double check from the bishop on b4 and the queen on e8! [%csl Re1][%cal Gb4e1,Ge8e1]")
        ]
    ))

    # Theory 5-3: Maczuski - Kolisch (Paris 1864)
    games.append(make_game(
        event="Double Check - Classic Decoy Combination (Diagram 5-3)",
        site="Paris", date="1864.??.??", round_num="5.T3",
        white="Maczuski", black="Kolisch", result="1-0",
        fen="r1b1k2r/ppp2ppp/2p5/8/3Qn1q1/8/PPPB2PP/2KR1B1R w kq - 0 1",
        topic="Decoying", section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "Because a double check forces the opponent to move the king, you can even place a checking piece directly en prise. "
            "This classic decoy sacrifice prepares a fatal double check. [%csl Ye8][%cal Gd4d8,Gd1d8,Gd2g5]"
        ),
        mainline_moves=[
            ("Qd8+", "!! A classic decoy sacrifice drawing Black's king onto the open d-file. [%csl Gd8][%cal Gd4d8]"),
            ("Kxd8", "Forced recapture onto the d-file."),
            ("Bg5+", "Double check! Both the g5-bishop and the d1-rook check Black's king. [%csl Gd8][%cal Gg5d8,Gd1d8]"),
            ("Ke8", "Forced king retreat."),
            ("Rd8#", "Checkmate! [%csl Ge8][%cal Gd1d8]")
        ]
    ))

    # Theory 5-4: P. Frydman - V. Vukovic (Podjebrad 1936)
    games.append(make_game(
        event="Double Check - Repeating Double Checks (Diagram 5-4)",
        site="Podjebrad", date="1936.??.??", round_num="5.T4",
        white="P. Frydman", black="V. Vukovic", result="1-0",
        fen="r2q3k/5rp1/1np4p/3pBb2/3P4/4PP1P/PPQ4K/1B2R1R1 w - - 0 1",
        topic="Mating combinations involving double check", section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "White breaks open the long diagonal toward Black's king to unleash a series of discovered and double checks. [%csl Rh8][%cal Gg1g7,Ge5h8]"
        ),
        mainline_moves=[
            ("Rxg7", "!! Breaking open the e5-h8 diagonal. [%csl Gg7][%cal Gg1g7]"),
            ("Bxc2", "Capturing White's queen fails to avert disaster."),
            ("Rg6+", "! Uncovering check from the e5-bishop while attacking the king. [%csl Rh8][%cal Ge5h8]"),
            ("Kh7", "Trying to block along the sixth rank."),
            ("Bxc2", "! Maintaining overwhelming discovered-check threats along the dark squares."),
            ("Nc4", "Black has no satisfactory defense against the discovered check."),
            ("Rg7+", "First double check! [%csl Rh7][%cal Gg7h7,Ge5h7]"),
            ("Kh8", "Forced corner retreat."),
            ("Rh7+", "Second double check!"),
            ("Kg8", "Forced."),
            ("Rh8#", "Checkmate!")
        ],
        sidelines=[
            (-1, [("Qxf5", "Much less forcing than the rook sacrifice."),
                  ("Rxf5", ""), ("Bxf5", ""), ("Qf8", "White only holds a slight advantage.")]),
            (0, [("Rxg7", "Accepting the rook is immediately hopeless."),
                 ("Qxf5", "Decisive material and attacking advantage.")]),
            (1, [("Rxf7+", "Checking immediately is imprecise."),
                 ("Kg8", ""), ("Rg7+", ""), ("Kf8", ""), ("Bxc2", "Much less clear.")]),
            (2, [("Rf6", "Interposing along the diagonal."),
                 ("Bxf6+", ""), ("Kh7", ""), ("Bxc2", "Winning decisively.")]),
            (4, [("h5", "Attempting to contest the g-file."),
                 ("Reg1", "White achieves a winning attack.")])
        ]
    ))

    # Theory 5-5: L. Engels - R. Cardoso (Ribeirao Pre 1949)
    games.append(make_game(
        event="Double Check - Forced Mate in Six (Diagram 5-5)",
        site="Ribeirao Pre", date="1949.??.??", round_num="5.T5",
        white="L. Engels", black="R. Cardoso", result="1-0",
        fen="2r1b1k1/p1q1brpp/1p2p1QB/4p3/4N3/2PBR3/P4PPP/6K1 w - - 0 1",
        topic="Decoying", section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "White has a forced checkmate in six moves by decoying Black's king onto the d3-h7 diagonal. [%csl Yh7][%cal Gg6h7,Gd3h7]"
        ),
        mainline_moves=[
            ("Qh7+", "!! Enticing the black king onto the d3-h7 diagonal."),
            ("Kxh7", " practically forced."),
            ("Nf6+", "! Double check from the knight and the d3-bishop! [%csl Rh7][%cal Ge4f6,Gd3h7]"),
            ("Kh8", "Stepping into the corner."),
            ("Bxg7+", "! Keeping the mating net tight."),
            ("Kxg7", "The king enters the open g-file."),
            ("Rg3+", "! Checking along the g-file."),
            ("Kxf6", "Capturing the knight."),
            ("Rg6#", "Checkmate!")
        ],
        sidelines=[
            (0, [("Kf8", ""), ("Qh8#", "Immediate mate.")]),
            (2, [("Kxh6", ""), ("Rh3+", ""), ("Kg5", ""),
                 ("Rg3+", "",
                  [[("Kh4", ""), ("Rg4#", "")],
                   [("Kf4", ""), ("Rg4#", "")],
                   [("Kh6", ""), ("Rg6#", "")]]),
                 ("Kxf6", "All king retreats succumb at once."),
                 ("Rg6#", "")]),
            (4, [("Rxg7", "Allows an equally forced mate along the h-file."),
                 ("Rh3+", ""), ("Bh5", ""), ("Rxh5+", ""), ("Rh7", ""), ("Rxh7#", "")]),
            (6, [("Kf8", ""), ("Rg8", "")],
            ),
            (6, [("Kh8", ""), ("Rg8#", "")]),
            (6, [("Kh6", ""), ("Rg6#", "")])
        ]
    ))

    # Theory 5-6: Sugar - Vegh (Hungary 1979)
    games.append(make_game(
        event="Double Check - Mating Combination (Diagram 5-6)",
        site="Hungary", date="1979.??.??", round_num="5.T6",
        white="Sugar", black="Vegh", result="0-1",
        fen="8/5k2/2R1bnpp/2q2p2/5P2/4PB2/3R1KPP/8 b - - 0 1",
        topic="Mating combinations involving double check", section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "Black launches an imaginative queen sacrifice ending in a double-check mate. [%csl Rf2][%cal Gf6g4,Gc5f2]"
        ),
        mainline_moves=[
            ("Ng4+", "! Attacking the king while diverting White's forces."),
            ("Kg3", "Declining the knight to stay active."),
            ("Qxe3", "Threatening a decisive breakthrough."),
            ("Re2", "Defending against immediate threats, overlooking Black's tactical preparation."),
            ("Qxf4+", "!! Decoy sacrifice forcing the king onto an exposed square."),
            ("Kxf4", "Forced recapture."),
            ("g5+", "Driving the king deeper into the net."),
            ("Kg3", "Forced."),
            ("f4+", "Continuing the pawn hunt."),
            ("Kh3", "Only square."),
            ("Nf2#", "Checkmate following the lethal discovered checks along the dark squares.")
        ],
        sidelines=[
            (0, [("Bxg4", "Accepting the knight drops the rook."),
                 ("Qxc6", "Black wins cleanly.")])
        ]
    ))

    # Theory 5-7: Friendly game
    games.append(make_game(
        event="Double Check - Kingside Sacrifices (Diagram 5-7)",
        site="Friendly game", date="????.??.??", round_num="5.T7",
        white="White", black="Black", result="1-0",
        fen="r4r1k/1bp4p/p3Pp1B/1pb2P1Q/7N/1P2p1PK/P6P/q7 w - - 0 1",
        topic="Mating combinations involving double check", section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "White weaves a mating net around the black king using a knight sacrifice followed by a double check. [%csl Rh8][%cal Gh4g6]"
        ),
        mainline_moves=[
            ("Ng6+", "!! Tearing open the kingside."),
            ("hxg6", "Practically forced."),
            ("fxg6", "Now White threatens a discovered check followed by queen mate on h7."),
            ("Qf1+", "Black delivers a spite check and tries to defend the h7-square."),
            ("Kh4", "Stepping out of check."),
            ("Qf3", "Covering the kingside diagonals."),
            ("Bg7+", "!! Double check by the g7-bishop and the h5-queen along the open h-file! [%csl Rh8][%cal Gh6g7,Gh5h8]"),
            ("Kxg7", "Forced recapture."),
            ("Qh7#", "Checkmate!")
        ],
        sidelines=[
            (1, [("Bg7+", "Immediate bishop check only leads to perpetual check."),
                 ("Kxg7", ""), ("Qxg6+", ""), ("Kh8", ""), ("Qh6+", ""), ("Kg8", ""), ("Qg6+", "Perpetual draw.")])
        ]
    ))

    # Theory 5-8: Disti - Rozsypal (Paris 1900)
    games.append(make_game(
        event="Double Check - Beware of the Double Check (Diagram 5-8)",
        site="Paris", date="1900.??.??", round_num="5.T8",
        white="Disti", black="Rozsypal", result="1-0",
        fen="r1b1kb1r/pp2nppp/2pQ4/6B1/2B1P3/2N5/PPq2PPP/R3K2R w KQkq - 0 1",
        topic="Decoying", section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "White prepares the familiar back-rank queen decoy while Black greedily goes pawn hunting. [%csl Re8][%cal Ga1d1,Gd6d8]"
        ),
        mainline_moves=[
            ("Rd1", "! Threatening immediate checkmate on d8."),
            ("Qxc3+", "Grabbing a knight with check."),
            ("Bd2", "! Blocking check calmly; Black ignores the danger."),
            ("Qxc4", "?? Walking straight into the famous decoy combination."),
            ("Qd8+", "!! Decoying the king onto the d-file."),
            ("Kxd8", "Forced recapture."),
            ("Ba5+", "Double check! [%csl Rd8][%cal Gd2a5,Gd1d8]"),
            ("Ke8", "Forced."),
            ("Rd8#", "Checkmate!")
        ],
        sidelines=[
            (0, [("Bg4", "A stronger defense challenging the d-file.")]),
            (2, [("Nd5", "Black needed to block the file cleanly."),
                 ("Bxc3", ""), ("Bxd6", ""), ("exd5", "White retains a clear advantage.")])
        ]
    ))

    # Theory 5-9: A. Dreev - Black (Aeroflot Open, Moscow 2003)
    games.append(make_game(
        event="Double Check - Surviving the Double Check (Diagram 5-9)",
        site="Aeroflot Open, Moscow", date="2003.??.??", round_num="5.T9",
        white="A. Dreev", black="Black", result="1-0",
        fen="2r4k/4Q1pp/3P4/8/3q4/1B6/P4nPP/5RK1 w - - 0 1",
        topic="Defense against double check", section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "Although a double check is a dangerous weapon, careful defense can neutralize even a smothered-mate motif. [%csl Rg1][%cal Gg2g3]"
        ),
        mainline_moves=[
            ("g3", "! White survives the double check threat cleanly."),
            ("Nh3+", "Giving double check anyway."),
            ("Kg2", "White escapes safely and wins with the powerful passed d-pawn.")
        ],
        sidelines=[
            (-1, [("h3", "?! Less accurate."), ("Ne4+", ""), ("Kh2", ""), ("Qxd6+", ""), ("Qxd6", ""), ("Nxd6", "White holds only a slight advantage.")]),
            (-1, [("d7", "?? Falling into a forced smothered mate."), ("Nh3+", ""), ("Kh1", ""), ("Qg1+", ""), ("Rxg1", ""), ("Nf2#", "")]),
            (-1, [("Rxf2", "?? Losing to the back-rank tactic."), ("Rc1+", "")]),
            (0, [("Ne4+", "!? Trying to keep the king on the back rank."), ("Kh1", ""), ("Nf6", ""), ("Kg2", "White remains winning.")])
        ]
    ))

    # Theory 5-10: Chandler (1998)
    games.append(make_game(
        event="Double Check - Decoy Checkmate (Diagram 5-10)",
        site="Training Position", date="1998.??.??", round_num="5.T10",
        white="White", black="Black", result="0-1",
        fen="r5k1/pb1p2pp/1p2p3/1N1nn3/P2N4/5qP1/1P2PP1P/R2Q1RK1 b - - 0 1",
        topic="Decoying", section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "Black to move. Sacrifice to pull the white king onto the long diagonal, setting up a decisive double-check mate. [%csl Rg1][%cal Gf3g2,Gb7g2]"
        ),
        mainline_moves=[
            ("Qg2+", "!! Decoying White's king onto the h1-a8 diagonal."),
            ("Kxg2", "Forced recapture."),
            ("Nf4+", "Double check from the b7-bishop and f4-knight! [%csl Rg2][%cal Gd5f4,Gb7g2]"),
            ("Kg1", "Forced."),
            ("Nh3#", "Checkmate!")
        ]
    ))

    # =========================================================================
    # Exercises 5-1 to 5-12
    # =========================================================================
    games.append(make_game(
        event="Double Check - Exercise 01 (I. Nei - T. Petrosian)",
        site="USSR", date="1960.??.??", round_num="5.1",
        white="I. Nei", black="T. Petrosian", result="1-0",
        fen="3r1n1k/3P3p/1p3q2/2pQp3/P1P3B1/3b2R1/1P5P/6K1 w - - 0 1",
        topic="Decoying", section="Exercises",
        initial_comment="Exercise 5-1. White to move.\nDecoy Black's king into a lethal double check. [%csl Yh8][%cal Gd5g8,Gg4e6]",
        mainline_moves=[
            ("Qg8+", "!! Drawing the black king onto the open g-file."),
            ("Kxg8", "Forced recapture."),
            ("Be6+", "Double check from the bishop and the g3-rook! [%csl Rg8][%cal Gg4e6,Gg3g8]"),
            ("Kh8", "Forced."),
            ("Rg8#", "Checkmate!")
        ]
    ))

    games.append(make_game(
        event="Double Check - Exercise 02 (Kondrakov - Gluhouski)",
        site="USSR", date="1965.??.??", round_num="5.2",
        white="Kondrakov", black="Gluhouski", result="0-1",
        fen="r4rk1/8/p5n1/1p3b2/2q5/2N1B1Q1/PPPR2PP/5RK1 b - - 0 1",
        topic="Decoying", section="Exercises",
        initial_comment="Exercise 5-2. Black to move.\nEntice White's king onto the f-file for a decisive double-check mate. [%csl Rf1][%cal Gc4f1,Gf5d3]",
        mainline_moves=[
            ("Qxf1+", "!! Sacrificing the queen to draw White's king onto f1."),
            ("Kxf1", "Forced recapture."),
            ("Bd3+", "Double check by the bishop and f8-rook! [%csl Rf1][%cal Gf5d3,Gf8f1]"),
            ("Ke1", "The king tries to escape (the alternative corner square meets the same fate)."),
            ("Rf1#", "Checkmate!")
        ],
        sidelines=[(2, [("Kg1", ""), ("Rf1#", "Checkmate!")])]
    ))

    games.append(make_game(
        event="Double Check - Exercise 03 (M. Djurkovic - L. Cserna)",
        site="Wolfsberg", date="1986.??.??", round_num="5.3",
        white="M. Djurkovic", black="L. Cserna", result="1-0",
        fen="r4nkr/p3b1pp/1pp1p1qB/5Q2/2BP4/2P3P1/P4P1P/4R1K1 w - - 0 1",
        topic="Mate by double check", section="Exercises",
        initial_comment="Exercise 5-3. White to move.\nOpen lines toward Black's king and finish with mate by double check. [%csl Rg8][%cal Ge1e6,Gc4e6]",
        mainline_moves=[
            ("Rxe6", "!! Opening the c4-g8 diagonal decisively."),
            ("Qxf5", "Accepting the queen walks into immediate mate."),
            ("Rg6#", "Mate by double check from the g6-rook and c4-bishop! [%csl Rg8][%cal Ge6g6,Gc4g8]")
        ],
        sidelines=[
            (0, [("Qf7", "Attempting to hold."), ("Rg6+", ""), ("hxg6", ""), ("Qxf7#", "")]),
            (0, [("Nxe6", "Recapturing with the knight drops the queen."), ("Bxe6+", "White wins cleanly.")])
        ]
    ))

    games.append(make_game(
        event="Double Check - Exercise 04 (S. Witkowski - Blaschack)",
        site="Poland", date="1953.??.??", round_num="5.4",
        white="S. Witkowski", black="Blaschack", result="1-0",
        fen="6r1/p4rk1/3RQ1n1/1pp1p1B1/2p1P3/2P3R1/P4qPK/8 w - - 0 1",
        topic="Mating combinations involving double check", section="Exercises",
        initial_comment="Exercise 5-4. White to move.\nCombine a queen sacrifice with two successive double checks to force mate. [%csl Rg7][%cal Ge6e5,Gg5f6]",
        mainline_moves=[
            ("Qxe5+", "!! Sacrificing the queen to drag the knight away and expose Black's king."),
            ("Nxe5", "Accepting the sacrifice."),
            ("Bf6+", "! First double check from the bishop and g3-rook."),
            ("Kh6", "Forced away from the g-file (retreating to f8 drops the rook on the back rank)."),
            ("Bg7+", "!! Another double check from the bishop and d6-rook!"),
            ("Kh5", "Forced."),
            ("Rh6#", "Checkmate!")
        ],
        sidelines=[
            (-1, [("Rd7", "A playable alternative (though less forceful than the queen sacrifice).",
                   [[("Rxd7", ""), ("Qxd7+", ""), ("Qf7", ""), ("Bh6+", "Winning cleanly.")]]),
                  ("Rgf8", "")]),
            (0, [("Kf8", ""), ("Rd8#", "")]),
            (0, [("Rf6", ""), ("Bxf6+", "Winning cleanly.")]),
            (2, [("Kf8", ""), ("Rd8#", "")]),
            (1, [("Bh6+", "?! Checking on h6 misses the forced mate."), ("Kh8", "Black escapes the worst.")])
        ]
    ))

    games.append(make_game(
        event="Double Check - Exercise 05 (O. Linder - A. Kruglikov)",
        site="Moscow", date="1965.??.??", round_num="5.5",
        white="O. Linder", black="A. Kruglikov", result="1-0",
        fen="rnb1k2r/pp2ppbp/2p5/3Q4/8/5N2/P1qB1PPP/3RKB1R w KQkq - 0 11",
        topic="Decoying", section="Exercises",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "Exercise 5-5. White to move.\nBlack just played on c6; punish the uncastled king with a familiar decoy combination. [%csl Re8][%cal Gd5d8,Gd2a5]"
        ),
        mainline_moves=[
            ("Qd8+", "!! A brilliant decoy; Black resigned here in view of the forced double-check mate."),
            ("Kxd8", "Forced recapture."),
            ("Ba5+", "Double check from the bishop and d1-rook!"),
            ("Ke8", "Only move."),
            ("Rd8#", "Checkmate!")
        ]
    ))

    games.append(make_game(
        event="Double Check - Exercise 06 (R. Ponomarev - Pugacev)",
        site="USSR", date="1989.??.??", round_num="5.6",
        white="R. Ponomarev", black="Pugacev", result="0-1",
        fen="r2r2k1/5p2/3p2p1/1N2p1q1/2P2n1p/4N1n1/5RPP/3RQBK1 b - - 0 1",
        topic="Mating combinations involving double check", section="Exercises",
        initial_comment="Exercise 5-6. Black to move.\nBlast open the g-file and finish with a knight-and-queen double check. [%csl Rg1][%cal Gf4h3,Gg3e2,Gg5g1]",
        mainline_moves=[
            ("Nh3+", "!! Sacrificing the knight to rip open the g-file."),
            ("gxh3", "Forced recapture."),
            ("Ne2+", "Double check by the knight and the g5-queen!"),
            ("Kh1", "Forced."),
            ("Qg1#", "Checkmate!")
        ]
    ))

    games.append(make_game(
        event="Double Check - Exercise 07 (Mabs - Alexander)",
        site="London", date="1961.??.??", round_num="5.7",
        white="Mabs", black="Alexander", result="1-0",
        fen="r1b2r1k/pp3ppp/2n2NpB/q2pQ3/8/7P/PPP3P1/2KR3R w - - 0 1",
        topic="Decoying", section="Exercises",
        initial_comment="Exercise 5-7. White to move.\nDecoy Black's king and hunt it down with double check and queen checks. [%csl Rh8][%cal Gh6g7,Gf6e8,Ge5g7]",
        mainline_moves=[
            ("Bg7+", "!! Pulling Black's king out to g7."),
            ("Kxg7", "Forced."),
            ("Ne8+", "Double check from the knight and queen!"),
            ("Kh6", "Trying to run (retreating to the back rank allows immediate mate on g7)."),
            ("Qf4+", "Continuing the king hunt."),
            ("g5", "Blocking the check."),
            ("Qf6+", "Driving the king onto the edge."),
            ("Kh5", "Only move."),
            ("Ng7+", "Forcing the king to h4, after which Black resigned in view of queen mate on f2."),
            ("Kh4", "Forced."),
            ("Qf2#", "Checkmate!")
        ],
        sidelines=[
            (2, [("Kg8", ""), ("Qg7#", "Checkmate!")]),
            (4, [("Kh5", ""), ("Nf6#", "Checkmate!")])
        ]
    ))

    games.append(make_game(
        event="Double Check - Exercise 08 (R. Reti - S. Tartakower)",
        site="Vienna - Paris", date="1910.??.??", round_num="5.8",
        white="R. Reti", black="S. Tartakower", result="1-0",
        fen="rnb1kb1r/pp3ppp/2p5/4q3/4n3/3Q4/PPPB1PPP/2KR1BNR w kq - 0 9",
        topic="Decoying", section="Exercises",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "Exercise 5-8. White to move.\nA famous position where Black has just captured on e4. Exploit the uncastled king! [%csl Re8][%cal Gd3d8,Gd2g5]"
        ),
        mainline_moves=[
            ("Qd8+", "!! A striking queen sacrifice along the d-file."),
            ("Kxd8", "Forced recapture."),
            ("Bg5+", "Double check! Black resigned here as both king retreats lead to mate on d8."),
            ("Ke8", "Forced (the c7-square permits bishop mate)."),
            ("Rd8#", "Checkmate!")
        ],
        sidelines=[
            (2, [("Kc7", ""), ("Bd8#", "Checkmate!")])
        ]
    ))

    games.append(make_game(
        event="Double Check - Exercise 09 (V. Vukovic - Deutsch)",
        site="Zagreb", date="1920.??.??", round_num="5.9",
        white="V. Vukovic", black="Deutsch", result="1-0",
        fen="r1b1k2r/ppp3pp/1qp5/2b1Pp2/3Qn3/5N2/PPPBNPPP/3RK2R w Kkq - 0 1",
        topic="Decoying", section="Exercises",
        initial_comment="Exercise 5-9. White to move.\nExecute the familiar decoy sacrifice and finish off the exposed king with knight checks. [%csl Re8][%cal Gd4d8,Gd2g5]",
        mainline_moves=[
            ("Qd8+", "!! Classic decoy sacrifice on d8."),
            ("Kxd8", " practically forced."),
            ("Bg5+", "Double check!"),
            ("Ke8", "Forced."),
            ("Rd8+", "Chasing the king toward the kingside."),
            ("Kf7", "Only move."),
            ("e6+", "! Opening lines for the f3-knight and e2-knight."),
            ("Kxe6", "Forced capture."),
            ("Nf4+", "Driving the king back."),
            ("Kf7", "Only square."),
            ("Ne5#", "Checkmate!")
        ],
        sidelines=[
            (0, [("Kf7", ""),
                 ("e6+", "", [[("Bxe6", ""), ("Ne5#", "")], [("Kg6", ""), ("Nf4+", ""), ("Kh6", ""), ("Qh4#", "")]]),
                 ("Kxe6", "White continues cleanly."), ("Nf4+", ""), ("Kf7", ""), ("Ne5#", "")]),
            (6, [("Kg6", ""), ("Nf4#", "Checkmate!")]),
            (6, [("Bxe6", ""), ("Ne5#", "Checkmate!")])
        ]
    ))

    games.append(make_game(
        event="Double Check - Exercise 10 (A. Chistiakov - W. Kogan)",
        site="Moscow - Zagreb", date="1933.??.??", round_num="5.10",
        white="A. Chistiakov", black="W. Kogan", result="0-1",
        fen="3rk2r/pp3ppp/6n1/2Qnp3/8/P1Pq4/R3NPPP/2B1K2R b Kk - 0 1",
        topic="Decoying", section="Exercises",
        initial_comment="Exercise 5-10. Black to move.\nDecoy White's king onto the open d-file for an immediate double-check mate. [%csl Re1][%cal Gd3d1,Gd5e3]",
        mainline_moves=[
            ("Qd1+", "!! White resigned in view of the forced double check and back-rank mate."),
            ("Kxd1", "Forced recapture."),
            ("Ne3+", "Double check by the knight and d8-rook!"),
            ("Ke1", "Only move."),
            ("Rd1#", "Checkmate!")
        ]
    ))

    games.append(make_game(
        event="Double Check - Exercise 11 (A. Cramer - P. Zilverberg)",
        site="Leeuwarden", date="1992.??.??", round_num="5.11",
        white="A. Cramer", black="P. Zilverberg", result="1-0",
        fen="r2q1rk1/pb3pbp/np4pQ/3p4/2PN4/P2BP3/1B3PPP/R3K2R w KQ - 0 1",
        topic="Decoying", section="Exercises",
        initial_comment="Exercise 5-11. White to move.\nSurrender the queen on g7 to pull Black's king into a decisive double check. [%csl Rg8][%cal Gh6g7,Gd4f5,Gb2g7]",
        mainline_moves=[
            ("Qxg7+", "!! A brilliant decoy sacrifice."),
            ("Kxg7", "Forced recapture."),
            ("Nf5+", "Double check from the knight and the b2-bishop!"),
            ("Kg8", "Only move."),
            ("Nh6#", "Checkmate!")
        ]
    ))

    games.append(make_game(
        event="Double Check - Exercise 12 (S. Tarrasch - A. Alekhine)",
        site="Bad Pistyan", date="1922.??.??", round_num="5.12",
        white="S. Tarrasch", black="A. Alekhine", result="0-1",
        fen="3r3k/6p1/3b4/2pb2qp/8/1P2Pr1P/1B1pQPP1/R2N1NK1 b - - 0 1",
        topic="Mating combinations involving double check", section="Exercises",
        initial_comment="Exercise 5-12. Black to move.\nDraw White's king into the corner via a windmill of three consecutive double checks! [%csl Rg1][%cal Gg5g2,Gd5g2]",
        mainline_moves=[
            ("Qxg2+", "!! Drawing White's king onto the exposed light square."),
            ("Kxg2", "Forced."),
            ("Rg3+", "First double check!"),
            ("Kh2", "Forced."),
            ("Rg2+", "Second double check!"),
            ("Kh1", "Forced."),
            ("Rh2+", "Third double check!"),
            ("Kg1", "Forced."),
            ("Rh1#", "Checkmate!")
        ]
    ))

    return games


def main():
    os.makedirs(os.path.dirname(OUTPUT_PGN), exist_ok=True)
    games = build_all_games()
    with open(OUTPUT_PGN, "w", encoding="utf-8") as f:
        exporter = chess.pgn.FileExporter(f)
        for g in games:
            g.accept(exporter)
            f.write("\n\n")
    print(f"Generated {len(games)} games -> {OUTPUT_PGN}")


if __name__ == "__main__":
    main()
