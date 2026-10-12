# FEN Verification Report: Chapter 7 - The Discovered Attack

- **Total FENs extracted**: 22 (10 Game/Theory Diagrams `7-1` to `7-10`, 12 Book Exercises `ex7-1` to `ex7-12`)
- **Total Validated (Visual + `python-chess` Move-Replay)**: 22 / 22
- **Book Text / Move-Line Verification**:
  - **Diagram 7-5 (J.Zukertort – J.Blackburne)**: Verified the black king position on f8, where 1.Bg7+ delivers check with the bishop while discovering attacks. On 1...Kg8 2.Qxe7 wins Black's queen; if 1...Qxg7, 2.Qe8# is mate. Replays cleanly.
  - **Ex. 7-8 (Bansdorf – Lipola)**: Verified the recapture move notation in the solution text `1.Qxc8+!! Kxc8 2.Bh3++-` (Black king recaptures on c8, allowing the discovered check on h3 which wins Black's queen on h1).
  - **Ex. 7-11 (Biesbardis – Borisov)**: Verified Black's complete pawn chain `a6, b6, d6, e6` (`ppqppb2`), allowing the book's secondary variation `1...exd5 2.Bxf6 g6 3.exd5+-`.
  - All moves, check flags (`+`), mate flags (`#`), and variations validated with exit code 0.

---

## Detailed Diagram Positions & Verification

| Ref | Type | Side to Move | FEN | Key Moves / Note |
|---|---|---|---|---|
| **7-1** | Game/Theory | Black | `r2qkbnr/pp1b1ppp/2n1p3/1BppP3/3P4/2P2N2/PP3PPP/RNBQK2R b KQkq - 0 6` | Example 1 (6...Nxe5! discovered attack wins pawn) |
| **7-2** | Game/Theory | Black | `r1b1kb1r/pp1n1ppp/2p1p3/q2p2N1/2PP4/2NBP3/PPQ2PPP/R3K2R b KQkq - 0 9` | Karff – Graf-Stivenson 1955 (9...dxc4! opens 5th rank for 10...Qxg5) |
| **7-3** | Game/Theory | Black | `r1b1kbnr/pp3ppp/1qn1p3/3pP3/3P4/3B1N2/PP3PPP/RNBQK2R b KQkq - 0 7` | Milner-Barry Gambit (7...Nxd4?? 8.Nxd4 Qxd4 9.Bb5+ winning queen) |
| **7-4** | Game/Theory | White | `r1bqr1k1/p1p2ppp/3b1n2/2p3B1/3P4/2NQ1N2/PP3PPP/R4RK1 w - - 0 14` | Ghitescu – Fischer 1960 (14.dxc5?? 14...Bxh2+! winning queen) |
| **7-5** | Game/Theory | White | `5k2/pb2q3/1p6/2rPB3/4Q3/1P2R3/P1r3PP/6K1 w - - 0 1` | Zukertort – Blackburne 1883 (1.Bg7+! Kg8 2.Qxe7+-) |
| **7-6** | Game/Theory | Black | `6rk/p5bp/1p1Q4/2p1B3/2P5/1P2R2P/q5PK/8 b - - 0 1` | Reshevsky – Byrne 1973 (1...Qxg2+! 2.Kxg2 Bxe5+ discovered check) |
| **7-7** | Game/Theory | White | `rn2kb1r/ppq2ppp/4pn2/4N3/3p1B2/8/PPP2PPP/RN1Q1RK1 w kq - 0 10` | Ferraro – Navarro 1996 (10.Ng6!+- discovered attack on queen and rook) |
| **7-8** | Game/Theory | White | `r1br2kb/pp2pp1p/3p1npB/q7/2P1P3/2N5/PP1QBPPP/R4RK1 w - - 0 13` | Medor – Zunker 1973 (13.Nd5!+- double threat of mate and winning queen) |
| **7-9** | Game/Theory | Black | `7k/1b1r2p1/p6p/1p2qN2/3bP3/3Q4/P5PP/1B1R3K b - - 0 1` | Von Popiel – Marco 1902 (1...Bg1!!-+ threatening mate on h2 and Rxd3) |
| **7-10**| Game/Theory | White | `rn1q1rk1/pb2bppp/1p1pp3/2p5/2PP4/5NP1/PPQ1PPBP/R1B2RK1 w - - 0 11` | Kanzaveli – Running 1993 (11.Ng5! threatening mate and winning exchange) |
| **Ex. 7-1** | Exercise | White | `1r4k1/3nppbp/p2p2p1/q7/2b5/2N3P1/P2QPPBP/2RR2K1 w - - 0 1` | Fischer – Spassky 1972 (1.Nd5! Qxd2 2.Nxe7+ Kf8 3.Rxd2 Kxe7 4.Rxc4) |
| **Ex. 7-2** | Exercise | White | `3kr1r1/ppp2p1p/2bp4/2nNPB2/2P2P2/1P6/P1QB1qPP/R6K w - - 0 1` | Urdis – Laiwa 1959 (1.Ba5!+- unmasking defense on g2, threatening Bxc7#) |
| **Ex. 7-3** | Exercise | Black | `8/2p1kp2/1p6/2r5/4r1PK/P2R3P/4n3/4Q3 b - - 0 1` | Ravinsch – Tamm 1979 (1...Rh5+!! 2.Kxh5 Nf4+ 3.Kg5 Ne6+ 4.Kf5 Rxe1) |
| **Ex. 7-4** | Exercise | White | `r3k2r/pp1n1ppp/2p1b3/3pP3/3P1N2/q2BQ3/P1P3PP/R4RK1 w kq - 0 1` | Morphy – Loewenthal 1858 (1.Nxe6 fxe6 2.Bg6+! winning queen) |
| **Ex. 7-5** | Exercise | White | `3rn2k/ppb2rpp/2ppqp2/5N2/2P1P3/1P5Q/PB3PPP/3RR1K1 w - - 0 1` | Tarrasch – Blackburne 1890 (1.Nh6! Qxh3 2.Nxf7+ Kg8 3.gxh3 Kxf7 4.f4) |
| **Ex. 7-6** | Exercise | Black | `r1b2rk1/ppp2ppp/1b1p1q2/3P4/BPPp4/8/PB1PQPPP/R4RK1 b - - 0 1` | S.Tarrasch (1...d3! 2.Bxf6 dxe2-+ or 2.Qxd3 Qxb2-+) |
| **Ex. 7-7** | Exercise | White | `r1b2rk1/2q2ppp/p1pppn2/8/Q1P5/B1PB4/P4PPP/R2R2K1 w - - 0 1` | Domuls – Kazhoks 1980 (1.Bxd6! Qxd6 2.Bxh7+ Kxh7 3.Rxd6+-) |
| **Ex. 7-8** | Exercise | White | `Q1bk4/p5p1/6r1/3p4/8/2P5/2PK1P1P/R4B1q w - - 0 1` | Bansdorf – Lipola 1957 (1.Qxc8+!! Kxc8 2.Bh3+ winning queen on h1) |
| **Ex. 7-9** | Exercise | Black | `4r1k1/pb4p1/1pq2nQp/8/2PB1P1R/3R4/P5PP/6K1 b - - 0 1` | Tolush – Antoshin 1956 (1...Re1+ 2.Kf2 Ne4+ 3.Kxe1 Qxg6-+) |
| **Ex. 7-10**| Exercise | White | `r4rk1/ppqn1pbp/2n1b1p1/3pN3/N2P1B2/P7/1P2BPPP/R2Q1RK1 w - - 0 1` | Votruba – Josephson 1980 (1.Nxg6!+- discovered attack on c7) |
| **Ex. 7-11**| Exercise | White | `2rr2k1/1b3ppp/ppqppb2/2n5/2P1P1Q1/1PN3P1/PB3PBP/3RR1K1 w - - 0 1` | Biesbardis – Borisov 1982 (1.Nd5! Bxb2 2.Ne7+ Kf8 3.Nxc6+-) |
| **Ex. 7-12**| Exercise | White | `3r1q1k/p5b1/1r3p1p/1ppBpQpP/4P3/2P3P1/PP1R1PK1/3R4 w - - 0 1` | Trifunovic – Aaron 1962 (1.Bg8!+- threatening Qh7# and Rxd8) |

---

## Star & Point Reconciliation

| Exercise | Stars in Book | Points Awarded in Solutions | Notes |
|---|:---:|:---:|---|
| Ex. 7-1 | $\star$ | 1 point | 1.Nd5! (1 pt) |
| Ex. 7-2 | $\star\star$ | 2 points | 1.Ba5!+- (2 pts) |
| Ex. 7-3 | $\star\star$ | 2 points | 1...Rh5+!! (1 pt), 2...Nf4+-+ (1 pt) |
| Ex. 7-4 | $\star$ | 1 point | 1.Nxe6 fxe6 2.Bg6+! (1 pt) |
| Ex. 7-5 | $\star\star$ | 2 points | 1.Nh6! (1 pt), 4.f4+- (1 pt) |
| Ex. 7-6 | $\star$ | 1 point | 1...d3! (1 pt) |
| Ex. 7-7 | $\star$ | 1 point | 1.Bxd6!+- (1 pt) |
| Ex. 7-8 | $\star$ | 1 point | 1.Qxc8+!! (1 pt) |
| Ex. 7-9 | $\star$ | 1 point | 2...Ne4+ (1 pt) |
| Ex. 7-10 | $\star$ | 1 point | 1.Nxg6!+- (1 pt) |
| Ex. 7-11 | $\star$ | 1 point | 1.Nd5! (1 pt) |
| Ex. 7-12 | $\star$ | 1 point | 1.Bg8!+- (1 pt) |
| **Total** | | **15 points** | **Matches Book Maximum (15 points)** |
