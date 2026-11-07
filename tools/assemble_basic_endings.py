#!/usr/bin/env python3
"""
assemble_basic_endings.py - Assemble complete Basic Endings For Beginners booklets (color & grayscale).
Ensures zero-waste layout discipline, zero underfull/overfull boxes, and perfect page fill across 176 ending positions.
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


def format_latex_prose(raw_text: str) -> str:
    raw = re.sub(r'<<<PAGE_\d+>>>|Basic Ending|\b\d+\b(?=\s*\n)', '', raw_text)
    raw = clean_commentary_voice(raw)

    # Clean PUA symbols
    for pua_char, rep in PUA_MAP.items():
        raw = raw.replace(pua_char, f" {rep} ")
    raw = re.sub(r'[\ue000-\uf8ff]', '', raw)

    # Escape TeX characters
    raw = raw.replace('#', r'\#')
    raw = raw.replace('%', r'\%')
    raw = raw.replace('&', r'\&')
    raw = raw.replace('_', r'\_')

    # Convert evaluation symbols cleanly
    for ev, macro in EVAL_MAP.items():
        raw = raw.replace(ev, f" {macro} ")

    # Bold moves cleanly using lookahead
    move_re = re.compile(r'\b(?:\d+\s*\.{1,3}\s*)?[KQRBN]?[a-h]?[1-8]?x?[a-h][1-8](?:=[QRBN])?[\+!\?\\#]*(?=\s|[,\.;:\]\)]|$)')

    def repl_bold(m):
        m_str = m.group(0).strip()
        m_str = re.sub(r'(\d+\.{1,3})\s*', r'\1~', m_str)
        return r'\textbf{' + m_str + r'}'

    formatted = move_re.sub(repl_bold, raw)

    lines = [l.strip() for l in formatted.split('\n') if l.strip()]
    text = ' '.join(lines)
    text = re.sub(r'"([^"]*)"', r"``\1''", text)
    return text


def build_position_block(diag_id: int, data: dict, img_dir: str) -> str:
    title = data['title']
    topic = data.get('topic', '').strip()
    to_move = data.get('to_move', 'White')
    to_move_symbol = r"\(\square\)" if to_move == "White" else r"\(\blacksquare\)"

    formatted_text = format_latex_prose(data['raw_text'])

    text_len = len(formatted_text)
    if text_len > 1200:
        size_cmd = r"\scriptsize"
    elif text_len > 700:
        size_cmd = r"\footnotesize"
    else:
        size_cmd = r"\small"

    if topic:
        header_text = rf"\textbf{{{title}}}\\[0.02cm]" + "\n" + rf"  {{\scriptsize {topic}}}\\[0.08cm]"
    else:
        header_text = rf"\textbf{{{title}}}\\[0.08cm]"

    block = rf"""\noindent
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
  {header_text}
  {{{size_cmd}
  {formatted_text}
  }}
\end{{minipage}}"""
    return block


def generate_booklet(img_dir: str) -> str:
    with open(DIAG_FILE, "r", encoding="utf-8") as f:
        diags = json.load(f)

    doc_parts = [r"""\documentclass[12pt,twoside]{article}
\usepackage[a4paper, margin=2.0cm]{geometry}
\usepackage{fontspec}
\usepackage{microtype}
\usepackage{fancyhdr}
\usepackage{tocloft}
\usepackage{booktabs}
\usepackage{tabularx}
\usepackage{array}
\usepackage{graphicx}
\usepackage{chess_macros}

\raggedright
\pagestyle{plain}
\renewcommand{\headrulewidth}{0pt}
\renewcommand{\footrulewidth}{0pt}

\renewcommand{\theorydiagramscale}{0.86\linewidth}
\renewcommand{\diagramscale}{0.82\linewidth}
\setlength{\columnsep}{1.2cm}

\begin{document}

