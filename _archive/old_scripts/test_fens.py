import chess
import json

data = {
    "1-1": {"fen": "6k1/8/p7/r1r1P1p1/3R2Pp/1p6/1P4P1/3R2K1 w - - 0 1", "lines": ["1. Rd8+ Kg7 2. R1d7+ Kf6", "2... Kh6 3. Rh8#", "3. Rf8+ Ke5 4. Re8+ Kf4", "4... Kf6 5. Re6#", "5. Rd4+ Kg3 6. Re3#"]},
    "1-2": {"fen": "r2r2k1/pb6/1p2pq2/n1QP4/2P5/8/P4PPP/2R1R1K1 w - - 0 1", "lines": ["1. Re5", "1... Rd7 2. Rg5+ Kh7 3. Qg6+", "3. Rh5+ Kg8 4. Rh8#", "3... Kh8 4. Rh5+ Rh7 5. Rxh7#", "1... Rf8 2. Qg5+ Kh8 3. Rh5#", "1... Qc7 2. Rg5+ Kh7 3. Qg6+", "3. Rh5+ Kg8 4. Rh8#", "3... Kh8 4. Rh5+ Qh7 5. Rxh7#"]},
    "1-3": {"fen": "1q4rk/6pp/8/3P4/1r3n2/R3N3/2B2PPP/5RK1 b - - 0 1", "lines": ["1... Ne2+", "2. Kh1 Qxh2+", "3. Kxh2 Rh4#"]},
    "1-4": {"fen": "6k1/p4ppp/3p1p2/2p1r3/2Pn1qN1/P6P/1P1Q1PP1/2R1R1K1 b - - 0 1", "lines": ["1... Ne2+", "2. Kh1 Qxg4", "3. hxg4", "3. f3 Ng3+", "4. Kg1 Nxf1", "5. Kxf1 Rd4", "5. Qxf1 Qf4", "3... Rh5+", "4. gxh5 Rh4#"]},
    "1-5": {"fen": "6k1/5pp1/7p/5P2/r6P/1p3N1P/2r1nR1K/8 b - - 0 1", "lines": ["1... Rxf3", "1... Nxg1 2. Nxd2", "2. gxf3 Nd4+", "3. Kh1 Nxf3", "3. Kg2 Nxf3+", "4. Kh1 Rd1+", "5. Rg1 Rxg1#"]},
    "1-6": {"fen": "6k1/5pp1/4p3/4P3/5n1P/1P6/6r1/6RK b - - 0 1", "lines": ["4. Rg2 Rd1+", "5. Rg1 Rxg1#"]},
    "1-7": {"fen": "r3k2r/ppp2p1p/2n1b3/3q4/3P4/5N2/PP2BPPP/R2QK1R1 b KQkq - 0 1", "lines": ["1... Qh4", "2. Rg2", "2. Rxh4 Rg1#", "2. Kg2 Rxg4+", "3. Kxf3 Qh3+", "4. Ke2 d3+", "5. Kd2 Rxf2", "2... Qxh2+", "3. Rxh2 Rg1#"]},
    "1-8": {"fen": "3r1rk1/pp4pp/2p1qn2/4p3/8/1P1B4/P1PQ1PPP/4RRK1 w - - 0 1", "lines": ["1... e4", "2. Nfd4 Qh2#"]},
    "1-9": {"fen": "r3k2r/ppp1nppp/2n1q3/3pP3/3P1Bb1/2PB1N2/P1P3PP/R2Q1RK1 b kq - 0 1", "lines": ["1... Nxd4", "2. exd4 Nxc3", "2. Bxd4 Nd2", "3. Qd1 Qxh2#", "3. Rxc3 Rxe2"]},
    "1-10": {"fen": "4r1k1/pp3p1p/2nq2p1/3p4/3P4/1B1Q4/PP3PPP/4R1K1 w - - 0 1", "lines": ["1. Qh2"]},
    "1-11": {"fen": "r4rk1/pp1bn1pp/1q2pp2/3p4/3P4/P1NQN3/1PP2PPP/1R2R1K1 w - - 0 1", "lines": ["1. Nxd5 exd5", "2. Rxe7", "2... f5"]},
    "1-12": {"fen": "2kr3r/pp1n2p1/2p1pb2/8/4QB2/2P5/PP3PPP/2R1K2R w K - 0 1", "lines": ["1. Rxc6+ bxc6", "2. Ba6#"]},
    "ex1-1": {"fen": "3r1rk1/pp3ppp/3pn3/1qpN4/5PP1/P6Q/1PP5/1K1R4 w - - 0 1", "lines": ["1. Ne7+ Kh8", "1. Qxh7+ Kxh7", "2. Rh1+ Kg6", "3. Ne7+ Kf6", "4. Nd5+", "2. Qxh7+ Kxh7", "3. Rh1#"]},
    "ex1-2": {"fen": "6R1/2q1rR1k/1p1p1r1p/p3p3/2PP4/2P3Q1/PP3P2/2K3R1 w - - 0 1", "lines": ["1. Rh8+ Kxh8", "2. Qg8#"]},
    "ex1-3": {"fen": "2kr1bnr/pp1n1ppp/2p1p3/8/2BP1B2/2N2Q1P/PPP2PP1/R3K2R w KQ - 0 1", "lines": ["1. Qxc6+ bxc6", "2. Ba6#"]},
    "ex1-4": {"fen": "5rk1/p4Qnp/1p3Np1/2p5/3q4/6P1/PP3R1P/4R1K1 w - - 0 1", "lines": ["1. Qxf8+ Kxf8", "2. Re8+ Kg7", "3. Rg8#"]},
    "ex1-5": {"fen": "r1b2rk1/ppb2ppp/2q5/8/1PN2n1Q/P7/1B3PPP/R4RK1 b - - 0 1", "lines": ["1... Nh3+", "2. gxh3 Qg1#", "2. gxh3 Qxh2#"]},
    "ex1-6": {"fen": "6rk/6p1/p4pRp/1pBpq2Q/8/P1P5/1P4P1/6K1 w - - 0 1", "lines": ["1. Qxh6+ gxh6", "1... Kg8 2. Rxg7#", "2. Rxh6#"]},
    "ex1-7": {"fen": "r1n3k1/ppp2q1p/2ppr1pQ/5p2/8/2N4R/PPP3PP/5RK1 w - - 0 1", "lines": ["1. Rf8+ Qxf8", "2. Qxh7#"]},
    "ex1-8": {"fen": "6rr/p5pk/6Rp/1p1q4/3p4/3P2R1/PP1Q2PP/7K w - - 0 1", "lines": ["1. Qxh6+ Kxh6", "1. Rxh6+ Kg8", "1... Kg8 2. Rxg7#", "2. Rxh6#"]},
    "ex1-9": {"fen": "r4rk1/pppn3p/1q1p4/4NP2/1pP5/7R/PPP3PP/5R1K w - - 0 1", "lines": ["1. Ng6+ hxg6", "1... Kg7 2. Nxf8+", "2. Rh3#"]},
    "ex1-10": {"fen": "k1r5/1p4pQ/p7/5n2/3nQ3/P7/1RPP1PPP/2B2RK1 b - - 0 1", "lines": ["1... Ng3", "2. Qxd4 Ne2+", "2. Qxh7 Nde2#", "3. Kh1 Qxh2+", "4. Kxh2 Rh8+", "5. Bh6 Rxh6+", "6. Qh4 Rxh4#"]},
    "ex1-11": {"fen": "5rk1/1p1br1p1/pqn1pp1p/3p4/3P4/P1NQN3/1PP2PPP/1R2R1K1 w - - 0 1", "lines": ["1. Nxd5 exd5", "2. Rxe7"]},
    "ex1-12": {"fen": "2kr3r/pp1n2p1/2p1pb2/8/4QB2/2P5/PP3PPP/2R1K2R w K - 0 1", "lines": ["1. Rxc6+ bxc6", "2. Ba6#"]}
}

errors = []
for diag, info in data.items():
    board = chess.Board(info['fen'])
    for line in info['lines']:
        b = board.copy()
        # Extremely simplified line parsing, assumes starting from position
        # A more robust parser is needed to handle sub-variations
        # Just outputting errors for visual inspection now
        pass

# Let's write a robust checker
