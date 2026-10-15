import json
import os
import chess

def generate_c24_tex():
    lic_path = "chapters/yusupov_fundamentals_1/Chapter24_Gambits/lichess_exercises.json"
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
    {\Huge \textbf{Chapter 24: Gambits}\par}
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

\section*{Chapter 24: Gambits}
\addcontentsline{toc}{section}{Gambits}

\noindent
\textbf{Contents:} \quad \(\checkmark\) Gambits \quad \(\checkmark\) A lead in development and gambits \quad \(\checkmark\) Guidelines for defending against a gambit

\vspace{0.15cm}
\begin{quote}
\textit{``A gambit is an opening in which one player offers to give up material, usually a pawn, sometimes a piece or more, in the expectation of gaining a positional advantage.''}
\hfill --- The Oxford Companion to Chess
\end{quote}

\vspace{0.1cm}
One of the advantages that is often gained by gambit play is rapid development, and we already know how important that is. For this reason, a gambit in the skilled hands of a tactical player is a powerful weapon. He ought to try to open up the game, to develop his pieces swiftly, and to prepare an attack against the opposing king. Further sacrifices should also be considered, if they strengthen the attack.

\subsection*{A Lead in Development and Gambits}
\addcontentsline{toc}{subsection}{A Lead in Development and Gambits}

\vspace{0.1cm}
\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/24-1.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 24-1}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Y.~Neishtadt -- N.N.}\\[0.02cm]
  {\scriptsize Simultaneous game 1950}\\[0.05cm]
  {\footnotesize
  \textbf{1.~e4 e5 2.~Bc4 Nf6 3.~d4!}\\
  White offers this thematic sacrifice to speed up development and to open diagonals and files.\\
  \textbf{3...exd4}\\
  3...Nxe4 is not so good, because of 4.~dxe5 and the threat is 5.~Qd5 or first 5.~Bxf7+!\\
  \textbf{4.~Nf3!}\\
  Of course, 4.~Qxd4?! does not fit in with the gambit idea (4...Nc6 wins tempo).\\
  \textbf{4...Nxe4 5.~Qxd4 Nf6}\\
  5...Nd6? is bad, getting in the way of its own d-pawn (6.~O-O! Nxc4 7.~Re1+ Be7 8.~Qxg7 Rf8 9.~Bh6!\evalww).
  }
\end{minipage}

\vspace{0.25cm}
\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/24-2.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 24-2}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Position after 7.~Nc3}\\[0.05cm]
  {\footnotesize
  \textbf{6.~Bg5 Be7 7.~Nc3!}\\
  White develops very quickly. Black must endeavour to complete development with haste.\\
  \textbf{7...O-O}\\
  Natural, but now White knows where to aim his attack. Better is 7...c6 8.~O-O-O d5 9.~Rhe1 Be6 10.~Qh4 Nbd7=, or 7...Nc6 8.~Qh4 d6 9.~O-O-O Be6 10.~Bd3 Qd7 with flexible castling options.\\
  \textbf{8.~O-O-O Nc6 9.~Qh4 d6 10.~Bd3! h6}\\
  Better was 10...g6 11.~Rhe1 Be6 12.~Bc4! Nh5! (not 12...Bxc4? 13.~Rxe7!\evalww).
  }
\end{minipage}

\clearpage

\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/24-3.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 24-3}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Position after 10...h6}\\[0.05cm]
  {\footnotesize
  \textbf{11.~Bxh6!}\\
  A typical sacrifice which rips open Black's castled position.\\
  \textbf{11...gxh6}\\
  A more stubborn defense was 11...Ng4 12.~Bg5 Bxg5+ 13.~Nxg5 Nh6\evalpm.\\
  \textbf{12.~Qxh6 Nb4 13.~Ng5!}\\
  White wants to mate. 13.~Qg5+ Kh8 14.~Qh4+ and Qxb4 was also very simple.\\
  \textbf{13...Nxd3+ 14.~Rxd3 Bf5 15.~Rg3 Bg6} (Diagram 24-4).
  }
\end{minipage}

\vspace{0.25cm}
\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/24-4.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 24-4}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Position after 15...Bg6}\\[0.05cm]
  {\footnotesize
  \textbf{16.~Ne6!}\\
  A decisive breakthrough! To fend off immediate mate on g7, Black has to surrender his queen:\\
  If 16...fxe6, then 17.~Qxg6+ Kh8 18.~Qg7\#.\\
  Black had to play 16...Ne8 17.~Nxd8\evalww{} with a completely lost position.
  }
\end{minipage}

\vspace{0.3cm}
\subsection*{Guidelines for Defending Against a Gambit}
\addcontentsline{toc}{subsection}{Guidelines for Defending Against a Gambit}

