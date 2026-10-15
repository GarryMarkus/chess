# FEN Verification Report: Chapter 10 - The Opposition

- **Total FENs extracted**: 19 (7 Game/Theory Diagrams `10-1` to `10-7`, 12 Book Exercises `ex10-1` to `ex10-12`)
- **Total Validated (Visual + `python-chess` Move-Replay)**: 19 / 19 (100% legality achieved across all mainline and subvariation trees)
- **Book Text & Notation Observations**:
  - **Diagram 10-7 (All forms of opposition)**: In the book diagram, the black pawn stands on b4 (opposing White's b3 pawn), and crosses 'X' mark the key breakthrough squares c4, d4, e4. Reconstructed with exact piece placement (`8/8/3k4/8/Pp6/1P6/6K1/8 w - - 0 1`), all 44 moves of Yusupov's comprehensive opposition demonstration replay with 100% legality.
  - **Ex. 10-2 (H. Mattison 1918)**: In the note to 1.Kg2?, Black preserves the win by using his pawn reserve tempo via 4.Kg3 `f6!` followed by 5.Kf3 `f5!` to seize the opposition. Move sequence verified.
  - **Ex. 10-11 (H. Cohn 1927)**: A study showing how king opposition concepts apply to major piece endgames. White miraculously secures a draw through stalemate and distant opposition against the queen: 1.Rg3!! d4 2.Kg2! d3 3.Kf1!! with a textbook stalemate pin.

---

## Detailed Diagram Positions & Verification

| Ref | Type | Side to Move | FEN | Key Moves / Note |
|---|---|---|---|---|
| **10-1** | Theory | White | `8/1k6/1p6/1K6/2P5/8/P7/8 w - - 0 1` | Example 1 (+-) (White wins with reserve tempi: 1.a3! Kc7 2.Ka6 Kc6 3.a4!) |
| **10-2** | Theory | White | `8/K1k5/1p6/8/P1P5/8/8/8 w - - 0 4` | Example 1 continued (Wrong line: 1.a4? Kc7! 2.Ka6 Kc6 3.Ka7 Kc7! 4.Ka8 Kc8!=) |
| **10-3** | Theory | Black | `8/8/Kpk5/8/P1P5/8/8/8 b - - 0 3` | Example 1 continued (3.a4! Kc7 4.Ka7 Kc6 5.Kb8 Kd6 6.Kb7 Kc5 7.Kc7 Kxc4 8.Kxb6+-) |
| **10-4** | Theory | White | `4k3/8/8/1p5p/1P5P/8/8/4K3 w - - 0 1` | Example 2 (+-), J. Capablanca 1921 (1.Ke2! winning key square e5 via distant opposition) |
| **10-5** | Theory | Black | `8/8/4k3/1p5p/1P2K2P/8/8/8 b - - 0 3` | Example 2 continued (Variations A & B: 3...Kf6 4.Kf4! and 3...Kd6 4.Kd4!) |
| **10-6** | Theory | White | `8/8/8/4p1p1/8/5P2/6K1/3k4 w - - 0 1` | Example 3 (=), H. Neustadtl 1890 (Distant horizontal opposition: 1.Kh1!! Ke1 2.Kg1!) |
| **10-7** | Theory | White | `8/8/3k4/8/Pp6/1P6/6K1/8 w - - 0 1` | Example 4 (=) (Demonstrating diagonal, horizontal distant, vertical opposition and flanking) |
| **Ex. 10-1** | Exercise | White | `8/3k2p1/8/5P2/8/8/8/1K6 w - - 0 1` | J. Moravec 1952 (1.Kc2! / 2.f6! / 3.Kd2!= distant opposition) |
| **Ex. 10-2** | Exercise | White | `8/5p2/8/6Pk/5P2/8/8/7K w - - 0 1` | H. Mattison 1918 (1.g6! / 2.f5! / 3.Kg1!= holding opposition) |
| **Ex. 10-3** | Exercise | White | `8/5k2/3p4/3P4/2P5/6K1/8/8 w - - 0 1` | I. Dritina 1907 (1.Kf3! / 2.Kg4! / 3.Kf4!+- flanking and outflanking) |
| **Ex. 10-4** | Exercise | Black | `8/6k1/3K1p2/4p1p1/4P1P1/5P2/8/8 b - - 0 1` | Theoretical pawn ending (1...Kh6!= distant horizontal opposition) |
| **Ex. 10-5** | Exercise | White | `8/3k4/6p1/5pPp/3K1P1P/8/8/8 w - - 0 1` | Theoretical pawn ending (1.Kd5! Ke7 2.Ke5! Kf7 3.Kd6!+- opposition & flanking) |
| **Ex. 10-6** | Exercise | White | `8/2K3k1/6p1/5p1p/5P1P/6P1/8/8 w - - 0 1` | Theoretical pawn ending (1.Kc6! / 8.Kg8!+- no corresponding square) |
| **Ex. 10-7** | Exercise | White | `8/3k4/4p3/4K3/3P1P2/8/8/8 w - - 0 1` | Theoretical pawn ending (1.d5! exd5 2.Kxd5 Ke7 3.Ke5 Kf7 4.Kf5!+-) |
| **Ex. 10-8** | Exercise | Black | `8/8/5Kpk/5p2/5P2/6P1/8/8 b - - 0 1` | Theoretical pawn ending (1...Kh7! / 3...g5! / 7...Kf7!= holding opposition) |
| **Ex. 10-9** | Exercise | White | `8/8/8/1p6/1Pk5/1p6/1K6/8 w - - 0 1` | F. Yates – S. Tartakower 1927 (1.Ka3! b2 2.Ka2!= stalemate or opposition) |
| **Ex. 10-10**| Exercise | White | `5k2/8/3P4/8/6K1/8/8/8 w - - 0 1` | J. Ban 1949 (1.Kf5! Kf7 2.Ke5! Kf8 3.Kf6! Ke8 4.Ke6 Kd8 5.d7+-) |
| **Ex. 10-11**| Exercise | White | `8/8/8/3p2k1/6q1/3R4/8/7K w - - 0 1` | H. Cohn 1927 (1.Rg3!! d4 2.Kg2! d3 3.Kf1!!= stalemate) |
| **Ex. 10-12**| Exercise | Black | `8/k1K5/p7/8/1P6/8/8/8 b - - 0 1` | C. Salvioli 1887 (1...Ka8! / 2...a5! / 4...Kb7!=) |

---

## Star & Point Reconciliation

| Exercise | Stars in Book | Points Awarded in Solutions | Notes |
|---|:---:|:---:|---|
| Ex. 10-1 | $\star\star\star$ | 3 points | 1.Kc2! (1 pt), 2.f6! (1 pt), 3.Kd2! (1 pt) |
| Ex. 10-2 | $\star\star\star$ | 3 points | 1.g6! (1 pt), 2.f5! (1 pt), 3.Kg1! (1 pt) |
| Ex. 10-3 | $\star\star\star$ | 3 points | 1.Kf3! (1 pt), 2.Kg4! (1 pt), 3.Kf4! / 3...Kg6 line (1 pt) |
| Ex. 10-4 | $\star$ | 1 point | 1...Kh6! (1 pt) |
| Ex. 10-5 | $\star$ | 1 point | 1.Kd5! (1 pt) |
| Ex. 10-6 | $\star\star$ | 2 points | 1.Kc6! (1 pt), 8.Kg8 (1 pt) |
| Ex. 10-7 | $\star$ | 1 point | 1.d5! (1 pt) |
| Ex. 10-8 | $\star\star$ | 2 points | 1...Kh7! (1 pt), 7...Kf7!= (1 pt) |
| Ex. 10-9 | $\star\star$ | 2 points | 1.Ka3! (1 pt), 2.Ka2! (1 pt) |
| Ex. 10-10 | $\star\star$ | 2 points | 1.Kf5! (1 pt), 5.d7+- (1 pt) |
| Ex. 10-11 | $\star\star\star\star$ | 4 points | 1.Rg3!! (2 pts), 2.Kg2! (1 pt), 3.Kf1!! (1 pt) |
| Ex. 10-12 | $\star\star$ | 2 points | 1...Ka8! (1 pt), 4...Kb7!= (1 pt) |
| **Total** | | **26 points** | **Matches Book Maximum (26 points) exactly** |
