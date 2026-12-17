#!/usr/bin/env python3
"""
tools/generate_ch16_pgn.py - Generate Chapter 16: Trapping Pieces PGN for the Workbook course.
Strictly complies with Curriculum Standards, docs/validate_pgn.py, and WorkbookBuilder source fidelity.
PGN destination is strictly inside 'My Courses PGN Database/giannatos_workbook/'.
"""

import os
import chess
import chess.pgn

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUTPUT_PGN = os.path.join(REPO_ROOT, "My Courses PGN Database", "giannatos_workbook", "Chapter16_Trapping_Pieces.pgn")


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

    # 1. Theory 01 - Trapping Pieces Concept
    games.append(make_game(
        event="Trapping Pieces - Core Concept",
        round_num="16.01",
        result="1-0",
        fen="2n3k1/8/8/8/8/8/5Q2/4K3 w - - 0 1",
        topic="Trapping Pieces Fundamentals",
        section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "Trapping a piece means attacking an opponent's piece while simultaneously covering every single escape square so it cannot retreat safely.\n\n"
            "Here Black's knight stands marooned on the rim at c8. White plays cleanly to seal off every jump at once. [%csl Rc8][%cal Gf2c5,Gc5c8,Gc5a7,Gc5e7]"
        ),
        mainline_moves=[
            ("Qc5", "The queen attacks the knight directly while taking away a7, b6, d6, and e7—trapping it completely. [%csl Gc5][%cal Gf2c5]"),
            ("Kf7", "Even if Black activates the king, the knight cannot flee."),
            ("Qxc8", "White wins the trapped knight cleanly on the next turn. [%csl Gc8][%cal Gc5c8]")
        ]
    ))

    # Exercises 384-403 (Book Exercises)
    exercises = [
        ("Trapping Pieces - Exercise 01", "16.21", "0-1",
         "r6r/1Qpk1pp1/2p2nqp/2P1p3/3p4/2P1PP1P/PP4P1/R1B2RK1 b - - 0 1",
         "Exercise 384. Black to move.\nWhite's queen on b7 stands isolated deep inside Black's queenside camp. Seal off its remaining flight squares. [%csl Rb7][%cal Gh8b8]",
         [("Rhb8", "Swinging the h-rook to b8 cuts off the queen's only open squares and wins it for a rook! [%csl Gb8][%cal Gh8b8]")],
         None),

        ("Trapping Pieces - Exercise 02", "16.22", "1-0",
         "1b2r1k1/1p1nrppp/p4n2/1Npp4/P2P4/1P2PP1P/4NKPq/R1BQ1R2 w - - 0 1",
         "Exercise 385. White to move.\nBlack's queen slipped to h2 close to White's king, yet it has no safe exit squares. Attack it directly! [%csl Rh2][%cal Gf1h1]",
         [("Rh1", "The rook drops back to h1, attacking Black's queen when every retreat square is already covered! [%csl Gh1][%cal Gf1h1]")],
         None),

        ("Trapping Pieces - Exercise 03", "16.23", "1-0",
         "3r4/1p4pp/p1pkpp2/3r4/PPRP1PP1/4PK1P/8/2R5 w - - 0 1",
         "Exercise 386. White to move.\nBlack's rook on d5 is stranded in the middle of the board with no safe squares. Attack it with a pawn! [%csl Rd5][%cal Ge3e4]",
         [("e4", "Pushing the pawn catches Black's d5-rook completely off guard—it has zero safe squares on the rank or file! [%csl Ge4][%cal Ge3e4]")],
         None),

        ("Trapping Pieces - Exercise 04", "16.24", "1-0",
         "rnb1k1nr/pppp1ppp/1b3q2/4p3/1PP1P3/2BP2P1/P4P1P/RN1QKBNR w - - 0 1",
         "Exercise 387. White to move.\nBlack's dark-squared bishop on b6 eyes f2, yet the queenside pawns stand ready to close the cage around it. [%csl Rb6][%cal Gc4c5]",
         [("c5", "Advancing the c-pawn traps Black's b6-bishop completely on the edge of the board! [%csl Gc5][%cal Gc4c5]")],
         None),

        ("Trapping Pieces - Exercise 05", "16.25", "0-1",
         "r2qk1nr/pp1n1pQ1/4p3/1P1p2Pp/7P/2P1PPb1/1P2K3/RNB3NR b - - 0 1",
         "Exercise 388. Black to move.\nWhite's queen grabbed on g7 while threatening h8. Use an X-ray defense to save the rook and trap the queen! [%csl Rg7,Rh8][%cal Gg3e5]",
         [("Be5", "The bishop simultaneously defends the corner rook via X-ray through White's queen and takes away its last escape square! [%csl Ge5][%cal Gg3e5]")],
         None),

        ("Trapping Pieces - Exercise 06", "16.26", "1-0",
         "r3kbnr/2p2ppp/p3p1b1/3pP3/2pP1BPq/5P2/PPPQ3P/RN3KNR w - - 0 1",
         "Exercise 389. White to move.\nWhite's bishop and queen already guard the kingside squares around h4. Attack Black's queen along the diagonal! [%csl Rh4][%cal Gf4g5]",
         [("Bg5", "Using the queen-and-bishop battery on g5 leaves Black's queen without a single safe square! [%csl Gg5][%cal Gf4g5]")],
         None),

        ("Trapping Pieces - Exercise 07", "16.27", "0-1",
         "2kr2nr/1bq1bp2/p1n1p2p/1p1pP1p1/2pP2Q1/1PP2NPB/P4PNP/R1B1R1K1 b - - 0 1",
         "Exercise 390. Black to move.\nWhite's queen stands cramped on the fourth rank with most retreats sealed off by pawns. Seal the trap! [%csl Rg4][%cal Gh6h5]",
         [("h5", "Advancing the h-pawn leaves White's queen with zero safe escape squares—it is trapped! [%csl Gh5][%cal Gh6h5]")],
         None),

        ("Trapping Pieces - Exercise 08", "16.28", "1-0",
         "2kr3r/pp1b1ppp/2p1p3/2b1Pq2/2P5/1P3N2/P3QPPP/R1B2RK1 w - - 0 1",
         "Exercise 391. White to move.\nBlack's queen on f5 has very limited mobility in the center. Bring a knight into play with gain of tempo! [%csl Rf5][%cal Gf3h4]",
         [("Nh4", "Jumping the knight to h4 attacks Black's queen when every retreat square is controlled, trapping it cleanly! [%csl Gh4][%cal Gf3h4]")],
         None),

        ("Trapping Pieces - Exercise 09", "16.29", "1-0",
         "2r3k1/5ppp/1pr5/p7/P2P4/1QP3P1/2PK3P/q1BR4 w - - 0 1",
         "Exercise 392. White to move.\nBlack's queen penetrated to a1 on the back rank, leaving its path home cut off. Shut the exit! [%csl Ra1][%cal Gc1b2]",
         [("Bb2", "Developing the bishop to b2 attacks Black's trapped queen on a1 directly! [%csl Gb2][%cal Gc1b2]")],
         None),

        ("Trapping Pieces - Exercise 10", "16.30", "0-1",
         "6k1/5pp1/p6p/P2n4/3p3B/3P2P1/5P1P/5K2 b - - 0 1",
         "Exercise 393. Black to move.\nWhite's dark-squared bishop ventured onto h4 near Black's kingside pawn chain. Box it in completely! [%csl Rh4][%cal Gg7g5]",
         [("g5", "Pushing the g-pawn locks White's bishop in its corner cage so Black captures it on the next turn. [%csl Gg5][%cal Gg7g5]")],
         None),

        ("Trapping Pieces - Exercise 11", "16.31", "0-1",
         "2rq2k1/4bp2/p2p2pQ/1p1PP2n/1P6/P1p5/2B2PP1/R3R1K1 b - - 0 1",
         "Exercise 394. Black to move.\nWhite's queen lurks near Black's kingside on h6 with very few flight squares left. Deploy the bishop! [%csl Rh6][%cal Ge7g5]",
         [("Bg5", "Interposing on g5 seals every exit for White's queen on h6, trapping it decisively! [%csl Gg5][%cal Ge7g5]")],
         None),

        ("Trapping Pieces - Exercise 12", "16.32", "1-0",
         "B7/p3kp2/1p2p1p1/2Pp3p/1P1P4/Pq4b1/1N3R2/1K1R4 w - - 0 1",
         "Exercise 395. White to move.\nBlack's queen ventured to b3 on the queenside; bring a rook forward to seal its last escape! [%csl Rb3][%cal Gd1d3]",
         [("Rd3", "The rook steps to d3, taking away Black's final retreat square and trapping the queen! [%csl Gd3][%cal Gd1d3]")],
         None),

        ("Trapping Pieces - Exercise 13", "16.33", "0-1",
         "r2q1rk1/1Qp2ppp/p1nb1n2/3p1p2/3P4/P1N1PN2/1PP2PPP/R1B1K2R b - - 0 1",
         "Exercise 396. Black to move.\nWhite's queen snatched the b7-pawn early in the opening and now faces tight quarters on the queenside. [%csl Rb7][%cal Gc6a5]",
         [("Na5", "Retreating the knight to a5 traps White's exposed queen completely along the b-file and seventh rank! [%csl Ga5][%cal Gc6a5]")],
         None),

        ("Trapping Pieces - Exercise 14", "16.34", "0-1",
         "2N5/1p4kp/p1p2p2/P2p3R/1Pr5/1K5P/8/8 b - - 0 1",
         "Exercise 397. Black to move.\nWhite's rook on h5 has surprisingly few safe squares along the h-file and fifth rank. Bring the king up! [%csl Rh5][%cal Gg7g6]",
         [("Kg6", "Stepping the king to g6 covers the fifth rank and leaves White's h5-rook completely trapped! [%csl Gg6][%cal Gg7g6]")],
         None),

        ("Trapping Pieces - Exercise 15", "16.35", "1-0",
         "r1bqkb1r/pp1npp1p/5np1/3p4/3P1B2/5N2/PPQ1PPPP/RN2KB1R w - - 0 1",
         "Exercise 398. White to move.\nBlack's queen on d8 is hemmed in by its own pieces while White's dark-squared bishop eyes c7! [%csl Rd8][%cal Gf4c7]",
         [("Bc7", "Posting the bishop on c7 attacks Black's boxed-in queen directly—every escape square is already occupied by Black's own pieces! [%csl Gc7][%cal Gf4c7]")],
         None),

        ("Trapping Pieces - Exercise 16", "16.36", "1-0",
         "1r3rk1/2p3p1/p6p/1p3p2/3R4/P2P2Pq/1PP2P2/3Q1RK1 w - - 0 1",
         "Exercise 399. White to move.\nBlack's queen stands on h3 far from support; shift the fourth-rank rook over to trap it! [%csl Rh3][%cal Gd4h4]",
         [("Rh4", "Swinging the rook to h4 seals the h-file and forces the trapped queen to surrender for only a rook! [%csl Gh4][%cal Gd4h4]")],
         None),

        ("Trapping Pieces - Exercise 17", "16.37", "0-1",
         "2k5/2pb1B1p/pb1p1p2/1p6/1P2P2B/7P/P4Pr1/RN2K3 b - - 0 1",
         "Exercise 400. Black to move.\nWhite's a1-rook sits locked out of action in the corner. Seal off its last squares along the diagonal! [%csl Ra1][%cal Gb6d4]",
         [("Bd4", "Centralizing the bishop on d4 locks in White's cornered rook on a1 completely! [%csl Gd4][%cal Gb6d4]")],
         None),

        ("Trapping Pieces - Exercise 18", "16.38", "1-0",
         "1rr3k1/1pqb1ppp/p1nppn2/8/1RP1P3/P1P1BP2/2N1B1PP/3Q1R1K w - - 0 1",
         "Exercise 401. White to move.\nNotice how Black's queen on c7 lacks open squares behind the queenside pawns. Attack along the diagonal! [%csl Rc7][%cal Ge3b6]",
         [("Bb6", "The bishop springs to b6, trapping Black's cramped queen completely against its own pawns and pieces! [%csl Gb6][%cal Ge3b6]")],
         None),

        ("Trapping Pieces - Exercise 19", "16.39", "0-1",
         "r4rk1/p4p1p/3bb3/2p2p2/8/P2B3P/2P1NPP1/R4RK1 b - - 0 1",
         "Exercise 402. Black to move.\nWhite's light-squared bishop on d3 can be caged even in the middle of an open board. Advance the c-pawn! [%csl Rd3][%cal Gc5c4]",
         [("c4", "Pushing c4 attacks the d3-bishop directly while cutting off every single diagonal retreat square! [%csl Gc4][%cal Gc5c4]")],
         None),

        ("Trapping Pieces - Exercise 20", "16.40", "1-0",
         "r2qk1nr/p3bp2/1pb1p2p/3pP3/7p/5NQ1/PPP2PP1/RNB2RK1 w - - 0 1",
         "Exercise 403. White to move.\nBlack's h8-rook is stuck inside its starting square with no escape routes. Invade g7 at once! [%csl Rh8][%cal Gg3g7]",
         [("Qg7", "Landing on g7 traps Black's h8-rook completely; it falls on the very next move! [%csl Gg7][%cal Gg3g7]")],
         None),
    ]

    for ev, rnd, res, fen, init_c, main_m, side_m in exercises:
        games.append(make_game(ev, rnd, res, fen, "Trapping Pieces", "Book Exercises", init_c, main_m, side_m))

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
