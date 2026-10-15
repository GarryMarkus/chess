import json
import os

with open('chapters/yusupov_fundamentals_1/Chapter10_The_opposition/lichess_exercises.json', 'r', encoding='utf-8') as f:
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
    {\Huge \textbf{Chapter 10: The Opposition}\par}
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

\section*{Chapter 10: The Opposition}
\addcontentsline{toc}{section}{The Opposition}

In Chapter 4 we saw some simple examples of the opposition. Let us now deepen our knowledge of this vital endgame weapon.

It must be understood that \textbf{the opposition is only a special case of corresponding squares}.

\textit{Corresponding squares are squares on which both sides find themselves in zugzwang.}

What we call the \textbf{opposition} is when the kings stand opposite each other with only one square between them. When there are three or five squares between them we speak about the \textbf{distant opposition}. The opposition can be diagonal, horizontal or vertical.

\subsection*{Reserve Tempi \& Flanking Manoeuvre}
\addcontentsline{toc}{subsection}{Reserve Tempi \& Flanking Manoeuvre}

To break down the opponent's defensive blockade in a king-and-pawn ending, you often need to pass the obligation to move to the opponent. This is where \textbf{reserve tempi} become decisive: moving a pawn without compromising the king's placement forces the defender to yield ground.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/10-1.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 10-1}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 1}\\
  \textit{White to move wins: \evalww}\\[0.15cm]
  To break down his opponent's defence, White must pass the right to move to his opponent. White wins here, because he has exactly \textbf{two reserve tempi}.\\[0.15cm]
  What would be wrong here is the expansive move:\\[0.15cm]
  \textbf{1.~a4?}\\
  White would then win the opposition and the black king would have to move to one side, but after that White would not have a reserve tempo left.\\
  \textbf{1...Kc7!}\\
  Not 1...Ka7? on account of 2.~a5! bxa5 3.~Kxa5 and White gains the opposition again.\\
  \textbf{2.~Ka6}\\
  The white king tries a flanking manoeuvre. It would be useless playing 2.~c5 bxc5 3.~Kxc5 Kb7\evaleq, as the a-pawn does not win.\\
  \textbf{2...Kc6 3.~Ka7 Kc7!} (Diagram 10-2)
\end{minipage}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/10-2.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 10-2}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 1 (continued)}\\
  \textit{Horizontal opposition}\\[0.15cm]
  Black takes the horizontal opposition:\\
  \textbf{4.~Ka8 Kc8!\evaleq}\\
  Black holds the draw! But not 4...Kc6? 5.~Kb8 Kc5 6.~Kb7\evalww.\\[0.2cm]
  Let us return to \textbf{Diagram 10-1}. We need all our reserve tempi here. So the correct move is:\\[0.15cm]
  \textbf{1.~a3!}\\
  Once more, the black king must give way, going to one side.\\
  \textbf{1...Kc7}\\
  After 1...Ka7 2.~Kc6 Ka6 there comes 3.~a4! (White uses his second reserve tempo to gain the horizontal opposition; also good is 3.~Kc7 first) 3...Ka7 4.~Kc7 (not 4.~Kb5? Kb7!\evaleq) 4...Ka6 5.~Kb8! (after having gained the opposition on the 7th rank, now comes the flanking manoeuvre) 5...Ka5 6.~Kb7\evalww.\\
  \textbf{2.~Ka6 Kc6 3.~a4!} (Diagram 10-3)
\end{minipage}

\begin{quote}
\textit{\textbf{Coach's Note:} A reserve tempo is the ultimate currency of pawn endings! By advancing 1.a3! instead of 1.a4?, White retains the second pawn lever 3.a4! in reserve. When the black king tries to hold the blockade, White spends this second tempo, throwing Black into zugzwang and forcing him to step aside.}
\end{quote}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/10-3.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 10-3}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 1 (concluded)}\\
  \textit{Flanking after horizontal opposition}\\[0.15cm]
  In Diagram 10-3, 3.~Ka7? would be bad due to 3...b5!\evaleq.\\[0.15cm]
  \textbf{3...Kc7 4.~Ka7}\\
  White wins the horizontal opposition.\\
  \textbf{4...Kc6 5.~Kb8!}\\
  And then comes the flanking manoeuvre!\\
  \textbf{5...Kd6}\\
  Or 5...Kc5 6.~Kb7\evalww.\\
  \textbf{6.~Kb7 Kc5 7.~Kc7 Kxc4 8.~Kxb6\evalww}\\
  White captures Black's pawn and easily queens his outside passed a-pawn!
