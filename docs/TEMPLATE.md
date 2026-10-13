# Document & Database Template System

This document provides the standard templates and structural specifications for constructing both LaTeX chess documents and tournament-grade PGN databases.

---

## 1. LaTeX Document Structure

All LaTeX documents follow this base structure:
1. **Preamble**: Uses `a4paper`, `12pt`, `fontspec`, and `geometry` (margin=2.0cm). Strips footers using `\pagestyle{plain}`. Includes `\usepackage{chess_macros}`.
2. **Cover Page**: Minimalist, containing `{{TOPIC}}` and author credit.
3. **Table of Contents**: Linked.
4. **Content Sections (Booklet Only)**: Alternating text and floating diagram blocks.
5. **Exercises Section**: Grid layout of puzzles utilizing the `\exblock` macro.
6. **Solutions Section**: Appended SAN solutions with scores.

### Page Setup and Fill
The document uses `\flushbottom` with stretchable glues (`plus` and `minus` in `\parskip` and headings) to naturally fill pages without ugly gaps. Half-empty pages are automatically avoided. `\titlespacing` is used via `titlesec` to ensure headings never sit alone at the bottom of a page.

### Coach's Notes / Educational Padding
To solve LaTeX vertical gap pagination issues, theoretical sections are aggressively padded with rich, meticulously accurate supplementary chess explanations. These must be formatted distinctly as prominent blockquotes:
```latex
\begin{quote}
\textit{\textbf{Coach's Note:} The power of major pieces on open lines...}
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
[Annotator "Artur Yusupov / Garry Markus"]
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
[Annotator "Artur Yusupov / Garry Markus"]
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
[Annotator "Artur Yusupov / Garry Markus"]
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
[Annotator "Artur Yusupov / Garry Markus"]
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

---

## 3. Configuration Data (`config.json`)
Never hardcode paths or measurements in scripts. The builder script relies on `config.json` containing a `layout` section:
- `font_size` (e.g. `12pt`)
- `margin` (e.g. `2.0cm`)
- `theory_width` (e.g. `0.88\linewidth`)
- `exercise_width` (e.g. `0.80\linewidth`)
- `exercises_per_page` (e.g. `6`)
- `lichess_exercises_per_page` (e.g. `8`)
- Spacing configurations for headers and paragraphs

---

## 4. Folder Layout
```
project/
├── chapters/
│   ├── Chapter01_Mating_motifs/
│   │   ├── Chapter01_Mating_motifs.tex
│   │   ├── Chapter01_Mating_motifs.pdf
│   │   ├── Chapter01_Mating_motifs.pgn
│   │   └── diagrams.json
├── docs/
│   ├── ALGORITHM.md
│   ├── TEMPLATE.md
│   └── USAGE.md
├── PGN Database/
│   ├── Complete_Course_All_Chapters.pgn
│   ├── Chapter01_Mating_motifs.pgn
│   └── modules/
│       ├── Chapter01_Theory.pgn
│       ├── Chapter01_Book_Exercises.pgn
│       └── Chapter01_Lichess_Exercises.pgn
├── resources/
│   └── pgn/
│       └── Artur Yusupov Books PGN/
├── templates/
│   ├── booklet.tex
│   ├── puzzle_set.tex
│   ├── chess_macros.sty
│   └── config.json
└── tools/
    ├── build.py
    ├── check_layout.py
    ├── pgn_utils.py
    └── render_boards.py
```
