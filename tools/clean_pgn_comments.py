with open('tools/pgn_lakdawala_london_system_ch01.py', 'r', encoding='utf-8') as f:
    text = f.read()

replacements = [
    # Round 1.01
    ("deals with Black's most common stance against the London System: 1...d5 followed by an early ...e6.",
     "deals with Black's most common stance against the London System: responding with ...d5 followed by an early ...e6."),
    ("1. Bishop to d6:", "1) Bishop to d6:"),
    ("2. Bishop to e7:", "2) Bishop to e7:"),
    
    # Round 1.03
    ("the reckless 10...f5?, permanently weakening",
     "the reckless pawn thrust ...f5?, permanently weakening"),
     
    # Round 1.04
    ("When Black counters with 6...Bd6 and prepares ...e5 with 8...Re8,",
     "When Black counters with early ...Bd6 and prepares ...e5 with ...Re8,"),
    ("preferred move order over 2.Nf3, avoiding early",
     "preferred move order over Nf3 on move 2, avoiding early"),
     
    # Round 1.05
    ("adopts the 8...Qe7 setup and plays 9...Nd7?!, White uncorks four consecutive brilliant moves: 10.Nxd7!, 11.Bxd6!, 12.dxc5!, and the legendary 13.Bxh7+!! Greek Gift sacrifice!",
     "adopts the ...Qe7 setup and plays ...Nd7?!, White uncorks four consecutive brilliant moves: Nxd7!, Bxd6!, dxc5!, and the legendary Greek Gift sacrifice Bxh7+!!"),
     
    # Round 1.06
    ("Against 6...Be7 and 7...Qb6, Larsen avoids tactical panic, meets ...Qb6 with 8.Qb1!, clamps the queenside with 15.b4!,",
     "Against ...Be7 and ...Qb6, Larsen avoids tactical panic, meets ...Qb6 with the subtle retreat Qb1!, clamps the queenside with b4!,"),
    ("Black chooses the classical 6...Be7 setup.",
     "Black chooses the classical solid ...Be7 setup."),
     
    # Round 1.07
    ("dismantle Black's 7...b6 queenside fianchetto.",
     "dismantle Black's queenside fianchetto with ...b6."),
    ("uncorks the devastating 21.Bxg6! sacrifice.",
     "uncorks the devastating piece sacrifice Bxg6!."),
     
    # Round 1.08
    ("Against 6...Be7 and 7...O-O, White uncorks the hyper-aggressive 8.h4!? flank thrust. When Black naively jumps into 8...Ng4?, White punishes him with 9.Bxh7+! and the brilliant 13.Rh6+! rook sacrifice.",
     "Against solid ...Be7 and castling kingside, White uncorks the hyper-aggressive h4!? flank thrust. When Black naively jumps into ...Ng4?, White punishes him with the thematic sacrifice Bxh7+! and the brilliant rook sacrifice Rh6+!."),
     
    # Round 1.09
    ("When Black plays 7...b6, White seizes e5 with 8.Ne5 and answers the trade with 10.c4!?. White then launches the central avalanche with e3-e4 and f2-f4, culminating in the crushing 17.e6! breakthrough.",
     "When Black plays the fianchetto ...b6, White seizes e5 with the knight outpost Ne5 and answers the trade with c4!?. White then launches the central avalanche with e3-e4 and f2-f4, culminating in the crushing breakthrough e6!."),
     
    # Round 1.10
    ("Black attempts to punish White's bishop with 7...Nh5!? and castling queenside. White calmly retreats 8.Bg3, absorbs the trade with 9.hxg3, and detonates the queenside with 13.dxc5!, 14.b4!, and the brilliant temporary piece sacrifice 20.b6!.",
     "Black attempts to punish White's bishop with the foray ...Nh5!? and castling queenside. White calmly retreats Bg3, absorbs the trade with hxg3, and detonates the queenside with dxc5!, b4!, and the brilliant temporary piece sacrifice b6!."),
    ("hunts the London bishop with 7...Nh5!?.",
     "hunts the London bishop with the kingside sortie ...Nh5!?."),
     
    # Round 1.11
    ("using 3...e6 and 4...Be7 move orders. White transposes smoothly into a Queen's Gambit Declined, Bf4 variation with 5.c4!, punishes Black's early 8...Qe7? with 9.Rd1! and 10.Bg5!,",
     "using ...e6 and ...Be7 move orders. White transposes smoothly into a Queen's Gambit Declined, Bf4 variation with c4!, punishes Black's early ...Qe7? with Rd1! and Bg5!,")
]

for old, new in replacements:
    if old in text:
        text = text.replace(old, new)
    else:
        print(f"WARNING: could not find: {old[:40]}...")

with open('tools/pgn_lakdawala_london_system_ch01.py', 'w', encoding='utf-8') as f:
    f.write(text)

print("Comments cleaned.")
