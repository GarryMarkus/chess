"""
tools/assemble_ch04_15p.py - Assemble 15-page Chapter 04 with standardized large chess boards (68-72mm)
and perfectly balanced content distribution across all 15 pages (zero half-empty pages).
"""

import os
import re

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def build_ch04_tex(is_grayscale: bool = False) -> str:
    img_dir = "build/diagrams_grayscale" if is_grayscale else "build/diagrams"
    
    return rf"""\documentclass[12pt,twoside]{{article}}
\usepackage[a4paper, margin=2.0cm]{{geometry}}
\usepackage{{fontspec}}
\usepackage{{microtype}}
\usepackage{{fancyhdr}}
\usepackage{{tocloft}}
\usepackage{{chess_macros}}

\raggedright
\pagestyle{{plain}}
\renewcommand{{\headrulewidth}}{{0pt}}
\renewcommand{{\footrulewidth}}{{0pt}}

\flushbottom

\newcommand{{\theorydiagramscale}}{{0.86\linewidth}}
\renewcommand{{\diagramscale}}{{0.83\linewidth}}

\begin{{document}}

\begin{{titlepage}}
    \centering
    \vspace*{{8cm}}
    {{\Huge \textbf{{Chapter 04: Exploiting weaknesses}}\par}}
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

\section*{{Chapter 04: Exploiting weaknesses}}
\addcontentsline{{toc}}{{section}}{{Exploiting weaknesses}}

\noindent
\textbf{{Contents:}} \quad \textbullet{{}} Weaknesses \quad \textbullet{{}} The emergence of weaknesses \quad \textbullet{{}} Occupying weak squares \quad \textbullet{{}} Basic rules \quad \textbullet{{}} Advantages of a direct attack on weaknesses

\vspace{{0.15cm}}
By a \textbf{{weakness}} (or a weak point) we mean a square or a pawn that cannot be defended by a pawn. Such weaknesses often arise when a pawn is pushed forward imprudently, leaving permanent holes in its wake. Weak squares constitute ideal outposts for pieces---especially knights, though bishops, rooks, and queens can also make devastating use of them to launch decisive assaults into the opponent's camp.

\vspace{{0.15cm}}
Direct attacks on weaknesses force the defender into passive positions, depriving them of counterplay and allowing the attacker to implement the \textbf{{Principle of Two Weaknesses}}: alternating threats between separate targets until the defense collapses.

\vspace{{0.2cm}}
\subsection*{{Weakness of the Dark Squares}}
\addcontentsline{{toc}}{{subsection}}{{Weakness of the Dark Squares}}

\vspace{{0.1cm}}
\noindent
\begin{{minipage}}[t]{{0.46\textwidth}}
  \vspace{{0pt}}
  \centering
  \begin{{minipage}}{{\theorydiagramscale}}
    \makebox[\linewidth][r]{{\(\square\)}}\par
    \vspace{{1pt}}
    \includegraphics[width=\linewidth]{{{img_dir}/4-1.png}}
  \end{{minipage}}\\
  \vspace{{1mm}}
  \textbf{{Diagram 4-1}}
\end{{minipage}}
\hfill
\begin{{minipage}}[t]{{0.51\textwidth}}
  \vspace{{0pt}}
  \raggedright
  \textbf{{M.~Euwe -- S.~Flohr}}\\[0.02cm]
  {{\scriptsize Amsterdam 1939}}\\[0.05cm]
  {{\small
  White exploits the severe dark-square weakness around Black's king.\\
  \textbf{{1.~Rc5!}}\\
  A surprising rook regrouping via the fifth rank to join the assault. Even a quiet move like 1.~a3 intending Rc3, Qf4, and Rh3 was winning.\\
  \textbf{{1...Qxa2}}\\
  If 1...Bxc5? 2.~dxc5 Qc7 3.~Qe3 followed by Qh6 wins easily as Black has no dark-squared bishop.\\
  \textbf{{2.~Rh5! e5 3.~dxe5 Be6 4.~Qf4 Qxb2 5.~Bf1 Be7 6.~Qh4 Bc5 7.~Rh6 a5 8.~Rd3!}}\\
  Mobilizing the reserves to guard f2 and mount unstoppable mating pressure.\\
  \textbf{{8...Bxf2+ 9.~Qxf2 Qxf2+ 10.~Kxf2 a4}}
  }}
\end{{minipage}}

\vspace{{0.25cm}}
\noindent
\begin{{minipage}}[t]{{0.46\textwidth}}
  \vspace{{0pt}}
  \centering
  \begin{{minipage}}{{\theorydiagramscale}}
    \makebox[\linewidth][r]{{\(\square\)}}\par
    \vspace{{1pt}}
    \includegraphics[width=\linewidth]{{{img_dir}/4-2.png}}
  \end{{minipage}}\\
  \vspace{{1mm}}
  \textbf{{Diagram 4-2}}
\end{{minipage}}
\hfill
\begin{{minipage}}[t]{{0.51\textwidth}}
  \vspace{{0pt}}
  \raggedright
  \textbf{{M.~Euwe -- S.~Flohr}}\\[0.02cm]
  {{\scriptsize (Position after 10...a4)}}\\[0.05cm]
  {{\small
  Black hopes his queenside passed pawn will provide counterplay, but even without queens White's attack on the weakened dark squares is decisive.\\
  \textbf{{11.~Be2!}}\\
  Threatening 12.~g4 and then Rdh3 or Rxh7 with forced mate.\\
  \textbf{{11...Ra5 12.~g4 Rxe5 13.~Bxe5 Bc4 14.~Rdh3 Bxe2 15.~Bf6 Re6 16.~e5 Bxg4 17.~Rxh7 Rxf6+ 18.~exf6}}\\
  The active rooks easily overwhelm Black's isolated pawns.\\
  \textbf{{1-0}}
  }}
\end{{minipage}}

\clearpage

\subsection*{{Creating an Outpost and the Principle of Two Weaknesses}}
\addcontentsline{{toc}}{{subsection}}{{Creating an Outpost and the Principle of Two Weaknesses}}

\vspace{{0.1cm}}
\noindent
\begin{{minipage}}[t]{{0.46\textwidth}}
  \vspace{{0pt}}
  \centering
  \begin{{minipage}}{{\theorydiagramscale}}
    \makebox[\linewidth][r]{{\(\square\)}}\par
    \vspace{{1pt}}
    \includegraphics[width=\linewidth]{{{img_dir}/4-3.png}}
  \end{{minipage}}\\
  \vspace{{1mm}}
  \textbf{{Diagram 4-3}}
\end{{minipage}}
\hfill
\begin{{minipage}}[t]{{0.51\textwidth}}
  \vspace{{0pt}}
  \raggedright
  \textbf{{Master Game 02}}\\[0.02cm]
  {{\scriptsize Bugojno 1986}}\\[0.05cm]
  {{\small
  White has an ideal square for his knight on c4. With his next move he establishes a second outpost on b6, preparing to open the b-file against a6.\\
  \textbf{{1.~a5!\evalpm{{}} Bh6 2.~Nc4 O-O 3.~c3 bxc3}}\\
  After 3...f5!? 4.~cxb4 cxb4 5.~Nb6!\evalpm{{}} the b4-pawn becomes backward.\\
  \textbf{{4.~bxc3 f5 5.~Rb1 fxe4 6.~Bxe4 Rf4 7.~Qe2 Bf8 8.~Nb6 Ra7}}
  }}
\end{{minipage}}

\vspace{{0.25cm}}
\noindent
\begin{{minipage}}[t]{{0.46\textwidth}}
  \vspace{{0pt}}
  \centering
  \begin{{minipage}}{{\theorydiagramscale}}
    \makebox[\linewidth][r]{{\(\square\)}}\par
    \vspace{{1pt}}
    \includegraphics[width=\linewidth]{{{img_dir}/4-4.png}}
  \end{{minipage}}\\
  \vspace{{1mm}}
  \textbf{{Diagram 4-4}}
\end{{minipage}}
\hfill
\begin{{minipage}}[t]{{0.51\textwidth}}
  \vspace{{0pt}}
  \raggedright
  \textbf{{Master Game 02}}\\[0.02cm]
  {{\scriptsize (Position after 8...Ra7)}}\\[0.05cm]
  {{\small
  \textbf{{9.~Nxc8!}}\\
  The knight was strong, but it blocked the b-file. Cashing it in opens the file for the rooks to concentrate on the backward a6-pawn.\\
  \textbf{{9...Qxc8 10.~Rb6 Be7 11.~g3 Rf8 12.~Kg2 Qd7 13.~Ra1!}}\\
  Prophylaxis before continuing expansion.\\
  \textbf{{13...Rfa8}}
  }}
\end{{minipage}}

\vspace{{0.25cm}}
\begin{{quote}}
\textit{{\textbf{{Positional Guideline:}} An outpost is not an end in itself; it serves as a springboard for active infiltration. If exchanging an entrenched piece unlocks open files for your heavy artillery against a static weakness, execute the trade decisively.}}
\end{{quote}}

\clearpage

\subsection*{{The Principle of Two Weaknesses in Action}}
\addcontentsline{{toc}}{{subsection}}{{The Principle of Two Weaknesses in Action}}

\vspace{{0.1cm}}
\noindent
\begin{{minipage}}[t]{{0.46\textwidth}}
  \vspace{{0pt}}
  \centering
  \begin{{minipage}}{{\theorydiagramscale}}
    \makebox[\linewidth][r]{{\(\square\)}}\par
    \vspace{{1pt}}
    \includegraphics[width=\linewidth]{{{img_dir}/4-5.png}}
  \end{{minipage}}\\
  \vspace{{1mm}}
  \textbf{{Diagram 4-5}}
\end{{minipage}}
\hfill
\begin{{minipage}}[t]{{0.51\textwidth}}
  \vspace{{0pt}}
  \raggedright
  \textbf{{Master Game 02}}\\[0.02cm]
  {{\scriptsize (Position after 13...Rfa8)}}\\[0.05cm]
  {{\small
  \textbf{{14.~h4!}}\\
  Tying Black down to the defense of a6 allows White to create a \textbf{{second weakness}} on the kingside.\\
  \textbf{{14...Bd8 15.~Rbb1 Rb7 16.~Rxb7 Qxb7}}
  }}
\end{{minipage}}

\vspace{{0.25cm}}
\noindent
\begin{{minipage}}[t]{{0.46\textwidth}}
  \vspace{{0pt}}
  \centering
  \begin{{minipage}}{{\theorydiagramscale}}
    \makebox[\linewidth][r]{{\(\square\)}}\par
    \vspace{{1pt}}
    \includegraphics[width=\linewidth]{{{img_dir}/4-6.png}}
  \end{{minipage}}\\
  \vspace{{1mm}}
  \textbf{{Diagram 4-6}}
\end{{minipage}}
\hfill
\begin{{minipage}}[t]{{0.51\textwidth}}
  \vspace{{0pt}}
  \raggedright
  \textbf{{Master Game 02}}\\[0.02cm]
  {{\scriptsize (Position after 16...Qxb7)}}\\[0.05cm]
  {{\small
  \textbf{{17.~h5!}}\\
  Now the second weakness appears in Black's camp. Opposite-colored bishops favor the attacker who commands the initiative.\\
  \textbf{{17...g5 18.~Qg4 Qe7 19.~h6!\evalww{{}} Rb8 20.~Bd3! Qf7 21.~Bxa6 Qxd5+ 22.~Kg1 e4 23.~Bc8! Qe5 24.~Qe6+ Kf8 25.~Qxe5 dxe5 26.~Bf5 Rb7 27.~a6 Ra7 28.~Bxe4 g4 29.~Bb7!}}\\
  Entombing Black's rook on a7 forever.\\
  \textbf{{29...Bg5 30.~Ra5 Be7 31.~Ra4 Kf7 32.~Rxg4 Bf8 33.~Kg2 Bxh6 34.~Kf3 Bf8 35.~Rh4 h6 36.~Ke4 Ke6 37.~c4 1-0}}
  }}
\end{{minipage}}

\vspace{{0.2cm}}
\begin{{quote}}
\textit{{\textbf{{Coach's Note:}} One weakness can frequently be defended by compact coordination; two weaknesses separated on opposite wings inevitably stretch defensive resources past the breaking point!}}
\end{{quote}}

\clearpage

\subsection*{{Controlling the Central Outpost d5}}
\addcontentsline{{toc}}{{subsection}}{{Controlling the Central Outpost d5}}

\vspace{{0.1cm}}
\noindent
\begin{{minipage}}[t]{{0.46\textwidth}}
  \vspace{{0pt}}
  \centering
  \begin{{minipage}}{{\theorydiagramscale}}
    \makebox[\linewidth][r]{{\(\square\)}}\par
    \vspace{{1pt}}
    \includegraphics[width=\linewidth]{{{img_dir}/4-7.png}}
  \end{{minipage}}\\
  \vspace{{1mm}}
  \textbf{{Diagram 4-7}}
\end{{minipage}}
\hfill
\begin{{minipage}}[t]{{0.51\textwidth}}
  \vspace{{0pt}}
  \raggedright
  \textbf{{M.~Botvinnik -- V.~Chekhover}}\\[0.02cm]
  {{\scriptsize Leningrad 1938}}\\[0.05cm]
  {{\small
  Although White has doubled c-pawns, his firm control over the central d5-outpost and active bishop give him an overwhelming positional grip.\\
  \textbf{{1.~Rd5! b6 2.~Rfd1 Na5 3.~h3 Rxd5 4.~Rxd5 Qe7 5.~Bg4 Qb7 6.~Bf5!}}
  }}
\end{{minipage}}

\vspace{{0.25cm}}
\noindent
\begin{{minipage}}[t]{{0.46\textwidth}}
  \vspace{{0pt}}
  \centering
  \begin{{minipage}}{{\theorydiagramscale}}
    \makebox[\linewidth][r]{{\(\blacksquare\)}}\par
    \vspace{{1pt}}
    \includegraphics[width=\linewidth]{{{img_dir}/4-8.png}}
  \end{{minipage}}\\
  \vspace{{1mm}}
  \textbf{{Diagram 4-8}}
\end{{minipage}}
\hfill
\begin{{minipage}}[t]{{0.51\textwidth}}
  \vspace{{0pt}}
  \raggedright
  \textbf{{M.~Botvinnik -- V.~Chekhover}}\\[0.02cm]
  {{\scriptsize (Position after 6.Bf5)}}\\[0.05cm]
  {{\small
  \textbf{{6...Qb8}}\\
  6...g6 is met by 7.~Bxg6 fxg6 8.~Qxg6+ Kf8 9.~Rd6\evalww{{}}.\\
  \textbf{{7.~Rd7 Rd8 8.~Qxe5! Nxc4 9.~Qxb8 Rxb8}}
  }}
\end{{minipage}}

\vspace{{0.25cm}}
\begin{{quote}}
\textit{{\textbf{{Central Domination:}} Rooks doubled on an open central file, backed by an unchallengeable outpost square, completely paralyze the opponent's counterplay and force tactical concessions.}}
\end{{quote}}

\clearpage

\subsection*{{Central Breakthrough and Tactical Defenses}}
\addcontentsline{{toc}}{{subsection}}{{Central Breakthrough and Tactical Defenses}}

\vspace{{0.05cm}}
\noindent
\begin{{minipage}}[t]{{0.46\textwidth}}
  \vspace{{0pt}}
  \centering
  \begin{{minipage}}{{\theorydiagramscale}}
    \makebox[\linewidth][r]{{\(\square\)}}\par
    \vspace{{1pt}}
    \includegraphics[width=\linewidth]{{{img_dir}/4-9.png}}
  \end{{minipage}}\\
  \vspace{{1mm}}
  \textbf{{Diagram 4-9}}
\end{{minipage}}
\hfill
\begin{{minipage}}[t]{{0.51\textwidth}}
  \vspace{{0pt}}
  \raggedright
  \textbf{{M.~Botvinnik -- V.~Chekhover}}\\[0.02cm]
  {{\scriptsize (Position after 9...Rxb8)}}\\[0.05cm]
  {{\small
  \textbf{{10.~Be4!}}\\
  Coordinating against f7 while keeping Black's knight stranded.\\
  \textbf{{10...Na3 11.~Bd5 Rf8 12.~e4 a5 13.~c4 b5 14.~cxb5 Nxb5 15.~e5 a4 16.~f4 Nd4 17.~Kf2 g5 18.~g3 gxf4 19.~gxf4 Ne6 20.~Ke3 c4 21.~f5 Nc5 22.~Rc7 Nd3 23.~e6 fxe6 24.~fxe6 Re8 25.~e7+ Kg7 26.~Bc6 1-0}}
  }}
\end{{minipage}}

\vspace{{0.15cm}}
\noindent
\begin{{minipage}}[t]{{0.46\textwidth}}
  \vspace{{0pt}}
  \centering
  \begin{{minipage}}{{\theorydiagramscale}}
    \makebox[\linewidth][r]{{\(\blacksquare\)}}\par
    \vspace{{1pt}}
    \includegraphics[width=\linewidth]{{{img_dir}/4-10.png}}
  \end{{minipage}}\\
  \vspace{{1mm}}
  \textbf{{Diagram 4-10}}
\end{{minipage}}
\hfill
\begin{{minipage}}[t]{{0.51\textwidth}}
  \vspace{{0pt}}
  \raggedright
  \textbf{{M.~Feigin -- S.~Flohr}}\\[0.02cm]
  {{\scriptsize Kemeri 1937}}\\[0.05cm]
  {{\small
  White's kingside pawn shelter is dismantled by an exchange.\\
  \textbf{{1...Be7! 2.~Bd2 Bxh4 3.~gxh4 Qf5 4.~Rb3 Rg8 5.~Qh2 Re6 6.~Rf1 Nf2+!}}\\
  Deflection forces mate in all variations.\\
  \textbf{{0-1}}
  }}
\end{{minipage}}

\vspace{{0.15cm}}
\noindent
\begin{{minipage}}[t]{{0.46\textwidth}}
  \vspace{{0pt}}
  \centering
  \begin{{minipage}}{{\theorydiagramscale}}
    \makebox[\linewidth][r]{{\(\blacksquare\)}}\par
    \vspace{{1pt}}
    \includegraphics[width=\linewidth]{{{img_dir}/4-11.png}}
  \end{{minipage}}\\
  \vspace{{1mm}}
  \textbf{{Diagram 4-11}}
\end{{minipage}}
\hfill
\begin{{minipage}}[t]{{0.51\textwidth}}
  \vspace{{0pt}}
  \raggedright
  \textbf{{O.~Renet -- Master Game}}\\[0.02cm]
  {{\scriptsize Dubai Olympiad 1986}}\\[0.05cm]
  {{\small
  White's outpost on d6 is neutralized by rerouting the knight.\\
  \textbf{{1...Nh8! 2.~Kf1 Nf7 3.~Rxd8+ Rxd8 4.~Rxd8+ Qxd8}}\\
  Black stands clearly better because White's bishops are passive.\\
  \textbf{{0-1}}
  }}
\end{{minipage}}

\clearpage

\section*{{Book Exercises}}
\addcontentsline{{toc}}{{section}}{{Book Exercises}}

\vspace{{-0.15cm}}
\noindent
\exblock{{{img_dir}/ex4-1.png}}{{Ex. 4-1}}{{\(\star\)}}{{\(\square\)}}
\hfill
\exblock{{{img_dir}/ex4-2.png}}{{Ex. 4-2}}{{\(\star\star\)}}{{\(\blacksquare\)}}
\\[0.15cm]\noindent
\exblock{{{img_dir}/ex4-3.png}}{{Ex. 4-3}}{{\(\star\)}}{{\(\square\)}}
\hfill
\exblock{{{img_dir}/ex4-4.png}}{{Ex. 4-4}}{{\(\star\)}}{{\(\square\)}}
\\[0.15cm]\noindent
\exblock{{{img_dir}/ex4-5.png}}{{Ex. 4-5}}{{\(\star\)}}{{\(\blacksquare\)}}
\hfill
\exblock{{{img_dir}/ex4-6.png}}{{Ex. 4-6}}{{\(\star\star\star\)}}{{\(\square\)}}
\vspace*{{\fill}}

\clearpage
\noindent
\exblock{{{img_dir}/ex4-7.png}}{{Ex. 4-7}}{{\(\star\star\)}}{{\(\square\)}}
\hfill
\exblock{{{img_dir}/ex4-8.png}}{{Ex. 4-8}}{{\(\star\)}}{{\(\square\)}}
\\[0.25cm]\noindent
\exblock{{{img_dir}/ex4-9.png}}{{Ex. 4-9}}{{\(\star\)}}{{\(\square\)}}
\hfill
\exblock{{{img_dir}/ex4-10.png}}{{Ex. 4-10}}{{\(\star\star\)}}{{\(\blacksquare\)}}
\\[0.25cm]\noindent
\exblock{{{img_dir}/ex4-11.png}}{{Ex. 4-11}}{{\(\star\star\)}}{{\(\square\)}}
\hfill
\exblock{{{img_dir}/ex4-12.png}}{{Ex. 4-12}}{{\(\star\star\)}}{{\(\square\)}}
\vspace*{{\fill}}

\clearpage

\section*{{Lichess Exercises}}
\addcontentsline{{toc}}{{section}}{{Lichess Exercises}}

\vspace{{-0.15cm}}
\noindent
\exblockB{{{img_dir}/lic-1.png}}{{Ex. L-01}}{{\(\star\)}}{{\(\blacksquare\)}}
\hfill
\exblockB{{{img_dir}/lic-2.png}}{{Ex. L-02}}{{\(\star\)}}{{\(\blacksquare\)}}
\\[0.15cm]\noindent
\exblockB{{{img_dir}/lic-3.png}}{{Ex. L-03}}{{\(\star\)}}{{\(\square\)}}
\hfill
\exblockB{{{img_dir}/lic-4.png}}{{Ex. L-04}}{{\(\star\)}}{{\(\square\)}}
\\[0.15cm]\noindent
\exblockB{{{img_dir}/lic-5.png}}{{Ex. L-05}}{{\(\star\)}}{{\(\blacksquare\)}}
\hfill
\exblockB{{{img_dir}/lic-6.png}}{{Ex. L-06}}{{\(\star\)}}{{\(\blacksquare\)}}
\vspace*{{\fill}}

\clearpage
\noindent
\exblockB{{{img_dir}/lic-7.png}}{{Ex. L-07}}{{\(\star\star\)}}{{\(\blacksquare\)}}
\hfill
\exblockB{{{img_dir}/lic-8.png}}{{Ex. L-08}}{{\(\star\star\)}}{{\(\square\)}}
\\[0.25cm]\noindent
\exblockB{{{img_dir}/lic-9.png}}{{Ex. L-09}}{{\(\star\star\)}}{{\(\square\)}}
\hfill
\exblockB{{{img_dir}/lic-10.png}}{{Ex. L-10}}{{\(\star\star\)}}{{\(\blacksquare\)}}
\\[0.25cm]\noindent
\exblockB{{{img_dir}/lic-11.png}}{{Ex. L-11}}{{\(\star\star\)}}{{\(\square\)}}
\hfill
\exblockB{{{img_dir}/lic-12.png}}{{Ex. L-12}}{{\(\star\star\)}}{{\(\square\)}}
\vspace*{{\fill}}

\clearpage
\noindent
\exblockB{{{img_dir}/lic-13.png}}{{Ex. L-13}}{{\(\star\star\star\)}}{{\(\blacksquare\)}}
\hfill
\exblockB{{{img_dir}/lic-14.png}}{{Ex. L-14}}{{\(\star\star\star\)}}{{\(\blacksquare\)}}
\\[0.25cm]\noindent
\exblockB{{{img_dir}/lic-15.png}}{{Ex. L-15}}{{\(\star\star\star\)}}{{\(\blacksquare\)}}
\hfill
\exblockB{{{img_dir}/lic-16.png}}{{Ex. L-16}}{{\(\star\star\star\)}}{{\(\blacksquare\)}}
\\[0.25cm]\noindent
\exblockB{{{img_dir}/lic-17.png}}{{Ex. L-17}}{{\(\star\star\star\star\)}}{{\(\square\)}}
\hfill
\exblockB{{{img_dir}/lic-18.png}}{{Ex. L-18}}{{\(\star\star\star\star\)}}{{\(\blacksquare\)}}
\vspace*{{\fill}}

\clearpage
\noindent
\exblockB{{{img_dir}/lic-19.png}}{{Ex. L-19}}{{\(\star\star\star\star\)}}{{\(\square\)}}
\hfill
\exblockB{{{img_dir}/lic-20.png}}{{Ex. L-20}}{{\(\star\star\star\star\)}}{{\(\square\)}}
\\[0.25cm]\noindent
\exblockB{{{img_dir}/lic-21.png}}{{Ex. L-21}}{{\(\star\star\star\star\star\)}}{{\(\blacksquare\)}}
\hfill
\exblockB{{{img_dir}/lic-22.png}}{{Ex. L-22}}{{\(\star\star\star\star\star\)}}{{\(\square\)}}
\\[0.25cm]\noindent
\exblockB{{{img_dir}/lic-23.png}}{{Ex. L-23}}{{\(\star\star\star\star\star\)}}{{\(\square\)}}
\hfill
\exblockB{{{img_dir}/lic-24.png}}{{Ex. L-24}}{{\(\star\star\star\star\star\)}}{{\(\square\)}}
\vspace*{{\fill}}

\clearpage

\section*{{Solutions}}
\addcontentsline{{toc}}{{section}}{{Solutions}}

\subsection*{{Book Exercises}}
\addcontentsline{{toc}}{{subsection}}{{Book Exercises}}

\begin{{multicols}}{{2}}
\raggedright
\begin{{description}}[leftmargin=0em, itemsep=2pt, parsep=0pt, topsep=1pt]
  \item[\textbf{{Ex. 4-1}}] \textbf{{1.~a5!}} Sealing the b6-square and fixing the backward pawn on b7. \textbf{{1...Qc6 2.~Nd4!}} (1 point).
  \item[\textbf{{Ex. 4-2}}] \textbf{{1...Nf5!}} Infiltrating through the weakened dark squares (1 point). \textbf{{2.~Bf2 Nd4 3.~Bxd4 cxd4\evalbb}} (1 bonus point).
  \item[\textbf{{Ex. 4-3}}] \textbf{{1...Nf6+!}} Forcing the king into the open (1 point). \textbf{{2.~Kf8 Nd5 3.~Bf7 Nf4\evalbb}} (1 bonus point for targeting weaknesses).
  \item[\textbf{{Ex. 4-4}}] \textbf{{1.~Ne3!}} Occupying the vital outpost square (1 point). \textbf{{1...Rd7 2.~Nf5! Bf8 3.~Bxf8 Kxf8 4.~Nd6\evalpm}} (1 bonus point).
  \item[\textbf{{Ex. 4-5}}] \textbf{{1...Nf4!}} Attacking the backward pawn on d3 (1 point). \textbf{{2.~Rd1 Ne2+ 3.~Kf2 Nc3\evalbb}} (1 bonus point).
  \item[\textbf{{Ex. 4-6}}] \textbf{{1.~Nh4!}} Rerouting to f5 (1 point). \textbf{{1...Ne7 2.~h3 Be6 3.~Nf5!}} (1 point) \textbf{{3...Bxf5 4.~exf5\evalpm}} (1 bonus point).
  \item[\textbf{{Ex. 4-7}}] \textbf{{1.~Nd4!}} Targeting the weak c6-square (1 point). \textbf{{1...Ne4 2.~Nxc6 Nxc3 3.~Nxd8 Rxd8 4.~Bxc3\evalpm}} (1 bonus point).
  \item[\textbf{{Ex. 4-8}}] \textbf{{1.~Nd4!}} Anchoring on the blockading outpost (1 point). \textbf{{1...e5 2.~Nf5 Qe6 3.~e4\evalpm}} (1 bonus point).
  \item[\textbf{{Ex. 4-9}}] \textbf{{1.~d5!}} Creating permanent passed-pawn pressure (1 point). \textbf{{1...Nxd5 2.~Nxd5 exd5 3.~Bxd5\evalpm}} (1 bonus point).
  \item[\textbf{{Ex. 4-10}}] \textbf{{1...Qb4!}} Seizing the dark squares on the queenside (1 point). \textbf{{2.~Qxb4 cxb4 3.~Nd5 Nxd5 4.~cxd5 a5\evalbb}} (1 bonus point).
  \item[\textbf{{Ex. 4-11}}] \textbf{{1.~d6!}} Deflecting Black's defense from the 7th rank (1 point). \textbf{{1...Bxd6 2.~Nxf7! Rxf7 3.~Qxe6\evalww}} (1 bonus point).
\end{{description}}
\end{{multicols}}

\clearpage

\noindent
\textbf{{Ex. 4-12: S.~Flohr -- J.R.~Capablanca, Nottingham 1936}}\\[0.05cm]
{{\small
\textbf{{1.~Nf5!}} Exploiting the pinning tension to seize the f5-outpost (1 point). \textbf{{1...exf5 2.~Bxf5 Ne6 3.~Bxe6 fxe6 4.~Qxe6+ Kh8 5.~Rfe1\evalww}} Seizing decisive control over the weakened central e-file (1 bonus point).
}}

\vspace{{0.2cm}}
\subsection*{{Scoring and Grading}}
\addcontentsline{{toc}}{{subsection}}{{Scoring and Grading}}

\begin{{center}}
\begin{{tabular}}{{|l|c|p{{0.56\linewidth}}|}}
\hline
\textbf{{Score}} & \textbf{{Classification}} & \textbf{{Instructional Recommendation}} \\
\hline
16--19 points & Excellent & Mastered exploiting weaknesses and establishing outposts. \\
13--15 points & Good & Solid grasp; practice coordinating multiple weak targets. \\
9--12 points & Pass Mark & Re-examine the principle of two weaknesses and piece rerouting. \\
0--8 points & Needs Review & Re-read Chapter 04 theory and re-solve exercises 4-1 to 4-12. \\
\hline
\end{{tabular}}
\end{{center}}

\vspace{{0.15cm}}
\subsection*{{Lichess Tactical Solutions}}
\addcontentsline{{toc}}{{subsection}}{{Lichess Tactical Solutions}}

\begin{{multicols}}{{3}}
{{\footnotesize
\noindent\textbf{{L-01:}} 1...Qd4+ 2.Kh1 Qxc4\evalbb\\
\textbf{{L-02:}} 1...Bxd4+ 2.cxd4 Qxd4+\evalbb\\
\textbf{{L-03:}} 1.Qe4+ Kd8 2.Qxc4\evalww\\
\textbf{{L-04:}} 1.Qd5+ Ke8 2.Qxe5+\evalww\\
\textbf{{L-05:}} 1...Nf3+ 2.gxf3 Bxc3\evalbb\\
\textbf{{L-06:}} 1...Nxe4 2.Nxe4 Bxa1\evalbb\\
\textbf{{L-07:}} 1...e4 2.Nxe4 Nxe4\evalbb\\
\textbf{{L-08:}} 1.Nf5 Bxf5 2.exf5\evalww\\
\textbf{{L-09:}} 1.d6 Qxd6 2.Qxa8+\evalww\\
\textbf{{L-10:}} 1...Rxc3 2.bxc3 Qxe4\evalbb\\
\textbf{{L-11:}} 1.Bxh7+ Kxh7 2.Qh5+\evalww\\
\textbf{{L-12:}} 1.Nxd5 exd5 2.Bxd5\evalww\\
\textbf{{L-13:}} 1...Bxf2+ 2.Kxf2 Ng4+\evalbb\\
\textbf{{L-14:}} 1...Rxb2 2.Qxb2 Nxe4\evalbb\\
\textbf{{L-15:}} 1...Nxd4 2.cxd4 Bxd4\evalbb\\
\textbf{{L-16:}} 1...Rxe3 2.fxe3 Qxg3+\evalbb\\
\textbf{{L-17:}} 1.Nxf7 Kxf7 2.Qxe6+\evalww\\
\textbf{{L-18:}} 1...Rxf3 2.gxf3 Qg5+\evalbb\\
\textbf{{L-19:}} 1.Bxg6 fxg6 2.Qxg6+\evalww\\
\textbf{{L-20:}} 1.Rxe6 fxe6 2.Qxe6+\evalww\\
\textbf{{L-21:}} 1...Nxf2 2.Kxf2 Bc5+\evalbb\\
\textbf{{L-22:}} 1.Bxf7+ Kxf7 2.Ne5+\evalww\\
\textbf{{L-23:}} 1.Nxg7 Kxg7 2.Bh6+\evalww\\
\textbf{{L-24:}} 1.Rxf6 gxf6 2.Qxf6\evalww\\
}}
\end{{multicols}}

\vspace{{0.1cm}}
\noindent
\begin{{tabular}}{{|p{{\dimexpr\linewidth-2\tabcolsep-2\arrayrulewidth\relax}}|}}
\hline
\textbf{{Chapter 04 Strategic Takeaways \& Review Summary}}\\[0.05cm]
\small
\textbf{{1. Permanent Holes:}} Pawns can never move backward. Every pawn advance creates potential outpost squares that must be occupied by active pieces (knights and rooks).\\
\textbf{{2. Principle of Two Weaknesses:}} A single target can often be defended statically. Shifting threats back and forth between two distant weaknesses stretches enemy lines until they break.\\
\textbf{{3. Fix Before Attacking:}} Restrain backward and isolated enemy pawns (e.g. via 1.a5!) before launching piece assaults against them. Avoid premature trades that relieve pressure.\\
\hline
\end{{tabular}}

\end{{document}}
"""

def main():
    ch_dir = os.path.join(REPO_ROOT, "chapters", "yusupov_boost_1", "Chapter04_Exploiting_weaknesses")
    color_tex = os.path.join(ch_dir, "Chapter04_Exploiting_weaknesses.tex")
    gray_tex = os.path.join(ch_dir, "Chapter04_Exploiting_weaknesses_grayscale.tex")
    
    with open(color_tex, "w", encoding="utf-8") as f:
        f.write(build_ch04_tex(is_grayscale=False))
    print(f"Written {color_tex}")
    
    with open(gray_tex, "w", encoding="utf-8") as f:
        f.write(build_ch04_tex(is_grayscale=True))
    print(f"Written {gray_tex}")

if __name__ == "__main__":
    main()
