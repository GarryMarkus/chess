import json
import os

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

By a combination we mean ``a sequence of forcing moves with a specific goal, and grounded in tactics. A sacrifice is likely to be present, and as Mikhail Botvinnik and the classic masters noted, is almost invariably present.'' The aim of a combination need not simply be mate, but it can also be winning material, stalemate, or promoting a pawn. What is most important of all is that the opponent is enticed into a forced sequence of moves and has to follow through to the end of the variations.

When searching for and calculating combinations, keep three principles firmly in mind:
\begin{enumerate}[noitemsep,topsep=2pt]
  \item \textbf{Active moves take precedence:} Calculate checks, captures, and direct threats first, as they drastically limit the opponent's options.
  \item \textbf{Calculate forcing lines to the end:} Do not break off calculations prematurely; always examine the opponent's most obstinate resources.
  \item \textbf{Exploit tactical weaknesses:} King safety, uncoordinated or undefended pieces, and geometric alignments are the usual triggers.
\end{enumerate}

\subsection*{Aims of Combinations \& Forcing Lines}
\addcontentsline{toc}{subsection}{Aims of Combinations \& Forcing Lines}

\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/15-1.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 15-1}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{N.~Short -- C.~Lutz}, \textit{Budapest 2003}\\[0.05cm]
  {\footnotesize
  White calculates a forced mating combination:\\
  \textbf{1.~Rxf7+! Kxf7 2.~Qf5+ Kg7}\\
  If 2...Ke8 3.~Re5+ Be7 4.~Rxe7+ Kd8 5.~Qxd7\#.\\
  \textbf{3.~Qxd7+ Kg6}\\
  Or 3...Be7 4.~Qxe7+ Kh8 5.~Qf6+ Rg7 6.~Qf8+ Kh7 (6...Rg8 7.~Qh6\#) 7.~g6+! Kh6 (7...Kxg6 8.~Rg5+\evalww; 7...Rxg6 8.~Rh5+ and mate) 8.~Qh8+ Kxg6 9.~Qh5+ Kf6 10.~Qf5\#.\\
  \textbf{4.~Qe6+!\evalww}\\
  Black resigned: 4...Kh5 (or 4...Bf6 5.~Qf5+ Kh5 6.~Qh3+ Kg6 7.~Qh6+ Kf7 8.~Qxf6+ Ke8 9.~Qe7\#) 5.~Qh3+ Kg6 6.~Qh6+ Kf7 7.~Rf5+ Ke8 8.~Qe6+ and mate.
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
    \includegraphics[width=\linewidth]{build/diagrams/15-2.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 15-2}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{J.~Polgar -- F.~Berkes}, \textit{Budapest 2003}\\[0.05cm]
  {\footnotesize
  Sacrificing a rook to conquer the open h-file with tempo:\\
  \textbf{1.~Rh7+! Kxh7 2.~Qh2+ Kg8}\\
  2...Kg7 is even worse on account of 3.~Qh6\#.\\
  \textbf{3.~Rh1!}\\
  Threatening Qh8\# or Qh7\#. Black must surrender the queen to prevent mate.\\
  \textbf{3...Bxg5+ 4.~Nxg5 Qxg5+}\\
  If 4...Kg7 5.~Nxe6+! fxe6 6.~Qh7+ Kf6 7.~g5+! Kxg5 8.~Qh4\#.\\
  \textbf{5.~f4 Qxf4+ 6.~Qxf4 Bxe4 7.~Qxe4\evalww}\\
  But not 7.~Qh6?? due to 7...Bxh1. White has a decisive material and positional advantage (1-0).
  }
\end{minipage}

\clearpage
\subsection*{Active Moves, Checks \& Stalemate Defenses}
\addcontentsline{toc}{subsection}{Active Moves, Checks \& Stalemate Defenses}

In a combination, you normally only use \textbf{active moves}: checks, captures, various attacking moves or threats. It is precisely these active possibilities on which you should be concentrating. Special attention needs to be paid to the first moves.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/15-3.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 15-3}
\end{minipage}
\hfill
\begin{minipage}[t]{0.52\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Enit -- Effel}\\
  \textit{Correspondence 1957}\\[0.12cm]
  White is faced with imminent mate on g2 or h1. A lovely drawing combination saves the game:\\
  \textbf{1.~Ra8! Rxa8 2.~Qa2+!!\evaleq}\\
  Forcing Black's rook to take away the last flight square:\\
  \textbf{2...Rxa2\evaleq}\\
  Stalemate! (Because 2...Kf8?? allows 3.~Qf7\#).
\end{minipage}

\vspace{0.2cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/15-4.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 15-4}
\end{minipage}
\hfill
\begin{minipage}[t]{0.52\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{A.~Alekhine -- V.~Mikenas}\\
  \textit{Kemeri 1937}\\[0.12cm]
  In the game, Black played \textbf{1...Bxe4?!} and obtained just a small advantage. Instead, Black could have played the decisive combination:\\
  \textbf{1...Rc2!}\\
  An explosive deflection attacking the queen.\\
  \textbf{2.~Qxc2 Qxf3+ 3.~Kg1 Bh3! 4.~Nf6+ Nxf6\evalbb}\\
  Winning immediately as White cannot avert mate on g2.
\end{minipage}

\vspace{0.2cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/15-5.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 15-5}
\end{minipage}
\hfill
\begin{minipage}[t]{0.52\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{N.~Krogius -- G.~Lisitsin}\\
  \textit{USSR Ch, Leningrad 1951}\\[0.12cm]
  Of course, the highest priority has to be given to \textbf{checks}. In this position Black found a forced win:\\
  \textbf{1...Rxb2+! 2.~Kxb2 Qb4+ 3.~Ka1}\\
  Or 3.~Ka2 Rc2+ 4.~Ka1 Qb2\#.\\
  \textbf{3...Qa3+ 4.~Kb1 Rb7+ 5.~Kc2 Rb2+ 6.~Kd1 Qa1\#\evalbb}
\end{minipage}

\vspace{0.25cm}
In order to achieve the goal of the combination, you often have to accept temporary material losses. When this is the case, \textbf{you should not break off your calculation of lines too soon. The position can only be evaluated when there are no more active moves left.}

\clearpage
\subsection*{Demolishing King Defenses \& Continuing Calculation}
\addcontentsline{toc}{subsection}{Demolishing King Defenses \& Continuing Calculation}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/15-6.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 15-6}
\end{minipage}
\hfill
\begin{minipage}[t]{0.52\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Kofman -- Kotlerman}\\
  \textit{Ukrainian Ch 1947}\\[0.12cm]
  White has a strong attack and demolishes the king's shelter:\\
  \textbf{1.~Qg6+ Kf8 2.~Re6!!}\\
  An active attacking move which cannot be ignored: 2...Bxe6 3.~dxe6 leads to inevitable mate on f7.\\
  \textbf{2...Qc5 3.~Rxf6+! exf6 4.~Qxf6+ Kg8}\\
  Or 4...Ke8 5.~Qxh8+\evalww.\\
  \textbf{5.~Qg6+ Kf8 6.~Ne6+ Ke7 7.~Qf6+ Kd6}\\
  If 7...Ke8 8.~Ng7\#.\\
  \textbf{8.~Bf4+ Be6 9.~Qxe6\#\evalww}
\end{minipage}

\vspace{0.15cm}
In the examples which follow, we shall see once more how important active moves are. Try to attack the opposing pieces!

\vspace{0.15cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/15-7.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 15-7}
\end{minipage}
\hfill
\begin{minipage}[t]{0.52\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{J.~Capablanca -- A.~Alekhine}\\
  \textit{World Ch, Buenos Aires (1) 1927}\\[0.12cm]
  \textbf{1...Qc7! 2.~Rf8}\\
  If 2.~Qb3 Qxb8 3.~Qxf7+, then 3...Kh6\evalbb{} escapes the checks. 2.~Ra8 would not be good on account of 2...Qc6\evalbb, attacking the rook and threatening Re1+.\\
  \textbf{2...Kg7! 3.~Ra8 Re1+}\\
  Or first 3...Qc6.\\
  \textbf{4.~Kh2 Qc6\evalbb}\\
  With a double attack, threatening the a8-rook as well as mate on h1 (0-1).
\end{minipage}

\vspace{0.15cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/15-8.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 15-8}
\end{minipage}
\hfill
\begin{minipage}[t]{0.52\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Em.~Lasker -- V.~Ragozin}\\
  \textit{Moscow 1936}\\[0.12cm]
  \textbf{1...Bc7! 2.~Rf6}\\
  The rook must protect the b6-square!\\
  \textbf{2...Bd8! 3.~Rd6 Be7 4.~Rb6 Qxb6! 5.~Qxb6 Bc5+\evalbb}\\
  Black wins the exchange and enters a won ending.
\end{minipage}

\vspace{0.15cm}
\begin{quote}
\textit{\textbf{Coach's Note:} A combination frequently begins with a violent clearance or deflection sacrifice. By giving up material, you seize tempi and force the opponent's king or heavy pieces onto indefensible coordinates. Always calculate checks, captures, and threats first, and never break off your calculation until all forcing responses are exhausted.}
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
\noindent
\exblockB{build/diagrams/lic-1.png}{Ex. L-1}{\(\star\)}{\(\blacksquare\)}
\hfill
\exblockB{build/diagrams/lic-2.png}{Ex. L-2}{\(\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblockB{build/diagrams/lic-3.png}{Ex. L-3}{\(\star\)}{\(\blacksquare\)}
\hfill
\exblockB{build/diagrams/lic-4.png}{Ex. L-4}{\(\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblockB{build/diagrams/lic-5.png}{Ex. L-5}{\(\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lic-6.png}{Ex. L-6}{\(\star\)}{\(\square\)}
\vspace*{\fill}
\clearpage
\noindent
\exblockB{build/diagrams/lic-7.png}{Ex. L-7}{\(\star\star\)}{\(\blacksquare\)}
\hfill
\exblockB{build/diagrams/lic-8.png}{Ex. L-8}{\(\star\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblockB{build/diagrams/lic-9.png}{Ex. L-9}{\(\star\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lic-10.png}{Ex. L-10}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblockB{build/diagrams/lic-11.png}{Ex. L-11}{\(\star\star\)}{\(\blacksquare\)}
\hfill
\exblockB{build/diagrams/lic-12.png}{Ex. L-12}{\(\star\star\)}{\(\square\)}
\vspace*{\fill}
\clearpage
\noindent
\exblockB{build/diagrams/lic-13.png}{Ex. L-13}{\(\star\star\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lic-14.png}{Ex. L-14}{\(\star\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblockB{build/diagrams/lic-15.png}{Ex. L-15}{\(\star\star\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lic-16.png}{Ex. L-16}{\(\star\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblockB{build/diagrams/lic-17.png}{Ex. L-17}{\(\star\star\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lic-18.png}{Ex. L-18}{\(\star\star\star\)}{\(\square\)}
\vspace*{\fill}
\clearpage
\noindent
\exblockB{build/diagrams/lic-19.png}{Ex. L-19}{\(\star\star\star\)}{\(\blacksquare\)}
\hfill
\exblockB{build/diagrams/lic-20.png}{Ex. L-20}{\(\star\star\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblockB{build/diagrams/lic-21.png}{Ex. L-21}{\(\star\star\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lic-22.png}{Ex. L-22}{\(\star\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblockB{build/diagrams/lic-23.png}{Ex. L-23}{\(\star\star\star\)}{\(\blacksquare\)}
\hfill
\exblockB{build/diagrams/lic-24.png}{Ex. L-24}{\(\star\star\star\)}{\(\square\)}

\clearpage
\section*{Solutions}
\addcontentsline{toc}{section}{Solutions}

\subsection*{Book Exercises}
\begin{description}[leftmargin=1.5em, labelindent=0pt, itemindent=-1.5em]
  \item[Ex. 15-1:] \textit{Ljutov -- M.~Botvinnik, Leningrad 1925:} \textbf{1...h5!} (1 point). But not 1...g4+?? 2.~Qxg4+\evalww. \textbf{2.~Qxh5} (2.~g4 hxg4+ 3.~Qxg4 Qh1+ 4.~Kg3 Qe1+\evalbb) \textbf{2...Qh1+ 3.~Kg4 Qd1+ 4.~Nf3 Qd7\#} (1 point). Checkmate! (2 points total).

  \item[Ex. 15-2:] \textit{A.~Alekhine -- Freyman, New York 1924:} \textbf{1.~Re8+!} (1 point). \textbf{1...Nf8 2.~Nh6+! Qxh6 3.~Rxf8+! Kxf8 4.~Qd8\#} (1 point). Decisive back-rank deflection. (2 points total).

  \item[Ex. 15-3:] \textit{O.~Duras -- R.~Spielmann, Vienna 1907:} \textbf{1.~Rd8+!} (1 point). Black resigned. 1...Rxd8 (or 1...Kxd8 2.~Nb7+\evalww) 2.~Bxc5\evalww. (1 point total).

  \item[Ex. 15-4:] \textit{J.~Mieses -- C.~Von Bardeleben, Barmen 1905:} \textbf{1.~Qe8+!} (1 point; White can also play his moves in a different order: 1.~c7+! Rxf3 2.~Qe8+! Rxe8 3.~Rxe8+ Kb7 4.~c8=Q+\evalww{} for 1 point. The passive move 1.~Re2 would be bad, due to either 1...Rxf3 or 1...Rxg2+ 2.~Kxg2 Rxg2+\evalbb). \textbf{1...Rxe8 2.~Rxe8+ Bxe8 3.~c7+ Rxf3 4.~c8=Q\#} (1 point). (2 points total).

  \item[Ex. 15-5:] \textit{E.~Bogoljubow -- Monticelli, San Remo 1930:} \textbf{1...Rf1+!} (2 points). But certainly not 1...Qh1+?? 2.~Kxh1 Rf1+ 3.~Kh2 Ng4+, since White can capture on h3! \textbf{2.~Kxf1 Qh1+ 3.~Kf2 Ng4\#}. (2 points total).

  \item[Ex. 15-6:] \textit{Riemann -- S.~Tarrasch, Leipzig 1883:} \textbf{1...Ng4+!} (1 point). But not 1...Nd1?? 2.~Qxd3 Rxh1+ 3.~Kg3!. \textbf{2.~Qxg4} (2.~hxg4 Rxh1+ 3.~Kxh1 Qxg3\evalbb) \textbf{2...Qd6+ 3.~g3} (Or 3.~Qg3 Rxh1+\evalbb) \textbf{3...Qd2+ 4.~Ne2} (4.~Qe2 also loses to 4...Rf2+\evalbb) \textbf{4...Rf2+ 5.~Kg1 Qe1\#} (1 point). (2 points total).

  \item[Ex. 15-7:] \textit{G.~Siegel -- V.~Mikhalevski, Neuchatel 1996:} \textbf{1...Bh4+!} (1 point). If 1...axb5, then 2.~Qxb7=. In the game White resigned, in view of 2.~Kxh4 (or 2.~Kf3 Qf2\#) 2...Qf2+ 3.~Kg5 h6+ 4.~Kxh6 Qh4\# (1 point). (2 points total).

  \item[Ex. 15-8:] \textit{Eckart -- S.~Tarrasch, Nuremberg 1887:} \textbf{1...Qf2+!!} But not 1...Rd1+?? due to 2.~Nxd1, and 2...Qf2+? is unfortunately not mate... \textbf{2.~Kxf2 Rd1\#} (1 point). Followed by mate (0-1). (1 point total).

  \item[Ex. 15-9:] \textit{Kratkovsky -- Lapshis, USSR 1982:} \textbf{1.~Qg8+!!} (2 points). Certainly not `first' 1.~Rxc5, in view of 1...Qxc5+ (with check!). \textbf{1...Kxg8 2.~Nh6+ Kh8 3.~Nf7\#=}. Smothered checkmate! (2 points total).

  \item[Ex. 15-10:] \textit{A.~Yusupov -- M.~Carlsen, Copenhagen 2003:} \textbf{1.~Rf7+!} (1 point). If 1...Qxf7 2.~Nxf7 Kxf7, then 3.~Rf1+\evalww. And if 1...Kh8, then 2.~Rxd7! with the idea 2...Rxd7 3.~Bf6+\evalww. \textbf{1...Kxh6 2.~g5+ Kh5 3.~Rxh7\#} (1 point). (2 points total).

  \item[Ex. 15-11:] \textit{Nikonov -- Hardin, Kirov 1981:} \textbf{1.~Ne7+!} (1 point). \textbf{1...Rxe7 2.~Qc8+ Nf8} (Or 2...Re8 3.~Qxe8+ Nf8 4.~Qxe5\evalww) \textbf{3.~Qxf8+!! Kxf8 4.~Rh8\#} (1 point). (2 points total).

  \item[Ex. 15-12:] \textit{Celander -- A.~Yusupov, Stockholm 2002:} \textbf{1...b6!} (1 point). The queen cannot leave the a5-d2 diagonal! 1...Qxd2+ is not so strong, since White can put up a better defence in the endgame. Only 1 point for 1...Qd6\evalbb{} or 1...Qd7. \textbf{2.~Qc3} (2.~Qxf5 Qxd2\#) \textbf{2...Rc4!\evalbb} (1 point). Another equally good move is 2...Bb4\evalbb. After 2...Rc4 White resigned, on account of 3.~Qxc4 Qxd2\#. (2 points total).
\end{description}

\vspace{0.2cm}
\begin{center}
\begin{tabular}{|c|c|c|}
\hline
\textbf{Points} & \textbf{Evaluation} & \textbf{Grading} \\
\hline
19--22 points & Excellent & Outstanding tactical vision \\
16--18 points & Good & Solid combinational mastery \\
12--15 points & Pass mark & Adequate tactical calculation \\
\hline
\end{tabular}
\end{center}
\textit{If you scored less than \textbf{12 points}, we recommend that you read the chapter again and repeat the exercises which you got wrong.}

\vspace{0.4cm}
\subsection*{Lichess Exercises}
\begin{description}[leftmargin=1.5em, labelindent=0pt, itemindent=-1.5em]
  \item[Ex. L-1:] \textbf{1...Qe1+} \textbf{2.~Rxe1} \textbf{Rxe1+} \textbf{3.~Qxe1} \textbf{Rxe1\#}
  \item[Ex. L-2:] \textbf{1.~Qf8+} \textbf{1...Rxf8} \textbf{2.~Rxf8\#}
  \item[Ex. L-3:] \textbf{1...Qxf2+} \textbf{2.~Kh1} \textbf{Qf1+} \textbf{3.~Rxf1} \textbf{Rxf1\#}
  \item[Ex. L-4:] \textbf{1...Nf3+} \textbf{2.~gxf3} \textbf{Qh2\#}
  \item[Ex. L-5:] \textbf{1.~Qxf7+} \textbf{1...Kh8} \textbf{2.~Qf8+} \textbf{Rxf8} \textbf{3.~Rxf8\#}
  \item[Ex. L-6:] \textbf{1.~Qxf7+} \textbf{1...Kh8} \textbf{2.~Qf8+} \textbf{Rxf8} \textbf{3.~Rxf8\#}
  \item[Ex. L-7:] \textbf{1...dxc4} \textbf{2.~Qxd8} \textbf{Qxf3+}
  \item[Ex. L-8:] \textbf{1...Nxg3+} \textbf{2.~hxg3} \textbf{Rh6+} \textbf{3.~Qh5} \textbf{Rxh5\#}
  \item[Ex. L-9:] \textbf{1.~Qxe5} \textbf{1...dxe5} \textbf{2.~Nf6+} \textbf{Kh6} \textbf{3.~Nxd7}
  \item[Ex. L-10:] \textbf{1.~Qxh6+} \textbf{1...gxh6} \textbf{2.~Rxh6\#}
  \item[Ex. L-11:] \textbf{1...Qxg3+} \textbf{2.~hxg3} \textbf{Rh1\#}
  \item[Ex. L-12:] \textbf{1.~Rxb7} \textbf{1...Qxb7} \textbf{2.~Nf6+} \textbf{Bxf6} \textbf{3.~Bxb7}
  \item[Ex. L-13:] \textbf{1.~Qxh6+} \textbf{1...gxh6} \textbf{2.~Rh7\#}
  \item[Ex. L-14:] \textbf{1.~cxb6} \textbf{1...Rxc1} \textbf{2.~b7}
  \item[Ex. L-15:] \textbf{1.~Qc8+} \textbf{1...Kh7} \textbf{2.~Rxf7+} \textbf{Ng7} \textbf{3.~Rxg7+} \textbf{Kxh6} \textbf{4.~Qh8+} \textbf{Kg5} \textbf{5.~Rxg6+} \textbf{Kxg6} \textbf{6.~Qg8+} \textbf{Kf6} \textbf{7.~Qxg3}
  \item[Ex. L-16:] \textbf{1.~Rxb7} \textbf{1...Rxb7} \textbf{2.~c6}
  \item[Ex. L-17:] \textbf{1.~h5} \textbf{1...Ke5} \textbf{2.~h6} \textbf{Bc2} \textbf{3.~Kg4} \textbf{Bf5+} \textbf{4.~Kh5} \textbf{Kxf4} \textbf{5.~g6}
  \item[Ex. L-18:] \textbf{1.~Rxe5} \textbf{1...fxe5} \textbf{2.~Qg5+} \textbf{Kh8} \textbf{3.~Qf6+}
  \item[Ex. L-19:] \textbf{1...Nxe4} \textbf{2.~Nxe4} \textbf{Nc2+} \textbf{3.~Qxc2} \textbf{Qxc2}
  \item[Ex. L-20:] \textbf{1...Nxc3} \textbf{2.~Rxh4} \textbf{Ne2+} \textbf{3.~Kf1} \textbf{Nxc1}
  \item[Ex. L-21:] \textbf{1.~Rxg7+} \textbf{1...Kh8} \textbf{2.~Nf5} \textbf{Bxc3+} \textbf{3.~Bxc3} \textbf{f6} \textbf{4.~R7g6} \textbf{Qxf5} \textbf{5.~Rxh6+} \textbf{Qh7} \textbf{6.~Rxf6} \textbf{Rxf6} \textbf{7.~Bxf6+}
  \item[Ex. L-22:] \textbf{1.~Rxg6} \textbf{1...hxg6} \textbf{2.~Qg5} \textbf{Qd8} \textbf{3.~Qxg6}
  \item[Ex. L-23:] \textbf{1...Qe2+} \textbf{2.~Kc2} \textbf{Qxc4+} \textbf{3.~Kb2} \textbf{Bc3+} \textbf{4.~dxc3} \textbf{Re2+}
  \item[Ex. L-24:] \textbf{1.~b6} \textbf{1...Rh1} \textbf{2.~Kc6} \textbf{Rxh2} \textbf{3.~Nc4} \textbf{Rc2} \textbf{4.~b7} \textbf{Rxc4+} \textbf{5.~Kb5} \textbf{Kd7} \textbf{6.~b8=Q}
\end{description}

\end{document}
'''

    out_file = "chapters/yusupov_fundamentals_1/Chapter15_Combinations/Chapter15_Combinations.tex"
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(tex_content)
    print(f"Generated {out_file} successfully!")

if __name__ == "__main__":
    generate_c15_tex()
