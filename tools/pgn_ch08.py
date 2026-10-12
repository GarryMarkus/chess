"""
Chapter 8: Centralizing the Pieces - Complete PGN Generator
Theory (8-1 to 8-8), Book Exercises (ex8-1 to ex8-12), and Lichess Exercises (24)
Includes full explanations, coach's notes, variations, and visual board arrows.
"""

import os
import sys
import chess
import chess.pgn

# Add tools to path if running directly
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pgn_utils import create_game, add_san_move, process_lichess_exercises, save_pgn_file


def build_ch08_theory():
    games = []

    # ----------------------------------------------------
    # Diag 8-1: S.Tarrasch – A.Rubinstein, San Sebastian 1912 (Part 1)
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - King & Bishop in Endgame",
            "Site": "San Sebastian",
            "Date": "1912.??.??",
            "Round": "8.01",
            "White": "S.Tarrasch",
            "Black": "A.Rubinstein",
            "Result": "0-1",
            "FEN": "3r4/1r3kp1/b4p2/p2p4/3b1P2/3P1BP1/P1R2NK1/3R4 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Theory",
            "Topic": "Centralizing the Bishop & King in the Endgame"
        },
        fen="3r4/1r3kp1/b4p2/p2p4/3b1P2/3P1BP1/P1R2NK1/3R4 b - - 0 1",
        comment=(
            "CHAPTER 08: CENTRALIZING THE PIECES\n\n"
            "THEORY CONCEPT: KING AND BISHOP CENTRALIZATION IN THE ENDGAME\n\n"
            "The dark-squared bishop is occupying a powerful post on d4 in the centre, "
            "and its influence can be felt on both wings. Rubinstein very cleverly makes use "
            "of this advantage by exchanging rooks to activate his king."
        ),
        csl=["Gd4", "Ge5", "Gd6"],
        cal=["d4b2", "d4g1", "f7e6"]
    )
    b1 = g1.board()
    n1 = g1
    n1, _ = add_san_move(n1, b1, "Rb2", "Black wants to exchange rooks to activate his king in the centre.", csl=["Gb2"], cal=["b7b2"], nags=[1])
    n1, _ = add_san_move(n1, b1, "Rxb2", "White captures on b2.")
    n1, _ = add_san_move(n1, b1, "Bxb2", "Black recaptures with the bishop.")
    n1, _ = add_san_move(n1, b1, "Rd2", "White challenges the bishop.")
    n1, _ = add_san_move(n1, b1, "Bd4", "The bishop returns to its dominant central post on d4.", csl=["Gd4"], nags=[1])
    n1, _ = add_san_move(n1, b1, "Nh3", "4.Rc2 would be better.", nags=[5])
    n1, _ = add_san_move(n1, b1, "Ke6", "The black king marches forward towards the centre!", csl=["Ge6"], cal=["f7e6"], nags=[1])
    n1, _ = add_san_move(n1, b1, "Rc2", "White prepares to contest the c-file.")
    n1, _ = add_san_move(n1, b1, "Kd6", "Centralization complete! The king controls vital squares d5, c5, e5.", csl=["Gd6", "Gd4"], nags=[17])
    n1, _ = add_san_move(n1, b1, "f5", "White tries to disrupt Black's pawns.", nags=[5])
    n1, _ = add_san_move(n1, b1, "Rc8", "Black seizes the c-file.", csl=["Gc8"], cal=["d8c8"], nags=[1])
    n1, _ = add_san_move(n1, b1, "Bd1", "White retreats the bishop.")
    n1, _ = add_san_move(n1, b1, "Rxc2+", "Exchanging the second pair of rooks.")
    n1, _ = add_san_move(n1, b1, "Bxc2", "White recaptures.")
    n1, _ = add_san_move(n1, b1, "Ke5", "The black king invades deeper into the heart of White's camp!", csl=["Ge5"], cal=["d6e5"], nags=[1])
    n1, _ = add_san_move(n1, b1, "g4", "White plays a waiting pawn move.")
    n1, _ = add_san_move(n1, b1, "Be3", "Controlling key diagonals and restraining White's pieces.")
    n1, _ = add_san_move(n1, b1, "Kf3", "White's king is forced onto the defense.")
    n1, _ = add_san_move(n1, b1, "Kd4", "The king reaches d4! An absolute monster in the endgame.", csl=["Gd4"], cal=["e5d4"], nags=[17])
    games.append(g1)

    # ----------------------------------------------------
    # Diag 8-2: S.Tarrasch – A.Rubinstein, San Sebastian 1912 (Part 2)
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - King Invasion",
            "Site": "San Sebastian",
            "Date": "1912.??.??",
            "Round": "8.02",
            "White": "S.Tarrasch",
            "Black": "A.Rubinstein",
            "Result": "0-1",
            "FEN": "8/6p1/b4p2/p2p1P2/3k2P1/3PbK1N/P1B5/8 w - - 0 11",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Theory",
            "Topic": "King invasion decides the endgame"
        },
        fen="8/6p1/b4p2/p2p1P2/3k2P1/3PbK1N/P1B5/8 w - - 0 11",
        comment=(
            "The king's invasion of the centre decides the game. Black won this endgame easily.\n\n"
            "COACH'S NOTE:\n"
            "In the endgame, centralizing your king is paramount! From d4 or e5, a centralized "
            "king controls key breakout squares, supports friendly passed pawns, and denies "
            "the opponent's pieces any counterplay."
        ),
        csl=["Gd4", "Ge3"],
        cal=["d4d3", "e3c1"]
    )
    b2 = g2.board()
    n2 = g2
    n2, _ = add_san_move(n2, b2, "Ke2", "White tries to defend d3.")
    n2, _ = add_san_move(n2, b2, "Bc1", "Black infiltrates with the bishop, completely paralyzing White.", csl=["Gc1"], nags=[1])
    n2, _ = add_san_move(n2, b2, "Kd1", "White's king is driven back.")
    n2, _ = add_san_move(n2, b2, "Bb2", "Black dominates the entire board.", nags=[17])
    games.append(g2)

    # ----------------------------------------------------
    # Diag 8-3: P.Keres – R.Fischer, Curacao 1962
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Queen Centralization Save",
            "Site": "Curacao",
            "Date": "1962.??.??",
            "Round": "8.03",
            "White": "P.Keres",
            "Black": "R.Fischer",
            "Result": "1/2-1/2",
            "FEN": "8/p2B3k/1p6/1P6/7K/6Q1/6p1/5q2 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Theory",
            "Topic": "Queen Centralization Saves the Game"
        },
        fen="8/p2B3k/1p6/1P6/7K/6Q1/6p1/5q2 w - - 0 1",
        comment=(
            "Sudden centralization of his queen saved White in this famous game!\n"
            "Fischer was only expecting 1.Bf5+? Qxf5 2.Qxg2 Qf4+! winning for Black.\n"
            "Instead, Keres found the extraordinary 1.Qe5!! dominating the board."
        ),
        csl=["Ge5", "Gg3"],
        cal=["g3e5"]
    )
    b3 = g3.board()
    n3 = g3
    n3, _ = add_san_move(n3, b3, "Qe5", "Sudden queen centralization! Controls e8, g7, f6, e7.", csl=["Ge5"], cal=["g3e5"], nags=[3])

    # Fischer's game continuation 1...Qh1+
    m_b = b3.copy()
    m_n, _ = add_san_move(n3, m_b, "Qh1+", "Fischer gives check.")
    m_n, _ = add_san_move(m_n, m_b, "Bh3", "White blocks the check.")
    m_n, _ = add_san_move(m_n, m_b, "Qxh3+", "Black captures on h3.")
    m_n, _ = add_san_move(m_n, m_b, "Kxh3", "Recapture.")
    m_n, _ = add_san_move(m_n, m_b, "g1=Q", "Black queens the pawn.")
    m_n, _ = add_san_move(m_n, m_b, "Qe7+", "Perpetual check or queen trade.", csl=["Ge7"], nags=[1])
    m_n, _ = add_san_move(m_n, m_b, "Kh8", "King moves away.")
    m_n, _ = add_san_move(m_n, m_b, "Qf8+", "Continuous checks.")
    m_n, _ = add_san_move(m_n, m_b, "Kh7", "King moves.")
    m_n, _ = add_san_move(m_n, m_b, "Qf7+", "6...Qg7 7.Qxg7+ Kxg7 8.Kg3 Kf6 9.Kf4!= with the opposition, drawn pawn ending.", nags=[10])

    # Main variation 1...Qf2+
    v1_b = b3.copy()
    v1_n, _ = add_san_move(n3, v1_b, "Qf2+", "The main defensive try for Black.")
    v1_n, _ = add_san_move(v1_n, v1_b, "Kh3", "King steps up.")
    v1_n, _ = add_san_move(v1_n, v1_b, "g1=Q", "Promoting to a queen.")
    v1_n, _ = add_san_move(v1_n, v1_b, "Bf5+", "White forces stalemate motifs!", nags=[1])
    v1_n, _ = add_san_move(v1_n, v1_b, "Kh6", "If 3...Qxf5+ 4.Qxf5+ Qg6 5.Qxg6+ Kxg6 6.Kg4= with opposition draw.")
    v1_n, _ = add_san_move(v1_n, v1_b, "Qf6+", "White's queen remains centralized and relentlessly checking.", csl=["Qf6"], nags=[1])
    v1_n, _ = add_san_move(v1_n, v1_b, "Kh5", "King forced to h5.")
    v1_n, _ = add_san_move(v1_n, v1_b, "Bg6+", "Deflection!", nags=[1])
    v1_n, _ = add_san_move(v1_n, v1_b, "Qxg6", "Black must take.")
    v1_n, _ = add_san_move(v1_n, v1_b, "Qg5+", "Stalemate sacrifice! 6...Kxg5 is stalemate!", csl=["Gg5"], nags=[3])

    games.append(g3)

    # ----------------------------------------------------
    # Diag 8-4: A.Nimzowitsch – V.Vukovic, Kecskemet 1927 (Part 1)
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Tactical Centralization",
            "Site": "Kecskemet",
            "Date": "1927.??.??",
            "Round": "8.04",
            "White": "A.Nimzowitsch",
            "Black": "V.Vukovic",
            "Result": "1-0",
            "FEN": "4r1k1/7p/2q5/2p1pQ2/8/P7/6PP/2R4K w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Theory",
            "Topic": "Tactical Motifs in the Struggle for the Centre"
        },
        fen="4r1k1/7p/2q5/2p1pQ2/8/P7/6PP/2R4K w - - 0 1",
        comment=(
            "The black queen on c6 is very active. White exploits tactical motifs "
            "to win the struggle in the centre and establish absolute domination."
        ),
        csl=["Gh5", "Gc5"],
        cal=["f5h5", "c1c5"]
    )
    b4 = g4.board()
    n4 = g4
    n4, _ = add_san_move(n4, b4, "Qh5", "Threatening to win a pawn after 2.Rxc5 Qxc5 3.Qxe8+.", csl=["Gh5"], cal=["f5h5"], nags=[1])
    n4, _ = add_san_move(n4, b4, "Re7", "Black protects e8 and defends.")
    n4, _ = add_san_move(n4, b4, "Rd1", "Intending Rd8+.", cal=["d1d8"], nags=[1])
    n4, _ = add_san_move(n4, b4, "Qg6", "Black offers a queen trade to relieve pressure.")
    n4, _ = add_san_move(n4, b4, "Qf3", "Intending Qf8+.", cal=["f3f8"], nags=[1])
    n4, _ = add_san_move(n4, b4, "Kg7", "King moves away from the back rank.")
    n4, _ = add_san_move(n4, b4, "Qd5", "The culmination of White's plan: absolute queen centralization!", csl=["Gd5"], cal=["f3d5"], nags=[3])
    games.append(g4)

    # ----------------------------------------------------
    # Diag 8-5: A.Nimzowitsch – V.Vukovic, Kecskemet 1927 (Part 2)
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Queen Domination",
            "Site": "Kecskemet",
            "Date": "1927.??.??",
            "Round": "8.05",
            "White": "A.Nimzowitsch",
            "Black": "V.Vukovic",
            "Result": "1-0",
            "FEN": "8/4r1kp/6q1/2pQp3/8/P7/6PP/3R3K b - - 0 4",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Theory",
            "Topic": "Centralized Queen Dominating the Board"
        },
        fen="8/4r1kp/6q1/2pQp3/8/P7/6PP/3R3K b - - 0 4",
        comment=(
            "Now compare this position with Diagram 8-4! White's queen has taken command "
            "of the ideal central square d5, from which she radiates power in all directions."
        ),
        csl=["Gd5", "Gc5", "Ge5"],
        cal=["d5c5", "d5e5"]
    )
    b5 = g5.board()
    n5 = g5
    n5, _ = add_san_move(n5, b5, "Qh5", "Black's queen tries to find an outpost on the flank.")
    n5, _ = add_san_move(n5, b5, "Rd3", "White prepares Rg3.", cal=["d1d3", "d3g3"], nags=[1])
    n5, _ = add_san_move(n5, b5, "Qf7", "Black's queen retreats.")
    n5, _ = add_san_move(n5, b5, "Rg3+", "Check, driving the king into the corner.")
    n5, _ = add_san_move(n5, b5, "Kh8", "King steps aside.")
    n5, _ = add_san_move(n5, b5, "Qxc5", "Capturing the c5-pawn while keeping total control.", csl=["Gc5"], nags=[1])
    n5, _ = add_san_move(n5, b5, "Qf1+", "Spite check.")
    n5, _ = add_san_move(n5, b5, "Qg1", "White calmly blocks.")
    n5, _ = add_san_move(n5, b5, "Rf7", "Rook defends.")
    n5, _ = add_san_move(n5, b5, "h3", "Loft for the king.")
    n5, _ = add_san_move(n5, b5, "e4", "Black pushes the passed pawn in desperation.")
    n5, _ = add_san_move(n5, b5, "Kh2", "King steps to safety. White won easily in the endgame.", nags=[16])
    games.append(g5)

    # ----------------------------------------------------
    # Diag 8-6: H.Pillsbury – G.Marco, Paris 1900 (Part 1)
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Pillsbury's Strategy",
            "Site": "Paris",
            "Date": "1900.??.??",
            "Round": "8.06",
            "White": "H.Pillsbury",
            "Black": "G.Marco",
            "Result": "1-0",
            "FEN": "rn1q1rk1/pbp1bppp/1p3n2/3pN1B1/3P4/2NBP3/PP3PPP/R2QK2R b KQ - 0 9",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Theory",
            "Topic": "Posting up a Knight on e5"
        },
        fen="rn1q1rk1/pbp1bppp/1p3n2/3pN1B1/3P4/2NBP3/PP3PPP/R2QK2R b KQ - 0 9",
        comment=(
            "PILLSBURY'S FAVOURITE STRATEGY: 'POSTING UP'\n\n"
            "1.d4 d5 2.c4 e6 3.Nc3 Nf6 4.Bg5 Be7 5.e3 O-O 6.Nf3 b6 7.Bd3 Bb7 8.cxd5 exd5 9.Ne5\n"
            "The knight is supported first by d4 and later by f4. A knight in the centre "
            "commands 8 squares and serves as the pivot for kingside assault."
        ),
        csl=["Ge5", "Gd4", "Gf4"],
        cal=["f2f4", "e5d7"]
    )
    b6 = g6.board()
    n6 = g6
    n6, _ = add_san_move(n6, b6, "Nbd7", "Developing the knight.")
    n6, _ = add_san_move(n6, b6, "f4", "Anchoring the e5-knight permanently with the f-pawn!", csl=["Gf4", "Ge5"], nags=[1])
    n6, _ = add_san_move(n6, b6, "c5", "Challenging the d4-pawn.")
    n6, _ = add_san_move(n6, b6, "O-O", "White completes kingside development.", nags=[1])
    n6, _ = add_san_move(n6, b6, "c4", "A fatal mistake! Releasing central tension frees White's hands on the kingside.", nags=[2])
    n6, _ = add_san_move(n6, b6, "Bc2", "Bishop retreats safely along the b1-h7 diagonal.")
    n6, _ = add_san_move(n6, b6, "a6", "Black prepares queenside expansion.")
    n6, _ = add_san_move(n6, b6, "Qf3", "Controls e4 and eyes the kingside.", csl=["Qf3"], cal=["d1f3", "f3h3"], nags=[1])
    n6, _ = add_san_move(n6, b6, "b5", "Black continues on the flank.")
    n6, _ = add_san_move(n6, b6, "Qh3", "Directly threatening h7 and e7.", csl=["Qh3"], cal=["f3h3"], nags=[1])
    n6, _ = add_san_move(n6, b6, "g6", "Weakening the dark squares around the king.")
    games.append(g6)

    # ----------------------------------------------------
    # Diag 8-7: H.Pillsbury – G.Marco, Paris 1900 (Part 2)
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Opening Lines",
            "Site": "Paris",
            "Date": "1900.??.??",
            "Round": "8.07",
            "White": "H.Pillsbury",
            "Black": "G.Marco",
            "Result": "1-0",
            "FEN": "r2q1rk1/1b1nbp1p/p4np1/1p1pN1B1/2pP1P2/2N1P2Q/PPB3PP/R4RK1 w - - 0 15",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Theory",
            "Topic": "Sacrificial Breakthrough from Central Outpost"
        },
        fen="r2q1rk1/1b1nbp1p/p4np1/1p1pN1B1/2pP1P2/2N1P2Q/PPB3PP/R4RK1 w - - 0 15",
        comment=(
            "White uses the dominant outpost on e5 to blast open lines against the black king.\n"
            "If 14...Nxe5?, then 15.dxe5! Ne4 16.Nxe4 dxe4 17.Rad1 Qe8 18.Bxe7 Qxe7 19.Rd7 wins."
        ),
        csl=["Gf5", "Ge5"],
        cal=["f4f5", "e5d7"]
    )
    b7 = g7.board()
    n7 = g7
    n7, _ = add_san_move(n7, b7, "f5", "White opens lines for the attack!", csl=["Gf5"], cal=["f4f5"], nags=[1])
    n7, _ = add_san_move(n7, b7, "b4", "Counter-attacking White's knight.")
    n7, _ = add_san_move(n7, b7, "fxg6", "Opening the f-file.", nags=[1])
    n7, _ = add_san_move(n7, b7, "hxg6", "Black recaptures.")
    n7, _ = add_san_move(n7, b7, "Qh4", "Setting up devastating pins along the f-file.", csl=["Qh4"], nags=[1])
    n7, _ = add_san_move(n7, b7, "bxc3", "Black grabs the knight on c3.")
    n7, _ = add_san_move(n7, b7, "Nxd7", "Liquidating Black's defensive knight!", nags=[1])
    n7, _ = add_san_move(n7, b7, "Qxd7", "Queen recaptures.")
    n7, _ = add_san_move(n7, b7, "Rxf6", "Crushing exchange sacrifice destroying Black's defense!", csl=["Rf6"], cal=["f1f6"], nags=[3])
    n7, _ = add_san_move(n7, b7, "a5", "Black has no defense.")
    n7, _ = add_san_move(n7, b7, "Raf1", "Doubling rooks on the open f-file.", cal=["a1f1"], nags=[1])
    n7, _ = add_san_move(n7, b7, "Ra6", "Desperation defense.")
    games.append(g7)

    # ----------------------------------------------------
    # Diag 8-8: H.Pillsbury – G.Marco, Paris 1900 (Part 3)
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Finishing Blow",
            "Site": "Paris",
            "Date": "1900.??.??",
            "Round": "8.08",
            "White": "H.Pillsbury",
            "Black": "G.Marco",
            "Result": "1-0",
            "FEN": "5rk1/1b1qbp2/r4Rp1/p2p2B1/2pP3Q/2p1P3/PPB3PP/5RK1 w - - 2 21",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Theory",
            "Topic": "Decisive Breakthrough on the Kingside"
        },
        fen="5rk1/1b1qbp2/r4Rp1/p2p2B1/2pP3Q/2p1P3/PPB3PP/5RK1 w - - 2 21",
        comment=(
            "The final breakthrough! The knight on e5 commanded the entire board, "
            "immobilized Black's pieces, and paved the way for this devastating sacrifice."
        ),
        csl=["Gg6", "Gf8"],
        cal=["c2g6", "f6f8"]
    )
    b8 = g8.board()
    n8 = g8
    n8, _ = add_san_move(n8, b8, "Bxg6", "Decisive breakthrough sacrifice!", csl=["Gg6"], cal=["c2g6"], nags=[3])
    n8, _ = add_san_move(n8, b8, "fxg6", "Black must take.")
    n8, _ = add_san_move(n8, b8, "Rxf8+", "White captures the rook with check.", nags=[1])
    n8, _ = add_san_move(n8, b8, "Bxf8", "Bishop takes back.")
    n8, _ = add_san_move(n8, b8, "Rxf8+", "Second rook sacrifice delivers the knockout punch!", csl=["Gf8"], cal=["f1f8"], nags=[3])
    n8, _ = add_san_move(n8, b8, "Kxf8", "Black king must capture: 23...Kxf8 24.Qh8+ Kf7 25.Qh7+ Ke8 26.Qxd7+ 1-0.")
    n8, _ = add_san_move(n8, b8, "Qh8+", "King hunt begins.", nags=[1])
    n8, _ = add_san_move(n8, b8, "Kf7", "King moves.")
    n8, _ = add_san_move(n8, b8, "Qh7+", "Drive king to e8.", nags=[1])
    n8, _ = add_san_move(n8, b8, "Ke8", "King steps back.")
    n8, _ = add_san_move(n8, b8, "Qxd7+", "White wins the queen with unstoppable mate to follow.", nags=[18])
    games.append(g8)

    return games


