import csv
import random
import chess
import json
import argparse
import os

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--db', default='resources/database/lichess_db_puzzle.csv')
    parser.add_argument('--out', default='chapters/yusupov_fundamentals_1/Chapter15_Combinations/lichess_exercises.json')
    parser.add_argument('--seed', type=int, default=1501)
    args = parser.parse_args()

    csv.field_size_limit(2147483647)

    # 4 buckets of 6 puzzles matching the 4 pages of 6 exercises
    buckets = [
        (500, 1100, 6, r'\(\star\)'),
        (1100, 1700, 6, r'\(\star\star\)'),
        (1700, 2200, 6, r'\(\star\star\star\)'),
        (2200, 3200, 6, r'\(\star\star\star\)')
    ]

    bucket_pools = [[] for _ in buckets]

    print(f"Reading {args.db} for sacrifice / combination theme...")
    with open(args.db, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        for row in reader:
            if len(row) < 8 or row[0] == 'PuzzleId':
                continue

            puzzle_id, fen, moves, rating, dev, pop, plays, themes = row[:8]
            try:
                rating = int(rating)
            except:
                continue

            puzzle_themes = set(themes.split())
            if 'sacrifice' in puzzle_themes and ('crushing' in puzzle_themes or 'mate' in puzzle_themes or 'advantage' in puzzle_themes):
                for b_idx, (low, high, count, stars) in enumerate(buckets):
                    if low <= rating < high:
                        if len(bucket_pools[b_idx]) < 150:
                            bucket_pools[b_idx].append((puzzle_id, fen, moves, rating, sorted(puzzle_themes), stars))
                        break

            if all(len(pool) >= 50 for pool in bucket_pools):
                break

    selected = []
    random.seed(args.seed)
    for b_idx, (low, high, count, stars) in enumerate(buckets):
        sample = random.sample(bucket_pools[b_idx], count)
        sample.sort(key=lambda x: x[3])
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
            'themes': ' '.join(p[4]),
            'rating': p[3],
            'stars': p[5],
            'caption': ''
        })

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, 'w', encoding='utf-8') as f:
        json.dump(final_puzzles, f, indent=2)

    print(f"Successfully extracted {len(final_puzzles)} sacrifice/combination puzzles to {args.out}")

if __name__ == '__main__':
    main()
