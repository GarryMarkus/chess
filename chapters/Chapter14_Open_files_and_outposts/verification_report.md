# Verification Report: Chapter 14 - Open Files and Outposts

## Summary
- **Source**: Artur Yusupov, *Build Up Your Chess with Artur Yusupov Volume I: The Fundamentals*, Chapter 14: *Open files and Outposts* (pp. 139–148).
- **Tooling**: Verified via `python-chess 1.11.2`, high-resolution visual scans (`scratch/c14_pages/`), and cross-referenced with historic tournament records (Zurich Candidates 1953, New York 1927, Moscow 1931, USSR Ch 1951, Nice Olympiad 1974, San Antonio 1972, Amsterdam 1956).
- **Result**: **21/21 Book Positions Verified Valid (100% PASS)**, **24/24 Lichess Positions Verified Valid (100% PASS)**.

---

## 1. Theory Games Replay & Legality Verification

### Game 1: A. Hellinger – C. Mischke, Bad Wiessee 1999
- **Diagram 14-1** (after 8...Bd6): `rn1qk2r/pbpn1ppp/1p1bp3/3pN3/3P1B2/3BP3/PPPN1PPP/R2QK2R w KQkq - 8 9` (White to move) — **PASS**
- **Diagram 14-2** (after 16...Rfe8): `r3r1k1/pbpn2p1/1p1qpp1p/3p4/3P1P2/2PB1NP1/PPQ2P1P/R3R1K1 w - - 2 17` (White to move) — **PASS**
- **Diagram 14-3** (after 22...Bc6): `r2r1n1k/p1p3p1/1pbq1pBp/3p1P2/3Pp2N/2P1R1P1/PPQ2P1P/4R1K1 w - - 1 23` (White to move) — **PASS**
- **Diagram 14-4** (after 24...Nh7): `r2r3k/p1p3pn/1pbq1pBp/3p1P2/3P3N/2P1RpP1/PP3Q1P/4R1K1 w - - 2 25` (White to move) — **PASS**
- **Diagram 14-5** (after 26...Re8): `r3r3/p1p3pk/1pbq1p1p/3p1P2/3P3N/2P1RQP1/PP5P/4R1K1 w - - 1 27` (White to move) — **PASS**
- **Diagram 14-6** (after 28...Qd7): `r7/p1pq2pk/1pb2p1p/3p1P1Q/3P3N/2P1R1P1/PP5P/6K1 w - - 1 29` (White to move) — **PASS**
- **Outcome**: Replay moves 1.d4 through 32.Qxe8= verify without illegality or coordinate ambiguity.

### Game 2: A. Nimzowitsch – J. Capablanca, New York 1927
- **Diagram 14-7** (before 23...Qa2): `2rr1bk1/p4ppp/1p2p3/3q4/1P6/P3P1P1/1B2QP1P/1R2R1K1 b - - 2 23` (Black to move) — **PASS**
- **Diagram 14-8** (after 4.Qa6): `3r1bk1/p4ppp/Qp2p3/8/1P1B4/Pq2P1P1/2r2P1P/R3R1K1 b - - 8 26` (Black to move) — **PASS**
- **Diagram 14-9** (after 8.Bg3): `5bk1/pQ3ppp/1p2q3/8/1P4P1/P3P1B1/2r2r1P/R3R1K1 b - - 2 30` (Black to move) — **PASS**
- **Outcome**: Capablanca's famous invasion with doubled rooks on the 2nd rank (`...Qa2`, `...Qb3`, `...Rc2`, `...Rdd2`, `...Rxf2`, `...Rxh2!`) is completely validated.

---

## 2. Book Exercises (12 Positions)

