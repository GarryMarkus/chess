# FEN Verification Report: Chapter 4 - Simple Pawn Endings

- **Total FENs extracted**: 22 (10 Game/Theory Diagrams `4-1` to `4-10`, 12 Book Exercises `ex4-1` to `ex4-12`)
- **Total Validated (Visual + `python-chess` Move-Replay)**: 22 / 22
- **Book Text / Move-Line Errors**: 0 (All move sequences, variations, and alternatives in Yusupov Chapter 4 are 100% legal chess moves).

---

## Detailed Diagram Positions & Verification

| Ref | Type | Side to Move | FEN | Key Moves / Note |
|---|---|---|---|---|
| **4-1** | Theory | White / Black | `8/3k4/8/3K4/3P4/8/8/8 w - - 0 1` | Example 1 (c6/d6/e6 key squares, mutual zugzwang) |
| **4-2** | Game/Theory | Black | `8/8/8/6p1/7k/8/6K1/8 b - - 0 1` | Maroczy – Marshall 1903 (1...Kg4 2.Kh2 Kf3 3.Kh3 g4+ 4.Kh2 Kf2) |
| **4-3** | Theory | White | `8/8/3k4/8/3K4/8/3P4/8 w - - 0 1` | Example 3 (Reserve tempo 1.d3! Ke6 2.Kc5!) |
| **4-4** | Theory | White / Black | `8/8/8/8/8/7p/7k/5K2 w - - 0 1` | Example 4 (Rook pawn drawing zone, 1.Kf2= / 1...Kg3 2.Kg1) |
| **4-5** | Theory | White | `8/7K/4k3/7P/8/8/8/8 w - - 0 1` | Example 5 (1.Kg8! Kf5=) |
| **4-6** | Study/Theory | White / Black | `8/8/8/8/1k6/7K/7P/8 w - - 0 1` | Y. Averbakh (Black draws with 1...Kc5, White wins with 1.Kg4) |
| **4-7** | Theory | White | `8/2k5/3p4/K2P4/8/8/8/8 w - - 0 1` | Example 7 (5th-rank pawn: 1.Ka6! Kd7 2.Kb7 Ke7 3.Kc7) |
| **4-8** | Theory | White | `8/8/8/3p4/3P1k2/1K6/8/8 w - - 0 1` | Example 8 (1.Kb4!? Ke3! 2.Kc3! Ke4 3.Kc2! to stalemate) |
| **4-9** | Theory | Black | `8/8/8/8/1P6/6k1/8/6K1 b - - 0 1` | Example 9 (Rule of the square: 1...Kf4=) |
| **4-10**| Study/Theory | White | `8/5p2/4p3/8/3P4/5k2/P7/5K2 w - - 0 1` | R. Bianchetti 1925 (Deflecting pawn: 1.d5! exd5 2.a4 Ke4 3.a5) |
| **Ex. 4-1** | Exercise | White | `8/8/8/1p6/8/1Pk5/8/1K6 w - - 0 1` | N. Grigoriev 1925 (1.b4! Kxb4 2.Kb2!=) |
| **Ex. 4-2** | Exercise | White | `8/8/8/3kp3/8/8/8/3K4 w - - 0 1` | 1.Ke1! Ke4 2.Ke2!= |
| **Ex. 4-3** | Exercise | White | `4k3/8/8/8/1P6/8/8/3K4 w - - 0 1` | 1.Kc2! Ke7 2.Kb3! Kd6 3.Ka4! Kc6 4.Ka5 Kb7 5.Kb5+- |
| **Ex. 4-4** | Exercise | White | `8/7p/4K2P/8/5k2/8/8/8 w - - 0 1` | 1.Kf6! Ke4 2.Kg7 Kf5 3.Kxh7 Kf6 4.Kg8+- |
| **Ex. 4-5** | Exercise | White | `8/8/8/1k6/8/K7/6P1/8 w - - 0 1` | N. Grigoriev (1.Kb3! Kc5 2.Kc3 Kd5 3.Kd3... 6.Kg3!+-) |
| **Ex. 4-6** | Exercise | White | `k7/8/1p6/8/1P6/5K2/8/8 w - - 0 1` | N. Grigoriev 1925 (1.b5! Kb7 2.Ke4 Kc7 3.Ke5! Kd7 4.Kd5!) |
| **Ex. 4-7** | Exercise | White | `8/7p/8/4kpPP/8/8/8/5K2 w - - 0 1` | 1.h6! Ke6 2.g6! hxg6 3.h7+- |
| **Ex. 4-8** | Exercise | White | `8/8/3p4/k7/P1P5/p7/2K5/8 w - - 0 1` | N. Grigoriev 1923 (1.Kb3! a2 2.Kb2! Kb4 3.Ka1! Kxa4 4.c5!) |
| **Ex. 4-9** | Exercise | White | `8/8/3p4/2k5/4P3/8/8/1K6 w - - 0 1` | 1.e5! dxe5 2.Kc1! Kd5 3.Kd1! Ke4 4.Ke2= |
| **Ex. 4-10**| Exercise | White | `8/7k/5Pp1/8/5K2/8/8/8 w - - 0 1` | L. Prokes (1.Kg5! Kh8!? 2.Kh6! g5 3.f7+- and mate next) |
| **Ex. 4-11**| Exercise | White | `1k6/1p2K3/1P6/2P5/8/8/8/8 w - - 0 1` | 1.Kd8 Ka8 2.c6! bxc6 3.Kc7+- |
| **Ex. 4-12**| Exercise | White | `8/8/8/7p/2K5/8/6kP/8 w - - 0 1` | 1.h4! Kg3 2.Kd3 Kxh4 3.Ke2 Kg3 4.Kf1= |

---

## Star & Point Reconciliation

| Exercise | Stars in Book | Points Awarded in Solutions | Notes |
|---|:---:|:---:|---|
| Ex. 4-1 | $\star$ | 1 point | 1.b4! (1 pt) |
| Ex. 4-2 | $\star\star$ | 2 points | 1.Ke1! (2 pts) |
| Ex. 4-3 | $\star\star$ | 2 points | 3.Ka4! (1 pt), 5.Kb5 (1 pt) |
| Ex. 4-4 | $\star$ | 1 point | 1.Kf6! (1 pt) |
| Ex. 4-5 | $\star\star$ | 2 points | 1.Kb3! (1 pt), 6.Kg3 (1 pt) |
| Ex. 4-6 | $\star\star$ | 2 points | 1.b5! (1 pt), 3.Ke5! (1 pt) |
| Ex. 4-7 | $\star\star$ | 2 points | 1.h6! (2 pts) |
| Ex. 4-8 | $\star\star\star$ | 3 points | 1.Kb3! (1 pt), 2.Kb2! (1 pt), 4.c5! (1 pt) |
| Ex. 4-9 | $\star\star\star$ | 3 points | 1.e5! (2 pts), 3.Kd1! (1 pt) |
| Ex. 4-10 | $\star\star$ | 2 points | 1.Kg5! (1 pt), 2.Kh6! (1 pt) |
| Ex. 4-11 | $\star$ | 1 point | 1.Kd8 Ka8 2.c6! (1 pt) |
| Ex. 4-12 | $\star$ | 1 point | 1.h4! (1 pt) |
| **Total** | | **22 points** | **Matches Book Maximum (22 points)** |
