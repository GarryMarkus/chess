# chess.courses — Next.js Chess Curriculum & Printable LaTeX Booklets

Interactive Next.js chess training platform backed by tournament-grade PGN archives and structured LaTeX workbook pipelines.

## Structure
- [`src/`](src/): Next.js App Router frontend, interactive SVG chessboard, PGN AST player, tactical exercise trainer, and `fanout.sh`-inspired 8-bit theme.
- [`courses.json`](courses.json): Central course registry shared by both the web app and LaTeX pipeline.
- [`My Courses PGN Database/`](My%20Courses%20PGN%20Database/): Canonical PGN source of truth with annotations, variations, and visual board markup (`[%csl]`, `[%cal]`).
- [`latex/`](latex/): Printable XeLaTeX booklet pipeline, templates, Python curriculum builders, and quality/layout tests.

## Getting Started (Web)
```bash
npm install
npm run dev
```

## Documentation & LaTeX Pipeline
- [`latex/ARCHITECTURE.md`](latex/ARCHITECTURE.md): Complete LaTeX/PGN system architecture.
- [`latex/docs/USAGE.md`](latex/docs/USAGE.md): Quick-start commissioning guide.
- [`latex/docs/ALGORITHM.md`](latex/docs/ALGORITHM.md): Quality gates, PGN standards, and layout rules.
- [`latex/docs/validate_pgn.py`](latex/docs/validate_pgn.py): Automated PGN AST validator.