\end{minipage}

\subsection*{Distant Opposition \& The Key Square}
\addcontentsline{toc}{subsection}{Distant Opposition \& The Key Square}

When kings are separated by three or five squares along a file or rank, they are in \textbf{distant opposition}. The attacker must shorten the distance by using flank approaches while maintaining control over the critical key breakthrough squares.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/10-4.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 10-4}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{J.Capablanca 1921}\\
  \textit{Example 2: Distant Opposition}\\[0.15cm]
  \textbf{1.~Ke2!}\\
  White will win the struggle for the key e5-square, after first gaining the distant opposition.\\
  \textbf{1...Ke7}\\
  If 1...Kd7, then 2.~Kd3 Kc6 3.~Ke4\evalww.\\
  After 1...Kd8!? there comes 2.~Kf3! (The distant opposition is crucial only on the e-file. White can now use a flanking manoeuvre to shorten the distant opposition. He must not play 2.~Ke3?, due to 2...Ke7! with the distant opposition, when 3.~Ke4 Ke6 4.~Kf4 Kf6\evaleq{} leads to a draw. The same happens after 2.~Kd3? Kd7!\evaleq{} with the distant opposition.) 2...Ke7 3.~Ke3! (again White gains the distant opposition, but not 3.~Kf4? Kf6\evaleq) 3...Ke6 (3...Kd6 4.~Kd4\evalww{} opposition) 4.~Ke4\evalww{} with the opposition.\\
  \textbf{2.~Ke3 Ke6 3.~Ke4} (Diagram 10-5)\\
  Opposition. Black now has two possibilities.
\end{minipage}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.88\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/10-5.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 10-5}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Capablanca 1921 (continued)}\\
  \textit{Variations A \& B}\\[0.15cm]
  \textbf{Variation A: 3...Kf6 4.~Kf4!}\\
  4.~Kd5? would be premature: 4...Kf5 5.~Kc5 Kg4 6.~Kxb5 Kxh4 7.~Kc5 Kg4 8.~b5 h4 9.~b6 h3 10.~b7 h2 11.~b8=Q h1=Q\evaleq.\\
  \textbf{4...Kg6 5.~Ke5!}\\
  The key square!\\
  \textbf{5...Kg7 6.~Kf5\evalww} (Also good is 6.~Kd5 Kf6 7.~Kc5\evalww) \textbf{6...Kh6 7.~Kf6 Kh7 8.~Kg5\evalww}.\\[0.15cm]
  \textbf{Variation B: 3...Kd6 4.~Kd4! Kc6 5.~Ke5!}\\
  The key square.\\
  \textbf{5...Kb6 6.~Kd5 Kb7 7.~Kc5 Ka6 8.~Kc6 Ka7 9.~Kxb5 Kb7 10.~Kc5 Kc7 11.~Kd5! Kb6 12.~Ke5 Kb5 13.~Kf5 Kxb4 14.~Kg5 Kc5 15.~Kxh5 Kd6 16.~Kg6 Ke7 17.~Kg7!\evalww}
\end{minipage}

