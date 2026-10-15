import json
import os
import chess

def generate_c18_tex():
    lic_path = "chapters/yusupov_fundamentals_1/Chapter18_Forced_variations/lichess_exercises.json"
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
    {\Huge \textbf{Chapter 18: Forced Variations}\par}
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

\section*{Chapter 18: Forced Variations}
\addcontentsline{toc}{section}{Forced Variations}

In tactical calculation, active moves—checks, captures, and direct threats—drastically restrict the opponent's defensive options. When an opponent is compelled to respond to concrete threats, the play assumes a strictly forced character.

Forcing variations allow precise calculation many moves ahead. A combination is simply a forced variation involving a sacrifice. More fundamental than this technical distinction is the forcing nature of each move: energetic play constrains the adversary to predictable replies:
\begin{enumerate}[noitemsep,topsep=2pt]
  \item \textbf{The meaning of active moves:} Prioritize checks, captures, and threats to limit enemy counterplay.
  \item \textbf{Forced variations:} Calculate sequential forcing moves to achieve concrete tactical or positional gains.
  \item \textbf{Combinations:} Execute forcing lines accompanied by sacrifices to shatter defensive barriers.
\end{enumerate}

\subsection*{Forced Passed Pawn Breakthroughs}
\addcontentsline{toc}{subsection}{Forced Passed Pawn Breakthroughs}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/18-1.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 18-1}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 1: N.~Grigoriev, 1930}\\
  \textit{White to move and win: \evalww}\\[0.12cm]
  White has more dangerous passed pawns and forces a win:\\[0.1cm]
  \textbf{1.~f4! Kb4}\\
  Black enters the square of the f-pawn. If 1...d5 2.~f5 d4 3.~f6 d3 4.~f7 d2 5.~f8=Q+\evalww{} promoting with check.\\[0.1cm]
  \textbf{2.~h4! d5}\\
  If 2...a5 3.~h5 a4 4.~h6 a3 5.~h7 a2 6.~h8=Q+\evalww{} controlling a1.\\[0.1cm]
  \textbf{3.~f5! Kc5 4.~h5! d4}\\
  3.~h5? d4= was inaccurate. Now White executes the decisive breakthrough (see Diagram 18-2).
\end{minipage}

\vspace{0.3cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/18-2.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 18-2}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 1 (Cont.): The Decisive Breakthrough}\\
  \textit{White to move wins: \evalww}\\[0.12cm]
  \textbf{5.~f6!}\\
  Direct and elegant. (Also winning is 5.~Kg2 Kc4 6.~Kf2 Kb3 7.~f6 d3 8.~f7 d2 9.~f8=Q d1=Q 10.~Qf3+!+--).\\[0.1cm]
  \textbf{5...Kd6 6.~h6! d3 7.~f7! Ke7 8.~h7! d2}\\[0.1cm]
  \textbf{9.~f8=Q+! Kxf8 10.~h8=Q+\evalww}\\
  White entices the black king to f8 so that the h-pawn promotes with check, winning the queen and the game!
\end{minipage}

\clearpage
\subsection*{Attacking Moves \& Material Gains}
\addcontentsline{toc}{subsection}{Attacking Moves \& Material Gains}

Forcing moves compel the opponent to retreat and submit to decisive double attacks:

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/18-3.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 18-3}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 2: J.~Capablanca -- F.~Yates, 1924}\\
  \textit{White to move and win: \evalww}\\[0.12cm]
  Capablanca finds a way to win the a5-pawn by force:\\[0.1cm]
  \textbf{1.~Nc3! Rc5 2.~Ne4! Rb5 3.~Ned6!}\\[0.1cm]
  Even stronger than 3.~Ra1 Nb6 4.~Nxb6 Rxb6 5.~Rxa5\evalpm.\\[0.1cm]
  \textbf{3...Rc5 4.~Nb7! Rc7 5.~Nbxa5\evalww}\\
  With a decisive double attack, White wins the key pawn.
\end{minipage}

