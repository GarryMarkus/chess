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

This endgame is quite simple. There are only a few positions and ideas to study.

\textbf{Pawn on the 7th (2nd) rank}\\
Normally, the queen wins against a pawn on the 6th (3rd) rank without any problems. Positions in which the pawn is already on the last but one rank are of noticeably greater practical importance. Here, the file on which the pawn is standing plays an important part.

There is another important winning rule: \textbf{if the queen is in front of the pawn, the position is always won.}

\textbf{Knight or central pawn}\\
Under normal circumstances, the queen wins easily against a central pawn or a knight pawn.

\subsection*{Knight \& Central Pawns on the 7th Rank}
\addcontentsline{toc}{subsection}{Knight \& Central Pawns on the 7th Rank}

\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/16-1.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 16-1}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 1: The Standard Winning Method}\\[0.05cm]
  {\footnotesize
  The winning method is simple: the queen gives checks or attacks the pawn, forcing the opposing king to occupy the square in front of the pawn. Then the white king steps closer:\\
  \textbf{1.~Qe8+ Kf2 2.~Qa4} (or 2.~Qd7) \textbf{2...Ke2 3.~Qe4+ Kf2 4.~Qd3 Ke1 5.~Qe3+ Kd1!}\\
  Now the white king is free to approach:\\
  \textbf{6.~Kb7 Kc2 7.~Qe4+} (or 7.~Qe2) \textbf{7...Kc1 8.~Qc4+ Kb2 9.~Qd3 Kc1 10.~Qc3+ Kd1 11.~Kc6 Ke2 12.~Qc2} (or 12.~Qc4+) \textbf{12...Ke1 13.~Qe4+ Kf2 14.~Qd3 Ke1 15.~Qe3+ Kd1 16.~Kd5 Kc2 17.~Qe4+ Kc1 18.~Qc4+ Kb1 19.~Qd3+ Kc1 20.~Qc3+ Kd1 21.~Ke4 Ke2 22.~Qe3+ Kd1 23.~Kd3\evalww}\\
  White wins the pawn and the game.
  }
\end{minipage}

\vspace{0.15cm}
\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/16-2.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 16-2}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 2: The Mating Resource}\\[0.05cm]
  {\footnotesize
  There are seldom any difficulties:\\
  \textbf{1.~Qe4+ Kf2 2.~Qd3 Ke1 3.~Qe3+ Kf1!}\\
  An unexpected resource. White cannot take the pawn because of stalemate! Our king is too close! But this gives White another powerful idea: play for mate!\\
  \textbf{4.~Qf3+ Ke1 5.~Kg2! d1=Q 6.~Qf2\#\evalww}\\
  A picture-perfect checkmate.
  }
\end{minipage}

\clearpage
\subsection*{Rook \& Bishop Pawns on the 7th Rank}
\addcontentsline{toc}{subsection}{Rook \& Bishop Pawns on the 7th Rank}

With either a rook or a bishop pawn, the winning method described above does not work, since there is also a stalemate defence. Hence many endings of this sort finish in a draw. The win only becomes possible if the white king is near enough to help its queen deliver mate or win the pawn.

\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/16-3.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 16-3}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 3: G.~Lolli, 1763}\\[0.05cm]
  {\footnotesize
  The white king is outside of the winning zone: a5--d5--e4--e1. But a little trick enables the king to come closer:\\
  \textbf{1.~Kb6!}\\
  The only path to a win. If 1.~Qe4? Kb2 2.~Qb4+ Kc2 3.~Qa3 Kb1 4.~Qb3+ Ka1!\evaleq{} is drawn.\\
  \textbf{1...Kb2 2.~Ka5+! Kc1 3.~Qh1+ Kb2 4.~Qg2+ Kb1 5.~Ka4! a1=Q+ 6.~Kb3!\evalww}\\
  See Diagram 16-4. Black cannot defend against the mate. We shall also frequently see similar mating attacks in endgames with the bishop pawn.
  }
\end{minipage}

\vspace{0.15cm}
\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/16-4.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 16-4}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 3b: Lolli's Mating Position}\\[0.05cm]
  {\footnotesize
  \textit{Black to move; White mates.}\\
  Black has successfully queened the pawn, but the geometry of the corner proves fatal. White threatens 7.~Qc2\# and 7.~Qf1\#, against which Black's newly minted queen is entirely powerless.
  }
\end{minipage}

\vspace{0.15cm}
\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/16-5.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 16-5}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 4: Bishop Pawn Stalemate Defense}\\[0.05cm]
  {\footnotesize
  Here, the white king is outside of the winning zone: a4--c4--d3--e3--e1. The position is drawn, although Black still has to play very carefully since the white king is not so far away:\\
  \textbf{1.~Qb4+ Ka2 2.~Qc3 Kb1}\\
  If 2.~Qd2 Kb1! (not 2...Ka1? 3.~Qc1+\evalww). 3.~Qd3 and then either 3...Kb2 or 3...Ka1\evaleq. If 4.~Qe2 Ka1!\evaleq. (If 4...Kb1?? 5.~Kc4 c1=Q+ 6.~Kb3\evalww{} is another key mate).\\
  \textbf{3.~Qb3+ Ka1! 4.~Qxc2\evaleq}\\
  Stalemate! An important defensive resource.
  }
