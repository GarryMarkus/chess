import json

with open('chapters/yusupov_fundamentals_1/Chapter04_Simple_pawn_endings/lichess_exercises.json', 'r', encoding='utf-8') as f:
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
    {\Huge \textbf{Chapter 4: Simple Pawn Endings}\par}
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

\section*{Chapter 4: Simple Pawn Endings}
\addcontentsline{toc}{section}{Simple Pawn Endings}

In this lesson we will look at some important elements of pawn endings: key squares, the opposition, rook pawns, and the rule of the square.

\subsection*{Promoting the Pawn \& Key Squares}
\addcontentsline{toc}{subsection}{Promoting the Pawn \& Key Squares}

The best way for the king to fight against a pawn is by occupying a square in its path. \textbf{In this case the stronger side must try to position his own king in front of his pawn.}

Key squares are those which, when controlled by the king, make the win possible. In the position in Diagram 4-1 the key squares are c6, d6, and e6. The kings will do battle for these squares.

This is an example of the \textbf{opposition}, i.e.~the kings are face to face. Whoever has the move will have to leave the opposition. For Black, his survival depends on having this opposition! It is the only way for the black king to defend the key squares.

For the evaluation of such positions, it is very important for the white pawn to be on the 4th rank, and not to have gone beyond the centre line as yet.

If Black's to move, White wins. If White's to move, he cannot win. Having the move is a disadvantage here! This is called \textbf{mutual zugzwang}.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/4-1.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 4-1}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 1}\\
  \textit{White to play: \evaleq{} \quad Black to play: \evalww}\\[0.15cm]
  \textbf{Black to move:}\\
  \textbf{1...Ke7 2.~Kc6}\\
  White seizes the key square c6 and wins.\\
  \textbf{2...Kd8 3.~Kd6 Kc8 4.~Ke7}\\
  Flanking.\\
  \textbf{4...Kc7 5.~d5\evalww}\\[0.2cm]
  \textbf{White to move:}\\
  \textbf{1.~Ke5 Ke7! 2.~Kd5 Kd7! 3.~Kc5 Kc7!}\\
  Opposition.\\
  \textbf{4.~d5 Kd7 5.~d6 Kd8!}\\
  But not 5...Kc8?? due to 6.~Kc6 Kd8 7.~d7.\\
  The white pawn had not yet crossed the centre line: it means that the black king still has a square on the 8th rank to which it can retreat!\\
  \textbf{6.~Kc6 Kc8 7.~d7+ Kd8\evaleq}
\end{minipage}

\begin{quote}
\textit{\textbf{Coach's Note:} When the pawn has not yet crossed the halfway line (ranks 2, 3, or 4), the key squares are the three squares two ranks ahead of the pawn (for a pawn on d4, the key squares are c6, d6, and e6). If the stronger side's king occupies any of these key squares, the pawn promotes by force, regardless of who has the move! The defending king must maintain the opposition to deny access to these squares.}
\end{quote}

\subsection*{The Opposition \& Flanking}
\addcontentsline{toc}{subsection}{The Opposition \& Flanking}

Promoting a knight pawn is somewhat more complicated due to various stalemating possibilities. Let us examine how Frank Marshall handles the ending with precision.

\textbf{G.Maroczy -- F.Marshall}\\
\textit{Monte Carlo 1903}\\[0.15cm]

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/4-2.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 4-2}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 2 (\evalbb)}\\[0.15cm]
  \textbf{1...Kg4!}\\
  Opposition. (1...g4?? 2.~Kh2 g3+ 3.~Kg2 Kg4 4.~Kg1! Kf3 5.~Kf1 g2+ 6.~Kg1 Kg3\evaleq)\\
  \textbf{2.~Kh2}\\
  2.~Kf2 Kh3\evalbb{} Flanking.\\
  \textbf{2...Kf3!}\\
  Flanking.\\
  \textbf{3.~Kh3 g4+ 4.~Kh2 Kf2!}\\
  4...g3+?? 5.~Kh1! Kf2 stalemate (5...g2+ 6.~Kg1\evaleq).\\
  \textbf{5.~Kh1 Kg3!}\\
  5...g3?? stalemate.\\
  The black king is in the ideal position in front of the pawn. It doesn't matter whose move it is. With the black pawn on the 4th rank (or the white one on the 5th), such positions are won. The one exception is positions with a rook pawn.\\
  \textbf{6.~Kg1 Kh3!}\\
  White resigned in view of 7.~Kh1 g3 8.~Kg1 g2 9.~Kf2 Kh2\evalbb. \textbf{0--1}
