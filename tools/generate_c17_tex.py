import json
import os
import chess

def generate_c17_tex():
    lic_path = "chapters/yusupov_fundamentals_1/Chapter17_Stalemate_motifs/lichess_exercises.json"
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
    {\Huge \textbf{Chapter 17: Stalemate Motifs}\par}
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

\section*{Chapter 17: Stalemate Motifs}
\addcontentsline{toc}{section}{Stalemate Motifs}

When defending a seemingly hopeless position, do not surrender prematurely. A final defensive resource is frequently available: saving the game with a stalemate combination. Stalemate motifs are most commonly found in the endgame:
\begin{enumerate}[noitemsep,topsep=2pt]
  \item \textbf{Stalemating combinations:} Sacrifices that deprive the defending king of all legal moves.
  \item \textbf{Endgame fortress:} Sealing off pawns or corner squares to enforce an unbreakable draw.
  \item \textbf{Middlegame saves:} Sacrificing mobile pieces when the king is immobilized.
\end{enumerate}

\subsection*{Stalemate Combinations in the Endgame}
\addcontentsline{toc}{subsection}{Stalemate Combinations in the Endgame}

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/17-1.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 17-1}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 1: V.~Kosyrev, 1978}\\
  \textit{White to move and draw: \evaleq}\\[0.12cm]
  White saves the game with a typical stalemate combination:\\[0.1cm]
  \textbf{1.~Qxe6+!}\\[0.1cm]
  All other moves lose: 1.~Ke7? Bd5+; 1.~Qg6? Qd6+; 1.~Qa4? Qf6+; 1.~Qf8? Qc7+.\\[0.1cm]
  \textbf{1...Qxe6\evaleq}\\
  Stalemate! The white king is deprived of all legal moves.
\end{minipage}

\vspace{0.3cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/17-2.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 17-2}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 2: The Desperado Rook}\\
  \textit{White to move and draw: \evaleq}\\[0.12cm]
  White utilizes the stalemate motif to achieve a draw:\\[0.1cm]
  \textbf{1.~Ra2+! Kb4}\\
  If 1...Kb3 2.~Ra3+!~Kxa3= (stalemate). 1.~Rb3+?? loses to 1...Qxb3\evalbb.\\[0.1cm]
  \textbf{2.~Rb2+ Kc4}\\
  Again, 2...Kc3 3.~Rb3+!~Kxb3= stalemates White.\\[0.1cm]
  \textbf{3.~Rc2+ Kd4 4.~Rd2=\evaleq}\\
  Black cannot escape the checks; pinning the queen draws.
\end{minipage}

\clearpage
\subsection*{Pawn Endings \& Endgame Traps}
\addcontentsline{toc}{subsection}{Pawn Endings \& Endgame Traps}

Stalemate is one of the most critical defensive resources in pure pawn endings and simplified endgames:

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/17-3.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 17-3}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 3: M.~Chigorin -- S.~Tarrasch, 1905}\\
  \textit{White to move and draw: \evaleq}\\[0.12cm]
  The black king is exceptionally active, but White constructs an impenetrable fortress:\\[0.1cm]
  \textbf{1.~g6!}\\
  1.~h5? fails to 1...h6!\evalbb. If 1...hxg6 2.~fxg6 f5+ 3.~Kg5 f4 4.~h5 f3 5.~h6=.\\[0.1cm]
  \textbf{1...h6 2.~Kh5!=\evaleq}\\
  Black cannot capture the f5-pawn because 2...Kxf5 produces an immediate stalemate!
\end{minipage}

\vspace{0.3cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/17-4.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 17-4}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 4: A.~Selesniev, 1930}\\
  \textit{White to move and draw: \evaleq}\\[0.12cm]
  A classic stalemate defense in a pawn ending:\\[0.1cm]
  \textbf{1.~a6! Kd5 2.~Kb4 Kc6 3.~Ka5! Kc5\evaleq}\\
  White deliberately boxes his own king into the corner. Black has no choice but to concede the stalemate.
