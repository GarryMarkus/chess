import re
with open("scratch/build_c2_tex_with_moves.py", "r", encoding="utf-8") as f:
    text = f.read()

text = text.replace('{0.90\linewidth}', '{0.86\linewidth}')

# Replace fixed spacing with dynamic \vfill
text = text.replace('\\n\\\\vspace{0.5cm}\\n\\\\clearpage\\n\\\\noindent\\n', '\\n\\\\vfill\\n\\\\clearpage\\n\\\\noindent\\n')
text = text.replace('\\n\\\\vspace{0.5cm}\\n\\\\noindent\\n', '\\n\\\\vfill\\n\\\\noindent\\n')

with open("scratch/build_c2_tex_with_moves.py", "w", encoding="utf-8") as f:
    f.write(text)

with open("chapters/Chapter01_Mating_motifs/Chapter01_Mating_motifs.tex", "r", encoding="utf-8") as f:
    text = f.read()

text = text.replace('{0.90\linewidth}', '{0.86\linewidth}')

# Fix C1 clearpages to be every 6!
text = text.replace('\\clearpage\n\\noindent\n  \\exblock{9}', '\\noindent\n  \\exblock{9}')
text = text.replace('\\clearpage\n\\noindent\n  \\exblockB{9}', '\\noindent\n  \\exblockB{9}')
text = text.replace('\\clearpage\n\\noindent\n  \\exblockB{17}', '\\noindent\n  \\exblockB{17}')

# Add clearpages at 7, 13, 19
text = text.replace('\\noindent\n  \\exblock{7}', '\\clearpage\n\\noindent\n  \\exblock{7}')
text = text.replace('\\noindent\n  \\exblockB{7}', '\\clearpage\n\\noindent\n  \\exblockB{7}')
text = text.replace('\\noindent\n  \\exblockB{13}', '\\clearpage\n\\noindent\n  \\exblockB{13}')
text = text.replace('\\noindent\n  \\exblockB{19}', '\\clearpage\n\\noindent\n  \\exblockB{19}')

# Replace vspace with vfill
text = text.replace('\\vspace{0.5cm}', '\\vfill')
text = text.replace('\\vspace{0.1cm}', '\\vfill') # In case there's any left

with open("chapters/Chapter01_Mating_motifs/Chapter01_Mating_motifs.tex", "w", encoding="utf-8") as f:
    f.write(text)

import json
with open("templates/config.json", "r", encoding="utf-8") as f:
    config = json.load(f)
config["layout"]["exercise_width"] = "0.86\\linewidth"
with open("templates/config.json", "w", encoding="utf-8") as f:
    json.dump(config, f, indent=2)

with open("docs/TEMPLATE.md", "r", encoding="utf-8") as f:
    text = f.read()
text = text.replace('0.90\\linewidth', '0.86\\linewidth')
with open("docs/TEMPLATE.md", "w", encoding="utf-8") as f:
    f.write(text)
