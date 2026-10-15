import json
import os
import chess

def generate_c23_tex():
    lic_path = "chapters/yusupov_fundamentals_1/Chapter23_Smothered_mate/lichess_exercises.json"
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
    {\Huge \textbf{Chapter 23: Smothered Mate}\par}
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

\section*{Chapter 23: Smothered Mate}
\addcontentsline{toc}{section}{Smothered Mate}

\noindent
\textbf{Contents:} \quad \(\checkmark\) Lucena's mate \quad \(\checkmark\) Variations on Lucena's mate \quad \(\checkmark\) The king is encaged in the endgame

\vspace{0.15cm}
The smothered mate is a typical and effective combination. A single knight mates the king, whose own pieces are blocking its escape squares.

A classic version, named after Lucena, contains a queen sacrifice in order to entice the rook to an unfavourable square.

\subsection*{Lucena's Mate}
\addcontentsline{toc}{subsection}{Lucena's Mate}

\vspace{0.1cm}
\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/23-1.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 23-1}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Lucena, 1497}\\[0.05cm]
  {\footnotesize
  \textbf{1.~Qe6+!}\\
  If 1...Kf8 2.~Qf7\#.\\
  \textbf{1...Kh8 2.~Nf7+ Kg8 3.~Nh6+!}\\
  An important double check. Once again, the black king cannot move away from the corner, in view of Qf7\#.\\
  \textbf{3...Kh8 4.~Qg8+!}\\
  A sacrifice involving decoying forces the rook to block the g8-square.\\
  \textbf{4...Rxg8 5.~Nf7\#}\\
  This is one of the oldest and most famous mating combinations in chess.
  }
\end{minipage}

\vspace{0.25cm}
\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/23-2.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 23-2}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{F.~Giese -- A.~Buescher}\\[0.02cm]
  {\scriptsize Bremen Blitz 1990}\\[0.05cm]
  {\footnotesize
  In this case, the decoy sacrifice only works because the bishop helps by controlling the g8-square.\\[0.1cm]
  \textbf{1.~Qg8+! Rxg8 2.~Nf7\#}\\[0.15cm]
  The rook is forced onto the square, depriving the king of all movement.
  }
\end{minipage}

\clearpage

\subsection*{Variations on Lucena's Mate}
\addcontentsline{toc}{subsection}{Variations on Lucena's Mate}

It is not necessary for the king to be in the corner for you to be able to deliver a smothered mate!

\vspace{0.15cm}
\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/23-3.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 23-3}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{N.N. -- G.~Greco}\\[0.02cm]
  {\scriptsize Europe 1620}\\[0.05cm]
  {\footnotesize
  \textbf{1...Nf2+ 2.~Ke1 Nd3+ 3.~Kd1}\\
  Or 3.~Kf1 Qf2\#.\\
  \textbf{3...Qe1+! 4.~Nxe1 Nf2\#}\\
  Once again -- decoying! The king is smothered right in the center of the board.
  }
\end{minipage}

\vspace{0.25cm}
\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/23-4.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 23-4}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{P.~Morphy -- N.N.}\\[0.02cm]
  {\scriptsize Paris 1859}\\[0.05cm]
  {\footnotesize
  This variation on the theme by Paul Morphy is particularly pretty.\\
  \textbf{1.~Nc5+! Kb8}\\
  If 1...Kd8 2.~Qd7\#.\\
  \textbf{2.~Nd7+ Kc8 3.~Nb6+! Kb8}\\
  Or 3...Kd8 4.~Qd7\#.\\
  \textbf{4.~Qc8+! Rxc8 5.~Nd7\#}\\
  The king is blocked in by five of its own pieces!
  }
\end{minipage}

\vspace{0.25cm}
\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/23-5.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 23-5}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{M.~Tal -- L.~Portisch}\\[0.02cm]
  {\scriptsize Biel 1976}\\[0.05cm]
  {\footnotesize
  In the next two examples, White demonstrates methods for the preparation of a smothered mate. After the startling...\\
  \textbf{1.~Nh6!}\\
  Black can only fend off the threat of 2.~Qg8+ and 3.~Nf7\# at the cost of great material losses:\\
  \textbf{1...Rxe6}\\
  If 1...gxh6 2.~Qxh7\#.\\
  \textbf{2.~Nxe6\evalww}\\
  White wins easily.
  }
\end{minipage}

\clearpage

\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/23-6.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 23-6}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Dragunov -- Odrukovskij}\\[0.02cm]
  {\scriptsize Donetsk 1961}\\[0.05cm]
  {\footnotesize
  \textbf{1.~b4! cxb4 2.~Qh5!}\\
  The threat is a discovered attack, winning the queen or mating on h7 (or h8).\\
  If 2...b6, then 3.~Ne7+ Bxe7 4.~Qxh7+ Kf8 5.~Qh8\#.\\
  \textbf{2...Kh8 3.~Qxf7 Qd8 4.~Nh6!}\\
  The threat is now Qg8\#. (4.~Bc4! is also good).\\
  If 4...gxh6 5.~Qxh7\#. Black played \textbf{4...Bd6} (Diagram 23-7).
  }