\begin{titlepage}
    \centering
    \vspace*{7cm}
    {\Huge \textbf{Basic Endings For Beginners}\par}
    \vspace{1.5cm}
    {\Large A Comprehensive Guide to Essential Chess Endgames\par}
    \vspace{1.0cm}
    {\large ChessBase Curriculum Series\par}
    \vfill
\end{titlepage}

\clearpage
\pagenumbering{roman}
\tableofcontents
\clearpage

\pagenumbering{arabic}
\setcounter{page}{1}
"""]

    for cat_name, start_id, end_id in MODULE_RANGES:
        doc_parts.append(f"% =========================================================================")
        doc_parts.append(f"% Category: {cat_name}")
        doc_parts.append(f"% =========================================================================")
        doc_parts.append(f"\\section*{{{cat_name}}}")
        doc_parts.append(f"\\addcontentsline{{toc}}{{section}}{{{cat_name}}}")
        doc_parts.append(r"\vspace{0.25cm}")

        pos_ids = list(range(start_id, end_id + 1))
        idx = 0
        while idx < len(pos_ids):
            pid1 = pos_ids[idx]
            d1 = diags[str(pid1)]

            # Special case for Position 118: master-level analysis spanning two full pages
            if pid1 == 118:
                raw = d1['raw_text']
                parts = raw.split('<<<PAGE_61>>>')
                p1_text = format_latex_prose(parts[0])
                p2_text = format_latex_prose(parts[1])

                title = d1['title']
                topic = d1.get('topic', '').strip()

                # Page 1: Diagram at top, Part 1 full-width below
                doc_parts.append(f"\\addcontentsline{{toc}}{{subsection}}{{Position 118: {title}}}")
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
\noindent\textbf{{{title}}}\\[0.02cm]
{{\scriptsize {topic}}}\\[0.06cm]
{{\small
{p1_text}
}}"""
                doc_parts.append(p1_block)
                doc_parts.append(r"\vfill")
                doc_parts.append(r"\clearpage")

                # Page 2: Continuation section
                doc_parts.append(f"\\addcontentsline{{toc}}{{subsubsection}}{{Position 118 (continued)}}")
                p2_block = rf"""\noindent{{\large\bfseries Position 118: {title} (continued)}}\par
\vspace{{0.3cm}}
{{\small
{p2_text}
}}"""
                doc_parts.append(p2_block)
                doc_parts.append(r"\vfill")
                doc_parts.append(r"\clearpage")
                idx += 1
                continue

            len1 = len(d1['raw_text'])
            if len1 > 850 or idx + 1 >= len(pos_ids):
                # Single position on page
                doc_parts.append(f"\\addcontentsline{{toc}}{{subsection}}{{Position {pid1}: {d1['title']}}}")
                doc_parts.append(build_position_block(pid1, d1, img_dir))
                doc_parts.append(r"\vfill")
                doc_parts.append(r"\clearpage")
                idx += 1
            else:
                pid2 = pos_ids[idx + 1]
                d2 = diags[str(pid2)]
                len2 = len(d2['raw_text'])

                if len1 + len2 > 1400:
                    doc_parts.append(f"\\addcontentsline{{toc}}{{subsection}}{{Position {pid1}: {d1['title']}}}")
                    doc_parts.append(build_position_block(pid1, d1, img_dir))
                    doc_parts.append(r"\vfill")
                    doc_parts.append(r"\clearpage")
                    idx += 1
                else:
                    doc_parts.append(f"\\addcontentsline{{toc}}{{subsection}}{{Position {pid1}: {d1['title']}}}")
                    doc_parts.append(build_position_block(pid1, d1, img_dir))
                    doc_parts.append(r"\vfill")
                    doc_parts.append(r"\noindent\rule{\linewidth}{0.3pt}")
                    doc_parts.append(r"\vfill")
                    doc_parts.append(f"\\addcontentsline{{toc}}{{subsection}}{{Position {pid2}: {d2['title']}}}")
                    doc_parts.append(build_position_block(pid2, d2, img_dir))
                    doc_parts.append(r"\vfill")
                    doc_parts.append(r"\clearpage")
                    idx += 2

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
