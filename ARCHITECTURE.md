# Comprehensive System Architecture & Engineering Specification

## 1. High-Level System Overview

The diagram below provides a clean, executive-level structural overview of the system architecture. It models the core conceptual tiers, primary user entry points, service boundaries, persistence stores, and external integrations in a presentation-ready format designed to convey the core architecture in under two minutes.

```mermaid
flowchart TB

    subgraph Tier_Presentation ["1. Presentation and Client Tier"]
        User_Coach["Content Author and Coach Persona<br/>Domain Expert / Content Curator"]
        CLI_Console["Unified CLI Console Suite [Python / Click and Argparse]<br/>Primary operational entry points for chapter builds and audits"]
        Web_Classifier["Template Classification Web UI [HTML5 / TailwindCSS / Web App]<br/>Human-in-the-loop square classifier for CV piece clusters"]
    end

    subgraph Tier_Gateway ["2. Gateway and Routing Tier"]
        Gateway_Router["Builder Factory and Course Router [Python / Factory Pattern]<br/>Resolves courses from catalog and dispatches to archetypes"]
        Quality_Gateways["Automated Quality and Validation Gates [Python / AST Linters and Layout Gates]<br/>Pre-commit and post-build gates enforcing PGN and TeX standards"]
    end

    subgraph Tier_Application ["3. Core Application Services"]
        App_BuilderService["Course Compilation Orchestrator [Python / BaseBuilder Engine]<br/>Drives synthesis lifecycle, game partitioning, and artifact sync"]
        App_PGNEngine["PGN AST and Interactivity Processor [python-chess / Core Engine]<br/>Parses games, branches variations, and manages visual markup"]
        App_RenderingEngine["Chessboard and Asset Synthesis Engine [Pillow / 2D Canvas]<br/>Generates 1600x1600 px boards, walnut/gray borders, and arrows"]
        App_CVEngine["Computer Vision Extraction Pipeline [OpenCV and PyMuPDF / Pipeline]<br/>Rasterizes PDFs, clusters squares via MSE, and reconstructs FENs"]
        App_TypesettingService["Document Typesetting and Layout Engine [XeLaTeX / LaTeX Packages]<br/>Double-pass typesetting, floating theory diagrams, and solution cards"]
    end

    subgraph Tier_Persistence ["4. Persistence and Caching Tier"]
        Store_Catalog[("Course Catalog Registry [JSON / courses.json]<br/>Central course registry, chapter names, and course archetypes")]
        Store_PGNDatabase[("Master Interactive PGN Database [File System / PGN Archives]<br/>Tournament-grade master PGNs and modular sub-collections")]
        Store_Workspaces[("Chapter Workspaces and Artifacts [File Storage / Git Workspace]<br/>Canonical TeX sources, diagrams.json, and compiled PDFs")]
        Store_AssetCache[("Asset and Typography Repository [PNG and OTF / Cache Store]<br/>Base wooden boards, piece sets, and Latin Modern Roman fonts")]
        Store_TemplateClusters[("CV Template and Cluster Store [JSON and PNG / Data Store]<br/>Visual square clusters, human labels, and contact sheets")]
    end

    subgraph Tier_External ["5. External Services and Third-Party Runtimes"]
        Ext_TeXLive["TeX Live Distribution [XeLaTeX Compiler Binary]<br/>System typesetting binary compiling vector PDFs with native fontspec"]
        Ext_LichessAPI["Lichess Tactical Training Database [HTTPS / REST API]<br/>External tactical puzzle archive providing ratings, themes, and solutions"]
        Ext_GitEngine["Git Version Control Engine [Local Git CLI / Subprocess]<br/>Automated staging and atomic per-chapter rollout commits"]
        Ext_NativeCV["Native CV and Geometry Runtimes [C++ Extensions / OS Binaries]<br/>Low-level libraries for 300 DPI PDF rasterization and contour math"]
    end

    %% Connections between Tiers
    User_Coach -->|"CLI Commands / Flags"| CLI_Console
    User_Coach -->|"HTTPS / Web GUI"| Web_Classifier

    CLI_Console -->|"CLI Arguments [Course/Chapter]"| Gateway_Router
    CLI_Console -->|"Trigger Validation"| Quality_Gateways
    Web_Classifier -->|"HTTP Fetch / REST JSON"| Store_TemplateClusters

    Gateway_Router -->|"Read Metadata [JSON]"| Store_Catalog
    Gateway_Router -->|"Instantiate Builder"| App_BuilderService

    App_BuilderService -->|"AST Operations"| App_PGNEngine
    App_BuilderService -->|"Trigger Board Synthesis"| App_RenderingEngine
    App_BuilderService -->|"Typeset Document"| App_TypesettingService

    Quality_Gateways -->|"AST Legality Check"| App_PGNEngine
    Quality_Gateways -->|"Page Fill / Box Check"| App_TypesettingService

    App_CVEngine -->|"Rasterize / Reconstruct FEN"| Store_Workspaces
    App_CVEngine -->|"Cache Clusters [JSON]"| Store_TemplateClusters

    App_PGNEngine -->|"File I/O [PGN]"| Store_PGNDatabase
    App_PGNEngine -->|"File I/O [PGN]"| Store_Workspaces

    App_RenderingEngine -->|"Save Rendered PNGs"| Store_Workspaces
    Store_AssetCache -->|"Stream PNG / OTF Assets"| App_RenderingEngine

    App_TypesettingService -->|"Subprocess IPC"| Ext_TeXLive
    Ext_TeXLive -->|"Emit PDF / Log Artifacts"| Store_Workspaces

    App_BuilderService -->|"API Calls [HTTPS / JSON]"| Ext_LichessAPI
    CLI_Console -->|"Subprocess IPC [Git CLI]"| Ext_GitEngine
    App_CVEngine -->|"Native C++ IPC"| Ext_NativeCV
```

### Executive Architectural Summary

**Architectural Pattern and Philosophy**  
The Chess Booklets and PGN Curriculum Generator is structured as a **Declarative Pipeline and Modular Compiler System** designed for deterministic, repeatable digital publishing and chess curriculum compilation. Rather than relying on a monolithic runtime or heavyweight server framework, the system decouples compilation into five discrete functional tiers: a Presentation and Client Tier handling interactive author workflows; a Gateway and Routing Tier driven by factory dispatching and automated regression gates; Core Application Services executing chess AST transformations, 2D graphics rendering, and document typesetting; a Persistence and Caching Tier managing structured JSON metadata and versioned binary file stores; and an External Services Tier leveraging native system compilers and remote training APIs. This layered separation guarantees that content extraction, pedagogical enrichment, graphical asset synthesis, and layout validation operate as independent, modular processing stages.

**Primary Request and Build Lifecycle**  
Execution begins when an author or CI/CD runner invokes the declarative CLI builder (`tools/build_chapter.py`) or batch orchestrators (`tools/batch_rollout.py`, `tools/batch_rebuild.py`). The Gateway Tier parses CLI arguments, consults the global course catalog (`courses.json`), and routes execution to the appropriate builder archetype (`WorkbookBuilder` for fundamentals workbooks or `RepertoireBuilder` for opening repertoires). The compilation engine orchestrates a strict four-phase pipeline: (1) schema normalization of position metadata into typed `DiagramEntry` structures, (2) board asset synthesis and 2D Pillow diagram rendering with visual annotations (`[%csl]`, `[%cal]`), (3) PGN AST ingestion, variation branching, and validation against the 7 core curriculum standards, and (4) dual-pass XeLaTeX compilation coupled with automated PyMuPDF geometric layout verification (`fill_ratio >= 0.58`, zero overfull boxes). Once all quality gates exit with code 0, generated artifacts are synchronized to the master database and committed atomically to Git.

**Technology Stack Choices**  
The technology stack choices combine algebraic chess precision with publication-grade typographic rigor. Core business logic and AST operations rely on **Python 3** and **python-chess**, guaranteeing strict FIDE rule enforcement, legal move parsing, and clean SAN serialization. Document typesetting is powered by **XeLaTeX (TeX Live)**, enabling native OpenType font loading (`fontspec`), custom micro-typographic packages (`templates/chess_macros.sty`), and mathematical page budgeting under `\flushbottom`. Image synthesis utilizes **Pillow (PIL)** for 1600x1600 px alpha compositing and authentic ChessBase-style bordered boards, while computer vision extraction leverages **PyMuPDF (Fitz)** and **OpenCV (`cv2`)** for 300 DPI rasterization, contour detection, and MSE clustering. Configuration and metadata persistence rely on lightweight, portable **JSON databases** and standard **UTF-8 PGN archives**, eliminating external database dependencies while maximizing reproducibility across developer environments.

---

## 2. Detailed Executive Summary & Architecture Blueprint

The **Chess Booklets & PGN Curriculum Generator** is an automated, dual-track publishing and digital training pipeline. It transforms raw chess literature (monographs, opening repertoires, tactical exercise workbooks, and digital PGN archives) into two synchronized, publication-grade curriculum deliverables:

1. **Tournament-Grade Interactive PGN Databases**:
   - Master full-course archives and modular sub-collections (`Theory`, `Book_Exercises`, `Lichess_Exercises`, `Model_Games`, `Repertoire_Tree`) adhering to strict **Curriculum Quality Standards**.
   - **Move 1 Starting Fidelity**: Every demonstrated game starts from Move 1 whenever the full score is obtainable in the literature.
   - **Zero-Moves-in-Comments Interactivity**: Commentary is reserved strictly for explanations, tactical motifs, and pedagogical notes. Every candidate move, defensive try, or refutation is parsed into a playable Recursive Annotation Variation (RAV) branch.
   - **Standardized Visual Markup**: Position-level arrows (`[%cal ...]`) and square highlights (`[%csl ...]`) using the green/red/yellow/blue tactical palette.
   - **Complete Anonymization**: Removal of external publisher branding, author autobiographical voice, and replacement of author player headers with objective neutral tags (`"White"` / `"Black"`).

