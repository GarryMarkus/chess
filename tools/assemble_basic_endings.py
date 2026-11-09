#!/usr/bin/env python3
r"""
assemble_basic_endings.py - Assemble publication-grade Basic Endings For Beginners booklets (color & grayscale).

Guarantees:
- Table of Contents restricted strictly to major categories (\setcounter{tocdepth}{1}), fitting cleanly on Page i.
- Clean two-tier heading hierarchy: Level 1 (\section*{N. Category}) and Level 2 (\textbf{\normalsize Position X: Descriptive Title}).
- Zero bracketed tags, zero orphan margin letters/numbers, zero repeated headings, zero horizontal dividers.
- Strict third-person instructional voice throughout.
- Disciplined page budgeting: 2 positions per page (or 3 compact positions, or dedicated pages for tall endgames),
  balanced with \vspace{\fill} to eliminate all half-empty page voids.
- Identical output across color and grayscale editions.
"""

import os
import sys
import json
import re

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CH_DIR = os.path.join(REPO_ROOT, "chapters", "basic_endings", "Basic_Endings_For_Beginners")
DIAG_FILE = os.path.join(CH_DIR, "diagrams.json")

MODULE_RANGES = [
    ("Elementary Checkmates", 1, 4),
    ("Pawn Endgames", 5, 15),
    ("Knight Endgames", 16, 36),
    ("Bishop Endgames", 37, 67),
    ("Rook Endgames", 68, 128),
    ("Queen Endgames", 129, 176),
]

EVAL_MAP = {
    '+-': r'\evalww{}',
    '-+': r'\evalbb{}',
    '+=': r'\evalw{}',
    '=+': r'\evalb{}',
    '=': r'\evaleq{}',
    '½-½': r'\evaleq{}',
    '1/2-1/2': r'\evaleq{}',
}

PUA_MAP = {
    '\ue00d': r'(\(\Delta\))',
    '\ue00a': r'\evalww{}',
    '\ue01d': r'\evalww{}',
}


def clean_commentary_voice(text: str) -> str:
    """Enforce strictly objective third-person instructional voice."""
    replacements = [
        (r'\bmy own\b', 'the'),
        (r'\bmy game\b', 'the game'),
        (r'\bmy opponent\b', 'the opponent'),
        (r'\bmy analysis\b', 'objective analysis'),
        (r'\bin this game of mine\b', 'in this game'),
        (r'\bas I explained\b', 'as explained'),
        (r'\bI was young\b', 'in early years'),
        (r'\bI played\b', 'White played'),
        (r'\bI found\b', 'the solution was found'),
        (r'\bour theme\b', 'the theme'),
        (r'\bwe recommend that you read\b', 'it is recommended to read'),
        (r'\bwe recommend\b', 'it is recommended'),
        (r'\bwe shall\b', 'one can'),
        (r'\bwe have\b', 'there is'),
        (r'\bwe can\b', 'one can'),
        (r'\bwe see\b', 'one sees'),
        (r'\bI\b', 'White'),
        (r'\bwe\b', 'one'),
        (r'\bour\b', 'the'),
        (r'\bmy\b', 'the'),
        (r'\bme\b', 'White'),
    ]
    res = text
    for pat, rep in replacements:
        res = re.sub(pat, rep, res, flags=re.IGNORECASE)
    return res


def format_moves_and_evals(raw: str) -> str:
    raw = clean_commentary_voice(raw)
    for pua_char, rep in PUA_MAP.items():
        raw = raw.replace(pua_char, f" {rep} ")
    raw = re.sub(r'[\ue000-\uf8ff]', '', raw)
    raw = raw.replace('#', r'\#')
    raw = raw.replace('%', r'\%')
    raw = raw.replace('&', r'\&')
    raw = raw.replace('_', r'\_')

    for ev, macro in EVAL_MAP.items():
        raw = raw.replace(ev, f" {macro} ")

    move_re = re.compile(r'\b(?:\d+\s*\.{1,3}\s*)?[KQRBN]?[a-h]?[1-8]?x?[a-h][1-8](?:=[QRBN])?[\+!\?\\#]*(?=\s|[,\.;:\]\)]|$)')

    def repl_bold(m):
        m_str = m.group(0).strip()
        m_str = re.sub(r'(\d+\.{1,3})\s*', r'\1~', m_str)
        return r'\textbf{' + m_str + r'}'

    formatted = move_re.sub(repl_bold, raw)
    formatted = re.sub(r'"([^"]*)"', r"``\1''", formatted)
    lines = [l.strip() for l in formatted.split('\n') if l.strip()]
    return ' '.join(lines)


