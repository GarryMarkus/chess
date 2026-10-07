with open("chapters/Chapter01_Mating_motifs/Chapter01_Mating_motifs.tex", "r", encoding="utf-8") as f:
    text = f.read()

import re
# Remove ALL clearpages and vfills inside the exercise sections
# Then we will inject them back at exactly the right spots.

# First, extract the Book Exercises and Lichess Exercises blocks
book_start = text.find('\\section*{Book Exercises}')
lichess_start = text.find('\\section*{Lichess Exercises}')
solutions_start = text.find('\\section*{Solutions}')

book_block = text[book_start:lichess_start]
lichess_block = text[lichess_start:solutions_start]

# Clean up book block
book_block = re.sub(r'\\clearpage\n', '', book_block)
book_block = re.sub(r'\\vfill\n', '', book_block)
book_block = re.sub(r'\\vspace\{.*?\}\n', '', book_block)

# Clean up lichess block
lichess_block = re.sub(r'\\clearpage\n', '', lichess_block)
lichess_block = re.sub(r'\\vfill\n', '', lichess_block)
lichess_block = re.sub(r'\\vspace\{.*?\}\n', '', lichess_block)

# Now inject proper spacing and clearpage for book block
new_book = ""
lines = book_block.split('\\noindent')
# lines[0] has section header etc
new_book += lines[0].strip() + "\n\n\\noindent\n"

# The rest of lines are exercises.
# Wait, they might not be neatly split. Let's just find all \exblock and \exblockB
def reformat_block(block, ex_pattern):
    # Find all exblocks
    exs = re.findall(ex_pattern, block)
    header = block[:block.find(exs[0])] if exs else block
    # clear \noindent from header
    header = header.replace('\\noindent', '').strip()
    
    out = header + "\n\n"
    for i, ex in enumerate(exs):
        if i % 2 == 0:
            out += "\\noindent\n" + ex + "\n\\hfill\n"
        else:
            out += ex + "\n"
            if i < len(exs) - 1:
                if (i + 1) % 6 == 0:
                    out += "\\vfill\n\\clearpage\n"
                else:
                    out += "\\vfill\n"
    return out

new_book = reformat_block(book_block, r'\\exblock\{.*?\}\{.*?\}\{.*?\}\{.*?\}')
new_lichess = "\\clearpage\n" + reformat_block(lichess_block, r'\\exblockB\{.*?\}\{.*?\}\{.*?\}\{.*?\}')

text = text[:book_start] + new_book + "\n\n" + new_lichess + "\n\n\\clearpage\n" + text[solutions_start:]

with open("chapters/Chapter01_Mating_motifs/Chapter01_Mating_motifs.tex", "w", encoding="utf-8") as f:
    f.write(text)
