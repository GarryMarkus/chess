# The London System: Complete PGN Database

**Repertoire**: The London System (`1.d4 d5 2.Bf4` / `1.d4 Nf6 2.Bf4`)  
**Course Slug**: `lakdawala_london_system`  

---

## 📊 Course Overview & Chapter Breakdown

| Chapter | Title | Repertoire Tree | Model Games | Checkpoints & Drills | Total Games | Status |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **01** | 1...d5 with an Early ...e6 | 1 | 10 | 32 (8 Book + 24 Lichess) | **43** | **Complete** |

---

## 📁 Database Organization

```
PGN Database/lakdawala_london_system/
│
├── Chapter01_1_d5_with_early_e6.pgn          # Master Chapter Database (43 Games)
│
└── modules/
    ├── Chapter01_Repertoire_Tree.pgn        # Full repertoire move tree starting Move 1
    ├── Chapter01_Model_Games.pgn            # 10 Illustrative grandmaster games
    └── Chapter01_Exercises.pgn              # 32 Interactive training exercises (8 book + 24 lichess)
```

---

## 🎯 PGN Engineering Specifications

- **Zero Moves in Comments (Rule A)**: Every alternative move, sideline, tactical threat, or refutation is encoded as an interactive playable variation (`add_variation()`). No moves are trapped as inert text in `{ ... }`.
- **Move 1 Starting Point (Rule B)**: All games and opening trees start from standard initial board FEN (`chess.STARTING_FEN`).
- **Theory + Practice in One File (Rule C)**: Complete self-contained coaching material with topic intros, key move notes, and end-of-game takeaways.
- **Resignation Lines**: Games stop at the official resignation move; winning tactical refutations branch as clickable sibling variations.
- **Visual Annotations (Rule D)**: Standardized color square lights (`[%csl ...]`) and color arrows (`[%cal ...]`) compatible with ChessBase and Lichess.
- **Anonymity & Objective Voice (Rule E)**: All games tagged with `[Annotator "Chess Analysis"]`; zero external book branding; instructional text phrased in third-person analytical voice. If the author was a player, their name is replaced with `"White"` or `"Black"` in headers.
- **Automated Validation (Rule F & G)**: Verified with `docs/validate_pgn.py` for 100% legal moves, zero hidden comments, and clean UTF-8.

---

### Change Log
- 2026-10-20: PGN standards added
