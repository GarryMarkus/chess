import json

def get_tex():
    return r'''\documentclass[12pt, twoside]{article}
\usepackage[a4paper, margin=2.0cm]{geometry}
\usepackage{fontspec}
\usepackage{graphicx}
\usepackage{enumitem}
\usepackage{amssymb}
\usepackage{microtype}
\usepackage{multicol}
\usepackage{setspace}
\usepackage{tocloft}

\pagestyle{plain}
\raggedright

% Macros for evaluation symbols
\newcommand{\evalpm}{\(\pm\)}
\newcommand{\evalmp}{\(\mp\)}
\newcommand{\evalww}{\(+\mbox{--}\)}
\newcommand{\evalbb}{\(\mbox{--}+\)}
\newcommand{\evaleq}{\(=\)}
\newcommand{\evalinf}{\(\infty\)}
\newcommand{\evalslw}{\(\pm\)}
\newcommand{\evalslb}{\(\mp\)}

\raggedbottom

\begin{document}

\begin{titlepage}
    \centering
    \vspace*{8cm}
    {\Huge \textbf{Chapter 2: Mating Motifs 2}\par}
    \vspace{1.5cm}
    {\Large Garry Markus\par}
    \vfill
\end{titlepage}

\clearpage
\tableofcontents
\clearpage

\section*{Theory}
\addcontentsline{toc}{section}{Theory}

In this lesson, we will study some more important mating motifs. Recognizing these patterns is crucial for launching successful attacks and anticipating your opponent's threats. First of all, let's look at an old opening trap.

\subsection*{Legal's Mate}
\addcontentsline{toc}{subsection}{Legal's Mate}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-1.png}
  \end{minipage}\\
  \vspace{0.1cm}
  \textbf{Diagram 2-1}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Legal's mate}\\
  \textbf{1.~e4 e5 2.~Nf3 Nc6 3.~Bc4 d6 4.~Nc3 Bg4?! 5.~h3}\\
  5.~Nxe5? is premature here, due to 5...Nxe5! and White loses a piece.\\
  \textbf{5...Bh5?}\\
  Better is 5...Be6.\\
  \textbf{6.~Nxe5!!}\\
  This famous combination was first discovered by Legal and now bears his name. Perhaps it is more typically the defender who sacrifices material by moving a pinned piece. Such moves are very effective and easy to overlook. After all, who is expecting his opponent to give away his strongest piece!\\
  \textbf{6...Bxd1?}\\
  Better is 6...Nxe5 7.~Qxh5 Nxc4 8.~Qb5+!, but Black still loses a pawn.\\
  Now comes a nice finish.\\
  \textbf{7.~Bxf7+ Ke7 8.~Nd5\#}\\
\end{minipage}

\vspace{0.5cm}
\begin{quote}
\textit{\textbf{Coach's Note:} A rare example of the cooperation between three minor pieces. The lesson to learn from this variation is that even a pinned piece can still move, as long as it is not protecting the king!}
\end{quote}

\vspace{0.5cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-2.png}
  \end{minipage}\\
  \vspace{0.1cm}
  \textbf{Diagram 2-2}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{H.Berliner -- Rott}\\
  \textit{Canadian Open, Montreal 1956}\\[0.2cm]
  The following example by a Correspondence World Champion illustrates another typical dynamic unpinning sacrifice.\\
  \textbf{1.~Nxe5! Bxd1 2.~Bb5+ c6}\\
  2...Nd7 3.~Bxd7+ Qxd7 4.~Nxd7+-\-\\
  \textbf{3.~dxc6}\\
  Black is powerless against the threats of c7+ and cxb7+.\\
  \textbf{3...Qc7 4.~cxb7+ axb5 5.~cxd8=Q+ Rxd8 6.~Nxd1+-\-}\\
\end{minipage}

\vspace{0.5cm}
\begin{quote}
\textit{\textbf{Coach's Note:} A common mistake beginners make when trying to execute a pin or unpin is forgetting about intermediate moves (zwischenzugs). Always calculate forcing moves like checks, captures, and threats before committing your pieces. Legal's mate teaches us that tactical awareness can turn a seemingly cramped opening into a spectacular miniature win!}
\end{quote}
\vspace{0.5cm}
\subsection*{Damiano\'s Mate}
\addcontentsline{toc}{subsection}{Damiano's Mate}
For this mating motif it is important to control the h7-square (h2-square), often by a pawn on g6 (or g3), or by a knight or a bishop. The startling sacrifice of a rook (or even two rooks) serves to speed up the attack. Let us study the following brilliant games.

\vspace{0.5cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-3.png}
  \end{minipage}\\
  \vspace{0.1cm}
  \textbf{Diagram 2-3}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{A.Baburin -- U.Adianto}\\
  \textit{Liechtenstein 1993}\\[0.2cm]
  \textbf{1...Nh5!}\\
  Black wants to open the h-file forcibly for his pieces.\\
  \textbf{2.~Be3}
\end{minipage}

\vspace{0.5cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-4.png}
  \end{minipage}\\
  \vspace{0.1cm}
  \textbf{Diagram 2-4}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{2...Ng3+! 3.~hxg3 hxg3 4.~Kg1 Ke7}\\
  White cannot prevent the combination which follows. The rook on f1 and the queen on e2 block the escape route of their own king.\\
  \textbf{5.~Qe1}\\
  5.~Rfe1 Rh1+!! 6.~Kxh1 Rh8+ 7.~Kg1 Rh1+!! 8.~Kxh1 Qh8+ 9.~Kg1 Qh2+ 10.~Kf1 Qh1+ 11.~Bg1 Qxg1\#
\end{minipage}

\vspace{0.5cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-5.png}
  \end{minipage}\\
  \vspace{0.1cm}
  \textbf{Diagram 2-5}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{5...Rh1+!!}\\
  White resigned, in view of 6.~Kxh1 Rh8+ 7.~Kg1 Rh1+!! 8.~Kxh1 Qh8+ 9.~Kg1 Qh2\#.
\end{minipage}

\vspace{0.5cm}
\begin{quote}
\textit{\textbf{Geometry Breakdown:} Notice how the rooks operate on the open h-file while the king is utterly trapped by its own pawns. The key to Damiano's mate is the control of the escape squares. The pawn or piece on g6 (or g3) is what makes the whole combination possible by taking away the flight squares. Without it, the king would just slip away into the center!}
\end{quote}
\vspace{0.5cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-6.png}
  \end{minipage}\\
  \vspace{0.1cm}
  \textbf{Diagram 2-6}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Model -- Goldberg}\\
  \textit{Leningrad 1929}\\[0.2cm]
  \textbf{1...Rh1+!! 2.~Kxh1 Rh8+ 3.~Kg1 Rh1+!! 4.~Kxh1 Qh6+ 5.~Kg1 Qh2\#}
\end{minipage}

\vspace{0.5cm}
\subsection*{Greco's Mate}
\addcontentsline{toc}{subsection}{Greco's Mate}
Named after the brilliant 17th-century Italian player Gioachino Greco.

\vspace{0.5cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-7.png}
  \end{minipage}\\
  \vspace{0.1cm}
  \textbf{Diagram 2-7}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{N.N. -- Greco}\\
  \textit{Rome 1620}\\[0.2cm]
  \textbf{1...Qxf2+!}\\
  The more prosaic 1...Ng3 also leads to mate.\\
  \textbf{2.~Kxf2 Ng4+ 3.~Kf1}\\
  Or 3.~Kf3 Nxh2\#.\\
  \textbf{3...Nxh2\#}
\end{minipage}

\vspace{0.5cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-8.png}
  \end{minipage}\\
  \vspace{0.1cm}
  \textbf{Diagram 2-8}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Greco's mate (2)}\\[0.2cm]
  \textbf{11.~Rxe4+!?}\\
  A risky sacrifice which led to immediate success in the game. Fortune favoured the brave!\\
  \textbf{11...dxe4 12.~Ng5! 0-0?}\\
  The correct move was 12...Ne5!, after which White would still have to demonstrate the soundness of the exchange sacrifice.\\
  \textbf{13.~Qh5}
\end{minipage}

\vspace{0.5cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-9.png}
  \end{minipage}\\
  \vspace{0.1cm}
  \textbf{Diagram 2-9}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  Black has no sensible defence left. The f7- and h7-squares cannot both be protected at the same time.\\
  \textbf{13...h6 14.~Nxf7}\\
  14.~Bxf7+ Rxf7+-\-\\
  \textbf{14...Qf6}\\
  14...Rxf7 15.~Bxf7+ and now either 15...Kh8 16.~Bxh6+-\- or 15...Kf8 16.~Ba3+ Ne7 17.~Bb3 Qe8 18.~Qd5, and the threat Qg8\# decides.\\
  \textbf{15.~Nxh6+ Kh8 16.~Nf7+ Kg8 17.~Qh8\#}
\end{minipage}

\vspace{0.5cm}
\begin{quote}
\textit{\textbf{Coach's Note:} Greco's mate perfectly illustrates the devastating power of a bishop on the a2-g8 (or a7-g1) diagonal. When the defender's king is cornered and stripped of its pawn shield, the bishop acts as a silent killer, denying the king its only flight square and setting the stage for a rook or queen sacrifice. Always be on the lookout for open diagonals pointing at the enemy king!}
\end{quote}
\vspace{0.5cm}
\subsection*{Lolli\'s Mate \& Blackburne\'s Mate}
\addcontentsline{toc}{subsection}{Lolli's Mate \& Blackburne's Mate}
A pawn on f6 (or f3) should put the defender on `red alert'. Things heat up even more if our queen is in the neighbourhood as well. Although mate on g7 can possibly be prevented, the defence often collapses if we can bring a rook or a knight into the attack.

\vspace{0.5cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-10.png}
  \end{minipage}\\
  \vspace{0.1cm}
  \textbf{Diagram 2-10}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Variation in the Queen's Gambit}\\[0.2cm]
  \textbf{1.~Qh6 Rg8 2.~Nf3!}\\
  2.~Rc3 (Rh3) would not be good, due to 2...e5!.\\
  \textbf{2...h5}\\
  Nor is Black saved by 2...g5 3.~h4! e5 (3...Rg6 4.~Qf8+ Rg8 5.~Qxf7+-\-) 4.~hxg5 Qf5 5.~g6 Qxg6 6.~Ng5 Qd3 7.~Qxh7+!! Rxh7 8.~Nxf7\#.\\
  Now comes a typical sacrifice.\\
  \textbf{3.~Ng5!! Qxg5 4.~Nxf7\#}
\end{minipage}

\vspace{0.5cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-11.png}
  \end{minipage}\\
  \vspace{0.1cm}
  \textbf{Diagram 2-11}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{M.Heintze -- S.Gratias}\\
  \textit{East German Women's Ch, Frankfurt/Oder 1977}\\[0.2cm]
  \textbf{1.~Bxg7+!}\\
  1.~dxe4 is also good, but not 1.~Rh3??, on account of 1...Re1+! 2.~Rxe1 Qxg2\#.\\
  \textbf{1...Rxg7 2.~f6! Rg8 3.~Qxh7+!!}\\
  Followed by Rh3+ and Rxh4\#.
\end{minipage}

\vspace{0.5cm}
\begin{quote}
\textit{\textbf{Coach's Note:} In Blackburne's mate the attacking side uses the power of the bishop pair and the knight on g5 for a startling queen sacrifice!}
\end{quote}

\vspace{0.5cm}
\begin{quote}
\textit{\textbf{Geometry Breakdown:} Lolli's mate revolves around the powerful advanced pawn on f6 (or f3). This pawn restricts the king's movements and supports the queen's infiltration. The primary threat is the queen landing on g7, but the beauty of this motif lies in its flexibility. If the g7 square is defended, the attacker can often pivot to the h-file or use the f6 pawn to force other weaknesses. This advanced pawn acts like a bone in the throat of the defender's position!}
\end{quote}
\vspace{0.5cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-12.png}
  \end{minipage}\\
  \vspace{0.1cm}
  \textbf{Diagram 2-12}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{A.Yusupov -- P.Scheeren}\\
  \textit{European Team Ch, Plovdiv 1983}\\[0.2cm]
  \textbf{1.~Qxh5!! Bxg5}\\
  Black cannot accept the queen sacrifice: 1...gxh5 2.~Bxh7\#. Nor can he play 1...Nxg5 2.~Qh8\#.\\
  \textbf{2.~Bxg6!}\\
  This second offer of a sacrifice, which Black cannot accept due to a rapid mate, opens up the king position even more.\\
  \textbf{2...f6 3.~f4+-\- Qg7 4.~fxg5 Nxg5}\\
  White has won the piece back and is still attacking. Black's position falls apart.\\
  \textbf{5.~h4 Ne4}\\
  If 5...Nh7, then 6.~Rd4! (Rg4) 6...f5 7.~Bxh7+ Qxh7 8.~Rg4+! fxg4 9.~Qg5+-\-.\\
  \textbf{6.~Bxe4 dxe4 7.~Rf4} (Rg4)\\
  And Black resigned, in view of the variation 7...Qh7 8.~Qxh7+ Kxh7 9.~Rd7+-\-.
\end{minipage}

\vspace{0.5cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-13.png}
  \end{minipage}\\
  \vspace{0.1cm}
  \textbf{Diagram 2-13}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{M.Olesen -- W.Buehl}\\
  \textit{US Open 1992}\\[0.2cm]
  \textbf{1.~Ng4!+-\- Nh5}\\
  1...Nxg4? 2.~Qxh7\#\\
  \textbf{2.~Qxh5!! gxh5 3.~Nh6\#}
\end{minipage}

\vspace{0.5cm}
\begin{quote}
\textit{\textbf{Coach's Note:} Blackburne's mate is a testament to the sheer attacking potential of the two bishops. Working in tandem with a knight, they slice through the enemy position like scissors. The key here is coordination: the knight creates immediate threats, often forcing a weakness, while the bishops cover critical diagonals, preventing any escape and setting up the final mating net.}
\end{quote}
\vspace{0.5cm}
\subsection*{Pillsbury\'s Mate}
\addcontentsline{toc}{subsection}{Pillsbury's Mate}
In this motif, which exploits the combined force of bishop and rook, an open g-file is decisive.

\vspace{0.5cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-14.png}
  \end{minipage}\\
  \vspace{0.1cm}
  \textbf{Diagram 2-14}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{H.Pillsbury -- F.Lee}\\
  \textit{London 1899}\\[0.2cm]
  \textbf{1.~Qf3!!}\\
  1.~Kd2 Qxf2+ 2.~Kc3, threatening Qg4+ or Rg1+, is also good.\\
  \textbf{1...Qxf3}\\
  1...Qg6 2.~Bxf8 Rxf8 3. 0--0 0+-\-\\
  \textbf{2.~Rg1+ Kh8 3.~Bg7+ Kg8 4.~Bxf6+ Qg4 5.~Rxg4\#}
\end{minipage}

\vspace{0.5cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-15.png}
  \end{minipage}\\
  \vspace{0.1cm}
  \textbf{Diagram 2-15}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{M.Euwe -- P.Romanovsky}\\
  \textit{Leningrad 1934}\\[0.2cm]
  Sometimes, the combinations do not lead to mate, but only to a gain of material, since the opponent may be in a position to avoid the worst.\\[0.2cm]
  \textbf{1...Nf3+!! 2.~gxf3 Qg5+ 3.~Ng2}\\
  3.~Kh1 Bxf3+-\-\\
  \textbf{3...h3 4.~Qxg7+! Qxg7 5.~Bxg7 hxg2\\evalbb{}}\\
  White loses a piece. If 6.~Bxf8, then 6...gxf1=Q+ 7.~Kxf1 Kxf8 \\evalbb{}.
\end{minipage}


\vspace{0.5cm}
\section*{Book Exercises}
\addcontentsline{toc}{section}{Book Exercises}

\newcommand{\exblock}[4]{%
  \begin{minipage}[t]{0.48\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.80\linewidth}
    \makebox[\linewidth][r]{#4}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/ex2-#1.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Ex. 2-#1 (#3)}
  \end{minipage}%
}

'''

