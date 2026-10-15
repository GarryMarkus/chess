import json
import os
import chess

def generate_c19_tex():
    lic_path = "chapters/yusupov_fundamentals_1/Chapter19_Combinations_involving_promotion/lichess_exercises.json"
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
    {\Huge \textbf{Chapter 19: Combinations Involving Promotion}\par}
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

\section*{Chapter 19: Combinations Involving Promotion}
\addcontentsline{toc}{section}{Combinations Involving Promotion}

An important part of chess strategy is the promotion of pawns. The value of the pawn increases dramatically as it nears the queening square. Your opponent will do all he can to stop the dangerous pawn, but this is often possible only at the cost of great material losses. Of course, the strong pawn needs the support of the other pieces. Since promotion to a queen involves a decisive material advantage, one is also ready to sacrifice something to achieve it.

In this lesson, we shall look at some typical combinations involving promotion. They are often part of endgame play, but you can also make use of far-advanced pawns in the middlegame.

\subsection*{Pawn Breakthrough}
\addcontentsline{toc}{subsection}{Pawn Breakthrough}

\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/19-1.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 19-1}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Cozio, 1766} (Example 1)\\[0.05cm]
  {\footnotesize
  An important breakthrough idea for pawn endings:\\
  \textbf{1.~b6!}\\
  After 1.~Kf1? Black prevents the breakthrough by 1...b6! (not 1...a6? 2.~c6 or 1...c6? 2.~a6) 2.~cxb6 cxb6 3.~axb6 axb6\evaleq.\\
  \textbf{1...axb6}\\
  Or 1...cxb6 2.~a6! bxa6 3.~c6\evalww.\\
  \textbf{2.~c6! bxc6 3.~a6\evalww}\\
  White promotes to queen and wins.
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
    \includegraphics[width=\linewidth]{build/diagrams/19-2.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 19-2}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Cozio, 1766} (Example 2)\\[0.05cm]
  {\footnotesize
  The pawn breakthrough is a form of deflection. White deflects the b6-pawn from its post:\\
  \textbf{1.~c5! bxc5}\\
  1.~Ke1? is bad on account of 1...c5!\evalbb.\\
  \textbf{2.~a5 c4 3.~a6 c3 4.~Ke1!}\\
  The king must keep an eye on the opposing pawns (not 4.~a7?? c2\evalbb).\\
  \textbf{4...Ke3 5.~Kd1\evalww}\\
  Once more, not 5.~a7?? c2\evalbb. White stops the c-pawn and promotes the a-pawn.
  }
\end{minipage}

\clearpage
\subsection*{Breakthrough Sacrifices \& Double Attacks}
\addcontentsline{toc}{subsection}{Breakthrough Sacrifices \& Double Attacks}

