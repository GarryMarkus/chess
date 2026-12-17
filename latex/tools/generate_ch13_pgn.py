#!/usr/bin/env python3
"""
tools/generate_ch13_pgn.py - Generate Chapter 13: Overloaded PGN for the Workbook course.
Strictly complies with Curriculum Standards, docs/validate_pgn.py, and WorkbookBuilder source fidelity.
PGN destination is strictly inside 'My Courses PGN Database/giannatos_workbook/'.
"""

import os
import chess
import chess.pgn

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUTPUT_PGN = os.path.join(REPO_ROOT, "My Courses PGN Database", "giannatos_workbook", "Chapter13_Overloaded.pgn")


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

    # 1. Theory 01 - Overloaded Concept
    games.append(make_game(
        event="Overloaded - Core Concept",
        round_num="13.01",
        result="1-0",
        fen="3R1r1k/p5p1/2b1Q2p/2q5/P7/1P6/2P2PPP/6K1 w - - 0 1",
        topic="Overloaded Fundamentals",
        section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "An overloaded or overworked piece is one performing too many defensive tasks at the same time, "
            "such as defending multiple pieces or guarding against simultaneous tactical threats.\n\n"
            "Here Black's queen on c5 is overloaded: it defends both the rook on f8 and the bishop on c6. "
            "White to move and exploit the overworked queen. [%csl Rc5,Yf8,Yc6][%cal Gd8f8,Ge6c6]"
        ),
        mainline_moves=[
            ("Rxf8+", "White captures the f8-rook with check, compelling the overloaded queen to respond. [%csl Rf8][%cal Gd8f8]"),
            ("Qxf8", "Recapturing leaves the c6-bishop completely undefended. [%csl Rc6][%cal Gc5f8]"),
            ("Qxc6", "White captures the unguarded bishop cleanly, winning a full piece. [%csl Gc6][%cal Ge6c6]")
        ]
    ))

    # Exercises 324-343 (Book Exercises)
    exercises = [
        ("Overloaded - Exercise 01", "13.21", "1-0",
         "3r2k1/2q2pbp/p1r1p1p1/1p6/1P6/2PR1Q1P/2R2PP1/5BK1 w - - 0 1",
         "Exercise 324. White to move.\nBlack's queen on c7 is guarding both rooks. Exploit the overloaded defender to win material. [%csl Rc7,Yd8,Yc6][%cal Gd3d8,Gf3c6]",
         [("Rxd8+", "White captures the d8-rook with check, forcing Black's queen away from c6. [%csl Rd8][%cal Gd3d8]"),
          ("Qxd8", "The queen abandons the c6-rook to recapture."),
          ("Qxc6", "White wins a full rook cleanly. [%csl Gc6][%cal Gf3c6]")],
         None),

        ("Overloaded - Exercise 02", "13.22", "0-1",
         "rnb1k1nr/pppp1ppp/2q5/4p3/2PbN3/1P6/PBQPPPPP/R3KBNR b - - 0 1",
         "Exercise 325. Black to move.\nWhite's queen on c2 is guarding both the bishop on b2 and the knight on e4. Win material. [%csl Rc2,Yb2,Ye4][%cal Gd4b2,Gc6e4]",
         [("Bxb2", "Black captures the bishop, forcing White's queen away from the defense of e4. [%csl Rb2][%cal Gd4b2]"),
          ("Qxb2", "Recapturing leaves the knight on e4 unguarded."),
          ("Qxe4", "Black wins a full minor piece cleanly. [%csl Ge4][%cal Gc6e4]")],
         None),

        ("Overloaded - Exercise 03", "13.23", "1-0",
         "r1b2rk1/ppp2ppp/2nq4/2b3B1/3p1n2/1N1P1N1P/PPP1BPP1/R2QR1K1 w - - 0 1",
         "Exercise 326. White to move.\nBlack's queen on d6 guards both the knight on f4 and the bishop on c5. Use the most forcing capture to win material. [%csl Rd6,Yf4,Yc5][%cal Ge2f4,Gb3c5]",
         [("Bxf4", "Capturing the f4-knight attacks the queen and forces it to abandon c5. [%csl Rf4][%cal Gg5f4]"),
          ("Qxf4", "The queen recaptures, leaving the c5-bishop unprotected."),
          ("Nxc5", "White wins a clear minor piece. [%csl Gc5][%cal Gb3c5]")],
         None),

        ("Overloaded - Exercise 04", "13.24", "1-0",
         "R2r2k1/5nbp/1p1n1pp1/2p1p3/2N1PPB1/2P1B1PP/1P6/6K1 w - - 0 1",
         "Exercise 327. White to move.\nBlack's knight on f7 guards both the rook on d8 and the knight on d6. Win material. [%csl Rf7,Yd8,Yd6][%cal Ga8d8,Gc4d6]",
         [("Rxd8+", "White captures the d8-rook with check, pulling the f7-knight away from d6. [%csl Rd8][%cal Ga8d8]"),
          ("Nxd8", "The knight must recapture, abandoning the knight on d6."),
          ("Nxd6", "White emerges a full bishop ahead in the endgame. [%csl Gd6][%cal Gc4d6]")],
         None),

        ("Overloaded - Exercise 05", "13.25", "0-1",
         "8/2q1nkpp/4pp2/R7/3P4/Q3PP2/1Br3PP/6K1 b - - 0 1",
         "Exercise 328. Black to move.\nWhite's queen on a3 guards both the bishop on b2 and the rook on a5. Exploit the overload. [%csl Ra3,Yb2,Ya5][%cal Gc2b2,Gc7a5]",
         [("Rxb2", "Capturing the b2-bishop forces White's queen off the a-file. [%csl Rb2][%cal Gc2b2]"),
          ("Qxb2", "White recaptures, leaving the rook on a5 undefended."),
          ("Qxa5", "Black wins a clean knight. [%csl Ga5][%cal Gc7a5]")],
         None),

        ("Overloaded - Exercise 06", "13.26", "0-1",
         "8/4ppk1/3b1qp1/3P3p/7P/5QP1/2R2PK1/r4B2 b - - 0 1",
         "Exercise 329. Black to move.\nWhite's king on g2 is overloaded defending both the queen on f3 and the bishop on f1. [%csl Rg2,Yf3,Yf1][%cal Gf6f3,Ga1f1]",
         [("Qxf3+", "Black trades queens with check to pull the king away from f1. [%csl Rf3][%cal Gf6f3]"),
          ("Kxf3", "Forced recapture."),
          ("Rxf1", "Black captures the undefended bishop and wins a full piece. [%csl Gf1][%cal Ga1f1]")],
         None),

        ("Overloaded - Exercise 07", "13.27", "0-1",
         "8/5k2/1p2pn1p/p1b2pp1/2P2P1q/4BBQP/PP3P2/5K2 b - - 0 1",
         "Exercise 330. Black to move.\nWhite's f2-pawn is overloaded guarding both e3 and g3. Win a piece. [%csl Rf2,Ye3,Yg3][%cal Gh4g3,Gc5e3]",
         [("Qxg3", "Black captures the queen, forcing the f2-pawn to abandon the e3-bishop. [%csl Rg3][%cal Gh4g3]"),
          ("fxg3", "Recapturing leaves the dark-squared bishop on e3 unprotected."),
          ("Bxe3", "Black wins a full minor piece cleanly. [%csl Ge3][%cal Gc5e3]")],
         None),

        ("Overloaded - Exercise 08", "13.28", "1-0",
         "1r2r1k1/8/2Q1pq1p/p2P1pp1/P2P4/Rn1PP3/5PPP/3R2K1 w - - 0 1",
         "Exercise 331. White to move.\nBlack's rook on b8 is overloaded defending both the b3-knight and the e8-rook. [%csl Rb8,Yb3,Ye8][%cal Ga3b3,Gc6e8]",
         [("Rxb3", "White captures the knight on b3, luring the b8-rook off the back rank. [%csl Rb3][%cal Ga3b3]"),
          ("Rxb3", "Recapturing leaves the e8-rook undefended."),
          ("Qxe8+", "White wins the rook with check and holds a decisive three-pawn advantage. [%csl Ge8][%cal Gc6e8]")],
         None),

        ("Overloaded - Exercise 09", "13.29", "1-0",
         "4r1k1/5p1p/5P2/1Q6/2p1qb2/4nR1P/1P2R1P1/7K w - - 0 1",
         "Exercise 332. White to move.\nBlack's queen on e4 is overloaded guarding both the back rank against mate and the bishop on f4. [%csl Re4,Yf4,Re8][%cal Gf3f4,Gb5e8]",
         [("Rxf4", "White captures the f4-bishop directly; capturing the rook allows immediate back-rank checkmate on e8. [%csl Gf4,Re8][%cal Gf3f4,Gb5e8]")],
         None),

        ("Overloaded - Exercise 10", "13.30", "0-1",
         "r4rk1/2p3pp/p2ppn2/1pb1p3/4P3/P1PPB1Nq/1P3P1N/R2Q1RK1 b - - 0 1",
         "Exercise 333. Black to move.\nWhite's f2-pawn is overloaded guarding both the e3-bishop and the g3-knight. [%csl Rf2,Ye3,Yg3][%cal Gc5e3,Gh3g3]",
         [("Bxe3", "Black captures the bishop, forcing the f2-pawn away from g3. [%csl Re3][%cal Gc5e3]"),
          ("fxe3", "White recaptures, leaving the g3-knight unguarded."),
          ("Qxg3+", "Black wins two pawns and launches a strong kingside attack. [%csl Gg3][%cal Gh3g3]")],
         None),

        ("Overloaded - Exercise 11", "13.31", "1-0",
         "r1b2rk1/pp1pppbp/6pn/q1P1n3/2B1N3/5N1P/PPP2PP1/R1BQ1RK1 w - - 0 1",
         "Exercise 334. White to move.\nBlack's dark-squared bishop on g7 guards both the e5-knight and the h6-knight. Find the correct move order. [%csl Rg7,Ye5,Yh6][%cal Gf3e5,Gc1h6]",
         [("Nxe5", "White captures on e5 first to exploit the overloaded bishop. [%csl Re5][%cal Gf3e5]"),
          ("Bxe5", "Forced recapture leaves the h6-knight undefended."),
          ("Bxh6", "White wins a full minor piece cleanly. [%csl Gh6][%cal Gc1h6]")],
         [(-1, [
             ("Bxh6", "Playing this first is ineffective because Black has an intermediate countercheck."),
             ("Nxf3+", "Black inserts a check with tempo."),
             ("Qxf3", "White must deal with the check."),
             ("Bxh6", "Black saves the piece safely.")
         ])]),

        ("Overloaded - Exercise 12", "13.32", "0-1",
         "4n3/4r3/6kp/1P2B3/3R1KP1/4R2r/8/8 b - - 0 1",
         "Exercise 335. Black to move.\nWhite's king on f4 is overloaded defending both the e3-rook and the e5-bishop. [%csl Rf4,Ye3,Ye5][%cal Gh3e3,Ge7e5]",
         [("Rxe3", "Black captures the rook on e3, dragging White's king away from e5. [%csl Re3][%cal Gh3e3]"),
          ("Kxe3", "White recaptures, abandoning the e5-bishop."),
          ("Rxe5+", "Black wins a full knight with check. [%csl Ge5][%cal Ge7e5]")],
         None),

        ("Overloaded - Exercise 13", "13.33", "1-0",
         "r4k2/1p2ppb1/3p2p1/1Q6/r6p/7P/5PP1/2R3K1 w - - 0 1",
         "Exercise 336. White to move.\nBlack's a8-rook is overloaded defending both the a4-rook and the back rank against mate. [%csl Ra8,Ya4,Rc8][%cal Gb5a4,Gc1c8]",
         [("Qxa4", "White captures the a4-rook, exploiting the back-rank weakness. [%csl Ra4][%cal Gb5a4]"),
          ("Rxa4", "Recapturing abandons the back rank completely."),
          ("Rc8#", "Back-rank checkmate! [%csl Gc8][%cal Gc1c8]")],
         [(0, [
             ("Re8", "Black does not have to recapture, defending the back rank instead, though White remains up a queen for a bishop.")
         ])]),

        ("Overloaded - Exercise 14", "13.34", "1-0",
         "5k2/pp3p2/4p3/3rPn1R/4K3/P1B5/1P3P2/8 w - - 0 1",
         "Exercise 337. White to move.\nBlack's e6-pawn is overloaded defending both the d5-rook and the f5-knight. [%csl Re6,Yd5,Yf5][%cal Gh5f5,Ge4d5]",
         [("Rxf5", "White captures the f5-knight, forcing the e6-pawn to leave d5 unguarded. [%csl Rf5][%cal Gh5f5]"),
          ("exf5+", "Capturing gives check, but abandons the rook."),
          ("Kxd5", "White wins a full bishop in the endgame. [%csl Gd5][%cal Ge4d5]")],
         None),

        ("Overloaded - Exercise 15", "13.35", "1-0",
         "1n2r2k/R1p4p/5pp1/8/2BP2P1/4rb2/P1PK3P/1R6 w - - 0 1",
         "Exercise 338. White to move.\nBlack's e8-rook is overloaded defending both the b8-knight and the e3-rook. [%csl Re8,Yb8,Ye3][%cal Gb1b8,Gd2e3]",
         [("Rxb8", "White captures the knight on b8, forcing the e8-rook off the e-file. [%csl Rb8][%cal Gb1b8]"),
          ("Rxb8", "Black recaptures, leaving the e3-rook unprotected."),
          ("Kxe3", "White wins a pawn and will soon capture c7 with a winning endgame. [%csl Ge3][%cal Gd2e3]")],
         None),

        ("Overloaded - Exercise 16", "13.36", "1-0",
         "r1b2r1k/3nb1pp/p1npB3/qp1N2P1/4P3/4BP2/PPPQ3P/R3K2R w - - 0 1",
         "Exercise 339. White to move.\nBlack's knight on c6 is overloaded defending both the a5-queen and the e7-bishop. [%csl Rc6,Ya5,Ye7][%cal Gd2a5,Gd5e7]",
         [("Qxa5", "White captures the queen, forcing the c6-knight to leave e7 undefended. [%csl Ra5][%cal Gd2a5]"),
          ("Nxa5", "Recapturing leaves the e7-bishop unprotected."),
          ("Nxe7", "White emerges two pawns ahead with strong attacking threats. [%csl Ge7][%cal Gd5e7]")],
         None),

        ("Overloaded - Exercise 17", "13.37", "1-0",
         "rn1r2k1/ppb2ppp/2p5/1P2nN2/4PBP1/7P/P1R3B1/3R2K1 w - - 0 1",
         "Exercise 340. White to move.\nBlack's bishop on c7 is overloaded defending both the d8-rook and the e5-knight. [%csl Rc7,Yd8,Ye5][%cal Gd1d8,Gf4e5]",
         [("Rxd8+", "White captures the d8-rook with check, pulling the bishop off the b8-h2 diagonal. [%csl Rd8][%cal Gd1d8]"),
          ("Bxd8", "The bishop recaptures, abandoning the e5-knight."),
          ("Bxe5", "White wins a clear minor piece. [%csl Ge5][%cal Gf4e5]")],
         None),

        ("Overloaded - Exercise 18", "13.38", "1-0",
         "5bk1/p4p2/2p2n2/1p3N2/4rBnR/5K2/P1P2P2/6N1 w - - 0 1",
         "Exercise 341. White to move.\nBlack's knight on f6 is overloaded guarding both the g4-knight and the e4-rook. [%csl Rf6,Yg4,Ye4][%cal Gh4g4,Gf3e4]",
         [("Rxg4+", "White captures the g4-knight with check, pulling the f6-knight away from e4. [%csl Rg4][%cal Gh4g4]"),
          ("Nxg4", "Forced recapture leaves the rook on e4 unprotected."),
          ("Kxe4", "White wins a full minor piece cleanly. [%csl Ge4][%cal Gf3e4]")],
         None),

        ("Overloaded - Exercise 19", "13.39", "1-0",
         "3rn2k/pp6/3r2pp/2N5/8/P6P/1P4P1/3RR1K1 w - - 0 1",
         "Exercise 342. White to move.\nBlack's rook on d8 is overloaded defending both the e8-knight and the d6-rook. [%csl Rd8,Ye8,Yd6][%cal Ge1e8,Gd1d6]",
         [("Rxe8+", "White captures the e8-knight with check, forcing the d8-rook off the d-file. [%csl Re8][%cal Ge1e8]"),
          ("Rxe8", "Recapturing leaves the rook on d6 undefended."),
          ("Rxd6", "White wins a clear knight with an easily winning endgame. [%csl Gd6][%cal Gd1d6]")],
         None),

        ("Overloaded - Exercise 20", "13.40", "1-0",
         "r1b1k2r/1ppp1ppp/p1nb1q1n/4p3/2B1P3/2PP1Q2/PP3PPP/RNB1K1NR w - - 0 1",
         "Exercise 343. White to move.\nBlack's g7-pawn is overloaded guarding both the f6-queen and the h6-knight. [%csl Rg7,Yf6,Yh6][%cal Gf3f6,Gc1h6]",
         [("Qxf6", "White captures the queen, forcing the g7-pawn to abandon the h6-knight. [%csl Rf6][%cal Gf3f6]"),
          ("gxf6", "Recapturing leaves the knight on h6 unguarded."),
          ("Bxh6", "White wins a full minor piece cleanly. [%csl Gh6][%cal Gc1h6]")],
         None),
    ]

    for ev, rnd, res, fen, init_c, main_m, side_m in exercises:
        games.append(make_game(ev, rnd, res, fen, "Overloaded", "Book Exercises", init_c, main_m, side_m))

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