\begin{quote}
\textit{\textbf{Coach's Note:} Notice Capablanca's profound technique in Example 2! Distant opposition is not merely an aesthetic concept; it is the mathematical method to infiltrate the opponent's territory. When Black deviates with 1...Kd8!?, White does not step forward blindly, but outflanks with 2.Kf3!, shortening the distance and compelling Black's king to give up the e5 key square.}
\end{quote}

\subsection*{Horizontal Distant Opposition \& All Forms}
\addcontentsline{toc}{subsection}{Horizontal Distant Opposition \& All Forms}

Opposition operates across columns as effectively as ranks. The horizontal distant opposition is frequently the only drawing mechanism against advanced passed pawns.

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.80\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/10-6.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 10-6}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{H.Neustadtl}\\
  \textit{Chess magazine 1890 (Example 3: \evaleq)}\\[0.15cm]
  Only the distant, horizontal opposition can save White!\\
  \textbf{1.~Kh1!!}\\
  1.~Kf1? loses to 1...Kd2 2.~Kf2 Kd3 (or 2...g4\evalbb) 3.~Kg1 Ke3 4.~Kg2 Ke2\evalbb{} and Black gains the opposition.\\
  1.~Kg3? fails to 1...Ke1! 2.~Kg2 Ke2 3.~Kg3 Kf1 4.~Kg4 Kf2\evalbb.\\
  \textbf{1...Ke1}\\
  If 1...g4, then 2.~Kg2! Kd2 3.~fxg4 e4 4.~g5 e3 5.~g6 e2 6.~g7 e1=Q 7.~g8=Q\evaleq. After 1...Kd2 comes 2.~Kh2!\evaleq.\\
  \textbf{2.~Kg1!}\\
  Horizontal opposition.\\
  \textbf{2...Ke2 3.~Kg2! Ke3 4.~Kg3! Kd2 5.~Kh2! Kd3 6.~Kh3!\evaleq}
\end{minipage}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.80\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/10-7.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 10-7}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 4: All Forms of Opposition}\\
  \textit{Theoretical study: \evaleq}\\[0.12cm]
  \textbf{1.~Kf3}\\
  The black king must remain inside the square of the a-pawn, while defending key squares c4, d4 and e4.\\
  \textbf{1...Kd5!}\\
  Corresponding squares: d3 (f3, h3) -- d5 and e3 (g3) -- e5.\\
  \textbf{2.~Kg3 Ke5!} (Diagonal opposition) \textbf{3.~Kh3 Kd5! 4.~Kh4 Kd4!} (Horizontal distant opposition) \textbf{5.~Kh5 Kd5! 6.~Kh6 Kd6! 7.~Kh7 Kd7! 8.~Kh8 Kd8! 9.~Kg7 Ke7!} (Horizontal opposition) \textbf{10.~Kg6 Ke6! 11.~Kg5 Ke5! 12.~Kg4 Ke4! 13.~Kg3 Ke5! 14.~Kf3 Kd5! 15.~Ke3 Ke5!} (Opposition; not 15...Kc5?? 16.~Ke4\evalww) \textbf{16.~Kd3 Kd5! 17.~Ke3 Ke5! 18.~a5 Kd5 19.~a6 Kc6 20.~Kd4 Kb6 21.~Kc4 Kxa6 22.~Kxb4 Kb6!\evaleq}
\end{minipage}

