# Usage Guide

To commission a new chess module or recreate an existing chapter, copy and paste the following form into your prompt. The agent will read `ALGORITHM.md` and `TEMPLATE.md` to perfectly generate the documents and interactive PGN databases.

```text
Follow ALGORITHM.md and TEMPLATE.md.
Course / Book: [e.g., yusupov_fundamentals_1 | lakdawala_london_system | lakdawala_1_d6 | <custom>]
Output type: [booklet | puzzle_set | pgn_database | full_chapter]
Chapter/topic: [e.g., Chapter 1: 1...d5 with an Early ...e6, or Chapter 3: Basic Opening Principles]
Content source: [e.g., resources/books/Play the London System (Cyrus Lakdawala).pdf]
Puzzle source: [e.g., in-book exercises, or resources/database/lichess_db_puzzle.csv]
Start position rule: [Move 1 for opening repertoires / games | Diagram FEN if mid-game/endgame]
Interactive move standard: [MANDATORY: All lines, refutations, and resignation reasons must be playable PGN branches]
Board/Piece styling: [Default yellow in config.json or specify]
Extra requirements: [e.g., include Move-by-Move Q&A, coach notes, verify against source]
```

## Checklist Before Generating / Recreating Chapters:
1. **Course & Folder Target**: Confirm target course slug (`yusupov_fundamentals_1`, `lakdawala_london_system`, `lakdawala_1_d6`) defined in `courses.json`. Chapters reside under `chapters/<course_id>/` and PGNs under `PGN Database/<course_id>/`.
2. **Opening Games Start Point**: For opening repertoire books (London System, 1...d6), **every game starts at Move 1**. Never use mid-game FENs for complete games or opening discussions.
3. **Move-Level Fidelity (Zero Moves in Comments)**: Verify that every move mentioned by the author in sidelines, blunders, or tactical examples is an interactive PGN move (`add_variation()`), not static text inside `{ ... }`.
4. **Move-by-Move Format**: For Cyrus Lakdawala books, format `Question:` and `Answer:` dialogues as dedicated comments and Coach's Notes, with student candidate moves branched interactively.
5. **Resignation Handlers**: When a game ends in resignation, verify that the mainline ends on that move, with explanatory lines branched as sibling variations.
6. **Layout & Compilation (For Booklets)**: Run `tools/build.py` to ensure clean XeLaTeX compilation and zero underfull/overfull box warnings via `tools/check_layout.py`.
7. **Authorship & Persona Elimination**: Ensure "Garry Markus" is prominently displayed on the cover page; zero external book titles, zero external author names in headers or PGN tags, all `[Annotator]` tags set strictly to `"Chess Analysis"`, and zero first-person writer pronouns (`"I"`, `"we"`, `"our"`, `"my"`) in commentary or Q&A. Player names appear solely in factual historical tournament game headers.
