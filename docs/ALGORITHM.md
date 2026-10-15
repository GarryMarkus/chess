# Chess Material Generation Algorithm

This document defines the strict, reproducible procedure for generating pristine chess learning materials: LaTeX booklets, puzzle sets, and tournament-grade interactive PGN databases.

---

## 1. REQUEST FORMAT
Whenever requesting a new generation or chapter re-creation, provide the following parameters (see `USAGE.md` for the template). If a parameter is ambiguous, the agent must ask for clarification.

- **Output Type**: `booklet` (theory + games + exercises), `puzzle_set` (exercises only), or `pgn_database` (standalone interactive PGN modules).
- **Chapter/Topic**: e.g., "Mating Motifs", "Chapter 3: Basic Opening Principles".
- **Content Source**: Path to source PDF, book text, or reference PGN in `resources/pgn/`. Page ranges if applicable.
- **Source PGN Verification**: Mandatory verification protocol for `resources/pgn/` before any ingestion.
- **Game Starting Position**: Specify whether games/theory start from **Move 1** (initial board) or from a **Diagram FEN** (must match author's discussion scope).
- **Puzzle Source**: Same as content, or a specific CSV/PGN (e.g., Lichess database).
- **Board Image**: Path to the blank board PNG (e.g., `assets/yellow.png`).
- **Pieces Folder**: Path to the piece PNGs (e.g., `assets/pieces/`).
- **Formatting Options**: Read from `config.json` (font_size, margins, exercises_per_page).

---

## 2. PIPELINE

### Step 1: Extraction & Coverage Check
- Scan the source document/chapter.
- Build `coverage_checklist.md` tracking all text blocks, games, diagrams, and exercises before writing code.

### Step 2: Source Verification (`resources/pgn` & Textbook Verification)
- `resources/pgn/` contains PGN files for almost all book diagrams and exercises across Artur Yusupov's courses.
- **MANDATORY VERIFICATION**: Source PGNs from digital repositories (e.g. Chessable exports or online databases) frequently:
  1. Flatten sub-variations into static text strings inside comment blocks (e.g. `{ Black resigned on account of: A. 1...Rd7 2.Rg5+ ... }`).
  2. Reset move counters to move 1 on mid-game diagram positions.
  3. Fragment continuous games into isolated, disconnected single-diagram snippets.
- Cross-reference every position, move sequence, and annotation against the official book text and diagram before building the final database.

### Step 3: PGN Game Construction & Interactive Tree Building
Every PGN game must adhere to the **Interactive Move Standard**:

1. **Start Where the Author Starts ("Starting Point Rule")**:
   - If the author discusses the game from the opening (e.g., Meek vs Morphy in Chapter 3 starting with `1.e4 e5 2.Nf3...`, or Reti/Morphy games), the PGN **MUST start from Move 1** (standard starting chess board). Do NOT initialize a mid-game FEN (e.g. move 5 or 11) and stuff earlier moves into comment text!
   - If the author begins the discussion from a specific diagram/tabiya (e.g., an endgame, isolated tactical puzzle, or middle-game position where previous moves are neither discussed nor relevant), start with `[SetUp "1"]` and `[FEN "..."]` at that exact diagram position.
   - When a continuous game spans multiple diagrams across a chapter, maintain the master game tree starting from move 1 with all diagrams, evaluations, and sidelines branched chronologically.

2. **Every Move Must Be a Playable Move (Zero Moves in Comments)**:
   - **STRICT PROHIBITION**: Never write chess moves as static text inside curly brace comments (e.g. `{ a) 1...Rd7 2.Rg5+ Kh7 3.Rh5+ Kg8 4.Rh8# }` or `{ 1.e4 e5 2.Nf3 Nc6 ... }`).
   - In chess software (ChessBase, Lichess, Chess.com, Fritz, ChessX), text comments cannot be played on the board. The user cannot access or replay the position.
   - **MANDATORY**: Every move, defensive try, tactical threat, or refutation discussed by the author MUST be an actual PGN move or Recursive Annotation Variation (RAV — enclosed in parentheses `(...)` / created via `node.add_variation()`).

3. **Handling "Player Resigned" and Explanatory Variations**:
   - When a game ends because a player resigned (e.g., Yusupov vs Schlosser after `1.Re5!`), the mainline must end on that move with the official result (`1-0` or `0-1`).
   - Do NOT turn an unplayed defensive line (like `1...Rd7`) into the mainline.
   - All variations demonstrating why the player resigned (lines a, b, c, etc.) MUST be branched as actual sibling Recursive Annotation Variations (RAVs) directly under that winning move.
   - Each branch must be fully playable, containing all moves up to checkmate or winning material, enriched with appropriate NAGs and visual arrows.

5. **Rich Visual and Educational Annotations**:
   - Annotate all key squares and tactical arrows using standard `[%csl ...]` (Color Square Lights) and `[%cal ...]` (Color Arrows).
   - Use standard NAGs (`$1` = `!`, `$2` = `?`, `$3` = `!!`, `$4` = `??`, `$14` = `!?`).
   - Include clear strategic commentary and distinct Coach's Notes for theoretical mastery.

6. **Course Authorship, Neutrality & Writer Pronoun Elimination Standard**:
   - **Garry Markus on Cover Pages**: All booklets and course cover pages must prominently display **"Garry Markus"** as the author.
   - **Elimination of External Book Titles & Authors**: Remove all external reference book titles (e.g., *1 d6 – Move By Move*, *Build up your Chess*) and external author names (e.g., Cyrus Lakdawala, Artur Yusupov) from title pages, headers, footers, and PGN databases.
   - **Standardized Annotator Tag**: In all PGN headers, `[Annotator "..."]` must be set strictly to `"Chess Analysis"`.
   - **Repertoire Tree Attribution**: In opening repertoire trees, set `[White "Repertoire for Black"]` and `[Black "Repertoire for Black"]` (or the relevant repertoire side).
   - **Model Game Historical Names Exception**: Player names in official tournament game headers and PGN tags (e.g. `[White "K. Langeweg"]`, `[Black "Tigran Petrosian"]`, `[White "L. Sussman"]`, `[Black "Cyrus Lakdawala"]`) are retained strictly as objective, factual historical chess records.
   - **Objective Third-Person Voice**: Eliminate all personal pronouns (`"I"`, `"my"`, `"we"`, `"our"`, `"the author"`) and author persona from instructional commentary, explanations, and Q&A blocks. Rephrase objectively from the player/board perspective (e.g., `"Black attacks boldly"`, `"This repertoire establishes..."`, `"The position simplifies into..."`).

### Step 4: Python-Chess Move-Line Replay & Linter Validation
- Parse every variation and sideline through `python-chess`.
- Every move must be strictly legal for the given board state; `+` must be check, `#` must be mate.
- Run the interactive move linter (`tools/pgn_utils.py`) to confirm zero unparsed move strings remain inside comments.

### Step 5: Computer Vision FEN Extraction (If from PDF)
- Extract raw high-res board crops using PyMuPDF.
- Run MSE-based template matching to cluster the 64 squares.
- Generate `needs_human.md` or a local HTML labeling UI (`label_ui.html`) to classify templates *without guessing*.
- Reconstruct FEN strings deterministically from labeled templates.

### Step 6: Round-Trip Render Check
- Render the validated FENs using `tools/render_boards.py` onto the target custom board image.
- The rendering engine must automatically draw a thin black 4px border tightly around the 8x8 squares, and use Latin Modern Roman Bold (size 60) to draw algebraic coordinates strictly on the left (ranks) and bottom (files) in a wide asymmetric margin.
- Generate `contact_sheet.pdf` to quickly verify visual parity against source crops.

### Step 7: LaTeX Generation & Content Injection
- Inject text, games, and exercises into `templates/booklet.tex` or `templates/puzzle_set.tex` using python text conversion.
- Convert all engine/UCI solutions to proper SAN format.
- Escape LaTeX reserved characters (e.g., convert mate `#` to `\#`).

### Step 8: Layout & Compilation Stage
- Run `tools/build.py` to compile the PDF and run `tools/check_layout.py`.
- The layout checker ensures no severe underfull boxes, overfull boxes, or orphaned pages.
- Problem fixing order: 1) Let `figure[!htbp]` allow text to flow upward. 2) Allow LaTeX `plus`/`minus` glues to stretch or shrink vertical spacing (`\parskip`, `\titlespacing`).

