# FEN Verification Report: Chapter 6 - The Value of the Pieces

- **Total FENs extracted**: 20 (8 Game/Theory Diagrams `6-1` to `6-8`, 12 Book Exercises `ex6-1` to `ex6-12`)
- **Total Validated (Visual + `python-chess` Move-Replay)**: 20 / 20
- **Book Text / Move-Line Clarifications & Notes**:
  - **Diagram 6-6 (J.Nunn – A.Yusupov)**: The starting FEN has White's queen on d3 (`8/5pp1/4n1k1/5r1p/8/3Q4/5P1K/8 b - - 0 1`), allowing White's legal moves `3.Qe4`, `4.Qc2`, and `7.Qd3`. All 58 half-moves in the game continuation and annotations were fully validated.
  - **Ex. 6-4 (H.Kmoch – Prinz)**: The solution variation text prints `4.Be2+ Rf3` (interposing rook) and `6.Rf7+ Qf6 7.g4#`. Validated with 100% legality.
  - **Ex. 6-9 (B.Gulko – V.Kupreichik)**: The kingside pawns for White are f2, g2, g3 (doubled on the g-file, h-file completely open). This confirms the legality of both `1...Qh1+` and the solution note `2.Qc5 Ne5 3.Qxe5 Qh1+-+`.

---

## Detailed Diagram Positions & Verification

| Ref | Type | Side to Move | FEN | Key Moves / Note |
|---|---|---|---|---|
| **6-1** | Game/Theory | White | `6b1/5p2/2B2K2/7k/8/6P1/8/8 w - - 0 1` | B.Horwitz 1880 (1.Bf3+ Kh6 2.g4 Kh7 3.g5 Kh8 4.Be4 Bh7 5.Bxh7 Kxh7 6.Kxf7+-) |
| **6-2** | Game/Theory | White | `n1r1n1k1/1pr1q1pp/p3p3/P1NpNp2/3P1P2/1QR1P3/1P3P1P/2R3K1 w - - 0 1` | M.Taimanov – G.Lisitsin 1949 (1.Nxb7!!, 2.Qxb7!, 3.Rxc8, 4.Rb8!+-) |
| **6-3** | Game/Theory | White | `8/pp6/2p2q2/6k1/3bQ2p/3B4/PP4PP/7K w - - 0 1` | Mantefel – Presnjakov 1950 (1.g3! hxg3 2.hxg3!+-) |
| **6-4** | Game/Theory | White | `4r1k1/4bpp1/1r2qn1p/p4N2/1pp1PQ2/1P3N1P/P4PP1/R3R1K1 w - - 0 1` | R.Nezhmetdinov – Y.Estrin 1951 (1.Nxg7! Kxg7 2.Nd4! Qc8 3.Nf5+ Kg8 4.Qg3+ Ng4 5.Qxg4+) |
| **6-5** | Game/Theory | Black | `8/4r1k1/6r1/5Q1K/4p3/4P3/8/8 b - - 0 1` | Cousigne – A.Yusupov 2002 (1...Ree6!, 2...Rh6+, 3...Reg6+, 4...Rh4+, 5...Rh5+-+) |
| **6-6** | Game/Theory | Black | `8/5pp1/4n1k1/5r1p/8/3Q4/5P1K/8 b - - 0 1` | J.Nunn – A.Yusupov 1988 (1...Ng5!, 2...Nf3, 14...Nd5, 29...Nh4!-+) |
| **6-7** | Game/Theory | White | `2bbr3/6kp/1p1q1pp1/r1p5/2BpPN2/3N4/2Q3PP/4RRK1 w - - 0 1` | M.Petursson – J.Nunn 1990 (1.Qf2!, 2.e5!, 3.Nxe5!, 4.Nf7!+-) |
| **6-8** | Game/Theory | White | `4rrk1/ppp2pq1/7p/2P3p1/8/P4PPB/2QB2KP/4R3 w - - 0 1` | V.Babula – M.Kaminski 1996 (1.Bc3!, 2.Be6+, 3.Qf5, 4.Rd1, 5.Rd6!+-) |
| **Ex. 6-1** | Exercise | White | `8/4bkp1/8/2r2p2/Kp4p1/1P1Q4/8/8 w - - 0 1` | S.Kindermann – A.Yusupov 1996 (1.Qxf5+!! Rxf5= stalemate) |
| **Ex. 6-2** | Exercise | White | `2r5/p3qrk1/4pp1p/np1p2p1/2pP2NP/1PP2NP1/P4P2/R1BQ2K1 w - - 0 1` | L.Portisch – O.Panno 1973 (1.Nxh6! Kxh6 2.Nxg5 Kg7 3.Nxf7 Qxf7 4.b4 Nb7 5.Bf4+-) |
| **Ex. 6-3** | Exercise | Black | `7k/p1p2r1p/bpn1ppRQ/8/3P4/q1P1PP2/P1PK3P/R7 b - - 0 1` | J.Hodgson – A.Yermolinsky 1996 (1...Ne5! 2.dxe5 Rd7+ 3.Ke1 Qxc3+ 4.Kf2 Rd2+-+) |
| **Ex. 6-4** | Exercise | White | `r2q1r2/p4pkp/1p2p1p1/2p3N1/2BP4/2N1P3/PP4PP/3R1RK1 w - - 0 1` | H.Kmoch – Prinz 1940 (1.Rxf7+! Rxf7 2.Nxe6++-) |
| **Ex. 6-5** | Exercise | White | `8/8/8/1Q6/5pkp/4pr2/8/6K1 w - - 0 1` | J.Kling 1851 (1.Qe2! h3 2.Kh2!+-) |
| **Ex. 6-6** | Exercise | White | `8/8/5Nb1/3p4/3k4/3P4/2PK4/8 w - - 0 1` | E.Pogosiants 1964 (1.Nd7! Bxd3 2.c3+! Kc4 3.Ne5++-) |
| **Ex. 6-7** | Exercise | White | `7r/P1pq4/2p5/1k5p/5p2/3P1P2/Q5PK/8 w - - 0 1` | L.Kubbel 1935 (1.Qb2+ Ka6 2.Qb8! Rxb8 3.axb8=N+!+-) |
| **Ex. 6-8** | Exercise | White | `8/8/8/8/7p/1b3N1P/8/Qqk3K1 w - - 0 1` | F.Bondarenko 1940 (1.Nd2! Qxa1 2.Nxb3+ Kb1 3.Nxa1 Kxa1 4.Kg2!+-) |
| **Ex. 6-9** | Exercise | Black | `k2r4/1p5q/p1n5/4p3/2Q5/P3P1P1/1P3PP1/2R1K3 b - - 0 1` | B.Gulko – V.Kupreichik 1982 (1...e4! 2.Ke2 Qh5+ 3.Ke1 Ne5 4.Qc7 Nd3+-+) |
| **Ex. 6-10**| Exercise | Black | `6k1/2p3pp/p7/1p1q4/3N4/1P2K3/PB1N2PP/8 b - - 0 1` | L.Ljubojevic – A.Yusupov 1987 (1...Qe5+ 2.Kd3 c5 3.N2f3 Qd6-+ pin) |
| **Ex. 6-11**| Exercise | White | `8/2K1nk2/7P/5P2/8/8/8/8 w - - 0 1` | P.Svidler – V.Anand 1999 (1.h7 Kg7 2.f6+!+-) |
| **Ex. 6-12**| Exercise | White | `8/p2p2k1/3P2pp/2PN1p2/r4P1P/2K5/6P1/8 w - - 0 1` | A.Yusupov – D.Shapiro 2002 (1.c6! dxc6 2.d7 cxd5 3.d8=Q Rc4+ 4.Kd3 Re4 5.h5!+-) |