\end{minipage}

\vspace{0.25cm}
\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/23-7.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 23-7}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Position after 4...Bd6}\\[0.05cm]
  {\footnotesize
  Now comes the classic decoying sacrifice:\\
  \textbf{5.~Qg8+!}\\
  Black has no choice, since the king has no moves.\\
  \textbf{5...Rxg8 6.~Nf7\#}\\
  A textbook example of planning and executing a smothered mate combination.
  }
\end{minipage}

\vspace{0.25cm}
\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/23-8.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 23-8}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{A.~Alekhine -- N.N.}\\[0.02cm]
  {\scriptsize Pressburg 1933}\\[0.05cm]
  {\footnotesize
  Sometimes the defending king is only partially hemmed in by its own pieces, but the opposing pieces control some escape squares.\\
  \textbf{1.~Ng6+ Kh7 2.~Ne5+! Kh8}\\
  Or 2...Be4 3.~Bxe4+ Nxe4 4.~Qg6+ Kg8 5.~Qxe8+\evalww.\\
  \textbf{3.~Nf7+ Kg8 4.~Nxh6+! Kh8 5.~Qg8+! Rxg8 6.~Nf7\#}\\
  The bishop on d3 is controlling the h7-square.
  }
\end{minipage}

\clearpage

\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/23-9.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 23-9}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Chennikov -- Radchenko}\\[0.02cm]
  {\scriptsize Krasnodar 1960}\\[0.05cm]
  {\footnotesize
  \textbf{1...Ng3+!}\\
  From g3, the knight controls the escape squares f1 and h1.\\
  \textbf{2.~Kg1 Qg2+!}\\
  A typical decoy!\\
  \textbf{3.~Rxg2 Nh3\#}\\
  A wonderful economy of force.
  }
\end{minipage}

\vspace{0.25cm}
\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/23-10.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 23-10}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Kandolin -- K.~Ojanen}\\[0.02cm]
  {\scriptsize Helsinki 1962}\\[0.05cm]
  {\footnotesize
  The next two examples again show the strength of the discovered battery comprising knight + queen.\\
  \textbf{1...Ng4!}\\
  Not the only way to win, but the quickest way.\\
  \textbf{2.~Bxe7 Qb6!}\\
  Never just make a recapture automatically! The threat is ...Nf2+ and then ...Qg1\#.\\
  \textbf{3.~Kh1 Nf2+ 4.~Kg1 Ne2+! 5.~Bxe2 Nh3+ 6.~Kh1 Qg1+! 7.~Rxg1 Nf2\#}\\
  The thematic variation 3.~Re3 Ne2+! 4.~Bxe2 Qxe3+ 5.~Kh1 Nf2+ 6.~Kg1 Nxe4+ 7.~Kh1 Nf2+ 8.~Kg1 Nd3+ 9.~Kh1 Nxc1\evalbb{} is equally hopeless for White.
  }
\end{minipage}

\vspace{0.25cm}
\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/23-11.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 23-11}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{O.~Bernstein -- J.~Metger}\\[0.02cm]
  {\scriptsize Ostend 1907}\\[0.05cm]
  {\footnotesize
  \textbf{1.~Neg5!}\\
  The threat is not only Nxh3 but also Nf7+\\
  \textbf{1...fxg5 2.~Rxd7!}\\
  2.~Nxe5 is not so good, on account of 2...Bd6\evalpm.\\
  \textbf{2...Qxd7 3.~Nxe5}\\
  You should convince yourself of the fact that all queen moves lose: White either wins the queen by means of a discovered check or delivers smothered mate. Black resigned here.
  }
\end{minipage}

\clearpage

\subsection*{The King is Encaged in the Endgame}
\addcontentsline{toc}{subsection}{The King is Encaged in the Endgame}

It is very useful to know the following endgame situation. A lone knight, with the modest help of the king, mates the opposing king which is hemmed in.