def format_latex_with_sidelines(raw_text: str) -> str:
    """Format prose text and set off side lines with hanging indentation."""
    # Strip page markers, title tags, and orphan coordinates
    raw = re.sub(r'<<<PAGE_\d+>>>', '', raw_text)
    raw = re.sub(r'\bBasic Ending\b', '', raw)
    # Strip stray single coordinate letters/numbers on their own lines
    raw = re.sub(r'(?m)^\s*[a-h1-8]\s*$', '', raw)
    # Strip coordinate ladders
    raw = re.sub(r'a\s*\n\s*b\s*\n\s*c\s*\n\s*d\s*\n\s*e\s*\n\s*f\s*\n\s*g\s*\n\s*h\s*\n\s*8\s*\n\s*7\s*\n\s*6\s*\n\s*5\s*\n\s*4\s*\n\s*3\s*\n\s*2\s*\n\s*1', '', raw)

    placeholders = []

    def is_chess_variation(content: str) -> bool:
        return bool(re.search(r'\b(?:\d+\s*\.{1,3}\s*)?[KQRBN]?[a-h]?[1-8]?x?[a-h][1-8]', content))

    def save_bracket(m):
        content = m.group(1).strip()
        if is_chess_variation(content):
            idx = len(placeholders)
            placeholders.append(('bracket', content))
            return f" XZYSIDELINEXZY{idx}XZYENDXZY "
        else:
            # Non-move bracket (e.g. tag): remove brackets and keep as natural text
            return f" {content} "

    raw_sub = re.sub(r'\[([^\]]+)\]', save_bracket, raw)

    def check_paren(m):
        content = m.group(1).strip()
        if re.match(r'^\s*\d+\.{1,3}\s*[KQRBN]?[a-h]', content):
            idx = len(placeholders)
            placeholders.append(('paren', content))
            return f" XZYSIDELINEXZY{idx}XZYENDXZY "
        return m.group(0)

    raw_sub = re.sub(r'\(([^\)]+)\)', check_paren, raw_sub)

    main_formatted = format_moves_and_evals(raw_sub)

    for idx, (kind, content) in enumerate(placeholders):
        formatted_content = format_moves_and_evals(content)
        sideline_tex = f"\n\\sideline{{{formatted_content}}}\n\\noindent "
        main_formatted = main_formatted.replace(f"XZYSIDELINEXZY{idx}XZYENDXZY", sideline_tex)

    return main_formatted


def estimate_pos_height(pid: int, d: dict, is_three_page: bool = False) -> float:
    """Estimate physical height in cm on an A4 page."""
    if pid in [118.1, 118.2]:
        return 20.0
    raw = d['raw_text']
    sq = len(re.findall(r'\[([^\]]+)\]', raw))
    chars = len(raw)
    lines = (chars / 50.0) + (sq * 2.2)
    text_h = max(2.0, lines * 0.42)
    diag_h = 5.2 if is_three_page else 6.6
    return max(diag_h, text_h) + 1.2


def plan_category_pages(cat_name: str, pids: list, diags: dict) -> list:
    """
    Partition positions onto pages using dynamic programming
    to ensure balanced page heights, zero orphans, and zero half-empty pages.
    """
    n = len(pids)
    PAGE_MAX = 24.6
    memo = {}

    def solve(idx, is_first):
        if idx == n:
            return (0, [])
        state = (idx, is_first)
        if state in memo:
            return memo[state]

        limit = PAGE_MAX - (1.6 if is_first else 0.0)

        if pids[idx] == 118:
            cost_rem, plan_rem = solve(idx + 1, False)
            memo[state] = (cost_rem, [[118.1], [118.2]] + plan_rem)
            return memo[state]

        best_cost = float('inf')
        best_plan = None

        for take in range(1, 4):
            if idx + take > n:
                break
            if 118 in pids[idx:idx+take] and take > 1:
                break

            sub_pids = pids[idx:idx+take]
            is_three = (take == 3)
            cur_h = sum(estimate_pos_height(p, diags[str(p)], is_three) for p in sub_pids)

            if cur_h > limit:
                break

            if take == 1:
                if cur_h >= 14.5:
                    page_cost = 0.5
                else:
                    page_cost = 100000.0  # strictly forbid orphan short positions
            elif take == 2:
                page_cost = 0.0
                if cur_h < 15.0:
                    page_cost += (15.0 - cur_h) * 1.5
            elif take == 3:
                page_cost = 0.4

            cost_rem, plan_rem = solve(idx + take, False)
            total = page_cost + cost_rem

            if total < best_cost:
                best_cost = total
                best_plan = [sub_pids] + plan_rem

        memo[state] = (best_cost, best_plan)
        return memo[state]

    _, plan = solve(0, True)
    return plan


