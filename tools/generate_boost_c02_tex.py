import json
import os
import chess

def generate_boost_c02_tex():
    lic_path = "chapters/yusupov_boost_1/Chapter02_Pawn_weaknesses/lichess_exercises.json"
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
    {\Huge \textbf{Chapter 02: Pawn weaknesses}\par}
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

\section*{Chapter 02: Pawn weaknesses}
\addcontentsline{toc}{section}{Pawn weaknesses}

\noindent
\textbf{Contents:} \quad \(\checkmark\) Compact pawn structure \quad \(\checkmark\) Pawn islands \quad \(\checkmark\) Exploiting the weaknesses \quad \(\checkmark\) Evaluating the position

\vspace{0.15cm}
If we advance our pawns and these pawns are able to offer each other mutual support, then what we have are strong and mobile pawns. Without the support of other pawns, a single pawn can become very weak, since the opponent is in a position to attack it effectively with his pieces. The superior pawn structure is an important and long-term strategic advantage.

There are many situations in which a pawn structure is to some extent damaged: doubled or backward pawns, isolated or hanging pawns. Frequently it is simply impossible to hang on to the ideal compact structure. The pawn structure of the two sides can be evaluated rapidly by comparing the number of so-called pawn islands.

\subsection*{Pawn Islands in the Endgame}
\addcontentsline{toc}{subsection}{Pawn Islands in the Endgame}

\vspace{0.1cm}
\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-1.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 2-1}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Y.~Averbakh -- M.~Taimanov}\\[0.02cm]
  {\scriptsize USSR Ch., Moscow 1948}\\[0.05cm]
  {\footnotesize
  Black has four pawn islands to worry about, White, on the other hand, only has two. White's pawn structure is considerably better. He is able to attack each of the opposing pawn weaknesses in turn. This advantage is simplest to exploit in the endgame, because then the opponent can find even less counterplay. White soon obtains a decisive material advantage.\\
  \textbf{1.~Rb3! Nc8 2.~Rb5 Rc3}\\
  Passive defence would hold out no prospects at all: 2...Rf6 3.~Nd5 Rd6 4.~Ke2 Na7 5.~Nc7+! Kd8 6.~Rxf5\evalww.\\
  \textbf{3.~Re5+!}\\
  A useful intermediate check, which disrupts his opponent's defence. If 3...Kd8? 4.~Nd5 with the threat of Bg5+.\\
  \textbf{3...Ne6 4.~Nxe6 dxe6 5.~Rxe6+ Kf7 6.~Rh6 Kg8}\\
  6...Kg7 7.~Bd4+ Kxh6 8.~Bxc3 leads to a simple winning endgame, since the b-pawn is weak.\\
  \textbf{7.~Rf6 Rxa3 8.~Bh6!}\\
  The immediate 8.~Rxf5 is also winning.\\
  \textbf{8...Rd3+ 9.~Ke2 Rd8 10.~Rxf5 Nd6 11.~Rf4 b5 12.~h4 Nc4 13.~h5 Rb8 14.~Kd3 Ne5+ 15.~Kd4 Nd7 16.~Kc3 b4+ 17.~Kb2 Rb6 18.~Rg4+ Kf7 19.~Rg7+ Ke6 20.~Rxh7 Rb5 21.~Bg7 b3 22.~Bd4 Rd5 23.~Be3 Rb5 24.~Bd4 Rd5 25.~Bc3 Rb5 26.~Rxd7 Kxd7 27.~g4 Ke6 28.~h6 Rb7 29.~f4 Kd5 30.~Bg7 Kc4 31.~h7 Re7 32.~h8=Q Re2+ 33.~Kc1 1-0}
  }
\end{minipage}

\clearpage

\subsection*{Fixing and Attacking the Backward Pawn}
\addcontentsline{toc}{subsection}{Fixing and Attacking the Backward Pawn}

