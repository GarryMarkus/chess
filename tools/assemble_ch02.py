#!/usr/bin/env python3
"""
assemble_ch02.py - Assemble exact Artur Yusupov Chapter 02 booklet (color & grayscale).
Ensures zero-waste layout discipline, zero underfull/overfull boxes, and perfect page fill.
"""

import os

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CH_DIR = os.path.join(REPO_ROOT, "chapters", "yusupov_fundamentals_1", "Chapter02_Mating_motifs_2")

TEMPLATE_TEX = r"""\documentclass[12pt,twoside]{article}
\usepackage[a4paper, margin=2.0cm]{geometry}
\usepackage{fontspec}
\usepackage{microtype}
\usepackage{fancyhdr}
\usepackage{tocloft}
\usepackage{booktabs}
\usepackage{tabularx}
\usepackage{array}
\usepackage{chess_macros}

\raggedright
\pagestyle{plain}
\renewcommand{\headrulewidth}{0pt}
\renewcommand{\footrulewidth}{0pt}

\renewcommand{\theorydiagramscale}{0.86\linewidth}
\renewcommand{\theorythreedscale}{0.70\linewidth}
\renewcommand{\diagramscale}{0.82\linewidth}
\setlength{\columnsep}{1.2cm}

\begin{document}

\begin{titlepage}
    \centering
    \vspace*{8cm}
    {\Huge \textbf{Chapter 02: Mating motifs 2}\par}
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

% =========================================================================
% Theory Page 1: Legal's mate
% =========================================================================
\section*{Chapter 02: Mating motifs 2}
\addcontentsline{toc}{section}{Mating motifs 2}

This lesson examines several more important mating motifs, reinforcing tactical pattern recognition in practical play. The exploration begins with a famous opening trap.

\vspace{0.25cm}
\subsection*{Legal's mate}
\addcontentsline{toc}{subsection}{Legal's mate}

\textbf{1.~e4 e5 2.~Nf3 Nc6 3.~Bc4 d6 4.~Nc3 Bg4?! 5.~h3}\\
5.~Nxe5? is premature here, due to 5...Nxe5! and White loses a piece.\\
\textbf{5...Bh5?}\\
Better is 5...Be6. White now uncorks a dynamic unpinning sacrifice.

\vspace{0.25cm}
\addcontentsline{toc}{subsubsection}{Diagram 2-1: Legal's Mate opening trap}
\noindent
\begin{minipage}[t]{0.46\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{\theorydiagramscale}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{__IMG_DIR__/2-1.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 2-1}
\end{minipage}
\hfill
\begin{minipage}[t]{0.51\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Legal's mate opening trap}\\[0.02cm]
  {\scriptsize Paris c.~1750}\\[0.05cm]
  {\small
  \textbf{6.~Nxe5!!}\\
  This famous combination was first discovered by Legal and now bears his name. Typically the defender sacrifices material by moving a pinned piece. Such moves are very effective and easy to overlook. After all, an opponent rarely expects the surrender of the strongest piece!\\
  \textbf{6...Bxd1?}\\
  Better is 6...Nxe5 7.~Qxh5 Nxc4 8.~Qb5+!, but Black still loses a pawn. Now comes a crisp finish.\\
  \textbf{7.~Bxf7+ Ke7 8.~Nd5\#}\\
  A rare example of cooperation between three minor pieces. The lesson to learn is that even a pinned piece can still move, as long as it is not protecting the king!
  }
\end{minipage}

\vspace{0.35cm}
The following example illustrates another typical dynamic unpinning sacrifice in practical play.

\vspace{0.25cm}
\addcontentsline{toc}{subsubsection}{Diagram 2-2: H.~Berliner -- Rott (Canadian Open, Montreal 1956)}
\noindent
\begin{minipage}[t]{0.46\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{\theorydiagramscale}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{__IMG_DIR__/2-2.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 2-2}
\end{minipage}
\hfill
\begin{minipage}[t]{0.51\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{H.~Berliner -- Rott}\\[0.02cm]
  {\scriptsize Canadian Open, Montreal 1956}\\[0.05cm]
  {\small
  \textbf{1.~Nxe5! Bxd1 2.~Bb5+ c6}\\
  2...Qd7 3.~Bxd7+ Nxd7 4.~Nxd7\evalww.\\
  \textbf{3.~dxc6}\\
  Black is powerless against the dual threats of c7+ and cxb7+.\\
  \textbf{3...Qc7}\\
  3...a6 4.~c7+ axb5 5.~cxd8=Q+ Rxd8 6.~Nxd1\evalww.\\
  \textbf{4.~cxb7+ Kd8}\\
  4...Nd7 5.~bxa8=Q+\evalww.\\
  \textbf{5.~Nxf7\#}
  }
\end{minipage}

\clearpage

% =========================================================================
% Theory Page 2: Damiano's mate
% =========================================================================
\subsection*{Damiano's mate}
\addcontentsline{toc}{subsection}{Damiano's mate}

For this mating motif it is important to control the critical squares near the opposing king, often by an advanced pawn or minor piece. The startling sacrifice of a rook (or even two rooks) serves to speed up the attack. The following illustrative game demonstrates the motif in action.

\vspace{0.3cm}
\addcontentsline{toc}{subsubsection}{Diagram 2-3: A.~Baburin -- U.~Adianto (Liechtenstein 1993)}
\noindent
\begin{minipage}[t]{0.46\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{\theorydiagramscale}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{__IMG_DIR__/2-3.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 2-3}
\end{minipage}
\hfill
\begin{minipage}[t]{0.51\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{A.~Baburin -- U.~Adianto}\\[0.02cm]
  {\scriptsize Liechtenstein 1993}\\[0.05cm]
  {\small
  \textbf{1...Nh5!}\\
  Black wants to open the h-file forcibly for attacking pieces.\\
  \textbf{2.~Be3}
  }
\end{minipage}

\vspace{0.45cm}
With the black knight in position, the breakthrough sacrifice is executed without delay.

\vspace{0.3cm}
\addcontentsline{toc}{subsubsection}{Diagram 2-4: Baburin -- Adianto (The Breakthrough)}
\noindent
\begin{minipage}[t]{0.46\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{\theorydiagramscale}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{__IMG_DIR__/2-4.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 2-4}
\end{minipage}
\hfill
\begin{minipage}[t]{0.51\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{A.~Baburin -- U.~Adianto}\\[0.02cm]
  {\scriptsize Liechtenstein 1993 (Continuation)}\\[0.05cm]
  {\small
  \textbf{2...Ng3+! 3.~hxg3 hxg3+ 4.~Kg1 Ke7}\\
  White cannot prevent the combination which follows. The rook on f1 and the queen on e2 block the escape route of their own king.\\
  \textbf{5.~Qe1}\\
  5.~Rfe1 Rh1+! 6.~Kxh1 Rh8+ 7.~Kg1 Rh1+! 8.~Kxh1 Qh8+ 9.~Kg1 Qh2+ 10.~Kf1 Qh1+ 11.~Bg1 Qxg1\#.
  }
\end{minipage}

\clearpage

% =========================================================================
% Theory Page 3: Damiano's mate continued
% =========================================================================
The finish to the Baburin -- Adianto game demonstrates the hallmark rook sacrifices of Damiano's mate.

\vspace{0.25cm}
\addcontentsline{toc}{subsubsection}{Diagram 2-5: Baburin -- Adianto (Double Rook Sacrifice)}
\noindent
\begin{minipage}[t]{0.46\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{\theorydiagramscale}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{__IMG_DIR__/2-5.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 2-5}
\end{minipage}
\hfill
\begin{minipage}[t]{0.51\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{A.~Baburin -- U.~Adianto}\\[0.02cm]
  {\scriptsize Liechtenstein 1993 (The Finish)}\\[0.05cm]
  {\small
  \textbf{5...Rh1+!!}\\
  White resigned, in view of 6.~Kxh1 Rh8+ 7.~Kg1 Rh1+!! 8.~Kxh1 Qh8+ 9.~Kg1 Qh2\#.
  }
\end{minipage}

\vspace{0.45cm}
The next example shows Damiano's motif arising dynamically from sharp tactical play in tournament competition.

\vspace{0.25cm}
\addcontentsline{toc}{subsubsection}{Diagram 2-6: A.~Model -- G.~Goldberg (Leningrad 1932)}
\noindent
\begin{minipage}[t]{0.46\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{\theorydiagramscale}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{__IMG_DIR__/2-6.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 2-6}
\end{minipage}
\hfill
\begin{minipage}[t]{0.51\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{A.~Model -- G.~Goldberg}\\[0.02cm]
  {\scriptsize Leningrad 1932}\\[0.05cm]
  {\small
  \textbf{1...g3 2.~Raf1 Rh1+!!}\\
  Black must speed up the attack. 2...Qh6? 3.~Rxf7+ Kg8 is too slow, on account of 4.~Rf8+ Rxf8 5.~Rxf8+ Kxf8 6.~Qd8+ Kf7 7.~Qd7+\evaleq.\\
  \textbf{3.~Kxh1 Qh6+ 4.~Kg1 Qh2\#}
  }
\end{minipage}

\clearpage

% =========================================================================
% Theory Page 4: Greco's mate
% =========================================================================
\subsection*{Greco's mate}
\addcontentsline{toc}{subsection}{Greco's mate}

This is another classic motif. The combined power of the three pieces --- bishop on the diagonal, knight, and queen --- should never be underestimated! Three illustrative examples demonstrate the motif's tactical forms.

\vspace{0.2cm}
\addcontentsline{toc}{subsubsection}{Diagram 2-7: N.N. -- G.~Greco (Europe 1620)}
\noindent
\begin{minipage}[t]{0.46\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{\theorythreedscale}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{__IMG_DIR__/2-7.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 2-7}
\end{minipage}
\hfill
\begin{minipage}[t]{0.51\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{N.N. -- G.~Greco}\\[0.02cm]
  {\scriptsize Europe 1620}\\[0.05cm]
  {\small
  \textbf{11...Qxf2+! 12.~Kh1 Qg1+!! 13.~Nxg1 Nf2\#}\\
  After the more resilient 11.~Be3 Qxh2+ 12.~Kf1 Qh1+ 13.~Ke2 Qxg2, Black still maintains a decisive attack.
  }
\end{minipage}

\vspace{0.3cm}
\addcontentsline{toc}{subsubsection}{Diagram 2-8: G.~Greco -- N.N. (Europe 1620)}
\noindent
\begin{minipage}[t]{0.46\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{\theorythreedscale}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{__IMG_DIR__/2-8.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 2-8}
\end{minipage}
\hfill
\begin{minipage}[t]{0.51\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{G.~Greco -- N.N.}\\[0.02cm]
  {\scriptsize Europe 1620}\\[0.05cm]
  {\small
  \textbf{11.~Rxe4+!?}\\
  A risky sacrifice which led to immediate success. Fortune favoured the brave! 11.~Qb3 O-O (11...Na5 12.~Rxe4+ dxe4 13.~Bxf7+) 12.~Bxd5 Na5\evaleq.\\
  \textbf{11...dxe4 12.~Ng5! O-O?}\\
  The correct move was 12...Ne5!, after which White would still have to demonstrate the soundness of the sacrifice.\\
  \textbf{13.~Qh5}
  }
\end{minipage}

\vspace{0.3cm}
\addcontentsline{toc}{subsubsection}{Diagram 2-9: Greco -- N.N. (The Finish)}
\noindent
\begin{minipage}[t]{0.46\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{\theorythreedscale}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{__IMG_DIR__/2-9.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 2-9}
\end{minipage}
\hfill
\begin{minipage}[t]{0.51\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{G.~Greco -- N.N.}\\[0.02cm]
  {\scriptsize Europe 1620 (The Finish)}\\[0.05cm]
  {\small
  \textbf{13...h6 14.~Nxf7!}\\
  14.~Bxf7+ Rxf7\evalww.\\
  \textbf{14...Qf6}\\
  14...Rxf7 15.~Bxf7+ and now either 15...Kh8 16.~Bxh6\evalww\ or 15...Kf8 16.~Ba3+ Ne7 17.~Bb3 Qe8 18.~Qd5, and the threat of Qg8\# decides.\\
  \textbf{15.~Nxh6+ Kh8 16.~Nf7+ Kg8 17.~Qh8\#}
  }
\end{minipage}

\clearpage

% =========================================================================
% Theory Page 5: Lolli's mate & Blackburne's mate
% =========================================================================
\subsection*{Lolli's mate \& Blackburne's mate}
\addcontentsline{toc}{subsection}{Lolli's mate \& Blackburne's mate}

A pawn on f6 (f3) should put the defender on red alert. Things heat up even more if the attacking queen is in the neighbourhood as well. Although mate on g7 can possibly be prevented, the defence often collapses if a rook or knight joins the attack.

\vspace{0.25cm}
\addcontentsline{toc}{subsubsection}{Diagram 2-10: Variation in the Queen's Gambit}
\noindent
\begin{minipage}[t]{0.46\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{\theorydiagramscale}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{__IMG_DIR__/2-10.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 2-10}
\end{minipage}
\hfill
\begin{minipage}[t]{0.51\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Variation in the Queen's Gambit}\\[0.02cm]
  {\scriptsize Opening Analysis}\\[0.05cm]
  {\small
  \textbf{1.~Qh6 Rg8 2.~Nf3!}\\
  2.~Rc3 (\(\Delta\) Rh3) would not be good, due to 2...e5!.\\
  \textbf{2...Qh5}\\
  Nor is Black saved by 2...g5 3.~h4! e5 (3...Rg6 4.~Qf8+ Rg8 5.~Qxf7\evalww) 4.~hxg5 Bf5 5.~g6 Bxg6 6.~Ng5 Qd3 7.~Qxh7+!! Bxh7 8.~Nxf7\#.\\
  Now comes a typical sacrifice.\\
  \textbf{3.~Ng5!! Qxh6 4.~Nxf7\#}
  }
\end{minipage}

\vspace{0.35cm}
The next game shows the same theme applied with ruthless efficiency in tournament play.

\vspace{0.25cm}
\addcontentsline{toc}{subsubsection}{Diagram 2-11: M.~Heintze -- S.~Gratias (East German Women's Ch, Frankfurt/Oder 1977)}
\noindent
\begin{minipage}[t]{0.46\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{\theorydiagramscale}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{__IMG_DIR__/2-11.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 2-11}
\end{minipage}
\hfill
\begin{minipage}[t]{0.51\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{M.~Heintze -- S.~Gratias}\\[0.02cm]
  {\scriptsize East German Women's Ch, Frankfurt/Oder 1977}\\[0.05cm]
  {\small
  \textbf{1.~Bxg7+!}\\
  1.~dxe4 is also good, but not 1.~Rh3??, on account of 1...Re1+! 2.~Rxe1 Qxg2\#.\\
  \textbf{1...Rxg7 2.~f6! Rg8 3.~Qxh7+!!}\\
  Followed by Rh3+ and Rxh4\#.
  }
\end{minipage}

\clearpage

% =========================================================================
% Theory Page 6: Blackburne's mate
% =========================================================================
\subsection*{Blackburne's mate}
\addcontentsline{toc}{subsection}{Blackburne's mate}

In Blackburne's mate the attacking side uses the power of the bishop pair and the knight on g5 for a startling queen sacrifice!

\vspace{0.25cm}
\addcontentsline{toc}{subsubsection}{Diagram 2-12: A.~Yusupov -- P.~Scheeren (European Team Ch, Plovdiv 1983)}
\noindent
\begin{minipage}[t]{0.46\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{\theorydiagramscale}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{__IMG_DIR__/2-12.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 2-12}
\end{minipage}
\hfill
\begin{minipage}[t]{0.51\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{A.~Yusupov -- P.~Scheeren}\\[0.02cm]
  {\scriptsize European Team Ch, Plovdiv 1983}\\[0.05cm]
  {\small
  \textbf{1.~Qxh5!! Bxg5}\\
  Black cannot accept the queen sacrifice: 1...gxh5 2.~Bxh7\#. Nor can Black play 1...Nxg5 2.~Qh8\#.\\
  \textbf{2.~Bxg6!}\\
  This second offer of a sacrifice, which Black cannot accept due to a rapid mate, opens up the king position even more.\\
  \textbf{2...f6 3.~f4\evalww\ Qg7 4.~fxg5 Nxg5}\\
  White has won the piece back and is still attacking. Black's position falls apart.\\
  \textbf{5.~h4 Ne4}\\
  If 5...Nh7, then 6.~Rd4! (\(\Delta\) Rg4) 6...f5 7.~Bxh7+ Qxh7 8.~Rg4+! fxg4 9.~Qg5+\evalww.\\
  \textbf{6.~Bxe4 dxe4 7.~Rf4} (\(\Delta\) Rg4)\\
  And Black resigned, in view of the variation 7...Qh7 8.~Qxh7+ Kxh7 9.~Rd7+\evalww.
  }
\end{minipage}

\vspace{0.35cm}
Another variation on the Blackburne theme illustrates the motif's geometric versatility.

\vspace{0.25cm}
\addcontentsline{toc}{subsubsection}{Diagram 2-13: M.~Olesen -- W.~Buehl (US Open 1992)}
\noindent
\begin{minipage}[t]{0.46\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{\theorydiagramscale}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{__IMG_DIR__/2-13.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 2-13}
\end{minipage}
\hfill
\begin{minipage}[t]{0.51\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{M.~Olesen -- W.~Buehl}\\[0.02cm]
  {\scriptsize US Open 1992}\\[0.05cm]
  {\small
  \textbf{1.~Ng4!\evalww\ Nh5}\\
  1...Nxg4? 2.~Qxh7\#.\\
  \textbf{2.~Qxh5!! gxh5 3.~Nh6+!}\\
  Black resigned, since 3...Nxh6 is followed by 4.~Bxh7\#.
  }
\end{minipage}

\clearpage

% =========================================================================
% Theory Page 7: Pillsbury's mate
% =========================================================================
\subsection*{Pillsbury's mate}
\addcontentsline{toc}{subsection}{Pillsbury's mate}

In this motif, which exploits the combined force of bishop and rook, an open g-file is decisive.

\vspace{0.25cm}
\addcontentsline{toc}{subsubsection}{Diagram 2-14: H.~Pillsbury -- F.~Lee (London 1899)}
\noindent
\begin{minipage}[t]{0.46\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{\theorydiagramscale}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{__IMG_DIR__/2-14.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 2-14}
\end{minipage}
\hfill
\begin{minipage}[t]{0.51\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{H.~Pillsbury -- F.~Lee}\\[0.02cm]
  {\scriptsize London 1899}\\[0.05cm]
  {\small
  \textbf{1.~Qf3!!}\\
  1.~Kd2 Qxf2+ 2.~Kc3, threatening Qg4+ or Rg1+, is also good.\\
  \textbf{1...Qxf3}\\
  1...Qg6 2.~Bxf8 Rxf8 3.~O-O-O\evalww.\\
  \textbf{2.~Rg1+ Kh8 3.~Bg7+ Kg8 4.~Bxf6+ Qg4 5.~Rxg4\#}
  }
\end{minipage}

\vspace{0.35cm}
Sometimes tactical combinations do not lead directly to mate, but force a decisive gain of material, as Black demonstrates in the following game.

\vspace{0.25cm}
\addcontentsline{toc}{subsubsection}{Diagram 2-15: M.~Euwe -- P.~Romanovsky (Leningrad 1934)}
\noindent
\begin{minipage}[t]{0.46\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{\theorydiagramscale}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{__IMG_DIR__/2-15.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 2-15}
\end{minipage}
\hfill
\begin{minipage}[t]{0.51\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{M.~Euwe -- P.~Romanovsky}\\[0.02cm]
  {\scriptsize Leningrad 1934}\\[0.05cm]
  {\small
  \textbf{1...Nf3+!! 2.~gxf3 Qg5+ 3.~Ng2}\\
  3.~Kh1 Bxf3\#.\\
  \textbf{3...h3 4.~Qxg7+~\(\square\) Qxg7 5.~Bxg7 hxg2\evalbb}\\
  White loses a piece. If 6.~Bxf8, then 6...gxf1=Q+ 7.~Kxf1 Kxf8\evalbb.
  }
\end{minipage}

\vspace{0.45cm}
Proceed to the second test. Look for active moves. Note that in the first position the white king has previously moved, and therefore White may not castle.

\clearpage

% =========================================================================
% Exercises Page 1 (Exercises 2-1 to 2-6)
% =========================================================================
\section*{Exercises}
\addcontentsline{toc}{section}{Exercises}
\addcontentsline{toc}{subsection}{Exercises 2-1 to 2-6 (Test 1)}

\vspace{-0.1cm}
\noindent
\exblock{__IMG_DIR__/ex2-1.png}{Ex. 2-1}{\(\star\)}{\(\square\)}
\hfill
\exblock{__IMG_DIR__/ex2-4.png}{Ex. 2-4}{\(\star\star\star\)}{\(\square\)}
\\[0.35cm]\noindent
\exblock{__IMG_DIR__/ex2-2.png}{Ex. 2-2}{\(\star\)}{\(\square\)}
\hfill
\exblock{__IMG_DIR__/ex2-5.png}{Ex. 2-5}{\(\star\)}{\(\square\)}
\\[0.35cm]\noindent
\exblock{__IMG_DIR__/ex2-3.png}{Ex. 2-3}{\(\star\)}{\(\blacksquare\)}
\hfill
\exblock{__IMG_DIR__/ex2-6.png}{Ex. 2-6}{\(\star\star\)}{\(\square\)}
\vspace*{\fill}

\clearpage
\addcontentsline{toc}{subsection}{Exercises 2-7 to 2-12 (Test 2)}

% =========================================================================
% Exercises Page 2 (Exercises 2-7 to 2-12)
% =========================================================================
\noindent
\exblock{__IMG_DIR__/ex2-7.png}{Ex. 2-7}{\(\star\)}{\(\square\)}
\hfill
\exblock{__IMG_DIR__/ex2-10.png}{Ex. 2-10}{\(\star\star\)}{\(\square\)}
\\[0.35cm]\noindent
\exblock{__IMG_DIR__/ex2-8.png}{Ex. 2-8}{\(\star\star\)}{\(\blacksquare\)}
\hfill
\exblock{__IMG_DIR__/ex2-11.png}{Ex. 2-11}{\(\star\star\)}{\(\square\)}
\\[0.35cm]\noindent
\exblock{__IMG_DIR__/ex2-9.png}{Ex. 2-9}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{__IMG_DIR__/ex2-12.png}{Ex. 2-12}{\(\star\star\)}{\(\blacksquare\)}
\vspace*{\fill}

\clearpage

% =========================================================================
% =========================================================================
% Solutions Page 1: Exercises 2-1 to 2-6
% =========================================================================
\section*{Solutions}
\addcontentsline{toc}{section}{Solutions}
\addcontentsline{toc}{subsection}{Exercises 2-1 to 2-6}

\vspace{0.25cm}
\begin{multicols}{2}
\raggedright

\solutioncard{Ex. 2-1}{Koschtenko -- Lerner}{USSR 1962 \textbullet\ Pillsbury's mate}{%
  \textbf{1.~Qf3!!}\par
  \vspace{3.5pt}
  \hangindent=1.2em\hangafter=1
  {\small Not 1.~Rf1? due to 1...Ba6\evalbb.}\par
  \vspace{3.5pt}
  \textbf{1...Qxf3}\par
  \vspace{3.5pt}
  \hangindent=1.2em\hangafter=1
  {\small A more stubborn try is 1...Qg6 2.~Kd2 Qh6+ 3.~Kc3 Re8 4.~Rhg1+ Kf8 5.~Bg7+ Qxg7 6.~Rxg7 Kxg7 7.~Qxc6\evalww.}\par
  \vspace{3.5pt}
  \textbf{2.~Rg1+} Mate follows. \textbf{1-0}\ptbadge{1 point}%
}

\solutioncard{Ex. 2-2}{R.~Kynoch -- I.~Jamieson}{Scotland 1994 \textbullet\ Greco's mate}{%
  \textbf{1.~Ng5! h6 2.~Qg6!}\par
  \vspace{3.5pt}
  \hangindent=1.2em\hangafter=1
  {\small Black resigned, as defeat is unavoidable in all lines: 2...hxg5 3.~Qh5\# or 2...Qxc4+ 3.~Rxc4 hxg5 4.~h4\evalww. 2.~Nf7+? would not be so convincing due to 2...Rxf7 3.~Qxf7 Nc6\evalslb.}\ptbadge{1 point}%
}

\solutioncard{Ex. 2-3}{A.~Kabatianski -- R.~Atlas}{Roslavl 1989 \textbullet\ Damiano's mate}{%
  \textbf{1...Rh8+ 2.~Kg1 Rh1+!!}\par
  \vspace{3.5pt}
  \hangindent=1.2em\hangafter=1
  {\small White resigned, in view of 3.~Kxh1 Rh8+ 4.~Kg1 Rh1+ 5.~Kxh1 Qh8+ 6.~Kg1 Qh2\#.}\ptbadge{1 point}%
}

\columnbreak

\solutioncard{Ex. 2-4}{D.~Bronstein -- P.~Keres}{Budapest 1950 \textbullet\ Lolli's mate}{%
  \textbf{1.~Rf4!}\ptbadge{1 point}\par
  \vspace{3.5pt}
  \hangindent=1.2em\hangafter=1
  {\small If 1.~Qh6 you only get 1 point. After 1...Rg8 2.~Rf4 g5! Black wards off the threats.}\par
  \vspace{3.5pt}
  \textbf{1...Qc2}\par
  \vspace{3.5pt}
  \hangindent=1.2em\hangafter=1
  {\small The best defence. If 1...Rg8, White has 2.~Rh4!, threatening 3.~Rxh7+ followed by 4.~Qh4\#.}\ptbadge{1 point}\par
  \vspace{3.5pt}
  \textbf{2.~Qh6!!}\ptbadge{1 point}\par
  \vspace{3.5pt}
  \hangindent=1.2em\hangafter=1
  {\small And Keres resigned, in view of 2...Qxb1+ 3.~Kh2 Rg8 4.~Qxh7+ Kxh7 5.~Rh4\#. Other moves are insufficient, for example 2.~Rg1 allows 2...Qd2!\evalslb\ and the queen disrupts the attack. (Total: 3 points)}%
}

\solutioncard{Ex. 2-5}{Swinarjow -- Jakobjanz}{Zchakaja 1982 \textbullet\ Blackburne's mate}{%
  \textbf{1.~Qh5!!}\par
  \vspace{3.5pt}
  \hangindent=1.2em\hangafter=1
  {\small(\(\Delta\) Qh7\#)}\par
  \vspace{3.5pt}
  \textbf{1...gxh5}\par
  \vspace{3.5pt}
  \hangindent=1.2em\hangafter=1
  {\small(1...Nf6 2.~Bxf6\evalww\ or 1...h6 2.~Qxh6\evalww)}\par
  \vspace{3.5pt}
  \textbf{2.~Bxh7\#}\ptbadge{1 point}%
}

\solutioncard{Ex. 2-6}{A.~Gaensmantel -- W.~Eff}{Eppingen 1988 \textbullet\ Damiano's mate}{%
  \textbf{1.~Rh8+!!}\ptbadge{2 points}\par
  \vspace{3.5pt}
  \hangindent=1.2em\hangafter=1
  {\small 1.~g6 (only 1 point) is less precise: 1...f5 2.~Qg4 Qa5!? 3.~Qh3 (or 3.~Rh8+ Kxh8 4.~Qh3+ Kg8 5.~Qxh4 Re8 6.~Qh7+ Kf8) 3...Qxc3+! 4.~Qxc3 b4\evalbb. Another sub-optimal try is 1.~Qh5 (also 1 point), giving Black counterplay after 1...Qa5 2.~g6 Qxc3+ 3.~Kf1 fxg2+ 4.~Kxf2 Qxd4+ 5.~Ke3 Qb2+ 6.~Kf3 Nxe5+ 7.~Kg3 Nxg6\evaleq.}\par
  \vspace{3.5pt}
  \hangindent=1.2em\hangafter=1
  {\small After 1.~Rh8+!! White has a forced mate: 1...Kxh8 (or 1...f7 2.~Qh5+ g6 3.~Qh7+ Ke8 4.~Qxg6\#) 2.~Qh5+ Kg8 3.~g6 f5 4.~Qh7+ Kf8 5.~Qh8\#.}%
}

\end{multicols}

\clearpage

% =========================================================================
% Solutions Page 2: Exercises 2-7 to 2-12 & Scoring Rubric
% =========================================================================
\vspace*{-0.35cm}
\section*{Solutions (continued)}
\addcontentsline{toc}{subsection}{Exercises 2-7 to 2-12 \& Scoring Rubric}
\vspace*{-0.2cm}

\setlength{\multicolsep}{2pt}
\begingroup
\renewcommand{\solutioncard}[4]{%
  \begin{minipage}{\linewidth}
  \raggedright
  \noindent{\large\bfseries #1}\quad\textbf{#2}\par
  \vspace{1.5pt}
  \noindent{\small\textit{#3}}\par
  \vspace{2.5pt}
  #4\par
  \end{minipage}
  \vspace{0.14cm}\par
}
\begin{multicols}{2}
\raggedright

\solutioncard{Ex. 2-7}{H.~Spatz -- A.~Lund}{Bavaria 1989 \textbullet\ Greco's mate}{%
  \textbf{1.~Ng5!\evalww}\ptbadge{1 point}\par
  \vspace{3.5pt}
  \hangindent=1.2em\hangafter=1
  {\small\textbf{1...O-O?!} leads to immediate loss. Black would do better to sacrifice a pawn: 1...d5 2.~exd5\evalww. \textbf{2.~Qh5\evalww\ h6 3.~Nxf7 Bxf2+} (or 3...Rxf7 4.~Bxf7+ Kh7 5.~O-O\evalww) \textbf{4.~Kd1!} This is even stronger than taking the bishop. \textbf{4...Bg4+ 5.~Qxg4 Rxf7 6.~Bxf7+ Kxf7 7.~Rf1\evalww} White wins the pinned bishop with a decisive advantage.}%
}

\solutioncard{Ex. 2-8}{Johelsson -- Belawenez}{Correspondence Olympiad 1979 \textbullet\ Pillsbury's mate}{%
  \textbf{1...Qf3!!}\par
  \vspace{3.5pt}
  \hangindent=1.2em\hangafter=1
  {\small(\(\Delta\) Qg2\#) 1...Bxg2 is not so good, due to 2.~f4!\evalinf\ (not 2.~Kxg2 Rg5+ 3.~Kh3 Qf3+ 4.~Kh4 Qg4\#). After 1...Rg5? comes 2.~f3\evalww.}\par
  \vspace{3.5pt}
  \textbf{2.~gxf3 Rg5+ 3.~Kh1 Bxf3\#}\ptbadge{2 points}%
}

\solutioncard{Ex. 2-9}{P.~Svedenborg -- A.~Berglund}{Norway 1992 \textbullet\ Blackburne's mate}{%
  \textbf{1.~Qxh5!!\evalww}\ptbadge{2 points}\par
  \vspace{3.5pt}
  \hangindent=1.2em\hangafter=1
  {\small(\(\Delta\) Qh7\#) Black resigned. If 1...Bxe5 then 2.~Qxh7\#, or if 1...h6 then 2.~Qxg6\evalww. And if 1...gxh5 then 2.~Bxh7+ Kh8 3.~Ng6\#. If you chose the less incisive 1.~Nxh7!?, you only get 1 point. Black can try 1...Rxf4, although after 2.~Nxg6 White is still winning.}%
}

\columnbreak

\solutioncard{Ex. 2-10}{G.~Buckley -- N.N.}{London 1840 \textbullet\ Legal's mate}{%
  \textbf{1.~Nxe5!}\ptbadge{2 points}\par
  \vspace{3.5pt}
  \hangindent=1.2em\hangafter=1
  {\small Equally good is 1.~Nxd4! Bxd1 2.~Bb5+ (2 points) 2...Qd7 (2...c6 loses to 3.~Bxd8\evalww\ or 3.~Nxc6) 3.~Bxd7+ Kxd7 4.~Bxe7 Bxe7 5.~Nf5\evalww.}\par
  \vspace{3.5pt}
  \textbf{1...Bxd1? 2.~Nf6+! gxf6 3.~Bxf7\#}\par
  \vspace{3.5pt}
  \hangindent=1.2em\hangafter=1
  {\small 1...dxe5 2.~Qxg4 is more stubborn, but leaves White with a winning material advantage.}%
}

\solutioncard{Ex. 2-11}{P.~Jirovsky -- Z.~Adamek}{Mlada Boleslav 1992 \textbullet\ Lolli's mate}{%
  \textbf{1.~Nf3!}\ptbadge{1 point}\par
  \vspace{3.5pt}
  \hangindent=1.2em\hangafter=1
  {\small\textbf{1...Qf8} (A tougher response is 1...g5 2.~Nxg5 Rxg5 3.~Qxg5\evalww. If 1...Qxf6, then 2.~Ng5 Qg7 3.~Nxf7\evalww.)}\par
  \vspace{3.5pt}
  \textbf{2.~Ng5!!}\ptbadge{1 point}\par
  \vspace{3.5pt}
  \hangindent=1.2em\hangafter=1
  {\small And Black resigned, due to 2...Qxh6 3.~Nxf7\#. (Total: 2 points)}%
}

\solutioncard{Ex. 2-12}{B.~Horwitz -- L.~Bledow}{Berlin 1837 \textbullet\ Legal's mate}{%
  \textbf{1...Nxe4!!}\par
  \vspace{3.5pt}
  \hangindent=1.2em\hangafter=1
  {\small But not 1...Bxf2+? due to 2.~Nxf2!\evalww.}\par
  \vspace{3.5pt}
  \textbf{2.~Bxe7 Bxf2+ 3.~Kf1 Ng3\#}\ptbadge{2 points}%
}

\end{multicols}
\endgroup

\vspace{0.15cm}
\noindent{\Large\bfseries Scoring}\hfill{\normalsize\itshape (Maximum score: 20 points)}

\vspace{0.10cm}
{\centering
\renewcommand{\arraystretch}{1.15}
\begin{tabularx}{0.96\linewidth}{>{\raggedright\arraybackslash}m{4.2cm} >{\centering\arraybackslash}m{3.2cm} >{\raggedright\arraybackslash}X}
\toprule
\textbf{Score} & \textbf{Classification} & \textbf{Guidance} \\
\midrule
17 points and above & \textbf{Excellent} & Mastered all fundamental mating motifs. \\
\midrule[0.3pt]
14 points and above & \textbf{Good} & Solid pattern recognition; review multi-step variations. \\
\midrule[0.3pt]
11 points & \textbf{Pass mark} & Meets standard requirements. \\
\bottomrule
\end{tabularx}\par
}

\vspace{0.12cm}
{\centering
\small\itshape If you scored less than 11 points, it is recommended to read the chapter again and repeat the exercises solved incorrectly.\par
}

\end{document}
"""

def main():
    color_tex = os.path.join(CH_DIR, "Chapter02_Mating_motifs_2.tex")
    gray_tex = os.path.join(CH_DIR, "Chapter02_Mating_motifs_2_grayscale.tex")

    with open(color_tex, "w", encoding="utf-8") as f:
        f.write(TEMPLATE_TEX.replace("__IMG_DIR__", "build/diagrams"))
    print(f"Generated {color_tex}")

    with open(gray_tex, "w", encoding="utf-8") as f:
        f.write(TEMPLATE_TEX.replace("__IMG_DIR__", "build/diagrams_grayscale"))
    print(f"Generated {gray_tex}")

if __name__ == "__main__":
    main()
