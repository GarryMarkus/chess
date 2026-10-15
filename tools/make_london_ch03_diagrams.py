import os
import sys
sys.path.insert(0, '.')
import json
import chess
from tools.pgn_lakdawala_london_system_ch03 import (
    load_study_games,
    build_model_games
)

def get_fen_at_ply(game, ply):
    b = game.board()
    moves = list(game.mainline_moves())
    for i in range(min(ply, len(moves))):
        b.push(moves[i])
    return b.fen()

def main():
    diagrams = {}

    # 3-1: Queen's Indian London Tabiya (after 5.Bd3)
    b = chess.Board()
    for san in ["d4", "Nf6", "Nf3", "e6", "Bf4", "b6", "e3", "Bb7", "Bd3"]:
        b.push_san(san)
    diagrams["3-1"] = {
        "title": "Queen's Indian London Tabiya (after 5.Bd3)",
        "fen": b.fen(),
        "to_move": "Black",
        "source": "Theory Overview",
        "caption": "The classical London confrontation against the Queen's Indian: White develops harmoniously targeting h7."
    }

    # Model Game Diagrams 3-2 to 3-13
    study_games = load_study_games()
    model_games = build_model_games(study_games)

    g25 = model_games[0]
    diagrams["3-2"] = {
        "title": "Christiansen -- Peter (after 30...Qa5)",
        "fen": get_fen_at_ply(g25, 60),
        "to_move": "White",
        "source": "Model Game 25: Christiansen -- Peter",
        "caption": "White unleashes the devastating exchange sacrifice 31.Rxe5!!, demolishing Black's defensive barrier."
    }

    g26 = model_games[1]
    diagrams["3-3"] = {
        "title": "Kosic -- Drasko (after 14...h6)",
        "fen": get_fen_at_ply(g26, 28),
        "to_move": "White",
        "source": "Model Game 26: Kosic -- Drasko",
        "caption": "15.Nge4! establishes dominant knight centralization, cementing White's grip on the light squares."
    }

    g27 = model_games[2]
    diagrams["3-4"] = {
        "title": "Prié -- Garza Marco (after 17...Rce8)",
        "fen": get_fen_at_ply(g27, 34),
        "to_move": "White",
        "source": "Model Game 27: Prié -- Garza Marco",
        "caption": "18.Bb1! clears the battery for Qd3!, targeting the weakened h7-square with decisive force."
    }

    g28 = model_games[3]
    diagrams["3-5"] = {
        "title": "Prié -- Braun (after 27...f6)",
        "fen": get_fen_at_ply(g28, 54),
        "to_move": "White",
        "source": "Model Game 28: Prié -- Braun",
        "caption": "28.Bxf6! shatters the pawn shelter around Black's king, paving the way for passed-pawn promotion."
    }

    g29 = model_games[4]
    diagrams["3-6"] = {
        "title": "Prié -- Karpov (after 23...Bxc6)",
        "fen": get_fen_at_ply(g29, 46),
        "to_move": "White",
        "source": "Model Game 29: Prié -- Karpov",
        "caption": "24.Bxh7+! Kxh7 25.Bxd6! executes the classic Greek gift and in-between move against Karpov."
    }

    g30 = model_games[5]
    diagrams["3-7"] = {
        "title": "Bronstein -- Vilela (after 49...Kc7)",
        "fen": get_fen_at_ply(g30, 98),
        "to_move": "White",
        "source": "Model Game 30: Bronstein -- Vilela",
        "caption": "50.Kg5!! followed by 51.Rxg7! executes a 26-ply calculation into a winning king-and-pawn ending."
    }

    g31 = model_games[6]
    diagrams["3-8"] = {
        "title": "Andersen -- Christensen (after 32...dxe4)",
        "fen": get_fen_at_ply(g31, 64),
        "to_move": "White",
        "source": "Model Game 31: Andersen -- Christensen",
        "caption": "33.Nxd7! forces an immediate transition into a technically winning rook endgame."
    }

    g32 = model_games[7]
    diagrams["3-9"] = {
        "title": "Blatny -- Jurek (after 7...d6)",
        "fen": get_fen_at_ply(g32, 14),
        "to_move": "White",
        "source": "Model Game 32: Blatny -- Jurek",
        "caption": "8.h4! demonstrates Blatny's confrontational concept: ignoring ...Nh5 to launch an opposite-wing assault."
    }

    g33 = model_games[8]
    diagrams["3-10"] = {
        "title": "Blatny -- Pioch (after 10...Rc8)",
        "fen": get_fen_at_ply(g33, 20),
        "to_move": "White",
        "source": "Model Game 33: Blatny -- Pioch",
        "caption": "White prepares opposite-wing castling and an overwhelming heavy-piece attack down the h-file."
    }

    g34 = model_games[9]
    diagrams["3-11"] = {
        "title": "Miles -- Gurevich (after 8...c5)",
        "fen": get_fen_at_ply(g34, 16),
        "to_move": "White",
        "source": "Model Game 34: Miles -- Gurevich",
        "caption": "9.d5! establishes a paralyzing Benoni-style wedge, completely shutting Black's b7-bishop out."
    }

    g35 = model_games[10]
    diagrams["3-12"] = {
        "title": "Meduna -- Vavrak (after 8...Qe7)",
        "fen": get_fen_at_ply(g35, 16),
        "to_move": "White",
        "source": "Model Game 35: Meduna -- Vavrak",
        "caption": "Capturing towards the center with 10.hxg3 opens the h-file directly against Black's king."
    }

    g36 = model_games[11]
    diagrams["3-13"] = {
        "title": "Lakdawala -- Bruno (after 23...Qe6)",
        "fen": get_fen_at_ply(g36, 46),
        "to_move": "White",
        "source": "Model Game 36: Lakdawala -- Bruno",
        "caption": "24.Qa6! establishes a lethal double pin along rank and file, forcing decisive material gain."
    }

    # Book Exercises ex3-1 to ex3-8 (verified FENs)
    diagrams["ex3-1"] = {
        "title": "Exercise 3-1: Christiansen -- Peter (Move 31)",
        "fen": "r4r2/1b2bpk1/p2p2p1/q2Pp3/2P5/3B1Q2/5PPB/1R2R1K1 w - - 2 31",
        "to_move": "White",
        "source": "Model Game 25: Christiansen -- Peter",
        "caption": "White to play. Spot the crushing exchange sacrifice that demolishes Black's central defensive barrier."
    }

    diagrams["ex3-2"] = {
        "title": "Exercise 3-2: Prié -- Garza Marco (Move 18)",
        "fen": "q3rrk1/pb1nbppp/1pn1p3/3pP3/3P3P/P2B1N2/1P1NQPPB/2R2RK1 w - - 1 18",
        "to_move": "White",
        "source": "Model Game 27: Prié -- Garza Marco",
        "caption": "White to play. Find the quiet bishop retreat that sets up an unstoppable queen-bishop battery."
    }

    diagrams["ex3-3"] = {
        "title": "Exercise 3-3: Prié -- Braun (Move 28)",
        "fen": "2rr2k1/1b4p1/1q1Ppp1p/p2nB3/1pB5/P2Q3P/1P3PP1/2R1R1K1 w - - 0 28",
        "to_move": "White",
        "source": "Model Game 28: Prié -- Braun",
        "caption": "White to play. Deliver the tactical piece sacrifice that cracks Black's defensive barrier."
    }

    diagrams["ex3-4"] = {
        "title": "Exercise 3-4: Prié -- Karpov (Move 24)",
        "fen": "5rk1/3qbppp/p1bnp3/1p1p4/3P4/PP1BP1BP/4QPP1/1NR3K1 w - - 0 24",
        "to_move": "White",
        "source": "Model Game 29: Prié -- Karpov",
        "caption": "White to play. Calculate the classic Greek Gift and decisive in-between move against Anatoly Karpov."
    }

    diagrams["ex3-5"] = {
        "title": "Exercise 3-5: Bronstein -- Vilela (Move 50)",
        "fen": "8/2kr1Rp1/1p2p1P1/3pP3/1P3K2/2P5/8/8 w - - 1 50",
        "to_move": "White",
        "source": "Model Game 30: Bronstein -- Vilela",
        "caption": "White to play. Find Bronstein's deep king march and temporary rook sacrifice that wins the pawn ending."
    }

    diagrams["ex3-6"] = {
        "title": "Exercise 3-6: Andersen -- Christensen (Move 33)",
        "fen": "k2r4/p2q1pp1/5n1p/1pN1p3/4p3/2RQ2P1/PPP2PP1/2K5 w - - 0 33",
        "to_move": "White",
        "source": "Model Game 31: Andersen -- Christensen",
        "caption": "White to play. Execute the tactical liquidation that simplifies into a winning rook endgame."
    }

    diagrams["ex3-7"] = {
        "title": "Exercise 3-7: Miles -- Gurevich (Move 9)",
        "fen": "rn1q1rk1/pb1pbppp/1p2pn2/2p5/2PP1B2/P1N1P3/1P1N1PPP/R2QKB1R w KQ - 0 9",
        "to_move": "White",
        "source": "Model Game 34: Miles -- Gurevich",
        "caption": "White to play. Drive the central wedge that permanently neutralizes Black's b7-bishop."
    }

    diagrams["ex3-8"] = {
        "title": "Exercise 3-8: Lakdawala -- Bruno (Move 24)",
        "fen": "2r3k1/6pp/1p2q3/p1bp1p2/3B4/P3P2P/1P2QPP1/2R3K1 w - - 2 24",
        "to_move": "White",
        "source": "Model Game 36: Lakdawala -- Bruno",
        "caption": "White to play. Exploit both rank and file pins simultaneously with a decisive queen penetration."
    }

    # Lichess Tactical Exercises (lic-1 to lic-24)
    lic_json = "chapters/lakdawala_london_system/Chapter03_London_vs_Queens_Indian/lichess_exercises.json"
    with open(lic_json, "r", encoding="utf-8") as f:
        lic_exercises = json.load(f)

    for i, ex in enumerate(lic_exercises, 1):
        diagrams[f"lic-{i}"] = {
            "title": f"Lichess Drill #{i} ({ex['to_move']} to play)",
            "fen": ex["fen"],
            "to_move": ex["to_move"],
            "rating": ex["rating"],
            "source": f"Lichess Tactical Drill #{ex['id']}",
            "caption": f"Rating: {ex['rating']} | {ex['to_move']} to play."
        }

    out_file = "chapters/lakdawala_london_system/Chapter03_London_vs_Queens_Indian/diagrams.json"
    os.makedirs(os.path.dirname(out_file), exist_ok=True)
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(diagrams, f, indent=2)

    print(f"Generated {len(diagrams)} diagram FENs to {out_file}")

if __name__ == "__main__":
    main()
