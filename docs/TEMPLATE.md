# Document Template System (v2)

This folder provides a flexible, data-driven approach to constructing chess LaTeX documents.

## Document Structure
All documents follow this base structure:
1. **Preamble**: Uses `a4paper`, `12pt`, `fontspec`, and `geometry` (margin=2.0cm). Strips footers using `\pagestyle{plain}`. Includes `\usepackage{chess_macros}`.
2. **Cover Page**: Minimalist, containing `{{TOPIC}}`.
3. **Table of Contents**: Linked.
4. **Content Sections (Booklet Only)**: Alternating text and floating diagram blocks.
5. **Exercises Section**: Grid layout of puzzles utilizing the `\exblock` macro.
6. **Solutions Section**: Appended SAN solutions.

## Page Setup and Fill
The document uses `\flushbottom` with stretchable glues (`plus` and `minus` in `\parskip` and headings) to naturally fill pages without ugly gaps. Half-empty pages are automatically avoided. `\titlespacing` is used via `titlesec` to ensure headings never sit alone at the bottom of a page.

## Coach's Notes / Educational Padding
To solve LaTeX vertical gap pagination issues, theoretical sections are aggressively padded with rich, meticulously accurate supplementary chess explanations. These must be formatted distinctly as prominent blockquotes:
```latex
\begin{quote}
\textit{\textbf{Coach's Note:} The power of major pieces on open lines...}
\end{quote}
```

## Diagram Blocks
The macro `\theoryblock` ensures diagrams and their accompanying text float elegantly without manual spacing overrides (`\vspace`). It uses the `figure` environment to allow LaTeX to manage page breaks.

- **Theory Block (`\theoryblock`)**: 
  Usage: `\theoryblock{image_path}{caption}{text}{symbol}{image_width}`
- **Exercise Block (`\exblock`)**:
  Wrapped in a `0.48\textwidth` minipage to allow two side-by-side. The layout script relies on `config.json` parameters.

## Configuration Data (`config.json`)
Never hardcode paths or measurements in scripts. The builder script relies on `config.json` containing a `layout` section:
- `font_size` (e.g. `12pt`)
- `margin` (e.g. `2.0cm`)
- `theory_width` (e.g. `0.88\linewidth`)
- `exercise_width` (e.g. `0.80\linewidth`)
- `exercises_per_page` (e.g. `6`)
- `lichess_exercises_per_page` (e.g. `8`)
- Spacing configurations for headers and paragraphs

## Folder Layout
```
project/
├── templates/
│   ├── booklet.tex        # The master template
│   ├── puzzle_set.tex     # Exercises only template
│   ├── chess_macros.sty   # Shared macros and layout rules
│   └── config.json        # Asset paths and styling
```
