#!/usr/bin/env python3
"""
tools/generate_ch06_pgn.py - Generate Chapter 06: The value of the pieces PGN for yusupov_fundamentals_1.
Strictly complies with Curriculum Standards, docs/validate_pgn.py, and WorkbookBuilder source fidelity.
PGN destination is strictly inside 'My Courses PGN Database/yusupov_fundamentals_1/'.
"""

import os
import chess
import chess.pgn

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUTPUT_PGN = os.path.join(REPO_ROOT, "My Courses PGN Database", "yusupov_fundamentals_1", "Chapter06_The_value_of_the_pieces.pgn")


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

    # Theory 6-1: B. Horwitz (1880)
    games.append(make_game(
        event="Value of the Pieces - Piece Placement (Study 1)",
        site="Training Study", date="1880.??.??", round_num="6.T1",
        white="B. Horwitz", black="Black", result="1-0",
        fen="6b1/5p2/2B2K2/7k/8/6P1/8/8 w - - 0 1",
        topic="Relative strength of the pieces", section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "Although standard piece values rate a minor piece at three pawns, piece placement changes everything. "
            "White wins here because Black's bishop and king are passively trapped on the edge. [%csl Rh5,Rg8][%cal Gc6f3]"
        ),
        mainline_moves=[
            ("Bf3+", "Forcing the black king onto the edge."),
            ("Kh6", "Forced corner retreat."),
            ("g4", "Closing the cage around Black's king."),
            ("Kh7", "Avoiding immediate mate on g5."),
            ("g5", "Advancing steadily."),
            ("Kh8", "Only move."),
            ("Be4", "Wait move putting Black into mutual zugzwang!"),
            ("Bh7", "Forced surrender of the bishop."),
            ("Bxh7", ""), ("Kxh7", ""), ("Kxf7", "Winning cleanly by escorting the g-pawn home."),
            ("Kh8", ""), ("Kg6", ""), ("Kg8", ""), ("Kh6", ""), ("Kh8", ""), ("g6", "Decisive advantage.")
        ],
        sidelines=[
            (2, [("Bh7", "Trying to block with the bishop fails immediately."), ("g5#", "Checkmate!")])
        ]
    ))

    # Theory 6-2: M. Taimanov - G. Lisitsin (Leningrad 1949)
    games.append(make_game(
        event="Value of the Pieces - Active Piece Coordination (Study 2)",
        site="USSR Ch Semifinal, Leningrad", date="1949.??.??", round_num="6.T2",
        white="M. Taimanov", black="G. Lisitsin", result="1-0",
        fen="n1r1n1k1/1pr1q1pp/p3p3/P1N1N3/3P1P2/1QR1P3/P5PP/2R3K1 w - - 0 1",
        topic="Relative strength of the pieces", section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "White exploits central control, active piece coordination, and high mobility to launch a startling tactical combination. [%cal Gc5b7,Gb3b7]"
        ),
        mainline_moves=[
            ("Nxb7", "!! Sacrificing on b7 to shred Black's queenside defenses."),
            ("Rxb7", "Virtually forced."),
            ("Qxb7", "! Surrendering the queen for two active rooks and total domination."),
            ("Qxb7", ""), ("Rxc8", "Attacking the passive knight on e8."),
            ("Kf8", ""), ("Rb8", "! After this strong move, Black can no longer defend both knights."),
            ("Qe7", "Retreating the queen."),
            ("Rxa8", "White emerges with a decisive material and positional advantage."),
            ("g6", ""), ("Rcc8", ""), ("Kg7", ""), ("Rxe8", ""),
            ("Qc7", ""), ("Rec8", ""), ("Qb7", ""), ("Rab8", ""),
            ("Qa7", ""), ("Rh8", ""), ("Qe7", ""), ("Rbg8+", ""),
            ("Kh6", ""), ("Rxg6+", ""), ("Kh5", ""), ("Rg3", ""),
            ("Kh4", ""), ("Nf3+", ""), ("Kh5", ""), ("Rhg8", "Black resigns.")
        ],
        sidelines=[
            (6, [("Qxb8", "Returning the queen fails immediately."), ("Nd7+", "Knight fork winning cleanly.")]),
            (6, [("Qa7", "Side-stepping along the seventh rank loses by force."),
                 ("Rxe8+", "!"), ("Kxe8", ""), ("Rc8+", ""), ("Ke7", ""), ("Nc6+", "Royal fork!")])
        ]
    ))

    # Theory 6-3: Mantefel - Presnjakov (Penza 1950)
    games.append(make_game(
        event="Value of the Pieces - Mobility Over Material (Study 3)",
        site="Penza", date="1950.??.??", round_num="6.T3",
        white="Mantefel", black="Presnjakov", result="1-0",
        fen="8/pp6/2p2q2/6k1/3bQ2p/3B4/PP4PP/7K w - - 0 1",
        topic="Relative strength of the pieces", section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "White opens the h-file so the queen and light-squared bishop overpower Black's scattered forces. [%cal Gg2g3,Gd3h7]"
        ),
        mainline_moves=[
            ("g3", "! Opening the kingside lines; Black resigned as mate and bishop loss cannot both be prevented."),
            ("hxg3", ""), ("hxg3", "Threatening decisive infiltration on the h-file."),
            ("Qh6+", "Spite check."), ("Kg2", "Calmly escaping."), ("c5", ""), ("Qf5#", "Checkmate!")
        ],
        sidelines=[
            (2, [("Kh6", ""), ("Qh7+", ""), ("Kg5", ""), ("Qh4#", "")]),
            (2, [("Kh5", ""),
                 ("Qh7+", "", [[("Qh6", ""), ("Qf5+", ""), ("Qg5", ""), ("Qh3#", "")]]),
                 ("Kg4", "", [[("Qh3+", "Decisive.")]]),
                 ("Be2+", "", [[("Kg5", ""), ("Qh5#", "")]]),
                 ("Kxg3", ""),
                 ("Qh2#", "")])
        ]
    ))

    # Theory 6-4: R. Nezhmetdinov - Y. Estrin (Baku 1951)
    games.append(make_game(
        event="Value of the Pieces - Knight Mobility (Study 4)",
        site="USSR Ch Semifinal, Baku", date="1951.??.??", round_num="6.T4",
        white="R. Nezhmetdinov", black="Y. Estrin", result="1-0",
        fen="4r1k1/4bppp/1r2qn1p/p4N2/1pp1PQ2/1P3N1P/P4PP1/R3R1K1 w - - 0 1",
        topic="Relative strength of the pieces", section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "White wins with an artistic combination made possible by the great mobility of the f3-knight. [%cal Gf5g7,Gf3d4]"
        ),
        mainline_moves=[
            ("Nxg7", "! Breaking apart Black's kingside pawn shield."),
            ("Kxg7", ""), ("Nd4", "! Opening lines and attacking the queen simultaneously."),
            ("Qc8", ""), ("Nf5+", "Checking decisively."), ("Kg8", ""),
            ("Qg3+", "Bringing the queen into the fatal attack."), ("Ng4", ""),
            ("Qxg4+", "Black resigned; after blocking on g5 or g6, White follows up with a lethal knight check on e7.")
        ],
        sidelines=[
            (8, [("Bg5", ""), ("Nxe7+", "Forking king and queen.")]),
            (8, [("Rg6", ""), ("Nxe7+", "Forking king and queen.")])
        ]
    ))

    # Theory 6-5: Cousigne - Black (France 2002)
    games.append(make_game(
        event="Value of the Pieces - Two Rooks vs Queen (Study 5)",
        site="France", date="2002.??.??", round_num="6.T5",
        white="Cousigne", black="Black", result="0-1",
        fen="8/4r1k1/6r1/5Q1K/4p3/4P3/8/8 b - - 0 1",
        topic="Two rooks against a queen", section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "Two rooks are normally stronger than a queen because they double up against the same targets. "
            "Here Black's king is safe while White's king and queen are awkwardly placed, allowing a clean win. [%cal Ge7e6]"
        ),
        mainline_moves=[
            ("Ree6", "! Preparing a decisive rook check along the h-file and trapping White's queen."),
            ("Qd5", "Trying to flee."), ("Rh6+", ""), ("Kg4", ""), ("Reg6+", ""),
            ("Kf4", ""), ("Rh4+", ""), ("Kf5", ""), ("Rh5+", ""), ("Kf4", ""),
            ("Rxd5", "Black captures White's queen and wins effortlessly.")
        ]
    ))

    # Theory 6-6: J. Nunn - Black (Linares 1988)
    games.append(make_game(
        event="Value of the Pieces - Rook and Minor Piece vs Queen (Study 6)",
        site="Linares", date="1988.??.??", round_num="6.T6",
        white="J. Nunn", black="Black", result="0-1",
        fen="8/5pp1/4n1k1/5r1p/8/3Q4/5P1K/8 b - - 0 1",
        topic="Rook and minor piece against queen", section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "When play is concentrated on a single wing, a rook and minor piece are fully competitive against a queen. "
            "Black redeploys the knight to hunt down White's weak f2-pawn and advance the kingside majority. [%cal Ge6g5,Gg5f3]"
        ),
        mainline_moves=[
            ("Ng5", "! Redeploying the knight toward f3 and g4 to attack f2."),
            ("Kg3", ""), ("Nf3", ""), ("Qe4", ""), ("Ne5", ""),
            ("Qc2", ""), ("Ng4", ""), ("f3", ""), ("Ne5", ""), ("f4", ""),
            ("Ng4", ""), ("Qd3", ""), ("Nh6", "Planning to unpin cleanly by advancing the g-pawn."),
            ("Qd6+", ""), ("Kh7", ""), ("Qd3", ""), ("g6", ""), ("Qd7", ""),
            ("Ng4", ""), ("Qa7", ""), ("Kg7", ""), ("Qd4+", ""), ("Nf6", ""),
            ("Qb2", ""), ("Kh7", ""), ("Qb7", ""), ("Nd5", "-+"),
            ("Qa7", ""), ("Nxf4", ""), ("Qd7", ""), ("Ne6", ""), ("Qb7", ""),
            ("Rf4", ""), ("Qb5", ""), ("h4+", ""), ("Kh3", ""), ("g5", ""),
            ("Qb7", "?!"), ("Nf8", "! Heading to g6 to shield the black king completely."),
            ("Qd5", ""), ("Kh6", ""), ("Qd6+", ""), ("Ng6", ""), ("Qd2", ""),
            ("g4+", ""), ("Kg2", ""), ("Kh5", ""), ("Qd5+", ""), ("f5", ""),
            ("Qd7", ""), ("h3+", ""), ("Kg1", ""), ("g3", "!"), ("Qh7+", ""),
            ("Kg5", ""), ("Qxh3", ""), ("Nh4", "! White resigned in view of unstoppable kingside threats.")
        ],
        sidelines=[
            (14, [("Qe7", ""), ("g6", ""), ("Qf8", ""), ("Ng4", ""), ("Kf3", ""), ("Ne5+", "Winning decisively.")]),
            (36, [("Qd3+", ""), ("Kg7", ""), ("Qc3+", ""), ("Nd4", "!? Resisting slightly longer.")]),
            (38, [("Qe7", ""), ("g4+", ""), ("Kg2", ""), ("Ng6", "-+")])
        ]
    ))

    # Theory 6-7: M. Petursson - J. Nunn (Reykjavik 1990)
    games.append(make_game(
        event="Value of the Pieces - Minor Piece Over Three Pawns (Study 7)",
        site="Reykjavik", date="1990.??.??", round_num="6.T7",
        white="M. Petursson", black="J. Nunn", result="1-0",
        fen="2bbr3/6kp/1p1q1pp1/r1p5/2BpPN2/3N4/2Q3PP/4RRK1 w - - 0 1",
        topic="Minor piece against three pawns", section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "In the middlegame, an extra minor piece normally defeats three scattered pawns because the extra piece generates a direct kingside attack. [%cal Gc2f2,Ge4e5]"
        ),
        mainline_moves=[
            ("Qf2", "! Targeting the kingside before breaking open the center."),
            ("Ra7", ""), ("e5", "! White has an extra piece and attacks energetically."),
            ("fxe5", ""), ("Nxe5", ""), ("Rae7", ""),
            ("Nf7", "! Decisive tactical blow."), ("Rxf7", ""), ("Rxe8", "White wins cleanly.")
        ],
        sidelines=[
            (0, [("b5", "Queenside counterplay comes too late."),
                 ("e5", "!"), ("fxe5", ""),
                 ("Nxe5", "!", [[("Rxe5", ""), ("Rxe5", ""), ("Qxe5", ""), ("Ne6+", "!"), ("Kh6", ""), ("Qf8+", ""), ("Kh5", ""), ("Be2+", ""), ("Qxe2", ""), ("Nf4+", "Winning.")]]),
                 ("bxc4", ""),
                 ("Nh5+", "!"), ("gxh5", ""), ("Qf7+", "Crushing attack.")]),
            (4, [("Rxe5", ""), ("Rxe5", ""), ("Qxe5", ""),
                 ("Ne6+", "!", [[("Bxe6", ""), ("Qf8#", "Checkmate.")]]),
                 ("Kh6", ""),
                 ("Qf8+", ""), ("Kh5", ""), ("Be2+", ""), ("Qxe2", ""), ("Nf4+", "Forking king and queen.")]),
            (4, [("Bg5", ""), ("Nf7", "!"), ("Rxf7", ""), ("Nh5+", "!"), ("Kh6", ""),
                 ("Qxf7", ""), ("Rxe1", ""),
                 ("Rxe1", "", [[("Kxh5", ""), ("Qxh7+", ""), ("Bh6", ""), ("Be2+", ""), ("Kg5", ""), ("h4+", "Decisive attack.")]]),
                 ("gxh5", ""),
                 ("Bd3", ""), ("Be3+", ""), ("Rxe3", ""), ("dxe3", ""), ("Qxh7+", ""),
                 ("Kg5", ""),
                 ("Qg7+", "", [[("Kf4", ""), ("Qg3#", "")]]),
                 ("Kh4", ""),
                 ("g3+", ""), ("Kh3", ""), ("Bf1#", "Checkmate.")]),
            (6, [("Qc6", ""), ("Nxd8", "Winning cleanly.")]),
            (6, [("Qc7", ""), ("Nh5+", ""), ("gxh5", ""), ("Qf6+", "Winning attack.")])
        ]
    ))

    # Theory 6-8: V. Babula - M. Kaminski (Lazne Bohdanec 1996)
    games.append(make_game(
        event="Value of the Pieces - Two Minor Pieces vs Rook and Pawns (Study 8)",
        site="Lazne Bohdanec", date="1996.??.??", round_num="6.T8",
        white="V. Babula", black="M. Kaminski", result="1-0",
        fen="4rrk1/ppp2pq1/7p/2P3p1/8/P4PPB/2QB2KP/4R3 w - - 0 1",
        topic="Two minor pieces against rook and pawns", section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "In the middlegame, two active minor pieces frequently overpower a rook and two pawns when targeting an exposed enemy king. [%cal Gd2c3]"
        ),
        mainline_moves=[
            ("Bc3", "Exploiting the open dark squares around Black's king."),
            ("f6", "Forced block."),
            ("Be6+", ""), ("Kh8", ""), ("Qf5", ""), ("c6", ""), ("Rd1", ""), ("Re7", ""),
            ("Rd6", "!"), ("h5", ""), ("Bc4", "Black cannot defend the f6-pawn.")
        ],
        sidelines=[
            (0, [("Rxe1", ""), ("Bxg7", ""), ("Kxg7", ""), ("Qc3+", "Winning Black's rook.")]),
            (0, [("Qg6", ""), ("Bf5", ""), ("Qc6", ""), ("Bh7#", "Checkmate.")])
        ]
    ))

    # =========================================================================
    # Exercises 6-1 to 6-12 (Max score: 19 points)
    # =========================================================================
    games.append(make_game(
        event="Value of the Pieces - Exercise 01 (S. Kindermann - Black)",
        site="Bundesliga", date="1996.??.??", round_num="6.1",
        white="S. Kindermann", black="Black", result="1/2-1/2",
        fen="8/4bkp1/8/2r2p2/Kp4p1/1P1Q4/8/8 w - - 0 1",
        topic="Defensive stalemate motif", section="Exercises",
        initial_comment="Exercise 6-1. White to move.\nBlack holds a decisive material advantage, so White must find an immediate saving resource. [%cal Gd3f5]",
        mainline_moves=[
            ("Qxf5+", "!!"), ("Rxf5", "Stalemate! White forces a miraculous draw despite being far behind in material.")
        ]
    ))

    games.append(make_game(
        event="Value of the Pieces - Exercise 02 (L. Portisch - O. Panno)",
        site="Madrid", date="1973.??.??", round_num="6.2",
        white="L. Portisch", black="O. Panno", result="1-0",
        fen="2r5/p3qrkp/4ppp1/np4p1/2pP2NP/1PP2NPP/P4P2/R1BQ2K1 w - - 0 1",
        topic="Rook and two pawns vs two knights", section="Exercises",
        initial_comment="Exercise 6-2. White to move.\nEvaluate the trade ahead and execute a tactical combination against Black's kingside. [%cal Gg4h6,Gf3g5]",
        mainline_moves=[
            ("Nxh6", "! An equally strong sequence starts with pushing on the b-file first."),
            ("Kxh6", ""), ("Nxg5", ""), ("Kg7", ""), ("Nxf7", "White has won a rook and two pawns for two knights."),
            ("Qxf7", ""), ("b4", ""), ("Nb7", ""), ("Bf4", "+-"), ("a5", ""),
            ("bxa5", ""), ("Ra8", ""), ("a4", ""), ("bxa4", ""), ("Rxa4", ""), ("Rxa5", ""),
            ("Rb4", ""), ("Ra8", ""), ("Rb6", ""), ("Nd8", ""), ("Qb1", ""), ("Ra7", ""),
            ("Kg2", ""), ("Rb7", ""), ("Rxb7", ""), ("Nxb7", ""), ("Qb6", ""), ("Qd7", ""),
            ("Qc7", "The exchange of queens leaves Black's knight marooned on b7.")
        ],
        sidelines=[
            (-1, [("b4", ""), ("Nc6", ""), ("Nxh6", "Transposing cleanly.")]),
            (2, [("Rcf8", ""), ("Nxe6+", "+-")]),
            (2, [("fxg5", ""), ("Bxg5+", "+-")])
        ]
    ))

    games.append(make_game(
        event="Value of the Pieces - Exercise 03 (J. Hodgson - A. Yermolinsky)",
        site="Hastings", date="1996.??.??", round_num="6.3",
        white="J. Hodgson", black="A. Yermolinsky", result="0-1",
        fen="7k/pp3r1p/bpn1ppRQ/8/3P4/q1P1PP2/PP1K3P/R7 b - - 0 1",
        topic="Attacking the misplaced king", section="Exercises",
        initial_comment="Exercise 6-3. Black to move.\nBlack's king safety looks compromised on the edge, yet the white king sits dangerously exposed in the center. [%cal Gc6e5]",
        mainline_moves=[
            ("Ne5", "! Black leaves White with zero satisfactory defenses, and White resigned."),
            ("dxe5", ""), ("Rd7+", ""), ("Ke1", ""), ("Qxc3+", ""), ("Kf2", ""),
            ("Rd2+", ""), ("Kg3", ""), ("Qxe5+", ""), ("Qf4", ""), ("Qxf4+", ""), ("exf4", ""), ("hxg6", "-+")
        ],
        sidelines=[
            (-1, [("Ne7", "Far less convincing."), ("Rg2", ""), ("Nd5", ""), ("Rag1", "Unclear.")]),
            (-1, [("Na5", "Not as precise because White retains extra options.")]),
            (0, [("Rag1", ""), ("Nxf3+", ""), ("Kd1", ""), ("Nxg1", "-+")]),
            (0, [("Rxf6", ""), ("Nxf3+", ""), ("Kd1", "Crushing attack.")])
        ]
    ))

    games.append(make_game(
        event="Value of the Pieces - Exercise 04 (H. Kmoch - Prinz)",
        site="Amsterdam", date="1940.??.??", round_num="6.4",
        white="H. Kmoch", black="Prinz", result="1-0",
        fen="r2q1r2/p4pkp/1p2p1p1/2p3N1/2BP4/2N1P3/PP4PP/3R1RK1 w - - 0 1",
        topic="Active pieces vs material", section="Exercises",
        initial_comment="Exercise 6-4. White to move.\nWhite's minor pieces and rooks stand powerfully poised for a decisive exchange sacrifice on f7. [%cal Gf1f7]",
        mainline_moves=[
            ("Rxf7+", "! Black resigned at once as every defense drops heavy material or walks into checkmate."),
            ("Kh6", ""), ("Rxh7+", ""), ("Kxg5", ""), ("h4+", ""),
            ("Kg4", ""),
            ("Be2+", ""), ("Rf3", ""),
            ("Bxf3+", ""), ("Kf5", ""), ("Rf7+", ""), ("Qf6", ""), ("g4#", "Checkmate.")
        ],
        sidelines=[
            (0, [("Rxf7", ""), ("Nxe6+", "Royal fork.")]),
            (0, [("Kg8", ""), ("Nxe6", "+-")]),
            (4, [("Kf6", ""), ("Rf1#", "Mate.")]),
            (6, [("Kg3", ""), ("Ne4#", "")]),
            (4, [("Kf5", ""), ("Rf1+", ""), ("Kg4", ""), ("Be2+", ""), ("Rf3", ""),
                 ("Bxf3+", "", [[("Kg3", ""), ("Ne4#", "")]]),
                 ("Kf5", ""), ("Be2#", "")])
        ]
    ))

    games.append(make_game(
        event="Value of the Pieces - Exercise 05 (J. Kling)",
        site="Training Study", date="1851.??.??", round_num="6.5",
        white="J. Kling", black="Black", result="1-0",
        fen="8/8/8/1Q6/5pkp/4pr2/8/6K1 w - - 0 1",
        topic="Restraining advanced pawns", section="Exercises",
        initial_comment="Exercise 6-5. White to move.\nStop Black's menacing kingside pawn roller and rook by forcing Black into mutual zugzwang! [%cal Gb5e2]",
        mainline_moves=[
            ("Qe2", "! Pinning the rook and halting Black's pawns in their tracks."),
            ("h3", "Forced push."),
            ("Kh2", "Zugzwang! Black must surrender material or walk into mate.")
        ],
        sidelines=[
            (0, [("Kg3", ""), ("Qg2#", "Checkmate.")])
        ]
    ))

    games.append(make_game(
        event="Value of the Pieces - Exercise 06 (E. Pogosiants)",
        site="Training Study", date="1964.??.??", round_num="6.6",
        white="E. Pogosiants", black="Black", result="1-0",
        fen="8/8/5Nb1/3p4/3k4/3P4/2PK4/8 w - - 0 1",
        topic="Endgame stalemates and forks", section="Exercises",
        initial_comment="Exercise 6-6. White to move.\nFind the accurate sequence to win Black's bishop without allowing a stalemate trick. [%cal Gf6d7]",
        mainline_moves=[
            ("Nd7", "! Threatening an immediate pawn mate on c3."),
            ("Bxd3", "! Black takes the pawn safely because recapturing would stalemate Black's king."),
            ("c3+", "! Instead of capturing the bishop, White inserts an intermediate check."),
            ("Kc4", ""), ("Ne5+", "Forking king and bishop to win cleanly!")
        ],
        sidelines=[
            (0, [("Be8", ""), ("c3#", "Checkmate.")]),
            (2, [("Ke4", ""), ("Nc5+", "Winning the bishop by knight fork.")])
        ]
    ))

    games.append(make_game(
        event="Value of the Pieces - Exercise 07 (L. Kubbel)",
        site="Training Study", date="1935.??.??", round_num="6.7",
        white="L. Kubbel", black="Black", result="1-0",
        fen="7r/P1pq4/2p5/1k5p/5p2/4PP2/Q5PK/8 w - - 0 1",
        topic="Value of an advanced passed pawn", section="Exercises",
        initial_comment="Exercise 6-7. White to move.\nExploit the powerful passed a7-pawn by luring Black's rook with a surprising decoy! [%cal Ga2b2]",
        mainline_moves=[
            ("Qb2+", "Forcing Black's king to the rim."),
            ("Ka6", ""), ("Qb8", "! Superior to grabbing the h8-rook immediately, which only draws."),
            ("Rxb8", "Forced."), ("axb8=N+", "Underpromoting with check wins Black's queen cleanly!")
        ],
        sidelines=[
            (1, [("Qxh8", "?!"), ("Kxa7", ""), ("Qxh5", ""), ("Qxd3", ""), ("Qa5+", ""), ("Kb7", ""), ("Qb4+", ""), ("Ka6", ""), ("Qxf4", ""), ("c5", "Only a draw.")])
        ]
    ))

    games.append(make_game(
        event="Value of the Pieces - Exercise 08 (F. Bondarenko)",
        site="Training Study", date="1940.??.??", round_num="6.8",
        white="F. Bondarenko", black="Black", result="1-0",
        fen="8/8/8/8/7p/1b3N1P/8/Qqk3K1 w - - 0 1",
        topic="Knight vs outside passed pawn", section="Exercises",
        initial_comment="Exercise 6-8. White to move.\nFind the exact move order to simplify into a winning pawn ending by gaining critical tempi. [%cal Gf3d2]",
        mainline_moves=[
            ("Nd2", "! Forcing an immediate trade of queens and gaining essential king tempi."),
            ("Qxa1", ""), ("Nxb3+", ""), ("Kb1", ""), ("Nxa1", ""), ("Kxa1", ""),
            ("Kg2", "Winning with ease (reaching f2 also wins cleanly)."),
            ("Kb2", ""), ("Kf3", ""), ("Kc3", ""), ("Kg4", ""), ("Kd4", ""),
            ("Kxh4", ""), ("Ke5", ""), ("Kg5", ""), ("Ke6", ""), ("Kg6", ""),
            ("Ke7", ""), ("Kg7", ""), ("Ke6", ""), ("h4", ""), ("Kf5", ""),
            ("h5", ""), ("Kg5", ""), ("h6", "Promoting cleanly.")
        ],
        sidelines=[
            (-1, [("Qc3+", ""), ("Qc2", ""), ("Qe3+", ""), ("Kb2", "Unclear.")]),
            (-1, [("Qxb1+", ""), ("Kxb1", ""), ("Nd2+", ""), ("Kc2", ""), ("Nxb3", ""), ("Kxb3", ""),
                  ("Kf2", ""), ("Kc4", ""), ("Kf3", ""), ("Kd5", ""), ("Kg4", ""), ("Ke6", ""), ("Kxh4", ""), ("Kf7", "Only a draw.")])
        ]
    ))

    games.append(make_game(
        event="Value of the Pieces - Exercise 09 (B. Gulko - V. Kupreichik)",
        site="Kislovodsk", date="1982.??.??", round_num="6.9",
        white="B. Gulko", black="V. Kupreichik", result="0-1",
        fen="k2r4/1p5q/p1n5/4p3/2Q5/P3P1P1/1P3PP1/2R1K3 b - - 0 1",
        topic="Piece activity over pawns", section="Exercises",
        initial_comment="Exercise 6-9. Black to move.\nBlack brings the knight into the attack via e5 to exploit White's uncastled king. [%cal Ge5e4]",
        mainline_moves=[
            ("e4", "! Clearing the e5-square for the knight with lethal threats."),
            ("Ke2", ""), ("Qh5+", ""), ("Ke1", ""), ("Ne5", ""),
            ("Qc7", ""), ("Nd3+", "Black wins decisively.")
        ],
        sidelines=[
            (-1, [("Qh1+", ""), ("Qf1", "Much less effective.")]),
            (0, [("Qc5", ""), ("Ne5", "!"), ("Qxe5", ""), ("Qh1+", "Winning White's rook.")])
        ]
    ))

    games.append(make_game(
        event="Value of the Pieces - Exercise 10 (L. Ljubojevic - Black)",
        site="Tilburg", date="1987.??.??", round_num="6.10",
        white="L. Ljubojevic", black="Black", result="0-1",
        fen="6k1/2p3pp/p7/1p1q4/3N4/1P2K3/PB1N2PP/8 b - - 0 1",
        topic="Queen vs pieces in open positions", section="Exercises",
        initial_comment="Exercise 6-10. Black to move.\nNotice White's exposed king in the center and pinned d4-knight; strike with check! [%cal Gd5e5]",
        mainline_moves=[
            ("Qe5+", "! Intending a pawn thrust against the pinned knight; White resigned in view of impending material loss."),
            ("Kd3", ""), ("c5", ""), ("N2f3", ""), ("Qd6", "Pinning and winning the knight cleanly.")
        ]
    ))

    games.append(make_game(
        event="Value of the Pieces - Exercise 11 (P. Svidler - V. Anand)",
        site="Dos Hermanas", date="1999.??.??", round_num="6.11",
        white="P. Svidler", black="V. Anand", result="1-0",
        fen="8/2K1nk2/7P/5P2/8/8/8/8 w - - 0 1",
        topic="Advanced pawns vs knight", section="Exercises",
        initial_comment="Exercise 6-11. White to move.\nAdvance the connected passed pawns cleanly against Black's knight. [%cal Gh6h7]",
        mainline_moves=[
            ("h7", "Threatening promotion immediately."),
            ("Kg7", ""), ("f6+", "! Winning decisively.")
        ],
        sidelines=[
            (0, [("Nd5+", ""), ("Kd6", ""), ("Kg7", ""), ("Kxd5", ""), ("Kxh7", ""), ("Ke6", "Winning cleanly.")])
        ]
    ))

    games.append(make_game(
        event="Value of the Pieces - Exercise 12 (White - D. Shapiro)",
        site="World Open, Philadelphia", date="2002.??.??", round_num="6.12",
        white="White", black="D. Shapiro", result="1-0",
        fen="8/p2p2k1/3P2pp/2PN1p2/r4P1P/2K5/6P1/8 w - - 0 1",
        topic="Far-advanced passed pawns", section="Exercises",
        initial_comment="Exercise 6-12. White to move.\nWhite's far-advanced passed pawns sweep away Black's rook and pawn defenses. [%cal Gc5c6]",
        mainline_moves=[
            ("c6", "! Deciding the game immediately."),
            ("dxc6", ""), ("d7", ""), ("cxd5", ""), ("d8=Q", ""),
            ("Rc4+", ""), ("Kd3", ""), ("Re4", ""),
            ("h5", "!? Breaking apart Black's attempted fortress cleanly."),
            ("gxh5", ""), ("Qxd5", ""), ("Kg6", ""), ("Qg8+", ""), ("Kf6", ""),
            ("g3", ""), ("a5", ""), ("Qh7", "! Winning Black's remaining kingside pawns.")
        ],
        sidelines=[
            (0, [("Ra6", ""), ("Nb4", ""), ("Ra5", ""), ("cxd7", "+-")]),
            (6, [("Rxf4", ""), ("Qc7+", "+-")]),
            (7, [("Qxd5", ""), ("h5", ""), ("Qb7+", ""), ("Kh6", ""), ("Qxa7", "+-")]),
            (14, [("h4", ""), ("gxh4", ""), ("Rxf4", ""), ("Qf8+", ""), ("Ke6", ""), ("Qxh6+", "+-")])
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
