# Canonical Formatting & Architectural Specifications (Chapter 01 Benchmark)

This document formalizes the exact architectural, geometric, typesetting, and PGN AST specifications extracted from the approved gold-standard implementation: `chapters/yusupov_fundamentals_1/Chapter01_Mating_motifs/`.

---

## 1. Document Geometry & Engine Configuration

- **LaTeX Engine**: XeLaTeX (compiled with `xelatex -interaction=nonstopmode`).
- **Document Class**: `\documentclass[12pt,twoside]{article}`.
- **Page Geometry**:
  * Paper: A4 (`a4paper`).
  * Margins: Uniform `2.0cm` (`\usepackage[a4paper, margin=2.0cm]{geometry}`).
- **Typography & Font**:
  * Package: `fontspec`, `microtype`.
  * Text Alignment: `\raggedright` (avoids irregular word spacing in narrow columns).
- **Page Numbering & Headers**:
  * Preamble & ToC: Roman numerals (`\pagenumbering{roman}`).
  * Content: Arabic numerals (`\pagenumbering{arabic}`, initialized at `\setcounter{page}{1}`).
  * Header/Footer: Clean plain style (`\pagestyle{plain}`, `\renewcommand{\headrulewidth}{0pt}`, `\renewcommand{\footrulewidth}{0pt}`).
- **Elasticity & Vertical Budgeting**:
  * `\flushbottom` enabled alongside stretchable vertical spacing.
  * Paragraph Spacing: `\setlength{\parskip}{0.3cm plus 0.2cm minus 0.1cm}`.
  * Paragraph Indentation: `\setlength{\parindent}{0pt}`.
  * Section Spacing: `\titlespacing*{\section}{0pt}{0.6cm plus 0.2cm minus 0.1cm}{0.4cm plus 0.1cm minus 0.1cm}`.
  * Subsection Spacing: `\titlespacing*{\subsection}{0pt}{0.5cm plus 0.2cm minus 0.1cm}{0.3cm plus 0.1cm minus 0.1cm}`.

---

## 2. Diagram Scaling & Asset Specifications

- **Default Chessboard Asset**:
  * Color mode: `resources/boards/board_dark_bordered.png` (warm walnut border with centered coordinates).
  * Grayscale mode: `resources/boards/board_grayscale_bordered.png`.
  * Playing field base: `resources/assets/boards/bases.png`.
  * Pieces set: `resources/assets/pieces/bases` (Alpha transparent PNGs).
  * Coordinate Font: `resources/assets/fonts/lmroman10-bold.otf`.
  * Border Offset: `70px` on a `1600x1600` canvas (`square_size = 182.5px`).
- **Scaling Macros**:
  * Theory (2 diagrams per page): `\newcommand{\theorydiagramscale}{0.86\linewidth}`.
  * Theory (3 diagrams per page): `\newcommand{\theorythreedscale}{0.70\linewidth}`.
  * Exercises (6 per page grid): `\renewcommand{\diagramscale}{0.82\linewidth}`.

---

## 3. Structural Page Budgeting & Zero-Waste Flow

### A. Title Page & Table of Contents (Pages i & ii)
- **Title Page**:
  * Workbook courses (`booklet.tex`, `puzzle_set.tex`): centered chapter title in `\Huge\textbf{...}`, `\vspace{1.5cm}`, `"Garry Markus"` in `\Large`, and `\vfill` with zero external book branding.
  * Game-collection courses (`game_booklet.tex`) and section overviews (`section_intro_booklet.tex`): hierarchical sortable title (`Part XX --- Chapter YY: Game YY` or `Part XX --- Chapter 00`), matchup/topic title in `\LARGE\textbf{...}`, section/opening metadata in `\large`, `\vspace{1.5cm}`, `"Garry Markus"` in `\Large`. Zero external book titles (`Logical Chess`) or source author names (`Irving Chernev`) anywhere in the booklet.
- **Hierarchical Sortable Module Naming (`chernev_logical_chess` & Multi-Part Books)**:
  * Section introductory essays are numbered `Chapter 00` inside their Part (`Part01_Chapter00_The_Kingside_Attack`, `Part02_Chapter00_The_Queens_Pawn_Opening`, `Part03_Chapter00_The_Chess_Master_Explains_His_Ideas`), while individual games preserve two-digit numbering inside their Part (`Part01_Chapter01_Game_01_<Matchup>` .. `Part03_Chapter33_Game_33_<Matchup>`).
  * This ensures both directory names and `courses.json` titles sort identically in true book sequence (`Part01_Chapter00` -> `Part01_Chapter01`..`16` -> `Part02_Chapter00` -> `Part02_Chapter17`..`23` -> `Part03_Chapter00` -> `Part03_Chapter24`..`33`).
- **Granular Table of Contents (`\setcounter{tocdepth}{3}`)**:
  * Dotted leaders enabled across all levels (`\renewcommand{\cftsecleader}{\cftdotfill{\cftdotsep}}`).
  * Explicit entry for sections (`\addcontentsline{toc}{section}{...}`).
  * Explicit entry for thematic subtopics (`\addcontentsline{toc}{subsection}{...}`).
  * Explicit entry for every illustrative diagram with matchup, city/tournament, and year (`\addcontentsline{toc}{subsubsection}{Diagram X-Y: Player -- Player (City Year)}`).
