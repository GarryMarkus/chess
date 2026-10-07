import json
import cv2
import os

with open('diagrams.json', 'r') as f:
    fens = json.load(f)

boards_info = [
    ("page_9.png", ["1-1", "1-2"]),
    ("page_10.png", ["1-3", "1-4", "1-5"]),
    ("page_11.png", ["1-6", "1-7", "1-8"]),
    ("page_12.png", ["1-9", "1-10", "1-11"]),
    ("page_13.png", ["1-12", "1-13"]),
    ("page_14.png", ["ex1-1", "ex1-2", "ex1-3", "ex1-4", "ex1-5", "ex1-6"]),
    ("page_15.png", ["ex1-7", "ex1-8", "ex1-9", "ex1-10", "ex1-11", "ex1-12"])
]

def get_boards(page):
    img = cv2.imread(page, cv2.IMREAD_GRAYSCALE)
    blur = cv2.GaussianBlur(img, (5,5), 0)
    _, thresh = cv2.threshold(blur, 200, 255, cv2.THRESH_BINARY_INV)
    h_lines = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (20,1)))
    v_lines = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (1,20)))
    grid = cv2.add(h_lines, v_lines)
    contours, _ = cv2.findContours(grid, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    boards = []
    for cnt in contours:
        x, y, w, h = cv2.boundingRect(cnt)
        if w > 200 and h > 200 and 0.9 < w/float(h) < 1.1:
            boards.append((x,y,w,h))
    boards.sort(key=lambda b: (b[1]//100, b[0]))
    return boards, img

if not os.path.exists('tools/crops'):
    os.makedirs('tools/crops')

tex_content = r'''\documentclass[a4paper,10pt]{article}
\usepackage[margin=1cm]{geometry}
\usepackage{graphicx}
\usepackage{longtable}
\usepackage{array}
\begin{document}
\section*{Contact Sheet: Diagram Verification}
\begin{longtable}{|c|c|m{6cm}|}
\hline
\textbf{Source Crop} & \textbf{Rendered Diagram} & \textbf{FEN} \\
\hline
\endhead
'''

for page, ids in boards_info:
    boards, img = get_boards(page)
    for i, b in enumerate(boards):
        if i >= len(ids): break
        dia_id = ids[i]
        fen = fens[dia_id]['fen']
        
        x, y, w, h = b
        crop = img[y:y+h, x:x+w]
        crop_path = f"tools/crops/crop_{dia_id}.png"
        cv2.imwrite(crop_path, crop)
        
        # We rendered them in "Module 1 - Mating Motifs/diagrams/"
        rendered_path = f"../Module 1 - Mating Motifs/diagrams/{dia_id}.png"
        # We need relative paths for latex
        tex_content += f'''
\\begin{{minipage}}{{4cm}}\\vspace{{1mm}}\\includegraphics[width=4cm]{{crops/crop_{dia_id}.png}}\\vspace{{1mm}}\\end{{minipage}} &
\\begin{{minipage}}{{4cm}}\\vspace{{1mm}}\\includegraphics[width=4cm]{{{rendered_path}}}\\vspace{{1mm}}\\end{{minipage}} &
\\textbf{{{dia_id}}}\\\\ {fen} \\\\
\\hline
'''

tex_content += r'''\end{longtable}
\end{document}
'''

with open('tools/contact_sheet.tex', 'w') as f:
    f.write(tex_content)
