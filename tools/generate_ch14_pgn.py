#!/usr/bin/env python3
"""
tools/generate_ch14_pgn.py - Generate Chapter 14: X-Ray PGN for the Workbook course.
Strictly complies with Curriculum Standards, docs/validate_pgn.py, and WorkbookBuilder source fidelity.
PGN destination is strictly inside 'My Courses PGN Database/giannatos_workbook/'.
"""

import os
import chess
import chess.pgn

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUTPUT_PGN = os.path.join(REPO_ROOT, "My Courses PGN Database", "giannatos_workbook", "Chapter14_X-Ray.pgn")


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

    # 1. Theory 01 - X-Ray Concept
    games.append(make_game(
        event="X-Ray - Core Concept",
        round_num="14.01",
        result="1-0",
        fen="R2b2k1/8/3r4/8/8/8/8/3R2K1 w - - 0 1",
        topic="X-Ray Fundamentals",
        section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "An X-ray occurs when a piece attacks or defends through an intervening piece that moves in the same direction along a rank, file, or diagonal.\n\n"
            "Here White's rook on a8 attacks the bishop on d8, defended by Black's rook on d6. Because White's rook on d1 moves along the same file, it exerts X-ray pressure on d8 through the d6-rook. White to move and win material. [%csl Yd8][%cal Ga8d8,Gd1d8,Rd6d8]"
        ),
        mainline_moves=[
            ("Rxd8+", "White captures the d8-bishop with check, drawing Black's rook up to d8. [%csl Rd8][%cal Ga8d8]"),
            ("Rxd8", "Recapturing exposes the rook along the same open file to White's X-raying rook on d1. [%csl Rd8][%cal Gd6d8]"),
            ("Rxd8+", "White wins a full rook cleanly by means of the X-ray attack along the d-file. [%csl Gd8][%cal Gd1d8]")
        ]
    ))

    # Exercises 344-363 (Book Exercises)
    exercises = [
        ("X-Ray - Exercise 01", "14.21", "0-1",
         "8/5p2/1p2k3/1Pb1PpK1/7r/2R4P/8/8 b - - 0 1",
         "Exercise 344. Black to move.\nBlack's rook on h4 is attacked by White's king. Use an X-ray defense through the enemy king to deliver checkmate. [%csl Rh4,Yg5][%cal Gc5e7,Ge7h4]",
         [("Be7#", "The bishop X-ray defends the h4-rook straight through White's king on g5 and delivers checkmate. [%csl Ge7,Gh4][%cal Gc5e7,Ge7h4]")],
         None),

        ("X-Ray - Exercise 02", "14.22", "1-0",
         "r4rk1/p1p1b1pp/2pq4/3p1p2/3P2b1/Q1P5/PP1N1PPP/R1B1R1K1 w - - 0 1",
         "Exercise 345. White to move.\nWhite's queen on a3 aims at the e7-bishop right through Black's queen on d6. Capture on e7 cleanly. [%csl Re7][%cal Ga3e7,Ge1e7]",
         [("Rxe7", "White wins the bishop because the a3-queen defends e7 via X-ray through Black's queen on d6. [%csl Ge7][%cal Ge1e7,Ga3e7]")],
         None),

        ("X-Ray - Exercise 03", "14.23", "0-1",
         "6q1/8/1p2kpQ1/1B1p3P/P2Pp1P1/4P1K1/7r/8 b - - 0 1",
         "Exercise 346. Black to move.\nThe h2-rook is under attack by White's king. Use an X-ray along the diagonal to defend the rook and mate. [%csl Rh2,Yg3][%cal Gg8b8,Gb8h2]",
         [("Qb8#", "The queen delivers checkmate on b8 while X-ray defending the h2-rook right through White's king. [%csl Gb8,Gh2][%cal Gg8b8,Gb8h2]")],
         None),

        ("X-Ray - Exercise 04", "14.24", "0-1",
         "6k1/4rrp1/b6p/3QR3/1q1P4/8/P4PPP/4R1K1 b - - 0 1",
         "Exercise 347. Black to move.\nBlack's rook on e7 X-rays the e1-square through White's rook on e5. Exploit the line to force back-rank mate. [%csl Re1][%cal Gb4e1,Ge7e1]",
         [("Qxe1+", "Black sacrifices the queen on e1, relying on the e7-rook's X-ray support down the e-file. [%csl Re1][%cal Gb4e1]"),
          ("Rxe1", "White is forced to recapture along the e-file."),
          ("Rxe1#", "Back-rank checkmate! [%csl Ge1][%cal Ge7e1]")],
         None),

        ("X-Ray - Exercise 05", "14.25", "0-1",
         "r5k1/1p3np1/p2p2p1/2pP4/4r1B1/2P3QR/PP4q1/2K4R b - - 0 1",
         "Exercise 348. Black to move.\nBlack's queen on g2 and rook on e4 share a tactical X-ray relationship through White's queen on g3. [%csl Rg4,Rg2][%cal Ge4g4,Gg2g4]",
         [("Rxg4", "Black captures the bishop while White's queen is pinned to the mutual g-file defense. [%csl Rg4][%cal Ge4g4]"),
          ("Qxg2", "Capturing the black queen fails to avoid material loss because Black's rook X-ray protects g2."),
          ("Rxg2", "Black recaptures and emerges a full knight ahead.")],
         None),

        ("X-Ray - Exercise 06", "14.26", "1-0",
         "4Rr1k/6pp/8/3Q4/6n1/8/PPq2rPP/5RK1 w - - 0 1",
         "Exercise 349. White to move.\nWhite's rook on f1 X-ray defends f8 through Black's f2-rook. Strike on the back rank for mate. [%csl Rf8][%cal Ge8f8,Gf1f8]",
         [("Rxf8+", "White captures on f8 with check, backed by the f1-rook along the f-file. [%csl Rf8][%cal Ge8f8]"),
          ("Rxf8", "Forced recapture."),
          ("Rxf8#", "Back-rank checkmate via X-ray support! [%csl Gf8][%cal Gf1f8]")],
         None),

        ("X-Ray - Exercise 07", "14.27", "1-0",
         "8/2R3p1/3k3p/4bP2/1P2KBP1/1r5P/8/8 w - - 0 1",
         "Exercise 350. White to move.\nWhite's c7-rook is attacked by Black's king. Defend the rook by X-ray through the enemy king while delivering checkmate. [%csl Rd6,Yc7][%cal Gf4e5,Ge5c7]",
         [("Bxe5#", "Delivering checkmate while X-ray defending the c7-rook right through Black's king on d6. [%csl Ge5,Gc7][%cal Gf4e5,Ge5c7]")],
         None),

        ("X-Ray - Exercise 08", "14.28", "0-1",
         "6k1/5pp1/1pq4p/3p4/1P1P1p2/P1Q2P1P/3N1KP1/2R1r3 b - - 0 1",
         "Exercise 351. Black to move.\nBlack's queen on c6 and rook on e1 X-ray protect each other through White's queen on c3. [%csl Rc1,Rc6][%cal Ge1c1,Gc6c1]",
         [("Rxc1", "Capturing the rook is safe thanks to the c6-queen's X-ray support down the c-file. [%csl Rc1][%cal Ge1c1]"),
          ("Qxc6", "White takes the queen, walking straight into the X-ray recapture."),
          ("Rxc6", "Black remains up a full exchange and wins cleanly. [%csl Gc6][%cal Gc1c6]")],
         None),

        ("X-Ray - Exercise 09", "14.29", "1-0",
         "r4rk1/p4pbp/b2p2p1/1q1Pp3/4P3/5P2/1PPNQ1PP/R1B1R2K w - - 0 1",
         "Exercise 352. White to move.\nWhite's queen on e2 X-rays the a6-bishop right through Black's queen on b5. [%csl Ra6][%cal Ga1a6,Ge2a6]",
         [("Rxa6", "White captures the bishop cleanly because the e2-queen X-ray protects a6 through Black's queen. [%csl Ga6][%cal Ga1a6,Ge2a6]")],
         None),

        ("X-Ray - Exercise 10", "14.30", "1-0",
         "rnb2b1Q/pppk2qp/3p1np1/6B1/8/2N2N2/PP3PPP/R4K1R w - - 0 1",
         "Exercise 353. White to move.\nWhite's dark-squared bishop and h8-queen X-ray protect one another through Black's queen on g7. [%csl Rf6][%cal Gg5f6,Gh8g7]",
         [("Bxf6", "Capturing the knight threatens Black's queen while h8 is X-ray guarded through g7. [%csl Rf6][%cal Gg5f6]"),
          ("Qxh8", "Capturing the corner queen fails to save material."),
          ("Bxh8", "White recaptures and wins a full rook.")],
         None),

        ("X-Ray - Exercise 11", "14.31", "0-1",
         "1rr3k1/3n1p1p/1P4pB/P7/2R1P3/3q3P/2QN2P1/6K1 b - - 0 1",
         "Exercise 354. Black to move.\nBlack's queen and c8-rook X-ray coordinate along the c-file through White's c4-rook. [%csl Rc2][%cal Gd3c2,Gc8c2]",
         [("Qxc2", "Black captures the queen because the c8-rook supports c2 through White's rook on c4. [%csl Rc2][%cal Gd3c2]"),
          ("Rxc2", "White recaptures along the c-file."),
          ("Rxc2", "Black recaptures and holds a decisive material advantage. [%csl Gc2][%cal Gc8c2]")],
         None),

        ("X-Ray - Exercise 12", "14.32", "1-0",
         "3R4/4k1p1/6P1/4pP2/1p2K3/p3B3/P7/1r6 w - - 0 1",
         "Exercise 355. White to move.\nUse the bishop to defend the d8-rook by X-ray through Black's king and deliver checkmate. [%csl Ye7,Rd8][%cal Ge3g5,Gg5d8]",
         [("Bg5#", "The bishop checks Black's king while X-ray defending the d8-rook through e7 for checkmate. [%csl Gg5,Gd8][%cal Ge3g5,Gg5d8]")],
         None),

        ("X-Ray - Exercise 13", "14.33", "1-0",
         "5r2/pr4kp/1q1P1np1/3Q4/8/P5P1/1R3P2/3N1BK1 w - - 0 1",
         "Exercise 356. White to move.\nWhite's rook on b2 X-rays b7 along the b-file through Black's queen on b6. Strike on b7 with check. [%csl Rb7][%cal Gd5b7,Gb2b7]",
         [("Qxb7+", "White captures Black's rook with check, backed by the X-raying rook on b2. [%csl Rb7][%cal Gd5b7]"),
          ("Qxb7", "Practically forced."),
          ("Rxb7+", "White recaptures with check, emerging a full minor piece ahead. [%csl Gb7][%cal Gb2b7]")],
         None),

        ("X-Ray - Exercise 14", "14.34", "1-0",
         "Rr3r1k/5Qpp/1p3b2/2p1qP2/7P/6P1/1n2P1B1/R5BK w - - 0 1",
         "Exercise 357. White to move.\nWhite's a8-rook X-rays f8 along the eighth rank through Black's b8-rook. Force checkmate. [%csl Rf8][%cal Gf7f8,Ga8f8]",
         [("Qxf8+", "White sacrifices the queen on f8 with check, relying on the a8-rook's X-ray pressure along the eighth rank. [%csl Rf8][%cal Gf7f8]"),
          ("Rxf8", "Forced recapture."),
          ("Rxf8#", "Back-rank checkmate! [%csl Gf8][%cal Ga8f8]")],
         None),

        ("X-Ray - Exercise 15", "14.35", "1-0",
         "6k1/1R1b3p/3r2p1/1p2p3/1q6/r4P2/4BQ1P/3R2K1 w - - 0 1",
         "Exercise 358. White to move.\nWhite's rook on d1 X-rays d7 through Black's d6-rook. Capture the bishop on d7 safely. [%csl Rd7][%cal Gb7d7,Gd1d7]",
         [("Rxd7", "White wins the d7-bishop because the d1-rook X-ray supports d7 along the d-file. [%csl Rd7][%cal Gb7d7]"),
          ("Rxd7", "Black captures the rook."),
          ("Rxd7", "White recaptures cleanly and stands a full piece up. [%csl Gd7][%cal Gd1d7]")],
         None),

        ("X-Ray - Exercise 16", "14.36", "0-1",
         "rn2k2r/p3ppb1/b2p2p1/q2P1PPp/1Qp1PN1N/3P4/P6P/1RB1KB1R b - - 0 1",
         "Exercise 359. Black to move.\nUse Black's dark-squared bishop to fork king and queen with X-ray support from the queen on a5. [%csl Rc3,Ye1][%cal Gg7c3,Ga5c3]",
         [("Bc3+", "A royal fork supported via X-ray by Black's queen on a5 through White's b4-queen. [%csl Rc3][%cal Gg7c3]"),
          ("Qxc3", "Forced recapture."),
          ("Qxc3+", "Black wins White's queen cleanly with check. [%csl Gc3][%cal Ga5c3]")],
         None),

        ("X-Ray - Exercise 17", "14.37", "1-0",
         "r4rk1/pp1b2pp/4p1p1/3pP3/1b1N4/6B1/PqPQ1PPP/RR4K1 w - - 0 1",
         "Exercise 360. White to move.\nWhite's rook on b1 X-rays b4 through Black's queen on b2. Capture on b4 at once. [%csl Rb4][%cal Gd2b4,Gb1b4]",
         [("Qxb4", "White wins Black's bishop cleanly because the b1-rook X-ray defends b4 through the b2-queen. [%csl Rb4][%cal Gd2b4]"),
          ("Qxb4", "Black trades queens."),
          ("Rxb4", "White recaptures and remains a full minor piece up. [%csl Gb4][%cal Gb1b4]")],
         None),

        ("X-Ray - Exercise 18", "14.38", "1-0",
         "4Rbr1/pp1k1p2/5p2/Q2n3p/2pq1B1P/P5P1/1P3P1K/8 w - - 0 1",
         "Exercise 361. White to move.\nCoordinate the queen with the e8-rook via an X-ray defense through Black's king to mate immediately. [%csl Yd7,Re8][%cal Ga5b5,Gb5e8]",
         [("Qb5#", "The queen delivers checkmate on b5 while X-ray defending the e8-rook through Black's king. [%csl Gb5,Ge8][%cal Ga5b5,Gb5e8]")],
         None),

        ("X-Ray - Exercise 19", "14.39", "1-0",
         "4R3/1q3kb1/p4p1p/2Q5/2p5/7P/1P4P1/6K1 w - - 0 1",
         "Exercise 362. White to move.\nDeliver checkmate by posting the queen where it X-ray guards the e8-rook through Black's king. [%csl Yf7,Re8][%cal Gc5h5,Gh5e8]",
         [("Qh5#", "The queen checks on h5 while defending the e8-rook via X-ray along the fifth rank through Black's king—mate! [%csl Gh5,Ge8][%cal Gc5h5,Gh5e8]")],
         None),

        ("X-Ray - Exercise 20", "14.40", "1-0",
         "4r2k/Bb1n2pp/2q1r3/1R1Qpp2/2P5/5P2/P4KPP/4RB2 w - - 0 1",
         "Exercise 363. White to move.\nWhite's queen on d5 X-rays the b7-bishop through Black's queen on c6. Capture on b7 cleanly. [%csl Rb7][%cal Gb5b7,Gd5b7]",
         [("Rxb7", "White captures the b7-bishop, protected via X-ray by White's queen on d5 through Black's c6-queen. [%csl Rb7][%cal Gb5b7]"),
          ("Qxd5", "Taking the white queen fails to save material."),
          ("cxd5", "White recaptures and remains a full minor piece ahead. [%csl Gd5][%cal Gc4d5]")],
         None),
    ]

    for ev, rnd, res, fen, init_c, main_m, side_m in exercises:
        games.append(make_game(ev, rnd, res, fen, "X-Ray", "Book Exercises", init_c, main_m, side_m))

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
