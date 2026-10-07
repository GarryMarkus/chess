import json

with open('diagrams.json', 'r') as f:
    fens = json.load(f)

# Fix 1-2
# Old: r2r2k1/pb6/1p2pQ2/n1qP4/2P5/8/P4PPP/2R1R1K1 w - - 0 1
# New: row 6 f6 is Black Queen (q), row 5 c5 is White Queen (Q), row 1 Rooks on d1,e1 (3RR1K1)
fens['1-2']['fen'] = 'r2r2k1/pb6/1p2pq2/n1QP4/2P5/8/P4PPP/3RR1K1 w - - 0 1'

# Fix 1-3
# Old: 1q3rBk/Q5pp/8/3P4/1r3n2/R3N3/2B2PPP/5RK1 b - - 0 1
# New: g8 is Black Bishop (b)
fens['1-3']['fen'] = '1q3rbk/Q5pp/8/3P4/1r3n2/R3N3/2B2PPP/5RK1 b - - 0 1'

# Fix 1-4
# Old: 6k1/p4p1p/3p1p2/2p1r3/2Pn1qN1/P6P/1P1Q1PP1/2R1R1K1 b - - 0 1
# New: e4 is Black Rook (r)
fens['1-4']['fen'] = '6k1/p4p1p/3p1p2/2p1r3/2PnrqN1/P6P/1P1Q1PP1/2R1R1K1 b - - 0 1'

# Fix 1-5
# Old: 6k1/5pp1/8/5P2/R6p/1P3N1P/4nrPK/6R1 b - - 0 1
# New: d2 is Black Rook (r)
fens['1-5']['fen'] = '6k1/5pp1/8/5P2/R6p/1P3N1P/3rnrPK/6R1 b - - 0 1'

# Fix 1-8
# Old: r4rk1/pp3ppp/p1qpnn2/4p3/1P6/1BP1N2P/PBN2PP1/R2Q1RK1 b - - 0 1
# New: (detailed recount)
# Row 8: r4rk1
# Row 7: 1pb2ppp (a7=empty, b7=p, c7=b, f7=p, g7=p, h7=p)
# Row 6: p2qbnn1 (a6=p, d6=q, e6=b, f6=n, g6=n)
# Row 5: 3pp3 (d5=p, e5=p)
# Row 4: 1P6 (b4=P)
# Row 3: 1BP2N1P (b3=B, c3=P, f3=N, h3=P)
# Row 2: PBN2PP1 (a2=P, b2=B, c2=N, f2=P, g2=P)
# Row 1: R2Q1RK1 (a1=R, d1=Q, f1=R, g1=K)
fens['1-8']['fen'] = 'r4rk1/1pb2ppp/p2qbnn1/3pp3/1P6/1BP2N1P/PBN2PP1/R2Q1RK1 b - - 0 1'

with open('diagrams.json', 'w') as f:
    json.dump(fens, f, indent=4)
print("Updated diagrams.json")