\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-2.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 2-2}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{B.~Spassky -- Y.~Averbakh}\\[0.02cm]
  {\scriptsize Kharkov 1963}\\[0.05cm]
  {\footnotesize
  White wins back the d4-pawn and is better placed, since Black has more pawn islands. The d6-pawn is particularly weak. White has a simple plan: direct his major pieces against the pawn weakness.\\
  \textbf{1.~Bxf6 Qxf6 2.~Nxd4!}\\
  Of course 2.~Qxd4?! would allow Black to keep queens with 2...Ne5!, after which White's knight must retreat.\\
  \textbf{2...Ne5}\\
  2...Nc5 is met by 3.~b4 Ne6 4.~Nf5 Nf4 5.~Qf3\evalpm. If 2...Bb7 3.~Nf5 Qxb2 4.~Nxd6 and the active knight placement compensates White dynamically.\\
  \textbf{3.~Bb3 Bd7 4.~Rc1 Rac8 5.~Qd2} (Diagram 2-3).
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
    \includegraphics[width=\linewidth]{build/diagrams/2-3.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 2-3}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Position after 5.~Qd2}\\[0.05cm]
  {\footnotesize
  \textbf{5...Ng6}\\
  Black tries to simplify. If 5...Rxc1 6.~Rxc1 Rc8 7.~Rd1!? Qg6 8.~Qe3 Nc4 9.~Bxc4 bxc4 10.~Ne2 Bc6 11.~Ng3! Re8 12.~Qb6 Bxe4 13.~Rxd6\evalpm.\\
  \textbf{6.~Rcd1! Ne5 7.~f4 Nc4 8.~Bxc4 bxc4}\\
  8...Rxc4 9.~b3 Rc7 10.~Nf3 Rc6 is met by 11.~e5! winning the pawn.\\
  \textbf{9.~Ne2!}\\
  A very strong regrouping. The knight heads for c3 to defend e4, leaving the d-file open for the heavy pieces.\\
  \textbf{9...Ba4 10.~Rc1 Rfd8 11.~Nc3 Bc6 12.~Rcd1 h6 13.~Qe3 Rb8 14.~Re2 Rbc8 15.~Rd4 Bb7 16.~Red2 Qe7} (Diagram 2-4).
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
    \includegraphics[width=\linewidth]{build/diagrams/2-4.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 2-4}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Position after 16...Qe7}\\[0.05cm]
  {\footnotesize
  Not only is the pawn on d6 weak, the same applies to its colleague on c4. Spassky finds another way to regroup in order to take possession of the weak square on d6.\\
  \textbf{17.~Qg3! Kf8 18.~f5 Re8}\\
  18...Rc6 is met by the typical breakthrough 19.~e5!\evalww.\\
  \textbf{19.~Rxd6 Qe5 20.~Qxe5 Rxe5 21.~R2d4 a5 22.~Rb6 Ba8 23.~Ra6 Ke8 24.~Kf2 Kf8 25.~Ke3 Rec5 26.~Rd7 Bc6 27.~Rda7 a4 28.~Kd4 Be8 29.~Rb6 h5 30.~g4 h4 31.~Rbb7 R5c6 32.~Nd5 Rd8 33.~g5 Rcd6 34.~Kxc4 Rc6+ 35.~Kd4 Rc2 36.~Ke5 Rc4 37.~g6 f6+ 38.~Nxf6 gxf6+ 39.~Kxf6 Rc6+ 40.~Kg5 1-0}
  }
\end{minipage}