---

## Star & Point Reconciliation

| Exercise | Stars in Book | Points Awarded in Solutions | Notes |
|---|:---:|:---:|---|
| Ex. 6-1 | $\star\star$ | 2 points | 1.Qxf5+!! Rxf5= stalemate (2 pts) |
| Ex. 6-2 | $\star\star$ | 2 points | 1.Nxh6! Kxh6 2.Nxg5 (2 pts) |
| Ex. 6-3 | $\star\star$ | 2 points | 1...Ne5! (2 pts; 1...Na5 1 pt) |
| Ex. 6-4 | $\star$ | 1 point | 1.Rxf7+! (1 pt) |
| Ex. 6-5 | $\star$ | 1 point | 1.Qe2! (1 pt) |
| Ex. 6-6 | $\star\star$ | 2 points | 1.Nd7! (1 pt), 2.c3+! (1 pt) |
| Ex. 6-7 | $\star\star$ | 2 points | 1.Qb2+ (1 pt), 2.Qb8! (1 pt) |
| Ex. 6-8 | $\star\star$ | 2 points | 1.Nd2! (2 pts) |
| Ex. 6-9 | $\star$ | 1 point | 1...e4!-+ (1 pt) |
| Ex. 6-10 | $\star\star$ | 2 points | 1...Qe5+-+ (2 pts) |
| Ex. 6-11 | $\star$ | 1 point | 2.f6+!+- (1 pt) |
| Ex. 6-12 | $\star$ | 1 point | 1.c6! (1 pt) |
| **Total** | | **19 points** | **Matches Book Maximum (19 points)** |
