# chess — Interactive Chess Curriculum & Printable LaTeX Booklets

Interactive Next.js (JavaScript & JSX) chess training platform deployed to [`https://chess.garrymarkus.xyz`](https://chess.garrymarkus.xyz), backed by tournament-grade PGN archives and a printable XeLaTeX booklet pipeline.

## Structure
- [`src/`](src/): Next.js 16 App Router frontend (pure JavaScript/JSX, Tailwind CSS v4) with an interactive chessboard (`chess.js`), PGN AST viewer (`[%csl]` / `[%cal]`), tactical exercise trainer, visual track roadmaps, `Ctrl+K` quick jump palette, `localStorage` progress tracking, and an animated pixel solar-system backdrop.
- [`scripts/prepare-pdfs.mjs`](scripts/prepare-pdfs.mjs): Pre-dev/pre-build step that copies the 53 generated `*_grayscale.pdf` module booklets from `latex/chapters/` into gitignored `public/module-pdfs/`.
- [`public/`](public/): Static assets, board/piece sprites, editorial covers, minimal geometric chess rook logo ([`logo-mark.svg`](public/images/logo-mark.svg)) and adaptive favicon ([`favicon.svg`](public/images/favicon.svg)), plus GitHub Pages config (`CNAME`, `.nojekyll`).
- [`courses.json`](courses.json): Central course registry shared by both the web app and the LaTeX pipeline.
- [`My Courses PGN Database/`](My%20Courses%20PGN%20Database/): Canonical PGN source of truth with annotations, variations, and visual board markup.
- [`latex/`](latex/): Printable XeLaTeX booklet pipeline, templates, Python curriculum builders, and quality/layout tests.
- [`.github/workflows/deploy.yml`](.github/workflows/deploy.yml): GitHub Pages static deployment workflow (`main` → `./out`).

## Typography & Design
- **Display:** `Fraunces` (editorial titles)
- **UI & Reading Prose:** `Bricolage Grotesque` (including the bold split gradient hero title)
- **Notation, Coordinates & Scores:** `Martian Mono`
- Loaded via `next/font/google` in [`src/app/layout.jsx`](src/app/layout.jsx).

## Getting Started (Web)
```bash
npm install
npm run dev
```

Build the static export (`./out`):
```bash
npm run build
```

Both `dev` and `build` automatically run `scripts/prepare-pdfs.mjs` first.

## Deployment (GitHub Pages + GoDaddy)
Configured in [`next.config.mjs`](next.config.mjs) with `output: "export"`, `trailingSlash: true`, and `images: { unoptimized: true }`.
- Pushes to `main` build and publish `./out` (including `CNAME`, `.nojekyll`, `robots.txt`, `sitemap.xml`, and module PDFs) via [`.github/workflows/deploy.yml`](.github/workflows/deploy.yml).
- GoDaddy DNS: `CNAME` record `chess` → `garrymarkus.github.io`.

## Documentation & LaTeX Pipeline
- [`latex/ARCHITECTURE.md`](latex/ARCHITECTURE.md): Complete LaTeX/PGN system architecture.
- [`latex/docs/USAGE.md`](latex/docs/USAGE.md): Quick-start commissioning guide.
- [`latex/docs/ALGORITHM.md`](latex/docs/ALGORITHM.md): Quality gates, PGN standards, and layout rules.
- [`latex/docs/validate_pgn.py`](latex/docs/validate_pgn.py): Automated PGN AST validator.
