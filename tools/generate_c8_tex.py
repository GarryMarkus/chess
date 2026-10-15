import json
import os

with open('chapters/yusupov_fundamentals_1/Chapter08_Centralizing_the_pieces/lichess_exercises.json', 'r', encoding='utf-8') as f:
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
    {\Huge \textbf{Chapter 8: Centralizing the Pieces}\par}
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

\section*{Chapter 8: Centralizing the Pieces}
\addcontentsline{toc}{section}{Centralizing the Pieces}

As we already know, in the game of chess the centre plays an important role. \textbf{Whoever controls the centre can also attack successfully on the flanks.} Dominating the centre is an important strategic goal in the opening and in the middlegame. But even in the endgame you cannot ignore the centre.

In Chapter 6 we learned that \textbf{the relative value of a piece increases if it is positioned in the centre}, for example, a knight in the centre controls at least twice as many squares as it does on the edge of the board. Also the activity of the pieces is considerably greater when they are in the centre. Even if the pieces only control central squares, they are mostly doing useful work and can very quickly be activated or centralized. But a centralized piece can often dominate the whole position.

\subsection*{King and Bishop Centralization in the Endgame}
\addcontentsline{toc}{subsection}{King and Bishop Centralization in the Endgame}

In the endgame, the power of a centralized minor piece often proves completely decisive, especially when supported by an active, centralized king.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/8-1.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 8-1}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{S.Tarrasch -- A.Rubinstein}\\
  \textit{San Sebastian 1912}\\[0.15cm]
  The dark-squared bishop is occupying a powerful post in the centre and its influence can be felt on both wings. Rubinstein very cleverly makes use of this advantage.\\[0.15cm]
  \textbf{1...Rb2!}\\[0.15cm]
  Black wants to exchange rooks.\\
  \textbf{2.~Rxb2 Bxb2 3.~Rd2 Bd4 4.~Nh3?!}\\[0.15cm]
  4.~Rc2 would be better.\\
  \textbf{4...Ke6! 5.~Rc2 Kd6\evalbb}\\[0.15cm]
  His opponent can find no antidote to the extremely powerful bishop.\\
  Of course, not 5...Bxd3?? 6.~Rd2.\\
  \textbf{6.~f5?! Rc8! 7.~Bd1 Rxc2+ 8.~Bxc2 Ke5}\\[0.15cm]
  With the exchange of rooks, Black's advantage grows, since the black king can now take an active part in the game.\\
  \textbf{9.~g4 Be3 10.~Kf3 Kd4\evalbb}
\end{minipage}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/8-2.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 8-2}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{S.Tarrasch -- A.Rubinstein}\\
  \textit{San Sebastian 1912}\\[0.15cm]
  The king's invasion of the centre decides the game. Black won this endgame easily.\\[0.25cm]
  Notice how Rubinstein first centralized his dark-squared bishop on d4, paralyzing White's queenside, and then systematically marched his king into the heart of White's camp via e6--d6--e5--d4. A centralized king in the endgame transforms from a passive spectator into a lethal attacking piece!
\end{minipage}

