import csv
import random
import chess
import json
import argparse
import os

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--db', default=r'D:\Projects\The-Chess-Lifestyle-Course-Modules\puzzle database\lichess_db_puzzle.csv')
    parser.add_argument('--out', default='chapters/yusupov_boost_1/Chapter03_Back_rank_combinations/lichess_exercises.json')
    parser.add_argument('--count', type=int, default=24)
    args = parser.parse_args()
    
    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    csv.field_size_limit(2147483647)
    
    buckets = {
        0: (500, 900, []),
        1: (900, 1300, []),
        2: (1300, 1700, []),
        3: (1700, 2100, []),
        4: (2100, 2500, []),
        5: (2500, 4000, [])
    }
    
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
            if 'backRankMate' in puzzle_themes:
                for b_id, (low, high, arr) in buckets.items():
                    if low <= rating < high:
                        if len(arr) < 150:
                            arr.append((puzzle_id, fen, moves, rating, list(puzzle_themes)))
                        break
                        
            if all(len(b[2]) >= 30 for b in buckets.values()):
                break

    selected = []
    random.seed(3333)
    puzzles_per_bucket = args.count // len(buckets)
    
    for b_id, (low, high, arr) in buckets.items():
        if len(arr) >= puzzles_per_bucket:
            selected.extend(random.sample(arr, puzzles_per_bucket))
        else:
            selected.extend(arr)
            
    selected.sort(key=lambda x: x[3])
    
    final_puzzles = []
    for p in selected:
        board = chess.Board(p[1])
        first_move = chess.Move.from_uci(p[2].split()[0])
        board.push(first_move)
        solution = p[2].split()[1:]
        to_move = 'White' if board.turn == chess.WHITE else 'Black'
        
        rating = p[3]
        if rating < 1100:
            stars = r'\(\star\)'
        elif rating < 1700:
            stars = r'\(\star\star\)'
        else:
            stars = r'\(\star\star\star\)'
        
        final_puzzles.append({
            'id': p[0],
            'fen': board.fen(),
            'to_move': to_move,
            'solution': ' '.join(solution),
            'themes': ' '.join(p[4]),
            'rating': rating,
            'stars': stars,
            'caption': ''
        })
        
    with open(args.out, 'w', encoding='utf-8') as f:
        json.dump(final_puzzles[:args.count], f, indent=2)
        
    print(f"Extracted {len(final_puzzles[:args.count])} puzzles to {args.out}")

if __name__ == '__main__':
    main()
