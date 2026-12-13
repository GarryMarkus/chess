#!/usr/bin/env python3
"""
tools/generate_ch15_pgn.py - Generate Chapter 15: Interference PGN for the Workbook course.
Strictly complies with Curriculum Standards, docs/validate_pgn.py, and WorkbookBuilder source fidelity.
PGN destination is strictly inside 'My Courses PGN Database/giannatos_workbook/'.
"""

import os
import chess
import chess.pgn

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUTPUT_PGN = os.path.join(REPO_ROOT, "My Courses PGN Database", "giannatos_workbook", "Chapter15_Interference.pgn")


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

    # 1. Theory 01 - Interference Concept
    games.append(make_game(
        event="Interference - Core Concept",
        round_num="15.01",
        result="1-0",
        fen="8/8/P7/1K6/2Pbp3/8/4k3/8 w - - 0 1",
        topic="Interference Fundamentals",
        section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "Interference (or obstruction) is a tactic in which a piece is placed or forced between an enemy defender and its target line of defense.\n\n"
            "Here White wants to advance the passed a6-pawn, but Black's bishop on d4 stops promotion along the a7-square. White to move and clear the path by interference. [%csl Ya7][%cal Gd4a7,Gc4c5]"
        ),
        mainline_moves=[
            ("c5", "White pushes the c-pawn directly onto the a7-d4 diagonal, shutting out Black's bishop! [%csl Gc5][%cal Gc4c5]"),
            ("Kf3", "Even if Black's king hurries back, the obstruction is decisive."),
            ("a7", "The pawn advances freely toward promotion. [%csl Ga7][%cal Ga6a7]")
        ]
    ))

    # Exercises 364-383 (Book Exercises)
    exercises = [
        ("Interference - Exercise 01", "15.21", "0-1",
         "8/R7/8/7P/1k3PK1/1r4P1/p7/8 b - - 0 1",
         "Exercise 364. Black to move.\nBlack wants to promote the passed a2-pawn, guarded along the a-file by White's a7-rook. Block the rook's defensive line. [%csl Ra3,Ya2][%cal Ga7a2,Gb3a3]",
         [("Ra3", "Interposing the rook on a3 shuts off White's a7-rook and forces promotion on the next move. [%csl Ga3][%cal Gb3a3]")],
         None),

        ("Interference - Exercise 02", "15.22", "0-1",
         "r3kb1r/pq3pp1/npN1pn1p/P2p4/Q2P3B/4P3/1PP2PPP/RN2K2R b - - 0 1",
         "Exercise 365. Black to move.\nWhite's queen on a4 defends the knight on c6. Interfere with the queen's protection along the fourth rank. [%csl Rc6,Yb5][%cal Ga4c6,Gb7b5]",
         [("b5", "Black attacks White's queen while cutting off its defensive line to the c6-knight. [%csl Gb5][%cal Gb7b5]"),
          ("Qb3", "White retreats the queen."),
          ("Qxc6", "Black captures the undefended knight cleanly and wins a full piece. [%csl Gc6][%cal Gb7c6]")],
         None),

        ("Interference - Exercise 03", "15.23", "0-1",
         "8/5pkp/1Q4p1/p1p5/8/P1bP3P/1p3PP1/5K2 b - - 0 1",
         "Exercise 366. Black to move.\nWhite's queen guards against Black's passed b2-pawn along the a7-g1 and h8-a1 diagonals. Block the defensive line! [%csl Rb4,Yb1][%cal Gb6b1,Gc3b4]",
         [("Bb4", "Black sacrifices the bishop directly on the b-file to shut out White's queen from stopping promotion. [%csl Gb4][%cal Gc3b4]"),
          ("axb4", "Accepting the bishop fails to stop the passed pawn."),
          ("b1=Q+", "Black promotes to a new queen with check and achieves a winning endgame. [%csl Gb1][%cal Gb2b1]")],
         None),

        ("Interference - Exercise 04", "15.24", "1-0",
         "1r6/3PN3/K7/2k5/6P1/8/7P/6n1 w - - 0 1",
         "Exercise 367. White to move.\nWhite's d7-pawn is ready to promote, restrained only by Black's b8-rook along the eighth rank. [%csl Rc8,Yd8][%cal Gb8d8,Ge7c8]",
         [("Nc8", "The knight drops onto c8, blocking the black rook's control of the promotion square! [%csl Gc8][%cal Ge7c8]")],
         None),

        ("Interference - Exercise 05", "15.25", "0-1",
         "rnb2rk1/pppp2pp/3bq3/3Np3/8/2P2B2/PP1P1PPP/R1BQK2R b - - 0 1",
         "Exercise 368. Black to move.\nWhite's bishop on f3 defends the centralized d5-knight. Block the diagonal while attacking the bishop. [%csl Rd5,Ye4][%cal Gf3d5,Ge5e4]",
         [("e4", "Advancing with tempo attacks the bishop while severing its defense of d5. [%csl Ge4][%cal Ge5e4]"),
          ("Be2", "White saves the bishop."),
          ("Qxd5", "Black wins the undefended knight cleanly. [%csl Gd5][%cal Ge6d5]")],
         None),

        ("Interference - Exercise 06", "15.26", "1-0",
         "1r6/7P/5k2/8/8/1p6/5P1K/6R1 w - - 0 1",
         "Exercise 369. White to move.\nUse the rook on the g-file to interfere with Black's rook defending the promotion square. [%csl Rg8,Yh8][%cal Gb8h8,Gg1g8]",
         [("Rg8", "Supported by the passed h7-pawn, White's rook intercepts the eighth rank and ensures promotion! [%csl Gg8][%cal Gg1g8]")],
         None),

        ("Interference - Exercise 07", "15.27", "1-0",
         "4r1k1/P4p2/1p1B1Pp1/4P3/1p6/5KP1/8/8 w - - 0 1",
         "Exercise 370. White to move.\nPlace the bishop on the eighth rank to obstruct Black's rook and clear the way for promotion. [%csl Rb8,Ya8][%cal Ge8a8,Gd6b8]",
         [("Bb8", "White intercepts the e8-rook along the eighth rank so the a7-pawn promotes cleanly. [%csl Gb8][%cal Gd6b8]")],
         None),

        ("Interference - Exercise 08", "15.28", "0-1",
         "2R5/8/1p6/p2n4/3k4/P3p3/P1p1K3/5B2 b - - 0 1",
         "Exercise 371. Black to move.\nBlack's passed c2-pawn needs only to block White's c8-rook along the c-file. [%csl Rc3,Yc1][%cal Gc8c1,Gd5c3]",
         [("Nc3+", "Checking the king while blocking the c-file guarantees unstoppable promotion of Black's c-pawn! [%csl Gc3][%cal Gd5c3]")],
         None),

        ("Interference - Exercise 09", "15.29", "0-1",
         "7R/8/6k1/6p1/2pNK1b1/8/7p/8 b - - 0 1",
         "Exercise 372. Black to move.\nInterpose the bishop along the h-file so the passed h2-pawn can promote safely. [%csl Rh5,Yh1][%cal Gh8h1,Gg4h5]",
         [("Bh5", "Blocking White's h8-rook cuts off its defense of h1 and secures promotion on the next move. [%csl Gh5][%cal Gg4h5]")],
         None),

        ("Interference - Exercise 10", "15.30", "0-1",
         "5nk1/1b4bp/p5p1/4Np2/1r6/2N3BP/1P1R1PP1/5K2 b - - 0 1",
         "Exercise 373. Black to move.\nWhite's g3-bishop guards the knight on e5. Attack the bishop and cut its diagonal at once. [%csl Re5,Yf4][%cal Gg3e5,Gf5f4]",
         [("f4", "Pushing the pawn attacks the bishop while shutting down its defense of the e5-knight, winning a piece. [%csl Gf4][%cal Gf5f4]")],
         None),

        ("Interference - Exercise 11", "15.31", "0-1",
         "8/5k2/pp1q1pp1/2r1p2p/2R4Q/2P2P1P/PP3P1K/8 b - - 0 1",
         "Exercise 374. Black to move.\nCombine a discovered check with interference along the fourth rank to win White's c4-rook! [%csl Rc4,Ye4][%cal Gh4c4,Ge5e4]",
         [("e4+", "Unleashing a discovered check from the d6-queen while cutting off White's h4-queen from defending c4. [%csl Ge4][%cal Ge5e4]"),
          ("Kg2", "White steps out of check."),
          ("Rxc4", "Black captures the unguarded rook and wins cleanly. [%csl Gc4][%cal Gc5c4]")],
         None),

        ("Interference - Exercise 12", "15.32", "0-1",
         "5rk1/3p1pp1/rNpbq2p/p7/3QP3/P7/1PP2PPP/R4RK1 b - - 0 1",
         "Exercise 375. Black to move.\nWhite's queen guards the knight on b6. Advance a pawn to attack the queen and block its defense. [%csl Rb6,Yc5][%cal Gd4b6,Gc6c5]",
         [("c5", "Black attacks White's queen while interfering with its protection of the b6-knight, winning material. [%csl Gc5][%cal Gc6c5]")],
         None),

        ("Interference - Exercise 13", "15.33", "0-1",
         "rnbqk2r/pp2bp2/2p1p1nB/3pP3/3P2P1/2N2P2/PPP5/R2QKBNR b - - 0 1",
         "Exercise 376. Black to move.\nWhite's h1-rook protects the h6-bishop. Deliver check on h4 to break the defensive connection. [%csl Rh6,Yh4][%cal Gh1h6,Ge7h4]",
         [("Bh4+", "Checking on h4 forces the king to step aside while intercepting the h1-rook's defense of h6. [%csl Gh4][%cal Ge7h4]"),
          ("Ke2", "White escapes check."),
          ("Rxh6", "Black wins a full minor piece cleanly. [%csl Gh6][%cal Gh8h6]")],
         None),

        ("Interference - Exercise 14", "15.34", "0-1",
         "4r1k1/2p2pp1/3q3n/7p/5b2/2BB1Q1P/PP4P1/5RK1 b - - 0 1",
         "Exercise 377. Black to move.\nWhite's queen protects the light-squared bishop on d3. Check on e3 to block the third rank! [%csl Rd3,Ye3][%cal Gf3d3,Gf4e3]",
         [("Be3+", "The bishop delivers check while breaking the f3-queen's protection of d3. [%csl Ge3][%cal Gf4e3]"),
          ("Kh1", "Forced king retreat."),
          ("Qxd3", "Black captures the bishop cleanly and takes over. [%csl Gd3][%cal Gd6d3]")],
         None),

        ("Interference - Exercise 15", "15.35", "0-1",
         "r1b2r1k/ppp2ppB/8/4P1p1/3P1n2/6P1/PP3K2/RN5R b - - 0 1",
         "Exercise 378. Black to move.\nWhite's rook on h1 defends the h7-bishop along the h-file. Check on h3 to sever the line! [%csl Rh7,Yh3][%cal Gh1h7,Gf4h3]",
         [("Nh3+", "The knight simultaneously checks White's king and intercepts the h1-rook's guard over the h7-bishop, winning a piece! [%csl Gh3][%cal Gf4h3]")],
         None),

        ("Interference - Exercise 16", "15.36", "1-0",
         "r4rk1/1p4pn/p1pp3p/2b1pb2/2P5/P2P1NqP/1PB2PP1/R1BQ1RK1 w - - 0 1",
         "Exercise 379. White to move.\nBlack's bishop on c5 pins the f2-pawn so Black's g3-queen feels safe. Block the diagonal cleanly! [%csl Rg3,Yd4][%cal Gc5g1,Gd3d4]",
         [("d4", "Blocking the c5-bishop's pin against f2 creates simultaneous threats against both the bishop and the exposed g3-queen. [%csl Gd4][%cal Gd3d4]"),
          ("Bxd4", "Black eliminates the blocker."),
          ("Nxd4", "White retains a clear minor piece advantage after the queen retreats. [%csl Gd4][%cal Gf3d4]")],
         None),

        ("Interference - Exercise 17", "15.37", "0-1",
         "r2q1rk1/p4ppp/2p1p3/8/1bPBn3/1P3B2/P4PPP/R2Q1K1R b - - 0 1",
         "Exercise 380. Black to move.\nWhite's queen guards the d4-bishop. Deliver knight check on d2 to cut the queen's file defense! [%csl Rd4,Yd2][%cal Gd1d4,Ge4d2]",
         [("Nd2+", "The knight forks/checks the king while stepping directly between White's queen and the d4-bishop. [%csl Gd2][%cal Ge4d2]"),
          ("Ke2", "White moves the king out of check."),
          ("Qxd4", "Black captures the undefended bishop and emerges a piece ahead. [%csl Gd4][%cal Gd8d4]")],
         None),

        ("Interference - Exercise 18", "15.38", "0-1",
         "3r3k/1p1rq1pp/p1b3n1/4npN1/1P1N4/2P1Q3/P4PPP/R1B1R1K1 b - - 0 1",
         "Exercise 381. Black to move.\nWhite's queen defends the knight on g5 across the third-to-fifth diagonal. Push the f-pawn to sever the line! [%csl Rg5,Yf4][%cal Ge3g5,Gf5f4]",
         [("f4", "Black interferes with the e3-queen's protection of the g5-knight while attacking the queen, winning a full piece! [%csl Gf4][%cal Gf5f4]")],
         None),

        ("Interference - Exercise 19", "15.39", "0-1",
         "2r5/6pp/1p1Bk3/p7/2b5/P7/1P1R2PP/2K5 b - - 0 1",
         "Exercise 382. Black to move.\nUncover a discovered check while placing the bishop between White's d2-rook and the d6-bishop. [%csl Rd6,Yd5][%cal Gd2d6,Gc4d5]",
         [("Bd5+", "Moving to d5 unleashes a discovered check from the c8-rook while blocking White's rook from guarding d6. [%csl Gd5][%cal Gc4d5]"),
          ("Kd1", "White steps out of check."),
          ("Kxd6", "Black captures the bishop cleanly and takes a decisive endgame edge. [%csl Gd6][%cal Ge6d6]")],
         None),

        ("Interference - Exercise 20", "15.40", "0-1",
         "2k4r/1p4p1/p1b1p1Q1/3qPp2/3P1P1r/7P/PP3NP1/R2R2K1 b - - 0 1",
         "Exercise 383. Black to move.\nWhite's queen on g6 defends g2 against checkmate. Block the g-file to finish immediately! [%csl Rg2,Yg4][%cal Gg6g2,Gh4g4]",
         [("Rg4", "Interposing on g4 breaks the white queen's defense of the g2-mating square! [%csl Gg4][%cal Gh4g4]"),
          ("hxg4", "Capturing with the pawn allows immediate checkmate."),
          ("Qxg2#", "Checkmate along the long diagonal! [%csl Gg2][%cal Gd5g2]")],
         [(0, [("Qxg4", "Surrendering the queen is White's only way to delay mate."),
               ("fxg4", "Black remains decisively ahead a full queen.")])]),
    ]

    for ev, rnd, res, fen, init_c, main_m, side_m in exercises:
        games.append(make_game(ev, rnd, res, fen, "Interference", "Book Exercises", init_c, main_m, side_m))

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
