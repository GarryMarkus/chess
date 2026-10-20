import os
import json
import sys
import chess

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_boards import create_board

def main():
    ch_dir = "chapters/yusupov_boost_1/Chapter02_Pawn_weaknesses"
    build_dir = os.path.join(ch_dir, "build", "diagrams")
    os.makedirs(build_dir, exist_ok=True)

    diagrams = {
        "2-1": {
            "title": "Pawn weaknesses - Averbakh 1948",
            "fen": "4kn2/3pn2p/1pr5/5p2/5N2/P2RB3/5PPP/3K4 w - - 0 1",
            "to_move": "White",
            "source": "Y. Averbakh – M. Taimanov, Moscow 1948",
            "caption": "Pawn Islands in the Endgame"
        },
        "2-2": {
            "title": "Pawn weaknesses - Spassky vs Averbakh 1963",
            "fen": "r1bq1rk1/3n1ppp/p2p1b2/1p4B1/3pP3/5N1P/PPB2PP1/R2QR1K1 w - - 0 1",
            "to_move": "White",
            "source": "B. Spassky – Y. Averbakh, Kharkov 1963",
            "caption": "Attacking the Backward d6-Pawn"
        },
        "2-3": {
            "title": "Pawn weaknesses - Spassky vs Averbakh (after 5.Qd2)",
            "fen": "2r2rk1/3b1ppp/p2p1q2/1p2n3/3NP3/1B5P/PP1Q1PP1/2R1R1K1 b - - 6 5",
            "to_move": "Black",
            "source": "B. Spassky – Y. Averbakh, Kharkov 1963",
            "caption": "Controlling the Open Files"
        },
        "2-4": {
            "title": "Pawn weaknesses - Spassky vs Averbakh (after 16...Qe7)",
            "fen": "2rr2k1/1b2qpp1/p2p3p/8/2pRPP2/2N1Q2P/PP1R2P1/6K1 w - - 8 17",
            "to_move": "White",
            "source": "B. Spassky – Y. Averbakh, Kharkov 1963",
            "caption": "Decisive Penetration against Weak Pawns"
        },
        "2-5": {
            "title": "Pawn weaknesses - Eger vs Taimanov 1963",
            "fen": "r1qr2k1/1pp2pb1/2n1bnpp/p3p3/4P3/1PP2NPP/PBQN1PBK/R2R4 b - - 0 1",
            "to_move": "Black",
            "source": "E. Eger – M. Taimanov, Luxembourg 1963",
            "caption": "Shattering the Opponent's Pawn Structure"
        },
        "2-6": {
            "title": "Pawn weaknesses - Eger vs Taimanov (after 6...Bg7)",
            "fen": "2qr2k1/1ppn1pb1/4b1pp/r3p3/2P1P3/5NPP/PBQ2PBK/R2R4 w - - 1 7",
            "to_move": "White",
            "source": "E. Eger – M. Taimanov, Luxembourg 1963",
            "caption": "Targeting the Fractured Queenside"
        },
        "2-7": {
            "title": "Pawn weaknesses - Eger vs Taimanov (after 11.Ne1)",
            "fen": "r5k1/qppn1pb1/4b1pp/4p3/2P1P3/r1B3PP/PQ1R1P1K/R3NB2 b - - 10 11",
            "to_move": "Black",
            "source": "E. Eger – M. Taimanov, Luxembourg 1963",
            "caption": "Transition into a Winning Endgame"
        },
    }

    # 12 Book Exercises
    book_exercises_data = [
        ("ex2-1", "2r2q1k/4n1pp/2p5/3np3/NpQ5/4P1PP/1P3PB1/3R2K1 w - - 0 1", "White", "R. Fine – A. Alekhine, Margate 1937", "Exercise 2-1 (*)"),
        ("ex2-2", "3b1rk1/pp4p1/2np2qn/2pNpr2/2P1N2p/P2RPP1P/1P2QBPK/5R2 w - - 0 1", "White", "A. Kotov – N. Kopylov, Moscow 1951", "Exercise 2-2 (*)"),
        ("ex2-3", "1rb1k2r/p2qb1pp/2p1np2/2p1p3/4N3/3PBNP1/PPQ1PP1P/2R1K2R w Kk - 0 1", "White", "M. Taimanov – A. Suetin, Kiev 1954", "Exercise 2-3 (**)"),
        ("ex2-4", "8/6k1/5p2/3B1P1p/1p3P2/1P2p1P1/3n4/6K1 b - - 0 1", "Black", "A. Rubinstein – A. Alekhine, London 1922", "Exercise 2-4 (**)"),
        ("ex2-5", "8/1p1r1pbk/6p1/p2p3p/8/2P3PP/PPN2PK1/3R4 w - - 0 1", "White", "M. Botvinnik – D. Bronstein, Moscow 1951", "Exercise 2-5 (**)"),
        ("ex2-6", "1r2r3/1ppq1pkp/p2p2p1/Q4b2/2P5/1P2P1P1/P4PBP/R2R2K1 w - - 0 1", "White", "White – Mankus, Moscow 1977", "Exercise 2-6 (*)"),
        ("ex2-7", "2r1k2r/5pbp/p2p4/4p3/4Pp2/N2p4/PP3PPP/3R1R1K b k - 0 1", "Black", "G. Iskov – Black, Esbjerg 1980", "Exercise 2-7 (**)"),
        ("ex2-8", "2rq1rk1/pb3ppp/1p2pn2/8/P2PP3/3B1N2/3Q1PPP/R3R1K1 w - - 0 1", "White", "White – J. Eslon, Can Picafort 1981", "Exercise 2-8 (*)"),
        ("ex2-9", "r2n2k1/1p1q1ppp/2pb4/r7/2QP4/2N1B2P/PR3PP1/1R4K1 b - - 0 1", "Black", "G. Levenfish – V. Mikenas, Moscow 1940", "Exercise 2-9 (*)"),
        ("ex2-10", "3b4/8/pNpk2p1/P1p3p1/6P1/2PK3P/1P6/8 w - - 0 1", "White", "V. Simagin – P. Keres, Moscow 1963", "Exercise 2-10 (*)"),
        ("ex2-11", "r3kb1r/5ppp/p1pqpn2/2p5/N1P5/4Q2P/PP1P1PP1/R1B1R1K1 w kq - 0 1", "White", "R. Kholmov – Goljak, Ashkhabad 1961", "Exercise 2-11 (*)"),
        ("ex2-12", "3r2k1/pb4pp/1p2p3/3p3q/4nr2/2PBRN2/PP2QPPP/5RK1 w - - 0 1", "White", "White – S. Hmadi, Tunis 1985", "Exercise 2-12 (**)"),
    ]

    for ex_id, fen, to_move, src, cap in book_exercises_data:
        diagrams[ex_id] = {
            "title": f"Pawn weaknesses - {cap}",
            "fen": fen,
            "to_move": to_move,
            "source": src,
            "caption": cap
        }

    # 24 Lichess Exercises
    with open(os.path.join(ch_dir, "lichess_exercises.json"), "r", encoding="utf-8") as f:
        lic_puzzles = json.load(f)

    for i, p in enumerate(lic_puzzles, 1):
        diagrams[f"lic-{i}"] = {
            "title": f"Lichess Exercise {i} - Rating {p['rating']}",
            "fen": p["fen"],
            "to_move": p["to_move"],
            "source": f"Lichess Puzzle #{p['id']}",
            "caption": f"Lichess #{p['id']} ({p['rating']})"
        }

    # Save diagrams.json
    with open(os.path.join(ch_dir, "diagrams.json"), "w", encoding="utf-8") as f:
        json.dump(diagrams, f, indent=2)

    config_path = "templates/config.json"
    with open(config_path, "r", encoding="utf-8") as f:
        config = json.load(f)

    print(f"Rendering {len(diagrams)} board diagrams for Chapter 02...")
    for d_id, data in diagrams.items():
        out_png = os.path.join(build_dir, f"{d_id}.png")
        create_board(data["fen"], out_png, config)
    print("Chapter 02 diagrams rendered successfully!")

if __name__ == '__main__':
    main()
