import json
import chess

with open('diagrams.json', 'r') as f:
    data = json.load(f)

# Fix Diagram 1-2: swapped Queens
data["1-2"]["fen"] = "r2r2k1/pb6/1p2pQ2/n1qP4/2P5/8/P4PPP/2R1R1K1 w - - 0 1"

# Fix Diagram 1-3: White Bishop on g8 instead of Black
data["1-3"]["fen"] = "1q3rBk/Q5pp/8/3P4/1r3n2/R3N3/2B2PPP/5RK1 b - - 0 1"

# Fix Diagram ex1-8: Black Queen on d5 instead of e5
data["ex1-8"]["fen"] = "3rr2k/p4pb1/5R1p/1p1q4/3p4/2P3R1/PP1Q2PP/7K w - - 0 1"

with open('diagrams.json', 'w') as f:
    json.dump(data, f, indent=4)
