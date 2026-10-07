with open("scratch/build_c2_tex_with_moves.py", "r", encoding="utf-8") as f:
    text = f.read()

sols = r'''\subsection*{Book Exercises}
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
'''

text = text.replace(r'\addcontentsline{toc}{section}{Solutions}', r'\addcontentsline{toc}{section}{Solutions}' + '\n' + sols)

with open("scratch/build_c2_tex_with_moves.py", "w", encoding="utf-8") as f:
    f.write(text)
