import os

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 1. Update docs/USAGE.md
usage_path = os.path.join(REPO_ROOT, "docs", "USAGE.md")
with open(usage_path, "r", encoding="utf-8") as f:
    usage_text = f.read()

old_usage_item = "9. **Layout & Compilation (For Booklets)**: Run `tools/build.py` to ensure clean XeLaTeX compilation and zero underfull/overfull box warnings via `tools/check_layout.py` (`fill_ratio >= 0.58` on theory pages)."
new_usage_item = (
    "9. **Layout & Compilation (For Booklets)**: Run `tools/build.py` or chapter assemble scripts to ensure clean XeLaTeX compilation and zero underfull/overfull box warnings via `tools/check_layout.py` (`fill_ratio >= 0.58` on theory pages). Exactly zero half-empty pages. Follow the mathematically budgeted page structure: 2 diagrams per theory page (scaled with `\\theorydiagramscale`), 3 diagrams per theory page when needed (scaled with `\\theorythreedscale`), 6 exercises per page across 2 full pages (scaled with `\\diagramscale`), and a dense 2-column solutions + scoring rubric section flush on the final page.\n"
    "10. **Automated Validation**: Run `python docs/validate_pgn.py <path_to_pgn>` to verify zero linter errors before completion.\n"
    "11. **Source Fidelity & Zero Padding**: Maintain 100% exact fidelity to the source book structure, instructions, point values, and test rubrics. Purge all external padding, third-party Lichess puzzles, and AI-generated filler."
)

if old_usage_item in usage_text:
    # replace 9 and 10
    target_block = old_usage_item + "\n10. **Automated Validation**: Run `python docs/validate_pgn.py <path_to_pgn>` to verify zero linter errors before completion."
    usage_text = usage_text.replace(target_block, new_usage_item)
    usage_text = usage_text.replace(
        "### Change Log\n- 2026-10-20: PGN standards added",
        "### Change Log\n- 2026-11-07: Added zero-waste layout standards, diagram scaling macros, and exact source fidelity rules\n- 2026-10-20: PGN standards added"
    )
    with open(usage_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(usage_text)
    print("Updated docs/USAGE.md")
else:
    print("Could not find target in docs/USAGE.md")

# 2. Update docs/TEMPLATE.md
template_path = os.path.join(REPO_ROOT, "docs", "TEMPLATE.md")
with open(template_path, "r", encoding="utf-8") as f:
    tpl_text = f.read()

old_page_budget = """### Page Setup, Theory Budget & Anti-Vertical-Gap Standards
The document uses `\\flushbottom` for consistent two-sided typography. To prevent LaTeX from artificially expanding vertical spacing (`\\parskip`, `\\itemsep`) into huge gaps:
1. **List Environments**: Must use tight spacing (`[noitemsep,topsep=2pt]`), globally configured in `chess_macros.sty` via `\\setlist`.
2. **Page 1 Layout Budget**: Accommodates Title + Intro (max 2 paragraphs) + Enumerate + exactly **TWO** diagrams (Diagram 1 and Diagram 2). Diagram 1 annotations must remain concise (~6-10 lines) so Diagram 2 never overflows.
3. **Pages 2 and 3 Layout Budget**: Exactly **THREE** diagrams per page (or 2 diagrams with deep game analysis).
4. **Coach's Note Placement**: Belongs at the end of the theory section (bottom of Page 3 below the final diagram) where natural vertical space exists. Never place a Coach's Note on Page 1 if 2 diagrams are present.
5. **No Blind `\\clearpage`**: Never place a `\\clearpage` that creates an under-filled theory page (`fill_ratio < 0.58`).

### Coach's Notes / Educational Padding
To solve LaTeX vertical gap pagination issues, theoretical sections are padded with rich, meticulously accurate supplementary chess explanations. These must be formatted distinctly as prominent blockquotes:
```latex
\\begin{quote}
\\textit{\\textbf{Coach's Note:} When the opposing king steps away from the blocking square onto the bishop or rook file to play for stalemate, immediately look for a mating net with your king and queen.}
\\end{quote}
```

### Diagram Blocks
The macro `\\theoryblock` ensures diagrams and their accompanying text float elegantly without manual spacing overrides (`\\vspace`). It uses the `figure` environment to allow LaTeX to manage page breaks.

- **Theory Block (`\\theoryblock`)**: 
  Usage: `\\theoryblock{image_path}{caption}{text}{symbol}{image_width}`
- **Exercise Block (`\\exblock`)**:
  Wrapped in a `0.48\\textwidth` minipage to allow two side-by-side. The layout script relies on `config.json` parameters."""

new_page_budget = """### Page Setup, Zero-Waste Geometry & Diagram Scaling Standards
The document uses `\\flushbottom` for consistent two-sided typography. To achieve zero half-empty pages, zero orphan pages, and exact book fidelity:
1. **Diagram Scaling Macros**:
   - `\\theorydiagramscale`: Set to `0.86\\linewidth` for 2-diagram theory pages.
   - `\\theorythreedscale`: Set to `0.70\\linewidth` for 3-diagram theory pages.
   - `\\diagramscale`: Set to `0.82\\linewidth` for exercises (grid of 6 per page).
2. **Page Budgeting & Flow**:
   - **Theory Pages**: Size diagrams and verbatim instruction blocks flush to the page footer. No artificial AI padding or synthetic filler notes; layout is balanced mathematically using the scaling macros.
   - **Exercises**: Exactly 6 exercises per page across 2 full pages (12 total for Yusupov chapters), arranged cleanly in 3 rows of 2 diagrams (`0.48\\textwidth` minipages) with `\\vspace{0.35cm}` separation and `\\clearpage` between pages.
   - **Solutions & Scoring**: 2-column format using `\\begin{multicols}{2}` with tight item separation (`itemsep=1.2pt`), followed by a centered scoring table (`p{0.48\\linewidth}` max column width) and pass/fail advice, filling the final page flush without creating orphan pages.
3. **No Underfull Pages**: Every content page must satisfy `fill_ratio >= 0.58` and compile with zero `\\hbox`/`\\vbox` warnings via `tools/check_layout.py`."""

if old_page_budget in tpl_text:
    tpl_text = tpl_text.replace(old_page_budget, new_page_budget)
    tpl_text = tpl_text.replace("│   │   │   ├── lichess_exercises.json\n", "")
    tpl_text = tpl_text.replace(
        "### Change Log\n- 2026-10-20: PGN standards added",
        "### Change Log\n- 2026-11-07: Added zero-waste layout standards, diagram scaling macros, and exact source fidelity rules\n- 2026-10-20: PGN standards added"
    )
    with open(template_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(tpl_text)
    print("Updated docs/TEMPLATE.md")
else:
    print("Could not find old_page_budget in docs/TEMPLATE.md")
