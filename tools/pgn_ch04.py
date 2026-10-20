"""
Complete generator for Chapter 04: Simple Pawn Endings
"""
import os
import sys
import chess
import chess.pgn

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pgn_utils import create_game, add_san_move, process_lichess_exercises


def build_ch04_theory():
    games = []

    # ----------------------------------------------------
    # Diag 4-1: Example 1 (Key Squares & Opposition)
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Simple Pawn Endings - Key Squares & Opposition",
            "Site": "Practice",
            "Date": "2008.??.??",
            "Round": "4.01",
            "White": "Theory",
            "Black": "Mutual Zugzwang",
            "Result": "1/2-1/2",
            "FEN": "8/3k4/8/3K4/3P4/8/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Key squares & the opposition"
        },
        fen="8/3k4/8/3K4/3P4/8/8/8 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Promoting the pawn & Key squares.\n\n"
            "The best way for the king to fight against a pawn is by occupying a square in its path. "
            "In this case the stronger side must position their own king in front of the pawn.\n\n"
            "Key squares are those which, when occupied by the attacking king, guarantee the pawn's promotion regardless of who has the move. "
            "For a pawn on the fourth rank, the key squares lie two ranks ahead (c6, d6, e6).\n\n"
            "The kings stand face to face in opposition. Whoever has the move must yield the opposition:\n"
            "• White to move: Draw (1/2-1/2)\n"
            "• Black to move: White wins (1-0)"
        ),
        csl=["Gc6", "Gd6", "Ge6"],
        cal=["d5c6", "d5d6", "d5e6"]
    )
    b1 = g1.board()
    n1 = g1

    # Main line: White to move draws
    n1, _ = add_san_move(n1, b1, "Ke5", "White leaves the opposition.", cal=["d5e5"])
    n1, _ = add_san_move(n1, b1, "Ke7!", "Black takes the opposition, defending the key squares.", cal=["d7e7"], nags=[1])
    n1, _ = add_san_move(n1, b1, "Kd5", cal=["e5d5"])
    n1, _ = add_san_move(n1, b1, "Kd7!", "Maintaining the opposition!", cal=["e7d7"], nags=[1])
    n1, _ = add_san_move(n1, b1, "Kc5", cal=["d5c5"])
    n1, _ = add_san_move(n1, b1, "Kc7!", "Denying White entry to key squares.", cal=["d7c7"], nags=[1])
    n1, _ = add_san_move(n1, b1, "d5", "Pawn advances, but White's king is no longer in front.", cal=["d4d5"])
    n1, _ = add_san_move(n1, b1, "Kd7", cal=["c7d7"])
    n1_d6, _ = add_san_move(n1, b1, "d6", cal=["d5d6"])

    # Main continuation after 5.d6: 5...Kd8! (Draw)
    n1_main, _ = add_san_move(n1_d6, b1, "Kd8!", "Crucial retreat straight back along the file!", cal=["d7d8"], nags=[1])
    n1_main, _ = add_san_move(n1_main, b1, "Kc6", cal=["c5c6"])
    n1_main, _ = add_san_move(n1_main, b1, "Kc8", "Seizing the opposition on the back rank!", cal=["d8c8"])
    n1_main, _ = add_san_move(n1_main, b1, "d7+", cal=["d6d7"])
    n1_main, _ = add_san_move(n1_main, b1, "Kd8", cal=["c8d8"])
    n1_main, _ = add_san_move(
        n1_main, b1, "Kd6",
        "Stalemate! The position is drawn (1/2-1/2).\n\n"
        "Takeaway: For a pawn on the second, third, or fourth rank, the key squares lie two ranks ahead of the pawn. Controlling any key square guarantees promotion."
    )

    # Sideline after 5.d6: 5...Kc8?? (Blunder)
    v_kc8_b = n1_d6.board()
    v_kc8_n, _ = add_san_move(n1_d6, v_kc8_b, "Kc8??", "Fatal error abandoning the pawn's file!", nags=[4])
    v_kc8_n, _ = add_san_move(v_kc8_n, v_kc8_b, "Kc6", "White seizes the key square (+-)!", cal=["c5c6"])
    v_kc8_n, _ = add_san_move(v_kc8_n, v_kc8_b, "Kd8")
    v_kc8_n, _ = add_san_move(v_kc8_n, v_kc8_b, "d7", cal=["d6d7"])
    v_kc8_n, _ = add_san_move(v_kc8_n, v_kc8_b, "Ke7")
    v_kc8_n, _ = add_san_move(v_kc8_n, v_kc8_b, "Kc7", "White promotes by force (+-).")

    games.append(g1)

    # ----------------------------------------------------
    # Diag 4-2: Maroczy - Marshall, Monte Carlo 1903
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Simple Pawn Endings - Opposition & Flanking",
            "Site": "Monte Carlo",
            "Date": "1903.??.??",
            "Round": "4.02",
            "White": "Geza Maroczy",
            "Black": "Frank Marshall",
            "Result": "0-1",
            "FEN": "8/8/8/6p1/7k/8/6K1/8 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "The opposition & outflanking"
        },
        fen="8/8/8/6p1/7k/8/6K1/8 b - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "The opposition and outflanking.\n\n"
            "Promoting a knight pawn requires extra precision to avoid stalemate traps in the corner. "
            "Frank Marshall demonstrates textbook outflanking technique."
        ),
        csl=["Gg4", "Gf3"],
        cal=["h4g4", "g4f3"]
    )
    b2 = g2.board()
    n2 = g2

    # Main line 1...Kg4!
    n2, _ = add_san_move(n2, b2, "Kg4!", "Taking the distant opposition!", cal=["h4g4"], nags=[1])
    
    # Sideline 2.Kf2
    v_kf2_b = b2.copy()
    v_kf2_n, _ = add_san_move(n2, v_kf2_b, "Kf2", "If White steps left...")
    v_kf2_n, _ = add_san_move(v_kf2_n, v_kf2_b, "Kh3", "Black flanks right (-+).", cal=["g4h3"])

    # Main line 2.Kh2
    n2, _ = add_san_move(n2, b2, "Kh2")
    n2, _ = add_san_move(n2, b2, "Kf3!", "Outflanking! Seizing the key square in front of the pawn.", cal=["g4f3"], nags=[1])
    n2, _ = add_san_move(n2, b2, "Kh3")
    n2, _ = add_san_move(n2, b2, "g4+", cal=["g5g4"])
    n2_kh2, _ = add_san_move(n2, b2, "Kh2")

    # Main line 4...Kf2!
    n2_main4, _ = add_san_move(n2_kh2, b2, "Kf2!", "Avoiding the stalemate trap!", cal=["f3f2"], nags=[1])
    n2_kh1, _ = add_san_move(n2_main4, b2, "Kh1")

    # Main line 5...Kg3!
    n2_main5, _ = add_san_move(n2_kh1, b2, "Kg3!", "Taking the direct opposition!", cal=["f2g3"], nags=[1])
    n2_main5, _ = add_san_move(n2_main5, b2, "Kg1")
    n2_res, _ = add_san_move(
        n2_main5, b2, "Kh3!",
        "White resigned (0-1). Marshall successfully ushers the pawn to promotion.\n\n"
        "Takeaway: Use outflanking to make progress when direct advance is blocked. By stepping to the flank, you force the opponent's king to give ground.",
        cal=["g3h3"],
        nags=[1]
    )

    # Resignation sibling variation under 6...Kh3!
    v_res_b = b2.copy()
    v_res_n, _ = add_san_move(n2_res, v_res_b, "Kh1", "If White continues...")
    v_res_n, _ = add_san_move(v_res_n, v_res_b, "g3", cal=["g4g3"])
    v_res_n, _ = add_san_move(v_res_n, v_res_b, "Kg1", cal=["h1g1"])
    v_res_n, _ = add_san_move(v_res_n, v_res_b, "g2", cal=["g3g2"])
    v_res_n, _ = add_san_move(v_res_n, v_res_b, "Kf2", cal=["g1f2"])
    v_res_n, _ = add_san_move(v_res_n, v_res_b, "Kh2", cal=["h3h2"])
    v_res_n, _ = add_san_move(v_res_n, v_res_b, "Ke2", cal=["f2e2"])
    v_res_n, _ = add_san_move(v_res_n, v_res_b, "g1=Q", "Black queens the pawn (-+).")

    # Sideline 4...g3+?? under 4.Kh2
    v_g3_b = n2_kh2.board()
    v_g3_n, _ = add_san_move(n2_kh2, v_g3_b, "g3+??", "Careless move throwing away the win!", nags=[4])
    v_g3_n, _ = add_san_move(v_g3_n, v_g3_b, "Kh1!", "White steps into the corner!", cal=["h2h1"], nags=[1])
    v_g3_n, _ = add_san_move(v_g3_n, v_g3_b, "Kf2", "Stalemate! (=)")

    # Sideline 5...g3?? under 5.Kh1
    v_g3_2_b = n2_kh1.board()
    v_g3_2_n, _ = add_san_move(n2_kh1, v_g3_2_b, "g3??", "Stalemate blunder!", nags=[4])

    # Sideline 1...g4?? from start
    v_g4_b = g2.board()
    v_g4_n, _ = add_san_move(g2, v_g4_b, "g4??", "Premature advance throwing away the win!", nags=[4])
    v_g4_n, _ = add_san_move(v_g4_n, v_g4_b, "Kh2", cal=["g2h2"])
    v_g4_n, _ = add_san_move(v_g4_n, v_g4_b, "g3+")
    v_g4_n, _ = add_san_move(v_g4_n, v_g4_b, "Kg2", cal=["h2g2"])
    v_g4_n, _ = add_san_move(v_g4_n, v_g4_b, "Kg4")
    v_g4_n, _ = add_san_move(v_g4_n, v_g4_b, "Kg1!", "White takes the opposition! (=)", cal=["g2g1"], nags=[1])
    v_g4_n, _ = add_san_move(v_g4_n, v_g4_b, "Kf3")
    v_g4_n, _ = add_san_move(v_g4_n, v_g4_b, "Kf1")
    v_g4_n, _ = add_san_move(v_g4_n, v_g4_b, "g2+")
    v_g4_n, _ = add_san_move(v_g4_n, v_g4_b, "Kg1")
    v_g4_n, _ = add_san_move(v_g4_n, v_g4_b, "Kg3", "Stalemate! Drawn (1/2-1/2).")

    games.append(g2)

    # ----------------------------------------------------
    # Diag 4-3: Example 3 (The Reserve Tempo)
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Simple Pawn Endings - Reserve Tempo",
            "Site": "Practice",
            "Date": "2008.??.??",
            "Round": "4.03",
            "White": "Theory",
            "Black": "Reserve Tempo",
            "Result": "1-0",
            "FEN": "8/8/3k4/8/3K4/8/3P4/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "The reserve tempo"
        },
        fen="8/8/3k4/8/3K4/8/3P4/8 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "The reserve tempo.\n\n"
            "In order to seize key squares, you often have to push the opposing king out of the way. "
            "Having a pawn move in reserve allows you to pass the move to the opponent, turning mutual zugzwang in your favor."
        ),
        csl=["Gc5", "Ge6", "Gd3"],
        cal=["d2d3", "d4c5"]
    )
    b3 = g3.board()
    n3 = g3

    # Main line: 1.d3!
    n3, _ = add_san_move(n3, b3, "d3!", "White has a tempo in reserve and gains the opposition!", cal=["d2d3"], nags=[1])
    n3, _ = add_san_move(n3, b3, "Ke6")
    n3_kc5, _ = add_san_move(n3, b3, "Kc5!", "Flanking, and the key c5-square has been seized!", cal=["d4c5"], nags=[1])
    n3, _ = add_san_move(n3_kc5, b3, "Kd7")
    n3, _ = add_san_move(n3, b3, "Kd5", cal=["c5d5"])
    n3_kc7, _ = add_san_move(n3, b3, "Kc7")
    n3_ke6_2, _ = add_san_move(n3_kc7, b3, "Ke6!", "Flanking again!", cal=["d5e6"], nags=[1])
    n3, _ = add_san_move(n3_ke6_2, b3, "Kd8")
    n3, _ = add_san_move(n3, b3, "d4", cal=["d3d4"])
    n3, _ = add_san_move(n3, b3, "Ke8")
    n3, _ = add_san_move(n3, b3, "d5", cal=["d4d5"])
    n3_kd8, _ = add_san_move(n3, b3, "Kd8")
    n3_kd6, _ = add_san_move(n3_kd8, b3, "Kd6", cal=["e6d6"])
    n3, _ = add_san_move(n3_kd6, b3, "Ke8")
    n3, _ = add_san_move(n3, b3, "Kc7", cal=["d6c7"])
    n3, _ = add_san_move(n3, b3, "Ke7")
    n3, _ = add_san_move(
        n3, b3, "d6+",
        "White wins comfortably (1-0).\n\n"
        "Takeaway: A reserve pawn tempo is one of the most powerful tactical resources in pawn endings. It allows you to pass the move to the defender and seize the opposition.",
        cal=["d5d6"]
    )

    # Sideline 2...Ke5 under 2.Kc5!
    v_ke5_b = n3_kc5.board()
    v_ke5_n, _ = add_san_move(n3_kc5, v_ke5_b, "Ke5")
    v_ke5_n, _ = add_san_move(v_ke5_n, v_ke5_b, "d4+", cal=["d3d4"])
    v_ke5_n, _ = add_san_move(v_ke5_n, v_ke5_b, "Ke6")
    v_ke5_n, _ = add_san_move(v_ke5_n, v_ke5_b, "Kc6", cal=["c5c6"])
    v_ke5_n, _ = add_san_move(v_ke5_n, v_ke5_b, "Ke7")
    v_ke5_n, _ = add_san_move(v_ke5_n, v_ke5_b, "d5", "White promotes (+-).")

    # Sideline 4.d4?? under 3...Kc7
    v_d4_b = n3_kc7.board()
    v_d4_n, _ = add_san_move(n3_kc7, v_d4_b, "d4??", "Premature pawn push yielding the opposition!", nags=[4])
    v_d4_n, _ = add_san_move(v_d4_n, v_d4_b, "Kd7!", "Black takes the opposition and draws (=).")

    # Sideline 7.d6?? under 6...Kd8
    v_d6_b = n3_kd8.board()
    v_d6_n, _ = add_san_move(n3_kd8, v_d6_b, "d6??", "Stalemate trap blunder!", nags=[4])
    v_d6_n, _ = add_san_move(v_d6_n, v_d6_b, "Ke8")
    v_d6_n, _ = add_san_move(v_d6_n, v_d6_b, "d7+")
    v_d6_n, _ = add_san_move(v_d6_n, v_d6_b, "Kd8", "Drawn (=).")

    games.append(g3)

    # ----------------------------------------------------
    # Diag 4-4: Example 4 (Rook Pawns)
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Simple Pawn Endings - Rook Pawns",
            "Site": "Practice",
            "Date": "2008.??.??",
            "Round": "4.04",
            "White": "Theory",
            "Black": "Rook Pawn Drawing Zone",
            "Result": "1/2-1/2",
            "FEN": "8/8/8/8/8/7p/7k/5K2 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Rook pawn drawing zone"
        },
        fen="8/8/8/8/8/7p/7k/5K2 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Rook pawns: The drawing zone.\n\n"
            "The rook pawn has unique drawing properties because the edge of the board limits outflanking maneuvers and provides stalemate resources. "
            "For an h-pawn, the key squares are g2 and g1 for defense.\n\n"
            "White achieves a draw if the king reaches the corner or locks Black's king on the rook file. "
            "Regardless of who has the move, the position is drawn."
        ),
        csl=["Gf2", "Gh2"],
        cal=["f1f2"]
    )
    b4 = g4.board()
    n4 = g4

    n4, _ = add_san_move(
        n4, b4, "Kf2!",
        "White locks the black king on h2. The game is drawn (1/2-1/2).\n\n"
        "Takeaway: Against a rook pawn, the defender draws if their king can reach the corner square or block the pawn directly.",
        cal=["f1f2"],
        nags=[1]
    )
    games.append(g4)

    # ----------------------------------------------------
    # Diag 4-5: Example 5 (Corner Stalemate Trap)
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Simple Pawn Endings - Corner Stalemate Trap",
            "Site": "Practice",
            "Date": "2008.??.??",
            "Round": "4.05",
            "White": "Theory",
            "Black": "Corner Stalemate Trap",
            "Result": "1/2-1/2",
            "FEN": "8/7K/5k2/7P/8/8/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Useful drawing position"
        },
        fen="8/7K/5k2/7P/8/8/8/8 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "A useful drawing position.\n\n"
            "White uses the corner to secure a draw. By stepping to g8, White leaves Black with no way to make progress without allowing stalemate."
        ),
        csl=["Gg8", "Gh8"],
        cal=["h7g8"]
    )
    b5 = g5.board()
    n5 = g5

    # Main line: 1.Kg8!
    n5_kg8, _ = add_san_move(n5, b5, "Kg8!", "White heads for the corner to ensure the draw.", cal=["h7g8"], nags=[1])
    n5_kg5, _ = add_san_move(
        n5_kg8, b5, "Kg5",
        "The game is drawn (1/2-1/2).\n\n"
        "Takeaway: In rook pawn endings, trapping the king or heading for the corner allows the weaker side to escape with a draw."
    )

    # Sideline 1.h6?
    v_h6_b = g5.board()
    v_h6_n, _ = add_san_move(g5, v_h6_b, "h6?", "Throws away the draw into stalemate.", nags=[2])
    v_h6_n, _ = add_san_move(v_h6_n, v_h6_b, "Kf7")
    v_h6_n, _ = add_san_move(v_h6_n, v_h6_b, "Kh8")
    v_h6_n, _ = add_san_move(v_h6_n, v_h6_b, "Kf8")
    v_h6_n, _ = add_san_move(v_h6_n, v_h6_b, "h7")
    v_h6_n, _ = add_san_move(v_h6_n, v_h6_b, "Kf7", "Stalemate! (=)")

    # Sideline 1...Kf5
    v_kf5_b = n5_kg8.board()
    v_kf5_n, _ = add_san_move(n5_kg8, v_kf5_b, "Kf5", "Also drawn (=).")

    games.append(g5)

    # ----------------------------------------------------
    # Diag 4-6: Example 6 (Y. Averbakh Study)
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Simple Pawn Endings - Rook Pawn Key Squares",
            "Site": "Study",
            "Date": "1954.??.??",
            "Round": "4.06",
            "White": "Yuri Averbakh",
            "Black": "Theory Example 06",
            "Result": "1-0",
            "FEN": "8/8/8/8/1k6/7K/7P/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Rook pawn key squares"
        },
        fen="8/8/8/8/1k6/7K/7P/8 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Rook pawn key squares: Averbakh study (1954).\n\n"
            "The key squares for the h-pawn are g7 and g8. "
            "If the attacking king controls either g7 or g8, the pawn promotes.\n"
            "• White to move wins (1-0) by marching directly toward the key squares.\n"
            "• Black to move draws (1/2-1/2) by rushing the king toward the corner to set up a stalemate defense."
        ),
        csl=["Gg7", "Gg8"],
        cal=["h3g4"]
    )
    b6 = g6.board()
    n6 = g6

    # Main line: White to move wins
    n6, _ = add_san_move(n6, b6, "Kg4", "Heading directly for g7/g8!", cal=["h3g4"])
    n6, _ = add_san_move(n6, b6, "Kc5")
    n6, _ = add_san_move(n6, b6, "Kg5", cal=["g4g5"])
    n6_kd6, _ = add_san_move(n6, b6, "Kd6")
    n6_kg6, _ = add_san_move(n6_kd6, b6, "Kg6", cal=["g5g6"])
    n6_ke7, _ = add_san_move(n6_kg6, b6, "Ke7")
    n6, _ = add_san_move(n6_ke7, b6, "Kg7!", "White seizes the key square g7!", cal=["g6g7"], nags=[1])
    n6, _ = add_san_move(n6, b6, "Ke6")
    n6, _ = add_san_move(n6, b6, "h4", cal=["h2h4"])
    n6, _ = add_san_move(n6, b6, "Kf5")
    n6, _ = add_san_move(n6, b6, "h5", cal=["h4h5"])
    n6, _ = add_san_move(n6, b6, "Kg5")
    n6, _ = add_san_move(
        n6, b6, "h6",
        "The h-pawn marches safely to queen (1-0).\n\n"
        "Takeaway: For a rook pawn, the only key squares are the two squares on the adjacent file next to the promotion square (g7 and g8). Reaching either one guarantees promotion.",
        cal=["h5h6"]
    )

    # Sideline 3...Ke6 under 3.Kg6
    v_ke6_b = n6_kg6.board()
    v_ke6_n, _ = add_san_move(n6_kg6, v_ke6_b, "Ke6")
    v_ke6_n_h4, _ = add_san_move(v_ke6_n, v_ke6_b, "h4!", "Only move to keep Black's king away!", cal=["h2h4"], nags=[1])
    v_ke6_n_h4, _ = add_san_move(v_ke6_n_h4, v_ke6_b, "Ke7")
    v_ke6_n_h4, _ = add_san_move(v_ke6_n_h4, v_ke6_b, "Kg7!", "Seizing g7 and winning (+-).", cal=["g6g7"], nags=[1])

    # Sub-variation 4.Kg7? under 3...Ke6
    v_kg7_sub_b = v_ke6_n.board()
    v_kg7_sub_n, _ = add_san_move(v_ke6_n, v_kg7_sub_b, "Kg7?", "Mistake allowing Black to attack the h-pawn.", nags=[2])
    v_kg7_sub_n, _ = add_san_move(v_kg7_sub_n, v_kg7_sub_b, "Kf5", "Drawn (=).")

    # Sideline 3.Kf6 under 2...Kd6
    v_kf6_b = n6_kd6.board()
    v_kf6_n, _ = add_san_move(n6_kd6, v_kf6_b, "Kf6", "Also good and winning (+-).")

    games.append(g6)

    # ----------------------------------------------------
    # Diag 4-7: Example 7 (The 5th Rank Advance)
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Simple Pawn Endings - Outflanking the Blockade",
            "Site": "Practice",
            "Date": "2008.??.??",
            "Round": "4.07",
            "White": "Theory",
            "Black": "Elementary Ending 4-7",
            "Result": "1-0",
            "FEN": "8/2k5/3p4/1K1P4/8/8/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Outflanking the blockade"
        },
        fen="8/2k5/3p4/1K1P4/8/8/8/8 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Elementary endings: Outflanking the blockade.\n\n"
            "These elementary endings must be thoroughly understood. "
            "Once the pawn has reached the 5th rank, the opposition is no longer required to win if you can outflank the defender."
        ),
        csl=["Ga6", "Gb7", "Gc7"],
        cal=["b5a6"]
    )
    b7 = g7.board()
    n7 = g7

    n7, _ = add_san_move(n7, b7, "Ka6!", "Outflanking to win the d6-pawn.", cal=["b5a6"], nags=[1])
    n7, _ = add_san_move(n7, b7, "Kd7")
    n7, _ = add_san_move(n7, b7, "Kb7", cal=["a6b7"])
    n7, _ = add_san_move(n7, b7, "Ke7")
    n7, _ = add_san_move(n7, b7, "Kc7", "White wins the d-pawn.", cal=["b7c7"])
    n7, _ = add_san_move(n7, b7, "Ke8")
    n7, _ = add_san_move(n7, b7, "Kxd6", cal=["c7d6"])
    n7, _ = add_san_move(n7, b7, "Kd8")
    n7, _ = add_san_move(n7, b7, "Ke6", cal=["d6e6"])
    n7, _ = add_san_move(n7, b7, "Ke8")
    n7, _ = add_san_move(n7, b7, "d6", cal=["d5d6"])
    n7, _ = add_san_move(n7, b7, "Kd8")
    n7, _ = add_san_move(
        n7, b7, "d7",
        "White promotes by force (1-0).\n\n"
        "Takeaway: When the pawn reaches the 5th rank, the opposition is not strictly necessary for the attacker. Outflanking allows the king to win the opposing pawn and advance.",
        cal=["d6d7"]
    )
    games.append(g7)

    # ----------------------------------------------------
    # Diag 4-8: Example 8 (Defending King Precision)
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "Simple Pawn Endings - The Defensive Opposition",
            "Site": "Practice",
            "Date": "2008.??.??",
            "Round": "4.08",
            "White": "Theory",
            "Black": "Elementary Ending 4-8",
            "Result": "1/2-1/2",
            "FEN": "8/8/8/3p4/3P1k2/1K6/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Defensive opposition"
        },
        fen="8/8/8/3p4/3P1k2/1K6/8/8 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "Elementary endings: The defensive opposition.\n\n"
            "White loses the d-pawn, but can keep the opposition and defend the key squares c3, d3, and e3."
        ),
        csl=["Gc3", "Gd3", "Ge3"],
        cal=["b3b4"]
    )
    b8 = g8.board()
    n8 = g8

    # Main line: 1.Kb4
    n8_kb4, _ = add_san_move(n8, b8, "Kb4", cal=["b3b4"])
    n8_ke3, _ = add_san_move(n8_kb4, b8, "Ke3!", "Black spots the trap!", cal=["f4e3"], nags=[1])
    n8_kc3, _ = add_san_move(n8_ke3, b8, "Kc3!", "Maintaining the opposition!", cal=["b4c3"], nags=[1])
    n8_ke4, _ = add_san_move(n8_kc3, b8, "Ke4")
    n8_kc2, _ = add_san_move(n8_ke4, b8, "Kc2!", "Heading for the key defensive square d2.", cal=["c3c2"], nags=[1])
    n8, _ = add_san_move(n8_kc2, b8, "Kxd4")
    n8, _ = add_san_move(n8, b8, "Kd2", "Taking the opposition!", cal=["c2d2"])
    n8, _ = add_san_move(n8, b8, "Kc4")
    n8, _ = add_san_move(n8, b8, "Kc2", cal=["d2c2"])
    n8, _ = add_san_move(n8, b8, "Kd4")
    n8, _ = add_san_move(n8, b8, "Kd2", cal=["c2d2"])
    n8, _ = add_san_move(n8, b8, "Ke4")
    n8, _ = add_san_move(n8, b8, "Ke2", cal=["d2e2"])
    n8, _ = add_san_move(n8, b8, "d4")
    n8, _ = add_san_move(n8, b8, "Kd2", cal=["e2d2"])
    n8_d3, _ = add_san_move(n8, b8, "d3")
    n8_kd1, _ = add_san_move(n8_d3, b8, "Kd1!", "Crucial retreat straight back!", cal=["d2d1"], nags=[1])
    n8, _ = add_san_move(n8_kd1, b8, "Ke3")
    n8, _ = add_san_move(n8, b8, "Ke1", cal=["d1e1"])
    n8, _ = add_san_move(n8, b8, "d2+")
    n8, _ = add_san_move(n8, b8, "Kd1", cal=["e1d1"])
    n8, _ = add_san_move(
        n8, b8, "Kd3",
        "Stalemate! The game is drawn (1/2-1/2).\n\n"
        "Takeaway: Even after losing a pawn, maintaining the opposition and retreating straight back to the 1st rank ensures a fortress draw."
    )

    # Sidelines on 1.Kb4
    v_kb2_b = g8.board()
    v_kb2_n, _ = add_san_move(g8, v_kb2_b, "Kb2", "Also draws (=).")
    v_kc2_b = g8.board()
    v_kc2_n, _ = add_san_move(g8, v_kc2_b, "Kc2", "Also draws (=).")
    v_kc3_b = g8.board()
    v_kc3_n, _ = add_san_move(g8, v_kc3_b, "Kc3", "Also draws (=).")

    # Sideline 1...Ke4?? under 1.Kb4
    v_ke4_b = n8_kb4.board()
    v_ke4_n, _ = add_san_move(n8_kb4, v_ke4_b, "Ke4??", "Blunder falling into mutual zugzwang!", nags=[4])
    v_ke4_n, _ = add_san_move(v_ke4_n, v_ke4_b, "Kc5", "White wins (+-).", cal=["b4c5"])

    # Sideline 2.Kc5?? under 1...Ke3
    v_kc5_b = n8_ke3.board()
    v_kc5_n, _ = add_san_move(n8_ke3, v_kc5_b, "Kc5??", "Fatal error!", nags=[4])
    v_kc5_n, _ = add_san_move(v_kc5_n, v_kc5_b, "Ke4", "Black wins (-+).")

    # Sideline 3.Kd2?? under 2...Ke4
    v_kd2_b = n8_ke4.board()
    v_kd2_n, _ = add_san_move(n8_ke4, v_kd2_b, "Kd2??", "Yielding the opposition loses!", nags=[4])
    v_kd2_n, _ = add_san_move(v_kd2_n, v_kd2_b, "Kxd4", "Black wins (-+).")

    # Sideline 9.Ke1?? under 8...d3
    v_ke1_b = n8_d3.board()
    v_ke1_n, _ = add_san_move(n8_d3, v_ke1_b, "Ke1??", "Losing retreat!", nags=[4])
    v_ke1_n, _ = add_san_move(v_ke1_n, v_ke1_b, "Ke3")
    v_ke1_n, _ = add_san_move(v_ke1_n, v_ke1_b, "Kd1")
    v_ke1_n, _ = add_san_move(v_ke1_n, v_ke1_b, "d2", "Black wins (-+).")

    games.append(g8)

    # ----------------------------------------------------
    # Diag 4-9: Example 9 (The Rule of the Square)
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "Simple Pawn Endings - The Rule of the Square",
            "Site": "Practice",
            "Date": "2008.??.??",
            "Round": "4.09",
            "White": "Theory",
            "Black": "The Rule of the Square",
            "Result": "1/2-1/2",
            "FEN": "8/8/8/8/1P6/6k1/8/6K1 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "The rule of the square"
        },
        fen="8/8/8/8/1P6/6k1/8/6K1 b - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "The rule of the square.\n\n"
            "For situations in which both kings are far away from the pawn, the rule of the square is a useful concept.\n"
            "If the king is within the pawn's square, or if the king can enter it on its move, then it can catch the pawn; otherwise it cannot.\n"
            "The square for a pawn on b4 is b4-f4-f8-b8."
        ),
        csl=["Gb4", "Gf4", "Gf8", "Gb8"],
        cal=["g3f4"]
    )
    b9 = g9.board()
    n9 = g9

    n9, _ = add_san_move(n9, b9, "Kf4!", "Black enters the square of the b4-pawn (b4-f4-f8-b8)!", cal=["g3f4"], nags=[1])
    n9, _ = add_san_move(n9, b9, "b5", cal=["b4b5"])
    n9, _ = add_san_move(n9, b9, "Ke5", cal=["f4e5"])
    n9, _ = add_san_move(n9, b9, "b6", cal=["b5b6"])
    n9, _ = add_san_move(n9, b9, "Kd6", cal=["e5d6"])
    n9, _ = add_san_move(n9, b9, "b7", cal=["b6b7"])
    n9, _ = add_san_move(
        n9, b9, "Kc7",
        "Black catches the pawn and draws (1/2-1/2).\n\n"
        "Takeaway: To construct the square of a pawn, count the number of squares from the pawn to its promotion rank. If the defending king can step into that square, it catches the pawn."
    )
    games.append(g9)

    # ----------------------------------------------------
    # Diag 4-10: Example 10 (Bianchetti Obstruction)
    # ----------------------------------------------------
    g10 = create_game(
        headers={
            "Event": "Simple Pawn Endings - Bianchetti Obstruction",
            "Site": "Study",
            "Date": "1925.??.??",
            "Round": "4.10",
            "White": "R. Bianchetti",
            "Black": "Theory Example 10",
            "Result": "1-0",
            "FEN": "8/5p2/4p3/8/3P4/5k2/P7/5K2 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Deflection & obstruction tactics"
        },
        fen="8/5p2/4p3/8/3P4/5k2/P7/5K2 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "R. Bianchetti Study (1925): Deflection and obstruction.\n\n"
            "The black king is inside the square of the a-pawn (a3-f8), but White has a brilliant tactic: sacrificing a pawn to obstruct the defending king's path!"
        ),
        csl=["Gd5", "Ga4"],
        cal=["d4d5"]
    )
    b10 = g10.board()
    n10 = g10

    # Main line: 1.d5!
    n10_d5, _ = add_san_move(n10, b10, "d5!", "The thematic obstruction sacrifice!", cal=["d4d5"], nags=[1])
    n10, _ = add_san_move(n10_d5, b10, "exd5")
    n10_a4, _ = add_san_move(n10, b10, "a4", cal=["a2a4"])
    n10_ke4, _ = add_san_move(n10_a4, b10, "Ke4")
    n10, _ = add_san_move(
        n10_ke4, b10, "a5",
        "White promotes the a-pawn (1-0). The black pawn on d5 blocks the king's path into the square of the a5-pawn!\n\n"
        "Takeaway: Use tactical sacrifices to obstruct the enemy king from entering the square of your passed pawn.",
        cal=["a4a5"]
    )

    # Sideline 1.a4? under 1.d5!
    v_a4_b = g10.board()
    v_a4_n, _ = add_san_move(g10, v_a4_b, "a4?", "Blunder allowing Black to enter the square.", nags=[2])
    v_a4_n, _ = add_san_move(v_a4_n, v_a4_b, "Ke4", "Drawn (=).")

    # Sideline 2...d4 under 2.a4
    v_d4_b = n10_a4.board()
    v_d4_n, _ = add_san_move(n10_a4, v_d4_b, "d4")
    v_d4_n, _ = add_san_move(v_d4_n, v_d4_b, "a5", cal=["a4a5"])
    v_d4_n, _ = add_san_move(v_d4_n, v_d4_b, "d3", cal=["d4d3"])
    v_d4_n, _ = add_san_move(v_d4_n, v_d4_b, "Ke1!", "White wins (+-).", cal=["f1e1"], nags=[1])

    games.append(g10)

    return games


