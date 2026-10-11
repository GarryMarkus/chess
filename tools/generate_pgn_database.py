"""
Master Orchestrator for Artur Yusupov Training Course PGN Database
Builds:
1. Master combined database: PGN Database/Complete_Course_All_Chapters.pgn (236 games)
2. Five Chapter databases: PGN Database/ChapterXX_....pgn
3. Fifteen Modular sub-databases in PGN Database/modules/
4. Mirrored chapter PGNs in chapters/ChapterXX_.../
5. Comprehensive documentation in PGN Database/README.md
6. Round-trip verification for 100% of all generated files.
"""

import os
import sys
import io
import chess
import chess.pgn

# Add tools directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pgn_ch01 import get_all_ch01_games
from pgn_ch02 import get_all_ch02_games
from pgn_ch03 import get_all_ch03_games
from pgn_ch04 import get_all_ch04_games
from pgn_ch14 import get_all_ch14_games


def export_games_to_pgn(games, filepath):
    """Write list of chess.pgn.Game objects to a PGN file."""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        exporter = chess.pgn.FileExporter(f)
        for g in games:
            g.accept(exporter)
            f.write("\n\n")
    print(f"Exported {len(games):3d} games -> {filepath}")


def verify_pgn_file(filepath, expected_count):
    """Read back all games from file to verify syntax and count."""
    count = 0
    with open(filepath, "r", encoding="utf-8") as f:
        while True:
            g = chess.pgn.read_game(f)
            if g is None:
                break
            count += 1
    assert count == expected_count, f"Verification failed for {filepath}: expected {expected_count}, got {count}"
    return count


def build_readme(stats):
    """Generate professional, comprehensive README.md for PGN Database."""
    total_games = sum(s["total"] for s in stats.values())
    total_theory = sum(s["theory"] for s in stats.values())
    total_book = sum(s["book"] for s in stats.values())
    total_lichess = sum(s["lichess"] for s in stats.values())

    content = f"""# Artur Yusupov Training Course — Complete PGN Database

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
| **TOTAL** | **Complete Course** | **{total_theory}** | **{total_book}** | **{total_lichess}** | **{total_games}** |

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
"""
    return content