\vspace{0.15cm}
\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/23-12.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 23-12}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 1 (Endgame Study)}\\[0.05cm]
  {\footnotesize
  \textbf{1.~Ng4+ Kh1 2.~Kf1!}\\
  Black is in zugzwang and must block in his own king with the pawn advance.\\
  \textbf{2...h2 3.~Nf2\#}\\
  A pure smothered mate in an elementary endgame!
  }
\end{minipage}

\vspace{0.4cm}
\begin{quote}
\textit{\textbf{Coach's Note:} The smothered mate is the purest expression of geometry in chess: the defending king is smothered by its own forces, allowing a single knight to deliver a lethal check. Remember that the combination almost always hinges on a preliminary double check (such as Nh6+ or Nd7+) which forces the king into the corner, followed by a decoying queen sacrifice on g8, c8, or g1 that obliges an enemy rook or piece to fill the final flight square.}
\end{quote}

\clearpage

\section*{Book Exercises}
\addcontentsline{toc}{section}{Book Exercises}

\noindent
\exblock{build/diagrams/ex23-1.png}{Ex. 23-1}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex23-2.png}{Ex. 23-2}{\(\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex23-3.png}{Ex. 23-3}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex23-4.png}{Ex. 23-4}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex23-5.png}{Ex. 23-5}{\(\star\star\)}{\(\blacksquare\)}
\hfill
\exblock{build/diagrams/ex23-6.png}{Ex. 23-6}{\(\star\star\)}{\(\square\)}
\vspace*{\fill}
\clearpage
\noindent
\exblock{build/diagrams/ex23-7.png}{Ex. 23-7}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex23-8.png}{Ex. 23-8}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex23-9.png}{Ex. 23-9}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex23-10.png}{Ex. 23-10}{\(\star\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex23-11.png}{Ex. 23-11}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex23-12.png}{Ex. 23-12}{\(\star\star\)}{\(\square\)}

\clearpage

\section*{Lichess Exercises}
\addcontentsline{toc}{section}{Lichess Exercises}
'''

    # Add 4 pages of 6 Lichess exercises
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

    # Solutions section
    tex_content += r'''\section*{Solutions}
\addcontentsline{toc}{section}{Solutions}

