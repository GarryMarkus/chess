import chess.pgn
import io
import sys
sys.stdout.reconfigure(encoding='utf-8')

SOURCE = r'resources/pgn/Artur Yusupov Books PGN/Yusupov_Artur_The_Fundamentals_1_Build_Up_Your_Chess_Chessable_2019.pgn'
with open(SOURCE, 'r', encoding='utf-8', errors='ignore') as f:
    text = f.read()

pgn_io = io.StringIO(text)
ch13_games = []

while True:
    g = chess.pgn.read_game(pgn_io)
    if not g:
        break
    w = g.headers.get('White', '')
    if 'material advantage' in w.lower():
        ch13_games.append(g)

print(f"Total Chapter 13 games: {len(ch13_games)}")
for i, g in enumerate(ch13_games):
    print(f"=== Game {i}: White={g.headers.get('White')} | Black={g.headers.get('Black')} | FEN={g.headers.get('FEN')} ===")
    print(f"Comment: {g.comment[:250] if g.comment else 'None'}")
    moves = []
    node = g
    while node.variations:
        next_node = node.variation(0)
        san = node.board().san(next_node.move)
        comment = next_node.comment.replace('\n', ' ') if next_node.comment else ''
        moves.append(f"{san} {{{comment[:60]}}}" if comment else san)
        node = next_node
    print(f"Moves: {' '.join(moves[:15])}")
    print()
