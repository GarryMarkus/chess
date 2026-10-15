import json
import os

with open('chapters/yusupov_fundamentals_1/Chapter07_The_discovered_attack/lichess_exercises.json', 'r', encoding='utf-8') as f:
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
    {\Huge \textbf{Chapter 7: The Discovered Attack}\par}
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

\section*{Chapter 7: The Discovered Attack}
\addcontentsline{toc}{section}{The Discovered Attack}

In this lesson we shall study one of the most effective and pervasive tactical motifs in chess: the \textbf{discovered attack}. Understanding and recognizing discovered attacks will dramatically enhance your tactical alertness, enabling you to deliver surprise tactical strikes and avoid unexpected pitfalls.

\subsection*{The Discovered Attack}
\addcontentsline{toc}{subsection}{The Discovered Attack}

\textbf{If, by moving away, a piece opens up a line of attack (file, rank or diagonal) for a friendly piece lying behind it, this is called a discovered attack.}

The discovered attack is extraordinarily dangerous because the moving piece and the unmasked piece can create two distinct, independent threats at the same time. The moving piece can leap to a square where it creates an immediate threat of its own, while the piece behind it attacks another target.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/7-1.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 7-1}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 1}\\
  \textit{French Defence Trap}\\[0.15cm]
  \textbf{1.~e4 e6 2.~d4 d5 3.~e5 c5 4.~c3 Nc6 5.~Bb5?! Bd7 6.~Nf3?}\\[0.15cm]
  \textbf{6...Nxe5!}\\[0.15cm]
  This typical discovered attack can easily be overlooked. By jumping to e5, the knight unmasks the bishop on d7 against White's bishop on b5, while simultaneously attacking the bishop itself! Black wins a pawn. For example:\\
  \textbf{7.~Bxd7+ Nxd7\evalbb}\\
  Or \textbf{7.~Nxe5 Bxb5\evalbb}.
\end{minipage}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/7-2.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 7-2}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Karff -- Graf-Stivenson}\\
  \textit{Moscow 1955}\\[0.15cm]
  \textbf{1.~d4 d5 2.~c4 e6 3.~Nc3 Nf6 4.~Bg5 c6 5.~Nf3 Nbd7 6.~e3 Qa5 7.~Qc2?!}\\[0.15cm]
  Either 7.~cxd5 or 7.~Nd2 is better.\\[0.15cm]
  \textbf{7...Ne4 8.~Bd3??}\\[0.15cm]
  8.~cxd5 Bb4!\evalmp{} was required.\\[0.15cm]
  \textbf{8...Nxg5 9.~Nxg5 dxc4!}\\[0.15cm]
  This discovered attack unmasks the black queen along the fifth rank to strike the knight on g5, while simultaneously attacking the bishop on d3 with the pawn.\\
  \textbf{10.~Bxc4 Qxg5\evalbb}\\
  White has lost a piece.
\end{minipage}

\begin{quote}
\textit{\textbf{Coach's Note:} Notice the devastating geometry of a discovered attack: the moving piece creates a threat (such as capturing on c4 in Diagram 7-2), while simultaneously uncovering an open line of fire for a major piece behind it (the queen along the 5th rank). When an opponent has undefended pieces, always look for latent battery alignments!}
\end{quote}

\subsection*{Discovered Check}
\addcontentsline{toc}{subsection}{Discovered Check}

A particularly effective form of this tactic is the \textbf{discovered attack with check} (or \textbf{discovered check}). The piece which moves away frequently wins material on the next move, because the opponent must first react to the check!

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/7-3.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 7-3}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Milner-Barry Gambit}\\
  \textit{Opening Trap}\\[0.15cm]
  \textbf{1.~e4 e6 2.~d4 d5 3.~e5 c5 4.~c3 Nc6 5.~Nf3 Qb6 6.~Bd3 cxd4 7.~cxd4}\\[0.15cm]
  \textbf{7...Nxd4??}\\[0.15cm]
  A typical mistake: Black overlooks a discovered attack with check. 7...Bd7 is correct, after which ...Nxd4 is genuinely threatened (8.~O-O leads to the Milner-Barry Gambit).\\[0.15cm]
  \textbf{8.~Nxd4 Qxd4? 9.~Bb5+!\evalww}\\[0.15cm]
  The bishop checks the king while unmasking White's queen against Black's unprotected queen on d4. White wins the queen!