\begin{quote}
\textit{\textbf{Coach's Note:} In the endgame, centralizing your king is paramount! Unlike the opening or middlegame where the king seeks safety on the wings, in the endgame the king must hurry to the centre. From d4 or e5, a centralized king controls key breakout squares, supports friendly passed pawns, and denies the opponent's pieces any counterplay.}
\end{quote}

\subsection*{Queen Centralization}
\addcontentsline{toc}{subsection}{Queen Centralization}

Sudden centralization of his queen saved White in the next game, while controlling central squares enables devastating tactical breakthroughs.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/8-3.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 8-3}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{P.Keres -- R.Fischer}\\
  \textit{Curacao 1962}\\[0.15cm]
  \textbf{1.~Qe5!!}\\[0.15cm]
  Fischer was only expecting 1.~Bf5+? Qxf5 2.~Qxg2 Qf4+! 3.~Qg4 (3.~Kh3 Qh6!\evalbb) 3...Qxg4+ 4.~Kxg4 Kg6!\evalbb.\\
  But 1.~Bg4! g1=Q (1...Qh1+ 2.~Bf5+! Kh8 [2...Qxf5 3.~Qg7+!! Kxg7 stalemate] 3.~Qe5+ [Centralization!] 3...Qg7 4.~Qb8+ Qg8 5.~Qe5+ would also be good enough for a draw.\\
  \textbf{1...Qh1+}\\[0.15cm]
  The main line is 1...Qf2+ 2.~Kh3 g1=Q (2...g1=N+ 3.~Kg4\evaleq) 3.~Bf5+ Kh6 (3...Qxf5+ 4.~Qxf5+ Qg6 5.~Qxg6+ Kxg6 6.~Kg4\evaleq{} Opposition!) 4.~Qf6+ Kh5 5.~Bg6+! Qxg6 6.~Qg5+!! Kxg5\evaleq{} stalemate.\\
  \textbf{2.~Bh3 Qxh3+ 3.~Kxh3 g1=Q 4.~Qe7+ Kh8 5.~Qf8+ Kh7 6.~Qf7+}\\[0.15cm]
  Black cannot win: 6...Qg7 7.~Qxg7+! Kxg7 8.~Kg3! Kf6 9.~Kf4\evaleq{} (opposition) 9...Ke6 10.~Ke4 Kd6 11.~Kd4 Kc7 12.~Kd5 Kb7 13.~Kc4! Kc7 14.~Kd5 Kd7 15.~Ke5\evaleq.
\end{minipage}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/8-4.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 8-4}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{A.Nimzowitsch -- V.Vukovic}\\
  \textit{Kecskemet 1927}\\[0.15cm]
  The black queen on c6 is very active. White exploits tactical motifs to win the struggle in the centre.\\[0.15cm]
  \textbf{1.~Qh5!}\\[0.15cm]
  Threatening to win a pawn after 2.~Rxc5 Qxc5 3.~Qxe8+.\\
  1.~h3 c4 2.~Qc2 Rg8 with counterplay would be worse.\\
  \textbf{1...Re7}\\[0.15cm]
  If 1...Kg7, then 2.~Rc3 with an attack.\\
  \textbf{2.~Rd1} (intending Rd8+) \textbf{2...Qg6 3.~Qf3} (intending Qf8+) \textbf{3...Kg7 4.~Qd5!}
\end{minipage}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/8-5.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 8-5}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{A.Nimzowitsch -- V.Vukovic}\\
  \textit{Kecskemet 1927}\\[0.15cm]
  Now compare this position with the position in the previous diagram! White's queen has taken command of the ideal central square d5, from which she radiate power in all directions.\\[0.15cm]
  \textbf{4...Qh5 5.~Rd3 Qf7 6.~Rg3+ Kh8 7.~Qxc5 Qf1+ 8.~Qg1 Rf7 9.~h3 e4 10.~Kh2\evalww}\\[0.15cm]
  And White won in the endgame.
\end{minipage}

