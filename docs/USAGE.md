# Usage Guide

To commission a new chess module or recreate an existing chapter, copy and paste the following form into your prompt. The agent will read `ALGORITHM.md` and `TEMPLATE.md` to perfectly generate the documents and interactive PGN databases.

```text
Follow ALGORITHM.md and TEMPLATE.md.
Course / Book: [e.g., yusupov_fundamentals_1 | yusupov_boost_1 | lakdawala_london_system | lakdawala_1_d6 | giannatos_workbook | chernev_logical_chess | <custom>]
Output type: [booklet | section_intro | puzzle_set | pgn_database | full_chapter]
Chapter/topic: [e.g., Part 01 - 00 Intro: The Kingside Attack, or Part 01 - Game 01 - von Scheve vs. Teichmann, or Chapter 03: Basic Opening Principles]
Content source: [e.g., resources/books/Play the London System (Cyrus Lakdawala).pdf]
Puzzle source: [e.g., in-book exercises, or resources/database/lichess_db_puzzle.csv]
Start position rule: [Move 1 for all games with full score in book/index | Diagram FEN for diagram-only positions and exercises]
PGN standards: [MANDATORY: 7 PGN standards (zero moves in comments, theory+practice included, arrows/highlights, neutral voice, author player tags -> White/Black)]
Board/Piece styling: [Default yellow in config.json or specify]
Extra requirements: [e.g., include Move-by-Move Q&A, coach notes, verify against source]
```

## Checklist Before Generating / Recreating Chapters:
1. **Course & Folder Target**: Confirm target course slug (`yusupov_fundamentals_1`, `yusupov_boost_1`, `lakdawala_london_system`, `lakdawala_1_d6`, `giannatos_workbook`, `chernev_logical_chess`) defined in `courses.json`. Strictly maintain folder boundaries:
   - `chapters/<course_id>/<chapter_dir>/`: Exclusively for LaTeX sources (`.tex`), compiled PDFs (`.pdf`), diagram descriptors (`diagrams.json`), and rendered boards (`build/diagrams/`). Under NO circumstances are `.pgn` files stored in `chapters/`. Multi-section game books (`chernev_logical_chess`) MUST use sortable hierarchical folder names `PartXX_00_Intro_<Section_Topic>` for section essays and `PartXX_GameYY_<Matchup>` for individual games.
   - `My Courses PGN Database/<course_id>/`: Exclusively for tournament-grade PGN databases. Under NO circumstances are `.pdf` or non-PGN files stored in the PGN database. For game collection courses (`chernev_logical_chess`), the root directory contains exclusively the unified master database `Logical_Chess_Move_by_Move.pgn` (housing all completed games sequentially), while individual single-game files reside cleanly in `modules/<Module>.pgn`. Loose 1-game PGNs and transient `.ini` files are strictly banned from the root folder.
