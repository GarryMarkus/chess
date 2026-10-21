# Master PGN Database Directory

Welcome to the central repository for all tournament-grade, master-verified digital PGN databases across all courses and opening repertoires.

Every database in this repository is engineered to the highest competitive standards:
- **Zero Moves in Comments (Rule A)**: 100% of moves, sidelines, candidate refutations, and resignation lines are encoded as playable, clickable moves (`add_variation()`). No moves are trapped as static text inside comments `{ ... }`.
- **Move 1 Starting Fidelity (Rule B)**: Every demonstrated game starts from Move 1 wherever full scores exist anywhere in the source literature or index. FEN is used only for diagram-only positions and exercises, with `{ Position given as a starting diagram. }` in the root comment.
- **Theory + Practice in One File (Rule C)**: Complete self-contained coaching material with topic intros, key move notes, and end-of-game takeaways. Exercises include task statements in the root comment before solution moves.
- **Visual Coaching Annotations (Rule D)**: Standardized color square highlights (`[%csl ...]`) and directional attack arrows (`[%cal ...]`) following the Green (plan), Red (threat), Yellow (support), Blue (extra) color convention.
- **Anonymity & Objective Voice (Rule E)**: All games tagged strictly with `[Annotator "Chess Analysis"]`; zero external book branding; instructional text phrased in third-person analytical voice. If the author was a player, their name is replaced with `"White"` or `"Black"` in headers.
- **Automated Validation (Rule F & G)**: All files verified with `docs/validate_pgn.py` for 100% legal moves, zero hidden comments, and clean UTF-8.

---

## 📚 Course Directory & Collections

```
PGN Database/
│
├── yusupov_fundamentals_1/          # Chess Fundamentals: The Training Course
│   ├── Complete_Course_All_Chapters.pgn
│   ├── Chapter01_Mating_motifs.pgn ... Chapter14_Open_files_and_outposts.pgn
│   ├── modules/                     # 33 Modular PGNs (Theory, Book Exercises, Lichess)
│   └── README.md                    # Detailed Course Curriculum Guide
│
├── yusupov_boost_1/                 # Boost Your Chess 1: The Fundamentals
│   ├── Chapter01_The_windmill.pgn   # Chapter 1 Master PGN (40 games)
│   ├── modules/                     # Modular PGNs (Theory, Book Exercises, Lichess)
│   └── README.md                    # Course Curriculum Guide
│
├── lakdawala_1_d6/                  # 1 d6 Universal Opening Repertoire for Black
│   ├── Chapter01_The_Default_Variation.pgn
│   ├── modules/
│   │   ├── Chapter01_Repertoire_Tree.pgn
│   │   ├── Chapter01_Model_Games.pgn
│   │   └── Chapter01_Exercises.pgn
│   └── README.md                    # 1 d6 Opening Repertoire Guide
│
└── lakdawala_london_system/         # London System Opening Repertoire for White
    └── README.md                    # London System Repertoire Guide
```

---

## 📊 Summary by Course

| Course Identifier | Title | Type | Chapters | Total Games | Status |
| :--- | :--- | :---: | :---: | :---: | :---: |
| [`yusupov_fundamentals_1`](file:///c:/Users/prems/OneDrive/Desktop/projects/my%20courses/PGN%20Database/yusupov_fundamentals_1/) | Chess Fundamentals: The Training Course | Tactics / Strategy | 11 | **503** | **Active & Complete** |
| [`yusupov_boost_1`](file:///c:/Users/prems/OneDrive/Desktop/projects/my%20courses/PGN%20Database/yusupov_boost_1/) | Boost Your Chess 1: The Fundamentals | Tactics / Strategy | 1 | **40** | **In Progress (Ch 1 Done)** |
| [`lakdawala_1_d6`](file:///c:/Users/prems/OneDrive/Desktop/projects/my%20courses/PGN%20Database/lakdawala_1_d6/) | 1 d6 Universal Opening Repertoire for Black | Black Opening Repertoire | 1 | **40** | **In Progress (Ch 1 Done)** |
| [`lakdawala_london_system`](file:///c:/Users/prems/OneDrive/Desktop/projects/my%20courses/PGN%20Database/lakdawala_london_system/) | London System Opening Repertoire for White | White Opening Repertoire | 0 | **0** | **Pending** |

---

## 💻 How to Use in ChessBase & Lichess

### ChessBase / Fritz
1. Open ChessBase (`File -> Open -> Database`).
2. Navigate to `PGN Database/<course_slug>/` (e.g. `PGN Database/yusupov_fundamentals_1/` or `PGN Database/lakdawala_1_d6/`).
3. Select any `.pgn` file. ChessBase will automatically index all games and display notation with interactive sidelines and color arrows.

### Lichess Study Import
1. Navigate to [lichess.org/study](https://lichess.org/study) and click **Create Study**.
2. Select **Import PGN** and upload either the chapter master PGN or modular files from `modules/`.
3. All interactive variations, author Q&A commentary, and board arrows render natively on the Lichess board.

---

### Change Log
- 2026-10-20: PGN standards added
