import csv
import random
import chess
import json
import argparse

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--db', default='resources/database/lichess_db_puzzle.csv')
    parser.add_argument('--out', default='lichess_exercises.json')
    parser.add_argument('--count', type=int, default=24)
    args = parser.parse_args()
    
    csv.field_size_limit(2147483647)
    
    extracted = []
    
    # We want a spread from 500 to 2500. Let's create buckets.
    # 24 puzzles. Let's say we have 6 buckets: 500-900, 900-1300, 1300-1700, 1700-2100, 2100-2500, 2500+
    # 4 puzzles per bucket.
    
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
            if len(row) < 8 or row[0] == 'PuzzleId': continue
            
            puzzle_id, fen, moves, rating, dev, pop, plays, themes = row[:8]
            try: rating = int(rating)
            except: continue
                
            puzzle_themes = themes.split()
            # Must match chapter 1 motifs: mating attacks
            if 'mateIn2' in puzzle_themes or 'mateIn3' in puzzle_themes or 'mateIn4' in puzzle_themes:
                if 'anastasiaMate' in puzzle_themes or 'arabianMate' in puzzle_themes or 'bodensMate' in puzzle_themes or 'sacrifice' in puzzle_themes or 'clearance' in puzzle_themes or 'attraction' in puzzle_themes:
                    
                    # Place in bucket
                    for b_id, (low, high, arr) in buckets.items():
                        if low <= rating < high:
                            if len(arr) < 200: # collect a bunch, we'll sample later
                                arr.append((puzzle_id, fen, moves, rating, puzzle_themes))
                                break
                                
            # Stop early if all buckets have at least 50
            if all(len(b[2]) >= 50 for b in buckets.values()):
                break

    # Sample and compile
    selected = []
    random.seed(42)
    puzzles_per_bucket = args.count // len(buckets)
    
    for b_id, (low, high, arr) in buckets.items():
        if len(arr) >= puzzles_per_bucket:
            selected.extend(random.sample(arr, puzzles_per_bucket))
        else:
            selected.extend(arr)
            
    # Sort strictly by rating ascending!
    selected.sort(key=lambda x: x[3])
    
    final_puzzles = []
    for p in selected:
        board = chess.Board(p[1])
        first_move = chess.Move.from_uci(p[2].split()[0])
        board.push(first_move)
        solution = p[2].split()[1:]
        to_move = 'White' if board.turn == chess.WHITE else 'Black'
        
        # Calculate stars based on rating
        rating = p[3]
        if rating < 1100: stars = r'\(\star\)'
        elif rating < 1700: stars = r'\(\star\star\)'
        else: stars = r'\(\star\star\star\)'
        
        final_puzzles.append({
            'id': p[0],
            'fen': board.fen(),
            'to_move': to_move,
            'solution': ' '.join(solution),
            'themes': ' '.join(p[4]),
            'rating': rating,
            'stars': stars,
            'caption': '' # will be set dynamically
        })
        
    with open(args.out, 'w') as f:
        json.dump(final_puzzles[:args.count], f, indent=2)
        
    print(f"Extracted {len(final_puzzles[:args.count])} puzzles sorted by rating.")

if __name__ == '__main__':
    main()