\end{minipage}

In order to seize the key square you often have to push the opposing king out of the way.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/4-3.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 4-3}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 3 (\evalww)}\\[0.15cm]
  \textbf{1.~d3!}\\
  White has a \textit{tempo in reserve} and gains the opposition!\\
  \textbf{1...Ke6 2.~Kc5!}\\
  Flanking, and the key c5-square has been seized!\\
  \textbf{2...Kd7}\\
  2...Ke5 3.~d4+ Ke6 4.~Kc6 Ke7 5.~d5\evalww.\\
  \textbf{3.~Kd5 Kc7 4.~Ke6!}\\
  Flanking. 4.~d4?? Kd7! Opposition!\\
  \textbf{4...Kd8 5.~d4 Ke8 6.~d5 Kd8 7.~Kd6}\\
  7.~d6?? Ke8 8.~d7+ Kd8\evaleq.\\
  \textbf{7...Ke8 8.~Kc7 Ke7 9.~d6+\evalww}
\end{minipage}

\begin{quote}
\textit{\textbf{Coach's Note:} A reserve tempo is one of the most powerful tactical resources in pawn endings! In Diagram 4-3, White's pawn was on its starting square d2, granting White the option to play 1.~d3! instead of moving the king. This forced Black to relinquish the opposition immediately, opening the path for White's king to flank via c5 and seize the key squares.}
\end{quote}

\subsection*{Rook Pawns}
\addcontentsline{toc}{subsection}{Rook Pawns}

The rook pawn (a-pawn or h-pawn) has unique properties because the defending king cannot be outflanked towards the edge of the board, and stalemating tricks abound.

The key squares for the h-pawn are g2 and g1. White achieves a draw if he can get his king in front of the pawn. If Black's king is in front of the pawn, White can still draw by blocking in the opponent's king with his own king from f1 or f2. To win in such positions, Black must seize full control of the g2- or g1-squares.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/4-4.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 4-4}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 4 (\evaleq)}\\[0.15cm]
  No matter whose move it is, the position in the diagram is drawn:\\[0.15cm]
  \textbf{White to move:}\\
  \textbf{1.~Kf2\evaleq}\\[0.15cm]
  \textbf{Black to move:}\\
  \textbf{1...Kg3 2.~Kg1\evaleq{} h2+ 3.~Kh1 Kh3} stalemate.
\end{minipage}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/4-5.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 4-5}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 5 (\evaleq)}\\[0.15cm]
  A useful drawing position.\\
  \textbf{1.~Kg8!}\\
  1.~h6? Kf7 2.~Kh8 Kf8 3.~h7 Kf7 stalemate.\\
  \textbf{1...Kf5\evaleq{}}\\
  (Or 1...Kf6 2.~h6 Kg6 3.~h7\evaleq).
\end{minipage}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/4-6.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 4-6}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Y.Averbakh -- Example 6 (\evalslw/\evaleq)}\\[0.15cm]
  The key squares are g7 and g8.\\[0.1cm]
  \textbf{Black to move can achieve a draw:}\\
  \textbf{1...Kc5 2.~Kg4 Kd6 3.~Kg5 Ke7 4.~Kg6 Kf8\evaleq}\\
  Intending ...Kg8\evaleq.\\
  5.~Kh7 (5.~h4 Kg8 6.~h5 Kh8 7.~Kh6 Kg8 8.~Kg6 Kh8\evaleq{} White cannot entice the black king out of the corner. 9.~h6 Kg8 10.~h7+ Kh8 11.~Kh6 stalemate) 5...Kf7 6.~h4 Kf8 7.~h5 Kf7 8.~h6 Kf8 9.~Kh8 Kf7 10.~h7 Kf8 stalemate.\\[0.15cm]
  \textbf{White to move can win:}\\
  \textbf{1.~Kg4 Kc5 2.~Kg5 Kd6 3.~Kg6 Ke7}\\
  (If 3...Ke6, then only 4.~h4! Ke7 5.~Kg7!\evalww. But not 4.~Kg7? due to 4...Kf5 and the black king attacks the h-pawn.)\\
  \textbf{4.~Kg7! Ke6 5.~h4 Kf5 6.~h5 Kg5 7.~h6\evalww}
\end{minipage}

