# Changelog

## v2 Template Release (Current)
- **Centralized Config:** Moved all layout parameters (margins, fonts, spacing, exercise widths) into `config.json`.
- **LaTeX Macros:** Created `chess_macros.sty` to eliminate inline overrides and consolidate spacing rules.
- **Float Layout (Anti-Gaps):** Replaced static `\vspace` and minipages with a floating `\theoryblock` (using `figure[!htbp]`) combined with `\flushbottom` and stretchable glues. This naturally prevents orphaned headings and half-empty pages.
- **Automated Verification:** Added `tools/check_layout.py` to automatically scan compiled PDFs for fill ratios and parse LaTeX logs for severe underfull/overfull boxes.
- **Refined Templates:** Cleaned `booklet.tex` and `puzzle_set.tex` to rely entirely on the v2 layout engine.