\end{minipage}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/7-4.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 7-4}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{T.Ghitescu -- R.Fischer}\\
  \textit{Leipzig Olympiad 1960}\\[0.15cm]
  \textbf{1.~d4 Nf6 2.~c4 e6 3.~Nc3 Bb4 4.~e3 O-O 5.~Bd3 d5 6.~Nf3 Nc6 7.~O-O dxc4 8.~Bxc4 Bd6 9.~Bb5 e5 10.~Bxc6 exd4! 11.~exd4 bxc6 12.~Bg5 Re8 13.~Qd3 c5!}\\[0.15cm]
  \textbf{14.~dxc5??}\\[0.15cm]
  Even an experienced grandmaster can sometimes commit a beginner's mistake!\\[0.15cm]
  \textbf{14...Bxh2+!\evalbb}\\[0.15cm]
  Another typical discovered attack with check. The bishop delivers check on h2 while uncovering the black queen on d8 against White's queen on d3. White resigned immediately (0--1).
\end{minipage}

\begin{quote}
\textit{\textbf{Coach's Note:} Discovered check gives the attacker decisive tempo! In both Diagram 7-3 and Diagram 7-4, the defending side had an unprotected queen on the d-file. The attacker moved an intervening bishop with check, leaving the opponent completely helpless to save the queen.}
\end{quote}

\subsection*{Decoy Tactics \& Winning the Queen}
\addcontentsline{toc}{subsection}{Decoy Tactics \& Winning the Queen}

A discovered attack can often be set up through a preparatory tactical sacrifice. Decoying an enemy piece onto an open line or deflecting a guard frequently transforms an ordinary position into a decisive discovered strike.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/7-5.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 7-5}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{J.Zukertort -- J.Blackburne}\\
  \textit{London 1883}\\[0.15cm]
  \textbf{1.~Bg7+!}\\[0.15cm]
  This discovered attack wins White the queen and crowns one of the greatest games in chess history.\\[0.15cm]
  \textbf{1...Kg8}\\[0.15cm]
  If 1...Qxg7, then 2.~Qe8\# is an important mate. And after 1...Kxg7 White simply plays 2.~Qxe7+\evalww.\\[0.15cm]
  \textbf{2.~Qxe7\evalww}\\[0.15cm]
  Black resigned (1--0).
\end{minipage}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/7-6.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 7-6}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{S.Reshevsky -- R.Byrne}\\
  \textit{USA Ch, Chicago 1973}\\[0.15cm]
  \textbf{1...Qxg2+!!}\\[0.15cm]
  Black prepares a decisive discovered attack through a brilliant queen sacrifice!\\[0.15cm]
  Note that 1...Bxe5? would be bad on account of 2.~Qxe5+! Rg7 3.~Rg3\evalww.\\[0.15cm]
  \textbf{2.~Kxg2 Bxe5+!\evalbb}\\[0.15cm]
  The bishop checks the king on g2 while unmasking the black rook on g8 against White's queen on d6. Black regains the queen with interest! White resigned (0--1).
\end{minipage}

\begin{quote}
\textit{\textbf{Coach's Note:} When you have a powerful discovered attack lined up, do not hesitate to look for dramatic sacrifices that drag the opponent's pieces into the line of fire. In Byrne's famous win against Reshevsky (Diagram 7-6), the queen sacrifice 1...Qxg2+!! lured the white king into the exact square where 2...Bxe5+ could deliver check and win the white queen.}
\end{quote}

\subsection*{Discovered Attack Threatens Mate}
\addcontentsline{toc}{subsection}{Discovered Attack Threatens Mate}

A discovered attack is particularly lethal when moving the unmasking piece creates a threat of mate, or simultaneously strikes multiple high-value targets that cannot be defended together.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/7-7.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 7-7}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{F.Ferraro -- T.Navarro}\\
  \textit{Pan American Ch, Cascavel 1996}\\[0.15cm]
  \textbf{1.~e4 c5 2.~Nf3 d6 3.~Bb5+ Bd7 4.~Bxd7+ Qxd7 5.~O-O Nf6 6.~e5 dxe5 7.~Nxe5 Qc7 8.~d4!? cxd4 9.~Bf4 e6?}\\[0.15cm]
  Better was the theoretical 9...Qb6.\\[0.15cm]
  \textbf{10.~Ng6!\evalww}\\[0.15cm]
  A typical discovered attack. Moving the knight unmasks the bishop on f4 against the black queen on c7, while the knight itself attacks the rook on h8. Black cannot defend both pieces at once (1--0).
\end{minipage}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/7-8.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 7-8}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Medor -- Zunker}\\
  \textit{1973}\\[0.15cm]
  \textbf{1.~e4 c5 2.~Nf3 Nc6 3.~d4 cxd4 4.~Nxd4 g6 5.~c4 Nf6 6.~Nc3 Nxd4 7.~Qxd4 d6 8.~Bg5 Bg7 9.~Be2 O-O 10.~Qd2 Qa5 11.~O-O Rd8?! 12.~Bh6 Bh8??}\\[0.15cm]
  \textbf{13.~Nd5!\evalww}\\[0.15cm]
  A crushing discovered attack! White creates a double threat: mate on e7 with 14.~Nxe7\# and winning the queen with 14.~Qxa5. Black cannot parry both threats simultaneously (1--0).
