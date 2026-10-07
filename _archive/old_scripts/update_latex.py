import re

fens = {
    "1-1": "6k1/8/p7/r1r2Pp1/3R2Pp/1p6/1P4P1/3R2K1 w - - 0 1",
    "1-2": "r2r2k1/pq6/1p2pQ2/n1QP4/2P5/8/P4PPP/3RR1K1 w - - 0 1",
    "1-3": "1q3rbk/Q5pp/8/3P4/1r3n2/R3N3/2B2PPP/5RK1 b - - 0 1",
    "1-4": "6k1/p4p1p/3p1p2/2p1r3/2PnrqN1/P6P/1P1Q1PP1/3R1RK1 b - - 0 1",
    "1-5": "6k1/5pp1/8/5P2/R6p/1P3N1P/3rnrPK/6R1 b - - 0 1",
    "1-6": "6k1/5pp1/8/5P2/R6p/1P3n1P/3r4/6RK w - - 0 1",
    "1-7": "r2q2rk/ppp4p/3p4/2b2Q2/3pPBR1/2P2n2/PP3P1P/RNB4K b - - 0 1",
    "1-8": "r4rk1/1pb2ppp/p2qbnn1/1P1pp3/8/1BP2N1P/PBN2PP1/R2Q1RK1 b - - 0 1",
    "1-9": "rb2r2k/1p1b1ppp/p1nq4/3p4/3Nn3/1QB1PN2/PP2BPPP/2R2RK1 b - - 0 1",
    "1-10": "5rk1/pp1nqrp1/2p3p1/4p3/4P1P1/1BP2P2/PP2Q3/3RK2R w - - 0 1",
    "1-11": "6rk/qp1r2pp/1bpp1p1B/p1nPP2Q/P1P1P3/2N4P/1P3P1K/1R4R1 w - - 0 1",
    "1-12": "2k1rb1r/ppp3pp/2np1q2/5b2/2B2P2/2P1BQ2/PP1N1P1P/2KR3R b - - 0 1",
    "1-13": "2kr1bnr/pp1nqppp/2p1b3/8/4PB2/2N2NP1/PPP1Q2P/2KR1B1R w - - 0 1",
    "ex1-1": "3r1rk1/pp3ppp/3pn3/1qpN4/5PP1/P5PQ/1PP5/1K1R4 w - - 0 1",
    "ex1-2": "6R1/2p1qr1k/1p1p1r1p/p3p3/2P1P3/2P3Q1/PP3P2/2K3R1 w - - 0 1",
    "ex1-3": "2kr2nr/pp1n1ppp/2p1p3/8/1P1P1B2/2N2Q1P/1PPKBPP1/7q w - - 0 1",
    "ex1-4": "5r2/p3Qnkp/1p3Np1/2p3P1/3q4/5P2/PP3R1r/4R1K1 w - - 0 1",
    "ex1-5": "r1b2r1k/ppb2ppB/3q4/8/2PN1n1Q/PP6/1B3PPP/R4RK1 b - - 0 1",
    "ex1-6": "5r1k/6p1/p2p1rRp/2pPpq1Q/8/PPp1P3/5P1R/K7 w - - 0 1",
    "ex1-7": "r1n3k1/pp2q2p/2ppr1pQ/4p3/8/2N4R/PPP3PP/5RK1 w - - 0 1",
    "ex1-8": "4rr1k/p4pb1/5R1p/1p2q3/3p4/3P2R1/PP1Q2BP/7K w - - 0 1",
    "ex1-9": "r4r1k/ppn4p/2p2N2/4P3/2pP1N2/5K2/PPP5/6R1 w - - 0 1",
    "ex1-10": "k1r5/1p4pq/p7/5N2/3nQ3/P7/RPP2PPP/2B2RK1 b - - 0 1",
    "ex1-11": "5r1k/1p1br2p/pqnBpp2/3p4/3P4/P1NQ1N2/1PB3PP/R3R1K1 w - - 0 1",
    "ex1-12": "2kr1r2/pp1n3p/2p1bp2/8/5B2/8/PP2BP1P/2R1K1R1 w - - 0 1"
}

with open("Module 1 - Mating Motifs/module1.tex", "r", encoding="utf-8") as f:
    tex = f.read()

