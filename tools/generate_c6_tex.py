import json
import os

with open('chapters/yusupov_fundamentals_1/Chapter06_The_value_of_the_pieces/lichess_exercises.json', 'r', encoding='utf-8') as f:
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
    {\Huge \textbf{Chapter 6: The Value of the Pieces}\par}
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

\section*{Chapter 6: The Value of the Pieces}
\addcontentsline{toc}{section}{The Value of the Pieces}

You must understand clearly the value of the pieces. Usually the relative value of the pieces is expressed as a number of pawns. The following table is used, but only as a rough evaluation:

\begin{center}
\textbf{1 knight = 1 bishop = 3 pawns}\\
\textbf{1 rook = 4.5 pawns}\\
\textbf{1 queen = 3 minor pieces = 2 rooks = 9 pawns}
\end{center}

From the table we can see that:
\begin{itemize}[leftmargin=1.5em, itemsep=2pt, parsep=0pt]
  \item \textbf{A rook is stronger than a minor piece + a pawn.}
  \item \textbf{A rook + pawn are weaker than two minor pieces.}
  \item \textbf{A queen is stronger than rook + minor piece.}
  \item \textbf{A queen is weaker than a rook + two minor pieces.}
\end{itemize}

However, the value of the pieces is \textbf{not an absolute and constant number}. A pawn on the seventh rank can be very strong and perhaps promote to a queen. A knight in the centre or a rook on an open file are far more effective than their passively positioned counterparts.

G.~Lisitsin described five fundamental factors which influence the \textbf{relative strength of the pieces}:
\begin{enumerate}[leftmargin=1.5em, itemsep=2pt, parsep=0pt]
  \item \textbf{The central position of a piece} (occupying or influencing the centre).
  \item \textbf{A safe, well protected position} (immune from harassment).
  \item \textbf{The activity of the piece} (exerting direct pressure on the opponent's camp).
  \item \textbf{Coordination with other pieces} (harmonious joint operation).
  \item \textbf{The mobility of the piece} (freedom to maneuver and switch theatres of war).
\end{enumerate}

\begin{quote}
\textit{\textbf{Coach's Note:} Static point count (Pawns=1, Knights/Bishops=3, Rooks=4.5, Queen=9) is merely an introductory compass. In practical games, piece values fluctuate dramatically based on position, activity, and coordination. A knight securely anchored on an outpost or a bishop controlling key long diagonals can easily overpower a passive rook or restricted queen!}
\end{quote}

\clearpage

\subsection*{Relative Strength \& Dominating Passive Pieces}
\addcontentsline{toc}{subsection}{Relative Strength \& Dominating Passive Pieces}

When an opponent's piece is deprived of mobility or stuck defending an awkward point, its nominal value drops drastically. In extreme cases, a nominally superior piece can be completely dominated by a well-coordinated minor piece or pawn chain.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/6-1.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 6-1}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{B.Horwitz}\\
  \textit{1880}\\[0.15cm]
  White wins, because the opposing pieces are very badly placed.\\[0.15cm]
  \textbf{1.~Bf3+ Kh6 2.~g4 Kh7}\\
  If 2...Bh7, then 3.~g5\#.\\
  \textbf{3.~g5 Kh8 4.~Be4 Bh7 5.~Bxh7 Kxh7 6.~Kxf7 Kh8 7.~Kg6 Kg8 8.~Kh6 Kh8 9.~g6\evalww}\\
  \textbf{1--0}\\[0.15cm]
  Black's bishop on g8 was completely entombed by its own king and pawn. White utilized the active bishop and king to force zugzwang and a won pawn ending!
\end{minipage}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/6-2.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 6-2}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{M.Taimanov -- G.Lisitsin}\\
  \textit{USSR Ch semifinal, Leningrad 1949}\\[0.15cm]
  White uses the active positioning of his pieces for a startling combination.\\[0.15cm]
  \textbf{1.~Nxb7!! Rxb7 2.~Qxb7! Qxb7 3.~Rxc8 Kf8 4.~Rb8!}\\
  After this strong move, Black can no longer defend his knights.\\
  \textbf{4...Qe7}\\
  4...Qxb8 loses to 5.~Nd7+, while 4...Qa7 is refuted by 5.~Rxe8+! Kxe8 6.~Rc8+ Ke7 7.~Nc6+.\\
  \textbf{5.~Rxa8 g6 6.~Rcc8 Kg7 7.~Rxe8\evalww}\\
  White has a decisive material advantage.\\
  \textbf{7...Qc7 8.~Rec8 Qb7 9.~Rab8 Qa7 10.~Rh8 Qe7 11.~Rbg8+ Kh6 12.~Rxg6+ Kh5 13.~Rg3 Kh4 14.~Nf3+ Kh5 15.~Rhg8}\\
  \textbf{1--0}
\end{minipage}

\begin{quote}
\textit{\textbf{Coach's Note:} Notice how in Diagram 6-1, Black's bishop on g8 has literally zero legal moves. Despite equal material, White's pieces enjoy absolute mobility while Black's are totally paralysed. In Diagram 6-2, Taimanov sacrificed a full queen (2.Qxb7!) precisely because Black's rooks and knights were uncoordinated and unable to resist the invasion.}
\end{quote}

\clearpage

\subsection*{Tactical Weapons \& Piece Mobility}
\addcontentsline{toc}{subsection}{Tactical Weapons \& Piece Mobility}

Superior piece mobility is the bedrock of tactical success. A single active piece that can transfer rapidly between attack and defense often outweighs multiple static enemy pieces.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/6-3.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 6-3}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Mantefel -- Presnjakov}\\
  \textit{Penza 1950}\\[0.15cm]
  After:\\[0.15cm]
  \textbf{1.~g3! hxg3 2.~hxg3}\\
  Black resigned, because he could not at the same time ward off the threat of mate and protect his bishop. For example:\\[0.15cm]
  \textit{a)} 2...Kh6 3.~Qh7+ Kg5 4.~Qh4\#\\
  \textit{b)} 2...Kh5 3.~Qh7+ Kg4 (3...Qh6 4.~Qf5+ Qg5 5.~Qh3+\evalww) 4.~Be2+ Kg5 (4...Kxg3 5.~Qh2\#) 5.~Qh5\#\\
  \textit{c)} 2...Qh6+ 3.~Kg2 c5 4.~Qf5\#