2. **Publication-Grade Printable XeLaTeX Booklets**:
   - Zero-waste typographic layout discipline built on mathematical page budgeting, two-pass `xelatex` compilation with linked Tables of Contents, and custom floating `\theoryblock` macros.
   - **Visual Layout Gate**: Automated layout verification (`tools/check_layout.py`) enforcing `fill_ratio >= 0.58` across all theory pages, zero overfull `\hbox` or bad underfull `\vbox` warnings, and zero vertical gap stretching under `\flushbottom`.
   - **High-Fidelity Assets**: Authentic ChessBase-style bordered boards with crisp border coordinates rendered in both warm walnut (`#422617`) and laser-calibrated high-contrast grayscale (`#1E1E1E` frame, `#F0F0F0` / `#A8A8A8` squares).
   - **Spacious 2-Column Solutions & Scoring Rubrics**: Multi-column solution cards (`\solutioncard`) with unbreakable point badges (`\ptbadge`) and formal `booktabs` + `tabularx` scoring matrices.

---

## 3. Unified Architecture Canvas

The diagram below encapsulates the entire system within a single, unified Mermaid `flowchart TB` block. It maps the **System and Infrastructure Architecture**, the **Object-Oriented System Design (OOSD) and Core Components**, and the **Data Flow and State Management** across all 5 execution phases.

