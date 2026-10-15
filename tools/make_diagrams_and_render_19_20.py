import os
import json
import sys
import chess

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_boards import create_board

def build_ch19():
    ch_dir = "chapters/yusupov_fundamentals_1/Chapter19_Combinations_involving_promotion"
    build_dir = os.path.join(ch_dir, "build", "diagrams")
    os.makedirs(build_dir, exist_ok=True)

    diagrams = {
        "19-1": {
            "title": "Chapter 19: Combinations Involving Promotion - Cozio 1766 (Example 1)",
            "fen": "8/ppp5/8/PPP5/8/6k1/8/6K1 w - - 0 1",
            "to_move": "White",
            "source": "Cozio 1766",
            "caption": "Pawn Breakthrough"
        },
        "19-2": {
            "title": "Chapter 19: Combinations Involving Promotion - Cozio 1766 (Example 2)",
            "fen": "8/8/1pp5/8/P1P5/5k2/8/5K2 w - - 0 1",
            "to_move": "White",
            "source": "Cozio 1766",
            "caption": "Pawn Breakthrough with Deflection"
        },
        "19-3": {
            "title": "Chapter 19: Combinations Involving Promotion - Sveshnikov vs Levchenkov 1988 (Example 3)",
            "fen": "2n5/p4ppp/P1Nkp3/1P6/1K6/8/5PPP/8 w - - 0 1",
            "to_move": "White",
            "source": "E. Sveshnikov – V. Levchenkov, Kiev 1988",
            "caption": "Piece Sacrifice for Breakthrough"
        },
        "19-4": {
            "title": "Chapter 19: Combinations Involving Promotion - Capablanca vs Villegas 1914 (Example 4)",
            "fen": "8/p1q2pkp/2Pr2p1/8/P3Q3/6P1/5P1P/2R3K1 w - - 0 1",
            "to_move": "White",
            "source": "J. Capablanca – B. Villegas, Buenos Aires 1914",
            "caption": "Queen Sacrifice / Deflection"
        },
        "19-5": {
            "title": "Chapter 19: Combinations Involving Promotion - Natopov vs Rasdobarin 1969 (Example 5)",
            "fen": "r1b1k2r/ppp2p1p/3b4/8/4P1p1/2N3p1/PPP1K2P/R1BQ1BNR b kq - 1 8",
            "to_move": "Black",
            "source": "Natopov – Rasdobarin, Krasnoyarsk 1969",
            "caption": "Double Attack on Knight & Queening Square"
        },
        "19-6": {
            "title": "Chapter 19: Combinations Involving Promotion - Horvath vs Hicker 1997 (Example 6)",
            "fen": "rn2kb1r/pp2pppp/2p5/3P1b2/3P4/1P3N2/1P3PPP/R1B1KB1R w KQkq - 0 7",
            "to_move": "White",
            "source": "P. Horvath – H. Hicker, Finkenstein 1997",
            "caption": "Pawn Rampage to 7th Rank"
        },
        "19-7": {
            "title": "Chapter 19: Combinations Involving Promotion - Abrahams vs Winter 1946 (Example 7)",
            "fen": "4r3/pp6/3P2n1/3Q1bk1/4r3/2P5/P1P2PP1/5K1R w - - 0 1",
            "to_move": "White",
            "source": "Abrahams – Winter, London 1946",
            "caption": "Deflecting the Back-Rank Defender"
        },
        "19-8": {
            "title": "Chapter 19: Combinations Involving Promotion - Fleischmann vs N.N. 1930 (Example 8)",
            "fen": "4r1k1/3qP2p/p5p1/1p2Q3/2p5/8/6PP/5R1K w - - 0 1",
            "to_move": "White",
            "source": "Fleischmann – N.N., Bamberg 1930",
            "caption": "Decoy Sacrifice for Promotion"
        },
        "19-9": {
            "title": "Chapter 19: Combinations Involving Promotion - Everz vs Kiffmeyer 1964 (Example 9)",
            "fen": "8/pp3p2/5p2/5p1P/1P1bk3/P5B1/2K5/8 w - - 0 1",
            "to_move": "White",
            "source": "Everz – C. Kiffmeyer, West Germany 1964",
            "caption": "Blockading Bishop Sacrifice"
        },
        "19-10": {
            "title": "Chapter 19: Combinations Involving Promotion - Skuratow vs Schwedtchikow 1972 (Example 10)",
            "fen": "7k/pp2n3/4PP1r/2p3R1/3p4/P7/1PP4P/7K w - - 0 1",
            "to_move": "White",
            "source": "Skuratow – Schwedtchikow, USSR 1972",
            "caption": "Blocking the Defense File"
        },
        "19-11": {
            "title": "Chapter 19: Combinations Involving Promotion - Gleizerov vs Korneev 2000 (Example 11)",
            "fen": "6k1/1p1b1pp1/p2N4/PPnP4/8/7P/6BK/8 w - - 0 1",
            "to_move": "White",
            "source": "E. Gleizerov – O. Korneev, Malaga 2000",
            "caption": "Knight vs Rook Pawn Elimination"
        },
        # Exercises
        "ex19-1": {
            "title": "Chapter 19: Combinations Involving Promotion - Exercise 1",
            "fen": "6k1/1p3p2/p2prPq1/8/7p/2Q5/PP3RP1/6K1 w - - 0 1",
            "to_move": "White",
            "source": "B. Spassky – B. Larsen, Palma de Mallorca 1969",
            "caption": "Exercise 19-1"
        },
        "ex19-2": {
            "title": "Chapter 19: Combinations Involving Promotion - Exercise 2",
            "fen": "4r2k/8/p6p/2P5/PR6/3N1p2/1p5P/1n5K b - - 0 1",
            "to_move": "Black",
            "source": "U. Bönsch – L. Psakhis, Trnava 1988",
            "caption": "Exercise 19-2"
        },
        "ex19-3": {
            "title": "Chapter 19: Combinations Involving Promotion - Exercise 3",
            "fen": "1r3k2/3p1ppp/RP2p3/8/1PR5/6P1/3rPP1P/6K1 w - - 0 1",
            "to_move": "White",
            "source": "M. Dlugy – P. Popovic, Paris 1987",
            "caption": "Exercise 19-3"
        },
        "ex19-4": {
            "title": "Chapter 19: Combinations Involving Promotion - Exercise 4",
            "fen": "2r2rk1/p1N2p1p/2P1p1p1/1Pp3q1/3b4/5Q2/P1P3PP/4RR1K w - - 0 1",
            "to_move": "White",
            "source": "A. Kapengut – M. Shereshevsky, USSR 1969",
            "caption": "Exercise 19-4"
        },
        "ex19-5": {
            "title": "Chapter 19: Combinations Involving Promotion - Exercise 5",
            "fen": "7r/1pR5/6k1/3p4/p5n1/4P1p1/PPP3P1/5RK1 b - - 0 1",
            "to_move": "Black",
            "source": "Madl – Johner, 1910",
            "caption": "Exercise 19-5"
        },
        "ex19-6": {
            "title": "Chapter 19: Combinations Involving Promotion - Exercise 6",
            "fen": "8/2n5/3p4/2kPp3/4Pp2/N1K2Pp1/6P1/8 b - - 0 1",
            "to_move": "Black",
            "source": "Scholz – Lorenz, 1964",
            "caption": "Exercise 19-6"
        },
        "ex19-7": {
            "title": "Chapter 19: Combinations Involving Promotion - Exercise 7",
            "fen": "1n6/R7/P1r2pk1/7p/8/5P2/7P/6K1 w - - 0 1",
            "to_move": "White",
            "source": "Heuäcker – N.N., Münster 1936",
            "caption": "Exercise 19-7"
        },
        "ex19-8": {
            "title": "Chapter 19: Combinations Involving Promotion - Exercise 8",
            "fen": "6k1/5pp1/8/B2n4/5P2/P4QPp/4K3/7q b - - 0 1",
            "to_move": "Black",
            "source": "A. Medina Garcia – M. Tal, Palma de Mallorca 1966",
            "caption": "Exercise 19-8"
        },
        "ex19-9": {
            "title": "Chapter 19: Combinations Involving Promotion - Exercise 9",
            "fen": "rkb4r/4Rp1p/p1PR1p1b/8/8/5N2/P4PPP/6K1 w - - 0 1",
            "to_move": "White",
            "source": "A. Sznapik – R. Bernard, Poznan 1971",
            "caption": "Exercise 19-9"
        },
        "ex19-10": {
            "title": "Chapter 19: Combinations Involving Promotion - Exercise 10",
            "fen": "8/8/3K1k2/5p1p/4p1p1/4P1P1/5PP1/8 b - - 0 1",
            "to_move": "Black",
            "source": "A. Pomar Salamanca – J. Cuadras, Olot 1974",
            "caption": "Exercise 19-10"
        },
        "ex19-11": {
            "title": "Chapter 19: Combinations Involving Promotion - Exercise 11",
            "fen": "8/2k5/6p1/3P1q2/6Bp/7P/5PN1/4K3 b - - 0 1",
            "to_move": "Black",
            "source": "Y. Balashov – A. Yusupov, Minsk 1982",
            "caption": "Exercise 19-11"
        },
        "ex19-12": {
            "title": "Chapter 19: Combinations Involving Promotion - Exercise 12",
            "fen": "5rk1/p5pp/8/8/2Pbp3/1P4P1/7P/4RN1K b - - 0 1",
            "to_move": "Black",
            "source": "Hahn – S. Tarrasch, Halle 1883",
            "caption": "Exercise 19-12"
        }
    }

    # Add lichess exercises
    lic_path = os.path.join(ch_dir, "lichess_exercises.json")
    with open(lic_path, "r", encoding="utf-8") as f:
        lichess = json.load(f)

    for idx, p in enumerate(lichess, 1):
        diagrams[f"lic-{idx}"] = {
            "title": f"Chapter 19: Combinations Involving Promotion - Lichess Exercise {idx:02d}",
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

    print(f"Rendering {len(diagrams)} boards for Chapter 19...")
    for name, data in diagrams.items():
        out_file = os.path.join(build_dir, f"{name}.png")
        create_board(data["fen"], out_file, config)

    print("Chapter 19 boards rendered successfully.")


def build_ch20():
    ch_dir = "chapters/yusupov_fundamentals_1/Chapter20_Weak_points"
    build_dir = os.path.join(ch_dir, "build", "diagrams")
    os.makedirs(build_dir, exist_ok=True)

    diagrams = {
        "20-1": {
            "title": "Chapter 20: Weak Points - Botvinnik vs Flohr 1936 (Example 1)",
            "fen": "4r1k1/pp1rq1pp/2p1p3/4Ppb1/P1PP4/1PNR1QP1/6KP/3R4 w - - 0 1",
            "to_move": "White",
            "source": "M. Botvinnik – S. Flohr, Moscow 1936",
            "caption": "Outpost on d6"
        },
        "20-2": {
            "title": "Chapter 20: Weak Points - Botvinnik vs Flohr 1936 (Example 1b)",
            "fen": "3brqk1/1p1r2pp/2p1p3/p1P1Pp2/P2P4/NP1R1QP1/6KP/3R4 w - - 4 1",
            "to_move": "White",
            "source": "M. Botvinnik – S. Flohr, Moscow 1936",
            "caption": "Knight Installed on d6"
        },
        "20-3": {
            "title": "Chapter 20: Weak Points - Botvinnik vs Flohr 1936 (Example 1c)",
            "fen": "q3r3/1p1r1kpp/2pPp3/2P2p2/PR1P4/4R1P1/4Q1KP/8 w - - 8 1",
            "to_move": "White",
            "source": "M. Botvinnik – S. Flohr, Moscow 1936",
            "caption": "Pressure on Weak Points"
        },
        "20-4": {
            "title": "Chapter 20: Weak Points - Lilienthal vs Keres 1941 (Example 2)",
            "fen": "1n3q2/p2p2kp/1p3pp1/3Pp3/4P1NP/1P3QP1/P4P2/6K1 w - - 0 1",
            "to_move": "White",
            "source": "A. Lilienthal – P. Keres 1941",
            "caption": "Provoking & Occupying Weak Squares"
        },
        "20-5": {
            "title": "Chapter 20: Weak Points - Tartakower vs Lasker 1909 (Example 3)",
            "fen": "3r2k1/p2r1pp1/7p/1p6/1P2qP2/PQ1n2P1/2R2B1P/5RK1 b - - 0 1",
            "to_move": "Black",
            "source": "S. Tartakower – Em. Lasker, St Petersburg 1909",
            "caption": "Complex of Weak Light Squares"
        },
        "20-6": {
            "title": "Chapter 20: Weak Points - Rubinstein vs Spielmann 1912 (Example 4)",
            "fen": "r1bqk2r/pp2npb1/3p2p1/2pP4/2P1BP1p/2N5/PP4PP/R1BQ1RK1 b kq - 0 1",
            "to_move": "Black",
            "source": "A. Rubinstein – R. Spielmann, Bad Pistyan 1912",
            "caption": "Exploiting the g3 Weakness"
        },
        "20-7": {
            "title": "Chapter 20: Weak Points - Rubinstein vs Spielmann 1912 (Example 4b)",
            "fen": "r3r3/pp3pk1/3p1bp1/2pP1q2/2P2P2/1PN2bPp/P4B1P/2R1RQK1 b - - 4 1",
            "to_move": "Black",
            "source": "A. Rubinstein – R. Spielmann, Bad Pistyan 1912",
            "caption": "Decisive Piece Infiltration"
        },
        "20-8": {
            "title": "Chapter 20: Weak Points - Botvinnik vs Donner 1963 (Example 5)",
            "fen": "r2q1rk1/pb1nbppp/1p2pn2/8/1P6/P4NP1/1B1NPPBP/R2Q1RK1 w - - 0 1",
            "to_move": "White",
            "source": "M. Botvinnik – J. Donner, Amsterdam 1963",
            "caption": "Exchanging Defenders of c6"
        },
        "20-9": {
            "title": "Chapter 20: Weak Points - Botvinnik vs Donner 1963 (Example 5b)",
            "fen": "r1r3k1/pq1nbppp/1p2pn2/8/1P1NP3/P4QP1/1B1N1PKP/R1R5 w - - 2 1",
            "to_move": "White",
            "source": "M. Botvinnik – J. Donner, Amsterdam 1963",
            "caption": "Dominating the c6-Square"
        },
        "20-10": {
            "title": "Chapter 20: Weak Points - Botvinnik vs Donner 1963 (Example 5c)",
            "fen": "r4bk1/1q1n1ppp/1pN1pn2/1P6/4P3/5QP1/1B1N1PKP/R7 w - - 2 1",
            "to_move": "White",
            "source": "M. Botvinnik – J. Donner, Amsterdam 1963",
            "caption": "Centralizing & Breaking In"
        },
        # Exercises
        "ex20-1": {
            "title": "Chapter 20: Weak Points - Exercise 1",
            "fen": "3k4/1b1nppbp/pp4p1/3N4/P1BPP1P1/3KB3/5P1P/8 w - - 0 1",
            "to_move": "White",
            "source": "A. Yusupov – A. Khalifman, Ubeda 1997",
            "caption": "Exercise 20-1"
        },
        "ex20-2": {
            "title": "Chapter 20: Weak Points - Exercise 2",
            "fen": "r5k1/pppb3p/2nqp1p1/1B1p4/3P1r2/2P2N1P/PP2QPPK/R4R2 w - - 0 1",
            "to_move": "White",
            "source": "T. Petrosian – A. Chistiakov, Riga 1954",
            "caption": "Exercise 20-2"
        },
        "ex20-3": {
            "title": "Chapter 20: Weak Points - Exercise 3",
            "fen": "r2r2k1/1q1nbppp/pp1pbn2/4p3/P3P3/2N1BP2/1PPQB1PP/R1NR2K1 w - - 0 1",
            "to_move": "White",
            "source": "E. Geller – J. Bolbochan, Stockholm 1962",
            "caption": "Exercise 20-3"
        },
        "ex20-4": {
            "title": "Chapter 20: Weak Points - Exercise 4",
            "fen": "r1b1r1k1/1pqn1pbp/p1p2np1/4p3/2P1P3/1NN1BP2/PP1Q2PP/1K1R1B1R w - - 0 1",
            "to_move": "White",
            "source": "E. Geller – I. Boleslavsky, Moscow 1952",
            "caption": "Exercise 20-4"
        },
        "ex20-5": {
            "title": "Chapter 20: Weak Points - Exercise 5",
            "fen": "5rk1/1p1q1pbp/3prBp1/p7/Pn1PP2Q/2N4P/1P4P1/3R1R1K w - - 0 1",
            "to_move": "White",
            "source": "A. Karpov – G. Kuzmin, Moscow 1973",
            "caption": "Exercise 20-5"
        },
        "ex20-6": {
            "title": "Chapter 20: Weak Points - Exercise 6",
            "fen": "6k1/2q2pp1/2p2n1p/p3p3/1pN1P3/1P1Q1P2/P1P3PP/6K1 w - - 0 1",
            "to_move": "White",
            "source": "A. Suetin – S. Furman, Leningrad 1963",
            "caption": "Exercise 20-6"
        },
        "ex20-7": {
            "title": "Chapter 20: Weak Points - Exercise 7",
            "fen": "r2r2k1/p2nqppp/1p2p3/3b4/1P6/2Q2NP1/P3PPBP/2RR2K1 w - - 0 1",
            "to_move": "White",
            "source": "R. Dautov – J. Polgar, Istanbul 2000",
            "caption": "Exercise 20-7"
        },
        "ex20-8": {
            "title": "Chapter 20: Weak Points - Exercise 8",
            "fen": "2kr3r/pp1qn1pp/4p3/n2pPpP1/b1pP4/P1P3P1/1P1NBPK1/R1B1Q2R b - - 0 1",
            "to_move": "Black",
            "source": "J. Nunn – D. King, Kilkenny 1997",
            "caption": "Exercise 20-8"
        },
        "ex20-9": {
            "title": "Chapter 20: Weak Points - Exercise 9",
            "fen": "1n3rk1/r4p1p/p2Npnp1/1p1b2N1/8/1P1BP3/P4PPP/2RR2K1 w - - 0 1",
            "to_move": "White",
            "source": "T. Petrosian – R. Byrne, Moscow 1975",
            "caption": "Exercise 20-9"
        },
        "ex20-10": {
            "title": "Chapter 20: Weak Points - Exercise 10",
            "fen": "3n4/6pp/1p1k1p2/1p6/p2PPN1P/P2K4/1P4P1/8 w - - 0 1",
            "to_move": "White",
            "source": "M. Botvinnik – P. Keres, Moscow 1948",
            "caption": "Exercise 20-10"
        },
        "ex20-11": {
            "title": "Chapter 20: Weak Points - Exercise 11",
            "fen": "1r6/p1r1k1p1/4p2p/N2p1p2/nPp5/2P1PP2/P1R2KPP/4R3 b - - 0 1",
            "to_move": "Black",
            "source": "M. Aaron – M. Botvinnik, Leipzig 1960",
            "caption": "Exercise 20-11"
        },
        "ex20-12": {
            "title": "Chapter 20: Weak Points - Exercise 12",
            "fen": "3B2k1/1p1b1p2/r5p1/1NpP1n1p/P1P3n1/R7/6PP/5BK1 w - - 0 1",
            "to_move": "White",
            "source": "V. Smyslov – G. Borisenko, Moscow 1961",
            "caption": "Exercise 20-12"
        }
    }

    # Add lichess exercises
    lic_path = os.path.join(ch_dir, "lichess_exercises.json")
    with open(lic_path, "r", encoding="utf-8") as f:
        lichess = json.load(f)

    for idx, p in enumerate(lichess, 1):
        diagrams[f"lic-{idx}"] = {
            "title": f"Chapter 20: Weak Points - Lichess Exercise {idx:02d}",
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

    print(f"Rendering {len(diagrams)} boards for Chapter 20...")
    for name, data in diagrams.items():
        out_file = os.path.join(build_dir, f"{name}.png")
        create_board(data["fen"], out_file, config)

    print("Chapter 20 boards rendered successfully.")

if __name__ == "__main__":
    build_ch19()
    build_ch20()
