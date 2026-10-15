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

    # 3-1: Austrian Attack 5.Bd3 Tabiya (after 5...e5)
    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.Bd3 e5")
    diagrams["3-1"] = {
        "title": "The Austrian Attack 5.Bd3 Tabiya (after 5...e5!)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Theory Overview",
        "caption": "Black's hallmark counter-thrust! Challenging White's center immediately without fear of early kingside attacks."
    }

    # 3-2: Game 17 (Sion Castro - Azmaiparashvili after 11...Nc5!?)
    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.Bd3 e5 6.Nf3 exd4 7.Nxd4 g6 8.Nf3 Bg7 9.O-O O-O 10.Qe1 Nbd7 11.f5 Nc5")
    diagrams["3-2"] = {
        "title": "Sion Castro - Azmaiparashvili (after 11...Nc5!?)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Model Game 17: Sion Castro - Azmaiparashvili",
        "caption": "Black activates the knight towards d3 and e4, challenging White's aggressive f-pawn push."
    }

    # 3-3: Game 18 (Hungaski - Felgaer after 20.Bxb5!)
    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.Bd3 e5 6.Nf3 exd4 7.Nxd4 g6 8.O-O Bg7 9.Kh1 O-O 10.Be3 Re8 11.Qd2 Nbd7 12.a3 Qc7 13.Nf3 b5 14.Bd4 Bh6 15.Qf2 Bxf4 16.Qh4 Be5 17.Bxe5 dxe5 18.Ng5 Kg7 19.Nxf7 Ng8 20.Bxb5")
    diagrams["3-3"] = {
        "title": "Hungaski - Felgaer (after 20.Bxb5!)",
        "fen": b.fen(),
        "to_move": "Black",
        "source": "Model Game 18: Hungaski - Felgaer",
        "caption": "White executes an aggressive clearance sacrifice for d5, but Black defends accurately."
    }

    # 3-4: Game 19 (Lovlu - Murshed after 18...b4!)
    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.Bd3 e5 6.Nf3 exd4 7.Nxd4 g6 8.Nb3 Qc7 9.O-O Bg7 10.Kh1 O-O 11.Be3 Nbd7 12.a4 b6 13.Qd2 a6 14.Be2 Re8 15.Bf3 Bb7 16.Rad1 Bf8 17.g4 b5 18.Qg2 b4")
    diagrams["3-4"] = {
        "title": "Lovlu - Murshed (after 18...b4!)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Model Game 19: Lovlu - Murshed",
        "caption": "Black's queenside minority expansion kicks the defending knight, shattering White's center."
    }

    # 3-5: Game 20 (Sjugirov - Bocharov after 20...d5!)
    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.Bd3 e5 6.Nf3 exd4 7.Nxd4 g6 8.h3 Bg7 9.Be3 O-O 10.O-O Nbd7 11.Qf3 Re8 12.Rad1 Qc7 13.g4 b5 14.g5 Nh5 15.f5 Ne5 16.Qg2 Bb7 17.f6 Bf8 18.Be2 b4 19.Nb1 c5 20.Nb3 d5")
    diagrams["3-5"] = {
        "title": "Sjugirov - Bocharov (after 20...d5!)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Model Game 20: Sjugirov - Bocharov",
        "caption": "The classical principle: meet a wing attack with a central counter-break!"
    }

    # 3-6: Game 21 (Vaseptsov - Kabanov after 14...Bg4!)
    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.Bd3 e5 6.Nf3 exd4 7.Nxd4 g6 8.Be3 Bg7 9.Qe2 O-O 10.Nb3 Qc7 11.O-O b5 12.Rae1 Re8 13.Qf3 b4 14.Nd1 Bg4")
    diagrams["3-6"] = {
        "title": "Vaseptsov - Kabanov (after 14...Bg4!)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Model Game 21: Vaseptsov - Kabanov",
        "caption": "Black exploits White's loose queen placement to win a critical central pawn."
    }

    # 3-7: Game 22 (Garcia Albarracin - Garcia del Castillo after 19...Qxf6!)
    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.Bd3 e5 6.Nf3 exd4 7.Nxd4 g6 8.Qe2 Bg7 9.e5 dxe5 10.Nb3 Qc7 11.fxe5 Ng4 12.Bf4 O-O 13.O-O Bxe5 14.g3 Be6 15.Ne4 Nd7 16.Rae1 Rae8 17.Nbc5 Nxc5 18.Bxe5 Qxe5 19.Nf6+ Qxf6")
    diagrams["3-7"] = {
        "title": "Garcia Albarracin - Garcia del Castillo (after 19...Qxf6!)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Model Game 22: Garcia Albarracin - Garcia del Castillo",
        "caption": "The stunning queen sacrifice that shatters White's combination and leaves Black with overwhelming material."
    }

    # 3-8: Game 23 (Motsar - Ianov after 41...Bxg4!)
    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.Bd3 e5 6.Nf3 exd4 7.Nxd4 g6 8.O-O Bg7 9.Kh1 O-O 10.f5 Nbd7 11.Qe1 a6 12.Qh4 c5 13.Nf3 b5 14.Nd5 Nxd5 15.exd5 c4 16.Be4 Nf6 17.Bd2 Qd8 18.fxg6 fxg6 19.Ng5 Ra7 20.Bc3 Nh5 21.Rxf8+ Bxf8 22.Qf2 Re7 23.Rf1 Bg7 24.Bxg7 Kxg7 25.Nf7 Qf8 26.Qd4+ Re5 27.Rf3 Qxf7 28.Rxf7+ Kxf7 29.Qf2+ Nf6 30.Bf3 Ke7 31.Qa7+ Bd7 32.h3 h5 33.Qxa6 g5 34.g4 hxg4 35.hxg4 Re1+ 36.Kg2 Rc1 37.c3 Rc2+ 38.Kg3 Rxb2 39.Qa7 Rc2 40.Qe3+ Kf7 41.a3 Bxg4")
    diagrams["3-8"] = {
        "title": "Motsar - Ianov (after 41...Bxg4!)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Model Game 23: Motsar - Ianov",
        "caption": "Lightning out of a clear blue sky! Exploiting tactical geometry to win White's remaining pawns."
    }

    # 3-9: Game 24 (Tal - Rivas Pastor after 30.a3!!)
    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.Bd2 e5 6.Nf3 exd4 7.Nxd4 Qb6 8.Nb3 a5 9.Rb1 a4 10.Nc1 g6 11.Qf3 Bg7 12.Bd3 O-O 13.N1e2 Bg4 14.Qg3 Bxe2 15.Nxe2 Nbd7 16.Qf3 Nc5 17.Be3 Nfxe4 18.Qxe4 Rfe8 19.Bxc5 dxc5 20.Qc4 Qa7 21.b4 axb3 22.Qxb3 b5 23.c4 Qa5+ 24.Kf1 Rad8 25.Rd1 Rb8 26.Qc2 bxc4 27.Bxc4 Rb2 28.Qc1 Qb4 29.h4 Re4 30.a3")
    diagrams["3-9"] = {
        "title": "Tal - Rivas Pastor (after 30.a3!!)",
        "fen": b.fen(),
        "to_move": "Black",
        "source": "Model Game 24: Tal - Rivas Pastor",
        "caption": "Mikhail Tal conjures up a brilliant interference resource to defuse Black's kingside pressure."
    }

    # 3-10: Game 25 (Andrades Campo - Felgaer after 11...Bb4+!)
    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.Bd2 e5 6.fxe5 dxe5 7.dxe5 Ng4 8.Nd5 Qd8 9.Bg5 Qa5+ 10.Bd2 Qd8 11.Bg5 Bb4+")
    diagrams["3-10"] = {
        "title": "Andrades Campo - Felgaer (after 11...Bb4+!)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Model Game 25: Andrades Campo - Felgaer",
        "caption": "Black declines White's perpetual repetition and plays for a win with an active bishop interposition."
    }

    # 3-11: Game 26 (Fernandez Aguado - Rivas Pastor after 37...Rd8!)
    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.Bd2 e5 6.fxe5 dxe5 7.Nd5 Qd8 8.Nxf6+ Qxf6 9.Nf3 exd4 10.Bc4 Bg4 11.O-O Nd7 12.Qe1 Qe7 13.Nxd4 Ne5 14.Bb3 O-O-O 15.Be3 Qc7 16.Nf5 Bxf5 17.exf5 Ng4 18.Bf4 Bd6 19.Qg3 Bxf4 20.Qxf4 Ne5 21.f6 gxf6 22.Qxf6 Kb8 23.Rae1 Rhe8 24.h3 a5 25.Bxf7 Nxf7 26.Rxe8 Rxe8 27.Qxf7 Qb6+ 28.Kh2 Re2 29.Qg7 Rxc2 30.Qe5+ Ka7 31.Rf8 Rxb2 32.a4 Rb1 33.Kg3 Rd1 34.Qb8+ Ka6 35.Kh4 Qe3 36.Rf4 Qe7+ 37.Kg3 Rd8")
    diagrams["3-11"] = {
        "title": "Fernandez Aguado - Rivas Pastor (after 37...Rd8!)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Model Game 26: Fernandez Aguado - Rivas Pastor",
        "caption": "The incredible queen trap! White's centralized queen is completely surrounded on the open board."
    }

    # 3-12: Game 27 (Schulz - Conquest after 25...Bxb2+!)
    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.Bd3 e5 6.dxe5 dxe5 7.f5 b5 8.Bd2 b4 9.Nce2 Qb6 10.Ng3 Bc5 11.Nh3 Nbd7 12.Qe2 a5 13.Nf1 Ba6 14.g4 h5 15.g5 Ng4 16.g6 fxg6 17.fxg6 Bxd3 18.cxd3 Rf8 19.O-O-O b3 20.a4 Bd4 21.Kb1 c5 22.Bg5 Qb4 23.Nd2 Nb6 24.Rhf1 Qxa4 25.Kc1 Bxb2+")
    diagrams["3-12"] = {
        "title": "Schulz - Conquest (after 25...Bxb2+!)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Model Game 27: Schulz - Conquest",
        "caption": "The thematic sacrifice shatters White's king defenses, forcing mate in three moves."
    }

    # 3-13: Game 28 (Berg - Ciemniak after 32...c5!)
    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.Bd3 e5 6.dxe5 dxe5 7.fxe5 Ng4 8.Nf3 Nxe5 9.Nxe5 Qxe5 10.O-O Bd6 11.Bf4 Qd4+ 12.Kh1 Bxf4 13.Rxf4 Be6 14.Qh5 Nd7 15.Raf1 Qe5 16.Qe2 Qc5 17.Qf2 Qxf2 18.R4xf2 Ne5 19.h3 Ke7 20.Rd1 b5 21.Rfd2 h5 22.Kg1 h4 23.Kf2 g5 24.Be2 Rag8 25.Rh1 Rg6 26.Nd1 Rhh6 27.Ne3 Rf6+ 28.Ke1 Rf4 29.Bd3 Rhf6 30.b3 a6 31.a4 bxa4 32.bxa4 c5")
    diagrams["3-13"] = {
        "title": "Berg - Ciemniak (after 32...c5!)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Model Game 28: Berg - Ciemniak",
        "caption": "Black's decisive breakthrough threat of ...c4 wins the e4 pawn and seals the endgame victory."
    }

    # 8 Book Exercises (ex3-1 through ex3-8)
    # ex3-1: Sjugirov - Bocharov (after 31.Qc7)
    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.Bd3 e5 6.Nf3 exd4 7.Nxd4 g6 8.h3 Bg7 9.Be3 O-O 10.O-O Nbd7 11.Qf3 Re8 12.Rad1 Qc7 13.g4 b5 14.g5 Nh5 15.f5 Ne5 16.Qg2 Bb7 17.f6 Bf8 18.Be2 b4 19.Nb1 c5 20.Nb3 d5 21.Bxh5 gxh5 22.exd5 Rad8 23.Bf4 c4 24.Nd4 Rxd5 25.Qg3 Qd7 26.c3 Nd3 27.Rd2 Re4 28.Bb8 Rdxd4 29.cxd4 Qxd4+ 30.Kh2 Re3 31.Qc7")
    diagrams["ex3-1"] = {
        "title": "Exercise 3-1: Sjugirov - Bocharov (Move 31)",
        "fen": b.fen(),
        "to_move": "Black",
        "source": "Model Game 20: Sjugirov - Bocharov",
        "caption": "Black to move and deliver a forced checkmate in four moves!"
    }

    # ex3-2: Hungaski - Felgaer (after 19...Ng8)
    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.Bd3 e5 6.Nf3 exd4 7.Nxd4 g6 8.O-O Bg7 9.Kh1 O-O 10.Be3 Re8 11.Qd2 Nbd7 12.a3 Qc7 13.Nf3 b5 14.Bd4 Bh6 15.Qf2 Bxf4 16.Qh4 Be5 17.Bxe5 dxe5 18.Ng5 Kg7 19.Nxf7 Ng8")
    diagrams["ex3-2"] = {
        "title": "Exercise 3-2: Hungaski - Felgaer (Move 20)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Model Game 18: Hungaski - Felgaer",
        "caption": "Find White's dynamic clearance sacrifice to bring fresh pieces into the attack."
    }

    # ex3-3: Lovlu - Murshed (after 21.bxc3)
    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.Bd3 e5 6.Nf3 exd4 7.Nxd4 g6 8.Nb3 Qc7 9.O-O Bg7 10.Kh1 O-O 11.Be3 Nbd7 12.a4 b6 13.Qd2 a6 14.Be2 Re8 15.Bf3 Bb7 16.Rad1 Bf8 17.g4 b5 18.Qg2 b4 19.g5 bxc3 20.gxf6 Nxf6 21.bxc3")
    diagrams["ex3-3"] = {
        "title": "Exercise 3-3: Lovlu - Murshed (Move 21)",
        "fen": b.fen(),
        "to_move": "Black",
        "source": "Model Game 19: Lovlu - Murshed",
        "caption": "Find the tactical strike that exploits White's loose queen."
    }

    # ex3-4: Garcia Albarracin - Garcia del Castillo (after 19.Nf6+)
    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.Bd3 e5 6.Nf3 exd4 7.Nxd4 g6 8.Qe2 Bg7 9.e5 dxe5 10.Nb3 Qc7 11.fxe5 Ng4 12.Bf4 O-O 13.O-O Bxe5 14.g3 Be6 15.Ne4 Nd7 16.Rae1 Rae8 17.Nbc5 Nxc5 18.Bxe5 Qxe5 19.Nf6+")
    diagrams["ex3-4"] = {
        "title": "Exercise 3-4: Garcia Albarracin - Garcia del Castillo (Move 19)",
        "fen": b.fen(),
        "to_move": "Black",
        "source": "Model Game 22: Garcia Albarracin - Garcia del Castillo",
        "caption": "White plays 19.Nf6+. Should Black retreat the king or accept the queen sacrifice?"
    }

    # ex3-5: Tal - Rivas Pastor (after 60...Ke8)
    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.Bd2 e5 6.Nf3 exd4 7.Nxd4 Qb6 8.Nb3 a5 9.Rb1 a4 10.Nc1 g6 11.Qf3 Bg7 12.Bd3 O-O 13.N1e2 Bg4 14.Qg3 Bxe2 15.Nxe2 Nbd7 16.Qf3 Nc5 17.Be3 Nfxe4 18.Qxe4 Rfe8 19.Bxc5 dxc5 20.Qc4 Qa7 21.b4 axb3 22.Qxb3 b5 23.c4 Qa5+ 24.Kf1 Rad8 25.Rd1 Rb8 26.Qc2 bxc4 27.Bxc4 Rb2 28.Qc1 Qb4 29.h4 Re4 30.a3 Qb8 31.Rh3 Qe8 32.Nc3 Rxc4 33.Qxb2 Rxf4+ 34.Rf3 Rxh4 35.Qe2 Rh1+ 36.Kf2 Bd4+ 37.Rxd4 Qxe2+ 38.Nxe2 cxd4 39.Nxd4 c5 40.Nc6 Ra1 41.Rc3 Ra2+ 42.Kf3 f5 43.Na7 Kg7 44.Nb5 h5 45.g3 g5 46.Rxc5 Kf6 47.Rc3 g4+ 48.Kf4 Rf2+ 49.Ke3 Rg2 50.Kd4 f4 51.Rc6+ Kg5 52.Rc5+ Kh6 53.gxf4 h4 54.Ke5 h3 55.Nd6 h2 56.Nf5+ Kg6 57.Rc6+ Kf7 58.Rc7+ Kg8 59.Nh6+ Kf8 60.Kf6 Ke8")
    diagrams["ex3-5"] = {
        "title": "Exercise 3-5: Tal - Rivas Pastor (Move 61)",
        "fen": b.fen(),
        "to_move": "White",
        "source": "Model Game 24: Tal - Rivas Pastor",
        "caption": "Find Mikhail Tal's killer knight move that either mates or wipes out Black's pawns."
    }

    # ex3-6: Fernandez Aguado - Rivas Pastor (after 36.Rf4)
    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.Bd2 e5 6.fxe5 dxe5 7.Nd5 Qd8 8.Nxf6+ Qxf6 9.Nf3 exd4 10.Bc4 Bg4 11.O-O Nd7 12.Qe1 Qe7 13.Nxd4 Ne5 14.Bb3 O-O-O 15.Be3 Qc7 16.Nf5 Bxf5 17.exf5 Ng4 18.Bf4 Bd6 19.Qg3 Bxf4 20.Qxf4 Ne5 21.f6 gxf6 22.Qxf6 Kb8 23.Rae1 Rhe8 24.h3 a5 25.Bxf7 Nxf7 26.Rxe8 Rxe8 27.Qxf7 Qb6+ 28.Kh2 Re2 29.Qg7 Rxc2 30.Qe5+ Ka7 31.Rf8 Rxb2 32.a4 Rb1 33.Kg3 Rd1 34.Qb8+ Ka6 35.Kh4 Qe3 36.Rf4")
    diagrams["ex3-6"] = {
        "title": "Exercise 3-6: Fernandez Aguado - Rivas Pastor (Move 36)",
        "fen": b.fen(),
        "to_move": "Black",
        "source": "Model Game 26: Fernandez Aguado - Rivas Pastor",
        "caption": "Black to play and trap White's queen in broad daylight!"
    }

    # ex3-7: Schulz - Conquest (after 25.Kc1)
    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.Bd3 e5 6.dxe5 dxe5 7.f5 b5 8.Bd2 b4 9.Nce2 Qb6 10.Ng3 Bc5 11.Nh3 Nbd7 12.Qe2 a5 13.Nf1 Ba6 14.g4 h5 15.g5 Ng4 16.g6 fxg6 17.fxg6 Bxd3 18.cxd3 Rf8 19.O-O-O b3 20.a4 Bd4 21.Kb1 c5 22.Bg5 Qb4 23.Nd2 Nb6 24.Rhf1 Qxa4 25.Kc1")
    diagrams["ex3-7"] = {
        "title": "Exercise 3-7: Schulz - Conquest (Move 25)",
        "fen": b.fen(),
        "to_move": "Black",
        "source": "Model Game 27: Schulz - Conquest",
        "caption": "Black to play and force checkmate in three moves!"
    }

    # ex3-8: Berg - Ciemniak (after 32.bxa4)
    b = chess.Board()
    push_moves(b, "1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.f4 Qa5 5.Bd3 e5 6.dxe5 dxe5 7.fxe5 Ng4 8.Nf3 Nxe5 9.Nxe5 Qxe5 10.O-O Bd6 11.Bf4 Qd4+ 12.Kh1 Bxf4 13.Rxf4 Be6 14.Qh5 Nd7 15.Raf1 Qe5 16.Qe2 Qc5 17.Qf2 Qxf2 18.R4xf2 Ne5 19.h3 Ke7 20.Rd1 b5 21.Rfd2 h5 22.Kg1 h4 23.Kf2 g5 24.Be2 Rag8 25.Rh1 Rg6 26.Nd1 Rhh6 27.Ne3 Rf6+ 28.Ke1 Rf4 29.Bd3 Rhf6 30.b3 a6 31.a4 bxa4 32.bxa4")
    diagrams["ex3-8"] = {
        "title": "Exercise 3-8: Berg - Ciemniak (Move 32)",
        "fen": b.fen(),
        "to_move": "Black",
        "source": "Model Game 28: Berg - Ciemniak",
        "caption": "How does Black make decisive progress on the queenside?"
    }

    # Lichess Exercises (lic-1 through lic-24)
    lic_path = "chapters/lakdawala_1_d6/Chapter03_Austrian_Attack_5_Bd3_and_Others/lichess_exercises.json"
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
    out_json = "chapters/lakdawala_1_d6/Chapter03_Austrian_Attack_5_Bd3_and_Others/diagrams.json"
    with open(out_json, 'w', encoding='utf-8') as f:
        json.dump(diagrams, f, indent=2)

    print(f"Successfully generated {len(diagrams)} diagram FENs in {out_json}")

    # Render board images
    config_path = 'templates/config.json'
    with open(config_path, 'r', encoding='utf-8') as f:
        config = json.load(f)

    out_dir = "chapters/lakdawala_1_d6/Chapter03_Austrian_Attack_5_Bd3_and_Others/build/diagrams"
    os.makedirs(out_dir, exist_ok=True)

    print(f"Rendering {len(diagrams)} board images into {out_dir}...")
    for name, data in diagrams.items():
        fen = data['fen']
        out_file = os.path.join(out_dir, f"{name}.png")
        create_board(fen, out_file, config)

    print("All board images rendered successfully!")

if __name__ == '__main__':
    main()
