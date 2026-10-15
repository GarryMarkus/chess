# Document & Database Template System

This document provides the standard templates and structural specifications for constructing both LaTeX chess documents and tournament-grade PGN databases.

---

## 1. LaTeX Document Structure

All LaTeX documents follow this base structure:
1. **Preamble**: Uses `a4paper`, `12pt`, `fontspec`, and `geometry` (margin=2.0cm). Strips footers using `\pagestyle{plain}`. Includes `\usepackage{chess_macros}`.
2. **Cover Page**: Minimalist, containing `{{TOPIC}}` and "Garry Markus" as the author (zero external book branding or external author credits).
3. **Table of Contents**: Linked.
4. **Content Sections (Booklet Only)**: Alternating text and floating diagram blocks.
5. **Exercises Section**: Grid layout of puzzles utilizing the `\exblock` macro.
6. **Solutions Section**: Appended SAN solutions with scores.

### Page Setup, Theory Budget & Anti-Vertical-Gap Standards
The document uses `\flushbottom` for consistent two-sided typography. To prevent LaTeX from artificially expanding vertical spacing (`\parskip`, `\itemsep`) into huge gaps:
1. **List Environments**: Must use tight spacing (`[noitemsep,topsep=2pt]`), globally configured in `chess_macros.sty` via `\setlist`.
2. **Page 1 Layout Budget**: Accommodates Title + Intro (max 2 paragraphs) + Enumerate + exactly **TWO** diagrams (Diagram 1 and Diagram 2). Diagram 1 annotations must remain concise (~6-10 lines) so Diagram 2 never overflows.
3. **Pages 2 and 3 Layout Budget**: Exactly **THREE** diagrams per page (or 2 diagrams with deep game analysis).
4. **Coach's Note Placement**: Belongs at the end of the theory section (bottom of Page 3 below the final diagram) where natural vertical space exists. Never place a Coach's Note on Page 1 if 2 diagrams are present.
5. **No Blind `\clearpage`**: Never place a `\clearpage` that creates an under-filled theory page (`fill_ratio < 0.58`).

### Coach's Notes / Educational Padding
To solve LaTeX vertical gap pagination issues, theoretical sections are padded with rich, meticulously accurate supplementary chess explanations. These must be formatted distinctly as prominent blockquotes:
```latex
\begin{quote}
\textit{\textbf{Coach's Note:} When the opposing king steps away from the blocking square onto the bishop or rook file to play for stalemate, immediately look for a mating net with your king and queen.}
\end{quote}
```

### Diagram Blocks
The macro `\theoryblock` ensures diagrams and their accompanying text float elegantly without manual spacing overrides (`\vspace`). It uses the `figure` environment to allow LaTeX to manage page breaks.

- **Theory Block (`\theoryblock`)**: 
  Usage: `\theoryblock{image_path}{caption}{text}{symbol}{image_width}`
- **Exercise Block (`\exblock`)**:
  Wrapped in a `0.48\textwidth` minipage to allow two side-by-side. The layout script relies on `config.json` parameters.

---

## 2. Interactive PGN Database Architecture & Templates

Every PGN database module (`Theory`, `Book_Exercises`, `Lichess_Exercises`) must follow these strict structural standards to ensure full compatibility with ChessBase, Lichess Studies, and mobile chess readers.

### A. Theory Game Template (Starting from Move 1)
When the author discusses a game or opening principles from move 1 (e.g. Meek vs Morphy, Opera Game, classical opening illustrations):
- Do **NOT** include `[FEN]` or `[SetUp]` tags.
- The game starts from the initial chess board.
- Opening moves, deviations, and critique are encoded directly as playable moves and variations.

