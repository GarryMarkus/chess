import os
import json
import sys
import chess

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_boards import create_board

def build_ch23():
    ch_dir = "chapters/yusupov_fundamentals_1/Chapter23_Smothered_mate"
    build_dir = os.path.join(ch_dir, "build", "diagrams")
    os.makedirs(build_dir, exist_ok=True)

    diagrams = {
        "23-1": {
            "title": "Chapter 23: Smothered Mate - Lucena 1497",
            "fen": "rr4k1/6pp/2Q5/3KN3/q7/8/8/8 w - - 0 1",
            "to_move": "White",
            "source": "Lucena, 1497",
            "caption": "The Classic Smothered Mate"
        },
        "23-2": {
            "title": "Chapter 23: Smothered Mate - Giese vs Buescher 1990",
            "fen": "5r1k/q2bpQbp/3p2p1/6N1/2B5/P6P/5PP1/2R3K1 w - - 0 1",
            "to_move": "White",
            "source": "F. Giese – A. Buescher, Bremen 1990",
            "caption": "Decoy Queen Sacrifice on g8"
        },
        "23-3": {
            "title": "Chapter 23: Smothered Mate - Greco 1620",
            "fen": "rn1k1b2/pppb2p1/8/3Q1P2/6n1/5Nq1/PPPPB3/RNBK4 b - - 0 1",
            "to_move": "Black",
            "source": "N.N. – G. Greco, Europe 1620",
            "caption": "Smothered Mate in the Centre"
        },
        "23-4": {
            "title": "Chapter 23: Smothered Mate - Morphy 1859",
            "fen": "r1k4r/ppp1bq1p/2n1N3/6B1/3p2Q1/8/PPP2PPP/R5K1 w - - 0 1",
            "to_move": "White",
            "source": "P. Morphy – N.N., Paris 1859",
            "caption": "Smothered Mate on the Queenside"
        },
        "23-5": {
            "title": "Chapter 23: Smothered Mate - Tal vs Portisch 1976",
            "fen": "1nq1r2k/5Qpp/pn2Pb2/1p3NN1/2p3PP/1P6/P4PK1/3R4 w - - 0 1",
            "to_move": "White",
            "source": "M. Tal – L. Portisch, Biel 1976",
            "caption": "Preparation of Smothered Mate"
        },
        "23-6": {
            "title": "Chapter 23: Smothered Mate - Dragunov vs Odrukovskij 1961 (1)",
            "fen": "r1b1rbk1/pp1n1ppp/5p2/q1p2N2/3P4/2PB1Q2/PP3PPP/R1B2RK1 w - - 0 1",
            "to_move": "White",
            "source": "Dragunov – Odrukovskij, Donetsk 1961",
            "caption": "Opening Up the Kingside"
        },
        "23-7": {
            "title": "Chapter 23: Smothered Mate - Dragunov vs Odrukovskij 1961 (2)",
            "fen": "r1bqr2k/pp1n1Qpp/3b1p1N/8/1p1P4/2PB4/P4PPP/R1B2RK1 w - - 3 5",
            "to_move": "White",
            "source": "Dragunov – Odrukovskij, Donetsk 1961",
            "caption": "The Classic Decoy on g8"
        },
        "23-8": {
            "title": "Chapter 23: Smothered Mate - Alekhine 1933",
            "fen": "r2br2k/pbqn2p1/1p2Qn1p/2p5/3P1P1N/P1PB4/1P1B2PP/3R1RK1 w - - 0 1",
            "to_move": "White",
            "source": "A. Alekhine – N.N., Pressburg 1933",
            "caption": "Partially Hemmed-in King"
        },
        "23-9": {
            "title": "Chapter 23: Smothered Mate - Chennikov vs Radchenko 1960",
            "fen": "r3k2r/p1p3pp/3b4/1p2N3/2PP1n2/1B3P1q/PP2nR1P/RNB1Q2K b kq - 0 1",
            "to_move": "Black",
            "source": "Chennikov – Radchenko, Krasnodar 1960",
            "caption": "Knight Controlling f1 and h1"
        },
        "23-10": {
            "title": "Chapter 23: Smothered Mate - Kandolin vs Ojanen 1962",
            "fen": "r2q1rk1/pb2bppp/4pn2/1p4B1/2pnP3/6N1/PPPN2PP/R1Q1RBK1 b - - 0 1",
            "to_move": "Black",
            "source": "Kandolin – K. Ojanen, Helsinki 1962",
            "caption": "Knight + Queen Battery"
        },
        "23-11": {
            "title": "Chapter 23: Smothered Mate - Bernstein vs Metger 1907",
            "fen": "r6k/ppRrb1pp/5p2/nP2p3/4N3/P2P1NPq/Q3PP1P/5RK1 w - - 0 1",
            "to_move": "White",
            "source": "O. Bernstein – J. Metger, Ostend 1907",
            "caption": "Threat of Discovered Check and Smothered Mate"
        },
        "23-12": {
            "title": "Chapter 23: Smothered Mate - Lone Knight Endgame",
            "fen": "8/8/8/8/8/4N2p/5K1k/8 w - - 0 1",
            "to_move": "White",
            "source": "Theoretical Endgame",
            "caption": "Lone Knight Smothered Mate"
        }
    }

    # 12 Book Exercises
    ex_fens = [
        ("ex23-1", "4nrkn/r2q1p1p/3p2pQ/NppPpN1P/1P2P3/2P3P1/5P2/R3K2R w KQ - 0 1", "White", "M. Taimanov – Jakobsen, 1967", "Exercise 23-1"),
        ("ex23-2", "r5k1/p1q2pp1/2p4p/7n/1PPP2N1/3QBN2/P3n1P1/R6K b - - 0 1", "Black", "Pilar – Kvicala, 1899", "Exercise 23-2"),
        ("ex23-3", "2r2r2/ppk3pp/3NQ1p1/4p3/n7/8/2PP2q1/2KR4 w - - 0 1", "White", "F. Kohnlein, 1914", "Exercise 23-3"),
        ("ex23-4", "r4k1r/p1p2ppp/1bN1bq2/8/Q3P3/2P5/P4PPP/RN3RK1 w - - 0 1", "White", "P. Morphy – Bryan, 1859", "Exercise 23-4"),
        ("ex23-5", "6rk/p2b4/3p1Nqp/2pPpn2/P1P4p/5P1P/Q2B1NP1/6RK b - - 0 1", "Black", "Fedder – H. Westerinen, 1978", "Exercise 23-5"),
        ("ex23-6", "1kr5/p1pR4/2P3pp/5p2/1N6/KP2p2P/2P2r2/8 w - - 0 1", "White", "D. Janowski – N.N., 1900", "Exercise 23-6"),
        ("ex23-7", "2r4k/5Rbp/2rNQ1p1/p6q/Pp4n1/1B6/4KP2/3R4 w - - 0 1", "White", "Nikolov – Slavcev, 1963", "Exercise 23-7"),
        ("ex23-8", "k4q2/n7/B1b5/2N5/8/6Q1/8/6K1 w - - 0 1", "White", "A. Seletsky, 1933", "Exercise 23-8"),
        ("ex23-9", "5rk1/p1p3pp/4P3/4N3/2pq4/5Q2/P4P1P/6K1 w - - 0 1", "White", "Oltschewski – Tschernik, 1979", "Exercise 23-9"),
        ("ex23-10", "3rr1k1/1pp3pp/5q2/p1b1n3/2P5/1P1b1NP1/R2N1PBP/Q3R1K1 b - - 0 1", "Black", "Scheschukov – Garmaschev, 1979", "Exercise 23-10"),
        ("ex23-11", "8/8/8/8/8/p2N4/k7/2K5 w - - 0 1", "White", "A. Salvio, 1792", "Exercise 23-11"),
        ("ex23-12", "8/8/8/8/8/7p/N4K1k/8 w - - 0 1", "White", "D. Ponziani, 1792", "Exercise 23-12"),
    ]

    for d_id, fen, to_move, src, cap in ex_fens:
        diagrams[d_id] = {
            "title": f"Chapter 23: Smothered Mate - {cap}",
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

    print(f"Rendering {len(diagrams)} board diagrams for Chapter 23...")
    for d_id, data in diagrams.items():
        out_png = os.path.join(build_dir, f"{d_id}.png")
        create_board(data["fen"], out_png, config)
    print("Chapter 23 diagrams rendered successfully!")

def build_ch24():
    ch_dir = "chapters/yusupov_fundamentals_1/Chapter24_Gambits"
    build_dir = os.path.join(ch_dir, "build", "diagrams")
    os.makedirs(build_dir, exist_ok=True)

    diagrams = {
        "24-1": {
            "title": "Chapter 24: Gambits - Neishtadt 1950 (1)",
            "fen": "rnbqkb1r/pppp1ppp/5n2/4p3/2BPP3/8/PPP2PPP/RNBQK1NR b KQkq - 1 3",
            "to_move": "Black",
            "source": "Y. Neishtadt – N.N., 1950",
            "caption": "Thematic Centre Gambit 3.d4"
        },
        "24-2": {
            "title": "Chapter 24: Gambits - Neishtadt 1950 (2)",
            "fen": "rnbqk2r/ppppbppp/5n2/6B1/2BQ4/2N2N2/PPP2PPP/R3K2R b KQkq - 5 7",
            "to_move": "Black",
            "source": "Y. Neishtadt – N.N., 1950",
            "caption": "White Rapid Development"
        },
        "24-3": {
            "title": "Chapter 24: Gambits - Neishtadt 1950 (3)",
            "fen": "r1bq1rk1/ppp1bpp1/2np1n1p/6B1/7Q/2NB1N2/PPP2PPP/2KR3R w - - 0 11",
            "to_move": "White",
            "source": "Y. Neishtadt – N.N., 1950",
            "caption": "Provoking a Kingside Weakness"
        },
        "24-4": {
            "title": "Chapter 24: Gambits - Neishtadt 1950 (4)",
            "fen": "r2q1rk1/ppp1bp2/3p1nbQ/6N1/8/2N3R1/PPP2PPP/2K4R w - - 4 16",
            "to_move": "White",
            "source": "Y. Neishtadt – N.N., 1950",
            "caption": "Decisive Knight Breakthrough 16.Ne6!"
        },
        "24-5": {
            "title": "Chapter 24: Gambits - Spielmann vs Alekhine 1912 (1)",
            "fen": "rnbqk2r/ppp2ppp/3p1n2/2b5/2BpP3/2P2N2/PP3PPP/RNBQ1RK1 b kq - 0 6",
            "to_move": "Black",
            "source": "R. Spielmann – A. Alekhine, 1912",
            "caption": "Gambit Pawn Offer 6.c3"
        },
        "24-6": {
            "title": "Chapter 24: Gambits - Spielmann vs Alekhine 1912 (2)",
            "fen": "r1bqk2r/ppp2ppp/1b1p1n2/nP2P3/2B5/2PQ1N2/P4PPP/RNB2RK1 b kq - 0 10",
            "to_move": "Black",
            "source": "R. Spielmann – A. Alekhine, 1912",
            "caption": "Aggressive Thrust 10.e5"
        },
        "24-7": {
            "title": "Chapter 24: Gambits - Spielmann vs Alekhine 1912 (3)",
            "fen": "r1b2r2/ppp1k1pp/5n2/1Pb1N1B1/2B1p3/2P5/P4PPP/R4RK1 b - - 3 17",
            "to_move": "Black",
            "source": "R. Spielmann – A. Alekhine, 1912",
            "caption": "Active Defence by Black"
        },
        "24-8": {
            "title": "Chapter 24: Gambits - Spielmann vs Alekhine 1912 (4)",
            "fen": "r4r2/ppp1k1pp/3bbn2/1P2N1B1/2B1pPP1/2P5/P6P/R3R1K1 b - - 3 20",
            "to_move": "Black",
            "source": "R. Spielmann – A. Alekhine, 1912",
            "caption": "Surprise Counterthrust 20...e3!"
        },
        "24-9": {
            "title": "Chapter 24: Gambits - Spielmann vs Alekhine 1912 (5)",
            "fen": "r4r2/ppp1k1pp/3bbn2/1P2N1B1/5PP1/2PBp3/P6P/R3R1K1 b - - 2 21",
            "to_move": "Black",
            "source": "R. Spielmann – A. Alekhine, 1912",
            "caption": "Black Seizes the Initiative"
        }
    }

    # 12 Book Exercises
    ex_fens = [
        ("ex24-1", "r1bqk2r/pppp1ppp/2n2n2/2b1P3/2Bp4/5N2/PPP2PPP/RNBQ1RK1 b kq - 0 6", "Black", "Finn – Newgent, 1980", "Exercise 24-1"),
        ("ex24-2", "r4bkr/ppp3pp/8/3qn1N1/2pp2P1/8/PPP2P1P/R1BQR1K1 w - - 0 1", "White", "A. Denker – I. Avram, 1940", "Exercise 24-2"),
        ("ex24-3", "r4bkr/pppq2pp/2n1R3/6N1/2pp2P1/5Q2/PPP2P1P/R1B3K1 w - - 0 1", "White", "Finn – Newgent, 1980", "Exercise 24-3"),
        ("ex24-4", "r1b3rk/pp1R1Q1p/2p2p2/5q2/4R3/bPp2N2/P1P2PPP/1K6 w - - 0 21", "White", "B. Avrukh – A. Skripchenko, 2001", "Exercise 24-4"),
        ("ex24-5", "r1b1kb1r/ppp2ppp/2n5/3q4/3pn3/5N2/PPP2PPP/RNBQR1K1 w kq - 0 8", "White", "M. Euwe – R. Reti, 1920", "Exercise 24-5"),
        ("ex24-6", "Q7/ppp2kpp/3b4/8/4RP1q/7b/PPP3PP/3R2K1 b - - 0 1", "Black", "M. Euwe – R. Reti, 1920", "Exercise 24-6"),
        ("ex24-7", "2kr3r/ppp3pp/2nbR3/7q/3p4/5N2/PPPBQPPP/R5K1 b - - 4 14", "Black", "J. Martinez Galan – N. Garcia Vicente, 1994", "Exercise 24-7"),
        ("ex24-8", "2k1r2r/ppp3pp/2nbR3/q5B1/3p4/5N2/PPP1QPPP/R5K1 b - - 4 14", "Black", "V. Antoshin – A. Khasin, 1955", "Exercise 24-8"),
        ("ex24-9", "r4rk1/pp1qbppp/2p1b3/8/Q2P1B2/2N5/PP3PPP/R3R1K1 w - - 4 17", "White", "R. Greger – P. Nielsen, 1991", "Exercise 24-9"),
        ("ex24-10", "r3k2r/ppp2ppp/q1n1b3/6B1/3NN3/1P6/P1P2PPP/R2Qb1K1 w kq - 0 13", "White", "P. Romanovsky – A. Rabinovich, 1920", "Exercise 24-10"),
        ("ex24-11", "r4k1r/ppp3pp/2n1Q3/6B1/8/1P4K1/P1P3PP/8 w - - 0 1", "White", "P. Romanovsky – A. Rabinovich, 1920", "Exercise 24-11"),
        ("ex24-12", "5k1r/ppp1r1pp/4Q3/8/8/1P4K1/P1P3PP/8 w - - 0 1", "White", "P. Romanovsky – A. Rabinovich, 1920", "Exercise 24-12"),
    ]

    for d_id, fen, to_move, src, cap in ex_fens:
        diagrams[d_id] = {
            "title": f"Chapter 24: Gambits - {cap}",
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

    print(f"Rendering {len(diagrams)} board diagrams for Chapter 24...")
    for d_id, data in diagrams.items():
        out_png = os.path.join(build_dir, f"{d_id}.png")
        create_board(data["fen"], out_png, config)
    print("Chapter 24 diagrams rendered successfully!")

if __name__ == "__main__":
    build_ch23()
    build_ch24()