---

## 3. QUALITY GATES

- **Gate 1 (FEN Extraction & Starting Position)**:
  - No FEN is accepted from a single visual read. Must use CV template matching + Human labeling, OR verified external PGN.
  - Starting position must match author scope: if the author discusses the game from move 1, the PGN must start at move 1.
- **Gate 2 (Python-Chess Legality)**:
  - If move-replay fails, check if the error is passive-piece misplacement. If the source book text contains an error, record in `verification_report.md` as "Book Error" and preserve the book's intent. Never invent moves to force legality.
- **Gate 3 (Interactive Move Integrity — ChessBase/GUI Gate)**:
  - Zero moves trapped in static text comments. Regex scan comments for `\b\d+\.{1,3}\s*[a-hKQRNB]` and algebraic notation.
  - Resignation variations must be sibling RAV branches under the winning move, fully clickable and playable on the board.
  - Every game re-opens cleanly in ChessBase, Lichess, and python-chess with zero syntax or tree errors.
- **Gate 4 (LaTeX Compilation & Layout)**:
  - Must compile with exit code 0. Must pass `tools/check_layout.py`. If `Overfull \hbox` occurs, reduce `\linewidth` dynamically.
- **Gate 5 (Authorship & Persona Elimination Gate)**:
  - "Garry Markus" must be the author on the cover page; zero external book titles or external author names (e.g., Cyrus Lakdawala, Artur Yusupov) in titles, headers, or footers.
  - Zero first-person author pronouns (`"I"`, `"my"`, `"we"`, `"our"`) in instructional commentary or Q&A dialogues.
  - All PGN `[Annotator]` tags are strictly set to `"Chess Analysis"`.
  - Player names appear solely in factual historical tournament game citations.