\end{minipage}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/6-4.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 6-4}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{R.Nezhmetdinov -- Y.Estrin}\\
  \textit{USSR Ch semifinal, Baku 1951}\\[0.15cm]
  White wins by an elegant combination, which is only possible because of the mobility of the knight on f3.\\[0.15cm]
  \textbf{1.~Nxg7! Kxg7 2.~Nd4! Qc8 3.~Nf5+ Kg8 4.~Qg3+ Ng4 5.~Qxg4+}\\[0.15cm]
  Black resigned. After 5...Bg5 or 5...Rg6 there is the decisive 6.~Ne7+! (or 6.~Nxe7+).
\end{minipage}

\begin{quote}
\textit{\textbf{Coach's Note:} Look at the leaping knight in Nezhmetdinov's brilliancy: f3 $\rightarrow$ d4 $\rightarrow$ f5! Knight mobility is notorious for causing sudden defensive collapses because knights attack squares without having to clear intervening files. When your pieces possess open paths and tempo moves, tactical blows strike with overwhelming force.}
\end{quote}

\clearpage

\subsection*{Uneven Material Distribution: Heavy Pieces}
\addcontentsline{toc}{subsection}{Uneven Material Distribution: Heavy Pieces}

It is especially difficult to evaluate \textbf{positions with an uneven distribution of material}. In this case the nuances of the position are very important.

\subsubsection*{1) Queen against two rooks or three minor pieces}

