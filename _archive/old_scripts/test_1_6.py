import chess

fen = "6k1/5pp1/8/5P2/R6p/1P3n1P/3r4/6RK w - - 0 4"
board = chess.Board(fen)
print('Initial:', board.fen())
try:
    board.push_san("Rg2")
    board.push_san("Rd1+")
    board.push_san("Rg1")
    board.push_san("Rxg1#")
    print('Moves valid!')
except Exception as e:
    print('Error:', e)
