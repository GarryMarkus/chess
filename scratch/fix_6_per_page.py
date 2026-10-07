with open("scratch/build_c2_tex_with_moves.py", "r", encoding="utf-8") as f:
    text = f.read()

text = text.replace('{0.65\linewidth}', '{0.90\linewidth}')

# Add clearpage logic back for book exercises
text = text.replace(
'''        if i % 2 == 1:
            out += "\\n\\\\hfill\\n"
        else:
            out += "\\n\\\\vspace{0.1cm}\\n\\\\noindent\\n"''',
'''        if i % 2 == 1:
            out += "\\n\\\\hfill\\n"
        else:
            if i % 6 == 0 and i < 12:
                out += "\\n\\\\vspace{0.5cm}\\n\\\\clearpage\\n\\\\noindent\\n"
            else:
                out += "\\n\\\\vspace{0.5cm}\\n\\\\noindent\\n"'''
)

# For lichess exercises
text = text.replace(
'''        if i % 2 == 0:
            out += "\\n\\\\hfill\\n"
        else:
            out += "\\n\\\\vspace{0.1cm}\\n\\\\noindent\\n"''',
'''        if i % 2 == 0:
            out += "\\n\\\\hfill\\n"
        else:
            if (i+1) % 6 == 0 and (i+1) < len(data):
                out += "\\n\\\\vspace{0.5cm}\\n\\\\clearpage\\n\\\\noindent\\n"
            else:
                out += "\\n\\\\vspace{0.5cm}\\n\\\\noindent\\n"'''
)

# Put clearpage back before Lichess Exercises so they start fresh on their 6-grid
text = text.replace('\n\\vspace{1cm}\n\\section*{Lichess Exercises}', '\n\\clearpage\n\\section*{Lichess Exercises}')

with open("scratch/build_c2_tex_with_moves.py", "w", encoding="utf-8") as f:
    f.write(text)

with open("chapters/Chapter01_Mating_motifs/Chapter01_Mating_motifs.tex", "r", encoding="utf-8") as f:
    text = f.read()

text = text.replace('{0.65\linewidth}', '{0.90\linewidth}')
text = text.replace('\n\\vspace{1cm}\n\\section*{Lichess Exercises}', '\n\\clearpage\n\\section*{Lichess Exercises}')
text = text.replace('\n\\vspace{1cm}\n  \\section*{Lichess Exercises}', '\n\\clearpage\n  \\section*{Lichess Exercises}')

# Re-add clearpage for C1
text = text.replace('\\noindent\n  \\exblock{9}', '\\clearpage\n\\noindent\n  \\exblock{9}')
text = text.replace('\\noindent\n  \\exblockB{9}', '\\clearpage\n\\noindent\n  \\exblockB{9}')
text = text.replace('\\noindent\n  \\exblockB{17}', '\\clearpage\n\\noindent\n  \\exblockB{17}')

# Change vspace 0.1cm to 0.5cm to match the spacing
text = text.replace('\\vspace{0.1cm}', '\\vspace{0.5cm}')

with open("chapters/Chapter01_Mating_motifs/Chapter01_Mating_motifs.tex", "w", encoding="utf-8") as f:
    f.write(text)

import json
with open("templates/config.json", "r", encoding="utf-8") as f:
    config = json.load(f)
config["layout"]["exercise_width"] = "0.90\\linewidth"
config["layout"]["exercises_per_page"] = 6
with open("templates/config.json", "w", encoding="utf-8") as f:
    json.dump(config, f, indent=2)

with open("docs/ALGORITHM.md", "r", encoding="utf-8") as f:
    text = f.read()
text = text.replace('4 rows fit perfectly', '3 rows fit perfectly')
text = text.replace('`exercises_per_page`: default `8`.', '`exercises_per_page`: default `6`.')
text = text.replace('8 per page achieved', '6 per page achieved')
with open("docs/ALGORITHM.md", "w", encoding="utf-8") as f:
    f.write(text)

with open("docs/TEMPLATE.md", "r", encoding="utf-8") as f:
    text = f.read()
text = text.replace('0.65\\linewidth', '0.90\\linewidth')
text = text.replace('4 rows', '3 rows')
with open("docs/TEMPLATE.md", "w", encoding="utf-8") as f:
    f.write(text)