\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/19-3.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 19-3}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{E.~Sveshnikov -- V.~Levchenkov}, \textit{Kiev 1988}\\[0.05cm]
  {\footnotesize
  \textbf{1.~Nxa7!}\\
  After this sacrifice, Black cannot stop the pawns: 1...Nb6?! means a `slow death' after 2.~Nc6 Nd5+ 3.~Ka5 Kc7 4.~Ne5 f6 5.~Nc4\evalww.\\
  \textbf{1...Nxa7 2.~b6 Nc6+}\\
  Or 2...Nc8 3.~Kb5\evalww.\\
  \textbf{3.~Ka4\evalww}\\
  Black cannot fend off the threat of a7 and a8=Q.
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
    \includegraphics[width=\linewidth]{build/diagrams/19-4.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 19-4}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{J.~Capablanca -- B.~Villegas}, \textit{Buenos Aires 1914}\\[0.05cm]
  {\footnotesize
  \textbf{1.~Qe5+! f6}\\
  If 1...Kf8 2.~Qxd6+\evalww.\\
  \textbf{2.~Qxd6!}\\
  White deflects the black queen from its blockading post.\\
  \textbf{2...Qxd6 3.~c7\evalww}\\
  The pawn queens on the next move. Black resigned (1-0).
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
    \includegraphics[width=\linewidth]{build/diagrams/19-5.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 19-5}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Natopov -- Rasdobarin}, \textit{Krasnoyarsk 1969}\\[0.05cm]
  {\footnotesize
  \textit{1.~f4 e5 2.~fxe5 d6 3.~exd6 Bxd6 4.~Nf3 g5 5.~e4 g4 6.~Ng1 Qh4+ 7.~Ke2 g3 8.~Nc3} (Diagram 19-5)\\
  \textbf{8...Qxh2! 9.~Rxh2 gxh2}\\
  A typical double threat: ...h1=Q as well as ...hxg1=Q. White cannot prevent both.\\
  \textbf{10.~Nf3 h1=Q\evalbb}\\
  White lost a whole rook (0-1).
  }
\end{minipage}

\clearpage
\subsection*{Rampaging Pawns \& Tactical Procedures}
\addcontentsline{toc}{subsection}{Rampaging Pawns \& Tactical Procedures}

\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/19-6.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 19-6}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{P.~Horvath -- H.~Hicker}, \textit{Finkenstein 1997}\\[0.05cm]
  {\footnotesize
  \textit{1.~d4 d5 2.~Nf3 Bf5 3.~c4 c6 4.~Qb3 Qb6 5.~cxd5 Qxb3 6.~axb3 Bxb1}\\
  \textbf{7.~dxc6!}\\
  White ignores the bishop and pushes the pawn! In an old game (Schlechter -- Perlis 1911), Black tried 7...Nxc6 8.~Rxb1\evalww.\\
  \textbf{7...Be4 8.~Rxa7! Rxa7 9.~c7\evalww}\\
  The pawn cannot be stopped. White soon won.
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
    \includegraphics[width=\linewidth]{build/diagrams/19-7.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 19-7}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Abrahams -- Winter}, \textit{London 1946}\\[0.05cm]
  {\footnotesize
  Black threatens 1...Re1\#. White finds a combination which deflects the e8-rook from the back rank:\\
  \textbf{1.~Rh5+! Kxh5 2.~Qxf5+ Kh6 3.~Qxe4! Rxe4 4.~d7\evalww}\\
  Followed by d8=Q with a decisive material advantage.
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
    \includegraphics[width=\linewidth]{build/diagrams/19-8.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 19-8}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Fleischmann -- N.N.}, \textit{Bamberg 1930}\\[0.05cm]
  {\footnotesize
  A brilliant decoy combination:\\
  \textbf{1.~Rf8+! Rxf8 2.~Qh8+!!\evalww}\\
  Black cannot capture the queen due to 3.~exf8=Q\#, and not taking it is equally hopeless: 2...Kxh8 3.~exf8=Q\#.
  }
\end{minipage}

\clearpage
\subsection*{Blockades, File Interference \& Knight Eliminations}
\addcontentsline{toc}{subsection}{Blockades, File Interference \& Knight Eliminations}

\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/19-9.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 19-9}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Everz -- C.~Kiffmeyer}, \textit{West Germany 1964}\\[0.05cm]
  {\footnotesize
  \textbf{1.~Bf4!!}\\
  White blockades the f-pawns so the black bishop can no longer stop the h-pawn. (1.~h6? fails to 1...f4 2.~h7 f5\evaleq).\\
  \textbf{1...Kxf4 2.~h6\evalww}\\
  Continuing h7 and h8=Q with an elementary win.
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
    \includegraphics[width=\linewidth]{build/diagrams/19-10.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 19-10}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Skuratow -- Schwedtchikow}, \textit{USSR 1972}\\[0.05cm]
  {\footnotesize
  Not 1.~fxe7? when Black has 1...Rxe6.\\
  \textbf{1.~Rh5!}\\
  Deflecting the rook and blocking the e-file.\\
  \textbf{1...Rxh5 2.~fxe7\evalww}\\
  The pawn on e6 blocks the black rook from intervening.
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
    \includegraphics[width=\linewidth]{build/diagrams/19-11.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 19-11}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{E.~Gleizerov -- O.~Korneev}, \textit{Malaga 2000}\\[0.05cm]
  {\footnotesize
  \textbf{1.~Nxb7!}\\
  The black knight cannot stop the white rook pawn and even gets in the way of its own bishop.\\
  \textbf{1...Nxb7 2.~bxa6\evalww}\\
  The passed a-pawn promotes inevitably.
  }
\end{minipage}

\vspace{0.15cm}
\begin{quote}
\textit{\textbf{Coach's Note:} Far-advanced passed pawns possess enormous dynamic energy. When calculating promotion combinations, look for deflection sacrifices to lure blockading pieces away, decoying tactics to force enemy pieces onto fatal squares, and breakthrough pawns that distract defenders. A temporary sacrifice of a piece or even a queen is fully justified if your pawn cannot be prevented from reaching the 8th rank.}
\end{quote}

\clearpage
\section*{Book Exercises}
\addcontentsline{toc}{section}{Book Exercises}

\noindent
\exblock{build/diagrams/ex19-1.png}{Ex. 19-1}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex19-2.png}{Ex. 19-2}{\(\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex19-3.png}{Ex. 19-3}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex19-4.png}{Ex. 19-4}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex19-5.png}{Ex. 19-5}{\(\star\star\)}{\(\blacksquare\)}
\hfill
\exblock{build/diagrams/ex19-6.png}{Ex. 19-6}{\(\star\)}{\(\blacksquare\)}
\vspace*{\fill}
\clearpage
\noindent
\exblock{build/diagrams/ex19-7.png}{Ex. 19-7}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex19-8.png}{Ex. 19-8}{\(\star\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex19-9.png}{Ex. 19-9}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex19-10.png}{Ex. 19-10}{\(\star\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex19-11.png}{Ex. 19-11}{\(\star\)}{\(\blacksquare\)}
\hfill
\exblock{build/diagrams/ex19-12.png}{Ex. 19-12}{\(\star\star\star\)}{\(\blacksquare\)}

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
  \item[Ex. 19-1:] \textit{B.~Spassky -- B.~Larsen, Palma de Mallorca 1969:} \textbf{1.~Qc8+! Kh7 2.~Qxe6! fxe6 3.~f7\evalww} (1 point). White promotes to a queen and wins.

  \item[Ex. 19-2:] \textit{U.~Bönsch -- L.~Psakhis, Trnava 1988:} \textbf{1...Re1+!} (1 point). White resigned, in view of 2.~Nxe1 \textbf{f2\evalbb} and the pawn cannot be stopped.

  \item[Ex. 19-3:] \textit{M.~Dlugy -- P.~Popovic, Paris 1987:} \textbf{1.~Ra8! Rxa8 2.~b7\evalww} (2 points). With the decisive threat of Rc8+. (The alternative 1.~Rc8+!! Rxc8 2.~b7 Rdc2 3.~Ra8\evalww{} is equally good and also earns 2 points). If 1.~Rc7? Ke7\evaleq.

  \item[Ex. 19-4:] \textit{A.~Kapengut -- M.~Shereshevsky, USSR 1969:} \textbf{1.~Nxe6! fxe6 2.~Qxf8+! Rxf8 3.~Rxf8+ Kg7} (or 3...Kxf8 4.~c7\evalww) \textbf{4.~c7\evalww} (2 points). White threatens 5.~c8=Q and wins.

  \item[Ex. 19-5:] \textit{Madl -- Johner, 1910:} \textbf{1...Nf2! 2.~Rxf2 Rh1+! 3.~Kxh1 gxf2\evalbb} (2 points). The f2-pawn promotes inevitably.

  \item[Ex. 19-6:] \textit{Scholz -- Lorenz, 1964:} \textbf{1...Nxd5+!} (1 point). White resigned on account of 2.~exd5 \textbf{e4! 3.~fxe4} (if 3.~Nc2 exf3 4.~Ne1 f2\evalbb) \textbf{3...f3\evalbb} and the f-pawn runs through.

  \item[Ex. 19-7:] \textit{Heuäcker -- N.N., Münster 1936:} \textbf{1.~Rg7+! Kxg7 2.~a7\evalww} (1 point). Decoying the king and queening the pawn.

  \item[Ex. 19-8:] \textit{A.~Medina Garcia -- M.~Tal, Palma de Mallorca 1966:} \textbf{1...Qxf3+! 2.~Kxf3 Ne3!\evalbb} (2 points). White resigned, facing the unstoppable h-pawn.

  \item[Ex. 19-9:] \textit{A.~Sznapik -- R.~Bernard, Poznan 1971:} \textbf{1.~Rd8!} (2 points). In the game White played 1.~c7+? Ka7 2.~Rxf6 Bf8 3.~Rexf7 Bb7 4.~Ne5 Rc8 with an unclear game. After 1.~Rd8! Black is lost: \textbf{1...Ra7} (1...Rxd8 2.~c7+\evalww; 1...Bf8 2.~Rb7\#) \textbf{2.~Rxa7 Rxd8 3.~c7+\evalww}.

  \item[Ex. 19-10:] \textit{A.~Pomar Salamanca -- J.~Cuadras, Olot 1974:} \textbf{1...f4!} (2 points). This typical pawn breakthrough wins: if 2.~exf4 h4! 3.~gxh4 g3\evalbb; if 2.~gxf4 h4\evalbb. In the game: \textbf{2.~Kd5 h4 3.~Kxe4 f3! 4.~gxf3 h3\evalbb}. (Analysis by Y.~Averbakh shows 1...Kg6?? loses to 2.~Ke6 Kg5 3.~Kf7 h4 4.~gxh4+ Kxh4 5.~g3+ Kh3 6.~Kf6 Kg2 7.~Kxf5 Kxf2 8.~Kf4\evalww).

  \item[Ex. 19-11:] \textit{Y.~Balashov -- A.~Yusupov, Minsk 1982:} \textbf{1...Qxg4! 2.~hxg4 h3\evalbb} (1 point). Unstoppable promotion.

  \item[Ex. 19-12:] \textit{Hahn -- S.~Tarrasch, Halle 1883:} \textbf{1...Bc3!} (1 point). Winning a crucial tempo. (Not the immediate 1...Rxf1+? 2.~Rxf1 Bc3 3.~Kg2 e3 4.~Kf3 and the pawn is stopped). \textbf{2.~Rd1 Rxf1+! 3.~Rxf1 e3\evalbb} (2 points). White must sacrifice the rook after 4.~Kg2 e2.
\end{description}

\vspace{0.2cm}
\begin{center}
\begin{tabular}{|c|c|c|}
\hline
\textbf{Points} & \textbf{Evaluation} & \textbf{Grading} \\
\hline
18--20 points & Excellent & Outstanding combinational skill \\
15--17 points & Good & Solid understanding of promotion tactics \\
11--14 points & Pass mark & Adequate tactical calculation \\
\hline
\end{tabular}
\end{center}
\textit{If you scored less than \textbf{11 points}, we recommend that you read the chapter again and repeat the exercises which you got wrong.}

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

    out_file = "chapters/yusupov_fundamentals_1/Chapter19_Combinations_involving_promotion/Chapter19_Combinations_involving_promotion.tex"
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(tex_content)
    print(f"Generated {out_file} successfully!")

if __name__ == "__main__":
    generate_c19_tex()
