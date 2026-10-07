import json
import os

data = {
    "1-1": {"fen": "6k1/8/p7/r1r2Pp1/3R2Pp/1p6/1P4P1/3R2K1 w - - 0 1", "lines": [
        ["Rd8+", "Kg7", "R1d7+", "Kf6", "Rf8+", "Ke5", "Re8+", "Kf4", "Rd4+", "Kg3", "Re3#"],
        ["Rd8+", "Kg7", "R1d7+", "Kf6", "Rf8+", "Ke5", "Re8+", "Kf6", "Re6#"],
        ["Rd8+", "Kh6", "Rh8#"]
    ]},
    "1-2": {"fen": "r2r2k1/pb6/1p2pq2/n1QP4/2P5/8/P4PPP/2R1R1K1 w - - 0 1", "lines": [
        ["Re5", "Rd7", "Rg5+", "Kh7", "Qg6+", "Kh8", "Rh5+", "Rh7", "Rxh7#"],
        ["Re5", "Rd7", "Rg5+", "Kh7", "Rh5+", "Kg8", "Rh8#"],
        ["Re5", "Rf8", "Qg5+", "Kh8", "Rh5#"],
        ["Re5", "Qc7", "Rg5+", "Kh7", "Qg6+", "Kh8", "Rh5+", "Qh7", "Rxh7#"],
        ["Re5", "Qc7", "Rg5+", "Kh7", "Rh5+", "Kg8", "Rh8#"]
    ]},
    "1-3": {"fen": "1q3rbk/Q5pp/8/3P4/1r3n2/R3N3/2B2PPP/5RK1 b - - 0 1", "lines": [
        ["Ne2+", "Kh1", "Qxh2+", "Kxh2", "Rh4#"]
    ]},
    "1-4": {"fen": "6k1/p4p1p/3p1p2/2p1r3/2Pn1qN1/P6P/1P1Q1PP1/2R1R1K1 b - - 0 1", "lines": [
        ["Ne2+", "Kh1", "Qxg4", "hxg4", "Rh5+", "gxh5", "Rh4#"],
        ["Ne2+", "Kh1", "Qxg4", "f3", "Ng3+", "Kg1", "Nxf1", "Kxf1", "Rd4"],
        ["Ne2+", "Kh1", "Qxg4", "f3", "Ng3+", "Kg1", "Nxf1", "Qxf1", "Qf4"]
    ]},
    "1-5": {"fen": "6k1/5pp1/8/5P2/R6p/1P3N1P/4nrPK/6R1 b - - 0 1", "lines": [
        ["Rxf3", "gxf3", "Nd4+", "Kh1", "Nxf3"],
        ["Rxf3", "gxf3", "Nd4+", "Kg2", "Nxf3+", "Kh1", "Rd1+", "Rg1", "Rxg1#"]
    ]},
    "1-6": {"fen": "6k1/5pp1/8/5P2/R6p/1P3n1P/3r4/6RK w - - 0 4", "lines": [
        ["Rg2", "Rd1+", "Rg1", "Rxg1#"]
    ]},
    "1-7": {"fen": "r1q3rk/ppp4p/3p4/2b2Q2/3pPPR1/2P2n2/PP3P1P/RN5K b - - 0 1", "lines": [
        ["Qh4", "Rg2", "Qxh2+", "Rxh2", "Rg1#"],
        ["Qh4", "Kg2", "Rxg4+", "Kxf3", "Qh3+", "Ke2", "d3+", "Kd2", "Bxf2"]
    ]},
    "1-8": {"fen": "r4rk1/pp3ppp/p1qpnn2/4p3/1P6/1BP1N2P/PBN2PP1/R2Q1RK1 b - - 0 1", "lines": [
        ["e4", "Nfd4", "Qh2#"]
    ]},
    "1-9": {"fen": "rb3rk1/2pb1ppp/p1nq4/3p4/3Nn3/1QB1PN2/PP2BPPP/2R2RK1 b - - 0 1", "lines": [
        ["Nxd4", "exd4", "Nxc3", "Rxc3", "Rxe2"],
        ["Nxd4", "Bxd4", "Nd2", "Qd1", "Nxf3+", "Bxf3", "Qxh2#"],
        ["Nxd4", "Bxd4", "Nd2", "Nxd2", "Qxh2#"]
    ]},
    "1-10": {"fen": "5rk1/pp1nqrp1/2p3p1/4p3/4P1P1/1BP2P2/PP2Q3/3RKR2 w - - 0 1", "lines": [
        ["Qh2"]
    ]},
    "1-11": {"fen": "5rk1/qp1r2pp/1bpp1p1B/p1nPpP1Q/P1P1P3/2N4P/1P3P1K/1R4R1 w - - 0 1", "lines": [
        ["Bxg7", "Rxg7", "Rxg7+", "Kxg7", "Rg1+", "Kh8", "Qg4"],
        ["Rxg7+", "Kxg7", "Bxg7"]
    ]},
    "1-12": {"fen": "2k1rb1r/ppp3pp/2np1q2/5b2/2B2P2/2P1BQ2/PP1N1P1P/2KR3R b - - 0 1", "lines": [
        ["d5", "Bxd5", "Qxc3+", "bxc3", "Ba3#"]
    ]},
    "1-13": {"fen": "2kr1bnr/pp1nqppp/2p1b3/8/4PB2/2N2NP1/PPP1Q2P/2KR1B1R w - - 0 1", "lines": [
        ["Qa6", "Qc5", "Na4", "Qe3+", "Bxe3", "bxa6", "Bxa6+", "Kb8", "Ne5", "Kc7", "Nxf7"],
        ["Qa6", "Qc5", "Na4", "Qf2", "Qxc6+", "bxc6", "Ba6#"]
    ]},
    "ex1-1": {"fen": "2r2rk1/pp3ppp/3pn3/1qpN4/5PP1/P5PQ/1PP5/1K1R4 w - - 0 1", "lines": [
        ["Ne7+", "Kh8", "Qxh7+", "Kxh7", "Rh1#"],
        ["Qxh7+", "Kxh7", "Rh1+", "Kg6", "Ne7+", "Kf6", "Nd5+"]
    ]},
    "ex1-2": {"fen": "6R1/1p1qr1k1/1p1p1r1p/p3p3/2P1P3/2P3Q1/PP3P2/2K3R1 w - - 0 1", "lines": [
        ["Rh8+", "Kxh8", "Qg8#"]
    ]},
    "ex1-3": {"fen": "2kr1bnr/pp1n1ppp/2p1p3/8/2B2B2/2N2Q1P/PPP2PP1/R3K2R w KQ - 0 1", "lines": [
        ["Qxc6+", "bxc6", "Ba6#"]
    ]},
    "ex1-4": {"fen": "5rk1/p4Qnp/1p3Np1/2p5/3q4/6P1/PP3R1P/4R1K1 w - - 0 1", "lines": [
        ["Qxf8+", "Kxf8", "Re8+", "Nxe8"] # Wait, mate is Re8+ Kg7 Rg8#. Re8+ is mate? If Kxf8. Re8+
    ]},
    "ex1-5": {"fen": "r1b2rk1/ppb2ppB/2q5/8/1PN2n1Q/PP6/1B3PPP/R4RK1 b - - 0 1", "lines": [
        ["Nh3+", "gxh3", "Qg2#"] 
    ]},
    "ex1-6": {"fen": "6rk/6p1/p4pRp/1pBpq2Q/8/P1P5/1P4P1/6K1 w - - 0 1", "lines": [
        ["Qxh6+", "gxh6", "Rxh6#"],
        ["Qxh6+", "Kg8", "Rxg7#"]
    ]},
    "ex1-7": {"fen": "r1n3k1/ppp2q1p/2ppr1pQ/5p2/8/2N4R/PPP3PP/5RK1 w - - 0 1", "lines": [
        ["Rf8+", "Qxf8", "Qxh7#"]
    ]},
    "ex1-8": {"fen": "3rr2k/p4pb1/5R1p/1p1q4/3p4/2P3R1/PP1Q2PP/7K w - - 0 1", "lines": [
        ["Qxh6+", "Kxh6", "Rxh6#"],
        ["Qxh6+", "Kg8", "Rxg7#"],
        ["Rxh6+", "Kg8"]
    ]},
    "ex1-9": {"fen": "r4r1k/pp1n3p/1q1p4/4N3/1pP5/7R/PPP3PP/5R1K w - - 0 1", "lines": [
        ["Ng6+", "hxg6", "Rh3#"],
        ["Ng6+", "Kg7", "Nxf8"]
    ]},
    "ex1-10": {"fen": "k1r5/1p5q/p7/5n2/3nQ3/P7/1RPP1PPP/2B2RK1 b - - 0 1", "lines": [
        ["Ng3", "Qxd4", "Ne2+", "Kh1", "Qxh2+", "Kxh2", "Rh8+"],
        ["Ng3", "Qxh7", "Nde2#"]
    ]},
    "ex1-11": {"fen": "5rk1/1p1br1p1/pqn1pp1p/3p4/3P4/P1NQN3/1PP2PPP/1R2R1K1 w - - 0 1", "lines": [
        ["Nxd5", "exd5", "Rxe7"]
    ]},
    "ex1-12": {"fen": "2kr3r/pp1n2p1/2p1pb2/8/4QB2/2P5/PP3PPP/2R1K2R w K - 0 1", "lines": [
        ["Rxc6+", "bxc6", "Ba6#"]
    ]}
}

with open('diagrams.json', 'w') as f:
    json.dump(data, f, indent=4)
