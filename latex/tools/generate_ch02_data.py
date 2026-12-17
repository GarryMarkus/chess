#!/usr/bin/env python3
"""
generate_ch02_data.py - Build exact diagrams.json for Chapter 02.
"""

import os
import json

CHAPTER_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "chapters", "yusupov_fundamentals_1", "Chapter02_Mating_motifs_2"))
os.makedirs(CHAPTER_DIR, exist_ok=True)

data = {
  "2-1": {
    "fen": "r2qkbnr/ppp2ppp/2np4/4p2b/2B1P3/2N2N1P/PPPP1PP1/R1BQK2R w - - 0 1",
    "to_move": "White",
    "source": "Legal's Mate opening trap",
    "lines": [
      ["Nxe5", "Bxd1", "Bxf7+", "Ke7", "Nd5#"],
      ["Nxe5", "Nxe5", "Qxh5", "Nxc4", "Qb5+"]
    ]
  },
  "2-2": {
    "fen": "r2qkb1r/ppp1pppp/1n6/3Pn3/4P1b1/2N2N2/PP3PPP/R1BQKB1R w - - 0 1",
    "to_move": "White",
    "source": "H. Berliner -- Rott, Canadian Open, Montreal 1956",
    "lines": [
      ["Nxe5", "Bxd1", "Bb5+", "c6", "dxc6", "Qc7", "cxb7+", "Kd8", "Nxf7#"],
      ["Nxe5", "Bxd1", "Bb5+", "c6", "dxc6", "a6", "c7+", "axb5", "cxd8=Q+", "Rxd8", "Nxd1"],
      ["Nxe5", "Bxd1", "Bb5+", "c6", "dxc6", "Qc7", "cxb7+", "Nd7", "bxa8=Q+"],
      ["Nxe5", "Bxd1", "Bb5+", "Qd7", "Bxd7+", "Nxd7", "Nxd7"]
    ]
  },
  "2-3": {
    "fen": "q1r1k2r/1b3pp1/p3pn2/P1b5/1pN1P2p/3B1P2/1P2Q1PP/R1B2R1K b - - 0 1",
    "to_move": "Black",
    "source": "A. Baburin -- U. Adianto, Liechtenstein 1993",
    "lines": [
      ["Nh5", "Be3"]
    ]
  },
  "2-4": {
    "fen": "q1r1k2r/1b3pp1/p3p3/P1b4n/1pN1P2p/3BBP2/1P2Q1PP/R4R1K b - - 0 1",
    "to_move": "Black",
    "source": "A. Baburin -- U. Adianto, Liechtenstein 1993",
    "lines": [
      ["Ng3+", "hxg3", "hxg3+", "Kg1", "Ke7", "Qe1"],
      ["Ng3+", "hxg3", "hxg3+", "Kg1", "Ke7", "Rfe1", "Rh1+", "Kxh1", "Rh8+", "Kg1", "Rh1+", "Kxh1", "Qh8+", "Kg1", "Qh2+", "Kf1", "Qh1+", "Bg1", "Qxg1#"]
    ]
  },
  "2-5": {
    "fen": "q1r4r/1b2kpp1/p3p3/P1b5/1pN1P3/3BBPp1/1P4P1/R3QRK1 b - - 0 1",
    "to_move": "Black",
    "source": "A. Baburin -- U. Adianto, Liechtenstein 1993",
    "lines": [
      ["Rh1+", "Kxh1", "Rh8+", "Kg1", "Rh1+", "Kxh1", "Qh8+", "Kg1", "Qh2#"]
    ]
  },
  "2-6": {
    "fen": "2r2k1r/pB3pp1/4p3/Q1p1P3/3P2p1/2P1q3/PP3RP1/R5K1 b - - 0 1",
    "to_move": "Black",
    "source": "A. Model -- G. Goldberg, Leningrad 1932",
    "lines": [
      ["g3", "Raf1", "Rh1+", "Kxh1", "Qh6+", "Kg1", "Qh2#"],
      ["g3", "Raf1", "Qh6", "Rxf7+", "Kg8", "Rf8+", "Rxf8", "Rxf8+", "Kxf8", "Qd8+", "Kf7", "Qd7+"]
    ]
  },
  "2-7": {
    "fen": "r1b2rk1/pppp1ppp/8/2b1P3/2B3nq/5N2/PP3PPP/RNBQR1K1 b - - 0 1",
    "to_move": "Black",
    "source": "N.N. -- G. Greco, Europe 1620",
    "lines": [
      ["Qxf2+", "Kh1", "Qg1+", "Nxg1", "Nf2#"],
      ["Qxf2+", "Kh1", "d6"]
    ]
  },
  "2-8": {
    "fen": "r1bqk2r/ppp2ppp/2n5/3p4/2BPn3/2P2N2/P4PPP/R1BQR1K1 w k - 0 1",
    "to_move": "White",
    "source": "G. Greco -- N.N., Europe 1620",
    "lines": [
      ["Rxe4+", "dxe4", "Ng5", "O-O", "Qh5"],
      ["Rxe4+", "dxe4", "Ng5", "Ne5"],
      ["Qb3", "O-O", "Bxd5", "Na5"]
    ]
  },
  "2-9": {
    "fen": "r1bq1rk1/ppp2ppp/2n5/6NQ/2BPp3/2P5/P4PPP/R1B3K1 b - - 0 1",
    "to_move": "Black",
    "source": "G. Greco -- N.N., Europe 1620",
    "lines": [
      ["h6", "Nxf7", "Qf6", "Nxh6+", "Kh8", "Nf7+", "Kg8", "Qh8#"],
      ["h6", "Nxf7", "Rxf7", "Bxf7+", "Kh8", "Bxh6"],
      ["h6", "Nxf7", "Rxf7", "Bxf7+", "Kf8", "Ba3+", "Ne7", "Bb3", "Qe8", "Qd5"]
    ]
  },
  "2-10": {
    "fen": "r1b2r1k/pp3p1p/4pPp1/3q4/3N1Q2/8/P4PPP/2R3KR w - - 0 1",
    "to_move": "White",
    "source": "Variation in the Queen's Gambit",
    "lines": [
      ["Qh6", "Rg8", "Nf3", "Qh5", "Ng5", "Qxh6", "Nxf7#"],
      ["Qh6", "Rg8", "Nf3", "g5", "h4", "e5", "hxg5", "Bf5", "g6", "Bxg6", "Ng5", "Qd3", "Qxh7+", "Bxh7", "Nxf7#"],
      ["Qh6", "Rg8", "Rc3", "e5"]
    ]
  },
  "2-11": {
    "fen": "6rk/1b3pnp/ppqp1BpQ/n4P2/P1p1r3/3P1R2/BPP3PP/R6K w - - 0 1",
    "to_move": "White",
    "source": "M. Heintze -- S. Gratias, East German Women's Ch, Frankfurt/Oder 1977",
    "lines": [
      ["Bxg7+", "Rxg7", "f6", "Rg8", "Qxh7+", "Kxh7", "Rh3+", "Rh4", "Rxh4#"],
      ["dxe4"]
    ]
  },
  "2-12": {
    "fen": "2r2rk1/1b1qbp1n/p3p1p1/1p1p2Np/7Q/1P1BP3/PBP2PPP/3R1RK1 w - - 0 1",
    "to_move": "White",
    "source": "A. Yusupov -- P. Scheeren, European Team Ch, Plovdiv 1983",
    "lines": [
      ["Qxh5", "Bxg5", "Bxg6", "f6", "f4", "Qg7", "fxg5", "Nxg5", "h4", "Ne4", "Bxe4", "dxe4", "Rf4"],
      ["Qxh5", "gxh5", "Bxh7#"],
      ["Qxh5", "Nxg5", "Qh8#"]
    ]
  },
  "2-13": {
    "fen": "3b1rk1/p1q2p1p/bp2pnp1/4NnN1/2P5/7Q/PB3PPP/1BR3K1 w - - 0 1",
    "to_move": "White",
    "source": "M. Olesen -- W. Buehl, US Open 1992",
    "lines": [
      ["Ng4", "Nh5", "Qxh5", "gxh5", "Nh6+", "Nxh6", "Bxh7#"],
      ["Ng4", "Nxg4", "Qxh7#"]
    ]
  },
  "2-14": {
    "fen": "r4rk1/p1pn1p1p/1p3p1B/8/3P4/4P3/PP3PqP/R2QK2R w KQ - 0 1",
    "to_move": "White",
    "source": "H. Pillsbury -- F. Lee, London 1899",
    "lines": [
      ["Qf3", "Qxf3", "Rg1+", "Kh8", "Bg7+", "Kg8", "Bxf6+", "Qg4", "Rxg4#"],
      ["Qf3", "Qg6", "Bxf8", "Rxf8", "O-O-O"]
    ]
  },
  "2-15": {
    "fen": "r4rk1/2p1qpp1/p1p5/2Ppn2b/2PQ1N1p/4P3/PB3PPP/R4RK1 b - - 0 1",
    "to_move": "Black",
    "source": "M. Euwe -- P. Romanovsky, Leningrad 1934",
    "lines": [
      ["Nf3+", "gxf3", "Qg5+", "Ng2", "h3", "Qxg7+", "Qxg7", "Bxg7", "hxg2"],
      ["Nf3+", "gxf3", "Qg5+", "Kh1", "Bxf3#"]
    ]
  },
  "ex2-1": {
    "fen": "r1b2rk1/p1p2p1p/2p1pB2/8/3P4/P7/1PP2PqP/R2QK2R w - - 0 1",
    "to_move": "White",
    "source": "Koschtenko -- Lerner, USSR 1962",
    "points": 1,
    "stars": 1,
    "lines": [
      ["Qf3", "Qxf3", "Rg1+"],
      ["Qf3", "Qg6", "Kd2", "Qh6+", "Kc3", "Re8", "Rhg1+", "Kf8", "Bg7+", "Qxg7", "Rxg7", "Kxg7", "Qxc6"]
    ]
  },
  "ex2-2": {
    "fen": "rn3r1k/ppp3pp/8/4bP1Q/2BqN3/8/PP3p1P/2R2K1R w - - 0 1",
    "to_move": "White",
    "source": "R. Kynoch -- I. Jamieson, Scotland 1994",
    "points": 1,
    "stars": 1,
    "lines": [
      ["Ng5", "h6", "Qg6"],
      ["Ng5", "h6", "Qg6", "Qxc4+", "Rxc4", "hxg5", "h4"],
      ["Ng5", "h6", "Qg6", "hxg5", "Qh5#"]
    ]
  },
  "ex2-3": {
    "fen": "1q1r1r2/1bb2pk1/pN1pp3/4n1p1/1PPQP3/1N2BPp1/P5P1/2RR1B1K b - - 0 1",
    "to_move": "Black",
    "source": "A. Kabatianski -- R. Atlas, Roslavl 1989",
    "points": 1,
    "stars": 1,
    "lines": [
      ["Rh8+", "Kg1", "Rh1+", "Kxh1", "Rh8+", "Kg1", "Rh1+", "Kxh1", "Qh8+", "Kg1", "Qh2#"]
    ]
  },
  "ex2-4": {
    "fen": "r4r1k/5p1p/p2p1Pp1/2p3Q1/q1P1P3/7P/1P4P1/1R3R1K w - - 0 1",
    "to_move": "White",
    "source": "D. Bronstein -- P. Keres, Budapest 1950",
    "points": 3,
    "stars": 3,
    "lines": [
      ["Rf4", "Qc2", "Qh6", "Qxb1+", "Kh2", "Rg8", "Qxh7+", "Kxh7", "Rh4#"],
      ["Rf4", "Rg8", "Rh4"],
      ["Qh6", "Rg8", "Rf4", "g5"]
    ]
  },
  "ex2-5": {
    "fen": "1rb1nrk1/5p1p/p1q1p1p1/1pbp2N1/2P2P2/PP1BP3/1B4PP/1R1QK2R w K - 0 1",
    "to_move": "White",
    "source": "Swinarjow -- Jakobjanz, Zchakaja 1982",
    "points": 1,
    "stars": 1,
    "lines": [
      ["Qh5", "gxh5", "Bxh7#"],
      ["Qh5", "Nf6", "Bxf6"],
      ["Qh5", "h6", "Qxh6"]
    ]
  },
  "ex2-6": {
    "fen": "r1bq1rk1/pp1pb1p1/2n1p3/4P1P1/3P4/2P5/P4PP1/R1BQK2R w KQ - 0 1",
    "to_move": "White",
    "source": "A. Gaensmantel -- W. Eff, Eppingen 1988",
    "points": 2,
    "stars": 2,
    "lines": [
      ["Rh8+", "Kxh8", "Qh5+", "Kg8", "g6", "Rf5", "Qh7+", "Kf8", "Qh8#"]
    ]
  },
  "ex2-7": {
    "fen": "r1bqk2r/ppp1nppp/2np4/2b1p3/2B1P3/2NP1N2/PPP2PPP/R1BQK2R w KQkq - 0 1",
    "to_move": "White",
    "source": "H. Spatz -- A. Lund, Bavaria 1989",
    "points": 1,
    "stars": 1,
    "lines": [
      ["Ng5", "O-O", "Qh5", "h6", "Nxf7", "Bxf2+", "Kd1", "Bg4+", "Qxg4", "Rxf7", "Bxf7+", "Kxf7", "Rf1"]
    ]
  },
  "ex2-8": {
    "fen": "6k1/1b5p/pp1pPqp1/2p1r3/8/8/PPQ2PPP/3R1RK1 b - - 0 1",
    "to_move": "Black",
    "source": "Johelsson -- Belawenez, Correspondence Olympiad 1979",
    "points": 2,
    "stars": 2,
    "lines": [
      ["Qf3", "gxf3", "Rg5+", "Kh1", "Bxf3#"],
      ["Bxg2", "f4"],
      ["Rg5", "f3"]
    ]
  },
  "ex2-9": {
    "fen": "r1bq1rk1/ppn3bp/2p1p1p1/3pN1Nn/P2P1P1P/3B4/1PP3P1/R1BQK2R w - - 0 1",
    "to_move": "White",
    "source": "P. Svedenborg -- A. Berglund, Norway 1992",
    "points": 2,
    "stars": 2,
    "lines": [
      ["Qxh5", "gxh5", "Bxh7+", "Kh8", "Ng6#"],
      ["Qxh5", "Bxe5", "Qxh7#"],
      ["Qxh5", "h6", "Qxg6"],
      ["Nxh7", "Rxf4", "Nxg6"]
    ]
  },
  "ex2-10": {
    "fen": "r2qkb1r/pp2nppp/3p4/2pNp1B1/2BnP1b1/3P1N2/PPP2PPP/R2QK2R w KQkq - 0 1",
    "to_move": "White",
    "source": "G. Buckley -- N.N., London 1840",
    "points": 2,
    "stars": 2,
    "lines": [
      ["Nxe5", "Bxd1", "Nf6+", "gxf6", "Bxf7#"],
      ["Nxd4", "Bxd1", "Bb5+", "Qd7", "Bxd7+", "Kxd7", "Bxe7", "Bxe7", "Nf5"]
    ]
  },
  "ex2-11": {
    "fen": "r1bq2rk/5p1p/2np1PpQ/pnp1p3/1p2P2N/2PP2P1/PP4BP/R2N1RK1 w - - 0 1",
    "to_move": "White",
    "source": "P. Jirovsky -- Z. Adamek, Mlada Boleslav 1992",
    "points": 2,
    "stars": 2,
    "lines": [
      ["Nf3", "Qf8", "Ng5", "Qxh6", "Nxf7#"],
      ["Nf3", "g5", "Nxg5", "Rxg5", "Qxg5"],
      ["Nf3", "Qxf6", "Ng5", "Qg7", "Nxf7"]
    ]
  },
  "ex2-12": {
    "fen": "r1bn1rk1/ppp1q1pp/1b1p1n2/3Pp1B1/4N2N/2P4P/PP2BPP1/R2QK2R b KQ - 0 1",
    "to_move": "Black",
    "source": "B. Horwitz -- L. Bledow, Berlin 1837",
    "points": 2,
    "stars": 2,
    "lines": [
      ["Nxe4", "Bxe7", "Bxf2+", "Kf1", "Ng3#"],
      ["Bxf2+", "Nxf2"]
    ]
  },
  "scoring": {
    "max_points": 20,
    "excellent": 17,
    "good": 14,
    "pass": 11,
    "advice": "If you scored less than 11 points, it is recommended to read the chapter again and repeat the exercises which you got wrong."
  }
}

target_file = os.path.join(CHAPTER_DIR, "diagrams.json")
with open(target_file, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)

print(f"Successfully wrote {len(data)-1} diagrams and scoring to {target_file}")
