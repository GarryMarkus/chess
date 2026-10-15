# FEN Verification Report: Chapter 5 - Double Check

- **Total FENs extracted**: 22 (10 Game/Theory Diagrams `5-1` to `5-10`, 12 Book Exercises `ex5-1` to `ex5-12`)
- **Total Validated (Visual + `python-chess` Move-Replay)**: 22 / 22
- **Book Text / Move-Line Errors**: 1 typographical translation error discovered:
  - **Diagram 5-5 (L.Engels – R.Cardoso)**: In the variation following `3...Rxg7 4.Rh3+`, the English book text prints `4...Rh5 5.Rxh5+ Kh7 6.Rxh7#`. On the board, the piece on e8 is a bishop, not a rook. The German original notation `Lh5` (Läufer) was mistranslated as `Rh5`. Black's only legal moves are `4...Bh5` (blocked) and `4...Rh7`. Both lead to mate: `4...Bh5 5.Rxh5+ Rh7 6.Rxh7#` or `4...Rh7 5.Rxh7#`. Intent preserved.

---

## Detailed Diagram Positions & Verification

| Ref | Type | Side to Move | FEN | Key Moves / Note |
|---|---|---|---|---|
| **5-1** | Game/Theory | White | `rn1qkbnr/ppp2ppp/8/8/4Np2/5b2/PPPPQ1PP/R1B1KB1R w KQkq - 0 7` | A.Meek – N.N. 1855 (7.Nf6# double check mate) |
| **5-2** | Game/Theory | Black | `r1b1q1kr/ppNnb1pp/5n2/8/3P4/8/PPP2PPP/R1BQKB1R b KQ - 0 10` | Lohmann – Teschner 1950 (10...Bb4# double check mate) |
| **5-3** | Game/Theory | White | `r1b1k2r/ppp2ppp/2p5/8/3Qn1q1/8/PPPB2PP/2KR1B1R w kq - 0 1` | Maczuski – Kolisch 1864 (1.Qd8+!! decoy, 2.Bg5+ double check, 3.Rd8#) |
| **5-4** | Game/Theory | White | `r3q2k/pp3rp1/1np4p/3pBb2/3P4/4PP1P/PPQ4K/1B2R1R1 w - - 0 1` | Frydman – Vukovic 1936 (1.Rxg7!!, 4.Rg7+, 5.Rh7+, 6.Rh8# double checks) |
| **5-5** | Game/Theory | White | `2r1b1k1/p1q1brp1/1p2p1QB/4p3/4N3/2PBR3/P5PP/6K1 w - - 0 1` | Engels – Cardoso 1949 (1.Qh7+!! decoy, 2.Nf6+ double check, mate in 6) |
| **5-6** | Game/Theory | Black | `8/5k2/2R1bnpp/2q2p2/5P2/4PB2/3R1KPP/8 b - - 0 1` | Sugar – Vegh 1979 (1...Ng4+!, 3...Qxf4+!! decoy, 6...Nf2# double check mate) |
| **5-7** | Game/Theory | White | `r4r1k/1bp4p/p3Pp1B/1pb2P1Q/7N/1P2p1PK/P6P/q7 w - - 0 1` | Friendly game (1.Ng6+!!, 4.Bg7+!! double check, 5.Qh7#) |
| **5-8** | Game/Theory | White | `r1b1kb1r/pp2nppp/2pQ4/6B1/2B1P3/2N5/PqP2PPP/R3K2R w KQkq - 0 1` | Disti – Rozsypal 1900 (1.Rd1!, 3.Qd8+!!, 4.Ba5+ double check, 5.Rd8#) |
| **5-9** | Game/Theory | White | `2r4k/4Q1pp/3P4/8/3q4/1B6/P4nPP/5RK1 w - - 0 1` | Dreev – Yusupov 2003 (Surviving double check: 1.g3! Nh3+ 2.Kg2+-) |
| **5-10**| Game/Theory | Black | `r5k1/pb1p2pp/1p2p3/1N1nn3/P2N4/5qP1/1P3P1P/R2Q1RK1 b - - 0 1` | Chandler 1998 (1...Qg2+!! 2.Kxg2 Nf4+ 3.Kg1 Nh3#) |
| **Ex. 5-1** | Exercise | White | `3r1n1k/3P3p/pp3q2/2pQp3/P1P3B1/3b2R1/1P5P/6K1 w - - 0 1` | Nei – Petrosian 1960 (1.Qg8+!! Kxg8 2.Be6+ Kh8 3.Rg8#) |
| **Ex. 5-2** | Exercise | Black | `r4rk1/8/p5n1/1p3b2/2q5/P1N1B1Q1/1PPR2PP/5RK1 b - - 0 1` | Kondrakov – Gluhouski 1965 (1...Qxf1+!! 2.Kxf1 Bd3+ 3.Ke1 Rf1#) |
| **Ex. 5-3** | Exercise | White | `r4nkr/p3b2p/1pp1p1qB/5Q2/2BP4/2P4P/P5P1/4R1K1 w - - 0 1` | Djurkovic – Cserna 1986 (1.Rxe6!! Qxf5 2.Rg6# double check mate) |
| **Ex. 5-4** | Exercise | White | `6r1/p4rkp/3RQ1n1/1pp1p1B1/2p1P3/2P3R1/P4qPK/8 w - - 0 1` | Witkowski – Blaschack 1953 (1.Qxe5+!!, 2.Bf6+, 3.Bg7+ double checks, 4.Rh6#) |
| **Ex. 5-5** | Exercise | White | `rnb1k2r/pp2ppbp/2p5/3Q4/8/5N2/P1qB1PPP/3RKB1R w Kkq - 0 11` | Linder – Kruglikov 1965 (11.Qd8+!!, 12.Ba5+ double check, 13.Rd8#) |
| **Ex. 5-6** | Exercise | Black | `r2r2k1/5p2/3p2p1/1N2p1q1/2P2n1p/4N1n1/5RPP/3RQBK1 b - - 0 1` | Ponomarev – Pugacev 1989 (1...Nh3+!! 2.gxh3 Ne2+ 3.Kh1 Qg1#) |
| **Ex. 5-7** | Exercise | White | `r1b2r1k/pp3p1p/2n2NpB/q2pQ3/8/7P/PPP3P1/2K4R w - - 0 1` | Mabs – Alexander 1961 (1.Bg7+!! Kxg7 2.Ne8+ Kh6 3.Qf4+ g5 4.Qf6+ Kh5 5.Ng7+ Kh4 6.Qf2#) |
| **Ex. 5-8** | Exercise | White | `rnb1kb1r/pp3ppp/2p5/4q3/4n3/3Q4/PPPB1PPP/2KR1BNR w kq - 0 9` | Reti – Tartakower 1910 (9.Qd8+!!, 10.Bg5+ double check, 11.Rd8#) |
| **Ex. 5-9** | Exercise | White | `r1b1k2r/ppp3pp/1qp5/2b1Pp2/3Qn3/5N2/PPPBNPPP/3RK2R w Kkq - 0 1` | Vukovic – Deutsch 1920 (1.Qd8+!!, 2.Bg5+, 3.Rd8+, 4.e6+!, 5.Nf4+, 6.Ne5#) |
| **Ex. 5-10**| Exercise | Black | `3rk2r/pp3p1p/6n1/2Qnp3/8/P1Pq4/R3NPPP/2B1K2R b Kk - 0 1` | Chistiakov – Kogan 1933 (1...Qd1+!! 2.Kxd1 Ne3+ 3.Ke1 Rxd1#) |
| **Ex. 5-11**| Exercise | White | `r2q1rk1/pb3pbp/np4pQ/3p4/1P1N4/P2BP3/1B3PPP/R3K2R w KQ - 0 1` | Cramer – Zilverberg 1992 (1.Qxg7+!! Kxg7 2.Nf5+ Kg8 3.Nh6#) |
| **Ex. 5-12**| Exercise | Black | `3r3k/6p1/3b4/2pb2qp/8/1P2Pr1P/PB1pQPP1/R2N1NK1 b - - 0 1` | Tarrasch – Alekhine 1922 (1...Qxg2+!!, 3 double checks: 2...Rg3+, 3...Rg2+, 4...Rh2+, 5...Rh1#) |

---

## Star & Point Reconciliation

| Exercise | Stars in Book | Points Awarded in Solutions | Notes |
|---|:---:|:---:|---|
| Ex. 5-1 | $\star$ | 1 point | 1.Qg8+!! (1 pt) |
| Ex. 5-2 | $\star$ | 1 point | 1...Qxf1+!! (1 pt) |
| Ex. 5-3 | $\star$ | 1 point | 1.Rxe6!! (1 pt) |
| Ex. 5-4 | $\star\star$ | 2 points | 1.Rd7! or 2.Bf6+! (1 pt), 3.Bg7+!! (1 pt) |
| Ex. 5-5 | $\star$ | 1 point | 11.Qd8+!! (1 pt) |
| Ex. 5-6 | $\star$ | 1 point | 1...Nh3+!! (1 pt) |
| Ex. 5-7 | $\star\star$ | 2 points | 1.Bg7+!! (1 pt), 5.Ng7+ (1 pt) |
| Ex. 5-8 | $\star$ | 1 point | 9.Qd8+!! (1 pt) |
| Ex. 5-9 | $\star\star$ | 2 points | 2.Bg5+ (1 pt), 4.e6+! (1 pt) |
| Ex. 5-10 | $\star$ | 1 point | 1...Qd1+!! (1 pt) |
| Ex. 5-11 | $\star$ | 1 point | 1.Qxg7+!! (1 pt) |
| Ex. 5-12 | $\star\star$ | 2 points | 1...Qxg2+!! (1 pt), 5...Rh1# (1 pt) |
| **Total** | | **16 points** | **Matches Book Maximum (16 points)** |
