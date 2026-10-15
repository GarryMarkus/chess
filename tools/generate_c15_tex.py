import json
import os
import chess

def generate_c15_tex():
    lic_path = "chapters/yusupov_fundamentals_1/Chapter15_Combinations/lichess_exercises.json"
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
    {\Huge \textbf{Chapter 15: Combinations}\par}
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

\section*{Chapter 15: Combinations}
\addcontentsline{toc}{section}{Combinations}

A combination is a sequence of forcing moves with a specific tactical goal. As Mikhail Botvinnik and the classic masters noted, a sacrifice is almost invariably present. The objective of a combination is not limited to checkmate; it can equally aim at winning material, enforcing a draw by stalemate, or promoting a pawn. Most importantly, the opponent is compelled through forced replies to follow the variation to the end.

When searching for and calculating combinations, keep three principles in mind:
\begin{enumerate}
  \item \textbf{Active moves take precedence:} Calculate checks, captures, and direct threats first, as they drastically limit the opponent's options.
  \item \textbf{Calculate forcing lines to the end:} Do not stop calculating prematurely; always examine the opponent's most obstinate resources.
  \item \textbf{Exploit tactical weaknesses:} King safety, uncoordinated or undefended pieces, and geometric alignments are the usual triggers for a combination.
\end{enumerate}

\subsection*{Aims of Combinations \& Forcing Lines}
\addcontentsline{toc}{subsection}{Aims of Combinations \& Forcing Lines}

Before analyzing the solutions below, examine each position and search for the most energetic forcing continuations on your own.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/15-1.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 15-1}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{N.~Short -- C.~Lutz}\\
  \textit{Budapest 2003}\\[0.12cm]
  White calculates a forced mating combination:\\
  \textbf{1.~Rxf7+! Kxf7 2.~Qf5+ Kg7}\\
  If 2...Ke8 3.~Re5+ Be7 4.~Rxe7+ Kd8 5.~Qxd7\#.\\
  \textbf{3.~Qxd7+ Kg6}\\
  Or 3...Be7 4.~Qxe7+ Kh8 5.~Qf6+ Rg7 6.~Qf8+ Kh7 7.~g6+! Kh6 8.~Qh8+ Kxg6 9.~Qh5+ Kf6 10.~Qf5\#.\\
  \textbf{4.~Qe6+!\evalww} (1-0; Black cannot avert mate).
\end{minipage}

\vspace{0.3cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/15-2.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 15-2}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{J.~Polgar -- F.~Berkes}\\
  \textit{Budapest 2003}\\[0.12cm]
  Sacrificing a whole rook to conquer the open h-file with decisive tempo:\\
  \textbf{1.~Rh7+! Kxh7 2.~Qh2+ Kg8}\\
  2...Kg7 allows 3.~Qh6\#.\\
  \textbf{3.~Rh1!}\\
  Threatening Qh8\# or Qh7\#. Black must surrender the queen to survive.\\
  \textbf{3...Bxg5+ 4.~Nxg5 Qxg5+}\\
  If 4...Kg7 5.~Nxe6+! fxe6 6.~Qh7+ Kf6 7.~g5+! Kxg5 8.~Qh4\#.\\
  \textbf{5.~f4 Qxf4+ 6.~Qxf4 Bxe4 7.~Qxe4\evalww}
\end{minipage}

\clearpage
\subsection*{Stalemate Combinations \& Active Calculation}
\addcontentsline{toc}{subsection}{Stalemate Combinations \& Active Calculation}

