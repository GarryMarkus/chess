import json
import os

with open('chapters/yusupov_fundamentals_1/Chapter09_Mate_in_two_moves/lichess_exercises.json', 'r', encoding='utf-8') as f:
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
    {\Huge \textbf{Chapter 9: Mate in Two Moves}\par}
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

\section*{Chapter 9: Mate in Two Moves}
\addcontentsline{toc}{section}{Mate in Two Moves}

The aim of this lesson is to improve your calculation of short variations. \textbf{It is more important to find a lot of options in the first few moves than to calculate long variations.} Most mistakes occur in the early moves in variations. What is the use of calculating a long and correct variation if your opponent has a much better reply on move one?

You must develop your skill at calculating short variations, while at the same time taking into account \textbf{the possibilities available to your opponent}. This skill should reduce blunders. Exercises with mate in two moves are very well suited for training in the art of calculating short variations with great accuracy.

Before reading the accompanying text, try to find the correct solution in all the examples! Note down all the variations you have calculated for each position, and then compare your variations with those given in the text.

\subsection*{Calculating Short Variations \& Zugzwang}
\addcontentsline{toc}{subsection}{Calculating Short Variations \& Zugzwang}

In problems of mate in two moves, White often does not win by an immediate, brutal check. Instead, the solution frequently begins with a quiet, subtle key move that places the opponent into complete zugzwang.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/9-1.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 9-1}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{S.Loyd}\\
  \textit{1859}\\[0.15cm]
  \textbf{1.~Qa5!\evalww{} \(\odot\)}\\[0.15cm]
  White puts Black in absolute zugzwang! Black has no checks and every single legal move allows immediate mate on move two:\\[0.12cm]
  \textbf{1...Bd7 2.~Qd5\#}\\
  \textbf{1...Be6 2.~Qe5\#}; \textbf{1...Bf5 2.~Nxf5\#}\\
  \textbf{1...Bb7 2.~Nf5\#}; \textbf{1...Be7 2.~Qe5\#}\\
  \textbf{1...Bd6 2.~Qd5\#}; \textbf{1...Bc5 2.~Qa1\#}\\
  \textbf{1...Bg7 2.~Qxb4\#}; \textbf{1...Bh6 2.~Qxb4\#}\\
  \textbf{1...Rd7 2.~Nf5\#}; \textbf{1...Rd6 2.~Qxb4\#}\\
  \textbf{1...Rd5 2.~Qxd5\#}; \textbf{1...Re7 2.~Qxb4\#}\\
  \textbf{1...Re6 2.~Nf5\#}; \textbf{1...Re5 2.~Qxe5\#}\\[0.15cm]
  All 15 black legal replies lead to mate!
\end{minipage}

\begin{quote}
\textit{\textbf{Coach's Note:} Samuel Loyd's 1859 composition is a monumental study in candidate move discipline. When calculating short variations, do not merely ask ``What is my threat?'' Ask first: ``What can my opponent do in response?'' In zugzwang positions, any move Black plays fatally surrenders control of a key square or opens a decisive line for White's queen and minor pieces.}
\end{quote}

Positions with few pieces are basically simpler, but it often happens that, even after thinking for a long time, one does not see the solution. \textbf{When that happens, you have to check out every possible move.}

\clearpage

\subsection*{Cornering the King \& Defending Against Underpromotion}
\addcontentsline{toc}{subsection}{Cornering the King \& Defending Against Underpromotion}

Here are positions with mate in two moves to warm up with. To find the solutions here, you need a little imagination (or a lot of patience). In positions with reduced material, the key move often transfers a piece to a surprising, distant square to establish an inescapable mating net.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/9-2.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 9-2}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{J.Abbott}\\
  \textit{1902}\\[0.15cm]
  Positions with few pieces are basically simpler, but it often happens that, even after thinking for a long time, one does not see the solution. When that happens, you have to check out every possible move.\\[0.15cm]
  \textbf{1.~Qh8!}\\[0.15cm]
  A quiet retreat to the far corner of the board!\\[0.15cm]
  \textbf{1...Kf4 2.~Qd4\#}\\[0.15cm]
  The other three variations are as follows:\\
  \textbf{1...Kh\(\sim\) 2.~Bf5\#}. That means:\\
  \textbf{1...Kh5 2.~Bf5\#}\\
  \textbf{1...Kh3 2.~Bf5\#}\\
  \textbf{1...Kh4 2.~Bf5\#}\\[0.15cm]
  From h8, the queen covers the d4 escape while unleashing the bishop to seal the king's fate.
\end{minipage}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/9-3.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 9-3}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Y.Afek}\\
  \textit{1978}\\[0.15cm]
  \textbf{1.~Rd3!}\\[0.15cm]
  White controls the third rank and prepares mate against all replies:\\[0.12cm]
  \textbf{1...Ke1 2.~Qg3\#}\\
  \textbf{1...N\(\sim\) (1...Ne3) 2.~Qg3\#}\\
  \textbf{1...e1=Q 2.~Rf3\#}\\
  \textbf{1...e1=R 2.~Rf3\#}\\
  \textbf{1...e1=B 2.~Rf3\#}\\
  \textbf{1...e1=N 2.~Rd2\#}\\[0.15cm]
  Notice how White foresees all four promotion possibilities, including the tricky knight underpromotion!
\end{minipage}

\begin{quote}
\textit{\textbf{Coach's Note:} Never assume Black will only promote to a queen! In tactical calculation, underpromotions to a knight or bishop are often the defender's stubbornest resource to deliver check or escape mate. As seen in Diagram 9-3, a master calculator foresees and neutralizes every promotion option beforehand.}
\end{quote}

\clearpage

\subsection*{Discovered Batteries \& King Unmasking}
\addcontentsline{toc}{subsection}{Discovered Batteries \& King Unmasking}

Unmasking batteries provide some of the most aesthetic and forceful checkmating patterns in chess. Moving a king or piece off a line unleashes decisive discovered checks from behind.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/9-4.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 9-4}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{A.Gurvitch}\\
  \textit{1959}\\[0.15cm]
  \textbf{1.~Ra8!}\\[0.15cm]
  Setting up an unmasking file battery along the a-file.\\[0.15cm]
  \textbf{1...Kxa4 2.~Kb6\#}\\[0.15cm]
  Discovered checkmate by the king unmasking the rook!\\
  \textbf{1...R\(\sim\) 2.~Kb7\#}\\[0.15cm]
  If the black rook moves along the rank or file, the white king steps to b7, unleashing the rook with mate!
\end{minipage}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/9-5.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 9-5}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{V.Chepizhny}\\
  \textit{1987}\\[0.15cm]
  \textbf{1.~Qb1!}\\[0.15cm]
  White constructs a first-rank horizontal battery between queen and king!\\[0.15cm]
  \textbf{1...Nf4 2.~Kf2\#}\\
  (Also against 1...Ne5, 1...Nc5, 1...Nb4, 1...Nf2 White mates with 2.~Kf2\#).\\[0.12cm]
  \textbf{If 1...Nb2 (or 1...Nc1, 1...Ne1), then 2.~Qh7\#}.\\[0.15cm]
  Black's knight is dominated: five moves allow discovered mate on the first rank, and the remaining three allow mate on the h-file!
\end{minipage}

\begin{quote}
\textit{\textbf{Coach's Note:} Notice the king's active role in Diagrams 9-4 and 9-5! In endings and small-board tactics, the king is not merely a piece to be hidden; when positioned in front of a rook or queen, a single step by the king unmasks a devastating discovered battery that leaves the defender helpless.}
\end{quote}

\clearpage

\subsection*{Queen Triangulation \& Sacrificial Deflection}
\addcontentsline{toc}{subsection}{Queen Triangulation \& Sacrificial Deflection}

Coordinating pieces across long distances often requires unexpected geometric shifts. The queen can switch diagonally or horizontally to construct devastating batteries or sacrifice itself to shatter enemy blockades.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/9-6.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 9-6}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{S.Loyd}\\
  \textit{1881}\\[0.15cm]
  \textbf{1.~Qa2!}\\[0.15cm]
  A stunning retreat to the long diagonal!\\[0.15cm]
  \textbf{1...Bg4 2.~Qg8\#}\\
  (Also after 1...Bf3, 1...Be2, 1...Bd1 White plays 2.~Qg8\#).\\
  \textbf{1...Bg6 2.~Qg2\#}\\
  (Also after 1...Bf7, 1...Be8 White plays 2.~Qg2\#).\\
  \textbf{1...Kg6 2.~Qg8\#}\\
  \textbf{1...Kg4 2.~Qg2\#}\\[0.15cm]
  From a2, the queen simultaneously targets the g8 and g2 mating squares!
\end{minipage}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/9-7.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 9-7}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{S.Schett}\\
  \textit{1881}\\[0.15cm]
  \textbf{1.~Qa6!}\\[0.15cm]
  White offers the queen on an undefended square to shatter Black's pawn blockade!\\[0.15cm]
  \textbf{1...Kxa3 2.~Nc5\#}\\[0.15cm]
  \textbf{1...bxa3 2.~Qxb5\#}\\[0.15cm]
  \textbf{1...bxa4 2.~Qd3\#}\\[0.15cm]
  A breathtaking problem: whether Black takes the knight on a3, takes the queen, or takes on a4, checkmate is instant!
\end{minipage}

\begin{quote}
\textit{\textbf{Coach's Note:} In Diagrams 9-6 and 9-7, observe how White's first move seems to retreat away from the action (1.Qa2!, 1.Qa6!). Paradoxically, moving away from the congested zone creates geometric diagonals that give White maximum reach across the entire board.}
\end{quote}

\clearpage

\subsection*{Knight Domination \& Test Instructions}
\addcontentsline{toc}{subsection}{Knight Domination \& Test Instructions}

In our final warm-up example, White combines piece repositioning with complete domination of the opponent's counterplay.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/9-8.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 9-8}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{M.Lokker}\\
  \textit{1967}\\[0.15cm]
  \textbf{1.~Nb2!}\\[0.15cm]
  White repositions the knight to cover critical escape squares while pinning down Black's defensive knight.\\[0.15cm]
  \textbf{1...Nb4 2.~Qd8\#}\\[0.15cm]
  \textbf{1...Nd4 2.~Qe1\#}\\[0.15cm]
  \textbf{1...Ne3 (or 1...N\(\sim\)) 2.~Qa4\#}\\[0.15cm]
  Black's knight moves all fatally open a line for White's queen to deliver checkmate.
\end{minipage}

\subsection*{Test Instructions}
\addcontentsline{toc}{subsection}{Test Instructions}

In all the positions in the test, you have to find mate in two moves. There is \textbf{only one single way} to achieve mate in two moves. Check out all your opponent's replies with great care! In your solution you must have \textbf{calculated and written down all possible replies for your opponent.}

\begin{enumerate}[leftmargin=1.5em, itemsep=2pt, parsep=0pt]
  \item \textbf{Scan Black's flight squares and counter-checks:} Check if Black threatens checks or has open flight paths.
  \item \textbf{Search for quiet key moves:} Many mate-in-two problems feature zugzwang, battery setups, or unpins.
  \item \textbf{Calculate every defensive reply:} A solution is only complete when you have found the mate against every legal reply.
  \item \textbf{Verify legality and king safety:} Ensure your key move does not accidentally surrender an escape square!
\end{enumerate}

\begin{quote}
\textit{\textbf{Coach's Note:} Approach the exercises with discipline! Write down White's 1st move, every defensive reply Black can play, and White's mating 2nd move. This rigorous habit will dramatically sharpen your tactical vision and eliminate blunders.}
\end{quote}

\clearpage
\section*{Book Exercises}
\addcontentsline{toc}{section}{Book Exercises}

\noindent
\exblock{build/diagrams/ex9-1.png}{Ex. 9-1}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex9-2.png}{Ex. 9-2}{\(\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex9-3.png}{Ex. 9-3}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex9-4.png}{Ex. 9-4}{\(\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex9-5.png}{Ex. 9-5}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex9-6.png}{Ex. 9-6}{\(\star\)}{\(\square\)}
\vspace*{\fill}
\clearpage
\noindent
\exblock{build/diagrams/ex9-7.png}{Ex. 9-7}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex9-8.png}{Ex. 9-8}{\(\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex9-9.png}{Ex. 9-9}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex9-10.png}{Ex. 9-10}{\(\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex9-11.png}{Ex. 9-11}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex9-12.png}{Ex. 9-12}{\(\star\)}{\(\square\)}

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
  \item[Ex. 9-1 (p. 96):] \textit{A.Grin 1964:} \textbf{1.~Qa8!} (1 point) \textbf{Bg2} (1...B\(\sim\) 2.~h8=Q\#; 1...Kh2 2.~h8=Q\#) \textbf{2.~Qxg2\#}.

  \item[Ex. 9-2 (p. 96):] \textit{L.Talaber 1932:} \textbf{1.~Be7!} (1 point) \textbf{Kf4} (1...Kd4 2.~Qe4\#) \textbf{2.~Qe4\#}.

  \item[Ex. 9-3 (p. 96):] \textit{E.Szentgyörgyi 1928:} \textbf{1.~Ba3!} (1 point) \textbf{e2} (1...R\(\sim\) 2.~Ne2\#) \textbf{2.~Bc5\#}.

  \item[Ex. 9-4 (p. 96):] \textit{T.Schönberger 1925:} \textbf{1.~Ba4+!} (1 point) \textbf{Kd3} (1...Ke1 2.~Qe2\#) \textbf{2.~Bb5\#}.

  \item[Ex. 9-5 (p. 96):] \textit{A.Lebedev 1929:} \textbf{1.~Be4!} (1 point) \textbf{Ne7} (1...Nd6 2.~Bd5\#; 1...Nb6 2.~Bf5\#; 1...Na7 2.~Bf5\#) \textbf{2.~Rf6\#}.

  \item[Ex. 9-6 (p. 96):] \textit{D.Uljanov 1909:} \textbf{1.~Rd6!} (\(\Delta\) Re6\#) (1 point) \textbf{1...Nxa7} (1...Nb6 2.~Qxe7\#; 1...Nxd6 2.~Qxe7\#; 1...Kxd6 2.~Qb8\#; 1...Bxd6 2.~Qg7\#; 1...B\(\sim\) 2.~Re6\#; 1...c4 2.~Re6\#; 1...d4 2.~Qxc5\#) \textbf{2.~Re6\#}.

  \item[Ex. 9-7 (p. 97):] \textit{A.Bottachi 1921:} \textbf{1.~Rg4!} (1 point) \textbf{b4} (1...Qd5 2.~Rg8\#; 1...Qc5 2.~Nxc5\#; 1...Qf5 2.~Rg8\#; 1...Qg5 2.~Nxg5\#; 1...Qh5 2.~Ng5\#; 1...Qxd6 2.~Nxd6\#; 1...Qxf6 2.~Nxf6\#; 1...Qf4 2.~Rg8\#; 1...Qg3 2.~Nxg3\#; 1...Qh2+ 2.~Nf2\#; 1...Qxe4+ 2.~Bxe4\#; 1...Qd4 2.~Rg8\#; 1...Qc3 2.~Nxc3\#; 1...Qb2+ 2.~Nd2\#; 1...Qa1 2.~Rg8\#) \textbf{2.~Rg8\#}.

  \item[Ex. 9-8 (p. 97):] \textit{H.Bettman 1923:} \textbf{1.~Rd7!} (1 point) \textbf{Kxc6} (1...Kc8 2.~cxd8=Q\#; 1...Kxa7 2.~c8=N\#; 1...Rc8 2.~cxd8=N\#; 1...Nxc6 2.~cxb8=Q\#; 1...Ne6 2.~c8=Q\#; after any move by the knight on f7 then 2.~c8=Q\#) \textbf{2.~cxb8=N\#}.

  \item[Ex. 9-9 (p. 97):] \textit{G.Wennik 1918:} \textbf{1.~Kc7!} (\(\odot\)) (1 point) \textbf{Bg4} (or Bf3, e2, d1, e8) (1...Bg6 2.~Qf6\#; 1...Bf7 2.~Qd6\#; 1...Rg6 2.~Qe8\#; 1...Rf6 [or Rh7, h8] 2.~Q[x]f6\#) \textbf{2.~Qe8\#}.

  \item[Ex. 9-10 (p. 97):] \textit{W.Speckmann:} \textbf{1.~Qg8!} (1 point) \textbf{Kf5} (1...Kxh5 2.~Qxg5\#; 1...R\(\sim\) 2.~Nf6\#; 1...g2 2.~Qxg5\#) \textbf{2.~Rxg5\#}.

  \item[Ex. 9-11 (p. 97):] \textit{S.Loyd 1885:} \textbf{1.~Qa8!} (\(\odot\)) (1 point) \textbf{Rg7} (1...R\(\sim\)6 2.~Qg8\#; 1...Rg8 2.~Qxg8\#; 1...Kg7 2.~Qg8\#) \textbf{2.~Qh1\#}.

  \item[Ex. 9-12 (p. 97):] \textit{N.Kosolapov 1963:} \textbf{1.~Qh3!} (1 point) \textbf{Kxc6} (1...Ka4 2.~Qb3\#; 1...Ka6 2.~Qd3\#; 1...Kc4 2.~Qb3\#) \textbf{2.~Qd7\#}.
\end{description}

\vspace{0.3cm}
\noindent\textit{\textbf{Scoring:} Maximum number of points is \textbf{12}: 11 points and above $\rightarrow$ \textbf{Excellent}; 9 points and above $\rightarrow$ \textbf{Good}; 6 points $\rightarrow$ \textbf{Pass mark}.}

\vspace{0.15cm}
\noindent\textit{If you scored less than \textbf{6 points}, we recommend that you read the chapter again and repeat the exercises which you got wrong.}

\vspace{0.4cm}
\subsection*{Lichess Exercises}
\begin{description}[leftmargin=1.5em, labelindent=0pt, itemindent=-1.5em]
'''

for idx, p in enumerate(lichess, 1):
    tex_content += f"  \\item[Ex. L-{idx}:] {p['solution_san']}\n"

tex_content += r'''\end{description}

\end{document}
'''

output_path = 'chapters/yusupov_fundamentals_1/Chapter09_Mate_in_two_moves/Chapter09_Mate_in_two_moves.tex'
with open(output_path, 'w', encoding='utf-8') as f:
    f.write(tex_content)

print(f'Generated {output_path} successfully!')
