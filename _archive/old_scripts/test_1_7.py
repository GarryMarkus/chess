import chess
fen = "r2q2rk/ppp4p/2p5/2b2Q2/3pPPR1/1P3n2/PP3P1P/R1N4K b - - 0 1"

board = chess.Board(fen)
b = board.copy()
b.push_san("Qh4")
b.push_san("Kg2")
b.push_san("Rxg4+")
b.push_san("Kxf3")
b.push_san("Qh3+")
b.push_san("Ke2")
b.push_san("d3+")
b.push_san("Kd2")
print('Legal moves:', [b.san(m) for m in b.legal_moves])
