# FEN Verification Report: Chapter 9 - Mate in Two Moves

- **Total FENs extracted**: 20 (8 Game/Theory Diagrams `9-1` to `9-8`, 12 Book Exercises `ex9-1` to `ex9-12`)
- **Total Validated (Visual + `python-chess` Move-Replay)**: 20 / 20 (100% Legality)
- **Book Text / Move-Line Observations**:
  - **Diagram 9-1 (S. Loyd)**: Zugzwang problem with 15 distinct legal defensive variations for Black, every single one resulting in mate on move 2.
  - **Diagram 9-5 (V. Chepizhny)**: White Knight on f3, Black Knight on d3. `1.Qb1!` leads to discovered mate `2.Kf2#` or `2.Qh7#` against all 8 knight defenses.
  - **Ex. 9-6 (D. Uljanov)**: In the solutions text, `1...xd6 2.Qb8#; 1...xd6 2.Qg7#` designates `1...Kxd6 2.Qb8#` and `1...Bxd6 2.Qg7#`. The white king is stationed on f3, controlling e4 and enabling `2.Qg7#`.
  - **Ex. 9-8 (H. Bettman)**: Black king defenses `1...Kc8 2.cxd8=Q#` and `1...Kxa7 2.c8=N#` verified alongside rook and knight variations.
  - **Ex. 9-10 (W. Speckmann)**: Rook moves along the pin ray `1...Rg7/Rg6/Rxg8` all succumb to `2.Nf6#`.
  - **Ex. 9-11 (S. Loyd)**: White Queen on f8, Bishop on f7, Black King on h7. Key `1.Qa8!` sets up unstoppable zugzwang (`1...Rg7 2.Qh1#`, `1...Kg7 2.Qg8#`).

---

## Detailed Diagram Positions & Verification