```pgn
[Event "Chapter 03: Basic Opening Principles - Rapid Development"]
[Site "Mobile"]
[Date "1855.??.??"]
[Round "3.01"]
[White "A. Meek"]
[Black "Paul Morphy"]
[Result "0-1"]
[Annotator "Chess Analysis"]
[Chapter "3"]
[Section "Theory"]
[Topic "Rapid development & Fighting for the centre"]

{ CHAPTER 03: BASIC OPENING PRINCIPLES

THEORY CONCEPT: RAPID DEVELOPMENT & FIGHTING FOR THE CENTRE

The opening is a rapid mobilization of forces for control of the central squares.
Neglecting development to move an already developed piece grants the opponent a decisive initiative.

Coach's Note: Every strong opening repertoire rests on three pillars: time (rapid piece development), space (central control), and king safety. [%csl Ge4,Gd4,Ge5,Gd5] }
1. e4 e5 2. Nf3 Nc6 3. d4 exd4 4. Bc4 Bc5 5. Ng5?!
{ White violates opening principles by moving an already developed piece a second time. [%csl Gg5,Gf7][%cal Bc4f7,Ng5f7] }
5... Nh6!
{ Black defends f7 with a developing move! }
( 5... Ne5? $2 { Mistake! Black repeats White's error. }
  6. Nxf7! Nxf7 7. Bxf7+ Kxf7 8. Qh5+ g6 9. Qxc5 { White wins material and seizes a clear advantage (+-). } )
6. Nxf7?! Nxf7 7. Bxf7+ Kxf7 8. Qh5+ g6 9. Qxc5 d6!
{ Morphy exploits the misplaced queen with tempo to seize the initiative. }
10. Qb5 Re8 11. Qb3+? d5! 12. O-O Rxe4
{ Black dominates the center and launches a winning assault. } 0-1
```

### B. Theory Game Template (Starting from Diagram FEN)
When the author analyzes a middlegame combination, endgame study, or isolated tactical concept starting from a specific diagram:
- Include `[SetUp "1"]` and `[FEN "..."]`.
- Start from the exact move number given in the diagram.

```pgn
[Event "Chapter 01: Mating Motifs - Open Lines Infiltration"]
[Site "Bundesliga"]
[Date "1997.??.??"]
[Round "1.02"]
[White "A. Yusupov"]
[Black "P. Schlosser"]
[Result "1-0"]
[FEN "r2r2k1/bp6/1p2pq2/n1QP4/2P5/8/P4PPP/2R1R1K1 w - - 0 1"]
[SetUp "1"]
[Annotator "Chess Analysis"]
[Chapter "1"]
[Section "Theory"]
[Topic "Mate along open lines"]

{ MATE ALONG OPEN LINES IN MODERN PLAY

White's pieces are ideally mobilized to exploit the open e-file and transfer heavy artillery toward the black king. [%csl Ge5,Gg5][%cal Ge1e5,Qc5e5] }
1. Re5! $1
{ Threatening Rg5+ and mate in a few moves. Black resigned on account of the following forced lines: [%csl Ge5,Gg5][%cal Ge1e5,Re5g5] }
( 1... Rd7 2. Rg5+! Kh7 3. Rh5+! Kg8 4. Rh8# { Typical mate along open lines. } )
( 1... Rf8 2. Qg5+! Kh8 3. Rh5# )
( 1... Qe7 2. Rg5+! Kh7 3. Rh5+! Kg8 4. Rh8# )
1-0
```

> **Key Rule on Resignation Lines:** Notice in the template above:
> 1. The mainline terminates at `1. Re5! 1-0` because Black resigned immediately after `1. Re5!`.
> 2. Every single defense showing why Black resigned (`1... Rd7`, `1... Rf8`, `1... Qe7`) is an **independent, clickable variation (RAV)** branching off `1. Re5!`.
> 3. Zero moves are written as raw unclickable text inside comments.

