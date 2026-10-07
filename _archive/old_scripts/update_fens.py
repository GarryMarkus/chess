import json

new_fens = {
    "1-1": "6k1/8/p7/r1r2Pp1/3R2Pp/1p6/1P4P1/3R2K1 w - - 0 1",
    "1-3": "1q3rbk/Q5pp/8/3P4/1r3n2/R3N3/2B2PPP/5RK1 b - - 0 1",
    "1-4": "6k1/p4p1p/3p1p2/2p1r3/2Pn1qN1/P6P/1P1Q1PP1/2R1R1K1 b - - 0 1",
    "1-5": "6k1/5pp1/8/5P2/R6p/1P3N1P/4nrPK/6R1 b - - 0 1",
    "1-7": "r1q3rk/ppp4p/3p4/2b2Q2/3pPPR1/2P2n2/PP3P1P/RN5K b - - 0 1",
    "1-8": "r4rk1/pp3ppp/p1qpnn2/4p3/1P6/1BP1N2P/PBN2PP1/R2Q1RK1 b - - 0 1",
    "1-9": "rb3rk1/2pb1ppp/p1nq4/3p4/3Nn3/1QB1PN2/PP2BPPP/2R2RK1 b - - 0 1",
    "1-10": "5rk1/pp1nqrp1/2p3p1/4p3/4P1P1/1BP2P2/PP2Q3/3RKR2 w - - 0 1",
    "1-11": "5rk1/qp1r2pp/1bpp1p1B/p1nPpP1Q/P1P1P3/2N4P/1P3P1K/1R4R1 w - - 0 1",
    "1-12": "2k1rb1r/ppp3pp/2np1q2/5b2/2B2P2/2P1BQ2/PP1N1P1P/2KR3R b - - 0 1",
    "1-13": "2kr1bnr/pp1nqppp/2p1b3/8/4PB2/2N2NP1/PPP1Q2P/2KR1B1R w - - 0 1",
    "ex1-1": "2r2rk1/pp3ppp/3pn3/1qpN4/5PP1/P6Q/1PP5/1K1R4 w - - 0 1",
    "ex1-2": "6R1/1p1qr1k1/1p1p1r1p/p3p3/2P1P3/2P3Q1/PP3P2/2K3R1 w - - 0 1",
    "ex1-3": "2kr1bnr/pp1n1ppp/2p1p3/8/2B2B2/2N2Q1P/PPP2PP1/R3K2R w KQ - 0 1",
    "ex1-4": "5rk1/p4Qnp/1p3Np1/2p5/3q4/6P1/PP3R1P/4R1K1 w - - 0 1",
    "ex1-5": "r1b2rk1/ppb2ppB/2q5/8/1PN2n1Q/PP6/1B3PPP/R4RK1 b - - 0 1",
    "ex1-6": "6rk/6p1/p4pRp/1pBpq2Q/8/P1P5/1P4P1/6K1 w - - 0 1",
    "ex1-7": "r1n3k1/ppp2q1p/2ppr1pQ/5p2/8/2N4R/PPP3PP/5RK1 w - - 0 1",
    "ex1-8": "3rr2k/p4pb1/5R1p/1p2q3/3p4/2P3R1/PP1Q2PP/7K w - - 0 1",
    "ex1-9": "r4r1k/pp1n3p/1q1p4/4N3/1pP5/7R/PPP3PP/5R1K w - - 0 1",
    "ex1-10": "k1r5/1p5q/p7/5n2/3nQ3/P7/1RPP1PPP/2B2RK1 b - - 0 1",
    "ex1-11": "5rk1/1p1br1p1/pqn1pp1p/3p4/3P4/P1NQN3/1PP2PPP/1R2R1K1 w - - 0 1",
    "ex1-12": "2kr3r/pp1n2p1/2p1pb2/8/4QB2/2P5/PP3PPP/2R1K2R w K - 0 1"
}

with open('diagrams.json', 'r') as f:
    data = json.load(f)

for k, v in new_fens.items():
    if k not in data:
        data[k] = {"lines": []}
    data[k]['fen'] = v

# Fix 1-8 move lines which were entirely wrong
data["1-8"]["lines"] = [["e4", "Nfd4", "Qh2#"]]
# Fix 1-5 lines 
data["1-5"]["lines"] = [["Rxf3", "gxf3", "Nd4+", "Kh1", "Nxf3"], ["Rxf3", "gxf3", "Nd4+", "Kg2", "Nxf3+", "Kh1", "Rd1+", "Rg1", "Rxg1#"]]
# Fix ex1-5 lines
data["ex1-5"]["lines"] = [["Nh3+", "gxh3", "Qg2#"]]
# Fix ex1-8 lines (solution: 1.Qxh6+ Kxh6 2.Rxh6# or 1...Kg8 2.Rxg7#)
data["ex1-8"]["lines"] = [["Qxh6+", "Kxh6", "Rxh6#"], ["Qxh6+", "Kg8", "Rxg7#"]]

with open('diagrams.json', 'w') as f:
    json.dump(data, f, indent=4)
