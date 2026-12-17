import json
import chess

puzzles = json.load(open('chapters/lakdawala_london_system/Chapter01_1_d5_with_early_e6/lichess_exercises.json'))
for i, p in enumerate(puzzles, 1):
    cur_b = chess.Board(p['fen'])
    moves_formatted = []
    move_num = 1
    for u in p['solution'].split():
        m = chess.Move.from_uci(u)
        s = cur_b.san(m)
        if cur_b.turn == chess.WHITE:
            moves_formatted.append(f"\\textbf{{{move_num}.~{s}}}")
        else:
            if move_num == 1:
                moves_formatted.append(f"\\textbf{{1...{s}}}")
            else:
                moves_formatted.append(f"\\textbf{{{s}}}")
            move_num += 1
        cur_b.push(m)
    r = p['rating']
    line = f"  \\item[Ex. L-{i} ({r}):] " + " ".join(moves_formatted)
    print(line)
