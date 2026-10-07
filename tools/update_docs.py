import re

with open('docs/ALGORITHM.md', 'r', encoding='utf-8') as f:
    algo = f.read()

algo = algo.replace(
    'Render the validated FENs using `tools/render_boards.py` onto the target custom board image.',
    'Render the validated FENs using `tools/render_boards.py` onto the target custom board image. The rendering engine must automatically draw a thin black 4px border tightly around the 8x8 squares, and use Latin Modern Roman Bold (size 60) to draw algebraic coordinates strictly on the left (ranks) and bottom (files) in a wide asymmetric margin.'
)

algo = algo.replace(
    r'- **Half-Empty Pages**: Large `minipage` blocks (`1.0\linewidth`) and excessive `\vspace` cause LaTeX to push elements to the next page, leaving ugly gaps. *Check:* Restrict `\vspace` to `0.1cm`-`0.2cm` max; keep width to `0.85-0.95\linewidth`.',
    r'- **Half-Empty Pages**: Large image blocks pushed to the next page leave ugly vertical gaps at the bottom of the current page. *Check:* Restrict `\vspace`; but more importantly, aggressively fill empty layout gaps by injecting highly accurate, well-written supplementary text (e.g., "Coach\'s Notes" or "Geometry Breakdowns") formatted cleanly in `\begin{quote} \textit{\textbf{...}} \end{quote}` blocks to pad out the space while adding educational value.'
)

algo = algo.replace(
    r'- **Redundant Indicators**: Printing "White to move" under the board and printing a triangle symbol inside the board. *Check:* Use `\makebox[\linewidth][r]{\(\triangle\)}` to overlay the symbol, and omit the text caption.',
    r'- **Redundant Indicators**: *Check:* Use `\makebox[\linewidth][r]{\(\square\)}` (for White) or `\makebox[\linewidth][r]{\(\blacksquare\)}` (for Black) to cleanly overlay the turn indicator just outside the top-right edge of the board. Omit redundant "White to move" text captions.'
)

with open('docs/ALGORITHM.md', 'w', encoding='utf-8') as f:
    f.write(algo)

with open('docs/TEMPLATE.md', 'r', encoding='utf-8') as f:
    tpl = f.read()

tpl = tpl.replace(
    '## Chess Board Rendering',
    r'''## Cover Page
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

## Chess Board Rendering'''
)

tpl = tpl.replace(
    '- Dynamically writes algebraic coordinates (`a-h` files at top/bottom, `1-8` ranks at left/right) inside the image margins using standard TTF fonts.',
    r'''- Uses asymmetric margins (flush top/right, 90px left/bottom). This allows the board to align cleanly to the right while making room for coordinates.
- Uses Latin Modern Roman Bold (`lmroman10-bold.otf`, size 60) to write algebraic coordinates (`a-h` files on bottom only, `1-8` ranks on left only).
- The indicator macro (`\square` for White, `\blacksquare` for Black) is laid directly over the flush top-right edge of the board.'''
)

with open('docs/TEMPLATE.md', 'w', encoding='utf-8') as f:
    f.write(tpl)