- **No Redundant Inline Overview**: Zero inline `Contents:` bullet lines below the main chapter heading on Page 1.

### B. Theory Section (Pages 1–6)
- **2-Diagram Pages (Standard)**:
  * Left Minipage (`0.46\textwidth`): Centered diagram inside `\begin{minipage}{\theorydiagramscale}` with side-to-move indicator (`\(\square\)` or `\(\blacksquare\)`), rendered image, and bold label `\textbf{Diagram X-Y}`.
  * Right Minipage (`0.51\textwidth`): Player matchup (`\textbf{...}`), subtitle/event (`{\scriptsize ...}`), and instructional moves/prose in `\small`.
  * Inter-example gap: `\vspace{0.35cm}` to `\vspace{0.5cm}`.
- **3-Diagram Pages (Dense Examples)**:
  * Uses `\theorythreedscale` (`0.70\linewidth`) for compact diagram height.
  * Inter-example gap: `\vspace{0.15cm}` to `\vspace{0.25cm}`.
- All theory pages must meet `fill_ratio >= 0.58` and compile with zero underfull/overfull box errors.

### C. Exercises Grid (Pages 7 & 8)
- Exactly 6 exercises per page in 3 rows of 2 diagrams across 2 full pages (12 total for Yusupov chapters).
- Each exercise block formatted via `\exblock{path}{label}{difficulty}{turn}`:
  * `0.48\textwidth` minipage scaled to `\diagramscale` (`0.82\linewidth`).
  * Row spacing: `\\[0.35cm]\noindent`.
  * Bottom fill: `\vspace*{\fill}\clearpage`.

### D. Solutions & Scoring Rubric (Pages 9 & 10)
- **Generous Two-Page Budget**:
  * Column Separation: `\setlength{\columnsep}{1.2cm}`.
  * Environment: `\begin{multicols}{2}\raggedright`.
- **Page 1 (Exercises 1-1 to 1-9)**:
  * 5 cards on left column, `\columnbreak`, 4 cards on right column.
  * Formatted via `\solutioncard{label}{matchup}{metadata}{solution}`:
    - Bold header: `\noindent{\large\bfseries #1}\quad\textbf{#2}\par`
    - Italic metadata: `\noindent{\small\textit{#3}}\par`
    - Mainline moves bold on distinct lines: `\textbf{1.~...}\par\vspace{3.5pt}`
    - Sub-variations hanging indented: `\hangindent=1.2em\hangafter=1` with small font
    - Point badge flush-right: `\ptbadge{X point(s)}`
    - Card vertical margin: `\vspace{0.95cm}\par`
- **Page 2 (Exercises 1-10 to 1-12 & Scoring Table)**:
  * 1 card on left column, `\columnbreak`, 2 cards on right column.
  * Transition spacing: `\vspace{1.1cm}`.
  * Scoring Heading: `\noindent{\Large\bfseries Scoring}\hfill{\normalsize\itshape (Maximum score: 16 points)}`.
  * Table: `booktabs` + `tabularx` with `0.96\linewidth` width, `\renewcommand{\arraystretch}{1.55}`, `\toprule`, `\midrule`, `\midrule[0.3pt]`, `\bottomrule` (zero vertical lines).
  * Centered italic guidance note with `\vspace{0.65cm}`.

---

## 4. Tournament-Grade PGN AST Architecture

Every master PGN file (`My Courses PGN Database/<course>/<chapter>.pgn`) must adhere strictly to:
1. **Mandatory Headers**:
   ```pgn
   [Event "<Clean Topic> - <Matchup / Label>"]
   [Site "City or Training Course"]
   [Date "YYYY.??.??"]
   [Round "X.YY"]
   [White "Player or Side to Move"]
   [Black "Player or Exercise Label"]
   [Result "1-0 | 0-1 | 1/2-1/2"]
   [Annotator "Chess Analysis"]
   [Section "Theory | Book Exercises"]
   [Topic "Thematic Subtopic"]
   ```
2. **Move 1 Starting Fidelity & FEN Rule**:
   - Games with available full score begin at Move 1 (`chess.STARTING_FEN`).
   - Diagram-only positions and exercises require `[SetUp "1"]` + `[FEN "..."]` and `{ Position given as a starting diagram. }` in root comment.
3. **Interactive Move AST (Zero Moves in Comments)**:
   - 100% of candidate moves, refutations, sidelines, and resignation sequences are encoded as playable AST nodes (`node.add_variation()`).
   - Comments contain pure descriptive coaching prose without unparsed SAN moves.
4. **Visual Markup Directives**:
   - Green (`[%csl G...]`, `[%cal G...]`): Primary plan / winning idea / played moves.
   - Red (`[%csl R...]`, `[%cal R...]`): Opponent threats / vulnerabilities / mating squares.
   - Yellow (`[%csl Y...]`, `[%cal Y...]`): Key support pieces / alternative tries.
   - Blue (`[%csl B...]`, `[%cal B...]`): Tactical deflectors / auxiliary elements.
5. **Objective Persona**:
   - Zero external book names, series names, author references, page numbers, or diagram numbers.
   - Player author names replaced by `"White"` or `"Black"`.
