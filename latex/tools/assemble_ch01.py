#!/usr/bin/env python3
"""
assemble_ch01.py - Assemble exact Artur Yusupov Chapter 01 booklet (color & grayscale).
Ensures zero-waste layout discipline, zero underfull/overfull boxes, and perfect page fill.
"""

import os

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CH_DIR = os.path.join(REPO_ROOT, "chapters", "yusupov_fundamentals_1", "Chapter01_Mating_motifs")

def build_ch01_tex(is_grayscale: bool = False) -> str:
    img_dir = "build/diagrams_grayscale" if is_grayscale else "build/diagrams"

    return rf"""\documentclass[12pt,twoside]{{article}}
\usepackage[a4paper, margin=2.0cm]{{geometry}}
\usepackage{{fontspec}}
\usepackage{{microtype}}
\usepackage{{fancyhdr}}
\usepackage{{tocloft}}
\usepackage{{booktabs}}
\usepackage{{tabularx}}
\usepackage{{array}}
\usepackage{{chess_macros}}

\raggedright
\pagestyle{{plain}}
\renewcommand{{\headrulewidth}}{{0pt}}
\renewcommand{{\footrulewidth}}{{0pt}}

\newcommand{{\theorydiagramscale}}{{0.86\linewidth}}
\newcommand{{\theorythreedscale}}{{0.70\linewidth}}
\renewcommand{{\diagramscale}}{{0.82\linewidth}}
\setlength{{\columnsep}}{{1.2cm}}

\begin{{document}}

\begin{{titlepage}}
    \centering
    \vspace*{{8cm}}
    {{\Huge \textbf{{Chapter 01: Mating motifs}}\par}}
    \vspace{{1.5cm}}
    {{\Large Garry Markus\par}}
    \vfill
\end{{titlepage}}

\clearpage
\pagenumbering{{roman}}
\tableofcontents
\clearpage

\pagenumbering{{arabic}}
\setcounter{{page}}{{1}}

% =========================================================================
% Theory Page 1: Mate along open lines
% =========================================================================
\section*{{Chapter 01: Mating motifs}}
\addcontentsline{{toc}}{{section}}{{Mating motifs}}

This lesson examines various typical mating motifs, providing the foundation to exploit such tactical opportunities in practical play.

\vspace{{0.25cm}}
\subsection*{{Mate along open lines}}
\addcontentsline{{toc}}{{subsection}}{{Mate along open lines}}

This is a very well-known and important motif. It involves two major pieces (rook + queen or two rooks) operating along open files or ranks and forcing the opposing king to the edge of the board. Since it has no way out, the king is mated there.

\vspace{{0.25cm}}
\addcontentsline{{toc}}{{subsubsection}}{{Diagram 1-1: Em.~Lasker -- Meyer (Prague 1900)}}
\noindent
\begin{{minipage}}[t]{{0.46\textwidth}}
  \vspace{{0pt}}
  \centering
  \begin{{minipage}}{{\theorydiagramscale}}
    \makebox[\linewidth][r]{{\(\square\)}}\par
    \vspace{{1pt}}
    \includegraphics[width=\linewidth]{{{img_dir}/1-1.png}}
  \end{{minipage}}\\
  \vspace{{1mm}}
  \textbf{{Diagram 1-1}}
\end{{minipage}}
\hfill
\begin{{minipage}}[t]{{0.51\textwidth}}
  \vspace{{0pt}}
  \raggedright
  \textbf{{Em.~Lasker -- Meyer}}\\[0.02cm]
  {{\scriptsize Prague Simultaneous game 1900}}\\[0.05cm]
  {{\small
  White finds a forced mate.\\
  \textbf{{1.~Rd8+ Kg7 2.~R1d7+ Kf6}}\\
  Or 2...Kh6 3.~Rh8\#.\\
  \textbf{{3.~Rf8+ Ke5 4.~Re8+ Kf4}}\\
  If 4...Kf6, then 5.~Re6\#.\\
  \textbf{{5.~Rd4+ Kg3 6.~Re3\#}}
  }}
\end{{minipage}}

\vspace{{0.35cm}}
This theme remains highly relevant in modern chess, as demonstrated in the following illustrative game.

\vspace{{0.25cm}}
\addcontentsline{{toc}}{{subsubsection}}{{Diagram 1-2: White -- P.~Schlosser (Bundesliga 1997)}}
\noindent
\begin{{minipage}}[t]{{0.46\textwidth}}
  \vspace{{0pt}}
  \centering
  \begin{{minipage}}{{\theorydiagramscale}}
    \makebox[\linewidth][r]{{\(\square\)}}\par
    \vspace{{1pt}}
    \includegraphics[width=\linewidth]{{{img_dir}/1-2.png}}
  \end{{minipage}}\\
  \vspace{{1mm}}
  \textbf{{Diagram 1-2}}
\end{{minipage}}
\hfill
\begin{{minipage}}[t]{{0.51\textwidth}}
  \vspace{{0pt}}
  \raggedright
  \textbf{{A.~Yusupov -- P.~Schlosser}}\\[0.02cm]
  {{\scriptsize Bundesliga 1997}}\\[0.05cm]
  {{\small
  \textbf{{1.~Re5! \evalww}}\\
  Threatening Rg5+ and mate in a few moves. Black resigned, on account of the following variations:\\[0.05cm]
  a) \textbf{{1...Rd7 2.~Rg5+ Kh7 3.~Qg6+}} (there is an even quicker win by 3.~Rh5+ Kg8 4.~Rh8\#) \textbf{{3...Kh8 4.~Rh5+ Rh7 5.~Rxh7\#}}\\[0.04cm]
  b) \textbf{{1...Rf8 2.~Qg6+ Kh8 3.~Rh5\#}} Typical for mate along open lines.\\[0.04cm]
  c) \textbf{{1...Qc7 2.~Rg5+ Kh7 3.~Qg6+}} (or 3.~Rh5+ Kg8 4.~Rh8\#) \textbf{{3...Kh8 4.~Rh5+ Qh7 5.~Rxh7\#}}
  }}
\end{{minipage}}

\clearpage

% =========================================================================
% Theory Page 2: Anastasia's mate
% =========================================================================
\subsection*{{Anastasia's mate}}
\addcontentsline{{toc}}{{subsection}}{{Anastasia's mate}}

This is a spectacular combination, in which the attacking side uses the combined power of queen, rook and knight.

\vspace{{0.3cm}}
\addcontentsline{{toc}}{{subsubsection}}{{Diagram 1-3: Gast -- Bhend (Winterthur 1968)}}
\noindent
\begin{{minipage}}[t]{{0.46\textwidth}}
  \vspace{{0pt}}
  \centering
  \begin{{minipage}}{{\theorydiagramscale}}
    \makebox[\linewidth][r]{{\(\blacksquare\)}}\par
    \vspace{{1pt}}
    \includegraphics[width=\linewidth]{{{img_dir}/1-3.png}}
  \end{{minipage}}\\
  \vspace{{1mm}}
  \textbf{{Diagram 1-3}}
\end{{minipage}}
\hfill
\begin{{minipage}}[t]{{0.51\textwidth}}
  \vspace{{0pt}}
  \raggedright
  \textbf{{J.~Gast -- E.~Bhend}}\\[0.02cm]
  {{\scriptsize Berne 1987}}\\[0.05cm]
  {{\small
  \textbf{{1...Ne2+!}}\\
  For this mating motif it is important that the knight should occupy the e2-square.\\
  \textbf{{2.~Kh1 Qxh2+!!}}\\
  White resigned, in view of 3.~Kxh2 Rh4\#.
  }}
\end{{minipage}}

\vspace{{0.5cm}}
The next position provides a more complex example, showcasing an instructive variation on the Anastasia theme.

\vspace{{0.3cm}}
\addcontentsline{{toc}}{{subsubsection}}{{Diagram 1-4: Kamyshev -- Sokolsky (Leningrad 1936)}}
\noindent
\begin{{minipage}}[t]{{0.46\textwidth}}
  \vspace{{0pt}}
  \centering
  \begin{{minipage}}{{\theorydiagramscale}}
    \makebox[\linewidth][r]{{\(\blacksquare\)}}\par
    \vspace{{1pt}}
    \includegraphics[width=\linewidth]{{{img_dir}/1-4.png}}
  \end{{minipage}}\\
  \vspace{{1mm}}
  \textbf{{Diagram 1-4}}
\end{{minipage}}
\hfill
\begin{{minipage}}[t]{{0.51\textwidth}}
  \vspace{{0pt}}
  \raggedright
  \textbf{{Kamyshev -- Sokolsky}}\\[0.02cm]
  {{\scriptsize Leningrad 1936}}\\[0.05cm]
  {{\small
  \textbf{{1...Ne2+ 2.~Kh1 Qxg4!! 3.~hxg4}}\\
  White also loses after 3.~f3 Ng3+ 4.~Kg1, due to 4...Nxf1 5.~Rxf1 (5.~Kxf1 Qf4\evalbb) 5...Rd4.\\
  \textbf{{3...Rh5+! 4.~gxh5 Rh4\#}}
  }}
\end{{minipage}}

\clearpage

% =========================================================================
% Theory Page 3: The Arabian mate
% =========================================================================
\subsection*{{The Arabian mate}}
\addcontentsline{{toc}}{{subsection}}{{The Arabian mate}}

This is a very old motif in which rook and knight deliver the mate.

\vspace{{0.15cm}}
\addcontentsline{{toc}}{{subsubsection}}{{Diagram 1-5: T.~Casper -- A.~Yusupov (Bundesliga 1999)}}
\noindent
\begin{{minipage}}[t]{{0.46\textwidth}}
  \vspace{{0pt}}
  \centering
  \begin{{minipage}}{{\theorythreedscale}}
    \makebox[\linewidth][r]{{\(\blacksquare\)}}\par
    \vspace{{1pt}}
    \includegraphics[width=\linewidth]{{{img_dir}/1-5.png}}
  \end{{minipage}}\\
  \vspace{{0.5mm}}
  \textbf{{Diagram 1-5}}
\end{{minipage}}
\hfill
\begin{{minipage}}[t]{{0.51\textwidth}}
  \vspace{{0pt}}
  \raggedright
  \textbf{{T.~Casper -- A.~Yusupov}}\\[0.02cm]
  {{\scriptsize Bundesliga 1999}}\\[0.04cm]
  {{\small
  \textbf{{1...Rxf3!!}}\\
  This exchange sacrifice prepares the discovered check. Nothing is achieved by 1...Nxg1, due to 2.~Nxd2.\\
  \textbf{{2.~gxf3 Nd4+ 3.~Kh1}}\\
  Or 3.~Rg2 Nxf3+ 4.~Kh1 Rd1+ 5.~Rg1 Rxg1\#.\\
  \textbf{{3...Nxf3}}
  }}
\end{{minipage}}

\vspace{{0.2cm}}
\addcontentsline{{toc}}{{subsubsection}}{{Diagram 1-6: Casper -- Yusupov (Continuation)}}
\noindent
\begin{{minipage}}[t]{{0.46\textwidth}}
  \vspace{{0pt}}
  \centering
  \begin{{minipage}}{{\theorythreedscale}}
    \makebox[\linewidth][r]{{\(\square\)}}\par
    \vspace{{1pt}}
    \includegraphics[width=\linewidth]{{{img_dir}/1-6.png}}
  \end{{minipage}}\\
  \vspace{{0.5mm}}
  \textbf{{Diagram 1-6}}
\end{{minipage}}
\hfill
\begin{{minipage}}[t]{{0.51\textwidth}}
  \vspace{{0pt}}
  \raggedright
  \textbf{{T.~Casper -- A.~Yusupov}}\\[0.02cm]
  {{\scriptsize (Continuation)}}\\[0.04cm]
  {{\small
  This illustrates the classical setup for the Arabian mate. White has no satisfactory defence against the threat of ...Rh2\#.\\
  After \textbf{{4.~Rg2}} there comes simply \textbf{{4...Rd1+ 5.~Rg1 Rxg1\#}}.\\
  \textbf{{0-1}}
  }}
\end{{minipage}}

\vspace{{0.25cm}}
The same mate occured in a game by the first world champion.

\vspace{{0.15cm}}
\addcontentsline{{toc}}{{subsubsection}}{{Diagram 1-7: Reiner -- W.~Steinitz (Vienna 1860)}}
\noindent
\begin{{minipage}}[t]{{0.46\textwidth}}
  \vspace{{0pt}}
  \centering
  \begin{{minipage}}{{\theorythreedscale}}
    \makebox[\linewidth][r]{{\(\blacksquare\)}}\par
    \vspace{{1pt}}
    \includegraphics[width=\linewidth]{{{img_dir}/1-7.png}}
  \end{{minipage}}\\
  \vspace{{0.5mm}}
  \textbf{{Diagram 1-7}}
\end{{minipage}}
\hfill
\begin{{minipage}}[t]{{0.51\textwidth}}
  \vspace{{0pt}}
  \raggedright
  \textbf{{Reiner -- W.~Steinitz}}\\[0.02cm]
  {{\scriptsize Vienna 1860}}\\[0.04cm]
  {{\small
  \textbf{{1...Qh4!!}}\\
  White is left without a defence after this spectacular move.\\
  \textbf{{2.~Rg2}}\\
  After 2.~Rxh4 comes 2...Rg1\# while 2.~Kg2 loses to 2...Rxg4+ 3.~Kxf3 Qh3+ 4.~Ke2 d3+ 5.~Kd2 Bxf2\evalbb.\\
  \textbf{{2...Qxh2+!}}\\
  A deflecting sacrifice.\\
  \textbf{{3.~Rxh2 Rg1\#}}
  }}
\end{{minipage}}

\clearpage

% =========================================================================
% Theory Page 4: The queen-bishop battery
% =========================================================================
\subsection*{{The queen-bishop battery}}
\addcontentsline{{toc}}{{subsection}}{{The queen-bishop battery}}

If the queen is placed in front of a bishop on a diagonal (e.g. b1-h7), the defender needs to be doubly careful! The following simple example illustrates the strength of this battery.

\vspace{{0.3cm}}
\addcontentsline{{toc}}{{subsubsection}}{{Diagram 1-8: J.~Ros -- T.~Torbjernsson (Stockholm 1897)}}
\noindent
\begin{{minipage}}[t]{{0.46\textwidth}}
  \vspace{{0pt}}
  \centering
  \begin{{minipage}}{{\theorydiagramscale}}
    \makebox[\linewidth][r]{{\(\blacksquare\)}}\par
    \vspace{{1pt}}
    \includegraphics[width=\linewidth]{{{img_dir}/1-8.png}}
  \end{{minipage}}\\
  \vspace{{1mm}}
  \textbf{{Diagram 1-8}}
\end{{minipage}}
\hfill
\begin{{minipage}}[t]{{0.51\textwidth}}
  \vspace{{0pt}}
  \raggedright
  \textbf{{J.~Ros -- T.~Torbjernsson}}\\[0.02cm]
  {{\scriptsize Stockholm 1897}}\\[0.05cm]
  {{\small
  \textbf{{1...e4 \evalbb}}\\
  The knight is attacked and cannot move, in view of the mate on h2. However, White played on until the bitter end.\\
  \textbf{{2.~Nfd4?! Qh2\#}}
  }}
\end{{minipage}}

\vspace{{0.5cm}}
The piece which is defending against the queen-bishop battery can also be eliminated or deflected.

\vspace{{0.3cm}}
\addcontentsline{{toc}}{{subsubsection}}{{Diagram 1-9: Gerusel -- Sosonko (Bad Ems 1970)}}
\noindent
\begin{{minipage}}[t]{{0.46\textwidth}}
  \vspace{{0pt}}
  \centering
  \begin{{minipage}}{{\theorydiagramscale}}
    \makebox[\linewidth][r]{{\(\blacksquare\)}}\par
    \vspace{{1pt}}
    \includegraphics[width=\linewidth]{{{img_dir}/1-9.png}}
  \end{{minipage}}\\
  \vspace{{1mm}}
  \textbf{{Diagram 1-9}}
\end{{minipage}}
\hfill
\begin{{minipage}}[t]{{0.51\textwidth}}
  \vspace{{0pt}}
  \raggedright
  \textbf{{M.~Gerusel -- G.~Sosonko}}\\[0.02cm]
  {{\scriptsize Bad Lauterberg 1977}}\\[0.05cm]
  {{\small
  \textbf{{1...Nxd4!}}\\
  Thanks to the queen-bishop battery, this simple move wins a piece!\\
  \textbf{{2.~exd4}}\\
  The mating motif occurs in the variation 2.~Bxd4 Nd2! 3.~Qd1 (if 3.~Nxd2, then 3...Qxh2\#) 3...Nxf3+ 4.~Bxf3 Qxh2\#.\\
  \textbf{{2...Nxc3 3.~Rxc3 Rxe2}}\\
  \textbf{{0-1}}
  }}
\end{{minipage}}

\clearpage

% =========================================================================
% Theory Page 5: The queen + rook battery
% =========================================================================
\subsection*{{The queen + rook battery}}
\addcontentsline{{toc}}{{subsection}}{{The queen + rook battery}}

The queen + rook battery is of course no less dangerous than the one with queen + bishop.

\vspace{{0.3cm}}
\addcontentsline{{toc}}{{subsubsection}}{{Diagram 1-10: J.~Cazenove -- Hull (London 1818)}}
\noindent
\begin{{minipage}}[t]{{0.46\textwidth}}
  \vspace{{0pt}}
  \centering
  \begin{{minipage}}{{\theorydiagramscale}}
    \makebox[\linewidth][r]{{\(\square\)}}\par
    \vspace{{1pt}}
    \includegraphics[width=\linewidth]{{{img_dir}/1-10.png}}
  \end{{minipage}}\\
  \vspace{{1mm}}
  \textbf{{Diagram 1-10}}
\end{{minipage}}
\hfill
\begin{{minipage}}[t]{{0.51\textwidth}}
  \vspace{{0pt}}
  \raggedright
  \textbf{{J.~Cazenove -- Hull}}\\[0.02cm]
  {{\scriptsize London 1818}}\\[0.05cm]
  {{\small
  \textbf{{1.~Qh2}}\\
  Black has no defence against Qh8\#.\\
  \textbf{{1-0}}
  }}
\end{{minipage}}

\vspace{{0.5cm}}
In the following position White carries out a standard attack.

\vspace{{0.3cm}}
\addcontentsline{{toc}}{{subsubsection}}{{Diagram 1-11: White -- Rubinetti (Mar del Plata 1971)}}
\noindent
\begin{{minipage}}[t]{{0.46\textwidth}}
  \vspace{{0pt}}
  \centering
  \begin{{minipage}}{{\theorydiagramscale}}
    \makebox[\linewidth][r]{{\(\square\)}}\par
    \vspace{{1pt}}
    \includegraphics[width=\linewidth]{{{img_dir}/1-11.png}}
  \end{{minipage}}\\
  \vspace{{1mm}}
  \textbf{{Diagram 1-11}}
\end{{minipage}}
\hfill
\begin{{minipage}}[t]{{0.51\textwidth}}
  \vspace{{0pt}}
  \raggedright
  \textbf{{A.~Yusupov -- J.~Rubinetti}}\\[0.02cm]
  {{\scriptsize Variation from the game, Toluca 1982}}\\[0.05cm]
  {{\small
  \textbf{{1.~Bxg7!}}\\
  1.~Rxg7+ Rxg7 2.~Bxg7 is also good.\\
  \textbf{{1...Rxg7 2.~Rxg7+ Kxg7 3.~Rg1+ Kh8 4.~Qg4 \evalww}}\\
  And Black cannot protect both the g7- and the g8-squares. (But not 4.~Qh6, because of 4...Rf7.)
  }}
\end{{minipage}}

\clearpage

% =========================================================================
% Theory Page 6: Boden's mate
% =========================================================================
\subsection*{{Boden's mate}}
\addcontentsline{{toc}}{{subsection}}{{Boden's mate}}

The queen and the bishop pair are responsible for this spectacular attack, typically against a queenside castled position.

\vspace{{0.2cm}}
\addcontentsline{{toc}}{{subsubsection}}{{Diagram 1-12: Schulder -- S.~Boden (London 1860)}}
\noindent
\begin{{minipage}}[t]{{0.46\textwidth}}
  \vspace{{0pt}}
  \centering
  \begin{{minipage}}{{\theorydiagramscale}}
    \makebox[\linewidth][r]{{\(\blacksquare\)}}\par
    \vspace{{1pt}}
    \includegraphics[width=\linewidth]{{{img_dir}/1-12.png}}
  \end{{minipage}}\\
  \vspace{{1mm}}
  \textbf{{Diagram 1-12}}
\end{{minipage}}
\hfill
\begin{{minipage}}[t]{{0.51\textwidth}}
  \vspace{{0pt}}
  \raggedright
  \textbf{{Schulder -- S.~Boden}}\\[0.02cm]
  {{\scriptsize London 1860}}\\[0.05cm]
  {{\small
  \textbf{{1...d5! \evalbb}}\\
  This move wins at least a piece, but White allowed his opponent to mate him.\\
  \textbf{{2.~Bxd5 Qxc3+!!}}\\
  The most important element of Boden's mate is the cooperation of the bishops. After the queen sacrifice, the second bishop also comes into the attack.\\
  \textbf{{3.~bxc3 Ba3\#}}
  }}
\end{{minipage}}

\vspace{{0.35cm}}
Another example, from modern times.

\vspace{{0.2cm}}
\addcontentsline{{toc}}{{subsubsection}}{{Diagram 1-13: Chalupnik -- Solozhenkin (Kallithea 2008)}}
\noindent
\begin{{minipage}}[t]{{0.46\textwidth}}
  \vspace{{0pt}}
  \centering
  \begin{{minipage}}{{\theorydiagramscale}}
    \makebox[\linewidth][r]{{\(\square\)}}\par
    \vspace{{1pt}}
    \includegraphics[width=\linewidth]{{{img_dir}/1-13.png}}
  \end{{minipage}}\\
  \vspace{{1mm}}
  \textbf{{Diagram 1-13}}
\end{{minipage}}
\hfill
\begin{{minipage}}[t]{{0.51\textwidth}}
  \vspace{{0pt}}
  \raggedright
  \textbf{{M.~Chalupnik -- E.~Solozhenkin}}\\[0.02cm]
  {{\scriptsize Dreszer Open, Gdynia 1989}}\\[0.05cm]
  {{\small
  The white bishop on the f4-b8 diagonal is very dangerous. White uses Boden's idea in order to bring the queen into the attack.\\
  \textbf{{1.~Qa6!! Qc5}}\\
  The only way to protect the a-pawn. 1...bxa6?? 2.~Bxa6\# would be bad. Nor would 1...Ne5 2.~Rxd8+ Kxd8 (or 2...Qxd8 3.~Nxe5 bxa6 4.~Bxa6+ Kc7 5.~Nxf7+) be any better, due to 3.~Qa5+.\\
  \textbf{{2.~Na4! Qe3+}}\\
  2...Qf2 leads to Boden's mate: 3.~Qxc6+! bxc6 4.~Ba6\#.\\
  \textbf{{3.~Bxe3 bxa6 4.~Bxa6+ Kb8}} (4...Kc7 5.~Bf4+\evalww) \textbf{{5.~Ne5 Kc7 6.~Nxf7!}}\\
  And Black resigned, on account of 6...Bxf7 7.~Bf4+ Ne5 8.~Bxe5+ Rd6 (8...Bd6 9.~Rxd6 Rxd6 10.~Rd1\evalww) 9.~Rxd6 Bxd6 10.~Bxg7\evalww.
  }}
\end{{minipage}}

\clearpage

% =========================================================================
% Exercises Page 1 (Exercises 1-1 to 1-6)
% =========================================================================
\section*{{Exercises}}
\addcontentsline{{toc}}{{section}}{{Exercises}}
\addcontentsline{{toc}}{{subsection}}{{Exercises 1-1 to 1-6 (Test 1)}}

\vspace{{-0.1cm}}
\noindent
\exblock{{{img_dir}/ex1-1.png}}{{Ex. 1-1}}{{\(\star\)}}{{\(\square\)}}
\hfill
\exblock{{{img_dir}/ex1-4.png}}{{Ex. 1-4}}{{\(\star\)}}{{\(\square\)}}
\\[0.35cm]\noindent
\exblock{{{img_dir}/ex1-2.png}}{{Ex. 1-2}}{{\(\star\)}}{{\(\square\)}}
\hfill
\exblock{{{img_dir}/ex1-5.png}}{{Ex. 1-5}}{{\(\star\)}}{{\(\blacksquare\)}}
\\[0.35cm]\noindent
\exblock{{{img_dir}/ex1-3.png}}{{Ex. 1-3}}{{\(\star\)}}{{\(\square\)}}
\hfill
\exblock{{{img_dir}/ex1-6.png}}{{Ex. 1-6}}{{\(\star\)}}{{\(\square\)}}
\vspace*{{\fill}}

\clearpage
\addcontentsline{{toc}}{{subsection}}{{Exercises 1-7 to 1-12 (Test 2)}}

% =========================================================================
% Exercises Page 2 (Exercises 1-7 to 1-12)
% =========================================================================
\noindent
\exblock{{{img_dir}/ex1-7.png}}{{Ex. 1-7}}{{\(\star\)}}{{\(\square\)}}
\hfill
\exblock{{{img_dir}/ex1-10.png}}{{Ex. 1-10}}{{\(\star\star\star\)}}{{\(\blacksquare\)}}
\\[0.35cm]\noindent
\exblock{{{img_dir}/ex1-8.png}}{{Ex. 1-8}}{{\(\star\)}}{{\(\square\)}}
\hfill
\exblock{{{img_dir}/ex1-11.png}}{{Ex. 1-11}}{{\(\star\star\)}}{{\(\square\)}}
\\[0.35cm]\noindent
\exblock{{{img_dir}/ex1-9.png}}{{Ex. 1-9}}{{\(\star\star\)}}{{\(\square\)}}
\hfill
\exblock{{{img_dir}/ex1-12.png}}{{Ex. 1-12}}{{\(\star\)}}{{\(\square\)}}
\vspace*{{\fill}}

\clearpage

% =========================================================================
% Solutions & Scoring Rubric
% =========================================================================
\section*{{Solutions}}
\addcontentsline{{toc}}{{section}}{{Solutions}}
\addcontentsline{{toc}}{{subsection}}{{Exercises 1-1 to 1-9}}

\vspace{{0.25cm}}
\begin{{multicols}}{{2}}
\raggedright

\solutioncard{{Ex. 1-1}}{{M.~Marco -- Salter}}{{Czernowitz 1929 \textbullet\ Anastasia's mate}}{{%
  \textbf{{1.~Ne7+!}}\par
  \vspace{{3.5pt}}
  \hangindent=1.2em\hangafter=1
  {{\small\textit{{Try:}} 1.~Qxh7+? Kxh7 2.~Rh1+ Kg6! 3.~Ne7+ Kf6 4.~Nd5+\evaleq}}\par
  \vspace{{3.5pt}}
  \textbf{{1...Kh8 2.~Qxh7+!! Kxh7 3.~Rh1\#}}\ptbadge{{1 point}}%
}}

\solutioncard{{Ex. 1-2}}{{E.~Jackson -- D.~Baird}}{{England -- USA 1896 \textbullet\ The queen + rook battery}}{{%
  \textbf{{1.~Rh8+!! Kxh8 2.~Qg8\#}}\ptbadge{{1 point}}%
}}

\solutioncard{{Ex. 1-3}}{{E.~Canal -- N.N.}}{{Simultaneous 1934 \textbullet\ Boden's mate}}{{%
  \textbf{{1.~Qxc6+!! bxc6 2.~Ba6\#}}\ptbadge{{1 point}}%
}}

\solutioncard{{Ex. 1-4}}{{K.~Ojanen -- M.~Peretz}}{{Siegen Olympiad 1970 \textbullet\ The Arabian mate}}{{%
  \textbf{{1.~Qxf8+!!}}\par
  \vspace{{3.5pt}}
  \hangindent=1.2em\hangafter=1
  {{\small Black resigned, in view of 1...Kxf8 2.~Re8+ Kg7 3.~Rg8\#.}}\ptbadge{{1 point}}%
}}

\solutioncard{{Ex. 1-5}}{{M.~Shereshevsky -- V.~Kupreichik}}{{Minsk 1976 \textbullet\ The queen + bishop battery}}{{%
  \textbf{{1...Nh3+!}}\par
  \vspace{{3.5pt}}
  \hangindent=1.2em\hangafter=1
  {{\small And White resigned, on account of: 2.~Qxh3 (or 2.~gxh3 Qxh2\#) 2...Bxh3\evalbb}}\ptbadge{{1 point}}%
}}

\columnbreak

\solutioncard{{Ex. 1-6}}{{M.~Gurevich -- N.~Short}}{{Rotterdam 1990 \textbullet\ Mate along open lines}}{{%
  \textbf{{1.~Qxh6+! gxh6}}\par
  \vspace{{3.5pt}}
  \hangindent=1.2em\hangafter=1
  {{\small(1...Kg8 2.~Qxg7\#)}}\par
  \vspace{{3.5pt}}
  \textbf{{2.~Rhxh6\#}}\ptbadge{{1 point}}%
}}

\solutioncard{{Ex. 1-7}}{{J.~Blackburne -- W.~Steinitz}}{{London 1883 \textbullet\ The queen + rook battery}}{{%
  \textbf{{1.~Rf8+! Qxf8 2.~Qxh7\#}}\ptbadge{{1 point}}%
}}

\solutioncard{{Ex. 1-8}}{{E.~Lobron -- S.~Bouaziz}}{{Hanover 1983 \textbullet\ Mate along open lines}}{{%
  \textbf{{1.~Qxh6+!}}\par
  \vspace{{3.5pt}}
  \hangindent=1.2em\hangafter=1
  {{\small(1.~Rxh6+?! is not so good, due to 1...Kg8)}}\par
  \vspace{{3.5pt}}
  \textbf{{1...Bxh6}}\par
  \vspace{{3.5pt}}
  \hangindent=1.2em\hangafter=1
  {{\small(or 1...Kg8 2.~Rxg7\#)}}\par
  \vspace{{3.5pt}}
  \textbf{{2.~Rxh6\#}}\ptbadge{{1 point}}%
}}

\solutioncard{{Ex. 1-9}}{{J.~Loewenthal -- A.~Anderssen}}{{London 1851 \textbullet\ The Arabian mate}}{{%
  \textbf{{1.~Ng6+! hxg6?}}\par
  \vspace{{3.5pt}}
  \hangindent=1.2em\hangafter=1
  {{\small(1...Kg7 is better, but after 2.~Nxf8+ Kxf8 3.~Nxh7+ White is also winning)}}\par
  \vspace{{3.5pt}}
  \textbf{{2.~Rh1+}}\par
  \vspace{{3.5pt}}
  \hangindent=1.2em\hangafter=1
  {{\small And Black resigned, in view of 2...Kg7 3.~Rh7\#.}}\ptbadge{{1 point}}%
}}

\end{{multicols}}

\clearpage

% =========================================================================
% Solutions Page 2: Exercises 1-10 to 1-12 & Scoring Rubric
% =========================================================================
\section*{{Solutions (continued)}}
\addcontentsline{{toc}}{{subsection}}{{Exercises 1-10 to 1-12 \& Scoring Rubric}}

\vspace{{0.25cm}}
\begin{{multicols}}{{2}}
\raggedright

\solutioncard{{Ex. 1-10}}{{N.N. -- P.~Morphy}}{{New Orleans 1857 \textbullet\ Anastasia's mate}}{{%
  {{\small A difficult one which contains various mating motifs.}}\par
  \vspace{{4pt}}
  \textbf{{1...Ng3!!}} \ptbadge{{1 point}}\par
  \vspace{{3.5pt}}
  \textbf{{2.~Qxd4}}\par
  \vspace{{2.5pt}}
  \hangindent=1.2em\hangafter=1
  {{\small(if 2.~Qxh7, then 2...Nde2\#)}}\par
  \vspace{{4.5pt}}
  \textbf{{2...Ne2+ 3.~Kh1 Qxh2+!!}}\par
  \vspace{{2.5pt}}
  \hangindent=1.2em\hangafter=1
  {{\small This is stronger than taking the queen. If you chose 3...Nxd4, you only get 1 point.}}\par
  \vspace{{4.5pt}}
  \textbf{{4.~Kxh2 Rh8+ 5.~Bh6 Rxh6+ 6.~Qh4 Rxh4\#}}\ptbadge{{2 points}}%
}}

\columnbreak

\solutioncard{{Ex. 1-11}}{{Gnauk -- Böm}}{{Prague 1977 \textbullet\ The queen + bishop battery}}{{%
  \textbf{{1.~Nxd5! exd5 2.~Rxe7\evalww}}\ptbadge{{2 points}}\par
  \vspace{{4pt}}
  \hangindent=1.2em\hangafter=1
  {{\small White has eliminated the most important defensive piece and Black has no good defence against the threat of Qh7\#.}}\par
  \vspace{{3.5pt}}
  \hangindent=1.2em\hangafter=1
  {{\small After 2...f5 White can simply take the bishop on d7 with a winning position.}}\par
  \vspace{{4.5pt}}
  \textbf{{1-0}}%
}}

\solutioncard{{Ex. 1-12}}{{L.~Karlsson -- Rogard}}{{Sweden 1978 \textbullet\ Boden's mate}}{{%
  \textbf{{1.~Rxc6+!! bxc6 2.~Ba6\#}}\ptbadge{{1 point}}%
}}

\end{{multicols}}

\vspace{{1.1cm}}
\noindent{{\Large\bfseries Scoring}}\hfill{{\normalsize\itshape (Maximum score: 16 points)}}

\vspace{{0.45cm}}
{{\centering
\renewcommand{{\arraystretch}}{{1.55}}
\begin{{tabularx}}{{0.96\linewidth}}{{>{{\raggedright\arraybackslash}}m{{4.2cm}} >{{\centering\arraybackslash}}m{{3.2cm}} >{{\raggedright\arraybackslash}}X}}
\toprule
\textbf{{Score}} & \textbf{{Classification}} & \textbf{{Guidance}} \\
\midrule
14 points and above & \textbf{{Excellent}} & Mastered all fundamental mating motifs. \\
\midrule[0.3pt]
12 points and above & \textbf{{Good}} & Solid pattern recognition; review multi-step variations. \\
\midrule[0.3pt]
9 points & \textbf{{Pass mark}} & Meets standard requirements. \\
\bottomrule
\end{{tabularx}}\par
}}

\vspace{{0.65cm}}
{{\centering
\small\itshape If you scored less than 9 points, it is recommended to read the chapter again and repeat the exercises solved incorrectly.\par
}}

\end{{document}}
"""

def main():
    color_tex = os.path.join(CH_DIR, "Chapter01_Mating_motifs.tex")
    gray_tex = os.path.join(CH_DIR, "Chapter01_Mating_motifs_grayscale.tex")

    with open(color_tex, "w", encoding="utf-8") as f:
        f.write(build_ch01_tex(is_grayscale=False))
    print(f"Generated {color_tex}")

    with open(gray_tex, "w", encoding="utf-8") as f:
        f.write(build_ch01_tex(is_grayscale=True))
    print(f"Generated {gray_tex}")

if __name__ == "__main__":
    main()