### C. Book Exercise Template
```pgn
[Event "Chapter 01: Mating Motifs - Exercise 01"]
[Site "Training Course"]
[Date "2026.10.11"]
[Round "1.14"]
[White "White to move"]
[Black "Exercise 1-1"]
[Result "1-0"]
[FEN "r1b2rk1/pp1p1ppp/1q1P4/8/2B5/5Q2/PP3PPP/4R1K1 w - - 0 1"]
[SetUp "1"]
[Annotator "Chess Analysis"]
[Chapter "1"]
[Section "Book Exercises"]
[Points "1 point"]
[PassMark "60%"]

{ EXERCISE 1-1: WHITE TO MOVE

Target: Find the quickest path to checkmate.
Pass Mark: 1 point. [%csl Gf7,Ge8][%cal Qf3f7,Re1e8] }
1. Qxf7+! $3
{ 1 point! Spectacular deflection sacrifice destroying the back-rank defense! [%csl Rf7][%cal Qf3f7] }
1... Rxf7 2. Re8#
{ Checkmate along the pin! [%csl Re8,Rf7][%cal Re1e8] }
( 1. Re8? $2 { Natural but insufficient! Black defends with 1...Qd8! or 1...Qc5! } 1... Qd8 2. Qxf7+ Kh8 )
1-0
```

### D. Lichess Tactical Exercise Template
```pgn
[Event "Chapter 01: Mating Motifs - Lichess Exercise 01"]
[Site "https://lichess.org/training/lic_01"]
[Date "2026.10.11"]
[Round "1.51"]
[White "White to move"]
[Black "Puzzle #lic_01"]
[Result "*"]
[FEN "5rk1/pp3ppp/8/8/8/8/PP3PPP/4R1K1 w - - 0 1"]
[SetUp "1"]
[Annotator "Chess Analysis"]
[Chapter "1"]
[Section "Lichess Exercises"]
[PuzzleId "lic_01"]
[PuzzleRating "1450"]
[Difficulty "★★★☆☆"]
[Themes "crushing backRankMate mateIn2"]

{ Lichess Tactical Exercise #1

Puzzle ID: lic_01
Difficulty Rating: 1450 (★★★☆☆)
Themes: crushing backRankMate mateIn2
To Move: White

Objective: Find the forced tactical sequence! [%csl Ge8,Re8][%cal Ge1e8] }
1. Re8! Rxe8 2. Rxe8# *
```

### E. Opening Repertoire Model Game Template (Move-by-Move Format)
For opening repertoire books:
- Starts strictly at **Move 1** (initial board).
- Full pedagogical commentary: `Question:`, `Answer:`, strategic objectives, and coach's notes.
- In-game candidate moves from students or opponents are branched as interactive variations.
- Tactical combination alerts and planning exercises are embedded with interactive solution branches.

```pgn
[Event "Chapter 01: 1...d5 with early ...e6 - Model Game 02"]
[Site "San Francisco"]
[Date "2000.??.??"]
[Round "1.02"]
[White "C. Lakdawala"]
[Black "E. Ilfeld"]
[Result "1-0"]
[Annotator "Chess Analysis"]
[Chapter "1"]
[Section "Model Games"]
[Topic "London System vs 1...d5 early ...e6"]

{ CHAPTER 01: 1...d5 WITH AN EARLY ...e6

MODEL GAME 2: LAKDAWALA - ILFELD, SAN FRANCISCO 2000

Opening Strategy: White erects the solid London pawn pyramid (c3-d4-e3) with an active dark-squared bishop on f4.
When Black plays an early ...Bd6 to challenge f4, White immediately plants a knight on the critical e5 outpost. [%csl Ge5,Gf4][%cal Gf4e5,Gd1e2] }
1. Nf3 d5 2. d4 e6 3. Bf4 Bd6 4. e3!?
{ Retaining tension. White offers to double f-pawns in exchange for the semi-open e-file and king attack. }
( 4... Bxf4! 5. exf4 Qd6! 6. Qd2 Nf6 7. Nc3 O-O { Black has comfortable counterplay against f4. } )
4... Nf6 5. Nbd2 Bxf4 6. exf4 Qd6 7. g3 O-O 8. Bd3 b6!
{ Black plans to neutralize White's good bishop via ...Ba6. }
( 8... c5?! 9. dxc5! Qxc5 10. c3 { White seizes control over the central d4 and e5 outposts. } )
9. Qe2 a5! 10. O-O Ba6 11. Rac1! Bxd3 12. cxd3 c5 13. Rc2 Na6 14. a3 Rac8 15. Rfc1 Qb8?!
{ A passive defense. White increases pressure down the semi-open c-file. }
16. Ne5!
( 16... cxd4?? { Tactical Trap Alert! Falling into a decisive deflection! }
  17. Nc6! Qb7 18. Ne7+! Qxe7 19. Rxc8 { White wins decisive material (+-). } )
16... Qb7 17. Ndf3 Nd7 18. Rc3 1-0
```

