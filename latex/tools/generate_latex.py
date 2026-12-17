import json
import math

def build_puzzle_grid(exercises, config):
    blocks = ""
    for i, ex in enumerate(exercises):
        fen = ex['fen']
        to_move = ex['to_move']
        sym = r'\(\square\)' if to_move == "White" else r'\(\blacksquare\)'
        stars = ex['stars']

        if 'id' in ex:
            ex_id = ex['id']
            prefix = "L" if ex_id.startswith("lic") else "2"
            num = ex_id.split("-")[1]
            blocks += f"  \\exblockB{{{num}}}{{}}{{ {stars} }}{{{sym}}}\n"
        else:
            blocks += f"  \\exblock{{{i+1}}}{{{to_move} to move}}{{{stars}}}{{{sym}}}\n"

        if i % 2 == 0:
            blocks += "  \\hfill\n"
        else:
            if i < len(exercises) - 1:
                if (i // 2 + 1) % (config['layout']['exercises_per_page'] // 2) == 0:
                    blocks += "  \\vspace*{\fill}\n  \\clearpage\n  \\noindent\n"
                else:
                    blocks += "  \\vspace{0.5cm}\n  \\noindent\n"
    return blocks
