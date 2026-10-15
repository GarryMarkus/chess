import os
import json
import sys
import chess

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_boards import create_board

def build_ch17():
    ch_dir = "chapters/yusupov_fundamentals_1/Chapter17_Stalemate_motifs"
    build_dir = os.path.join(ch_dir, "build", "diagrams")
    os.makedirs(build_dir, exist_ok=True)

    diagrams = {
        "17-1": {
            "title": "Chapter 17: Stalemate Motifs - Kosyrev 1978 (Example 1)",
            "fen": "3KQ3/8/1k2b3/4q3/8/8/8/8 w - - 0 1",
            "to_move": "White",
            "source": "V. Kosyrev 1978",
            "caption": "Queen Sacrifice for Stalemate"
        },
        "17-2": {
            "title": "Chapter 17: Stalemate Motifs - Rook Stalemate Defense (Example 2)",
            "fen": "8/8/8/8/8/k2q4/1R6/2K5 w - - 0 1",
            "to_move": "White",
            "source": "Theoretical Endgame",
            "caption": "Desperado Rook Checks"
        },
        "17-3": {
            "title": "Chapter 17: Stalemate Motifs - Chigorin vs Tarrasch 1905 (Example 3)",
            "fen": "8/6pp/5p2/5PP1/4k1KP/8/8/8 w - - 0 1",
            "to_move": "White",
            "source": "M. Chigorin – S. Tarrasch, Ostend 1905",
            "caption": "Pawn Ending Fortress & Stalemate"
        },
        "17-4": {
            "title": "Chapter 17: Stalemate Motifs - Selesniev 1930 (Example 4)",
            "fen": "8/p7/8/Pp6/4k3/2K5/8/8 w - - 0 1",
            "to_move": "White",
            "source": "A. Selesniev 1930",
            "caption": "Pawn Stalemate Trap"
        },
        "17-5": {
            "title": "Chapter 17: Stalemate Motifs - Hübner vs Adorjan 1980 (Example 5)",
            "fen": "8/p7/1p3k2/1P4RK/7p/2r4P/8/8 b - - 0 1",
            "to_move": "Black",
            "source": "R. Hübner – A. Adorjan, Bad Lauterberg 1980",
            "caption": "Endgame Stalemate Blunder"
        },
        "17-6": {
            "title": "Chapter 17: Stalemate Motifs - Schlechter vs Wolf 1906 (Example 6)",
            "fen": "8/8/8/8/1P4p1/r3k1P1/7P/1R4K1 b - - 0 1",
            "to_move": "Black",
            "source": "C. Schlechter – H. Wolf, Nuremberg 1906",
            "caption": "Desperado Rook Trap"
        },
        "17-7": {
            "title": "Chapter 17: Stalemate Motifs - Reti 1922 (Example 7)",
            "fen": "8/8/8/B1p5/2K5/k1N5/1p6/8 b - - 0 1",
            "to_move": "Black",
            "source": "R. Reti 1922",
            "caption": "Underpromotion Stalemate Trap"
        },
        "17-8": {
            "title": "Chapter 17: Stalemate Motifs - Nadareishvili 1973 (Example 8)",
            "fen": "8/8/1k6/pP6/K7/Pn6/3B4/2b5 w - - 0 1",
            "to_move": "White",
            "source": "G. Nadareishvili 1973",
            "caption": "Bishop Sacrifice Stalemate"
        },
        "17-9": {
            "title": "Chapter 17: Stalemate Motifs - Karaksoni vs Borbeli 1948 (Example 9)",
            "fen": "8/1Q6/4kpn1/5N2/3PP3/6P1/5PKP/4q3 b - - 0 1",
            "to_move": "Black",
            "source": "Karaksoni – Borbeli, Oradja 1948",
            "caption": "Middlegame Stalemate Sacrifices"
        },
        "17-10": {
            "title": "Chapter 17: Stalemate Motifs - Reefschläger vs Seppeur 1983 (Example 10)",
            "fen": "1Qq5/7k/3p1p1p/2rPpNpP/4P1P1/5P2/8/1R4K1 b - - 0 1",
            "to_move": "Black",
            "source": "H. Reefschläger – R. Seppeur, Bundesliga 1983",
            "caption": "Double Piece Sacrifice for Stalemate"
        },
        # Book exercises
        "ex17-1": {
            "title": "Chapter 17: Stalemate Motifs - Exercise 1",
            "fen": "6K1/3nkP2/8/5P2/8/2b5/8/8 w - - 0 1",
            "to_move": "White",
            "source": "R. Reti 1927",
            "caption": "Exercise 17-1"
        },
        "ex17-2": {
            "title": "Chapter 17: Stalemate Motifs - Exercise 2",
            "fen": "8/3N3p/8/b6K/4p3/7k/8/8 w - - 0 1",
            "to_move": "White",
            "source": "H. Rinck 1902",
            "caption": "Exercise 17-2"
        },
        "ex17-3": {
            "title": "Chapter 17: Stalemate Motifs - Exercise 3",
            "fen": "6bB/3P4/5K2/7k/8/8/8/7q w - - 0 1",
            "to_move": "White",
            "source": "V. Bron 1979",
            "caption": "Exercise 17-3"
        },
        "ex17-4": {
            "title": "Chapter 17: Stalemate Motifs - Exercise 4",
            "fen": "8/r4KP1/6Pk/8/8/8/8/8 w - - 0 1",
            "to_move": "White",
            "source": "Y. Afek 1983",
            "caption": "Exercise 17-4"
        },
        "ex17-5": {
            "title": "Chapter 17: Stalemate Motifs - Exercise 5",
            "fen": "8/8/3p4/7p/6pP/6K1/4P3/7k w - - 0 1",
            "to_move": "White",
            "source": "H. Rinck 1911",
            "caption": "Exercise 17-5"
        },
        "ex17-6": {
            "title": "Chapter 17: Stalemate Motifs - Exercise 6",
            "fen": "8/R4p2/3K3k/4PPp1/6P1/8/8/4r3 b - - 0 1",
            "to_move": "Black",
            "source": "Tomovic – Vidmar, Ljubljana 1945",
            "caption": "Exercise 17-6"
        },
        "ex17-7": {
            "title": "Chapter 17: Stalemate Motifs - Exercise 7",
            "fen": "1k6/2q2p2/1Q3p2/KP3P1p/P6P/8/8/8 b - - 0 1",
            "to_move": "Black",
            "source": "M. Chigorin – C. Schlechter, Ostend 1905",
            "caption": "Exercise 17-7"
        },
        "ex17-8": {
            "title": "Chapter 17: Stalemate Motifs - Exercise 8",
            "fen": "1R6/4Q1pk/2p5/5p1p/4pPqP/8/3r4/1R5K w - - 0 1",
            "to_move": "White",
            "source": "Stolberg – Pimenov, Rostov on Don 1941",
            "caption": "Exercise 17-8"
        },
        "ex17-9": {
            "title": "Chapter 17: Stalemate Motifs - Exercise 9",
            "fen": "2Q5/8/p3R3/P5pP/3p2P1/3k4/3q4/6K1 b - - 0 1",
            "to_move": "Black",
            "source": "V. Titenko – J. Murey, Moscow 1963",
            "caption": "Exercise 17-9"
        },
        "ex17-10": {
            "title": "Chapter 17: Stalemate Motifs - Exercise 10",
            "fen": "8/4R3/8/3k1p2/3np3/4K3/r5B1/8 w - - 0 1",
            "to_move": "White",
            "source": "G. Lisitsin – I. Bondarevsky, USSR Ch sf, Leningrad 1950",
            "caption": "Exercise 17-10"
        },
        "ex17-11": {
            "title": "Chapter 17: Stalemate Motifs - Exercise 11",
            "fen": "6k1/8/2q1n3/2p1BK1Q/p1Pp4/P2P4/1P6/8 b - - 0 1",
            "to_move": "Black",
            "source": "W. Pietzsch – R. Fuchs, Berlin 1963",
            "caption": "Exercise 17-11"
        },
        "ex17-12": {
            "title": "Chapter 17: Stalemate Motifs - Exercise 12",
            "fen": "8/8/2PQ4/4p2k/4P1qP/4Bp1n/8/5B1K b - - 0 1",
            "to_move": "Black",
            "source": "Rodriguez – Weisman, Bucharest 1974",
            "caption": "Exercise 17-12"
        }
    }

    # Add lichess exercises
    lic_path = os.path.join(ch_dir, "lichess_exercises.json")
    with open(lic_path, "r", encoding="utf-8") as f:
        lichess = json.load(f)

    for idx, p in enumerate(lichess, 1):
        diagrams[f"lic-{idx}"] = {
            "title": f"Chapter 17: Stalemate Motifs - Lichess Exercise {idx:02d}",
            "fen": p["fen"],
            "to_move": p["to_move"],
            "source": f"Rating {p['rating']}",
            "caption": f"Lichess #{p['id']} ({p['rating']})"
        }

    diag_path = os.path.join(ch_dir, "diagrams.json")
    with open(diag_path, "w", encoding="utf-8") as f:
        json.dump(diagrams, f, indent=2)

    config_path = "templates/config.json"
    with open(config_path, "r", encoding="utf-8") as f:
        config = json.load(f)

    print(f"Rendering {len(diagrams)} boards for Chapter 17...")
    for name, data in diagrams.items():
        out_file = os.path.join(build_dir, f"{name}.png")
        create_board(data["fen"], out_file, config)

    print("Chapter 17 boards rendered successfully.")


