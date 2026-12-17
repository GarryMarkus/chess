# Chess Material Generation Algorithm

This document defines the strict, reproducible procedure for generating pristine chess learning materials: LaTeX booklets, puzzle sets, and tournament-grade interactive PGN databases.

---

## 1. REQUEST FORMAT
Whenever requesting a new generation or chapter re-creation, provide the following parameters (see `USAGE.md` for the template). If a parameter is ambiguous, the agent must ask for clarification.

- **Output Type**: `booklet` (theory + games + exercises), `puzzle_set` (exercises only), or `pgn_database` (standalone interactive PGN modules).
- **Chapter/Topic**: e.g., "Mating Motifs", "Basic Opening Principles".
- **Content Source**: Path to source PDF, book text, or reference PGN in `resources/pgn/`. Page ranges if applicable.
- **Source PGN Verification**: Mandatory verification protocol for `resources/pgn/` before any ingestion.
- **Game Starting Position**: Every demonstrated game starts from **Move 1** (initial board) wherever the full score is available anywhere in the source literature. `[SetUp "1"]` and `[FEN "..."]` are used strictly for diagram-only positions (tabiyas, endgame studies, exercises), and these must be explicitly noted in the module notes as "diagram-only positions".
- **Puzzle Source**: Same as content, or a specific CSV/PGN (e.g., Lichess database).
- **Board Image**: Path to the blank board PNG (e.g., `assets/yellow.png`).
- **Pieces Folder**: Path to the piece PNGs (e.g., `assets/pieces/`).
- **Formatting Options**: Read from `config.json` (font_size, margins, exercises_per_page).

---

## 2. PIPELINE & WORKFLOW

Creating or updating a module follows this strict six-phase workflow (Steps A through F) so that LaTeX booklets and interactive PGN databases are generated as a unified, synchronized curriculum:

### Step A: Source Inventory & Coverage Check
- Read the matching source chapter in the reference literature and module outline.
- Catalog every element into `coverage_checklist.md`: every theory concept, game, diagram, exercise/puzzle, and theory box before writing any code or formatting.

### Step A.1: Zero Extraneous Moves & Absolute Source Fidelity Invariant
- **Sole Source of Truth**: The original published book in `resources/books/` is the sole and indisputable authority.
- **Prohibition of Synthetic & Engine Sidelines**: Generating scripts, builders, and data extractors are strictly prohibited from synthesizing engine sidelines, computer candidate attempts, or speculative branching variations not explicitly printed by the author in the source text, solutions key, or footnotes.
- **Interactive PGN AST Variation Rule**:
  * Sibling variations (`node.add_variation()`) are permitted **only** if the author explicitly mentions that alternative, candidate try, or refutation in the printed text.
  * If the author provides only a single move sequence in the solution key (e.g. `1.Bxa7 White wins the rook`), the PGN must contain strictly that single mainline with zero variations.
- **Source Citation Obligation**: Every single diagram entry in `diagrams.json` must possess a non-empty `source` citation documenting the exact game, book, or problem origin.
- **Automated Verification Gate**: The declarative builder pipeline (`WorkbookBuilder.verify_source_fidelity`) asserts that any branching variations in PGN are matched by multi-line definitions in `diagrams.json`, failing the build immediately if unauthorized branches or missing source citations are detected.

### Step B: Full Score Collection (Move 1 Rule)
- Collect full game scores from Move 1 for every demonstrated game before writing commentary.
- Check the source PDF thoroughly: inspect the game header, footnotes, appendices, and the back-of-the-book Index of Games.
- If the book only features a mid-game fragment (e.g. starting at move 14) but the full score exists in the literature or game index, obtain the full score and anchor the featured moment with a comment.
- If and only if the source truly presents an isolated diagram without opening moves anywhere, mark it as a "diagram-only position" for FEN initialization.

### Step C: Build the Module Booklet (PDF/LaTeX Pipeline)
*(Existing LaTeX compilation and layout pipeline, preserved intact:)*
1. **Computer Vision FEN Extraction (If from PDF)**:
   - Extract raw high-res board crops using PyMuPDF.
   - Run MSE-based template matching to cluster the 64 squares.
   - Generate `needs_human.md` or a local HTML labeling UI (`label_ui.html`) to classify templates *without guessing*.
   - Reconstruct FEN strings deterministically from labeled templates.
2. **Round-Trip Render Check**:
   - Render validated FENs using `tools/render_boards.py` onto the target custom board image.
   - Draw 4px border and Latin Modern Roman Bold coordinates on the left and bottom margins.
   - Generate `contact_sheet.pdf` to visually verify parity against source crops.
3. **LaTeX Generation & Content Injection**:
   - Inject text, games, and exercises into `templates/booklet.tex` or `templates/puzzle_set.tex`.
   - Convert all engine/UCI solutions to proper SAN format.
   - Escape LaTeX reserved characters (e.g., convert mate `#` to `\#`).