\vspace{0.3cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/18-4.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 18-4}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 3: M.~Euwe -- A.~Alekhine, 1934}\\
  \textit{White to move and win: \evalww}\\[0.12cm]
  White wins a pawn with an energetic central breakthrough:\\[0.1cm]
  \textbf{1.~e4! dxe4}\\
  1...Qd8 2.~e5 loses h7 even faster; 1...Nh5!?\evalpm{} is best.\\[0.1cm]
  \textbf{2.~Nxe4! Nxe4 3.~Bxe4! Nd5 4.~Bxh7+\evalww}\\
  With a decisive double attack against the a8-rook and h7-pawn.
\end{minipage}

\vspace{0.3cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/18-5.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 18-5}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 4: S.~Larsen -- Model Game, 2003}\\
  \textit{Black to move and win: \evalbb}\\[0.12cm]
  \textbf{1...Kg7! 2.~Rd2 d3! 3.~Red1 dxe2 4.~Rxd8 e1=Q+!}\\[0.1cm]
  4...Rxd8 5.~Bxe2\evalmp{} is less clear. Black forces the exchange:\\[0.1cm]
  \textbf{5.~Rxe1 Rxe1+ 6.~Kh2 Rb1\evalbb}\\
  Black wins a second pawn and converted effortlessly: 7.~Rd4 b5 8.~Bd5 Rxb4 9.~Bxc4 Rxc4 10.~Rd6 h5 11.~Rb6 b4 12.~Kg2 g5 13.~Kh2 h4 14.~Kh3 hxg3 15.~fxg3 Kf8 16.~Rb5 f6 17.~Rb7 Ke8 18.~Ra7 b3 19.~Rb7 Rc3 20.~Kg4 Kd8 21.~Kf5 Kc8 22.~Rb4 Rxg3 23.~Kxf6 Kd7 24.~Ke5 Kc6 25.~Rb8 Kc5 0--1.
\end{minipage}

\clearpage
\subsection*{Mating Attacks \& Decisive Sacrifices}
\addcontentsline{toc}{subsection}{Mating Attacks \& Decisive Sacrifices}

In king attacks, every check and intermediate move must be calculated with absolute precision:

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/18-6.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 18-6}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 5: R.~Hansen -- Model Game, 2003}\\
  \textit{Black to move and win: \evalbb}\\[0.12cm]
  \textbf{1...Rxb3+! 2.~Kc2}\\
  2.~Ka1 Ra3+ 3.~Kb1 Qb3\#; 2.~Ka2 Rc3+ 3.~Kb1 Qb3\#.\\[0.1cm]
  \textbf{2...Rd3! 3.~Qb2}\\
  3.~Qb4 Qa2+ 4.~Qb2 Rd2+\evalbb.\\[0.1cm]
  \textbf{3...Qd5! 4.~Qb4 Qa2+\evalbb}\\
  White resigned in view of the mating net.
\end{minipage}

\vspace{0.3cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/18-7.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 18-7}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 6: Chaplinsky -- Ustinov, 1951}\\
  \textit{White to move and win: \evalww}\\[0.12cm]
  \textbf{1.~Rd7! Qxd7 2.~Qh8+! Ke7 3.~Qxe5+! Qe6 4.~Qc7+!}\\[0.1cm]
  An essential intermediate check! 4.~Qxb8? would be bad on account of 4...Qxa2+ 5.~Kc1 Qa1+ 6.~Kd2 Qxf1.\\[0.1cm]
  \textbf{4...Kf8 5.~Qxb8+\evalww}\\
  Black resigned (4...Qd7 5.~Rxf7+!+--).
\end{minipage}

\vspace{0.3cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/18-8.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 18-8}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 7: E.~Bogoljubow -- R.~Spielmann, 1927}\\
  \textit{Black to move and win: \evalbb}\\[0.12cm]
  \textbf{1...Rxf2! 2.~Rexf2}\\
  If 2.~Rfxf2 Qa1+\evalbb.\\[0.1cm]
  \textbf{2...Rxf2! 3.~Qxf2}\\
  3.~Qb8+ Rf8+\evalbb; 3.~Rxf2 Qa1+\evalbb.\\[0.1cm]
  \textbf{3...Qe5!\evalbb}\\
  Black pins and wins the white queen.
