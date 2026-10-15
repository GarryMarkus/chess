import json
import os
import chess

def generate_c20_tex():
    lic_path = "chapters/yusupov_fundamentals_1/Chapter20_Weak_points/lichess_exercises.json"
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
    {\Huge \textbf{Chapter 20: Weak Points}\par}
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

\section*{Chapter 20: Weak Points}
\addcontentsline{toc}{section}{Weak Points}

\noindent
\textbf{Contents:} \quad \(\checkmark\) A weak square \quad \(\checkmark\) A weak point \quad \(\checkmark\) Weak squares in the castled position \quad \(\checkmark\) Exploiting the weaknesses

\vspace{0.15cm}
\begin{quote}
\textit{``By a weak square, we mean one in or near one's own territory which can, in the long run, be occupied by a hostile piece.''} --- M.~Euwe
\end{quote}

Normally, a square is only weak if your own pawns cannot protect it. But if your opponent is not in a position to exploit this potential weakness, then it is of no practical importance, and we do not call it a weak square.

The concept of a weak point is somewhat wider than that of a weak square. The term is used to describe not only a square but also a pawn, which can get no support from its fellow pawns and is under attack by your opponent.

\subsection*{Occupying Weak Squares \& Creating Outposts}
\addcontentsline{toc}{subsection}{Occupying Weak Squares \& Creating Outposts}

\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/20-1.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 20-1}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{M.~Botvinnik -- S.~Flohr}, \textit{Moscow 1936}\\[0.05cm]
  {\footnotesize
  \textbf{1.~c5!}\\
  An excellent decision. White obtains an outpost on d6, which he can occupy with his knight after the instructive manoeuvre Nb1-a3-c4-d6. Another option is b4-b5, with an attack on the point c6. Advancing the c-pawn somewhat weakens d4, but Black is in no position to attack it.\\
  \textbf{1...a5}\\
  Directed against b3-b4.\\
  \textbf{2.~Nb1 Qf8}\\
  S.~Agdestein found 2...Rd5!! with the idea 3.~Na3 b6! with wildly unclear play.\\
  \textbf{3.~Na3 Bd8 4.~Nc4 Bc7 5.~Nd6} (Diagram 20-2)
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
    \includegraphics[width=\linewidth]{build/diagrams/20-2.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 20-2}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{M.~Botvinnik -- S.~Flohr} (Cont.)\\[0.05cm]
  {\footnotesize
  At some point Black must swap off this knight, but White obtains an equally strong passed pawn:\\
  \textbf{5...Rb8 6.~Rb1}\\
  White plays positionally, preparing b3-b4 and increasing pressure on b7. The tactical 6.~Nxb7 Rxb7 7.~Qxc6 Bb8 8.~Qxe6+\evalww{} is also good.\\
  \textbf{6...Qd8 7.~b4 axb4 8.~Rxb4 Bxd6 9.~exd6 Qa5 10.~Rdb3 Re8 11.~Qe2 Qa8 12.~Re3 Kf7} (Diagram 20-3)\\
  11.~Rxb7 was premature due to 11...Rxb7 12.~Rxb7 Qxa4 with counterplay.
  }
\end{minipage}

\clearpage
\subsection*{Transforming Outposts into Passed Pawns}
\addcontentsline{toc}{subsection}{Transforming Outposts into Passed Pawns}

\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/20-3.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 20-3}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{M.~Botvinnik -- S.~Flohr} (Conclusion)\\[0.05cm]
  {\footnotesize
  \textbf{13.~Qc4}\\
  13.~Kg1 would be more prudent. Black can now obtain some counterplay.\\
  \textbf{13...b5 14.~Qc2}\\
  Not 14.~axb5? cxb5+ nor 14.~cxb6 c5+ 15.~b7 Rxb7 16.~Rxb7+ Qxb7+ 17.~Kf2 cxd4.\\
  \textbf{14...Rxd6 15.~cxd6 c5+ 16.~Kh3 cxb4 17.~Qc7+ Kg8 18.~d7 Rf8 19.~Qd6 h6 20.~Qxe6+ Kh7 21.~Qe8 b3 22.~Qxa8 Rxa8 23.~axb5 Rd8 24.~Rxb3 Rxd7 25.~b6\evalww}\\
  Black resigned. Analysis by M.~Botvinnik.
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
    \includegraphics[width=\linewidth]{build/diagrams/20-4.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 20-4}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{A.~Lilienthal -- P.~Keres}, \textit{Leningrad/Moscow 1941}\\[0.05cm]
  {\footnotesize
  \textbf{1.~h5!}\\
  The threat is h5-h6+, so Black has to weaken the f5-square.\\
  \textbf{1...gxh5 2.~Ne3 d6 3.~Nf5+!}\\
  From f5 the knight attacks not only the king but also the pawn on d6.\\
  \textbf{3...Kg6 4.~Qc3 Na6 5.~Qc6 Nc5 6.~f3 Nd3 7.~Qc7 b5 8.~Qxa7\evalww}\\
  The black position is completely lost.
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
    \includegraphics[width=\linewidth]{build/diagrams/20-5.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 20-5}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{S.~Tartakower -- Em.~Lasker}, \textit{St Petersburg 1909}\\[0.05cm]
  {\footnotesize
  Weak squares in a castled position are especially alarming:\\
  \textbf{1...g5! 2.~Qa2}\\
  2.~fxg5 Ne5! offers White no hope against ...Nf3+ (3.~Rc3 Rd3).\\
  \textbf{2...gxf4 3.~Re2 Qg6 4.~Qc2 Kh7 5.~Qc3 Rg8 6.~Kh1 Qh5\evalbb{} 7.~Rd2 fxg3 8.~Bxg3 Rxg3 9.~Qc6 Ne5 10.~Qe4+ Kg8 11.~Rdf2 Rg5 12.~Rc2 Rd1\evalbb}\\
  Black converted his decisive kingside attack.
  }
\end{minipage}

\clearpage
\subsection*{Exploiting Light Squares \& Piece Exchanges}
\addcontentsline{toc}{subsection}{Exploiting Light Squares \& Piece Exchanges}

\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/20-6.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 20-6}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{A.~Rubinstein -- R.~Spielmann}, \textit{Bad Pistyan 1912}\\[0.05cm]
  {\footnotesize
  \textbf{1...Bd4+ 2.~Kh1 Nf5!}\\
  Threatening ...Ng3+.\\
  \textbf{3.~Bxf5 Bxf5 4.~Re1+ Kf8 5.~Qf3}\\
  5.~h3 was necessary. Without the knight, it is hard to exploit g3.\\
  \textbf{5...h3! 6.~g3}\\
  Not 6.~g4 on account of 6...Qh4!\evalbb.\\
  \textbf{6...Qd7 7.~Bd2 Bg4 8.~Qf1 Qf5 9.~Rac1 Kg7 10.~Be3 Bf6 11.~b3 Rhe8 12.~Bf2 Bf3+ 13.~Kg1} (Diagram 20-7)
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
    \includegraphics[width=\linewidth]{build/diagrams/20-7.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 20-7}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{A.~Rubinstein -- R.~Spielmann} (Conclusion)\\[0.05cm]
  {\footnotesize
  \textbf{13...Bg2 14.~Rxe8 Bxf1 15.~Rxa8 Qd3 16.~Re8}\\
  16.~Rxf1 fails to 16...Qf3\evalbb.\\
  \textbf{16...Qf3! 17.~Kxf1 Qh1+ 18.~Bg1 Qg2+ 19.~Ke1 Qxg1+ 20.~Kd2 Qxh2+\evalbb}\\
  White resigned. If 21.~Ne2 Qg2 22.~Rg1 Qxg1!! 23.~Nxg1 h2 and wins.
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
    \includegraphics[width=\linewidth]{build/diagrams/20-8.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 20-8}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{M.~Botvinnik -- J.~Donner}, \textit{Amsterdam 1963}\\[0.05cm]
  {\footnotesize
  \textbf{1.~Nd4!}\\
  White wants to exchange light-squared bishops, so that later on he can occupy the weak square c6.\\
  \textbf{1...Bxg2 2.~Kxg2 Qc7 3.~Qb3! Rfc8 4.~Rfc1 Qb7+ 5.~Qf3!}\\
  Exchanging the pieces which control c6 to achieve a great advantage.\\
  \textbf{5...Nd5 6.~e4 N5f6 7.~b5} (Diagram 20-9)
  }
\end{minipage}

\clearpage
\subsection*{Controlling Open Files \& Central Domination}
\addcontentsline{toc}{subsection}{Controlling Open Files \& Central Domination}

\noindent
\begin{minipage}[t]{0.44\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.65\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{1pt}
    \includegraphics[width=\linewidth]{build/diagrams/20-9.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 20-9}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{M.~Botvinnik -- J.~Donner} (Cont.)\\[0.05cm]
  {\footnotesize
  White has gained control over c6 (if 7...Ne5 8.~Qe2 followed by f4 and Nc6).\\
  \textbf{7...a6 8.~Nc6 Bf8 9.~a4 axb5 10.~axb5 Rxa1 11.~Rxa1 Ra8} (Diagram 20-10)\\[0.05cm]
  \textit{The knight on c6 dominates the queenside.}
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
    \includegraphics[width=\linewidth]{build/diagrams/20-10.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 20-10}
\end{minipage}
\hfill
\begin{minipage}[t]{0.53\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{M.~Botvinnik -- J.~Donner} (Conclusion)\\[0.05cm]
  {\footnotesize
  \textbf{12.~Rd1!}\\
  A difficult move. White brings his rook onto a central file with more pressure. The black rook alone achieves little on the a-file.\\
  \textbf{12...Ne8 13.~Nc4 Nc5 14.~e5!}\\
  White relinquishes d5 only now that Black cannot exploit it. If 14...Nc7 15.~Rd7!! Nxd7 16.~Ne7+\evalww.\\
  \textbf{14...Rc8 15.~Ra1! Rc7}\\
  If 15...Ra8 16.~Rxa8 Qxa8 17.~Ne7+\evalww.\\
  \textbf{16.~Ra7 Qxa7 17.~Nxa7 Rxa7 18.~Nxb6\evalww}\\
  Black resigned (1-0).
  }
\end{minipage}

\vspace{0.15cm}
You should also try not to allow weaknesses to occur in your own camp, and to protect your weak points adequately. Find the weak points in the test positions and try to exploit them.

\vspace{0.15cm}
\begin{quote}
\textit{\textbf{Coach's Note:} Weak squares and weak pawns are fundamental targets in positional chess. A square is truly weak only when it cannot be protected by pawns and your pieces can permanently occupy it as an outpost. Look to exchange off the opponent's pieces that guard the weak square (especially defending bishops and knights), establish an unshakeable outpost, and coordinate your major pieces to attack the weaknesses that inevitably follow.}
\end{quote}

\clearpage
\section*{Book Exercises}
\addcontentsline{toc}{section}{Book Exercises}

\noindent
\exblock{build/diagrams/ex20-1.png}{Ex. 20-1}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex20-2.png}{Ex. 20-2}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex20-3.png}{Ex. 20-3}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex20-4.png}{Ex. 20-4}{\(\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex20-5.png}{Ex. 20-5}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex20-6.png}{Ex. 20-6}{\(\star\)}{\(\square\)}
\vspace*{\fill}
\clearpage
\noindent
\exblock{build/diagrams/ex20-7.png}{Ex. 20-7}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex20-8.png}{Ex. 20-8}{\(\star\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex20-9.png}{Ex. 20-9}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex20-10.png}{Ex. 20-10}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex20-11.png}{Ex. 20-11}{\(\star\star\star\)}{\(\blacksquare\)}
\hfill
\exblock{build/diagrams/ex20-12.png}{Ex. 20-12}{\(\star\star\)}{\(\square\)}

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
  \item[Ex. 20-1:] \textit{A.~Yusupov -- A.~Khalifman, Ubeda 1997:} \textbf{1.~Nb4!} (1 point). Double attack on a6 and f7. \textbf{1...a5} (not 1...Nb8? 2.~Bxf7) \textbf{2.~Bd5!} (2.~Nd5 \evalpm{} is possible, but it is useful to exchange light-squared bishops) \textbf{2...Bxd5} (2...Kc7 3.~Bxb7 Kxb7 4.~Nc2\evalpm; White has a better pawn structure, queenside pawns are blocked and central pawns remain mobile) \textbf{3.~Nxd5\evalpm}. Black has a weak pawn on b6.

  \item[Ex. 20-2:] \textit{T.~Petrosian -- A.~Chistiakov, Riga 1954:} \textbf{1.~g3!} (1 point). If 1.~Kg1 (also 1 point), then 1...Nb8!? However, 1.~Bxc6?? would be very bad due to 1...Re4+\evalbb. \textbf{1...Rf5 2.~Bxc6 Bxc6 3.~Ne5!} (another 1 point). White has occupied the weak point e5 and stands clearly better (\evalpm).

  \item[Ex. 20-3:] \textit{E.~Geller -- J.~Bolbochan, Stockholm 1962:} \textbf{1.~N1a2!} (2 points). The knight goes via b4 to d5. 1.~Nd5 (1 point) is not as good, since after the exchange on d5, White must take with the pawn, plugging the weakness. It is better to have a piece posted on d5! (After 1.~Nd3 comes 1...d5!). \textbf{1...Nc5} (1...a5 weakens b5) \textbf{2.~Nb4 a5 3.~Nbd5 Nxd5 4.~Nxd5 Bxd5 5.~Qxd5 Qxd5 6.~Rxd5 g6 7.~c3 Ra7 8.~Bb5\evalpm}.

  \item[Ex. 20-4:] \textit{E.~Geller -- I.~Boleslavsky, Moscow 1952:} \textbf{1.~c5!} (1 point, \evalpm). Taking control of the weakness on d6. \textbf{1...Nf8 2.~Qd6 Ne6 3.~Bc4 Bf8 4.~Qxc7 Nxc7 5.~Na5 Rb8 6.~Na4 Be6 7.~Bxe6 Nxe6 8.~Nc4 Nc7 9.~Nab6 Ne6 10.~b4 Nf4 11.~Rd2 Rbd8 12.~Rhd1 Rxd2 13.~Rxd2 Bg7 14.~Na5 Rb8 15.~Bxf4 exf4 16.~Nd7 Rd8 17.~Nxf6+ Bxf6 18.~Rxd8+ Bxd8 19.~Nxb7\evalww}.

  \item[Ex. 20-5:] \textit{A.~Karpov -- G.~Kuzmin, Moscow 1973:} \textbf{1.~e5!} (2 points). Karpov establishes full control over the f6-square. 26.~Bxg7 (1 point) is less effective. \textbf{1...d5} (controlling e4 and preventing the knight from joining the attack; after 1...dxe5 2.~Bxg7 Kxg7 3.~Ne4!\evalww{} White threatens Nc5, Ng5 and Nf6; 1...h6!?\evalpm{} may be Black's best try) \textbf{2.~Bxg7} (2.~Rf3!?\evalww) \textbf{2...Kxg7 3.~Rf6 h6 4.~Rdf1 Rxf6 5.~Rxf6 Re8 6.~Ne2} (6.~Nb5!? intending Nd6 is another direction) \textbf{6...Nc6 7.~Rd6} (7.~Nf4!? Nxd4 8.~Nxg6 fxg6 9.~Qxd4\evalww) \textbf{7...Qf5 8.~Ng3 Qd3 9.~Rxd5 Re6 10.~Qf4 Re7 11.~Kh2 Kg8 12.~Qxh6 Qc4 13.~Ne4\evalww}.

  \item[Ex. 20-6:] \textit{A.~Suetin -- S.~Furman, Leningrad 1963:} \textbf{1.~Qd6!} (1 point). \textbf{1...Qa7+} (after the exchange of queens, Black cannot protect a5: 1...Qxd6 2.~Nxd6 Nd7 3.~Nc4\evalww) \textbf{2.~Kf1 Nd7 3.~Qxc6\evalww}.

  \item[Ex. 20-7:] \textit{R.~Dautov -- J.~Polgar, Istanbul 2000:} \textbf{1.~Nd4!} (2 points). The weak point is c6! (Only 1 point for 1.~a3; 1.~Ne5 loses the b4-pawn). \textbf{1...Nf6 2.~b5 Bxg2 3.~Kxg2 Rd5 4.~Nc6 Qd7 5.~Qc2\evalpm} (the queen exchange with 5.~Rxd5? Qxd5+ 6.~Qf3 Qxf3+ 7.~Kxf3 a6= gives relief) \textbf{5...Qb7 6.~a4 h6 7.~e4 Rc5 8.~Qd3 Rxc1 9.~Rxc1 a6 10.~Rc4} (intending Rd4) \textbf{10...axb5 11.~axb5 Qc7} (or 11...Nd7?! 12.~Rd4 Nc5 13.~Qd1 Qc7 14.~e5\evalpm) \textbf{12.~Rd4\evalpm}.

  \item[Ex. 20-8:] \textit{J.~Nunn -- D.~King, Kilkenny 1997:} \textbf{1...f4!} (2 points, \evalmp). A temporary pawn sacrifice opening the kingside and creating f5 for the knight. If given time, White would play f2-f4 himself. \textbf{2.~gxf4 Rdf8 3.~Nf1 Nb3!} (using the weak b3-square to support the kingside initiative) \textbf{4.~Be3} (if 4.~Rb1 Nxc1 5.~Qxc1 Ng6\evalbb{} winning f4) \textbf{4...Nxa1 5.~Qxa1 Bc2 6.~Ng3 Nf5 7.~Qc1 Qa4 8.~Rh3 h6 9.~Bg4 hxg5 10.~fxg5 Rxh3 11.~Bxh3 Rh8} (26...Nh4+! is stronger) \textbf{12.~Qd2} (12.~Bxf5\evalmp{} had to be tried) \textbf{12...Nh4+ 13.~Kf1 Bd3+ 14.~Ne2 Nf3\evalbb}.

  \item[Ex. 20-9:] \textit{T.~Petrosian -- R.~Byrne, Moscow 1975:} \textbf{1.~e4!} (2 points). White needs to support his strong knight on d6. Otherwise pushed back after 22...Rd8. \textbf{1...Bc6 2.~e5!} (1 point) \textbf{2...Nd5 3.~h4} (3.~g3!?) \textbf{3...h6 4.~Nge4 Ba8} (4...Nf4 5.~Nf6+ Kg7 6.~f3\evalpm) \textbf{5.~g3\evalpm{} Nc6} (or 5...Nd7!? 6.~f4) \textbf{6.~f4 Nd4} (6...Nce7!? 7.~Kf2\evalpm) \textbf{7.~Rc5} (7.~Kf2!?\evalpm) \textbf{7...Nf5} (7...Rc7? 8.~Nf6+ Kh8 9.~Rxc7 Nxc7 10.~Nxf7+! Rxf7 11.~Bxg6 Rg7 12.~Rxd4 Rxg6 13.~Rd8+ Kg7 14.~Kf2\evalww{} Gagarin) \textbf{8.~Rdc1 Nxd6 9.~Nxd6 Rd7 10.~a4\evalww}.

  \item[Ex. 20-10:] \textit{M.~Botvinnik -- P.~Keres, Moscow 1948:} \textbf{1.~Nh5!} (2 points). The pawns on g7 and f6 are weak; the knight attacks both. After 1.~Ke3 or 1.~g4 (1 point for these moves) follows 1...g6. \textbf{1...Ne6 2.~Ke3 Ke7} (\(\Delta\) g6) \textbf{3.~d5 Nc5} (or 3...g6 4.~Nxf6 Kxf6 5.~dxe6\evalww) \textbf{4.~Nxg7 Kd6 5.~Ne6 Nd7} (5...Nxe6 6.~dxe6 Kxe6 7.~Kf4 wins easily) \textbf{6.~Kd4 Ne5 7.~Ng7 Nc4 8.~Nf5+ Kc7 9.~Kc3 Kd7 10.~g4 Ne5 11.~g5 fxg5 12.~hxg5 Nf3 13.~Kb4 Nxg5 14.~e5 h5 15.~e6+ Kd8 16.~Kxb5\evalww}.

  \item[Ex. 20-11:] \textit{M.~Aaron -- M.~Botvinnik, Leipzig 1960:} \textbf{1...Nc5!} (3 points). Tactical trick bringing the knight to the weak d3-square. (1 point for 1...Kd6, 1...Rf8, or 1...g5 which improve the position, but do not exploit d3). \textbf{2.~Ke2} (after 2.~bxc5 Rxc5 3.~Nxc4 Rxc4\evalmp{} the c3-pawn is weak) \textbf{2...Nd3 3.~Rb1 Kd6 4.~a4 g5 5.~Rd2 Rbc8 6.~b5 Rb8 7.~Nb3 e5 8.~Nc1 e4 9.~Kd1 f4 10.~Re2 g4 11.~fxe4 f3 12.~Ra2 dxe4\evalbb}.

  \item[Ex. 20-12:] \textit{V.~Smyslov -- G.~Borisenko, Moscow 1961:} \textbf{1.~a5!} (2 points). White isolates the c5-pawn, which will soon be a target. \textbf{1...Ne5 2.~Bb6} (2.~Bc7! f6 3.~Nc3! with idea Ne4 is another good way to attack c5, e.g. 3...Nd6 4.~Bxd6 Rxd6 5.~Ne4\evalww) \textbf{2...Ra8 3.~Rc3} (3.~Bxc5 Rc8 exposes c4; strong was 3.~Bc7! Re8 4.~Nd6 Nxd6 5.~Bxd6\evalww; however 3.~Na7? is premature due to 3...Nd6!) \textbf{3...Rc8} (if 3...f6 4.~Rb3! Kf7 5.~Na7! works: 5...Nd6 6.~Bxc5 Nexc4 7.~Bxc4 Nxc4 8.~Rxb7+\evalww) \textbf{4.~Na7 Re8 5.~Bxc5 Ng4 6.~h3\evalww}.
\end{description}

\vspace{0.2cm}
\begin{center}
\begin{tabular}{|c|c|c|}
\hline
\textbf{Points} & \textbf{Evaluation} & \textbf{Grading} \\
\hline
20--23 points & Excellent & Masterful positional understanding \\
17--19 points & Good & Solid grasp of weak points and outposts \\
12--16 points & Pass mark & Adequate positional awareness \\
\hline
\end{tabular}
\end{center}
\textit{If you scored less than \textbf{12 points}, we recommend that you read the chapter again and repeat the exercises which you got wrong.}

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

    out_file = "chapters/yusupov_fundamentals_1/Chapter20_Weak_points/Chapter20_Weak_points.tex"
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(tex_content)
    print(f"Generated {out_file} successfully!")

if __name__ == "__main__":
    generate_c20_tex()
