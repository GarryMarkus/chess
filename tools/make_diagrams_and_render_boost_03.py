import os
import json
import sys
import chess

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_boards import create_board

def main():
    ch_dir = "chapters/yusupov_boost_1/Chapter03_Back_rank_combinations"
    build_dir = os.path.join(ch_dir, "build", "diagrams")
    os.makedirs(build_dir, exist_ok=True)

    diagrams = {
        "3-1": {
            "title": "Back rank combinations - Tukmakov vs Kochiev 1978",
            "fen": "3r2k1/p4ppp/n3q3/8/2Q5/5BP1/P2rPP1P/2R2RK1 b - - 0 1",
            "to_move": "Black",
            "source": "V. Tukmakov – A. Kochiev, Ashkhabad 1978",
            "caption": "Deflection and the Double Attack"
        },
        "3-2": {
            "title": "Back rank combinations - Sliwa vs Stoltz 1953",
            "fen": "6k1/1p3ppp/1PbNp3/3rP1q1/2Q5/8/5PPP/1R4K1 w - - 0 1",
            "to_move": "White",
            "source": "B. Sliwa – G. Stoltz, Bucharest 1953",
            "caption": "Combination Involving Promotion"
        },
        "3-3": {
            "title": "Back rank combinations - Typical Mating Combination",
            "fen": "5bk1/1B3p1p/Q4qp1/8/2P5/8/1r3PPP/5RK1 b - - 0 1",
            "to_move": "Black",
            "source": "Typical mating combination",
            "caption": "Sacrifice on f2 and Mating Net"
        },
        "3-4": {
            "title": "Back rank combinations - Alekhine vs Popp 1939",
            "fen": "3r3k/3P1ppp/p3q3/1pR1P3/2p5/Q5PP/P4P1K/8 w - - 0 1",
            "to_move": "White",
            "source": "A. Alekhine – J.G. Popp, Trinidad 1939",
            "caption": "A Far-Advanced Passed Pawn"
        },
        "3-5": {
            "title": "Back rank combinations - Minic vs Honfi 1966",
            "fen": "r2r2k1/2q2ppp/8/pp1RP3/8/1pP1Q3/1P3PPP/3R2K1 w - - 0 1",
            "to_move": "White",
            "source": "D. Minic – K. Honfi, Vrnjacka Banja 1966",
            "caption": "Queen Sacrifice to Deflect Back-Rank Defender"
        },
        "3-6": {
            "title": "Back rank combinations - Mikenas vs Bronstein 1965",
            "fen": "r3r1k1/1p1b1pp1/1p5p/3Pq3/1R6/P2Q1B2/1P4PP/R6K b - - 0 1",
            "to_move": "Black",
            "source": "V. Mikenas – D. Bronstein, Tallinn 1965",
            "caption": "Deflection Like a Bolt from the Blue"
        },
    }

    # 12 Book Exercises (with points)
    book_exercises_data = [
        ("ex3-1", "r2r2k1/5ppp/p5q1/4Q1b1/R1B5/8/1P3PPP/4R1K1 w - - 0 1", "White", "V. Jansa – Jongsma, Budva 1963", "Exercise 3-1 (*)", 1),
        ("ex3-2", "5rk1/5ppp/8/8/8/4PQ2/r1q2PPP/RR4K1 b - - 0 1", "Black", "N.N. – N.N.", "Exercise 3-2 (*)", 1),
        ("ex3-3", "2q3k1/p4p1p/4p1p1/4N3/1Q1PR3/8/2r2PPP/6K1 b - - 0 1", "Black", "Novichkov – Luzganov 1963", "Exercise 3-3 (*)", 1),
        ("ex3-4", "2r2r2/pp3qk1/6p1/3PP1Bp/4R3/4Q3/PP4PP/7K b - - 0 1", "Black", "Engelgard – Schulze 1958", "Exercise 3-4 (*)", 1),
        ("ex3-5", "3rRr1k/pp4pp/2p1Q3/8/P7/2P5/1P3qPP/4R2K b - - 0 1", "Black", "N.N. – K. Richter 1957", "Exercise 3-5 (**)", 2),
        ("ex3-6", "5r1k/4R1pp/2rQ4/5pq1/8/4PP2/6PP/3R2K1 w - - 0 1", "White", "P. Frydman – T. Regedzinski, Lodz 1938", "Exercise 3-6 (*)", 1),
        ("ex3-7", "k2rr3/ppq3p1/5p2/4p2Q/2n4P/2PR2P1/PPBR1P2/2K5 w - - 0 1", "White", "P. Keres – P. Troeger, Hamburg 1960", "Exercise 3-7 (**)", 2),
        ("ex3-8", "1k6/ppp3qp/3p2p1/4p1B1/2P1p3/1P4Q1/n3r1PP/5R1K w - - 0 1", "White", "Streck – Barash 1912", "Exercise 3-8 (**)", 2),
        ("ex3-9", "3Rn1k1/1b3ppp/p1p5/4q3/2B1n3/P6P/2Q2PP1/6K1 w - - 0 1", "White", "B. Malich – J. Kort, Amsterdam 1971", "Exercise 3-9 (**)", 2),
        ("ex3-10", "1r4k1/p4ppp/5q2/2R5/8/r3P3/3Q1PPP/3R2K1 w - - 0 1", "White", "Game 1963", "Exercise 3-10 (**)", 2),
        ("ex3-11", "3q2k1/1br2ppp/8/1Pp1R3/8/2Q3PB/5P1P/6K1 w - - 0 1", "White", "B. Ivkov – E. Eliskases, Munich 1958", "Exercise 3-11 (**)", 2),
        ("ex3-12", "7k/p2r1ppp/1pQ2bq1/2pB4/2P1P3/2BR2Pb/5P1P/6K1 w - - 0 1", "White", "P. Keres – G. Levenfish, Leningrad 1947", "Exercise 3-12 (**)", 2),
    ]

    for ex_id, fen, to_move, src, cap, pts in book_exercises_data:
        diagrams[ex_id] = {
            "title": f"Back rank combinations - {cap}",
            "fen": fen,
            "to_move": to_move,
            "source": src,
            "caption": cap,
            "points": pts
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
            "caption": f"Lichess #{p['id']} ({p['rating']})",
            "rating": p["rating"],
            "stars": p.get("stars", "")
        }

    # Save diagrams.json
    with open(os.path.join(ch_dir, "diagrams.json"), "w", encoding="utf-8") as f:
        json.dump(diagrams, f, indent=2)

    config_path = "templates/config.json"
    with open(config_path, "r", encoding="utf-8") as f:
        config = json.load(f)

    print(f"Rendering {len(diagrams)} board diagrams for Chapter 03...")
    for diag_id, d in diagrams.items():
        fen = d["fen"]
        out_img = os.path.join(build_dir, f"{diag_id}.png")
        create_board(fen, out_img, config)
    print(f"Rendered all {len(diagrams)} boards into {build_dir}")

if __name__ == '__main__':
    main()