\end{minipage}

\clearpage
\subsection*{Decisive Combinations \& First Move Accuracy}
\addcontentsline{toc}{subsection}{Decisive Combinations \& First Move Accuracy}

Spotting and calculating forced variations requires intense concentration on candidate moves. You must pay particular attention to the very first moves of a variation: an error on move one cannot be corrected later in the line:

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/18-9.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 18-9}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 8: R.~Spielmann -- E.~Grünfeld, 1929}\\
  \textit{White to move and win: \evalww}\\[0.12cm]
  White attacks forcefully and wins the game:\\[0.1cm]
  \textbf{1.~h5! Ne7}\\
  1...e5 2.~hxg6 exd4 3.~gxf7+ Kh8 4.~Rxd4 loses two pawns without compensation.\\[0.1cm]
  \textbf{2.~Bxg7!}\\[0.1cm]
  2.~Qg5 is also strong: 2...f6 3.~Bxe6+ Kh8 4.~h6!+--.\\[0.1cm]
  \textbf{2...Kxg7 3.~Qg5+! Ng6 4.~h6+!\evalww}\\
  Black has no defense against Qf6 followed by mate on g7.
\end{minipage}

\vspace{0.4cm}
In the exercises below, concentrate systematically on active moves. It is vital to spot and calculate forced variations in advance. Pay strict attention to your first move—errors on move one cannot be corrected! Try to solve all positions without moving the pieces on the board.