# 1. Add \usepackage{xskak} and \usepackage{chessboard}
if "\\usepackage{chessboard}" not in tex:
    tex = tex.replace("\\usepackage{graphicx}", "\\usepackage{graphicx}\n\\usepackage{xskak}\n\\usepackage{chessboard}")

# 2. Add \setchessboard defaults right before \begin{document}
if "\\setchessboard" not in tex:
    setup_cmd = r'''
\setchessboard{
    showmover=false,
    margin=true,
    linewidth=0.1em,
    boardfontsize=18pt
}
'''
    tex = tex.replace("\\begin{document}", setup_cmd + "\n\\begin{document}")

# 3. Replace theory diagrams (\includegraphics -> \chessboard)
for i in range(1, 14):
    fen = fens[f"1-{i}"]
    # The previous code had: \includegraphics[width=0.95\linewidth]{diagrams/1-1.png}
    # We replace the whole includegraphics command with chessboard
    pattern = r"\\includegraphics\[.*?\]\{diagrams/1-" + str(i) + r"\.png\}"
    replacement = f"\\\\chessboard[setfen={fen}, boardfontsize=20pt]"
    tex = re.sub(pattern, replacement, tex)

# 4. Modify \exblock macro definition
# Previous: \newcommand{\exblock}[4]{% ... \includegraphics[width=0.86\linewidth]{diagrams/ex1-#1.png}\\ ... }
exblock_def_pattern = r"\\newcommand\{\\exblock\}\[4\]\{.*?\\includegraphics\[.*?\]\{diagrams/ex1-#1\.png\}"
if "\\newcommand{\\exblock}[4]" in tex:
    # Manual replacement since it spans multiple lines.
    tex = tex.replace(
        "\\newcommand{\\exblock}[4]{%\n  \\begin{minipage}[t]{0.48\\textwidth}\n  \\vspace{0pt}\n  \\centering\n  \\includegraphics[width=0.86\\linewidth]{diagrams/ex1-#1.png}",
        "\\newcommand{\\exblock}[5]{%\n  \\begin{minipage}[t]{0.48\\textwidth}\n  \\vspace{0pt}\n  \\centering\n  \\chessboard[setfen=#5, boardfontsize=16pt]"
    )

# 5. Modify all \exblock invocations to include the 5th argument
for i in range(1, 13):
    fen = fens[f"ex1-{i}"]
    # Match something like: \exblock{1}{White to move}{\(\star\)}{\(\triangle\)}
    # and replace with: \exblock{1}{White to move}{\(\star\)}{\(\triangle\)}{FEN}
    # Be careful, python regex needs escaping.
    pattern = r"(\\exblock\{" + str(i) + r"\})([^\{]*\{[^}]*\})([^\{]*\{[^}]*\})([^\{]*\{[^}]*\})"
    # Actually, simpler: just find \exblock{i}{...}{...}{...}
    # Let's use a simpler approach.
    pass

# Better approach for #5:
# Find exactly \exblock{i}{text}{stars}{triangle}
for i in range(1, 13):
    fen = fens[f"ex1-{i}"]
    # Let's search for \exblock{i}{
    # Since text can contain {}, we just find \exblock{i} and then find the end of the 3rd argument after that.
    # It's easier to just do a regex that matches 4 curly brace groups.
    pattern = r"(\\exblock\{" + str(i) + r"\}\{.*\}\{.*\}\{.*\})"
    # Wait, regex is greedy. Let's do non-greedy
    pattern = r"(\\exblock\{" + str(i) + r"\}\{.*?\}\{.*?\}\{.*?\})"
    
    def repl(m):
        # Only append {fen} if not already appended
        return m.group(1) + f"{{{fen}}}"
        
    tex = re.sub(pattern, repl, tex)

# Let's double check if my regex worked by printing the updated instances
for i in range(1, 3):
    print(re.search(r"\\exblock\{" + str(i) + r"\}\{.*?\}\{.*?\}\{.*?\}\{.*?\}", tex))


with open("Module 1 - Mating Motifs/module1_fixed.tex", "w", encoding="utf-8") as f:
    f.write(tex)

print("Saved module1_fixed.tex")
