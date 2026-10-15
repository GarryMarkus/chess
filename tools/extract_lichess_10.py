import csv
import random
import chess
import json
import argparse
import os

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

def is_pure_pawn_endgame(fen):
    board = chess.Board(fen)
    for piece_type in [chess.KNIGHT, chess.BISHOP, chess.ROOK, chess.QUEEN]:
        if board.pieces(piece_type, chess.WHITE) or board.pieces(piece_type, chess.BLACK):
            return False
    return True

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--db', default='resources/database/lichess_db_puzzle.csv')
    parser.add_argument('--out', default='chapters/yusupov_fundamentals_1/Chapter10_The_opposition/lichess_exercises.json')
    args = parser.parse_args()

    csv.field_size_limit(2147483647)

    # 4 buckets of 6 puzzles matching the 4 pages of 6 exercises
    buckets = [
        (500, 1100, 6, r'\(\star\)'),
        (1100, 1700, 6, r'\(\star\star\)'),
        (1700, 2250, 6, r'\(\star\star\star\)'),
        (2250, 3200, 6, r'\(\star\star\star\)')
    ]

    bucket_pools = [[] for _ in buckets]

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
            if 'pawnEndgame' in puzzle_themes:
                # verify after opponent's initial setup move it's a pure pawn endgame
                board = chess.Board(fen)
                first_move = chess.Move.from_uci(moves.split()[0])
                board.push(first_move)
                puzzle_fen = board.fen()
                
                # Check that it is a pure king and pawn endgame
                if is_pure_pawn_endgame(puzzle_fen):
                    for b_idx, (low, high, count, stars) in enumerate(buckets):
                        if low <= rating < high:
                            if len(bucket_pools[b_idx]) < 150:
                                bucket_pools[b_idx].append((puzzle_id, fen, moves, rating, sorted(puzzle_themes), stars))
                            break

            if all(len(pool) >= 60 for pool in bucket_pools):
                break

    selected = []
    random.seed(42)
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

    print(f"Extracted {len(final_puzzles)} pawn endgame / opposition puzzles:")
    for idx, p in enumerate(final_puzzles, 1):
        print(f"L-{idx:02d}: Rating {p['rating']}, {p['to_move']}, Stars: {p['stars']}, Sol: {p['solution_san']}")

if __name__ == '__main__':
    main()