\end{minipage}

\vspace{0.3cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/17-5.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 17-5}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 5: R.~Hübner -- A.~Adorjan, 1980}\\
  \textit{Black to move; draw: \evaleq}\\[0.12cm]
  When little material remains, extraordinary care is required:\\[0.1cm]
  \textbf{1...Rc5??}\\
  After 1...Rxh3\evalbb{} Black wins effortlessly. Intending to exchange rooks into an easily won pawn ending, Black overlooks the hidden trap.\\[0.1cm]
  \textbf{2.~Kxh4! Rxg5\evaleq}\\
  Stalemate! White's king has no moves and no pawns can advance.
\end{minipage}

\clearpage
\subsection*{Artistic Stalemate Studies}
\addcontentsline{toc}{subsection}{Artistic Stalemate Studies}

Endgame studies present rich illustrations of elegant piece sacrifices to enforce stalemate:

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/17-6.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 17-6}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 6: C.~Schlechter -- H.~Wolf, 1906}\\
  \textit{Black to move and draw: \evaleq}\\[0.12cm]
  In a lost position, Black sets a crafty final trap:\\[0.1cm]
  \textbf{1...Kf3 2.~b5 Re3 3.~b6??}\\
  White overlooks the desperado idea; 3.~Kf1!+-- was required.\\[0.1cm]
  \textbf{3...Re1+! 4.~Rxe1\evaleq}\\
  Stalemate! Black's king and pawns are completely locked.
\end{minipage}

\vspace{0.3cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/17-7.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 17-7}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 7: R.~Réti, 1922}\\
  \textit{Black to move and draw: \evaleq}\\[0.12cm]
  \textbf{1...b1=Q 2.~Nxb1+ Ka4! 3.~Be1\evaleq}\\
  Either White concedes the bishop or stalemates his opponent!
\end{minipage}

\vspace{0.3cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\square\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/17-8.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 17-8}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 8: G.~Nadareishvili, 1973}\\
  \textit{White to move and draw: \evaleq}\\[0.12cm]
  \textbf{1.~Bb4!!}\\
  The only drawing move. 1.~Kxb3? loses to 1...Bxd2\evalbb. The obvious 1.~Bxc1? runs into 1...Nc5\#! (rather than 1...Nxc1= stalemate).\\[0.1cm]
  \textbf{1...axb4 2.~axb4! Nd4\evaleq}\\
  Either the knight falls or White is stalemated (2.~Kxb3? loses to 2...Bxa3\evalbb).
\end{minipage}

\clearpage
\subsection*{Stalemate Motifs in the Middlegame}
\addcontentsline{toc}{subsection}{Stalemate Motifs in the Middlegame}

While rare in the middlegame, stalemate combinations can be extraordinarily powerful when the defending king is pinned against the edge of the board with uncoordinated heavy pieces:

\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/17-9.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 17-9}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 9: Karaksoni -- Borbeli, 1948}\\
  \textit{Black to move and draw: \evaleq}\\[0.12cm]
  The black king and pawn cannot move. Black discovers a brilliant way to sacrifice his superfluous pieces:\\[0.1cm]
  \textbf{1...Nf4+! 2.~gxf4}\\
  Or 2.~Kf3 Qe2+ 3.~Kxf4 Qf3+ 4.~Kxf3=\evaleq.\\[0.1cm]
  \textbf{2...Qxf2+! 3.~Kh3 Qxh2+!}\\
  Also 2...Qh1+! and 3...Qg2+! work.\\[0.1cm]
  \textbf{4.~Kg4 Qh3+! 5.~Kxh3\evaleq}\\
  Stalemate!
\end{minipage}

