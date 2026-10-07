import json

def get_tex():
    return r'''\documentclass[12pt]{article}
\usepackage[a4paper, margin=1in]{geometry}
\usepackage{fontspec}
\usepackage{graphicx}
\usepackage{enumitem}
\usepackage{amssymb}

\pagestyle{plain}

\begin{document}

\begin{titlepage}
    \vspace*{5cm}
    \begin{center}
        {\Huge \textbf{Chapter 2: Mating Motifs 2}}\\[1cm]
        {\Large Garry Markus}
    \end{center}
\end{titlepage}

\tableofcontents
\clearpage

\section*{Theory}
\addcontentsline{toc}{section}{Theory}

In this lesson, we will study some more important mating motifs. Recognizing these patterns is crucial for launching successful attacks and anticipating your opponent's threats.

\subsection*{Legal's Mate}
This famous combination was first discovered by Sire de Légal. It typically involves a defender who sacrifices material by moving a pinned piece. Such moves are highly effective because the opponent rarely expects a player to intentionally abandon their strongest piece.

\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\triangle\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-1.png}
  \end{minipage}\\
  \vspace{0.1cm}
  \textbf{Diagram 2-1}
\end{minipage}
\hfill
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\triangle\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-2.png}
  \end{minipage}\\
  \vspace{0.1cm}
  \textbf{Diagram 2-2: Berliner -- Rott}
\end{minipage}

\vspace{0.5cm}
\begin{quote}
\textit{\textbf{Coach's Note:} Legal's Mate elegantly demonstrates the cooperation between three minor pieces. The core lesson is that even a pinned piece can still move, provided it is not the King that is being exposed to check!}
\end{quote}

\subsection*{Damiano's Mate}
For this mating motif, controlling the h7-square (or h2-square for Black) is critical. This is often achieved by a pawn on g6 (or g3), or by a knight or a bishop. A startling sacrifice of a rook (or even two rooks) serves to open the file and speed up the attack.

\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacktriangledown\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-3.png}
  \end{minipage}\\
  \vspace{0.1cm}
  \textbf{Diagram 2-3: Baburin -- Adianto}
\end{minipage}
\hfill
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacktriangledown\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-4.png}
  \end{minipage}\\
  \vspace{0.1cm}
  \textbf{Diagram 2-4}
\end{minipage}

\vspace{0.5cm}
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacktriangledown\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-5.png}
  \end{minipage}\\
  \vspace{0.1cm}
  \textbf{Diagram 2-5}
\end{minipage}
\hfill
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacktriangledown\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-6.png}
  \end{minipage}\\
  \vspace{0.1cm}
  \textbf{Diagram 2-6: Model -- Goldberg}
\end{minipage}

\clearpage

\subsection*{Greco's Mate}
Named after the brilliant 17th-century Italian player Gioachino Greco, this mate uses a bishop to control the escape square in the corner, while the queen or a rook delivers the final blow along the edge of the board.

\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacktriangledown\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-7.png}
  \end{minipage}\\
  \vspace{0.1cm}
  \textbf{Diagram 2-7: N.N. -- Greco}
\end{minipage}
\hfill
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\triangle\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-8.png}
  \end{minipage}\\
  \vspace{0.1cm}
  \textbf{Diagram 2-8}
\end{minipage}

\vspace{0.5cm}
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacktriangledown\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-9.png}
  \end{minipage}\\
  \vspace{0.1cm}
  \textbf{Diagram 2-9}
\end{minipage}
\hfill
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\triangle\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-10.png}
  \end{minipage}\\
  \vspace{0.1cm}
  \textbf{Diagram 2-10: Queen's Gambit Var.}
\end{minipage}

\vspace{0.5cm}
\begin{quote}
\textit{\textbf{Coach's Note:} In Greco's mate, the bishop is the silent killer. It prevents the defending king from fleeing to the corner, turning a seemingly innocuous check on the h-file into a sudden execution.}
\end{quote}

\clearpage

\subsection*{Lolli's Mate \& Blackburne's Mate}
A pawn on f6 (or f3) should put the defender on `red alert'. Lolli's mate exploits this advanced pawn combined with the Queen to infiltrate the king's fortress. Blackburne's mate, on the other hand, utilizes the power of the bishop pair alongside a knight on g5 for a startling queen sacrifice!

\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\triangle\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-11.png}
  \end{minipage}\\
  \vspace{0.1cm}
  \textbf{Diagram 2-11: Heintze -- Gratias}
\end{minipage}
\hfill
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\triangle\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-12.png}
  \end{minipage}\\
  \vspace{0.1cm}
  \textbf{Diagram 2-12: Yusupov -- Scheeren}
\end{minipage}

\vspace{0.5cm}
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\triangle\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-13.png}
  \end{minipage}\\
  \vspace{0.1cm}
  \textbf{Diagram 2-13: Olesen -- Buehl}
\end{minipage}

\subsection*{Pillsbury's Mate}
In this motif, which exploits the combined force of bishop and rook, an open g-file is decisive.

\vspace{0.5cm}
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\triangle\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-14.png}
  \end{minipage}\\
  \vspace{0.1cm}
  \textbf{Diagram 2-14: Pillsbury -- Lee}
\end{minipage}
\hfill
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacktriangledown\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-15.png}
  \end{minipage}\\
  \vspace{0.1cm}
  \textbf{Diagram 2-15: Euwe -- Romanovsky}
\end{minipage}

\clearpage
\section*{Book Exercises}
\addcontentsline{toc}{section}{Book Exercises}

\newcommand{\exblock}[4]{%
  \begin{minipage}[t]{0.48\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.85\linewidth}
    \makebox[\linewidth][r]{#4}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/ex2-#1.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Ex. 2-#1 (#3)}
  \end{minipage}%
}

'''