\begin{quote}
\textit{``The queen is generally not as strong as two rooks or three pieces. Because two rooks can attack the same square twice, they are superior to the queen. But if the king of the player with the rooks is not in a safe position and if it is exposed to a lot of checks, the queen is stronger. Minor pieces must be well protected (by each other or by pawns), or else they will be captured by the queen.''} --- \textbf{S.~Tarrasch}
\end{quote}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/6-5.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 6-5}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Cousigne -- A.Yusupov}\\
  \textit{France 2002}\\[0.15cm]
  \textbf{1...Ree6!}\\[0.15cm]
  Normally such endings should be drawn by perpetual check or repetition of moves, but here the white pieces are unfavourably placed and White loses the queen. The threat is 2...Rh6+, 3...Reg6+ and then 4...Rf6.\\
  \textbf{2.~Qd5 Rh6+ 3.~Kg4 Reg6+ 4.~Kf4 Rh4+ 5.~Kf5 Rh5+\evalbb{} 6.~Kf4 Rxd5}\\
  \textbf{0--1}
\end{minipage}

\subsubsection*{2) Rook + minor piece + passed pawn vs queen}

A rook, minor piece and passed pawn on the 6th (3rd) rank are superior to the queen. The queen is stronger if there is play on both wings. But if play is concentrated on a single wing, a rook and a minor piece are often no worse than the queen.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/6-6.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 6-6}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{J.Nunn -- A.Yusupov}\\
  \textit{Linares 1988}\\[0.15cm]
  \textbf{1...Ng5!}\\
  Black wants to redeploy his knight (via f3 and e5 to g4) and attack the f2-pawn. The two black pieces hunt down the f-pawn and win it, allowing Black's pawns to advance.\\
  \textbf{2.~Kg3 Nf3 3.~Qe4 Ne5 4.~Qc2 Ng4 5.~f3 Ne5 6.~f4 Ng4 7.~Qd3 Nh6}\\
  Intending ...Kh7 and ...g6.\\
  \textbf{8.~Qd6+ Kh7 9.~Qd3 g6 10.~Qd7 Ng4 11.~Qa7 Kg7 12.~Qd4+ Nf6 13.~Qb2 Kh7 14.~Qb7 Nd5\evalbb{} 15.~Qa7 Nxf4 16.~Qd7 Ne6 17.~Qb7 Rf4 18.~Qb5 h4+ 19.~Kh3 g5 20.~Qb7?! Nf8! 21.~Qd5 Kh6 22.~Qd6+ Ng6 23.~Qd2 g4+ 24.~Kg2 Kh5 25.~Qd5+ f5 26.~Qd7 h3+ 27.~Kg1 g3! 28.~Qh7+ Kg5 29.~Qxh3 Nh4!}\\
  White resigned in view of 30.~Qxg3+ Rg4\evalbb.
\end{minipage}

\clearpage

\subsection*{Uneven Material Distribution: Minor Pieces \& Pawns}
\addcontentsline{toc}{subsection}{Uneven Material Distribution: Minor Pieces \& Pawns}

\subsubsection*{3) Three pawns against a minor piece}

