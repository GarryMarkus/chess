# Document & Database Template System

This document provides the standard templates and structural specifications for constructing both LaTeX chess documents and tournament-grade PGN databases.

---

## 1. LaTeX Document Structure

All LaTeX documents follow this base structure:
1. **Preamble**: Uses `a4paper`, `12pt`, `fontspec`, and `geometry` (margin=2.0cm). Strips footers using `\pagestyle{plain}`. Includes `\usepackage{chess_macros}`.
2. **Cover Page**: Minimalist, containing `{{TOPIC}}` (for `game_collection` courses via `templates/game_booklet.tex`: `Part XX --- Game YY`, player matchup, section theme + opening/event metadata; for conceptual section overviews via `templates/section_intro_booklet.tex`: `Part XX --- Intro`, section topic title, scope subtitle) and `"Garry Markus"` as the author — with zero external book branding, zero source author credits, and zero `"Curriculum Edition by ..."` labels.
3. **Table of Contents**: Linked.
4. **Content Sections (Booklet Only)**: Alternating text and floating diagram blocks.
5. **Exercises Section**: Grid layout of puzzles utilizing the `\exblock` macro.
6. **Solutions Section**: Appended SAN solutions with scores.

### Page Setup, Zero-Waste Geometry & Diagram Scaling Standards
The document uses `\flushbottom` for consistent two-sided typography. To achieve zero half-empty pages, zero orphan pages, and exact book fidelity:
1. **Diagram Scaling Macros**:
   - `\theorydiagramscale`: Set to `0.86\linewidth` for 2-diagram theory pages.
   - `\theorythreedscale`: Set to `0.70\linewidth` for 3-diagram theory pages.
   - `\diagramscale`: Set to `0.82\linewidth` for exercises (grid of 6 per page).
2. **Page Budgeting & Flow**:
   - **Theory Pages**: Size diagrams and verbatim instruction blocks flush to the page footer. No artificial AI padding or synthetic filler notes; layout is balanced mathematically using the scaling macros.
   - **Exercises**: Exactly 6 exercises per page across 2 full pages (12 total for Yusupov chapters), arranged cleanly in 3 rows of 2 diagrams (`0.48\textwidth` minipages) with `\vspace{0.35cm}` separation and `\clearpage` between pages.
   - **Solutions & Scoring**: Spacious 2-page budget eliminating visual clutter, half-empty pages, and text density. Uses generous horizontal column separation (`\setlength{\columnsep}{1.2cm}`). Page 1 holds Exercises 1-1 to 1-9 across 2 columns (5 on left, 4 on right) with `\solutioncard` padding (`\vspace{0.95cm}`) to fully budget the page (~84% vertical fill) and eliminate awkward half-empty voids. Page 2 holds Exercises 1-10 to 1-12 across 2 columns, followed by a generous `\vspace{1.1cm}` transition to the full-width Scoring rubric (`\renewcommand{\arraystretch}{1.55}`, `\midrule[0.3pt]` dividers, zero vertical lines) and centered advice note. Each solution card formats bold mainline moves on distinct lines, hanging-indent sub-variations (`\hangindent=1.2em`), and flush-right unbreakable point badges (`\ptbadge{...}`).
3. **No Underfull Pages**: Every content page must satisfy `fill_ratio >= 0.58` and compile with zero `\hbox`/`\vbox` warnings via `tools/check_layout.py`.

### Chapter Heading & Table of Contents Architecture
- **No Redundant Inline Overview**: Do NOT place an inline `Contents:` overview line below the chapter title. Summarizing topics immediately below the title duplicates information and wastes vertical budget. The chapter title leads directly into the instructional introduction text.
- **Rich, Detailed Table of Contents (Page 2)**: The Table of Contents is the single, authoritative overview for the booklet (`\setcounter{tocdepth}{3}`). It must provide comprehensive granular navigational headings:
  * **Sections**: Chapter topic (`\addcontentsline{toc}{section}{...}`), Exercises, and Solutions.
  * **Subsections**: Thematic instructional subtopics (e.g. `\addcontentsline{toc}{subsection}{Anastasia's mate}`), Exercise groups (`Exercises 1-1 to 1-6 (Test 1)`), and Solutions rubric.
  * **Subsubsections**: Every illustrative game/diagram with exact player matchup, tournament/city, year, and page number (`\addcontentsline{toc}{subsubsection}{Diagram 1-1: Em.~Lasker -- Meyer (Prague 1900)}`).
  * **Dotted Leaders & Spacing**: Formatted uniformly using `tocloft` with complete dotted leaders (`\cftdotfill{\cftdotsep}`) across all levels.

---

## 2. Interactive PGN Database Architecture & Templates