\vspace{0.3cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
  \vspace{0pt}
  \centering
  \begin{minipage}{0.76\linewidth}
    \makebox[\linewidth][r]{\(\blacksquare\)}\par
    \vspace{2pt}
    \includegraphics[width=\linewidth]{build/diagrams/17-10.png}
  \end{minipage}\\
  \vspace{1mm}
  \textbf{Diagram 17-10}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
  \vspace{0pt}
  \raggedright
  \textbf{Example 10: H.~Reefschläger -- R.~Seppeur, 1983}\\
  \textit{Black to move and draw: \evaleq}\\[0.12cm]
  If Black did not have his rook and queen, he would have no legal moves:\\[0.1cm]
  \textbf{1...Rc1+! 2.~Kh2}\\
  2.~Rxc1 Qxc1+ 3.~Kg2 Qg1+!= draws immediately. (Also 1...Qxb8 2.~Rxb8 Rc1+ 3.~Kf2 Rc2+ 4.~Ke3 Rc3+ 5.~Kd2 Rc2+= holds).\\[0.1cm]
  \textbf{2...Qc2+ 3.~Kh3 Rh1+! 4.~Rxh1 Qg2+! 5.~Kxg2\evaleq}\\
  Stalemate! (3...Rxb1? loses to 4.~Qa7+ Kh8 5.~Qg7\#).
\end{minipage}

\begin{quote}
\textit{\textbf{Coach's Note: Defensive Vigilance \& Stalemate Traps}\\
When defending an inferior position, never surrender without investigating stalemate motifs. Calculate how to immobilize your own king and systematically sacrifice any superfluous mobile pieces. Conversely, when converting a winning advantage with overwhelming material, beware of opponent checks that force captures—always calculate the enemy's remaining legal moves before capturing their last pieces.}
\end{quote}

\clearpage
\section*{Book Exercises}
\addcontentsline{toc}{section}{Book Exercises}

\noindent
\exblock{build/diagrams/ex17-1.png}{Ex. 17-1}{\(\star\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex17-2.png}{Ex. 17-2}{\(\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex17-3.png}{Ex. 17-3}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex17-4.png}{Ex. 17-4}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex17-5.png}{Ex. 17-5}{\(\star\)}{\(\square\)}
\hfill
\exblock{build/diagrams/ex17-6.png}{Ex. 17-6}{\(\star\)}{\(\blacksquare\)}
\vspace*{\fill}
\clearpage
\noindent
\exblock{build/diagrams/ex17-7.png}{Ex. 17-7}{\(\star\)}{\(\blacksquare\)}
\hfill
\exblock{build/diagrams/ex17-8.png}{Ex. 17-8}{\(\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex17-9.png}{Ex. 17-9}{\(\star\)}{\(\blacksquare\)}
\hfill
\exblock{build/diagrams/ex17-10.png}{Ex. 17-10}{\(\star\star\)}{\(\square\)}
\par\vspace{0.5cm}\noindent
\exblock{build/diagrams/ex17-11.png}{Ex. 17-11}{\(\star\)}{\(\blacksquare\)}
\hfill
\exblock{build/diagrams/ex17-12.png}{Ex. 17-12}{\(\star\)}{\(\blacksquare\)}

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
  \item[Ex. 17-1:] \textbf{1.~f8=Q+!} (1 point). 1.~f6+? is refuted by 1...Nxf6+!\evalbb. \textbf{1...Nxf8 2.~f6+! Ke8} (or 2...Bxf6\evaleq{} stalemate) \textbf{3.~f7+! Ke7\evaleq} (1 point). Stalemate! (2 points total).

  \item[Ex. 17-2:] \textbf{1.~Nf6! e3 2.~Nd5! Bd2} (if 2...e2 3.~Nf4+ and 4.~Nxe2=) \textbf{3.~Nxe3! Bxe3\evaleq} (1 point). Stalemate. (1 point total).

  \item[Ex. 17-3:] \textbf{1.~d8=Q! Qh4+ 2.~Kg7! Qxd8\evaleq} (1 point). Stalemate. (1 point total).

  \item[Ex. 17-4:] \textbf{1.~Kg8!} (1 point). \textbf{1...Rxg7+} (or 1...Kxg6 2.~Kh8! Rxg7= stalemate) \textbf{2.~Kh8! Ra7} (if 2...Kxg6 or 2...Rxg6 White is stalemated) \textbf{3.~g7! Rxg7\evaleq} (1 point). Stalemate. (2 points total).

  \item[Ex. 17-5:] \textbf{1.~e4! Kg1 2.~e5! dxe5\evaleq} (1 point). Stalemate. (1 point total).

  \item[Ex. 17-6:] \textbf{1...Rxe5! 2.~Kxe5} (or 2.~Rxf7 Rd5+!= with a desperado rook) \textbf{2...f6+!\evaleq} (1 point). Stalemate follows. (1 point total).

  \item[Ex. 17-7:] \textbf{1...Ka8!=\evaleq} (1 point). With a forced draw: 2.~Ka6 Qc8+ 3.~Ka5 Qc7!= holds, while 2.~Qxc7\evaleq{} is instant stalemate. (1 point total).

  \item[Ex. 17-8:] \textbf{1.~Rh8+!} (1 point). 1.~Qg5?? loses to 1...Qf3+ 2.~Kg1 Qf2+ 3.~Kh1 Qh2\#. White must sacrifice both rooks and queen: \textbf{1...Kxh8} (1...Kg6?? 2.~Qe6\#) \textbf{2.~Rb8+! Kh7 3.~Rh8+! Kxh8 4.~Qxg7+! Kxg7\evaleq} Stalemate! (1 point total).

  \item[Ex. 17-9:] \textbf{1...Qc1+!=\evaleq} (1 point). After 2.~Qxc1 White stalemates Black! (Note: 1...Qh2+?? does not lead to stalemate because the black king can escape to d2). (1 point total).

  \item[Ex. 17-10:] \textbf{1.~Bxe4+!} (1 point). 1.~Re5+?? fails to 1...Kxe5 2.~Bxe4 Re2+ 3.~Kd3 fxe4\evalbb. \textbf{1...fxe4 2.~Re5+!} (1 point) \textbf{2...Kd6} (2...Kxe5\evaleq{} is stalemate) \textbf{3.~Rxe4=\evaleq}. Theoretical draw (Rook vs Rook and Knight). (2 points total).

  \item[Ex. 17-11:] \textbf{1...Ng7+! 2.~Bxg7 Qg6+!=\evaleq} (1 point). After 3.~Kxg6 White delivers stalemate. (1 point total).

  \item[Ex. 17-12:] \textbf{1...Nf2+! 2.~Bxf2} (2.~Kh2?? loses to 2...Qxh4+ 3.~Kg1 Qg3+\evalbb) \textbf{2...Qh3+!} (1 point) \textbf{3.~Kg1} (or 3.~Bxh3= stalemate) \textbf{3...Qg4+ 4.~Kh2 Qh3+=\evaleq} (4.~Bg3 Qxg3+ 5.~Kh1 Qxh4+ 6.~Kg1 Qg3+=). Perpetual check or stalemate! (1 point total).
\end{description}

\textit{\textbf{Scoring:} Maximum number of points is \textbf{15}: 13 points and above $\rightarrow$ \textbf{Excellent}; 11 points and above $\rightarrow$ \textbf{Good}; 8 points $\rightarrow$ \textbf{Pass mark}.}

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

    tex_path = "chapters/yusupov_fundamentals_1/Chapter17_Stalemate_motifs/Chapter17_Stalemate_motifs.tex"
    with open(tex_path, "w", encoding="utf-8") as f:
        f.write(tex_content)
    print(f"Generated {tex_path} successfully!")

if __name__ == "__main__":
    generate_c17_tex()
