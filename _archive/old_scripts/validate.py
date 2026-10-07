import json
import chess
import chess.pgn
import io

def check_line(fen, move_sequence):
    board = chess.Board(fen)
    for move_str in move_sequence:
        try:
            move = board.parse_san(move_str)
            board.push(move)
        except Exception as e:
            return f"failed on move {move_str}: {e} (Board FEN: {board.fen()})"
    return "ok"

with open('diagrams.json', 'r') as f:
    data = json.load(f)

for diag, info in data.items():
    print(f"--- {diag} ---")
    for line in info['lines']:
        res = check_line(info['fen'], line)
        if res != "ok":
            print(f"Line {line} -> {res}")