### Summary of PGN Curriculum Standards
Every PGN database module (`Theory`, `Book_Exercises`, `Lichess_Exercises`, `Model_Games`, `Repertoire_Tree`) must strictly comply with the **7 PGN Standards**:
1. **Rule A (Zero Moves in Comments)**: Every move, candidate line, and refutation MUST be a real playable PGN variation (`add_variation()`). Comments contain explanations only; plain prose references to squares or pieces are permitted, but naked move tokens are forbidden.
2. **Rule B (Move 1 Starting Fidelity)**: Every demonstrated game starts from Move 1 if full scores exist anywhere in the source. FEN is used only for diagram-only positions and exercises, with `{ Position given as a starting diagram. }` in the root comment.
3. **Rule C (Theory + Practice Self-Contained)**: Root comment explains concept before move 1; key moves explain tactical/positional reasons; takeaway concludes each example. Exercises feature the task prompt before any solution moves.
4. **Rule D (Visual Annotations)**: Native arrows (`[%cal ...]`) and highlights (`[%csl ...]`) using the color standard: Green = planned idea, Red = threat/weakness, Yellow = supporting piece/alternative, Blue = optional extra.
5. **Rule E (Clean Text & Neutral Voice)**: Zero mentions of book titles, authors, chapters, pages, or diagram numbers. Zero first-person author pronouns. If the author was a player, replace their name with `"White"` or `"Black"` in headers.
6. **Rule F (Technical Quality)**: 100% legal moves in SAN, valid python-chess parse, clean UTF-8, standardized headers with `[Event "<Module Topic - Example/Exercise number>"]` and `[Annotator "Chess Analysis"]`.
7. **Rule G (One PGN per Module)**: Edited in place with matching module name; never duplicated, split, or renamed.

---

### A. PGN Game Template (Starting from Move 1)
Used whenever opening moves or full scores are available in the source literature:
- Starts from the initial board position (`chess.STARTING_FEN`).
- Zero `[FEN]` or `[SetUp]` tags.
- Features neutral instructional commentary, visual arrows, candidate branches, and an end-of-game takeaway.

```pgn
[Event "Basic Opening Principles - Example 01"]
[Site "Training Course"]
[Date "2026.10.20"]
[Round "1.01"]
[White "White Player"]
[Black "Black Player"]
[Result "1-0"]
[Annotator "Chess Analysis"]

{ Rapid development and central control form the foundation of sound opening play.
Neglecting piece mobilization to make redundant pawn moves grants the opponent an immediate initiative. [%csl Ge4,Gd4,Ge5,Gd5] }
1. e4 e5 2. Nf3 Nc6 3. Bc4 Bc5 4. c3 Nf6 5. d4 exd4 6. cxd4 Bb4+ 7. Bd2 Bxd2+ 8. Nbxd2 d5 9. exd5 Nxd5 10. Qb3!
{ White coordinates the queen and bishop to attack the centralized knight and apply pressure against the vulnerable f7 square. [%csl Rf7,Rd5][%cal Qb3f7,Qb3d5] }
10... Nce7
( 10... Be6? $2 { Natural development, but tactically flawed. }
  11. Qxb7! Ndb4 12. Bb5! Bd7 13. Bxc6 Nxc6 14. O-O { White wins a clean central pawn and seizes control. } )
11. O-O O-O 12. Rfe1 c6 13. a4!
{ Takeaway: Rapid piece mobilization combined with harmonious central pressure prevents the opponent from organizing their defense. } 1-0
```

---

### B. PGN Game Template (Diagram-Only Position)
Used only when the source literature truly provides an isolated diagram without opening moves:
- Requires `[SetUp "1"]` and `[FEN "..."]`.
- Root comment must explicitly declare `{ Position given as a starting diagram. }`.
- Explanatory variations (e.g. why the opponent resigned) branch off the winning move as clickable variations.

```pgn
[Event "Mating Motifs - Example 02"]
[Site "Training Course"]
[Date "2026.10.20"]
[Round "1.02"]
[White "White"]
[Black "Defending Master"]
[Result "1-0"]
[FEN "r2r2k1/bp6/1p2pq2/n1QP4/2P5/8/P4PPP/2R1R1K1 w - - 0 1"]
[SetUp "1"]
[Annotator "Chess Analysis"]

{ Position given as a starting diagram.

Major piece coordination along open central files can overwhelm a castled king when flight squares are covered by attacking pieces. [%csl Ge5,Gg5][%cal Ge1e5,Qc5e5] }
1. Re5! $1
{ White swings the rook into an active attacking post, creating decisive mating threats along the open files. [%csl Ge5,Gg5][%cal Ge1e5,Re5g5] }
( 1... Rd7 2. Rg5+! Kh7 3. Rh5+! Kg8 4. Rh8# { Typical checkmate delivered along the open files. } )
( 1... Rf8 2. Qg5+! Kh8 3. Rh5# )
( 1... Qe7 2. Rg5+! Kh7 3. Rh5+! Kg8 4. Rh8# )
{ Takeaway: Transferring heavy artillery along open lines creates unstoppable geometric mating nets against a restricted king. } 1-0
```

