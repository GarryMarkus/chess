import codecs

with codecs.open('Module 1 - Mating Motifs/module1.tex', 'r', 'utf-8') as f:
    content = f.read()

# Fix \text by using \mbox instead or importing amsmath
content = content.replace(r'\usepackage{microtype}', r'\usepackage{microtype}' + '\n' + r'\usepackage{amsmath}')

# Fix enumitem style
content = content.replace(r'\begin{description}[style=hanging, labelwidth=0pt, leftmargin=1.5em]', r'\begin{description}[leftmargin=1.5em, labelindent=0pt, itemindent=-1.5em]')

with codecs.open('Module 1 - Mating Motifs/module1.tex', 'w', 'utf-8') as f:
    f.write(content)
