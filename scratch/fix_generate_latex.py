with open('tools/generate_latex.py', 'r', encoding='utf-8') as f:
    text = f.read()

import re
text = re.sub(r'blocks \+= "\\\\vspace\{0\.1cm\}\\n\\\\noindent\\n"', 'blocks += "\\\\vfill\\n\\\\noindent\\n"', text)

text = text.replace(
'''          if i < len(exercises) - 2:
              blocks += "\\\\vfill\\n\\\\noindent\\n"''',
'''          if i < len(exercises) - 2:
              if (i // 2 + 1) % (config['layout']['exercises_per_page'] // 2) == 0:
                  blocks += "\\\\vfill\\n\\\\clearpage\\n\\\\noindent\\n"
              else:
                  blocks += "\\\\vfill\\n\\\\noindent\\n"'''
)

with open('tools/generate_latex.py', 'w', encoding='utf-8') as f:
    f.write(text)