\begin{quote}
\textit{\textbf{Coach's Note:} Observe how 1.Qe5!! (Diagram 8-3) and 4.Qd5! (Diagram 8-5) illustrate the immense versatility of a centralized queen. On d5 or e5, the queen attacks undefended enemy targets across files and diagonals while simultaneously shielding friendly pieces and controlling critical files!}
\end{quote}

\clearpage
\subsection*{Knight in the Centre \& Pillsbury's Strategy}
\addcontentsline{toc}{subsection}{Knight in the Centre \& Pillsbury's Strategy}

For the knight especially, it is particularly valuable to have a good position in the centre. A knight is a close-quarters fighter and has to be brought near to the enemy. It can intervene rapidly in the action if it has a protected central position. The central squares \textbf{d4, d5, e4, e5}, and \textbf{c4, c5, f4, f5}, are especially suited to that. (But if we get the chance to get a protected post even nearer the enemy position, we should grab it.)

The following game illustrates how important a well-placed knight can be.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/8-6.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 8-6}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{H.Pillsbury -- G.Marco}\\
  \textit{Paris 1900}\\[0.15cm]
  \textbf{1.~d4 d5 2.~c4 e6 3.~Nc3 Nf6 4.~Bg5 Be7 5.~e3 O-O 6.~Nf3 b6} (6...h6!?) \textbf{7.~Bd3 Bb7 8.~cxd5 exd5 9.~Ne5}\\[0.15cm]
  Pillsbury's favourite strategy, known as ``posting up''. The knight is supported first by the d4-pawn and then by the f4-pawn. 9.~O-O is the alternative.\\
  \textbf{9...Nbd7} (9...c5!?) \textbf{10.~f4 c5}\\[0.15cm]
  The only way to put White's strategy to the test would be for Black to make use of a central square for his own knight: 10...Ne4!? at once (or slightly later) would be required. For example 11.~Bxe7 Qxe7 12.~Bxe7 Qxe7 13.~O-O f6 (or 13...Ndf6 and then c5) with a normal position.\\
  \textbf{11.~O-O c4?}\\[0.15cm]
  A typical mistake. Black removes the pressure on the centre. His queenside initiative will come too late. Better is 11...cxd4 12.~exd4 Ne4!?.\\
  \textbf{12.~Bc2 a6 13.~Qf3!}\\[0.15cm]
  This controls the e4-square. 13.~a4 is also not bad.\\
  \textbf{13...b5 14.~Qh3 g6}
\end{minipage}

\begin{quote}
\textit{\textbf{Coach's Note:} Pillsbury's strategy of ``posting up'' a knight on e5, anchored by pawns on d4 and f4, remains one of the fundamental attacking setups in the Queen's Gambit Declined. Notice that Black's fatal mistake was 11...c4?, releasing central tension. When your opponent establishes a dominant outpost in the centre, never close the centre prematurely! You must challenge the outpost immediately with piece exchanges (such as ...Ne4 or ...Nxe5) or counter-strike against the pawn chain with ...c5!}
\end{quote}

\clearpage

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/8-7.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 8-7}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{H.Pillsbury -- G.Marco}\\
  \textit{Paris 1900}\\[0.15cm]
  Black must defend against Nxd7.\\
  If 14...Nxe5?, then 15.~dxe5! (even better than 15.~fxe5) 15...Ne4 16.~Nxe4 dxe4 17.~Rad1 Qe8 18.~Bxe7 Qxe7 19.~Rd7\evalww.\\
  14...h6? would be bad, in view of 15.~Bxh6! gxh6 16.~Qxh6, followed by Rf3--g3.\\[0.15cm]
  \textbf{15.~f5!}\\[0.15cm]
  White opens lines for an attack.\\
  \textbf{15...b4 16.~fxg6! hxg6}\\
  16...bxc3? 17.~Rxf6! Bxf6 18.~Bxf6 fxg6 19.~Qe6+\evalww.\\
  \textbf{17.~Qh4!?}\\[0.15cm]
  Even simpler is the immediate 17.~Nxd7! Nxd7 18.~Bxg6! fxg6 19.~Qe6+ Kg7 20.~Bxe7\evalww.\\
  \textbf{17...bxc3 18.~Nxd7! Qxd7 19.~Rxf6!\evalww{} a5 20.~Raf1 Ra6}
\end{minipage}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/8-8.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 8-8}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{H.Pillsbury -- G.Marco}\\
  \textit{Paris 1900}\\[0.15cm]
  \textbf{21.~Bxg6! fxg6 22.~Rxf8+ Bxf8 23.~Rxf8+!}\\[0.15cm]
  Black resigned: 23...Kxf8 24.~Qh8+ Kf7 25.~Qh7+ Ke8 (neither 25...Ke8 26.~Qg8\# nor 25...Ke6 26.~Qxg6\# is any better) 26.~Qxd7\evalww.\\[0.25cm]
  The game is a masterpiece of piece centralization: the knight on e5 commanded the entire board, immobilized Black's defense, and opened up devastating breakthrough sacrifices on f6 and g6.
\end{minipage}

\begin{quote}
\textit{\textbf{Coach's Note:} Pillsbury's attack is an enduring model for exploiting a central knight outpost! Notice that Black's fatal blunder was 11...c4?, releasing central tension. As soon as Black closed the queenside, White was completely free to roll his f-pawn and concentrate every major piece against the kingside. \textbf{Never yield the centre without compelling compensation!}}
\end{quote}

In the following test, try to find a way either to centralize or to make use of the central positions of the pieces.

Think the way you would in a game and then simply make up your mind. There does not always have to be an immediate win!

The test is difficult, but perhaps it will help you to pay more attention to the centre in the future. \textbf{When in doubt, take the decision which favours the centre!}

\clearpage
\section*{Book Exercises}
\addcontentsline{toc}{section}{Book Exercises}

\noindent
\exblock{build/diagrams/ex8-1.png}{Ex. 8-1}{\(\star\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex8-2.png}{Ex. 8-2}{\(\star\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex8-3.png}{Ex. 8-3}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex8-4.png}{Ex. 8-4}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex8-5.png}{Ex. 8-5}{\(\star\star\)}{\(\blacksquare\)}
\hfill
\exblock{build/diagrams/ex8-6.png}{Ex. 8-6}{\(\star\star\)}{\(\square\)}
\vspace*{\fill}
\clearpage
\noindent
\exblock{build/diagrams/ex8-7.png}{Ex. 8-7}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex8-8.png}{Ex. 8-8}{\(\star\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex8-9.png}{Ex. 8-9}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex8-10.png}{Ex. 8-10}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex8-11.png}{Ex. 8-11}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex8-12.png}{Ex. 8-12}{\(\star\star\star\)}{\(\blacksquare\)}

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
  \item[Ex. 8-1 (p. 86):] \textit{B.Spassky -- R.Fischer, Mar del Plata 1960:} \textbf{1.~Re5!} (3 points). 1.~Rxf8+? (only 1 point) would not be good, as 1...Bxf8 2.~Ne5?? (or 2.~Re8??) allows 2...Qxg2\#. If 1.~Ne5?, then 1...Rxf2 2.~Qxf2 Bc5! 3.~Qxc5 Qxg2\#. \textbf{1...Rd8} (Black loses in all variations: a) 1...Qg6 2.~Rxe7\evalww; b) 1...Qh4 2.~Rxf8+ Bxf8 3.~Qxh4\evalww; c) 1...Qf6 2.~Qd6!\evalww) \textbf{2.~Qe4! Qh4 3.~Rf4\evalww{}} Black resigned. After 3...Qg3 comes 4.~Rxe7\evalww.

  \item[Ex. 8-2 (p. 86):] \textit{A.Nimzowitsch -- O.Duras, San Sebastian 1912:} \textbf{1.~Nd4!} (3 points). 1.~Qd3? would be bad, due to 1...Bb5\evalbb. For 1.~Bb2 you get 1 point, as this move is not so strong as 1.~Nd4, since it allows Black to swap off the good knight. White is ready to sacrifice a pawn in order to blockade the black passed pawn and to place his own knight on a splendid central position. \textbf{1...Rh5!} (After 1...Bxb4 2.~Qd3, followed by Be3 and Rb1 [Nimzowitsch], White gets a strong queenside initiative, since he can also use the now open b-file for an attack.) \textbf{2.~Qd3 Rdh8?! 3.~h3 g5?! 4.~Be3 g4 5.~Nf5 Bb5} (After 5...Qd8 comes 6.~Nxe7 Qxe7 7.~Qd4\evalslw{} [Nimzowitsch]) \textbf{6.~Qa3 Qa6 7.~Qxa6 Bxa6 8.~Nxe7 Bxf1 9.~Rxf1 g5! 10.~f3! gxh3 11.~g4 R5h7 12.~Bxg5 Re8 13.~Kh2 Kc7 14.~Rc1+ Kd7 15.~f4\evalww{}} (15.~Bf6\evalww{} would have been even better [Nimzowitsch], but despite that White won the game).

  \item[Ex. 8-3 (p. 86):] \textit{R.Fischer -- F.Olafsson, Belgrade 1959:} \textbf{1.~Ng5!} (1 point). The e6-pawn is weak. \textbf{1...Bh6} (If 1...c5, then 2.~Ndxe6! Bxe6 3.~Bxf6 exf6 4.~Nxe6\evalww{} and 4...Qxe6 loses to 5.~Re1\evalww{} [1 point]). \textbf{2.~Ndxe6 Bxg5 3.~Nxg5 O-O 4.~Qd2 Bf5 5.~Rae1\evalslw}.

  \item[Ex. 8-4 (p. 86):] \textit{A.Rubinstein -- B.Nikolaev, Russian Ch, Kiev 1903:} \textbf{1.~f4!\evalslw{}} (2 points). The knight is well-placed in the centre. It needs to have its position secured. White is aiming for a set-up in the centre such as we saw in the game H.Pillsbury -- G.Marco. (Only 1 point for the moves 1.~Qh5 or 1.~Nxg6). \textbf{1...Ndxe5?!} (A better move would be 1...c5 2.~Qf3\evalslw). \textbf{2.~fxe5 Bc8 3.~Qh5 Be6 4.~Ne2! Qd7} (Black threatens Bg4) \textbf{5.~h3 Bd8?!} (Better is 5...c5) \textbf{6.~Nf4\evalslw{} Be7 7.~Rac1} (The immediate 7.~Rf3 is stronger) \textbf{7...c5 8.~Rf3 c4 9.~Bb1 Rae8 10.~Rcf1 Bd8 11.~Nxe6 Qxe6 12.~Bf5 Qe7 13.~h4 a5 14.~e4!\evalww{} Qb7 15.~Qg4 dxe4 16.~Bxe4 Qe7 17.~Bd5! Nh8 18.~Bxc4 Qb4 19.~b3 b5 20.~Be1 Qa3 21.~Bxb5 Re7 22.~Bc4 Bb6 23.~Kh1 Qxa2 24.~e6 f6 25.~d5 Bc5 26.~Bc3 Ng6 27.~h5 1--0}.

  \item[Ex. 8-5 (p. 86):] \textit{A.Anastasian -- A.Yusupov, Aeroflot Open, Moscow 2003:} \textbf{1...Re6!} (2 points). 1...Rd6 (1 point) would not be so good: 2.~Rd7 Rxd3 (2...Rc8? 3.~Qxc8!) 3.~Rxd6! Rxd6 4.~Qxe8\evaleq. \textbf{2.~Qc8 Nd6\evalbb{} 0--1}.

  \item[Ex. 8-6 (p. 86):] \textit{A.Rubinstein -- S.Tarrasch, Karlsbad 1923:} \textbf{1.~Be4!\evalslw{}} (2 points). The centralization of the bishop improves White's position. 1.~Rb7!? would not have been bad either, or 1.~Rb1!?, intending to double rooks on the 7th rank (1 point). On the other hand, a check on c4 would not improve White's position. \textbf{1...Rd7 2.~Ra8 Rdd8 3.~Rf1! Qd6} (If 3...Rxf1+ 4.~Qxf1 Rxf1+ 5.~Kxf1 Rf8+, then 6.~Ke2 Nd7 7.~Ra5\evalslw) \textbf{4.~Rxf8+ Rxf8 5.~Kg2 Qb4 6.~Qd3 Kh8 7.~Ra7 Qb2+ 8.~Kh3 Qb6 9.~Ra8 Rd8 10.~Qc4 Nd7} (10...Qxe3? 11.~Qb4!\evalww) \textbf{11.~Qc6!\evalww{} Rxa8} (11...Qxc6?? 12.~Rxd8+\evalww) \textbf{12.~Qxa8+ Nb8 13.~Qd5 Qc7} (Black intends Qd7+) \textbf{14.~Bf5! Nc6 15.~Qc4! Qd6?} (Better is 15...Qb7 16.~Qe6 Ne7 17.~Qxe5\evalslw) \textbf{16.~Qf7!\evalww{} Qd8 17.~Qg6 1--0}.

  \item[Ex. 8-7 (p. 87):] \textit{A.Rubinstein -- F.S\"amisch, Marienbad 1925:} \textbf{1.~b5!} (2 points). White must secure the d5-square. 1.~Nd5 (1 point) would not be so good, due to 1...c6, nor 1.~Rd5 (1 point), because of 1...f4\evaleq. \textbf{1...Ne5 2.~Nd5\evalslw{} h6 3.~Ra1! Rxa1 4.~Rxa1 g4? 5.~f4!\evalww{} Ng6 6.~Ra7 Rf7 7.~Bd4! Kh7 8.~Ra8 Rd7 9.~Bb2 h5 10.~Qc3 Qf7}. (See Exercise 8-8).

  \item[Ex. 8-8 (p. 87):] \textit{A.Rubinstein -- F.S\"amisch, Marienbad 1925:} \textbf{1.~Ne3!} (3 points). White wins a pawn by force. For the good moves Qd3 or Qd4, intending e2--e4, you get 2 points. \textbf{1...Qf8 2.~Nxf5\evalww{} d5} (After 2...Qxf5 comes 3.~Rxd8! and if 3...Rxd8, then 4.~Qg7\#) \textbf{3.~cxd5 Qxf5 4.~Rxd8 Re7 5.~Re8! Rd7 6.~e4 Qf7 7.~Rh8+ Nxh8 8.~Qxh8+ Kg6 9.~f5+ Kg5 10.~Bc1\#}.

  \item[Ex. 8-9 (p. 87):] \textit{R.Fischer -- J.Bolbochan, Stockholm 1962:} \textbf{1.~Bxb6! Qxb6 2.~Nd5} (1 point). The knight is a monster on d5. \textbf{2...Qd8 3.~f4!} (Not 3.~Nxe7+? Qxe7 4.~Qxd6??, on account of 4...Rcd8\evalbb) \textbf{3...exf4 4.~Qxf4 Qd7 5.~Qf5!\evalslw{}} (5.~Nf6+?! gxf6 6.~gxf6 Kh8\evalslw{} would not be quite so clear).

  \item[Ex. 8-10 (p. 87):] \textit{R.Fischer -- R.Steinmeyer, USA Ch, New York 1963:} \textbf{1.~Ne5!\evalww{}} (2 points). Only 1 point for 1.~Ba5 or 1.~Nxe4. The centralization of the knight is much stronger. The threat is 2.~Nxf7. \textbf{1...Nxf2?!} (After 1...Nxg3 2.~fxg3 Qxg3 comes 3.~Rd3 Qf4 4.~Rf3 Qe4 5.~Nxf7\evalww. If 1...Nxc3+!?, then 2.~bxc3! Rg8 [or 2...Ng4 3.~Nh5! Qf5 4.~Qxf5 exf5 5.~Nxf7\evalslw] 3.~Nxf7\evalslw) \textbf{2.~Rdf1!} Black resigned in view of 2...Qxg3 3.~Rxf2 (threat Rf3) 3...Qe3 4.~Re2 Qf4 5.~Nxf7\evalww.

  \item[Ex. 8-11 (p. 87):] \textit{R.Fischer -- S.Gligoric, Havana 1966:} \textbf{1.~Nxa6!\evalww{}} (2 points). \textbf{1...Bxh3} (1...bxa6 loses more quickly to 2.~Rxc6 Qd7 3.~Rxa6+ Kb7 4.~Ra7+ Kb8 5.~Ra8+ Kb7 6.~Qa6\#) \textbf{2.~e5 Nxe5} (Or 2...fxe5 3.~Nc5+ Kb8 4.~Rc3!\evalww, intending Ra3) \textbf{3.~dxe5 fxe5 4.~Nc5+ Kb8 5.~gxh3 e4 6.~Nxe4 Qe7 7.~Rc3 b5 8.~Qc2 1--0}.

  \item[Ex. 8-12 (p. 87):] \textit{R.Fischer -- E.Geller, Monte Carlo 1967:} \textbf{1...Be4!\evalbb{}} (3 points). 1...h6 (2 points) would not be so strong, on account of 2.~Bxc4! (if 2.~Bg4 then 2...Bd6) 2...Qxc4 3.~Qxe5+ Kd7 4.~Qxg7+ Kc8 5.~Rc1 Bxg2+ 6.~Kxg2 Qg4+ 7.~Kf1 Qg1+ 8.~Ke2 and it is not clear whether Black can win the game. After 1...e4?! there comes 2.~Qa1 Bd4 (if 2...c3, then 3.~Bf7+ Kd7 4.~Rd1) 3.~Qc1 with counterplay. For centralizing the queen by 1...Qe4 you get 1 point. The strong bishop move strengthens the black position and fends off White's attack. \textbf{2.~Bg4} (If 2.~Bf5 Bxf5 3.~Qxe5+, then 3...Kd7 with the following variations: a) 4.~Qxg7+ Kc6 [or 4...Kc8 5.~Re1 Kd7\evalbb] 5.~Qf6+ Bd6 6.~Qxf5 Qxf5 7.~Rxf5 b8\evalbb; b) 4.~Qxf5+ Qxf5 5.~Rxf5 Kc6\evalbb) \textbf{2...Kb8 3.~Bd1} (Threatening Ba4+. After 3.~Be2 there follows 3...Bxg2+! 4.~Kxg2 Rb2\evalbb) \textbf{3...Kd7 4.~Rf7+ Ke6\evalbb{}} White resigned. After 5.~Rxg7 there comes 5...Bxg2+ 6.~Kxg2 Rb2+ 7.~Kh1 Qd5+\evalbb. And if 5.~Rf1, then Black has 5...Rb2 6.~Bg4+ Kd5 7.~Bf3 Bxf3 8.~gxf3 Rxa2\evalbb.
\end{description}

\vspace{0.3cm}
\noindent\textit{\textbf{Scoring:} Maximum number of points is \textbf{27}: 22 points and above $\rightarrow$ \textbf{Excellent}; 17 points and above $\rightarrow$ \textbf{Good}; 12 points $\rightarrow$ \textbf{Pass mark}.}

\vspace{0.15cm}
\noindent\textit{If you scored less than \textbf{12 points}, we recommend that you read the chapter again and repeat the exercises which you got wrong.}

\vspace{0.4cm}
\subsection*{Lichess Exercises}
\begin{description}[leftmargin=1.5em, labelindent=0pt, itemindent=-1.5em]
'''

for idx, p in enumerate(lichess, 1):
    tex_content += f"  \\item[Ex. L-{idx}:] {p['solution_san']}\n"

tex_content += r'''\end{description}

\end{document}
'''

with open('chapters/yusupov_fundamentals_1/Chapter08_Centralizing_the_pieces/Chapter08_Centralizing_the_pieces.tex', 'w', encoding='utf-8') as f:
    f.write(tex_content)

print('Generated Chapter08_Centralizing_the_pieces.tex successfully!')
