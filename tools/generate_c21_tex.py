import json
import os
import chess

def generate_c21_tex():
    lic_path = "chapters/yusupov_fundamentals_1/Chapter21_Pawn_combinations/lichess_exercises.json"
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
    {\Huge \textbf{Chapter 21: Pawn Combinations}\par}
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

\section*{Chapter 21: Pawn Combinations}
\addcontentsline{toc}{section}{Pawn Combinations}

\noindent
\textbf{Contents:} \quad \(\checkmark\) Underpromotion \quad \(\checkmark\) Two connected passed pawns on the 6th (3rd) rank \quad \(\checkmark\) The pawn phalanx \quad \(\checkmark\) The pawn fork \quad \(\checkmark\) Mating motifs with pawns

\vspace{0.15cm}
The famous French chess master François-André Philidor called the pawn the soul of chess. In the chapters on `Combinations involving promotion' and `The double attack', we have already learned something about the capacities of the pawns. These pawns are very important tactical elements, as we shall also learn in this lesson.

\subsection*{Underpromotion}
\addcontentsline{toc}{subsection}{Underpromotion}

An especially spectacular tactic is an underpromotion, when the pawn does not promote to a queen, but to a rook, bishop or knight. The last case is the most frequent underpromotion and is linked to a gain of tempo by check or to a knight fork.