def gen_book_exercises():
    import json
    with open("chapters/Chapter02_Mating_motifs_2/diagrams.json") as f:
        data = json.load(f)
    
    out = ""
    for i in range(1, 13):
        ex_id = f"ex2-{i}"
        if ex_id not in data: continue
        
        fen = data[ex_id]["fen"]
        to_move = data[ex_id]["to_move"]
        sym = r'\(\square\)' if to_move == "White" else r'\(\blacksquare\)'
        
        stars_map = {
            1: r'\(\star\)',
            2: r'\(\star\)',
            3: r'\(\star\)',
            4: r'\(\star\star\star\)',
            5: r'\(\star\)',
            6: r'\(\star\star\)',
            7: r'\(\star\)',
            8: r'\(\star\star\)',
            9: r'\(\star\star\)',
            10: r'\(\star\star\)',
            11: r'\(\star\star\)',
            12: r'\(\star\star\)'
        }
        stars = stars_map.get(i, r'\(\star\)')
        
        out += f"\\exblock{{{i}}}{{ {to_move} to move }}{{ {stars} }}{{ {sym} }}"
        if i % 2 == 1:
            out += "\n\\hfill\n"
        else:
            if i % 6 == 0 and i < 12:
                out += "\n\\vspace*{\fill}\n\\clearpage\n\\noindent\n"
            else:
                out += "\n\\vspace{0.5cm}\n\\noindent\n"
            
    return out