```mermaid
flowchart TB

    %% =========================================================================
    %% SUBGRAPH 1: SYSTEM & INFRASTRUCTURE ARCHITECTURE
    %% =========================================================================
    subgraph SG_System_Infra ["1. System and Infrastructure Architecture"]

        subgraph SG_Clients_EntryPoints ["Client Applications, Orchestrators and Entry Points"]
            CLI_BuildChapter["Declarative Chapter CLI Builder<br/>tools/build_chapter.py<br/>• Unified chapter entry point (--course, --chapter, --all)<br/>• Flags: --pgn-only, --tex-only, --grayscale"]
            CLI_BatchRebuild["Curriculum Batch Rebuild Orchestrator<br/>tools/batch_rebuild.py<br/>• Rebuilds full courses or all completed chapters<br/>• Orchestrates PGN + TeX + Layout gates"]
            CLI_BatchRollout["Asset Rollout & VCS Automation Runner<br/>tools/batch_rollout.py<br/>• Propagates board assets to chapters<br/>• Re-renders, recompiles & performs per-chapter Git commits"]
            CLI_AuditCurriculum["Repository-Wide Quality & Regression Auditor<br/>tools/audit_curriculum.py<br/>• Audits 35 chapters / 1500+ games across 4 courses<br/>• AST legality, comment purity, and LaTeX checks"]
            CLI_ValidatePGN["PGN Curriculum Quality & AST Linter<br/>docs/validate_pgn.py<br/>• Standalone CI/CD quality gate<br/>• Enforces 7 PGN standards; exits 0 on clean pass"]
            CLI_RenderAllDiags["Diagram Batch Render Runner<br/>tools/render_all_diagrams.py<br/>• CLI for batch rendering all board positions<br/>• Resolves FENs from multiple metadata stores"]
            CLI_GenBorderedBoard["ChessBase Border Synthesizer CLI<br/>tools/generate_bordered_board.py<br/>• CLI generating bordered chessboard assets<br/>• Supports warm walnut and grayscale modes"]
            CLI_AssembleCh01["Chapter 01 Direct Assembler<br/>tools/assemble_ch01.py<br/>• Direct TeX compilation for Chapter 01<br/>• Dual compilation: color and grayscale"]
            CLI_GenCh01PGN["Chapter 01 PGN Generator<br/>tools/generate_ch01_pgn.py<br/>• Generates full AST interactive variations<br/>• Encodes moves, sidelines, and comments"]
            CLI_SyncCh01["Chapter 01 Master DB Synchronizer<br/>tools/sync_ch01.py<br/>• Partitions master PGN into modular sub-PGNs<br/>• Enforces strict PGN-only database"]
            CLI_CheckLayout["Layout Verification Gate CLI<br/>tools/check_layout.py<br/>• PyMuPDF text block fill ratio analyzer<br/>• Scans log for overfull/underfull vboxes"]
            CLI_CheckAllLayouts["All Booklets Layout Verification Runner<br/>tools/check_all_layouts.py<br/>• Scans all chapter PDFs and verifies layout"]
            CLI_VerifyAllTex["LaTeX Booklet Consistency Verifier<br/>tools/verify_all_tex.py<br/>• Scans TeX sources for titles, graphics, and unescaped '#'"]
            CLI_AuditFixLakdawala["Lakdawala Corpus Purity Scrubber<br/>tools/audit_and_fix_lakdawala.py<br/>• Purges author names and comment-embedded moves"]
            CLI_BuildCompletePGN["Full Course PGN Aggregator<br/>tools/build_complete_course_pgn.py<br/>• Merges all 24 chapters into Complete_Course_All_Chapters.pgn"]
            CLI_BuildLegacy["Standalone TeX Builder<br/>tools/build.py<br/>• Invokes XeLaTeX twice with TEXINPUTS configuration"]
            CLI_AnalyzePDFs["PDF Geometry & Font Analyzer<br/>analyze_pdfs.py<br/>• PyMuPDF font size & span analyzer"]
            CLI_Test2PageRunner["Two-Page Solution Layout Runner<br/>test_2page_runner.py<br/>• Prototyping script for multicols solution layout"]
            CLI_Apply2PageSolutions["Solution Layout Integrator<br/>tools/apply_2page_solutions.py<br/>• Regex updates to assemble_ch01.py"]
            CLI_ConvertChapter["Legacy Chapter Layout Converter<br/>tools/convert_chapter.py<br/>• Upgrades legacy TeX files to v2 theoryblock"]
            CLI_FixQuotes["Blockquote & Coach's Note Injector<br/>tools/fix_quotes.py<br/>• Injects educational blockquotes into TeX"]
            CLI_FormatSolutions["Lichess Solution Formatter<br/>tools/format_solutions.py<br/>• Generates itemized LaTeX solutions"]
            CLI_GateAndReport["CV Verification Reporter<br/>tools/gate_and_report.py<br/>• Compares CV extracted FENs against ground truth"]
            CLI_PrintStats["Cluster Statistics Tool<br/>tools/print_stats.py<br/>• Prints dark/edge ratios for visual clusters"]
            CLI_UpdateDocs["Docs Guidelines Synchronizer<br/>tools/update_docs.py<br/>• Synchronizes ALGORITHM.md and TEMPLATE.md"]
            CLI_UpdateGuidelines["Curriculum Guidelines Synchronizer<br/>tools/update_guidelines.py<br/>• Synchronizes USAGE.md and TEMPLATE.md"]
        end

        subgraph SG_Web_UI ["Web User Interface and Human-in-the-Loop"]
            UI_LabelingApp["Template Classification Web UI<br/>tools/piece_templates/label_ui.html<br/>• TailwindCSS in-browser labeling tool<br/>• Classifies MSE visual clusters without guessing"]
        end

        subgraph SG_Routing_Gateway ["Routing, Dispatch and Builder Factory Layer"]
            Factory_GetBuilder["Builder Archetype Factory<br/>tools/builders/__init__.py<br/>• get_builder(course_id, chapter_num, repo_root, grayscale)<br/>• Resolves course type from courses.json"]
        end

        subgraph SG_Engines_Compilers ["Processing Engines, Compilers and Task Runners"]
            Engine_XeLaTeX["XeLaTeX Typesetting Engine<br/>xelatex subprocess execution<br/>• Two-pass compilation for TOC dotted leaders<br/>• Injects TEXINPUTS=.;templates/ environment"]
            Engine_BoardRender["Pillow Chessboard Rendering Engine<br/>tools/render_boards.py<br/>• 1600x1600 px alpha compositing<br/>• Square highlights [%csl] & directional arrows [%cal]"]
            Engine_BorderGen["ChessBase Border Synthesizer Engine<br/>tools/generate_bordered_board.py<br/>• Seamless walnut #422617 & grayscale #1E1E1E frames<br/>• Centered Segoe UI Bold / Arial Bold rank & file coordinates"]
            Engine_LayoutParser["PyMuPDF Geometric Layout Inspector<br/>tools/check_layout.py<br/>• Extracts bounding boxes & calculates fill ratios<br/>• Flags underfilled theory pages (under 0.58) & vertical gaps (exceeding 45pt)"]
            Engine_PythonChess["python-chess AST & Legality Engine<br/>chess.pgn / chess.Board<br/>• Validates move legality, FEN legality, and SAN parsing"]
            Engine_CV_Pipeline["Computer Vision FEN Extraction Suite<br/>tools/extract_boards.py & tools/cluster_mse.py<br/>• PyMuPDF 300 DPI rasterization, OpenCV contour detection<br/>• Mean Squared Error (MSE) 64-square clustering"]
        end

        subgraph SG_DataStores_DB ["Databases, File Repositories and State Caches"]
            DB_CourseCatalog["Course Master Catalog DB<br/>courses.json<br/>• Registries for 4 courses, chapters, types, and paths"]
            DB_ChapterWorkspace["Chapter Workspace Store<br/>chapters/[course]/ChapterXX_[Title]/<br/>• Canonical .tex, .pgn, diagrams.json, lichess_exercises.json<br/>• build/diagrams/ and build/diagrams_grayscale/"]
            DB_MasterPGN["Master Interactive PGN Database<br/>My Courses PGN Database/[course]/<br/>• Master chapter PGNs and Complete_Course_All_Chapters.pgn"]
            DB_ModulesPGN["Modular Sub-PGN Collections<br/>My Courses PGN Database/[course]/modules/<br/>• ChapterXX_Theory.pgn, ChapterXX_Book_Exercises.pgn"]
            DB_PieceTemplates["CV Piece Template Clusters Store<br/>tools/piece_templates/<br/>• clusters.json, clusters_labeled.json, clusters_stats.json"]
            DB_SourceAssets["Static Resources & Assets<br/>resources/<br/>• Raw books (.pdf), base boards, piece sets, and OTF fonts"]
            DB_ConfigTemplates["Configuration & LaTeX Templates<br/>templates/<br/>• config.json, chess_macros.sty, booklet.tex, puzzle_set.tex"]
            DB_AuditReports["Health & Regression Reports Store<br/>reports/curriculum_audit_report.md<br/>• Repository health metrics, flagged games, and TeX issues"]
        end

        subgraph SG_External_Services ["Third-Party External Services and Native Libraries"]
            Ext_Lichess["Lichess Training Platform<br/>https://lichess.org/training/[id]<br/>• Tactical drill datasets, themes, and ratings"]
            Ext_Git["Git Version Control Engine<br/>git subprocess<br/>• Automated staging and chapter commit rollouts"]
            Ext_TeXLive["TeX Live Distribution<br/>system path<br/>• Provides xelatex, fontspec, microtype, and geometry"]
            Ext_PyMuPDF["PyMuPDF / Fitz Library<br/>system library<br/>• PDF page rendering at 300 DPI & text block extraction"]
            Ext_OpenCV["OpenCV Library (cv2)<br/>system library<br/>• Image contour detection & MSE pixel mathematics"]
        end

    end

    %% =========================================================================
    %% SUBGRAPH 2: OBJECT-ORIENTED SYSTEM DESIGN (OOSD) & CORE COMPONENTS
    %% =========================================================================
    subgraph SG_OOSD_Components ["2. Object-Oriented System Design (OOSD) and Core Components"]

        subgraph SG_OOSD_Entities ["Domain Entities, Schemas and Models"]
            Entity_DiagramEntry["DiagramEntry (Dataclass)<br/>tools/builders/schema.py<br/>• id: str<br/>• fen: str<br/>• to_move: str ('White'|'Black')<br/>• title, caption, source: Optional[str]<br/>• lines: Optional[List[List[str]]]<br/>• points, rating: Optional[int]<br/>• stars: Optional[str]<br/>+ validate(): None<br/>+ to_dict(): Dict[str, Any]"]
            Entity_CourseConfig["CourseConfig Model<br/>courses.json Schema<br/>• id: str<br/>• title, author, series: str<br/>• type: 'fundamentals'|'opening_repertoire'<br/>• book_pdf, pgn_source, chapters_dir, pgn_dir: str<br/>• total_chapters: int<br/>• completed_chapters: List[int]<br/>• chapter_names: List[str]"]
            Entity_LichessPuzzle["LichessPuzzle Model<br/>lichess_exercises.json Schema<br/>• id: str<br/>• fen: str<br/>• solution: str (UCI move sequence)<br/>• themes: str<br/>• rating: int<br/>• stars: str<br/>• to_move: str"]
            Entity_ChessGameAST["chess.pgn.Game / GameNode AST<br/>python-chess library<br/>• headers: Dict[str, str]<br/>• comment: str (contains [%csl], [%cal])<br/>• variations: List[GameNode]<br/>• move: chess.Move<br/>• nags: Set[int]"]
        end

        subgraph SG_OOSD_Builders ["Builder Hierarchy (Inheritance and Template Method Pattern)"]
            Class_BaseBuilder["BaseBuilder (Abstract Base Class)<br/>tools/builders/base.py<br/>• repo_root: str<br/>• course_id: str<br/>• chapter_num: int<br/>• grayscale: bool<br/>• chapter_dir: str<br/>• tex_file, pdf_file, log_file, chapter_pgn: str<br/>+ standardize_diagrams(write_back): Dict<br/>+ load_games_from_pgn(pgn_path): List[Game]<br/>+ export_games(games, output_path): None<br/>+ partition_games(games): Dict[str, List[Game]] [ABSTRACT]<br/>+ sync_pgn_artifacts(games, partitioned): List[str]<br/>+ validate_pgn_artifacts(file_paths): bool<br/>+ ensure_diagrams(): None<br/>+ compile_tex(): bool<br/>+ validate_layout(): bool<br/>+ build_pgn(): bool<br/>+ build_tex(): bool<br/>+ build_all(): bool"]
            Class_WorkbookBuilder["WorkbookBuilder (Specialized Archetype)<br/>tools/builders/workbook.py<br/>• Extends: BaseBuilder<br/>• Archetype: Yusupov Fundamentals<br/>+ partition_games(games): Partition into Theory, Book_Exercises, Lichess_Exercises<br/>+ calculate_exercise_points(): Yusupov scoring rubric (pass/good/excellent)<br/>+ verify_curriculum_counts(games): Verify ~12 exercises & 24 drills"]
            Class_RepertoireBuilder["RepertoireBuilder (Specialized Archetype)<br/>tools/builders/repertoire.py<br/>• Extends: BaseBuilder<br/>• Archetype: Lakdawala Opening Repertoire<br/>+ partition_games(games): Partition into Repertoire_Tree, Model_Games, Exercises<br/>+ get_tabiya_diagrams(): Extract critical tabiya branch points<br/>+ verify_repertoire_structure(games): Verify Move 1 starting fidelity & trees"]
        end

        subgraph SG_OOSD_Services ["Domain Services, Validators and Linters"]
            Service_Schema["SchemaNormalizationService<br/>tools/builders/schema.py<br/>+ normalize_diagram_dict(diag_id, raw): DiagramEntry<br/>+ load_and_standardize_diagrams(filepath, write_back): Dict[str, DiagramEntry]"]
            Service_PGNUtils["PGNUtilityService<br/>tools/pgn_utils.py<br/>+ format_arrows_comment(text, csl, cal): str<br/>+ create_game(headers, fen, comment, csl, cal): Game<br/>+ add_san_move(parent, board, san, comment, csl, cal): Tuple[Node, Move]<br/>+ add_uci_move(parent, board, uci, comment, csl, cal): Tuple[Node, Move]<br/>+ add_branched_variation(parent, board, moves): Node<br/>+ deduce_lichess_arrows(fen, solution, themes): Tuple[csl, cal]<br/>+ process_lichess_exercises(json_path, ch_num, title): List[Game]<br/>+ check_unparsed_moves_in_comments(game): List[Dict]<br/>+ save_pgn_file(games, output_path, lint): None"]
            Service_PGNValidator["PGNValidationLinterService<br/>docs/validate_pgn.py<br/>+ clean_comment_for_lint(comment): str<br/>+ validate_single_pgn(file_path): List[str]<br/>• Scans for 7 PGN standards, author names, moves in comments"]
            Service_Auditor["CurriculumAuditorService<br/>tools/audit_curriculum.py<br/>+ clean_comment(comment): str<br/>+ check_comment_violations(comment): List[Tuple]<br/>+ audit_game(game, game_idx): List[Dict]<br/>+ audit_tex_file(tex_path, chapter_dir): List[Dict]<br/>+ run_full_curriculum_audit(): Dict[str, Any]<br/>+ compile_markdown_report(results, output_path): None"]
            Service_RenderBoards["BoardRenderingService<br/>tools/render_boards.py<br/>• _board_cache, _pieces_cache, _font_cache<br/>+ get_cached_assets(config): Tuple<br/>+ sq_to_col_row(sq_str): Tuple[int, int]<br/>+ draw_highlights_and_arrows(draw, csl, cal, ...): None<br/>+ create_board(fen, output_path, config, csl, cal): None"]
            Service_GenerateBorder["BorderSynthesisService<br/>tools/generate_bordered_board.py<br/>+ load_font(font_size): ImageFont<br/>+ generate_bordered_board(config, ...): Tuple[str, int]"]
            Service_DiagramRollout["DiagramBatchService<br/>tools/render_all_diagrams.py<br/>+ resolve_chapter_fens(ch_dir): Dict[str, str]<br/>+ render_chapter_diagrams(ch_dir, config, out_dir, grayscale): int"]
            Service_CheckLayout["LayoutVerificationGate<br/>tools/check_layout.py<br/>+ check_layout(pdf_path, log_path): bool<br/>• PyMuPDF text block fill ratio >= 0.58 & log box check"]
        end

        subgraph SG_OOSD_CV ["Computer Vision Extraction Pipeline"]
            CV_BoardDetector["BoardDetectorModule<br/>tools/extract_boards.py<br/>+ extract_highres_page(pdf, page, out): None<br/>+ detect_boards(img_path): List[Tuple]"]
            CV_DiagramExtractor["DiagramExtractorModule<br/>tools/extract_diagrams.py / extract_memory.py<br/>+ extract_boards_from_pdf(): None<br/>+ extract_squares(): None"]
            CV_Clustering["MSEClusteringModule<br/>tools/cluster_mse.py / cluster_fast.py<br/>+ cluster_squares(squares_dir, templates_dir): List[Dict]"]
            CV_Classifier["TemplateClassifierModule<br/>tools/classify_templates.py / map_clusters.py<br/>+ classify_templates(): None"]
            CV_FENBuilder["FENReconstructorModule<br/>tools/gen_fens.py<br/>+ build_fen(squares_dict): str"]
        end

        subgraph SG_OOSD_TeX ["LaTeX Architecture and Custom Macros"]
            Style_ChessMacros["Chess Macros Package<br/>templates/chess_macros.sty<br/>• \\theoryblock: Floating 2-column theory figure<br/>• \\exblock & \\exblockB: Two-per-row exercise minipages<br/>• \\solutioncard: Spacious 2-column solution card<br/>• \\ptbadge: Unbreakable right-aligned point badge<br/>• Tight list spacing: setlist[enumerate]"]
            Template_Booklet["Master Booklet Template<br/>templates/booklet.tex<br/>• Flushbottom 2-sided geometry<br/>• Preamble, Titlepage, TOC, Content, Exercises, Solutions"]
            Template_PuzzleSet["Master Puzzle Set Template<br/>templates/puzzle_set.tex<br/>• Streamlined exercise-only booklet template"]
            Config_Layout["Layout & Asset Configuration<br/>templates/config.json<br/>• Board paths, piece mapping, margin=2.0cm, exercises_per_page=6"]
        end

    end

    %% =========================================================================
    %% SUBGRAPH 3: DATA FLOW & STATE MANAGEMENT
    %% =========================================================================
    subgraph SG_DataFlow_State ["3. Data Flow and State Management"]

        subgraph SG_Flow_Phase1 ["Phase 1: Computer Vision Ingestion and Template Classification"]
            Step1_PDF["1.1 Source Book PDF<br/>resources/books/*.pdf"]
            Step1_Raster["1.2 High-Res Page Rasterization<br/>PyMuPDF 300 DPI Pixmap"]
            Step1_Contour["1.3 Contour Detection & Slicing<br/>OpenCV Square Detection & 8x8 Grid Slices"]
            Step1_MSE["1.4 MSE Square Clustering<br/>Pixel Variance Error under 300"]
            Step1_UI["1.5 Human-in-the-Loop Web Labeling<br/>tools/piece_templates/label_ui.html"]
            Step1_FEN["1.6 Deterministic FEN Synthesis<br/>tools/gen_fens.py"]
            Step1_Out["1.7 Raw Diagram Store<br/>chapters/.../diagrams.json"]
        end

        subgraph SG_Flow_Phase2 ["Phase 2: Schema Normalization and Board Asset Synthesis"]
            Step2_In["2.1 Raw diagrams.json"]
            Step2_Schema["2.2 Schema Normalization & Validation<br/>schema.py: load_and_standardize_diagrams()"]
            Step2_BorderGen["2.3 Border Synthesis<br/>generate_bordered_board.py (Walnut/Gray)"]
            Step2_Render["2.4 Pillow Composition Engine<br/>render_boards.py (Highlights & Arrows)"]
            Step2_PNGs["2.5 Master Diagrams Directory<br/>build/diagrams/*.png & diagrams_grayscale/*.png"]
        end

        subgraph SG_Flow_Phase3 ["Phase 3: PGN Ingestion, Partitioning and AST Gating"]
            Step3_SourcePGN["3.1 Raw PGN Source<br/>resources/pgn/ or Chapter Canonical"]
            Step3_ReadAST["3.2 AST Parsing & Move 1 Resolution<br/>BaseBuilder.load_games_from_pgn()"]
            Step3_Partition["3.3 Polymorphic Partitioning<br/>WorkbookBuilder or RepertoireBuilder"]
            Step3_Enrich["3.4 Interactivity & Visual Annotation Enrichment<br/>tools/pgn_utils.py (Branches, [%csl], [%cal])"]
            Step3_Sync["3.5 Centralized PGN Output Sync<br/>Chapter PGN, Master DB PGN, and Modular Sub-PGNs"]
            Step3_Lint["3.6 Automated Quality & AST Validation Gate<br/>docs/validate_pgn.py (7 Standards)"]
        end

        subgraph SG_Flow_Phase4 ["Phase 4: LaTeX Generation, XeLaTeX Compilation and Layout Gate"]
            Step4_Inject["4.1 LaTeX Macro Injection<br/>Inject \\theoryblock, \\exblock, and \\solutioncard"]
            Step4_Compile["4.2 Double-Pass XeLaTeX Compilation<br/>Subprocess with TEXINPUTS=.;templates/"]
            Step4_Artifacts["4.3 Raw PDF & LOG Artifacts<br/>chapter.pdf and chapter.log"]
            Step4_Check["4.4 Geometric Layout Verification Gate<br/>tools/check_layout.py (fill_ratio >= 0.58)"]
            Step4_Booklet["4.5 Validated Tournament-Grade Booklet PDF"]
        end

        subgraph SG_Flow_Phase5 ["Phase 5: Repository Audit, Aggregation and Release Rollout"]
            Step5_Rebuild["5.1 Batch Chapter Rebuild<br/>tools/batch_rebuild.py"]
            Step5_Auditor["5.2 Full Curriculum Regression Audit<br/>tools/audit_curriculum.py"]
            Step5_Report["5.3 Markdown Health Report<br/>reports/curriculum_audit_report.md"]
            Step5_Complete["5.4 24-Chapter Master Course Concatenation<br/>build_complete_course_pgn.py"]
            Step5_GitCommit["5.5 Automated Git Staging & Atomic Commits<br/>tools/batch_rollout.py"]
        end

    end

    %% =========================================================================
    %% SYSTEM & INFRASTRUCTURE CONNECTING ARROWS
    %% =========================================================================
    CLI_BuildChapter -->|"Call get_builder(course, ch)"| Factory_GetBuilder
    CLI_BatchRebuild -->|"Orchestrate build_all()"| Factory_GetBuilder
    CLI_BatchRollout -->|"Orchestrate process_chapter()"| Factory_GetBuilder
    CLI_BatchRollout -->|"Execute subprocess git add/commit"| Ext_Git

    Factory_GetBuilder -->|"Read course metadata [JSON]"| DB_CourseCatalog
    Factory_GetBuilder -.->|"Instantiate if type=fundamentals"| Class_WorkbookBuilder
    Factory_GetBuilder -.->|"Instantiate if type=opening_repertoire"| Class_RepertoireBuilder

    Class_WorkbookBuilder -->|"Inherits"| Class_BaseBuilder
    Class_RepertoireBuilder -->|"Inherits"| Class_BaseBuilder

    Class_BaseBuilder -->|"Standardize metadata"| Service_Schema
    Class_BaseBuilder -->|"Render diagrams"| Service_DiagramRollout
    Class_BaseBuilder -->|"Compile document"| Engine_XeLaTeX
    Class_BaseBuilder -->|"Verify layout"| Service_CheckLayout
    Class_BaseBuilder -->|"Validate AST & comments"| Service_PGNValidator
    Class_BaseBuilder -->|"Sync games"| Service_PGNUtils

    Service_DiagramRollout -->|"Render board position"| Engine_BoardRender
    Service_GenerateBorder -->|"Generate bordered canvas"| Engine_BorderGen
    Engine_BorderGen -->|"Save board assets (.png)"| DB_SourceAssets
    DB_SourceAssets -->|"Cached boards, pieces, fonts"| Engine_BoardRender

    Engine_BoardRender -->|"Save rendered diagrams (.png)"| DB_ChapterWorkspace
    Engine_XeLaTeX -->|"Typeset TeX + Sty + PNG"| Ext_TeXLive
    Ext_TeXLive -->|"Produce PDF + LOG"| DB_ChapterWorkspace
    Service_CheckLayout -->|"Analyze geometry & logs"| Ext_PyMuPDF

    CLI_AuditCurriculum -->|"Traverse & audit"| DB_ChapterWorkspace
    CLI_AuditCurriculum -->|"Write health report [Markdown]"| DB_AuditReports
    CLI_ValidatePGN -->|"Validate file integrity"| DB_MasterPGN
    CLI_BuildCompletePGN -->|"Concatenate all 24 chapters"| DB_MasterPGN

    UI_LabelingApp -->|"Fetch clusters.json [HTTP/JSON]"| DB_PieceTemplates
    UI_LabelingApp -->|"Save clusters_labeled.json [JSON]"| DB_PieceTemplates

    %% =========================================================================
    %% OOSD & STRUCTURAL CONNECTING ARROWS
    %% =========================================================================
    Service_Schema -->|"Instantiates & validates"| Entity_DiagramEntry
    Class_BaseBuilder -->|"Composed with"| Entity_CourseConfig
    Class_BaseBuilder -->|"Loads & exports"| Entity_ChessGameAST
    Class_WorkbookBuilder -->|"Parses tactical drills"| Entity_LichessPuzzle

    Service_PGNUtils -->|"AST construction & move parsing"| Engine_PythonChess
    Service_PGNValidator -->|"AST tree traversal & legality check"| Engine_PythonChess
    Service_Auditor -->|"AST verification & regex linter"| Engine_PythonChess

    CV_BoardDetector -->|"Page rasterization"| Ext_PyMuPDF
    CV_BoardDetector -->|"Contour analysis"| Ext_OpenCV
    CV_DiagramExtractor -->|"Grid segmentation"| CV_BoardDetector
    CV_Clustering -->|"MSE comparison"| CV_DiagramExtractor
    CV_Classifier -->|"Map clusters"| CV_Clustering
    CV_FENBuilder -->|"Synthesize FEN from labels"| CV_Classifier
    CV_FENBuilder -->|"Output standardized FENs"| Service_Schema

    Class_BaseBuilder -->|"Applies layout & geometry settings"| Config_Layout
    Engine_XeLaTeX -->|"Loads macros & packages"| Style_ChessMacros
    Engine_XeLaTeX -->|"Hydrates template layout"| Template_Booklet

    %% =========================================================================
    %% DATA FLOW INTER-PHASE PIPELINE ARROWS
    %% =========================================================================
    Step1_PDF -->|"fitz.open() & pixmap(dpi=300)"| Step1_Raster
    Step1_Raster -->|"cv2.findContours()"| Step1_Contour
    Step1_Contour -->|"8x8 Square matrix slicing"| Step1_MSE
    Step1_MSE -->|"clusters.json"| Step1_UI
    Step1_UI -->|"clusters_labeled.json"| Step1_FEN
    Step1_FEN -->|"Deterministic FEN reconstruction"| Step1_Out

    Step1_Out ==>|"Source diagrams input"| Step2_In
    Step2_In -->|"load_and_standardize_diagrams()"| Step2_Schema
    Step2_Schema -->|"Validated DiagramEntry records"| Step2_Render
    Step2_BorderGen -->|"Base bordered boards (.png)"| Step2_Render
    Step2_Render -->|"create_board() Pillow compositing"| Step2_PNGs

    Step3_SourcePGN -->|"chess.pgn.read_game()"| Step3_ReadAST
    Step3_ReadAST -->|"partition_games() polymorphic call"| Step3_Partition
    Step3_Partition -->|"format_arrows_comment() & add_variation()"| Step3_Enrich
    Step3_Enrich -->|"export_games() to Chapter, DB, and Modules"| Step3_Sync
    Step3_Sync -->|"validate_single_pgn() AST audit"| Step3_Lint

    Step2_PNGs ==>|"Inject diagram graphics"| Step4_Inject
    Step4_Inject -->|"Write populated .tex document"| Step4_Compile
    Step4_Compile -->|"Execute xelatex subprocess"| Step4_Artifacts
    Step4_Artifacts -->|"check_layout(pdf, log)"| Step4_Check
    Step4_Check -->|"Pass: zero box errors, fill >= 0.58"| Step4_Booklet

    Step3_Lint ==>|"PGN validation passed"| Step5_Rebuild
    Step4_Booklet ==>|"PDF layout gate passed"| Step5_Rebuild
    Step5_Rebuild -->|"Audit 35 chapters / 1525 games"| Step5_Auditor
    Step5_Auditor -->|"Generate markdown health report"| Step5_Report
    Step5_Rebuild -->|"Concatenate all 24 chapters"| Step5_Complete
    Step5_Rebuild -->|"Atomic chapter git commits"| Step5_GitCommit
```

