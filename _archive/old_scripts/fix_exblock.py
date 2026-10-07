import codecs
import re

file_path = 'Module 1 - Mating Motifs/module1.tex'

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

new_exblock = r'''\newcommand{\exblock}[4]{%
\begin{minipage}[t]{0.48\textwidth}
\vspace{0pt}
\centering
\includegraphics[width=0.86\linewidth]{diagrams/ex1-#1.png}\\
\vspace{1mm}
\textbf{Ex. 1-#1 (#3)} \quad #4 {\small #2}
\end{minipage}%
}'''

pattern = r'\\newcommand\{\\exblock\}\[4\]\{.*?\n\}'
content = re.sub(pattern, lambda _: new_exblock, content, flags=re.DOTALL)

content = content.replace(r'\vspace{0.6cm}', r'\vspace{0.4cm}')

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)
