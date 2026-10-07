import json

data = {
    "2-1": {"fen": "r2qkbnr/ppp2ppp/2np4/4p2b/2B1P3/2N2N1P/PPPP1PP1/R1BQK2R w - - 0 1", "to_move": "White"},
    "2-2": {"fen": "r2qkb1r/ppp1pppp/1n6/3Pn3/4P1b1/2N2N2/PP3PPP/R1BQKB1R w - - 0 1", "to_move": "White"},
    "2-3": {"fen": "q1r1k2r/1b3pp1/p3pn2/P1B5/1pN1P2p/3B1P2/1P2Q1PP/R1B2R1K b - - 0 1", "to_move": "Black"},
    "2-4": {"fen": "q1r1k2r/1b3pp1/p3p3/P1B4n/1pN1P2p/3BBP2/1P2Q1PP/R4R1K b - - 0 1", "to_move": "Black"},
    "2-5": {"fen": "q1r4r/1b2kpp1/p3p3/P1B5/1pN1P3/3BBPp1/1P4P1/R3QRK1 b - - 0 1", "to_move": "Black"},
    "2-6": {"fen": "2r2k1r/pB3pp1/4p3/Q1p1P3/3P2p1/2P1q3/PP3RP1/R5K1 b - - 0 1", "to_move": "Black"},
    "2-7": {"fen": "r1b2rk1/pppp1ppp/8/2b1P3/2B3nq/5N2/PP3PPP/RNBQR1K1 b - - 0 1", "to_move": "Black"},
    "2-8": {"fen": "r1bqk2r/ppp2ppp/2n5/3p4/2BPn3/2P2N2/P4PPP/R1BQR1K1 w - - 0 1", "to_move": "White"},
    "2-9": {"fen": "r1bq1rk1/ppp2ppp/2n5/6NQ/2BPp3/2P5/P4PPP/R1B3K1 b - - 0 1", "to_move": "Black"},
    "2-10": {"fen": "r1b2r1k/pp5p/4pPp1/3q4/3N1Q2/8/P4PPP/2R3KR w - - 0 1", "to_move": "White"},
    "2-11": {"fen": "6rk/1b3pnp/ppqp1BpQ/n4P2/P1p1r3/3P1R2/BPP3PP/R6K w - - 0 1", "to_move": "White"},
    "2-12": {"fen": "2r2rk1/1b1qbp1n/p3p1p1/1p1p2Np/7Q/1P1BP3/PBP2PPP/3R1RK1 w - - 0 1", "to_move": "White"},
    "2-13": {"fen": "3b1rk1/p1q2p1p/bp2pnp1/4N1N1/2P5/7Q/PB3PPP/1BR3K1 w - - 0 1", "to_move": "White"},
    "2-14": {"fen": "r4rk1/p1pn1p1p/1p3p1B/8/3P4/4P3/PP3PqP/R2QK2R w - - 0 1", "to_move": "White"},
    "2-15": {"fen": "r4rk1/2p1qpp1/p1p5/2Ppn2b/2PQ1N1p/4P3/PB3PPP/R4RK1 b - - 0 1", "to_move": "Black"},
    "ex2-1": {"fen": "r1b2rk1/p1p2p1p/2p1pB2/8/3P4/P7/1PP2PqP/R2QK2R w - - 0 1", "to_move": "White"},
    "ex2-2": {"fen": "rn3r1k/ppp3pp/8/4bP1Q/2BqN3/8/PP3p1P/2R2K1R w - - 0 1", "to_move": "White"},
    "ex2-3": {"fen": "1q1r1r2/1bb2pk1/pN1pp3/4n1p1/1PPQP3/1N2BPp1/P5P1/2RR1B1K b - - 0 1", "to_move": "Black"},
    "ex2-4": {"fen": "r4r1k/5p1p/p2p1Pp1/2p3Q1/q1P1P3/7P/1P4P1/1R3R1K w - - 0 1", "to_move": "White"},
    "ex2-5": {"fen": "1rb1nrk1/5p1p/p1q1p1p1/1pbp2N1/2P2P2/PP1BP3/1B4PP/1R1QK2R w - - 0 1", "to_move": "White"},
    "ex2-6": {"fen": "r1bq1rk1/pp1pb1p1/2n1p3/4P1P1/3P4/2P5/P4PP1/R1BQK2R w - - 0 1", "to_move": "White"},
    "ex2-7": {"fen": "r1bqk2r/ppp1nppp/2np4/2b1p3/2B1P3/2NP1N2/PPP2PPP/R1BQK2R w - - 0 1", "to_move": "White"},
    "ex2-8": {"fen": "6k1/1b5p/pp1pPqp1/2p1r3/8/8/PPQ2PPP/3R1RK1 b - - 0 1", "to_move": "Black"},
    "ex2-9": {"fen": "r1bq1rk1/ppn3bp/2p1p1p1/3pN1Nn/P2P1P1P/3B4/1PP3P1/R1BQK2R w - - 0 1", "to_move": "White"},
    "ex2-10": {"fen": "r2qkb1r/pp2nppp/3p4/2pNp1B1/2BnP1b1/3P1N2/PPP2PPP/R2QK2R w - - 0 1", "to_move": "White"},
    "ex2-11": {"fen": "r1bq2rk/5p1p/2np1PpQ/pnp1p3/1p2P2N/2PP2P1/PP4BP/R2N1RK1 w - - 0 1", "to_move": "White"},
    "ex2-12": {"fen": "r1bn1rk1/ppp1q1pp/1b1p1n2/3Pp1B1/4N2N/2P4P/PP2BPP1/R2QK2R b - - 0 1", "to_move": "Black"}
}
with open('chapters/Chapter02_Mating_motifs_2/diagrams.json', 'w') as f:
    json.dump(data, f, indent=4)
