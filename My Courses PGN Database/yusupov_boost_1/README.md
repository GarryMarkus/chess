# Boost Your Chess 1: The Fundamentals — Complete PGN Database

A tournament-grade, master-verified digital PGN database containing all theory concepts, coach's notes, variations, book exercises, and Lichess tactical drills from *Boost Your Chess 1: The Fundamentals*.

---

## 📊 Database Overview & Statistics

| Chapter | Title | Theory | Book Exercises | Lichess Exercises | Total Games | Status |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **01** | The Windmill | 4 | 12 | 24 | **40** | **Complete** |
| **02** | Pawn Weaknesses | 6 | 12 | 24 | **42** | **Complete** |
| **TOTAL** | **Active Chapters** | **10** | **24** | **48** | **82** | **In Progress** |

---

## 📁 Directory Structure

```
My Courses PGN Database/yusupov_boost_1/
│
├── Chapter01_The_windmill.pgn            # Chapter 1 Master Database (40 games)
├── Chapter02_Pawn_weaknesses.pgn         # Chapter 2 Master Database (42 games)
│
├── modules/                              # Focused modular sub-databases
│   ├── Chapter01_Theory.pgn, Chapter02_Theory.pgn
│   ├── Chapter01_Book_Exercises.pgn, Chapter02_Book_Exercises.pgn
│   └── Chapter01_Lichess_Exercises.pgn, Chapter02_Lichess_Exercises.pgn
│
└── README.md                             # Curriculum documentation guide
```

---

## 🎯 Chapter 01: The Windmill — Content Summary

### 1. Theory & Master Games (`modules/Chapter01_Theory.pgn`)
1. **Round 1.01**: C. Torre – Em. Lasker, Moscow 1925 (The classic queen sacrifice `1.Bf6!!` setting up the windmill)
2. **Round 1.02**: V. Smyslov – M. Euwe, Zurich Candidates 1953 (Deflecting sacrifice `1.Bxe5!` leading directly to checkmate)
3. **Round 1.03**: N.N. – W. Steinitz, London 1869 (Spectacular queen sacrifice `1...Qh4!!` and coordinated bishop-rook mating net)
4. **Round 1.04**: O. Duras – R. Spielmann, Bad Pistyan 1912 (Forcing bishop-rook battery setup with the elegant unpin `6.Qg3!!`)

### 2. Book Exercises (`modules/Chapter01_Book_Exercises.pgn`)
- **Ex 1-01** (★): Kreichik – Laitgeb, Vienna 1951 (`1.Qxg5!!` windmill sweep winning the queen)
- **Ex 1-02** (★★): L. Schmid – Muth, 1950 (`1.Qxf6+!!` multi-capture windmill ending with `9.Bf7+!!`)
- **Ex 1-03** (★★): A. Beni – Schwarzbach, Austria 1969 (`1.Qh3!!` queen deflection opening the long diagonals)
- **Ex 1-04** (★★): G. Antunac – R. Hübner, Dresden 1969 (`1.Rc7!!` 7th rank rook invasion and discovered checks)
- **Ex 1-05** (★): F. Dos Santos – M. Ginzburg, San Rafael 1992 (`1...Re2!` reverse windmill on the 2nd rank)
- **Ex 1-06** (★★): B. Verlinsky – I. Rabinovich, Leningrad 1925 (`1.Qxc7+!` queen sacrifice followed by skewer and fork)
- **Ex 1-07** (★★): Afanasjev – Koshelev, USSR 1968 (`1...Qxh5!!` queen sacrifice with a 13-move rook sweep)
- **Ex 1-08** (★★★): M. Taimanov – N.N., Simultaneous 1964 (`1.Rxg7+!` followed by deflection `2.Bxe5!` and `3.Rf8+!`)
- **Ex 1-09** (★★): B. Malich – Litkiewicz, East Germany 1967 (`1.Rxf7!` unleashing the e7 battery)
- **Ex 1-10** (★★): I. Boleslavsky – A. Ufimtsev, Omsk 1944 (`1...Rxg2+!` and `2...Nd2!` destroying the castled king)
- **Ex 1-11** (★★): L. Topko, 1966 (`1.Bb2!` constructing the battery and forcing zugzwang with `4.Ka2`)
- **Ex 1-12** (★★): V. Faibisovich – K. Lerner, Alma Ata 1971 (`1.Bxf6!` saving the draw via perpetual check windmill)

### 3. Lichess Tactical Exercises (`modules/Chapter01_Lichess_Exercises.pgn`)
24 curated tactical puzzles specifically selected for discovered checks, discovered attacks, double checks, attraction, and deflection sacrifices. Rated from 551 to 2705 Elo, strictly sorted ascending by difficulty.

---

## 🛠️ Verification & Compliance Standards
- **Zero Moves in Comments**: 100% of moves, sidelines, candidate refutations, and resignation variations are encoded as playable, interactive PGN branches (`add_variation()`).
- **Standardized Tags**: All games feature `[Annotator "Chess Analysis"]`, accurate FENs, setup tags, and difficulty metadata.
- **Visual Board Coaching**: Augmented with native ChessBase/Lichess color square highlights (`[%csl]`) and attack arrows (`[%cal]`).

---

### Change Log
- 2026-10-20: PGN standards added
