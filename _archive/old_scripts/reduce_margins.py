import codecs

file_path = 'Module 1 - Mating Motifs/module1.tex'

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Original was probably \usepackage[inner=3cm, outer=2cm, top=2.5cm, bottom=2.5cm]{geometry}
# Let's find the line and replace it
import re
new_geom = r'\\usepackage[inner=2.0cm, outer=1.5cm, top=2.0cm, bottom=2.0cm]{geometry}'
content = re.sub(r'\\usepackage\[.*?\]\{geometry\}', new_geom, content)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Reduced margins in module1.tex")