---

## 4. System and Infrastructure Architecture Breakdown

The system is architected as an automated document-synthesis and database-compilation engine that operates strictly from declarative configuration files (`courses.json`, `templates/config.json`) and source artifacts.

### 4.1 Client Applications, CLIs, and Orchestration Layer

The command-line interface tier provides granular control over individual chapters, batch rebuilds across entire courses, and CI/CD quality gate enforcement:

| Module / Script | File Path | Key Primary Responsibilities |
| :--- | :--- | :--- |
| **Declarative Chapter CLI** | `tools/build_chapter.py` | Primary CLI entry point. Parses `--course`, `--chapter`, `--pgn-only`, `--tex-only`, `--all`, and `--grayscale`. Invokes the `get_builder()` factory and executes the requested build lifecycle. |
| **Curriculum Batch Rebuild** | `tools/batch_rebuild.py` | Multi-chapter and multi-course orchestrator. Iterates through completed chapters in `courses.json`, executing `builder.build_all()` and tracking elapsed execution benchmarks. |
| **Asset Rollout & VCS Automation** | `tools/batch_rollout.py` | Automated rollout harness. Re-renders board assets across chapters, compiles XeLaTeX booklets, runs `check_layout.py`, stages files with `git add`, and commits per-chapter atomically. |
| **Curriculum Regression Auditor** | `tools/audit_curriculum.py` | Repository-wide health linter. Audits all 35 chapters (1500+ games) across all 4 courses for AST validity, comment purity, anonymization, and TeX formatting. Emits `reports/curriculum_audit_report.md`. |
| **PGN Quality & AST Linter** | `docs/validate_pgn.py` | Standalone quality gate. Parses PGN ASTs with `python-chess`, scans comments with strict regex patterns for hidden moves and author names, and validates header metadata. Exits with code 0 on clean pass. |
| **Diagram Batch Renderer** | `tools/render_all_diagrams.py` | Re-renders all chessboard diagrams across all curriculum chapters. Dynamically resolves FENs from `diagrams.json`, `lichess_exercises.json`, or temporary extraction stores. |
| **Border Synthesizer CLI** | `tools/generate_bordered_board.py` | Programmatically generates authentic ChessBase-style bordered board assets (`board_dark_bordered.png`, `board_grayscale_bordered.png`) with coordinates centered via `anchor='mm'`. |
| **Chapter 01 Direct Assembler** | `tools/assemble_ch01.py` | Direct standalone assembler for Chapter 01. Formats theory, exercise grids, two-column solutions, and scoring rubrics in both color and grayscale. |
| **Chapter 01 PGN Generator** | `tools/generate_ch01_pgn.py` | Programmatic generator for Chapter 01 master PGN. Encodes 13 theory examples and 12 exercise games with full interactive RAV trees and neutral instructional voice. |
| **Chapter 01 Master DB Synchronizer** | `tools/sync_ch01.py` | Partitions canonical Chapter 01 master PGN from `My Courses PGN Database/` into modular sub-collections in `modules/` and enforces strict exclusion of non-PGN files. |
| **Layout Verification Gate** | `tools/check_layout.py` | Visual quality gate. Analyzes PDF geometry with PyMuPDF to calculate page fill ratios (`fill_ratio >= 0.58`), detects abnormal vertical stretching (> 45pt), and parses LaTeX logs for `Overfull` / `Underfull` boxes. |
| **All Booklets Layout Runner** | `tools/check_all_layouts.py` | Traverses `chapters/` for all compiled PDF booklets and executes `check_layout.py` on each, reporting aggregate pass/fail health. |
| **LaTeX Consistency Verifier** | `tools/verify_all_tex.py` | Lints `.tex` files across all chapters for titlepage author attribution ("Garry Markus"), unescaped `#` characters, missing diagram graphics, and author name leaks. |
| **Lakdawala Corpus Scrubber** | `tools/audit_and_fix_lakdawala.py` | Automated text sanitizer for Lakdawala repertoire books. Replaces author names and converts moves mentioned in comment prose into descriptive text. |
| **Full Course PGN Aggregator** | `tools/build_complete_course_pgn.py` | Concatenates all 24 individual chapter PGNs for Yusupov Fundamentals into a single unified `Complete_Course_All_Chapters.pgn`. |
| **Standalone TeX Builder** | `tools/build.py` | Legacy helper that configures `TEXINPUTS=.;templates/` and executes `xelatex` twice before invoking `check_layout.py`. |