\begin{quote}
\textit{\textbf{Coach's Note:} Remember the golden rule for rook pawns: if the defending king can reach the corner square (h8/a8) or trap the enemy king in front of its own rook pawn, the game is drawn! To win with a rook pawn, the attacker's king must control the key squares in front of the corner (g7 and g8 for an h-pawn) to escort the pawn safely to promotion.}
\end{quote}

\subsection*{Advanced Technique \& The Rule of the Square}
\addcontentsline{toc}{subsection}{Advanced Technique \& The Rule of the Square}

You should be able to evaluate endgames quickly by identifying which rules apply.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/4-7.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 4-7}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 7 (\evalww)}\\[0.15cm]
  \textbf{1.~Ka6! Kd7 2.~Kb7 Ke7 3.~Kc7}\\
  White wins the d-pawn.\\
  \textbf{3...Ke8 4.~Kxd6 Kd8}\\
  The white pawn is already on the 5th rank. The opposition is not important here. White wins no matter whose move it is!\\
  \textbf{5.~Ke6 Ke8 6.~d6 Kd8 7.~d7\evalww}
\end{minipage}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/4-8.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 4-8}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 8 (\evaleq)}\\[0.15cm]
  \textbf{1.~Kb4!?}\\
  There are other logical moves which do not lose: 1.~Kb2\evaleq{} 1.~Kc2\evaleq{} 1.~Kc3\evaleq.\\
  \textbf{1...Ke3!}\\
  Black spots the trap! If 1...Ke4??, then 2.~Kc5\evalww.\\
  \textbf{2.~Kc3!}\\
  But not 2.~Kc5?? Ke4\evalbb.\\
  \textbf{2...Ke4}\\
  White loses the d-pawn. But he can keep the opposition and defend the key squares c3, d3, e3.\\
  \textbf{3.~Kc2!}\\
  3.~Kd2?? Kxd4\evalbb.\\
  \textbf{3...Kxd4 4.~Kd2\evaleq{} Kc4 5.~Kc2 Kd4 6.~Kd2 Ke4 7.~Ke2 d4 8.~Kd2 d3 9.~Kd1!}\\
  9.~Ke1?? Ke3 10.~Kd1 d2\evalbb.\\
  \textbf{9...Ke3 10.~Ke1 d2+ 11.~Kd1 Kd3} stalemate.
\end{minipage}

\textbf{The Rule of the Square}\\
For situations in which both kings are far away from the pawn, the \textit{rule of the square} is a useful concept.

\textbf{If the king is within the pawn's square, or if the king can enter it, then it can catch the pawn; otherwise it cannot.}

The square for a pawn on b4 is b4--f4--f8--b8. When a pawn is on the 2nd rank and still has the option of its initial double advance, the square begins one rank ahead of the pawn.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/4-9.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 4-9}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 9 (\evaleq)}\\[0.15cm]
  \textbf{1...Kf4!\evaleq}\\
  Black enters the square of the b4-pawn (b4--f4--f8--b8)!\\
  \textbf{2.~b5 Ke5 3.~b6 Kd6 4.~b7 Kc7\evaleq}
\end{minipage}

\subsection*{Deflection \& Obstruction Tactics}
\addcontentsline{toc}{subsection}{Deflection \& Obstruction Tactics}

In complex pawn endgames, tactical ideas such as deflection, obstruction, and decoy maneuvers allow pawns to outrun the enemy king.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/4-10.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 4-10}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{R.Bianchetti 1925 -- Example 10 (\evalww)}\\[0.15cm]
  The black king is inside the square of the a-pawn (a3--f8), but White has a brilliant tactic!\\
  \textbf{1.~d5!}\\
  1.~a4? Ke4\evaleq.\\
  \textbf{1...exd5 2.~a4 Ke4}\\
  2...d4 3.~a5 d3 4.~Ke1!\evalww.\\
  \textbf{3.~a5\evalww}\\
  The black pawn blocks the king's path into the square of the a5-pawn!
\end{minipage}

