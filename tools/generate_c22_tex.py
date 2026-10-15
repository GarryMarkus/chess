import json
import os
import chess

def generate_c22_tex():
    lic_path = "chapters/yusupov_fundamentals_1/Chapter22_The_wrong_bishop/lichess_exercises.json"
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
    {\Huge \textbf{Chapter 22: The Wrong Bishop}\par}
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

\section*{Chapter 22: The Wrong Bishop}
\addcontentsline{toc}{section}{The Wrong Bishop}

\noindent
\textbf{Contents:} \quad \(\checkmark\) Fortress I \quad \(\checkmark\) Cutting off from the `saving corner' \quad \(\checkmark\) Fortress II

\vspace{0.15cm}
Sometimes in a game of chess, quite a large material advantage is not sufficient for victory. One example of this will be found in this lesson: an elementary defensive fortress based on the concept of the wrong bishop.

\subsection*{Fortress I: The Wrong Corner}
\addcontentsline{toc}{subsection}{Fortress I: The Wrong Corner}

\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/22-1.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 22-1}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Fortress 1}\evaleq\\[0.05cm]
  {\footnotesize
  Although White is ahead by a bishop and a pawn, he cannot win the game. All the black king has to do is remain in the corner. The light-squared bishop cannot drive the king out of h8:\\
  \textbf{1.~Kf6 Kg8 2.~h6 Kh8 3.~h7\evaleq}\\
  Stalemate. Even if White had multiple pawns on the h-file, the position would remain a draw!
  }
\end{minipage}

\vspace{0.15cm}
\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/22-2.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 22-2}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 1}\evalww\\[0.05cm]
  {\footnotesize
  It is only when the stronger side cuts the opposing king off from the saving corner that one can hope for a win:\\
  \textbf{1.~Ba2!\evalww}\\
  The black king cannot get into the corner and White wins by zugzwang.\\
  1.~Bh7? Kf7 2.~Kf2 would not be so good due to 2...Kf6! threatening ...Kg5: 3.~Be4 Kf7 4.~Bh7 Kf6\evaleq.
  }
\end{minipage}

\clearpage
\subsection*{Cutting Off \& Mutual Zugzwang}
\addcontentsline{toc}{subsection}{Cutting Off \& Mutual Zugzwang}

\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/22-3.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 22-3}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 2}\evalww\\[0.05cm]
  {\footnotesize
  \textbf{1.~Bh5!\evalww}\\
  White cuts the black king off along the e8-h5 diagonal. Of course not 1.~Bc2 in view of 1...Kf7\evaleq{} with a draw, as in Example 1.
  }
\end{minipage}

\vspace{0.15cm}
\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/22-4.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 22-4}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{C.~De Feijter, 1940}\\[0.05cm]
  {\footnotesize
  The motif `rook pawn and wrong bishop' offers surprising saving opportunities:\\
  \textbf{1.~Kc2!\evaleq}\\
  An instructive position of mutual zugzwang. With Black to move, it is drawn; with White to move, Black wins. (1.~Kc3?? loses to 1...Bb3\evalbb; 1.~Kc1?? loses to 1...Kb3\evalbb).
  }
\end{minipage}

\vspace{0.15cm}
\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/22-5.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 22-5}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{K.~Smith -- M.~Campos}, \textit{San Antonio 1972}\\[0.05cm]
  {\footnotesize
  \textbf{1...Rb2! 2.~Rxb2 Bxb2 3.~Kf3}\\
  To achieve a draw, White must swap off the g6-pawn or entice it onto the h-file! (1...g5?! 2.~Kf3 Kf5 3.~Kg2 leaves Black no progress).
  }
\end{minipage}

\clearpage
\subsection*{Technical Execution of the Defense}
\addcontentsline{toc}{subsection}{Technical Execution of the Defense}