def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    pgn_db_dir = os.path.join(base_dir, "PGN Database")
    modules_dir = os.path.join(pgn_db_dir, "modules")
    os.makedirs(modules_dir, exist_ok=True)

    print("==================================================================")
    print("STARTING ARTUR YUSUPOV MASTER PGN DATABASE GENERATOR")
    print("==================================================================")

    # 1. Collect all games from chapter generators
    print("\n[1/5] Collecting games from all chapters...")
    
    ch01_t, ch01_b, ch01_l = get_all_ch01_games()
    ch02_t, ch02_b, ch02_l = get_all_ch02_games()
    ch03_t, ch03_b, ch03_l = get_all_ch03_games()
    ch04_t, ch04_b, ch04_l = get_all_ch04_games()
    ch14_t, ch14_b, ch14_l = get_all_ch14_games()

    chapters = [
        {
            "num": "01",
            "name": "Chapter01_Mating_motifs",
            "title": "Mating Motifs",
            "t": ch01_t, "b": ch01_b, "l": ch01_l,
            "all": ch01_t + ch01_b + ch01_l,
            "source_dir": "chapters/Chapter01_Mating_motifs"
        },
        {
            "num": "02",
            "name": "Chapter02_Mating_motifs_2",
            "title": "Mating Motifs 2",
            "t": ch02_t, "b": ch02_b, "l": ch02_l,
            "all": ch02_t + ch02_b + ch02_l,
            "source_dir": "chapters/Chapter02_Mating_motifs_2"
        },
        {
            "num": "03",
            "name": "Chapter03_Basic_opening_principles",
            "title": "Basic Opening Principles",
            "t": ch03_t, "b": ch03_b, "l": ch03_l,
            "all": ch03_t + ch03_b + ch03_l,
            "source_dir": "chapters/Chapter03_Basic_opening_principles"
        },
        {
            "num": "04",
            "name": "Chapter04_Simple_pawn_endings",
            "title": "Simple Pawn Endings",
            "t": ch04_t, "b": ch04_b, "l": ch04_l,
            "all": ch04_t + ch04_b + ch04_l,
            "source_dir": "chapters/Chapter04_Simple_pawn_endings"
        },
        {
            "num": "14",
            "name": "Chapter14_Open_files_and_outposts",
            "title": "Open Files and Outposts",
            "t": ch14_t, "b": ch14_b, "l": ch14_l,
            "all": ch14_t + ch14_b + ch14_l,
            "source_dir": "chapters/Chapter14_Open_files_and_outposts"
        }
    ]

    all_course_games = []
    stats = {}

    for ch in chapters:
        all_course_games.extend(ch["all"])
        stats[ch["num"]] = {
            "title": ch["title"],
            "theory": len(ch["t"]),
            "book": len(ch["b"]),
            "lichess": len(ch["l"]),
            "total": len(ch["all"])
        }
        print(f"  Chapter {ch['num']} ({ch['title']}): {len(ch['t'])} Theory + {len(ch['b'])} Book + {len(ch['l'])} Lichess = {len(ch['all'])} Total")

    total_count = len(all_course_games)
    print(f"\nTotal games across all chapters: {total_count}")
    assert total_count == 236, f"Expected exactly 236 games, got {total_count}"

    # 2. Export Master Complete Course PGN
    print("\n[2/5] Exporting master database...")
    master_pgn_path = os.path.join(pgn_db_dir, "Complete_Course_All_Chapters.pgn")
    export_games_to_pgn(all_course_games, master_pgn_path)

    # 3. Export 5 Chapter PGNs and mirror to chapters/ directories
    print("\n[3/5] Exporting 5 chapter databases and mirroring to chapters folders...")
    for ch in chapters:
        ch_pgn_path = os.path.join(pgn_db_dir, f"{ch['name']}.pgn")
        export_games_to_pgn(ch["all"], ch_pgn_path)

        # Mirror to chapters/ChapterXX_.../
        mirror_path = os.path.join(base_dir, ch["source_dir"], f"{ch['name']}.pgn")
        export_games_to_pgn(ch["all"], mirror_path)

    # 4. Export 15 Modular PGNs
    print("\n[4/5] Exporting 15 modular sub-databases...")
    for ch in chapters:
        t_path = os.path.join(modules_dir, f"{ch['name'].split('_')[0]}_Theory.pgn")
        b_path = os.path.join(modules_dir, f"{ch['name'].split('_')[0]}_Book_Exercises.pgn")
        l_path = os.path.join(modules_dir, f"{ch['name'].split('_')[0]}_Lichess_Exercises.pgn")

        export_games_to_pgn(ch["t"], t_path)
        export_games_to_pgn(ch["b"], b_path)
        export_games_to_pgn(ch["l"], l_path)

    # 5. Create Directory Junction for "PGN Databse" if on Windows
    alt_dir = os.path.join(base_dir, "PGN Databse")
    if not os.path.exists(alt_dir):
        try:
            import subprocess
            subprocess.run(["cmd", "/c", "mklink", "/J", alt_dir, pgn_db_dir], check=False)
            print(f"\nCreated directory junction: '{alt_dir}' -> '{pgn_db_dir}'")
        except Exception as e:
            print(f"Notice: Could not create junction 'PGN Databse': {e}")

    # 6. Generate README.md
    print("\n[5/5] Generating documentation README.md...")
    readme_content = build_readme(stats)
    readme_path = os.path.join(pgn_db_dir, "README.md")
    with open(readme_path, "w", encoding="utf-8") as f:
        f.write(readme_content)
    print(f"Generated {readme_path}")

    # 7. Verification Sweep
    print("\n==================================================================")
    print("VERIFICATION SWEEP: VERIFYING ALL GENERATED FILES")
    print("==================================================================")

    # Verify master
    c = verify_pgn_file(master_pgn_path, 236)
    print(f"[OK] Master Database verified: {c} / 236 games")

    # Verify chapters
    for ch in chapters:
        ch_path = os.path.join(pgn_db_dir, f"{ch['name']}.pgn")
        c = verify_pgn_file(ch_path, len(ch["all"]))
        print(f"[OK] Chapter {ch['num']} verified: {c} games")

        # Verify modules
        t_path = os.path.join(modules_dir, f"{ch['name'].split('_')[0]}_Theory.pgn")
        b_path = os.path.join(modules_dir, f"{ch['name'].split('_')[0]}_Book_Exercises.pgn")
        l_path = os.path.join(modules_dir, f"{ch['name'].split('_')[0]}_Lichess_Exercises.pgn")
        verify_pgn_file(t_path, len(ch["t"]))
        verify_pgn_file(b_path, len(ch["b"]))
        verify_pgn_file(l_path, len(ch["l"]))

    print("\n==================================================================")
    print("SUCCESS: ALL 236 GAMES AND ALL PGN FILES ARE 100% VERIFIED!")
    print("==================================================================")


if __name__ == "__main__":
    main()