def gen_book_exercises():
    import json
    with open("chapters/Chapter02_Mating_motifs_2/diagrams.json") as f:
        data = json.load(f)
    
    out = ""
    for i in range(1, 13):
        ex_id = f"ex2-{i}"
        if ex_id not in data: continue
        
        fen = data[ex_id]["fen"]
        to_move = data[ex_id]["to_move"]
        sym = r'\(\triangle\)' if to_move == "White" else r'\(\blacktriangledown\)'
        
        stars_map = {
            1: r'\(\star\)',
            2: r'\(\star\)',
            3: r'\(\star\)',
            4: r'\(\star\star\star\)',
            5: r'\(\star\)',
            6: r'\(\star\star\)',
            7: r'\(\star\)',
            8: r'\(\star\star\)',
            9: r'\(\star\star\)',
            10: r'\(\star\star\)',
            11: r'\(\star\star\)',
            12: r'\(\star\star\)'
        }
        stars = stars_map.get(i, r'\(\star\)')
        
        out += f"\\exblock{{{i}}}{{ {to_move} to move }}{{ {stars} }}{{ {sym} }}"
        if i % 2 == 1:
            out += "\n\\hfill\n"
        else:
            out += "\n\\vspace{0.1cm}\n\\noindent\n"
        if i % 6 == 0 and i < 12:
            out += "\\clearpage\n\\noindent\n"
            
    return out

def gen_lichess_exercises():
    import json
    with open("chapters/Chapter02_Mating_motifs_2/lichess_exercises.json") as f:
        data = json.load(f)
    
    out = r'''
\clearpage
\section*{Lichess Exercises}
\addcontentsline{toc}{section}{Lichess Exercises}

\newcommand{\exblockB}[4]{%
  \begin{minipage}[t]{0.48\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.85\linewidth}
    \makebox[\linewidth][r]{#4}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/lic-#1.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Ex. L-#1 (#3)}
  \end{minipage}%
}
\noindent
'''
    for i, ex in enumerate(data):
        sym = r'\(\triangle\)' if ex["to_move"] == "White" else r'\(\blacktriangledown\)'
        stars = ex["stars"]
        
        out += f"\\exblockB{{{i+1}}}{{}}{{ {stars} }}{{ {sym} }}"
        if (i+1) % 2 == 1:
            out += "\n\\hfill\n"
        else:
            out += "\n\\vspace{0.1cm}\n\\noindent\n"
        if (i+1) % 6 == 0 and (i+1) < len(data):
            out += "\\clearpage\n\\noindent\n"
            
    return out

def gen_solutions():
    import json
    with open("chapters/Chapter02_Mating_motifs_2/lichess_exercises.json") as f:
        data = json.load(f)
        
    out = r'''
\clearpage
\section*{Solutions}
\addcontentsline{toc}{section}{Solutions}
\subsection*{Lichess Exercises}
\begin{description}[leftmargin=1.5em, labelindent=0pt, itemindent=-1.5em]
'''
    for i, ex in enumerate(data):
        moves = ex['solution'].split()
        formatted_moves = ""
        if ex['to_move'].lower() == 'white':
            for j in range(0, len(moves), 2):
                move_num = j//2 + 1
                formatted_moves += f"\\textbf{{{move_num}.~{moves[j]}}} "
                if j+1 < len(moves):
                    formatted_moves += f"\\textbf{{{moves[j+1]}}} "
        else:
            formatted_moves += f"\\textbf{{1...{moves[0]}}} "
            for j in range(1, len(moves), 2):
                move_num = j//2 + 2
                formatted_moves += f"\\textbf{{{move_num}.~{moves[j]}}} "
                if j+1 < len(moves):
                    formatted_moves += f"\\textbf{{{moves[j+1]}}} "
        formatted_moves = formatted_moves.replace('#', r'\#')
        out += f"  \\item[Ex. L-{i+1}:] {formatted_moves.strip()}\n"
        
    out += r'''\end{description}
\end{document}
'''
    return out

tex = get_tex() + "\\noindent\n" + gen_book_exercises() + gen_lichess_exercises() + gen_solutions()

with open("chapters/Chapter02_Mating_motifs_2/Chapter02_Mating_motifs_2.tex", "w", encoding='utf-8') as f:
    f.write(tex)