def build_ch08_book_exercises():
    games = []

    # ----------------------------------------------------
    # Ex 8-1: B.Spassky – R.Fischer, Mar del Plata 1960
    # ----------------------------------------------------
    g1 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Book Exercise 01",
            "Site": "Mar del Plata",
            "Date": "1960.??.??",
            "Round": "8.09",
            "White": "B.Spassky",
            "Black": "R.Fischer",
            "Result": "1-0",
            "FEN": "5r1k/pp2b1rp/8/6q1/3QR3/2pN4/P1P2RP1/6K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Book Exercises",
            "Difficulty": "★★★",
            "Points": "3"
        },
        fen="5r1k/pp2b1rp/8/6q1/3QR3/2pN4/P1P2RP1/6K1 w - - 0 1",
        comment=(
            "EXERCISE 8-1 (3 points)\n\n"
            "White to move. Find the path to centralization and material gain!"
        ),
        csl=["Ge5", "Gd8"],
        cal=["e4e5", "f8d8"]
    )
    b1 = g1.board()
    n1 = g1
    n1, _ = add_san_move(n1, b1, "Re5", "Centralizing the rook and attacking the queen! (3 points).", csl=["Ge5"], cal=["e4e5"], nags=[3])
    n1, _ = add_san_move(n1, b1, "Rd8", "Black attacks White's queen.")
    n1, _ = add_san_move(n1, b1, "Qe4", "Central queen maneuver keeping all tactical threats alive!", csl=["Ge4"], cal=["d4e4"], nags=[3])
    n1, _ = add_san_move(n1, b1, "Qh4", "Black queen retreats to h4.")
    n1, _ = add_san_move(n1, b1, "Rf4", "Pinning and winning! After 3...Qg3 comes 4.Rxe7+- (1-0).", csl=["Gf4"], cal=["f2f4"], nags=[18])
    games.append(g1)

    # ----------------------------------------------------
    # Ex 8-2: A.Nimzowitsch – O.Duras, San Sebastian 1912
    # ----------------------------------------------------
    g2 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Book Exercise 02",
            "Site": "San Sebastian",
            "Date": "1912.??.??",
            "Round": "8.10",
            "White": "A.Nimzowitsch",
            "Black": "O.Duras",
            "Result": "1-0",
            "FEN": "1k1r3r/pp2b1p1/1q2p1p1/3pP3/bP6/8/P1NQ1PPP/R1B2RK1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Book Exercises",
            "Difficulty": "★★★",
            "Points": "3"
        },
        fen="1k1r3r/pp2b1p1/1q2p1p1/3pP3/bP6/8/P1NQ1PPP/R1B2RK1 w - - 0 1",
        comment=(
            "EXERCISE 8-2 (3 points)\n\n"
            "White to move. Centralize your pieces to dominate the position!"
        ),
        csl=["Gd4", "Ge3"],
        cal=["c2d4", "d2e3"]
    )
    b2 = g2.board()
    n2 = g2
    n2, _ = add_san_move(n2, b2, "Nd4", "The knight reaches the dream square d4! (3 points).", csl=["Gd4"], cal=["c2d4"], nags=[3])
    n2, _ = add_san_move(n2, b2, "Rh5", "Black activates the rook on the h-file.")
    n2, _ = add_san_move(n2, b2, "Qd3", "Queen centralization preparing defense and queenside initiative.")
    n2, _ = add_san_move(n2, b2, "Rdh8", "Black doubles rooks on the h-file.")
    n2, _ = add_san_move(n2, b2, "h3", "Loft and defense against kingside assault.")
    n2, _ = add_san_move(n2, b2, "g5", "Black pushes pawns.")
    n2, _ = add_san_move(n2, b2, "Be3", "Bishop develops actively to e3.")
    n2, _ = add_san_move(n2, b2, "g4", "Black pushes.")
    n2, _ = add_san_move(n2, b2, "Nf5", "Knight jumps into f5 outpost!", csl=["Gf5"], nags=[1])
    n2, _ = add_san_move(n2, b2, "Bb5", "Black counter-attacks.")
    n2, _ = add_san_move(n2, b2, "Qa3", "Queen hits a6 and b4.")
    n2, _ = add_san_move(n2, b2, "Qa6", "Queen trade offered.")
    n2, _ = add_san_move(n2, b2, "Qxa6", "Trading queens.")
    n2, _ = add_san_move(n2, b2, "Bxa6", "Recapture.")
    n2, _ = add_san_move(n2, b2, "Nxe7", "Winning the bishop.")
    n2, _ = add_san_move(n2, b2, "Bxf1", "Black takes the exchange.")
    n2, _ = add_san_move(n2, b2, "Rxf1", "White recaptures with overwhelming positional advantage (1-0).", nags=[16])
    games.append(g2)

    # ----------------------------------------------------
    # Ex 8-3: R.Fischer – F.Olafsson, Belgrade 1959
    # ----------------------------------------------------
    g3 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Book Exercise 03",
            "Site": "Belgrade",
            "Date": "1959.??.??",
            "Round": "8.11",
            "White": "R.Fischer",
            "Black": "F.Olafsson",
            "Result": "1-0",
            "FEN": "r1b1kb1r/4p2p/pqp1pnp1/3pB3/3N4/5N2/PPP2PPP/R2Q1RK1 w kq - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="r1b1kb1r/4p2p/pqp1pnp1/3pB3/3N4/5N2/PPP2PPP/R2Q1RK1 w kq - 0 1",
        comment=(
            "EXERCISE 8-3 (2 points)\n\n"
            "White to move. Strike in the centre to punish Black's backward e6-pawn!"
        ),
        csl=["Gg5", "Ge6"],
        cal=["f3g5", "d4e6"]
    )
    b3 = g3.board()
    n3 = g3
    n3, _ = add_san_move(n3, b3, "Ng5", "Attacking the weak e6-pawn! (1 point).", csl=["Gg5", "Ge6"], cal=["f3g5"], nags=[3])
    n3, _ = add_san_move(n3, b3, "Bh6", "Black defends e6.")
    n3, _ = add_san_move(n3, b3, "Ndxe6", "Liquidating into a dominant central ending! (1 point).", csl=["Ge6"], cal=["d4e6"], nags=[1])
    n3, _ = add_san_move(n3, b3, "Bxg5", "Bishop trades.")
    n3, _ = add_san_move(n3, b3, "Nxg5", "Recapture.")
    n3, _ = add_san_move(n3, b3, "O-O", "Black castles.")
    n3, _ = add_san_move(n3, b3, "Qd2", "Developing the queen.")
    n3, _ = add_san_move(n3, b3, "Bf5", "Bishop develops.")
    n3, _ = add_san_move(n3, b3, "Rae1", "White has clear positional dominance (+-) (1-0).", nags=[16])
    games.append(g3)

    # ----------------------------------------------------
    # Ex 8-4: A.Rubinstein – B.Nikolaev, Kiev 1903
    # ----------------------------------------------------
    g4 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Book Exercise 04",
            "Site": "Russian Ch, Kiev",
            "Date": "1903.??.??",
            "Round": "8.12",
            "White": "A.Rubinstein",
            "Black": "B.Nikolaev",
            "Result": "1-0",
            "FEN": "r2q1rk1/pb1nbppp/1pp3n1/3pN3/3P4/2NBP1B1/PP3PPP/R2Q1RK1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="r2q1rk1/pb1nbppp/1pp3n1/3pN3/3P4/2NBP1B1/PP3PPP/R2Q1RK1 w - - 0 1",
        comment=(
            "EXERCISE 8-4 (2 points)\n\n"
            "White to move. Consolidate your central knight and launch a kingside offensive!"
        ),
        csl=["Gf4", "Gh5"],
        cal=["f2f4", "d1h5"]
    )
    b4 = g4.board()
    n4 = g4
    n4, _ = add_san_move(n4, b4, "f4", "Anchoring the e5-knight permanently! (2 points).", csl=["Gf4"], cal=["f2f4"], nags=[3])
    n4, _ = add_san_move(n4, b4, "Ndxe5", "Black captures on e5.")
    n4, _ = add_san_move(n4, b4, "fxe5", "Opening the f-file with a powerful passed wedge.")
    n4, _ = add_san_move(n4, b4, "Bc8", "Bishop retreats.")
    n4, _ = add_san_move(n4, b4, "Qh5", "Targeting kingside dark squares.", csl=["Gh5"], cal=["d1h5"], nags=[1])
    n4, _ = add_san_move(n4, b4, "Be6", "Black blocks.")
    n4, _ = add_san_move(n4, b4, "Ne2", "Knight routes toward f4 and d4.", cal=["c3e2", "e2f4"], nags=[1])
    n4, _ = add_san_move(n4, b4, "Qd7", "Queen develops.")
    n4, _ = add_san_move(n4, b4, "h3", "Preventing Bg4.")
    n4, _ = add_san_move(n4, b4, "Bd8", "Bishop reorganizes.")
    n4, _ = add_san_move(n4, b4, "Nf4", "Dominating the f4 outpost.", csl=["Gf4"], nags=[16])
    games.append(g4)

    # ----------------------------------------------------
    # Ex 8-5: A.Anastasian – A.Yusupov, Moscow 2003
    # ----------------------------------------------------
    g5 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Book Exercise 05",
            "Site": "Aeroflot Open, Moscow",
            "Date": "2003.??.??",
            "Round": "8.13",
            "White": "A.Anastasian",
            "Black": "A.Yusupov",
            "Result": "0-1",
            "FEN": "4rbk1/1R3pp1/2Q5/6p1/3rn3/q2N2P1/5PBP/5RK1 b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="4rbk1/1R3pp1/2Q5/6p1/3rn3/q2N2P1/5PBP/5RK1 b - - 0 1",
        comment=(
            "EXERCISE 8-5 (2 points)\n\n"
            "Black to move. Find the active central rook move to neutralize White's threats!"
        ),
        csl=["Ge6", "Gd6"],
        cal=["e8e6", "e4d6"]
    )
    b5 = g5.board()
    n5 = g5
    n5, _ = add_san_move(n5, b5, "Re6", "Decisive rook centralization attacking White's queen! (2 points).", csl=["Ge6"], cal=["e8e6"], nags=[3])
    n5, _ = add_san_move(n5, b5, "Qc8", "Queen retreats.")
    n5, _ = add_san_move(n5, b5, "Nd6", "Dominating the board with an extra piece! (0-1).", csl=["Gd6"], cal=["e4d6"], nags=[18])
    games.append(g5)

    # ----------------------------------------------------
    # Ex 8-6: A.Rubinstein – S.Tarrasch, Karlsbad 1923
    # ----------------------------------------------------
    g6 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Book Exercise 06",
            "Site": "Karlsbad",
            "Date": "1923.??.??",
            "Round": "8.14",
            "White": "A.Rubinstein",
            "Black": "S.Tarrasch",
            "Result": "1-0",
            "FEN": "1n1r1rk1/R5p1/5q1p/4p3/8/4P1P1/4Q1BP/R5K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="1n1r1rk1/R5p1/5q1p/4p3/8/4P1P1/4Q1BP/R5K1 w - - 0 1",
        comment=(
            "EXERCISE 8-6 (2 points)\n\n"
            "White to move. Centralize the bishop to dominate the board!"
        ),
        csl=["Ge4", "Ga8"],
        cal=["g2e4", "a7a8"]
    )
    b6 = g6.board()
    n6 = g6
    n6, _ = add_san_move(n6, b6, "Be4", "Dominating the central e4-square! (2 points).", csl=["Ge4"], cal=["g2e4"], nags=[3])
    n6, _ = add_san_move(n6, b6, "Rd7", "Black challenges the 7th rank.")
    n6, _ = add_san_move(n6, b6, "Ra8", "Pinning Black's queenside pieces.", cal=["a7a8"], nags=[1])
    n6, _ = add_san_move(n6, b6, "Rdd8", "Black defends.")
    n6, _ = add_san_move(n6, b6, "Rf1", "Controlling the open f-file.", cal=["a1f1"], nags=[1])
    n6, _ = add_san_move(n6, b6, "Qd6", "Queen retreats.")
    n6, _ = add_san_move(n6, b6, "Rxf8+", "Exchanging rooks.")
    n6, _ = add_san_move(n6, b6, "Rxf8", "Recapture.")
    n6, _ = add_san_move(n6, b6, "Kg2", "Consolidating the king.")
    n6, _ = add_san_move(n6, b6, "Qb4", "Black attempts counterplay.")
    n6, _ = add_san_move(n6, b6, "Qd3", "Defending e4 and eyeing the kingside.")
    n6, _ = add_san_move(n6, b6, "Kh8", "King steps aside.")
    n6, _ = add_san_move(n6, b6, "Ra7", "Infiltrating the 7th rank with decisive advantage (1-0).", nags=[16])
    games.append(g6)

    # ----------------------------------------------------
    # Ex 8-7: A.Rubinstein – F.Sämisch, Marienbad 1925 (Part 1)
    # ----------------------------------------------------
    g7 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Book Exercise 07",
            "Site": "Marienbad",
            "Date": "1925.??.??",
            "Round": "8.15",
            "White": "A.Rubinstein",
            "Black": "F.Sämisch",
            "Result": "1-0",
            "FEN": "r2b1rk1/2pn3p/1p1pq3/5pp1/1PP5/4NPP1/2Q1PB1P/2RR2K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="r2b1rk1/2pn3p/1p1pq3/5pp1/1PP5/4NPP1/2Q1PB1P/2RR2K1 w - - 0 1",
        comment=(
            "EXERCISE 8-7 (2 points)\n\n"
            "White to move. Restrain Black's queenside and secure the dominant d5-outpost!"
        ),
        csl=["Gb5", "Gd5"],
        cal=["b4b5", "e3d5"]
    )
    b7 = g7.board()
    n7 = g7
    n7, _ = add_san_move(n7, b7, "b5", "Fixing Black's queenside pawns and securing d5! (2 points).", csl=["Gb5", "Gd5"], cal=["b4b5"], nags=[3])
    n7, _ = add_san_move(n7, b7, "Ne5", "Black centralizes the knight.")
    n7, _ = add_san_move(n7, b7, "Nd5", "White plants a knight firmly on d5 with positional dominance.", csl=["Gd5"], cal=["e3d5"], nags=[16])
    n7, _ = add_san_move(n7, b7, "h6", "Guarding g5.")
    n7, _ = add_san_move(n7, b7, "Ra1", "Controlling the open a-file.", cal=["c1a1"], nags=[1])
    n7, _ = add_san_move(n7, b7, "Rxa1", "Exchanging rooks.")
    n7, _ = add_san_move(n7, b7, "Rxa1", "Recapture.")
    n7, _ = add_san_move(n7, b7, "g4", "Black pushes pawns.")
    n7, _ = add_san_move(n7, b7, "f4", "Solidifying central superiority.", nags=[16])
    games.append(g7)

    # ----------------------------------------------------
    # Ex 8-8: A.Rubinstein – F.Sämisch, Marienbad 1925 (Part 2)
    # ----------------------------------------------------
    g8 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Book Exercise 08",
            "Site": "Marienbad",
            "Date": "1925.??.??",
            "Round": "8.16",
            "White": "A.Rubinstein",
            "Black": "F.Sämisch",
            "Result": "1-0",
            "FEN": "R2b4/2pr1q1k/1p1p2n1/1P1N1p1p/2P2Pp1/2Q3P1/1B2P2P/6K1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Book Exercises",
            "Difficulty": "★★★",
            "Points": "3"
        },
        fen="R2b4/2pr1q1k/1p1p2n1/1P1N1p1p/2P2Pp1/2Q3P1/1B2P2P/6K1 w - - 0 1",
        comment=(
            "EXERCISE 8-8 (3 points)\n\n"
            "White to move. Strike with tactical precision exploiting the d5-outpost!"
        ),
        csl=["Ge3", "Gf5"],
        cal=["d5e3", "e3f5"]
    )
    b8 = g8.board()
    n8 = g8
    n8, _ = add_san_move(n8, b8, "Ne3", "Targeting the weak f5-pawn! (3 points).", csl=["Ge3", "Gf5"], cal=["d5e3"], nags=[3])
    n8, _ = add_san_move(n8, b8, "Qf8", "Queen defends.")
    n8, _ = add_san_move(n8, b8, "Nxf5", "Winning the pawn with a crushing attack!", nags=[1])
    n8, _ = add_san_move(n8, b8, "d5", "Black opens the center in desperation.")
    n8, _ = add_san_move(n8, b8, "cxd5", "Pawn takes back.")
    n8, _ = add_san_move(n8, b8, "Qxf5", "Queen takes knight.")
    n8, _ = add_san_move(n8, b8, "Rxd8", "Deflection sacrifice!", nags=[1])
    n8, _ = add_san_move(n8, b8, "Re7", "Rook steps aside.")
    n8, _ = add_san_move(n8, b8, "Re8", "Infiltrating decisively! 6.e4 Qf7 7.Rh8+ Nxh8 8.Qxh8+ Kg6 9.f5+ Kg5 10.Bc1#.", nags=[18])
    games.append(g8)

    # ----------------------------------------------------
    # Ex 8-9: R.Fischer – J.Bolbochan, Stockholm 1962
    # ----------------------------------------------------
    g9 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Book Exercise 09",
            "Site": "Stockholm Interzonal",
            "Date": "1962.??.??",
            "Round": "8.17",
            "White": "R.Fischer",
            "Black": "J.Bolbochan",
            "Result": "1-0",
            "FEN": "2rq1rk1/4bppp/pn1p4/1p2p1P1/4P2P/2N1BP1R/PPPQ4/1K1R4 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Book Exercises",
            "Difficulty": "★",
            "Points": "1"
        },
        fen="2rq1rk1/4bppp/pn1p4/1p2p1P1/4P2P/2N1BP1R/PPPQ4/1K1R4 w - - 0 1",
        comment=(
            "EXERCISE 8-9 (1 point)\n\n"
            "White to move. Eliminate Black's knight to establish total central dominance on d5!"
        ),
        csl=["Gb6", "Gd5"],
        cal=["e3b6", "c3d5"]
    )
    b9 = g9.board()
    n9 = g9
    n9, _ = add_san_move(n9, b9, "Bxb6", "Eliminating the defender of d5! (1 point).", csl=["Gb6"], cal=["e3b6"], nags=[1])
    n9, _ = add_san_move(n9, b9, "Qxb6", "Queen recaptures.")
    n9, _ = add_san_move(n9, b9, "Nd5", "The knight lands on d5 with overwhelming authority.", csl=["Gd5"], cal=["c3d5"], nags=[16])
    n9, _ = add_san_move(n9, b9, "Qd8", "Queen retreats.")
    n9, _ = add_san_move(n9, b9, "f4", "White rolls forward on the kingside with decisive advantage.", nags=[16])
    n9, _ = add_san_move(n9, b9, "exf4", "Pawn trade.")
    n9, _ = add_san_move(n9, b9, "Qxf4", "Recapture.")
    n9, _ = add_san_move(n9, b9, "Qd7", "Queen steps aside.")
    n9, _ = add_san_move(n9, b9, "Qf5", "Dominating queen centralization! (1-0).", csl=["Gf5"], nags=[16])
    games.append(g9)

    # ----------------------------------------------------
    # Ex 8-10: R.Fischer – R.Steinmeyer, New York 1963
    # ----------------------------------------------------
    g10 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Book Exercise 10",
            "Site": "USA Ch, New York",
            "Date": "1963.??.??",
            "Round": "8.18",
            "White": "R.Fischer",
            "Black": "R.Steinmeyer",
            "Result": "1-0",
            "FEN": "2kr1b1r/pp3pp1/2p1pn1p/8/2PPnq1P/2B2NN1/PPQ2PP1/1K1R3R w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="2kr1b1r/pp3pp1/2p1pn1p/8/2PPnq1P/2B2NN1/PPQ2PP1/1K1R3R w - - 0 1",
        comment=(
            "EXERCISE 8-10 (2 points)\n\n"
            "White to move. Seize the e5-square and trap Black's overextended queen!"
        ),
        csl=["Ge5", "Gf1"],
        cal=["f3e5", "d1f1"]
    )
    b10 = g10.board()
    n10 = g10
    n10, _ = add_san_move(n10, b10, "Ne5", "Centralizing the knight on e5! (2 points). Threatens Nxf7.", csl=["Ge5"], cal=["f3e5"], nags=[3])
    n10, _ = add_san_move(n10, b10, "Nxf2", "Black tries counterplay.")
    n10, _ = add_san_move(n10, b10, "Rdf1", "Decisive pin! Black resigned in view of 2...Qxg3 3.Rxf2! (threat Rf3) 3...Qe3 4.Re2 Qf4 5.Nxf7+- (1-0).", csl=["Gf1"], nags=[18])
    games.append(g10)

    # ----------------------------------------------------
    # Ex 8-11: R.Fischer – S.Gligoric, Havana 1966
    # ----------------------------------------------------
    g11 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Book Exercise 11",
            "Site": "Havana Olympiad",
            "Date": "1966.??.??",
            "Round": "8.19",
            "White": "R.Fischer",
            "Black": "S.Gligoric",
            "Result": "1-0",
            "FEN": "3r3r/kpp3pp/p1pqbpn1/2N5/Q2PP3/5NPP/PP4P1/2R2RK1 w - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Book Exercises",
            "Difficulty": "★★",
            "Points": "2"
        },
        fen="3r3r/kpp3pp/p1pqbpn1/2N5/Q2PP3/5NPP/PP4P1/2R2RK1 w - - 0 1",
        comment=(
            "EXERCISE 8-11 (2 points)\n\n"
            "White to move. Find the crushing knight sacrifice on the flank to blow open the enemy king!"
        ),
        csl=["Ga6", "Ge5"],
        cal=["c5a6", "e4e5"]
    )
    b11 = g11.board()
    n11 = g11
    n11, _ = add_san_move(n11, b11, "Nxa6", "Crushing sacrifice demolishing Black's king defense! (2 points).", csl=["Ga6"], cal=["c5a6"], nags=[3])
    n11, _ = add_san_move(n11, b11, "Bxh3", "Desperation counter-attack.")
    n11, _ = add_san_move(n11, b11, "e5", "Central pawn push opening the board!", csl=["Ge5"], cal=["e4e5"], nags=[1])
    n11, _ = add_san_move(n11, b11, "Nxe5", "Knight takes.")
    n11, _ = add_san_move(n11, b11, "dxe5", "Pawn takes back.")
    n11, _ = add_san_move(n11, b11, "fxe5", "Black recaptures.")
    n11, _ = add_san_move(n11, b11, "Nc5+", "Discovered check!", nags=[1])
    n11, _ = add_san_move(n11, b11, "Kb8", "King steps to the corner.")
    n11, _ = add_san_move(n11, b11, "gxh3", "Capturing the bishop.")
    n11, _ = add_san_move(n11, b11, "e4", "Black pushes.")
    n11, _ = add_san_move(n11, b11, "Nxe4", "Knight takes central passed pawn.")
    n11, _ = add_san_move(n11, b11, "Qe7", "Queen steps aside.")
    n11, _ = add_san_move(n11, b11, "Rc3", "Rook lift with overwhelming attack.")
    n11, _ = add_san_move(n11, b11, "b5", "Pawn thrust.")
    n11, _ = add_san_move(n11, b11, "Qc2", "Total dominance (1-0).", nags=[18])
    games.append(g11)

    # ----------------------------------------------------
    # Ex 8-12: R.Fischer – E.Geller, Monte Carlo 1967
    # ----------------------------------------------------
    g12 = create_game(
        headers={
            "Event": "Chapter 08: Centralizing the Pieces - Book Exercise 12",
            "Site": "Monte Carlo",
            "Date": "1967.??.??",
            "Round": "8.20",
            "White": "R.Fischer",
            "Black": "E.Geller",
            "Result": "0-1",
            "FEN": "r3k3/1b4pp/p3B3/2b1p1B1/2p5/3q4/P5PP/4QR1K b - - 0 1",
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": "8",
            "Section": "Book Exercises",
            "Difficulty": "★★★",
            "Points": "3"
        },
        fen="r3k3/1b4pp/p3B3/2b1p1B1/2p5/3q4/P5PP/4QR1K b - - 0 1",
        comment=(
            "EXERCISE 8-12 (3 points)\n\n"
            "Black to move. Find the superb bishop centralization that shuts down White's attack!"
        ),
        csl=["Ge4", "Gb8"],
        cal=["c5e4", "a8b8"]
    )
    b12 = g12.board()
    n12 = g12
    n12, _ = add_san_move(n12, b12, "Be4", "Magnificent centralizing bishop move dominating the board! (3 points).", csl=["Ge4"], cal=["c5e4"], nags=[3])
    n12, _ = add_san_move(n12, b12, "Bg4", "White defends.")
    n12, _ = add_san_move(n12, b12, "Rb8", "Contesting the open b-file.")
    n12, _ = add_san_move(n12, b12, "Bd1", "Threatening Ba4+.")
    n12, _ = add_san_move(n12, b12, "Kd7", "King moves to safety.")
    n12, _ = add_san_move(n12, b12, "Rf7+", "Check.")
    n12, _ = add_san_move(n12, b12, "Ke6", "White resigned in view of 5.Rxg7 Bxg2+ 6.Kxg2 Rb2+ 7.Kh1 Qd5+-+ (0-1).", nags=[18])
    games.append(g12)

    return games


