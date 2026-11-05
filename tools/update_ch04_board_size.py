"""
tools/update_ch04_board_size.py - Enlarge chess diagrams in Chapter 04 to a standardized 0.88 linewidth (~72mm),
balancing theory content across Pages 3-6 and exercises across Pages 7-12 so all pages are completely filled.
"""

import re
import os

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def update_tex_content(content: str) -> str:
    # 1. Define theorydiagramscale in preamble if not present
    if r"\newcommand{\theorydiagramscale}" not in content:
        content = content.replace(
            r"\usepackage{chess_macros}",
            r"\usepackage{chess_macros}" + "\n" + r"\newcommand{\theorydiagramscale}{0.88\linewidth}"
        )

    # 2. Update theory minipages from 0.45\textwidth to 0.46\textwidth and 0.52\textwidth to 0.51\textwidth
    content = content.replace(r"\begin{minipage}[t]{0.45\textwidth}", r"\begin{minipage}[t]{0.46\textwidth}")
    content = content.replace(r"\begin{minipage}[t]{0.52\textwidth}", r"\begin{minipage}[t]{0.51\textwidth}")

    # 3. Update inner minipages for all 11 theory diagrams to \theorydiagramscale
    content = content.replace(r"\begin{minipage}{0.70\linewidth}", r"\begin{minipage}{\theorydiagramscale}")
    content = content.replace(r"\begin{minipage}{0.68\linewidth}", r"\begin{minipage}{\theorydiagramscale}")

    # 4. Relocate Coach's Note from bottom of Page 6 to bottom of Page 3 (under Diagram 4-2)
    # This prevents Page 6 overflow and fills Page 3's open space
    coach_note_block = (
        "\\begin{quote}\n"
        "\\textit{\\textbf{Coach's Note:} Provoke weaknesses in the opponent's structure, establish firm outposts (especially for knights), and apply the Principle of Two Weaknesses to stretch their defenses beyond capacity!}\n"
        "\\end{quote}"
    )

    # Remove coach note from page 6
    if coach_note_block in content:
        content = content.replace(coach_note_block, "")

    # Place coach note on page 3 before \clearpage
    p3_marker = "\\textbf{1-0}\n  }\n\\end{minipage}\n\n\\clearpage"
    p3_replacement = (
        "\\textbf{1-0}\n  }\n\\end{minipage}\n\n"
        "\\vspace{0.25cm}\n"
        + coach_note_block
        + "\n\n\\clearpage"
    )
    if p3_marker in content:
        content = content.replace(p3_marker, p3_replacement)

    # 5. Tune exercise vertical spacing for 0.88\linewidth diagrams:
    # On pages with section header (Page 7 & Page 9): use 0.25cm between diagram rows
    # On pages without section header (Pages 8, 10, 11, 12): use 0.35cm between diagram rows
    
    # Book exercises
    old_book_p1 = (
        "\\section*{Book Exercises}\n"
        "\\addcontentsline{toc}{section}{Book Exercises}\n\n"
        "\\noindent\n"
        "\\exblock{build/diagrams/ex4-1.png}{Ex. 4-1}{\\(\\star\\)}{\\(\\square\\)}\n"
        "\\hfill\n"
        "\\exblock{build/diagrams/ex4-2.png}{Ex. 4-2}{\\(\\star\\star\\)}{\\(\\blacksquare\\)}\n"
        "\\par\\vspace{0.5cm}\\noindent\n"
        "\\exblock{build/diagrams/ex4-3.png}{Ex. 4-3}{\\(\\star\\)}{\\(\\square\\)}\n"
        "\\hfill\n"
        "\\exblock{build/diagrams/ex4-4.png}{Ex. 4-4}{\\(\\star\\)}{\\(\\square\\)}\n"
        "\\par\\vspace{0.5cm}\\noindent\n"
        "\\exblock{build/diagrams/ex4-5.png}{Ex. 4-5}{\\(\\star\\)}{\\(\\blacksquare\\)}\n"
        "\\hfill\n"
        "\\exblock{build/diagrams/ex4-6.png}{Ex. 4-6}{\\(\\star\\star\\star\\)}{\\(\\square\\)}\n"
        "\\vspace*{\\fill}"
    )
    new_book_p1 = (
        "\\section*{Book Exercises}\n"
        "\\addcontentsline{toc}{section}{Book Exercises}\n\n"
        "\\vspace{-0.1cm}\n"
        "\\noindent\n"
        "\\exblock{build/diagrams/ex4-1.png}{Ex. 4-1}{\\(\\star\\)}{\\(\\square\\)}\n"
        "\\hfill\n"
        "\\exblock{build/diagrams/ex4-2.png}{Ex. 4-2}{\\(\\star\\star\\)}{\\(\\blacksquare\\)}\n"
        "\\par\\vspace{0.25cm}\\noindent\n"
        "\\exblock{build/diagrams/ex4-3.png}{Ex. 4-3}{\\(\\star\\)}{\\(\\square\\)}\n"
        "\\hfill\n"
        "\\exblock{build/diagrams/ex4-4.png}{Ex. 4-4}{\\(\\star\\)}{\\(\\square\\)}\n"
        "\\par\\vspace{0.25cm}\\noindent\n"
        "\\exblock{build/diagrams/ex4-5.png}{Ex. 4-5}{\\(\\star\\)}{\\(\\blacksquare\\)}\n"
        "\\hfill\n"
        "\\exblock{build/diagrams/ex4-6.png}{Ex. 4-6}{\\(\\star\\star\\star\\)}{\\(\\square\\)}\n"
        "\\vspace*{\\fill}"
    )
    content = content.replace(old_book_p1, new_book_p1)
    content = content.replace(old_book_p1.replace("build/diagrams/", "build/diagrams_grayscale/"), new_book_p1.replace("build/diagrams/", "build/diagrams_grayscale/"))

    # Lichess exercises page 9 (first lichess page)
    old_lic_p1 = (
        "\\section*{Lichess Exercises}\n"
        "\\addcontentsline{toc}{section}{Lichess Exercises}\n\n"
        "\\noindent\n"
        "\\exblockB{build/diagrams/lic-1.png}{Ex. L-01}{\\(\\star\\)}{\\(\\blacksquare\\)}\n"
        "\\hfill\n"
        "\\exblockB{build/diagrams/lic-2.png}{Ex. L-02}{\\(\\star\\)}{\\(\\blacksquare\\)}\n"
        "\\par\\vspace{0.5cm}\\noindent\n"
        "\\exblockB{build/diagrams/lic-3.png}{Ex. L-03}{\\(\\star\\)}{\\(\\square\\)}\n"
        "\\hfill\n"
        "\\exblockB{build/diagrams/lic-4.png}{Ex. L-04}{\\(\\star\\)}{\\(\\square\\)}\n"
        "\\par\\vspace{0.5cm}\\noindent\n"
        "\\exblockB{build/diagrams/lic-5.png}{Ex. L-05}{\\(\\star\\)}{\\(\\blacksquare\\)}\n"
        "\\hfill\n"
        "\\exblockB{build/diagrams/lic-6.png}{Ex. L-06}{\\(\\star\\)}{\\(\\blacksquare\\)}\n"
        "\\vspace*{\\fill}"
    )
    new_lic_p1 = (
        "\\section*{Lichess Exercises}\n"
        "\\addcontentsline{toc}{section}{Lichess Exercises}\n\n"
        "\\vspace{-0.1cm}\n"
        "\\noindent\n"
        "\\exblockB{build/diagrams/lic-1.png}{Ex. L-01}{\\(\\star\\)}{\\(\\blacksquare\\)}\n"
        "\\hfill\n"
        "\\exblockB{build/diagrams/lic-2.png}{Ex. L-02}{\\(\\star\\)}{\\(\\blacksquare\\)}\n"
        "\\par\\vspace{0.25cm}\\noindent\n"
        "\\exblockB{build/diagrams/lic-3.png}{Ex. L-03}{\\(\\star\\)}{\\(\\square\\)}\n"
        "\\hfill\n"
        "\\exblockB{build/diagrams/lic-4.png}{Ex. L-04}{\\(\\star\\)}{\\(\\square\\)}\n"
        "\\par\\vspace{0.25cm}\\noindent\n"
        "\\exblockB{build/diagrams/lic-5.png}{Ex. L-05}{\\(\\star\\)}{\\(\\blacksquare\\)}\n"
        "\\hfill\n"
        "\\exblockB{build/diagrams/lic-6.png}{Ex. L-06}{\\(\\star\\)}{\\(\\blacksquare\\)}\n"
        "\\vspace*{\\fill}"
    )
    content = content.replace(old_lic_p1, new_lic_p1)
    content = content.replace(old_lic_p1.replace("build/diagrams/", "build/diagrams_grayscale/"), new_lic_p1.replace("build/diagrams/", "build/diagrams_grayscale/"))

    # For all remaining \par\vspace{0.5cm}\noindent in exercise pages: change to 0.35cm
    content = content.replace(r"\par\vspace{0.5cm}\noindent", r"\par\vspace{0.35cm}\noindent")

    return content


def main():
    ch_dir = os.path.join(REPO_ROOT, "chapters", "yusupov_boost_1", "Chapter04_Exploiting_weaknesses")
    for tex_name in ["Chapter04_Exploiting_weaknesses.tex", "Chapter04_Exploiting_weaknesses_grayscale.tex"]:
        tex_path = os.path.join(ch_dir, tex_name)
        with open(tex_path, "r", encoding="utf-8") as f:
            content = f.read()
        new_content = update_tex_content(content)
        with open(tex_path, "w", encoding="utf-8") as f:
            f.write(new_content)
        print(f"Updated {tex_name}")

if __name__ == "__main__":
    main()