2. **Step A Source Inventory**: Build `coverage_checklist.md` listing every game, exercise, and theory box before writing any code.
3. **Move 1 Starting Point (Rule B)**: Every demonstrated game starts from Move 1 if the opening moves exist anywhere in the source literature, footnotes, or back-of-the-book game index. FEN is used strictly for diagram-only positions and exercises, with `{ Position given as a starting diagram. }` in the root comment.
4. **Move-Level Fidelity (Rule A)**: Verify that every move, candidate line, or refutation discussed in commentary is an interactive PGN move (`add_variation()`), not static text inside `{ ... }`. Plain prose references to squares or pieces are permitted, but naked move tokens are strictly forbidden. Never use regex to strip move numbers to evade linters.
5. **Self-Contained Pedagogy (Rule C)**: The PGN contains all necessary theory and practice: intro before move 1, pedagogical explanations on key moves, takeaway at the end, and exercises with the task statement placed in the root comment before solution moves.
6. **Visual Annotations (Rule D)**: Standardized arrows (`[%cal ...]`) and highlights (`[%csl ...]`) follow the Green (played/plan), Red (threat/weakness), Yellow (supporting/alternative), Blue (extra) color convention (1–4 per position).
7. **Authorship & Persona Elimination (Rule E)**: Ensure `"Garry Markus"` is prominently displayed on the cover page beneath the module title (and game/section details where applicable), with no source book titles, source author names, or `"Curriculum Edition by ..."` subtitles in headers, tags, or comments; if the author was a player in an illustrative game, replace their name with `"White"` or `"Black"`; objective third-person analytical voice throughout.
8. **Technical PGN Quality & Single-Tree Intra-Module Consolidation (Rule F & G)**: All moves legal SAN, properly nested variations, no `}` inside comments, clean UTF-8. One PGN per module, edited in place with matching module name. Strictly enforce cross-module isolation (`Theory` vs `Book_Exercises`, `Repertoire_Tree` vs `Model_Games`, `Chapter01` vs `Chapter02`), while automatically consolidating any duplicate starting positions, split continuations, duplicate sibling branches, and transposed opening move orders within the SAME module into one unified `chess.pgn.Game` AST tree (verified via `python tools/audit_pgn_duplicates.py`).
9. **Layout & Compilation (For Booklets)**: Run `python tools/build_chapter.py --course <course_id> [--part <part_num>] --chapter <chapter_spec> --all` to execute PGN AST validation, dual-pass XeLaTeX compilation, and layout verification via `tools/check_layout.py` (`fill_ratio >= 0.58` on theory pages). Exactly zero half-empty pages. Follow the mathematically budgeted page structure: 2 diagrams per theory page (scaled with `\theorydiagramscale`), 3 diagrams per theory page when needed (scaled with `\theorythreedscale`), 6 exercises per page across 2 full pages (scaled with `\diagramscale`), and a balanced 2-page solutions + scoring rubric section flush on the final two pages. For game collection courses (`chernev_logical_chess`), enforce the strict 6-page budget (Cover, Roman ii ToC & Overview, 3 two-column game sections with 2 diagrams each, and Analytical Synopsis with scorecard, full score, 4 conceptual review questions, and master takeaways box), with multi-move sequences wrapped individually (`\mbox{1.~e4} \mbox{e5}`) to prevent overfull horizontal boxes.
10. **Automated Validation**: Run `python docs/validate_pgn.py <path_to_pgn>` to verify zero linter errors before completion.
11. **Source Fidelity & Zero Padding**: Maintain 100% exact fidelity to the source book structure, instructions, point values, and test rubrics. Purge all external padding, third-party Lichess puzzles, and AI-generated filler.
12. **Granular Table of Contents & Clean Headings**: Do NOT include a redundant inline `Contents:` line beneath chapter headings. The Table of Contents page serves as the comprehensive architectural overview, detailing sections, subsections, and every illustrative game/diagram (Diagram X-X: Player matchup, year) with exact page numbers.
13. **Solutions & Scoring Standards**: Format exercise solutions across a balanced 2-page budget with generous column separation (`\setlength{\columnsep}{1.2cm}`). Page 1 holds Exercises 1-1 to 1-9 (5 left, 4 right) with `\solutioncard` padding (`\vspace{0.95cm}`) to fully budget the page (~84% vertical fill) and eliminate half-empty bottom gaps. Page 2 holds Exercises 1-10 to 1-12, followed by a `\vspace{1.1cm}` transition to the `booktabs` + `tabularx` Scoring rubric (`\arraystretch=1.55`) and centered advice note. Uses hanging indented sub-variations (`\hangindent=1.2em`), bullet-separated metadata (`City Year \textbullet\ Motif`), and flush-right unbreakable point badges (`\ptbadge{...}`).

14. **Heading Deduplication, Divider Prohibition & Sideline Indentation**:
    - **No Horizontal Dividers**: Never use horizontal divider rules (`\rule`, `\hrule`) between content blocks or exercises; manage visual flow strictly via vertical elastic whitespace.
    - **Indented Sidelines**: Set off all side lines, alternate branches, and sub-variations with hanging indentation using `\sideline{...}` (`\leftskip=1.2em\hangindent=1.0em\hangafter=1\small [\,...\,]`) so they never blend into the mainline prose.
    - **Heading Deduplication**: Never repeat identical topic/theme headings on consecutive diagrams that appear together under the same section.


15. **Zero Extraneous Moves & Absolute Source Fidelity**: Generation scripts and builders must never inject speculative engine sidelines, phantom candidate tries, or synthetic variations not in the source literature. Sibling variations (`node.add_variation()`) exist ONLY when the author explicitly provides candidate lines or refutations in the text/solutions. All diagram entries in `diagrams.json` must include author source citations and pass automated `verify_source_fidelity` assertion checks.
---

### Change Log
- 2026-11-21: Codified Two-Tier PGN Database Architecture for Game Collections (`Logical_Chess_Move_by_Move.pgn` in root, modular PGNs in `modules/`, zero loose root files) and 6-page booklet layout standards with single-move `\mbox` wrapping
- 2026-11-13: Codified Single-Tree Intra-Module Consolidation and `tools/audit_pgn_duplicates.py` verification gate
- 2026-11-10: Simplified `chernev_logical_chess` naming to `PartXX_00_Intro_<Topic>` / `PartXX_GameYY_<Matchup>`
- 2026-11-10: Updated multi-section sortable naming, `--part` CLI flag, and Garry Markus cover rule
- 2026-11-07: Standardized cover page GarryMarkus format, banned horizontal dividers, enforced indented sidelines (\sideline), and eliminated repeated consecutive headings


- 2026-11-07: Synchronized global templates, builder archetypes, and configuration parameters with approved Chapter 01 benchmark
- 2026-11-07: Enforced strict architectural separation: chapters/ contains zero PGNs; My Courses PGN Database/ contains exclusively PGNs
- 2026-11-07: Standardized Solutions page with `\exsol` macro and publication-grade `booktabs` scoring table
- 2026-11-07: Eliminated redundant inline Contents overview; enriched Table of Contents with game matchups and page numbers
- 2026-11-07: Added zero-waste layout standards, diagram scaling macros, and exact source fidelity rules
- 2026-10-20: PGN standards added