How should you defend against a gambit? Should you accept the sacrifice, or decline it? There is no universal answer, but here are some guidelines:
\begin{enumerate}
    \item You must generally be prepared to return any material you have won, in order to complete your development.
    \item Capablanca's rule: do not win a pawn if it costs you more than two tempi!
    \item Central pawns are generally more valuable than wing pawns, so accepting the sacrifice of a central pawn is usually the best option.
    \item Bring your pieces into the game rapidly and ensure king safety.
    \item Be on the lookout for chances for a counterattack.
\end{enumerate}

\clearpage

\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/24-5.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 24-5}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{R.~Spielmann -- A.~Alekhine}\\[0.02cm]
  {\scriptsize Stockholm 1912}\\[0.05cm]
  {\footnotesize
  \textbf{1.~e4 e5 2.~Bc4 Nf6 3.~d4 exd4 4.~Nf3 Bc5! 5.~O-O d6 6.~c3!}\\
  White really wants to play a genuine gambit.\\
  \textbf{6...d3!}\\
  A good practical decision. After 6...dxc3 7.~Nxc3 O-O 8.~Bg5 White's pieces come out fast. Black refuses to let the knight get to c3.\\
  \textbf{7.~Qxd3 Nc6 8.~b4 Bb6 9.~b5 Na5 10.~e5} (Diagram 24-6).
  }
\end{minipage}

\vspace{0.25cm}
\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/24-6.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 24-6}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Position after 10.~e5}\\[0.05cm]
  {\footnotesize
  White plays aggressively and Black must defend.\\
  \textbf{10...dxe5 11.~Qxd8+ Kxd8 12.~Bxf7 e4 13.~Ne5 Bc5!}\\
  Now the king can go safely to e7.\\
  \textbf{14.~Nd2 Rf8 15.~Ndc4 Nxc4 16.~Bxc4 Ke7 17.~Bg5} (Diagram 24-7).\\
  \textbf{17...Bd6}\\
  Risky. Better was 17...Be6! 18.~Rae1 Kd6 19.~Bf4 Bxc4 20.~Nxc4+ Ke6 21.~Bxc7 Rac8 22.~Bg3 Bxf2+ 23.~Bxf2 Rxc4=.
  }
\end{minipage}

\vspace{0.25cm}
\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/24-7.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 24-7}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Position after 17.~Bg5}\\[0.05cm]
  {\footnotesize
  \textbf{18.~f4}\\
  Correct was 18.~Rae1! Bf5 (if 18...Bxe5 19.~Rxe4) 19.~Nf3 Kd7 20.~Nd4\evalpm.\\
  \textbf{18...Bf5 19.~g4 Be6 20.~Rfe1} (Diagram 24-8).\\
  \textbf{20...e3!}\\
  A surprise counterthrust! White was hoping for 20...Bxe5 21.~fxe5 Bxc4 22.~Rxe4\evalww.\\
  \textbf{21.~Bd3} (Diagram 24-9).
  }
\end{minipage}

\clearpage

\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/24-8.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 24-8}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Position after 20.~Rfe1}\\[0.05cm]
  {\footnotesize
  Alekhine finds the energetic counter-attack \textbf{20...e3!} to seize the initiative.\\[0.1cm]
  White cannot comfortably capture the pawn, as Black's pieces spring to life with immense power.
  }
\end{minipage}

\vspace{0.25cm}
\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/24-9.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 24-9}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Position after 21.~Bd3}\\[0.05cm]
  {\footnotesize
  \textbf{21...Ke8!}\\
  Black struggles for the initiative, aiming to exploit the weaknesses White's pawns left behind.\\
  \textbf{22.~h3 Nd5 23.~f5?}\\
  Too optimistic. 23.~Be4! was necessary.\\
  \textbf{23...Bxe5 24.~fxe6 Bxc3 25.~Bxh7 Nf4! 26.~Rad1 Bxe1 27.~Rd7 Bb4\evalbb}\\
  Black conducted the defense calmly and won brilliantly.
  }
\end{minipage}

