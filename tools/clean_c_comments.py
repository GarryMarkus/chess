import re

with open('tools/pgn_lakdawala_london_system_ch01.py', 'r', encoding='utf-8') as f:
    text = f.read()

text = text.replace("8.Qb1!", "Qb1!")
text = text.replace("15.b4!", "b4!")
text = text.replace("""Against 6...Be7 and 7...O-O, White uncorks the hyper-aggressive 8.h4!? flank thrust. When Black naively jumps into 8...Ng4?, White punishes him with 9.Bxh7+! and the brilliant 13.Rh6+! rook sacrifice.""",
                    """Against solid ...Be7 and castling kingside, White uncorks the hyper-aggressive h4!? flank thrust. When Black naively jumps into ...Ng4?, White punishes him with the thematic sacrifice Bxh7+! and the brilliant rook sacrifice Rh6+!.""")
text = text.replace("""7...b6, White seizes e5 with 8.Ne5 and answers the trade with 10.c4!?. White then launches the central avalanche with e3-e4 and f2-f4, culminating in the crushing 17.e6! breakthrough.""",
                    """the fianchetto ...b6, White seizes e5 with Ne5 and answers the trade with c4!?. White then launches the central avalanche with e3-e4 and f2-f4, culminating in the crushing breakthrough e6!.""")
text = text.replace("""7...Nh5!? and castling queenside. White calmly retreats 8.Bg3, absorbs the trade with 9.hxg3, and detonates the queenside with 13.dxc5!, 14.b4!, and the brilliant temporary piece sacrifice 20.b6!.""",
                    """...Nh5!? and castling queenside. White calmly retreats Bg3, absorbs the trade with hxg3, and detonates the queenside with dxc5!, b4!, and the brilliant temporary piece sacrifice b6!.""")
text = text.replace("""3...e6 and 4...Be7 move orders. White transposes smoothly into a Queen's Gambit Declined, Bf4 variation with 5.c4!, punishes Black's early 8...Qe7? with 9.Rd1! and 10.Bg5!, and secures overwhelming central dominance.""",
                    """...e6 and ...Be7 move orders. White transposes smoothly into a Queen's Gambit Declined, Bf4 variation with c4!, punishes Black's early ...Qe7? with Rd1! and Bg5!, and secures overwhelming central dominance.""")

with open('tools/pgn_lakdawala_london_system_ch01.py', 'w', encoding='utf-8') as f:
    f.write(text)

print("Updated c6, c8, c9, c10, c11 successfully.")
