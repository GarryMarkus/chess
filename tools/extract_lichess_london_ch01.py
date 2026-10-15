import csv
import random
import chess
import json
import argparse
import os

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--db', default='resources/database/lichess_db_puzzle.csv')
    parser.add_argument('--out', default='chapters/lakdawala_london_system/Chapter01_1_d5_with_early_e6/lichess_exercises.json')
    parser.add_argument('--count', type=int, default=24)
    parser.add_argument('--seed', type=int, default=101)
    args = parser.parse_args()
    
    csv.field_size_limit(2147483647)
    
    # 6 rating brackets: 4 puzzles each
    buckets = {
        0: (600, 1000, []),
        1: (1000, 1400, []),
        2: (1400, 1750, []),
        3: (1750, 2050, []),
        4: (2050, 2350, []),
        5: (2350, 2700, [])
    }
    
    target_themes = {
        'kingsideAttack', 'sacrifice', 'pin', 'fork', 'attraction',
        'deflection', 'clearance', 'discoveredAttack', 'doubleCheck'
    }
    
    print(f"Reading {args.db}...")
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
            # Motifs matching London System attacking ideas
            if puzzle_themes.intersection(target_themes):
                if 'crushing' in puzzle_themes or 'mate' in puzzle_themes or 'mateIn2' in puzzle_themes or 'mateIn3' in puzzle_themes:
                    for b_id, (low, high, arr) in buckets.items():
                        if low <= rating < high:
                            if len(arr) < 150:
                                arr.append((puzzle_id, fen, moves, rating, list(puzzle_themes)))
                            break
                                
            if all(len(b[2]) >= 30 for b in buckets.values()):
                break

    print("Bucket counts:", {b_id: len(b[2]) for b_id, b in buckets.items()})
    
    selected = []
    random.seed(args.seed)
    puzzles_per_bucket = args.count // len(buckets)
    
    for b_id, (low, high, arr) in buckets.items():
        if len(arr) >= puzzles_per_bucket:
            selected.extend(random.sample(arr, puzzles_per_bucket))
        else:
            selected.extend(arr)
            
    # Sort strictly by rating ascending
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
            "id": p[0],
            "fen": board.fen(),
            "to_move": to_move,
            "solution": " ".join(solution),
            "themes": " ".join(p[4]),
            "rating": rating,
            "stars": stars,
            "caption": ""
        })
        
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, 'w', encoding='utf-8') as f:
        json.dump(final_puzzles, f, indent=2)
        
    print(f"Successfully wrote {len(final_puzzles)} puzzles to {args.out}")

if __name__ == '__main__':
    main()
