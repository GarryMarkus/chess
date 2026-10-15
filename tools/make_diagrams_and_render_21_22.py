import os
import json
import sys
import chess

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_boards import create_board

def build_ch21():
    ch_dir = "chapters/yusupov_fundamentals_1/Chapter21_Pawn_combinations"
    build_dir = os.path.join(ch_dir, "build", "diagrams")
    os.makedirs(build_dir, exist_ok=True)

    diagrams = {
        "21-1": {
            "title": "Chapter 21: Pawn Combinations - Em. Lasker 1900",
            "fen": "1k1r4/pP2q3/8/Q7/8/6bP/6P1/2R4K w - - 0 1",
            "to_move": "White",
            "source": "Em. Lasker, 1900",
            "caption": "Underpromotion to Knight Fork"
        },
        "21-2": {
            "title": "Chapter 21: Pawn Combinations - Richter vs N.N. 1930",
            "fen": "r1bn4/pp2k3/4P3/7K/3N4/PB6/1PP3r1/4R3 w - - 0 1",
            "to_move": "White",
            "source": "K. Richter – N.N., Berlin 1930",
            "caption": "Underpromotion Mate"
        },
        "21-3": {
            "title": "Chapter 21: Pawn Combinations - Two Connected Passed Pawns",
            "fen": "7k/8/8/8/1p6/r1p5/P1R5/5K2 b - - 0 1",
            "to_move": "Black",
            "source": "Theoretical Endgame",
            "caption": "Two Connected Passed Pawns on 6th/3rd Rank"
        },
        "21-4": {
            "title": "Chapter 21: Pawn Combinations - Kmoch vs Nimzowitsch 1927",
            "fen": "2b5/1r6/2kBp1p1/p2pP1P1/2pP4/1pP3K1/1R3P2/8 b - - 0 1",
            "to_move": "Black",
            "source": "H. Kmoch – A. Nimzowitsch, Bad Niendorf 1927",
            "caption": "The Pawn Phalanx Breakthrough"
        },
        "21-5": {
            "title": "Chapter 21: Pawn Combinations - Spielmann vs Cohn 1907",
            "fen": "r2q1rk1/ppp1bppp/2bp1n2/8/2BQPP2/2N1B2P/PPP3P1/R4RK1 b - - 0 1",
            "to_move": "Black",
            "source": "R. Spielmann – E. Cohn, Ostend 1907",
            "caption": "Central Exchanging Combination with Pawn Fork"
        },
        "21-6": {
            "title": "Chapter 21: Pawn Combinations - Tarrasch vs Lasker 1916",
            "fen": "r1bqkb1r/pppp1ppp/2n2n2/4p3/2B1P3/2N2N2/PPPP1PPP/R1BQK2R b KQkq - 4 4",
            "to_move": "Black",
            "source": "S. Tarrasch – Em. Lasker, Berlin 1916",
            "caption": "Pawn Fork in the Opening"
        },
        "21-7": {
            "title": "Chapter 21: Pawn Combinations - R. Skuja 1956",
            "fen": "8/5p2/8/5pPp/6kB/7p/5K1P/8 w - - 0 1",
            "to_move": "White",
            "source": "R. Skuja, 1956",
            "caption": "Pawn Checkmate / Zugzwang"
        },
        "21-8": {
            "title": "Chapter 21: Pawn Combinations - Moldojarov vs Samochanov 1974",
            "fen": "8/8/R7/pp5p/2bK3k/2P5/6P1/8 w - - 0 1",
            "to_move": "White",
            "source": "Moldojarov – Samochanov, Correspondence 1974",
            "caption": "Mating Net Completed by Pawn"
        },
        "ex21-1": {
            "title": "Exercise 21-1",
            "fen": "6r1/5p1p/5Kpk/6R1/7P/p7/6P1/8 w - - 0 1",
            "to_move": "White",
            "stars": r"\(\star\)",
            "caption": "Exercise 21-1"
        },
        "ex21-2": {
            "title": "Exercise 21-2",
            "fen": "8/8/8/6K1/2kp3P/2p5/2Pr4/2R5 b - - 0 1",
            "to_move": "Black",
            "stars": r"\(\star\)",
            "caption": "Exercise 21-2"
        },
        "ex21-3": {
            "title": "Exercise 21-3 - Woizechowski vs Sandler 1982",
            "fen": "8/2k5/8/8/R4b2/4p1p1/5rP1/4B1K1 b - - 0 1",
            "to_move": "Black",
            "stars": r"\(\star\)",
            "caption": "Exercise 21-3"
        },
        "ex21-4": {
            "title": "Exercise 21-4 - Stahlberg vs Menchik 1935",
            "fen": "2r3k1/5pp1/7p/b2q1p2/3P4/pRPQ2B1/P5PP/6K1 b - - 0 1",
            "to_move": "Black",
            "stars": r"\(\star\star\)",
            "caption": "Exercise 21-4"
        },
        "ex21-5": {
            "title": "Exercise 21-5 - Panov vs Taimanov 1952",
            "fen": "3r2k1/p6p/b2r2p1/2qPQp2/2P2P2/8/6BP/R4R1K w - - 0 1",
            "to_move": "White",
            "stars": r"\(\star\star\)",
            "caption": "Exercise 21-5"
        },
        "ex21-6": {
            "title": "Exercise 21-6 - Medina Garcia vs Mecking 1969",
            "fen": "5r1k/p6p/1p1p1qp1/2pQpr2/8/2PP2P1/PP2RPKP/5R2 b - - 0 1",
            "to_move": "Black",
            "stars": r"\(\star\star\star\)",
            "caption": "Exercise 21-6"
        },
        "ex21-7": {
            "title": "Exercise 21-7 - Csom vs Ghitescu 1970",
            "fen": "8/3P1pkp/2n2Np1/8/5b2/B6P/5PP1/6K1 w - - 0 1",
            "to_move": "White",
            "stars": r"\(\star\star\)",
            "caption": "Exercise 21-7"
        },
        "ex21-8": {
            "title": "Exercise 21-8 - Gulko vs Grigorian 1971",
            "fen": "4r1k1/4P1p1/7p/1pp1N3/7P/4q2n/P5Q1/5R1K w - - 0 1",
            "to_move": "White",
            "stars": r"\(\star\star\)",
            "caption": "Exercise 21-8"
        },
        "ex21-9": {
            "title": "Exercise 21-9 - Piotrowski vs Tannenberg 1926",
            "fen": "3Q4/p3b1k1/2p2rPp/2q5/4B3/P2P4/7P/6RK w - - 0 1",
            "to_move": "White",
            "stars": r"\(\star\)",
            "caption": "Exercise 21-9"
        },
        "ex21-10": {
            "title": "Exercise 21-10 - E. Melnichenko 1979",
            "fen": "8/5p2/8/5KPp/7k/7p/7P/8 w - - 0 1",
            "to_move": "White",
            "stars": r"\(\star\star\)",
            "caption": "Exercise 21-10"
        },
        "ex21-11": {
            "title": "Exercise 21-11 - Spielmann vs Forgacs 1907",
            "fen": "r1bq1rk1/ppp2pp1/1bnp1n1p/8/2BPP3/2N1BN1P/PP3PP1/R2Q1RK1 b - - 0 1",
            "to_move": "Black",
            "stars": r"\(\star\)",
            "caption": "Exercise 21-11"
        },
        "ex21-12": {
            "title": "Exercise 21-12 - Goljak vs Gajduk 1949",
            "fen": "1nk1r1r1/pp2n1pp/4p3/q2pPp1N/b1pP1P2/B1P2R2/2P1B1PP/R2Q2K1 w - - 0 1",
            "to_move": "White",
            "stars": r"\(\star\)",
            "caption": "Exercise 21-12"
        }
    }

    # Add Lichess exercises
    lic_path = os.path.join(ch_dir, "lichess_exercises.json")
    with open(lic_path, "r", encoding="utf-8") as f:
        lichess = json.load(f)

    for idx, p in enumerate(lichess, 1):
        diagrams[f"lic-{idx}"] = {
            "title": f"Lichess Exercise {idx}",
            "fen": p["fen"],
            "to_move": p["to_move"],
            "stars": p["stars"],
            "caption": f"Lichess Exercise {idx}"
        }

    with open(os.path.join(ch_dir, "diagrams.json"), "w", encoding="utf-8") as f:
        json.dump(diagrams, f, indent=2)

    config_path = "templates/config.json"
    with open(config_path, "r", encoding="utf-8") as f:
        config = json.load(f)

    # Render PNGs
    for name, data in diagrams.items():
        png_path = os.path.join(build_dir, f"{name}.png")
        create_board(data["fen"], png_path, config)
    print(f"Rendered {len(diagrams)} diagrams for Chapter 21.")


