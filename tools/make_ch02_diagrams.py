import os
import json
import sys
import chess

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_boards import create_board

def push_moves(board, move_str):
    for token in move_str.split():
        if '.' in token:
            san = token.split('.')[-1]
        else:
            san = token
        san = san.rstrip('!?')
        if san and not san.isdigit():
            board.push_san(san)

def main():
    diagrams = {}

    # 2-1: Austrian Attack 5.e5 Tabiya (after 5...Ne4)
    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.e5 Ne4")
    diagrams["2-1"] = {
        "title": "The Austrian Attack Tabiya (after 5...Ne4!)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Theory Overview",
        "caption": "Black's hallmark counter-pin! The e4-knight is established firmly, challenging White's central space."
    }

    # 2-2: Game 9 (Timman - Hodgson after 8...c5!)
    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.e5 Ne4 6.Bd3 Nxc3 7.Qd2 dxe5 8.fxe5 c5!")
    diagrams["2-2"] = {
        "title": "Timman - Hodgson (after 8...c5!)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Model Game 9: Timman - Hodgson",
        "caption": "Black liquidates the center and targets d4 to neutralize White's space advantage."
    }

    # 2-3: Game 10 (Suetin - Hodgson after 9...Bh6!!)
    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.e5 Ne4 6.Bd3 Nxc3 7.Qd2 g6 8.bxc3 dxe5 9.fxe5 Bh6!!")
    diagrams["2-3"] = {
        "title": "Hodgson's Immortal Bishop Sacrifice (9...Bh6!!)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Model Game 10: Suetin - Hodgson",
        "caption": "The queen is deflected away from defending c3, enabling 10...Qxc3+ and snaring the a1-rook."
    }

    # 2-4: Game 11 (Finkel - Oratovsky after 16...Ba6!)
    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.e5 Ne4 6.Bd3 Nxc3 7.Qd2 g6 8.bxc3 dxe5 9.fxe5 Bh6 10.Qxh6 Qxc3+ 11.Ke2 Qxa1 12.Nf3 Qxa2 13.Qg7 Rf8 14.Bh6 Nd7 15.Ng5 b6 16.e6 Ba6!")
    diagrams["2-4"] = {
        "title": "Finkel - Oratovsky (after 16...Ba6!)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Model Game 11: Finkel - Oratovsky",
        "caption": "Black activates the light-squared bishop, threatening ...Qxc2+ with lethal counterplay."
    }

    # 2-5: Game 12 (Krizsany - Tolnai after 7...f5!)
    b = chess.Board()
    push_moves(b, "1.d4 d6 2.e4 Nf6 3.Nc3 c6 4.f4 Qa5 5.e5 Ne4 6.Qf3 d5 7.Bd3 f5!")
    diagrams["2-5"] = {
        "title": "Tolnai's Marshall-Style Gambit (7...f5!)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Model Game 12: Krizsany - Tolnai",
        "caption": "Black cements the e4 outpost and prepares open lines for the pieces."
    }

    # 2-6: Game 13 (Shaw - Miles after 10...Qb6!?)
    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.e5 Ne4 6.Qf3 d5 7.Bd3 f5 8.exf6 exf6 9.Bd2 Nxd2 10.Kxd2 Qb6!?")
    diagrams["2-6"] = {
        "title": "Miles' Brazen Queen Raid (10...Qb6!?)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Model Game 13: Shaw - Miles",
        "caption": "Attacking b2 and d4 simultaneously, exploiting the displaced white king on d2."
    }

    # 2-7: Game 14 (Stearns - Altounian after 11...Nd2!)
    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.e5 Ne4 6.Qf3 f5 7.Bd3 d5 8.Nge2 e6 9.O-O c5 10.dxc5 Bxc5+ 11.Be3 Nd2!")
    diagrams["2-7"] = {
        "title": "Altounian's Fork Trick (11...Nd2!)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Model Game 14: Stearns - Altounian",
        "caption": "The hidden discovery fork on queen and rook that nets decisive material."
    }

    # 2-8: Game 15 (Brynell - Hillarp Persson after 8...Na6!)
    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.e5 Ne4 6.Qf3 f5 7.exf6 Nxf6 8.Bd3 Na6!")
    diagrams["2-8"] = {
        "title": "The Dynamic Flank Knight (8...Na6!)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Model Game 15: Brynell - Hillarp Persson",
        "caption": "Targeting b4 and eliminating White's proud light-squared bishop."
    }

    # 2-9: Game 16 (Grazian - Lakdawala after 31...g5!)
    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.e5 Ne4 6.Bd2 Nxd2 7.Qxd2 d5 8.Nf3 Bg4 9.Be2 e6 10.h3 Bxf3 11.Bxf3 c5 12.O-O-O Nc6 13.dxc5 Bxc5 14.Kb1 Bb4 15.a3 Bxc3 16.Qxc3 Qxc3 17.bxc3 Na5 18.Be2 Rc8 19.Kb2 Ke7 20.Rhf1 h5 21.Rf3 g6 22.Rf2 h4 23.Rff1 Rc6 24.Rf3 a6 25.Rd4 Rc5 26.Re3 b5 27.Rf3 Nc6 28.Rd2 Rb8 29.Rdd3 Rc8 30.Rfe3 Rc4 31.Rf3 g5!")
    diagrams["2-9"] = {
        "title": "The Decisive Pawn Break (31...g5!)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Model Game 16: Grazian - Lakdawala",
        "caption": "Shattering White's pawn structure and winning the exchange and the game."
    }

    # Book Exercises (ex2-1 through ex2-8)
    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.e5 Ne4 6.Bd3 Nxc3 7.Qd2 g6 8.bxc3 dxe5 9.fxe5")
    diagrams["ex2-1"] = {
        "title": "Exercise 2-1: Suetin - Hodgson (Move 9)",
        "fen": b.fen(),
        "to_move": "Black",
        "source": "Model Game 10: Suetin - Hodgson",
        "caption": "White has just recaptured on e5. Find Black's brilliant tactical deflection."
    }

    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.e5 Ne4 6.Bd3 Nxc3 7.Qd2 g6 8.bxc3 dxe5 9.fxe5 Bh6 10.Qxh6 Qxc3+ 11.Ke2 Qxa1 12.Nf3 Qxa2 13.Qg7 Rf8 14.Bh6 Nd7 15.Ng5 b6 16.e6 Ba6 17.exd7+ Kxd7 18.Bxa6 Qxa6+ 19.Kf2 Qc4 20.Re1")
    diagrams["ex2-2"] = {
        "title": "Exercise 2-2: Finkel - Oratovsky (Move 20)",
        "fen": b.fen(),
        "to_move": "Black",
        "source": "Model Game 11: Finkel - Oratovsky",
        "caption": "White attacks along the e-file. What is Black's most efficient defensive coordination?"
    }

    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.e5 Ne4 6.Bd3 Nxc3 7.Qd2 g6 8.bxc3 dxe5 9.fxe5 Bh6 10.Qxh6 Qxc3+ 11.Ke2 Qxa1 12.Nf3 Qxa2 13.Qg7 Rf8 14.Bh6 Nd7 15.Ng5 b6 16.e6 Ba6 17.exd7+ Kxd7 18.Bxa6 Qxa6+ 19.Kf2 Qc4 20.Re1 Rfe8 21.Kg1 f6 22.Ne6 Qb4 23.Re2 Qb5 24.Re1 Qa5 25.Re3 Qb4 26.h4 a5 27.c3 Qb1+ 28.Kh2 Qf5 29.Qf7 Qd5")
    diagrams["ex2-3"] = {
        "title": "Exercise 2-3: Finkel - Oratovsky (Move 30)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Model Game 11: Finkel - Oratovsky",
        "caption": "Find the thematic pawn lever that breaks the pin on White's e6 knight."
    }

    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.e5 Ne4 6.Bd3 Nxc3 7.Qd2 g6 8.bxc3 dxe5 9.fxe5 Bh6 10.Qxh6 Qxc3+ 11.Ke2 Qxa1 12.Nf3 Qxa2 13.Qg7 Rf8 14.Bh6 Nd7 15.Ng5 b6 16.e6 Ba6 17.exd7+ Kxd7 18.Bxa6 Qxa6+ 19.Kf2 Qc4 20.Re1 Rfe8 21.Kg1 f6 22.Ne6 Qb4 23.Re2 Qb5 24.Re1 Qa5 25.Re3 Qb4 26.h4 a5 27.c3 Qb1+ 28.Kh2 Qf5 29.Qf7 Qd5 30.c4 Qh5 31.Bf4 Qxh4+ 32.Kg1 g5")
    diagrams["ex2-4"] = {
        "title": "Exercise 2-4: Finkel - Oratovsky (Move 33)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Model Game 11: Finkel - Oratovsky",
        "caption": "White to play and deliver a forced checkmate in 5 moves."
    }

    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.e5 Ne4 6.Qf3 d5 7.Bd3 f5 8.exf6 exf6 9.Bd2 Nxd2 10.Kxd2")
    diagrams["ex2-5"] = {
        "title": "Exercise 2-5: Shaw - Miles (Move 10)",
        "fen": b.fen(),
        "to_move": "Black",
        "source": "Model Game 13: Shaw - Miles",
        "caption": "Find Black's shocking queen sortie attacking b2 and d4 simultaneously."
    }

    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.e5 Ne4 6.Qf3 f5 7.Bd3 d5 8.Nge2 e6 9.O-O c5 10.dxc5 Bxc5+ 11.Be3")
    diagrams["ex2-6"] = {
        "title": "Exercise 2-6: Stearns - Altounian (Move 11)",
        "fen": b.fen(),
        "to_move": "Black",
        "source": "Model Game 14: Stearns - Altounian",
        "caption": "Spot the hidden discovery fork that wins decisive material."
    }

    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.e5 Ne4 6.Qf3 f5 7.Bd3 d5 8.Nge2 e6 9.O-O c5 10.dxc5 Bxc5+ 11.Be3 Nd2 12.Bb5+ Nc6 13.Bxc5 Nxf3+ 14.Rxf3 Bd7 15.a3")
    diagrams["ex2-7"] = {
        "title": "Exercise 2-7: Stearns - Altounian (Move 15)",
        "fen": b.fen(),
        "to_move": "Black",
        "source": "Model Game 14: Stearns - Altounian",
        "caption": "White plays a3. How does Black shatter White's position immediately?"
    }

    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.e5 Ne4 6.Bd2 Nxd2 7.Qxd2 d5 8.Nf3 Bg4 9.Be2 e6 10.h3 Bxf3 11.Bxf3 c5 12.O-O-O Nc6 13.dxc5 Bxc5 14.a3")
    diagrams["ex2-8"] = {
        "title": "Exercise 2-8: Grazian - Lakdawala (Move 14)",
        "fen": b.fen(),
        "to_move": "Black",
        "source": "Model Game 16: Grazian - Lakdawala",
        "caption": "If White tries 14.a3, calculate the crushing piece sacrifice for Black."
    }

    # Lichess Exercises (lic-1 through lic-24)
    lic_path = "chapters/lakdawala_1_d6/Chapter02_Austrian_Attack_5_e5/lichess_exercises.json"
    with open(lic_path, 'r', encoding='utf-8') as f:
        lic_puzzles = json.load(f)

    for i, p in enumerate(lic_puzzles, 1):
        diagrams[f"lic-{i}"] = {
            "title": f"Lichess Exercise {i} (Rating {p['rating']})",
            "fen": p["fen"],
            "to_move": p["to_move"],
            "source": f"Lichess Puzzle #{p['id']}",
            "caption": f"Rating: {p['rating']} | {p['to_move']} to play."
        }

    # Save diagrams.json
    out_json = "chapters/lakdawala_1_d6/Chapter02_Austrian_Attack_5_e5/diagrams.json"
    with open(out_json, 'w', encoding='utf-8') as f:
        json.dump(diagrams, f, indent=2)

    print(f"Successfully generated {len(diagrams)} diagram FENs in {out_json}")

    # Render board images
    config_path = 'templates/config.json'
    with open(config_path, 'r', encoding='utf-8') as f:
        config = json.load(f)

    out_dir = "chapters/lakdawala_1_d6/Chapter02_Austrian_Attack_5_e5/build/diagrams"
    os.makedirs(out_dir, exist_ok=True)

    print(f"Rendering {len(diagrams)} board images into {out_dir}...")
    for name, data in diagrams.items():
        fen = data['fen']
        out_file = os.path.join(out_dir, f"{name}.png")
        create_board(fen, out_file, config)

    print("All board images rendered successfully!")

if __name__ == '__main__':
    main()