\begin{quote}
\textit{\textbf{Coach's Note:} Obstruction and deflection tactics appear frequently in pawn races! In Bianchetti's famous study (Diagram 4-10), the sacrifice 1.~d5! seems paradoxical because Black is already close to the queenside. However, by forcing Black's pawn to d5, White creates a permanent physical roadblock: the black king cannot step onto d5 to cut across to the a-pawn!}
\end{quote}

Now you are ready to start the test. It should help to assimilate what you have learned in the lesson. Studying these simple pawn endings lays the foundations for understanding more complicated endgames.

\clearpage
\section*{Book Exercises}
\addcontentsline{toc}{section}{Book Exercises}

\noindent
\exblock{build/diagrams/ex4-1.png}{Ex. 4-1}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex4-2.png}{Ex. 4-2}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex4-3.png}{Ex. 4-3}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex4-4.png}{Ex. 4-4}{\(\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex4-5.png}{Ex. 4-5}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex4-6.png}{Ex. 4-6}{\(\star\star\)}{\(\square\)}
\vspace*{\fill}
\clearpage
\noindent
\exblock{build/diagrams/ex4-7.png}{Ex. 4-7}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex4-8.png}{Ex. 4-8}{\(\star\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex4-9.png}{Ex. 4-9}{\(\star\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex4-10.png}{Ex. 4-10}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex4-11.png}{Ex. 4-11}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex4-12.png}{Ex. 4-12}{\(\star\)}{\(\square\)}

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
  \item[Ex. 4-1 (p. 49):] \textit{N.Grigoriev 1925:} \textbf{1.~b4!} (1 point). But not 1.~Ka2? b4\evalbb{} and Black wins, since the b-pawn has already crossed the centre line and the black king is in front of the pawn. \textbf{1...Kxb4 2.~Kb2!\evaleq} Opposition.

  \item[Ex. 4-2 (p. 49):] \textbf{1.~Ke1!} (2 points). White must fight for the key squares d3, e3, f3 (see Example 1). If the black king gets in front of the pawn, White must be able to seize the opposition by occupying the appropriate square. For example, 1.~Kd2? would be wrong due to 1...Kd4, when Black gains the opposition: 2.~Ke2 Ke4 3.~Kf2 Kd3! 4.~Ke1 Ke3\evalbb. \textbf{1...Ke4} (Or 1...Kd4 2.~Kd2!\evaleq, while if 1...Kc4 then 2.~Ke2! Kd4 3.~Kd2\evaleq.) \textbf{2.~Ke2!\evaleq} Opposition.

  \item[Ex. 4-3 (p. 49):] The key squares for the b4-pawn are a6, b6 and c6. White can get his king in front of the pawn and gain the opposition! \textbf{1.~Kc2! Ke7 2.~Kb3! Kd6 3.~Ka4!} (1 point). The only way! If 3.~Kc4?, then 3...Kc6\evaleq. \textbf{3...Kc6 4.~Ka5 Kb7} (Or 4...Kc7 5.~Ka6\evalww{} and White has seized the key square.) \textbf{5.~Kb5\evalww} (1 point). White gains the opposition (see Example 2).

  \item[Ex. 4-4 (p. 49):] \textbf{1.~Kf6!} (1 point). White wants to win the h7-pawn, while at the same time barring the way of the black king to the saving square f7 (see Example 4). 1.~Kf7? does not win: 1...Ke5 2.~Kg7 Ke6 3.~Kxh7 Kf7\evaleq. \textbf{1...Ke4 2.~Kg7 Kf5 3.~Kxh7 Kf6 4.~Kg8\evalww}.

  \item[Ex. 4-5 (p. 49):] \textit{N.Grigoriev:} \textbf{1.~Kb3!} (1 point). The kings are already battling for the opposition. 1.~g4? is wrong due to 1...Kc4\evaleq. \textbf{1...Kc5 2.~Kc3 Kd5 3.~Kd3 Ke5 4.~Ke3 Kf5 5.~Kf3 Kg5 6.~Kg3!\evalww} (1 point). It is important to gain the opposition on the g-file, in order to decide the struggle for the key squares f4, g4 and h4. \textbf{6...Kf5 7.~Kh4} Flanking. White occupies the key square. \textbf{7...Kf6 8.~Kh5 Kg7 9.~Kg5 Kf7 10.~Kh6 Kg8 11.~g4\evalww}.

  \item[Ex. 4-6 (p. 49):] \textit{N.Grigoriev 1925:} \textbf{1.~b5!} (1 point). It is important that the white pawn crosses the centre line. If 1.~Ke4?, then 1...b5! and Black draws as in Ex. 4-1. \textbf{1...Kb7 2.~Ke4 Kc7 3.~Ke5!} (1 point). But not 3.~Kd5? Kd7 4.~Ke5 Ke7\evaleq. \textbf{3...Kd7 4.~Kd5!} Opposition. \textbf{4...Kc7 5.~Ke6} Flanking. \textbf{5...Kb7 6.~Kd6 Kb8 7.~Kc6 Ka7 8.~Kc7 Ka8 9.~Kxb6 Kb8 10.~Ka6!\evalww} And continues as in Example 2.

  \item[Ex. 4-7 (p. 50):] \textbf{1.~h6!} (2 points). White wins with a breakthrough. Nothing would be achieved by 1.~Kf2? f4\evaleq. And 1.~g6? hxg6 2.~h6?? would even lose to 2...Kf6\evalbb, as the black king is in the square of the h-pawn. \textbf{1...Ke6 2.~g6! hxg6 3.~h7\evalww}.

  \item[Ex. 4-8 (p. 50):] \textit{N.Grigoriev 1923:} \textbf{1.~Kb3!} (1 point). 1.~c5? loses to 1...dxc5 2.~Kb3 a2 3.~Kb2 Kb4! 4.~Ka1 b3 5.~a5 c4 6.~a6 c3 7.~a7 c2 8.~a8=Q c1=Q\#. \textbf{1...a2 2.~Kb2!} (1 point). If 2.~Kxa2?, then after 2...Kxa4 3.~Kb2 Kb4, Black either wins the c4-pawn and has a reserve tempo (as in Example 3), or he gains the opposition after 4.~c5 dxc5\evalbb. \textbf{2...Kb4 3.~Ka1! Kxa4 4.~c5!} (1 point). Now the pawn sacrifice leads to a draw. \textbf{4...dxc5 5.~Kxa2} Opposition. \textbf{5...Kb4 6.~Kb2 c4 7.~Kc2\evaleq}.

  \item[Ex. 4-9 (p. 50):] \textbf{1.~e5!} (2 points). White must sacrifice the pawn at once. 1.~Kc2? is followed by 1...Kd4 2.~e5 Kxe5!\evalbb. \textbf{1...dxe5 2.~Kc1!} But not 2.~Kc2? Kc4\evalbb. \textbf{2...Kd5} (Or 2...Kd4 3.~Kd2 and White gains the opposition.) \textbf{3.~Kd1!} (1 point). \textbf{3...Ke4 4.~Ke2\evaleq}.

  \item[Ex. 4-10 (p. 50):] \textit{L.Prokes:} \textbf{1.~Kg5!} (1 point) \textbf{1...Kh8!?} (If 1...Kg8, then 2.~Kxg6\evalww.) \textbf{2.~Kh6!} (1 point) \textbf{2...g5} (2...Kg8 loses: 3.~Kxg6 and now 3...Kf8 4.~f7\evalww{} or 3...Kh8 4.~Kf7!\evalww.) \textbf{3.~f7} And mate next move. (3.~Kxg5 also wins: 3...Kh7 [or 3...Kg8 4.~Kg6 Kf8 5.~f7\evalww] 4.~Kf5 [4.~Kh5\evalww] 4...Kg8 5.~Ke6 Kf8 6.~f7\evalww.)

  \item[Ex. 4-11 (p. 50):] \textbf{1.~Kd8 Ka8 2.~c6!} (1 point). There is a slower win with 1.~Kd6 Kc8 2.~Ke7 (but not 2.~c6? due to 2...Kb8! 3.~c7+ Kc8\evaleq) 2...Kb8 3.~Kd7 Ka8 4.~c6\evalww. This also earns 1 point. (1.~c6? leads to a draw: 1...bxc6 2.~Kxc6 Kc8\evaleq.) \textbf{2...bxc6} (2...Kb8 3.~c7+\evalww) \textbf{3.~Kc7\evalww}.

  \item[Ex. 4-12 (p. 50):] \textbf{1.~h4!} (1 point). White deflects the black king. 1.~Kd3? loses: 1...Kxh2 2.~Ke2 Kg2\evalbb. \textbf{1...Kg3 2.~Kd3 Kxh4 3.~Ke2 Kg3 4.~Kf1\evaleq} See Example 4.
\end{description}

\textit{\textbf{Scoring:} Maximum number of points is \textbf{22}: 18 points and above $\rightarrow$ \textbf{Excellent}; 15 points and above $\rightarrow$ \textbf{Good}; 12 points $\rightarrow$ \textbf{Pass mark}.}

\vspace{0.4cm}
\subsection*{Lichess Exercises}
\begin{description}[leftmargin=1.5em, labelindent=0pt, itemindent=-1.5em]
'''

for idx, p in enumerate(lichess, 1):
    tex_content += f"  \\item[Ex. L-{idx}:] {p['solution_san']}\n"

tex_content += r'''\end{description}

\end{document}
'''

with open('chapters/yusupov_fundamentals_1/Chapter04_Simple_pawn_endings/Chapter04_Simple_pawn_endings.tex', 'w', encoding='utf-8') as f:
    f.write(tex_content)

print('Updated Chapter04_Simple_pawn_endings.tex successfully!')