def build_ch22():
    ch_dir = "chapters/yusupov_fundamentals_1/Chapter22_The_wrong_bishop"
    build_dir = os.path.join(ch_dir, "build", "diagrams")
    os.makedirs(build_dir, exist_ok=True)

    diagrams = {
        "22-1": {
            "title": "Chapter 22: The Wrong Bishop - Fortress 1",
            "fen": "7k/8/8/6KP/4B3/8/8/8 w - - 0 1",
            "to_move": "White",
            "source": "Theoretical Endgame",
            "caption": "Fortress 1"
        },
        "22-2": {
            "title": "Chapter 22: The Wrong Bishop - Example 1",
            "fen": "5k2/8/7P/8/8/8/8/1B2K3 w - - 0 1",
            "to_move": "White",
            "source": "Theoretical Endgame",
            "caption": "Cutting Off from Saving Corner (Example 1)"
        },
        "22-3": {
            "title": "Chapter 22: The Wrong Bishop - Example 2",
            "fen": "8/8/5k1P/8/8/8/8/3BK3 w - - 0 1",
            "to_move": "White",
            "source": "Theoretical Endgame",
            "caption": "Cutting Off Along Diagonal (Example 2)"
        },
        "22-4": {
            "title": "Chapter 22: The Wrong Bishop - C. De Feijter 1940",
            "fen": "8/8/8/8/p7/k7/b2K4/8 w - - 0 1",
            "to_move": "White",
            "source": "C. De Feijter, 1940",
            "caption": "Mutual Zugzwang with Rook Pawn"
        },
        "22-5": {
            "title": "Chapter 22: The Wrong Bishop - Smith vs Campos 1972",
            "fen": "8/8/1r3kp1/4b3/8/6P1/2R3KP/8 b - - 0 1",
            "to_move": "Black",
            "source": "K. Smith – M. Campos, San Antonio 1972",
            "caption": "Transition to Wrong Bishop Endgame"
        },
        "22-6": {
            "title": "Chapter 22: The Wrong Bishop - Smith vs Campos (Analysis)",
            "fen": "8/8/5kp1/8/8/6P1/1b4KP/8 w - - 0 1",
            "to_move": "White",
            "source": "K. Smith – M. Campos (Analysis)",
            "caption": "Analysis after 3.h4? Kg7!"
        },
        "22-7": {
            "title": "Chapter 22: The Wrong Bishop - Smith vs Campos (Game)",
            "fen": "8/8/5kp1/8/8/5KP1/1b5P/8 b - - 2 1",
            "to_move": "Black",
            "source": "K. Smith – M. Campos (Game)",
            "caption": "Position after 3.Kf3 Kf5"
        },
        "22-8": {
            "title": "Chapter 22: The Wrong Bishop - Smith vs Campos (Mutual Zugzwang)",
            "fen": "8/8/8/5kp1/8/6PP/6K1/4b3 w - - 0 1",
            "to_move": "White",
            "source": "K. Smith – M. Campos (Analysis)",
            "caption": "Mutual Zugzwang after 8.Kf3"
        },
        "22-9": {
            "title": "Chapter 22: The Wrong Bishop - Smith vs Campos (Drawing Position)",
            "fen": "8/8/6p1/5kP1/7P/2b2K2/8/8 w - - 2 1",
            "to_move": "White",
            "source": "K. Smith – M. Campos",
            "caption": "Reaching the Fortress after 6...Kf5"
        },
        "22-10": {
            "title": "Chapter 22: The Wrong Bishop - W. von Holzhausen 1910",
            "fen": "8/8/8/2k5/p1b5/8/1P1K4/8 w - - 0 1",
            "to_move": "White",
            "source": "W. von Holzhausen, 1910",
            "caption": "Defending Pawn Influences the Fortress"
        },
        "22-11": {
            "title": "Chapter 22: The Wrong Bishop - Fortress 2",
            "fen": "8/8/8/2k5/8/1p6/bK6/8 b - - 0 1",
            "to_move": "Black",
            "source": "Theoretical Endgame",
            "caption": "Fortress 2"
        },
        "22-12": {
            "title": "Chapter 22: The Wrong Bishop - Short vs Kasparov 1989",
            "fen": "8/8/p7/1b6/1P6/8/1P2k3/2K5 b - - 0 1",
            "to_move": "Black",
            "source": "N. Short – G. Kasparov, Belgrade 1989",
            "caption": "Avoiding Stalemate in Wrong Bishop Structure"
        },
        "ex22-1": {
            "title": "Exercise 22-1",
            "fen": "8/8/k7/8/4K3/7p/7b/8 b - - 0 1",
            "to_move": "Black",
            "stars": r"\(\star\)",
            "caption": "Exercise 22-1"
        },
        "ex22-2": {
            "title": "Exercise 22-2 - J. Perlis 1901",
            "fen": "8/1p1p3b/2k5/P1p1K3/8/8/8/3B4 w - - 0 1",
            "to_move": "White",
            "stars": r"\(\star\star\star\)",
            "caption": "Exercise 22-2"
        },
        "ex22-3": {
            "title": "Exercise 22-3 - K. Emmrich 1921",
            "fen": "4k3/1p4K1/5P2/P7/2b5/8/8/8 w - - 0 1",
            "to_move": "White",
            "stars": r"\(\star\star\)",
            "caption": "Exercise 22-3"
        },
        "ex22-4": {
            "title": "Exercise 22-4 - M. Lewitt 1928",
            "fen": "8/2bk4/8/8/7p/8/4K1P1/8 w - - 0 1",
            "to_move": "White",
            "stars": r"\(\star\star\star\)",
            "caption": "Exercise 22-4"
        },
        "ex22-5": {
            "title": "Exercise 22-5 - A. Dall Ava 1929",
            "fen": "7k/5Ppp/3b4/4N3/8/8/8/1K6 w - - 0 1",
            "to_move": "White",
            "stars": r"\(\star\star\)",
            "caption": "Exercise 22-5"
        },
        "ex22-6": {
            "title": "Exercise 22-6 - J. Uchoa 1936",
            "fen": "8/8/8/8/1p2k3/8/b1PK4/8 w - - 0 1",
            "to_move": "White",
            "stars": r"\(\star\star\)",
            "caption": "Exercise 22-6"
        },
        "ex22-7": {
            "title": "Exercise 22-7 - L. Prokes 1947",
            "fen": "8/8/3k4/8/p7/7b/8/4K3 w - - 0 1",
            "to_move": "White",
            "stars": r"\(\star\star\star\)",
            "caption": "Exercise 22-7"
        },
        "ex22-8": {
            "title": "Exercise 22-8 - B. Avtsarov 1951",
            "fen": "1N6/p7/3k4/8/1pb5/8/PK6/8 w - - 0 1",
            "to_move": "White",
            "stars": r"\(\star\star\)",
            "caption": "Exercise 22-8"
        },
        "ex22-9": {
            "title": "Exercise 22-9 - A. Ojanen 1957",
            "fen": "8/8/5k2/ppP5/8/8/8/3BK2b w - - 0 1",
            "to_move": "White",
            "stars": r"\(\star\star\)",
            "caption": "Exercise 22-9"
        },
        "ex22-10": {
            "title": "Exercise 22-10 - A. Koranyi 1962",
            "fen": "8/8/2K5/p3k3/8/8/1P6/3b4 w - - 0 1",
            "to_move": "White",
            "stars": r"\(\star\star\)",
            "caption": "Exercise 22-10"
        },
        "ex22-11": {
            "title": "Exercise 22-11 - E. Belikov 1966",
            "fen": "3N4/8/1p1k4/8/8/1b6/8/4K3 w - - 0 1",
            "to_move": "White",
            "stars": r"\(\star\)",
            "caption": "Exercise 22-11"
        },
        "ex22-12": {
            "title": "Exercise 22-12 - K. Junker 1976",
            "fen": "8/8/8/8/8/2k5/7P/K2B4 w - - 0 1",
            "to_move": "White",
            "stars": r"\(\star\star\)",
            "caption": "Exercise 22-12"
        }
    }

    # Add Lichess exercises
    lic_path = os.path.join(ch_dir, "lichess_exercises.json")
    with open(lic_path, "r", encoding="utf-8") as f:
        lichess = json.load(f)

    for idx, p in enumerate(lichess, 1):
        diagrams[f"lic-{idx}"] = {
            "title": f"Lichess Exercise {idx}",
            "fen": p["fen"],
            "to_move": p["to_move"],
            "stars": p["stars"],
            "caption": f"Lichess Exercise {idx}"
        }

    with open(os.path.join(ch_dir, "diagrams.json"), "w", encoding="utf-8") as f:
        json.dump(diagrams, f, indent=2)

    config_path = "templates/config.json"
    with open(config_path, "r", encoding="utf-8") as f:
        config = json.load(f)

    # Render PNGs
    for name, data in diagrams.items():
        png_path = os.path.join(build_dir, f"{name}.png")
        create_board(data["fen"], png_path, config)
    print(f"Rendered {len(diagrams)} diagrams for Chapter 22.")

if __name__ == "__main__":
    build_ch21()
    build_ch22()
