# Artur Yusupov Training Course — Complete PGN Database

A tournament-grade, master-verified digital PGN database containing all theory concepts, coach's notes, variations, book exercises, and Lichess tactical drills from **Artur Yusupov's Award-Winning Training Course** (*Build Up Your Chess: The Fundamentals*).

---

## 📊 Database Overview & Statistics

| Chapter | Title | Theory | Book Exercises | Lichess Exercises | Total Games |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **01** | Mating Motifs | 13 | 12 | 24 | **49** |
| **02** | Mating Motifs 2 | 15 | 12 | 24 | **51** |
| **03** | Basic Opening Principles | 9 | 12 | 24 | **45** |
| **04** | Simple Pawn Endings | 10 | 12 | 24 | **46** |
| **14** | Open Files and Outposts | 9 | 12 | 24 | **45** |
| **TOTAL** | **Complete Course** | **56** | **60** | **120** | **236** |

---

## 📁 Directory Structure

```
PGN Database/
│
├── Complete_Course_All_Chapters.pgn      # Master Database: All 236 games in curriculum order
│
├── Chapter01_Mating_motifs.pgn           # Chapter 1 (49 games)
├── Chapter02_Mating_motifs_2.pgn         # Chapter 2 (51 games)
├── Chapter03_Basic_opening_principles.pgn # Chapter 3 (45 games)
├── Chapter04_Simple_pawn_endings.pgn     # Chapter 4 (46 games)
├── Chapter14_Open_files_and_outposts.pgn # Chapter 14 (45 games)
│
├── modules/                              # 15 Focused modular sub-databases
│   ├── Chapter01_Theory.pgn
│   ├── Chapter01_Book_Exercises.pgn
│   ├── Chapter01_Lichess_Exercises.pgn
│   ├── Chapter02_Theory.pgn
│   ├── Chapter02_Book_Exercises.pgn
│   ├── Chapter02_Lichess_Exercises.pgn
│   ├── Chapter03_Theory.pgn
│   ├── Chapter03_Book_Exercises.pgn
│   ├── Chapter03_Lichess_Exercises.pgn
│   ├── Chapter04_Theory.pgn
│   ├── Chapter04_Book_Exercises.pgn
│   ├── Chapter04_Lichess_Exercises.pgn
│   ├── Chapter14_Theory.pgn
│   ├── Chapter14_Book_Exercises.pgn
│   └── Chapter14_Lichess_Exercises.pgn
│
└── README.md                             # This documentation guide
```

> **Note:** A directory junction `PGN Databse` is also provided to ensure compatibility with alternative path spellings.

---

## 🎨 Visual Board Arrows & Color Conventions

All games and studies are enriched with standard ChessBase/Lichess graphical annotation codes:
- **`[%csl ...]` (Color Square Lights):** Highlights critical squares.
  - 🟩 **Green (`G`):** Key outpost squares, safe king zones, defending pieces, optimal paths.
  - 🟥 **Red (`R`):** Tactical weaknesses, attacked pieces, king vulnerabilities, blunder squares.
  - 🟨 **Yellow (`Y`):** Tactical pivot points, candidate squares, discovered targets.
  - 🟦 **Blue (`B`):** Long-term strategic levers, files, backward pawns.
- **`[%cal ...]` (Color Arrows):** Indicates attack paths, piece maneuvers, pins, and pawn pushes.
  - 🟩 **Green (`G`):** Thematic moves, master maneuvers, winning batteries.
  - 🟥 **Red (`R`):** Direct tactical threats, mating rays, sacrifice directions.

---

## 💻 How to Use in Popular Chess Software

