"""
Chapter 01: The Windmill - Complete PGN Generator
Book: Boost Your Chess 1: The Fundamentals (Artur Yusupov)
Theory (1-1 to 1-5), Book Exercises (ex1-1 to ex1-12), and Lichess Exercises (24)
Strictly adheres to Interactive Move Integrity (zero moves in comments).
"""

import os
import sys
import chess
import chess.pgn

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pgn_utils import create_game, add_san_move, process_lichess_exercises, save_pgn_file, add_branched_variation


def build_boost_ch01_theory():
    games = []

    # ----------------------------------------------------
    # Diag 1-1: C. Torre - Em. Lasker, Moscow 1925
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "The windmill - Discovered Check Battery",
            "Site": "Moscow",
            "Date": "1925.??.??",
            "Round": "1.01",
            "White": "C. Torre",
            "Black": "Em. Lasker",
            "Result": "1-0",
            "FEN": "r3rnk1/pb3pp1/3pp2p/1q4BQ/1P1P4/4N1R1/P4PPP/4R1K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "The windmill"
        },
        fen="r3rnk1/pb3pp1/3pp2p/1q4BQ/1P1P4/4N1R1/P4PPP/4R1K1 w - - 0 1",
        comment=(
            "CHAPTER 01: THE WINDMILL\n\n"
            "THEORY CONCEPT: DISCOVERED CHECK BATTERY\n\n"
            "The windmill is one of the most celebrated and aesthetic combinations in chess. "
            "Kotov defined a windmill as 'a forcing series of attacks with discovered check.'\n\n"
            "The white bishop is pinned and attacked. However, White unpins with a queen sacrifice "
            "that sets the devastating windmill in motion."
        ),
        csl=["Gg5", "Gg3"],
        cal=["Gg3g7", "Gg5f6"]
    )
    b = g1.board()
    n = g1
    n, _ = add_san_move(n, b, "Bf6!!", "White sacrifices the queen to set up an unstoppable windmill battery.", csl=["Gf6", "Gh5"], cal=["Gf6h8", "Gg5f6"], nags=[3])
    n, _ = add_san_move(n, b, "Qxh5")
    n, _ = add_san_move(n, b, "Rxg7+", "The white bishop and rook display extraordinary coordination.", csl=["Gf6", "Gg7"], cal=["Gg7g8", "Gf6g7"], nags=[1])
    n, _ = add_san_move(n, b, "Kh8")
    
    # Sideline 3.Rg5+?
    s3_b = b.copy()
    s3_n, _ = add_san_move(n, s3_b, "Rg5+?", "Premature discovered check.", nags=[2])
    s3_n, _ = add_san_move(s3_n, s3_b, "Kh7")
    s3_n, _ = add_san_move(s3_n, s3_b, "Rxh5?", "Losing the piece; White could still retreat to g7 to continue the windmill.", nags=[2])
    s3_n, _ = add_san_move(s3_n, s3_b, "Kg6", "Double attack on the rook and bishop.", nags=[1])
    s3_n, _ = add_san_move(s3_n, s3_b, "Rb5")
    s3_n, _ = add_san_move(s3_n, s3_b, "Bc6", "Black wins a piece and takes the advantage.", nags=[15])

    # Mainline continuation
    n, _ = add_san_move(n, b, "Rxf7+", "White sets the windmill in motion. Discovered checks eliminate Black's forces.", cal=["Gf7f8", "Gf6g7"], nags=[1])
    n, _ = add_san_move(n, b, "Kg8")
    n, _ = add_san_move(n, b, "Rg7+", "Resetting the discovered check mechanism.", cal=["Gg7g8", "Gf6g7"], nags=[1])
    n, _ = add_san_move(n, b, "Kh8")
    n, _ = add_san_move(n, b, "Rxb7+", "Capturing another key defender. The bishop on f6 remains safely guarded.", cal=["Gb7b8", "Gf6g7"], nags=[1])
    n, _ = add_san_move(n, b, "Kg8")
    n, _ = add_san_move(n, b, "Rg7+", "Driving the black king back into the line of fire.", cal=["Gg7g8", "Gf6g7"], nags=[1])
    n, _ = add_san_move(n, b, "Kh8")
    n, _ = add_san_move(n, b, "Rg5+", "The final discovered check recovers the queen with interest.", cal=["Gg5h5", "Gf6g7"], nags=[1])
    n, _ = add_san_move(n, b, "Kh7")
    n, _ = add_san_move(n, b, "Rxh5", "Winning back the queen.", cal=["Gh5h7"])
    n, _ = add_san_move(n, b, "Kg6", "Double attack winning the bishop back, but White remains three pawns ahead.")
    n, _ = add_san_move(n, b, "Rh3", "Safeguarding the rook.")
    n, _ = add_san_move(n, b, "Kxf6")
    n, _ = add_san_move(n, b, "Rxh6+", "White collects a third extra pawn with a decisive endgame advantage.", nags=[18])
    games.append(g1)

    # ----------------------------------------------------
    # Diag 1-2: V. Smyslov - M. Euwe, Zurich Candidates 1953
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "The windmill - Rook and Bishop Battery",
            "Site": "Zurich Candidates",
            "Date": "1953.??.??",
            "Round": "1.02",
            "White": "V. Smyslov",
            "Black": "M. Euwe",
            "Result": "1-0",
            "FEN": "k1n1r3/p2R2bb/2p2qpp/4pp2/2P5/2B1Q1P1/PP3PBP/6K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Coordination of the pieces"
        },
        fen="k1n1r3/p2R2bb/2p2qpp/4pp2/2P5/2B1Q1P1/PP3PBP/6K1 w - - 0 1",
        comment=(
            "COORDINATION OF THE PIECES: ROOK-BISHOP BATTERY\n\n"
            "The attacking side exploits the immense power of a rook-bishop battery. "
            "These pieces complement each other perfectly: the bishop pins or cuts across diagonals, "
            "while the rook operates along ranks and files to deliver discovered checks.\n\n"
            "In this position, a deflecting sacrifice sets up a lethal windmill leading directly to mate."
        ),
        csl=["Gc3", "Gd7"],
        cal=["Gd7b7", "Gc3a8"]
    )
    b = g2.board()
    n = g2

    # Sideline 1.Qc5
    s1_b = b.copy()
    s1_n, _ = add_san_move(n, s1_b, "Qc5", "Alternative strong positional continuation.", nags=[14])

    # Mainline
    n, _ = add_san_move(n, b, "Bxe5!", "A brilliant deflecting sacrifice ripping apart the long diagonal.", csl=["Ge5"], cal=["Gc3e5"], nags=[1])
    n, _ = add_san_move(n, b, "Rxe5")
    n, _ = add_san_move(n, b, "Qxe5!", "Decisive queen sacrifice to force the battery into action.", csl=["Ge5"], cal=["Ge3e5"], nags=[1])
    n, _ = add_san_move(n, b, "Qxe5")
    n, _ = add_san_move(n, b, "Bxc6+", "The windmill opens with discovered check!", csl=["Gc6", "Gd7"], cal=["Gg2c6", "Gd7b7"], nags=[1])
    n, _ = add_san_move(n, b, "Kb8")
    n, _ = add_san_move(n, b, "Rb7+", "Driving the king into the corner.", cal=["Gd7b7"], nags=[1])
    n, _ = add_san_move(n, b, "Ka8")
    n, _ = add_san_move(n, b, "Rb5#", "Checkmate! The discovered check delivers an inescapable final blow.", csl=["Ka8"], cal=["Gc6a8", "Rb7b5"])
    games.append(g2)

    # ----------------------------------------------------
    # Diag 1-3: N.N. - W. Steinitz, London 1869
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "The windmill - Spectacular Queen Sacrifice",
            "Site": "London",
            "Date": "1869.??.??",
            "Round": "1.03",
            "White": "N.N.",
            "Black": "W. Steinitz",
            "Result": "0-1",
            "FEN": "5r1k/p1p1q1pp/8/2bQ4/4n3/2P1PN2/PP3rPP/RN2R1K1 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Mating attack"
        },
        fen="5r1k/p1p1q1pp/8/2bQ4/4n3/2P1PN2/PP3rPP/RN2R1K1 b - - 0 1",
        comment=(
            "MATING ATTACK WITH BATTERY FORCES\n\n"
            "This classic game demonstrates how an active rook and bishop can combine to paralyze the enemy king. "
            "Steinitz uncorks a breathtaking queen sacrifice that leaves White defenseless."
        ),
        csl=["Ge7", "Gc5", "Gf2"],
        cal=["Ge7h4", "Gc5e3"]
    )
    b = g3.board()
    n = g3
    n, _ = add_san_move(n, b, "Qh4!!", "Spectacular queen sacrifice, unleashing decisive mating and deflection threats along the open files.", csl=["Gh4"], cal=["Ge7h4"], nags=[3])
    
    # Sideline 2.Nbd2
    s2_b = b.copy()
    s2_n, _ = add_san_move(n, s2_b, "Nbd2", "Defending f3 with another minor piece.")
    s2_n, _ = add_san_move(s2_n, s2_b, "Qg4", "Renewing the attack on g2.")
    s2_n, _ = add_san_move(s2_n, s2_b, "Nh4")
    s2_n, _ = add_san_move(s2_n, s2_b, "Rxd2", "Winning decisive material.", nags=[19])

    # Mainline
    n, _ = add_san_move(n, b, "Nxh4")
    n, _ = add_san_move(n, b, "Bxe3!", "The bishop joins the battery! The primary threat is checkmate on f1.", csl=["Ge3", "Gf2"], cal=["Gc5e3"], nags=[1])

    # Sideline 3.h3
    s3a_b = b.copy()
    s3a_n, _ = add_san_move(n, s3a_b, "h3", "Attempting to create luft.")
    s3a_n, _ = add_san_move(s3a_n, s3a_b, "Rf1+", "Discovered check!", cal=["Gf2f1"], nags=[1])
    s3a_n, _ = add_san_move(s3a_n, s3a_b, "Kh2")
    s3a_n, _ = add_san_move(s3a_n, s3a_b, "Bg1+", "Driving the king into the corner.", cal=["Ge3g1"], nags=[1])
    s3a_n, _ = add_san_move(s3a_n, s3a_b, "Kh1")
    s3a_n, _ = add_san_move(s3a_n, s3a_b, "Ng3#", "Checkmate with the knight!", csl=["Kh1"], cal=["Ge4g3"])

    # Sideline 3.g3
    s3b_b = b.copy()
    s3b_n, _ = add_san_move(n, s3b_b, "g3", "Blocking the diagonal.")
    s3b_n, _ = add_san_move(s3b_n, s3b_b, "Re2+", "Discovered check!", cal=["Gf2e2"], nags=[1])
    s3b_n, _ = add_san_move(s3b_n, s3b_b, "Kh1")
    s3b_n, _ = add_san_move(s3b_n, s3b_b, "Rxe1+", "Removing the defender.", cal=["Ge2e1"], nags=[1])
    s3b_n, _ = add_san_move(s3b_n, s3b_b, "Kg2")
    s3b_n, _ = add_san_move(s3b_n, s3b_b, "Rg1+", "Driving the king upward.", cal=["Ge1g1"], nags=[1])
    s3b_n, _ = add_san_move(s3b_n, s3b_b, "Kh3")
    s3b_n, _ = add_san_move(s3b_n, s3b_b, "Nf2#", "Checkmate with the coordinated knight and bishop!", csl=["Kh3"], cal=["Ge4f2"])

    # Sideline 3.Nf3
    s3c_b = b.copy()
    s3c_n, _ = add_san_move(n, s3c_b, "Nf3", "Retreating the knight to block.")
    s3c_n, _ = add_san_move(s3c_n, s3c_b, "R2xf3+", "Black wins decisive material.", nags=[19])

    # Mainline 3.Ng6+
    n, _ = add_san_move(n, b, "Ng6+", "Desperation check.")
    n, _ = add_san_move(n, b, "hxg6")
    n, _ = add_san_move(n, b, "g3")
    n, _ = add_san_move(n, b, "Re2+", "Discovered check from the bishop!", cal=["Gf2e2", "Ge3g1"], nags=[1])
    n, _ = add_san_move(n, b, "Kh1")
    n, _ = add_san_move(n, b, "Rxe1+", "Capturing the rook with check.", cal=["Ge2e1"], nags=[1])
    n, _ = add_san_move(n, b, "Kg2")
    n, _ = add_san_move(n, b, "Rg1+", "Discovered check drives the king further.", cal=["Ge1g1"], nags=[1])
    n, _ = add_san_move(n, b, "Kh3")
    n, _ = add_san_move(n, b, "Nf2+", "The knight delivers another deadly check.", cal=["Ge4f2"], nags=[1])
    n, _ = add_san_move(n, b, "Kh4")
    n, _ = add_san_move(n, b, "Rf4+!", "Spectacular rook sacrifice to force the finish.", csl=["Gf4"], cal=["Gf8f4"], nags=[1])
    
    # Sub-variation 9.Kg5
    s9_b = b.copy()
    s9_n, _ = add_san_move(n, s9_b, "Kg5", "Alternative king step.")
    s9_n, _ = add_san_move(s9_n, s9_b, "Rg4#", "Checkmate!", csl=["Kg5"], cal=["Gg1g4"])

    # Mainline 9.gxf4
    n, _ = add_san_move(n, b, "gxf4")
    n, _ = add_san_move(n, b, "Rg4#", "Checkmate! A masterpiece of rook-bishop coordination.", csl=["Kh4"], cal=["Gg1g4"])
    games.append(g3)

    # ----------------------------------------------------
    # Diag 1-4 & 1-5: O. Duras - R. Spielmann, Bad Pistyan 1912
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "The windmill - Forcing Attack and Unpinning",
            "Site": "Bad Pistyan",
            "Date": "1912.??.??",
            "Round": "1.04",
            "White": "O. Duras",
            "Black": "R. Spielmann",
            "Result": "1-0",
            "FEN": "4b1rk/6qp/4p3/1pBpnpPP/1P3Q2/2P2B2/6RK/8 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Theory",
            "Topic": "Tactics: The battery and the unpin"
        },
        fen="4b1rk/6qp/4p3/1pBpnpPP/1P3Q2/2P2B2/6RK/8 w - - 0 1",
        comment=(
            "THE BATTERY AND THE ELEGANT UNPIN\n\n"
            "White begins a forcing attack to set up a rook-bishop battery on the long diagonal. "
            "When Black tries to neutralize the battery with a pin, White unpins with a profound queen maneuver."
        ),
        csl=["Gc5", "Gf3"],
        cal=["Gc5d4", "Gf4f3"]
    )
    b = g4.board()
    n = g4
    n, _ = add_san_move(n, b, "Bd4!", "White centralizes the bishop and begins a forcing attack against the pinned knight.", csl=["Gd4", "Ge5"], cal=["Gc5d4", "Gd4e5"], nags=[1])
    n, _ = add_san_move(n, b, "Nxf3+")
    n, _ = add_san_move(n, b, "Qxf3")
    n, _ = add_san_move(n, b, "e5")
    n, _ = add_san_move(n, b, "h6!", "Deflecting Black's queen from its defensive post.", cal=["Gh5h6"], nags=[1])

    # Sideline 3...Qc7
    s3_b = b.copy()
    s3_n, _ = add_san_move(n, s3_b, "Qc7", "Alternative queen retreat.")
    s3_n, _ = add_san_move(s3_n, s3_b, "Qf4!", "Decisive pin along the diagonal.", csl=["Ge5"], cal=["Gf3f4"], nags=[18])

    # Mainline 3...Qe7
    n, _ = add_san_move(n, b, "Qe7")

    # Sideline 4.Qxd5!
    s4_b = b.copy()
    s4_n, _ = add_san_move(n, s4_b, "Qxd5!", "Simpler winning continuation.", nags=[1])
    s4_n, _ = add_san_move(s4_n, s4_b, "exd4")
    s4_n, _ = add_san_move(s4_n, s4_b, "Qxd4+", "White dominates with extra material.", nags=[18])

    # Mainline 4.Re2
    n, _ = add_san_move(n, b, "Re2", "Transferring the rook to the e-file to intensify pressure on e5.")
    n, _ = add_san_move(n, b, "Rxg5")

    # Sideline 5.Bxe5+!
    s5_b = b.copy()
    s5_n, _ = add_san_move(n, s5_b, "Bxe5+!", "Strong alternative winning path.", nags=[1])
    s5_n, _ = add_san_move(s5_n, s5_b, "Kg8")
    s5_n, _ = add_san_move(s5_n, s5_b, "Bf4", "White maintains a decisive advantage.", nags=[18])

    # Mainline 5.Rxe5
    n, _ = add_san_move(n, b, "Rxe5", "White sets up the battery along the long diagonal.")
    n, _ = add_san_move(n, b, "Qd6", "The only defensive try. Black pins the white rook against the king.")
    n, _ = add_san_move(n, b, "Qg3!!", "Brilliant unpinning move! White breaks the pin while maintaining the deadly discovered check threat.", csl=["Gg3", "Ge5"], cal=["Gf3g3", "Ge5d5"], nags=[3])

    # Sideline 6...Rxg3
    s6_b = b.copy()
    s6_n, _ = add_san_move(n, s6_b, "Rxg3", "Taking the queen allows immediate back-rank mate.")
    s6_n, _ = add_san_move(s6_n, s6_b, "Rxe8#", "Checkmate on the back rank!", csl=["Kh8"], cal=["Ge5e8"])

    # Mainline 6...Qxh6+
    n, _ = add_san_move(n, b, "Qxh6+")
    n, _ = add_san_move(n, b, "Qh3!", "Interposing the queen with tempo.", cal=["Gg3h3"], nags=[1])
    n, _ = add_san_move(n, b, "Qd6")
    n, _ = add_san_move(n, b, "Kh1!", "Stepping out of any checks. Black cannot avoid the loss of a piece.", nags=[18])
    games.append(g4)

    return games