### 4.2 Web UI Layer & Human-in-the-Loop Classification

* **Local HTML/Tailwind Labeling Interface** (`tools/piece_templates/label_ui.html`):
  A lightweight, browser-based labeling tool powered by TailwindCSS. It fetches `clusters.json` via asynchronous JavaScript `fetch()`, displays representative square templates clustered by Mean Squared Error (MSE), and provides input fields for manual classification (e.g. `P`, `N`, `B`, `R`, `Q`, `K`, `p`, `n`, `b`, `r`, `q`, `k`, `_`). It dumps the confirmed labels into `clusters_labeled.json`, guaranteeing 100% ground-truth accuracy without speculative optical character recognition.

### 4.3 Routing, Dispatch and Builder Factory Layer

* **Factory Dispatcher** (`tools/builders/__init__.py: get_builder()`):
  Reads `courses.json`, verifies the requested `course_id`, inspects the `type` property (`"fundamentals"` vs `"opening_repertoire"`), resolves the chapter subdirectory, and instantiates the appropriate specialized subclass (`WorkbookBuilder` or `RepertoireBuilder`).

### 4.4 Processing Engines, Compilers and Task Runners

1. **XeLaTeX Typesetting Engine** (`xelatex` subprocess):
   Executes dual-pass compilation under `TEXINPUTS=.;templates/` to resolve cross-references, calculate dotted leaders in the Table of Contents via `tocloft`, and render high-resolution vector text using system OpenType fonts (`fontspec`).
2. **Pillow Board Rendering Engine** (`tools/render_boards.py`):
   Composites 64 chess piece sprites onto a high-resolution 1600x1600 active board canvas. Manages transparency (`RGBA`), draws square highlights (`[%csl]`), draws directional tactical arrows (`[%cal]`), and caches loaded assets in memory (`_board_cache`, `_pieces_cache`, `_font_cache`).
3. **ChessBase Border Synthesizer Engine** (`tools/generate_bordered_board.py`):
   Renders seamless outer margins without corner joints, draws a crisp 1px dividing rim along the active perimeter, and renders typography (Segoe UI Bold / Arial Bold / Latin Modern Bold) centered via `anchor='mm'`.
4. **PyMuPDF Layout Geometry Inspector** (`tools/check_layout.py`):
   Parses compiled PDF page streams to extract text bounding boxes (`b["bbox"]`), computes the `fill_ratio` (distance to bottom-most text divided by page height), and flags underfilled pages (< 0.58) or vertical whitespace expansion (> 45pt).
5. **python-chess AST Engine** (`chess.pgn`, `chess.Board`):
   Parses PGN game trees into nodes, validates legal moves, enforces Standard Algebraic Notation (SAN), verifies castling, handles board setups (`[SetUp "1"] [FEN "..."]`), and exports clean UTF-8 games.
6. **Computer Vision FEN Extraction Suite** (`tools/extract_boards.py`, `tools/cluster_mse.py`, `tools/gen_fens.py`):
   Rasterizes book pages with PyMuPDF at 300 DPI, detects square board contours via OpenCV, extracts 64 individual square crops, clusters them using Mean Squared Error (< 300 pixel variance), and reconstructs deterministic FEN strings.

### 4.5 Databases, File Repositories and State Caches

