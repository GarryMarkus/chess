import re
import json

def fix_chapter(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()

    # Change diagram width from 0.86 to 0.80 for consistent fit
    text = text.replace('{0.86\linewidth}', '{0.80\linewidth}')

    # Replace \vfill between rows with a fixed professional \vspace
    # But wait, \vfill\n\clearpage was used at the end of the page.
    # We want \vspace{1cm} between rows, and \vspace*{\fill}\n\clearpage at the end of the page.
    
    # First, let's normalize all \vfill to something else
    # Let's find exactly the \vfill\n\clearpage and replace with a marker
    text = text.replace('\\vfill\n\\clearpage', '===PAGEBREAK===')
    
    # Now the remaining \vfill are BETWEEN the rows.
    # Replace them with \vspace{1cm}
    text = text.replace('\\vfill', '\\vspace{1cm}')
    
    # Now put back the page break with a fill to absorb empty space
    text = text.replace('===PAGEBREAK===', '\\vspace*{\\fill}\n\\clearpage')

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(text)

fix_chapter("chapters/Chapter01_Mating_motifs/Chapter01_Mating_motifs.tex")
fix_chapter("chapters/Chapter02_Mating_motifs_2/Chapter02_Mating_motifs_2.tex")

# Also update config.json and scripts
with open("templates/config.json", "r", encoding="utf-8") as f:
    config = json.load(f)
config["layout"]["exercise_width"] = "0.80\\linewidth"
with open("templates/config.json", "w", encoding="utf-8") as f:
    json.dump(config, f, indent=2)

with open("docs/TEMPLATE.md", "r", encoding="utf-8") as f:
    text = f.read()
text = text.replace("0.86\\linewidth", "0.80\\linewidth")
with open("docs/TEMPLATE.md", "w", encoding="utf-8") as f:
    f.write(text)

# Also update build_c2_tex_with_moves.py for future
with open("scratch/build_c2_tex_with_moves.py", "r", encoding="utf-8") as f:
    text = f.read()
text = text.replace('{0.86\linewidth}', '{0.80\linewidth}')
text = text.replace('\\vfill\\n\\\\clearpage', '\\vspace*{\\fill}\\n\\\\clearpage')
text = text.replace('\\vfill\\n\\\\noindent', '\\vspace{1cm}\\n\\\\noindent')
with open("scratch/build_c2_tex_with_moves.py", "w", encoding="utf-8") as f:
    f.write(text)

# Also update generate_latex.py for future
with open("tools/generate_latex.py", "r", encoding="utf-8") as f:
    text = f.read()
text = text.replace('\\vfill\\n  \\\\clearpage', '\\vspace*{\\fill}\\n  \\\\clearpage')
text = text.replace('\\vfill\\n  \\\\noindent', '\\vspace{1cm}\\n  \\\\noindent')
with open("tools/generate_latex.py", "w", encoding="utf-8") as f:
    f.write(text)
