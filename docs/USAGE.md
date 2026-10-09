# Usage Guide

To commission a new chess module, copy and paste the following form into your prompt. The agent will read `ALGORITHM.md` and `TEMPLATE.md` to perfectly generate the document and will verify the result using `tools/check_layout.py`.

```text
Follow ALGORITHM.md and TEMPLATE.md.
Output type: [booklet | puzzle_set]
Chapter/topic: [e.g., Chapter 2: The Pin]
Content source: [e.g., sources/chapter2.pdf]
Puzzle source: [e.g., same as content, or sources/lichess_pins.csv]
Board/Piece styling: [Change in config.json if needed, default is yellow]
Extra requirements: [e.g., limit to 2 pages of exercises, or use a specific font]
```