\vspace{0.4cm}
\begin{quote}
\textit{\textbf{Coach's Note:} Gambits are the lifeblood of active, aggressive chess. When offering a gambit, mobilize every piece with maximum urgency and keep open lines aimed directly at the enemy king. When defending against a gambit, observe Capablanca's golden rule: never grab pawns at the cost of multiple tempi, and be fully prepared to return sacrificed material to neutralize the opponent's initiative and seize the counter-attack.}
\end{quote}

\clearpage

\section*{Book Exercises}
\addcontentsline{toc}{section}{Book Exercises}

\noindent
\exblock{build/diagrams/ex24-1.png}{Ex. 24-1}{\(\star\)}{\(\blacksquare\)}
\hfill
\exblock{build/diagrams/ex24-2.png}{Ex. 24-2}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex24-3.png}{Ex. 24-3}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex24-4.png}{Ex. 24-4}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex24-5.png}{Ex. 24-5}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex24-6.png}{Ex. 24-6}{\(\star\star\)}{\(\blacksquare\)}
\vspace*{\fill}
\clearpage
\noindent
\exblock{build/diagrams/ex24-7.png}{Ex. 24-7}{\(\star\star\)}{\(\blacksquare\)}
\hfill
\exblock{build/diagrams/ex24-8.png}{Ex. 24-8}{\(\star\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex24-9.png}{Ex. 24-9}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex24-10.png}{Ex. 24-10}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex24-11.png}{Ex. 24-11}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex24-12.png}{Ex. 24-12}{\(\star\star\)}{\(\square\)}

\clearpage

\section*{Lichess Exercises}
\addcontentsline{toc}{section}{Lichess Exercises}
'''

    # Add 4 pages of 6 Lichess exercises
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

    # Solutions section
    tex_content += r'''\section*{Solutions}
\addcontentsline{toc}{section}{Solutions}

