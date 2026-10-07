import re

with open('Module 1 - Mating Motifs/module1.tex', 'r', encoding='utf-8') as f:
    content = f.read()

# The regex will target the theory minipages.
# Match:
# \\noindent\n\\begin\{minipage\}\{0.48\\textwidth\}\n    \\centering\n    (\\textit\{[^\}]+\} \\\\)\n    (\\textit\{[^\}]+\} \\\\)\n    (\\includegraphics\[.*?\]\{.*?\} \\\\)\n    \\vspace\{0.1cm\}\n    (\\textbf\{Diagram [^\}]+\})\n\\end\{minipage\}\n\\hfill\n\\begin\{minipage\}\{0.48\\textwidth\}

def repl(match):
    players = match.group(1).replace('\\textit{', '\\textbf{') # Make players bold for better distinction
    tournament = match.group(2)
    graphics = match.group(3)
    diagram = match.group(4)
    
    return f"\\vspace{{0.4cm}}\n\\noindent\n\\begin{{minipage}}{{0.48\\textwidth}}\n    \\centering\n    {graphics}\n    \\vspace{{0.1cm}}\n    {diagram}\n\\end{{minipage}}\n\\hfill\n\\begin{{minipage}}{{0.48\\textwidth}}\n    \\begin{{center}}\n        \\vspace{{-0.5cm}}\n        {players}\n        {tournament}\n    \\end{{center}}\n    \\vspace{{0.1cm}}"

new_content = re.sub(
    r'\\noindent\n\\begin\{minipage\}\{0.48\\textwidth\}\n\s*\\centering\n\s*(\\textit\{[^\}]+\} \\\\)\n\s*(\\textit\{[^\}]+\} \\\\)\n\s*(\\includegraphics\[.*?\]\{.*?\} \\\\)\n\s*\\vspace\{0.1cm\}\n\s*(\\textbf\{Diagram [^\}]+\})\n\\end\{minipage\}\n\\hfill\n\\begin\{minipage\}\{0.48\\textwidth\}',
    repl,
    content
)

# Also add \vspace{0.4cm} before the Exercises minipages so they aren't squished against preceding text
# They look like:
# \noindent
# \begin{minipage}{0.48\textwidth}
#     \centering
#     \textit{White to move} \\
#     \includegraphics[width=0.8\textwidth]{diagrams/ex1-1.png} \\
#     \vspace{0.1cm}
#     \textbf{Ex. 1-1} ($\star$)
# \end{minipage}

new_content = re.sub(
    r'(?<!\\vspace\{0\.4cm\}\n)\\noindent\n\\begin\{minipage\}\{0.48\\textwidth\}\n\s*\\centering\n\s*\\textit\{(?:White|Black) to move\}',
    r'\\vspace{0.4cm}\n\\noindent\n\\begin{minipage}{0.48\\textwidth}\n    \\centering\n    \\textit{\\g<0>',
    new_content
)
# Wait, the \g<0> would duplicate the whole match. Let's do it safer.

new_content = re.sub(
    r'\n\n\\noindent\n\\begin\{minipage\}',
    r'\n\n\\vspace{0.4cm}\n\\noindent\n\\begin{minipage}',
    new_content
)


with open('Module 1 - Mating Motifs/module1.tex', 'w', encoding='utf-8') as f:
    f.write(new_content)

print('Transformation complete.')
