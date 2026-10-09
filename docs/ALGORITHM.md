# Chess Material Generation Algorithm

This document defines the strict, reproducible procedure for generating pristine chess learning materials (booklets, puzzle sets, etc.).

## 1. REQUEST FORMAT
Whenever requesting a new generation, provide the following parameters (see `USAGE.md` for the template). If a parameter is ambiguous, the agent must ask for clarification.

- **Output Type**: `booklet` (theory + games + exercises) or `puzzle_set` (exercises only).
- **Chapter/Topic**: e.g., "Mating Motifs", "Chapter 2".
- **Content Source**: Path to source PDF, PGN, or text file. Page ranges if applicable.
- **Puzzle Source**: Same as content, or a specific CSV/PGN (e.g., Lichess database).
- **Board Image**: Path to the blank board PNG (e.g., `assets/yellow.png`).
- **Pieces Folder**: Path to the piece PNGs (e.g., `assets/pieces/`).
- **Formatting Options**: Read from `config.json` (font_size, margins, exercises_per_page).

## 2. PIPELINE
1. **Extraction & Coverage Check**: 
   - Scan the source document.
   - Build `coverage_checklist.md` tracking all text blocks, games, and diagrams before writing code.
2. **Computer Vision FEN Extraction (If from PDF)**:
   - Extract raw high-res board crops using PyMuPDF.
   - Run MSE-based template matching to cluster the 64 squares.
   - Generate `needs_human.md` or a local HTML labeling UI (`label_ui.html`) to classify templates *without guessing*.
   - Reconstruct FEN strings deterministically from labeled templates.
3. **Move-Line Replay & Validation**:
   - Parse all provided variations for each FEN.
   - Validate using `python-chess`. Every move must be legal, `+` must be check, `#` must be mate.
4. **Round-Trip Render Check**:
   - Render the validated FENs using `tools/render_boards.py` onto the target custom board image. The rendering engine must automatically draw a thin black 4px border tightly around the 8x8 squares, and use Latin Modern Roman Bold (size 60) to draw algebraic coordinates strictly on the left (ranks) and bottom (files) in a wide asymmetric margin.
   - Generate `contact_sheet.pdf` to quickly verify visual parity against the source crops.
5. **LaTeX Generation & Content Injection**:
   - Inject the text, games, and exercises into `templates/booklet.tex` or `templates/puzzle_set.tex` using python text conversion.
   - Convert all engine/UCI solutions to proper SAN format.
   - Escape LaTeX reserved characters (e.g., convert mate `#` to `\#`).
6. **Layout Stage**:
   - Run `tools/build.py` to compile the PDF and run `tools/check_layout.py`.
   - The layout checker ensures no severe underfull boxes, overfull boxes, or orphaned pages.
   - The order of automated problem fixing: 1) Let `figure[!htbp]` allow text to flow upward. 2) Allow LaTeX `plus`/`minus` glues to stretch or shrink vertical spacing (`\parskip`, `\titlespacing`).
   - Run the checker again if adjustments are needed.

## 3. QUALITY GATES
- **Gate 1 (FEN extraction)**: No FEN is accepted from a single visual read. Must use CV template matching + Human labeling, OR external validation.
- **Gate 2 (Python-Chess)**: If move-replay fails, check if the error is passive-piece misplacement. If the source book text is illegal, add to `verification_report.md` as "Book Error" and preserve the book's intent. Never invent moves to force legality.
- **Gate 3 (LaTeX Compilation & Layout)**: Must compile with exit code 0. Must pass `tools/check_layout.py`. If `Overfull \hbox` occurs, reduce `\linewidth` dynamically.

## 4. PITFALLS & AUTOMATED FIXES (v2)
- **Passive Piece Blindness**: Move-replay validates the active quadrant but ignores passive pieces (e.g., a pawn on h3 vs a3). *Check:* Round-trip visual render is mandatory.
- **Color Inversion**: Empty dark squares vs black pawns; outline pieces vs filled pieces. *Check:* MSE clustering ensures mathematically identical squares share the same label.
- **Half-Empty Pages**: Large image blocks pushed to the next page used to leave ugly vertical gaps. *Fix:* Handled automatically via `\theoryblock` (floating figure) and `\flushbottom`.
- **Hashtag Crashing**: SAN notation outputs `#` for checkmate, which throws a fatal LaTeX compiler error. *Fix:* Regex substitute `#` to `\#` exclusively within solution blocks.
- **Redundant Indicators**: *Fix:* Use `\makebox[\linewidth][r]{\(\square\)}` (for White) or `\makebox[\linewidth][r]{\(\blacksquare\)}` (for Black) to cleanly overlay the turn indicator just outside the top-right edge of the board.

## 5. MANUAL TUNING
Anything that truly cannot be automated goes here:
- **Stranded Headings**: Should be automatically prevented by `titlesec` spacing rules, but if one occurs, use `\needspace{4\baselineskip}` immediately before the section heading to force it to the next page.
- **Intentional Page Breaks**: If a specific exercise grid must break early for logical grouping, manually insert `\clearpage` and `\noindent`.
- **Padding**: To pad out remaining small vertical gaps, inject well-written supplementary text (e.g., "Coach's Notes") formatted in `\begin{quote} \textit{\textbf{...}} \end{quote}`.

## 6. VARIATIONS
- **Lichess Database Expansion**: When extracting external puzzles (e.g. from lichess_db_puzzle.csv), always extract at least 20+ puzzles (typically 24 for a clean 3-page grid). Filter by matching motifs (e.g. mateIn2, anastasiaMate), sort them *strictly by rating ascending* (spanning ~500 to 2500+). The raw ELO rating must remain purely backend data; front-end difficulty is conveyed via dynamically assigned star icons.
- **Booklet vs Puzzle Set**: Booklets require `\section*{Theory}` and dense text parsing. Puzzle Sets bypass theory and inject directly into `\exblock` grids.
- **PDF Scans vs PGN**: PGN completely skips Steps 2 and 4.
- **Assets**: Different boards require updating the config, not the Python script logic.

## 7. FINAL REPORT FORMAT
The session ends by stating:
1. Total FENs extracted vs Validated.
2. Number of Book Errors discovered.
3. Final page count and grid adherence (e.g., "6 per page achieved").
4. Path to the final compiled PDF and the result of the Layout Checker.