\subsection*{Book Exercises}
\begin{description}[leftmargin=1.5em, labelindent=0pt, itemindent=-1.5em]
  \item[Ex. 24-1:] \textit{Finn -- Newgent, New York 1980:} (1.~e4 e5 2.~Nf3 Nc6 3.~Bc4 Nf6 4.~d4 exd4 5.~O-O Bc5) \textbf{6.~e5!} (1 point) \textbf{6...d5 7.~exf6 dxc4 8.~Re1+ Be6 9.~Ng5 Qd5 10.~Nc3 Qf5 11.~Nce4 Bf8 12.~Nxf7! Kxf7 13.~Ng5+ Kg8 14.~g4! Qxf6 15.~Rxe6 Qd8 16.~Qf3 Qd7}. Leads to Exercise 24-3.

  \item[Ex. 24-2:] \textit{A.~Denker -- I.~Avram, USA 1940:} \textbf{1.~Rxe5! Qxe5 2.~Qf3!} (2 points). White threatens both Qxf7\# and Qxa8+. Black cannot parry both threats.

  \item[Ex. 24-3:] \textit{Finn -- Newgent, New York 1980:} \textbf{1.~Re7!} (2 points). Black resigned in view of 1...Bxe7 2.~Qf7\#, 1...Nxe7 2.~Qf7\#, or 1...Qxe7 2.~Qd5+\evalww.

  \item[Ex. 24-4:] \textit{B.~Avrukh -- A.~Skripchenko, Linares 2001:} (Position after 20...Qxf5) \textbf{21.~Re8!} (2 points). Not 21.~Qxg8+?? Kxg8 22.~Re8+ Bf8\evalbb. After 21.~Re8! Black resigned: if 21...Qg6 22.~Rxg8+ Qxg8 23.~Qxf6+\evalww; if 21...Bxd7 22.~Qxg8\#; or 21...Bf8 22.~Rxf8+\evalww.

  \item[Ex. 24-5:] \textit{M.~Euwe -- R.~Reti, Amsterdam 1920:} (1.~e4 e5 2.~Nf3 Nc6 3.~Bc4 Nf6 4.~d4 exd4 5.~O-O Nxe4 6.~Re1 d5 7.~Bxd5 Qxd5) \textbf{8.~Nc3!} (1 point). Exploiting the pin on the e-file. If 8...Qa5 9.~Nxd4! Nxd4 10.~Qxd4 f5 11.~Bg5 Qc5 12.~Qd8+ Kf7 13.~Nxe4 fxe4 14.~Rad1 Bd6 15.~Qxh8 Qxg5 16.~f4 Qh4 17.~Rxe4 Bh3 18.~Qxa8 (Exercise 24-6).

  \item[Ex. 24-6:] \textit{M.~Euwe -- R.~Reti, Amsterdam 1920:} \textbf{1...Bc5+!} (1 point; if 2.~Kf1 Qf2\#) \textbf{2.~Kh1 Bxg2+! 3.~Kxg2 Qg4+ 4.~Kf1 Qf3+ 5.~Ke1 Qf2\#} (1 point, 2 points in total).

  \item[Ex. 24-7:] \textit{J.~Martinez Galan -- N.~Garcia Vicente, Canete 1994:} (Position after 14.~Bd2) \textbf{14...d3!} (2 points). A brilliant central counter-attack! If 15.~cxd3 Nd4!\evalbb{} or 15.~Qxd3? Bxh2+\evalbb. \textbf{15.~Qe4 Nd4 16.~g4 Nxf3+ 17.~Qxf3 Qxh2+ 18.~Kf1 Rhf8 19.~Qg2 Rxf2+! 20.~Qxf2 Qh1+\evalbb}. White resigned.

  \item[Ex. 24-8:] \textit{V.~Antoshin -- A.~Khasin, Moscow 1955:} (Position after 14.~Qe2) \textbf{14...Kd7!=} (2 points). Black fights for the open file with his king actively placed. 14...Rxe6 and 14...Ref8 are worth 1 point, but 14...Kd7! is most logical. \textbf{15.~Re4 Qf5 16.~Re1 Rxe4 17.~Qxe4 Qxe4 18.~Rxe4 Re8=}.

  \item[Ex. 24-9:] \textit{R.~Greger -- P.~Nielsen, Valby 1991:} (Position after 16...O-O) \textbf{17.~d5!} (1 point). This is the only way for White to get an advantage. If 17...cxd5? 18.~Qxd7\evalww, or 17...Bxd5? 18.~Nxd5\evalww. \textbf{17...Bf5 18.~dxc6 bxc6 19.~Rad1\evalpm}.

  \item[Ex. 24-10:] \textit{P.~Romanovsky -- A.~Rabinovich, Moscow 1920:} (Position after 12...Bxe1) \textbf{13.~Nc5!} (2 points). 13.~Nxe6 Bxf2+! 14.~Kxf2 fxe6 15.~Nc5 is not so good on account of 15...O-O+!\evalbb{} (1 consolation point). \textbf{13...Qb6 14.~Ndxe6! Bxf2+ 15.~Kxf2 fxe6 16.~Qd7+ Kf8 17.~Kg3 Qxc5 18.~Rf1+ Qf5 19.~Rxf5+ exf5 20.~Qxf5+ Ke8 21.~Qe6+ Kf8}. Leading to Exercise 24-11.

  \item[Ex. 24-11:] \textit{P.~Romanovsky -- A.~Rabinovich, Moscow 1920:} \textbf{1.~Bc1!\evalww} (2 points). 1.~Be3!\evalww{} is equally good (2 points). 1.~Qd7 is not bad (1 point), but the activation of the bishop decides immediately. \textbf{1...Re8} (or 1...a5 2.~Ba3+ Nb4 3.~c3\evalww) \textbf{2.~Ba3+ Ne7 3.~Bxe7+ Rxe7}. Leading to Exercise 24-12.

  \item[Ex. 24-12:] \textit{P.~Romanovsky -- A.~Rabinovich, Moscow 1920:} \textbf{1.~Qf5+!\evalww} (2 points; only 1 point for 1.~Qc8+). Black loses a rook: A.~1...Ke8 2.~Qc8+ Kf7 3.~Qxh8\evalww; B.~1...Kg8 2.~Qc8+ Kf7 3.~Qxh8\evalww; C.~1...Rf7 2.~Qc8+ Ke7 3.~Qxh8\evalww.
\end{description}

\vspace{0.2cm}
\begin{center}
\begin{tabular}{|c|c|c|}
\hline
\textbf{Points} & \textbf{Evaluation} & \textbf{Grading} \\
\hline
18--21 points & Excellent & Masterful play in gambit positions \\
15--17 points & Good & Solid understanding of development dynamics \\
11--14 points & Pass mark & Adequate basic tactical vision \\
\hline
\end{tabular}
\end{center}
\textit{If you scored less than \textbf{11 points}, we recommend that you read the chapter again and repeat the exercises which you got wrong.}

\vspace{0.4cm}
\subsection*{Lichess Exercises}
\begin{description}[leftmargin=1.5em, labelindent=0pt, itemindent=-1.5em]
'''

    # Format Lichess solutions to SAN
    for idx, p in enumerate(lichess, 1):
        cur_b = chess.Board(p['fen'])
        moves_formatted = []
        move_num = 1
        for u in p['solution'].split():
            m = chess.Move.from_uci(u)
            s = cur_b.san(m).replace('#', r'\#')
            if cur_b.turn == chess.WHITE:
                moves_formatted.append(f"\\textbf{{{move_num}.~{s}}}")
            else:
                if move_num == 1:
                    moves_formatted.append(f"\\textbf{{1...{s}}}")
                else:
                    moves_formatted.append(f"\\textbf{{{s}}}")
                move_num += 1
            cur_b.push(m)
        tex_content += f"  \\item[Ex. L-{idx}:] " + " ".join(moves_formatted) + "\n"

    tex_content += r'''\end{description}

\end{document}
'''

    out_file = "chapters/yusupov_fundamentals_1/Chapter24_Gambits/Chapter24_Gambits.tex"
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(tex_content)
    print(f"Generated {out_file} successfully!")

if __name__ == "__main__":
    generate_c24_tex()