def build_boost_ch01_book_exercises():
    exercises_data = [
        # Ex 1-1
        {
            "id": 1,
            "game": "Kreichik – Laitgeb, Vienna 1951",
            "fen": "3n3r/2p3k1/1pbbpRpp/6r1/3P4/2PBQ2P/q5P1/5RK1 w - - 0 1",
            "title": "The Windmill Sweep",
            "to_move": "White",
            "stars": "★",
            "points": "1 point",
            "prompt": "White to move. Launch the windmill combination! (Difficulty: ★)",
            "moves": [
                ("Qxg5!!", "1 point! The queen sacrifice initiates an astonishing windmill sweep.", ["Rg5"], ["Qe3g5"], [3]),
                ("hxg5", "", [], [], []),
                ("Rxg6+", "First discovered check in the windmill sequence.", ["Kh7"], ["Rf6g6"], [1]),
                ("Kh7", "", [], [], []),
                ("Rxe6+", "Discovered check, picking off the e6-pawn.", ["Kg8"], ["Rg6e6"], [1]),
                ("Kg8", "", [], [], []),
                ("Rg6+", "Resetting the rook.", ["Kh7"], ["Re6g6"], [1]),
                ("Kh7", "", [], [], []),
                ("Rxd6+", "Discovered check, capturing on d6.", ["Kg8"], ["Rg6d6"], [1]),
                ("Kg8", "", [], [], []),
                ("Rg6+", "Resetting again.", ["Kh7"], ["Rd6g6"], [1]),
                ("Kh7", "", [], [], []),
                ("Rxc6+", "Capturing on c6 with check.", ["Kg8"], ["Rg6c6"], [1]),
                ("Kg8", "", [], [], []),
                ("Rg6+", "Swinging back.", ["Kh7"], ["Rc6g6"], [1]),
                ("Kh7", "", [], [], []),
                ("Rxb6+", "Winning the b6-pawn.", ["Kg8"], ["Rg6b6"], [1]),
                ("Kg8", "", [], [], []),
                ("Rg6+", "The windmill continues tirelessly.", ["Kh7"], ["Rb6g6"], [1]),
                ("Kh7", "", [], [], []),
                ("Ra6+", "Discovered check revealing an attack on the black queen on a2.", ["Kg8"], ["Rg6a6"], [1]),
                ("Kg8", "", [], [], []),
                ("Rxa2", "Winning the queen and leaving White up massive material.", ["Ga2"], ["Ra6a2"], [18])
            ],
            "sidelines": [
                {
                    "after_move_idx": 0,
                    "moves": [
                        ("Qxg2+", "Desperation counter-attack.", ["Gg2"], ["Qa2g2"]),
                        ("Qxg2", "Recapturing with the queen.", ["Ga2"], ["Qg5g2"]),
                        ("Bxg2", "", [], []),
                        ("Rxg6+", "Discovered check.", ["Kh7"], ["Rf6g6"], [1]),
                        ("Kh7", "", [], []),
                        ("Rxg2#", "Checkmate with the coordinated rooks and bishop!", ["Kh7"], ["Rg6g2"])
                    ]
                }
            ],
            "init_csl": ["Gg5", "Gf6"],
            "init_cal": ["Qe3g5", "Rf6g6"]
        },
        # Ex 1-2
        {
            "id": 2,
            "game": "L. Schmid – Muth, 1950",
            "fen": "r4k1r/pppR2pp/2n2p2/7B/4PB2/2Q5/qP3PPP/2K5 w - - 0 1",
            "title": "Keep the Windmill Working",
            "to_move": "White",
            "stars": "★★",
            "points": "2 points",
            "prompt": "White to move. Calculate the full windmill sequence to victory! (Difficulty: ★★)",
            "moves": [
                ("Qxf6+!!", "1 point! Queen sacrifice setting up the classic discovered check battery.", ["Gf6"], ["Qc3f6"], [3]),
                ("gxf6", "", [], [], []),
                ("Bh6+", "Discovered check forcing the king to g8.", ["Kg8"], ["Bf4h6"], [1]),
                ("Kg8", "", [], [], []),
                ("Rg7+", "First rook check driving the king to f8.", ["Kf8"], ["Rd7g7"], [1]),
                ("Kf8", "", [], [], []),
                ("Rxc7+", "Discovered check picking off c7.", ["Kg8"], ["Rg7c7"], [1]),
                ("Kg8", "", [], [], []),
                ("Rg7+", "Resetting the battery.", ["Kf8"], ["Rc7g7"], [1]),
                ("Kf8", "", [], [], []),
                ("Rxb7+", "Capturing on b7.", ["Kg8"], ["Rg7b7"], [1]),
                ("Kg8", "", [], [], []),
                ("Rg7+", "Keep the windmill working!", ["Kf8"], ["Rb7g7"], [1]),
                ("Kf8", "", [], [], []),
                ("Rxa7+", "Capturing on a7.", ["Kg8"], ["Rg7a7"], [1]),
                ("Kg8", "", [], [], []),
                ("Bf7+!!", "Another 1 point! The only winning move, concluding the windmill with deflection.", ["Gf7"], ["Bh5f7"], [3]),
                ("Qxf7", "", [], [], []),
                ("Rxa8+", "Winning the back-rank rook with check.", ["Qe8"], ["Ra7a8"], [1]),
                ("Qe8", "", [], [], []),
                ("Rxe8+", "Winning the queen.", ["Kf7"], ["Ra8e8"], [1]),
                ("Kf7", "", [], [], []),
                ("Rxh8", "White is up a full rook with an easy win.", ["Gh8"], ["Re8h8"], [18])
            ],
            "sidelines": [
                {
                    "after_move_idx": -1,
                    "moves": [
                        ("Bh6!", "This alternative bishop move also wins easily.", ["Gh6"], ["Bf4h6"], [1])
                    ]
                }
            ],
            "init_csl": ["Gf6", "Gd7"],
            "init_cal": ["Qc3f6", "Rd7g7"]
        },
        # Ex 1-3
        {
            "id": 3,
            "game": "A. Beni – Schwarzbach, Austria 1969",
            "fen": "r4rk1/1p1n1ppp/p1b4q/5P2/3BP3/1BP2Q2/P1P4P/1K4R1 w - - 0 1",
            "title": "Deflection for the Battery",
            "to_move": "White",
            "stars": "★★",
            "points": "2 points",
            "prompt": "White to move. Deflect the black queen and break through! (Difficulty: ★★)",
            "moves": [
                ("Qh3!!", "1 point! Deflecting the black queen to open diagonals for both bishops.", ["Gh3"], ["Qf3h3"], [3]),
                ("Qxh3", "", [], [], []),
                ("Rxg7+", "Discovered check initiates the forced mating sequence.", ["Kh8"], ["Rg1g7"], [1]),
                ("Kh8", "", [], [], []),
                ("Rxf7+", "Discovered check removing the f7-pawn.", ["Kg8"], ["Rg7f7"], [1]),
                ("Kg8", "", [], [], []),
                ("Rg7+", "Returning with check.", ["Kh8"], ["Rf7g7"], [1]),
                ("Kh8", "", [], [], []),
                ("Rg8#", "Another 1 point! Double check and checkmate!", ["Kh8"], ["Rg7g8"])
            ],
            "sidelines": [
                {
                    "after_move_idx": -1,
                    "moves": [
                        ("Qh5!", "This queen move also deflects the defender and wins equally well.", ["Gh5"], ["Qf3h5"], [14]),
                        ("Qxh5", "", [], []),
                        ("Rxg7+", "", [], [], [1]),
                        ("Kh8", "", [], []),
                        ("Rxf7+", "", [], [], [1]),
                        ("Kg8", "", [], []),
                        ("Rg7+", "", [], [], [1]),
                        ("Kh8", "", [], []),
                        ("Rg8#", "", [], [])
                    ]
                },
                {
                    "after_move_idx": -1,
                    "moves": [
                        ("Qf4?", "Mistake! White fails to calculate the defensive resources.", ["Gf4"], ["Qf3f4"], [2]),
                        ("Qxf4", "Black accepts the queen sacrifice.", [], []),
                        ("Rxg7+", "", [], [], [1]),
                        ("Kh8", "", [], []),
                        ("Rxf7+", "", [], [], [1]),
                        ("Ne5", "Black blocks the diagonal and wins!", ["Ge5"], ["Nd7e5"], [19])
                    ]
                }
            ],
            "init_csl": ["Gh3", "Gg7"],
            "init_cal": ["Qf3h3", "Rg1g7"]
        },
        # Ex 1-4
        {
            "id": 4,
            "game": "G. Antunac – R. Hübner, Dresden 1969",
            "fen": "r2nk1r1/pb3q1p/4p3/3p2pQ/8/BP6/PP3PPP/2R1R1K1 w q - 0 1",
            "title": "Rook Penetration on the 7th",
            "to_move": "White",
            "stars": "★★",
            "points": "2 points",
            "prompt": "White to move. Find the decisive 7th rank breakthrough! (Difficulty: ★★)",
            "moves": [
                ("Rc7!!", "1 point! Invading the 7th rank with decisive deflection threats.", ["Gc7"], ["Rc1c7"], [3]),
                ("Qxh5", "", [], [], []),
                ("Re7+", "First check driving the king.", ["Kf8"], ["Re1e7"], [1]),
                ("Kf8", "", [], [], []),
                ("Rxb7+", "Discovered check winning the bishop on b7.", ["Ke8"], ["Re7b7"], [1]),
                ("Ke8", "", [], [], []),
                ("Re7+", "Driving the king back.", ["Kf8"], ["Rb7e7"], [1]),
                ("Kf8", "", [], [], []),
                ("Rxh7+", "Discovered check capturing on h7.", ["Ke8"], ["Re7h7"], [1]),
                ("Ke8", "", [], [], []),
                ("Rxh5", "Another 1 point for the full variation! White emerges with a decisive material lead.", ["Gh5"], ["Rh7h5"], [18])
            ],
            "sidelines": [
                {
                    "after_move_idx": 7,
                    "moves": [
                        ("Rxa7+?", "Capturing on a7 is an error.", ["Ga7"], ["Re7a7"], [2]),
                        ("Ke8", "", [], []),
                        ("Re7+", "", [], [], [1]),
                        ("Kf8", "", [], []),
                        ("Rxh7+?", "Loses to the reply.", ["Gh7"], ["Re7h7"], [2]),
                        ("Rxa3", "Black wins the bishop and turns the tables.", ["Ga3"], ["Ra8a3"], [19])
                    ]
                }
            ],
            "init_csl": ["Gc7", "Ge7"],
            "init_cal": ["Rc1c7", "Re1e7"]
        },
        # Ex 1-5
        {
            "id": 5,
            "game": "F. Dos Santos – M. Ginzburg, San Rafael 1992",
            "fen": "r5k1/pp3pp1/1qp3p1/3br3/5B2/3P3P/PPP2QP1/R4RK1 b - - 0 1",
            "title": "Reverse Windmill",
            "to_move": "Black",
            "stars": "★",
            "points": "1 point",
            "prompt": "Black to move. Turn the tables with a devastating rook invasion! (Difficulty: ★)",
            "moves": [
                ("Re2!", "1 point! Infiltrating the 2nd rank and setting up an unstoppable reverse windmill.", ["Ge2"], ["Re5e2"], [1]),
                ("Qxb6", "", [], [], []),
                ("Rxg2+", "Discovered check sequence begins.", ["Kh1"], ["Re2g2"], [1]),
                ("Kh1", "", [], [], []),
                ("Rxc2+", "Discovered check picking off c2.", ["Kg1"], ["Rg2c2"], [1]),
                ("Kg1", "", [], [], []),
                ("Rg2+", "Resetting the battery.", ["Kh1"], ["Rc2g2"], [1]),
                ("Kh1", "", [], [], []),
                ("Rxb2+", "Picking off b2.", ["Kg1"], ["Rg2b2"], [1]),
                ("Kg1", "", [], [], []),
                ("Rg2+", "Resetting again.", ["Kh1"], ["Rb2g2"], [1]),
                ("Kh1", "", [], [], []),
                ("Rxa2+", "Capturing on a2.", ["Kg1"], ["Rg2a2"], [1]),
                ("Kg1", "", [], [], []),
                ("axb6", "Black recaptures the queen and remains up decisive material.", ["Gb6"], ["a7b6"], [19])
            ],
            "sidelines": [],
            "init_csl": ["Ge2", "Gg2"],
            "init_cal": ["Re5e2", "Re2g2"]
        },
        # Ex 1-6
        {
            "id": 6,
            "game": "B. Verlinsky – I. Rabinovich, USSR Ch., Leningrad 1925",
            "fen": "2kr4/1bpr3p/4R3/1pQ5/8/6B1/3q2PP/2R4K w - - 0 1",
            "title": "Decisive Queenside Battery",
            "to_move": "White",
            "stars": "★★",
            "points": "2 points",
            "prompt": "White to move. Strike on c7 to unleash the rook battery! (Difficulty: ★★)",
            "moves": [
                ("Qxc7+!", "1 point! Queen sacrifice shattering Black's castled fortress.", ["Gc7"], ["Qc5c7"], [1]),
                ("Rxc7", "", [], [], []),
                ("Rxc7+", "Recapturing with check.", ["Kb8"], ["Rc1c7"], [1]),
                ("Kb8", "", [], [], []),
                ("Rc1+", "Discovered check drives the king into the open.", ["Ka7"], ["Rc7c1"], [1]),
                ("Ka7", "", [], [], []),
                ("Ra1+", "Skewering the king and bishop.", ["Ba6"], ["Rc1a1"], [1]),
                ("Ba6", "", [], [], []),
                ("Raxa6+", "Eliminating the bishop with check.", ["Kb7"], ["Ra1a6"], [1]),
                ("Kb7", "", [], [], []),
                ("Reb6+", "Coordinated rooks force the king forward.", ["Kc8"], ["Re6b6"], [1]),
                ("Kc8", "", [], [], []),
                ("Ra8+", "Penetrating the 8th rank.", ["Kd7"], ["Ra6a8"], [1]),
                ("Kd7", "", [], [], []),
                ("Rxd8+", "Winning the rook.", ["Kxd8"], ["Ra8d8"], [1]),
                ("Kxd8", "", [], [], []),
                ("Rd6+", "Another 1 point for this variation! Forking king and queen.", ["Kd8"], ["Rb6d6"], [18])
            ],
            "sidelines": [
                {
                    "after_move_idx": 3,
                    "moves": [
                        ("Rc3+", "Checking on c3 is equally winning.", ["Gc3"], ["Rc7c3"], [18])
                    ]
                },
                {
                    "after_move_idx": 4,
                    "moves": [
                        ("Rd6", "Interposing the rook to block the check.", ["Gd6"], ["Rd7d6"]),
                        ("Bxd6+", "Capturing on d6 with check.", ["Ka7"], ["Bg3d6"], [1]),
                        ("Ka7", "", [], []),
                        ("Ra1+", "Swinging the second rook.", ["Ba6"], ["Rc1a1"], [1]),
                        ("Ba6", "", [], []),
                        ("Rxa6+", "", ["Kb7"], ["Ra1a6"], [1]),
                        ("Kb7", "", [], []),
                        ("Rb6+", "", ["Ka7"], ["Re6b6"], [1]),
                        ("Ka7", "", [], []),
                        ("Bc5", "White dominates completely.", ["Gc5"], ["Bd6c5"], [18])
                    ]
                }
            ],
            "init_csl": ["Gc7", "Gc1"],
            "init_cal": ["Qc5c7", "Rc1c7"]
        },
        # Ex 1-7
        {
            "id": 7,
            "game": "Afanasjev – Koshelev, USSR 1968",
            "fen": "b4rrk/2Q1n2p/4p1q1/p3P2R/1b1B4/6NP/1PB2PPK/3R4 b - - 0 1",
            "title": "The Master Windmill Harvest",
            "to_move": "Black",
            "stars": "★★",
            "points": "2 points",
            "prompt": "Black to move. Sacrifice the queen and harvest White's pieces! (Difficulty: ★★)",
            "moves": [
                ("Qxh5!!", "1 point! Queen sacrifice decoying the knight and clearing the g-file.", ["Gh5"], ["Qg6h5"], [3]),
                ("Nxh5", "", [], [], []),
                ("Rxg2+", "Infiltrating g2 to start the windmill.", ["Kh1"], ["Rg8g2"], [1]),
                ("Kh1", "", [], [], []),
                ("Rgxf2+", "Another 1 point! Discovered check picking off f2.", ["Kg1"], ["Rf8f2"], [1]),
                ("Kg1", "", [], [], []),
                ("Rg2+", "Resetting the battery.", ["Kh1"], ["Rf2g2"], [1]),
                ("Kh1", "", [], [], []),
                ("Rxc2+", "Discovered check eliminating the c2-bishop.", ["Kg1"], ["Rg2c2"], [1]),
                ("Kg1", "", [], [], []),
                ("Rg2+", "Driving the king into the corner.", ["Kh1"], ["Rc2g2"], [1]),
                ("Kh1", "", [], [], []),
                ("Rxb2+", "Picking off the b2-pawn.", ["Kg1"], ["Rg2b2"], [1]),
                ("Kg1", "", [], [], []),
                ("Rg2+", "Resetting.", ["Kh1"], ["Rb2g2"], [1]),
                ("Kh1", "", [], [], []),
                ("Rd2+", "Discovered check hitting d1.", ["Kg1"], ["Rg2d2"], [1]),
                ("Kg1", "", [], [], []),
                ("Rxd1+", "Capturing the rook.", ["Kh2"], ["Rd2d1"], [1]),
                ("Kh2", "", [], [], []),
                ("Rd2+", "Check driving the king back to g1.", ["Kg1"], ["Rd1d2"], [1]),
                ("Kg1", "", [], [], []),
                ("Rg2+", "Resetting.", ["Kh1"], ["Rf2g2"], [1]),
                ("Kh1", "", [], [], []),
                ("Rc2+", "Discovered check.", ["Kg1"], ["Rg2c2"], [1]),
                ("Kg1", "", [], [], []),
                ("Rxc7", "Finally capturing the queen with a totally winning advantage.", ["Gc7"], ["Rc2c7"], [19])
            ],
            "sidelines": [
                {
                    "after_move_idx": -1,
                    "moves": [
                        ("Nf5?", "Advancing the knight is a tactical mistake.", ["Gf5"], ["Ne7f5"], [2]),
                        ("Bxf5", "", [], []),
                        ("Rxf5", "", [], []),
                        ("Rxf5", "", [], []),
                        ("exf5", "", [], []),
                        ("e6+", "White wins.", ["Ge6"], ["e5e6"], [18])
                    ]
                },
                {
                    "after_move_idx": 3,
                    "moves": [
                        ("Rgg5+", "This check is inaccurate, allowing White to escape.", ["Gg5"], ["Rg2g5"], [2]),
                        ("Kh2", "", [], []),
                        ("Rxf2+", "", [], [], [2]),
                        ("Bxf2", "White takes the rook.", ["Gf2"], ["Bd4f2"]),
                        ("Rg2+", "", [], []),
                        ("Kh1", "", [], []),
                        ("Rg5+", "Black has only perpetual check.", ["Gg5"], ["Rg2g5"], [10])
                    ]
                },
                {
                    "after_move_idx": 9,
                    "moves": [
                        ("Rg8+", "This direct check offers an even faster win.", ["Gg8"], ["Rc2g8"], [1]),
                        ("Kf1", "", [], []),
                        ("Bg2+", "", ["Kg1"], ["Ba8g2"], [1]),
                        ("Kg1", "", [], []),
                        ("Bc6+", "", ["Kf1"], ["Bg2c6"], [1]),
                        ("Kf1", "", [], []),
                        ("Bb5+", "", ["Qc4"], ["Bb4b5"], [1]),
                        ("Qc4", "", [], []),
                        ("Bxc4+", "", ["Rd3"], ["Bb5c4"], [1]),
                        ("Rd3", "", [], []),
                        ("Bxd3#", "Checkmate!", ["Kf1"], ["Bc4d3"])
                    ]
                },
                {
                    "after_move_idx": 20,
                    "moves": [
                        ("Kg3", "Advancing the king is met by a quick checkmate.", ["Gg3"], ["Kg1g3"]),
                        ("Rg2+", "", ["Kh4"], ["Rf2g2"], [1]),
                        ("Kh4", "", [], []),
                        ("Nf5#", "Checkmate with the knight!", ["Kh4"], ["Ne7f5"])
                    ]
                }
            ],
            "init_csl": ["Gh5", "Gg2"],
            "init_cal": ["Qg6h5", "Rg8g2"]
        },
        # Ex 1-8
        {
            "id": 8,
            "game": "M. Taimanov – N.N., Simultaneous 1964",
            "fen": "2r1r1k1/1R4bp/p5p1/2p1n3/2q5/2B5/1PQ3PP/5RK1 w - - 0 1",
            "title": "Decisive Pin and Deflection",
            "to_move": "White",
            "stars": "★★★",
            "points": "2 points",
            "prompt": "White to move. Find the crushing continuation against the g7-bishop! (Difficulty: ★★★)",
            "moves": [
                ("Rxg7+!", "1 point! Obliterating the defensive bastion on g7.", ["Gg7"], ["Rb7g7"], [1]),
                ("Kh8", "King steps into the corner.", [], [], []),
                ("Bxe5!", "Another 1 point! Winning the knight and unpinning with deadly deflection.", ["Ge5"], ["Bc3e5"], [1]),
                ("Qxc2", "Black captures the queen.", [], [], []),
                ("Rf8+!", "Decisive deflection sacrifice on the back rank!", ["Gf8"], ["Rf1f8"], [1]),
                ("Rxf8", "", [], [], []),
                ("Rxg6+", "Discovered check winning Black's rook.", ["Rf6"], ["Rg7g6"], [1]),
                ("Rf6", "Desperation block.", [], [], []),
                ("Bxf6#", "Checkmate with the bishop!", ["Kh8"], ["Be5f6"])
            ],
            "sidelines": [
                {
                    "after_move_idx": -1,
                    "moves": [
                        ("Bxe5", "Capturing the knight directly (1 consolation point) is less precise.", ["Ge5"], ["Bc3e5"]),
                        ("Qxf1+!", "Black trades into a defendable position.", ["Gf1"], ["Qc4f1"], [1]),
                        ("Kxf1", "", [], []),
                        ("Rxe5", "Black has rook, bishop and pawn for the queen.", ["Ge5"], ["Re8e5"], [13])
                    ]
                },
                {
                    "after_move_idx": 0,
                    "moves": [
                        ("Kxg7", "Recapturing with the king allows a simple winning discovered check.", ["Gg7"], ["Kg8g7"]),
                        ("Bxe5+", "Discovered check winning the queen.", ["Kg7"], ["Bc3e5"], [18])
                    ]
                }
            ],
            "init_csl": ["Gg7", "Gc3"],
            "init_cal": ["Rb7g7", "Bc3g7"]
        },
        # Ex 1-9
        {
            "id": 9,
            "game": "Based on B. Malich – Litkiewicz, East Germany 1967",
            "fen": "2r2rk1/p3bpp1/1p2B2p/4B1nq/3P4/5R1P/PP2QPP1/R5K1 w - - 0 1",
            "title": "Unleashing the Battery on e7",
            "to_move": "White",
            "stars": "★★",
            "points": "2 points",
            "prompt": "White to move. Strike on f7 to unleash the rook-bishop battery! (Difficulty: ★★)",
            "moves": [
                ("Rxf7!", "1 point! The rook cuts into f7, setting up a winning battery.", ["Gf7"], ["Rf3f7"], [1]),
                ("Qxe2", "", [], [], []),
                ("Rxg7+", "Discovered check driving the king to the corner.", ["Kh8"], ["Rf7g7"], [1]),
                ("Kh8", "", [], [], []),
                ("Rxe7+!", "1 point! Discovered check winning the bishop on e7.", ["Ge7"], ["Rg7e7"], [1]),
                ("Qxe5", "Desperation sacrifice.", [], [], []),
                ("dxe5", "White is up a piece with a completely winning endgame.", ["Ge5"], ["d4e5"]),
                ("Rc2", "", [], [], []),
                ("Bb3", "Safeguarding the bishop.", ["Gb3"], ["Be6b3"]),
                ("Rcxf2", "", [], [], []),
                ("Re1", "Consolidating.", ["Ge1"], ["Ra1e1"]),
                ("Rxb2", "", [], [], []),
                ("Re6", "White converts effortlessly.", ["Ge6"], ["Re1e6"], [18])
            ],
            "sidelines": [
                {
                    "after_move_idx": -1,
                    "moves": [
                        ("Bg4", "Developing the bishop to g4 (1 consolation point) is not so strong.", ["Gg4"], ["Be6g4"]),
                        ("Nxf3+", "", [], [], [1]),
                        ("Qxf3", "", [], []),
                        ("Qg5", "", [], []),
                        ("Bxc8", "", [], []),
                        ("Rxc8", "White only has a slight edge.", ["Gc8"], ["Rf8c8"], [14])
                    ]
                },
                {
                    "after_move_idx": 0,
                    "moves": [
                        ("Nxh3+", "Alternative try for Black.", ["Gh3"], ["Ng5h3"], [1]),
                        ("gxh3", "", [], []),
                        ("Qg6+", "", [], [], [1]),
                        ("Qg4", "", [], []),
                        ("Qxg4+", "", [], [], [1]),
                        ("hxg4", "", [], []),
                        ("Rxf7", "", [], []),
                        ("Bxc8", "White is up a piece.", ["Gc8"], ["Be6c8"], [18])
                    ]
                },
                {
                    "after_move_idx": 3,
                    "moves": [
                        ("Rg8+", "Repeating moves.", ["Gh7"], ["Rg7g8"], [1]),
                        ("Kh7", "", [], []),
                        ("Rg7+", "", ["Kh8"], ["Rg8g7"], [1]),
                        ("Kh8", "Repeating moves is ineffective; capturing the bishop on e7 is necessary.", [], [])
                    ]
                },
                {
                    "after_move_idx": 3,
                    "moves": [
                        ("Rxg5+??", "Capturing on g5 blunders into a fatal self-pin.", ["Gg5"], ["Rg7g5"], [4]),
                        ("Bf6", "Black wins the rook.", ["Gf6"], ["Be7f6"], [19])
                    ]
                }
            ],
            "init_csl": ["Gf7", "Ge5"],
            "init_cal": ["Rf3f7", "Be5g7"]
        },
        # Ex 1-10
        {
            "id": 10,
            "game": "I. Boleslavsky – A. Ufimtsev, Omsk 1944",
            "fen": "2k3r1/pb3p1p/1q1bpp2/Q7/2P1n1r1/4B3/1P3PPP/R2BNRK1 b - - 0 1",
            "title": "Decisive Infiltration on g2",
            "to_move": "Black",
            "stars": "★★",
            "points": "2 points",
            "prompt": "Black to move. Shatter White's kingside with a rook sacrifice! (Difficulty: ★★)",
            "moves": [
                ("Rxg2+!", "1 point! Ripping open the g-file and destroying White's castled shell.", ["Gg2"], ["Rg4g2"], [1]),
                ("Nxg2", "", [], [], []),
                ("Nd2!", "Another 1 point! Threatening discovered check mate.", ["Gd2"], ["Ne4d2"], [19]),
                ("Qd5", "Desperately trying to counter the battery.", ["Gd5"], ["Qa5d5"]),
                ("Bxd5", "Capturing the queen.", ["Gd5"], ["Pb7d5"]),
                ("cxd5", "", [], [], []),
                ("Qxb2", "Black wins easily with an extra queen.", ["Gb2"], ["Qb6b2"], [19])
            ],
            "sidelines": [
                {
                    "after_move_idx": -1,
                    "moves": [
                        ("Qxa5", "Trading queens immediately is premature.", ["Ga5"], ["Qb6a5"]),
                        ("Rxa5", "", [], []),
                        ("Nd2", "", [], []),
                        ("Bxg4", "", [], []),
                        ("Nxf1", "", [], []),
                        ("Bxe6+", "", [], [], [1]),
                        ("fxe6", "", [], []),
                        ("Kxf1", "White holds the advantage.", ["Gf1"], ["Kg1f1"], [14])
                    ]
                },
                {
                    "after_move_idx": 1,
                    "moves": [
                        ("Rxg2+?", "Capturing on g2 prematurely is refuted.", ["Gg2"], ["Rg8g2"], [2]),
                        ("Kxg2", "", [], []),
                        ("Ng5+", "", [], [], [1]),
                        ("f3!", "White refutes the attack and remains better.", ["Gf3"], ["f2f3"], [14])
                    ]
                },
                {
                    "after_move_idx": 2,
                    "moves": [
                        ("Bxb6", "Taking the queen allows a forced checkmate.", ["Gb6"], ["Be3b6"]),
                        ("Rxg2+", "Discovered check!", ["Kh1"], ["Rg8g2"], [1]),
                        ("Kh1", "", [], []),
                        ("Rxh2+", "Another check in the windmill net.", ["Kg1"], ["Rg2h2"], [1]),
                        ("Kg1", "", [], []),
                        ("Rh1#", "Checkmate!", ["Kg1"], ["Rh2h1"])
                    ]
                },
                {
                    "after_move_idx": 2,
                    "moves": [
                        ("f3", "Advancing the f-pawn also loses quickly.", ["Gf3"], ["f2f3"]),
                        ("Qxe3+", "", ["Kh1"], ["Qb6e3"], [1]),
                        ("Kh1", "", [], []),
                        ("Qh6", "Black delivers decisive mate.", ["Gh6"], ["Qe3h6"], [19])
                    ]
                }
            ],
            "init_csl": ["Gg2", "Ge4"],
            "init_cal": ["Rg4g2", "Ne4d2"]
        },
        # Ex 1-11
        {
            "id": 11,
            "game": "L. Topko, 1966",
            "fen": "7k/8/5r2/8/8/B1R5/8/K7 w - - 0 1",
            "title": "Constructing the Discovered Check Battery",
            "to_move": "White",
            "stars": "★★",
            "points": "2 points",
            "prompt": "White to move. Prepare the battery for discovered checks! (Difficulty: ★★)",
            "moves": [
                ("Bb2!", "1 point! Setting up the lethal battery along the long diagonal.", ["Gb2"], ["Ba3b2"], [1]),
                ("Rf8", "Black attempts to pin along the f-file.", [], [], []),
                ("Rc7+", "First discovered check in the windmill sequence.", ["Kg8"], ["Rc3c7"], [1]),
                ("Kg8", "", [], [], []),
                ("Rg7+", "Driving the king into the corner.", ["Kh8"], ["Rc7g7"], [1]),
                ("Kh8", "", [], [], []),
                ("Ka2", "1 point! Black is in complete zugzwang and loses immediately.", ["Ga2"], ["Ka1a2"], [18])
            ],
            "sidelines": [
                {
                    "after_move_idx": 0,
                    "moves": [
                        ("Rh6", "Echo variation along the h-file.", ["Gh6"], ["Rf6h6"]),
                        ("Rg3+", "Discovered check.", ["Kh7"], ["Rc3g3"], [1]),
                        ("Kh7", "", [], []),
                        ("Rg7+", "Driving king to h8.", ["Kh8"], ["Rg3g7"], [1]),
                        ("Kh8", "", [], []),
                        ("Kb1", "Zugzwang! White wins.", ["Gb1"], ["Ka1b1"], [18])
                    ]
                },
                {
                    "after_move_idx": 0,
                    "moves": [
                        ("Rf7", "Stepping to f7 runs into a forced checkmate.", ["Gf7"], ["Rf6f7"]),
                        ("Rh3+", "Discovered check.", ["Kg8"], ["Rc3h3"], [1]),
                        ("Kg8", "", [], []),
                        ("Rh8#", "Checkmate!", ["Kg8"], ["Rh3h8"])
                    ]
                },
                {
                    "after_move_idx": 0,
                    "moves": [
                        ("Rg6", "Stepping to g6 allows a forced mate as well.", ["Gg6"], ["Rf6g6"]),
                        ("Rc8+", "Discovered check.", ["Kh7"], ["Rc3c8"], [1]),
                        ("Kh7", "", [], []),
                        ("Rh8#", "Checkmate!", ["Kh7"], ["Rc8h8"])
                    ]
                }
            ],
            "init_csl": ["Gb2", "Gc3"],
            "init_cal": ["Ba3b2", "Rc3c7"]
        },
        # Ex 1-12
        {
            "id": 12,
            "game": "V. Faibisovich - K. Lerner, Alma Ata 1971",
            "fen": "5rk1/2R3pp/r3pb2/pq2B2Q/1p2R3/7P/6PK/8 w - - 0 1",
            "title": "Perpetual Check Windmill Save",
            "to_move": "White",
            "stars": "★★",
            "points": "2 points",
            "prompt": "White to move. Secure the draw via a perpetual check windmill! (Difficulty: ★★)",
            "moves": [
                ("Bxf6!", "1 point! Sacrificing the queen to launch a perpetual check windmill.", ["Gf6"], ["Be5f6"], [1]),
                ("Qxh5", "", [], [], []),
                ("Rxg7+", "Discovered check on the g-file.", ["Kh8"], ["Rc7g7"], [1]),
                ("Kh8", "", [], [], []),
                ("Rf7+", "1 point! Discovered check securing the perpetual draw.", ["Kg8"], ["Rg7f7"], [1])
            ],
            "sidelines": [
                {
                    "after_move_idx": 3,
                    "moves": [
                        ("Rg5+?", "Giving check on g5 blunders away the draw.", ["Gg5"], ["Rg7g5"], [2]),
                        ("Rxf6", "Black wins.", ["Gf6"], ["Rf8f6"], [19])
                    ]
                }
            ],
            "init_csl": ["Gf6", "Gc7"],
            "init_cal": ["Be5f6", "Rc7g7"]
        }
    ]

    games = []
    for ex in exercises_data:
        headers = {
            "Event": f"The windmill - Book Exercise {ex['id']:02d}",
            "Site": ex["game"],
            "Date": "2026.10.20",
            "Round": f"1.{ex['id'] + 20:02d}",
            "White": f"{ex['to_move']} to move",
            "Black": ex["title"],
            "Result": "*",
            "FEN": ex["fen"],
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Section": "Book Exercises",
            "ExerciseNumber": f"1-{ex['id']}",
            "Difficulty": ex["stars"],
            "Points": ex["points"]
        }

        root_comment = (
            "Position given as a starting diagram.\n\n"
            f"Book Exercise 1-{ex['id']} ({ex['title']})\n"
            f"Game: {ex['game']}\n\n"
            f"Difficulty: {ex['stars']} | Award: {ex['points']}\n"
            f"To Move: {ex['to_move']}\n\n"
            f"Prompt: {ex['prompt']}"
        )
        if ex["id"] == 12:
            root_comment += (
                "\n\nSCORING RUBRIC:\n"
                "Total Maximum: 23 points\n"
                "- 20 to 23 points: Excellent\n"
                "- 16 to 19 points: Good\n"
                "- 12 to 15 points: Pass mark\n"
                "Below 12 points: Repeat the chapter and exercises."
            )

        game = create_game(headers, fen=ex["fen"], comment=root_comment, csl=ex.get("init_csl"), cal=ex.get("init_cal"))
        board = game.board()
        node = game

        move_nodes = []
        for m_data in ex["moves"]:
            san_str = m_data[0]
            comment = m_data[1] if len(m_data) > 1 else None
            csl = m_data[2] if len(m_data) > 2 else None
            cal = m_data[3] if len(m_data) > 3 else None
            nags = m_data[4] if len(m_data) > 4 else None
            node, _ = add_san_move(node, board, san_str, comment=comment, csl=csl, cal=cal, nags=nags)
            move_nodes.append((node, board.copy()))

        for s in ex.get("sidelines", []):
            parent_idx = s["after_move_idx"]
            if parent_idx == -1:
                var_node = game
                var_board = game.board()
            elif parent_idx < len(move_nodes):
                parent_node, parent_b = move_nodes[parent_idx]
                var_node = parent_node
                var_board = parent_b.copy()
            else:
                continue

            for m_data in s["moves"]:
                san_str = m_data[0]
                comment = m_data[1] if len(m_data) > 1 else None
                csl = m_data[2] if len(m_data) > 2 else None
                cal = m_data[3] if len(m_data) > 3 else None
                nags = m_data[4] if len(m_data) > 4 else None
                var_node, _ = add_san_move(var_node, var_board, san_str, comment=comment, csl=csl, cal=cal, nags=nags)

        games.append(game)

    return games