\end{minipage}

\begin{quote}
\textit{\textbf{Coach's Note:} Notice the pattern in Diagram 7-8: whenever early queen sorties occur on the a5--d8 diagonal, keep the knight jump Nd5 in mind. The moving knight creates an unstoppable mating threat while opening the queen file!}
\end{quote}

\subsection*{Tactical Mastery: The Popiel--Marco Motif}
\addcontentsline{toc}{subsection}{Tactical Mastery: The Popiel--Marco Motif}

Even at the highest levels of competitive chess, players have resigned prematurely because they overlooked a hidden discovered attack!

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/7-9.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 7-9}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{I.Von Popiel -- G.Marco}\\
  \textit{Monte Carlo 1902}\\[0.15cm]
  The bishop on d4 is pinned to the queen on d3 and attacked by White's rook and knight. Believing his bishop was doomed, Georg Marco tragically resigned here! Yet Black had a forced win on the spot:\\[0.15cm]
  \textbf{1...Bg1!!\evalbb}\\[0.15cm]
  A stunning discovered attack! By clearing d4, the black rook on d7 attacks White's queen on d3, while the bishop on g1 threatens 2...Qxh2\# mate! White cannot defend against both threats at once.
\end{minipage}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/7-10.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 7-10}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{V.Kanzaveli -- J.Running}\\
  \textit{California 1993}\\[0.15cm]
  \textbf{1.~Nf3 Nf6 2.~c4 e6 3.~g3 b6 4.~Bg2 Bb7 5.~d4 Be7 6.~O-O O-O 7.~Nc3 Ne4 8.~Qc2 Nxc3 9.~Qxc3 d6 10.~Qc2 c5??}\\[0.15cm]
  10...f5 was necessary.\\[0.15cm]
  \textbf{11.~Ng5!\evalww}\\[0.15cm]
  Another classical trick. White threatens 12.~Qxh7\# mate while unmasking the bishop on g2 against the bishop on b7.\\[0.15cm]
  \textbf{11...Bxg5 12.~Bxb7 Bxc1 13.~Raxc1 Nd7 14.~Bxa8 Qxa8 15.~Rfd1\evalww}\\[0.15cm]
  White wins the exchange and the game (1--0).
\end{minipage}

\begin{quote}
\textit{\textbf{Coach's Note:} Two important relatives of the discovered attack have already been explored in our course: the \textbf{double check} (Chapter 5) and \textbf{Legal's mate} (Chapter 2). Both rely on the tremendous power of an unmasked line of attack. Now test your tactical prowess in the exercises that follow!}
\end{quote}

\clearpage

\section*{Book Exercises}
\addcontentsline{toc}{section}{Book Exercises}

\noindent
\exblock{build/diagrams/ex7-1.png}{Ex. 7-1}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex7-4.png}{Ex. 7-4}{\(\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex7-2.png}{Ex. 7-2}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex7-5.png}{Ex. 7-5}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex7-3.png}{Ex. 7-3}{\(\star\star\)}{\(\blacksquare\)}
\hfill
\exblock{build/diagrams/ex7-6.png}{Ex. 7-6}{\(\star\)}{\(\blacksquare\)}
\vspace*{\fill}
\clearpage

