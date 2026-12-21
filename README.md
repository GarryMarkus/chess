<div align="center">

<img src="public/images/favicon.svg" alt="chess logo" width="48" height="48" />

# chess

**Interactive chess curriculum, annotated master games, tactical drills & printable XeLaTeX booklets.**

[![Live Site](https://img.shields.io/badge/live-chess.garrymarkus.xyz-fbbf24?style=flat-square&labelColor=0b0d15)](https://chess.garrymarkus.xyz)
[![Next.js](https://img.shields.io/badge/Next.js-16-ffffff?style=flat-square&logo=nextdotjs&logoColor=white&labelColor=0b0d15)](https://nextjs.org/)
[![JavaScript](https://img.shields.io/badge/JavaScript-JSX-f7df1e?style=flat-square&logo=javascript&logoColor=black&labelColor=0b0d15)](src/)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-v4-38bdf8?style=flat-square&logo=tailwindcss&logoColor=white&labelColor=0b0d15)](https://tailwindcss.com/)
[![chess.js](https://img.shields.io/badge/chess.js-1.4-34d399?style=flat-square&labelColor=0b0d15)](https://github.com/jhlywa/chess.js)
[![XeLaTeX](https://img.shields.io/badge/XeLaTeX-53_booklets-94a3b8?style=flat-square&labelColor=0b0d15)](latex/)
[![GitHub Pages](https://img.shields.io/badge/deploy-GitHub_Pages-60a5fa?style=flat-square&logo=githubpages&logoColor=white&labelColor=0b0d15)](.github/workflows/deploy.yml)

[Explore the site](https://chess.garrymarkus.xyz) · [Architecture](#architecture) · [Curriculum](#learning-tracks) · [Getting Started](#getting-started) · [LaTeX Pipeline](#latex-pipeline)

</div>

---

## Learning Tracks

| Beginner | Intermediate | Upper Intermediate | Advanced |
| :---: | :---: | :---: | :---: |
| <img src="public/images/editorial/beginner_kids.webp" alt="Beginner track" width="220" /> | <img src="public/images/editorial/tactics_battery.webp" alt="Intermediate track" width="220" /> | <img src="public/images/editorial/fundamentals_simul.webp" alt="Upper Intermediate track" width="220" /> | <img src="public/images/editorial/calculation_street.webp" alt="Advanced track" width="220" /> |
| `0 modules` · Coming soon | **`46 modules`** · Live | **`6 modules`** · Live | **`1 module`** · Live |
| Piece movement, rules & basic mates | Tactics, endgames & master games | Positional play & opening systems | Dynamic positions & deep calculation |

<details>
<summary><strong>Live Course & Module Breakdown (53 Ready Modules)</strong></summary>

| Track | Course | Live Modules | Type | PDF Booklet |
| :--- | :--- | :---: | :--- | :---: |
| Intermediate | Core Tactical Motifs & Checkmates | `16` | Workbook | Grayscale + Color |
| Intermediate | Essential Endgame Studies | `1` *(176 diagrams)* | Endgames | Grayscale + Color |
| Intermediate | Move-by-Move Instructive Games | `29` | Annotated Games | Grayscale + Color |
| Upper Intermediate | Structured Chess Fundamentals I | `6` | Fundamentals | Grayscale + Color |
| Advanced | Calculation & Analytical Method | `1` | Calculation | Grayscale + Color |

*Additional planned tracks/courses in [`courses.json`](courses.json): Beginner Foundations, Structured Chess Fundamentals II, White Opening System (`1.d4 & Bf4`), and Universal Black Defense (`1...d6`).*

</details>

---

## Architecture

A single central registry ([`courses.json`](courses.json)) and canonical PGN archive ([`My Courses PGN Database/`](My%20Courses%20PGN%20Database/)) power both the interactive web app and the printable booklet pipeline.

```mermaid
flowchart LR
    subgraph Sources ["Canonical Content"]
        C["courses.json"]
        P["My Courses PGN Database"]
        R["resources (boards, pieces, fonts)"]
    end

    subgraph Latex ["Python & XeLaTeX Pipeline"]
        D["render_all_diagrams.py"]
        X["xelatex (2-pass)"]
        GS["53 Grayscale PDFs (~81 MB)"]
        CL["53 Color PDFs (~579 MB)"]
    end

    subgraph Web ["Next.js 16 Static App"]
        PP["scripts/prepare-pdfs.mjs"]
        APP["src/ (App Router, JS/JSX)"]
        OUT["./out Static Export (71 routes)"]
    end

    subgraph Deploy ["Hosting"]
        GH["GitHub Actions -> Pages"]
        DNS["GoDaddy CNAME -> chess.garrymarkus.xyz"]
    end

    C --> APP
    P --> APP
    C --> D
    R --> D
    D --> X
    X --> GS
    X --> CL
    GS --> PP
    PP --> APP
    APP --> OUT
    OUT --> GH
    GH --> DNS
```

---

## Design & Features

| Aspect | Details |
| :--- | :--- |
| **Interactive Board** | Drag-and-drop & click-to-move, promotion picker, right-click square highlights & arrows (including knight L-jumps), smooth piece gliding, capture ghosts, board flip, and wrong-move feedback ([`ChessBoard.jsx`](src/components/ChessBoard.jsx)) |
| **PGN AST Player** | Custom PGN splitter, tokenizer, recursive RAV move-tree builder, NAG symbols, and `[%csl]` / `[%cal]` board markup backed by `chess.js` ([`pgnParser.js`](src/lib/pgnParser.js)) |
| **Study Workbench** | 3-pane docked layout with Study, Exercises, and free Analysis modes, keyboard shortcuts (`←` / `→` / `Space` / `F` / `Ctrl+K`), collapsible theme patterns, visual score bar, and module PDF links ([`LessonWorkspace.jsx`](src/components/LessonWorkspace.jsx)) |
| **Visual Navigation** | 4-track ladder switcher, difficulty bars, progress rings/bars synced via `localStorage`, and status-dot navigation with minimal text clutter ([`TrackRoadmap.jsx`](src/components/TrackRoadmap.jsx)) |
| **Backdrop & Identity** | Animated 8-bit pixel solar-system canvas with extended orbit rings ([`LandscapeBackground.jsx`](src/components/LandscapeBackground.jsx)) and a flat, adaptive geometric chess rook logo ([`logo-mark.svg`](public/images/logo-mark.svg) / [`favicon.svg`](public/images/favicon.svg)) |

### Typography & Palette

- **Display:** `Fraunces` — editorial titles
- **UI & Reading Prose:** `Bricolage Grotesque` — including the bold split uppercase gradient hero title
- **Notation, Coordinates & Scores:** `Martian Mono` — wide Swiss-clock monospace for moves (`1. e4 e5`, `Nxf7+`) and badges
- **Palette:** `Obsidian #050712` · `Surface #111319` · `Gold #fbbf24` · `Success #34d399` · `Error #f87171`

---

## Board & Sprite Assets

| Dark Walnut Board | Grayscale Print Board | Editorial Gallery Sample |
| :---: | :---: | :---: |
| <img src="public/chess/board_dark_bordered.png" alt="Dark walnut chessboard" width="180" /> | <img src="public/chess/board_grayscale_bordered.png" alt="Grayscale print chessboard" width="180" /> | <img src="public/images/editorial/master_games_1914.webp" alt="Classical tournament hall" width="220" /> |

---

## Getting Started

```bash
npm install
npm run dev
```

Build the static export (`./out`):

```bash
npm run build
```

Both `dev` and `build` automatically run [`scripts/prepare-pdfs.mjs`](scripts/prepare-pdfs.mjs) to copy all 53 `*_grayscale.pdf` booklets from `latex/chapters/` into gitignored `public/module-pdfs/`.

---

## Repository Structure

```text
.
├── .github/workflows/deploy.yml   # GitHub Pages build & deploy workflow
├── courses.json                   # Shared course registry (web + LaTeX)
├── My Courses PGN Database/       # Canonical annotated PGN archives
├── public/
│   ├── CNAME                      # chess.garrymarkus.xyz
│   ├── .nojekyll                  # Serve _next/ assets on GitHub Pages
│   ├── chess/                     # Board textures & piece sprites
│   └── images/                    # Editorial covers, rook logo & adaptive favicon
├── scripts/
│   └── prepare-pdfs.mjs           # Copies module PDFs into public/module-pdfs/
├── src/
│   ├── app/                       # Next.js App Router pages, robots.js, sitemap.js
│   ├── components/                # ChessBoard, LessonWorkspace, TrackRoadmap, etc.
│   └── lib/                       # curriculum.js, pgnParser.js, tracks.js, progress.js
├── latex/
│   ├── chapters/                  # Module .tex sources, diagrams.json & PDFs
│   ├── templates/                 # XeLaTeX templates, chess_macros.sty & config.json
│   ├── tools/                     # Diagram renderers, builders & layout checks
│   └── docs/                      # Usage, algorithm & validation specs
└── resources/                     # Source board textures, fonts & reference books
```

---

## LaTeX Pipeline

Render board diagrams and compile printable booklets locally:

```bash
# Render color diagrams (pass --grayscale for laser-print diagrams)
python latex/tools/render_all_diagrams.py

# Build a single chapter (add --grayscale for grayscale output)
python latex/tools/build_chapter.py --course yusupov_fundamentals_1 --chapter 1 --all
```

*(Color diagrams and non-grayscale PDFs are gitignored to keep repository size lean; grayscale booklets are tracked and published with the web app.)*

---

## Deployment (GitHub Pages + GoDaddy)

Configured in [`next.config.mjs`](next.config.mjs) (`output: "export"`, `trailingSlash: true`, `images: { unoptimized: true }`).

1. Push to `main` — [`.github/workflows/deploy.yml`](.github/workflows/deploy.yml) runs `npm ci && npm run build` and deploys `./out` (71 static routes, `CNAME`, `.nojekyll`, `robots.txt`, `sitemap.xml`, and 53 module PDFs).
2. In **GoDaddy DNS** for `garrymarkus.xyz`, add:
   - **Type:** `CNAME`
   - **Name:** `chess`
   - **Value:** `garrymarkus.github.io`
3. In **GitHub → Settings → Pages**, set **Source** to `GitHub Actions`, custom domain to `chess.garrymarkus.xyz`, and enable **Enforce HTTPS**.

---

## Documentation

- [`latex/ARCHITECTURE.md`](latex/ARCHITECTURE.md) — Complete LaTeX/PGN system architecture
- [`latex/docs/USAGE.md`](latex/docs/USAGE.md) — Quick-start commissioning guide
- [`latex/docs/ALGORITHM.md`](latex/docs/ALGORITHM.md) — Quality gates, PGN standards & layout rules
- [`latex/docs/validate_pgn.py`](latex/docs/validate_pgn.py) — Automated PGN AST validator
