import json
import chess

with open('diagrams.json', 'r') as f:
    data = json.load(f)

errors = []
for diag, info in data.items():
    for line in info['lines']:
        board = chess.Board(info['fen'])
        for move_str in line:
            try:
                # The move might be checking/mating, ensure it parses
                move = board.parse_san(move_str)
                board.push(move)
            except Exception as e:
                errors.append(f"Diagram {diag} line {line} move {move_str} error: {e}")
                break

if not errors:
    print("ALL FENS AND MOVES VALIDATED SUCCESSFULLY!")
else:
    for e in errors:
        print(e)