def get_all_ch08_games():
    theory_games = build_ch08_theory()
    book_games = build_ch08_book_exercises()
    lichess_json = os.path.join(os.path.dirname(__file__), "..", "chapters", "Chapter08_Centralizing_the_pieces", "lichess_exercises.json")
    lichess_games = process_lichess_exercises(lichess_json, 8, "Centralizing the Pieces")
    return theory_games, book_games, lichess_games


def main():
    print("Building Chapter 08 PGN Database...")
    theory = build_ch08_theory()
    print(f"Built {len(theory)} Theory games.")
    book = build_ch08_book_exercises()
    print(f"Built {len(book)} Book Exercise games.")
    lichess_json = os.path.join(os.path.dirname(__file__), "..", "chapters", "Chapter08_Centralizing_the_pieces", "lichess_exercises.json")
    lichess = process_lichess_exercises(lichess_json, 8, "Centralizing the Pieces")
    print(f"Built {len(lichess)} Lichess Exercise games.")

    all_games = theory + book + lichess
    print(f"Total Chapter 08 games: {len(all_games)}")

    # 1. Output to chapter folder
    ch_pgn = os.path.join(os.path.dirname(__file__), "..", "chapters", "Chapter08_Centralizing_the_pieces", "Chapter08_Centralizing_the_pieces.pgn")
    save_pgn_file(all_games, ch_pgn)

    # 2. Output to PGN Database folder
    db_pgn = os.path.join(os.path.dirname(__file__), "..", "PGN Database", "Chapter08_Centralizing_the_pieces.pgn")
    save_pgn_file(all_games, db_pgn)

    # 3. Output modular sub-databases
    modules_dir = os.path.join(os.path.dirname(__file__), "..", "PGN Database", "modules")
    save_pgn_file(theory, os.path.join(modules_dir, "Chapter08_Theory.pgn"))
    save_pgn_file(book, os.path.join(modules_dir, "Chapter08_Book_Exercises.pgn"))
    save_pgn_file(lichess, os.path.join(modules_dir, "Chapter08_Lichess_Exercises.pgn"))

    print("All Chapter 08 PGN files created and verified successfully!")


if __name__ == "__main__":
    main()