\vspace{0.1cm}
\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/21-1.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 21-1}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Em.~Lasker, 1900}\\[0.05cm]
  {\footnotesize
  \textbf{1.~Rc8+!}\\
  If 1...Kxb7 2.~Rxd8\evalww{} (not 2.~Qxd8?? due to 2...Qe1\#).\\
  \textbf{1...Rxc8 2.~Qxa7+!}\\
  Or 2...Kc7 3.~bxc8=Q+\evalww.\\
  \textbf{2...Kxa7 3.~bxc8=N+!\evalww}\\
  With a winning knight fork. 3.~bxc8=Q?? would allow 3...Qe1\#.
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
    \includegraphics[width=\linewidth]{build/diagrams/21-2.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 21-2}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{K.~Richter -- N.N.}, \textit{Berlin 1930}\\[0.05cm]
  {\footnotesize
  White wants to employ his well-coordinated forces for a final attack on the king before Black brings his extra material into play:\\
  \textbf{1.~Nf5+ Kf6}\\
  1...Ke8 leads only to repetition: 2.~Nd6+ Ke7 3.~Nf5+ (not 2.~e7?? Bxf5 3.~Ba4+ Nc6\evalbb).\\
  \textbf{2.~e7 Bxf5?}\\
  A fatal error in a won position. Black was reckoning simply on 3.~e8=Q Rh2\# and had forgotten underpromotion. (The correct move is 2...Bd7\evalbb; the spectacular 2...Ne6!? also works: 3.~e8=Q Ng7+! 4.~Nxg7 Rh2\#).\\
  \textbf{3.~e8=N\#!\evalww}
  }
\end{minipage}

\clearpage
\subsection*{Connected Passed Pawns \& The Pawn Phalanx}
\addcontentsline{toc}{subsection}{Connected Passed Pawns \& The Pawn Phalanx}

\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/21-3.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 21-3}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Two Connected Passed Pawns}\\[0.05cm]
  {\footnotesize
  Two connected passed pawns are much stronger than a single passed pawn because they offer mutual support. In the endgame, a rook cannot stop two connected passed pawns on the 6th (or 3rd) rank:\\
  \textbf{1...Rxa2! 2.~Rxa2 b3 3.~Ra8+ Kg7 4.~Ke2}\\
  If 4.~Rb8 then 4...c2\evalbb; while after 4.~Rc8 there comes 4...b2\evalbb.\\
  \textbf{4...b2 5.~Rb8 c2\evalbb}\\
  The pawns promote and win.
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
    \includegraphics[width=\linewidth]{build/diagrams/21-4.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 21-4}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{H.~Kmoch -- A.~Nimzowitsch}, \textit{Bad Niendorf 1927}\\[0.05cm]
  {\footnotesize
  Aron Nimzowitsch makes superb use of the penetrative power of a pawn phalanx:\\
  \textbf{1...Rb4!!}\\
  Nimzowitsch sacrifices his strongest piece! The threat is ...Ra4-a2, followed by ...a5-a4-a3.\\
  \textbf{2.~cxb4 a4 3.~b5+ Kxb5 4.~Ba3 c3 5.~Rb1 Kc4 6.~f4 Kxd4 7.~Kf2 Kc4 8.~Ke1 d4 9.~Ke2 Kd5 10.~Kf3}\\
  If 10.~Kd3 Ba6\#.\\
  \textbf{10...Bb7 11.~Re1 Kc4+ 12.~Kf2 b2 13.~f5 exf5 14.~e6 Bc6 15.~e7 Kb3 16.~Re6 Be8\evalbb}\\
  The passed pawns cannot be stopped.
  }
\end{minipage}

\clearpage
\subsection*{The Pawn Fork in Tactics \& Openings}
\addcontentsline{toc}{subsection}{The Pawn Fork in Tactics \& Openings}

\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/21-5.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 21-5}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{R.~Spielmann -- E.~Cohn}, \textit{Ostend 1907}\\[0.05cm]
  {\footnotesize
  The following typical exchanging combination uses the pawn fork to win the piece back and destroy the opposing centre:\\
  \textbf{1...Nxe4! 2.~Nxe4 d5 3.~Ng5 dxc4 4.~Qxc4 Qd7\evalmp}\\
  Black has obtained the bishop pair and stands better. The c6-bishop is particularly strong down the long diagonal.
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
    \includegraphics[width=\linewidth]{build/diagrams/21-6.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 21-6}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{S.~Tarrasch -- Em.~Lasker}, \textit{Berlin 1916}\\[0.05cm]
  {\footnotesize
  \textit{1.~e4 e5 2.~Nf3 Nc6 3.~Bc4 Nf6 4.~Nc3} (Diagram 21-6)\\[0.05cm]
  There is a standard reply to this variation using the pawn fork:\\
  \textbf{4...Nxe4! 5.~Nxe4}\\
  5.~Bxf7+ Kxf7 6.~Nxe4 d5 7.~Neg5+ Kg8 is even better for Black.\\
  \textbf{5...d5 6.~Bd3 dxe4 7.~Bxe4 Bd6\evaleq}\\
  Black has no opening problems whatsoever.
  }
\end{minipage}

\clearpage
\subsection*{Mating Motifs with Pawns}
\addcontentsline{toc}{subsection}{Mating Motifs with Pawns}

Pawns are not only superb at supporting attacks; when the occasion arises, they can also deliver mate themselves:

\vspace{0.1cm}
\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/21-7.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 21-7}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{R.~Skuja, 1956}\\[0.05cm]
  {\footnotesize
  \textbf{1.~Ke3!}\\
  1.~Bg3? is bad on account of 1...f4.\\
  \textbf{1...Kxh4}\\
  If 1...f4+ 2.~Ke4 f3 3.~Bf2\evalww.\\
  \textbf{2.~g6!}\\
  White aims for a zugzwang position (if 2...fxg6 3.~Kf4 wins similarly).\\
  \textbf{2...f4+ 3.~Kf3 fxg6 4.~Kxf4 g5+ 5.~Kf3 g4+ 6.~Kf4 g3 7.~hxg3\#\evalww}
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
    \includegraphics[width=\linewidth]{build/diagrams/21-8.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 21-8}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Moldojarov -- Samochanov}, \textit{1974}\\[0.05cm]
  {\footnotesize
  \textbf{1.~Rg6!}\\
  White plays for mate. 1.~Rxa5? Kg3= would only lead to a draw.\\
  \textbf{1...a4 2.~Ke3 a3 3.~Kf4 a2 4.~Rg3! Be6}\\
  Threatening Rh3\#.\\
  \textbf{5.~Rh3+! Bxh3 6.~g3\#\evalww}\\
  A wonderful mating picture delivered by a pawn.
  }
\end{minipage}

\vspace{0.15cm}
\begin{quote}
\textit{\textbf{Coach's Note:} Pawns are the foot soldiers of chess, yet their tactical flexibility is extraordinary. Look out for underpromotions—especially to a knight with check or a fork—that turn an opponent's defense on its head. Remember that two connected passed pawns on the 6th or 3rd rank routinely overpower a lone rook, and a mobile pawn phalanx can roll through heavy pieces to create unstoppable mating nets or queens.}
\end{quote}

\clearpage
\section*{Book Exercises}
\addcontentsline{toc}{section}{Book Exercises}

\noindent
\exblock{build/diagrams/ex21-1.png}{Ex. 21-1}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex21-2.png}{Ex. 21-2}{\(\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex21-3.png}{Ex. 21-3}{\(\star\)}{\(\blacksquare\)}
\hfill
\exblock{build/diagrams/ex21-4.png}{Ex. 21-4}{\(\star\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex21-5.png}{Ex. 21-5}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex21-6.png}{Ex. 21-6}{\(\star\star\star\)}{\(\blacksquare\)}
\vspace*{\fill}
\clearpage
\noindent
\exblock{build/diagrams/ex21-7.png}{Ex. 21-7}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex21-8.png}{Ex. 21-8}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex21-9.png}{Ex. 21-9}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex21-10.png}{Ex. 21-10}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex21-11.png}{Ex. 21-11}{\(\star\)}{\(\blacksquare\)}
\hfill
\exblock{build/diagrams/ex21-12.png}{Ex. 21-12}{\(\star\)}{\(\square\)}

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
  \item[Ex. 21-1:] \textbf{1.~g4!} (not 1.~Ra5 Rb8 2.~g4 Rb6+ 3.~Kxf7 Rb7+=) \textbf{1...a2 2.~Rh5+! gxh5 3.~g5+ Rxg5 4.~hxg5\#\evalww} (1 point).

  \item[Ex. 21-2:] \textbf{1...Rxc2!} (1...d3? 2.~cxd3+ Kxd3 3.~h5 c2 4.~h6 Rd1 5.~Rxc2=) \textbf{2.~Rxc2 d3!\evalbb} (1 point). If 3.~Rxc3+ Kxc3 4.~h5 d2 5.~h6 d1=Q 6.~h7 Qd4\evalbb; in the game 3.~Rc1 d2 4.~Rd1 c2 and Black wins.

  \item[Ex. 21-3:] \textit{Woizechowski -- Sandler, Riga 1982:} \textbf{1...e2! 2.~Bxf2} (2.~Rxf4 Rxf4 3.~Bxg3 Kc6\evalbb) \textbf{2...Be3!} (1 point) \textbf{3.~Ra1 gxf2+\evalbb} (not 3...Bxf2+? 4.~Kh1 e1=Q+ 5.~Rxe1 Bxe1 and White sets up a drawing fortress).

  \item[Ex. 21-4:] \textit{G.~Stahlberg -- V.~Menchik, Moscow 1935:} \textbf{1...Qxb3!} (1 point). In the game Menchik played 1...Bc7?. \textbf{2.~axb3 a2!\evalbb} (1 point; not 2...Bxc3? 3.~Qa6). \textbf{3.~Qd1 Bxc3\evalbb}. The passed a-pawn promotes.

  \item[Ex. 21-5:] \textit{V.~Panov -- M.~Taimanov, Moscow 1952:} \textbf{1.~Rxa6!} (1.~Qe7 is only 1 point) \textbf{1...Rxa6 2.~d6!} (2 points). If 2...Qxd6 3.~Bd5+ Kf8 4.~Qh8+ Ke7 5.~Qg7+ Ke8 6.~Qf7\#. In the game: \textbf{2...Qxe5 3.~fxe5 Ra5 4.~Bd5+ Kf8 5.~Rb1\evalww}.

  \item[Ex. 21-6:] \textit{A.~Medina Garcia -- H.~Mecking, Palma de Mallorca 1969:} \textbf{1...e4!} (2 points; only 1 point for 1...Rf3). \textbf{2.~Qc4} (if 2.~Qxe4 Re5 3.~Qg4 h5\evalbb{} earns 1 point) \textbf{2...d5 3.~Qb5 e3 4.~f4} (4.~Rxe3 Rxf2+ 5.~Rxf2 Qxf2+\evalbb; White had a last chance with 4.~d4!! Rxf2 5.~Rexf2 exf2 6.~Qd3=) \textbf{4...d4\evalbb} (or 4...Qe6). \textbf{5.~Rc1 g5 6.~cxd4 gxf4 7.~Kh1 fxg3 8.~Qd7 cxd4 9.~Rg1 Rf2\evalbb}.

  \item[Ex. 21-7:] \textit{I.~Csom -- T.~Ghitescu, Siegen 1970:} \textbf{1.~Be7!} (1 point; 1...Bc7 2.~Ne8+\evalww; 1...Nxe7 2.~Ne8+ Kf8 3.~d8=Q\evalww) \textbf{1...Bg5 2.~Ne8+ Kh6 3.~Bf8+ Kh5 4.~Ng7+!\evalww} (1 point; 4...Kh6 5.~Nf5+ Kh5 6.~g4\#) \textbf{4...Kh4 5.~Kh2! Bd8 6.~f4!\evalww} with the decisive threat of g3\#.

  \item[Ex. 21-8:] \textit{B.~Gulko -- K.~Grigorian, USSR 1971:} \textbf{1.~Rf8+!} (1.~Ng6!?\evalww{} also earns 1 point) \textbf{1...Rxf8} (1...Kh7 2.~Qg6\#) \textbf{2.~Qd5+!} (1 point) \textbf{2...Kh7} (2...Kh8 3.~exf8=Q+\evalww) \textbf{3.~exf8=N+!} (1 point) \textbf{3...Kh8 4.~Neg6\#\evalww}.

  \item[Ex. 21-9:] \textit{Piotrowski -- Tannenberg, Lemberg 1926:} \textbf{1.~Qh8+! Kxh8 2.~g7+ Kg8 3.~Bh7+! Kxh7 4.~g8=Q\#\evalww} (1 point).

  \item[Ex. 21-10:] \textit{E.~Melnichenko, 1979:} \textbf{1.~g6!} (1.~Kf4? fails to 1...f5!=) \textbf{1...fxg6+} (1...f6 2.~Kxf6\evalww) \textbf{2.~Kf4} (zugzwang) \textbf{2...g5+ 3.~Kf3!} (or 3.~Kf5 g4 4.~Kf4 g3 5.~hxg3\#) \textbf{3...g4+ 4.~Kf4 g3 5.~hxg3\#\evalww} (2 points).

  \item[Ex. 21-11:] \textit{R.~Spielmann -- L.~Forgacs, Ostend 1907:} \textbf{1...Nxe4!} (1 point) \textbf{2.~Nxe4 d5 3.~Bxd5 Qxd5 4.~Nc3 Qd6\evalmp}. Black has won the bishop pair and stands better.

  \item[Ex. 21-12:] \textit{Goljak -- Gajduk, Moscow 1949:} \textbf{1.~Bb4!} (or 1.~Nf6!? gxf6 2.~exf6 [1 point] 2...Rgf8?! 3.~Bxe7 Rf7 4.~Re3 Nd7 5.~Bh5\evalww) \textbf{1...Qb5 2.~Nf6! gxf6 3.~exf6 Ng6 4.~f7\evalww} (1 point).
\end{description}

\vspace{0.2cm}
\begin{center}
\begin{tabular}{|c|c|c|}
\hline
\textbf{Points} & \textbf{Evaluation} & \textbf{Grading} \\
\hline
16--19 points & Excellent & Masterful tactical execution \\
13--15 points & Good & Solid grasp of pawn combinations \\
9--12 points & Pass mark & Adequate pawn calculation \\
\hline
\end{tabular}
\end{center}
\textit{If you scored less than \textbf{9 points}, we recommend that you read the chapter again and repeat the exercises which you got wrong.}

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

    out_file = "chapters/yusupov_fundamentals_1/Chapter21_Pawn_combinations/Chapter21_Pawn_combinations.tex"
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(tex_content)
    print(f"Generated {out_file} successfully!")

if __name__ == "__main__":
    generate_c21_tex()
