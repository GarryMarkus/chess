import csv
import random
import chess
import json
import os

def extract_puzzles(db_path, out_path, filter_fn, seed=1901):
    csv.field_size_limit(2147483647)

    # 4 buckets of 6 puzzles (24 total) matching 4 pages of 6 diagrams
    buckets = [
        (500, 1100, 6, r'\(\star\)'),
        (1100, 1650, 6, r'\(\star\star\)'),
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

            if all(len(pool) >= 50 for pool in bucket_pools):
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

    # Ch 19: Combinations Involving Promotion
    ch19_out = 'chapters/yusupov_fundamentals_1/Chapter19_Combinations_involving_promotion/lichess_exercises.json'
    def filter_ch19(themes):
        return any(t in themes for t in ['promotion', 'underPromotion', 'advancedPawn'])

    print("Extracting Chapter 19 Lichess puzzles...")
    extract_puzzles(db_path, ch19_out, filter_ch19, seed=1901)

    # Ch 20: Weak Points
    ch20_out = 'chapters/yusupov_fundamentals_1/Chapter20_Weak_points/lichess_exercises.json'
    def filter_ch20(themes):
        return any(t in themes for t in ['hangingPiece', 'weakSquare', 'trappedPiece', 'pin'])

    print("Extracting Chapter 20 Lichess puzzles...")
    extract_puzzles(db_path, ch20_out, filter_ch20, seed=2001)

if __name__ == '__main__':
    main()