---

## 4. PITFALLS & AUTOMATED FIXES

- **Moves Hidden in Text Comments (ChessBase Blindness)**:
  - *Problem:* Writing moves inside curly braces `{ a) 1...Rd7 2.Rg5+ Kh7 3.Rh5+ ... }` renders them as inert text in ChessBase/GUIs. Users cannot click or play through them on the board.
  - *Fix:* Parse every text move into an explicit PGN branch (`add_san_move()` as a child of the parent node). Run automated linter on all generated PGN files.
- **Artificial Mid-Game Starts (Stripping Move 1 Opening Discussion)**:
  - *Problem:* Starting a game from an arbitrary diagram FEN (e.g. move 5 or 11) when the author spent paragraphs analyzing the opening moves from move 1.
  - *Fix:* Start the PGN game from the initial board position (`chess.STARTING_FEN`) and encode opening moves directly in the mainline.
- **Unplayed Sideline Made Mainline upon Resignation**:
  - *Problem:* When Black resigns after `1.Re5!`, making `1...Rd7` the mainline continuation.
  - *Fix:* Terminate the mainline on the actual resignation move (`1.Re5! 1-0`), and branch all explanatory refutations (`1...Rd7`, `1...Rf8`, `1...Qe7`) as sibling RAV variations.
- **Blind Trust of `resources/pgn`**:
  - *Problem:* Ingesting digital source PGNs without checking for flattened variations, missing comments, or truncated lines.
  - *Fix:* Always cross-verify against the textbook/PDF. Treat `resources/pgn` as raw data requiring sanitization.
- **Passive Piece Blindness**:
  - *Problem:* Move-replay validates the active quadrant but ignores passive pieces (e.g., pawn on h3 vs a3).
  - *Fix:* Round-trip visual render is mandatory.
- **Color Inversion**:
  - *Problem:* Empty dark squares vs black pawns; outline pieces vs filled pieces.
  - *Fix:* MSE clustering ensures mathematically identical squares share the same label.
- **Half-Empty Pages & Excessive Vertical Gap Stretching (Flushbottom Distortion)**:
  - *Problem:* Under `\flushbottom`, when a theory page lacks enough vertical content (e.g. only 1 diagram with brief commentary, or when Diagram 2 overflows to the next page leaving an orphaned diagram followed by `\clearpage`), LaTeX forcibly expands vertical rubber lengths (`\parskip`, `\itemsep`, `\topsep`, and section spacing) across the full 25.7cm page height. This generates jarring, ugly gaps between lines, paragraphs, and list items.
  - *Strict Theory Page Budget Standard:*
    1. **Page 1 Budget**: If Page 1 contains the chapter title, introductory text, and an enumerate list, it must accommodate exactly **TWO** diagrams (Diagram 1 and Diagram 2). To prevent Diagram 2 from spilling onto Page 2:
       - Enforce tight list spacing: `\begin{enumerate}[noitemsep,topsep=2pt]` (globally configured via `\setlist` in `chess_macros.sty`).
       - Keep introductory text to 2 concise paragraphs.
       - Keep Diagram 1 move analysis concise (~6-10 lines).
       - Never place a Coach's Note on Page 1 if there are 2 diagrams.
    2. **Single-Diagram Page 1 Exception**: If Page 1 contains only **ONE** diagram (e.g. Chapter 14), it MUST contain an extensive master game text with ~8+ opening moves analyzed before the diagram to naturally fill the 25.7cm height. Never leave Page 1 with 1 short diagram and 2 brief paragraphs.
    3. **Pages 2 and 3 Budget**: Must contain exactly **THREE** diagrams per page (or 2 diagrams with deep multi-move game annotations).
    4. **Coach's Note Placement**: Coach's Notes belong strictly at the end of the theory section (bottom of Page 3 below the final diagram) where natural vertical space exists, or on pages with exactly 2 diagrams.
    5. **No Blind `\clearpage`**: Never place a `\clearpage` that leaves an orphaned theory page with `fill_ratio < 0.58`.
    6. **Automated Enforcement**: `tools/check_layout.py` automatically validates `fill_ratio >= 0.58` on all theory pages and fails if abnormal vertical gaps (> 45pt) occur.