\subsection*{Book Exercises}
\begin{description}[leftmargin=1.5em, labelindent=0pt, itemindent=-1.5em]
  \item[Ex. 23-1:] \textit{M.~Taimanov -- Jakobsen, Copenhagen 1967:} \textbf{1.~Qg7+! Nxg7 2.~Nh6\#} (1 point).

  \item[Ex. 23-2:] \textit{Pilar -- Kvicala, Prague 1899:} \textbf{1...Nhg3+ 2.~Kh2 Nf1+ 3.~Kh1} (3.~Kh3 Qg3\#) \textbf{3...Qh2+! 4.~Nfxh2} (4.~Ngxh2 Nfg3\#) \textbf{4...Nfg3\#} (1 point).

  \item[Ex. 23-3:] \textit{F.~Kohnlein, 1914:} \textbf{1.~Nb5+!}\\
  If 1...Kb8 2.~Qd6+ Ka8 3.~Nc7+ Kb8 (3...Rxc7 4.~Qxf8+\evalww) 4.~Na6+ Ka8 5.~Qb8+! Rxb8 6.~Nc7\# (1 point).\\
  \textbf{1...Kd8 2.~Qd6+ Ke8 3.~Qxe5+ Kf7} (3...Kd8 4.~Qd6+ Ke8 5.~Re1+ Kf7 6.~Qe6\#) \textbf{4.~Nd6+ Kg8 5.~Qe6+ Kh8 6.~Nf7+ Kg8} (6...Rxf7 7.~Qxc8+\evalww) \textbf{7.~Nh6+ Kh8 8.~Qg8+! Rxg8 9.~Nf7\#} (1 point, 2 points in total).

  \item[Ex. 23-4:] \textit{P.~Morphy -- Bryan, New York 1859:} \textbf{1.~e5!} (1.~Qb4+ Ke8 2.~e5 Qg5 3.~h4 a5 4.~Qxb6\evalww{} is equally good) \textbf{1...Qg5 2.~h4 Qg4 3.~Qa3+! Kg8} (3...Ke8 4.~Qe7\#) \textbf{4.~Ne7+ Kf8 5.~Ng6+! Kg8 6.~Qf8+! Rxf8 7.~Ne7\#} (2 points).

  \item[Ex. 23-5:] \textit{Fedder -- H.~Westerinen, Roskilde 1978:} \textbf{1...Ng3+ 2.~Kh2 Nf1+!} (1 point) \textbf{3.~Kh1} (3.~Rxf1 Qxg2\#) \textbf{3...Qg3!} White resigned, in view of 4.~N6g4 (4.~Bf4 exf4\evalbb) 4...Qh2+! 5.~Nxh2 Ng3\#.

  \item[Ex. 23-6:] \textit{D.~Janowski -- N.N., Paris 1900:} \textbf{1.~Na6+ Ka8 2.~Nxc7+!} (1 point; if 2...Rxc7 3.~Rd8+\evalww) \textbf{2...Kb8 3.~Na6+ Ka8 4.~Rb7!\evalww} (1 point; threatens Rb8+) \textbf{4...e2 5.~Rb8+! Rxb8 6.~Nc7\#} (2 points in total).

  \item[Ex. 23-7:] \textit{Nikolov -- Slavcev, Correspondence 1963:} \textbf{1.~Rf8+!} And Black resigned, in view of 1...Rxf8 (or 1...Bxf8 2.~Qg8\#) 2.~Qg8+! Rxg8 3.~Nf7\# (1 point).

  \item[Ex. 23-8:] \textit{A.~Seletsky, 1933:} \textbf{1.~Bb7+!} (1 point; there is only a draw after 1.~Ne6? Qf3! 2.~Qg8+ Nc8 3.~Qxc8+ Ka7=) \textbf{1...Bxb7 2.~Nd7!\evalww} (1 point; if 2.~Ne6? Qf7 3.~Nc7+ Kb8 4.~Na6+ Kc8! 5.~Qb8+ Kd7 6.~Qxb7+ Ke6=) \textbf{2...Qd8 3.~Qb8+! Qxb8 4.~Nb6\#} (2 points in total).

  \item[Ex. 23-9:] \textit{Oltschewski -- Tschernik, Corr. 1979:} \textbf{1.~e7! Rxf3 2.~e8=Q+ Rf8 3.~Qe6+ Kh8 4.~Nf7+ Kg8} (4...Rxf7 5.~Qe8+ Rf8 6.~Qxf8\#) \textbf{5.~Nh6+ Kh8 6.~Qg8+! Rxg8 7.~Nf7\#} (1 point).

  \item[Ex. 23-10:] \textit{Scheschukov -- Garmaschev, USSR 1979:} \textbf{1...Bxf2+!} (1 point; 1...Ng4 2.~Qxf6 Bxf2+ 3.~Kh1 Nxf6\evalmp{} is not so good) \textbf{2.~Kxf2} (2.~Kh1 Bxe1\evalbb) \textbf{2...Ng4+} (2...Qb6+ 3.~Nd4 Ng4+\evalbb{} is equally good) \textbf{3.~Kg1 Qb6+!} (1 point) \textbf{4.~Kh1} (4.~Nd4 Qxd4+ 5.~Qxd4 Rxe1+ 6.~Bf1 Rxd4\evalbb) \textbf{4...Nf2+ 5.~Kg1 Nh3+ 6.~Kh1 Qg1+! 7.~Rxg1 Nf2\#} (2 points in total).

  \item[Ex. 23-11:] \textit{A.~Salvio, 1792:} \textbf{1.~Kc2! Ka1 2.~Nc1 a2 3.~Nb3\#} (1 point). Or 1.~Nc5 Ka1 2.~Kc2 Ka2 3.~Nd3 Ka1 4.~Nc1 a2 5.~Nb3\# (also 1 point).

  \item[Ex. 23-12:] \textit{D.~Ponziani, 1792:} \textbf{1.~Nc3!} (1 point; you need two more moves to mate after 1.~Nc1\evalww, so only 1 point) \textbf{1...Kh1 2.~Ne4!} (the mate takes longer after 2.~Ne2 Kh2 3.~Nd4 Kh1 4.~Nf5 Kh2 5.~Ne3 Kh1 6.~Nf1 h2 7.~Ng3\#) \textbf{2...Kh2} (2...h2 3.~Ng3\#) \textbf{3.~Nd2 Kh1 4.~Nf1 h2 5.~Ng3\#} (1 point, 2 points in total).
\end{description}

\vspace{0.2cm}
\begin{center}
\begin{tabular}{|c|c|c|}
\hline
\textbf{Points} & \textbf{Evaluation} & \textbf{Grading} \\
\hline
17--19 points & Excellent & Masterful calculation of smothered mates \\
14--16 points & Good & Solid grasp of knight mating geometry \\
10--13 points & Pass mark & Adequate basic tactical vision \\
\hline
\end{tabular}
\end{center}
\textit{If you scored less than \textbf{10 points}, we recommend that you read the chapter again and repeat the exercises which you got wrong.}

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

    out_file = "chapters/yusupov_fundamentals_1/Chapter23_Smothered_mate/Chapter23_Smothered_mate.tex"
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(tex_content)
    print(f"Generated {out_file} successfully!")

if __name__ == "__main__":
    generate_c23_tex()