def get_all_boost_ch01_games():
    """Return all games for Boost Your Chess 1 Chapter 1: Theory + Book Exercises + Lichess Exercises."""
    theory = build_boost_ch01_theory()
    book_ex = build_boost_ch01_book_exercises()
    lic_ex = process_lichess_exercises(
        "chapters/yusupov_boost_1/Chapter01_The_windmill/lichess_exercises.json",
        1,
        "The windmill"
    )
    return theory, book_ex, lic_ex


def main():
    theory, book_ex, lic_ex = get_all_boost_ch01_games()
    all_games = theory + book_ex + lic_ex
    print(f"Generated {len(theory)} Theory, {len(book_ex)} Book Exercises, {len(lic_ex)} Lichess Exercises. Total: {len(all_games)}")

    # 1. Save chapter master PGN in chapters/yusupov_boost_1/Chapter01_The_windmill/
    ch_pgn_path = "chapters/yusupov_boost_1/Chapter01_The_windmill/Chapter01_The_windmill.pgn"
    save_pgn_file(all_games, ch_pgn_path)

    # 2. Save chapter master PGN in PGN Database/yusupov_boost_1/
    db_pgn_path = "PGN Database/yusupov_boost_1/Chapter01_The_windmill.pgn"
    save_pgn_file(all_games, db_pgn_path)

    # 3. Save modular sub-databases in PGN Database/yusupov_boost_1/modules/
    save_pgn_file(theory, "PGN Database/yusupov_boost_1/modules/Chapter01_Theory.pgn")
    save_pgn_file(book_ex, "PGN Database/yusupov_boost_1/modules/Chapter01_Book_Exercises.pgn")
    save_pgn_file(lic_ex, "PGN Database/yusupov_boost_1/modules/Chapter01_Lichess_Exercises.pgn")

    print("\nAll Chapter 1 PGNs successfully exported and verified!")


if __name__ == "__main__":
    main()
