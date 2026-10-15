import json
import os
import chess

def generate_c16_tex():
    lic_path = "chapters/yusupov_fundamentals_1/Chapter16_Queen_against_pawn/lichess_exercises.json"
    with open(lic_path, "r", encoding="utf-8") as f:
        lichess = json.load(f)

    tex_content = r'''\documentclass[12pt,twoside]{article}
\usepackage[a4paper, margin=2.0cm]{geometry}
\usepackage{fontspec}
\usepackage{microtype}
\usepackage{fancyhdr}
\usepackage{tocloft}
\usepackage{chess_macros}

\raggedright
\pagestyle{plain}
\renewcommand{\headrulewidth}{0pt}
\renewcommand{\footrulewidth}{0pt}

\flushbottom

\begin{document}

\begin{titlepage}
    \centering
    \vspace*{8cm}
    {\Huge \textbf{Chapter 16: Queen Against Pawn}\par}
    \vspace{1.5cm}
    {\Large Garry Markus\par}
    \vfill
\end{titlepage}

\clearpage
\pagenumbering{roman}
\tableofcontents
\clearpage

\pagenumbering{arabic}
\setcounter{page}{1}

\section*{Chapter 16: Queen Against Pawn}
\addcontentsline{toc}{section}{Queen Against Pawn}

The endgame of queen against pawn is of fundamental practical importance. A queen wins easily against a pawn on the 6th rank, but a pawn on the 7th rank requires precise theoretical knowledge:
\begin{enumerate}[noitemsep,topsep=2pt]
  \item \textbf{Knight or Central Pawn:} Always winning. The queen forces the enemy king to block its pawn, gaining tempi for the attacking king to advance.
  \item \textbf{Rook or Bishop Pawn:} Often drawn due to stalemate defenses in the corner, unless the attacking king is already inside the winning zone.
  \item \textbf{Queen in front of the pawn:} The position is unconditionally won.
\end{enumerate}

\subsection*{Knight \& Central Pawns on the 7th Rank}
\addcontentsline{toc}{subsection}{Knight \& Central Pawns on the 7th Rank}

Driving the defending king in front of the pawn to win tempi for the king:

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/16-1.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 16-1}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 1: The Standard Winning Method}\\
  \textit{White to move wins: \evalww}\\[0.12cm]
  \textbf{1.~Qe8+ Kf2 2.~Qa4 Ke2 3.~Qe4+ Kf2 4.~Qd3 Ke1 5.~Qe3+ Kd1}\\
  Black's king is forced to block the pawn. White now marches the king closer:\\
  \textbf{6.~Kb7! Kc2 7.~Qe4+ Kc1 8.~Qc4+ Kb2 9.~Qd3 Kc1 10.~Qc3+ Kd1 11.~Kc6 Ke2 12.~Qc2 Ke1 13.~Qe4+ Kf2 14.~Qd3 Ke1 15.~Qe3+ Kd1 16.~Kd5 Kc2 17.~Qe4+ Kc1 18.~Qc4+ Kb1 19.~Qd3+ Kc1 20.~Qc3+ Kd1 21.~Ke4 Ke2 22.~Qe3+ Kd1 23.~Kd3\evalww}\\
  White wins the pawn on the next move.
\end{minipage}

\vspace{0.3cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/16-2.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 16-2}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 2: The Mating Resource}\\
  \textit{White to move wins: \evalww}\\[0.12cm]
  \textbf{1.~Qe4+ Kf2 2.~Qd3 Ke1 3.~Qe3+ Kf1!}\\
  Black plays for stalemate: capturing on d2 is stalemate! White avoids the trap by creating a mating net:\\
  \textbf{4.~Qf3+ Ke1 5.~Kg2! d1=Q 6.~Qf2\#\evalww}\\
  A picture-perfect checkmate.
\end{minipage}

\clearpage
\subsection*{Rook Pawns \& Lolli's Maneuver}
\addcontentsline{toc}{subsection}{Rook Pawns \& Lolli's Maneuver}

Against a rook pawn on the 7th rank, the standard winning method fails because when the defending king retreats to the corner square (e.g. a1 or h1), it is stalemated if the queen pins or attacks the pawn.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/16-3.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 16-3}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 3: G.~Lolli, 1763}\\
  \textit{White to move wins: \evalww}\\[0.15cm]
  The white king is outside the normal winning zone, but a beautiful geometric maneuver bridges the gap:\\
  \textbf{1.~Kb6!}\\
  If 1.~Qe4? Kb2 2.~Qb4+ Kc2 3.~Qa3 Kb1 4.~Qb3+ Ka1!\evaleq{} is drawn.\\
  \textbf{1...Kb2 2.~Ka5+! Kc1 3.~Qh1+ Kb2 4.~Qg2+ Kb1 5.~Ka4! a1=Q+ 6.~Kb3!\evalww}\\
  See Diagram 16-4. Despite Black promoting to a queen, mate on c2 or f1 cannot be stopped.
\end{minipage}

\vspace{0.3cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/16-4.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 16-4}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 3b: Lolli's Mating Position}\\
  \textit{Black to move; White mates}\\[0.15cm]
  Black has successfully queened the pawn, but the geometry of the corner proves fatal. White threatens 7.~Qc2\# and 7.~Qf1\#, against which Black's newly minted queen is entirely powerless.
\end{minipage}

\vspace{0.3cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/16-5.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 16-5}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 4: Bishop Pawn Stalemate Defense}\\
  \textit{White to move; Draw: \evaleq}\\[0.15cm]
  The white king is outside the winning zone. The stalemate defense holds:\\
  \textbf{1.~Qb4+ Ka2 2.~Qc3 Kb1 3.~Qb3+ Ka1! 4.~Qxc2\evaleq}\\
  Stalemate! If 2.~Qd2 Kb1! 3.~Qd3 Ka1! 4.~Qe2 Ka1!\evaleq, White cannot make progress.
\end{minipage}

\clearpage
\subsection*{Bishop Pawns \& Pawns on the 6th Rank}
\addcontentsline{toc}{subsection}{Bishop Pawns \& Pawns on the 6th Rank}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/16-6.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 16-6}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 5: King on the Wrong Side}\\
  \textit{White to move wins: \evalww}\\[0.15cm]
  When the defending king is on the wrong side of the bishop pawn, no stalemate defense exists:\\
  \textbf{1.~Qd4+ Ke2 2.~Qc3 Kd1 3.~Qd3+ Kc1 4.~Kc4! Kb2 5.~Qd2 Kb1 6.~Kb3 c1=Q 7.~Qa2\#\evalww}
\end{minipage}

\vspace{0.3cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/16-7.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 16-7}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 6: Winning by Triangulation}\\
  \textit{White to move wins: \evalww}\\[0.15cm]
  \textbf{1.~Qd4+ Kc1 2.~Qa1+ Kd2 3.~Qb2 Kd1 4.~Kf2 Kd2 5.~Qd4+ Kc1 6.~Ke2 Kb1 7.~Qb4+ Ka2 8.~Kd2\evalww}\\
  White restricts the black king and captures the pawn.
\end{minipage}

\vspace{0.3cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/16-8.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 16-8}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 7: I.~Horowitz, 1965}\\
  \textit{Pawn on the 6th rank; White wins: \evalww}\\[0.15cm]
  With a pawn on the 6th rank, White's task is much simpler as no immediate stalemate threat exists:\\
  \textbf{1.~Qf6! Kb3 2.~Qd4 c2 3.~Qa1!\evalww}\\
  The queen securely blocks the pawn in front, after which the white king strolls in to conclude the game.
\end{minipage}

\begin{quote}
\textit{\textbf{Coach's Note:} When the opposing king steps away from the blocking square onto the bishop or rook file to play for stalemate, immediately look for a mating net with your king and queen.}
\end{quote}

\clearpage
\section*{Book Exercises}
\addcontentsline{toc}{section}{Book Exercises}

\noindent
\exblock{build/diagrams/ex16-1.png}{Ex. 16-1}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex16-2.png}{Ex. 16-2}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex16-3.png}{Ex. 16-3}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex16-4.png}{Ex. 16-4}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex16-5.png}{Ex. 16-5}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex16-6.png}{Ex. 16-6}{\(\star\star\)}{\(\square\)}
\vspace*{\fill}
\clearpage
\noindent
\exblock{build/diagrams/ex16-7.png}{Ex. 16-7}{\(\star\star\star\)}{\(\blacksquare\)}
\hfill
\exblock{build/diagrams/ex16-8.png}{Ex. 16-8}{\(\star\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex16-9.png}{Ex. 16-9}{\(\star\star\star\)}{\(\blacksquare\)}
\hfill
\exblock{build/diagrams/ex16-10.png}{Ex. 16-10}{\(\star\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex16-11.png}{Ex. 16-11}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex16-12.png}{Ex. 16-12}{\(\star\star\star\)}{\(\square\)}

\clearpage
\section*{Lichess Exercises}
\addcontentsline{toc}{section}{Lichess Exercises}
'''

    # Add Lichess pages (4 pages of 6)
    for page in range(4):
        start = page * 6
        puzzles_page = lichess[start:start+6]
        tex_content += "\\noindent\n"
        for row in range(3):
            p1 = puzzles_page[row * 2]
            p2 = puzzles_page[row * 2 + 1]
            num1 = start + row * 2 + 1
            num2 = start + row * 2 + 2
            sym1 = r'\(\square\)' if p1['to_move'] == 'White' else r'\(\blacksquare\)'
            sym2 = r'\(\square\)' if p2['to_move'] == 'White' else r'\(\blacksquare\)'
            tex_content += f"\\exblockB{{build/diagrams/lic-{num1}.png}}{{Ex. L-{num1}}}{{{p1['stars']}}}{{{sym1}}}\n"
            tex_content += "\\hfill\n"
            tex_content += f"\\exblockB{{build/diagrams/lic-{num2}.png}}{{Ex. L-{num2}}}{{{p2['stars']}}}{{{sym2}}}\n"
            if row < 2:
                tex_content += "\\par\\vspace{0.5cm}\\noindent\n"
            else:
                if page < 3:
                    tex_content += "\\vspace*{\\fill}\n\\clearpage\n"
                else:
                    tex_content += "\n\\clearpage\n"

    # Add Solutions section
    tex_content += r'''\section*{Solutions}
\addcontentsline{toc}{section}{Solutions}

\subsection*{Book Exercises}
\begin{description}[leftmargin=1.5em, labelindent=0pt, itemindent=-1.5em]
  \item[Ex. 16-1:] \textbf{1.~Qc4+!} (Evaluation: \evalww, 1 point). \textbf{1...Kd2 2.~Qb3 Kc1 3.~Qc3+ Kb1 4.~Kd6 Ka2 5.~Qa5+ Kb3 6.~Qb5+ Kc2 7.~Qc4+ Kd2 8.~Qb3 Kc1 9.~Qc3+ Kb1 10.~Kc5 Ka2 11.~Qa5+ Kb3 12.~Qb4+ Kc2 13.~Qc4+ Kd2 14.~Qb3 Kc1 15.~Qc3+ Kb1 16.~Kb4 Ka2 17.~Qa3+ Kb1 18.~Kc3\evalww} (1 point). White systematically forces the king in front of the pawn and brings his own king to c3. (2 points total).

  \item[Ex. 16-2:] \textbf{1.~Kh8!\evaleq} (1 point). Evaluation: \evaleq{} (1 point). Stalemate defense against the rook pawn! (2 points total).

  \item[Ex. 16-3:] \textbf{1.~Ka8!\evaleq} (1 point). Evaluation: \evaleq{} (1 point). After \textbf{1...Qxc7} White is stalemated! The bishop pawn stalemate defense holds. (2 points total).

  \item[Ex. 16-4:] \textbf{1.~Qb3+!} (Evaluation: \evalww, 1 point). \textbf{1...Ka1 2.~Qc2! h2 3.~Qc1\#} (1 point). Crucial: because Black still has the extra h-pawn, there is no stalemate defense and White delivers checkmate! (2 points total).

  \item[Ex. 16-5:] \textbf{1.~Ke4!} (Evaluation: \evalww, 1 point). 1.~Qd5+? would be wrong due to 1...Ke1! drawing. White plays for mate: \textbf{1...c1=Q 2.~Kd3! Qf4 3.~Qc2+ Ke1 4.~Qe2\#} (1 point). (2 points total).

  \item[Ex. 16-6:] \textbf{1.~Qd4+!} (1 point). Evaluation: \evalww{} (1 point). \textbf{1...Kb3 2.~Qa1!\evalww}. The queen blocks the pawn on the 6th rank; White's king approaches for a simple win. (2 points total).

  \item[Ex. 16-7:] \textbf{1...Ka1!\evaleq} (2 points). Evaluation: \evaleq{} (1 point). 1...Kb1? loses to 2.~Kc3 c1=Q+ 3.~Kb3\evalww. After 1...Ka1! \textbf{2.~Qd2 Kb1\evaleq} the stalemate defense holds. (3 points total).

  \item[Ex. 16-8:] \textbf{1.~Qg2!} (2 points). Evaluation: \evalww{} (1 point). The only winning tactical trick! 1.~Qd4+? Ke2 2.~Qc3 Kd1 3.~Qd3 Kc1 leads to a draw. After \textbf{1...Kd3 2.~Qg5!\evalww} White blocks the pawn with Qc1 and wins. (3 points total).

  \item[Ex. 16-9:] \textbf{1...Kc3!\evaleq} (2 points). Evaluation: \evaleq{} (1 point). 1...Kd1? loses to 2.~Kd4 c1=Q 3.~Kd3\evalww. After 1...Kc3! \textbf{2.~Qa3+ Kd2 3.~Qb2 Kd1 4.~Qd4+ Kc1 5.~Ke4 Kb1\evaleq} Black holds the draw. (3 points total).

  \item[Ex. 16-10:] \textbf{1.~Qc2!} (Evaluation: \evalww, 1 point). \textbf{1...Ka1 2.~Ke6!} (1 point). Transition to a won pawn ending! \textbf{2...b1=Q 3.~Qxb1+ Kxb1 4.~Kd5 Kc2 5.~Kc4 Kd2 6.~Kb5 Kc3 7.~Kxa5\evalww} (1 point). (3 points total).

  \item[Ex. 16-11:] \textbf{1.~Qb3+!} (Evaluation: \evalww, 1 point). \textbf{1...Ka1 2.~Qd1+ Kb2 3.~Qd2+ Kb1 4.~Kb4! a1=Q 5.~Kb3!\evalww} (1 point). Lolli's classic mating net. (2 points total).

  \item[Ex. 16-12:] \textbf{1.~Kc8!} (2 points). Evaluation: \evaleq{} (1 point). 1.~Kc7? loses to 1...Qd5\evalbb. After \textbf{1...Ke4 2.~c7 Kd5 3.~Kb7 Qb3+ 4.~Ka7 Qa4+ 5.~Kb7 Qc6+ 6.~Kb8 Qb6+ 7.~Ka8!\evaleq} White secures the draw. (3 points total).
\end{description}

\textit{\textbf{Scoring:} Maximum number of points is \textbf{29}: 25 points and above $\rightarrow$ \textbf{Excellent}; 21 points and above $\rightarrow$ \textbf{Good}; 15 points $\rightarrow$ \textbf{Pass mark}.}

\vspace{0.4cm}
\subsection*{Lichess Exercises}
\begin{description}[leftmargin=1.5em, labelindent=0pt, itemindent=-1.5em]
'''

    # Format Lichess solutions to SAN
    for idx, p in enumerate(lichess, 1):
        cur_b = chess.Board(p['fen'])
        moves_formatted = []
        move_num = 1
        for u in p['solution'].split():
            m = chess.Move.from_uci(u)
            s = cur_b.san(m).replace('#', r'\#')
            if cur_b.turn == chess.WHITE:
                moves_formatted.append(f"\\textbf{{{move_num}.~{s}}}")
            else:
                if move_num == 1:
                    moves_formatted.append(f"\\textbf{{1...{s}}}")
                else:
                    moves_formatted.append(f"\\textbf{{{s}}}")
                move_num += 1
            cur_b.push(m)
        tex_content += f"  \\item[Ex. L-{idx}:] " + " ".join(moves_formatted) + "\n"

    tex_content += r'''\end{description}

\end{document}
'''

    tex_path = "chapters/yusupov_fundamentals_1/Chapter16_Queen_against_pawn/Chapter16_Queen_against_pawn.tex"
    with open(tex_path, "w", encoding="utf-8") as f:
        f.write(tex_content)
    print(f"Generated {tex_path} successfully!")

if __name__ == "__main__":
    generate_c16_tex()
