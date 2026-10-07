import json
import chess

data = {
    "1-1": {"fen": "6k1/8/p7/r1r1P1p1/3R2Pp/1p6/1P4P1/3R2K1 w - - 0 1", "lines": [["Rd8+", "Kg7", "R1d7+", "Kf6"], ["Rd8+", "Kh6", "Rh8#"], ["Rf8+", "Ke5", "Re8+", "Kf4"], ["Rf8+", "Ke5", "Re8+", "Kf6", "Re6#"], ["Rd4+", "Kg3", "Re3#"]]},
    "1-2": {"fen": "r2r2k1/pb6/1p2pq2/n1QP4/2P5/8/P4PPP/2R1R1K1 w - - 0 1", "lines": [["Re5"], ["Rd7", "Rg5+", "Kh7", "Qg6+"], ["Rd7", "Rg5+", "Kh7", "Rh5+", "Kg8", "Rh8#"], ["Rd7", "Rg5+", "Kh7", "Qg6+", "Kh8", "Rh5+", "Rh7", "Rxh7#"], ["Rf8", "Qg5+", "Kh8", "Rh5#"], ["Qc7", "Rg5+", "Kh7", "Qg6+"], ["Qc7", "Rg5+", "Kh7", "Rh5+", "Kg8", "Rh8#"], ["Qc7", "Rg5+", "Kh7", "Qg6+", "Kh8", "Rh5+", "Qh7", "Rxh7#"]]},
    "1-3": {"fen": "1q4rk/6pp/8/3P4/1r3n2/R3N3/2B2PPP/5RK1 b - - 0 1", "lines": [["Ne2+"], ["Kh1", "Qxh2+"], ["Kxh2", "Rh4#"]]},
    "1-4": {"fen": "6k1/p4ppp/3p1p2/2p1r3/2Pn1qN1/P6P/1P1Q1PP1/2R1R1K1 b - - 0 1", "lines": [["Ne2+", "Kh1", "Qxg4", "hxg4"], ["Ne2+", "Kh1", "Qxg4", "f3", "Ng3+", "Kg1", "Nxf1", "Kxf1", "Rd4"], ["Ne2+", "Kh1", "Qxg4", "f3", "Ng3+", "Kg1", "Nxf1", "Qxf1", "Qf4"], ["Ne2+", "Kh1", "Qxg4", "hxg4", "Rh5+", "gxh5", "Rh4#"]]},
    "1-5": {"fen": "6k1/5pp1/7p/5P2/r6P/1p3N1P/2r1nR1K/8 b - - 0 1", "lines": [["Rxf3", "gxf3", "Nd4+", "Kh1", "Nxf3"], ["Rxf3", "Nxg1", "Nxd2"], ["Rxf3", "gxf3", "Nd4+", "Kg2", "Nxf3+", "Kh1", "Rd1+", "Rg1", "Rxg1#"]]},
    "1-6": {"fen": "6k1/5pp1/8/5P2/R6p/1P3n1P/3r4/6RK w - - 0 4", "lines": [["Rg2", "Rd1+", "Rg1", "Rxg1#"]]},
    "1-7": {"fen": "r2q2rk/ppp4p/2p5/2b2Q2/3pPPR1/1P3n2/PP3P1P/R1N4K b - - 0 16", "lines": [["Qh4", "Rg2", "Qxh2+", "Rxh2", "Rg1#"], ["Qh4", "Kg2", "Rxg4+", "Kxf3", "Qh3+", "Ke2", "d3+", "Kd2", "Bxf2+"]]}, 
    "1-8": {"fen": "3r1rk1/pp4pp/2p1qn2/4p3/8/1P1B4/P1PQ1PPP/4RRK1 w - - 0 1", "lines": [["e4", "Nfd4", "Qh2#"]]},
    "1-9": {"fen": "r3k2r/ppp1nppp/2n1q3/3pP3/3P1Bb1/2PB1N2/P1P3PP/R2Q1RK1 b kq - 0 1", "lines": [["Nxd4", "exd4", "Nxc3", "Rxc3", "Rxe2"], ["Nxd4", "Bxd4", "Nd2", "Qd1", "Qxh2#"]]},
    "1-10": {"fen": "4r1k1/pp3p1p/2nq2p1/3p4/3P4/1B1Q4/PP3PPP/4R1K1 w - - 0 1", "lines": [["Qh2"]]},
    "1-11": {"fen": "r4rk1/pp1bn1pp/1q2pp2/3p4/3P4/P1NQN3/1PP2PPP/1R2R1K1 w - - 0 1", "lines": [["Nxd5", "exd5", "Rxe7"], ["Nxd5", "exd5", "Rxe7", "f5"]]},
    "1-12": {"fen": "2kr3r/pp1n2p1/2p1pb2/8/4QB2/2P5/PP3PPP/2R1K2R w K - 0 1", "lines": [["Rxc6+", "bxc6", "Ba6#"]]},
    "ex1-1": {"fen": "3r1rk1/pp3ppp/3pn3/1qpN4/5PP1/P6Q/1PP5/1K1R4 w - - 0 1", "lines": [["Ne7+", "Kh8", "Qxh7+", "Kxh7", "Rh1#"], ["Qxh7+", "Kxh7", "Rh1+", "Kg6", "Ne7+", "Kf6", "Nd5+"]]},
    "ex1-2": {"fen": "6R1/2q1rR1k/1p1p1r1p/p3p3/2PP4/2P3Q1/PP3P2/2K3R1 w - - 0 1", "lines": [["Rh8+", "Kxh8", "Qg8#"]]},
    "ex1-3": {"fen": "2kr1bnr/pp1n1ppp/2p1p3/8/2BP1B2/2N2Q1P/PPP2PP1/R3K2R w KQ - 0 1", "lines": [["Qxc6+", "bxc6", "Ba6#"]]},
    "ex1-4": {"fen": "5rk1/p4Qnp/1p3Np1/2p5/3q4/6P1/PP3R1P/4R1K1 w - - 0 1", "lines": [["Qxf8+", "Kxf8", "Re8+", "Kg7", "Rg8#"]]},
    "ex1-5": {"fen": "r1b2rk1/ppb2ppp/2q5/8/1PN2n1Q/P7/1B3PPP/R4RK1 b - - 0 1", "lines": [["Nh3+", "gxh3", "Qg1#"], ["Nh3+", "gxh3", "Qxh2#"]]},
    "ex1-6": {"fen": "6rk/6p1/p4pRp/1pBpq2Q/8/P1P5/1P4P1/6K1 w - - 0 1", "lines": [["Qxh6+", "gxh6", "Rxh6#"], ["Qxh6+", "Kg8", "Rxg7#"]]},
    "ex1-7": {"fen": "r1n3k1/ppp2q1p/2ppr1pQ/5p2/8/2N4R/PPP3PP/5RK1 w - - 0 1", "lines": [["Rf8+", "Qxf8", "Qxh7#"]]},
    "ex1-8": {"fen": "6rr/p5pk/6Rp/1p1q4/3p4/3P2R1/PP1Q2PP/7K w - - 0 1", "lines": [["Qxh6+", "Kxh6", "Rxh6#"], ["Rxh6+", "Kg8"], ["Qxh6+", "Kg8", "Rxg7#"]]},
    "ex1-9": {"fen": "r4rk1/pppn3p/1q1p4/4NP2/1pP5/7R/PPP3PP/5R1K w - - 0 1", "lines": [["Ng6+", "hxg6", "Rh3#"], ["Ng6+", "Kg7", "Nxf8+"]]},
    "ex1-10": {"fen": "k1r5/1p4pq/p7/5n2/3nQ3/P7/1RPP1PPP/2B2RK1 b - - 0 1", "lines": [["Ng3", "Qxd4", "Ne2+", "Kh1", "Qxh2+", "Kxh2", "Rh8+"], ["Ng3", "Qxh7", "Nde2#"]]},
    "ex1-11": {"fen": "5rk1/1p1br1p1/pqn1pp1p/3p4/3P4/P1NQN3/1PP2PPP/1R2R1K1 w - - 0 1", "lines": [["Nxd5", "exd5", "Rxe7"]]},
    "ex1-12": {"fen": "2kr3r/pp1n2p1/2p1pb2/8/4QB2/2P5/PP3PPP/2R1K2R w K - 0 1", "lines": [["Rxc6+", "bxc6", "Ba6#"]]}
}

with open('diagrams.json', 'w') as f:
    json.dump(data, f, indent=4)

errors = []
for diag, info in data.items():
    for line in info['lines']:
        board = chess.Board(info['fen'])
        for move_str in line:
            try:
                # The move might be checking/mating, ensure it parses
                move = board.parse_san(move_str)
                board.push(move)
            except Exception as e:
                errors.append(f"Diagram {diag} line {line} move {move_str} error: {e}")
                break

if not errors:
    print("ALL FENS AND MOVES VALIDATED SUCCESSFULLY!")
else:
    for e in errors:
        print(e)