4. **Layout & Compilation Stage**:
   - Execute the unified declarative CLI builder:
     ```bash
     python tools/build_chapter.py --course <course_id> [--part <part_num>] --chapter <chapter_spec> --all
     ```
     (Options: `--part <N>` for multi-section books such as `chernev_logical_chess`, `--tex-only`, `--pgn-only`, and optional `--grayscale` flag for high-contrast B&W editions).
   - Ensure `fill_ratio >= 0.58` on all theory pages, zero overfull boxes, zero orphaned pages, and no vertical gaps exceeding 45pt under `\flushbottom`.
   - Adhere strictly to the Chapter 01 benchmark: 2 diagrams per page (`\theorydiagramscale = 0.86\linewidth`) or 3 diagrams per page (`\theorythreedscale = 0.70\linewidth`); exactly 6 exercises per page across 2 full pages (`\diagramscale = 0.82\linewidth`) in 3x2 grids with `\vspace{0.35cm}`; and a balanced 2-page solutions budget with `multicols{2}` (`\columnsep = 1.2cm`), `\solutioncard`, and publication-grade `booktabs` scoring table (`\arraystretch=1.55`).
   - Maintain 100% textbook source fidelity: purge all synthetic filler, external padding, and third-party Lichess puzzles.
   - **Cover Page Standard**: Keep the cover page clean, containing exclusively the module title (and game/section details where applicable) followed directly by `"Garry Markus"`, with zero book titles, original source author names, series subtitles, or edition labels:
     * For Fundamentals / Workbook courses (`booklet.tex`, `puzzle_set.tex`): `{\Huge \textbf{Chapter XX: Title}\par}\vspace{1.5cm}{\Large Garry Markus\par}`.
     * For Conceptual Section Overviews (`templates/section_intro_booklet.tex`, e.g., `Part01_00_Intro_The_Kingside_Attack`): include strictly `Part XX --- Intro`, conceptual section title, brief scope subtitle, and `{\Large Garry Markus\par}` with zero source book or author references.
     * For Game Collection courses (`chernev_logical_chess` via `templates/game_booklet.tex`): include strictly the sortable Part/Game label (`Part XX --- Game YY`), player matchup (`White vs. Black`), section theme + opening/event metadata (`Section Theme \textbullet\ Opening (ECO) --- City Year`), and `{\Large Garry Markus\par}`. Zero mentions of the source book title (*Logical Chess: Move By Move*) or source author (*Irving Chernev*) anywhere on the cover page, overview, footers, or PGN tags across all modules.
   - **Game Collection 6-Page Budgeting Standard (`chernev_logical_chess`)**:
     * Strict 6-page mathematical budget for annotated game modules:
       - **Page 1 (Title Page)**: Clean minimalist cover via `templates/game_booklet.tex` (`Part XX --- Game YY`, Matchup, Theme \textbullet\ Opening (ECO) --- City Year, `Garry Markus`).
       - **Page 2 (Roman ii)**: `\tableofcontents`, 0.7cm space, and `\section*{Game Overview \& Pedagogical Themes}` featuring a rich introductory paragraph and 5 pedagogical theme bullets.
       - **Page 3 (Arabic 1)**: `\section*{1. Opening & Early Center Contestation}` (Moves 1--7, 2 diagrams: `d001` and `d002`).
       - **Page 4 (Arabic 2)**: `\section*{2. Middle Game Tension & Tactical Prowl}` (Moves 7\dots--12\dots, 2 diagrams: `d003` and `d004`).
       - **Page 5 (Arabic 3)**: `\section*{3. Tactical Breakthrough & Mating Attack}` (Moves 13--19\dots/end, 2 diagrams: `d005`/`d006` and `d007`).
       - **Page 6 (Arabic 4)**: `\section*{4. Analytical Synopsis \& Review Questions}` (Model Game Scorecard `tcolorbox`, Complete Game Score `tcolorbox`, 4 Key Conceptual Questions `enumerate`, Master Class Takeaways `tcolorbox`, and End banner).
     * **Individual Move Token Wrapping Rule**: Multi-move strings must **NEVER** be wrapped inside a single `\mbox{...}` (e.g. `\mbox{11.~Nxd4 Nxd4 12.~exd4}` is forbidden as it prevents line breaking in two-column mode, triggering massive 100pt+ overfull `\hbox` warnings). Wrap individual move tokens only (`\mbox{11.~Nxd4} \mbox{Nxd4} \mbox{12.~exd4}`) so that lines wrap naturally between tokens.
   - **Prohibition of Horizontal Dividers**: Horizontal rules (\rule, \hrule) between content blocks or exercises are strictly prohibited. Visual separation must be achieved entirely through elastic whitespace (\vspace{0.45cm plus 0.1cm minus 0.05cm}\par).
   - **Sideline Indentation**: All side lines, variations, and alternative lines must be set off with hanging indentation using \sideline{...} (\leftskip=1.2em\hangindent=1.0em\hangafter=1\small [\,...\,]) to guarantee immediate visual clarity and prevent run-in clutter with the main line.
   - **Content Heading Deduplication**: Consecutive diagrams or exercises sharing the identical instructional topic/theme under the same section must omit repeated duplicate headings. Generic category titles matching the section name must never be displayed as redundant diagram headers.
   - **Dynamic Page-Budgeting (Zero Half-Empty Pages)**: Pack 2 to 3 diagrams per page based on content height to maintain high page fill ratios (typically 75%--98%) and eliminate orphaned half-empty pages (<58%).
   - **Font Size Consistency Throughout**: Typography must remain strictly uniform across the entire document. All position/diagram headings must use \textbf{\normalsize ...}; all move explanations, analytical prose, and game commentaries must consistently use \small throughout with zero dynamic font size fluctuations (no switching to \scriptsize or \footnotesize); all sidelines formatted via \sideline{...} must match the \small body font size.