* **Course Catalog Database** (`courses.json`): Master JSON repository defining metadata, paths, chapter rosters, and completion states for all 4 courses.
* **Chapter Workspace Stores** (`chapters/<course_id>/ChapterXX_<Title>/`): Local state containing canonical TeX files, chapter PGNs, `diagrams.json`, and generated board PNGs (`build/diagrams/`, `build/diagrams_grayscale/`).
* **Master Interactive PGN Database** (`My Courses PGN Database/<course_id>/`): Tournament-grade PGN master files and concatenated full-course databases.
* **Modular PGN Repositories** (`My Courses PGN Database/<course_id>/modules/`): Segmented sub-collections (`ChapterXX_Theory.pgn`, `ChapterXX_Book_Exercises.pgn`).
* **Cluster Data Stores** (`tools/piece_templates/`): Stores visual square clusters (`clusters.json`), human labels (`clusters_labeled.json`), and pixel statistics (`clusters_stats.json`).
* **Asset Stores** (`resources/`): High-resolution board bases, piece sprites (`resources/assets/pieces/bases/`), OpenType fonts (`lmroman10-bold.otf`), and original PDF literature.

---

## 5. Object-Oriented System Design (OOSD) & Component Hierarchy

The object model leverages the **Template Method Pattern**, **Factory Pattern**, and **Data Transfer Objects (DTOs)** to achieve declarative modularity and zero code duplication across course archetypes.

```
                      +-------------------+
                      |   DiagramEntry    |
                      | (schema.py DTO)   |
                      +-------------------+
                                ^
                                | standardizes
                      +-------------------+
                      |    BaseBuilder    | <----+
                      |    (base.py)      |      |
                      +-------------------+      | instantiates
                                ^                |
                +---------------+---------------+|
                |                               ||
     +--------------------+           +---------------------+
     |  WorkbookBuilder   |           |  RepertoireBuilder  |
     |   (workbook.py)    |           |   (repertoire.py)   |
     +--------------------+           +---------------------+
                ^                               ^
                |                               |
                +---------------+---------------+
                                |
                     +---------------------+
                     |     get_builder     |
                     |  (Factory Function) |
                     +---------------------+
                                ^
                                | dispatches
                     +---------------------+
                     |   build_chapter.py  |
                     +---------------------+
```

### 5.1 Core Domain Entities & Schemas

#### `DiagramEntry` (`tools/builders/schema.py`)
Standardized dataclass representing a single diagram position across all courses:
* **Fields**:
  * `id: str` - Unique diagram identifier (e.g. `"1-1"`, `"ex1-4"`, `"tabiya-1"`).
  * `fen: str` - Complete Forsyth–Edwards Notation string.
  * `to_move: str` - Active side (`"White"` or `"Black"`).
  * `title: Optional[str]` - Descriptive topic or matchup title.
  * `caption: Optional[str]` - Historical subtitle (e.g. `"Prague 1900"`).
  * `source: Optional[str]` - Game players and tournament attribution.
  * `lines: Optional[List[List[str]]]` - Mainline and alternative variations in SAN.
  * `points: Optional[int]` - Scoring points awarded in exercises.
  * `stars: Optional[str]` - Difficulty representation.
  * `rating: Optional[int]` - Tactical rating benchmark.
* **Methods**:
  * `validate()`: Validates FEN legality with `chess.Board` and verifies side to move.
  * `to_dict()`: Serializes to a clean dictionary preserving canonical key order.

#### `CourseConfig` (`courses.json`)
Declarative configuration dictionary defining course identity, pedagogical type, file structure, total chapters, completed chapters, and chapter titles.

#### `LichessPuzzle` (`lichess_exercises.json`)
Represents supplementary tactical exercises extracted from digital training databases, containing FEN, solution move sequences (UCI), tactical themes, rating, and side to move.

#### `chess.pgn.Game` / `GameNode` (`python-chess`)
Represents the in-memory Abstract Syntax Tree (AST) of a chess game, variation hierarchy, move annotations (NAGs), and visual comment directives (`[%csl]`, `[%cal]`).

---

### 5.2 Builder Hierarchy (Template Method Pattern)

#### `BaseBuilder` (`tools/builders/base.py`)
Abstract base class defining the standard compile lifecycle and workspace resolution:
* **Properties**:
  * `repo_root`: Absolute path to workspace root.
  * `course_id`, `chapter_num`, `grayscale`: Build parameters.
  * `chapter_dir`: Resolved directory under `chapters/<course_id>/`.
  * `tex_file`, `pdf_file`, `log_file`: LaTeX output paths.
  * `diagrams_dir`: Target directory for rendered board PNGs (`build/diagrams` or `build/diagrams_grayscale`).
  * `chapter_pgn`, `db_chapter_pgn`, `db_modules_dir`: Master and modular PGN synchronization paths.
* **Template Methods**:
  * `build_all()`: Executes `build_pgn()` followed by `build_tex()`.
  * `build_pgn()`: Normalizes schema, loads games, partitions games, synchronizes files, and runs AST validation.
  * `build_tex()`: Ensures diagrams are rendered, compiles LaTeX with XeLaTeX, and executes layout verification gates.
  * `compile_tex()`: Sets up `TEXINPUTS`, handles grayscale diagram path substitution, and runs two XeLaTeX passes.
  * `validate_layout()`: Invokes `tools/check_layout.py` to assert fill ratio and log box metrics.
  * `sync_pgn_artifacts()`: Centralized distribution of PGN files to canonical chapter and database destinations.
  * `validate_pgn_artifacts()`: Executes `validate_single_pgn()` across all written files.
  * `standardize_diagrams()`: Normalizes and writes back `diagrams.json`.
  * `partition_games()`: **Abstract method** implemented by subclasses.

#### `WorkbookBuilder` (`tools/builders/workbook.py`)
Subclass tailored for Yusupov-style fundamentals and tactical calculation workbooks:
* **Overridden Methods**:
  * `partition_games(games)`: Segregates games into:
    1. `"Theory"`: Illustrative instructional examples.
    2. `"Book_Exercises"`: In-book test positions (~12 positions).
    3. `"Lichess_Exercises"`: Supplementary tactical drills (~24 positions).
  * `calculate_exercise_points()`: Computes total available points and score thresholds (pass mark at 50%, good at 70%, excellent at 85%).
  * `verify_curriculum_counts(games)`: Asserts presence of theory examples and book exercises.

#### `RepertoireBuilder` (`tools/builders/repertoire.py`)
Subclass tailored for Lakdawala-style opening repertoire manuals:
* **Overridden Methods**:
  * `partition_games(games)`: Segregates games into:
    1. `"Repertoire_Tree"`: Master opening tree starting from Move 1.
    2. `"Model_Games"`: Complete master games with deep move-by-move Q&A dialogue.
    3. `"Exercises"`: Critical decision checkpoint positions.
  * `get_tabiya_diagrams()`: Extracts key opening tabiyas and critical transition positions.
  * `verify_repertoire_structure(games)`: Verifies that repertoire trees start at Move 1 and contain branched alternatives.

---

### 5.3 Domain Services & Quality Linters

* **`PGNUtilityService`** (`tools/pgn_utils.py`):
  Core PGN manipulation engine. Provides `create_game()`, `add_san_move()`, `add_uci_move()`, `add_branched_variation()`, `deduce_lichess_arrows()`, `format_arrows_comment()`, `check_unparsed_moves_in_comments()`, and `save_pgn_file()`.
* **`PGNValidationLinterService`** (`docs/validate_pgn.py`):
  Quality linter enforcing the 7 PGN standards. Strips visual tags, scans comments for unbranched SAN sequences or move numbers, checks for forbidden author names and book titles, verifies starting FEN declarations, and validates move legality.
* **`CurriculumAuditorService`** (`tools/audit_curriculum.py`):
  Repository-scale regression auditor. Evaluates AST integrity, comment purity, anonymization, and TeX formatting across all registered courses, compiling aggregate metrics into Markdown reports.
* **`BoardRenderingService`** (`tools/render_boards.py`):
  Pillow-based board compositing engine. Resolves FEN rows, places piece sprites with 0.95 square scaling, applies `[%csl]` highlights and `[%cal]` arrows, and caches image buffers.
* **`BorderSynthesisService`** (`tools/generate_bordered_board.py`):
  Generates solid board frames with coordinate typography centered in margins via `anchor='mm'`.
* **`LayoutVerificationGate`** (`tools/check_layout.py`):
  Geometry inspection gate utilizing PyMuPDF to extract text blocks, calculate page fill ratios (`fill_ratio >= 0.58`), and flag vertical whitespace distortion (> 45pt).

---

## 6. Data Flow and State Management Lifecycles

The pipeline progresses through five discrete, deterministic phases:

```
[Phase 1: CV Extraction] ---> [Phase 2: Schema & Boards] ---> [Phase 3: PGN & AST Gate]
                                                                        |
                                                                        v
[Phase 5: Audit & Rollout] <--- [Phase 4: LaTeX & Layout Gate] <---------+
```

### Phase 1: Computer Vision Ingestion and Template Classification
1. **Input**: Monograph PDF (`resources/books/*.pdf`).
2. `tools/extract_boards.py` rasterizes book pages at 300 DPI using PyMuPDF.
3. OpenCV detects board contours, filters duplicates, and slices each board into an 8x8 matrix of 64 square images.
4. `tools/cluster_mse.py` clusters square images by Mean Squared Error (< 300 pixel variance), generating `tools/piece_templates/clusters.json`.
5. Human-in-the-loop review in `tools/piece_templates/label_ui.html` labels unique clusters, saving `clusters_labeled.json`.
6. `tools/gen_fens.py` maps square coordinates back to classified pieces and reconstructs deterministic FEN strings into `diagrams.json`.