def gen_lichess_exercises():
    import json
    with open("chapters/Chapter02_Mating_motifs_2/lichess_exercises.json") as f:
        data = json.load(f)
    
    out = r'''

\clearpage
\section*{Lichess Exercises}
\addcontentsline{toc}{section}{Lichess Exercises}

\newcommand{\exblockB}[4]{%
  \begin{minipage}[t]{0.48\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.80\linewidth}
    \makebox[\linewidth][r]{#4}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/lic-#1.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Ex. L-#1 (#3)}
  \end{minipage}%
}
\noindent
'''
    for i, ex in enumerate(data):
        sym = r'\(\square\)' if ex["to_move"] == "White" else r'\(\blacksquare\)'
        stars = ex["stars"]
        
        out += f"\\exblockB{{{i+1}}}{{}}{{ {stars} }}{{ {sym} }}"
        if (i+1) % 2 == 1:
            out += "\n\\hfill\n"
        else:
            out += "\n\\vspace{0.1cm}\n\\noindent\n"
            
    return out

def gen_solutions():
    import json
    with open("chapters/Chapter02_Mating_motifs_2/lichess_exercises.json") as f:
        data = json.load(f)
        
    out = r'''
\clearpage
\section*{Solutions}
\addcontentsline{toc}{section}{Solutions}
\subsection*{Book Exercises}
\begin{description}[leftmargin=1.5em, labelindent=0pt, itemindent=-1.5em]
  \item[Ex. 2-1:] Pillsbury's mate. \textbf{1.~Qf3!!} (Not 1.~Rf1? due to 1...Ba6 \evalslb) \textbf{1...Qxf3} (A more stubborn try is 1...Qg6 2.~Kd2 Qh6+ 3.~Kc3 Re8 4.~Rg1+ Kf8 5.~Bg7+ Qxg7 6.~Rxg7 Kxg7 7.~Qxc6\evalww) \textbf{2.~Rg1+} Mate follows 1--0 (1 point)
  \item[Ex. 2-2:] Greco's mate. \textbf{1.~Ng5! h6 2.~Qg6!} Black resigned, he loses in all lines: 2...hxg5 3.~Qh5\# or 2...Qxc4+ 3.~Rxc4 hxg5 4.~h4\evalww. 2.~Nf7+? would not be so convincing. 2...Rxf7 3.~Qxf7 Nc6 \evalslb (1 point)
  \item[Ex. 2-3:] Damiano's mate. \textbf{1...Rh8+ 2.~Kg1 Rh1+!!} White resigned, in view of 3.~Kxh1 Rh8+ 4.~Kg1 Rh1+ 5.~Kxh1 Qh8+ 6.~Kg1 Qh2\#. (1 point)
  \item[Ex. 2-4:] Lolli's mate. \textbf{1.~Rf4!} (If you chose 1.~Qh6 you only get 1 point. After 1...Rg8 2.~Rf4 g5! Black wards off White's threats.) \textbf{1...Qc2} (The best defence. If 1...Rg8, then White has 2.~Rh4!, threatening 3.~Rxh7+ followed by 4.~Qh4\#.) \textbf{2.~Qh6!!} And Keres resigned, in view of 2...Qxb1+ 3.~Kh2 Rg8 4.~Qxh7+ Kxh7 5.~Rh4\#. (2 points)
  \item[Ex. 2-5:] Blackburne's mate. \textbf{1.~Qh5!!} (\(\Delta\) Qh7\#) \textbf{1...gxh5} (1...Nf6 2.~Bxf6\evalww or 1...h6 2.~Qxh6\evalww.) \textbf{2.~Bxh7\#} (1 point)
  \item[Ex. 2-6:] Damiano's mate. \textbf{1.~Rh8+!!} (1 point)
  \item[Ex. 2-7:] Greco's mate. \textbf{1.~Ng5!\evalww} (1 point)
  \item[Ex. 2-8:] Pillsbury's mate. \textbf{1...Qf3!!} (\(\Delta\) Qg2\#) 1...Bxg2 is not so good. \textbf{2.~gxf3 Rg5+ 3.~Kh1 Bxf3\#} (2 points)
  \item[Ex. 2-9:] Blackburne's mate. \textbf{1.~Qxh5!!\evalww} (\(\Delta\) Qh7\#) Black resigned. If 1...Bxe5 then 2.~Qxh7\#, or if 1...h6 then 2.~Qxg6\evalww. And if 1...gxh5 then 2.~Bxh7+ Kh8 3.~Ng6\#. (2 points)
  \item[Ex. 2-10:] Legal's mate. \textbf{1.~Nxe5!} (Equally good is 1.~Nxd4! Bxd1 2.~Bb5+ (2 points) 2...Qd7 3.~Bxd7+ Kxd7 4.~Bxe7 Bxe7 5.~Kxf3\evalww) \textbf{1...Bxd1?} \textbf{2.~Nf6+! gxf6 3.~Bxf7\#} (2 points)
  \item[Ex. 2-11:] Lolli's mate. \textbf{1.~Nf3!} (1 point) \textbf{1...Qf8 2.~Ng5!!} And Black resigned, due to 2...Qxh6 3.~Nxf7\#.
  \item[Ex. 2-12:] Legal's mate. \textbf{1...Nxe4!!} (But not 1...Bxf2+? due to 2.~Nxf2!\evalww.) \textbf{2.~Bxe7 Bxf2+ 3.~Kf1 Ng3\#} (2 points)
\end{description}

\subsection*{Lichess Exercises}
\begin{description}[leftmargin=1.5em, labelindent=0pt, itemindent=-1.5em]
'''
    for i, ex in enumerate(data):
        moves = ex['solution'].split()
        formatted_moves = ""
        if ex['to_move'].lower() == 'white':
            for j in range(0, len(moves), 2):
                move_num = j//2 + 1
                formatted_moves += f"\\textbf{{{move_num}.~{moves[j]}}} "
                if j+1 < len(moves):
                    formatted_moves += f"\\textbf{{{moves[j+1]}}} "
        else:
            formatted_moves += f"\\textbf{{1...{moves[0]}}} "
            for j in range(1, len(moves), 2):
                move_num = j//2 + 2
                formatted_moves += f"\\textbf{{{move_num}.~{moves[j]}}} "
                if j+1 < len(moves):
                    formatted_moves += f"\\textbf{{{moves[j+1]}}} "
        formatted_moves = formatted_moves.replace('#', r'\#')
        out += f"  \\item[Ex. L-{i+1}:] {formatted_moves.strip()}\n"
        
    out += r'''\end{description}
\end{document}
'''
    return out

tex = get_tex() + "\\noindent\n" + gen_book_exercises() + gen_lichess_exercises() + gen_solutions()

with open("chapters/Chapter02_Mating_motifs_2/Chapter02_Mating_motifs_2.tex", "w", encoding='utf-8') as f:
    f.write(tex)