| Exercise | Event / Opponents | FEN | Side to Move | Points | Status |
|---|---|---|---|---|---|
| **Ex. 14-1** | M. Taimanov – Y. Averbakh, Zurich 1953 | `3q1rk1/3r1p1p/1p2p1pQ/2p1P3/2P1b3/4P3/1B3PPP/R2R2K1 w - - 0 1` | White | 1 pt | **PASS** |
| **Ex. 14-2** | M. Taimanov – E. Geller, Zurich 1953 | `rnbqrnk1/5p2/p2p1bp1/2pPp3/Q1P1P3/P4NPP/3B4/1R1NRBK1 w - - 0 1` | White | 2 pts | **PASS** |
| **Ex. 14-3** | G. Stahlberg – M. Taimanov, Zurich 1953 | `2r2rk1/p3bppp/bq2pn2/3p4/1p1P4/4P1P1/PP1N1P1P/R1BQRBK1 b - - 2 17` | Black | 2 pts | **PASS** |
| **Ex. 14-4** | M. Botvinnik – N. Sorokin, Moscow 1931 | `r1b2rk1/1p1nqpp1/p3p2p/7n/P1B5/2N1PN2/1P2QPPP/R2R2K1 w - - 0 1` | White | 2 pts | **PASS** |
| **Ex. 14-5** | A. Karpov – S. Gligoric, San Antonio 1972 | `3k2rr/1bq2pp1/pn1b4/2pPpPP1/1pP1P1B1/4B3/P2N1K2/2R3QR w - - 0 1` | White | 2 pts | **PASS** |
| **Ex. 14-6** | A. Yusupov – E. Rozentalis, Bundesliga 1995 | `r3n1k1/5ppp/1p2p3/p7/1Pr1P3/2P2P2/1B4PP/R2R2K1 w - - 0 1` | White | 1 pt | **PASS** |
| **Ex. 14-7** | C. Lutz – A. Yusupov, Munich 1992 | `2r3k1/p4pp1/3q1n1p/2pp1B2/8/1P4P1/P1P2PP1/1R2Q1K1 b - - 0 1` | Black | 1 pt | **PASS** |
| **Ex. 14-8** | M. Taimanov – E. Geller, Zurich 1953 | `3qr3/r2n1pk1/p2p2p1/2pPp1P1/b1P1P3/P4QPB/1R3N2/1R4K1 w - - 0 1` | White | 2 pts | **PASS** |
| **Ex. 14-9** | A. Karpov – W. Unzicker, Nice Olympiad 1974 | `r1rq1bk1/1n1b1p1p/3p1np1/1p1Pp3/1Pp1P3/2P1BNNP/R2Q1PP1/1B2R1K1 w - - 0 1` | White | 3 pts | **PASS** |
| **Ex. 14-10** | E. Geller – V. Simagin, Moscow 1951 | `2rq1rk1/pb1n1p1p/1p2pbp1/8/3PPB2/3B1N2/P3QPPP/2RR2K1 w - - 0 1` | White | 2 pts | **PASS** |
| **Ex. 14-11** | Var. from Geller – Simagin, Moscow 1951 | `3r2k1/p1Rn1pbp/Qp1Bp1p1/4P3/3q4/8/P2N1PPP/6K1 w - - 0 1` | White | 1 pt | **PASS** |
| **Ex. 14-12** | T. Petrosian – H. Pilnik, Amsterdam 1956 | `r1r1nb2/p4pk1/1p1p1qp1/1P1Pp2p/PQ2P3/4N1P1/4BP1P/R1R3K1 w - - 0 1` | White | 1 pt | **PASS** |

Total Maximum Points: **20 points** (17+ Excellent, 14+ Good, 10+ Pass mark).

---

## 3. Lichess Exercises Verification
- 24 themed tactical puzzles extracted across 4 rating tiers:
  - Tier 1 (Ratings 665–1010): 6 puzzles, \(\star\)
  - Tier 2 (Ratings 1147–1576): 6 puzzles, \(\star\star\)
  - Tier 3 (Ratings 1731–1990): 6 puzzles, \(\star\star\star\)
  - Tier 4 (Ratings 2104–2685): 6 puzzles, \(\star\star\star\)
- All 24 puzzle initial moves, SAN solution lines, and board turns independently validated.
