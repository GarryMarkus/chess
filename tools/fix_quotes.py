import re

with open('chapters/yusupov_fundamentals_1/Chapter01_Mating_motifs/Chapter01_Mating_motifs.tex', 'r', encoding='utf-8') as f:
    tex = f.read()

pattern = r'\\\\vspace\{0\.2cm\}\n\\\\textbf\{(.*?)\}\s*(.*?)(?=\n\s*\n|\n\s*\\vspace|\n\s*\\begin|\n\s*\\noindent)'

def replacer(match):
    title = match.group(1).replace("\\'", "'")
    body = match.group(2)
    return f'\\begin{{quote}}\n\\textit{{\\textbf{{{title}}} {body}}}\n\\end{{quote}}'

tex = re.sub(pattern, replacer, tex)

open_lines_pattern = r'(forcing the opposing king to the edge of the board\. Since it has no way out, the king is \r?\nmated there\.)'
open_lines_insert = r'''

\begin{quote}
\textit{\textbf{Coach's Note:} The power of major pieces on open lines cannot be overstated. Often, these mates occur in the endgame when the board has cleared, but they can just as easily be the climax of a middlegame attack. Recognizing when a file or rank can be forced open---even at the cost of a sacrifice---is a hallmark of tactical mastery. Always look for ways to restrict the enemy king's flight squares before delivering the final checks.}
\end{quote}'''

def ol_replacer(match):
    return match.group(1) + open_lines_insert

tex = re.sub(open_lines_pattern, ol_replacer, tex)

anastasia_pattern = r'(This is a spectacular combination, in which the attacking side uses the combined power of queen, rook and knight\.)'
anastasia_insert = r'''

\begin{quote}
\textit{\textbf{Mastering Anastasia's Mate:} This pattern typically begins with a knight jump to e2 or e7, checking the king and covering critical escape squares. This is frequently followed by a brilliant queen sacrifice on the h-file to force the king into the open, allowing a rook to deliver the fatal blow along the newly opened file. A keen eye for this geometry is essential when your knight establishes a strong outpost near the enemy castled position.}
\end{quote}'''

def an_replacer(match):
    return match.group(1) + anastasia_insert

tex = re.sub(anastasia_pattern, an_replacer, tex)

with open('chapters/yusupov_fundamentals_1/Chapter01_Mating_motifs/Chapter01_Mating_motifs.tex', 'w', encoding='utf-8') as f:
    f.write(tex)