def build_ch04_book_exercises():
    games = []

    # ----------------------------------------------------
    # Ex 4-1: N. Grigoriev 1925
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Simple Pawn Endings - Book Exercise 01",
            "Site": "Study",
            "Date": "1925.??.??",
            "Round": "4.11",
            "White": "White to move",
            "Black": "Exercise 01",
            "Result": "*",
            "FEN": "8/8/8/1p6/8/1Pk5/8/1K6 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Pawn advance to secure the opposition",
            "Difficulty": "★",
            "Points": "1 point"
        },
        fen="8/8/8/1p6/8/1Pk5/8/1K6 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and draw.\n\n"
            "Difficulty: ★ | Pass Mark: 1 point\n"
            "Topic: Pawn advance to secure the opposition.\n\n"
            "White must prevent Black from maintaining an advanced winning pawn. Find the saving move!"
        ),
        csl=["Gb4", "Gb2"],
        cal=["b3b4"]
    )
    b1 = g1.board()
    n1 = g1

    # Main line 1.b4! (1 point)
    n1, _ = add_san_move(n1, b1, "b4!", "1 point! Forcing Black's king to capture and yielding the opposition to White.", cal=["b3b4"], nags=[1])
    n1, _ = add_san_move(n1, b1, "Kxb4")
    n1, _ = add_san_move(n1, b1, "Kb2!", "Taking the opposition! The game is drawn.", cal=["b1b2"], nags=[1])

    # Sideline 1.Ka2?
    v_ka2_b = g1.board()
    v_ka2_n, _ = add_san_move(g1, v_ka2_b, "Ka2?", "Loses the ending.", nags=[2])
    v_ka2_n, _ = add_san_move(v_ka2_n, v_ka2_b, "b4", "Black wins (-+), since the b-pawn has already crossed the centre line and Black's king is in front.", cal=["b5b4"])

    games.append(g1)

    # ----------------------------------------------------
    # Ex 4-2: Exercise 4-2
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Simple Pawn Endings - Book Exercise 02",
            "Site": "Practice",
            "Date": "2008.??.??",
            "Round": "4.12",
            "White": "White to move",
            "Black": "Exercise 02",
            "Result": "*",
            "FEN": "8/8/8/3kp3/8/8/8/3K4 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Fighting for the key squares",
            "Difficulty": "★★",
            "Points": "2 points"
        },
        fen="8/8/8/3kp3/8/8/8/3K4 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and draw.\n\n"
            "Difficulty: ★★ | Pass Mark: 2 points\n"
            "Topic: Fighting for the key squares.\n\n"
            "White must fight for the critical third-rank key squares (d3, e3, f3). Find the correct king move!"
        ),
        csl=["Ge1", "Ge2"],
        cal=["d1e1", "e1e2"]
    )
    b2 = g2.board()
    n2 = g2

    # Main line 1.Ke1! (2 points)
    n2, _ = add_san_move(n2, b2, "Ke1!", "2 points! Preserving the ability to seize the opposition when Black's king advances.", cal=["d1e1"], nags=[1])
    n2, _ = add_san_move(n2, b2, "Ke4")
    n2, _ = add_san_move(n2, b2, "Ke2!", "Opposition! The ending is drawn.", cal=["e1e2"], nags=[1])

    # Sideline 1.Kd2?
    v_kd2_b = g2.board()
    v_kd2_n, _ = add_san_move(g2, v_kd2_b, "Kd2?", "Mistake allowing Black to seize the opposition.", nags=[2])
    v_kd2_n, _ = add_san_move(v_kd2_n, v_kd2_b, "Kd4!", "Black takes the opposition.", cal=["d5d4"], nags=[1])
    v_kd2_n, _ = add_san_move(v_kd2_n, v_kd2_b, "Ke2")
    v_kd2_n, _ = add_san_move(v_kd2_n, v_kd2_b, "Ke4")
    v_kd2_n, _ = add_san_move(v_kd2_n, v_kd2_b, "Kf2")
    v_kd2_n, _ = add_san_move(v_kd2_n, v_kd2_b, "Kd3!")
    v_kd2_n, _ = add_san_move(v_kd2_n, v_kd2_b, "Ke1")
    v_kd2_n, _ = add_san_move(v_kd2_n, v_kd2_b, "Ke3", "Black wins (-+).")

    # Sideline 1...Kd4
    v_kd4_b = n2.board()
    v_kd4_n, _ = add_san_move(n2, v_kd4_b, "Kd4")
    v_kd4_n, _ = add_san_move(v_kd4_n, v_kd4_b, "Kd2!", "Opposition! Drawn (=).", cal=["e1d2"], nags=[1])

    games.append(g2)

    # ----------------------------------------------------
    # Ex 4-3: Exercise 4-3
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Simple Pawn Endings - Book Exercise 03",
            "Site": "Practice",
            "Date": "2008.??.??",
            "Round": "4.13",
            "White": "White to move",
            "Black": "Exercise 03",
            "Result": "*",
            "FEN": "5k2/8/8/8/1P6/8/8/3K4 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Marching king to key squares",
            "Difficulty": "★★",
            "Points": "2 points"
        },
        fen="5k2/8/8/8/1P6/8/8/3K4 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★★ | Pass Mark: 2 points (1 point for finding the key outflanking move, 1 point for seizing the opposition)\n"
            "Topic: Marching king to key squares.\n\n"
            "The key squares for the passed pawn lie on the sixth rank (a6, b6, c6). "
            "How does White get the king in front of the pawn and seize the opposition?"
        ),
        csl=["Ga6", "Gb6", "Gc6"],
        cal=["d1c2", "c2b3"]
    )
    b3 = g3.board()
    n3 = g3

    n3, _ = add_san_move(n3, b3, "Kc2!", "Heading in front of the pawn.", cal=["d1c2"], nags=[1])
    n3, _ = add_san_move(n3, b3, "Ke7")
    n3, _ = add_san_move(n3, b3, "Kb3!", cal=["c2b3"], nags=[1])
    n3, _ = add_san_move(n3, b3, "Kd6")
    n3_ka4, _ = add_san_move(n3, b3, "Ka4!", "1 point! The only winning move, outflanking Black's king.", cal=["b3a4"], nags=[1])
    n3_ka4, _ = add_san_move(n3_ka4, b3, "Kc6")
    n3_ka4, _ = add_san_move(n3_ka4, b3, "Ka5", cal=["a4a5"])
    n3_ka4, _ = add_san_move(n3_ka4, b3, "Kb7")
    n3_ka4, _ = add_san_move(n3_ka4, b3, "Kb5!", "1 point! Taking the opposition and securing the win (1-0).", cal=["a5b5"], nags=[1])

    # Sideline 3.Kc4?
    v_kc4_b = n3.board()
    v_kc4_n, _ = add_san_move(n3, v_kc4_b, "Kc4?", "Mistake allowing Black to seize the opposition.", nags=[2])
    v_kc4_n, _ = add_san_move(v_kc4_n, v_kc4_b, "Kc6", "Drawn (=).")

    games.append(g3)

    # ----------------------------------------------------
    # Ex 4-4: Exercise 4-4
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Simple Pawn Endings - Book Exercise 04",
            "Site": "Practice",
            "Date": "2008.??.??",
            "Round": "4.14",
            "White": "White to move",
            "Black": "Exercise 04",
            "Result": "*",
            "FEN": "8/7p/4K2P/8/5k2/8/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Barring the opposing king from the corner",
            "Difficulty": "★",
            "Points": "1 point"
        },
        fen="8/7p/4K2P/8/5k2/8/8/8 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★ | Pass Mark: 1 point\n"
            "Topic: Barring the opposing king from the corner.\n\n"
            "White wants to capture the h7-pawn and queen the h6-pawn while barring Black's king from reaching the drawing corner."
        ),
        csl=["Gf6", "Gf7"],
        cal=["e6f6"]
    )
    b4 = g4.board()
    n4 = g4

    # Main line 1.Kf6! (1 point)
    n4, _ = add_san_move(n4, b4, "Kf6!", "1 point! Barring Black's king from the critical f7 square.", cal=["e6f6"], nags=[1])
    n4, _ = add_san_move(n4, b4, "Ke4")
    n4, _ = add_san_move(n4, b4, "Kg7")
    n4, _ = add_san_move(n4, b4, "Kf5")
    n4, _ = add_san_move(n4, b4, "Kxh7")
    n4, _ = add_san_move(n4, b4, "Kf6")
    n4, _ = add_san_move(n4, b4, "Kg8", "The pawn queens by force (1-0).", cal=["h7g8"])

    # Sideline 1.Kf7?
    v_kf7_b = g4.board()
    v_kf7_n, _ = add_san_move(g4, v_kf7_b, "Kf7?", "Inaccurate move allowing Black to reach the drawing square f7.", nags=[2])
    v_kf7_n, _ = add_san_move(v_kf7_n, v_kf7_b, "Ke5")
    v_kf7_n, _ = add_san_move(v_kf7_n, v_kf7_b, "Kg7")
    v_kf7_n, _ = add_san_move(v_kf7_n, v_kf7_b, "Ke6")
    v_kf7_n, _ = add_san_move(v_kf7_n, v_kf7_b, "Kxh7")
    v_kf7_n, _ = add_san_move(v_kf7_n, v_kf7_b, "Kf7", "Drawn (=). Black traps White's king.")

    games.append(g4)

    # ----------------------------------------------------
    # Ex 4-5: N. Grigoriev
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Simple Pawn Endings - Book Exercise 05",
            "Site": "Study",
            "Date": "1930.??.??",
            "Round": "4.15",
            "White": "White to move",
            "Black": "Exercise 05",
            "Result": "*",
            "FEN": "8/8/8/1k6/8/K7/6P1/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Distant opposition to decide key squares",
            "Difficulty": "★★",
            "Points": "2 points"
        },
        fen="8/8/8/1k6/8/K7/6P1/8 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★★ | Pass Mark: 2 points (1 point for taking distant opposition, 1 point for seizing the file opposition)\n"
            "Topic: Distant opposition to decide key squares.\n\n"
            "The kings are battling for the opposition across the board. How does White steer the king to victory?"
        ),
        csl=["Gb3", "Gg3"],
        cal=["a3b3"]
    )
    b5 = g5.board()
    n5 = g5

    # Main line 1.Kb3! (1 point)
    n5, _ = add_san_move(n5, b5, "Kb3!", "1 point! Taking the distant opposition across the board.", cal=["a3b3"], nags=[1])
    n5, _ = add_san_move(n5, b5, "Kc5")
    n5, _ = add_san_move(n5, b5, "Kc3")
    n5, _ = add_san_move(n5, b5, "Kd5")
    n5, _ = add_san_move(n5, b5, "Kd3")
    n5, _ = add_san_move(n5, b5, "Ke5")
    n5, _ = add_san_move(n5, b5, "Ke3")
    n5, _ = add_san_move(n5, b5, "Kf5")
    n5, _ = add_san_move(n5, b5, "Kf3")
    n5, _ = add_san_move(n5, b5, "Kg5")
    n5_kg3, _ = add_san_move(n5, b5, "Kg3!", "1 point! Gaining the opposition on the g-file to control the key squares.", cal=["f3g3"], nags=[1])
    n5_kg3, _ = add_san_move(n5_kg3, b5, "Kf5")
    n5_kg3, _ = add_san_move(n5_kg3, b5, "Kh4", "Outflanking! White occupies the key square.", cal=["g3h4"])
    n5_kg3, _ = add_san_move(n5_kg3, b5, "Kf6")
    n5_kg3, _ = add_san_move(n5_kg3, b5, "Kh5")
    n5_kg3, _ = add_san_move(n5_kg3, b5, "Kg7")
    n5_kg3, _ = add_san_move(n5_kg3, b5, "Kg5")
    n5_kg3, _ = add_san_move(n5_kg3, b5, "Kf7")
    n5_kg3, _ = add_san_move(n5_kg3, b5, "Kh6")
    n5_kg3, _ = add_san_move(n5_kg3, b5, "Kg8")
    n5_kg3, _ = add_san_move(n5_kg3, b5, "g4", "White promotes easily (1-0).", cal=["g2g4"])

    # Sideline 1.g4?
    v_g4_b = g5.board()
    v_g4_n, _ = add_san_move(g5, v_g4_b, "g4?", "Premature pawn push yielding the opposition.", nags=[2])
    v_g4_n, _ = add_san_move(v_g4_n, v_g4_b, "Kc4", "Black secures the draw (=).")

    games.append(g5)

    # ----------------------------------------------------
    # Ex 4-6: N. Grigoriev 1925
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Simple Pawn Endings - Book Exercise 06",
            "Site": "Study",
            "Date": "1925.??.??",
            "Round": "4.16",
            "White": "White to move",
            "Black": "Exercise 06",
            "Result": "*",
            "FEN": "k7/8/1p6/8/1P6/5K2/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Crossing the centre line with the pawn",
            "Difficulty": "★★",
            "Points": "2 points"
        },
        fen="k7/8/1p6/8/1P6/5K2/8/8 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★★ | Pass Mark: 2 points (1 point for fixing the pawn past the center line, 1 point for taking the opposition)\n"
            "Topic: Crossing the centre line with the pawn.\n\n"
            "It is vital that White's pawn crosses the centre line. Find the winning method!"
        ),
        csl=["Gb5", "Ge5"],
        cal=["b4b5", "e4e5"]
    )
    b6 = g6.board()
    n6 = g6

    # Main line 1.b5! (1 point)
    n6, _ = add_san_move(n6, b6, "b5!", "1 point! Fixing Black's pawn and crossing the centre line.", cal=["b4b5"], nags=[1])
    n6, _ = add_san_move(n6, b6, "Kb7")
    n6, _ = add_san_move(n6, b6, "Ke4")
    n6, _ = add_san_move(n6, b6, "Kc7")
    n6_ke5, _ = add_san_move(n6, b6, "Ke5!", "1 point! Taking the opposition and dominating the key squares.", cal=["e4e5"], nags=[1])
    n6_ke5, _ = add_san_move(n6_ke5, b6, "Kd7")
    n6_ke5, _ = add_san_move(n6_ke5, b6, "Kd5!", "Maintaining the opposition!", cal=["e5d5"], nags=[1])
    n6_ke5, _ = add_san_move(n6_ke5, b6, "Kc7")
    n6_ke5, _ = add_san_move(n6_ke5, b6, "Ke6", "Outflanking!", cal=["d5e6"])
    n6_ke5, _ = add_san_move(n6_ke5, b6, "Kb7")
    n6_ke5, _ = add_san_move(n6_ke5, b6, "Kd6")
    n6_ke5, _ = add_san_move(n6_ke5, b6, "Kb8")
    n6_ke5, _ = add_san_move(n6_ke5, b6, "Kc6")
    n6_ke5, _ = add_san_move(n6_ke5, b6, "Ka7")
    n6_ke5, _ = add_san_move(n6_ke5, b6, "Kc7")
    n6_ke5, _ = add_san_move(n6_ke5, b6, "Ka8")
    n6_ke5, _ = add_san_move(n6_ke5, b6, "Kxb6")
    n6_ke5, _ = add_san_move(n6_ke5, b6, "Kb8")
    n6_ke5, _ = add_san_move(n6_ke5, b6, "Ka6!", "Winning as in Example 2 (1-0).", cal=["b6a6"], nags=[1])

    # Sideline 1.Ke4?
    v_ke4_b = g6.board()
    v_ke4_n, _ = add_san_move(g6, v_ke4_b, "Ke4?", "Allows Black to freeze the pawn.", nags=[2])
    v_ke4_n, _ = add_san_move(v_ke4_n, v_ke4_b, "b5!", "Black draws as in Exercise 1 (=).")

    # Sideline 3.Kd5?
    v_kd5_b = n6.board()
    v_kd5_n, _ = add_san_move(n6, v_kd5_b, "Kd5?", "Inaccurate.", nags=[2])
    v_kd5_n, _ = add_san_move(v_kd5_n, v_kd5_b, "Kd7")
    v_kd5_n, _ = add_san_move(v_kd5_n, v_kd5_b, "Ke5")
    v_kd5_n, _ = add_san_move(v_kd5_n, v_kd5_b, "Ke7", "Drawn (=).")

    games.append(g6)

    # ----------------------------------------------------
    # Ex 4-7: Exercise 4-7
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Simple Pawn Endings - Book Exercise 07",
            "Site": "Practice",
            "Date": "2008.??.??",
            "Round": "4.17",
            "White": "White to move",
            "Black": "Exercise 07",
            "Result": "*",
            "FEN": "8/7p/8/4kpPP/8/8/8/5K2 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Pawn breakthrough combination",
            "Difficulty": "★★",
            "Points": "2 points"
        },
        fen="8/7p/8/4kpPP/8/8/8/5K2 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★★ | Pass Mark: 2 points\n"
            "Topic: Pawn breakthrough combination.\n\n"
            "Find the forced pawn breakthrough!"
        ),
        csl=["Gh6", "Gg6", "Gh7"],
        cal=["h5h6", "g5g6"]
    )
    b7 = g7.board()
    n7 = g7

    # Main line 1.h6! (2 points)
    n7, _ = add_san_move(n7, b7, "h6!", "2 points! The breakthrough sacrifice creates an unstoppable passed pawn.", cal=["h5h6"], nags=[1])
    n7, _ = add_san_move(n7, b7, "Ke6")
    n7, _ = add_san_move(n7, b7, "g6!", "Opening the way for the h-pawn!", cal=["g5g6"], nags=[1])
    n7, _ = add_san_move(n7, b7, "hxg6")
    n7, _ = add_san_move(n7, b7, "h7", "White queens the pawn (1-0).", cal=["h6h7"])

    # Sideline 1.Kf2?
    v_kf2_b = g7.board()
    v_kf2_n, _ = add_san_move(g7, v_kf2_b, "Kf2?", "Passive king move achieves nothing.", nags=[2])
    v_kf2_n, _ = add_san_move(v_kf2_n, v_kf2_b, "f4", "Drawn (=).")

    # Sideline 1.g6?
    v_g6_b = g7.board()
    v_g6_n, _ = add_san_move(g7, v_g6_b, "g6?", "Wrong order loses.", nags=[2])
    v_g6_n, _ = add_san_move(v_g6_n, v_g6_b, "hxg6")
    v_g6_n, _ = add_san_move(v_g6_n, v_g6_b, "h6??")
    v_g6_n, _ = add_san_move(v_g6_n, v_g6_b, "Kf6", "Black wins (-+), stepping inside the square.")

    games.append(g7)

    # ----------------------------------------------------
    # Ex 4-8: N. Grigoriev 1923
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "Simple Pawn Endings - Book Exercise 08",
            "Site": "Study",
            "Date": "1923.??.??",
            "Round": "4.18",
            "White": "White to move",
            "Black": "Exercise 08",
            "Result": "*",
            "FEN": "8/8/3p4/k7/P1P5/p7/2K5/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Defensive blockade & pawn sacrifice",
            "Difficulty": "★★★",
            "Points": "3 points"
        },
        fen="8/8/3p4/k7/P1P5/p7/2K5/8 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and draw.\n\n"
            "Difficulty: ★★★ | Pass Mark: 3 points (1 point for blockading the pawn, 1 point for waiting with the king, 1 point for the saving pawn sacrifice)\n"
            "Topic: Defensive blockade & pawn sacrifice.\n\n"
            "White is facing Black's dangerous passed a-pawns. Calculate the precise defensive sequence!"
        ),
        csl=["Gb3", "Gb2", "Gc5"],
        cal=["c2b3", "b3b2"]
    )
    b8 = g8.board()
    n8 = g8

    # Main line 1.Kb3! (1 point)
    n8, _ = add_san_move(n8, b8, "Kb3!", "1 point! Stepping in front of the advanced pawn.", cal=["c2b3"], nags=[1])
    n8_a2, _ = add_san_move(n8, b8, "a2")
    n8, _ = add_san_move(n8_a2, b8, "Kb2!", "1 point! Maintaining the blockade without premature capture.", cal=["b3b2"], nags=[1])
    n8, _ = add_san_move(n8, b8, "Kb4")
    n8, _ = add_san_move(n8, b8, "Ka1!", "Stepping into the corner fortress!", cal=["b2a1"], nags=[1])
    n8, _ = add_san_move(n8, b8, "Kxa4")
    n8, _ = add_san_move(n8, b8, "c5!", "1 point! The pawn sacrifice secures the drawing opposition!", cal=["c4c5"], nags=[1])
    n8, _ = add_san_move(n8, b8, "dxc5")
    n8, _ = add_san_move(n8, b8, "Kxa2", "Taking the opposition!", cal=["a1a2"])
    n8, _ = add_san_move(n8, b8, "Kb4")
    n8, _ = add_san_move(n8, b8, "Kb2", cal=["a2b2"])
    n8, _ = add_san_move(n8, b8, "c4")
    n8, _ = add_san_move(n8, b8, "Kc2", "Draw by opposition fortress (1/2-1/2).", cal=["b2c2"])

    # Sideline 1.c5?
    v_c5_b = g8.board()
    v_c5_n, _ = add_san_move(g8, v_c5_b, "c5?", "Premature push loses.", nags=[2])
    v_c5_n, _ = add_san_move(v_c5_n, v_c5_b, "dxc5")
    v_c5_n, _ = add_san_move(v_c5_n, v_c5_b, "Kb3")
    v_c5_n, _ = add_san_move(v_c5_n, v_c5_b, "a2")
    v_c5_n, _ = add_san_move(v_c5_n, v_c5_b, "Kb2")
    v_c5_n, _ = add_san_move(v_c5_n, v_c5_b, "Kb4!")
    v_c5_n, _ = add_san_move(v_c5_n, v_c5_b, "Ka1")
    v_c5_n, _ = add_san_move(v_c5_n, v_c5_b, "Kb3")
    v_c5_n, _ = add_san_move(v_c5_n, v_c5_b, "a5")
    v_c5_n, _ = add_san_move(v_c5_n, v_c5_b, "c4")
    v_c5_n, _ = add_san_move(v_c5_n, v_c5_b, "a6")
    v_c5_n, _ = add_san_move(v_c5_n, v_c5_b, "c3")
    v_c5_n, _ = add_san_move(v_c5_n, v_c5_b, "a7")
    v_c5_n, _ = add_san_move(v_c5_n, v_c5_b, "c2")
    v_c5_n, _ = add_san_move(v_c5_n, v_c5_b, "a8=Q")
    v_c5_n, _ = add_san_move(v_c5_n, v_c5_b, "c1=Q#", "Checkmate!")

    # Sideline 2.Kxa2?
    v_kxa2_b = n8_a2.board()
    v_kxa2_n, _ = add_san_move(n8_a2, v_kxa2_b, "Kxa2?", "Capturing immediately gives up the win.", nags=[2])
    v_kxa2_n, _ = add_san_move(v_kxa2_n, v_kxa2_b, "Kxa4")
    v_kxa2_n, _ = add_san_move(v_kxa2_n, v_kxa2_b, "Kb2")
    v_kxa2_n, _ = add_san_move(v_kxa2_n, v_kxa2_b, "Kb4", "Black has a winning reserve tempo (-+).")

    games.append(g8)

    # ----------------------------------------------------
    # Ex 4-9: Exercise 4-9
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "Simple Pawn Endings - Book Exercise 09",
            "Site": "Practice",
            "Date": "2008.??.??",
            "Round": "4.19",
            "White": "White to move",
            "Black": "Exercise 09",
            "Result": "*",
            "FEN": "8/8/3p4/2k5/4P3/8/8/1K6 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Pawn sacrifice to seize the opposition",
            "Difficulty": "★★★",
            "Points": "3 points"
        },
        fen="8/8/3p4/2k5/4P3/8/8/1K6 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and draw.\n\n"
            "Difficulty: ★★★ | Pass Mark: 3 points (2 points for the immediate pawn sacrifice, 1 point for the precise king retreat)\n"
            "Topic: Pawn sacrifice to seize the opposition.\n\n"
            "White must sacrifice the pawn at once to seize the distant opposition!"
        ),
        csl=["Ge5", "Gc1", "Gd1"],
        cal=["e4e5", "b1c1"]
    )
    b9 = g9.board()
    n9 = g9

    # Main line 1.e5! (2 points)
    n9_e5, _ = add_san_move(n9, b9, "e5!", "2 points! Sacrificing the pawn to strip Black of the reserve tempo.", cal=["e4e5"], nags=[1])
    n9_dxe5, _ = add_san_move(n9_e5, b9, "dxe5")
    n9_kc1, _ = add_san_move(n9_dxe5, b9, "Kc1!", "Taking distant opposition! Stepping to c2 prematurely allows Black's king to invade.", cal=["b1c1"], nags=[1])
    n9_kd5, _ = add_san_move(n9_kc1, b9, "Kd5")
    n9_kd1, _ = add_san_move(n9_kd5, b9, "Kd1!", "1 point! Maintaining the distant opposition!", cal=["c1d1"], nags=[1])
    n9, _ = add_san_move(n9_kd1, b9, "Ke4")
    n9, _ = add_san_move(n9, b9, "Ke2", "Direct opposition! Drawn (1/2-1/2).", cal=["d1e2"])

    # Sideline 1.Kc2?
    v_kc2_b = g9.board()
    v_kc2_n, _ = add_san_move(g9, v_kc2_b, "Kc2?", "Loses to Black's central invasion.", nags=[2])
    v_kc2_n, _ = add_san_move(v_kc2_n, v_kc2_b, "Kd4")
    v_kc2_n, _ = add_san_move(v_kc2_n, v_kc2_b, "e5")
    v_kc2_n, _ = add_san_move(v_kc2_n, v_kc2_b, "Kxe5", "Black wins (-+).")

    # Sideline 2.Kc2?
    v_kc2_2_b = n9_dxe5.board()
    v_kc2_2_n, _ = add_san_move(n9_dxe5, v_kc2_2_b, "Kc2?", "Blunder losing the opposition.", nags=[2])
    v_kc2_2_n, _ = add_san_move(v_kc2_2_n, v_kc2_2_b, "Kc4", "Black wins (-+).")

    # Sideline 2...Kd4
    v_kd4_b = n9_kc1.board()
    v_kd4_n, _ = add_san_move(n9_kc1, v_kd4_b, "Kd4")
    v_kd4_n, _ = add_san_move(v_kd4_n, v_kd4_b, "Kd2", "White takes the opposition and draws (=).", cal=["c1d2"])

    games.append(g9)

    # ----------------------------------------------------
    # Ex 4-10: L. Prokes
    # ----------------------------------------------------
    g10 = create_game(
        headers={
            "Event": "Simple Pawn Endings - Book Exercise 10",
            "Site": "Study",
            "Date": "1940.??.??",
            "Round": "4.20",
            "White": "White to move",
            "Black": "Exercise 10",
            "Result": "*",
            "FEN": "8/7k/5Pp1/8/5K2/8/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "King march to support passed pawn",
            "Difficulty": "★★",
            "Points": "2 points"
        },
        fen="8/7k/5Pp1/8/5K2/8/8/8 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★★ | Pass Mark: 2 points (1 point for the active king advance, 1 point for the decisive zugzwang move)\n"
            "Topic: King march to support passed pawn.\n\n"
            "White must prevent Black from blockading the f-pawn. Find the energetic king march!"
        ),
        csl=["Gg5", "Gh6", "Gf7"],
        cal=["f4g5", "g5h6"]
    )
    b10 = g10.board()
    n10 = g10

    # Main line 1.Kg5! (1 point)
    n10_kg5, _ = add_san_move(n10, b10, "Kg5!", "1 point! Advancing aggressively to escort the f-pawn.", cal=["f4g5"], nags=[1])
    n10_kh8, _ = add_san_move(n10_kg5, b10, "Kh8")
    n10_kh6, _ = add_san_move(n10_kh8, b10, "Kh6!", "1 point! Total zugzwang! Black must push g5 or step back into mate.", cal=["g5h6"], nags=[1])
    n10_g5, _ = add_san_move(n10_kh6, b10, "g5")
    n10, _ = add_san_move(n10_g5, b10, "f7", "Decisive breakthrough! White mates next move (1-0).", cal=["f6f7"], nags=[1])

    # Sideline 1...Kg8
    v_kg8_b = n10_kg5.board()
    v_kg8_n, _ = add_san_move(n10_kg5, v_kg8_b, "Kg8")
    v_kg8_n, _ = add_san_move(v_kg8_n, v_kg8_b, "Kxg6", "White wins easily (+-).")

    # Sideline 2...Kg8
    v_kg8_2_b = n10_kh6.board()
    v_kg8_2_n, _ = add_san_move(n10_kh6, v_kg8_2_b, "Kg8")
    v_kg8_2_n, _ = add_san_move(v_kg8_2_n, v_kg8_2_b, "Kxg6")
    v_kg8_2_n, _ = add_san_move(v_kg8_2_n, v_kg8_2_b, "Kf8")
    v_kg8_2_n, _ = add_san_move(v_kg8_2_n, v_kg8_2_b, "f7", "White promotes (+-).")

    # Sideline 3.Kxg5 under 2...g5
    v_kxg5_b = n10_g5.board()
    v_kxg5_n, _ = add_san_move(n10_g5, v_kxg5_b, "Kxg5", "Also winning easily (+-).")
    v_kxg5_n, _ = add_san_move(v_kxg5_n, v_kxg5_b, "Kh7")
    v_kxg5_n, _ = add_san_move(v_kxg5_n, v_kxg5_b, "Kf5")
    v_kxg5_n, _ = add_san_move(v_kxg5_n, v_kxg5_b, "Kg8")
    v_kxg5_n, _ = add_san_move(v_kxg5_n, v_kxg5_b, "Ke6")
    v_kxg5_n, _ = add_san_move(v_kxg5_n, v_kxg5_b, "Kf8")
    v_kxg5_n, _ = add_san_move(v_kxg5_n, v_kxg5_b, "f7", "White promotes (+-).")

    games.append(g10)

    # ----------------------------------------------------
    # Ex 4-11: Exercise 4-11
    # ----------------------------------------------------
    g11 = create_game(
        headers={
            "Event": "Simple Pawn Endings - Book Exercise 11",
            "Site": "Practice",
            "Date": "2008.??.??",
            "Round": "4.21",
            "White": "White to move",
            "Black": "Exercise 11",
            "Result": "*",
            "FEN": "1k6/1p1K4/1P6/2P5/8/8/8/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Decisive zugzwang & pawn breakthrough",
            "Difficulty": "★",
            "Points": "1 point"
        },
        fen="1k6/1p1K4/1P6/2P5/8/8/8/8 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and win.\n\n"
            "Difficulty: ★ | Pass Mark: 1 point\n"
            "Topic: Decisive zugzwang & pawn breakthrough.\n\n"
            "How does White put Black into decisive zugzwang?"
        ),
        csl=["Gd8", "Gc6"],
        cal=["d7d8", "c5c6"]
    )
    b11 = g11.board()
    n11 = g11

    # Main line 1.Kd8 Ka8 2.c6! (1 point)
    n11, _ = add_san_move(n11, b11, "Kd8", "Driving the black king into the corner.", cal=["d7d8"])
    n11, _ = add_san_move(n11, b11, "Ka8")
    n11_c6, _ = add_san_move(n11, b11, "c6!", "1 point! Decisive breakthrough!", cal=["c5c6"], nags=[1])
    n11, _ = add_san_move(n11_c6, b11, "bxc6")
    n11, _ = add_san_move(n11, b11, "Kc7", "Total domination. White queens the b-pawn (1-0).", cal=["d8c7"])

    # Sideline 2...Kb8
    v_kb8_b = n11_c6.board()
    v_kb8_n, _ = add_san_move(n11_c6, v_kb8_b, "Kb8")
    v_kb8_n, _ = add_san_move(v_kb8_n, v_kb8_b, "c7+", "Winning immediately (1-0).")

    # Slower win sideline 1.Kd6 (Also earns 1 point)
    v_kd6_b = g11.board()
    v_kd6_n, _ = add_san_move(g11, v_kd6_b, "Kd6", "Slower win that also earns 1 point.", nags=[1])
    v_kd6_n, _ = add_san_move(v_kd6_n, v_kd6_b, "Kc8")
    v_kd6_n, _ = add_san_move(v_kd6_n, v_kd6_b, "Ke7")
    v_kd6_n, _ = add_san_move(v_kd6_n, v_kd6_b, "Kb8")
    v_kd6_n, _ = add_san_move(v_kd6_n, v_kd6_b, "Kd7")
    v_kd6_n, _ = add_san_move(v_kd6_n, v_kd6_b, "Ka8")
    v_kd6_n, _ = add_san_move(v_kd6_n, v_kd6_b, "c6", "Decisive breakthrough and White wins (1-0).")

    # Blunder sideline 1.c6?
    v_c6_b = g11.board()
    v_c6_n, _ = add_san_move(g11, v_c6_b, "c6?", "Premature push giving up the win.", nags=[2])
    v_c6_n, _ = add_san_move(v_c6_n, v_c6_b, "bxc6")
    v_c6_n, _ = add_san_move(v_c6_n, v_c6_b, "Kxc6")
    v_c6_n, _ = add_san_move(v_c6_n, v_c6_b, "Kc8", "Drawn (=).")

    games.append(g11)

    # ----------------------------------------------------
    # Ex 4-12: Exercise 4-12
    # ----------------------------------------------------
    g12 = create_game(
        headers={
            "Event": "Simple Pawn Endings - Book Exercise 12",
            "Site": "Practice",
            "Date": "2008.??.??",
            "Round": "4.22",
            "White": "White to move",
            "Black": "Exercise 12",
            "Result": "*",
            "FEN": "8/8/8/7p/2K5/8/6kP/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "Topic": "Deflecting the king to draw with rook pawn",
            "Difficulty": "★",
            "Points": "1 point"
        },
        fen="8/8/8/7p/2K5/8/6kP/8 w - - 0 1",
        comment=(
            "Position given as a starting diagram.\n\n"
            "White to move and draw.\n\n"
            "Difficulty: ★ | Pass Mark: 1 point\n"
            "Topic: Deflecting the king to draw with rook pawn.\n\n"
            "White must stop Black from easily promoting the h-pawn. Find the deflection move!"
        ),
        csl=["Gh4", "Gf1"],
        cal=["h2h4", "c4d3"]
    )
    b12 = g12.board()
    n12 = g12

    # Main line 1.h4! (1 point)
    n12, _ = add_san_move(n12, b12, "h4!", "1 point! Deflecting Black's king away from g2!", cal=["h2h4"], nags=[1])
    n12, _ = add_san_move(n12, b12, "Kg3")
    n12, _ = add_san_move(n12, b12, "Kd3", cal=["c4d3"])
    n12, _ = add_san_move(n12, b12, "Kxh4")
    n12, _ = add_san_move(n12, b12, "Ke2", cal=["d3e2"])
    n12, _ = add_san_move(n12, b12, "Kg3")
    n12, _ = add_san_move(n12, b12, "Kf1", "Reaching the drawing fortress of Example 4! Drawn (1/2-1/2).", cal=["e2f1"])

    # Sideline 1.Kd3?
    v_kd3_b = g12.board()
    v_kd3_n, _ = add_san_move(g12, v_kd3_b, "Kd3?", "Too slow.", nags=[2])
    v_kd3_n, _ = add_san_move(v_kd3_n, v_kd3_b, "Kxh2")
    v_kd3_n, _ = add_san_move(v_kd3_n, v_kd3_b, "Ke2")
    v_kd3_n, _ = add_san_move(v_kd3_n, v_kd3_b, "Kg2", "Black promotes (-+).")

    games.append(g12)

    return games