\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/22-6.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 22-6}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{K.~Smith -- M.~Campos} (Analysis)\\[0.05cm]
  {\footnotesize
  After 3.~h4? Black finds the only route to victory:\\
  \textbf{3...Kg7! 4.~g4 Kh6! 5.~Kf3 Bc3 6.~Ke4 Be1 7.~h5 g5 8.~Kf5 Bc3 9.~Ke6 Kg7! 10.~Kf5 Bd2 11.~Ke6 Bc1 12.~Ke7 Bb2 13.~Ke6 Bf6 14.~Kf5 Kf7\evalbb}\\
  Black prevents the white king from reaching f7 and wins.
  }
\end{minipage}

\vspace{0.15cm}
\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/22-7.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 22-7}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{K.~Smith -- M.~Campos} (Game Continuation)\\[0.05cm]
  {\footnotesize
  Position after 3.~Kf3:\\
  \textbf{3...Kf5 4.~h4!}\\
  Not 4.~g4+? Kg5\evalbb. White realizes his plan.\\
  \textbf{4...Bc3 5.~g4+ Kf6 6.~g5+! Kf5} (Diagram 22-9)\\
  (6.~h5? g5\evalbb).
  }
\end{minipage}

\vspace{0.15cm}
\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/22-8.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 22-8}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Mutual Zugzwang}\\[0.05cm]
  {\footnotesize
  If Black tried 3...Kg5 4.~h3 Bc3 5.~Ke2! Kf5 6.~Kf2 Ke4 7.~Kg2! Be1 8.~Kf3! (Diagram 22-8):\\
  This is a position of mutual zugzwang. If Black moves his king, White immediately plays h4; after a bishop move, White plays g4+ and h4, securing the fortress.
  }
\end{minipage}

\clearpage
\subsection*{Defending Pawns \& Fortress II}
\addcontentsline{toc}{subsection}{Defending Pawns \& Fortress II}

\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/22-9.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 22-9}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{K.~Smith -- M.~Campos} (Conclusion)\\[0.05cm]
  {\footnotesize
  \textbf{7.~h5! gxh5 8.~Kg2 Kxg5\evaleq}\\
  White has reached the classic drawing position.
  }
\end{minipage}

\vspace{0.15cm}
\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/22-10.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 22-10}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{W.~von Holzhausen, 1910}\\[0.05cm]
  {\footnotesize
  \textbf{1.~Kc2!}\\
  1.~Kc1?? loses to 1...Bd3 2.~b4+ axb3\evalbb.\\
  \textbf{1...Ba2}\\
  1...Kb4 2.~Kb1 Kb3 3.~Ka1 Kc2 4.~b4\evaleq.\\
  \textbf{2.~b4+! axb3+ 3.~Kb2\evaleq}\\
  Reaching Fortress 2.
  }
\end{minipage}

\vspace{0.15cm}
\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/22-11.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 22-11}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Fortress 2}\evaleq\\[0.05cm]
  {\footnotesize
  Another important theoretical fortress. Black cannot win because of the bad position of the bishop:\\
  \textbf{1...Kb4 2.~Ka1 Kc3\evaleq}\\
  Stalemate.
  }
\end{minipage}

\clearpage
\subsection*{Avoiding Stalemate in the Wrong Bishop Structure}
\addcontentsline{toc}{subsection}{Avoiding Stalemate in the Wrong Bishop Structure}

In the final example, we see how a World Champion was able to impose his will despite the drawish tendencies:

\vspace{0.1cm}
\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/22-12.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 22-12}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{N.~Short -- G.~Kasparov}, \textit{Belgrade 1989}\\[0.05cm]
  {\footnotesize
  \textbf{1...Bd3! 2.~b3 Ke1 3.~Kb2 Kd2 4.~Ka1 Kc2 5.~Ka2 Kc1 6.~Ka1 Bb1!\evalbb}\\
  White is in zugzwang and must move the b4-pawn. This gives Black a b-pawn, but since White still has the b3-pawn, he will not be stalemated and will therefore lose.
  }