### Phase 2: Schema Normalization and Board Asset Synthesis
1. `BaseBuilder.standardize_diagrams()` calls `schema.py: load_and_standardize_diagrams()`.
2. Raw JSON entries are normalized into `DiagramEntry` dataclass instances, asserting FEN validity via `chess.Board(fen)`.
3. Standardized dictionary is saved back to `chapters/<course>/<chapter>/diagrams.json`.
4. `tools/generate_bordered_board.py` synthesizes `board_dark_bordered.png` (walnut) and `board_grayscale_bordered.png` (calibrated monochrome).
5. `tools/render_all_diagrams.py` and `tools/render_boards.py` composite pieces, highlights (`[%csl]`), and arrows (`[%cal]`), writing PNGs to `build/diagrams/` or `build/diagrams_grayscale/`.

### Phase 3: PGN Ingestion, Partitioning and AST Gating
1. `BaseBuilder.load_games_from_pgn()` loads game ASTs via `chess.pgn.read_game()`.
2. `partition_games()` separates games according to course archetype:
   - Fundamentals: `Theory`, `Book_Exercises`, `Lichess_Exercises`.
   - Repertoire: `Repertoire_Tree`, `Model_Games`, `Exercises`.
3. `tools/pgn_utils.py` enriches positions with visual directives (`[%csl]`, `[%cal]`), pedagogical takeaways, and interactive variation trees (`add_branched_variation()`).
4. `BaseBuilder.sync_pgn_artifacts()` writes:
   - Canonical Chapter PGN: `chapters/<course>/<chapter>/<chapter>.pgn`
   - Master Course PGN: `My Courses PGN Database/<course>/<chapter>.pgn`
   - Modular Sub-PGNs: `My Courses PGN Database/<course>/modules/ChapterXX_<Module>.pgn`
5. `BaseBuilder.validate_pgn_artifacts()` invokes `docs/validate_pgn.py`. All 7 quality standards must pass with 0 errors.

### Phase 4: LaTeX Generation, XeLaTeX Compilation and Layout Gate
1. LaTeX document (`<chapter>.tex`) is populated with macros from `templates/chess_macros.sty`:
   - Floating theory diagrams: `\theoryblock{<img_path>}{<caption>}{<text>}{<symbol>}{\theorydiagramscale}`
   - Exercise grids: `\exblock{<img_path>}{<label>}{<motif>}{<symbol>}` (6 diagrams per page across 2 full pages)
   - Multi-column solutions: `\begin{multicols}{2} \solutioncard{...} \end{multicols}` with `\ptbadge`
   - Scoring matrix: `booktabs` + `tabularx` rubric with centered `m{...}` columns
2. `BaseBuilder.compile_tex()` runs `xelatex -interaction=nonstopmode` twice with `TEXINPUTS=.;templates/`.
3. In grayscale mode, diagram references are redirected to `build/diagrams_grayscale/`.
4. `BaseBuilder.validate_layout()` calls `tools/check_layout.py`:
   - Checks log for `Overfull \hbox` and bad `Underfull \vbox` (badness 10000).
   - Validates `fill_ratio >= 0.58` across all theory pages.
   - Asserts no vertical gap stretching exceeds 45pt under `\flushbottom`.

### Phase 5: Repository Audit, Aggregation and Release Rollout
1. `tools/batch_rebuild.py` runs batch compilation across registered courses.
2. `tools/build_complete_course_pgn.py` concatenates all 24 individual chapter PGNs into `Complete_Course_All_Chapters.pgn`.
3. `tools/audit_curriculum.py` executes full repository regression testing across all 35 chapters and 1500+ games.
4. `tools/batch_rollout.py` automates git staging (`git add`) and commits chapter changes atomically.

---

## 7. Curriculum Quality Gates & Mathematical Invariants

Every compiled chapter must strictly satisfy seven mandatory Quality Gates before release:

```
[Gate 1: Move 1 Fidelity] ---> [Gate 2: AST Legality] ---> [Gate 3: Comment Purity]
                                                                     |
                                                                     v
[Gate 7: PGN Linter]    <--- [Gate 6: Anonymization]   <--- [Gate 5: Layout Budget]
```

### Gate 1: Move 1 Starting Position Fidelity
Every demonstrated game must start from **Move 1** (initial board position) whenever opening moves exist anywhere in the source literature, footnotes, or game index. Isolated diagram positions and tactical exercises are strictly initialized with `[SetUp "1"]` and `[FEN "..."]` and must carry the mandatory root comment declaration: `{ Position given as a starting diagram. }`.

### Gate 2: Full AST Move Legality (`python-chess`)
Every move in the mainline and all variation branches must be 100% legal according to standard FIDE rules verified via `chess.Board.legal_moves`. Check (`+`) and checkmate (`#`) markers must match board states exactly.

### Gate 3: Interactive Move Integrity & Zero-Moves-in-Comments
Comments exist solely for instructional prose, themes, and explanations. A comment must never contain unparsed moves, candidate variations, or refutations:
- Prohibited in comments: Numbered SAN (`1.e4`, `1...e5`), bare SAN sequences (`Nf3`, `Qxh7+`, `O-O`), and resignation refutations (`in view of ...`).
- Mandatory conversion: Every sequence mentioned by the author is parsed as a playable child variation (`node.add_variation()`).
- Resignation handling: When a player resigns, the mainline terminates on the resignation move with the official result (`1-0` or `0-1`), and all refutation lines branch as clickable sibling variations.
- Anti-evasion rule: Stripping move numbers with regular expressions (`re.sub`) to disguise moves from linters is an immediate gate failure.

### Gate 4: Self-Contained Pedagogy
A coach must be able to teach directly from the PGN without opening the PDF:
- Game-start root comments provide the thematic introduction before Move 1.
- Key moves explain tactical and positional reasoning.
- End-of-game comments provide clear takeaways.
- Practice exercises display the objective prompt before any solution moves.

### Gate 5: LaTeX Compilation & Visual Geometry Gate
- Compilation: Must compile cleanly with XeLaTeX with exit code 0.
- Fill Ratio: All theory pages must achieve `fill_ratio >= 0.58`.
- Page Budgeting:
  - 2 diagrams per page: Scaled with `\theorydiagramscale` (`0.86\linewidth`).
  - 3 diagrams per page: Scaled with `\theorythreedscale` (`0.70\linewidth`).
  - Exercises: Exactly 6 exercises per page across 2 full pages (`\diagramscale = 0.82\linewidth`).
  - Solutions & Scoring: 2-column layout with `\solutioncard` cards and `booktabs` scoring table flush on the final page.
- Box Errors: Zero `Overfull \hbox` and zero underfull boxes with badness 10000.
- Vertical Gaps: No vertical whitespace expansion exceeding 45pt under `\flushbottom`.

### Gate 6: Authorship Anonymization & Neutral Voice
- Cover page author attribution is strictly set to **"Garry Markus"**.
- Zero external book titles, publisher names, or author names in titles, headers, or footers.
- Zero first-person author pronouns (`"I"`, `"my"`, `"we"`, `"our"`).
- All PGN `[Annotator]` tags are strictly `"Chess Analysis"`.
- If the author was a player in an illustrative game, their name is replaced with `"White"` or `"Black"` in headers.

### Gate 7: Automated PGN Validation Linter
Every PGN file must pass `docs/validate_pgn.py` with exit code 0 before marking a module complete.

---

## 8. Exhaustive Repository Directory & Module Inventory

A comprehensive catalog of every file, tool, template, and database in the repository:

### 8.1 Core Builders & Orchestration (`tools/builders/`, `tools/`)
* [`tools/builders/__init__.py`](file:///d:/Projects/my-courses/tools/builders/__init__.py): Builder package exports and `get_builder()` dynamic factory.
* [`tools/builders/base.py`](file:///d:/Projects/my-courses/tools/builders/base.py): `BaseBuilder` abstract class defining the standardized compilation lifecycle.
* [`tools/builders/workbook.py`](file:///d:/Projects/my-courses/tools/builders/workbook.py): `WorkbookBuilder` archetype for Yusupov fundamentals courses.
* [`tools/builders/repertoire.py`](file:///d:/Projects/my-courses/tools/builders/repertoire.py): `RepertoireBuilder` archetype for Lakdawala opening repertoires.
* [`tools/builders/game_collection.py`](file:///d:/Projects/my-courses/tools/builders/game_collection.py): `GameCollectionBuilder` archetype for annotated game collections (`chernev_logical_chess`).
* [`tools/builders/calculation.py`](file:///d:/Projects/my-courses/tools/builders/calculation.py): `CalculationBuilder` archetype for calculation training courses (`ramesh_improve_your_chess`).
* [`tools/builders/endgame.py`](file:///d:/Projects/my-courses/tools/builders/endgame.py): `EndgameBuilder` archetype for endgame study courses (`basic_endings`).
* [`tools/builders/schema.py`](file:///d:/Projects/my-courses/tools/builders/schema.py): `DiagramEntry` dataclass and `load_and_standardize_diagrams()` loader.
* [`tools/standards.py`](file:///d:/Projects/my-courses/tools/standards.py): Shared canonical branding, author/book blocklists, and quality-gate patterns.
* [`tools/build_chapter.py`](file:///d:/Projects/my-courses/tools/build_chapter.py): Unified declarative CLI builder.
* [`tools/batch_rebuild.py`](file:///d:/Projects/my-courses/tools/batch_rebuild.py): Batch course and curriculum rebuild orchestrator.
* [`tools/batch_rollout.py`](file:///d:/Projects/my-courses/tools/batch_rollout.py): Asset propagation and Git commit automation runner.

### 8.2 PGN Processing & Quality Linters (`tools/`, `docs/`)
* [`tools/pgn_utils.py`](file:///d:/Projects/my-courses/tools/pgn_utils.py): Universal PGN utility library for AST manipulation, annotations, and linter warnings.
* [`docs/validate_pgn.py`](file:///d:/Projects/my-courses/docs/validate_pgn.py): Standalone PGN curriculum quality linter.
* [`tools/audit_curriculum.py`](file:///d:/Projects/my-courses/tools/audit_curriculum.py): Repository-wide quality and regression auditor.
* [`tools/audit_all.py`](file:///d:/Projects/my-courses/tools/audit_all.py): Sanity check script for LaTeX titlepages, unescaped hashes, and PGN comments.
* [`tools/audit_and_fix_lakdawala.py`](file:///d:/Projects/my-courses/tools/audit_and_fix_lakdawala.py): Automated text scrubber for Lakdawala repertoire files.
* [`tools/build_complete_course_pgn.py`](file:///d:/Projects/my-courses/tools/build_complete_course_pgn.py): Aggregates all 24 chapters into a unified master PGN.
* [`tools/generate_ch01_pgn.py`](file:///d:/Projects/my-courses/tools/generate_ch01_pgn.py): Programmatic AST builder for Chapter 01 master PGN.
* [`tools/sync_ch01.py`](file:///d:/Projects/my-courses/tools/sync_ch01.py): Synchronizes Chapter 01 master and modular PGNs with database.

### 8.3 Board Rendering & Graphic Generation (`tools/`, `resources/`)
* [`tools/render_boards.py`](file:///d:/Projects/my-courses/tools/render_boards.py): High-resolution board rendering engine using Pillow.
* [`tools/generate_bordered_board.py`](file:///d:/Projects/my-courses/tools/generate_bordered_board.py): Programmatic ChessBase-style bordered board generator.
* [`tools/render_all_diagrams.py`](file:///d:/Projects/my-courses/tools/render_all_diagrams.py): Batch diagram renderer across all curriculum chapters.
* [`tools/render_ch01_diagrams.py`](file:///d:/Projects/my-courses/tools/render_ch01_diagrams.py): Dedicated diagram renderer for Chapter 01 (color and grayscale).
* [`resources/boards/board_dark_bordered.png`](file:///d:/Projects/my-courses/resources/boards/board_dark_bordered.png): Warm walnut bordered chessboard asset.
* [`resources/boards/board_grayscale_bordered.png`](file:///d:/Projects/my-courses/resources/boards/board_grayscale_bordered.png): High-contrast grayscale bordered board asset.
* [`resources/assets/boards/bases.png`](file:///d:/Projects/my-courses/resources/assets/boards/bases.png): Clean 8x8 wooden chessboard playing field.
* [`resources/assets/pieces/bases/`](file:///d:/Projects/my-courses/resources/assets/pieces/bases/): Transparent PNG piece assets (Alpha set).
* [`resources/assets/pieces/custom_yellow/`](file:///d:/Projects/my-courses/resources/assets/pieces/custom_yellow/): Custom yellow piece assets.
* [`resources/assets/fonts/lmroman10-bold.otf`](file:///d:/Projects/my-courses/resources/assets/fonts/lmroman10-bold.otf): Latin Modern Roman Bold font asset.

### 8.4 Computer Vision & FEN Extraction Suite (`tools/`)
* [`tools/extract_boards.py`](file:///d:/Projects/my-courses/tools/extract_boards.py): 300 DPI page rasterization and OpenCV contour detection.
* [`tools/extract_diagrams.py`](file:///d:/Projects/my-courses/tools/extract_diagrams.py): PDF board detection and square extraction.
* [`tools/extract_memory.py`](file:///d:/Projects/my-courses/tools/extract_memory.py): In-memory board and square segmentation.
* [`tools/cluster_mse.py`](file:///d:/Projects/my-courses/tools/cluster_mse.py): Mean Squared Error square template clustering.
* [`tools/cluster_fast.py`](file:///d:/Projects/my-courses/tools/cluster_fast.py): Fast square clustering implementation.
* [`tools/classify_templates.py`](file:///d:/Projects/my-courses/tools/classify_templates.py): Visual template classifier.
* [`tools/map_clusters.py`](file:///d:/Projects/my-courses/tools/map_clusters.py): Cluster-to-piece mapper.
* [`tools/make_sheet.py`](file:///d:/Projects/my-courses/tools/make_sheet.py): OpenCV contact sheet generator.
* [`tools/gen_fens.py`](file:///d:/Projects/my-courses/tools/gen_fens.py): Deterministic FEN string reconstructor.
* [`tools/gate_and_report.py`](file:///d:/Projects/my-courses/tools/gate_and_report.py): Ground-truth comparison report generator.
* [`tools/print_stats.py`](file:///d:/Projects/my-courses/tools/print_stats.py): Cluster dark and edge ratio statistics printer.
* [`tools/piece_templates/label_ui.html`](file:///d:/Projects/my-courses/tools/piece_templates/label_ui.html): Human-in-the-loop web labeling interface.

### 8.5 LaTeX Document Architecture & Templates (`templates/`, `chapters/`)
* [`templates/chess_macros.sty`](file:///d:/Projects/my-courses/templates/chess_macros.sty): Package providing `\theoryblock`, `\exblock`, `\exblockB`, `\solutioncard`, `\ptbadge`, and tight list geometry.
* [`templates/booklet.tex`](file:///d:/Projects/my-courses/templates/booklet.tex): Master booklet template with linked Table of Contents and flushbottom flow.
* [`templates/puzzle_set.tex`](file:///d:/Projects/my-courses/templates/puzzle_set.tex): Master puzzle set template for exercise-only collections.
* [`templates/config.json`](file:///d:/Projects/my-courses/templates/config.json): Central layout configuration (margins, exercise widths, piece mappings).
* [`tools/check_layout.py`](file:///d:/Projects/my-courses/tools/check_layout.py): Geometric layout validator asserting fill ratios and scanning box badness.
* [`tools/check_all_layouts.py`](file:///d:/Projects/my-courses/tools/check_all_layouts.py): Mass layout validator across all compiled chapter PDFs.
* [`tools/verify_all_tex.py`](file:///d:/Projects/my-courses/tools/verify_all_tex.py): Comprehensive TeX source linter.
* [`tools/assemble_ch01.py`](file:///d:/Projects/my-courses/tools/assemble_ch01.py): Direct assembler for Chapter 01 color and grayscale booklets.
* [`tools/apply_2page_solutions.py`](file:///d:/Projects/my-courses/tools/apply_2page_solutions.py): Regex tool integrating two-page solution layouts into `assemble_ch01.py`.
* [`tools/convert_chapter.py`](file:///d:/Projects/my-courses/tools/convert_chapter.py): Migrates legacy minipage TeX chapters to floating `\theoryblock`.
* [`tools/fix_quotes.py`](file:///d:/Projects/my-courses/tools/fix_quotes.py): Injects Coach's Notes and blockquotes into TeX documents.
* [`tools/format_solutions.py`](file:///d:/Projects/my-courses/tools/format_solutions.py): Generates itemized solution lines for Lichess drills.
* [`analyze_pdfs.py`](file:///d:/Projects/my-courses/analyze_pdfs.py): PyMuPDF font and layout inspector.
* [`test_2page_runner.py`](file:///d:/Projects/my-courses/test_2page_runner.py): Prototype test harness for two-column multicols solution pages.

### 8.6 Specifications, Guidelines & Catalogs (`docs/`, root)
* [`courses.json`](file:///d:/Projects/my-courses/courses.json): Master curriculum course catalog.
* [`docs/ALGORITHM.md`](file:///d:/Projects/my-courses/docs/ALGORITHM.md): Six-phase generation pipeline (Steps A–F), PGN standards, and quality gates.
* [`docs/TEMPLATE.md`](file:///d:/Projects/my-courses/docs/TEMPLATE.md): LaTeX templates, zero-waste scaling standards, and PGN specifications.
* [`docs/USAGE.md`](file:///d:/Projects/my-courses/docs/USAGE.md): Quick-start commissioning form and pre-generation checklist.
* [`tools/update_docs.py`](file:///d:/Projects/my-courses/tools/update_docs.py): Automates documentation updates across ALGORITHM and TEMPLATE.
* [`tools/update_guidelines.py`](file:///d:/Projects/my-courses/tools/update_guidelines.py): Synchronizes curriculum guidelines and zero-waste rules.
* [`reports/curriculum_audit_report.md`](file:///d:/Projects/my-courses/reports/curriculum_audit_report.md): Master curriculum health report across all 35 chapters.
* [`pgn_audit_report.md`](file:///d:/Projects/my-courses/pgn_audit_report.md): PGN audit verification report.
* [`CHANGELOG.md`](file:///d:/Projects/my-courses/CHANGELOG.md): Project version and architecture change log.
* [`README.md`](file:///d:/Projects/my-courses/README.md): Repository introduction and quick links.

---

## 9. Current Catalog & Engineering Additions (v2.1+)

* **Course Catalog (`courses.json`)**: Tracks 8 courses across 5 archetypes (`fundamentals`, `opening_repertoire`, `game_collection`, `calculation`, `endgames`), with `get_builder()` enforcing explicit archetype dispatch in [`tools/builders/__init__.py`](file:///d:/Projects/my-courses/tools/builders/__init__.py).
* **Packaging & Testing**: [`pyproject.toml`](file:///d:/Projects/my-courses/pyproject.toml) and [`requirements.txt`](file:///d:/Projects/my-courses/requirements.txt) declare Python dependencies, while [`tests/`](file:///d:/Projects/my-courses/tests) provides automated `unittest`/`pytest` coverage for schema validation, builder routing/partitioning, PGN AST consolidation, PGN linting, and diagram `[%csl]`/`[%cal]` forwarding.
