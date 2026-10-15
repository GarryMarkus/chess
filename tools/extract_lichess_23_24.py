import csv
import random
import chess
import json
import os

def extract_puzzles(db_path, out_path, filter_fn, seed=2301):
    csv.field_size_limit(2147483647)

    # 4 buckets of 6 puzzles (24 total) matching 4 pages of 6 diagrams
    buckets = [
        (500, 1200, 6, r'\(\star\)'),
        (1200, 1650, 6, r'\(\star\star\)'),
        (1650, 2100, 6, r'\(\star\star\star\)'),
        (2100, 3200, 6, r'\(\star\star\star\)')
    ]

    bucket_pools = [[] for _ in buckets]

    with open(db_path, 'r', encoding='utf-8') as f:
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
            if filter_fn(puzzle_themes):
                for b_idx, (low, high, count, stars) in enumerate(buckets):
                    if low <= rating < high:
                        if len(bucket_pools[b_idx]) < 150:
                            bucket_pools[b_idx].append((puzzle_id, fen, moves, rating, sorted(puzzle_themes), stars))
                        break

            if all(len(pool) >= 40 for pool in bucket_pools):
                break

    selected = []
    random.seed(seed)
    for b_idx, (low, high, count, stars) in enumerate(buckets):
        sample = random.sample(bucket_pools[b_idx], count)
        sample.sort(key=lambda x: x[3])
        selected.extend(sample)

    final_puzzles = []
    for p in selected:
        board = chess.Board(p[1])
        first_move = chess.Move.from_uci(p[2].split()[0])
        board.push(first_move)

        to_move = 'White' if board.turn == chess.WHITE else 'Black'
        sol = " ".join(p[2].split()[1:])

        final_puzzles.append({
            'id': p[0],
            'fen': board.fen(),
            'solution': sol,
            'rating': p[3],
            'stars': p[5],
            'themes': p[4],
            'to_move': to_move
        })

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, 'w', encoding='utf-8') as f:
        json.dump(final_puzzles, f, indent=2)
    print(f"Extracted {len(final_puzzles)} puzzles to {out_path}")

def main():
    db_path = 'resources/database/lichess_db_puzzle.csv'

    # Ch 23: Smothered Mate (smotheredMate)
    ch23_out = 'chapters/yusupov_fundamentals_1/Chapter23_Smothered_mate/lichess_exercises.json'
    def filter_ch23(themes):
        return 'smotheredMate' in themes

    print("Extracting Chapter 23 Lichess puzzles...")
    extract_puzzles(db_path, ch23_out, filter_ch23, seed=2301)

    # Ch 24: Gambits (opening + attackingF2F7 or kingsideAttack or sacrifice)
    ch24_out = 'chapters/yusupov_fundamentals_1/Chapter24_Gambits/lichess_exercises.json'
    def filter_ch24(themes):
        return 'opening' in themes and any(t in themes for t in ['attackingF2F7', 'sacrifice', 'kingsideAttack'])

    print("Extracting Chapter 24 Lichess puzzles...")
    extract_puzzles(db_path, ch24_out, filter_ch24, seed=2401)

if __name__ == '__main__':
    main()