def build_ch18():
    ch_dir = "chapters/yusupov_fundamentals_1/Chapter18_Forced_variations"
    build_dir = os.path.join(ch_dir, "build", "diagrams")
    os.makedirs(build_dir, exist_ok=True)

    diagrams = {
        "18-1": {
            "title": "Chapter 18: Forced Variations - Grigoriev 1930 (Example 1)",
            "fen": "8/p2p4/8/8/8/k7/5P1P/7K w - - 0 1",
            "to_move": "White",
            "source": "N. Grigoriev 1930",
            "caption": "Forced Passed Pawn Race"
        },
        "18-2": {
            "title": "Chapter 18: Forced Variations - Grigoriev 1930 (Example 1 Cont.)",
            "fen": "8/p7/8/2k5/3p4/8/5P1P/7K w - - 0 5",
            "to_move": "White",
            "source": "N. Grigoriev 1930",
            "caption": "Decisive Breakthrough with 5.f6!"
        },
        "18-3": {
            "title": "Chapter 18: Forced Variations - Capablanca vs Yates 1924 (Example 2)",
            "fen": "8/3b2kp/4p1p1/pr1n4/N1N4P/1P4P1/1K3P2/3R4 w - - 0 1",
            "to_move": "White",
            "source": "J. Capablanca – F. Yates, New York 1924",
            "caption": "Forced Attack on a5-Pawn"
        },
        "18-4": {
            "title": "Chapter 18: Forced Variations - Euwe vs Alekhine 1934 (Example 3)",
            "fen": "r1b2rk1/2p1nppp/pp1q1n2/3p4/3P4/P1NBP3/1PQ1NPPP/R3K2R w KQ - 0 1",
            "to_move": "White",
            "source": "M. Euwe – A. Alekhine, Zürich 1934",
            "caption": "Forcing Central Pawn Break"
        },
        "18-5": {
            "title": "Chapter 18: Forced Variations - Larsen vs Yusupov 2003 (Example 4)",
            "fen": "3rr1k1/5p1p/1p4p1/8/1Pbp4/5BP1/4PP2/3RR1K1 b - - 0 1",
            "to_move": "Black",
            "source": "S. Larsen – Model Game, Copenhagen 2003",
            "caption": "Forced Liquidation to Won Endgame"
        },
        "18-6": {
            "title": "Chapter 18: Forced Variations - Hansen vs Yusupov 2003 (Example 5)",
            "fen": "6k1/6p1/1p2q2p/4P3/P2Qp3/1P2r2P/6P1/1KR5 b - - 0 1",
            "to_move": "Black",
            "source": "R. Hansen – Model Game, Copenhagen 2003",
            "caption": "Forcing King Hunt & Mating Net"
        },
        "18-7": {
            "title": "Chapter 18: Forced Variations - Chaplinsky vs Ustinov 1951 (Example 6)",
            "fen": "1r3k2/2q2b1p/5Qp1/1p2n3/p3P3/8/PPP3PP/1K1R1R2 w - - 0 1",
            "to_move": "White",
            "source": "Chaplinsky – Ustinov, Leningrad 1951",
            "caption": "Intermediate Check & Deflection"
        },
        "18-8": {
            "title": "Chapter 18: Forced Variations - Bogoljubow vs Spielmann 1927 (Example 7)",
            "fen": "5r1k/pp4pp/5r2/2b5/3qp3/1B4Q1/P3RPPP/5RK1 b - - 0 1",
            "to_move": "Black",
            "source": "E. Bogoljubow – R. Spielmann, Magdeburg 1927",
            "caption": "Decisive Forcing Rook Sacrifice"
        },
        "18-9": {
            "title": "Chapter 18: Forced Variations - Spielmann vs Grünfeld 1929 (Example 8)",
            "fen": "r4rk1/1q3ppp/p1b1p1n1/1p6/3BP2P/1BP1Q1P1/P4P2/R2R2K1 w - - 0 1",
            "to_move": "White",
            "source": "R. Spielmann – E. Grünfeld, Karlsbad 1929",
            "caption": "Pawn Storm & Decisive Bishop Sacrifice"
        },
        # Book exercises
        "ex18-1": {
            "title": "Chapter 18: Forced Variations - Exercise 1",
            "fen": "5rk1/1b3p1p/pp3p2/3n1N2/1P6/P1qB1PP1/3Q3P/4R1K1 w - - 0 1",
            "to_move": "White",
            "source": "R. Spielmann – S. Tartakower, Marienbad 1925",
            "caption": "Exercise 18-1"
        },
        "ex18-2": {
            "title": "Chapter 18: Forced Variations - Exercise 2",
            "fen": "2r1nrk1/p4p1p/1p2p1pQ/nPqbRN2/8/P2B4/1BP2PPP/6K1 w - - 0 1",
            "to_move": "White",
            "source": "Inspired by R. Spielmann – Gerlinger 1929",
            "caption": "Exercise 18-2"
        },
        "ex18-3": {
            "title": "Chapter 18: Forced Variations - Exercise 3",
            "fen": "1k1q1Q1r/1pp1n1pp/1P6/4p3/3p4/7P/6P1/R4RK1 w - - 0 1",
            "to_move": "White",
            "source": "Based on a game by P. Morphy",
            "caption": "Exercise 18-3"
        },
        "ex18-4": {
            "title": "Chapter 18: Forced Variations - Exercise 4",
            "fen": "4rr2/1ppb2k1/2q3p1/p7/3n4/1BP1B3/PP3PP1/2K4Q w - - 0 1",
            "to_move": "White",
            "source": "W. Steinitz – M. Chigorin 1892",
            "caption": "Exercise 18-4"
        },
        "ex18-5": {
            "title": "Chapter 18: Forced Variations - Exercise 5",
            "fen": "r3r1kb/5p1p/p1q3pB/1p1bP3/4N2Q/5N1P/PP3PP1/3R2K1 w - - 0 1",
            "to_move": "White",
            "source": "E. Vasiukov – H. Pfleger 1965",
            "caption": "Exercise 18-5"
        },
        "ex18-6": {
            "title": "Chapter 18: Forced Variations - Exercise 6",
            "fen": "r5k1/pppb1rpp/3p4/3P3q/3QN3/5P2/PB3P1P/R5RK b - - 0 1",
            "to_move": "Black",
            "source": "S. Winawer – M. Chigorin 1882",
            "caption": "Exercise 18-6"
        },
        "ex18-7": {
            "title": "Chapter 18: Forced Variations - Exercise 7",
            "fen": "1q4r1/p5pk/1p2r2p/3pNp1P/P2P4/1P4Q1/2P5/K5R1 w - - 0 1",
            "to_move": "White",
            "source": "Pavelchak – N.N., Berlin 1951",
            "caption": "Exercise 18-7"
        },
        "ex18-8": {
            "title": "Chapter 18: Forced Variations - Exercise 8",
            "fen": "8/5k2/4N3/8/8/2p2p1p/7P/7K w - - 0 1",
            "to_move": "White",
            "source": "H. Rinck 1904",
            "caption": "Exercise 18-8"
        },
        "ex18-9": {
            "title": "Chapter 18: Forced Variations - Exercise 9",
            "fen": "8/8/8/p2Pkp2/2K5/8/8/8 w - - 0 1",
            "to_move": "White",
            "source": "A. Selesniev 1927",
            "caption": "Exercise 18-9"
        },
        "ex18-10": {
            "title": "Chapter 18: Forced Variations - Exercise 10",
            "fen": "r1b1Q3/1p4pk/p3pr1p/8/P3pPB1/2b4R/1qP4P/6RK w - - 0 1",
            "to_move": "White",
            "source": "Inspired by Kruta – Basl 1962",
            "caption": "Exercise 18-10"
        },
        "ex18-11": {
            "title": "Chapter 18: Forced Variations - Exercise 11",
            "fen": "7k/1p3p2/1p4pp/r3P3/PQ4P1/3B1b1K/1P5P/6q1 w - - 0 1",
            "to_move": "White",
            "source": "Forintos – Tomovic, Budapest 1957",
            "caption": "Exercise 18-11"
        },
        "ex18-12": {
            "title": "Chapter 18: Forced Variations - Exercise 12",
            "fen": "1n1r1r1k/4qp1p/p3p1pb/2p1Pn2/2P3NN/2B3P1/P1Q2PBP/4R1K1 w - - 0 1",
            "to_move": "White",
            "source": "Model Game – A. Suetin 1980",
            "caption": "Exercise 18-12"
        }
    }

    # Add lichess exercises
    lic_path = os.path.join(ch_dir, "lichess_exercises.json")
    with open(lic_path, "r", encoding="utf-8") as f:
        lichess = json.load(f)

    for idx, p in enumerate(lichess, 1):
        diagrams[f"lic-{idx}"] = {
            "title": f"Chapter 18: Forced Variations - Lichess Exercise {idx:02d}",
            "fen": p["fen"],
            "to_move": p["to_move"],
            "source": f"Rating {p['rating']}",
            "caption": f"Lichess #{p['id']} ({p['rating']})"
        }

    diag_path = os.path.join(ch_dir, "diagrams.json")
    with open(diag_path, "w", encoding="utf-8") as f:
        json.dump(diagrams, f, indent=2)

    config_path = "templates/config.json"
    with open(config_path, "r", encoding="utf-8") as f:
        config = json.load(f)

    print(f"Rendering {len(diagrams)} boards for Chapter 18...")
    for name, data in diagrams.items():
        out_file = os.path.join(build_dir, f"{name}.png")
        create_board(data["fen"], out_file, config)

    print("Chapter 18 boards rendered successfully.")

if __name__ == "__main__":
    build_ch17()
    build_ch18()
