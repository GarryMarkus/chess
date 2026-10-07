import codecs
import re

file_path = 'Module 1 - Mating Motifs/module1.tex'

with codecs.open(file_path, 'r', 'utf-8') as f:
    content = f.read()

# 1. Reduce diagram sizes to fit more per page
content = content.replace(r'[width=0.9\linewidth]', r'[width=0.75\linewidth]')
content = content.replace(r'[width=0.85\linewidth]', r'[width=0.75\linewidth]')

# 2. Reduce excessive vertical spacing
content = content.replace(r'\vspace{0.8cm}', r'\vspace{0.3cm}')
content = content.replace(r'\vspace{0.6cm}', r'\vspace{0.3cm}')
content = content.replace(r'\vspace{1.5cm}', r'\vspace{0.6cm}') # Exercise rows

# 3. Remove \needspace to prevent artificial page breaking (which leaves empty half pages)
content = re.sub(r'\\needspace\{.*?\}', '', content)

# 4. Enforce \raggedbottom explicitly to avoid any weird stretching, though it's default
if '\\begin{document}' in content and '\\raggedbottom' not in content:
    content = content.replace('\\begin{document}', '\\raggedbottom\n\\begin{document}')

with codecs.open(file_path, 'w', 'utf-8') as f:
    f.write(content)

print("Updated module1.tex for denser layout.")