### 1. Lichess (Interactive Study)
1. Navigate to [lichess.org/study](https://lichess.org/study).
2. Click **Create Study**.
3. Under the study settings, select **Import PGN** and choose either:
   - `Complete_Course_All_Chapters.pgn` (import up to 64 chapters per study).
   - Any individual `ChapterXX_....pgn` or modular `.pgn` file.
4. Lichess will automatically parse all variations, comments, NAG glyphs (`!`, `?`, `!!`), and render the colored arrows directly on the board!

### 2. ChessBase / Fritz
1. Open ChessBase (`File -> Open -> Database`).
2. Select `Complete_Course_All_Chapters.pgn`.
3. ChessBase automatically indexes the database by Round, Players, Year, and ECO.
4. All visual arrows, commentary, and sidelines render in native ChessBase notation panes.

### 3. Chess.com (Analysis & Classroom)
1. Go to [chess.com/analysis](https://chess.com/analysis).
2. Click **Load PGN**, paste the text or upload the file.
3. Use the interactive move tree to explore all branches and coach's notes.

### 4. Scid vs. PC / ChessX / En Passant (Free Desktop Tools)
- Open the `.pgn` file directly. You can create a native Scid database (`.si4`) for ultra-fast filtering by theme or player.

### 5. Mobile (Chess-P.G.N., DroidFish, SmallFish, Chess Coach)
- Transfer the `.pgn` files via cloud or USB to review exercises on iOS/Android devices during travel.

---

## 📖 Chapter Curricula & Key Themes

### Chapter 01: Mating Motifs (49 Games)
- **Theory (1.01 – 1.13):** Back-rank mate, corridor mate, smothering, Anastasia's mate, Arabian mate, Boden's mate, Damiano's mate.
- **Book Exercises (1.14 – 1.25):** 12 tactical exercises from Yusupov's textbook with scoring and full refutations.
- **Lichess Exercises (1.51 – 1.74):** 24 curated mating puzzles graded 600 to 2200 Elo.

### Chapter 02: Mating Motifs 2 (51 Games)
- **Theory (2.01 – 2.15):** Legal's mate, dynamic unpinning, Greco's mate, Lolli's mate, Pillsbury's mate, hook mate, Morphy's bishop mate.
- **Book Exercises (2.16 – 2.27):** 12 multi-step sacrificial mating combinations.
- **Lichess Exercises (2.51 – 2.74):** 24 mating combination puzzles.

### Chapter 03: Basic Opening Principles (45 Games)
- **Theory (3.01 – 3.09):** The three pillars: time (rapid development), space (fighting for the center), and king safety. A. Meek – P. Morphy and S. Buecker – A. Yusupov.
- **Book Exercises (3.10 – 3.21):** Punishing early queen wanders, uncastled kings, and flank adventures. Includes the immortal Opera Game (Morphy – Allies).
- **Lichess Exercises (3.51 – 3.74):** 24 tactical opening punishment puzzles.

### Chapter 04: Simple Pawn Endings (46 Games)
- **Theory (4.01 – 4.10):** Key squares, direct/distant opposition, outflanking, rook pawn drawing zones, reserve tempi, rule of the square, and Bianchetti's deflection study.
- **Book Exercises (4.11 – 4.22):** 12 king-and-pawn endgame studies by Grigoriev, Prokes, and Yusupov.
- **Lichess Exercises (4.51 – 4.74):** 24 precision pawn endgame puzzles.

### Chapter 14: Open Files and Outposts (45 Games)
- **Theory (14.01 – 14.09):** The struggle for the open file, doubling rooks, conquering outpost squares, and Capablanca's invasion of the 2nd rank against Nimzowitsch.
- **Book Exercises (14.10 – 14.21):** 12 positional exercises featuring Karpov, Petrosian, Botvinnik, Geller, and Taimanov.
- **Lichess Exercises (14.51 – 14.74):** 24 open-file infiltration and outpost puzzles.

---

## 🏆 Scoring System for Book Exercises
Each book exercise includes official rating points according to Yusupov's standards:
- **Pass Mark:** ~60% of total chapter points.
- **Good:** ~75% of total chapter points.
- **Excellent:** ~85%+ of total chapter points.

Use the PGN sidelines to check alternative moves and see exact point values awarded or deducted!

---
*Generated by Antigravity AI Engine for Garry Markus & Artur Yusupov Training Systems.*
