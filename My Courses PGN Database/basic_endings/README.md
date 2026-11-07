# Basic Endings For Beginners - Interactive PGN Database

## Overview
This database contains all **176 positions** from the comprehensive *Basic Endings* curriculum, meticulously engineered to **Standard A AST compliance**:
- **Strict AST Variation Trees**: All alternate lines, defenses, and refutations parsed into navigable tree branches (`node.add_variation()`).
- **Zero Naked Moves in Comments**: Move commentary uses descriptive chess mechanics and square notation; no bare SAN moves in prose.
- **Visual Annotations**: Key pieces and target squares highlighted with `[%csl]` markers.
- **Objective Voice**: Strictly neutral third-person instructional phrasing throughout.

---

## Database Structure

### Master Database
- `Basic_Endings_For_Beginners.pgn`: The complete unified curriculum containing all 176 ending positions.

### Thematic Modules (`modules/`)
1. `01_Elementary_Checkmates.pgn` (Positions 1–4): Mate with queen, rook, two bishops, bishop & knight.
2. `02_Pawn_Endgames.pgn` (Positions 5–15): Key squares, opposition, triangulation, passed pawn mechanics.
3. `03_Knight_Endgames.pgn` (Positions 16–36): Knight vs. pawns, knight and pawn vs. knight/bishop, fortress creation.
4. `04_Bishop_Endgames.pgn` (Positions 37–67): Same-colored and opposite-colored bishops, zugzwang, wrong bishop draws.
5. `05_Rook_Endgames.pgn` (Positions 68–128): Lucena bridge, Philidor defense, active rook play, Vancura defense.
6. `06_Queen_Endgames.pgn` (Positions 129–176): Queen vs. pawn on 7th rank, queen and pawn vs. queen, perpetual checks.
