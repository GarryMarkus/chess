with open("scratch/build_c2_tex_with_moves.py", "r", encoding="utf-8") as f:
    text = f.read()

text = text.replace(r'''\clearpage
\subsection*{Damiano's Mate}''',
r'''\vspace{0.5cm}
\begin{quote}
\textit{\textbf{Coach's Note:} A common mistake beginners make when trying to execute a pin or unpin is forgetting about intermediate moves (zwischenzugs). Always calculate forcing moves like checks, captures, and threats before committing your pieces. Legal's mate teaches us that tactical awareness can turn a seemingly cramped opening into a spectacular miniature win!}
\end{quote}
\clearpage
\subsection*{Damiano's Mate}''')

text = text.replace(r'''\clearpage
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-6.png}''',
r'''\vspace{0.5cm}
\begin{quote}
\textit{\textbf{Geometry Breakdown:} Notice how the rooks operate on the open h-file while the king is utterly trapped by its own pawns. The key to Damiano's mate is the control of the escape squares. The pawn or piece on g6 (or g3) is what makes the whole combination possible by taking away the flight squares. Without it, the king would just slip away into the center!}
\end{quote}
\clearpage
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-6.png}''')

text = text.replace(r'''\clearpage
\subsection*{Lolli's Mate \& Blackburne's Mate}''',
r'''\vspace{0.5cm}
\begin{quote}
\textit{\textbf{Coach's Note:} Greco's mate perfectly illustrates the devastating power of a bishop on the a2-g8 (or a7-g1) diagonal. When the defender's king is cornered and stripped of its pawn shield, the bishop acts as a silent killer, denying the king its only flight square and setting the stage for a rook or queen sacrifice. Always be on the lookout for open diagonals pointing at the enemy king!}
\end{quote}
\clearpage
\subsection*{Lolli's Mate \& Blackburne's Mate}''')

text = text.replace(r'''\clearpage
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-12.png}''',
r'''\vspace{0.5cm}
\begin{quote}
\textit{\textbf{Geometry Breakdown:} Lolli's mate revolves around the powerful advanced pawn on f6 (or f3). This pawn restricts the king's movements and supports the queen's infiltration. The primary threat is the queen landing on g7, but the beauty of this motif lies in its flexibility. If the g7 square is defended, the attacker can often pivot to the h-file or use the f6 pawn to force other weaknesses. This advanced pawn acts like a bone in the throat of the defender's position!}
\end{quote}
\clearpage
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/2-12.png}''')

text = text.replace(r'''\clearpage
\subsection*{Pillsbury's Mate}''',
r'''\vspace{0.5cm}
\begin{quote}
\textit{\textbf{Coach's Note:} Blackburne's mate is a testament to the sheer attacking potential of the two bishops. Working in tandem with a knight, they slice through the enemy position like scissors. The key here is coordination: the knight creates immediate threats, often forcing a weakness, while the bishops cover critical diagonals, preventing any escape and setting up the final mating net.}
\end{quote}
\clearpage
\subsection*{Pillsbury's Mate}''')

with open("scratch/build_c2_tex_with_moves.py", "w", encoding="utf-8") as f:
    f.write(text)
