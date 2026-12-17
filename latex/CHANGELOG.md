# Changelog

## v2.1 Interactive PGN Move Integrity & Verification Release (Current)
- **Zero-Moves-in-Comments Rule:** Strictly mandates that every move, defensive variation, tactical threat, or alternative line discussed by the author is encoded as an actual playable PGN move or Recursive Annotation Variation (RAV), never left as static text inside comments (`{ ... }`).
- **Author Starting Point Rule:** Established that games where the author discusses opening principles or early moves (e.g. Chapter 3's Meek – Morphy from `1.e4`) start from Move 1 (initial board), rather than an artificial mid-game FEN with opening moves buried in comments.
- **Resignation Branching Standard:** When a game ends by resignation, the mainline terminates at that move with the official result, and all variations explaining the resignation (lines a, b, c, etc.) branch as clickable, replayable sibling variations.
- **`resources/pgn` Verification Protocol:** Formalized the verification and cleaning process for raw source PGNs in `resources/pgn/` before incorporation into the master database.
- **Automated PGN Linter:** Integrated `check_unparsed_moves_in_comments()` and `add_branched_variation()` into `tools/pgn_utils.py` and `save_pgn_file()` to automatically catch and warn about any moves trapped in text comments.
- **Updated Guidelines:** Updated `docs/ALGORITHM.md`, `docs/TEMPLATE.md`, `docs/USAGE.md`, and `PGN Database/README.md`.

## v2.0 Template Release
- **Centralized Config:** Moved all layout parameters (margins, fonts, spacing, exercise widths) into `config.json`.
- **LaTeX Macros:** Created `chess_macros.sty` to eliminate inline overrides and consolidate spacing rules.
- **Float Layout (Anti-Gaps):** Replaced static `\vspace` and minipages with a floating `\theoryblock` (using `figure[!htbp]`) combined with `\flushbottom` and stretchable glues. This naturally prevents orphaned headings and half-empty pages.
- **Automated Verification:** Added `tools/check_layout.py` to automatically scan compiled PDFs for fill ratios and parse LaTeX logs for severe underfull/overfull boxes.
- **Refined Templates:** Cleaned `booklet.tex` and `puzzle_set.tex` to rely entirely on the v2 layout engine.