\end{minipage}

\clearpage
\subsection*{Wrong-Side King, Triangulation \& Pawns on the 6th Rank}
\addcontentsline{toc}{subsection}{Wrong-Side King, Triangulation \& Pawns on the 6th Rank}

\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/16-6.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 16-6}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 5: King on the Wrong Side}\\[0.05cm]
  {\footnotesize
  The black king is on the wrong side of the pawn. So the winning zone is bigger here: a5--d5--e4--g4--g1:\\
  \textbf{1.~Qd4+ Ke2 2.~Qc3 Kd1 3.~Qd3+ Kc1}\\
  Black does not yet have a stalemate defence.\\
  \textbf{4.~Kc4!}\\
  The white king is now close enough to the b3-square.\\
  \textbf{4...Kb2 5.~Qd2 Kb1} (5...Ka1 6.~Qc1+\evalww) \textbf{6.~Kb3 c1=Q 7.~Qa2\#\evalww}
  }
\end{minipage}

\vspace{0.15cm}
\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/16-7.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 16-7}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 6: Winning by Triangulation}\\[0.05cm]
  {\footnotesize
  \textbf{1.~Qd4+ Kc1}\\
  Black wants to bring his king to the correct side. If 1...Ke2 2.~Qb2 Kd1 3.~Kf2, continuing as in the main variation.\\
  \textbf{2.~Qa1+! Kd2 3.~Qb2 Kd1 4.~Kf2 Kd2}\\
  After 4...c1=Q there comes 5.~Qe2\#.\\
  \textbf{5.~Qd4+ Kc1 6.~Ke2 Kb1 7.~Qb4+ Ka2} (7...Kc1 8.~Kd3 Kd1 9.~Qd2\#) \textbf{8.~Kd2\evalww}\\
  \textit{You do not have to memorize the winning zones. It is enough if you understand the methods described above. If the king is far away from a rook pawn or a bishop pawn, the win is impossible. If it is close by, you must check out the specific variations.}
  }
\end{minipage}

\vspace{0.15cm}
\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/16-8.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 16-8}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 7: I.~Horowitz, 1965}\\[0.05cm]
  {\footnotesize
  \textbf{Pawn on the 6th (3rd) rank:}\\
  With a pawn on the 6th rank, White's task is even easier, since there is no threat of a stalemate. But there are some positions known to theory which are drawn, because the pieces of the stronger side do not so much help each other as get in each other's way.\\
  \textbf{1.~Qf6!}\\
  The pin on the diagonal leads to an elementary win.\\
  \textbf{1...Kb3} (1...Kc2 2.~Qd4\evalww) \textbf{2.~Qd4} (or 2.~Kg6\evalww) \textbf{2...c2 3.~Qa1!\evalww}\\
  The queen blocks the pawn. The positions in the test will help you gain a better understanding of the subject of the lesson. In each case, you must also give your evaluation of the position (+--, =, or --+).
  }
\end{minipage}