def build_position_block(diag_id: int, data: dict, img_dir: str, is_three_page: bool = False) -> str:
    to_move = data.get('to_move', 'White')
    to_move_symbol = r"\(\square\)" if to_move == "White" else r"\(\blacksquare\)"
    title = data.get('title', f"Position {diag_id}").strip()
    clean_title = title.replace('#', r'\#').replace('%', r'\%').replace('&', r'\&').replace('_', r'\_')

    raw_text = data['raw_text']
    formatted_text = format_latex_with_sidelines(raw_text)

    # Adaptive column widths for extremely long positions (> 1800 chars)
    if len(raw_text) > 1800:
        left_w = "0.34\\textwidth"
        right_w = "0.63\\textwidth"
        scale_macro = r"0.80\linewidth"
    elif is_three_page:
        left_w = "0.42\\textwidth"
        right_w = "0.55\\textwidth"
        scale_macro = r"\theorythreedscale"
    else:
        left_w = "0.42\\textwidth"
        right_w = "0.55\\textwidth"
        scale_macro = r"\theorydiagramscale"

    # Strictly uniform Level 2 header: \textbf{\normalsize Position X: Descriptive Title}
    block = rf"""\noindent\begin{{minipage}}{{\linewidth}}
  \textbf{{\normalsize Position {diag_id}: {clean_title}}}\par
  \vspace{{0.12cm}}
  \begin{{minipage}}[t]{{{left_w}}}
    \vspace{{0pt}}
    \centering
    \begin{{minipage}}{{{scale_macro}}}
      \makebox[\linewidth][r]{{{to_move_symbol}}}\par
      \vspace{{1pt}}
      \includegraphics[width=\linewidth]{{{img_dir}/{diag_id}.png}}
    \end{{minipage}}
  \end{{minipage}}\hfill
  \begin{{minipage}}[t]{{{right_w}}}
    \vspace{{0pt}}
    \raggedright
    {{\small
    {formatted_text}
    }}
  \end{{minipage}}
\end{{minipage}}"""
    return block


