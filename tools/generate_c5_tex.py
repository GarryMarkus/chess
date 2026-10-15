import json

with open('chapters/yusupov_fundamentals_1/Chapter05_Double_check/lichess_exercises.json', 'r', encoding='utf-8') as f:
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
    {\Huge \textbf{Chapter 5: Double Check}\par}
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

\section*{Chapter 5: Double Check}
\addcontentsline{toc}{section}{Double Check}

In this lesson we shall study one of the most destructive tactical weapons in chess: the \textbf{double check}. This should enable you to exploit any such opportunity in practical play and avoid falling into deadly traps.

\subsection*{Mate by Double Check}
\addcontentsline{toc}{subsection}{Mate by Double Check}

\textbf{Double check is a simultaneous attack, in which two pieces check the opposing king.}

This form of double attack can only be achieved via a \textbf{discovered check}: one piece moves, delivering check itself, while simultaneously unmasking the line of a second friendly piece (a queen, rook, or bishop) that also checks the king.

A double check is particularly dangerous for your opponent: \textbf{the only move he can make is a king move!} It is impossible to block the check or capture the checking piece, because no single defensive move can deal with two attackers on different lines at once. A mate by double check is also easily overlooked.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/5-1.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 5-1}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{A.Meek -- N.N.}\\
  \textit{USA 1855}\\[0.15cm]
  \textbf{1.~e4 e5 2.~f4 exf4 3.~Nf3 d5 4.~Nc3 dxe4 5.~Nxe4 Bg4 6.~Qe2 Bxf3??}\\[0.15cm]
  Black hasn't seen the trap.\\[0.15cm]
  \textbf{7.~Nf6\#}\\[0.15cm]
  The knight delivers check from f6 while unmasking the queen on the e-file. Black's king is struck from two angles and has no escape squares!
\end{minipage}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/5-2.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 5-2}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{H.Lohmann -- R.Teschner}\\
  \textit{West German Ch 1950}\\[0.15cm]
  \textbf{1.~e4 e6 2.~d4 d5 3.~Nc3 dxe4 4.~Nxe4 Nd7 5.~Nf3 Ngf6 6.~Nfg5 Be7 7.~Nxf7 Kxf7 8.~Ng5+ Kg8 9.~Nxe6 Qe8 10.~Nxc7??}\\[0.15cm]
  A typical mistake: White was obviously only expecting a queen move.\\[0.15cm]
  \textbf{10...Bb4\#}\\[0.15cm]
  The bishop checks from b4 while unmasking the black queen on the e-file. Double check and mate!
\end{minipage}

\begin{quote}
\textit{\textbf{Coach's Note:} The double check is the only tactical mechanism in chess where the defender cannot capture the checking piece or interpose a defender, no matter how much material they possess! When subjected to a double check, the king must run. If all retreat squares are cut off, the game ends on the spot.}
\end{quote}

\subsection*{Mating Combinations \& Decoy Sacrifices}
\addcontentsline{toc}{subsection}{Mating Combinations \& Decoy Sacrifices}

The double check is often an important part of a mating combination. Since the opponent must move his king, this speeds up the attack decisively. You can even put one of the pieces giving check \textit{en prise}! A frequent tactical technique is to sacrifice the queen to \textbf{decoy} the enemy king onto a lethal square.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/5-3.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 5-3}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Maczuski -- Kolisch}\\
  \textit{Paris 1864}\\[0.15cm]
  \textbf{1.~Qd8+!!}\\
  A typical decoy sacrifice, which prepares a deadly double check.\\
  \textbf{1...Kxd8 2.~Bg5+ Ke8 3.~Rd8\#}\\
  The bishop on d2 moves to g5+, giving check and unmasking the rook on d1. Double check and mate!
\end{minipage}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/5-4.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 5-4}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{P.Frydman -- V.Vukovic}\\
  \textit{Podjebrad 1936}\\[0.15cm]
  \textbf{1.~Rxg7!!}\\
  Breaking open the e5--h8 diagonal. The line 1.~Qxf5 Rxf5 2.~Bxf5 Qf8\evalslw{} would not be so strong.\\
  \textbf{1...Bxc2}\\
  Or 1...Rxg7 2.~Qxf5\evalww.\\
  \textbf{2.~Rg6+!}\\
  2.~Rxf7+ Kg8 3.~Rg7+ Kf8 4.~Bxc2 is not so good.\\
  \textbf{2...Kh7}\\
  2...Rf6 3.~Bxf6+ Kh7 4.~Bxc2!\evalww\\
  \textbf{3.~Bxc2!}\\
  Black does not have a good defence against the discovered check.\\
  \textbf{3...Nc4}\\
  If 3...h5, then 4.~Reg1\evalww. Now White gives two double checks and then mate.\\
  \textbf{4.~Rg7+ Kh8 5.~Rh7+ Kg8 6.~Rh8\#}
\end{minipage}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/5-5.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 5-5}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{L.Engels -- R.Cardoso}\\
  \textit{Ribeirao Pre 1949}\\[0.15cm]
  White has a forced mate in six moves.\\
  \textbf{1.~Qh7+!!}\\
  Enticing the king on to the d3--h7 diagonal.\\
  \textbf{1...Kxh7}\\
  1...Kf8 2.~Qh8\#.\\
  \textbf{2.~Nf6+!}\\
  Double check.\\
  \textbf{2...Kh8}\\
  Or 2...Kxh6 3.~Rh3+ Kg5 4.~Rg3+ Kxf6 (4...Kh4 5.~Rg4\#; 4...Kf4 5.~Rg4\#; 4...Kh6 5.~Rg6\#) 5.~Rg6\#.\\
  \textbf{3.~Bxg7+! Kxg7}\\
  Or 3...Rxg7 4.~Rh3+ Bh5 5.~Rxh5+ Rh7 6.~Rxh7\#.\\
  \textbf{4.~Rg3+! Kxf6}\\
  4...Kf8 5.~Rg8\#, 4...Kh8 5.~Rg8\#, 4...Kh6 5.~Rg6\#.\\
  \textbf{5.~Rg6\#}
\end{minipage}

\begin{quote}
\textit{\textbf{Coach's Note:} Notice how the decoy sacrifice works in harmony with the double check. By sacrificing the queen on d8 (Diagram 5-3) or h7 (Diagram 5-5), the king is dragged directly onto a square where an unmasked piece delivers check with devastating momentum!}
\end{quote}

\subsection*{Tactical Weapons \& King Hunts}
\addcontentsline{toc}{subsection}{Tactical Weapons \& King Hunts}

When launching a combination involving double checks, the opponent's king can often be hunted across the board with tempo after tempo. Beware also of falling victim to such combinations in your own games!

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/5-6.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 5-6}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Sugar -- Vegh}\\
  \textit{Hungary 1979}\\[0.15cm]
  \textbf{1...Ng4+! 2.~Kg3}\\
  2.~Bxg4 Qxc6\evalbb.\\
  \textbf{2...Qxe3 3.~Re2}\\
  What has Black been preparing here?\\
  \textbf{3...Qxf4+!! 4.~Kxf4 g5+ 5.~Kg3 f4+ 6.~Kh3 Nf2\#}\\
  A double check and mate! The knight on f2 checks the king while unmasking the bishop on e6.
\end{minipage}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/5-7.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 5-7}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Friendly game}\\[0.15cm]
  \textbf{1.~Ng6+!! hxg6 2.~fxg6}\\
  The threat is now a discovered check followed by Qh7\#.\\
  The immediate 2.~Bg7+ only leads to a draw: 2...Kxg7 3.~Qxg6+ Kh8 4.~Qh6+ Kg8 5.~Qg6+\evaleq.\\
  \textbf{2...Qf1+ 3.~Kh4 Qf3}\\
  Black attacks the queen, but White replies with a double check!\\
  \textbf{4.~Bg7+!! Kxg7 5.~Qh7\#}
\end{minipage}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/5-8.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 5-8}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Disti -- Rozsypal}\\
  \textit{Paris 1900}\\[0.15cm]
  \textbf{1.~Rd1!}\\
  The threat is Qd8\#.\\
  \textbf{1...Qxc3+}\\
  A better move would be 1...Bg4!?.\\
  \textbf{2.~Bd2! Qxc4??}\\
  Black does not spot the trap with which we are already familiar. He had to play 2...Nd5 3.~Bxc3 Bxd6 4.~exd5\evalslw.\\
  \textbf{3.~Qd8+!! Kxd8 4.~Ba5+ Ke8 5.~Rd8\#}\\
  Double check and mate!
\end{minipage}

\begin{quote}
\textit{\textbf{Coach's Note:} Always keep the theme \textbf{"Beware of the double check"} in mind! In Diagram 5-8, Black greedily grabbed pawns and pieces on the queenside while White was quietly setting up a lethal Qd8+ decoy sacrifice. When the d-file is open and enemy bishops are lurking, calculate candidate checks before grabbing material!}
\end{quote}

\subsection*{Surviving Double Check \& The Chandler Motif}
\addcontentsline{toc}{subsection}{Surviving Double Check \& The Chandler Motif}

Although a double check is a dangerous weapon, it does not always win! In some positions, precise defense allows the king to survive.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/5-9.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 5-9}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{A.Dreev -- A.Yusupov}\\
  \textit{Variation from Aeroflot Open, Moscow 2003}\\[0.15cm]
  White can survive the double check.\\
  \textbf{1.~g3!}\\
  1.~h3?! Ne4+ 2.~Kh2 Qxd6+ 3.~Qxd6 Nxd6\evalslw{} is not so good. And certainly not 1.~d7?? Nh3+ 2.~Kh1 Qg1+ 3.~Rxg1 Nf2\# (smothered mate!), nor 1.~Rxf2?? Rc1+\evalbb.\\
  \textbf{1...Nh3+}\\
  1...Ne4+!? 2.~Kh1 Nf6 3.~Kg2\evalww{} is a tougher defence.\\
  \textbf{2.~Kg2\evalww{}}\\
  White wins.
\end{minipage}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/5-10.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 5-10}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Chandler 1998}\\
  \textit{Murray Chandler, How To Beat Your Dad At Chess}\\[0.15cm]
  \textbf{1...Qg2+!! 2.~Kxg2 Nf4+ 3.~Kg1 Nh3\#}\\[0.2cm]
  A magnificent, forced mating sequence! The queen sacrifice decoys the king onto g2, where the knight delivers a double check with the bishop on b7, leading directly to mate on h3.
\end{minipage}

\begin{quote}
\textit{\textbf{Coach's Note:} The Chandler mating motif (Diagram 5-10) is a timeless weapon! The king is lured onto g2, where 2...Nf4+ unleashes a devastating double check from both knight and bishop. Because the king is forced to g1, 3...Nh3\# seals the mate. Commit this geometry to memory!}
\end{quote}

In the test which follows, try to exploit the power of the double check!

\clearpage
\section*{Book Exercises}
\addcontentsline{toc}{section}{Book Exercises}

\noindent
\exblock{build/diagrams/ex5-1.png}{Ex. 5-1}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex5-2.png}{Ex. 5-2}{\(\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex5-3.png}{Ex. 5-3}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex5-4.png}{Ex. 5-4}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex5-5.png}{Ex. 5-5}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex5-6.png}{Ex. 5-6}{\(\star\)}{\(\blacksquare\)}
\vspace*{\fill}
\clearpage
\noindent
\exblock{build/diagrams/ex5-7.png}{Ex. 5-7}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex5-8.png}{Ex. 5-8}{\(\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex5-9.png}{Ex. 5-9}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex5-10.png}{Ex. 5-10}{\(\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex5-11.png}{Ex. 5-11}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex5-12.png}{Ex. 5-12}{\(\star\star\)}{\(\blacksquare\)}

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
  \item[Ex. 5-1 (p. 58):] \textit{I.Nei -- T.Petrosian, USSR 1960:} \textbf{1.~Qg8+!!} Drawing the king to the g-file. \textbf{1...Kxg8 2.~Be6+} Double check. \textbf{2...Kh8 3.~Rg8\#} (1 point).

  \item[Ex. 5-2 (p. 58):] \textit{Kondrakov -- Gluhouski, USSR 1965:} \textbf{1...Qxf1+!!} Enticing the king to the f-file. \textbf{2.~Kxf1 Bd3+} Double check. \textbf{3.~Ke1} (3.~Kg1 meets the same fate) \textbf{3...Rf1\#} (1 point).

  \item[Ex. 5-3 (p. 58):] \textit{M.Djurkovic -- L.Cserna, Wolfsberg 1986:} \textbf{1.~Rxe6!!\evalww{}} Opening up the c4--g8 diagonal. \textbf{1...Qxf5} (1...Qf7 2.~Rg6+ hxg6 3.~Qxf7\#; 1...Nxe6 2.~Bxe6+\evalww) \textbf{2.~Rg6\#} Mate by double check! (1 point).

  \item[Ex. 5-4 (p. 58):] \textit{S.Witkowski -- Blaschack, Poland 1953:} \textbf{1.~Qxe5+!!} (1.~Rd7! (1 point) 1...Rgf8 [1...Rxd7 2.~Qxd7+ Qf7 3.~Bh6+\evalww] 2.~Rf3 is also very good.) \textbf{1...Nxe5} (1...Kf8? 2.~Rd8\# or 1...Rf6 2.~Bxf6+\evalww) \textbf{2.~Bf6+!} (1 point). Double check. But not 2.~Bh6+?, due to 2...Kh8. \textbf{2...Kh6} (2...Kf8 3.~Rd8\#) \textbf{3.~Bg7+!!} Another double check. \textbf{3...Kh5 4.~Rh6\#} (another 1 point).

  \item[Ex. 5-5 (p. 58):] \textit{O.Linder -- A.Kruglikov, Moscow 1965:} 1.~e4 Nf6 2.~Nc3 d5 3.~e5 d4 4.~exf6 dxc3 5.~fxg7 cxd2+ 6.~Bxd2 Bxg7 7.~Qh5 Qd4 8.~Nf3 Qxb2 9.~Rd1 Qxc2 10.~Qd5 c6. \textbf{11.~Qd8+!!} A brilliant decoy. Black resigned in view of 11...Kxd8 12.~Ba5+ (double check) 12...Ke8 13.~Rd8\# (1 point).

  \item[Ex. 5-6 (p. 58):] \textit{R.Ponomarev -- Pugacev, USSR 1989:} \textbf{1...Nh3+!! 2.~gxh3 Ne2+} Double check. \textbf{3.~Kh1 Qg1\#} (1 point).

  \item[Ex. 5-7 (p. 59):] \textit{Mabs -- Alexander, London 1961:} \textbf{1.~Bg7+!!} (1 point) \textbf{Kxg7 2.~Ne8+} Double check. \textbf{2...Kh6} (2...Kg8 3.~Qg7\#) \textbf{3.~Qf4+ g5} (3...Kh5 4.~Nf6\#) \textbf{4.~Qf6+ Kh5 5.~Ng7+} (1 point). Black resigned. After 5...Kh4 there comes 6.~Qf2\#.

  \item[Ex. 5-8 (p. 59):] \textit{R.Reti -- S.Tartakower, Vienna -- Paris 1910:} 1.~e4 c6 2.~d4 d5 3.~Nc3 dxe4 4.~Nxe4 Nf6 5.~Qd3 e5?! (5...Nxe4 6.~Qxe4 Qd5\evaleq{} Y.Neishtadt) 6.~dxe5 Qa5+ 7.~Bd2 Qxe5 8.~O-O-O! Nxe4?? (8...Qxe4 9.~Re1\evalww; 8...Be7). \textbf{9.~Qd8+!!} A famous position, but shocking all the same. \textbf{9...Kxd8 10.~Bg5+\evalww{}} (1 point). Black resigned. If 10...Kc7, then 11.~Bd8\#. And after 10...Ke8 there comes 11.~Rd8\#.

  \item[Ex. 5-9 (p. 59):] \textit{V.Vukovic -- Deutsch, Zagreb 1920:} \textbf{1.~Qd8+!!} You should know this one by now! \textbf{1...Kxd8} (1...Kf7 2.~e6+ Kxe6 [2...Bxe6 3.~Ne5\#; 2...Kg6 3.~Nf4+ Kh6 4.~Qh4\#] 3.~Nf4+ Kf7 4.~Ne5\#). \textbf{2.~Bg5+} Double check (1 point). \textbf{2...Ke8 3.~Rd8+ Kf7 4.~e6+!} (1 point). \textbf{4...Kxe6} (After 4...Kg6 comes 5.~Nf4\#, and if 4...Bxe6 then 5.~Ne5\#.) \textbf{5.~Nf4+ Kf7 6.~Ne5\#}.

  \item[Ex. 5-10 (p. 59):] \textit{A.Chistiakov -- W.Kogan, Moscow -- Zagreb 1933:} \textbf{1...Qd1+!!} White resigned in view of 2.~Kxd1 Ne3+ 3.~Ke1 Rxd1\# (1 point).

  \item[Ex. 5-11 (p. 59):] \textit{A.Cramer -- P.Zilverberg, Leeuwarden 1992:} \textbf{1.~Qxg7+!!} The queen is surrendered in a brilliant decoy sacrifice. \textbf{1...Kxg7 2.~Nf5+} Double check. \textbf{2...Kg8 3.~Nh6\#} (1 point).

  \item[Ex. 5-12 (p. 59):] \textit{Based on the game S.Tarrasch -- A.Alekhine, Bad Pistyan 1922:} \textbf{1...Qxg2+!!} (1 point). Drawing the king to the centre of attention. \textbf{2.~Kxg2 Rg3+} First double check. \textbf{3.~Kh2 Rg2+} Second double check. \textbf{4.~Kh1 Rh2+} Third double check! \textbf{5.~Kg1 Rh1\#} (1 point).
\end{description}

\textit{\textbf{Scoring:} Maximum number of points is \textbf{16}: 14 points and above $\rightarrow$ \textbf{Excellent}; 12 points and above $\rightarrow$ \textbf{Good}; 9 points $\rightarrow$ \textbf{Pass mark}.}

\vspace{0.4cm}
\subsection*{Lichess Exercises}
\begin{description}[leftmargin=1.5em, labelindent=0pt, itemindent=-1.5em]
'''

for idx, p in enumerate(lichess, 1):
    tex_content += f"  \\item[Ex. L-{idx}:] {p['solution_san']}\n"

tex_content += r'''\end{description}

\end{document}
'''

with open('chapters/yusupov_fundamentals_1/Chapter05_Double_check/Chapter05_Double_check.tex', 'w', encoding='utf-8') as f:
    f.write(tex_content)

print('Generated Chapter05_Double_check.tex successfully!')
