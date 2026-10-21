import os
import sys
import json
import chess
import subprocess

def format_lic_solutions(lic_file):
    with open(lic_file, 'r', encoding='utf-8') as f:
        lic = json.load(f)
    lines = []
    for i, ex in enumerate(lic, 1):
        b = chess.Board(ex['fen'])
        tokens = []
        moves = ex['solution'].split()
        for idx, uci in enumerate(moves):
            m = chess.Move.from_uci(uci)
            san = b.san(m).replace('#', r'\#').replace('+', r'+')
            if b.turn == chess.WHITE:
                tokens.append(f'\\textbf{{{b.fullmove_number}.~{san}}}')
            else:
                if idx == 0:
                    tokens.append(f'\\textbf{{{b.fullmove_number}...{san}}}')
                else:
                    tokens.append(f'\\textbf{{{san}}}')
            b.push(m)
        r = ex['rating']
        lines.append(f'  \\item[Ex. L-{i} ({r}):] ' + ' '.join(tokens))
    return '\n'.join(lines)


def generate_london_tex():
    tex_path = 'chapters/lakdawala_london_system/Chapter00_Introduction_and_Blackburne_Attack/Chapter00_Introduction_and_Blackburne_Attack.tex'
    lic_json = 'chapters/lakdawala_london_system/Chapter00_Introduction_and_Blackburne_Attack/lichess_exercises.json'
    lic_sol = format_lic_solutions(lic_json)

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

\raggedbottom

\begin{document}

\begin{titlepage}
    \centering
    \vspace*{8cm}
    {\Huge \textbf{Chapter 0: Introduction \& Blackburne Attack}\par}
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

\section*{Chapter 0: Introduction \& Blackburne Attack}
\addcontentsline{toc}{section}{Chapter 0: Introduction \& Blackburne Attack}

\subsection*{Repertoire Concept: The Granite Pyramid \& Attacking Rhythms}
\addcontentsline{toc}{subsection}{Repertoire Concept: The Granite Pyramid}

The London System is one of the soundest, most reliable, and deeply underestimated openings for White. Structurally, White constructs an inverted Slav pyramid on c3, d4, and e3, developing the dark-squared bishop outside the pawn chain to f4 before locking the central gates. It can be deployed with universal confidence against virtually every opening defense Black chooses.

Far from being merely a drawish tool, the London System begins quietly and steadily gathers momentum until it erupts into a violent kingside mating assault. White relies not on fragile memory of 25-move computer novelties, but on an enduring, deep understanding of pawn structures and strategic motifs.