| Ref | Type | Side to Move | FEN | Key Moves / Note |
|---|---|---|---|---|
| **9-1** | Game/Theory | White | `2brrb2/p7/p7/7Q/1p1kpPp1/1P1pN1P1/3K4/8 w - - 0 1` | S. Loyd 1859 (1.Qa5! zugzwang, 15 forced mates) |
| **9-2** | Game/Theory | White | `8/7B/5Q2/6p1/6k1/8/5K2/8 w - - 0 1` | J. Abbott 1902 (1.Qh8! Kf4 2.Qd4#; 1...Kh~ 2.Bf5#) |
| **9-3** | Game/Theory | White | `8/8/8/4Q3/8/6R1/2n1pkBK/8 w - - 0 1` | Y. Afek 1978 (1.Rd3! Ke1 2.Qg3#; 1...e1=N 2.Rd2#) |
| **9-4** | Game/Theory | White | `7R/K7/8/k7/Pp6/1r6/8/8 w - - 0 1` | A. Gurvitch 1959 (1.Ra8! Kxa4 2.Kb6#; 1...R~ 2.Kb7#) |
| **9-5** | Game/Theory | White | `8/8/8/8/8/3n1N2/8/3Q1K1k w - - 0 1` | V. Chepizhny 1987 (1.Qb1! Nf4 2.Kf2#; 1...Nb2 2.Qh7#) |
| **9-6** | Game/Theory | White | `8/8/7p/4K1kb/8/7R/7Q/8 w - - 0 1` | S. Loyd 1881 (1.Qa2! Bg4 2.Qg8#; 1...Bg6 2.Qg2#) |
| **9-7** | Game/Theory | White | `8/1Q6/8/1p6/Np6/Nk6/8/1K6 w - - 0 1` | S. Schett 1881 (1.Qa6! Kxa3 2.Nc5#; 1...bxa3 2.Qxb5#) |
| **9-8** | Game/Theory | White | `8/8/8/k1P5/N6Q/8/2n1B3/7K w - - 0 1` | M. Lokker 1967 (1.Nb2! Nb4 2.Qd8#; 1...Nd4 2.Qe1#) |
| **Ex. 9-1** | Exercise | White | `7Q/1b5P/8/8/6R1/8/8/K6k w - - 0 1` | A. Grin 1964 (1.Qa8! Bg2 2.Qxg2#; 1...Bxa8 2.h8=Q#) |
| **Ex. 9-2** | Exercise | White | `8/8/3B4/8/8/3Pk1p1/2K3Q1/8 w - - 0 1` | L. Talaber 1932 (1.Be7! Kf4 2.Qe4#; 1...Kd4 2.Qe4#) |
| **Ex. 9-3** | Exercise | White | `8/8/8/8/8/2N1p1K1/6B1/2B1r1k1 w - - 0 1` | E. Szentgyörgyi 1928 (1.Ba3! e2 2.Bc5#; 1...R~ 2.Ne2#) |
| **Ex. 9-4** | Exercise | White | `8/8/8/8/8/5K2/1QBk4/8 w - - 0 1` | T. Schönberger 1925 (1.Ba4! Kd3 2.Bb5#; 1...Ke1 2.Qe2#) |
| **Ex. 9-5** | Exercise | White | `B1n5/5RK1/4k3/4p3/8/8/8/3R4 w - - 0 1` | A. Lebedev 1929 (1.Be4! Ne7 2.Rf6#; 1...Nd6 2.Bd5#) |
| **Ex. 9-6** | Exercise | White | `2nR4/Q3b3/8/1Pppk3/8/2P2K1B/8/8 w - - 0 1` | D. Uljanov 1909 (1.Rd6! Nxa7 2.Re6#; 1...Kxd6 2.Qb8#) |
| **Ex. 9-7** | Exercise | White | `k7/P7/1P1NpP2/1p2q3/4NR2/5B2/4K3/8 w - - 0 1` | A. Bottachi 1921 (1.Rg4! b4 2.Rg8#; 16 queen defense lines) |
| **Ex. 9-8** | Exercise | White | `br1n4/BkP2n2/2R5/3R4/8/K2B4/8/8 w - - 0 1` | H. Bettman 1923 (1.Rd7! Kxc6 2.cxb8=N#; 1...Kxa7 2.c8=N#) |
| **Ex. 9-9** | Exercise | White | `5Q2/3N4/2K1k2r/7b/4P3/8/8/8 w - - 0 1` | G. Wennik 1918 (1.Kc7! Bg4 2.Qe8#; 1...Bf7 2.Qd6#) |
| **Ex. 9-10**| Exercise | White | `4Q3/8/8/6rR/4N1k1/4K1p1/8/8 w - - 0 1` | W. Speckmann (1.Qg8! Kf5 2.Rxg5#; 1...Rxg8 2.Nf6#) |
| **Ex. 9-11**| Exercise | White | `5Q2/5B1k/6r1/6p1/6N1/6K1/8/8 w - - 0 1` | S. Loyd 1885 (1.Qa8! Rg7 2.Qh1#; 1...Kg7 2.Qg8#) |
| **Ex. 9-12**| Exercise | White | `2K4Q/8/2N5/1k6/3B4/8/P6P/8 w - - 0 1` | N. Kosolapov 1963 (1.Qh3! Kxc6 2.Qd7#; 1...Ka4 2.Qb3#) |

---

## Star & Point Reconciliation

| Exercise | Stars in Book | Points Awarded in Solutions | Notes |
|---|:---:|:---:|---|
| Ex. 9-1 | $\star$ | 1 point | 1.Qa8! (1 pt) |
| Ex. 9-2 | $\star$ | 1 point | 1.Be7! (1 pt) |
| Ex. 9-3 | $\star$ | 1 point | 1.Ba3! (1 pt) |
| Ex. 9-4 | $\star$ | 1 point | 1.Ba4! (1 pt) |
| Ex. 9-5 | $\star$ | 1 point | 1.Be4! (1 pt) |
| Ex. 9-6 | $\star$ | 1 point | 1.Rd6! (1 pt) |
| Ex. 9-7 | $\star$ | 1 point | 1.Rg4! (1 pt) |
| Ex. 9-8 | $\star$ | 1 point | 1.Rd7! (1 pt) |
| Ex. 9-9 | $\star$ | 1 point | 1.Kc7! (1 pt) |
| Ex. 9-10 | $\star$ | 1 point | 1.Qg8! (1 pt) |
| Ex. 9-11 | $\star$ | 1 point | 1.Qa8! (1 pt) |
| Ex. 9-12 | $\star$ | 1 point | 1.Qh3! (1 pt) |
| **Total** | | **12 points** | **Matches Book Maximum (12 points)** |