\vspace{0.25cm}
\subsection*{Shattering the Opponent's Pawn Structure}
\addcontentsline{toc}{subsection}{Shattering the Opponent's Pawn Structure}

\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-5.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 2-5}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{E.~Eger -- M.~Taimanov}\\[0.02cm]
  {\scriptsize Luxembourg 1963}\\[0.05cm]
  {\footnotesize
  This game demonstrates how to obtain a better pawn structure by active play.\\
  \textbf{1...a4! 2.~bxa4?!}\\
  Better is 2.~Rac1 a3 3.~Ba1. If 2.~Nf1 a3 3.~Rxd8+ Qxd8 4.~Bc1 Qd6 5.~Be3 Rd8\evalbb{} Black commands the only open file.\\
  \textbf{2...Nd7 3.~Nb3 Bf8!?}\\
  3...Rxa4! would be even simpler: 4.~Nbd4 exd4 5.~Qxa4 dxc3 6.~Ba3 Qa8!\evalbb.\\
  \textbf{4.~a5 Nxa5 5.~Nxa5 Rxa5 6.~c4 Bg7} (Diagram 2-6).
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
    \includegraphics[width=\linewidth]{build/diagrams/2-6.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 2-6}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Position after 6...Bg7}\\[0.05cm]
  {\footnotesize
  It is very interesting to watch how Black exploits his structural advantage.\\
  \textbf{7.~Bf1 Qa8}\\
  First he takes aim at the a2-pawn.\\
  \textbf{8.~Bc3 Ra3 9.~Qb2 Qa7 10.~Rd2 Ra8 11.~Ne1} (Diagram 2-7).\\
  White can still hang on to the pawn, but Black now transitions into an endgame where weaknesses are simpler to attack.\\
  \textbf{11...Qb6!}\\
  11...Nb6 12.~Bxe5 Bxe5 13.~Qxe5 Nxc4 fails to 14.~Bxc4 Bxc4 15.~Rad1 with the threat of Rd8+.\\
  \textbf{12.~Qxb6 Nxb6}\\
  Now Black attacks the c4-pawn.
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
    \includegraphics[width=\linewidth]{build/diagrams/2-7.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 2-7}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Position after 11.~Ne1}\\[0.05cm]
  {\footnotesize
  \textbf{13.~c5! Rxc3}\\
  13...Nd7 14.~Bb4 Rxa2 is simpler.\\
  \textbf{14.~cxb6 cxb6 15.~Rb2 Rca3 16.~Rxb6 Rxa2 17.~Rab1?}\\
  The loss of the f-pawn weakens the kingside. White had to play 17.~Rxa2 Rxa2 18.~Kg2.\\
  \textbf{17...Rxf2+ 18.~Kg1 Rfa2 19.~Rxb7 R8a3 20.~g4 Bf6 21.~R1b2 Rg3+ 22.~Bg2 Raa3 23.~Kh2 Bg5 24.~Nc2 Rac3 25.~Kg1 Bc1 0-1}
  }
\end{minipage}

\vspace{0.4cm}
\begin{quote}
\textit{\textbf{Evaluating the position:} When evaluating a position, it is not only the pawn structure which is important, but also other elements of the position (e.g. piece activity, the presence of an open file, or the safety of the opposing king). Sometimes dynamic factors can even play a greater role and more than compensate for a weakened pawn structure!}
\end{quote}

\clearpage

\section*{Book Exercises}
\addcontentsline{toc}{section}{Book Exercises}

\noindent
\exblock{build/diagrams/ex2-1.png}{Ex. 2-1}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex2-2.png}{Ex. 2-2}{\(\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex2-3.png}{Ex. 2-3}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex2-4.png}{Ex. 2-4}{\(\star\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex2-5.png}{Ex. 2-5}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex2-6.png}{Ex. 2-6}{\(\star\)}{\(\square\)}
\vspace*{\fill}