In the middlegame, three pawns are normally weaker than a bishop or a knight, because the opponent has an extra piece for his attack. \textbf{Only connected central passed pawns or far advanced pawns are better than the piece.} In the endgame, the value of pawns generally increases, and so the three pawns are normally no worse than a minor piece.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/6-7.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 6-7}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{M.Petursson -- J.Nunn}\\
  \textit{Reykjavik 1990}\\[0.15cm]
  The correct plan here is an attack on the kingside.\\
  \textbf{1.~Qf2! Ra7}\\
  1...b5 The counterattack comes too late due to 2.~e5! fxe5 3.~Nxe5! bxc4 (no better is 3...Rxe5 4.~Rxe5 Qxe5 5.~Ne6! Bxe6 6.~Qf8\#) 4.~Nh5+ gxh5 5.~Qf7+\evalww.\\
  \textbf{2.~e5! fxe5 3.~Nxe5 Rae7}\\
  3...Rxe5 is bad on account of 4.~Rxe5 Qxe5 5.~Ne6+! Kh6 (5...Bxe6 6.~Qf8\#) 6.~Qf8+ Kh5 7.~Be2+ Qxe2 8.~Nf4+\evalww;\\
  If 3...Bg5, then 4.~Nf7! Rxf7 5.~Nh5+! Kh6 6.~Qxf7 Rxe1 7.~Rxe1 gxh5 8.~Bd3 Be3+ 9.~Rxe3 dxe3 10.~Qxh7+ Kg5 11.~Qg7+ Kh4 12.~g3+ Kh3 13.~Bf1\#.\\
  \textbf{4.~Nf7!\evalww{} Rxf7}\\
  4...Qc6 5.~Nxd8\evalww{} or 4...Qc7 5.~Nh5+ gxh5 6.~Qf6+\evalww.\\
  \textbf{5.~Rxe8}\\
  \textbf{1--0}
\end{minipage}

\subsubsection*{4) Two minor pieces against a rook and two pawns}

In the middlegame, two minor pieces are often stronger than a rook and two pawns. In the endgame, however, a rook and even a single passed pawn are sometimes better than the two pieces. If, for example, two minor pieces attack the f2- or f7-pawn in the opening, this pawn is sufficiently protected by castling short.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/6-8.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 6-8}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{V.Babula -- M.Kaminski}\\
  \textit{Lazne Bohdanec 1996}\\[0.15cm]
  \textbf{1.~Bc3}\\
  The black castled position is too open. White organizes a rapid attack.\\
  \textbf{1...f6}\\
  Other moves are no better:\\
  \textit{a)} 1...Rxe1 2.~Bxg7 Kxg7 (or if first 2...Rfe8 then 3.~Kf2!\evalww) 3.~Qc3+\evalww\\
  \textit{b)} 1...Qg6 2.~Bf5 Qc6 3.~Bh7\#\\
  \textbf{2.~Be6+ Kh8 3.~Qf5 c6 4.~Rd1 Re7 5.~Rd6! h5 6.~Bc4\evalww}\\
  Black cannot defend the f6-pawn.\\
  \textbf{1--0}
\end{minipage}

\begin{quote}
\textit{\textbf{Coach's Note:} In the complex struggle between asymmetric material distributions, pieces with high coordination always prevail over disjointed forces. Remember Tartakower's famous adage: ``The blunders are all there on the board, waiting to be made.'' Evaluate your pieces dynamically, preserve harmony, and look for tactical breakthroughs!}
\end{quote}

\clearpage
\section*{Book Exercises}
\addcontentsline{toc}{section}{Book Exercises}

\noindent
\exblock{build/diagrams/ex6-1.png}{Ex. 6-1}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex6-2.png}{Ex. 6-2}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex6-3.png}{Ex. 6-3}{\(\star\star\)}{\(\blacksquare\)}
\hfill
\exblock{build/diagrams/ex6-4.png}{Ex. 6-4}{\(\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex6-5.png}{Ex. 6-5}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex6-6.png}{Ex. 6-6}{\(\star\star\)}{\(\square\)}
\vspace*{\fill}
\clearpage
\noindent
\exblock{build/diagrams/ex6-7.png}{Ex. 6-7}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex6-8.png}{Ex. 6-8}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex6-9.png}{Ex. 6-9}{\(\star\)}{\(\blacksquare\)}
\hfill
\exblock{build/diagrams/ex6-10.png}{Ex. 6-10}{\(\star\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex6-11.png}{Ex. 6-11}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex6-12.png}{Ex. 6-12}{\(\star\)}{\(\square\)}

\clearpage
\section*{Lichess Exercises}
\addcontentsline{toc}{section}{Lichess Exercises}

