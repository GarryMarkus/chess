import re

with open('tools/pgn_lakdawala_london_system_ch01.py', 'r', encoding='utf-8') as f:
    text = f.read()

# Replace any move with move numbers in root comments
subs = [
    ("CHAPTER 01: 1...d5 WITH AN EARLY ...e6", "CHAPTER 01: 1 d5 WITH AN EARLY e6"),
    ("THE CAVEMAN 8.h4!? ATTACK", "THE CAVEMAN FLANK ATTACK (h4!?)"),
    ("COUNTERING 7...Nh5", "COUNTERING THE Nh5 SORTIE"),
    ("10...f5?", "...f5?"),
    ("8...Qe7 setup and plays 9...Nd7?!", "...Qe7 setup and plays ...Nd7?!"),
    ("10.Nxd7!, 11.Bxd6!, 12.dxc5!, and the legendary 13.Bxh7+!!", "Nxd7!, Bxd6!, dxc5!, and the legendary Bxh7+!!"),
    ("6...Be7 and 7...Qb6", "...Be7 and ...Qb6"),
    ("8.Qb1!, clamps the queenside with 15.b4!", "Qb1!, clamps the queenside with b4!"),
    ("7...b6 queenside fianchetto", "...b6 queenside fianchetto"),
    ("21.Bxg6! sacrifice", "Bxg6! sacrifice"),
    ("6...Be7 and 7...O-O, White uncorks the hyper-aggressive 8.h4!? flank thrust. When Black naively jumps into 8...Ng4?, White punishes him with 9.Bxh7+! and the brilliant 13.Rh6+!",
     "...Be7 and castling kingside, White uncorks the hyper-aggressive h4!? flank thrust. When Black naively jumps into ...Ng4?, White punishes him with the thematic sacrifice Bxh7+! and the brilliant rook sacrifice Rh6+!"),
    ("plays 7...b6, White seizes e5 with 8.Ne5 and answers the trade with 10.c4!?. White then launches the central avalanche with e3-e4 and f2-f4, culminating in the crushing 17.e6!",
     "plays the fianchetto ...b6, White seizes e5 with Ne5 and answers the trade with c4!?. White then launches the central avalanche with e3-e4 and f2-f4, culminating in the crushing breakthrough e6!"),
    ("7...Nh5!? and castling queenside. White calmly retreats 8.Bg3, absorbs the trade with 9.hxg3, and detonates the queenside with 13.dxc5!, 14.b4!, and the brilliant temporary piece sacrifice 20.b6!",
     "...Nh5!? and castling queenside. White calmly retreats Bg3, absorbs the trade with hxg3, and detonates the queenside with dxc5!, b4!, and the brilliant temporary piece sacrifice b6!"),
    ("3...e6 and 4...Be7 move orders. White transposes smoothly into a Queen's Gambit Declined, Bf4 variation with 5.c4!, punishes Black's early 8...Qe7? with 9.Rd1! and 10.Bg5!",
     "...e6 and ...Be7 move orders. White transposes smoothly into a Queen's Gambit Declined, Bf4 variation with c4!, punishes Black's early ...Qe7? with Rd1! and Bg5!")
]

for old, new in subs:
    text = text.replace(old, new)

with open('tools/pgn_lakdawala_london_system_ch01.py', 'w', encoding='utf-8') as f:
    f.write(text)

print("Applied replacements.")