### Step D: Build or Update the Module PGN
- Generate or edit the module's PGN files in place using the exact inventory from Step A so that nothing from the module PDF is missing from the PGN.
- Enforce all 7 PGN Standards (Section 3): interactive variation trees, zero moves in comments, self-contained theory intros and takeaways, standardized visual annotations, neutral voice, and clean headers.

### Step E: Automated PGN Validation & Linting
- Execute the validation script (`docs/validate_pgn.py`) against all created/edited PGN files.
- Resolve 100% of reported issues: illegal moves, hidden moves in comments, forbidden author names, book titles, or author voice.
- Re-run until the validation script exits with code 0.

### Step F: Per-Module Audit Note & Hand-off
- Produce a short per-module summary (in `verification_report.md` or `pgn_audit_report.md`) detailing:
  1. Total games and exercises checked.
  2. Games resolved to start at move 1 vs verified diagram-only positions (`[SetUp "1"]`).
  3. Moves converted from comment text into interactive variations.
  4. Theory concepts and takeaways added.
  5. Author/book references purged.
  6. Any unreadable source pages, conflicting scores, or items requiring manual coach review.

---

## 3. PGN CURRICULUM STANDARDS

Every module PGN file must strictly satisfy the following 7 core standards. A coach must never need to open the module PDF while teaching directly from the PGN.

### Standard A: Zero Moves Hidden in Comments (Strict Move-Level Interactivity)
- **Comments are for explanation only.** A comment must never be the only place a move or line appears.
- If a comment mentions a move, refutation, candidate move, or sequence (e.g., `"Nf3"`, `"Qxh7+"`, `"O-O"`, `"...Rxe5"`, `"if 1...Kh8 2.Qxh7#"`, `"the better 15.Bxf7+ wins"`), it **MUST** be converted into a real PGN move:
  - The main continuation belongs in the mainline.
  - Alternatives, "what if" lines, candidate tries, and refutations belong in proper variations in parentheses `(...)`.
- Every variation must be legal from the position where it starts, with correct move numbering (e.g. `12...` for Black).
- Plain references to squares or pieces in descriptive prose are permitted (e.g., `"the knight on f3"`, `"the weak square e6"`, `"pressure on the a-file"`, `"threat of checkmate on h7"`). Standalone move notation and move sequences are strictly forbidden in comments.
- Mistakes mentioned in the source (*"Black cannot play X because Y"*) must appear as a real variation showing move `X`, with a short comment explaining why it fails.
- **Handling Resignations**: When a game ends because a player resigned, the mainline terminates on that winning move with the official result (`1-0` or `0-1`). Do not turn an unplayed defense into the mainline. All lines showing why the player resigned (refutations, forced mates, winning material) must be branched as clickable sibling variations directly under the winning move.
- **Strict Prohibition Against Regex Stripping**: Never use regular expressions (e.g., `re.sub(r'\b\d+\s*\.{1,3}\s*', '', text)`) to strip move numbers to pass linters. Disguising naked moves inside comments is an immediate failure.

### Standard B: Move 1 Starting Fidelity
- Wherever the book gives a full game (or opening moves are available anywhere in the source literature, footnotes, or game index), the PGN **MUST contain the game from move 1**, with no `[SetUp]`/`[FEN]` shortcut.
- If the book shows only a game fragment (e.g., starts at move 14) but the full score is obtainable, build the complete game from move 1 and highlight the book's featured moment with a comment.
- Only if the source truly presents an isolated diagram (no moves leading to it available anywhere in the book or index), use `[SetUp "1"]` and `[FEN "..."]` and add the mandatory comment before move 1:
  `{ Position given as a starting diagram. }`
  In that case, list it in the module audit notes under "diagram-only positions".

### Standard C: Self-Contained Pedagogy (Theory + Practice in One File)
- The PGN must contain all teaching content from the module:
  1. **Before Move 1 (Game-Start Root Comment)**: The topic/idea of the example in 1–3 clear sentences, plus context such as opening or setup.
  2. **At Key Moves**: Why the move works, tactical/positional themes, pattern names, threats, and typical mistakes.
  3. **End of Game**: A concise takeaway summarizing what to remember from this example.
  4. **Theory Sections without a Game**: Definitions, rules, checklists, and summary boxes must be attached as comments to the most relevant example, or as an intro comment at the start of the first relevant game. No theory from the module booklet may be lost.
  5. **Practice Material (Exercises & Puzzles)**:
     - Use `[SetUp "1"]` and `[FEN "..."]` for the diagram position.
     - Put the task in the starting root comment before the solution moves (e.g., `{ White to move and win. }` or `{ Black to move and gain a decisive advantage. }`). The student must be able to read the task before seeing any moves.
     - The solution must be real moves in the mainline.
     - Wrong tries discussed in the source must be branched as interactive variations.
     - Pedagogical explanations belong on the solution moves.
- Keep text coach-friendly: short, plain English, one idea per comment. No dense walls of text.

### Standard D: Visual Annotations (Standardized Arrows & Highlights)
- Enrich positions with native visual annotations inside comments:
  - Arrows: `[%cal Ge2e4,Rd1h5,Yc3d5]`
  - Square highlights: `[%csl Gd5,Re8]`
