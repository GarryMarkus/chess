import re

with open("Module 1 - Mating Motifs/module1.tex", "r", encoding="utf-8") as f:
    tex = f.read()

# 1. Remove \usepackage{xskak} and \usepackage{chessboard}
tex = tex.replace("\\usepackage{xskak}\n", "")
tex = tex.replace("\\usepackage{chessboard}\n", "")

# 2. Remove \setchessboard block
tex = re.sub(r'\\setchessboard\{.*?\}', '', tex, flags=re.DOTALL)

# 3. Revert theory diagrams
# \chessboard[setfen=6k1/8/p7/r1r2Pp1/3R2Pp/1p6/1P4P1/3R2K1 w - - 0 1, boardfontsize=20pt]
# to \includegraphics[width=1.0\linewidth]{diagrams/1-i.png}
for i in range(1, 14):
    # Just look for the line before it which is \textbf{Diagram 1-i} maybe?
    # Wait, the structure is:
    # \vspace{0pt}
    # \centering
    # \chessboard[...]\\
    # \vspace{0.1cm}
    # \textbf{Diagram 1-i}
    
    # We can just replace the \chessboard line that comes before \textbf{Diagram 1-i}
    # Wait, simple regex: \chessboard\[setfen=.*?, boardfontsize=20pt\]
    pass

# Better approach: since we know the order, we can just replace all \chessboard[...] with the corresponding \includegraphics.
theory_pattern = r'\\chessboard\[setfen=[^\]]*?boardfontsize=20pt\]'
# wait, my script previously replaced \includegraphics[...]{diagrams/1-i.png} directly.
# Let's find each and replace.
# Actually, I don't know the exact order of the matches if I just use a global regex.
# Let's use a counter.
def theory_repl(match):
    theory_repl.counter += 1
    # increase size to 1.0\linewidth
    return f'\\includegraphics[width=1.0\\linewidth]{{diagrams/1-{theory_repl.counter}.png}}'
theory_repl.counter = 0

tex = re.sub(theory_pattern, theory_repl, tex)

# 4. Revert \exblock definition
exblock_old = r'''\newcommand{\exblock}[5]{%
  \begin{minipage}[t]{0.48\textwidth}
  \vspace{0pt}
  \centering
  \chessboard[setfen=#5, boardfontsize=14pt]\\
  \vspace{1mm}
  \textbf{Ex. 1-#1 (#3)} \quad #4 {\small #2}
  \end{minipage}%
}'''

exblock_new = r'''\newcommand{\exblock}[4]{%
  \begin{minipage}[t]{0.48\textwidth}
  \vspace{0pt}
  \centering
  \includegraphics[width=0.98\linewidth]{diagrams/ex1-#1.png}\\
  \vspace{1mm}
  \textbf{Ex. 1-#1 (#3)} \quad #4 {\small #2}
  \end{minipage}%
}'''

tex = re.sub(r'\\newcommand\{\\exblock\}\[5\]\{%.*?\\end\{minipage\}%[\s\n]*\}', exblock_new, tex, flags=re.DOTALL)

# 5. Revert all \exblock calls
# From \exblock{1}{White to move}{\(\star\)}{\(\triangle\)}{3r1rk1/...} 
# To \exblock{1}{White to move}{\(\star\)}{\(\triangle\)}
tex = re.sub(r'(\\exblock\{.*?\}\{.*?\}\{.*?\}\{.*?\})\{.*?\}', r'\1', tex)


with open("Module 1 - Mating Motifs/module1.tex", "w", encoding="utf-8") as f:
    f.write(tex)

print("Reverted to includegraphics.")