Combinations are not merely attacking devices to deliver checkmate; defensive combinations that salvage lost positions via stalemate are among the most elegant weapons in chess.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/15-3.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 15-3}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Enit -- Effel}\\
  \textit{Correspondence 1957}\\[0.12cm]
  White is faced with imminent mate on g2 or h1. An extraordinary stalemate combination saves the game:\\
  \textbf{1.~Ra8! Rxa8 2.~Qa2+!!}\\
  Forcing Black's rook to take away the last flight square:\\
  \textbf{2...Rxa2\evaleq}\\
  Stalemate! (2...Kf8?? allows 3.~Qf7\#).
\end{minipage}

\vspace{0.25cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/15-4.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 15-4}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{A.~Alekhine -- V.~Mikenas}\\
  \textit{Kemeri 1937}\\[0.12cm]
  Concentrate exclusively on active possibilities:\\
  \textbf{1...Rc2!}\\
  An explosive deflection attacking the queen.\\
  \textbf{2.~Qxc2 Qxf3+ 3.~Kg1 Bh3!}\\
  Creating an unstoppable mating threat on g2.\\
  \textbf{4.~Nf6+ Nxf6\evalbb}\\
  White has no defense against mate on g2.
\end{minipage}

\vspace{0.25cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/15-5.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 15-5}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{N.~Krogius -- G.~Lisitsin}\\
  \textit{Leningrad 1951}\\[0.12cm]
  Checks must always receive highest priority in calculation:\\
  \textbf{1...Rxb2+! 2.~Kxb2 Qb4+ 3.~Ka1}\\
  If 3.~Ka2 Rc2+ 4.~Ka1 Qb2\#.\\
  \textbf{3...Qa3+ 4.~Kb1 Rb7+ 5.~Kc2 Rb2+ 6.~Kc1 Qa1\#\evalbb}
\end{minipage}

\clearpage
\subsection*{Demolishing King Defenses \& Continuing Calculation}
\addcontentsline{toc}{subsection}{Demolishing King Defenses \& Continuing Calculation}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/15-6.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 15-6}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Kofman -- Kotlerman}\\
  \textit{Ukrainian Ch 1947}\\[0.12cm]
  \textbf{1.~Qg6+ Kf8 2.~Re6!}\\
  An energetic interference move that cannot be accepted without conceding mate on f7 (2...Bxe6 3.~dxe6\evalww).\\
  \textbf{2...Qc5 3.~Rxf6+! exf6 4.~Qxf6+ Kg8}\\
  Or 4...Ke8 5.~Qxh8+\evalww.\\
  \textbf{5.~Qg6+ Kf8 6.~Ne6+ Ke7 7.~Qf6+ Kd6}\\
  If 7...Ke8 8.~Ng7\#.\\
  \textbf{8.~Nf4+ Be6 9.~Qxe6\#\evalww}
\end{minipage}

\vspace{0.25cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/15-7.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 15-7}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{J.~Capablanca -- A.~Alekhine}\\
  \textit{Buenos Aires 1927}\\[0.12cm]
  Do not break off calculations prematurely when material is sacrificed:\\
  \textbf{1...Qc7! 2.~Rf8}\\
  If 2.~Qb3 Qxb8 3.~Qxf7+ Kh6\evalbb{} escapes. 2.~Ra8 Qc6\evalbb.\\
  \textbf{2...Kg7 3.~Ra8 Re1+ 4.~Kh2 Qc6!\evalbb}\\
  Threatening both the a8-rook and mate on h1!
\end{minipage}

\vspace{0.25cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/15-8.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 15-8}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Em.~Lasker -- V.~Ragozin}\\
  \textit{Moscow 1936}\\[0.12cm]
  Exploiting pins and skewers:\\
  \textbf{1...Bc7! 2.~Rf6}\\
  If 2.~Rd7 Bb6! 3.~Rxb7 Bxf2+ 4.~Kxf2 Rxc2+\evalbb.\\
  \textbf{2...Bd8! 3.~Rd6 Be7 4.~Rb6 Qxb6! 5.~Qxb6 Bc5+\evalbb}\\
  Winning the exchange and entering a won ending.
\end{minipage}

