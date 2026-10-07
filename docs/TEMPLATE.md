# Document Template System

This folder provides a flexible, data-driven approach to constructing chess LaTeX documents.

## Document Structure
All documents follow this base structure:
1. **Preamble**: Uses `a4paper`, `fontspec`, and `geometry`. Strips footers using `\pagestyle{empty}`.
2. **Cover Page**: Minimalist, containing `{{TOPIC}}`.
3. **Table of Contents**: Linked.
4. **Content Sections (Booklet Only)**: Alternating text and `minipage` diagram blocks.
5. **Exercises Section**: Grid layout of puzzles utilizing the `\exblock` macro.
6. **Solutions Section**: Appended SAN solutions.

## Cover Page
The cover page cleanly displays the topic title in `\Huge \textbf{}` followed directly by the author attribution (`\Large Garry Markus`), perfectly centered. It does not use a page number.

## Page Numbering
The document strictly uses `\pagestyle{plain}` globally to cleanly render Arabic page numbers at the bottom center footer of every page (excluding the cover).

## Coach's Notes / Educational Padding
To solve LaTeX vertical gap pagination issues, theoretical sections are aggressively padded with rich, meticulously accurate supplementary chess explanations. These must be formatted distinctly as prominent blockquotes:
```latex
\begin{quote}
\textit{\textbf{Coach's Note:} The power of major pieces on open lines...}
\end{quote}
```

## Chess Board Rendering
The 	ools/render_boards.py engine automatically handles visual packaging:
- Adds a thick black border around the 8x8 squares.
- Dynamically writes algebraic coordinates (-h files at top/bottom, 1-8 ranks at left/right) inside the image margins using standard TTF fonts.

## Diagram Blocks
- **Theory Block**: 
  ```latex
  \begin{minipage}[t]{0.45\textwidth}
    \vspace{0pt}
    \centering
    \begin{minipage}{0.88\linewidth}
      \makebox[\linewidth][r]{{{SYMBOL}}}\par % SYMBOL must be \square or \blacksquare, not triangles
      \vspace{2pt}
      \includegraphics[width=\linewidth]{{{DIAGRAM_PATH}}}
    \end{minipage}\\
    \vspace{0.1cm}
    \textbf{{{CAPTION}}}
  \end{minipage}
  ```
- **Exercise Block (`\exblock`)**:
  Wrapped in a `0.48\textwidth` minipage to allow two side-by-side. The image is set to `0.80\linewidth` to ensure 3 rows fit perfectly in A4 without spilling to the next page.

## Configuration Data (`config.json`)
Never hardcode paths. The builder script relies on `config.json` containing:
- `board_image`: Path to the blank board.
- `pieces_dir`: Directory of the piece PNGs.
- `theory_width`: Tuning variable (e.g. `0.88\linewidth`).
- `exercise_width`: Tuning variable (e.g. `0.80\linewidth`).

## Folder Layout
```
project/
├── system/
│   ├── templates/
│   │   ├── booklet.tex        # The master template
│   │   ├── puzzle_set.tex     # Exercises only template
│   │   └── config.json        # Asset paths and styling
│   └── tools/
│       ├── render_boards.py   # Renders FENs to PNG using config
│       └── builder.py         # Injects content JSON into LaTeX templates
```