\end{minipage}

\vspace{0.2cm}
\begin{quote}
\textit{\textbf{Coach's Note:} The `wrong bishop' occurs when your passed pawn is a rook pawn (a- or h-pawn) and your bishop cannot control the queening square. If the defending king occupies the corner square of the opposite colour to your bishop, no amount of maneuvering can drive it out—it is an iron fortress. When ahead in material, always be alert to avoid liquidating into this ending, and when defending, actively sacrifice pawns or pieces to steer into this classic sanctuary.}
\end{quote}

\clearpage
\section*{Book Exercises}
\addcontentsline{toc}{section}{Book Exercises}

\noindent
\exblock{build/diagrams/ex22-1.png}{Ex. 22-1}{\(\star\)}{\(\blacksquare\)}
\hfill
\exblock{build/diagrams/ex22-2.png}{Ex. 22-2}{\(\star\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex22-3.png}{Ex. 22-3}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex22-4.png}{Ex. 22-4}{\(\star\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex22-5.png}{Ex. 22-5}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex22-6.png}{Ex. 22-6}{\(\star\star\)}{\(\square\)}
\vspace*{\fill}
\clearpage
\noindent
\exblock{build/diagrams/ex22-7.png}{Ex. 22-7}{\(\star\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex22-8.png}{Ex. 22-8}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex22-9.png}{Ex. 22-9}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex22-10.png}{Ex. 22-10}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex22-11.png}{Ex. 22-11}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex22-12.png}{Ex. 22-12}{\(\star\star\)}{\(\square\)}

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
  \item[Ex. 22-1:] \textbf{1...Bg3!} (1 point; not 1...Bf4? 2.~Kf3\evaleq). \textbf{2.~Kf3 Bh4!\evalbb} (or 2...Be1 cutting off the king as in Example 2).

  \item[Ex. 22-2:] \textit{J.~Perlis, 1901:} \textbf{1.~Ba4+!} (1 point) \textbf{1...Kc7 2.~Bxd7!} (1 point; 2.~Kd5? d6\evalbb). \textbf{2...Kxd7 3.~a6!} (1 point; 3.~Kd5? Bd3\evalbb). \textbf{3...bxa6 4.~Kd5\evaleq}. White runs into the saving corner (Fortress 1).

  \item[Ex. 22-3:] \textit{K.~Emmrich, 1921:} \textbf{1.~a6!} (1.~f7+? Bxf7 2.~a6 b5! 3.~a7 Bd5\evalbb). \textbf{1...bxa6 2.~f7+ Bxf7 3.~Kf6\evaleq} (2 points). Reaching Fortress 1.

  \item[Ex. 22-4:] \textit{M.~Lewitt, 1928:} \textbf{1.~Kf2!} (2 points; 1.~Kf3? Bg3! 2.~Ke2 Ke6 3.~Kf1 Bh2 4.~g4 h3\evalbb). \textbf{1...Bh2 2.~g4 h3} (2...hxg3+ 3.~Kg2\evaleq{} Fortress 2) \textbf{3.~Kf3 Ke6 4.~g5 Kf5 5.~g6 Kxg6 6.~Kg4\evaleq} (1 point).

  \item[Ex. 22-5:] \textit{A.~Dall Ava, 1929:} \textbf{1.~f8=Q+!} (1 point; 1.~Nd7 g5 2.~f8=Q+ Bxf8 3.~Nxf8 Kg7 4.~Ne6+ Kf6 5.~Nc5 also earns 1 point). \textbf{1...Bxf8 2.~Nf7+ Kg8 3.~Nh6+! gxh6 4.~Kc2\evaleq} (1 point). Fortress 1.

  \item[Ex. 22-6:] \textit{J.~Uchoa, 1936:} \textbf{1.~c3!} (1 point) \textbf{1...b3 2.~Kc1 Kd3 3.~Kb2 Kc4 4.~Ka1!} (1 point) \textbf{4...Kb5 5.~Kb2 Ka4 6.~c4 Kb4 7.~c5 Kxc5\evaleq}. Fortress 2.

  \item[Ex. 22-7:] \textit{L.~Prokes, 1947:} \textbf{1.~Kd2!} (1 point; 1.~Kd1? Bf5! 2.~Kd2 a3 3.~Kc3 Be6 4.~Kc2 Ba2 5.~Kc3 Kc5\evalbb; if 1...Bf5 2.~Kc3! Kc5 3.~Kb2\evaleq). \textbf{1...a3 2.~Kc2!} (1 point; 2.~Kc1? Bf5\evalbb; 2.~Kc3? Be6\evalbb) \textbf{2...Bf5+ 3.~Kb3\evaleq}.

  \item[Ex. 22-8:] \textit{B.~Avtsarov, 1951:} \textbf{1.~Na6!} (1 point; 1.~a3? a5! 2.~axb4 axb4 3.~Kc2 Bb5 4.~Kb2 Kd5 5.~Kb3 Kc5\evalbb). \textbf{1...Bxa6 2.~a3!} (1 point; 2.~Kb3? Kc5 3.~a3 Bc4+\evalbb). \textbf{2...bxa3+ 3.~Kxa3\evaleq}. Fortress 1.

  \item[Ex. 22-9:] \textit{A.~Ojanen, 1957:} \textbf{1.~c6!} (1 point; 1...Ke7 2.~c7 Kd7 3.~Ba4!) \textbf{1...Bxc6 2.~Ba4! bxa4 3.~Kd2!} (1 point; 3.~Kd1? Be4! 4.~Kc1 a3\evalbb) \textbf{3...a3 4.~Kc2\evaleq}. Fortress 1.

  \item[Ex. 22-10:] \textit{A.~Koranyi, 1962:} \textbf{1.~b3!} (1 point; 1.~Kb5? a4 2.~Kc4 Ke4 3.~Kc3 Ke3 4.~Kb4 Kd3 5.~Ka3 Bb3 6.~Kb4 Kc2\evalbb). \textbf{1...Bxb3 2.~Kb5 a4 3.~Kb4 Kd4 4.~Ka3 Kc3\evaleq} (1 point). Stalemate!

  \item[Ex. 22-11:] \textit{E.~Belikov, 1966:} \textbf{1.~Nb7+ Kc6} (1...Kc7 2.~Na5 Bd5 3.~Kd2 Kd6 4.~Kc2! Kc5 5.~Kc3\evaleq) \textbf{2.~Na5+!} (1 point) \textbf{2...bxa5 3.~Kd2 Kc5 4.~Kc3 a4 5.~Kb2\evaleq}. Fortress 1.

  \item[Ex. 22-12:] \textit{K.~Junker, 1976:} \textbf{1.~h4 Kd4 2.~h5 Ke5 3.~h6 Kf6 4.~Bh5!\evalww} (2 points; 4.~Bc2? Kf7=).
\end{description}

\vspace{0.2cm}
\begin{center}
\begin{tabular}{|c|c|c|}
\hline
\textbf{Points} & \textbf{Evaluation} & \textbf{Grading} \\
\hline
22--25 points & Excellent & Masterful endgame precision \\
18--21 points & Good & Solid understanding of wrong bishop fortresses \\
13--17 points & Pass mark & Adequate endgame knowledge \\
\hline
\end{tabular}
\end{center}
\textit{If you scored less than \textbf{13 points}, we recommend that you read the chapter again and repeat the exercises which you got wrong.}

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

    out_file = "chapters/yusupov_fundamentals_1/Chapter22_The_wrong_bishop/Chapter22_The_wrong_bishop.tex"
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(tex_content)
    print(f"Generated {out_file} successfully!")

if __name__ == "__main__":
    generate_c22_tex()