- **Hashtag Crashing**:
  - *Problem:* SAN notation outputs `#` for checkmate, throwing a fatal LaTeX error.
  - *Fix:* Regex substitute `#` to `\#` exclusively within LaTeX solution blocks.
- **Redundant Indicators**:
  - *Fix:* Use `\makebox[\linewidth][r]{\(\square\)}` (for White) or `\makebox[\linewidth][r]{\(\blacksquare\)}` (for Black) to cleanly overlay the turn indicator just outside the top-right edge of the board.

---

## 5. MANUAL TUNING
Anything that truly cannot be automated goes here:
- **Stranded Headings**: Use `\needspace{4\baselineskip}` immediately before the section heading to force it to the next page if `titlesec` rules fail.
- **Intentional Page Breaks**: If a specific exercise grid must break early for logical grouping, manually insert `\clearpage` and `\noindent`.
- **Padding**: To pad out remaining small vertical gaps, inject well-written supplementary text (e.g., "Coach's Notes") formatted in `\begin{quote} \textit{\textbf{...}} \end{quote}`.

---

## 6. VARIATIONS & MULTI-COURSE SOURCE HANDLING
- **Multi-Course Directory Organization**:
  - Each course or reference book is registered in `courses.json`.
  - Chapter files are organized in `chapters/<course_id>/ChapterXX_<Title>/`.
  - Generated PGNs are organized in `PGN Database/<course_id>/` and `PGN Database/<course_id>/modules/`.
  - Source PGNs reside in `resources/pgn/<course_id>/`.
- **Opening Repertoire Books (e.g. London System, 1...d6 Move by Move)**:
  - **Move 1 Starting Standard**: All opening illustrative games and repertoire variations start at Move 1.
  - **Move-by-Move Q&A**: Lakdawala's interactive dialogues ("Question" / "Answer") are structured in PGN comments and as prominent blockquotes in LaTeX. Student questions often introduce candidate moves; these candidate moves must be branched as actual interactive variations.
  - **Repertoire Tree vs Model Games**: For opening courses, generate:
    1. `ChapterXX_Repertoire_Tree.pgn`: Distilled variation tree of the chapter's opening tabiya.
    2. `ChapterXX_Model_Games.pgn`: Complete illustrative games with deep variations and Q&A commentary.
    3. `ChapterXX_Exercises.pgn`: In-book critical exercise checkpoints and tactical drills.
- **Using `resources/pgn`**: Scan the corresponding chapter in `resources/pgn/<course_id>/`. Extract diagrams and exercises, verify them against the book, convert all comment-embedded moves into interactive RAVs, and structure into standard module format.
- **Lichess Database Expansion**: When extracting external puzzles (e.g. from `lichess_db_puzzle.csv`), always extract at least 20+ puzzles (typically 24 for a clean 3-page grid). Filter by matching motifs (e.g. mateIn2, opening traps), sort them *strictly by rating ascending* (spanning ~500 to 2500+). The raw Elo rating remains purely backend data; front-end difficulty is conveyed via dynamically assigned star icons.
- **Booklet vs Puzzle Set vs PGN Database**:
  - Booklets require LaTeX theory and dense text parsing.
  - Puzzle Sets bypass theory and inject directly into `\exblock` grids.
  - PGN Databases generate full `.pgn` files in `PGN Database/<course_id>/` with interactive move trees, annotations, and arrows.

---

## 7. FINAL REPORT FORMAT
The session ends by stating:
1. Course/Book ID and Chapter reference.
2. Total FENs/Games extracted vs Validated.
3. Number of Book Errors discovered.
4. Interactive Move Validation: Confirmation that all lines and resignation variations are playable PGN branches.
5. Starting Position Fidelity: Confirmation that all games analyzed from move 1 start at move 1.
6. Final page count and grid adherence (for PDFs).
7. Paths to the generated PGN files and compiled PDFs.