\noindent
\exblock{build/diagrams/ex7-7.png}{Ex. 7-7}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex7-10.png}{Ex. 7-10}{\(\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex7-8.png}{Ex. 7-8}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex7-11.png}{Ex. 7-11}{\(\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex7-9.png}{Ex. 7-9}{\(\star\)}{\(\blacksquare\)}
\hfill
\exblock{build/diagrams/ex7-12.png}{Ex. 7-12}{\(\star\)}{\(\square\)}

\clearpage

\section*{Lichess Exercises}
\addcontentsline{toc}{section}{Lichess Exercises}

\noindent
\exblockB{build/diagrams/lic-1.png}{Ex. L-1}{\(\star\)}{\(\blacksquare\)}
\hfill
\exblockB{build/diagrams/lic-2.png}{Ex. L-2}{\(\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblockB{build/diagrams/lic-3.png}{Ex. L-3}{\(\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lic-4.png}{Ex. L-4}{\(\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblockB{build/diagrams/lic-5.png}{Ex. L-5}{\(\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lic-6.png}{Ex. L-6}{\(\star\)}{\(\blacksquare\)}
\vspace*{\fill}
\clearpage

\noindent
\exblockB{build/diagrams/lic-7.png}{Ex. L-7}{\(\star\star\)}{\(\blacksquare\)}
\hfill
\exblockB{build/diagrams/lic-8.png}{Ex. L-8}{\(\star\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblockB{build/diagrams/lic-9.png}{Ex. L-9}{\(\star\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lic-10.png}{Ex. L-10}{\(\star\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblockB{build/diagrams/lic-11.png}{Ex. L-11}{\(\star\star\)}{\(\square\)}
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
\exblockB{build/diagrams/lic-16.png}{Ex. L-16}{\(\star\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblockB{build/diagrams/lic-17.png}{Ex. L-17}{\(\star\star\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lic-18.png}{Ex. L-18}{\(\star\star\star\)}{\(\square\)}
\vspace*{\fill}
\clearpage

\noindent
\exblockB{build/diagrams/lic-19.png}{Ex. L-19}{\(\star\star\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lic-20.png}{Ex. L-20}{\(\star\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblockB{build/diagrams/lic-21.png}{Ex. L-21}{\(\star\star\star\)}{\(\square\)}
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
\begin{description}[leftmargin=1.5em, labelindent=0pt, itemindent=-1.5em]
  \item[Ex. 7-1 (p. 80):] \textit{R.Fischer -- B.Spassky, World Ch, Reykjavik (8) 1972:} \textbf{1.~Nd5!} (1 point). Discovered attack unmasking White's queen against Black's c4-bishop while attacking e7. \textbf{1...Qxd2 2.~Nxe7+ Kf8 3.~Rxd2 Kxe7 4.~Rxc4 Rb1+ 5.~Bf1\evalww} (1--0).

  \item[Ex. 7-2 (p. 80):] \textit{Urdis -- Laiwa, Correspondence 1959:} \textbf{1.~Ba5!\evalww} (2 points). Discovered defence: unmasks White's queen on c2 to guard against 1...Qxg2\#, while threatening 2.~Bxc7\#. But not 1.~exd6?? allowing 1...Qxg2\# nor 1.~Be1?? allowing 1...Qf1\#. \textbf{1...Bxd5} (1...Qxc2 loses to 2.~Bxc7\#) \textbf{2.~Qxf2 Bxg2+ 3.~Qxg2 Rxg2 4.~Kxg2\evalww} (1--0).

  \item[Ex. 7-3 (p. 80):] \textit{Ravinsch -- Tamm, Tartu 1979:} \textbf{1...Rh5+!!} (1 point). A superb decoy sacrifice. \textbf{2.~Kxh5 Nf4+-+} (1 point). The correct discovered attack, unmasking Black's rook on c5 against White's queen on e1. Of course not 2...Ng3+?? 3.~Qxg3. White resigned in view of 3.~Kg5 Ne6+ (intermediate check) 4.~Kf5 Rxe1\evalbb.

  \item[Ex. 7-4 (p. 80):] \textit{P.Morphy -- J.Loewenthal, London (12) 1858 (Variation):} \textbf{1.~Nxe6 fxe6 2.~Bg6+!\evalww} (1 point). Discovered attack: the bishop gives check on g6, unmasking the white queen on e3 to win Black's queen on a3 with 3.~Qxa3.

  \item[Ex. 7-5 (p. 80):] \textit{S.Tarrasch -- J.Blackburne, Manchester 1890:} \textbf{1.~Nh6!} (1 point). Discovered attack: the knight attacks f7 while unmasking White's rook on e1 against Black's queen on e6. \textbf{1...Qxh3} (1...gxh6 loses to 2.~Qxe6\evalww; if 1...Re7 2.~Qxe6 Rxe6 3.~Nf7+ Kg8 4.~Nxd8\evalww) \textbf{2.~Nxf7+ Kg8 3.~gxh3 Kxf7 4.~f4\evalww} (1 point). White is an exchange and pawn ahead (1--0).

  \item[Ex. 7-6 (p. 80):] \textit{S.Tarrasch:} \textbf{1...d3!} (1 point). Discovered attack: the pawn attacks White's queen on e2 while unmasking Black's bishop on b6 against White's bishop on b2. After \textbf{2.~Bxf6} (or 2.~Qxd3 Qxb2\evalbb) \textbf{2...dxe2\evalbb} Black wins a queen.

  \item[Ex. 7-7 (p. 80):] \textit{Domuls -- Kazhoks, Daugavpils 1980:} \textbf{1.~Bxd6!\evalww} (1 point). With the idea \textbf{1...Qxd6 2.~Bxh7+ Kxh7 3.~Rxd6\evalww}. The discovered attack with check wins Black's queen (1--0).

  \item[Ex. 7-8 (p. 80):] \textit{Bansdorf -- Lipola, Helsinki 1957:} \textbf{1.~Qxc8+!!} (1 point). Decoy sacrifice. \textbf{1...Kxc8 2.~Bh3+!\evalww} Discovered attack with check: the bishop checks from h3, unmasking White's rook on a1 to capture Black's queen on h1 with 3.~Rxh1 (1--0).

  \item[Ex. 7-9 (p. 81):] \textit{A.Tolush -- V.Antoshin, Leningrad 1956:} \textbf{1...Re1+ 2.~Kf2 Ne4+!} (1 point). Discovered attack with check: the knight checks on e4, unmasking Black's queen on c6 to win White's queen on g6 with \textbf{3.~Kxe1 Qxg6\evalbb} (0--1).

  \item[Ex. 7-10 (p. 81):] \textit{P.Votruba -- A.Josephson, Stockholm 1980:} \textbf{1.~Nxg6!\evalww} (1 point). Discovered attack: the knight takes g6 while unmasking the bishop on f4 against Black's queen on c7. Black cannot recapture because of mate or losing the queen (1--0).

  \item[Ex. 7-11 (p. 81):] \textit{Biesbardis -- Borisov, Correspondence 1982:} \textbf{1.~Nd5!} (1 point). Discovered attack: the knight moves to d5, unmasking White's queen on g4 against Black's bishop on f6. \textbf{1...Bxb2} (1...exd5 2.~Bxf6 g6 3.~exd5\evalww) \textbf{2.~Ne7+ Kf8 3.~Nxc6\evalww} (1--0).

  \item[Ex. 7-12 (p. 81):] \textit{P.Trifunovic -- M.Aaron, Hoogovens Beverwijk 1962:} \textbf{1.~Bg8!\evalww} (1 point). Threatening both 2.~Qh7\# mate and unmasking White's rook on d2 to win Black's rook on d8. \textbf{1...Rxd2} (1...Qxg8 2.~Rxd8 Bf8 3.~R1d7\evalww{} or 1...Kxg8 2.~Rxd8\evalww) \textbf{2.~Qh7\#}.
\end{description}

\textit{\textbf{Scoring:} Maximum number of points is \textbf{15}: 13 points and above $\rightarrow$ \textbf{Excellent}; 11 points and above $\rightarrow$ \textbf{Good}; 8 points $\rightarrow$ \textbf{Pass mark}.}

\vspace{0.4cm}
\subsection*{Lichess Exercises}
\begin{description}[leftmargin=1.5em, labelindent=0pt, itemindent=-1.5em]
'''

for idx, p in enumerate(lichess, 1):
    tex_content += f"  \\item[Ex. L-{idx}:] {p['solution_san']}\n"

tex_content += r'''\end{description}

\end{document}
'''

out_path = 'chapters/yusupov_fundamentals_1/Chapter07_The_discovered_attack/Chapter07_The_discovered_attack.tex'
with open(out_path, 'w', encoding='utf-8') as f:
    f.write(tex_content)

print(f"Generated {out_path} ({len(tex_content)} characters)")
