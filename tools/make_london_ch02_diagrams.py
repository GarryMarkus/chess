import os
import sys
sys.path.insert(0, '.')
import json
import chess
from tools.pgn_lakdawala_london_system_ch02 import (
    build_game_12, build_game_13, build_game_14, build_game_15,
    build_game_16, build_game_17, build_game_18, build_game_19,
    build_game_20, build_game_21, build_game_22, build_game_23,
    build_game_24
)

def get_fen_at_ply(game, ply):
    b = game.board()
    moves = list(game.mainline_moves())
    for i in range(min(ply, len(moves))):
        b.push(moves[i])
    return b.fen()

def main():
    diagrams = {}

    # 2-1: Morris Gambit Tabiya (after 5...a6)
    b = chess.Board()
    for san in ["d4", "d5", "Bf4", "c5", "e4", "dxe4", "d5", "Nf6", "Nc3", "a6"]:
        b.push_san(san)
    diagrams["2-1"] = {
        "title": "The Morris Gambit Tabiya (after 5...a6)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Theory Overview",
        "caption": "White sacrifices the e4-pawn for massive central dominance with the d5-wedge and open lines."
    }

    # Model Game Diagrams 2-2 to 2-14
    g12 = build_game_12()
    diagrams["2-2"] = {
        "title": "Winants -- Collas (after 15...Qb4)",
        "fen": get_fen_at_ply(g12, 30),
        "to_move": "White",
        "source": "Model Game 12: Winants -- Collas",
        "caption": "White strikes with 16.Bd2! and 17.c4, sealing Black's queen out of the game."
    }

    g13 = build_game_13()
    diagrams["2-3"] = {
        "title": "Lakdawala -- Zaydenburg (after 20...Nc6)",
        "fen": get_fen_at_ply(g13, 40),
        "to_move": "White",
        "source": "Model Game 13: Lakdawala -- Zaydenburg",
        "caption": "White's central passed pawn and dynamic rooks overwhelm Black's defensive barrier."
    }

    g14 = build_game_14()
    diagrams["2-4"] = {
        "title": "Lakdawala -- Ivanov (after 25...Rh5)",
        "fen": get_fen_at_ply(g14, 50),
        "to_move": "White",
        "source": "Model Game 14: Lakdawala -- Ivanov",
        "caption": "White unleashes the sensational queen sacrifice 26.Qxh5!!, dragging Black's king into the open."
    }

    g15 = build_game_15()
    diagrams["2-5"] = {
        "title": "Sergeev -- Cernousek (after 12...Bf5)",
        "fen": get_fen_at_ply(g15, 24),
        "to_move": "White",
        "source": "Model Game 15: Sergeev -- Cernousek",
        "caption": "13.Nd4! establishes a dominant knight outpost, capitalizing on the open a-file."
    }

    g16 = build_game_16()
    diagrams["2-6"] = {
        "title": "Sedlak -- Todorovic (after 15...Nh5)",
        "fen": get_fen_at_ply(g16, 30),
        "to_move": "White",
        "source": "Model Game 16: Sedlak -- Todorovic",
        "caption": "White destroys Black's kingside shelter with the crushing exchange sacrifice 16.Rxh5!."
    }

    g17 = build_game_17()
    diagrams["2-7"] = {
        "title": "Berkes -- Lupulescu (after 17...Nxh1)",
        "fen": get_fen_at_ply(g17, 34),
        "to_move": "White",
        "source": "Model Game 17: Berkes -- Lupulescu",
        "caption": "White plays the brilliant queen sacrifice 18.Qxd5!!, shattering Black's uncastled position."
    }

    g18 = build_game_18()
    diagrams["2-8"] = {
        "title": "Yermolinsky -- Lu (after 6...Qb6)",
        "fen": get_fen_at_ply(g18, 12),
        "to_move": "White",
        "source": "Model Game 18: Yermolinsky -- Lu",
        "caption": "7.c5! fixes Black's queenside and opens the a-file for lasting endgame dominance."
    }

    g19 = build_game_19()
    diagrams["2-9"] = {
        "title": "Laurent -- Dreux (after 6...Qc8?!)",
        "fen": get_fen_at_ply(g19, 12),
        "to_move": "White",
        "source": "Model Game 19: Laurent -- Dreux",
        "caption": "Black's passive retreat allows White effortless central and queenside expansion with 7.Rc1."
    }

    g20 = build_game_20()
    diagrams["2-10"] = {
        "title": "Winants -- Georgiev (after 10...Nh5?!)",
        "fen": get_fen_at_ply(g20, 20),
        "to_move": "White",
        "source": "Model Game 20: Winants -- Georgiev",
        "caption": "White launches the aggressive flank thrust 11.h4!?, preparing a decisive kingside storm."
    }

    g21 = build_game_21()
    diagrams["2-11"] = {
        "title": "Kamsky -- Lerner (after 7.Nxf3)",
        "fen": get_fen_at_ply(g21, 13),
        "to_move": "Black",
        "source": "Model Game 21: Kamsky -- Lerner",
        "caption": "White secures the bishop pair and begins a technical masterclass in slow grinding positional play."
    }

    g22 = build_game_22()
    diagrams["2-12"] = {
        "title": "Bauer -- Marie (after 5.Bb5!)",
        "fen": get_fen_at_ply(g22, 9),
        "to_move": "Black",
        "source": "Model Game 22: Bauer -- Marie",
        "caption": "5.Bb5! counter-pins in the Chigorin, instantly punishing Black's premature bishop sortie."
    }

    g23 = build_game_23()
    diagrams["2-13"] = {
        "title": "Lakdawala -- Hart (after 14.Bd3!)",
        "fen": get_fen_at_ply(g23, 27),
        "to_move": "Black",
        "source": "Model Game 23: Lakdawala -- Hart",
        "caption": "White dominates the light squares and converts into a superior queen-and-knight endgame."
    }

    g24 = build_game_24()
    diagrams["2-14"] = {
        "title": "Riazantsev -- Aschenbrenner (after 38...g6)",
        "fen": get_fen_at_ply(g24, 76),
        "to_move": "White",
        "source": "Model Game 24: Riazantsev -- Aschenbrenner",
        "caption": "39.d5! breaks through the center by milking the pin on the c-file, forcing immediate victory."
    }

    # Book Exercises ex2-1 to ex2-8 (verified FENs)
    diagrams["ex2-1"] = {
        "title": "Exercise 2-1: Winants -- Collas (Move 16)",
        "fen": "2kr1b1r/1p3ppp/p3pnb1/2pP4/1q2PBP1/R6P/PPP1Q1B1/2K3NR w - - 2 16",
        "to_move": "White",
        "source": "Model Game 12: Winants -- Collas",
        "caption": "White to play. Find the forcing sequence that traps Black's queen into passive retreat."
    }

    diagrams["ex2-2"] = {
        "title": "Exercise 2-2: Lakdawala -- Ivanov (Move 26)",
        "fen": "r2qk3/1p1bn3/p2b1Bp1/P2pp2r/3P2Q1/2N3P1/1P2B2P/R4RK1 w q - 0 26",
        "to_move": "White",
        "source": "Model Game 14: Lakdawala -- Ivanov",
        "caption": "White to play. Spot the thunderbolt queen sacrifice that completely demolishes Black's king."
    }

    diagrams["ex2-3"] = {
        "title": "Exercise 2-3: Sergeev -- Cernousek (Move 13)",
        "fen": "r3k2r/pp1nnppp/3b4/1P1ppb2/8/2P1PNB1/1P1N1PPP/R3KB1R w KQkq - 3 13",
        "to_move": "White",
        "source": "Model Game 15: Sergeev -- Cernousek",
        "caption": "White to play. Choose the positional knight jump that exploits the open a-file."
    }

    diagrams["ex2-4"] = {
        "title": "Exercise 2-4: Sedlak -- Todorovic (Move 16)",
        "fen": "2kr1b1r/pp2pp2/1qn3bp/3p3n/2pPP2R/2P2NB1/PPQNBPP1/R3K3 w Q - 3 16",
        "to_move": "White",
        "source": "Model Game 16: Sedlak -- Todorovic",
        "caption": "White to play. Deliver the crushing tactical exchange sacrifice on the kingside."
    }

    diagrams["ex2-5"] = {
        "title": "Exercise 2-5: Berkes -- Lupulescu (Move 18)",
        "fen": "r2qk2r/pp1nb1pp/8/2Pp4/1P1P1B2/PQ1B1N2/2K3PP/R6n w kq - 0 18",
        "to_move": "White",
        "source": "Model Game 17: Berkes -- Lupulescu",
        "caption": "White to play. Calculate the sensational queen sacrifice that exploits Black's lagging development."
    }

    diagrams["ex2-6"] = {
        "title": "Exercise 2-6: Yermolinsky -- Lu (Move 7)",
        "fen": "rn2kb1r/pp3ppp/1qp1pn2/3p1b2/2PP1B2/1QN1P3/PP3PPP/R3KBNR w KQkq - 2 7",
        "to_move": "White",
        "source": "Model Game 18: Yermolinsky -- Lu",
        "caption": "White to play. Execute the thematic space-gaining clamp in the symmetrical Slav ending."
    }

    diagrams["ex2-7"] = {
        "title": "Exercise 2-7: Winants -- Georgiev (Move 11)",
        "fen": "r3kb1r/pp1n1ppp/q1p1p3/3p3n/2PP1B2/1P1QPN2/P2N1PPP/R4RK1 w kq - 3 11",
        "to_move": "White",
        "source": "Model Game 20: Winants -- Georgiev",
        "caption": "White to play. Launch the energetic flank thrust that punishes Black's misplaced queen."
    }

    diagrams["ex2-8"] = {
        "title": "Exercise 2-8: Riazantsev -- Aschenbrenner (Move 39)",
        "fen": "1nr3k1/1pq2p2/2p1p1pp/1PQ5/1N1P4/4P1P1/5PP1/2R3K1 w - - 0 39",
        "to_move": "White",
        "source": "Model Game 24: Riazantsev -- Aschenbrenner",
        "caption": "White to play. Milk the pin along the c-file with a decisive central pawn breakthrough."
    }

    # Lichess Tactical Exercises (lic-1 to lic-24)
    lic_json = "chapters/lakdawala_london_system/Chapter02_1_d5_without_early_e6/lichess_exercises.json"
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

    out_file = "chapters/lakdawala_london_system/Chapter02_1_d5_without_early_e6/diagrams.json"
    os.makedirs(os.path.dirname(out_file), exist_ok=True)
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(diagrams, f, indent=2)

    print(f"Generated {len(diagrams)} diagram FENs to {out_file}")

if __name__ == "__main__":
    main()
