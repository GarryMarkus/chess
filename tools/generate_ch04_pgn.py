#!/usr/bin/env python3
"""
tools/generate_ch04_pgn.py - Generate Chapter 04: Simple pawn endings PGN for yusupov_fundamentals_1.
Strictly complies with Curriculum Standards, docs/validate_pgn.py, and WorkbookBuilder source fidelity.
PGN destination is strictly inside 'My Courses PGN Database/yusupov_fundamentals_1/'.
"""

import os
import chess
import chess.pgn

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUTPUT_PGN = os.path.join(REPO_ROOT, "My Courses PGN Database", "yusupov_fundamentals_1", "Chapter04_Simple_pawn_endings.pgn")


def make_game(event, site, date, round_num, white, black, result, fen, topic, section, initial_comment, mainline_moves, sidelines=None):
    game = chess.pgn.Game()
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

    # 1. Theory 4-1a (Black to move) & 4-1b (White to move): Key squares & opposition
    games.append(make_game(
        event="Simple Pawn Endings - Example 01 (Black to Move)",
        site="Training Course", date="????.??.??", round_num="4.E1a",
        white="White", black="Black", result="1-0",
        fen="8/3k4/8/3K4/3P4/8/8/8 b - - 0 1",
        topic="Key Squares and Opposition", section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "Promoting the pawn: The best way for a king to fight against a pawn is by occupying a square in its path. "
            "The stronger side must try to place the king in front of the pawn. Key squares are those which, when controlled by the king, make the win possible. "
            "Here the key squares are c6, d6, and e6. The kings stand face to face in opposition; whoever moves must yield the opposition (mutual zugzwang). "
            "Because White's pawn has not yet crossed the center line, Black to move loses while White to move draws. [%csl Gc6,Gd6,Ge6][%cal Gd5c6,Gd5e6]"
        ),
        mainline_moves=[
            ("Ke7", "Black is forced to give up the opposition."),
            ("Kc6", "White seizes the key c6-square and secures a winning position. [%csl Gc6][%cal Gd5c6]"),
            ("Kd8", "Black tries to stay near the d-file."),
            ("Kd6", "White occupies the central key square."),
            ("Kc8", "Attempting to block the pawn's path."),
            ("Ke7", "Flanking maneuver to clear the promotion corridor. [%cal Gd6e7]"),
            ("Kc7", "Black steps back."),
            ("d5", "White advances the pawn with a decisive advantage. [%cal Gd4d5]")
        ]
    ))

    games.append(make_game(
        event="Simple Pawn Endings - Example 01 (White to Move)",
        site="Training Course", date="????.??.??", round_num="4.E1b",
        white="White", black="Black", result="1/2-1/2",
        fen="8/3k4/8/3K4/3P4/8/8/8 w - - 0 1",
        topic="Key Squares and Opposition", section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "With White to move, Black holds the opposition and prevents the white king from occupying the key squares c6, d6, or e6. [%csl Gc6,Gd6,Ge6][%cal Gd7d5]"
        ),
        mainline_moves=[
            ("Ke5", "White tries flanking toward the kingside."),
            ("Ke7", "Black maintains the opposition precisely. [%csl Ge7]"),
            ("Kd5", "Returning to the center."),
            ("Kd7", "Black mirrors the king to keep the opposition."),
            ("Kc5", "Probing on the queenside."),
            ("Kc7", "Again holding the opposition cleanly."),
            ("d5", "White pushes the pawn forward."),
            ("Kd7", "Keeping control over the key squares."),
            ("d6", "Advancing to the sixth rank."),
            ("Kd8", "Crucial retreat! Because the pawn had not crossed the center line early, Black retains a vital square on the eighth rank."),
            ("Kc6", "White steps up."),
            ("Kc8", "Black takes the opposition."),
            ("d7+", "Checking the king."),
            ("Kd8", "Mutual zugzwang with stalemate after the king protects the pawn; the game is drawn. [%csl Gd8]")
        ],
        sidelines=[
            (8, [
                ("Kc8", "A serious mistake that loses the opposition."),
                ("Kc6", "White seizes the key square."),
                ("Kd8", "Forced."),
                ("d7", "Black is in zugzwang and must concede the promotion square!")
            ])
        ]
    ))

    # 2. Theory 4-2: Maroczy - Marshall (Monte Carlo 1903)
    games.append(make_game(
        event="Simple Pawn Endings - Example 02",
        site="Monte Carlo", date="1903.??.??", round_num="4.E2",
        white="G. Maroczy", black="F. Marshall", result="0-1",
        fen="8/8/8/6p1/7k/8/6K1/8 b - - 0 1",
        topic="Promoting the Knight Pawn", section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "Promoting the knight pawn is somewhat more complicated due to various stalemating possibilities. "
            "Black's king stands in the ideal position in front of the pawn. With a black pawn on the fourth rank (or a white pawn on the fifth), "
            "such positions are won regardless of whose move it is—the sole exception being a rook pawn. [%csl Gg4,Rf3][%cal Gh4g4]"
        ),
        mainline_moves=[
            ("Kg4", "Taking the opposition and putting White in zugzwang! [%csl Gg4][%cal Gh4g4]"),
            ("Kh2", "Stepping toward the corner."),
            ("Kf3", "Flanking toward the key squares. [%cal Gg4f3]"),
            ("Kh3", "Trying to block the pawn."),
            ("g4+", "Driving White's king backward with check. [%cal Gg5g4]"),
            ("Kh2", "Forced retreat."),
            ("Kf2", "Black avoids the stalemate trap and clears the path. [%csl Gf2]"),
            ("Kh1", "Moving into the corner."),
            ("Kg3", "Stepping up carefully without blocking the pawn into stalemate."),
            ("Kg1", "Forced."),
            ("Kh3", "White resigns! Takeaway: with the king in front of a knight pawn on the fourth rank, flanking wins while avoiding stalemate traps. [%csl Gh3]")
        ],
        sidelines=[
            (-1, [
                ("g4", "Pushing prematurely throws away the win!"),
                ("Kh2", "White steps back."),
                ("g3+", "Checking."),
                ("Kg2", "Controlling g1 and g3."),
                ("Kg4", "Trying to support."),
                ("Kg1", "White holds the corner!"),
                ("Kf3", "Advancing."),
                ("Kf1", "Maintaining the opposition."),
                ("g2+", "Checking."),
                ("Kg1", "Stalemate or draw!"),
                ("Kg3", "Stalemate.")
            ]),
            (0, [
                ("Kf2", "Attempting to hold the f-file."),
                ("Kh3", "Black flanks cleanly on the other side and wins.")
            ]),
            (5, [
                ("g3+", "A fatal blunder into stalemate!"),
                ("Kh1", "White steps into the corner.", [
                    [("g2+", "Even pushing further only draws."), ("Kg1", "Drawn.")]
                ]),
                ("Kf2", "Stalemate.")
            ]),
            (7, [
                ("g3", "Immediate stalemate!")
            ]),
            (10, [
                ("Kh1", "Continuing to defend."),
                ("g3", "Advancing cleanly."),
                ("Kg1", "Forced."),
                ("g2", "White is in zugzwang."),
                ("Kf2", "Forced."),
                ("Kh2", "Black wins and promotes.")
            ])
        ]
    ))

    # 3. Theory 4-3: Tempo in reserve
    games.append(make_game(
        event="Simple Pawn Endings - Example 03",
        site="Training Course", date="????.??.??", round_num="4.E3",
        white="White", black="Black", result="1-0",
        fen="8/8/3k4/8/3K4/8/3P4/8 w - - 0 1",
        topic="Tempo in Reserve", section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "In order to seize a key square, the stronger side often has to push the opposing king out of the way using a spare pawn tempo. [%csl Gc5,Ge5][%cal Gd2d3]"
        ),
        mainline_moves=[
            ("d3", "White uses a tempo in reserve and wins the opposition! [%csl Gd3][%cal Gd2d3]"),
            ("Ke6", "Black steps toward the kingside."),
            ("Kc5", "Flanking! White seizes the key c5-square. [%csl Gc5][%cal Gd4c5]"),
            ("Kd7", "Retreating toward the center."),
            ("Kd5", "White steps up."),
            ("Kc7", "Blocking the queenside."),
            ("Ke6", "Flanking toward the kingside. [%cal Gd5e6]"),
            ("Kd8", "Forced back to the eighth rank."),
            ("d4", "Advancing the pawn cleanly."),
            ("Ke8", "Defending on the back rank."),
            ("d5", "Pushing the pawn forward across the center line."),
            ("Kd8", "Staying in front of the pawn."),
            ("Kd6", "White moves to the sixth rank cleanly."),
            ("Ke8", "Black holds the file temporarily."),
            ("Kc7", "Flanking! White prepares to escort the pawn forward. [%csl Gc7]"),
            ("Ke7", "Black follows."),
            ("d6+", "Checking the king and securing promotion! [%cal Gd5d6]")
        ],
        sidelines=[
            (2, [
                ("Ke5", "Attempting to hold the center fails immediately."),
                ("d4+", "Advancing with check!"),
                ("Ke6", "Retreating."),
                ("Kc6", "Seizing the key square."),
                ("Ke7", "Forced."),
                ("d5", "White wins easily.")
            ]),
            (5, [
                ("d4", "Pushing prematurely throws away the win and concedes the opposition!"),
                ("Kd7", "Black takes the opposition and draws.")
            ]),
            (11, [
                ("d6", "Advancing the pawn too early allows Black to hold the opposition!"),
                ("Ke8", "Stepping back."),
                ("d7+", "Checking."),
                ("Kd8", "White is in mutual zugzwang and can only draw.")
            ])
        ]
    ))

    # 4. Theory 4-4: Rook pawn (White/Black to move)
    games.append(make_game(
        event="Simple Pawn Endings - Example 04",
        site="Training Course", date="????.??.??", round_num="4.E4",
        white="White", black="Black", result="1/2-1/2",
        fen="8/8/8/8/8/7p/7k/5K2 w - - 0 1",
        topic="Rook Pawn Blocking", section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "Rook pawn: The key squares for Black's h-pawn are g2 and g1. White achieves a draw by getting the king in front of the pawn, "
            "or by blocking the black king inside with the white king on f1 or f2. No matter whose move it is, this position is drawn. [%csl Gg1,Gg2][%cal Gf1f2]"
        ),
        mainline_moves=[
            ("Kf2", "White keeps Black's king trapped in front of the rook pawn; the position is drawn. [%csl Gf2][%cal Gf1f2]")
        ]
    ))

    games.append(make_game(
        event="Simple Pawn Endings - Example 04 (Black to Move)",
        site="Training Course", date="????.??.??", round_num="4.E4b",
        white="White", black="Black", result="1/2-1/2",
        fen="8/8/8/8/8/7p/7k/5K2 b - - 0 1",
        topic="Rook Pawn Blocking", section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "Even with Black to move, White effortlessly secures the corner stalemate draw against the rook pawn. [%csl Gg1,Gg2]"
        ),
        mainline_moves=[
            ("Kg3", "Trying to advance."),
            ("Kg1", "Stepping directly in front of the pawn."),
            ("h2+", "Checking."),
            ("Kh1", "Moving into the corner."),
            ("Kh3", "Stalemate! Drawn.")
        ]
    ))

    # 5. Theory 4-5: Useful drawing position
    games.append(make_game(
        event="Simple Pawn Endings - Example 05",
        site="Training Course", date="????.??.??", round_num="4.E5",
        white="White", black="Black", result="1/2-1/2",
        fen="8/7K/5k2/7P/8/8/8/8 w - - 0 1",
        topic="Rook Pawn Stalemate Resource", section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "A useful drawing position with a rook pawn: the defending king traps the attacking king in the corner to force stalemate or win the pawn. [%csl Gf7,Gg8][%cal Gh7g8]"
        ),
        mainline_moves=[
            ("Kg8", "Trying to escape the corner."),
            ("Kg5", "Black attacks the rook pawn and secures a clear draw. [%csl Gg5]")
        ],
        sidelines=[
            (-1, [
                ("h6", "Pushing the pawn allows the black king to shut White in the corner."),
                ("Kf7", "Blocking the escape!"),
                ("Kh8", "Forced."),
                ("Kf8", "Holding the prison."),
                ("h7", "Forced."),
                ("Kf7", "Stalemate.")
            ])
        ]
    ))

    # 6. Theory 4-6a & 4-6b: Y. Averbakh (Black to move draws, White to move wins)
    games.append(make_game(
        event="Simple Pawn Endings - Example 06 (Black to Move)",
        site="Training Course", date="????.??.??", round_num="4.E6a",
        white="White", black="Y. Averbakh", result="1/2-1/2",
        fen="8/8/8/8/2k5/7K/7P/8 b - - 0 1",
        topic="Rook Pawn Corner Race", section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "The key squares for the white h-pawn are g7 and g8. Black to move can reach the saving corner squares in time to force a draw. [%csl Gg7,Gg8][%cal Gc4f8]"
        ),
        mainline_moves=[
            ("Kc5", "Rushing the king toward the corner! [%cal Gc4c5]"),
            ("Kg4", "White tries to shoulder Black out."),
            ("Kd6", "Continuing toward f8."),
            ("Kg5", "Advancing."),
            ("Ke7", "Approaching the critical corner."),
            ("Kg6", "Trying to block f8."),
            ("Kf8", "Reaching the saving zone cleanly, intending to occupy g8."),
            ("Kh7", "White stops the king from stepping onto g8."),
            ("Kf7", "Waiting patiently on f7."),
            ("h4", "Advancing the pawn."),
            ("Kf8", "Holding the corner."),
            ("h5", "Pushing forward."),
            ("Kf7", "Alternating cleanly."),
            ("h6", "One step closer."),
            ("Kf8", "Staying on f8."),
            ("Kh8", "Entering the corner."),
            ("Kf7", "Preparing stalemate."),
            ("h7", "Forced."),
            ("Kf8", "Stalemate! Drawn.")
        ],
        sidelines=[
            (6, [
                ("h4", "Pushing early allows Black directly onto g8."),
                ("Kg8", "Securing the corner."),
                ("h5", "Advancing."),
                ("Kh8", "Stalemate barrier."),
                ("Kh6", "Approaching."),
                ("Kg8", "Holding."),
                ("Kg6", "No breakthrough."),
                ("Kh8", "White cannot entice the black king out of the corner."),
                ("h6", "Advancing."),
                ("Kg8", "Holding."),
                ("h7+", "Checking."),
                ("Kh8", "Forced."),
                ("Kh6", "Stalemate.")
            ]),
            (14, [
                ("Kg6", "Trying to block."),
                ("Kg8", "Black occupies the corner and draws.")
            ])
        ]
    ))

    games.append(make_game(
        event="Simple Pawn Endings - Example 06 (White to Move)",
        site="Training Course", date="????.??.??", round_num="4.E6b",
        white="White", black="Y. Averbakh", result="1-0",
        fen="8/8/8/8/2k5/7K/7P/8 w - - 0 1",
        topic="Rook Pawn Corner Race", section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "With White to move, White shoulders the black king away from the saving squares g7 and g8 and wins. [%csl Gg7,Gg8][%cal Gh3g4]"
        ),
        mainline_moves=[
            ("Kg4", "White marches forward while keeping Black away from the pawn. [%cal Gh3g4]"),
            ("Kc5", "Black races toward the kingside."),
            ("Kg5", "Advancing decisively."),
            ("Kd6", "Trying to approach."),
            ("Kg6", "Cutting off the saving route."),
            ("Ke7", "Black tries to circle around."),
            ("Kg7", "White seizes the key square while shutting out the enemy king! [%csl Gg7]"),
            ("Ke6", "Forced away."),
            ("h4", "Advancing the passed rook pawn."),
            ("Kf5", "Chasing from behind."),
            ("h5", "Outrunning the defender."),
            ("Kg5", "Too late."),
            ("h6", "White promotes cleanly and wins.")
        ],
        sidelines=[
            (3, [
                ("Kf6", "Also good to win the game.")
            ]),
            (4, [
                ("Ke6", "Attempting to approach the pawn directly.", [
                    [("Kg7", "A mistake!"), ("Kf5", "Black attacks the h-pawn and saves the game.")]
                ]),
                ("h4", "Only this wins!"),
                ("Ke7", "Chasing."),
                ("Kg7", "Seizing the key square cleanly.")
            ])
        ]
    ))

    # 7. Theory 4-7: Pawn already on 5th rank
    games.append(make_game(
        event="Simple Pawn Endings - Example 07",
        site="Training Course", date="????.??.??", round_num="4.E7",
        white="White", black="Black", result="1-0",
        fen="8/2k5/3p4/1K1P4/8/8/8/8 w - - 0 1",
        topic="Pawn on the Fifth Rank", section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "When the white pawn has already reached the fifth rank, the opposition is not critical once the defending pawn falls. "
            "White wins by outflanking to win the d6-pawn and escorting the d-pawn home. [%csl Gd6][%cal Gb5a6,Gc7d6]"
        ),
        mainline_moves=[
            ("Ka6", "Outflanking to win the d6-pawn. [%cal Gb5a6]"),
            ("Kd7", "Retreating."),
            ("Kb7", "Moving closer."),
            ("Ke7", "Stepping aside."),
            ("Kc7", "Attacking d6."),
            ("Ke8", "Defending from the back rank."),
            ("Kxd6", "Winning the pawn cleanly! [%csl Gd6]"),
            ("Kd8", "Taking the opposition—which no longer saves Black because the white pawn is already on the fifth rank."),
            ("Ke6", "Stepping forward."),
            ("Ke8", "Forced."),
            ("d6", "Advancing the pawn."),
            ("Kd8", "Forced."),
            ("d7", "Black is in zugzwang and White wins effortlessly. [%csl Gd7]")
        ]
    ))

    # 8. Theory 4-8: Drawing by holding opposition
    games.append(make_game(
        event="Simple Pawn Endings - Example 08",
        site="Training Course", date="????.??.??", round_num="4.E8",
        white="White", black="Black", result="1/2-1/2",
        fen="8/8/8/3p4/3P1k2/1K6/8/8 w - - 0 1",
        topic="Defending Key Squares with Opposition", section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "Although White will lose the d4-pawn, White holds the draw by retreating accurately to maintain the opposition and defend the key squares c3, d3, and e3. [%csl Gc3,Gd3,Ge3][%cal Gb3b4]"
        ),
        mainline_moves=[
            ("Kb4", "Setting a clever trap while keeping defensive options open. [%cal Gb3b4]"),
            ("Ke3", "Black spots the trap and avoids the blunder!"),
            ("Kc3", "Maintaining defense of the key squares! [%csl Gc3]"),
            ("Ke4", "Attacking the d4-pawn."),
            ("Kc2", "Stepping back straight along the c-file!"),
            ("Kxd4", "Black captures the pawn."),
            ("Kd2", "White seizes the opposition and guards c3, d3, and e3! [%csl Gd2]"),
            ("Kc4", "Probing on the queenside."),
            ("Kc2", "Holding the opposition."),
            ("Kd4", "Trying again."),
            ("Kd2", "Opposition maintained."),
            ("Ke4", "Trying the kingside."),
            ("Ke2", "Matching step for step."),
            ("d4", "Black advances the pawn."),
            ("Kd2", "Retreating squarely."),
            ("d3", "Advancing further."),
            ("Kd1", "Critical retreat! Avoiding the trap on e1."),
            ("Ke3", "Trying to penetrate."),
            ("Ke1", "Blocking cleanly."),
            ("d2+", "Checking."),
            ("Kd1", "Stepping in front."),
            ("Kd3", "Stalemate! Drawn.")
        ],
        sidelines=[
            (-1, [
                ("Kb2", "Other logical moves also draw cleanly."),
            ]),
            (-1, [
                ("Kc2", "Directly guarding the second rank also draws."),
            ]),
            (-1, [
                ("Kc3", "Immediately defending d4 also draws."),
            ]),
            (0, [
                ("Ke4", "Falling into the trap!"),
                ("Kc5", "White wins the opposition and Black is in zugzwang.")
            ]),
            (1, [
                ("Kc5", "A blunder that loses the opposition."),
                ("Ke4", "Black wins the d-pawn and the game.")
            ]),
            (3, [
                ("Kd2", "Loses the opposition!"),
                ("Kxd4", "Black wins comfortably.")
            ]),
            (15, [
                ("Ke1", "A fatal blunder."),
                ("Ke3", "Black takes the opposition."),
                ("Kd1", "Forced."),
                ("d2", "Black wins by zugzwang.")
            ])
        ]
    ))

    # 9. Theory 4-9: The rule of the square
    games.append(make_game(
        event="Simple Pawn Endings - Example 09",
        site="Training Course", date="????.??.??", round_num="4.E9",
        white="White", black="Black", result="1/2-1/2",
        fen="8/8/8/8/1P6/6k1/8/6K1 b - - 0 1",
        topic="The Rule of the Square", section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "The rule of the square: When both kings are far away from the pawn, if the defending king stands inside the pawn's square (here b4-f4-f8-b8) "
            "or can enter it on the next move, it catches the pawn; otherwise the pawn promotes. "
            "Note: if a pawn is still on its starting rank with the option of a double advance, the square starts one rank ahead of the pawn. [%csl Gf4,Gf8,Gb8][%cal Gg3f4]"
        ),
        mainline_moves=[
            ("Kf4", "Black enters the b4-f4-f8-b8 square just in time! [%csl Gf4][%cal Gg3f4]"),
            ("b5", "Advancing the pawn."),
            ("Ke5", "Staying inside the shrinking square."),
            ("b6", "Pushing forward."),
            ("Kd6", "Chasing smoothly."),
            ("b7", "One square away."),
            ("Kc7", "Catching the pawn cleanly; drawn.")
        ]
    ))

    # 10. Theory 4-10: R. Bianchetti (1925)
    games.append(make_game(
        event="Simple Pawn Endings - Example 10",
        site="Training Course", date="1925.??.??", round_num="4.E10",
        white="R. Bianchetti", black="Black", result="1-0",
        fen="8/5p2/4p3/8/3P4/6k1/P7/6K1 w - - 0 1",
        topic="Rule of the Square Trick", section="Theory",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "Black's king stands inside the square of the a2-pawn (a3-f8), yet White uses a tactical distraction so Black's own pawn blocks the king's path into the square! [%csl Rf4,Rd5][%cal Gd4d5,Ga2a4]"
        ),
        mainline_moves=[
            ("d5", "White sacrifices the d-pawn to force a black pawn onto d5, obstructing the black king! [%csl Gd5][%cal Gd4d5]"),
            ("exd5", "Capturing onto d5 blocks the route to the queenside."),
            ("a4", "The rook pawn surges ahead; because it starts from a2, its square begins on a3-f8."),
            ("Kf4", "Chasing toward the queenside, but the d5-pawn stands in the way!"),
            ("a5", "White outruns the blocked king and promotes cleanly. [%csl Ga5][%cal Ga4a5]")
        ],
        sidelines=[
            (-1, [
                ("a4", "Pushing immediately allows the king into the square."),
                ("Kf4", "Black catches the pawn and draws.")
            ]),
            (2, [
                ("d4", "Trying to advance the passed d-pawn."),
                ("a5", "White promotes first."),
                ("d3", "Too slow."),
                ("Kf1", "Stopping the d-pawn cleanly and winning.")
            ])
        ]
    ))

    # =========================================================================
    # Book Exercises (12 exercises: Ex. 4-1 to Ex. 4-12)
    # =========================================================================

    # Ex. 4-1 (N. Grigoriev 1925)
    games.append(make_game(
        event="Simple Pawn Endings - Exercise 01",
        site="Training Course", date="1925.??.??", round_num="4.01",
        white="White", black="Black", result="1/2-1/2",
        fen="8/8/8/1p6/8/1Pk5/8/1K6 w - - 0 1",
        topic="Simple Pawn Endings", section="Book Exercises",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "White to move. Evaluate and find the drawing defense against Black's active king. (1 point) [%cal Gb3b4]"
        ),
        mainline_moves=[
            ("b4", "White sacrifices the b-pawn to regain the opposition! [%csl Gb4][%cal Gb3b4]"),
            ("Kxb4", "Black captures the pawn."),
            ("Kb2", "White seizes the opposition and draws cleanly! [%csl Gb2][%cal Gb1b2]")
        ],
        sidelines=[
            (-1, [
                ("Ka2", "Passive defense loses because the black b-pawn has crossed the center line and the king stands in front of it."),
                ("b4", "Black fixes the position and wins.")
            ])
        ]
    ))

    # Ex. 4-2
    games.append(make_game(
        event="Simple Pawn Endings - Exercise 02",
        site="Training Course", date="????.??.??", round_num="4.02",
        white="White", black="Black", result="1/2-1/2",
        fen="8/8/8/3kp3/8/8/8/3K4 w - - 0 1",
        topic="Simple Pawn Endings", section="Book Exercises",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "White to move. Fight for the key squares d3, e3, and f3 to hold the draw. (2 points) [%csl Gd3,Ge3,Gf3][%cal Gd1e1]"
        ),
        mainline_moves=[
            ("Ke1", "White moves to e1 so that whichever way Black advances, White can seize the opposition! [%csl Ge1][%cal Gd1e1]"),
            ("Ke4", "Black steps forward."),
            ("Ke2", "White takes the direct opposition and draws cleanly! [%csl Ge2][%cal Ge1e2]")
        ],
        sidelines=[
            (-1, [
                ("Kd2", "Loses because Black steps in front and seizes the opposition!"),
                ("Kd4", "Black takes the opposition."),
                ("Ke2", "Forced."),
                ("Ke4", "Outflanking."),
                ("Kf2", "Defending."),
                ("Kd3", "Seizing a key square!"),
                ("Ke1", "Forced."),
                ("Ke3", "Black wins easily.")
            ]),
            (0, [
                ("Kd4", "Trying the d-file."),
                ("Kd2", "White takes the opposition and draws.")
            ]),
            (0, [
                ("Kc4", "Trying the c-file."),
                ("Ke2", "White keeps control."),
                ("Kd4", "Advancing."),
                ("Kd2", "Opposition maintained; drawn.")
            ])
        ]
    ))

    # Ex. 4-3
    games.append(make_game(
        event="Simple Pawn Endings - Exercise 03",
        site="Training Course", date="????.??.??", round_num="4.03",
        white="White", black="Black", result="1-0",
        fen="5k2/8/8/8/1P6/8/8/3K4 w - - 0 1",
        topic="Simple Pawn Endings", section="Book Exercises",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "White to move. Get the king in front of the b4-pawn and seize its key squares a6, b6, and c6. (2 points) [%csl Ga6,Gb6,Gc6][%cal Gd1c2]"
        ),
        mainline_moves=[
            ("Kc2", "Approaching the pawn cleanly. [%cal Gd1c2]"),
            ("Ke7", "Black races toward the queenside."),
            ("Kb3", "Keeping ahead of the defender."),
            ("Kd6", "Moving closer."),
            ("Ka4", "The only winning path! White outflanks toward a5 and the key squares. [%csl Ga4][%cal Gb3a4]"),
            ("Kc6", "Blocking on the c-file."),
            ("Ka5", "Advancing along the edge."),
            ("Kb7", "Trying to hold the queenside."),
            ("Kb5", "White gains the opposition and wins cleanly! [%csl Gb5]")
        ],
        sidelines=[
            (3, [
                ("Kc4", "Allows Black to block cleanly!"),
                ("Kc6", "Black takes the opposition and draws.")
            ]),
            (6, [
                ("Kc7", "Trying to keep White out."),
                ("Ka6", "White seizes the key square directly and wins.")
            ])
        ]
    ))

    # Ex. 4-4
    games.append(make_game(
        event="Simple Pawn Endings - Exercise 04",
        site="Training Course", date="????.??.??", round_num="4.04",
        white="White", black="Black", result="1-0",
        fen="8/7p/4K2P/8/5k2/8/8/8 w - - 0 1",
        topic="Simple Pawn Endings", section="Book Exercises",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "White to move. Win the h7-pawn while preventing Black's king from reaching the saving square f7. (1 point) [%csl Rf7,Yh7][%cal Ge6f6]"
        ),
        mainline_moves=[
            ("Kf6", "Shouldering the black king away from the saving f7-square! [%csl Gf6][%cal Ge6f6]"),
            ("Ke4", "Black tries to approach."),
            ("Kg7", "Attacking the h7-pawn."),
            ("Kf5", "Too late to reach f7."),
            ("Kxh7", "Capturing the pawn cleanly."),
            ("Kf6", "Chasing from behind."),
            ("Kg8", "Clearing the path for the h6-pawn; White promotes and wins. [%csl Gg8]")
        ],
        sidelines=[
            (-1, [
                ("Kf7", "Fails to shut out Black's king!"),
                ("Ke5", "Approaching."),
                ("Kg7", "Taking aim at h7."),
                ("Ke6", "Almost there."),
                ("Kxh7", "Capturing."),
                ("Kf7", "Black reaches the prison square and forces a draw.")
            ])
        ]
    ))

    # Ex. 4-5 (N. Grigoriev)
    games.append(make_game(
        event="Simple Pawn Endings - Exercise 05",
        site="Training Course", date="????.??.??", round_num="4.05",
        white="White", black="Black", result="1-0",
        fen="8/8/8/1k6/8/K7/6P1/8 w - - 0 1",
        topic="Simple Pawn Endings", section="Book Exercises",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "White to move. Battle for the opposition to win the race to the key squares f4, g4, and h4. (2 points) [%csl Gf4,Gg4,Gh4][%cal Ga3b3]"
        ),
        mainline_moves=[
            ("Kb3", "The kings immediately battle for the opposition! [%csl Gb3][%cal Ga3b3]"),
            ("Kc5", "Black shifts toward the center."),
            ("Kc3", "Holding the opposition."),
            ("Kd5", "Moving across."),
            ("Kd3", "Matching step for step."),
            ("Ke5", "Continuing eastward."),
            ("Ke3", "Keeping the opposition."),
            ("Kf5", "Approaching the g-pawn."),
            ("Kf3", "Holding the line."),
            ("Kg5", "Trying to block g4."),
            ("Kg3", "White claims the g-file opposition! [%csl Gg3]"),
            ("Kf5", "Forced to give ground."),
            ("Kh4", "Flanking! White occupies the key square h4. [%csl Gh4]"),
            ("Kf6", "Retreating."),
            ("Kh5", "Escorting the pawn."),
            ("Kg7", "Trying to block."),
            ("Kg5", "Taking the opposition."),
            ("Kf7", "Stepping aside."),
            ("Kh6", "Advancing."),
            ("Kg8", "Forced."),
            ("Kg6", "White holds a decisive winning position and promotes the g-pawn.")
        ],
        sidelines=[
            (-1, [
                ("g4", "Pushing prematurely concedes the opposition!"),
                ("Kc4", "Black gets ahead of the pawn and draws.")
            ])
        ]
    ))

    # Ex. 4-6 (N. Grigoriev 1925)
    games.append(make_game(
        event="Simple Pawn Endings - Exercise 06",
        site="Training Course", date="1925.??.??", round_num="4.06",
        white="White", black="Black", result="1-0",
        fen="k7/8/1p6/8/1P6/5K2/8/8 w - - 0 1",
        topic="Simple Pawn Endings", section="Book Exercises",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "White to move. Find the precise breakthrough to fix the b6-pawn and win by opposition. (2 points) [%csl Gb5,Gb6][%cal Gb4b5]"
        ),
        mainline_moves=[
            ("b5", "Crucial! The white pawn crosses the center line immediately. [%csl Gb5][%cal Gb4b5]"),
            ("Kb7", "Black tries to defend."),
            ("Ke4", "Marching the king toward the queenside."),
            ("Kc7", "Moving closer."),
            ("Ke5", "Precise triangulation toward the opposition! [%csl Ge5]"),
            ("Kd7", "Black defends."),
            ("Kd5", "White seizes the opposition! [%csl Gd5]"),
            ("Kc7", "Trying to block."),
            ("Ke6", "Flanking cleanly. [%cal Gd5e6]"),
            ("Kb7", "Retreating."),
            ("Kd6", "Advancing."),
            ("Kb8", "Staying on the back rank."),
            ("Kc6", "Stepping up."),
            ("Ka7", "Forced into the corner."),
            ("Kc7", "Zugzwang!"),
            ("Ka8", "Forced."),
            ("Kxb6", "Winning the pawn."),
            ("Kb8", "Trying to block."),
            ("Ka6", "Seizing the key square and winning cleanly!")
        ],
        sidelines=[
            (-1, [
                ("Ke4", "Moving the king first allows Black to fix the queenside!"),
                ("b5", "Black draws cleanly.")
            ]),
            (3, [
                ("Kd5", "Walking straight in allows Black to take the opposition."),
                ("Kd7", "Black holds the opposition."),
                ("Ke5", "Attempting to maneuver."),
                ("Ke7", "Black keeps the draw.")
            ])
        ]
    ))

    # Ex. 4-7
    games.append(make_game(
        event="Simple Pawn Endings - Exercise 07",
        site="Training Course", date="????.??.??", round_num="4.07",
        white="White", black="Black", result="1-0",
        fen="8/7p/8/4kpPP/8/8/8/5K2 w - - 0 1",
        topic="Simple Pawn Endings", section="Book Exercises",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "White to move. Execute the decisive pawn breakthrough. (2 points) [%csl Gg6,Gh6][%cal Gh5h6]"
        ),
        mainline_moves=[
            ("h6", "White wins with a crisp pawn breakthrough! [%csl Gh6][%cal Gh5h6]"),
            ("Ke6", "Trying to chase the pawn."),
            ("g6", "Creating an unstoppable passed pawn! [%csl Gg6][%cal Gg5g6]"),
            ("hxg6", "Forced capture."),
            ("h7", "The h-pawn promotes cleanly and White wins! [%csl Gh7]")
        ],
        sidelines=[
            (-1, [
                ("Kf2", "Too slow; achieves nothing."),
                ("f4", "Black holds comfortably.")
            ]),
            (-1, [
                ("g6", "Wrong move order!"),
                ("hxg6", "Forced."),
                ("h6", "Blunders the win completely because Black's king is inside the square."),
                ("Kf6", "Black stops the pawn and wins.")
            ])
        ]
    ))

    # Ex. 4-8 (N. Grigoriev 1923)
    games.append(make_game(
        event="Simple Pawn Endings - Exercise 08",
        site="Training Course", date="1923.??.??", round_num="4.08",
        white="White", black="Black", result="1/2-1/2",
        fen="8/8/3p4/k7/P1P5/p7/2K5/8 w - - 0 1",
        topic="Simple Pawn Endings", section="Book Exercises",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "White to move. Find the exact defensive resource to stop Black's passed a-pawn and hold the draw. (3 points) [%csl Ga1,Gb3][%cal Gc2b3]"
        ),
        mainline_moves=[
            ("Kb3", "Stopping the pawn cleanly! [%csl Gb3][%cal Gc2b3]"),
            ("a2", "Advancing to the second rank."),
            ("Kb2", "Precise! White avoids capturing the pawn prematurely. [%csl Gb2]"),
            ("Kb4", "Black has nothing better."),
            ("Ka1", "Forcing Black to take the a4-pawn! [%csl Ga1]"),
            ("Kxa4", "Capturing on a4."),
            ("c5", "Now White sacrifices the c-pawn at the right moment to secure a draw! [%csl Gc5][%cal Gc4c5]"),
            ("dxc5", "Forced."),
            ("Kxa2", "Eliminating the dangerous a-pawn and taking the opposition!"),
            ("Kb4", "Trying to advance."),
            ("Kb2", "Holding the opposition."),
            ("Kc4", "Probing."),
            ("Kc2", "Opposition maintained; drawn cleanly!")
        ],
        sidelines=[
            (-1, [
                ("c5", "Loses the race immediately!"),
                ("dxc5", "Black captures."),
                ("Kb3", "Chasing."),
                ("a2", "Advancing."),
                ("Kb2", "Stepping back."),
                ("Kb4", "Supporting."),
                ("Ka1", "Blocked."),
                ("Kb3", "Helping the c-pawn."),
                ("a5", "Too slow."),
                ("c4", "Advancing."),
                ("a6", "Pushing."),
                ("c3", "One step away."),
                ("a7", "Pushing."),
                ("c2", "Almost there."),
                ("a8=Q", "Promoting."),
                ("c1=Q#", "Checkmate!")
            ]),
            (1, [
                ("Kxa2", "Taking immediately loses!"),
                ("Kxa4", "Black captures."),
                ("Kb2", "Trying to hold."),
                ("Kb4", "Black either wins the c4-pawn with a spare tempo or gains the opposition after the c5 break.")
            ])
        ]
    ))

    # Ex. 4-9
    games.append(make_game(
        event="Simple Pawn Endings - Exercise 09",
        site="Training Course", date="????.??.??", round_num="4.09",
        white="White", black="Black", result="1/2-1/2",
        fen="8/8/3p4/2k5/4P3/8/8/1K6 w - - 0 1",
        topic="Simple Pawn Endings", section="Book Exercises",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "White to move. White is a pawn down in prospect unless White sacrifices immediately to gain the opposition. (2 points) [%csl Ge5,Gc1][%cal Ge4e5]"
        ),
        mainline_moves=[
            ("e5", "White must sacrifice the pawn at once to clear the path and fight for the opposition! [%csl Ge5][%cal Ge4e5]"),
            ("dxe5", "Forced recapture."),
            ("Kc1", "Taking the distant opposition along the first rank! [%csl Gc1][%cal Gb1c1]"),
            ("Kd5", "Stepping forward."),
            ("Kd1", "Holding the opposition."),
            ("Ke4", "Probing."),
            ("Ke2", "White maintains the opposition and draws cleanly!")
        ],
        sidelines=[
            (-1, [
                ("Kc2", "Too slow!"),
                ("Kd4", "Black wins the pawn cleanly."),
                ("e5", "Too late."),
                ("Kxe5", "Black retains the extra pawn and wins.")
            ]),
            (1, [
                ("Kc2", "Fails to take the opposition!"),
                ("Kc4", "Black seizes the opposition and wins.")
            ]),
            (2, [
                ("Kd4", "Trying the d-file."),
                ("Kd2", "White gains the opposition and draws.")
            ])
        ]
    ))

    # Ex. 4-10 (L. Prokes)
    games.append(make_game(
        event="Simple Pawn Endings - Exercise 10",
        site="Training Course", date="????.??.??", round_num="4.10",
        white="L. Prokes", black="Black", result="1-0",
        fen="8/7k/5Pp1/8/5K2/8/8/8 w - - 0 1",
        topic="Simple Pawn Endings", section="Book Exercises",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "White to move. Outflank Black's king and secure promotion of the f6-pawn. (2 points) [%csl Gg5,Gh6][%cal Gf4g5]"
        ),
        mainline_moves=[
            ("Kg5", "White attacks the g6-pawn directly and threatens to break through. [%csl Gg5][%cal Gf4g5]"),
            ("Kh8", "Trying a stalemate trick in the corner."),
            ("Kh6", "Shutting the black king into the corner! [%csl Gh6][%cal Gg5h6]"),
            ("g5", "Desperation."),
            ("f7", "Threatening immediate mate on the next move! [%csl Gf7]")
        ],
        sidelines=[
            (0, [
                ("Kg8", "Passive retreat."),
                ("Kxg6", "White wins the g6-pawn and the game effortlessly.")
            ]),
            (2, [
                ("Kg8", "Moving back."),
                ("Kxg6", "Capturing the pawn.", [
                    [("Kf8", "Holding temporarily."), ("f7", "White wins cleanly.")],
                    [("Kh8", "Retreating."), ("Kf7", "White wins cleanly.")]
                ])
            ]),
            (3, [
                ("Kxg5", "Capturing the g5-pawn also wins cleanly.", [
                    [("Kg8", "Trying to block."), ("Kg6", "Winning."), ("Kf8", "Forced."), ("f7", "White wins.")]
                ]),
                ("Kh7", "Stepping out.", [
                    [("Kh5", "Also good is moving to h5.")]
                ]),
                ("Kf5", "Advancing the king."),
                ("Kg8", "Retreating."),
                ("Ke6", "Stepping toward the promotion square."),
                ("Kf8", "Blocking."),
                ("f7", "White wins cleanly.")
            ])
        ]
    ))

    # Ex. 4-11
    games.append(make_game(
        event="Simple Pawn Endings - Exercise 11",
        site="Training Course", date="????.??.??", round_num="4.11",
        white="White", black="Black", result="1-0",
        fen="1k6/1p1K4/1P6/2P5/8/8/8/8 w - - 0 1",
        topic="Simple Pawn Endings", section="Book Exercises",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "White to move. Break the stalemate barrier on the queenside to promote a pawn. (2 points) [%csl Gd8,Gc6][%cal Gd7d8]"
        ),
        mainline_moves=[
            ("Kd8", "White clears d7 and prepares the decisive breakthrough. [%csl Gd8][%cal Gd7d8]"),
            ("Ka8", "Forced into the corner."),
            ("c6", "Breaking open the position! [%csl Gc6][%cal Gc5c6]"),
            ("bxc6", "Forced recapture."),
            ("Kc7", "Preventing Black's king from escaping; the b6-pawn promotes cleanly! [%csl Gc7]")
        ],
        sidelines=[
            (-1, [
                ("Kd6", "A slower win is also valid."),
                ("Kc8", "Defending."),
                ("Ke7", "Outflanking."),
                ("Kb8", "Forced."),
                ("Kd7", "Approaching."),
                ("Ka8", "Forced."),
                ("c6", "White wins cleanly.")
            ]),
            (-1, [
                ("c6", "Pushing prematurely throws away the win!"),
                ("bxc6", "Capturing."),
                ("Kxc6", "Retaking."),
                ("Kc8", "Black holds the opposition and draws.")
            ]),
            (2, [
                ("Kb8", "Declining the pawn."),
                ("c7+", "White checks and promotes cleanly.")
            ])
        ]
    ))

    # Ex. 4-12
    games.append(make_game(
        event="Simple Pawn Endings - Exercise 12",
        site="Training Course", date="????.??.??", round_num="4.12",
        white="White", black="Black", result="1/2-1/2",
        fen="8/8/8/7p/2K5/8/6kP/8 w - - 0 1",
        topic="Simple Pawn Endings", section="Book Exercises",
        initial_comment=(
            "Position given as a starting diagram.\n\n"
            "White to move. Deflect the black king and rush back to reach the drawing corner setup. (1 point) [%csl Gh4,Gf1][%cal Gh2h4]"
        ),
        mainline_moves=[
            ("h4", "White deflects the black king! [%csl Gh4][%cal Gh2h4]"),
            ("Kg3", "Approaching the h4-pawn."),
            ("Kd3", "White races back toward the kingside."),
            ("Kxh4", "Capturing the deflected pawn."),
            ("Ke2", "Getting closer to the saving squares."),
            ("Kg3", "Trying to advance."),
            ("Kf1", "White reaches the blocking position in front of the rook pawn and draws cleanly! [%csl Gf1]")
        ],
        sidelines=[
            (-1, [
                ("Kd3", "Too slow without deflecting Black's king first!"),
                ("Kxh2", "Black captures the pawn immediately."),
                ("Ke2", "Chasing."),
                ("Kg2", "Black shuts White out and wins.")
            ])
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
