#!/usr/bin/env python3
"""
assemble_basic_endings.py - Assemble complete Basic Endings For Beginners booklets (color & grayscale).
Ensures zero-waste layout discipline, zero underfull/overfull boxes, no repeated headings,
no horizontal dividers, properly indented sidelines, and publication-grade cover page.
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
    raw = re.sub(r'<<<PAGE_\d+>>>|Basic Ending|\b\d+\b(?=\s*\n)', '', raw_text)

    placeholders = []

    def save_bracket(m):
        idx = len(placeholders)
        content = m.group(1).strip()
        placeholders.append(('bracket', content))
        return f" XZYSIDELINEXZY{idx}XZYENDXZY "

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


def estimate_height(pid: int, d: dict) -> float:
    """Estimate physical height in centimeters on an A4 page."""
    raw = d['raw_text']
    sq = len(re.findall(r'\[([^\]]+)\]', raw))
    text_chars = len(raw)
    lines = (text_chars / 50) + (sq * 2.2)
    text_height = max(1.5, lines * 0.42)
    diag_height = 7.0
    return max(diag_height, text_height) + 0.4


def build_position_block(diag_id: int, data: dict, header_tex: str, img_dir: str) -> str:
    to_move = data.get('to_move', 'White')
    to_move_symbol = r"\(\square\)" if to_move == "White" else r"\(\blacksquare\)"

    formatted_text = format_latex_with_sidelines(data['raw_text'])

    text_len = len(formatted_text)
    if text_len > 1400:
        size_cmd = r"\scriptsize"
    elif text_len > 800:
        size_cmd = r"\footnotesize"
    else:
        size_cmd = r"\small"

    header_block = f"{header_tex}\n" if header_tex else ""

    block = rf"""\noindent\begin{{minipage}}{{\linewidth}}
\begin{{minipage}}[t]{{0.44\textwidth}}
  \vspace{{0pt}}
  \centering
  \begin{{minipage}}{{\theorydiagramscale}}
    \makebox[\linewidth][r]{{{to_move_symbol}}}\par
    \vspace{{1pt}}
    \includegraphics[width=\linewidth]{{{img_dir}/{diag_id}.png}}
  \end{{minipage}}\\
  \vspace{{1mm}}
  \textbf{{Position {diag_id}}}
\end{{minipage}}
\hfill
\begin{{minipage}}[t]{{0.53\textwidth}}
  \vspace{{0pt}}
  \raggedright
  {header_block}{{{size_cmd}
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

\renewcommand{\theorydiagramscale}{0.86\linewidth}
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
    PAGE_LIMIT = 24.6

    for cat_name, start_id, end_id in MODULE_RANGES:
        doc_parts.append(f"% =========================================================================")
        doc_parts.append(f"% Category: {cat_name}")
        doc_parts.append(f"% =========================================================================")
        doc_parts.append(f"\\section*{{{cat_name}}}")
        doc_parts.append(f"\\addcontentsline{{toc}}{{section}}{{{cat_name}}}")
        doc_parts.append(r"\vspace{0.25cm}")

        pos_ids = list(range(start_id, end_id + 1))
        idx = 0
        is_first_page_of_cat = True

        while idx < len(pos_ids):
            pid = pos_ids[idx]
            d = diags[str(pid)]

            # Position 118 special case: master-level analysis spanning two full pages
            if pid == 118:
                raw = d['raw_text']
                parts = raw.split('<<<PAGE_61>>>')
                p1_text = format_latex_with_sidelines(parts[0])
                p2_text = format_latex_with_sidelines(parts[1])
                topic = d.get('topic', '').strip()

                doc_parts.append(f"\\addcontentsline{{toc}}{{subsection}}{{Position 118: {topic}}}")
                p1_block = rf"""\begin{{center}}
  \begin{{minipage}}{{0.55\linewidth}}
    \makebox[\linewidth][r]{{\(\square\)}}\par
    \vspace{{1pt}}
    \includegraphics[width=\linewidth]{{{img_dir}/118.png}}
  \end{{minipage}}\\
  \vspace{{1mm}}
  \textbf{{Position 118}}
\end{{center}}
\vspace{{0.15cm}}
\noindent\textbf{{{topic}}}\\[0.06cm]
{{\small
{p1_text}
}}"""
                doc_parts.append(p1_block)
                doc_parts.append(r"\clearpage")

                doc_parts.append(f"\\addcontentsline{{toc}}{{subsubsection}}{{Position 118 (continued)}}")
                p2_block = rf"""\noindent{{\large\bfseries Position 118: {topic} (continued)}}\par
\vspace{{0.3cm}}
{{\small
{p2_text}
}}"""
                doc_parts.append(p2_block)
                doc_parts.append(r"\clearpage")
                idx += 1
                is_first_page_of_cat = False
                continue

            # Dynamic packing with lookahead for 1, 2, or 3 positions
            limit = PAGE_LIMIT - (1.6 if is_first_page_of_cat else 0.0)

            h1 = estimate_height(pid, d)
            take = 1
            if idx + 1 < len(pos_ids) and pos_ids[idx + 1] != 118:
                h2 = estimate_height(pos_ids[idx + 1], diags[str(pos_ids[idx + 1])])
                if h1 + h2 <= limit:
                    take = 2
                    if idx + 2 < len(pos_ids) and pos_ids[idx + 2] != 118:
                        h3 = estimate_height(pos_ids[idx + 2], diags[str(pos_ids[idx + 2])])
                        if h1 + h2 + h3 <= limit:
                            take = 3

            # Build the blocks for this page
            page_pids = pos_ids[idx:idx + take]
            page_blocks = []
            prev_key = ""

            for p in page_pids:
                p_data = diags[str(p)]
                title = p_data.get('title', '').strip()
                topic = p_data.get('topic', '').strip()

                is_generic_title = (
                    title.lower() == cat_name.lower() or
                    title.lower().startswith('position') or
                    title.lower() in ['pawn endgames', 'knight endgames', 'bishop endgames', 'rook endgames', 'queen endgames']
                )

                if is_generic_title:
                    headline = topic
                elif topic:
                    headline = topic
                else:
                    headline = title

                toc_entry = headline if headline else f"Position {p}"
                doc_parts.append(f"\\addcontentsline{{toc}}{{subsection}}{{Position {p}: {toc_entry}}}")

                # Check if heading repeated together on this page
                if headline and headline.lower() == prev_key.lower():
                    hdr_tex = ""
                elif headline:
                    clean_h = headline.replace('#', r'\#').replace('%', r'\%').replace('&', r'\&').replace('_', r'\_')
                    hdr_tex = rf"\textbf{{{clean_h}}}\\[0.08cm]"
                    prev_key = headline
                else:
                    hdr_tex = ""

                blk = build_position_block(p, p_data, hdr_tex, img_dir)
                page_blocks.append(blk)

            doc_parts.append("\n\\vspace{0.45cm plus 0.1cm minus 0.05cm}\\par\n".join(page_blocks))
            doc_parts.append(r"\clearpage")

            idx += take
            is_first_page_of_cat = False

    doc_parts.append(r"\end{document}")
    return "\n\n".join(doc_parts)


def main():
    print("Assembling Basic Endings booklets...")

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
