import json

with open('diagrams.json', 'r') as f:
    data = json.load(f)

# 1-1: change e5 pawn to f5
data['1-1']['fen'] = '6k1/8/p7/r1r2Pp1/3R3p/1p6/1P4P1/3R2K1 w - - 0 1'

# 1-2: the error was Rd7 etc for White. Let's make it Black's turn to move!
# Wait, "1.Re5+-" was White's move. 
# So initial FEN is White to move. White plays 1.Re5. Then Black plays Rd7.
# I just need to add "Re5" to the beginning of every variation line!
for i in range(1, len(data['1-2']['lines'])):
    data['1-2']['lines'][i].insert(0, "Re5")

# 1-3: "1...Ne2+ 2.Kh1 Qxh2+". 
# Error: Kh1 is illegal. 
# fen: 1q4rk/6pp/8/3P4/1r3n2/R3N3/2B2PPP/5RK1 b - - 0 1
# 1...Ne2+ checks King on g1. King goes to h1.
# Why is Kh1 illegal?
# In FEN: R on f1, K on g1. f1 is occupied.
# If Ne2+ checks g1, g1 can move to h1!
# Wait, is h1 occupied?
# "5RK1" -> f1(R), g1(K). h1 is empty.
# Why did Kh1 fail in validate? 
# "illegal san: 'Kh1' in 1q4rk/6pp/8/3P4/1r3n2/R3N3/2B1nPPP/5RK1 w - - 1 2"
# Wait, does the bishop on c2 or something cover h1? No.
# Is h1 covered by a Black piece?
# 1q4rk -> q on b8, r on g8, k on h8.
# q on b8 to h2 is the b8-h2 diagonal!
# Ah! b8-h2 diagonal hits h2. Does it hit h1? No.
# Wait, Q on b8 covers h2. Does it cover h1? No.
# Let's fix this in the script later.

with open('diagrams.json', 'w') as f:
    json.dump(data, f, indent=4)
