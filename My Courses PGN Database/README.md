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
My Courses PGN Database/
│
├── yusupov_fundamentals_1/          # Chess Fundamentals: The Training Course (24 Chapters Complete)
│   ├── Complete_Course_All_Chapters.pgn
│   ├── Chapter01_Mating_motifs.pgn ... Chapter24_Gambits.pgn
│   ├── modules/                     # Modular PGNs (Theory, Book Exercises, Lichess)
│   └── README.md                    # Detailed Course Curriculum Guide
│
├── chernev_logical_chess/           # Logical Chess: Move By Move (Games 01-12 Complete)
│   ├── Logical_Chess_Move_by_Move.pgn # Unified Master Database (All 12 Games Sequentially)
│   └── modules/                     # Modular Single-Game PGNs (Part01_Game01..Part01_Game12)
│
├── giannatos_workbook/              # Everyone's First Chess Workbook (Ch 01-11 Complete)
│   ├── Chapter01_Capturing_free_pieces.pgn ... Chapter11_In_between_move.pgn
│   └── modules/                     # Modular Exercise Sets
│
├── yusupov_boost_1/                 # Boost Your Chess 1: The Fundamentals (Ch 01-02 Complete)
│   ├── Chapter01_The_windmill.pgn, Chapter02_Pawn_weaknesses.pgn
│   ├── modules/                     # Modular PGNs (Theory, Book Exercises, Lichess)
│   └── README.md                    # Course Curriculum Guide
│
├── lakdawala_1_d6/                  # 1 d6 Universal Opening Repertoire for Black (Ch 00-03 Complete)
│   ├── Chapter00_Introduction_and_Format.pgn ... Chapter03_Austrian_Attack_5_Bd3_and_Others.pgn
│   ├── modules/                     # Modular PGNs (Repertoire Tree, Model Games, Exercises)
│   └── README.md                    # 1 d6 Opening Repertoire Guide
│
└── lakdawala_london_system/         # London System Opening Repertoire for White (Ch 00-03 Complete)
    ├── Chapter00_Introduction_and_Blackburne_Attack.pgn ... Chapter03_London_vs_Queens_Indian.pgn
    ├── modules/                     # Modular PGNs (Repertoire Tree, Model Games, Exercises)
    └── README.md                    # London System Repertoire Guide
```

---

## 📊 Summary by Course

| Course Identifier | Title | Type | Chapters | Total Games | Status |
| :--- | :--- | :---: | :---: | :---: | :---: |
| [`yusupov_fundamentals_1`](yusupov_fundamentals_1/) | Chess Fundamentals: The Training Course | Tactics / Strategy | 24 | **1,079** | **Active & Complete** |
| [`chernev_logical_chess`](chernev_logical_chess/) | Logical Chess: Move By Move | Game Collection | 12 | **12** | **In Progress (Games 01-12 Done)** |
| [`giannatos_workbook`](giannatos_workbook/) | Everyone's First Chess Workbook | Tactics / Workbook | 11 | **132** | **In Progress (Ch 01-11 Done)** |
| [`yusupov_boost_1`](yusupov_boost_1/) | Boost Your Chess 1: The Fundamentals | Tactics / Strategy | 2 | **82** | **In Progress (Ch 1-2 Done)** |
| [`lakdawala_1_d6`](lakdawala_1_d6/) | 1 d6 Universal Opening Repertoire for Black | Black Opening Repertoire | 4 | **158** | **In Progress (Ch 0-3 Done)** |
| [`lakdawala_london_system`](lakdawala_london_system/) | London System Opening Repertoire for White | White Opening Repertoire | 4 | **147** | **In Progress (Ch 0-3 Done)** |

---

## 💻 How to Use in ChessBase & Lichess

### ChessBase / Fritz
1. Open ChessBase (`File -> Open -> Database`).
2. Navigate to `My Courses PGN Database/<course_slug>/` (or `PGN Database/<course_slug>/`).
3. Select any `.pgn` file. ChessBase will automatically index all games and display notation with interactive sidelines and color arrows.

### Lichess Study Import
1. Navigate to [lichess.org/study](https://lichess.org/study) and click **Create Study**.
2. Select **Import PGN** and upload either the chapter master PGN or modular files from `modules/`.
3. All interactive variations, author Q&A commentary, and board arrows render natively on the Lichess board.

---

### Change Log
- 2026-11-21: Configured Two-Tier PGN Database Architecture for chernev_logical_chess with unified master database Logical_Chess_Move_by_Move.pgn
- 2026-10-20: PGN standards added
