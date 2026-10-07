import codecs
import re

file_path = 'Module 1 - Mating Motifs/module1.tex'

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update Geometry for slightly more vertical room
new_geom = r'\\usepackage[inner=2.0cm, outer=1.5cm, top=1.5cm, bottom=1.5cm]{geometry}'
content = re.sub(r'\\usepackage\[.*?\]\{geometry\}', new_geom, content)

# 2. Increase diagram sizes
# Theory diagrams: from 0.75 back up to 0.95
content = re.sub(r'\\includegraphics\[width=0\.75\\linewidth\]\{diagrams/1-', r'\\includegraphics[width=0.95\\linewidth]{diagrams/1-', content)

# Exercise diagrams (in \exblock definition): from 0.75 back up to 0.85
content = re.sub(r'\\includegraphics\[width=0\.75\\linewidth\]\{diagrams/ex1-', r'\\includegraphics[width=0.88\\linewidth]{diagrams/ex1-', content)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Increased diagram sizes in module1.tex")
