import json
import os

def generate_tex():
    tex_path = "chapters/yusupov_fundamentals_1/Chapter14_Open_files_and_outposts/Chapter14_Open_files_and_outposts.tex"

    with open("chapters/yusupov_fundamentals_1/Chapter14_Open_files_and_outposts/lichess_exercises.json", "r", encoding="utf-8") as f:
        lichess_puzzles = json.load(f)

    content = r"""\documentclass[12pt,twoside]{article}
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
    {\Huge \textbf{Chapter 14: Open Files and Outposts}\par}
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

\section*{Chapter 14: Open Files and Outposts}
\addcontentsline{toc}{section}{Open Files and Outposts}

The open file is an important strategic element. The major pieces need an open file to get into the game. It is very important to control an open file. Often the struggle for a single open file decides the strategic battle.

\textbf{Why should you occupy an open file?}

\textbf{In order to invade the 7th (2nd) or 8th (1st) rank!} From there, the rook or queen can either attack the opposing king or attack the unprotected pawns from the side.

The pawns are especially susceptible to attacks from the side, because they cannot protect one another. In addition, there are many different points of attack on the back rank.

In the struggle for the open file, the following elements are used:
\begin{enumerate}
  \item Doubling rooks
  \item Outposts
  \item Controlling the entry square on the 7th (2nd) or 8th (1st) rank
\end{enumerate}

In the following example, we can see these elements in praxis in an instructive game between two amateurs.

\subsection*{The Struggle for the Open File}
\addcontentsline{toc}{subsection}{The Struggle for the Open File}

\textbf{A. Hellinger -- C. Mischke}\\
\textit{Bad Wiessee 1999}\\[0.15cm]
\textbf{1.~d4 Nf6 2.~Nf3 e6 3.~Bg5 d5 4.~e3 b6 5.~Nbd2 Bb7 6.~Ne5 Be7 7.~Bd3 Nfd7!?}\\
If 7...Nbd7, then 8.~Bb5 0-0 (8...a6 9.~Bxf6 axb5 10.~Bxg7 Rg8 11.~Nxd7 Qxd7 12.~Be5 Rxg2 13.~Bg3$\pm$) 9.~Nc6$\pm$. After 7...0-0 comes 8.~Bxf6 Bxf6 9.~f4$\pm$.\\
\textbf{8.~Bf4!?$\pm$ Bd6?!}\\
In the opening, it is usually not good to move the same piece twice. 8...Nc6!? was preferable.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/14-1.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 14-1}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{9.~Ndf3?!}\\
  White should bring his strongest piece into the game. It is better to play either 9.~Qh5!? g6 10.~Qh6$\pm$ or 9.~Qg4, intending to meet 9...0-0 with 10.~Bh6 Qf6 11.~Nxd7 Qxd7 12.~Bg5+-.\\
  \textbf{9...f6 10.~Nxd7 Qxd7}\\
  10...Bxd7 11.~Bxd6 cxd6$\pm$ would not be bad either.\\
  \textbf{11.~0-0 Bxf4}\\
  11...Nc6!?\\
  \textbf{12.~exf4 0-0 13.~c3 Qd6}\\
  Black should play 13...Ba6! 14.~Bxa6 Nxa6 15.~Re1 c6=.\\
  \textbf{14.~g3 Nd7 15.~Qc2 h6}\\
  This weakens the white squares near the king. Better would be 15...f5!?$\pm$.\\
  \textbf{16.~Rfe1 Rfe8}
\end{minipage}

\begin{quote}
\textit{\textbf{Coach's Note:} When evaluating an outpost or an open file, always assess which major piece will lead the invasion. Doubling rooks behind a well-protected outpost square prevents the opponent from contesting the file without conceding serious positional concessions.}
\end{quote}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/14-2.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 14-2}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{17.~Re3}\\
  White prepares to \textbf{double his rooks} on the semi-open e-file, in order to create pressure against the e6-pawn.\\
  \textbf{17...e5}\\
  Black looks for counterplay in the centre. This strategy may be praiseworthy, but here it fails, as a result of the weaknesses in the castled position. Better was 17...Nf8$\pm$.\\
  \textbf{18.~Bh7+ Kh8 19.~Rae1?!}\\
  The correct continuation was 19.~Bg6! Re7 20.~Nh4$\pm$, threatening Nf5.\\
  \textbf{19...e4 20.~Bg6 Red8 21.~Nh4 Nf8 22.~f5}\\
  If 22.~f3!?, then 22...Nxg6 23.~Nxg6+ Kh7=.\\
  \textbf{22...Bc6?!}\\
  Intending ...Be8, but Black underestimates the next move. He should first look for active counterplay. The correct idea was 22...c5!?$\leftrightarrows$, to prepare to open the c-file.
\end{minipage}

\subsection*{Outposts \& Invasion of the 7th Rank}
\addcontentsline{toc}{subsection}{Outposts \& Invasion of the 7th Rank}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/14-3.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 14-3}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{23.~f3!$\pm$}\\
  White opens the e-file. His pieces are ready to exploit this file and invade his opponent's camp.\\
  \textbf{23...exf3 24.~Qf2! Nh7}\\
  Black attempts to trade knights or challenge the g6 bishop, but White seizes immediate command over the entry squares.\\
  \textbf{25.~Bxh7!}\\
  A very strong move. White exchanges his strong bishop, which \textbf{controlled the entry square e8}. But the black knight could have become very active on g5. In addition, White can now use the g6-square for his knight.\\
  25.~Re6? would run into the surprising 25...Ng5!!, when 26.~Rxd6 loses to 26...Nh3+ 27.~Kf1 Bb5+.\\
  \textbf{25...Kxh7 26.~Qxf3?!}
\end{minipage}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/14-4.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 14-4}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{26.~Qxf3?!}\\
  Here White should \textbf{use his outpost} on the e-file. Better was 26.~Re6! Qd7 27.~Re7 Qc8, and only now 28.~Qxf3. e.g. 28...Rg8 29.~Qh5 Be8 30.~Ng6$\pm$.\\
  \textbf{26...Re8}\\
  The correct idea. Black wants to \textbf{exchange rooks} and thus reduce the importance of the open file.\\
  \textbf{27.~Qh5?!}\\
  Here too, the correct strategy was to \textbf{occupy the outpost square}. After 27.~Re6 Rxe6 28.~fxe6$\pm$ White obtains a strong passed pawn.\\
  \textbf{27...Rxe3?}\\
  Nor does Black make use of his \textbf{outpost} -- the e4-square. After 27...Re4! he could take the sting out of the white initiative on the e-file.\\
  \textbf{28.~Rxe3 Qd7}
\end{minipage}

\begin{quote}
\textit{\textbf{Coach's Note:} Notice the tactical interplay around outposts: an outpost on an open file is not only a stationary parking spot; it serves as a springboard for decisive infiltration into the enemy camp. If the opponent trades rooks on your outpost square, you often recapture with a pawn, establishing a protected passed pawn deep in enemy territory!}
\end{quote}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/14-5.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 14-5}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{28...Qd7}\\
  Black is preparing to further \textbf{simplify the position} with ...Re8.\\
  \textbf{29.~Qe2?}\\
  Simply doubling does not achieve anything. White should be using tactical means to prepare \textbf{his invasion of the 7th rank}.\\
  The correct idea is 29.~Ng6! Re8 30.~Re7! Qd8 (30...Rxe7 loses the queen to 31.~Nf8+) 31.~Nf8+! Rxf8 32.~Qg6+ and 33.~Qxg7\#.\\
  \textbf{29...Re8 30.~Kf2?!}\\
  Scorning the last chance to exploit the \textbf{e6-outpost} with 30.~Re6!?\\
  \textbf{30...Rxe3 31.~Qxe3 Qe8}\\
  General exchanges on the open file lead to a level endgame.\\
  \textbf{32.~Qxe8=}\\
  \textbf{\(\frac{1}{2}\)--\(\frac{1}{2}\)}
\end{minipage}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/14-6.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 14-6}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Critical Turning Point (Diagram 14-6)}\\[0.15cm]
  In Diagram 14-6, White stood on the brink of decisive victory with 29.~Ng6!\\
  By missing the tactical infiltration 30.~Re7! Qd8 31.~Nf8+!, White permitted Black to trade off the remaining heavy pieces.\\
  \textit{Strategic Lesson:} An open file only yields an advantage if you can convert file control into 7th- or 8th-rank invasion!
\end{minipage}

\subsection*{Invasion of the 2nd Rank: Capablanca's Masterpiece}
\addcontentsline{toc}{subsection}{Invasion of the 2nd Rank: Capablanca's Masterpiece}

Let us study a classic game, featuring two grandmasters from bygone days, in which we shall see the exploitation of an open file with an invasion of the 2nd rank, where the doubled rooks will be very impressive!

\textbf{A. Nimzowitsch -- J. Capablanca}\\
\textit{New York 1927}\\[0.15cm]
Black is well placed and in control of both open files. But he still has to prepare the invasion of the 2nd rank.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/14-7.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 14-7}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{1...Qa2}\\
  A clever move, which also takes aim at the a3-pawn. If 1...Rd2, then 2.~Qf3.\\
  \textbf{2.~Ra1}\\
  After 2.~Qf3 there follows 2...Rc2 and White has problems with the a3-pawn.\\
  \textbf{2...Qb3}\\
  There is already the threat of ...Rc2.\\
  \textbf{3.~Bd4 Rc2 4.~Qa6}\\
  White tries to counterattack on the queenside, but Capablanca unleashes a powerful pawn strike that clears the way for his second rook!
\end{minipage}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/14-8.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 14-8}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{4...e5!}\\
  The second rook will also find its way on to the second rank.\\
  \textbf{5.~Bxe5 Rdd2 6.~Qb7}\\
  A thematic variation would be 6.~Rf1 Qxe3!! 7.~Bf4 Rxf2!! 8.~Bxe3 Rxg2+ 9.~Kh1 Rxh2+ 10.~Kg1 Rcg2\#.\\
  \textbf{6...Rxf2 7.~g4}\\
  White's castled position is weakened and he cannot stand up to the coordinated attack of Black's major pieces.\\
  \textbf{7...Qe6! 8.~Bg3}
\end{minipage}

\begin{quote}
\textit{\textbf{Coach's Note:} Doubled rooks on the second (or seventh) rank are famously known as ``pigs on the seventh'' because they devour everything in their path! Notice how Capablanca coordinated his queen and rooks: once both rooks invaded the second rank, Nimzowitsch's castled king was completely helpless against mating nets.}
\end{quote}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/14-9.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 14-9}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{8...Rxh2!}\\
  White was hoping for 8...Qxg4 9.~Rf1, but Capablanca finds a much better solution.\\
  \textbf{9.~Qf3}\\
  If 9.~Bxh2, then 9...Qxg4+ 10.~Kh1 Qh3-+ and White has no defence against the threats of mate.\\
  \textbf{9...Rhg2+ 10.~Qxg2}\\
  The only move, but one which concedes Black a decisive advantage in material.\\
  10.~Kf1 loses after 10...Qc4+-+. 10.~Kh1 after 10...Qh6+-+.\\
  \textbf{10...Rxg2+ 11.~Kxg2 Qxg4 12.~Rad1 h5!}\\
  White's king position is too open. Black can exploit this.\\
  \textbf{13.~Rd4 Qg5 14.~Kh2 a5!?}\\
  Played to bring the bishop on f8 into the game.\\
  \textbf{15.~Re2 axb4 16.~axb4 Be7 17.~Re4 Bf6 18.~Rf2 Qd5 19.~Re8+ Kh7}\\
  White cannot do much against the threatened attack by ...h5--h4. Nor can the b4-pawn be defended. White resigned.\\
  \textbf{0--1}
\end{minipage}

\clearpage

\section*{Book Exercises}
\addcontentsline{toc}{section}{Book Exercises}

\noindent
\exblock{build/diagrams/ex14-1.png}{Ex. 14-1}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex14-2.png}{Ex. 14-2}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex14-3.png}{Ex. 14-3}{\(\star\star\)}{\(\blacksquare\)}
\hfill
\exblock{build/diagrams/ex14-4.png}{Ex. 14-4}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex14-5.png}{Ex. 14-5}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex14-6.png}{Ex. 14-6}{\(\star\)}{\(\square\)}
\vspace*{\fill}
\clearpage
\noindent
\exblock{build/diagrams/ex14-7.png}{Ex. 14-7}{\(\star\)}{\(\blacksquare\)}
\hfill
\exblock{build/diagrams/ex14-8.png}{Ex. 14-8}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex14-9.png}{Ex. 14-9}{\(\star\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex14-10.png}{Ex. 14-10}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex14-11.png}{Ex. 14-11}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex14-12.png}{Ex. 14-12}{\(\star\)}{\(\square\)}

\clearpage
\section*{Lichess Exercises}
\addcontentsline{toc}{section}{Lichess Exercises}

\noindent
\exblockB{build/diagrams/lichess_01.png}{Ex. L-1}{\(\star\)}{\(\blacksquare\)}
\hfill
\exblockB{build/diagrams/lichess_02.png}{Ex. L-2}{\(\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblockB{build/diagrams/lichess_03.png}{Ex. L-3}{\(\star\)}{\(\blacksquare\)}
\hfill
\exblockB{build/diagrams/lichess_04.png}{Ex. L-4}{\(\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblockB{build/diagrams/lichess_05.png}{Ex. L-5}{\(\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lichess_06.png}{Ex. L-6}{\(\star\)}{\(\blacksquare\)}
\vspace*{\fill}
\clearpage
\noindent
\exblockB{build/diagrams/lichess_07.png}{Ex. L-7}{\(\star\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lichess_08.png}{Ex. L-8}{\(\star\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblockB{build/diagrams/lichess_09.png}{Ex. L-9}{\(\star\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lichess_10.png}{Ex. L-10}{\(\star\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblockB{build/diagrams/lichess_11.png}{Ex. L-11}{\(\star\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lichess_12.png}{Ex. L-12}{\(\star\star\)}{\(\square\)}
\vspace*{\fill}
\clearpage
\noindent
\exblockB{build/diagrams/lichess_13.png}{Ex. L-13}{\(\star\star\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lichess_14.png}{Ex. L-14}{\(\star\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblockB{build/diagrams/lichess_15.png}{Ex. L-15}{\(\star\star\star\)}{\(\blacksquare\)}
\hfill
\exblockB{build/diagrams/lichess_16.png}{Ex. L-16}{\(\star\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblockB{build/diagrams/lichess_17.png}{Ex. L-17}{\(\star\star\star\)}{\(\blacksquare\)}
\hfill
\exblockB{build/diagrams/lichess_18.png}{Ex. L-18}{\(\star\star\star\)}{\(\square\)}
\vspace*{\fill}
\clearpage
\noindent
\exblockB{build/diagrams/lichess_19.png}{Ex. L-19}{\(\star\star\star\)}{\(\blacksquare\)}
\hfill
\exblockB{build/diagrams/lichess_20.png}{Ex. L-20}{\(\star\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblockB{build/diagrams/lichess_21.png}{Ex. L-21}{\(\star\star\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lichess_22.png}{Ex. L-22}{\(\star\star\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblockB{build/diagrams/lichess_23.png}{Ex. L-23}{\(\star\star\star\)}{\(\blacksquare\)}
\hfill
\exblockB{build/diagrams/lichess_24.png}{Ex. L-24}{\(\star\star\star\)}{\(\square\)}

\clearpage
\section*{Solutions}
\addcontentsline{toc}{section}{Solutions}

\subsection*{Book Exercises}
\begin{description}[leftmargin=1.5em, labelindent=0pt, itemindent=-1.5em]
  \item[Ex. 14-1 (p. 143):] \textit{M. Taimanov -- Y. Averbakh, Z\"urich 1953:} \textbf{1.~Rd6!} (1 point). Occupying the outpost. \textbf{1...Bb7} (If 1...Rxd6 2.~exd6 f6, then 3.~Ra7+-.) \textbf{2.~Rad1} (Also possible are 2.~h4!? and 2.~e4!?.) \textbf{2...Rxd6} (If 2...Rc8, then White plays 3.~e4, with various ideas: Rd1--d3--h3, Bc1--g5 and f4--f5.) \textbf{3.~exd6}. White has a dangerous attack and a strong passed pawn on d6.

  \item[Ex. 14-2 (p. 143):] \textit{M. Taimanov -- E. Geller, Z\"urich 1953:} \textbf{1.~Re3!?$\pm$} (2 points). A thematic move, preparing to double on the b-file. For the moves 1.~Nc3, 1.~Ne3, 1.~Nf2, 1.~Bg2 or 1.~a5 you only get 1 point. \textbf{1...Nh7 2.~Reb3 Bd7 3.~Qa5 Qc8 4.~Nf2 Bd8 5.~Qc3 Ba4 6.~R3b2} (If 6.~Rb7, then 6...Re7.) \textbf{6...Nd7 7.~h4 Ra7 8.~Bh3 Qc7 9.~Ng5 Nxg5 10.~Bxg5 Bxg5 11.~hxg5 Kg7 12.~Qf3!+-} White plans Kg2, Bxd7, Qf6$\dagger$ and Rh1. \textbf{12...Qd8}. See Ex. 14-8.

  \item[Ex. 14-3 (p. 143):] \textit{G. Stahlberg -- M. Taimanov, Z\"urich 1953:} \textbf{1...Rc6!} (2 points). Doubling rooks. 1...Rc7! is equally good. \textbf{2.~Bxa6 Qxa6 3.~Nf3 Rfc8 4.~Qb3 Ne4 5.~Nd2 Rc2!\evalmp}.

  \item[Ex. 14-4 (p. 143):] \textit{M. Botvinnik -- N. Sorokin, USSR Ch, Moscow 1931:} \textbf{1.~Rd2!} (2 points). 1.~Rd4 is not so precise (1 point), because the rook on d4 can be attacked. \textbf{1...Nb6 2.~Rad1 Qc5} (2...Bd7 3.~Ne5 Nf6 4.~a5 Nxc4 [4...Nbd5!?] 5.~Rxd7 Nxd7 6.~Rxd7 Qb4 7.~Nxc4$\pm$ M. Botvinnik; 2...e5 3.~Rd6!?$\pm$ or 2...Qb4 3.~Rd4$\pm$.) \textbf{3.~Ba2$\pm$}. 5...Rxc1 would not be so strong: 6.~Raxc1 Nxd2 7.~Rxc8$\dagger$ Qxc8 8.~Qd1 Ne4 9.~Qc1 with counterplay.

  \item[Ex. 14-5 (p. 143):] \textit{A. Karpov -- S. Gligoric, San Antonio 1972:} \textbf{1.~Rh2!} (2 points). White prepares to double. The active move 1.~g6 is not bad (1 point). Nor is the consolidating move 1.~Kg2 (also 1 point). The deeper meaning behind A. Karpov's move does not become clear until move 5. \textbf{1...Qe7?} Black intends 2.~Qh1 Qf8. However, 1...a5 was better. \textbf{2.~Nb3 Bc7 3.~Kf3} ($\times$c5) \textbf{3...Nd7 4.~a3!} Suddenly Karpov opens another file on the queenside. \textbf{4...bxa3 5.~Ra2!$\rightarrow$h4 6.~Rxa3 Rh4 7.~Rba1} ($\Delta$a5) \textbf{7...Bb8} (Better is 7...f6.) \textbf{8.~Qe1! Rxg4 9.~Kxg4 Bc8 10.~Qa5$\dagger$} Black resigned in view of 10...Bb6 11.~Nxc5 Nxc5 12.~Rxb6 axb6 13.~Rxb6$\dagger$ Nxb6 14.~c5+-.

  \item[Ex. 14-6 (p. 143):] \textit{A. Yusupov -- E. Rozentalis, Bundesliga 1995:} \textbf{1.~Rd7!$\pm$} (1 point). The invasion of the 7th rank also limits the mobility of the knight on e8. \textbf{1...Rc7} (1...Nc7? is bad, due to 2.~bxa5 bxa5 3.~Rxa5. After 1...Rb8!? White does not play 2.~bxa5 bxa5 3.~Rxa5 Rxb2 4.~Ra8, on account of 4...Kf8 5.~Rdd8 g6=, but rather 2.~Ke2!? axb4 3.~Rd4!$\pm$.) \textbf{2.~Rad1!$\pm$}.

  \item[Ex. 14-7 (p. 144):] \textit{C. Lutz -- A. Yusupov, Munich 1992:} \textbf{1...Re8!} (1 point). The rook should occupy the open file. \textbf{2.~Qd2 Qe5} Doubling on the open e-file. \textbf{3.~Qf4 Qc3\evalmp}.

  \item[Ex. 14-8 (p. 144):] \textit{M. Taimanov -- E. Geller, Z\"urich 1953:} \textbf{1.~Rb7!} (2 points). Invading the 7th rank. 1.~Bxd7 (1 point) is not so strong, in view of 1...Rxd7 2.~Rb8 Qxb8 3.~Rxb8 Rxb8 4.~Qf6$\dagger$ Kh7=. \textbf{1...Rxb7 2.~Rxb7 Kg8} (The threat was 3.~Bxd7 Bxd7 4.~Qf6$\dagger$+-) \textbf{3.~Bxd7 Bxd7 4.~Ng4! Qxg5} (If 4...Re7, then 5.~Nf6$\dagger$ Kg7 6.~Qh1+- while 4...Bxg4 loses at once to 5.~Qxf7$\dagger$+-) \textbf{5.~Rxd7 f5 6.~exf5 Rb8+- 1--0}.

  \item[Ex. 14-9 (p. 144):] \textit{A. Karpov -- W. Unzicker, Nice Olympiad 1974:} \textbf{1.~Ba7!} (3 points). Only 1 point for 1.~Qb2, since in this case White cannot win the struggle for the open a-file, but has to exchange the rooks. Karpov's play illustrates a very important procedure: doubling rooks behind a piece which is placed in front of them, thus taking control of the a-file. \textbf{1...Ne8 2.~Bc2 Nc7 3.~Rea1$\pm$}.

  \item[Ex. 14-10 (p. 144):] \textit{E. Geller -- V. Simagin, USSR Ch, Moscow 1951:} \textbf{1.~Ba6!} (2 points). Controlling the entry square c8. Another move which would not be bad is 1.~Rxc8!? Qxc8 2.~Rc1$\pm$ (1 point). \textbf{1...Bxa6 2.~Qxa6 Rxc1 3.~Rxc1 Qa8 4.~Bd6 Rd8 5.~e5 Bg7 6.~Rc7!+-} Invading the 7th rank. \textbf{6...Qe4 7.~Nd2 Qe1$\dagger$} (For 7...Qxd4, see Ex. 14-11.) \textbf{8.~Nf1 Nf8 9.~Qxa7 Bh6 10.~Rxf7 Qb1 11.~Qe7 Rc8 12.~Rxh7 Nxh7 13.~Qxe6$\dagger$ Kg7 14.~Qd7$\dagger$ Kg8 15.~Qxc8$\dagger$ Kg7 16.~Qc7$\dagger$ Kg8 17.~e6 1--0}.

  \item[Ex. 14-11 (p. 144):] \textit{Variation from E. Geller -- V. Simagin, USSR Ch, Moscow 1951:} \textbf{1.~Rxd7!+-} (1 point).

  \item[Ex. 14-12 (p. 144):] \textit{T. Petrosian -- H. Pilnik, Amsterdam 1956:} \textbf{1.~Rc6!} (1 point). Occupying the outpost. \textbf{1...Qd8} (Or 1...Rxc6 2.~bxc6, intending Ba6--b7 and then a5$\pm$, with an attack on the queenside.) \textbf{2.~Rac1 Nf6 3.~Bf1! Rcb8} (If 3...Nd7, then 4.~Bh3! Rxc6 5.~dxc6 Nc5 6.~Nd5, threatening 7.~c7$\pm$.) \textbf{4.~Bh3 a6 5.~Re1!} (So that the e4-pawn will be defended after the planned 6.~Nc4. If 5.~f3, then 5...axb5 6.~axb5 h4$\leftrightarrows$ -- T. Petrosian.) \textbf{5...axb5 6.~axb5 Nh7 7.~Nc4$\pm$ (Xb6) 7...Ra2 8.~Bg2 Qf6 9.~Rf1 Ng5 10.~Qb3 Rba8 11.~Rxb6 Ra1 12.~Rc6 R8a2 13.~Qe3+-}.
\end{description}

\textit{\textbf{Scoring:} Maximum number of points is \textbf{20}: 17 points and above $\rightarrow$ \textbf{Excellent}; 14 points and above $\rightarrow$ \textbf{Good}; 10 points $\rightarrow$ \textbf{Pass mark}.}

\vspace{0.4cm}
\subsection*{Lichess Exercises}
\begin{description}[leftmargin=1.5em, labelindent=0pt, itemindent=-1.5em]
"""

    for idx, p in enumerate(lichess_puzzles, 1):
        content += f"  \\item[Ex. L-{idx}:] {p['solution_san']}\n"

    content += r"""\end{description}

\end{document}
"""

    with open(tex_path, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"LaTeX file written to {tex_path}.")

if __name__ == "__main__":
    generate_tex()