\begin{quote}
\textit{\textbf{Coach's Note: First-Move Discipline \& Concrete Calculation}\\
Calculation begins with candidate moves. In every critical position, list all forcing candidates (checks, captures, and threats) before choosing a move. Never rush your calculation; ensure you examine your opponent's most obstinate defensive replies, especially counter-checks and intermediate resources. Strive to calculate without moving the pieces on the board to build tournament-level visualization.}
\end{quote}

\clearpage
\section*{Book Exercises}
\addcontentsline{toc}{section}{Book Exercises}

\noindent
\exblock{build/diagrams/ex18-1.png}{Ex. 18-1}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex18-2.png}{Ex. 18-2}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex18-3.png}{Ex. 18-3}{\(\star\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex18-4.png}{Ex. 18-4}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex18-5.png}{Ex. 18-5}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex18-6.png}{Ex. 18-6}{\(\star\)}{\(\blacksquare\)}
\vspace*{\fill}
\clearpage
\noindent
\exblock{build/diagrams/ex18-7.png}{Ex. 18-7}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex18-8.png}{Ex. 18-8}{\(\star\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex18-9.png}{Ex. 18-9}{\(\star\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex18-10.png}{Ex. 18-10}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex18-11.png}{Ex. 18-11}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex18-12.png}{Ex. 18-12}{\(\star\star\)}{\(\square\)}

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
  \item[Ex. 18-1:] \textbf{1.~Qh6! Qxe1+ 2.~Bf1!} (1 point). 2.~Kg2 Ne3+ 3.~Kh3 also wins, but Bf1! is much simpler. \textbf{2...Re8} (or 2...Qe3+ 3.~Nxe3+--) \textbf{3.~Qg7\#} (1 point total).

  \item[Ex. 18-2:] \textbf{1.~Ne7+! Qxe7 2.~Qxh7+!} (1 point). 2.~Rh5? fails to 2...f5!\evalbb. \textbf{2...Kxh7 3.~Rh5+! Kg8 4.~Rh8\#} (1 point). (2 points total).

  \item[Ex. 18-3:] \textbf{1.~Ra8+!} (2 points; 1.~bxc7+ or 1.~Qxg7 scores only 1 point). \textbf{1...Kxa8 2.~bxc7!}\evalww{} (1 point). 2.~Qxd8+? Rxd8 3.~bxc7 Rd6\evaleq. \textbf{2...Qxf8 3.~Ra1\#} (3 points total).

  \item[Ex. 18-4:] \textbf{1.~Bh6+!} (1 point). 1.~Qh6+ Kf6 2.~Qh4++-- is equally good. If 1...Kh7 2.~Bxf8\#. \textbf{1...Kf6 2.~Qh4+! Ke5 3.~Qxd4+!} (1 point) \textbf{3...Kf5 4.~Qf4\#} (2 points total).

  \item[Ex. 18-5:] \textbf{1.~Rxd5!} (1 point). Black resigned in view of \textbf{1...Qxd5 2.~Nf6+! Bxf6 3.~Qxf6! Qd1+ 4.~Kh2} followed by \textbf{Qg7\#}. (1 point total).

  \item[Ex. 18-6:] \textbf{1...Qxf3+! 2.~Rg2 Bh3! 3.~Rg1 Re8!\evalbb} (1 point). \textbf{4.~Qc3} (4.~Ng3 Bxg2+ 5.~Rxg2 Re1+\evalbb; 4.~Qe3 Bxg2+ 5.~Rxg2 Qxe4\evalbb) \textbf{4...Bxg2+ 5.~Rxg2 Rxe4\evalbb} (1 point total).

  \item[Ex. 18-7:] \textbf{1.~Qg6+! Rxg6 2.~hxg6+! Kh8 3.~Nf7\#} (1 point). (1 point total).

  \item[Ex. 18-8:] \textbf{1.~Ng5+!} (1 point) \textbf{1...Kf6 2.~Nxf3!} (1 point; not 2.~Ne4+? Ke5 3.~Nxc3 f2\evalbb). \textbf{2...c2 3.~Ng1!} (1 point) \textbf{3...c1=Q\evaleq} Stalemate! (3 points total).

  \item[Ex. 18-9:] \textbf{1.~Kc5!} (1 point). \textbf{1...f4} (1...a4 2.~d6 Ke6 3.~Kc6 a3 4.~d7 a2 5.~d8=Q a1=Q 6.~Qe8+ Kf6 7.~Qh8++-- scores 1 point). \textbf{2.~d6! f3 3.~d7! f2 4.~d8=Q! f1=Q 5.~Qe8+! Kf4 6.~Qf8+!} (1 point; skewering king and queen). (3 points total).

  \item[Ex. 18-10:] \textbf{1.~Bf5+! exf5} (1...Rxf5 2.~Rxh6+! gxh6 3.~Qg8\#) \textbf{2.~Rxg7+! Kxg7 3.~Rg3+! Rg6 4.~Rxg6+! Kh7 5.~Qg8\#} (1 point). (2 points total).

  \item[Ex. 18-11:] \textbf{1.~Qf8+! Kh7 2.~Qxf7+!} (1 point; not 2.~Bxg6+? fxg6=) \textbf{2...Kh8 3.~Qf8+! Kh7 4.~Bxg6+! Kxg6 5.~Qg8\#} (1 point). (2 points total).

  \item[Ex. 18-12:] \textbf{1.~Nxf5! gxf5 2.~Nxh6!} (1 point) \textbf{2...Qg5 3.~Nxf5!} (1 point; 2...Kg7 3.~Bd2+--). Black resigned: 3...Qxf5 4.~Qxf5 exf5 5.~e6+ Kg8 6.~e7+--. (2 points total).
\end{description}

\textit{\textbf{Scoring:} Maximum number of points is \textbf{23}: 20 points and above $\rightarrow$ \textbf{Excellent}; 16 points and above $\rightarrow$ \textbf{Good}; 12 points $\rightarrow$ \textbf{Pass mark}.}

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

    tex_path = "chapters/yusupov_fundamentals_1/Chapter18_Forced_variations/Chapter18_Forced_variations.tex"
    with open(tex_path, "w", encoding="utf-8") as f:
        f.write(tex_content)
    print(f"Generated {tex_path} successfully!")

if __name__ == "__main__":
    generate_c18_tex()