\vspace{0.15cm}
\begin{quote}
\textit{\textbf{Coach's Note:} When facing a pawn on the 7th rank, immediately distinguish the pawn type. Knight and central pawns are won by systematically forcing the defender's king in front of the pawn to gain tempi for your king. For rook and bishop pawns, beware of corner stalemate defenses---you can only win if your king is within the winning zone to weave a mating net or execute Lolli's maneuver.}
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
  \item[Ex. 16-1:] \textbf{1.~Qc4+!} (1 point for Evaluation: \evalww). White forces the black king to occupy the square in front of the passed pawn, then the white king approaches. \textbf{1...Kd2 2.~Qb3 Kc1 3.~Qc3+ Kb1 4.~Kd6 Ka2 5.~Qa5+} (or 5.~Qc2 Ka1 6.~Qa4+\evalww) \textbf{5...Kb3 6.~Qb5+ Kc2 7.~Qc4+ Kd2 8.~Qb3 Kc1 9.~Qc3+ Kb1 10.~Kc5 Ka2 11.~Qa5+ Kb3 12.~Qb4+ Kc2 13.~Qc4+ Kd2 14.~Qb3 Kc1 15.~Qc3+ Kb1 16.~Kb4 Ka2 17.~Qa3+ Kb1 18.~Kc3\evalww} and White wins the pawn as in Example 1. (2 points total).

  \item[Ex. 16-2:] \textbf{1.~Kh8!\evaleq} (1 point). Evaluation: \evaleq{} (1 point). See Example 3. The rook pawn stalemate defense holds. (2 points total).

  \item[Ex. 16-3:] \textbf{1.~Ka8!\evaleq} (1 point). Evaluation: \evaleq{} (1 point). After \textbf{1...Qxc7} White is stalemated! See Example 4. (2 points total).

  \item[Ex. 16-4:] \textbf{1.~Qb3+!} (1 point for Evaluation: \evalww). It is important that Black still has a second pawn so that the stalemate defence does not work. Without the h-pawn the position would be drawn! \textbf{1...Ka1 2.~Qc2!} (but not 2.~Qxh3?? Kb2\evaleq) \textbf{2...h2 3.~Qc1\#} (1 point). (2 points total).

  \item[Ex. 16-5:] \textbf{1.~Ke4!} (1 point for Evaluation: \evalww). 1.~Qd5+? would be wrong, on account of 1...Ke1! drawing. 1...Kc1? would allow White to play 2.~Kd3! (or return to the main line). White plays for mate as in Examples 4 and 5. \textbf{1...c1=Q 2.~Kd3!} (1 point) \textbf{2...Qf4 3.~Qc2+ Ke1 4.~Qe2\#}. (2 points total).

  \item[Ex. 16-6:] \textbf{1.~Qd4+!} (1 point). Evaluation: \evalww{} (1 point). The white queen blocks the pawn! (Winning rule). See Example 7. \textbf{1...Kb3 2.~Qa1!\evalww}. (2 points total).

  \item[Ex. 16-7:] \textbf{1...Ka1!\evaleq} (2 points). Evaluation: \evaleq{} (1 point). But not 1...Kb1?, in view of 2.~Kc3 c1=Q+ 3.~Kb3\evalww, with the same mating position as in Example 4. \textbf{2.~Qd2 Kb1\evaleq}. (3 points total).

  \item[Ex. 16-8:] \textbf{1.~Qg2!} (2 points). Evaluation: \evalww{} (1 point). Only this tactical trick wins! 1.~Qd4+? Ke2 2.~Qc3 Kd1 3.~Qd3+ Kc1 4.~Kd4 Kb2 leads to a draw, as in Example 4 and Exercise 16-7. \textbf{1...Kd3} (or 1...c1=Q 2.~Qg5+ Kd3 3.~Qxc1\evalww) \textbf{2.~Qg5!\evalww} And then Qc1 and the queen blocks the pawn (Winning rule). (3 points total).

  \item[Ex. 16-9:] \textbf{1...Kc3!\evaleq} (2 points). Evaluation: \evaleq{} (1 point). If 1...Kd1?, then 2.~Kd4 c1=Q 3.~Kd3\evalww. See Exercise 16-5. \textbf{2.~Qa3+ Kd2 3.~Qb2 Kd1 4.~Qd4+} (after 4.~Kd4 comes 4...c1=Q\evaleq{} and the white queen is under attack!) \textbf{4...Kc1 5.~Ke4 Kb1\evaleq}. (3 points total).

  \item[Ex. 16-10:] \textbf{1.~Qc2!} (1 point for Evaluation: \evalww). 1.~Qxa5 b1=Q is drawn. 1.~Qc4+ achieves nothing after 1...Ka1. \textbf{1...Ka1 2.~Ke6!} (1 point). With a transition to a won pawn ending! \textbf{2...b1=Q 3.~Qxb1+ Kxb1 4.~Kd5 Kc2 5.~Kc4 Kd2 6.~Kb5 Kc3 7.~Kxa5\evalww} (1 point). (3 points total).

  \item[Ex. 16-11:] \textbf{1.~Qb3+!} (1 point for Evaluation: \evalww). \textbf{1...Ka1 2.~Qd1+ Kb2 3.~Qd2+ Kb1 4.~Kb4!} (or 4.~Ka4!) \textbf{4...a1=Q 5.~Kb3!\evalww} (1 point). See Example 3. (2 points total).

  \item[Ex. 16-12:] \textbf{1.~Kc8!} (2 points). Evaluation: \evaleq{} (1 point). To achieve a draw, White must get his bishop pawn to the 7th rank. Fortunately, the black king gets in the way of checks on the c8--h3 diagonal. 1.~Kc7? loses to 1...Qd5\evalbb. 1.~Ke7? is hopeless: 1...Qc2 2.~Kd6 Qd3+ 3.~Ke6 Qc4+ 4.~Kd6 Qd4+ 5.~Ke6 Qc5 6.~Kd7 Qd5+\evalbb{} (see Example 7). \textbf{1...Ke4 2.~c7 Kd5 3.~Kb7 Qb3+ 4.~Ka7 Qa4+ 5.~Kb7 Qc6+ 6.~Kb8 Qb6+} (or 6...Qd6 7.~Kb7 Qe7 8.~Ka8! Kc6 9.~c8=Q+ Kb6 10.~Qb8+\evaleq, see Exercise 16-7) \textbf{7.~Ka8!\evaleq} (see Exercise 16-3). (3 points total).
\end{description}

\vspace{0.2cm}
\begin{center}
\begin{tabular}{|c|c|c|}
\hline
\textbf{Points} & \textbf{Evaluation} & \textbf{Grading} \\
\hline
25--29 points & Excellent & Outstanding endgame technique \\
21--24 points & Good & Solid understanding of queen vs pawn \\
15--20 points & Pass mark & Adequate theoretical knowledge \\
\hline
\end{tabular}
\end{center}
\textit{If you scored less than \textbf{15 points}, we recommend that you read the chapter again and repeat the exercises which you got wrong.}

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