- **Color Convention**:
  - **Green (`G`)**: The idea, planned move, or played move.
  - **Red (`R`)**: Threat, target, blunder, or critical weakness.
  - **Yellow (`Y`)**: Supporting pieces, defensive guards, or alternative tries.
  - **Blue (`B`)**: Optional extra or secondary feature.
- **Restraint**: 1–4 arrows per position where they genuinely clarify (paths, pins, skewers, mating nets). Do not clutter the board.

### Standard E: Clean Text & Neutral Instructional Voice
- **Strict Objective Third-Person Voice**: Zero first-person pronouns ('I', 'me', 'my', 'my own', 'mine', 'we', 'our', 'us') are permitted anywhere in instructional prose or PGN commentary. All moves and concepts must be described purely through objective chess dynamics ('White plays...', 'The winning plan is...', 'Analysis shows...').
- **Eliminate External Branding**: Remove every mention of the book title, series name, author name, publisher, and specific page/diagram/chapter/exercise references (e.g., *"see diagram 12"*, *"as shown on page 45"*, *"in Chapter 3"*, *"exercise 7"*) from comments and header tags.
- **Eliminate Author Voice**: Remove first-person pronouns and autobiographical anecdotes (*"in this game of mine"*, *"I played"*, *"my opponent"*, *"I was young then"*, *"as I explained"*). Rewrite neutrally and simply from the board perspective: `"White plays..."`, `"Black defends..."`, `"The key positional idea is..."`.
- **Author as Player**: If the source author was one of the players in an illustrative game, replace their name in the PGN headers with `"White"` or `"Black"` as appropriate (keep the opponent's name only if it is a famous master game and the opponent is not the author). Do not leave the author's name anywhere in the file.
- Summarise instructional points in your own simple wording; never copy long narrative passages word for word.

### Standard F: Technical Quality & PGN Specifications
- 100% legal moves in standard SAN, verified through `python-chess`.
- Proper nesting of parentheses `(...)` for variations; zero closing braces `}` inside comments.
- Standard mandatory headers:
  ```pgn
  [Event "<Module topic - Example/Exercise number>"]
  [Site "City or Training Course"]
  [Date "YYYY.MM.DD"]
  [Round "X.YY"]
  [White "Player or Side to move"]
  [Black "Player or Exercise label"]
  [Result "1-0 | 0-1 | 1/2-1/2 | *"]
  [Annotator "Chess Analysis"]
  ```
- The `[Event]` tag must never mention the book title or `"Chapter XX:"`. Use the clean topic name (e.g. `[Event "Mating Motifs - Example 01"]`).
- Files must be strictly encoded in clean UTF-8 (zero replacement characters `\ufffd` or mangled evaluation symbols).

### Standard G: One PGN per Module (File Integrity & Single-Tree Intra-Module Consolidation)
- Each module has its matching PGN following the same naming pattern (matching module number and topic).
- Existing PGN files are edited in place. Never create duplicate, split, merged, or renamed PGN files across separate modules. Existing correct content is preserved and enriched.
- **Strict Cross-Module Isolation**: Never merge entries across different chapters or different sub-modules (e.g., `Theory` vs `Book_Exercises`, `Repertoire_Tree` vs `Model_Games`, or `Chapter01` vs `Chapter02`).
- **Mandatory Single-Tree Intra-Module Consolidation**: Within the SAME chapter or sub-module file, the identical starting position, split continuations (e.g., concept + post-move result + guided practice, or fragmented master games), duplicate sibling variations, and transposed move orders sharing the same pedagogical unit MUST be consolidated into ONE unified `chess.pgn.Game` AST variation tree using `node.add_variation()`, preserving the canonical mainline and combining instructional comments, NAGs, and `[%csl]`/`[%cal]` arrows without duplication. Automated enforcement runs inside `tools/pgn_utils.py` (`consolidate_intra_module_games`), `BaseBuilder`, `WorkbookBuilder`, and `RepertoireBuilder`, and is audited via `python tools/audit_pgn_duplicates.py`.

---

## 4. QUALITY GATES

- **Gate 1 (Starting Position Fidelity & FEN Extraction)**:
  - Every demonstrated game starts from Move 1 wherever the full score is obtainable in the source literature or game index.
  - Diagram-only positions and exercises require `[SetUp "1"]` + `[FEN "..."]` and must carry the explicit declaration `{ Position given as a starting diagram. }` in the root comment.
  - No FEN is accepted from a single visual read. Must use CV template matching + Human labeling, OR verified source PGN.
- **Gate 2 (Python-Chess Legality)**:
  - Every move in mainline and variations must be 100% legal for the given board state; `+` must be check, `#` must be mate.
  - If the source book text contains an error, record in `verification_report.md` as "Book Error" and preserve the book's intent. Never invent moves to force legality.
- **Gate 3 (Interactive Move Integrity & Zero-Moves-in-Comments Gate)**:
  - Zero moves trapped in static text comments. The interactive linter scans comments for:
    1. Numbered algebraic notation: `\b\d+\s*\.{1,3}\s*[a-zA-Z0-9\+#=]+`
    2. Bare SAN move sequences and standalone piece moves: `[KQRNB][a-h1-8]?[a-h][1-8]`, `O-O`, `O-O-O`, etc.
    3. Resignation lines and refutations: `in view of`, `on account of`, `better is`, `if ... then` followed by moves.
  - Zero regex-stripped move comments: applying `re.sub(r'\b\d+\s*\.{1,3}\s*', '', text)` to disguise moves from linters is an immediate gate failure.
  - Resignation variations must be sibling RAV branches under the winning move, fully clickable and playable on the board.
  - Every game re-opens cleanly in ChessBase, Lichess, and python-chess with zero syntax, encoding, or tree errors.
- **Gate 4 (Full Textbook Coverage & Theory/Practice Parity Gate)**:
  - The PGN must contain 100% of the games, exercises, and theory concepts from the source chapter.
  - Theory introductions must appear before move 1; key move explanations must be present; takeaways must conclude each example.
  - In exercises, the task must appear in the root comment before the solution moves.
  - All Move-by-Move Q&A candidate moves and student questions must be branched as interactive variations.
- **Gate 5 (LaTeX Compilation & Layout)**:
  - Must compile with exit code 0. Must pass `tools/check_layout.py`. If `Overfull \hbox` occurs, reduce `\linewidth` dynamically.
  - Theory pages must satisfy `fill_ratio >= 0.58` with no vertical gap stretching under `\flushbottom`.
- **Gate 6 (Authorship, Neutrality & Clean Text Gate)**:
  - "Garry Markus" must be the author on the cover page; zero external book titles or external author names (e.g., Irving Chernev, Cyrus Lakdawala, Artur Yusupov, Peter Giannatos) in cover pages, titles, headers, footers, or prose.
  - Zero first-person author pronouns (`"I"`, `"my"`, `"we"`, `"our"`) in instructional commentary or Q&A dialogues.
  - All PGN `[Annotator]` tags are strictly set to `"Chess Analysis"`.
  - If the author was a player in an illustrative game, their name is replaced with `"White"` or `"Black"` in PGN headers.
  - Player names appear solely in factual historical tournament game citations where neither player is the course author.
  - Clean UTF-8 encoding: zero `\ufffd` replacement characters, zero mangled evaluation glyphs.
- **Gate 7 (Automated PGN Validation Script Gate)**:
  - Every generated or edited PGN file must pass `python docs/validate_pgn.py <path>` with 0 errors before a module is marked complete.

---

## 5. COMMON MISTAKES TO AVOID (LESSONS FROM AUDIT)

Practical rules based on real issues identified during full-curriculum audits:

1. **Hidden lines in comments**: Never write moves (e.g. `3.f3 Ng3+ 4.Kg1`, `2.Bxd4 Nd2`) inside comment text; convert every sequence into playable RAV branches.
2. **Naked move threats in prose**: Avoid writing standalone moves like `threatening Rg5+` or `no defence against Rh2#` inside comments; phrase as `threat of a rook check on g5` or `no defence against mate on h2`, or add the threat as an interactive variation.
3. **Resignation refutations trapped in comments**: When a player resigns, never explain the refutation in prose; branch the winning refutations as sibling variations off the resignation move.
4. **Premature diagram starting points**: Never start a game at a mid-game FEN when the source book or its index contains the full score from move 1.
5. **Author names in player headers**: Never leave author names (e.g. `A. Yusupov`, `C. Lakdawala`) in `[White]` or `[Black]` tags; substitute with `"White"` or `"Black"`.
6. **Chapter or book references in headers/text**: Never include `"Chapter XX:"` in `[Event]` tags, never use `[Chapter "XX"]` tags, and never write `"see diagram 12"` or `"on page 45"` in comments.
7. **First-person author voice**: Eliminate autobiographical stories (`"my game"`, `"I played"`, `"my opponent"`) in favor of neutral analysis (`"White attacks..."`, `"The plan is..."`).
8. **Regex stripping anti-pattern**: Never strip move numbers with regular expressions to fool linters while leaving naked moves in comments.
9. **Ambiguous square tokens**: Do not write square lists like `g1/g3` that match pawn moves in linters; use descriptive text like `the g-file flight squares`.
10. **Missing exercise candidate tries**: Do not give only the mainline solution in exercises; branch the wrong tries and student blunders discussed in the source solutions.
11. **Missing starting diagram declaration**: Always include `{ Position given as a starting diagram. }` in the root comment of diagram-only positions.

---

## 6. VALIDATION PROCEDURE & CHECKLIST

### Automated Validation Command
Run the single-command validation script against any PGN file or directory:
```bash
python docs/validate_pgn.py "PGN Database/yusupov_fundamentals_1/Chapter01_Mating_motifs.pgn"
```
Or validate an entire course directory:
```bash
python docs/validate_pgn.py "PGN Database/yusupov_fundamentals_1/"
```

The script automatically verifies:
1. Full python-chess parsing and legality of all mainline moves and variations.
2. Regex scan of all comments for hidden moves (SAN patterns, castling, numbered moves).
3. Text scan for forbidden author names, book titles, first-person voice, and book references (`diagram`, `page`, `chapter`).
4. Header formatting compliance (`[Event]` topic naming, absence of author names, absence of forbidden tags).

### "Before Finishing a Module" Quality Checklist
Before marking any module complete, verify every item:
- [ ] **1. Source Coverage**: 100% of theory examples, model games, and exercises from the source chapter are present.
- [ ] **2. Starting Point Fidelity**: All games with available full scores start at Move 1. Diagram-only positions carry `[SetUp "1"]` and `{ Position given as a starting diagram. }`.
- [ ] **3. Move-Level Interactivity**: Zero moves exist only in comments. All candidate tries, refutations, and resignation reasons are playable RAV branches.
- [ ] **4. Self-Contained Teaching**: Intro comment before move 1, pedagogical notes on key moves, takeaway at end, exercises have tasks readable before moves.
- [ ] **5. Visual Markup**: Arrows (`[%cal ...]`) and highlights (`[%csl ...]`) follow the Green/Red/Yellow/Blue color convention with 1–4 annotations per position.
- [ ] **6. Clean Text & Voice**: Zero book titles, author names, chapter/page/diagram numbers, or first-person pronouns. Author player tags replaced with "White" or "Black".
- [ ] **7. Technical PGN Quality**: Standard SAN, valid python-chess parse, legal moves, proper variation nesting, no `}` inside comments, clean UTF-8.
- [ ] **8. File Integrity & Intra-Module AST Consolidation**: One PGN per module with matching topic name, edited in place without duplicate or cross-module merged files; zero split positions or intra-module transpositions (`python tools/audit_pgn_duplicates.py` reports 0 mergeable discrepancies).
- [ ] **9. Automated Validation**: `python docs/validate_pgn.py <file>` exits with code 0 (zero issues).
- [ ] **10. Audit Documentation**: Module audit details recorded with game counts, Move 1 resolutions, and diagram-only positions.

---

## 7. PITFALLS & AUTOMATED FIXES

- **Moves Hidden in Text Comments (ChessBase Blindness)**:
  - *Problem:* Writing moves inside curly braces `{ a) 1...Rd7 2.Rg5+ Kh7 3.Rh5+ ... }` renders them as inert text in ChessBase/GUIs. Users cannot click or play through them on the board.
  - *Fix:* Parse every text move into an explicit PGN branch (`add_san_move()` as a child of the parent node). Run automated linter on all generated PGN files.
- **Naive Regex Stripping of Move Numbers (Linter Evasion Anti-Pattern)**:
  - *Problem:* Running `text = re.sub(r'\b\d+\s*\.{1,3}\s*', '', text)` to strip numbers (e.g., `1.` or `1...`) so that a naive move-number regex won't trigger. This leaves bare moves like `Ne4+ fxe4 Rxa3...` or `Kd6 Rd1! Kc6 Rxd5!` inside comments as plain text, completely defeating the purpose of interactive PGNs.
  - *Fix:* Strictly prohibit regex-stripping move numbers. Parse variations with `python-chess` into actual RAV branches (`node.add_variation()`). The linter must inspect comments for bare piece moves and variation sequences.
- **Artificial Mid-Game Starts (Stripping Move 1 Opening Discussion)**:
  - *Problem:* Starting a game from an arbitrary diagram FEN (e.g. move 5 or 11) when the author spent paragraphs analyzing the opening moves from move 1.
  - *Fix:* Start the PGN game from the initial board position (`chess.STARTING_FEN`) and encode opening moves directly in the mainline.
- **Omission of Book Subsections or Games**:
  - *Problem:* Generating the first portion of a chapter (e.g. Games 17 to 28) and accidentally skipping the remainder of the chapter (Games 29 to 32).
  - *Fix:* Verify every game number and player matchup against the source textbook's Index of Complete Games or Table of Contents before marking a chapter complete.
- **Unplayed Sideline Made Mainline upon Resignation**:
  - *Problem:* When Black resigns after `1.Re5!`, making `1...Rd7` the mainline continuation.
  - *Fix:* Terminate the mainline on the actual resignation move (`1.Re5! 1-0`), and branch all explanatory refutations (`1...Rd7`, `1...Rf8`, `1...Qe7`) as sibling RAV variations.
- **Blind Trust of `resources/pgn`**:
  - *Problem:* Ingesting digital source PGNs without checking for flattened variations, missing comments, or truncated lines.
  - *Fix:* Always cross-verify against the textbook/PDF. Treat `resources/pgn` as raw data requiring sanitization.
- **Passive Piece Blindness**:
  - *Problem:* Move-replay validates the active quadrant but ignores passive pieces (e.g., pawn on h3 vs a3).
  - *Fix:* Round-trip visual render is mandatory.
- **Color Inversion**:
  - *Problem:* Empty dark squares vs black pawns; outline pieces vs filled pieces.
  - *Fix:* MSE clustering ensures mathematically identical squares share the same label.
- **Half-Empty Pages & Excessive Vertical Gap Stretching (Flushbottom Distortion)**:
  - *Problem:* Under `\flushbottom`, when a theory page lacks enough vertical content (e.g. only 1 diagram with brief commentary, or when Diagram 2 overflows to the next page leaving an orphaned diagram followed by `\clearpage`), LaTeX forcibly expands vertical rubber lengths (`\parskip`, `\itemsep`, `\topsep`, and section spacing) across the full 25.7cm page height. This generates jarring, ugly gaps between lines, paragraphs, and list items.
  - *Strict Theory Page Budget Standard:*
    1. **Page 1 Budget**: If Page 1 contains the chapter title, introductory text, and an enumerate list, it must accommodate exactly **TWO** diagrams (Diagram 1 and Diagram 2). To prevent Diagram 2 from spilling onto Page 2:
       - Enforce tight list spacing: `\begin{enumerate}[noitemsep,topsep=2pt]` (globally configured via `\setlist` in `chess_macros.sty`).
       - Keep introductory text to 2 concise paragraphs.
       - Keep Diagram 1 move analysis concise (~6-10 lines).
       - Never place a Coach's Note on Page 1 if there are 2 diagrams.
    2. **Single-Diagram Page 1 Exception**: If Page 1 contains only **ONE** diagram (e.g. Chapter 14), it MUST contain an extensive master game text with ~8+ opening moves analyzed before the diagram to naturally fill the 25.7cm height. Never leave Page 1 with 1 short diagram and 2 brief paragraphs.
    3. **Pages 2 and 3 Budget**: Must contain exactly **THREE** diagrams per page (or 2 diagrams with deep multi-move game annotations).
    4. **Coach's Note Placement**: Coach's Notes belong strictly at the end of the theory section (bottom of Page 3 below the final diagram) where natural vertical space exists, or on pages with exactly 2 diagrams.
    5. **No Blind `\clearpage`**: Never place a `\clearpage` that leaves an orphaned theory page with `fill_ratio < 0.58`.
    6. **Automated Enforcement**: `tools/check_layout.py` automatically validates `fill_ratio >= 0.58` on all theory pages and fails if abnormal vertical gaps (> 45pt) occur.
- **Hashtag Crashing**:
  - *Problem:* SAN notation outputs `#` for checkmate, throwing a fatal LaTeX error.
  - *Fix:* Regex substitute `#` to `\#` exclusively within LaTeX solution blocks.
- **Redundant Indicators**:
  - *Fix:* Use `\makebox[\linewidth][r]{\(\square\)}` (for White) or `\makebox[\linewidth][r]{\(\blacksquare\)}` (for Black) to cleanly overlay the turn indicator just outside the top-right edge of the board.

---

## 8. MANUAL TUNING
Anything that truly cannot be automated goes here:
- **Stranded Headings**: Use `\needspace{4\baselineskip}` immediately before the section heading to force it to the next page if `titlesec` rules fail.
- **Intentional Page Breaks**: If a specific exercise grid must break early for logical grouping, manually insert `\clearpage` and `\noindent`.
- **Padding**: To pad out remaining small vertical gaps, inject well-written supplementary text (e.g., "Coach's Notes") formatted in `\begin{quote} \textit{\textbf{...}} \end{quote}`.

---

## 9. VARIATIONS & MULTI-COURSE SOURCE HANDLING
- **Multi-Course Directory Organization**:
  - Each course or reference book is registered in `courses.json`.
  - Flat single-series books organize chapters in `chapters/<course_id>/ChapterXX_<Title>/` and `My Courses PGN Database/<course_id>/ChapterXX_<Title>.pgn`.
  - **Hierarchical Sortable Naming Standard (Multi-Section / Part-Structured Books, mandatory for `chernev_logical_chess`)**:
    * Books divided into thematic sections/parts whose opening essays precede numbered games or units MUST encode zero-padded Part and unit prefixes (WITHOUT redundant `Chapter` labels on every game) in directory names, `.tex`/`.pdf`/`.pgn` filenames, `modules/` sub-PGNs, and `courses.json` `chapter_names` titles so that **alphabetical/lexicographical sorting by title or filename matches exact book reading order** AND every module name explicitly states what it is:
      - Intro essay directory / file stem format: `Part<PP>_00_Intro_<Descriptive_Topic>` (title: `Part <PP> - 00 Intro: <Topic>`)
      - Game study directory / file stem format: `Part<PP>_Game<YY>_<White>_vs_<Black>` (title: `Part <PP> - Game <YY> - <White> vs. <Black> (<City Year>)`)
      - Section introductory essays MUST use **`00_Intro` (`00 Intro`) within their Part** (`Part01_00_Intro_The_Kingside_Attack`, `Part02_00_Intro_The_Queens_Pawn_Opening`, `Part03_00_Intro_The_Chess_Master_Explains_His_Ideas`), NEVER `01` or `Game01`, because ASCII `'0'` (`00_Intro`) sorts strictly before `'G'` (`Game01`) so every section essay precedes its Part's first game cleanly. Optional book-wide front matter uses `Part00_00_Intro_<Topic>`.
      - All numerical tokens (`Part01`, `Game01`..`Game33`) MUST be zero-padded to 2 digits so `Game01`..`Game09` sort strictly before `Game10`..`Game33`.
      - Example sequence for `chernev_logical_chess`:
        1. `Part01_00_Intro_The_Kingside_Attack` (`"Part 01 - 00 Intro: The Kingside Attack"`)
        2. `Part01_Game01_von_Scheve_vs_Teichmann` (`"Part 01 - Game 01 - von Scheve vs. Teichmann (Berlin 1907)"`)
        3. `Part02_00_Intro_The_Queens_Pawn_Opening` (`"Part 02 - 00 Intro: The Queen's Pawn Opening"`)
        4. `Part02_Game17_Pillsbury_vs_Mason` (`"Part 02 - Game 17 - Pillsbury vs. Mason (Hastings 1895)"`)
        5. `Part03_00_Intro_The_Chess_Master_Explains_His_Ideas` (`"Part 03 - 00 Intro: The Chess Master Explains His Ideas"`)
        6. `Part03_Game24_Capablanca_vs_Mattison` (`"Part 03 - Game 24 - Capablanca vs. Mattison (Karlsbad 1929)"`)
  - **Two-Tier PGN Database Architecture for Game Collections (`chernev_logical_chess`)**:
    * **Master Consolidated Database**: The course root `My Courses PGN Database/<course_id>/` contains a single unified database: `Logical_Chess_Move_by_Move.pgn`. This master file contains all completed annotated master games in sequential order (`[Round "1"]` to `[Round "N"]`), delivering an immediate, pristine multi-game database table when opened in chess GUIs (ChessBase, Fritz, SCID, HIARCS).
    * **Modular Component Sub-PGNs**: Stored strictly in `My Courses PGN Database/<course_id>/modules/PartXX_GameYY_<Matchup>.pgn` for isolated per-game building, unit testing, and individual Lichess Study uploads.
    * **Zero Loose Root Files**: Individual 1-game PGN files and transient `.ini` cache files are strictly purged from the course root directory.
    * **Automated Master Synchronization**: On every build (`python tools/build_chapter.py`), `GameCollectionBuilder.sync_pgn_artifacts()` writes the module PGN to `modules/` and automatically re-compiles the master consolidated database in the root, followed by full AST validation across both tiers.
  - Generated PGNs are organized in `My Courses PGN Database/<course_id>/` (symlinked as `PGN Database/<course_id>/`) and `modules/`. Conceptual section-overview modules without full games (such as prose + static position diagram) declare `"meta": {"module_type": "section_intro"}` in `diagrams.json` and omit empty PGN exports cleanly.
  - Source PGNs reside in `resources/pgn/<course_id>/`.
- **Opening Repertoire Books (e.g. London System, 1...d6 Move by Move)**:
  - **Move 1 Starting Standard**: All opening illustrative games and repertoire variations start at Move 1.
  - **Move-by-Move Q&A**: Lakdawala's interactive dialogues ("Question" / "Answer") are structured in PGN comments and as prominent blockquotes in LaTeX. Student questions often introduce candidate moves; these candidate moves must be branched as actual interactive variations.
  - **Repertoire Tree vs Model Games**: For opening courses, generate:
    1. `ChapterXX_Repertoire_Tree.pgn`: Distilled variation tree of the chapter's opening tabiya.
    2. `ChapterXX_Model_Games.pgn`: Complete illustrative games with deep variations and Q&A commentary.
    3. `ChapterXX_Exercises.pgn`: In-book critical exercise checkpoints and tactical drills.
- **Using `resources/pgn`**: Scan the corresponding chapter in `resources/pgn/<course_id>/`. Extract diagrams and exercises, verify them against the book, convert all comment-embedded moves into interactive RAVs, and structure into standard module format.
- **Lichess Database Expansion**: When extracting external puzzles (e.g. from `lichess_db_puzzle.csv`), always extract at least 20+ puzzles (typically 24 for a clean 3-page grid). Filter by matching motifs (e.g. mateIn2, opening traps), sort them *strictly by rating ascending* (spanning ~500 to 2500+). The raw Elo rating remains purely backend data; front-end difficulty is conveyed via dynamically assigned star icons.
- **Booklet vs Puzzle Set vs PGN Database**:
  - Booklets require LaTeX theory and dense text parsing.
  - Puzzle Sets bypass theory and inject directly into `\exblock` grids.
  - PGN Databases generate full `.pgn` files in `My Courses PGN Database/<course_id>/` (or `PGN Database/<course_id>/`) with interactive move trees, annotations, and arrows.

---

## 10. FINAL REPORT FORMAT
The session ends by stating:
1. Course/Book ID and Chapter reference.
2. Total FENs/Games extracted vs Validated.
3. Number of Book Errors discovered.
4. Interactive Move Validation: Confirmation that all lines and resignation variations are playable PGN branches.
5. Starting Position Fidelity: Confirmation that all games analyzed from move 1 start at move 1.
6. Final page count and grid adherence (for PDFs).
7. Paths to the generated PGN files and compiled PDFs.

---

### Change Log
- 2026-11-21: Codified Two-Tier PGN Database Architecture for Game Collections (`Logical_Chess_Move_by_Move.pgn` master database in root, modular PGNs in `modules/`, zero loose root files) and 6-page booklet layout standards with single-move `\mbox` wrapping
- 2026-11-13: Codified Single-Tree Intra-Module Consolidation in Standard G, added AST deduplication guards in `tools/pgn_utils.py` and builders, and added `tools/audit_pgn_duplicates.py`
- 2026-11-10: Simplified hierarchical sortable naming for `chernev_logical_chess` to `PartXX_00_Intro_<Topic>` and `PartXX_GameYY_<Matchup>`, eliminating redundant `Chapter` tokens
- 2026-11-10: Codified hierarchical sortable module naming standard (section intro essays sorting before numbered games, `templates/section_intro_booklet.tex`, and `--part` CLI flag)
- 2026-11-07: Hardened zero-tolerance standard against first-person voice ('I', 'my', 'we', 'our') across all prose, templates, and PGN AST commentary
- 2026-11-07: Synchronized global templates, builder archetypes, and configuration parameters with approved Chapter 01 benchmark
- 2026-10-20: PGN standards added