\vspace{0.2cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.80\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/0-1.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 0-1}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{The Classical London Setup}\\
  \textit{After 8.~Ngf3}\\[0.12cm]
  \textbf{1.~Nf3 d5 2.~d4 Nf6 3.~Bf4 e6 4.~e3 Be7 5.~Bd3 O-O 6.~Nbd2 b6 7.~Ne5 Bb7 8.~Ngf3}\\[0.12cm]
  The foundational tabiya of the Classical London System against orthodox Queen's Gambit Declined formations. White establishes the central granite wall, develops both knights harmoniously, and plants the king's bishop on the vital b1--h7 attacking diagonal.\\[0.12cm]
  Key strategic pillars:
  \begin{itemize}[leftmargin=1.2em, itemsep=2pt]
    \item \textbf{The King's Outpost}: Planting an unshakeable knight on e5, radiating control over Black's position.
    \item \textbf{The Queen Maneuver}: Swinging the queen via f3 to h3, fixing Black's castled king under lethal tactical pressure.
    \item \textbf{Pawn Avalanches}: Meeting defensive blockades with f2--f4 and g2--g4 breakthroughs.
  \end{itemize}
\end{minipage}

\vspace{0.3cm}
\subsection*{The Two Schools of the London: Penguins vs. Goosters}
\addcontentsline{toc}{subsection}{The Two Schools of the London}

London practitioners generally gravitate toward one of two distinct schools of thought:
\begin{enumerate}[leftmargin=1.2em, itemsep=2pt]
  \item \textbf{The Positional School (The Penguin)}: Championed by Grandmasters such as Gata Kamsky and Boris Grachev. Practitioners of this style seek absolute positional harmony, avoid hasty clashes, and systematically outplay opponents in rich middlegames and technical endgames.
  \item \textbf{The Aggressive School (The Gooster)}: Pioneered by tactical warriors like Milan Blatny and Igor Miladinovic. These players deliberately play sharp, offbeat lines, swimming upstream against textbook orthodoxy and inciting early hand-to-hand tactical combat.
\end{enumerate}

\begin{quote}
\textit{\textbf{Coach's Note:} Many opponents dislike facing the London System because it strips away their memorized opening traps. Let their discomfort be sweet music to your ears! Remember: you do not owe your opponent entertainment. Play with patience, dominate the key outposts, and strike when their defenses crack.}
\end{quote}

\clearpage
\section*{Illustrative Model Games}
\addcontentsline{toc}{section}{Illustrative Model Games}

\subsection*{Model Game 1: J. Blackburne -- M. Harmonist (Breslau 1889)}
\addcontentsline{toc}{subsection}{Model Game 1: Blackburne -- Harmonist}

\noindent\textit{Topic: The Prototype Blackburne Attack \& Thematic Sacrifices (Breslau 1889) -- Result: 1--0}

Joseph Henry Blackburne, the famed ``Black Death'' of Victorian chess, produces the ultimate attacking masterpiece of the early London System. White constructs the classical pyramid, swings the queen to h3, and detonates the black kingside with a series of spectacular sacrifices.

\vspace{0.15cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.80\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/0-2.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 0-2}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{The Blackburne Battery: 10.~Qh3!}\\
  \textit{After 10...Re8}\\[0.12cm]
  \textbf{1.~Nf3 d5 2.~d4 Nf6 3.~Bf4 e6 4.~e3 Be7 5.~Bd3 O-O 6.~Nbd2 b6 7.~Ne5 Bb7 8.~Qf3! c5 9.~c3 Nbd7 10.~Qh3! Re8}\\[0.12cm]
  White has orchestrated the perfect attacking formation. The queen on h3 coordinates with the bishop on d3 to exert unbearable pressure on h7, preparing the knight leaps into f7 and g5.\\[0.10cm]
  In \textit{Tu Hoang Thong -- Pham Hoa, Hanoi 2009}, Black tried \textbf{10...c4 11.~Bc2 b5 12.~O-O Re8 13.~Ndf3 Nxe5 14.~Nxe5 h6 15.~f3 Bf8 16.~Rae1 a5 17.~g4! g5 18.~Bg3 Bg7 19.~f4 Bc8 20.~fxg5 hxg5 21.~Rxf6! Qxf6 22.~Qh7+ Kf8 23.~Rf1! 1--0}.
\end{minipage}

\vspace{0.3cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.80\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/0-3.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 0-3}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{The Knight Breakthrough: 18.~Nxf7!}\\
  \textit{After 18.~Nxf7!}\\[0.12cm]
  \textbf{11.~Ndf3! Ne4 12.~Nxd7 Qxd7 13.~Ne5 Qd8 14.~f3 Nf6 15.~Ng4! g6 16.~Bb5! Nd7 17.~Nh6+ Kg7 18.~Nxf7!}\\[0.12cm]
  Black's king shelter is blown wide open! Accepting with \textbf{18...Kxf7} allows a forced mating net: \textbf{19.~Qxh7+ Kf6 20.~Bg5+! Kxg5 21.~Qxg6+ Kh4 22.~Qh6\#}.\\[0.10cm]
  Harmonist desperately offered his bishop with \textbf{18...Bh4+ 19.~Bg3 Kxf7 20.~Bxh4 Qc8 21.~Bg3 Kg8 22.~O-O a6 23.~Bd3}, but White's spatial superiority and open files proved overwhelming.
\end{minipage}

\clearpage
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.80\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/0-4.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 0-4}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{The Immortal Queen Sacrifice: 42.~Qxh6+!}\\
  \textit{After 41...b5}\\[0.12cm]
  \textbf{23...e5 24.~Rae1 Qc6 25.~e4 cxd4 26.~exd5 Qc8 27.~cxd4 Bxd5 28.~dxe5 Qc5+ 29.~Bf2 Qe7 30.~f4 Bxa2 31.~Bh4 Qg7 32.~Bc2 Rac8 33.~Bb3+ Bxb3 34.~Qxb3+ Kh8 35.~Rd1 h6 36.~Qh3 Rc7 37.~Rd6 Kh7 38.~Rfd1 Nf8 39.~Bf6 Qf7 40.~R6d3 Qe6 41.~g4 b5 42.~Qxh6+!}\\[0.12cm]
  The spectacular conclusion to an immortal game! White sacrifices the queen to force an instantaneous checkmate next move: \textbf{42...Kxh6 43.~Rh3\#}. Black resigned on the spot.
\end{minipage}

\vspace{0.4cm}
\begin{quote}
\textit{\textbf{Chapter 0 Strategic Summary \& Key Guidelines:}}
\begin{itemize}[leftmargin=1.5em, itemsep=3pt]
  \item \textbf{Granite Center}: Establish the c3--d4--e3 structure, providing an impenetrable barrier that renders Black's central counterplay toothless.
  \item \textbf{Outpost Supremacy}: Plant a knight on e5. This piece acts as White's offensive anchor and springboard for attacking pieces.
  \item \textbf{The Blackburne Battery}: Transfer the queen to f3 and h3. Coordinated with the d3-bishop, it ties Black down to kingside defense.
  \item \textbf{Calculated Destruction}: When Black's pawns are fixed, look for decisive sacrifices on f7, h6, and h7 to shatter the defensive shield.
\end{itemize}
\end{quote}

\clearpage
\section*{Book Exercises}
\addcontentsline{toc}{section}{Book Exercises}

\noindent
\exblock{build/diagrams/ex0-1.png}{Ex. 0-1}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex0-2.png}{Ex. 0-2}{\(\star\)}{\(\square\)}
\vfill
\noindent
\exblock{build/diagrams/ex0-3.png}{Ex. 0-3}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex0-4.png}{Ex. 0-4}{\(\star\star\)}{\(\square\)}
\vfill

\clearpage
\section*{Lichess Tactical Exercises}
\addcontentsline{toc}{section}{Lichess Tactical Exercises}

\subsection*{Part 1: Foundational Attacking Patterns (Rating 600--1000)}
\addcontentsline{toc}{subsection}{Part 1: Foundational Attacking Patterns}

\noindent
\exblockB{build/diagrams/lic-1.png}{Ex. L-1}{\(\star\)}{\(\blacksquare\)}
\hfill
\exblockB{build/diagrams/lic-2.png}{Ex. L-2}{\(\star\)}{\(\square\)}
\vfill
\noindent
\exblockB{build/diagrams/lic-3.png}{Ex. L-3}{\(\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lic-4.png}{Ex. L-4}{\(\star\)}{\(\blacksquare\)}
\vfill
\noindent
\exblockB{build/diagrams/lic-5.png}{Ex. L-5}{\(\star\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lic-6.png}{Ex. L-6}{\(\star\star\)}{\(\square\)}
\vfill

\clearpage
\subsection*{Part 2: Tactical Breakthroughs \& Sacrifices (Rating 1000--1400)}
\addcontentsline{toc}{subsection}{Part 2: Tactical Breakthroughs \& Sacrifices}

\noindent
\exblockB{build/diagrams/lic-7.png}{Ex. L-7}{\(\star\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lic-8.png}{Ex. L-8}{\(\star\star\)}{\(\blacksquare\)}
\vfill
\noindent
\exblockB{build/diagrams/lic-9.png}{Ex. L-9}{\(\star\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lic-10.png}{Ex. L-10}{\(\star\star\)}{\(\blacksquare\)}
\vfill
\noindent
\exblockB{build/diagrams/lic-11.png}{Ex. L-11}{\(\star\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lic-12.png}{Ex. L-12}{\(\star\star\)}{\(\square\)}
\vfill

\clearpage
\subsection*{Part 3: Kingside Infiltration \& Defense Decimation (Rating 1400--1750)}
\addcontentsline{toc}{subsection}{Part 3: Kingside Infiltration \& Defense Decimation}

\noindent
\exblockB{build/diagrams/lic-13.png}{Ex. L-13}{\(\star\star\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lic-14.png}{Ex. L-14}{\(\star\star\star\)}{\(\square\)}
\vfill
\noindent
\exblockB{build/diagrams/lic-15.png}{Ex. L-15}{\(\star\star\star\)}{\(\blacksquare\)}
\hfill
\exblockB{build/diagrams/lic-16.png}{Ex. L-16}{\(\star\star\star\)}{\(\square\)}
\vfill
\noindent
\exblockB{build/diagrams/lic-17.png}{Ex. L-17}{\(\star\star\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lic-18.png}{Ex. L-18}{\(\star\star\star\)}{\(\blacksquare\)}
\vfill

\clearpage
\subsection*{Part 4: Master Execution \& Mating Nets (Rating 1750--2600+)}
\addcontentsline{toc}{subsection}{Part 4: Master Execution \& Mating Nets}

\noindent
\exblockB{build/diagrams/lic-19.png}{Ex. L-19}{\(\star\star\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lic-20.png}{Ex. L-20}{\(\star\star\star\)}{\(\blacksquare\)}
\vfill
\noindent
\exblockB{build/diagrams/lic-21.png}{Ex. L-21}{\(\star\star\star\)}{\(\blacksquare\)}
\hfill
\exblockB{build/diagrams/lic-22.png}{Ex. L-22}{\(\star\star\star\)}{\(\blacksquare\)}
\vfill
\noindent
\exblockB{build/diagrams/lic-23.png}{Ex. L-23}{\(\star\star\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lic-24.png}{Ex. L-24}{\(\star\star\star\)}{\(\blacksquare\)}
\vfill

\clearpage
\section*{Solutions}
\addcontentsline{toc}{section}{Solutions}

\subsection*{Book Exercises}
\begin{description}[leftmargin=1.5em, labelindent=0pt, itemindent=-1.5em]
  \item[Ex. 0-1 (Move 10):] \textit{J. Blackburne -- M. Harmonist, Breslau 1889:} \textbf{1.~Qh3!} (1 point). White creates the signature Blackburne battery targeting h7. By pinning Black down to the defense of the kingside, White gains crucial tempos to mobilize knights toward e5 and g5.

  \item[Ex. 0-2 (Move 11):] \textit{J. Blackburne -- M. Harmonist, Breslau 1889:} \textbf{1.~Ndf3!} (1 point). White mobilizes the second knight into the assault. From f3, the knight threatens decisive leaps into e5 and g5, leaving Black with no satisfactory defense.

  \item[Ex. 0-3 (Move 18):] \textit{J. Blackburne -- M. Harmonist, Breslau 1889:} \textbf{1.~Nxf7!} (2 points). The classic demolition sacrifice! White blows open the king shelter. If \textbf{1...Kxf7}, White forces checkmate: \textbf{2.~Qxh7+! Kf6 3.~Bg5+! Kxg5 4.~Qxg6+! Kh4 5.~Qh6\#}.

  \item[Ex. 0-4 (Move 42):] \textit{J. Blackburne -- M. Harmonist, Breslau 1889:} \textbf{1.~Qxh6+!} (2 points). The crowning queen sacrifice! White forces Black's resignation, as \textbf{1...Kxh6} is answered immediately by \textbf{2.~Rh3\#}.
\end{description}

\vspace{0.4cm}
\noindent\textit{\textbf{Scoring Guide:} Maximum: \textbf{6 points}.\\
$\bullet$ \textbf{5--6 points}: \textbf{Grandmaster Precision} -- You have fully grasped the attacking geometry of the London System.\\
$\bullet$ \textbf{4 points}: \textbf{Master Candidate (Pass Mark)} -- Solid tactical sight; review the timing of the knight sacrifices.\\
$\bullet$ \textbf{Below 4 points}: Replay Blackburne's model game before moving on to Chapter 1.}

\vspace{0.6cm}
\subsection*{Lichess Tactical Exercises}
\begin{description}[leftmargin=1.5em, labelindent=0pt, itemindent=-1.5em]
""" + lic_sol + r"""
\end{description}

\end{document}
"""

    with open(tex_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'Wrote London Chapter 00 TeX to {tex_path}')


def generate_1d6_tex():
    tex_path = 'chapters/lakdawala_1_d6/Chapter00_Introduction_and_Format/Chapter00_Introduction_and_Format.tex'
    lic_json = 'chapters/lakdawala_1_d6/Chapter00_Introduction_and_Format/lichess_exercises.json'
    lic_sol = format_lic_solutions(lic_json)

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

\raggedbottom

\begin{document}

\begin{titlepage}
    \centering
    \vspace*{8cm}
    {\Huge \textbf{Chapter 0: Introduction \& Format}\par}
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

\section*{Chapter 0: Introduction \& Format}
\addcontentsline{toc}{section}{Chapter 0: Introduction \& Format}

\subsection*{Repertoire Concept: The Chameleon Universal System}
\addcontentsline{toc}{subsection}{Repertoire Concept: The Chameleon Universal System}

The \textbf{1...d6} universal complex is an unorthodox, highly resilient opening system designed to contest virtually any first move White chooses. Historically transformed into a cohesive repertoire through the pioneering games of Czech International Master Josef Pribyl and English International Master Robert Wade, it defies standard textbook dogmatism.

Club players and tournament competitors who have never studied the nuances of the Pribyl/Rat setup believe they are witnessing a standard Pirc or Modern Defence. Instinctively, they blitz out standard developmental moves, believing Black will adopt a passive kingside fianchetto.

Instead, Black uncoils a chameleon-like weapon that dynamically shifts between pawn structures:
\begin{itemize}[leftmargin=1.2em, itemsep=2pt]
  \item \textbf{The Dream French}: Uncoiling \textbf{...Bg4!} before playing \textbf{...c6}, \textbf{...e6}, and \textbf{...d5}. Black reaches a French formation with the traditionally problematic light-squared bishop happily activated outside the pawn chain.
  \item \textbf{The Slippery Caro-Kann}: Forcing White's knights into awkward outposts on c3 where they block the c2-pawn from supporting the central pawn wedge.
  \item \textbf{Dynamic Philidor Transitions}: Weaving between central pawn strikes with ...e5 and slippery queenside counterplay.
\end{itemize}

\vspace{0.2cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.80\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/0-1.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 0-1}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{The Starting Tabiya of the 1...d6 Complex}\\
  \textit{After 3...c6}\\[0.12cm]
  \textbf{1.~e4 d6 2.~d4 Nf6 3.~Nc3 c6}\\[0.12cm]
  The foundational starting position against 1.~e4. Black takes away the b5 and d5 squares from White's pieces while keeping options open for ...Bg4, ...Qa5, and dynamic pawn strikes in the center.\\[0.12cm]
  White is faced with two critical strategic paths:
  \begin{itemize}[leftmargin=1.2em, itemsep=2pt]
    \item \textbf{The Default Line (4.~Nf3)}: White develops routinely, walking straight into Black's devious pin with 4...Bg4! (Model Game 1).
    \item \textbf{The Austrian Front (4.~f4)}: White attempts a brutal space grab, met by Black's immediate central counter-thrusts.
  \end{itemize}
\end{minipage}

\vspace{0.3cm}
\subsection*{The Move by Move Philosophy}
\addcontentsline{toc}{subsection}{The Move by Move Philosophy}

As Walt Whitman famously observed: \textit{``The process of reading is not a half sleep, but in the highest sense an exercise, a gymnastic struggle, that the reader is to do something for himself.''}

This curriculum is structured to simulate an interactive one-on-one master lesson. Rather than passively memorizing variations, you are challenged at key junctures with questions, candidate move choices, planning puzzles, and combination alerts.

\begin{quote}
\textit{\textbf{Coach's Note:} Your greatest asset when playing this system is theoretical familiarity. Most opponents have never faced the true Pribyl/Rat and make up moves on the fly. Stay calm, understand your structural trumps, and let White overextend!}
\end{quote}

\clearpage
\section*{Illustrative Model Games}
\addcontentsline{toc}{section}{Illustrative Model Games}

\subsection*{Model Game 1: E. Vasiukov -- J. Pribyl (Stary Smokovec 1988)}
\addcontentsline{toc}{subsection}{Model Game 1: Vasiukov -- Pribyl}

\noindent\textit{Topic: The Dream French \& Endgame Knight Coordination (Stary Smokovec 1988) -- Result: 0--1}

The godfather of the opening system, Josef Pribyl, takes on Soviet Grandmaster Evgeny Vasiukov. Demonstrating the strategic depth of the Dream French, Black trades the bad bishop, blunts White's piece sacrifice, and delivers an endgame masterclass in knight coordination.

\vspace{0.15cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.80\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/0-2.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 0-2}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{The Queen Maneuver: 12...Qa6!}\\
  \textit{After 12.~Rab1}\\[0.12cm]
  \textbf{1.~e4 d6 2.~d4 Nf6 3.~Nc3 c6 4.~Nf3 Bg4 5.~Be2 e6 6.~O-O Be7 7.~Ng5 Bxe2 8.~Qxe2 h6 9.~Nf3 d5 10.~e5 Nfd7 11.~Bf4 Qb6 12.~Rab1 Qa6!}\\[0.12cm]
  A sublime positional masterstroke! A queen exchange strips White of the only asset in the position: attacking chances derived from central space.\\[0.10cm]
  White declines with \textbf{13.~Qd1}, losing a crucial tempo, allowing Black to strike immediately with \textbf{13...c5! 14.~dxc5 Bxc5 15.~b4 Be7 16.~b5 Qa5}.
\end{minipage}

\vspace{0.3cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.80\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/0-3.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 0-3}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{The Piece Sacrifice: 17.~Nxd5!}\\
  \textit{After 16...Qa5}\\[0.12cm]
  \textbf{17.~Nxd5! exd5 18.~e6?}\\[0.12cm]
  White sacrifices a piece to avoid strategic suffocation. However, 18.~e6? is premature aggression. White had to play \textbf{18.~Qxd5! Qc7 19.~Rfe1} with dynamic compensation.\\[0.10cm]
  Pribyl defends coolly: \textbf{18...fxe6 19.~Nd4 O-O 20.~Nxe6 Nf6 21.~Nxf8 Bxf8 22.~c4 Qxa2 23.~cxd5 Qxd5 24.~Qc2 Nbd7 25.~Rfd1 Qf7}. Black's two minor pieces completely dominate White's isolated rook.
\end{minipage}

\clearpage
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.80\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/0-4.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 0-4}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Knight Regrouping: 35...Nb7!}\\
  \textit{After 35.~Kg3}\\[0.12cm]
  \textbf{26.~Bd6 Nb6 27.~Bxf8 Rxf8 28.~Qb3 Ne4 29.~f3 Qxb3 30.~Rxb3 Nc5 31.~Rb4 Rf5 32.~Ra1 Nc8 33.~h4 Rd5 34.~Kh2 b6 35.~Kg3 Nb7!}\\[0.12cm]
  A pedagogical jewel of knight coordination! Black reroutes the c8-knight to d6, placing White's b5-pawn in a terminal pin.\\[0.10cm]
  After \textbf{36.~Rc1 Rc5 37.~Re1 Nbd6 38.~Reb1 Ne7 39.~Kh3 Nd5 40.~R4b3 Nc3!}, Black won the b5-pawn and advanced connected passed pawns to victory (\textbf{57...a4 0--1}).
\end{minipage}

\vspace{0.4cm}
\begin{quote}
\textit{\textbf{Chapter 0 Strategic Summary \& Key Guidelines:}}
\begin{itemize}[leftmargin=1.5em, itemsep=3pt]
  \item \textbf{The Dream French Idea}: Solve your light-squared bishop's problem before closing the center. Play 4...Bg4! to trade or activate the piece on the outside.
  \item \textbf{Pawn Triangle Bastion}: Form the c6--d5--e6 pawn barrier. This blunts White's attacking pieces and restricts enemy bishops.
  \item \textbf{Trading Queens}: When ahead in development or facing central space, offer queen exchanges (such as ...Qa6!). White's attack evaporates without queens.
  \item \textbf{Knight Mastery}: In closed or semi-closed endings, minor pieces dominate heavy pieces. Coordinated knights can dismantle isolated pawn chains effortlessly.
\end{itemize}
\end{quote}

\clearpage
\section*{Book Exercises}
\addcontentsline{toc}{section}{Book Exercises}

\noindent
\exblock{build/diagrams/ex0-1.png}{Ex. 0-1}{\(\star\)}{\(\blacksquare\)}
\hfill
\exblock{build/diagrams/ex0-2.png}{Ex. 0-2}{\(\star\star\)}{\(\square\)}
\vfill
\noindent
\exblock{build/diagrams/ex0-3.png}{Ex. 0-3}{\(\star\star\)}{\(\blacksquare\)}
\hfill
\exblock{build/diagrams/ex0-4.png}{Ex. 0-4}{\(\star\)}{\(\blacksquare\)}
\vfill

\clearpage
\section*{Lichess Tactical Exercises}
\addcontentsline{toc}{section}{Lichess Tactical Exercises}

\subsection*{Part 1: Basic Forks \& Tactical Motifs (Rating 600--1000)}
\addcontentsline{toc}{subsection}{Part 1: Basic Forks \& Tactical Motifs}

\noindent
\exblockB{build/diagrams/lic-1.png}{Ex. L-1}{\(\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lic-2.png}{Ex. L-2}{\(\star\)}{\(\blacksquare\)}
\vfill
\noindent
\exblockB{build/diagrams/lic-3.png}{Ex. L-3}{\(\star\)}{\(\blacksquare\)}
\hfill
\exblockB{build/diagrams/lic-4.png}{Ex. L-4}{\(\star\)}{\(\blacksquare\)}
\vfill
\noindent
\exblockB{build/diagrams/lic-5.png}{Ex. L-5}{\(\star\star\)}{\(\blacksquare\)}
\hfill
\exblockB{build/diagrams/lic-6.png}{Ex. L-6}{\(\star\star\)}{\(\square\)}
\vfill

\clearpage
\subsection*{Part 2: Tactical Counter-Attacks \& Pins (Rating 1000--1400)}
\addcontentsline{toc}{subsection}{Part 2: Tactical Counter-Attacks \& Pins}

\noindent
\exblockB{build/diagrams/lic-7.png}{Ex. L-7}{\(\star\star\)}{\(\blacksquare\)}
\hfill
\exblockB{build/diagrams/lic-8.png}{Ex. L-8}{\(\star\star\)}{\(\square\)}
\vfill
\noindent
\exblockB{build/diagrams/lic-9.png}{Ex. L-9}{\(\star\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lic-10.png}{Ex. L-10}{\(\star\star\)}{\(\square\)}
\vfill
\noindent
\exblockB{build/diagrams/lic-11.png}{Ex. L-11}{\(\star\star\)}{\(\blacksquare\)}
\hfill
\exblockB{build/diagrams/lic-12.png}{Ex. L-12}{\(\star\star\)}{\(\blacksquare\)}
\vfill

\clearpage
\subsection*{Part 3: Minor Piece Dominance \& Endgames (Rating 1400--1750)}
\addcontentsline{toc}{subsection}{Part 3: Minor Piece Dominance \& Endgames}

\noindent
\exblockB{build/diagrams/lic-13.png}{Ex. L-13}{\(\star\star\star\)}{\(\blacksquare\)}
\hfill
\exblockB{build/diagrams/lic-14.png}{Ex. L-14}{\(\star\star\star\)}{\(\square\)}
\vfill
\noindent
\exblockB{build/diagrams/lic-15.png}{Ex. L-15}{\(\star\star\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lic-16.png}{Ex. L-16}{\(\star\star\star\)}{\(\blacksquare\)}
\vfill
\noindent
\exblockB{build/diagrams/lic-17.png}{Ex. L-17}{\(\star\star\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lic-18.png}{Ex. L-18}{\(\star\star\star\)}{\(\blacksquare\)}
\vfill

\clearpage
\subsection*{Part 4: Master Precision \& Calculation (Rating 1750--2600+)}
\addcontentsline{toc}{subsection}{Part 4: Master Precision \& Calculation}

\noindent
\exblockB{build/diagrams/lic-19.png}{Ex. L-19}{\(\star\star\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lic-20.png}{Ex. L-20}{\(\star\star\star\)}{\(\square\)}
\vfill
\noindent
\exblockB{build/diagrams/lic-21.png}{Ex. L-21}{\(\star\star\star\)}{\(\blacksquare\)}
\hfill
\exblockB{build/diagrams/lic-22.png}{Ex. L-22}{\(\star\star\star\)}{\(\blacksquare\)}
\vfill
\noindent
\exblockB{build/diagrams/lic-23.png}{Ex. L-23}{\(\star\star\star\)}{\(\square\)}
\hfill
\exblockB{build/diagrams/lic-24.png}{Ex. L-24}{\(\star\star\star\)}{\(\square\)}
\vfill

\clearpage
\section*{Solutions}
\addcontentsline{toc}{section}{Solutions}

\subsection*{Book Exercises}
\begin{description}[leftmargin=1.5em, labelindent=0pt, itemindent=-1.5em]
  \item[Ex. 0-1 (Move 12):] \textit{E. Vasiukov -- J. Pribyl, Stary Smokovec 1988:} \textbf{1...Qa6!} (1 point). Black offers a queen exchange that neutralizes White's attacking ambition. If White declines with 2.~Qd1, Black gains critical development tempos to launch the ...c5 counter-break.

  \item[Ex. 0-2 (Move 17):] \textit{E. Vasiukov -- J. Pribyl, Stary Smokovec 1988:} \textbf{1.~Nxd5!} (2 points). White must play dynamically to avoid positional stagnation. Accepting the sacrifice with 1...exd5 2.~Qxd5! leads to an unbalanced position where White's initiative compensates for the piece.

  \item[Ex. 0-3 (Move 35):] \textit{E. Vasiukov -- J. Pribyl, Stary Smokovec 1988:} \textbf{1...Nb7!} (2 points). An instructive knight maneuver! Black routes the knight toward d6, tying White's rooks to the defense of the overextended b5-pawn.

  \item[Ex. 0-4 (Move 40):] \textit{E. Vasiukov -- J. Pribyl, Stary Smokovec 1988:} \textbf{1...Nc3!} (1 point). The decisive tactical fork! Black attacks both rooks and forces the immediate capture of the b5-pawn, creating connected passed pawns that guarantee victory.
\end{description}

\vspace{0.4cm}
\noindent\textit{\textbf{Scoring Guide:} Maximum: \textbf{6 points}.\\
$\bullet$ \textbf{5--6 points}: \textbf{Grandmaster Precision} -- You have mastered the strategic and tactical subtleties of the 1...d6 universal system.\\
$\bullet$ \textbf{4 points}: \textbf{Master Candidate (Pass Mark)} -- Good strategic understanding; review the endgame knight maneuvers.\\
$\bullet$ \textbf{Below 4 points}: Replay Pribyl's model game before advancing to Chapter 1.}

\vspace{0.6cm}
\subsection*{Lichess Tactical Exercises}
\begin{description}[leftmargin=1.5em, labelindent=0pt, itemindent=-1.5em]
""" + lic_sol + r"""
\end{description}

\end{document}
"""

    with open(tex_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'Wrote 1...d6 Chapter 00 TeX to {tex_path}')


if __name__ == '__main__':
    print('Generating London Chapter 00 TeX...')
    generate_london_tex()
    print('Generating 1...d6 Chapter 00 TeX...')
    generate_1d6_tex()
    print('Both TeX files generated successfully!')
