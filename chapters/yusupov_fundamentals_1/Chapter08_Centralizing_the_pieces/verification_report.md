# FEN Verification Report: Chapter 8 - Centralizing the Pieces

- **Total FENs extracted**: 20 (8 Game/Theory Diagrams `8-1` to `8-8`, 12 Book Exercises `ex8-1` to `ex8-12`)
- **Total Validated (Visual + `python-chess` Move-Replay)**: 20 / 20
- **Book Text / Move-Line Clarifications & Validations**:
  - **Diagram 8-8 (H.Pillsbury – G.Marco)**: The sequence leading to Diagram 8-8 features `18.Nxd7! Qxd7` (the black queen recaptures on d7, not the knight), followed by the exchange sacrifice `19.Rxf6!+- a5 20.Raf1 Ra6`. Replay validated 100% legal to the exact diagram position.
  - **Ex. 8-1 (B.Spassky – R.Fischer)**: In the variation `1.Rxf8+`, Black responds with the bishop capture `1...Bxf8!` (since Black's rook was already on g7), correctly punishing White's inaccuracy after `2.Ne5??` (or `2.Re8??`) with `2...Qxg2#`.
  - **Ex. 8-2 (A.Nimzowitsch – O.Duras)**: The continuation involves `1...Rh5!` (Black's h8-rook activates via the h-file) followed by `2.Qd3 Rdh8?!` and `8...Bxf1 9.Rxf1 g5! 10.f3! gxh3 11.g4 R5h7! 12.Bxg5 Re8 13.Kh2 Kc7 14.Rc1+ Kd7 15.f4+-`. Fully verified in engine replay.
  - **Ex. 8-3 (R.Fischer – F.Olafsson)**: In the line `1...c5 2.Ndxe6! Bxe6 3.Bxf6 exf6 4.Nxe6`, Black's capture `4...Qxe6` loses to `5.Re1+-` pinning the centralized queen to the king on e8.
  - **Ex. 8-4 (A.Rubinstein – B.Nikolaev)**: The bishop retreats to `6...Be7!`, permitting `9...Rae8` while `10.Rcf1 Bd8` returns the bishop. At move 17, the knight relocates `17...Nh8!`, returning later via `26...Ng6 27.h5 1-0`. All 27 moves verified legal.
  - **Ex. 8-6 (A.Rubinstein – S.Tarrasch)**: Fixed typographical error in the book's sub-variation: the text printed `3...Rxf1+ 4.Qxf1 Rxf1+ 5.Kxf1 Rf8+`, but Black's queen on f6 blocked the f8-rook (and Black only had two rooks). The true intended line is `3...Qxf1+! 4.Qxf1 Rxf1+ 5.Kxf1 Rf8+ 6.Ke2 Nd7 7.Ra5` (100% legal and verified).
  - **Ex. 8-12 (R.Fischer – E.Geller)**: Fixed typographical error in book solution: line 414 had `2...Kb8`, but Black's king was on e8 and rooks on a8/f8. The intended move is `2...Rb8` contesting the open b-file.
  - **Diagram 8-4 (A.Nimzowitsch – V.Vukovic)**: Corrected legacy FEN to the true game position `4r2k/7p/2q5/2p1pQ2/8/P7/6PP/2R4K w - - 0 1` (King on h8, Rook on e8), which allows Black's legal defensive sideline `2...Rg8` and natural transition to Diagram 8-5.

---

## Detailed Diagram Positions & Verification

| Ref | Type | Side to Move | FEN | Key Moves / Note |
|---|---|---|---|---|
| **8-1** | Game/Theory | Black | `3r4/1r3kp1/b4p2/p2p4/3b1P2/3P1BP1/P1R2NK1/3R4 b - - 0 1` | S.Tarrasch – A.Rubinstein 1912 (1...Rb2! bishop dominance) |
| **8-2** | Game/Theory | White | `8/6p1/b4p2/p2p1P2/3k2P1/3PbK1N/P1B5/8 w - - 0 11` | S.Tarrasch – A.Rubinstein 1912 (King invasion of the centre) |
| **8-3** | Game/Theory | White | `8/p3B2k/1p6/1P6/7K/6Q1/6p1/5q2 w - - 0 1` | P.Keres – R.Fischer 1962 (1.Qe5!! sudden queen centralization saves draw) |
| **8-4** | Game/Theory | White | `4r2k/7p/2q5/2p1pQ2/8/P7/6PP/2R4K w - - 0 1` | A.Nimzowitsch – V.Vukovic 1927 (1.h3 c4 2.Qc2 Rg8; mainline 1.Qh5! Re7 2.Rd1 Kg7 reaching 8-5) |
| **8-5** | Game/Theory | Black | `8/4r1kp/6q1/2pQp3/8/P7/6PP/3R3K b - - 0 4` | A.Nimzowitsch – V.Vukovic 1927 (Centralized queen dominates position) |
| **8-6** | Game/Theory | Black | `rn1q1rk1/pbp1bppp/1p3n2/3pN1B1/3P4/2NBP3/PP3PPP/R2Q1RK1 b - - 0 9` | H.Pillsbury – G.Marco 1900 (9.Ne5 'posting up' knight) |
| **8-7** | Game/Theory | White | `r2q1rk1/1b1nbp1p/p4np1/1p1pN1B1/2pP1P2/2N1P2Q/PPB3PP/R4RK1 w - - 0 15` | H.Pillsbury – G.Marco 1900 (15.f5! opening lines for kingside assault) |
| **8-8** | Game/Theory | White | `5rk1/1b1qbp2/r4Rp1/p2p2B1/2pP3Q/2p1P3/PPB3PP/5RK1 w - - 2 21` | H.Pillsbury – G.Marco 1900 (21.Bxg6! fxg6 22.Rxf8+ Bxf8 23.Rxf8+! mates) |
| **Ex. 8-1** | Exercise | White | `5r1k/pp2b1rp/8/6q1/3QR3/2pN4/P1P2RP1/6K1 w - - 0 1` | B.Spassky – R.Fischer 1960 (1.Re5! centralizing rook onto e5) |
| **Ex. 8-2** | Exercise | White | `1k1r3r/pp2b1p1/1q2p1p1/3pP3/bP6/8/P1NQ1PPP/R1B2RK1 w - - 0 1` | A.Nimzowitsch – O.Duras 1912 (1.Nd4! magnificent central blockade) |
| **Ex. 8-3** | Exercise | White | `r1b1kb1r/4p2p/pqp1pnp1/3pB3/3N4/5N2/PPP2PPP/R2Q1RK1 w kq - 0 1` | R.Fischer – F.Olafsson 1959 (1.Ng5! targeting e6 weakness) |
| **Ex. 8-4** | Exercise | White | `r2q1rk1/pb1nbppp/1pp3n1/3pN3/3P4/2NBP1B1/PP3PPP/R2Q1RK1 w - - 0 1` | A.Rubinstein – B.Nikolaev 1903 (1.f4! securing central knight outpost) |
| **Ex. 8-5** | Exercise | Black | `4rbk1/1R3pp1/2Q5/6p1/3rn3/q2N2P1/5PBP/5RK1 b - - 0 1` | A.Anastasian – A.Yusupov 2003 (1...Re6! 2.Qc8 Nd6-+ centralization) |
| **Ex. 8-6** | Exercise | White | `1n1r1rk1/R5p1/5q1p/4p3/8/4P1P1/4Q1BP/R5K1 w - - 0 1` | A.Rubinstein – S.Tarrasch 1923 (1.Be4! centralizing bishop to control dark squares) |
| **Ex. 8-7** | Exercise | White | `r2b1rk1/2pn3p/1p1pq3/5pp1/1PP5/4NPP1/2Q1PB1P/2RR2K1 w - - 0 1` | A.Rubinstein – F.Sämisch 1925 (1.b5! securing the d5-outpost) |
| **Ex. 8-8** | Exercise | White | `R2b4/2pr1q1k/1p1p2n1/1P1N1p1p/2P2Pp1/2Q3P1/1B2P2P/6K1 w - - 0 1` | A.Rubinstein – F.Sämisch 1925 (1.Ne3! winning pawn by force -> mate) |
| **Ex. 8-9** | Exercise | White | `2rq1rk1/4bppp/pn1p4/1p2p1P1/4P2P/2N1BP1R/PPPQ4/1K1R4 w - - 0 1` | R.Fischer – J.Bolbochan 1962 (1.Bxb6! Qxb6 2.Nd5 monster knight) |
| **Ex. 8-10**| Exercise | White | `2kr1b1r/pp3pp1/2p1pn1p/8/2PPnq1P/2B2NN1/PPQ2PP1/1K1R3R w - - 0 1` | R.Fischer – R.Steinmeyer 1963 (1.Ne5! centralized knight dominates) |
| **Ex. 8-11**| Exercise | White | `3r3r/kpp3pp/p1pqbpn1/2N5/Q2PP3/5NPP/PP4P1/2R2RK1 w - - 0 1` | R.Fischer – S.Gligoric 1966 (1.Nxa6! crushing sacrifice on the flank) |
| **Ex. 8-12**| Exercise | Black | `r3k3/1b4pp/p3B3/2b1p1B1/2p5/3q4/P5PP/4QR1K b - - 0 1` | R.Fischer – E.Geller 1967 (1...Be4!-+ central bishop repels assault) |

---

## Star & Point Reconciliation

| Exercise | Stars in Book | Points Awarded in Solutions | Notes |
|---|:---:|:---:|---|
| Ex. 8-1 | $\star\star\star$ | 3 points | 1.Re5! (3 pts) |
| Ex. 8-2 | $\star\star\star$ | 3 points | 1.Nd4! (3 pts), 1.Bb2 (1 pt) |
| Ex. 8-3 | $\star\star$ | 2 points | 1.Ng5! (1 pt), 1...c5 line (1 pt) |
| Ex. 8-4 | $\star\star$ | 2 points | 1.f4! (2 pts), 1.Qh5/1.Nxg6 (1 pt) |
| Ex. 8-5 | $\star\star$ | 2 points | 1...Re6! (2 pts), 1...Rd6 (1 pt) |
| Ex. 8-6 | $\star\star$ | 2 points | 1.Be4! (2 pts), 1.Rb7/1.Rb1 (1 pt) |
| Ex. 8-7 | $\star\star$ | 2 points | 1.b5! (2 pts), 1.Nd5/1.Rd5 (1 pt) |
| Ex. 8-8 | $\star\star\star$ | 3 points | 1.Ne3! (3 pts), 1.Qd3/1.Qd4 (2 pts) |
| Ex. 8-9 | $\star$ | 1 point | 1.Bxb6! Qxb6 2.Nd5 (1 pt) |
| Ex. 8-10 | $\star\star$ | 2 points | 1.Ne5! (2 pts), 1.Ba5/1.Nxe4 (1 pt) |
| Ex. 8-11 | $\star\star$ | 2 points | 1.Nxa6! (2 pts) |
| Ex. 8-12 | $\star\star\star$ | 3 points | 1...Be4! (3 pts), 1...h6 (2 pts), 1...Qe4 (1 pt) |
| **Total** | | **27 points** | **Matches Book Maximum (27 points)** |
