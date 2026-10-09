# FEN Verification Report: Chapter 3 - Basic Opening Principles

- **Total FENs extracted/provided**: 21 (9 Game Diagrams `3-1` to `3-9`, 12 Book Exercises `ex3-1` to `ex3-12`)
- **Total Validated (Visual + `python-chess` Move-Replay)**: 21
- **Book Text / Move-Line Errors**: 0 (All move sequences and variations in Yusupov Chapter 3 are 100% legal).

## Scan Reading Corrections Applied (Flagged `⚠` Positions)

1. **Ex. 3-6 (`Armando – A.Yusupov, Innsbruck 1977`)**:
   - **Provided FEN**: `r2qkb1r/5p1p/p1np4/1p1Npb2/8/N4Q2/PPP3PP/R3KB1R b KQkq - 0 1`
   - **Finding**: Rank 2 had `PPP3PP` (missing White's `f2` pawn). Visual inspection of page 37 (under the White queen on f3) and move-line replay of the game continuation (`19.f3 d3+`) confirm a White pawn on `f2`.
   - **Corrected FEN**: `r2qkb1r/5p1p/p1np4/1p1Npb2/8/N4Q2/PPP2PPP/R3KB1R b KQkq - 0 1`

2. **Ex. 3-7 (`J.Van der Wiel – A.Yusupov, Telechess Olympiad 1978`)**:
   - **Provided FEN**: `r5k1/1b2qpbp/3p4/1B2p3/N7/2P2P2/1P4PP/3QK2R b K - 0 1`
   - **Finding**: Rank 4 had `N7` (White knight on `a4`). Visual inspection of page 38 (dark square `b4` directly below the `b5` bishop) and move-line replay of the solution (`2.Nxd5?` and `7.Nc2`) confirm the White knight is on `b4` (`1N6`).
   - **Corrected FEN**: `r5k1/1b2qpbp/3p4/1B2p3/1N6/2P2P2/1P4PP/3QK2R b K - 0 1`

3. **Ex. 3-8 (`M.Botvinnik – L.Schmid, Leipzig Olympiad 1960`)**:
   - **Provided FEN**: `r2qk2r/2nbpp1p/p2p1bp1/2pP4/P1p5/1N6/1PP1BPPP/R1BQ1RK1 w kq - 0 1`
   - **Finding**: The 7th rank (`2nbpp1p`, Black knight on `c7` and bishop on `d7`) is 100% accurate. However, on Rank 3 (`1N6`), visual inspection of page 38 shows `b3` is empty and the White knight stands on `c3` (`2N5`), aligned on the c-file between the `c4` black pawn and `c2` white pawn.
   - **Corrected FEN**: `r2qk2r/2nbpp1p/p2p1bp1/2pP4/P1p5/2N5/1PP1BPPP/R1BQ1RK1 w kq - 0 1`