\begin{quote}
\textit{\textbf{Coach's Note:} A combination frequently begins with a violent clearance or deflection sacrifice. By giving up material, you seize tempi and force the opponent's king or heavy pieces onto indefensible coordinates.}
\end{quote}

\clearpage
\section*{Book Exercises}
\addcontentsline{toc}{section}{Book Exercises}

\noindent
\exblock{build/diagrams/ex15-1.png}{Ex. 15-1}{\(\star\star\)}{\(\blacksquare\)}
\hfill
\exblock{build/diagrams/ex15-2.png}{Ex. 15-2}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex15-3.png}{Ex. 15-3}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex15-4.png}{Ex. 15-4}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex15-5.png}{Ex. 15-5}{\(\star\star\)}{\(\blacksquare\)}
\hfill
\exblock{build/diagrams/ex15-6.png}{Ex. 15-6}{\(\star\star\)}{\(\blacksquare\)}
\vspace*{\fill}
\clearpage
\noindent
\exblock{build/diagrams/ex15-7.png}{Ex. 15-7}{\(\star\star\)}{\(\blacksquare\)}
\hfill
\exblock{build/diagrams/ex15-8.png}{Ex. 15-8}{\(\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex15-9.png}{Ex. 15-9}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex15-10.png}{Ex. 15-10}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex15-11.png}{Ex. 15-11}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex15-12.png}{Ex. 15-12}{\(\star\star\)}{\(\blacksquare\)}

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
  \item[Ex. 15-1:] \textit{Ljutov -- M.Botvinnik, Leningrad 1925:} \textbf{1...h5!} (1 point). 1...g4+?? 2.~Qxg4+ would be a terrible blunder. \textbf{2.~Qxh5} (2.~g4 hxg4+ 3.~Qxg4 Qh1+ 4.~Kg3 Qe1+\evalbb) \textbf{2...Qh1+ 3.~Kg4 Qd1+ 4.~Nf3 Qd7\#} (1 point). Checkmate! (2 points total).

  \item[Ex. 15-2:] \textit{A.Alekhine -- Freyman, New York 1924:} \textbf{1.~Re8+!} (1 point). \textbf{1...Nf8 2.~Nh6+! Qxh6 3.~Rxf8+! Kxf8 4.~Qd8\#} (1 point). Decisive back-rank deflection. (2 points total).

  \item[Ex. 15-3:] \textit{O.Duras -- R.Spielmann, Vienna 1907:} \textbf{1.~Rd8+!} (1 point). Black resigned in view of 1...Rxd8 2.~Bxc5\evalww{} or 1...Kxd8 2.~Nb7+\evalww. (1 point total).

  \item[Ex. 15-4:] \textit{J.Mieses -- C.Von Bardeleben, Barmen 1905:} \textbf{1.~Qe8+!} (1 point; also 1.~c7+! achieves full credit). \textbf{1...Rxe8 2.~Rxe8+ Bxe8 3.~c7+ Rxf3 4.~c8=Q\#} (1 point). (2 points total).

  \item[Ex. 15-5:] \textit{E.Bogoljubow -- Monticelli, San Remo 1930:} \textbf{1...Rf1+!} (2 points). Deflecting the white king: \textbf{2.~Kxf1 Qh1+ 3.~Kf2 Ng4\#}. 1...Qh1+?? fails to 2.~Kxh1 Rf1+ 3.~Kh2 Ng4+ 4.~Kxh3. (2 points total).

  \item[Ex. 15-6:] \textit{Riemann -- S.Tarrasch, Leipzig 1883:} \textbf{1...Ng4+!} (1 point). Decisive knight sacrifice! \textbf{2.~Qxg4} (2.~hxg4 Rxh1+ 3.~Kxh1 Qxg3\evalbb) \textbf{2...Qd6+ 3.~g3} (3.~Qg3 Rxh1+\evalbb) \textbf{3...Qd2+ 4.~Ne2} (4.~Qe2 Rf2+\evalbb) \textbf{4...Rf2+ 5.~Kg1 Qe1\#} (1 point). (2 points total).

  \item[Ex. 15-7:] \textit{G.Siegel -- V.Mikhalevski, Neuchatel 1996:} \textbf{1...Bh4+!} (2 points). White resigned in view of 2.~Kxh4 (or 2.~Kf3 Qf2\#) 2...Qf2+ 3.~Kg5 h6+ 4.~Kxh6 Qh4\#. (2 points total).

  \item[Ex. 15-8:] \textit{Eckart -- S.Tarrasch, Nuremberg 1887:} \textbf{1...Qf2+! 2.~Kxf2 Rd1+} (1 point). Discovered check followed by unstoppable mate next move: 3.~Be3 Bxe3\#. (1 point total).

  \item[Ex. 15-9:] \textit{Kratkovsky -- Lapshis, USSR 1982:} \textbf{1.~Qg8+!!} (2 points). Spectacular queen sacrifice: \textbf{1...Kxg8 2.~Nh6+ Kh8 3.~Nf7\#}. Smothered checkmate! (2 points total).

  \item[Ex. 15-10:] \textit{A.Yusupov -- M.Carlsen, Copenhagen 2003:} \textbf{1.~Rf7+!} (1 point). \textbf{1...Kxh6} (1...Qxf7 2.~Nxf7 Kxf7 3.~Rf1+\evalww; if 1...Kh8 2.~Rxd7! achieves 1 point). \textbf{2.~g5+ Kh5 3.~Rxh7\#} (1 point). (2 points total).

  \item[Ex. 15-11:] \textit{Nikonov -- Hardin, Kirov 1981:} \textbf{1.~Ne7+!} (1 point). \textbf{1...Rxe7 2.~Qc8+ Nf8} (2...Re8 3.~Qxe8+ Nf8 4.~Qxe5\evalww) \textbf{3.~Qxf8+! Kxf8 4.~Rh8\#} (1 point). (2 points total).

  \item[Ex. 15-12:] \textit{Celander -- A.Yusupov, Stockholm 2002:} \textbf{1...b6!} (1 point). The queen cannot leave the defense of d2! \textbf{2.~Qc3} (2.~Qxf5 Qxd2\#) \textbf{2...Rc4!\evalbb} (1 point). White resigned, on account of 3.~Qxc4 Qxd2\#. (2 points total).
\end{description}

\textit{\textbf{Scoring:} Maximum number of points is \textbf{22}: 19 points and above $\rightarrow$ \textbf{Excellent}; 16 points and above $\rightarrow$ \textbf{Good}; 12 points $\rightarrow$ \textbf{Pass mark}.}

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

    tex_path = "chapters/yusupov_fundamentals_1/Chapter15_Combinations/Chapter15_Combinations.tex"
    with open(tex_path, "w", encoding="utf-8") as f:
        f.write(tex_content)
    print(f"Generated {tex_path} successfully!")

if __name__ == "__main__":
    generate_c15_tex()
