import re
import sys
import shutil
import os

def convert(infile, outfile, topic_name):
    with open(infile, 'r', encoding='utf-8') as f:
        content = f.read()

    # Find the start of theory
    start_idx = content.find('\\section*{Chapter 01')
    if start_idx == -1:
        start_idx = content.find('\\section*{Theory}')
        
    # Find exercises
    ex_idx = content.find('\\section*{Book Exercises}')
    if ex_idx == -1:
        ex_idx = content.find('\\section*{Exercises}')
        
    theory = content[start_idx:ex_idx]
    
    # Clean Theory
    theory = re.sub(r'\\vspace\{.*?\}', '', theory)
    theory = re.sub(r'\\vspace\*\{.*?\}', '', theory)
    theory = re.sub(r'\\clearpage', '', theory)
    theory = re.sub(r'\\pagebreak', '', theory)
    theory = re.sub(r'\\enlargethispage\{.*?\}', '', theory)
    theory = re.sub(r'\\needspace\{.*?\}', '', theory)
    theory = re.sub(r'\\noindent', '', theory)

    block_pattern = re.compile(
        r'\\begin\{minipage\}\[t\]\{0\.45\\textwidth\}.*?'
        r'\\makebox\[\\linewidth\]\[r\]\{(.*?)\}\\par.*?'
        r'\\includegraphics\[width=\\linewidth\]\{(.*?)\}.*?'
        r'\\textbf\{(.*?)\}.*?'
        r'\\end\{minipage\}\s*\\hfill\s*'
        r'\\begin\{minipage\}\[t\]\{0\.5\\textwidth\}.*?'
        r'\\raggedright(.*?)\s*'
        r'\\end\{minipage\}', re.DOTALL
    )
    
    def repl(m):
        sym = m.group(1).replace('\\', '\\\\')
        img = m.group(2)
        cap = m.group(3)
        txt = m.group(4).strip().replace('\\', '\\\\')
        return f"\\theoryblock{{{img}}}{{{cap}}}{{{txt}}}{{{sym}}}{{0.88\\linewidth}}\n\n"
        
    theory = block_pattern.sub(repl, theory)

    # Exercises
    sol_idx = content.find('\\section*{Solutions}')
    exercises = content[ex_idx:sol_idx]
    
    ex_blocks = re.findall(r'\\exblock\{.*?\}\{.*?\}\{.*?\}\{.*?\}', exercises)
    exb_blocks = re.findall(r'\\exblockB\{.*?\}\{.*?\}\{.*?\}\{.*?\}', exercises)
    
    new_exercises = ""
    for i, ex in enumerate(ex_blocks):
        new_exercises += ex + "\n"
        if i % 2 == 0:
            new_exercises += "\\hfill\n"
        else:
            new_exercises += "\\par\\vspace{0.5cm}\n\\noindent\n"
            
    if exb_blocks:
        new_exercises += "\\clearpage\n\\section*{Lichess Exercises}\n\\addcontentsline{toc}{section}{Lichess Exercises}\n\\noindent\n"
        for i, ex in enumerate(exb_blocks):
            new_exercises += ex + "\n"
            if i % 2 == 0:
                new_exercises += "\\hfill\n"
            else:
                new_exercises += "\\par\\vspace{0.5cm}\n\\noindent\n"

    # Solutions
    sol_match = re.search(r'\\begin\{description\}.*?\](.*)\\end\{description\}', content, re.DOTALL)
    solutions = sol_match.group(1).strip() if sol_match else ""

    with open('templates/booklet.tex', 'r', encoding='utf-8') as f:
        template = f.read()

    # Escape backslashes for replace or just do it manually
    out_content = template.replace('{{TOPIC}}', topic_name)
    out_content = out_content.replace('{{CONTENT}}', theory.strip())
    out_content = out_content.replace('{{EXERCISES}}', new_exercises.strip())
    out_content = out_content.replace('{{SOLUTIONS}}', solutions.strip())

    with open(outfile, 'w', encoding='utf-8') as f:
        f.write(out_content)

convert('chapters/yusupov_fundamentals_1/Chapter01_Mating_motifs/Chapter01_Mating_motifs.tex', 'test_build/Chapter01_Mating_motifs.tex', 'Chapter 01: Mating motifs')
convert('chapters/yusupov_fundamentals_1/Chapter02_Mating_motifs_2/Chapter02_Mating_motifs_2.tex', 'test_build/Chapter02_Mating_motifs_2.tex', 'Chapter 02: Mating motifs 2')
print("Conversion complete.")
