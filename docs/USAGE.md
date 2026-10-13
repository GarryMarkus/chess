# Usage Guide

To commission a new chess module or recreate an existing chapter, copy and paste the following form into your prompt. The agent will read `ALGORITHM.md` and `TEMPLATE.md` to perfectly generate the documents and interactive PGN databases.

```text
Follow ALGORITHM.md and TEMPLATE.md.
Output type: [booklet | puzzle_set | pgn_database | full_chapter]
Chapter/topic: [e.g., Chapter 3: Basic Opening Principles]
Content source: [e.g., resources/pgn/Artur Yusupov Books PGN/...pgn or sources/chapter3.pdf]
Puzzle source: [e.g., resources/pgn/...pgn or sources/lichess_db_puzzle.csv]
Start position rule: [Move 1 if opening discussed in text | Diagram FEN if mid-game/endgame]
Interactive move standard: [MANDATORY: All lines, refutations, and resignation reasons must be playable PGN branches]
Board/Piece styling: [Default yellow in config.json or specify]
Extra requirements: [e.g., include coach notes, verify against resources/pgn]
```

## Checklist Before Generating / Recreating Chapters:
1. **Source Verification (`resources/pgn`)**: Cross-check diagrams and moves in `resources/pgn/` against the book text to ensure no sub-variations were flattened into comments.
2. **Move-Level Fidelity**: Verify that every move mentioned by the author is an interactive PGN move (`add_variation()`), not static text inside `{ ... }`.
3. **Resignation Handlers**: When a game ends in resignation, verify that the mainline ends on that move, with explanatory lines branched as sibling variations.
4. **Opening Discussion Start**: If the author discusses moves 1 to 5, ensure the PGN starts from move 1 (initial board), not an artificial mid-game FEN.
5. **Layout & Compilation (For Booklets)**: Run `tools/check_layout.py` to ensure zero underfull/overfull box warnings and clean page breaks.