### F. Course Authorship, Neutrality & Writer Pronoun Elimination Standards
To maintain modules as an extensible, proprietary training curriculum:
1. **Garry Markus on Cover Pages**: All booklets and course cover pages must prominently display **"Garry Markus"** as the author.
2. **Zero External Author Branding**: Remove external book author names (e.g. Cyrus Lakdawala, Artur Yusupov) and original book titles from booklet titles, preambles, and PGN databases.
3. **Standardized Annotator Tag**: In all PGN headers, `[Annotator "..."]` must strictly be `"Chess Analysis"`.
4. **Repertoire Tree Attribution**: In opening repertoire trees, set `[White "Repertoire for Black"]` / `[Black "Repertoire for Black"]` (or the relevant side).
5. **Historical Tournament Game Exception**: Player names in Model Game headers (e.g. `[White "K. Langeweg"]`, `[Black "Tigran Petrosian"]`, `[White "L. Sussman"]`, `[Black "Cyrus Lakdawala"]`) remain strictly as factual chess records.
6. **Objective Analytical Voice**: Eliminate all personal pronouns (`"I"`, `"my"`, `"we"`, `"our"`) and author persona (`"the author"`, `"Lakdawala attacks..."`) from instructional commentary, explanations, and Q&A blocks. Rephrase objectively from the player/board perspective (`"Black attacks..."`, `"This repertoire establishes..."`).

---

## 3. Configuration Data (`config.json` & `courses.json`)
- `courses.json`: Master registry of all registered reference books/courses with IDs, metadata, paths, and chapter indices.
- `config.json`: Centralized layout parameters (margins, fonts, spacing, exercise widths) for LaTeX compilers.

---

## 4. Multi-Course Folder Architecture
```
project/
├── courses.json                          # Central registry of all books & courses
├── chapters/
│   ├── yusupov_fundamentals_1/           # Artur Yusupov: Build Up Your Chess 1
│   │   ├── Chapter01_Mating_motifs/
│   │   │   ├── Chapter01_Mating_motifs.tex
│   │   │   ├── Chapter01_Mating_motifs.pdf
│   │   │   ├── Chapter01_Mating_motifs.pgn
│   │   │   ├── diagrams.json
│   │   │   └── lichess_exercises.json
│   │   └── ...
│   ├── lakdawala_london_system/          # Cyrus Lakdawala: Play the London System
│   │   ├── Chapter00_Introduction/
│   │   ├── Chapter01_1_d5_with_early_e6/
│   │   └── ...
│   └── lakdawala_1_d6/                   # Cyrus Lakdawala: 1 d6 Move by Move
│       ├── Chapter01_The_Default_Variation/
│       └── ...
├── docs/
│   ├── ALGORITHM.md                      # Generation pipeline & quality gates
│   ├── TEMPLATE.md                       # Structural templates & PGN standards
│   └── USAGE.md                          # Interactive prompt templates & checklists
├── PGN Database/
│   ├── yusupov_fundamentals_1/           # Yusupov Master & Modular PGNs
│   │   ├── Complete_Course_All_Chapters.pgn
│   │   ├── Chapter01_Mating_motifs.pgn
│   │   └── modules/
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

