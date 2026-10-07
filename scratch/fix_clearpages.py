with open("scratch/build_c2_tex_with_moves.py", "r", encoding="utf-8") as f:
    text = f.read()

import re
text = re.sub(r'        if i % 8 == 0 and i < 12:\n            out \+= "\\\\clearpage\\n\\\\noindent\\n"\n', '', text)
text = re.sub(r'        if \(i\+1\) % 8 == 0 and \(i\+1\) < len\(data\):\n            out \+= "\\\\clearpage\\n\\\\noindent\\n"\n', '', text)

with open("scratch/build_c2_tex_with_moves.py", "w", encoding="utf-8") as f:
    f.write(text)

with open("chapters/Chapter01_Mating_motifs/Chapter01_Mating_motifs.tex", "r", encoding="utf-8") as f:
    text = f.read()

text = text.replace("\\clearpage\n\\noindent\n  \\exblock{9}", "\\noindent\n  \\exblock{9}")
text = text.replace("\\clearpage\n\\noindent\n  \\exblockB{9}", "\\noindent\n  \\exblockB{9}")
text = text.replace("\\clearpage\n\\noindent\n  \\exblockB{17}", "\\noindent\n  \\exblockB{17}")

with open("chapters/Chapter01_Mating_motifs/Chapter01_Mating_motifs.tex", "w", encoding="utf-8") as f:
    f.write(text)

with open("tools/generate_latex.py", "r", encoding="utf-8") as f:
    text = f.read()

text = re.sub(r'            if \(i // 2 \+ 1\) % \(config\[\'layout\'\]\[\'exercises_per_page\'\] // 2\) == 0:\n                blocks \+= "\\\\clearpage\\n\\\\noindent\\n"\n', '', text)

with open("tools/generate_latex.py", "w", encoding="utf-8") as f:
    f.write(text)
