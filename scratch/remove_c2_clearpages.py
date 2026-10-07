with open("scratch/build_c2_tex_with_moves.py", "r", encoding="utf-8") as f:
    text = f.read()

import re

text = re.sub(r'\\clearpage\n\\subsection\*{Damiano\'s Mate\}', r'\\vspace{1cm}\n\\subsection*{Damiano\'s Mate}', text)
text = re.sub(r'\\clearpage\n\\subsection\*{Greco\'s Mate\}', r'\\vspace{1cm}\n\\subsection*{Greco\'s Mate}', text)
text = re.sub(r'\\clearpage\n\\subsection\*{Lolli\'s Mate \\& Blackburne\'s Mate\}', r'\\vspace{1cm}\n\\subsection*{Lolli\'s Mate \\& Blackburne\'s Mate}', text)
text = re.sub(r'\\clearpage\n\\subsection\*{Pillsbury\'s Mate\}', r'\\vspace{1cm}\n\\subsection*{Pillsbury\'s Mate}', text)

text = text.replace(r'''\end{quote}
\clearpage
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-6.png}''',
r'''\end{quote}
\vspace{1cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-6.png}''')

text = text.replace(r'''\end{quote}
\clearpage
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-12.png}''',
r'''\end{quote}
\vspace{1cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-12.png}''')

text = text.replace('if i % 6 == 0 and i < 12:', 'if i % 8 == 0 and i < 12:')
text = text.replace('if (i+1) % 6 == 0 and (i+1) < len(data):', 'if (i+1) % 8 == 0 and (i+1) < len(data):')

with open("scratch/build_c2_tex_with_moves.py", "w", encoding="utf-8") as f:
    f.write(text)