def get_all_ch04_games():
    theory = build_ch04_theory()
    book = build_ch04_book_exercises()
    lichess = process_lichess_exercises(
        "chapters/yusupov_fundamentals_1/Chapter04_Simple_pawn_endings/lichess_exercises.json",
        4,
        "Simple Pawn Endings"
    )
    return theory, book, lichess


if __name__ == "__main__":
    theory, book_ex, lic_ex = get_all_ch04_games()
    all_games = theory + book_ex + lic_ex
    print(f"Chapter 4: {len(theory)} Theory + {len(book_ex)} Book + {len(lic_ex)} Lichess = {len(all_games)} Total")
    assert len(theory) == 10, f"Expected 10 theory, got {len(theory)}"
    assert len(book_ex) == 12, f"Expected 12 book, got {len(book_ex)}"
    assert len(lic_ex) == 24, f"Expected 24 lichess, got {len(lic_ex)}"
    assert len(all_games) == 46, f"Expected 46 total, got {len(all_games)}"

    # 1. Write Chapter Master in chapters/
    ch_path = "chapters/yusupov_fundamentals_1/Chapter04_Simple_pawn_endings/Chapter04_Simple_pawn_endings.pgn"
    with open(ch_path, "w", encoding="utf-8") as f:
        for g in all_games:
            f.write(str(g) + "\n\n")
    print(f"Wrote {len(all_games)} games to {ch_path}")

    # 2. Write Chapter Master in PGN Database/
    db_path = "PGN Database/yusupov_fundamentals_1/Chapter04_Simple_pawn_endings.pgn"
    with open(db_path, "w", encoding="utf-8") as f:
        for g in all_games:
            f.write(str(g) + "\n\n")
    print(f"Wrote {len(all_games)} games to {db_path}")

    # 3. Write modular sub-PGNs
    t_path = "PGN Database/yusupov_fundamentals_1/modules/Chapter04_Theory.pgn"
    with open(t_path, "w", encoding="utf-8") as f:
        for g in theory:
            f.write(str(g) + "\n\n")
    print(f"Wrote {len(theory)} games to {t_path}")

    b_path = "PGN Database/yusupov_fundamentals_1/modules/Chapter04_Book_Exercises.pgn"
    with open(b_path, "w", encoding="utf-8") as f:
        for g in book_ex:
            f.write(str(g) + "\n\n")
    print(f"Wrote {len(book_ex)} games to {b_path}")

    l_path = "PGN Database/yusupov_fundamentals_1/modules/Chapter04_Lichess_Exercises.pgn"
    with open(l_path, "w", encoding="utf-8") as f:
        for g in lic_ex:
            f.write(str(g) + "\n\n")
    print(f"Wrote {len(lic_ex)} games to {l_path}")

    print("ALL CHAPTER 4 PGN FILES SYNCHRONIZED SUCCESSFULLY!")
