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
| **05** | Double Check | 10 | 12 | 24 | **46** |
| **06** | The Value of the Pieces | 8 | 12 | 24 | **44** |
| **07** | The Discovered Attack | 10 | 12 | 24 | **46** |
| **08** | Centralizing the Pieces | 8 | 12 | 24 | **44** |
| **09** | Mate in Two Moves | 8 | 12 | 24 | **44** |
| **10** | The Opposition | 7 | 12 | 24 | **43** |
| **14** | Open Files and Outposts | 9 | 12 | 24 | **45** |
| **TOTAL** | **Complete Course** | **107** | **132** | **264** | **503** |

---

## 📁 Directory Structure

```
PGN Database/
│
├── Complete_Course_All_Chapters.pgn      # Master Database: All games in curriculum order
│
├── Chapter01_Mating_motifs.pgn           # Chapter 1 (49 games)
├── Chapter02_Mating_motifs_2.pgn         # Chapter 2 (51 games)
├── Chapter03_Basic_opening_principles.pgn # Chapter 3 (45 games)
├── Chapter04_Simple_pawn_endings.pgn     # Chapter 4 (46 games)
├── Chapter05_Double_check.pgn            # Chapter 5 (46 games)
├── Chapter06_The_value_of_the_pieces.pgn # Chapter 6 (44 games)
├── Chapter07_The_discovered_attack.pgn   # Chapter 7 (46 games)
├── Chapter08_Centralizing_the_pieces.pgn # Chapter 8 (44 games)
├── Chapter09_Mate_in_two_moves.pgn       # Chapter 9 (44 games)
├── Chapter10_The_opposition.pgn          # Chapter 10 (43 games)
├── Chapter14_Open_files_and_outposts.pgn # Chapter 14 (45 games)
│
├── modules/                              # Focused modular sub-databases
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
│   ├── Chapter05_Theory.pgn
│   ├── Chapter05_Book_Exercises.pgn
│   ├── Chapter05_Lichess_Exercises.pgn
│   ├── Chapter06_Theory.pgn
│   ├── Chapter06_Book_Exercises.pgn
│   ├── Chapter06_Lichess_Exercises.pgn
│   ├── Chapter07_Theory.pgn
│   ├── Chapter07_Book_Exercises.pgn
│   ├── Chapter07_Lichess_Exercises.pgn
│   ├── Chapter08_Theory.pgn
│   ├── Chapter08_Book_Exercises.pgn
│   ├── Chapter08_Lichess_Exercises.pgn
│   ├── Chapter09_Theory.pgn
│   ├── Chapter09_Book_Exercises.pgn
│   ├── Chapter09_Lichess_Exercises.pgn
│   ├── Chapter10_Theory.pgn
│   ├── Chapter10_Book_Exercises.pgn
│   ├── Chapter10_Lichess_Exercises.pgn
│   ├── Chapter14_Theory.pgn
│   ├── Chapter14_Book_Exercises.pgn
│   └── Chapter14_Lichess_Exercises.pgn
│
└── README.md                             # This documentation guide
```

---

## 🎯 Interactive Move Integrity & PGN Construction Standards

To guarantee that every position and line can be clicked and replayed on the interactive board in ChessBase, Lichess, Fritz, and mobile readers:

1. **Strict Move-Level Interactivity (Zero Moves in Comments)**:
   - Every move, alternative defense, counter-attack, refutation, or candidate line discussed by the author is encoded as an actual PGN move or Recursive Annotation Variation (RAV — in parentheses `(...)`).
   - Moves are **NEVER** placed as raw text inside curly brace comments `Ellipsis`. In chess GUIs like ChessBase, text comments cannot be clicked or replayed on the board.
2. **Author Discussion Starting Rule**:
   - Games where the author discusses the opening principles from move 1 (e.g. Chapter 03's Meek vs Morphy) start from the initial board position (Move 1). The opening moves are actual playable moves in the mainline, not static text in a header comment.
   - Games or puzzles starting from a specific tactical diagram or endgame start with the exact diagram FEN (`[SetUp "1"] [FEN "..."]`).
3. **Resignation Lines & Branching**:
   - When a game ends in resignation, the mainline terminates at that move with the official result (`1-0` or `0-1`).
   - All variations explaining why the player resigned (e.g., mating combinations or winning material) branch as clickable sibling variations directly under the final played move.
4. **Source Verification (`resources/pgn`)**:
   - Raw source PGNs in `resources/pgn/` are rigorously verified before incorporation to ensure flattened comment variations are re-expanded into interactive PGN trees.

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

### Chapter 05: Double Check (46 Games)
- **Theory (5.01 – 5.10):** Mate by double check, king displacement, tactical deflection, unmasking batteries, Reti – Tartakower, and Dreev – Yusupov.
- **Book Exercises (5.11 – 5.22):** 12 double-check tactical exercises from Yusupov's textbook with scoring and full refutations.
- **Lichess Exercises (5.51 – 5.74):** 24 curated double check tactical puzzles graded 994 to 2577 Elo.

### Chapter 06: The Value of the Pieces (44 Games)
- **Theory (6.01 – 6.08):** Relative strength of pieces vs static values, piece mobility, trapping pieces, bad bishop vs active knight, Horwitz, Tarrasch – Thorold, and Capablanca – Marshall.
- **Book Exercises (6.09 – 6.20):** 12 tactical exercises focusing on piece values, winning material, trapped pieces, and tactical refutations.
- **Lichess Exercises (6.51 – 6.74):** 24 curated piece value, trapped piece, and material conversion puzzles graded 846 to 2551 Elo.

### Chapter 07: The Discovered Attack (46 Games)
- **Theory (7.01 – 7.10):** Line opening, intermediate checks, unmasking heavy batteries, decoy sacrifices into discovered checks, pawn clearances, and double threats. Features classic encounters: Karff – Graf-Stivenson, Zukertort – Blackburne, and S. Reshevsky – R. Byrne.
- **Book Exercises (7.11 – 7.22):** 12 discovered attack tactical exercises from Yusupov's textbook with scoring and full refutations.
- **Lichess Exercises (7.51 – 7.74):** 24 curated discovered attack tactical puzzles graded 887 to 2762 Elo.

### Chapter 09: Mate in Two Moves (44 Games)
- **Theory (9.01 – 9.08):** Calculating short variations with maximum depth and precision, discovering opponent's candidate replies, complete zugzwang, cornering the king, Loyd, Abbott, Afek, Gurvitch, Chepizhny, and Lokker.
- **Book Exercises (9.09 – 9.20):** 12 mate-in-two tactical exercises from Yusupov's textbook with scoring and full refutations.
- **Lichess Exercises (9.51 – 9.74):** 24 curated mate-in-two tactical puzzles graded 538 to 2319 Elo.

### Chapter 10: The Opposition (43 Games)
- **Theory (10.01 – 10.07):** Reserve tempi, flanking manoeuvres, horizontal opposition, Capablanca's distant opposition study (1921), Neustadtl's horizontal distant opposition (1890), and comprehensive corresponding squares.
- **Book Exercises (10.08 – 10.19):** 12 king-and-pawn endgame studies by Moravec, Mattison, Dritina, Yates – Tartakower, Ban, Cohn, and Salvioli.
- **Lichess Exercises (10.51 – 10.74):** 24 pure king-and-pawn endgame puzzles graded 507 to 2562 Elo.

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