\clearpage
\noindent
\exblock{build/diagrams/ex2-7.png}{Ex. 2-7}{\(\star\star\)}{\(\blacksquare\)}
\hfill
\exblock{build/diagrams/ex2-8.png}{Ex. 2-8}{\(\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex2-9.png}{Ex. 2-9}{\(\star\)}{\(\blacksquare\)}
\hfill
\exblock{build/diagrams/ex2-10.png}{Ex. 2-10}{\(\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex2-11.png}{Ex. 2-11}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex2-12.png}{Ex. 2-12}{\(\star\star\)}{\(\square\)}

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
  \item[Ex. 2-1:] \textit{R.~Fine -- A.~Alekhine, Margate 1937:} \textbf{1.~e4!} (1 point) \textbf{1...Nf6 2.~Qxb4\evalpm}. The game continued: 2...Rd8 3.~Rxd8 Qxd8 4.~Nc5 Qd6 5.~Qc3 h6 6.~Nd3 Nd7 7.~h4 Ng6 8.~Bh3 Ngf8 9.~b4 h5 10.~Nc5 Nf6 11.~Qc4 Qe7 12.~Nb3! Qd6 13.~Na5 Qd2 14.~Nxc6 Qe1+ 15.~Bf1 Nxe4 16.~Qe2 Qxe2 17.~Bxe2 g6 18.~Nxe5 Nc3 19.~Bd3 Kg7 20.~f4 Nd5 21.~b5 Kf6 22.~Kf2 Nb6 23.~Ke3 Na4 24.~Kd4 Ne6+ 25.~Kd5 Nc7+ 26.~Kc6 Ne6 27.~b6 Nd8+ 28.~Kd7 Ne6 29.~b7 Nac5+ 30.~Kc8 1-0.

  \item[Ex. 2-2:] \textit{A.~Kotov -- N.~Kopylov, USSR Ch., Moscow 1951:} \textbf{1.~Ndc3!} (1 point) \textbf{1...Nf7 2.~Rfd1 Be7 3.~Nb5 Rd8 4.~Qd2\evalpm}. Black can no longer protect the d6-pawn. If 4...a6 5.~Nbxd6 Nxd6 6.~Nxd6 Rxd6 7.~Rxd6 Bxd6 8.~Qxd6 Qxd6 9.~Rxd6\evalww. The game continued: 4...Nd4 5.~exd4 exd4 6.~Nc7 Ne5 7.~Nd5 Qf7 8.~Qe1 g5 9.~Rb3 Nxc4 10.~Nxe7+ Qxe7 11.~Nxg5! Ne3 12.~Bxe3 dxe3 13.~Ne4 d5 14.~Rxe3 dxe4 15.~Rxe4 Rxd1 16.~Qxd1 Re5 17.~Rg4+ Kh8 18.~Qd2 Re6 19.~Qc3+ 1-0.

  \item[Ex. 2-3:] \textit{M.~Taimanov -- A.~Suetin, USSR Ch., Kiev 1954:} \textbf{1.~Nxc5!} (1 point; not 1.~b3?! Nd4). \textbf{1...Bxc5 2.~Bxc5 Nxc5 3.~Qxc5 Rxb2 4.~Nxe5!} (another 1 point; not 4.~Qxc6? Qxc6 5.~Rxc6 Bb7 6.~Rc7 Kd8! 7.~Rc1 Rxa2\evalmp). \textbf{4...Qe6} (if 4...fxe5? 5.~Qxe5+\evalww) \textbf{5.~Qxc6+ Qxc6 6.~Nxc6\evalpm{} Bh3 7.~f3 O-O 8.~Kf2 Re8 9.~Nd4 Rxa2 10.~Ra1 Rb2 11.~Rxa7\evalww}.

  \item[Ex. 2-4:] \textit{A.~Rubinstein -- A.~Alekhine, London 1922:} \textbf{1...Kf8!} (2 points). The black king marches to d4 to defend its passed pawn, then carries on to c3 to attack the b3-pawn. \textbf{2.~Kg2 Ke7 3.~Bg8 Kd6 4.~Bf7 Kc5 5.~Bxh5 Nxb3 6.~Kf3} (if 6.~g4 Nd2 7.~Bf7 b3 8.~Bxb3 Nxb3 9.~g5 Nd4 10.~gxf6 Kd6\evalbb) \textbf{6...Kd4 7.~Bf7 Kd3!\evalbb{} 8.~Bxb3 Kd2 9.~Bc4 b3 10.~Bxb3 e2 0-1}.

  \item[Ex. 2-5:] \textit{M.~Botvinnik -- D.~Bronstein, World Ch. (3), Moscow 1951:} In the game White played 1.~a4? and allowed Black to hold: 1...Rd8 2.~Kf3 Bf6 3.~Nd4 Kg7 4.~Nb5 Kf8 5.~Nc7 d4 6.~c4 Be7 7.~Nd5 Bc5 8.~Ke2 Re8+ 9.~Kd3 b6 10.~g4 Kg7 11.~Rh1 h4 12.~g5 Re5 13.~Rg1 Kf8 14.~f3 Kg7 15.~f4 Re8 16.~Kd2 Re6 17.~Re1 Rxe1 18.~Kxe1 Kf8 19.~Ke2 Ke8 20.~Kd3 Kd7 21.~Ke4 Kd6 22.~Nf6 Ke6 1/2-1/2. Instead, White could have won immediately: \textbf{1.~Ne3!} (1 point) \textbf{1...d4 2.~Nc2 d3 3.~Nd4! Bxd4 4.~Rxd3\evalpm} (another 1 point).

  \item[Ex. 2-6:] \textit{White -- Mankus, Moscow 1977:} \textbf{1.~c5!} (1 point) \textbf{1...Qe7 2.~cxd6 cxd6 3.~Qb6\evalpm}. Black has three pawn islands and the d6-pawn is a chronic weakness. The game concluded: 3...Be4? 4.~Qd4+ Kg8 5.~Bxe4 Qxe4 6.~Qxe4 Rxe4 7.~Rxd6\evalww. More stubborn was \textbf{3...Red8 4.~Rd4 Rd7 5.~Rc1\evalpm}.

  \item[Ex. 2-7:] \textit{G.~Iskov -- Black, Esbjerg 1980:} \textbf{1...d5!} (2 points; 1...f5 is worth only 1 point due to 2.~Rxd3 fxe4 3.~Rxd6). Black sacrifices the backward pawn to support the advanced passed pawn on d3. \textbf{2.~exd5?!} (if 2.~f3 d4 3.~Rxd3 Bf8\evalmp; if 2.~Rxd3 dxe4 3.~Rd6 Ra8\evalmp) \textbf{2...e4 3.~b3} (if 3.~Rfe1 f5 4.~Rxd3 Bxb2\evalmp) \textbf{3...O-O 4.~Nc4 Rcd8 5.~d6 Bc3 6.~a3 Rfe8 7.~g3 e3! 8.~gxf4 e2 9.~Rg1+ Kf8 0-1}.

  \item[Ex. 2-8:] \textit{White -- J.~Eslon, Can Picafort 1981:} \textbf{1.~a5!} (1 point). White trades off a potentially weak pawn while saddling Black with a permanent weakness on b6. \textbf{1...Qc7 2.~axb6 axb6 3.~Rec1\evalpm}. Black is left with a weak isolated pawn on b6.

  \item[Ex. 2-9:] \textit{G.~Levenfish -- V.~Mikenas, USSR Ch., Moscow 1940:} \textbf{1...b5!} (1 point) \textbf{2.~Qe2 Qe6 3.~Bc1} (if 3.~d5? Qe5!) \textbf{3...b4! 4.~Ne4} (if 4.~Qxe6 Nxe6 5.~Ne4 Be7\evalbb) \textbf{4...Rxa2 5.~Rxa2} (if 5.~Nxd6 Qxe2\evalbb) \textbf{5...Rxa2 6.~Qf3 Bf8\evalbb}.

  \item[Ex. 2-10:] \textit{V.~Simagin -- P.~Keres, Moscow 1963:} \textbf{1.~Kc4!} (1 point). The c5-pawn is weak and the white king marches to attack it. \textbf{1...Bc7 2.~Na4! Bxa5 3.~Nxc5 Bb6 4.~Nxa6\evalww{} Be3 5.~Nb4 Bc1 6.~b3 Bf4 7.~Nc2 Be5 8.~Nd4 Bf6 9.~b4 Be7 10.~Nf3 Bf6 11.~Kd3 c5 12.~b5 Kd5 13.~c4+ Ke6 14.~Ke4 Kd6 15.~b6 Kc6 16.~Ne5+!} (if 16...Kxb6 17.~Nd7+\evalww) \textbf{16...Kb7 17.~Nd7 Bd4 18.~Kd5 1-0}.

  \item[Ex. 2-11:] \textit{R.~Kholmov -- Goljak, Ashkhabad 1961:} \textbf{1.~b3!} (1 point). Prepares Ba3 with direct pressure against c5. \textbf{1...Be7 2.~Ba3 Nd7 3.~Rad1! e5} (if 3...O-O 4.~d4\evalpm) \textbf{4.~Nxc5! Nxc5 5.~d4 exd4} (if 5...Qc7 6.~Bxc5 Bxc5 7.~dxc5 f6 8.~f4\evalww) \textbf{6.~Rxd4 Qe6 7.~Qd2! Qxe1+ 8.~Qxe1 Ne6 9.~Qe4 Rc8 10.~Bd6\evalww}.

  \item[Ex. 2-12:] \textit{White -- S.~Hmadi, Tunis 1985:} \textbf{1.~Nd4!} (2 points; 1.~Re1 and 1.~Bxe4 each receive 1 consolation point). In the endgame it is easier to exploit the opponent's pawn weaknesses. \textbf{1...Qxe2} (if 1...Qh6 2.~f3 e5 3.~Nc2\evalpm) \textbf{2.~Rxe2 Rf6 3.~Rfe1 e5 4.~Nb3!} (not 4.~Nc2? Nc5) \textbf{4...a5 5.~f3 a4 6.~Nc1 Nd6 7.~Rxe5\evalww}.
\end{description}

\vspace{0.2cm}
\begin{center}
\begin{tabular}{|c|c|c|}
\hline
\textbf{Points} & \textbf{Evaluation} & \textbf{Grading} \\
\hline
15--17 points & Excellent & Outstanding mastery of pawn weakness exploitation \\
12--14 points & Good & Solid positional understanding \\
9--11 points & Pass mark & Adequate grasp of backward and isolated pawns \\
\hline
\end{tabular}
\end{center}
\textit{If you scored less than \textbf{9 points}, we recommend that you read the chapter again and repeat the exercises which you got wrong.}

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

    out_file = "chapters/yusupov_boost_1/Chapter02_Pawn_weaknesses/Chapter02_Pawn_weaknesses.tex"
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(tex_content)
    print(f"Generated {out_file} successfully!")

if __name__ == "__main__":
    generate_boost_c02_tex()