\begin{quote}
\textit{\textbf{Coach's Note:} Example 4 is a masterclass in the theory of corresponding squares! Notice how the defending king dances in exact mathematical harmony with the white king: diagonal opposition, distant horizontal opposition along the 8th rank, and direct vertical opposition when White tries to push through. The test which follows will show how well you have understood the two lessons on pawn endings!}
\end{quote}

\clearpage
\section*{Book Exercises}
\addcontentsline{toc}{section}{Book Exercises}

\noindent
\exblock{build/diagrams/ex10-1.png}{Ex. 10-1}{\(\star\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex10-2.png}{Ex. 10-2}{\(\star\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex10-3.png}{Ex. 10-3}{\(\star\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex10-4.png}{Ex. 10-4}{\(\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex10-5.png}{Ex. 10-5}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex10-6.png}{Ex. 10-6}{\(\star\star\)}{\(\square\)}
\vspace*{\fill}
\clearpage
\noindent
\exblock{build/diagrams/ex10-7.png}{Ex. 10-7}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex10-8.png}{Ex. 10-8}{\(\star\star\)}{\(\blacksquare\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex10-9.png}{Ex. 10-9}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex10-10.png}{Ex. 10-10}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex10-11.png}{Ex. 10-11}{\(\star\star\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex10-12.png}{Ex. 10-12}{\(\star\star\)}{\(\blacksquare\)}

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
  \item[Ex. 10-1 (p. 106):] \textit{J.Moravec 1952:} \textbf{1.~Kc2!} (1 point). 1.~f6? gxf6 2.~Kc2 would be wrong, in view of 2...Ke6 3.~Kd3 Kf5\evalbb{} and the black king will occupy g4, the key square for the f6-pawn (see Example 1 in Chapter 4). \textbf{1...Kd6!} (1...Ke7 2.~Kd3 Kf6 3.~Ke4\evaleq{} is simple). \textbf{2.~f6!} (1 point). 2.~Kd3? loses after 2...Ke5 3.~Ke3 (if 3.~f6, then 3...Kxf6!\evalbb) 3...Kxf5 4.~Kf3 Kg5 5.~Kg3 g6\evalbb{} (see Example 3 in Chapter 4). \textbf{2...gxf6 3.~Kd2!} (1 point). The distant opposition! 3.~Kd3? Kd5 4.~Ke3 Ke5 5.~Kf3 Kf5 6.~Ke3 Kg4\evalbb{} would be bad. \textbf{3...Ke6 4.~Ke2! Kf5 5.~Kf3\evaleq} Opposition (3 points total).

  \item[Ex. 10-2 (p. 106):] \textit{H.Mattison 1918:} \textbf{1.~g6!} (1 point). If 1.~Kg2? Kg4 2.~Kf2 (or 2.~g6 fxg6 3.~f5 gxf5\evalbb{} and Black holds the opposition), then 2...Kxf4 3.~Kg2 Kxg5 and Black wins, because he has a reserve tempo: 4.~Kg3 f6! 5.~Kf3 f5\evalbb. \textbf{1...fxg6 2.~f5!} (1 point). After 2.~Kg1? comes 2...Kg4 3.~f5 Kxf5! 4.~Kf2 Kf4\evalbb. Also bad is 2.~Kg2? Kg4 3.~Kf1 (3.~f5 gxf5!\evalbb) 3...Kxf4 4.~Kf2 g5\evalbb. \textbf{2...gxf5 3.~Kg1!} (1 point). \textbf{3...Kg5 4.~Kf1!} (See also Ex. 4-2. Not 4.~Kg2? Kg4\evalbb{} nor 4.~Kf2? Kf4\evalbb). \textbf{4...Kf4 5.~Kf2\evaleq} Opposition (3 points total).

  \item[Ex. 10-3 (p. 106):] \textit{I.Dritina 1907:} \textbf{1.~Kf3!} (1 point). White must first gain the distant opposition on the f-file. If 1.~Kf4?, then 1...Kf6 and White gets no further, e.g. 2.~Ke4 Ke7! 3.~Kd4 (or 3.~Kf5 Kf7\evaleq) 3...Kd7! 4.~Kc3 Kc7! 5.~Kb4 Kb6!\evaleq. \textbf{1...Ke7 2.~Kg4!} (1 point). White shortens the distance between the two kings with this typical flanking manoeuvre (see also Example 2 of this chapter). \textbf{2...Kf6} (Or 2...Kf8 3.~Kf4! Ke7 4.~Kg5!\evalww. If 2...Kf7, then 3.~Kf5\evalww{} wins). \textbf{3.~Kf4! Ke7} (Or 3...Kg6 4.~Ke4 Kf6 5.~Kd4 Ke7 6.~Kc3 Kd7 7.~Kb4 Kc7 8.~Ka5! Kb7 9.~Kb5\evalww{} -- another 1 point). \textbf{4.~Kg5!} Flanking. \textbf{4...Kf7 5.~Kf5!} Opposition. \textbf{5...Ke7 6.~Kg6!} Flanking. \textbf{6...Ke8 7.~Kf6 Kd7 8.~Kf7 Kd8 9.~Ke6 Kc7 10.~Ke7\evalww} (3 points total).

  \item[Ex. 10-4 (p. 106):] \textit{Theoretical pawn ending:} \textbf{1...Kh6!} (1 point). The horizontal, distant opposition, as in Example 3. The alternatives are bad: a) 1...Kf7? 2.~Kd7 Kg6 3.~Ke6 Kg7 4.~Ke7 Kg6 5.~Kf8 Kh6 6.~Kf7\evalww; b) 1...Kg6? 2.~Ke6 Kg7 3.~Ke7\evalww; c) 1...Kh7? 2.~Kd7! Kh6 (2...Kg8 3.~Ke6 Kg7 4.~Ke7\evalww) 3.~Ke8!\evalww{} Kg7 4.~Ke7 Kg6 5.~Kf8\evalww. After 1...Kh6! the defense holds: \textbf{2.~Ke7 Kg7! 3.~Ke8 Kg8! 4.~Kd7 Kh7!\evaleq} (1 point total).

  \item[Ex. 10-5 (p. 107):] \textit{Theoretical pawn ending:} \textbf{1.~Kd5!} (1 point). White takes the opposition. 1.~Ke5? would be bad, due to 1...Ke7\evaleq. \textbf{1...Ke7 2.~Ke5!} But not 2.~Kc6?, allowing 2...Ke6!\evaleq{} with the horizontal opposition. \textbf{2...Kf7 3.~Kd6!} Flanking. \textbf{3...Kf8 4.~Ke6 Kg7 5.~Ke7 Kg8 6.~Kf6 Kh7 7.~Kf7\evalww} (1 point total).

  \item[Ex. 10-6 (p. 107):] \textit{Theoretical pawn ending:} \textbf{1.~Kc6!} (1 point). The black king has no corresponding square, since his pawn is on g6. But not 1.~Kd6?, on account of 1...Kf6 2.~Kd7 Kf7\evaleq{} with the horizontal opposition. \textbf{1...Kf6} (Or 1...Kf7 2.~Kd7\evalww). \textbf{2.~Kd6! Kf7 3.~Kd7! Kf6} (After 3...Kf8 there follows the flanking move 4.~Ke6\evalww). \textbf{4.~Ke8!} Flanking, after gaining the opposition on the 7th rank. \textbf{4...Kg7 5.~Ke7 Kg8 6.~Kf6 Kh7 7.~Kf7 Kh6 8.~Kg8!} (1 point). \textbf{8...g5 9.~fxg5+ Kg6 10.~Kf8\evalww} (2 points total).

  \item[Ex. 10-7 (p. 107):] \textit{Theoretical pawn ending:} \textbf{1.~d5!} (1 point). We know this idea from Example 1. Playing 1.~Kf6? would be bad, in view of 1...Kd6 2.~Kf7 Kd7\evaleq. \textbf{1...exd5 2.~Kxd5!} Opposition. \textbf{2...Ke7 3.~Ke5 Kf7 4.~Kf5!\evalww} (1 point total).

  \item[Ex. 10-8 (p. 107):] \textit{Theoretical pawn ending:} \textbf{1...Kh7!} (1 point). 1...Kh5? loses, because of 2.~Kg7 g5 3.~Kf6! gxf4 4.~gxf4 Kg4 5.~Ke5!\evalww. \textbf{2.~Kf7 Kh6 3.~Kg8 g5! 4.~Kf7 gxf4 5.~gxf4 Kh7! 6.~Kf6 Kg8! 7.~Kxf5 Kf7!\evaleq} (1 point). Black secures the opposition and draws! (2 points total).

  \item[Ex. 10-9 (p. 107):] \textit{F.Yates -- S.Tartakower, Homburg 1927:} \textbf{1.~Ka3!} (1 point). 1.~Kb1? would be bad, due to 1...Kxb4 2.~Kb2 Ka4 3.~Kb1 Ka3 4.~Ka1 b2+ 5.~Kb1 b4\evalbb. \textbf{1...b2} (Or 1...Kc3 stalemate). \textbf{2.~Ka2!} (1 point). But not 2.~Kxb2? on account of 2...Kxb4 and Black gains the opposition. \textbf{2...b1=Q+ 3.~Kxb1 Kxb4 4.~Kb2!\evaleq} Opposition (see Example 2 in Chapter 4). Draw agreed! (2 points total).

  \item[Ex. 10-10 (p. 107):] \textit{J.Ban 1949:} \textbf{1.~Kf5!} (1 point). You must understand that the opposition is not a universal weapon, but only a special case of a pair of corresponding squares. Here, taking the distant opposition makes no sense, since the black king simply goes in front of the d-pawn: 1.~Kf4? Ke8 2.~Ke5 Kd7\evaleq. \textbf{1...Kf7 2.~Ke5! Kf8} (Or 2...Ke8 aiming to hold the draw by moving to d7: 3.~Ke6 Kd8 4.~d7\evalww). \textbf{3.~Kf6! Ke8 4.~Ke6 Kd8 5.~d7!\evalww} (1 point). (2 points total).

  \item[Ex. 10-11 (p. 108):] \textit{H.Cohn 1927:} \textbf{1.~Rg3!!} (2 points). The only chance to save the game, since the ending of rook against queen is lost. \textbf{1...d4} (1...Qxg3 leads to stalemate! If 1...Kf4, then after 2.~Rxg4+ Kxg4 3.~Kg2 White keeps the opposition: 3...Kf4 4.~Kf2 Ke4 5.~Ke2 Kd4 6.~Kd2\evaleq{} -- see Example 1 in Chapter 4). \textbf{2.~Kg2!} (1 point). 2.~Rxg4+? would be wrong: 2...Kxg4 3.~Kg2 d3 4.~Kf2 Kf4 5.~Kf1 Kf3! 6.~Ke1 Ke3 7.~Kd1 d2\evalbb. \textbf{2...d3 3.~Kf1!!} (1 point). 3.~Rxg4+? again loses to 3...Kxg4 4.~Kf2 Kf4 5.~Kf1 Kf3! 6.~Ke1 Ke3\evalbb. \textbf{3...Qxg3} stalemate! (If 3...d2, then 4.~Rxg4+ Kxg4 5.~Ke2\evaleq; while after 3...Kf4 there comes 4.~Rxg4+ Kxg4 5.~Ke1!\evaleq) (4 points total).

  \item[Ex. 10-12 (p. 108):] \textit{C.Salvioli 1887:} \textbf{1...Ka8!} (1 point). But not 1...a5? 2.~b5 a4 3.~b6+ Ka6 4.~b7 a3 5.~b8=Q a2 6.~Qb6\#. \textbf{2.~Kb6 a5!} Of course, not 2...Kb8? 3.~Kxa6\evalww{} and White occupies the key square for the b4-pawn. \textbf{3.~Kxa5} (3.~bxa5 Kb8\evaleq; 3.~b5 Kb8! 4.~Kxa5 Kb7\evaleq). \textbf{3...Ka7!} Opposition! \textbf{4.~Kb5 Kb7!\evaleq} (1 point). Draw! (2 points total).
\end{description}

\textit{\textbf{Scoring:} Maximum number of points is \textbf{26}: 22 points and above $\rightarrow$ \textbf{Excellent}; 18 points and above $\rightarrow$ \textbf{Good}; 12 points $\rightarrow$ \textbf{Pass mark}.}

\vspace{0.4cm}
\subsection*{Lichess Exercises}
\begin{description}[leftmargin=1.5em, labelindent=0pt, itemindent=-1.5em]
'''

for idx, p in enumerate(lichess, 1):
    tex_content += f"  \\item[Ex. L-{idx}:] {p['solution_san']}\n"

tex_content += r'''\end{description}

\end{document}
'''

tex_file_path = 'chapters/yusupov_fundamentals_1/Chapter10_The_opposition/Chapter10_The_opposition.tex'
os.makedirs(os.path.dirname(tex_file_path), exist_ok=True)
with open(tex_file_path, 'w', encoding='utf-8') as f:
    f.write(tex_content)

print(f'Generated {tex_file_path} successfully!')
