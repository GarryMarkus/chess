# Assets Directory

This directory stores visual and typographic assets used for board diagram rendering:

## Structure
- `boards/`: Chessboard background images (1600x1600 px PNG).
  - `bases.png` (also accessible as `board_bases.png`): Primary high-contrast board background.
  - `yellow.png`: Custom yellow themed board background.
- `pieces/`: Chess piece sets (150x150 px PNG with alpha transparency).
  - `bases/`: Primary crisp vector-rendered pieces (`bb.png`, `bk.png`, ..., `wr.png`).
  - `custom_yellow/`: Alternate yellow-themed piece set (`bB.png`, `bK.png`, ..., `wR.png`).
- `fonts/`: Typography assets for board rank/file coordinates and text rendering.
  - `lmroman10-bold.otf`: Latin Modern Roman Bold font for diagram coordinates.
