import codecs
import re

tex = r'''\documentclass[a4paper,11pt,twoside]{article}
\usepackage{fontspec}
\usepackage[inner=3cm, outer=2cm, top=2.5cm, bottom=2.5cm]{geometry}
\usepackage{microtype}
\usepackage{amsmath}
\usepackage{amssymb} % Added for \blacktriangledown
\usepackage{graphicx}
\usepackage{needspace}
\usepackage{fancyhdr}
\usepackage{enumitem}
\usepackage{multicol}
\usepackage{xcolor}
\usepackage{setspace}
\usepackage{tocloft}

% Disable hyphenation for chess text globally or just set raggedright
\raggedright

\pagestyle{fancy}
\fancyhf{}
\fancyfoot[C]{Mating motifs -- \thepage}
\renewcommand{\headrulewidth}{0pt}
\renewcommand{\footrulewidth}{0.4pt}

% Macros for evaluation symbols
\newcommand{\evalpm}{\(\pm\)}
\newcommand{\evalmp}{\(\mp\)}
\newcommand{\evalww}{\(+\mbox{--}\)}
\newcommand{\evalbb}{\(\mbox{--}+\)}
\newcommand{\evaleq}{\(=\)}
\newcommand{\evalinf}{\(\infty\)}
\newcommand{\evalslw}{\(\pm\)} % simple approx
\newcommand{\evalslb}{\(\mp\)} % simple approx

\begin{document}

\begin{titlepage}
    \centering
    \vspace*{8cm}
    {\Huge \textbf{Mating motifs}\par}
    \vfill
\end{titlepage}

\clearpage
\pagenumbering{roman}
\tableofcontents
\clearpage

\pagenumbering{arabic}
\setcounter{page}{1}

\section*{CHAPTER 1: Mating motifs}
\addcontentsline{toc}{section}{Mating motifs}

In this lesson we shall study various typical mating motifs. This should enable you to exploit any such opportunity in practical play.

\needspace{4\baselineskip}
\subsection*{Mate along open lines}
\addcontentsline{toc}{subsection}{Mate along open lines}
This is a very well-known and important motif. It involves two major pieces (rook + queen or two rooks) operating along open files or ranks and forcing the opposing king to the edge of the board. Since it has no way out, the king is mated there.

\vspace{0.6cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
\vspace{0pt}
\centering
\includegraphics[width=0.9\linewidth]{diagrams/1-1.png}\\
\vspace{0.1cm}
\textbf{Diagram 1-1} \\
\vspace{0.1cm}
\(\triangle\) {\small White to move}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
\vspace{0pt}
\raggedright
\textbf{Em.Lasker -- Meyer}\\
\textit{Prague Simultaneous game 1900}\\[0.2cm]
White finds a forced mate.\\
\textbf{1.~Rd8+ Kg7 2.~R1d7+ Kf6}\\
Or 2...Kh6 3.~Rh8\#.\\
\textbf{3.~Rf8+ Ke5 4.~Re8+ Kf4}\\
If 4...Kf6, then 5.~Re6\#.\\
\textbf{5.~Rd4+ Kg3 6.~Re3\#}
\end{minipage}

\vspace{0.8cm}

This theme is still relevant in modern chess, as can be seen in one of my own games.

\vspace{0.6cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
\vspace{0pt}
\centering
\includegraphics[width=0.9\linewidth]{diagrams/1-2.png}\\
\vspace{0.1cm}
\textbf{Diagram 1-2} \\
\vspace{0.1cm}
\(\triangle\) {\small White to move}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
\vspace{0pt}
\raggedright
\textbf{A.Yusupov -- P.Schlosser}\\
\textit{Bundesliga 1997}\\[0.2cm]
\textbf{1.~Re5\evalww}\\
Threatening Rg5+ and mate in a few moves. Black resigned, on account of the following variations:\\
a) 1...Rd7 2.~Rg5+ Kh7 3.~Qg6+ (there is an even quicker win by 3.~Rh5+ Kg8 4.~Rh8\#) 3...Kh8 4.~Rh5+ Rh7 5.~Rxh7\#\\
b) 1...Rf8 2.~Qg5+ Kh8 3.~Rh5\# Typical for mate along open lines.\\
c) 1...Qc7 2.~Rg5+ Kh7 3.~Qg6+ (or 3.~Rh5+ Kg8 4.~Rh8\#) 3...Kh8 4.~Rh5+ Qh7 5.~Rxh7\#
\end{minipage}

\vspace{0.8cm}
\needspace{4\baselineskip}
\subsection*{Anastasia's mate}
\addcontentsline{toc}{subsection}{Anastasia's mate}
This is a spectacular combination, in which the attacking side uses the combined power of queen, rook and knight.

\vspace{0.6cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
\vspace{0pt}
\centering
\includegraphics[width=0.9\linewidth]{diagrams/1-3.png}\\
\vspace{0.1cm}
\textbf{Diagram 1-3} \\
\vspace{0.1cm}
\(\blacktriangledown\) {\small Black to move}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
\vspace{0pt}
\raggedright
\textbf{J.Gast -- E.Bhend}\\
\textit{Berne 1987}\\[0.2cm]
\textbf{1...Ne2+!}\\
For this mating motif it is important that the knight should occupy the e2-square.\\
\textbf{2.~Kh1 Qxh2+!!}\\
White resigned, in view of 3.~Kxh2 Rh4\#.
\end{minipage}

\vspace{0.8cm}

Next we have a somewhat more complicated example, a variation on the Anastasia theme.

\vspace{0.6cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
\vspace{0pt}
\centering
\includegraphics[width=0.9\linewidth]{diagrams/1-4.png}\\
\vspace{0.1cm}
\textbf{Diagram 1-4} \\
\vspace{0.1cm}
\(\blacktriangledown\) {\small Black to move}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
\vspace{0pt}
\raggedright
\textbf{Kamyshev -- Sokolsky}\\
\textit{Leningrad 1936}\\[0.2cm]
\textbf{1...Ne2+ 2.~Kh1 Qxg4!! 3.~hxg4}\\
White also loses after 3.~f3 Ng3+ 4.~Kg1, due to 4...Nxf1 5.~Kxf1 (5.~Qxf1 Qf4\evalbb) 5...Rd4.\\
\textbf{3...Rh5+! 4.~gxh5 Rh4\#}
\end{minipage}

\vspace{0.8cm}
\needspace{4\baselineskip}
\subsection*{The Arabian mate}
\addcontentsline{toc}{subsection}{The Arabian mate}
This is a very old motif in which rook and knight deliver the mate.

\vspace{0.6cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
\vspace{0pt}
\centering
\includegraphics[width=0.9\linewidth]{diagrams/1-5.png}\\
\vspace{0.1cm}
\textbf{Diagram 1-5} \\
\vspace{0.1cm}
\(\blacktriangledown\) {\small Black to move}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
\vspace{0pt}
\raggedright
\textbf{T.Casper -- A.Yusupov}\\
\textit{Bundesliga 1999}\\[0.2cm]
\textbf{1...Rxf3!!}\\
This exchange sacrifice prepares the discovered check. Nothing is achieved by 1...Nxg1, due to 2.~Nxd2.\\
\textbf{2.~gxf3 Nd4+ 3.~Kh1}\\
Or 3.~Kg2 Nxf3+ 4.~Kh1 Rd1+ 5.~Rg1 Rxg1\#.\\
\textbf{3...Nxf3}
\end{minipage}

\vspace{0.8cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
\vspace{0pt}
\centering
\includegraphics[width=0.9\linewidth]{diagrams/1-6.png}\\
\vspace{0.1cm}
\textbf{Diagram 1-6} \\
\vspace{0.1cm}
\(\triangle\) {\small White to move}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
\vspace{0pt}
\raggedright
Here we can see the typical situation for the Arabian mate. White has no satisfactory defence to the threat of Rh2\#.\\[0.2cm]
After \textbf{4.~Rg2} there comes simply \textbf{4...Rd1+ 5.~Rg1 Rxg1\# 0-1}
\end{minipage}

\vspace{0.8cm}

The same mate occured in a game by the first world champion.

\vspace{0.6cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
\vspace{0pt}
\centering
\includegraphics[width=0.9\linewidth]{diagrams/1-7.png}\\
\vspace{0.1cm}
\textbf{Diagram 1-7} \\
\vspace{0.1cm}
\(\blacktriangledown\) {\small Black to move}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
\vspace{0pt}
\raggedright
\textbf{Reiner -- W.Steinitz}\\
\textit{Vienna 1860}\\[0.2cm]
\textbf{1...Qh4!!}\\
White is left without a defence after this spectacular move\\
\textbf{2.~Rg2}\\
After 2.~Rxh4 comes 2...Rg1\# while 2.~Kg2 loses to 2...Rxg4+ 3.~Kxf3 Qh3+ 4.~Ke2 d3+ 5.~Kd2 Rxf2\evalbb.\\
\textbf{2...Qxh2+!}\\
A deflecting sacrifice.\\
\textbf{3.~Rxh2 Rg1\#}
\end{minipage}

\vspace{0.8cm}
\needspace{4\baselineskip}
\subsection*{The queen-bishop battery}
\addcontentsline{toc}{subsection}{The queen-bishop battery}
If the queen is placed in front of a bishop on a diagonal (e.g. b1-h7), the defender needs to be doubly careful! The following simple example illustrates the strength of this battery.

\vspace{0.6cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
\vspace{0pt}
\centering
\includegraphics[width=0.9\linewidth]{diagrams/1-8.png}\\
\vspace{0.1cm}
\textbf{Diagram 1-8} \\
\vspace{0.1cm}
\(\blacktriangledown\) {\small Black to move}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
\vspace{0pt}
\raggedright
\textbf{J.Ros -- T.Torbjernsson}\\
\textit{Stockholm 1897}\\[0.2cm]
\textbf{1...e4\evalbb}\\
The knight is attacked and cannot move, in view of the mate on h2. However, White played on until the bitter end.\\
\textbf{2.~Nfd4?! Qh2\#}
\end{minipage}

\vspace{0.8cm}

The piece which is defending against the queen-bishop battery can also be eliminated or deflected.

\vspace{0.6cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
\vspace{0pt}
\centering
\includegraphics[width=0.9\linewidth]{diagrams/1-9.png}\\
\vspace{0.1cm}
\textbf{Diagram 1-9} \\
\vspace{0.1cm}
\(\blacktriangledown\) {\small Black to move}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
\vspace{0pt}
\raggedright
\textbf{M.Gerusel -- G.Sosonko}\\
\textit{Bad Lauterberg 1977}\\[0.2cm]
\textbf{1...Nxd4!}\\
Thanks to the queen-bishop battery, this simple move wins a piece!\\
\textbf{2.~exd4}\\
Our theme occurs in the variation 2.~Bxd4 Nd2! 3.~Qd1 (if 3.~Nxd2, then 3...Qxh2\#) 3...Nxf3+ 4.~Bxf3 Qxh2\#.\\
\textbf{2...Nxc3 3.~Rxc3 Rxe2 0-1}
\end{minipage}

\vspace{0.8cm}
\needspace{4\baselineskip}
\subsection*{The queen-rook battery}
\addcontentsline{toc}{subsection}{The queen-rook battery}
The queen + rook battery is of course no less dangerous than the one with queen + bishop.

\vspace{0.6cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
\vspace{0pt}
\centering
\includegraphics[width=0.9\linewidth]{diagrams/1-10.png}\\
\vspace{0.1cm}
\textbf{Diagram 1-10} \\
\vspace{0.1cm}
\(\triangle\) {\small White to move}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
\vspace{0pt}
\raggedright
\textbf{J.Cazenove -- Hull}\\
\textit{London 1818}\\[0.2cm]
\textbf{1.~Qh2}\\
Black has no defence against Qh8\#.\\
\textbf{1-0}
\end{minipage}

\vspace{0.8cm}

In the following position White carries out a standard attack.

\vspace{0.6cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
\vspace{0pt}
\centering
\includegraphics[width=0.9\linewidth]{diagrams/1-11.png}\\
\vspace{0.1cm}
\textbf{Diagram 1-11} \\
\vspace{0.1cm}
\(\triangle\) {\small White to move}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
\vspace{0pt}
\raggedright
\textbf{A.Yusupov -- J.Rubinetti}\\
\textit{Toluca Interzonal Tournament 1982}\\[0.2cm]
\textbf{1.~Bxg7!}\\
1.~Rxg7+ Kxg7 2.~Bxg7 is also good.\\
\textbf{1...Rxg7 2.~Rxg7+ Kxg7 3.~Rg1+ Kh8 4.~Qg4\evalww}\\
And Black cannot protect both the g7- and the g8- squares. (But not 4.~Qh6, because of 4...Rf7.)
\end{minipage}

\vspace{0.8cm}
\needspace{4\baselineskip}
\subsection*{Boden's mate}
\addcontentsline{toc}{subsection}{Boden's mate}
The queen and the bishop pair are responsible for this spectacular attack, typically against a queenside castled position.

\vspace{0.6cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
\vspace{0pt}
\centering
\includegraphics[width=0.9\linewidth]{diagrams/1-12.png}\\
\vspace{0.1cm}
\textbf{Diagram 1-12} \\
\vspace{0.1cm}
\(\blacktriangledown\) {\small Black to move}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
\vspace{0pt}
\raggedright
\textbf{Schulder -- S.Boden}\\
\textit{London 1860}\\[0.2cm]
\textbf{1...d5!\evalbb}\\
This move wins at least a piece, but White allowed his opponent to mate him.\\
\textbf{2.~Bxd5 Qxc3+!!}\\
The most important element of Boden's mate is the cooperation of the bishops. After the queen sacrifice, the second bishop also comes into the attack.\\
\textbf{3.~bxc3 Ba3\#}
\end{minipage}

\vspace{0.8cm}

Another example, from modern times.

\vspace{0.6cm}
\noindent
\begin{minipage}[t]{0.45\textwidth}
\vspace{0pt}
\centering
\includegraphics[width=0.9\linewidth]{diagrams/1-13.png}\\
\vspace{0.1cm}
\textbf{Diagram 1-13} \\
\vspace{0.1cm}
\(\triangle\) {\small White to move}
\end{minipage}
\hfill
\begin{minipage}[t]{0.5\textwidth}
\vspace{0pt}
\raggedright
\textbf{M.Chalupnik -- E.Solozhenkin}\\
\textit{Dreszer Open, Gdynia 1989}\\[0.2cm]
The white bishop on the f4-b8 diagonal is very dangerous. White uses Boden's idea in order to bring the queen into the attack.\\
\textbf{1.~Qa6!! Qc5}\\
The only way to protect the a-pawn. 1...bxa6?? 2.~Bxa6\# would be bad. Nor would 1...Ne5 2.~Rxd8+ Kxd8 (or 2...Qxd8 3.~Nxe5 bxa6 4.~Bxa6+ Kc7 5.~Nxf7+) be any better, due to 3.~Qa5+.\\
\textbf{2.~Na4! Qe3+}\\
2...Qf2 leads to Boden's mate: 3.~Qxc6+! bxc6 4.~Ba6\#.\\
\textbf{3.~Bxe3 bxa6 4.~Bxa6+ Kb8}\\
4...Kc7 5.~Bf4\evalww\\
\textbf{5.~Ne5 Kc7 6.~Nxf7!}\\
And Black resigned, on account of 6...Bxf7 7.~Bf4+ Ne5 8.~Bxe5+ Rd6 (8...Bd6 9.~Rxd6 Rxd6 10.~Rd1\evalww) 9.~Rxd6 Bxd6 10.~Bxg7\evalww.
\end{minipage}

\clearpage
\section*{Exercises}
\addcontentsline{toc}{section}{Exercises}

\newcommand{\exblock}[4]{%
\begin{minipage}[t]{0.48\textwidth}
\vspace{0pt}
\centering
\includegraphics[width=0.85\linewidth]{diagrams/ex1-#1.png}\\
\vspace{0.1cm}
\textbf{Ex. 1-#1 (#3)}\\
\vspace{0.1cm}
#4 {\small #2}
\end{minipage}%
}

\noindent
\exblock{1}{White to move}{\(\star\)}{\(\triangle\)}
\hfill
\exblock{2}{White to move}{\(\star\)}{\(\triangle\)}

\vspace{1.5cm}
\noindent
\exblock{3}{White to move}{\(\star\)}{\(\triangle\)}
\hfill
\exblock{4}{White to move}{\(\star\)}{\(\triangle\)}

\vspace{1.5cm}
\noindent
\exblock{5}{Black to move}{\(\star\)}{\(\blacktriangledown\)}
\hfill
\exblock{6}{White to move}{\(\star\)}{\(\triangle\)}

\clearpage

\noindent
\exblock{7}{White to move}{\(\star\)}{\(\triangle\)}
\hfill
\exblock{8}{White to move}{\(\star\)}{\(\triangle\)}

\vspace{1.5cm}
\noindent
\exblock{9}{White to move}{\(\star\)}{\(\triangle\)}
\hfill
\exblock{10}{Black to move}{\(\star\star\)}{\(\blacktriangledown\)}

\vspace{1.5cm}
\noindent
\exblock{11}{White to move}{\(\star\star\)}{\(\triangle\)}
\hfill
\exblock{12}{White to move}{\(\star\)}{\(\triangle\)}

\clearpage
\section*{Solutions}
\addcontentsline{toc}{section}{Solutions}

\begin{description}[leftmargin=1.5em, labelindent=0pt, itemindent=-1.5em]
    \item[Ex. 1-1 (p. 14):] Anastasia's mate. \textbf{1.~Ne7+!} (1.~Qxh7+? Kxh7 2.~Rh1+ Kg6! 3.~Ne7+ Kf6 4.~Nd5+\evaleq) \textbf{1...Kh8 2.~Qxh7+!! Kxh7 3.~Rh1\#} (1 point)
    \item[Ex. 1-2 (p. 14):] The queen + rook battery. \textbf{1.~Rh8+!! Kxh8 2.~Qg8\#} (1 point)
    \item[Ex. 1-3 (p. 14):] Boden's mate. \textbf{1.~Qxc6+!! bxc6 2.~Ba6\#} (1 point)
    \item[Ex. 1-4 (p. 14):] The Arabian mate. \textbf{1.~Qxf8+!!} Black resigned, in view of 1...Kxf8 2.~Re8+ Kg7 3.~Rg8\#. (1 point)
    \item[Ex. 1-5 (p. 14):] The queen + bishop battery. \textbf{1...Nh3+!} (1...Nxg2? 2.~Kxg2 Nh3+ 3.~Kh1 Qg1+? 4.~Rxg1 Nf2\# doesn't work because of 2.~Bxg2!+-) \textbf{2.~gxh3 Qg1\#} (or 2.~Kh1 Qxh2\#) (1 point)
    \item[Ex. 1-6 (p. 14):] Mate along open lines. \textbf{1.~Qxh6+!} (1.~Rxg7?? fails to 1...Qe1+) \textbf{1...gxh6} (1...Kg8 2.~Rxg7\#) \textbf{2.~Rxh6\#} (1 point)
    \item[Ex. 1-7 (p. 15):] The queen + rook battery. \textbf{1.~Rf8+! Qxf8 2.~Qxh7\#} (1 point)
    \item[Ex. 1-8 (p. 15):] Mate along open lines. \textbf{1.~Qxh6+!} (1.~Rxh6+?! is not so good, due to 1...Kg8.) \textbf{1...Kxh6} (Or 1...Kg8 2.~Rxg7\#.) \textbf{2.~Rxh6\#} (1 point)
    \item[Ex. 1-9 (p. 15):] The Arabian mate. \textbf{1.~Ng6+! hxg6?} (1...Kg7 is better, but after 2.~Nxf8+) \textbf{2.~Rh3\#} (1 point)
    \item[Ex. 1-10 (p. 15):] Anastasia's mate. \textbf{1...Ng3!! 2.~Qxd4} (If 2.~Qxh7, then 2...Nde2\#.) \textbf{2...Ne2+ 3.~Kh1 Qxh2+!! 4.~Kxh2 Rh8+} (2 points)
    \item[Ex. 1-11 (p. 15):] The queen + bishop battery. \textbf{1.~Nxd5! exd5 2.~Rxe7\evalww} (2 points)
    \item[Ex. 1-12 (p. 15):] Boden's mate. \textbf{1.~Rxc6+!! bxc6 2.~Ba6\#} (1 point)
\end{description}

\vspace{1cm}
\begin{center}
\textbf{Scoring} \\
\vspace{0.2cm}
\begin{tabular}{|l|c|}
\hline
Maximum number of points & 14 \\
\hline
Excellent & 12 points and above \\
\hline
Good & 10 points \\
\hline
Pass mark & 7 points \\
\hline
\end{tabular}
\\[0.2cm]
If you scored less than 7 points, we recommend that you read the chapter again and repeat the exercises which you got wrong.
\end{center}

\end{document}
'''

with codecs.open('Module 1 - Mating Motifs/module1.tex', 'w', 'utf-8') as f:
    f.write(tex)

print("Updated module1.tex with proper alignment and symbols")
