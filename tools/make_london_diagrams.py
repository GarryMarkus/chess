import os
import json
import chess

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

    # 1-1: London Tabiya
    b = chess.Board()
    push_moves(b, "1.d4 d5 2.Bf4 Nf6 3.e3 c5 4.c3 Nc6 5.Nd2 e6 6.Ngf3")
    diagrams["1-1"] = {
        "title": "The London System Tabiya (after 6.Ngf3)",
        "fen": b.fen(),
        "to_move": "Black",
        "source": "Theory Overview",
        "caption": "The core tabiya against 1...d5 and early ...e6. White solidly supports d4 and mobilizes piece play."
    }

    # 1-2: Game 2 (Lakdawala - Ilfeld after 18...Nxe5)
    b = chess.Board()
    push_moves(b, "1.Nf3 d5 2.d4 e6 3.Bf4 Bd6 4.e3 Nf6 5.Nbd2 Bxf4 6.exf4 Qd6 7.g3 O-O 8.Bd3 b6 9.Qe2 a5 10.O-O Ba6 11.Rac1 Bxd3 12.cxd3 c5 13.Rc2 Na6 14.a3 Rac8 15.Rfc1 Qb8 16.Ne5 Qb7 17.Ndf3 Nd7 18.Rc3 Nxe5")
    diagrams["1-2"] = {
        "title": "Lakdawala - Ilfeld (after 18...Nxe5)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Model Game 2: Lakdawala - Ilfeld",
        "caption": "White recaptures 19.Qxe5, launching an unstoppable pawn storm on the kingside."
    }

    # 1-3: Game 2 (Lakdawala - Ilfeld after 29.f5!)
    push_moves(b, "19.Qxe5 g6 20.h4 h5 21.Qf6 cxd4 22.Nxd4 Rxc3 23.Rxc3 Nc5 24.g4 hxg4 25.h5 gxh5 26.Qg5+ Kh7 27.b4 axb4 28.axb4 Na4 29.f5!")
    diagrams["1-3"] = {
        "title": "Lakdawala's Kingside Assault (29.f5!)",
        "fen": b.fen(),
        "to_move": "Black",
        "source": "Model Game 2: Lakdawala - Ilfeld",
        "caption": "29.f5! breaks open Black's king barrier, threatening lethal checks."
    }

    # 1-4: Game 3 (McKenna - MacRae after 10.Bd3 f5?)
    b = chess.Board()
    push_moves(b, "1.d4 d5 2.Nf3 Nf6 3.Bf4 e6 4.e3 Bd6 5.Bg3 Ne4 6.Nbd2 Nxg3 7.hxg3 Nd7 8.e4 dxe4 9.Nxe4 Be7 10.Bd3 f5?")
    diagrams["1-4"] = {
        "title": "McKenna - MacRae (after 10...f5?)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Model Game 3: McKenna - MacRae",
        "caption": "10...f5? compromises Black's e5 outpost and king shelter, inviting an immediate attack."
    }

    # 1-5: Game 4 (Prié - Flear after 11...a6)
    b = chess.Board()
    push_moves(b, "1.d4 d5 2.Bf4 Nf6 3.e3 c5 4.c3 Nc6 5.Nd2 e6 6.Ngf3 Bd6 7.Bg3 O-O 8.Bd3 Re8 9.Ne5 Bxe5 10.dxe5 Nd7 11.Nf3 a6")
    diagrams["1-5"] = {
        "title": "Prié - Flear (after 11...a6)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Model Game 4: Prié - Flear",
        "caption": "White holds a lasting clamp with the advanced e5 pawn and active bishop pair."
    }

    # 1-6: Game 5 (Prié - Svetushkin 13.Bxh7+!!)
    b = chess.Board()
    push_moves(b, "1.d4 Nf6 2.Bf4 e6 3.e3 c5 4.c3 Nc6 5.Nf3 d5 6.Nbd2 Bd6 7.Bg3 O-O 8.Bd3 Qe7 9.Ne5 Nd7 10.Nxd7! Bxd7 11.Bxd6! Qxd6 12.dxc5! Qxc5 13.Bxh7+!!")
    diagrams["1-6"] = {
        "title": "Prié's Immortal Greek Gift (13.Bxh7+!!)",
        "fen": b.fen(),
        "to_move": "Black",
        "source": "Model Game 5: Prié - Svetushkin",
        "caption": "13.Bxh7+!! shatters Black's king defense, leading to a decisive knight fork and mating attack."
    }

    # 1-7: Game 6 (Larsen - Garcia Padron after 15.b4!)
    b = chess.Board()
    push_moves(b, "1.Nf3 Nf6 2.d4 d5 3.Bf4 e6 4.e3 c5 5.c3 Nc6 6.Nbd2 Be7 7.Bd3 Qb6 8.Qb1 Bd7 9.h3 Rc8 10.O-O cxd4 11.exd4 Na5 12.Re1 Bb5 13.Bc2 O-O 14.a4 Be8 15.b4!")
    diagrams["1-7"] = {
        "title": "Larsen's Queenside Clamp (15.b4!)",
        "fen": b.fen(),
        "to_move": "Black",
        "source": "Model Game 6: Larsen - Garcia Padron",
        "caption": "15.b4! secures the c4 outpost and completely freezes Black's queenside counterplay."
    }

    # 1-8: Game 7 (Stefanova - Rodriguez Lopez 21.Bxg6!)
    b = chess.Board()
    push_moves(b, "1.d4 e6 2.Nf3 c5 3.c3 d5 4.Bf4 Nc6 5.e3 Nf6 6.Nbd2 Be7 7.Bd3 O-O 8.O-O b6 9.Qb1 Bb7 10.Ne5 Qc8 11.Bg3 g6 12.f4 Nh5 13.Be1 cxd4 14.exd4 Nxe5 15.fxe5 Ba6 16.g4 Ng7 17.Nf3 Ne8 18.Bd2 f5 19.exf6 Nxf6 20.Bh6 Re8 21.Bxg6!")
    diagrams["1-8"] = {
        "title": "Stefanova's Annihilation (21.Bxg6!)",
        "fen": b.fen(),
        "to_move": "Black",
        "source": "Model Game 7: Stefanova - Rodriguez Lopez",
        "caption": "21.Bxg6! decisively destroys the pawn shelter around Black's king."
    }

    # 1-9: Game 8 (Bruno - Opacic 13.Rh6+!)
    b = chess.Board()
    push_moves(b, "1.d4 d5 2.Nf3 Nf6 3.Bf4 e6 4.e3 Be7 5.Bd3 c5 6.c3 Nc6 7.Nbd2 O-O 8.h4 Ng4 9.Bxh7+ Kxh7 10.Ng5+ Bxg5 11.hxg5+ Kg6 12.Qxg4 Rh8 13.Rh6+!")
    diagrams["1-9"] = {
        "title": "Bruno's Rook Deflection (13.Rh6+!)",
        "fen": b.fen(),
        "to_move": "Black",
        "source": "Model Game 8: Bruno - Opacic",
        "caption": "13.Rh6+! forces mate after 13...gxh6 14.gxh6+ Kh7 15.Qg7#."
    }

    # 1-10: Game 9 (Agamaliev - Abbasov 17.e6!)
    b = chess.Board()
    push_moves(b, "1.d4 Nf6 2.Nf3 e6 3.Bf4 c5 4.e3 Nc6 5.Nbd2 d5 6.c3 Be7 7.Bd3 b6 8.Ne5 Nxe5 9.dxe5 Nd7 10.c4 Nf8 11.Bg3 Ng6 12.cxd5 exd5 13.e4 d4 14.O-O O-O 15.f4 Qc7 16.Qh5 Re8 17.e6!")
    diagrams["1-10"] = {
        "title": "Agamaliev's Central Breakthrough (17.e6!)",
        "fen": b.fen(),
        "to_move": "Black",
        "source": "Model Game 9: Agamaliev - Abbasov",
        "caption": "17.e6! tears Black's pawn defense apart and initiates a lethal rolling pawn advance."
    }

    # 1-11: Game 10 (Bitoon - Wang 20.b6!)
    b = chess.Board()
    push_moves(b, "1.d4 Nf6 2.Nf3 e6 3.Bf4 d5 4.Nbd2 c5 5.e3 Nc6 6.c3 Be7 7.Bd3 Nh5 8.Bg3 Nxg3 9.hxg3 h6 10.g4 Bd7 11.Qe2 Qb6 12.Rb1 O-O-O 13.dxc5 Bxc5 14.b4 Be7 15.O-O Qc7 16.e4 dxe4 17.Bxe4 Kb8 18.Nc4 f6 19.b5 Na5 20.b6!")
    diagrams["1-11"] = {
        "title": "Bitoon's Breakthrough (20.b6!)",
        "fen": b.fen(),
        "to_move": "Black",
        "source": "Model Game 10: Bitoon - Wang",
        "caption": "20.b6! explodes the queenside defense and tears open lines against Black's king."
    }

    # 1-12: Game 11 (Lakdawala - Graves 13.Ne4!)
    b = chess.Board()
    push_moves(b, "1.d4 e6 2.Nf3 d5 3.Bf4 Nf6 4.e3 Be7 5.c4 O-O 6.Nc3 c5 7.dxc5 Bxc5 8.Qc2 Qe7 9.Rd1 Nc6 10.Bg5 dxc4 11.Bxc4 h6 12.Bh4 a6 13.Ne4!")
    diagrams["1-12"] = {
        "title": "Lakdawala's Central Pin (13.Ne4!)",
        "fen": b.fen(),
        "to_move": "Black",
        "source": "Model Game 11: Lakdawala - Graves",
        "caption": "13.Ne4! exploits the pin on the f6 knight and increases central pressure."
    }

    # In-Book Exercises (ex1-1 through ex1-8)
    # ex1-1: Game 2 after 33...Nb2 (White to move)
    b = chess.Board()
    push_moves(b, "1.Nf3 d5 2.d4 e6 3.Bf4 Bd6 4.e3 Nf6 5.Nbd2 Bxf4 6.exf4 Qd6 7.g3 O-O 8.Bd3 b6 9.Qe2 a5 10.O-O Ba6 11.Rac1 Bxd3 12.cxd3 c5 13.Rc2 Na6 14.a3 Rac8 15.Rfc1 Qb8 16.Ne5 Qb7 17.Ndf3 Nd7 18.Rc3 Nxe5 19.Qxe5 g6 20.h4 h5 21.Qf6 cxd4 22.Nxd4 Rxc3 23.Rxc3 Nc5 24.g4 hxg4 25.h5 gxh5 26.Qg5+ Kh7 27.b4 axb4 28.axb4 Na4 29.f5 Rg8 30.Qxh5+ Kg7 31.Qg5+ Kh7 32.Qh4+ Kg7 33.Rc6 Nb2")
    diagrams["ex1-1"] = {
        "title": "Exercise 1-1: Lakdawala - Ilfeld (Move 34)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Game 2: Lakdawala - Ilfeld",
        "caption": "Find the decisive clearance sacrifice that delivers immediate checkmate."
    }

    # ex1-2: Game 3 after 18...a6 (White to move)
    b = chess.Board()
    push_moves(b, "1.d4 d5 2.Nf3 Nf6 3.Bf4 e6 4.e3 Bd6 5.Bg3 Ne4 6.Nbd2 Nxg3 7.hxg3 Nd7 8.e4 dxe4 9.Nxe4 Be7 10.Bd3 f5 11.Nc3 Nf6 12.Qe2 c6 13.O-O-O Nd5 14.Nxd5 cxd5 15.Ne5 Bg5+ 16.f4 Bf6 17.Bb5+ Ke7 18.g4 a6")
    diagrams["ex1-2"] = {
        "title": "Exercise 1-2: McKenna - MacRae (Move 19)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Game 3: McKenna - MacRae",
        "caption": "Where should White's bishop retreat to maintain maximum attacking tension?"
    }

    # ex1-3: Game 4 after 46...Rd4!? (White to move)
    b = chess.Board()
    push_moves(b, "1.d4 d5 2.Bf4 Nf6 3.e3 c5 4.c3 Nc6 5.Nd2 e6 6.Ngf3 Bd6 7.Bg3 O-O 8.Bd3 Re8 9.Ne5 Bxe5 10.dxe5 Nd7 11.Nf3 a6 12.O-O b5 13.a4 Rb8 14.axb5 axb5 15.Qe2 b4 16.c4 Rb6 17.Rfd1 g6 18.b3 Bb7 19.h4 Qe7 20.Bf4 Qf8 21.h5 Qg7 22.h6 Qf8 23.Qb2 Ra8 24.Qe2 Rxa1 25.Rxa1 dxc4 26.Bxc4 Ne7 27.Qd2 Qc8 28.Rd1 Bc6 29.Ng5 Nd5 30.Ne4 Rb8 31.Nd6 Qf8 32.e4 Nc3 33.Re1 Ra8 34.Qe3 Ra2 35.Kh2 Qe7 36.Qg3 Nb6 37.Bg5 Qf8 38.Qh4 Ra7 39.Re3 Nxc4 40.Nxc4 Rd7 41.Nd6 Nb5 42.Nxb5 Bxb5 43.Re1 c4 44.bxc4 Bxc4 45.Qg3 Rd3 46.Re3 Rd4")
    diagrams["ex1-3"] = {
        "title": "Exercise 1-3: Prié - Flear (Move 47)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Game 4: Prié - Flear",
        "caption": "Find White's queen manoeuvre that paralyzes Black and targets the back rank."
    }

    # ex1-4: Game 5 after 12...Qxc5 (White to move)
    b = chess.Board()
    push_moves(b, "1.d4 Nf6 2.Bf4 e6 3.e3 c5 4.c3 Nc6 5.Nf3 d5 6.Nbd2 Bd6 7.Bg3 O-O 8.Bd3 Qe7 9.Ne5 Nd7 10.Nxd7 Bxd7 11.Bxd6 Qxd6 12.dxc5 Qxc5")
    diagrams["ex1-4"] = {
        "title": "Exercise 1-4: Prié - Svetushkin (Move 13)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Game 5: Prié - Svetushkin",
        "caption": "Execute the devastating bishop sacrifice that shatters Black's king shelter."
    }

    # ex1-5: Game 6 after 14...Be8 (White to move)
    b = chess.Board()
    push_moves(b, "1.Nf3 Nf6 2.d4 d5 3.Bf4 e6 4.e3 c5 5.c3 Nc6 6.Nbd2 Be7 7.Bd3 Qb6 8.Qb1 Bd7 9.h3 Rc8 10.O-O cxd4 11.exd4 Na5 12.Re1 Bb5 13.Bc2 O-O 14.a4 Be8")
    diagrams["ex1-5"] = {
        "title": "Exercise 1-5: Larsen - Garcia Padron (Move 15)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Game 6: Larsen - Garcia Padron",
        "caption": "Find Larsen's space-gaining thrust on the queenside that establishes full positional dominance."
    }

    # ex1-6: Game 7 after 20...Re8? (White to move)
    b = chess.Board()
    push_moves(b, "1.d4 e6 2.Nf3 c5 3.c3 d5 4.Bf4 Nc6 5.e3 Nf6 6.Nbd2 Be7 7.Bd3 O-O 8.O-O b6 9.Qb1 Bb7 10.Ne5 Qc8 11.Bg3 g6 12.f4 Nh5 13.Be1 cxd4 14.exd4 Nxe5 15.fxe5 Ba6 16.g4 Ng7 17.Nf3 Ne8 18.Bd2 f5 19.exf6 Nxf6 20.Bh6 Re8")
    diagrams["ex1-6"] = {
        "title": "Exercise 1-6: Stefanova - Rodriguez Lopez (Move 21)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Game 7: Stefanova - Rodriguez Lopez",
        "caption": "Calculate the tactical destruction of Black's g6 pawn that finishes the game immediately."
    }

    # ex1-7: Game 8 after 8...Ng4? (White to move)
    b = chess.Board()
    push_moves(b, "1.d4 d5 2.Nf3 Nf6 3.Bf4 e6 4.e3 Be7 5.Bd3 c5 6.c3 Nc6 7.Nbd2 O-O 8.h4 Ng4")
    diagrams["ex1-7"] = {
        "title": "Exercise 1-7: Bruno - Opacic (Move 9)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Game 8: Bruno - Opacic",
        "caption": "Black has played carelessly on the flank. Deliver the decisive tactical punishment."
    }

    # ex1-8: Game 9 after 16...Re8 (White to move)
    b = chess.Board()
    push_moves(b, "1.d4 Nf6 2.Nf3 e6 3.Bf4 c5 4.e3 Nc6 5.Nbd2 d5 6.c3 Be7 7.Bd3 b6 8.Ne5 Nxe5 9.dxe5 Nd7 10.c4 Nf8 11.Bg3 Ng6 12.cxd5 exd5 13.e4 d4 14.O-O O-O 15.f4 Qc7 16.Qh5 Re8")
    diagrams["ex1-8"] = {
        "title": "Exercise 1-8: Agamaliev - Abbasov (Move 17)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Game 9: Agamaliev - Abbasov",
        "caption": "Find the devastating central pawn break that blows apart Black's entire defense."
    }

    # Lichess Exercises (lic-1 through lic-24)
    lic_path = "chapters/lakdawala_london_system/Chapter01_1_d5_with_early_e6/lichess_exercises.json"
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

    out_json = "chapters/lakdawala_london_system/Chapter01_1_d5_with_early_e6/diagrams.json"
    with open(out_json, 'w', encoding='utf-8') as f:
        json.dump(diagrams, f, indent=2)

    print(f"Successfully generated {len(diagrams)} diagram FENs in {out_json}")

if __name__ == '__main__':
    main()
