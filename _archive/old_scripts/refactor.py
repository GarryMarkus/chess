import re

with open('Module 1 - Mating Motifs/module1.tex', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Remove \vspace{-0.5cm}
content = content.replace('\\vspace{-0.5cm}\n', '')

# 2. Change width=0.65\textwidth to width=0.8\textwidth globally
content = content.replace('[width=0.65\\textwidth]', '[width=0.8\\textwidth]')

# 3. Rewrite Exercises block to use multicols
# Find \section*{Exercises} and everything up to \section*{Solutions}
ex_start = content.find('\\section*{Exercises}')
sol_start = content.find('\\section*{Solutions}')

if ex_start != -1 and sol_start != -1:
    ex_text = content[ex_start:sol_start]
    
    # Extract each exercise block
    # Pattern: \textit{White to move} \\ \includegraphics... \\ \vspace... \textbf{Ex...}
    # We can just match \textit{... to move} up to \textbf{Ex...}
    
    blocks = re.findall(r'\\textit\{(?:White|Black) to move\} \\\\\s*\\includegraphics\[.*?\]\{.*?\} \\\\\s*\\vspace\{0\.1cm\}\s*\\textbf\{Ex\.[^\}]+\} \([^\)]+\)', ex_text)
    
    new_ex_text = "\\section*{Exercises}\n\\begin{multicols}{2}\n\\centering\n"
    for block in blocks:
        # replace \textwidth with \linewidth inside multicol
        block = block.replace('\\textwidth', '\\linewidth')
        new_ex_text += block + "\n\n\\vspace{0.8cm}\n\n"
        
    new_ex_text += "\\end{multicols}\n\n"
    
    content = content[:ex_start] + new_ex_text + content[sol_start:]

with open('Module 1 - Mating Motifs/module1.tex', 'w', encoding='utf-8') as f:
    f.write(content)

print('Refactored Exercises into multicols and fixed overlap.')
