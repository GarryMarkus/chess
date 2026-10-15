import csv
import random
import chess
import json
import argparse
import os
from render_boards import create_board

def uci_to_san_line(fen, uci_moves):
    board = chess.Board(fen)
    parts = []
    move_num = 1
    is_black_start = (board.turn == chess.BLACK)
    for idx, uci in enumerate(uci_moves):
        move = chess.Move.from_uci(uci)
        san = board.san(move).replace('#', r'\#')
        if board.turn == chess.WHITE:
            parts.append(f"\\textbf{{{move_num}.~{san}}}")
        else:
            if idx == 0 and is_black_start:
                parts.append(f"\\textbf{{1...{san}}}")
            else:
                parts.append(f"\\textbf{{{san}}}")
            move_num += 1
        board.push(move)
    return " ".join(parts)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--db', default='resources/database/lichess_db_puzzle.csv')
    parser.add_argument('--out', default='chapters/yusupov_fundamentals_1/Chapter08_Centralizing_the_pieces/lichess_exercises.json')
    parser.add_argument('--config', default='templates/config.json')
    args = parser.parse_args()

    csv.field_size_limit(2147483647)

    # 4 buckets of 6 puzzles matching the 4 pages of 6 exercises
    buckets = [
        (600, 1100, 6, r'\(\star\)'),
        (1100, 1600, 6, r'\(\star\star\)'),
        (1600, 2100, 6, r'\(\star\star\star\)'),
        (2100, 2800, 6, r'\(\star\star\star\)')
    ]

    central_squares = {'d4', 'd5', 'e4', 'e5', 'c4', 'c5', 'f4', 'f5'}
    bucket_pools = [[] for _ in buckets]

    with open(args.db, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        for row in reader:
            if len(row) < 8 or row[0] == 'PuzzleId':
                continue

            puzzle_id, fen, moves, rating, dev, pop, plays, themes = row[:8]
            try:
                rating = int(rating)
                pop = int(pop)
            except:
                continue

            if pop < 85:
                continue

            move_list = moves.split()
            if len(move_list) < 2:
                continue

            player_move = move_list[1]
            dest_sq = player_move[2:4]
            if dest_sq in central_squares:
                for b_idx, (low, high, count, stars) in enumerate(buckets):
                    if low <= rating < high:
                        if len(bucket_pools[b_idx]) < 120:
                            bucket_pools[b_idx].append((puzzle_id, fen, moves, rating, sorted(themes.split()), stars))
                        break

            if all(len(pool) >= 80 for pool in bucket_pools):
                break

    selected = []
    random.seed(8)
    for b_idx, (low, high, count, stars) in enumerate(buckets):
        sample = random.sample(bucket_pools[b_idx], count)
        sample.sort(key=lambda x: x[3])  # sort within bucket
        selected.extend(sample)

    final_puzzles = []
    for p in selected:
        board = chess.Board(p[1])
        first_move = chess.Move.from_uci(p[2].split()[0])
        board.push(first_move)
        solution_uci = p[2].split()[1:]
        puzzle_fen = board.fen()
        to_move = 'White' if board.turn == chess.WHITE else 'Black'

        final_puzzles.append({
            'id': p[0],
            'fen': puzzle_fen,
            'to_move': to_move,
            'solution': ' '.join(solution_uci),
            'solution_san': uci_to_san_line(puzzle_fen, solution_uci),
            'themes': ' '.join(p[4]),
            'rating': p[3],
            'stars': p[5],
            'caption': ''
        })

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, 'w', encoding='utf-8') as f:
        json.dump(final_puzzles, f, indent=2)

    print(f"Extracted {len(final_puzzles)} centralizing puzzles to {args.out}:")
    for idx, p in enumerate(final_puzzles, 1):
        print(f"  {idx:2d}. [{p['id']}] Rating {p['rating']} ({p['stars']}) - To move: {p['to_move']}")

    # Render lichess boards
    with open(args.config, 'r') as f:
        config = json.load(f)

    out_dir = os.path.join(os.path.dirname(args.out), 'build', 'diagrams')
    os.makedirs(out_dir, exist_ok=True)
    for idx, p in enumerate(final_puzzles, 1):
        board_path = os.path.join(out_dir, f'lic-{idx}.png')
        create_board(p['fen'], board_path, config)
    print(f"Rendered {len(final_puzzles)} Lichess boards into {out_dir}")

if __name__ == '__main__':
    main()