\noindent
\exblockB{build/diagrams/lic-1.png}{Ex. L-1}{\(\star\)}{\(\blacksquare\)}
\hfill
\exblockB{build/diagrams/lic-2.png}{Ex. L-2}{\(\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblockB{build/diagrams/lic-3.png}{Ex. L-3}{\(\star\)}{\(\blacksquare\)}
\hfill
\exblockB{build/diagrams/lic-4.png}{Ex. L-4}{\(\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblockB{build/diagrams/lic-5.png}{Ex. L-5}{\(\star\)}{\(\blacksquare\)}
\hfill
\exblockB{build/diagrams/lic-6.png}{Ex. L-6}{\(\star\)}{\(\square\)}
\vspace*{\fill}
\clearpage
\noindent
\exblockB{build/diagrams/lic-7.png}{Ex. L-7}{\(\star\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lic-8.png}{Ex. L-8}{\(\star\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblockB{build/diagrams/lic-9.png}{Ex. L-9}{\(\star\star\)}{\(\blacksquare\)}
\hfill
\exblockB{build/diagrams/lic-10.png}{Ex. L-10}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblockB{build/diagrams/lic-11.png}{Ex. L-11}{\(\star\star\)}{\(\blacksquare\)}
\hfill
\exblockB{build/diagrams/lic-12.png}{Ex. L-12}{\(\star\star\)}{\(\blacksquare\)}
\vspace*{\fill}
\clearpage
\noindent
\exblockB{build/diagrams/lic-13.png}{Ex. L-13}{\(\star\star\star\)}{\(\blacksquare\)}
\hfill
\exblockB{build/diagrams/lic-14.png}{Ex. L-14}{\(\star\star\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblockB{build/diagrams/lic-15.png}{Ex. L-15}{\(\star\star\star\)}{\(\blacksquare\)}
\hfill
\exblockB{build/diagrams/lic-16.png}{Ex. L-16}{\(\star\star\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblockB{build/diagrams/lic-17.png}{Ex. L-17}{\(\star\star\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lic-18.png}{Ex. L-18}{\(\star\star\star\)}{\(\blacksquare\)}
\vspace*{\fill}
\clearpage
\noindent
\exblockB{build/diagrams/lic-19.png}{Ex. L-19}{\(\star\star\star\)}{\(\blacksquare\)}
\hfill
\exblockB{build/diagrams/lic-20.png}{Ex. L-20}{\(\star\star\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblockB{build/diagrams/lic-21.png}{Ex. L-21}{\(\star\star\star\)}{\(\blacksquare\)}
\hfill
\exblockB{build/diagrams/lic-22.png}{Ex. L-22}{\(\star\star\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblockB{build/diagrams/lic-23.png}{Ex. L-23}{\(\star\star\star\)}{\(\blacksquare\)}
\hfill
\exblockB{build/diagrams/lic-24.png}{Ex. L-24}{\(\star\star\star\)}{\(\square\)}

\clearpage
\section*{Solutions}
\addcontentsline{toc}{section}{Solutions}

\subsection*{Book Exercises}
\begin{description}[leftmargin=1.5em, labelindent=0pt, itemindent=-1.5em, itemsep=3pt, parsep=0pt]
  \item[Ex. 6-1 (p. 69):] \textit{Variation from S.Kindermann -- A.Yusupov, Bundesliga 1996:} Black has a material advantage and White must fight for a draw. \textbf{1.~Qxf5+!!} \textbf{1...Rxf5=} Stalemate! (2 points).

  \item[Ex. 6-2 (p. 69):] \textit{L.Portisch -- O.Panno, Madrid 1973:} \textbf{1.~Nxh6!} (An equally good way to play is 1.~b4 Nc6 2.~Nxh6!\evalww) \textbf{1...Kxh6 2.~Nxg5} (2 points). \textbf{2...Kg7} (2...Rff8 3.~Nxe6+\evalww{} or 2...fxg5 3.~Bxg5+\evalww) \textbf{3.~Nxf7} White has won a rook and two pawns for two knights. \textbf{3...Qxf7 4.~b4 Nb7 5.~Bf4\evalww{} a5 6.~bxa5 Ra8 7.~a4 bxa4 8.~Rxa4 Rxa5 9.~Rb4 Ra8 10.~Rb6 Nd8 11.~Qb1 Ra7 12.~Kg2 Rb7 13.~Rxb7 Nxb7 14.~Qb6 Qd7 15.~Qc7!\evalww} The exchange of queens leaves the knight marooned on b7. \textbf{1--0}.

  \item[Ex. 6-3 (p. 69):] \textit{J.Hodgson -- A.Yermolinsky, Hastings 1996:} \textbf{1...Ne5!} (2 points). 1...Ne7 2.~Rg2 Nd5 3.~Rag1 is not convincing. The text move is more precise than 1...Na5 (1 point), since White has fewer options. After 1...Ne5! White resigned. On 2.~dxe5 (2.~Rag1 loses to 2...Nxf3+ 3.~Kd1 Nxg1\evalbb, whereas if 2.~Rxf6 then 2...Nxf3+ 3.~Kd1 Qxc3\evalbb), there follows \textbf{2...Rd7+ 3.~Ke1 Qxc3+ 4.~Kf2 Rd2+ 5.~Kg3 Qxe5+ 6.~Qf4 Qxf4+ 7.~exf4 hxg6\evalbb}.

  \item[Ex. 6-4 (p. 69):] \textit{H.Kmoch -- Prinz, Amsterdam 1940:} \textbf{1.~Rxf7+!} (1 point). Black resigned. He loses in all variations: \textit{a)} 1...Rxf7 2.~Nxe6+\evalww; \textit{b)} 1...Kg8 2.~Nxe6\evalww; \textit{c)} 1...Kh6 2.~Rxh7+ Kxg5 3.~h4+ and now: \textit{c1)} 3...Kf6 4.~Rf1\#; \textit{c2)} 3...Kg4 4.~Be2+ Rf3 (or 4...Kg3 5.~Ne4\#) 5.~Bxf3+ Kf5 6.~Rf7+ Qf6 7.~g4\#; \textit{c3)} 3...Kf5 4.~Rf1+ Kg4 5.~Be2+ Rf3 6.~Bxf3+ Kf5 (6...Kg3 7.~Ne4\#) 7.~Be2\#.

  \item[Ex. 6-5 (p. 69):] \textit{J.Kling 1851:} \textbf{1.~Qe2!} (1 point). \textbf{1...h3} (1...Kg3 2.~Qg2\#) \textbf{2.~Kh2!\evalww} Black is in zugzwang!

  \item[Ex. 6-6 (p. 69):] \textit{E.Pogosiants 1964:} \textbf{1.~Nd7!} (1 point). The threat is mate! \textbf{1...Bxd3!} (1...Be8 2.~c3\#) \textbf{2.~c3+!} (1 point). White cannot take the bishop due to stalemate, but he can win the piece in another way! \textbf{2...Kc4} (Or 2...Ke4 3.~Nc5+\evalww) \textbf{3.~Ne5+\evalww}.

  \item[Ex. 6-7 (p. 70):] \textit{L.Kubbel 1935:} \textbf{1.~Qb2+} (1 point). \textbf{1...Ka6! 2.~Qb8!} (1 point). This is stronger than 2.~Qxh8?! Kxa7 3.~Qxh5 Qxd3 4.~Qa5+ Kb7 5.~Qb4+ Ka6 6.~Qxf4 c5\evaleq. \textbf{2...Rxb8 3.~axb8=N+!} And White wins the queen. \textbf{1--0}.

  \item[Ex. 6-8 (p. 70):] \textit{F.Bondarenko 1940:} \textbf{1.~Nd2!} (2 points). If 1.~Qc3+ Qc2 2.~Qe3+, then 2...Kb2\evaleq. Only a draw can be obtained after 1.~Qxb1+ Kxb1 2.~Nd2+ Kc2 3.~Nxb3 Kxb3, since Black quickly brings his king to f7: 4.~Kf2 Kc4 5.~Kf3 Kd5 6.~Kg4 Ke6 7.~Kxh4 Kf7\evaleq{} (see Chapter 4). The move 1.~Nd2! wins valuable tempi compared to this variation. \textbf{1...Qxa1 2.~Nxb3+ Kb1 3.~Nxa1 Kxa1 4.~Kg2!\evalww} (Another good move is 4.~Kf2\evalww). \textbf{4...Kb2 5.~Kf3 Kc3 6.~Kg4 Kd4 7.~Kxh4 Ke5 8.~Kg5 Ke6 9.~Kg6! Ke7 10.~Kg7! Ke6 11.~h4 Kf5 12.~h5 Kg5 13.~h6} \textbf{1--0}.

  \item[Ex. 6-9 (p. 70):] \textit{B.Gulko -- V.Kupreichik, Kislovodsk 1982:} \textbf{1...e4!\evalbb} (1 point). Black brings his knight into the attack via the e5-square. 1...Qh1+ 2.~Qf1\evalbb{} would not be so strong. \textbf{2.~Ke2} (If 2.~Qc5, then 2...Ne5! 3.~Qxe5 Qh1+\evalbb) \textbf{2...Qh5+ 3.~Ke1 Ne5 4.~Qc7 Nd3+} \textbf{0--1}.

  \item[Ex. 6-10 (p. 70):] \textit{L.Ljubojevic -- A.Yusupov, Tilburg 1987:} \textbf{1...Qe5+\evalbb} (2 points). Black intends 2...c5 to exploit the pin on the d4-knight and win a piece. White resigned in view of 2.~Kd3 c5 3.~N2f3 Qd6\evalbb{} pinning the knight.

  \item[Ex. 6-11 (p. 70):] \textit{Variation from P.Svidler -- V.Anand, Dos Hermanas 1999:} \textbf{1.~h7 Kg7} (Or 1...Nd5+ 2.~Kd6 Kg7 3.~Kxd5 Kxh7 4.~Ke6\evalww) \textbf{2.~f6+!\evalww} (1 point).

  \item[Ex. 6-12 (p. 70):] \textit{A.Yusupov -- D.Shapiro, World Open, Philadelphia 2002:} The far advanced pawns decide the game. \textbf{1.~c6!} (1 point). \textbf{1...dxc6} (1...Ra6 loses after 2.~Nb4 Ra5 3.~cxd7\evalww) \textbf{2.~d7\evalww{} cxd5 3.~d8=Q Rc4+ 4.~Kd3 Re4} (If 4...Rxf4, then 5.~Qc7+\evalww) \textbf{5.~h5!?} (This is even better than 5.~Qxd5 h5 6.~Qb7+ Kh6 7.~Qxa7\evalww; Black cannot construct a fortress) \textbf{5...gxh5 6.~Qxd5 Kg6 7.~Qg8+ Kf6 8.~g3 a5} (Or 8...h4 9.~gxh4 Rxf4 10.~Qf8+ Ke6 11.~Qxh6+\evalww) \textbf{9.~Qh7!\evalww} Both of Black's h-pawns drop. \textbf{1--0}.
\end{description}

\vspace{0.3cm}
\textit{\textbf{Scoring:} Maximum number of points is \textbf{19}: 16 points and above $\rightarrow$ \textbf{Excellent}; 13 points and above $\rightarrow$ \textbf{Good}; 9 points $\rightarrow$ \textbf{Pass mark}.}

\vspace{0.4cm}
\subsection*{Lichess Exercises}
\begin{description}[leftmargin=1.5em, labelindent=0pt, itemindent=-1.5em, itemsep=2pt, parsep=0pt]
'''

for idx, p in enumerate(lichess, 1):
    tex_content += f"  \\item[Ex. L-{idx}:] {p['solution_san']}\n"

tex_content += r'''\end{description}

\end{document}
'''

out_path = 'chapters/yusupov_fundamentals_1/Chapter06_The_value_of_the_pieces/Chapter06_The_value_of_the_pieces.tex'
os.makedirs(os.path.dirname(out_path), exist_ok=True)
with open(out_path, 'w', encoding='utf-8') as f:
    f.write(tex_content)

print(f"Generated {out_path} successfully!")