---

### C. PGN Exercise Template (Tactical Drills & Puzzles)
Used for all test positions and tactical exercises:
- Requires `[SetUp "1"]` and `[FEN "..."]`.
- The task statement must appear in the starting root comment before any moves are made.
- The mainline contains the correct solution; wrong tries appear as interactive variations; coaching explanations appear on the solution moves.

```pgn
[Event "Mating Motifs - Exercise 01"]
[Site "Training Course"]
[Date "2026.10.20"]
[Round "1.13"]
[White "White to move"]
[Black "Exercise 01"]
[Result "1-0"]
[FEN "r1b2rk1/pp1p1ppp/1q1P4/8/2B5/5Q2/PP3PPP/4R1K1 w - - 0 1"]
[SetUp "1"]
[Annotator "Chess Analysis"]

{ White to move and win.

Find the quickest and most forcing tactical sequence to break through the opponent's back-rank defenses. [%csl Gf7,Ge8][%cal Qf3f7,Re1e8] }
1. Qxf7+! $3
{ Spectacular queen sacrifice deflecting the defending rook from guarding the back rank! [%csl Rf7][%cal Qf3f7] }
1... Rxf7 2. Re8#
{ Checkmate delivered along the absolute pin! [%csl Re8,Rf7][%cal Re1e8] }
( 1. Re8? $2 { Natural attacking try, but insufficient! Black defends successfully with 1...Qd8! } 1... Qd8 2. Qxf7+ Kh8 )
1-0
```

---

### D. Course Authorship, Neutrality & Writer Pronoun Elimination Standards
To maintain modules as an extensible, proprietary training curriculum:
1. **Garry Markus on Cover Pages**: All booklets and course cover pages must prominently display **"Garry Markus"** as the author.
2. **Zero External Author Branding**: Remove external book author names (e.g. Cyrus Lakdawala, Artur Yusupov) and original book titles from booklet titles, preambles, and PGN databases.
3. **Standardized Annotator Tag**: In all PGN headers, `[Annotator "..."]` must strictly be `"Chess Analysis"`.
4. **Repertoire Tree Attribution**: In opening repertoire trees, set `[White "Repertoire for Black"]` / `[Black "Repertoire for Black"]` (or the relevant side).
5. **Historical Tournament Player Names**: Retained strictly as factual historical records when neither player is the course author.
6. **Author as Player**: If the course author was a player in an illustrative game, their name is replaced in the PGN headers with `"White"` or `"Black"`.
7. **Objective Analytical Voice**: Eliminate all personal pronouns (`"I"`, `"my"`, `"we"`, `"our"`) and author persona from instructional commentary, explanations, and Q&A blocks. Rephrase objectively from the player/board perspective (`"Black attacks..."`, `"This repertoire establishes..."`).


---

## 3. Configuration Data (`config.json` & `courses.json`)
- `courses.json`: Master registry of all registered reference books/courses with IDs, metadata, paths, and chapter indices.
- `config.json`: Centralized layout parameters (margins, fonts, spacing, exercise widths) for LaTeX compilers.

---

## 4. Multi-Course Folder Architecture & Strict Separation of Concerns

The repository enforces a strict architectural boundary between typesetting source workspaces and digital tournament-grade PGN databases:
- **`chapters/`**: Exclusively for LaTeX sources (`.tex`), compiled publication PDFs (`.pdf`), diagram geometry descriptors (`diagrams.json`), and generated high-resolution chessboard assets (`build/diagrams/`). **Zero `.pgn` files are stored in `chapters/`.**
- **`My Courses PGN Database/`**: Exclusively for tournament-grade interactive PGN databases (`ChapterXX_<Name>.pgn` or hierarchical `PartXX_00_Intro_<Topic>.pgn` / `PartXX_GameYY_<Matchup>.pgn`) and modular sub-collections (`modules/<ModulePrefix>_<Module>.pgn`). **Zero `.pdf` or non-PGN files are stored in `My Courses PGN Database/`.**
- **Hierarchical Sortable Naming (Multi-Section Books, e.g., `chernev_logical_chess`)**: Use zero-padded `PartXX_00_Intro_<Section_Topic>` for section introductory essays (so they sort strictly before `Game01` without repeating `"Chapter"`) and `PartXX_GameYY_<Matchup>` for individual games. Titles in `courses.json` follow `Part XX - 00 Intro: <Topic>` and `Part XX - Game YY - <Matchup> (<City Year>)` so lexicographical sorting by either title or filename preserves exact book reading order while explicitly stating each module's content.