def generate_booklet(img_dir: str) -> str:
    with open(DIAG_FILE, "r", encoding="utf-8") as f:
        diags = json.load(f)

    preamble = r"""\documentclass[12pt,twoside]{article}
\usepackage[a4paper, margin=2.0cm]{geometry}
\usepackage{fontspec}
\usepackage{microtype}
\usepackage{fancyhdr}
\usepackage{tocloft}
\usepackage{booktabs}
\usepackage{tabularx}
\usepackage{array}
\usepackage{graphicx}
\usepackage{needspace}
\usepackage{chess_macros}

\raggedright
\raggedbottom
\pagestyle{plain}
\renewcommand{\headrulewidth}{0pt}
\renewcommand{\footrulewidth}{0pt}

% TOC formatting: strictly major categories only
\setcounter{tocdepth}{1}
\setlength{\cftbeforesecskip}{0.45cm}

\renewcommand{\theorydiagramscale}{0.86\linewidth}
\providecommand{\theorythreedscale}{0.72\linewidth}
\renewcommand{\diagramscale}{0.82\linewidth}
\setlength{\columnsep}{1.2cm}

\begin{document}

\begin{titlepage}
    \centering
    \vspace*{7.5cm}
    {\Huge \textbf{Basic Endings For Beginners}\par}
    \vspace{1.5cm}
    {\Large GarryMarkus\par}
    \vfill
\end{titlepage}

\clearpage
\pagenumbering{roman}
\tableofcontents
\clearpage

\pagenumbering{arabic}
\setcounter{page}{1}
"""
    doc_parts = [preamble]

    for cat_idx, (cat_name, start_id, end_id) in enumerate(MODULE_RANGES, 1):
        numbered_cat = f"{cat_idx}. {cat_name}"
        doc_parts.append(f"% =========================================================================")
        doc_parts.append(f"% Category: {numbered_cat}")
        doc_parts.append(f"% =========================================================================")
        doc_parts.append(f"\\section*{{{numbered_cat}}}")
        doc_parts.append(f"\\addcontentsline{{toc}}{{section}}{{{numbered_cat}}}")
        doc_parts.append(r"\vspace{0.25cm}")

        pos_ids = list(range(start_id, end_id + 1))
        page_plan = plan_category_pages(cat_name, pos_ids, diags)

        for page_pids in page_plan:
            if page_pids == [118.1]:
                d118 = diags['118']
                raw = d118['raw_text']
                if '<<<PAGE_61>>>' in raw:
                    parts = raw.split('<<<PAGE_61>>>')
                else:
                    split_idx = raw.find('16...Rh1')
                    if split_idx != -1:
                        parts = [raw[:split_idx], raw[split_idx:]]
                    else:
                        parts = [raw[:len(raw)//2], raw[len(raw)//2:]]
                p1_text = format_latex_with_sidelines(parts[0])
                topic = d118.get('title', 'What to Do If a Pawn on 7th Rank Has No Purpose?').strip()
                clean_topic = topic.replace('#', r'\#').replace('%', r'\%').replace('&', r'\&').replace('_', r'\_')

                p1_block = rf"""\noindent\begin{{minipage}}{{\linewidth}}
  \textbf{{\normalsize Position 118: {clean_topic} (Part 1)}}\par
  \vspace{{0.12cm}}
  \begin{{minipage}}[t]{{0.42\textwidth}}
    \vspace{{0pt}}
    \centering
    \begin{{minipage}}{{\theorydiagramscale}}
      \makebox[\linewidth][r]{{\(\square\)}}\par
      \vspace{{1pt}}
      \includegraphics[width=\linewidth]{{{img_dir}/118.png}}
    \end{{minipage}}
  \end{{minipage}}\hfill
  \begin{{minipage}}[t]{{0.55\textwidth}}
    \vspace{{0pt}}
    \raggedright
    {{\small
    {p1_text}
    }}
  \end{{minipage}}
\end{{minipage}}
\vfill"""
                doc_parts.append(p1_block)
                doc_parts.append(r"\clearpage")
                continue

            if page_pids == [118.2]:
                d118 = diags['118']
                raw = d118['raw_text']
                if '<<<PAGE_61>>>' in raw:
                    parts = raw.split('<<<PAGE_61>>>')
                else:
                    split_idx = raw.find('16...Rh1')
                    if split_idx != -1:
                        parts = [raw[:split_idx], raw[split_idx:]]
                    else:
                        parts = [raw[:len(raw)//2], raw[len(raw)//2:]]
                p2_text = format_latex_with_sidelines(parts[1] if len(parts) > 1 else "")
                topic = d118.get('title', 'What to Do If a Pawn on 7th Rank Has No Purpose?').strip()
                clean_topic = topic.replace('#', r'\#').replace('%', r'\%').replace('&', r'\&').replace('_', r'\_')

                p2_block = rf"""\noindent\begin{{minipage}}{{\linewidth}}
  \textbf{{\normalsize Position 118: {clean_topic} (Part 2)}}\par
  \vspace{{0.12cm}}
  {{\small
  {p2_text}
  }}
\end{{minipage}}
\vfill"""
                doc_parts.append(p2_block)
                doc_parts.append(r"\clearpage")
                continue

            # Regular page with 1, 2, or 3 positions
            is_three = (len(page_pids) == 3)
            page_blocks = []

            for p in page_pids:
                p_data = diags[str(p)]
                blk = build_position_block(p, p_data, img_dir, is_three_page=is_three)
                page_blocks.append(blk)

            if len(page_blocks) == 1:
                # Dedicated single page for tall endgame
                doc_parts.append(page_blocks[0] + "\n\\vfill")
            else:
                # Balanced vertical spacing filling the entire page
                doc_parts.append("\n\\vspace{\\fill}\n".join(page_blocks) + "\n\\vspace{\\fill}")

            doc_parts.append(r"\clearpage")

    doc_parts.append(r"\end{document}")
    return "\n\n".join(doc_parts)


def main():
    print("Assembling publication-grade Basic Endings booklets...")

    # 1. Color edition
    color_tex = generate_booklet("build/diagrams")
    color_file = os.path.join(CH_DIR, "Basic_Endings_For_Beginners.tex")
    with open(color_file, "w", encoding="utf-8") as f:
        f.write(color_tex)
    print(f"Generated color TeX: {color_file}")

    # 2. Grayscale edition
    gray_tex = generate_booklet("build/diagrams_grayscale")
    gray_file = os.path.join(CH_DIR, "Basic_Endings_For_Beginners_grayscale.tex")
    with open(gray_file, "w", encoding="utf-8") as f:
        f.write(gray_tex)
    print(f"Generated grayscale TeX: {gray_file}")

    print("Assembly complete.")


if __name__ == "__main__":
    main()