```
project/
├── courses.json                          # Central registry of all books & courses
├── chapters/                             # Typesetting workspaces (TeX, PDF, diagrams)
│   ├── yusupov_fundamentals_1/           # Artur Yusupov: Build Up Your Chess 1
│   │   ├── Chapter01_Mating_motifs/
│   │   │   ├── Chapter01_Mating_motifs.tex
│   │   │   ├── Chapter01_Mating_motifs.pdf
│   │   │   ├── Chapter01_Mating_motifs_grayscale.pdf
│   │   │   ├── diagrams.json
│   │   │   └── build/
│   │   │       ├── diagrams/
│   │   │       └── diagrams_grayscale/
│   │   └── ...
│   ├── lakdawala_london_system/          # London System Opening Repertoire
│   ├── lakdawala_1_d6/                   # 1...d6 Opening Repertoire
│   └── chernev_logical_chess/            # Logical Chess (Hierarchical Sortable Structure)
│       ├── Part01_00_Intro_The_Kingside_Attack/
│       ├── Part01_Game01_von_Scheve_vs_Teichmann/
│       ├── Part01_Game04_Blackburne_vs_Blanchard/
│       └── Part02_00_Intro_The_Queens_Pawn_Opening/ (etc.)
├── docs/
│   ├── ALGORITHM.md                      # Generation pipeline & quality gates
│   ├── TEMPLATE.md                       # Structural templates & PGN standards
│   └── USAGE.md                          # Interactive prompt templates & checklists
├── My Courses PGN Database/              # Master interactive PGN databases (PGNs ONLY)
│   ├── yusupov_fundamentals_1/           # Yusupov Master & Modular PGNs
│   │   ├── Complete_Course_All_Chapters.pgn # Master consolidated database
│   │   ├── Chapter01_Mating_motifs.pgn   # Master chapter PGN (Theory + Exercises)
│   │   ├── modules/
│   │   │   ├── Chapter01_Theory.pgn
│   │   │   └── Chapter01_Book_Exercises.pgn
│   │   └── README.md                     # Course PGN database overview
│   ├── chernev_logical_chess/            # Master Game Collection Two-Tier Database
│   │   ├── Logical_Chess_Move_by_Move.pgn# Unified Master Database (All 12 Games Sequentially)
│   │   └── modules/                      # Modular Single-Game PGNs
│   │       ├── Part01_Game01_von_Scheve_vs_Teichmann.pgn
│   │       └── ...
│   ├── lakdawala_london_system/          # London System Master & Modular PGNs
│   └── lakdawala_1_d6/                   # 1 d6 Master & Modular PGNs
├── resources/
│   ├── books/                            # Source reference book PDFs
│   ├── database/                         # lichess_db_puzzle.csv (tactics database)
│   ├── assets/                           # Boards and piece PNGs
│   └── pgn/                              # Source & reference raw PGNs by course
│       ├── Artur Yusupov Books PGN/
│       ├── lakdawala_london_system/
│       └── lakdawala_1_d6/
├── templates/
│   ├── booklet.tex
│   ├── game_booklet.tex
│   ├── section_intro_booklet.tex
│   ├── puzzle_set.tex
│   ├── chess_macros.sty
│   └── config.json
└── tools/
    ├── build.py
    ├── check_layout.py
    ├── pgn_utils.py
    ├── render_boards.py
    └── generate_pgn_database.py
```

---

### Change Log
- 2026-11-21: Documented Two-Tier PGN Database Architecture for Game Collections (`Logical_Chess_Move_by_Move.pgn` in root, modular PGNs in `modules/`)
- 2026-11-10: Simplified hierarchical sortable naming for `chernev_logical_chess` to `PartXX_00_Intro_<Topic>` and `PartXX_GameYY_<Matchup>` (removing redundant `Chapter` tokens)
- 2026-11-10: Added `templates/section_intro_booklet.tex` and codified hierarchical sortable naming for multi-part books (`chernev_logical_chess`)
- 2026-11-07: Enforced strict architectural separation: chapters/ contains zero PGNs; My Courses PGN Database/ contains exclusively PGNs
- 2026-11-07: Standardized Solutions page with `\exsol` macro and publication-grade `booktabs` scoring table
- 2026-11-07: Added zero-waste layout standards, diagram scaling macros, and exact source fidelity rules
- 2026-10-20: PGN standards added
