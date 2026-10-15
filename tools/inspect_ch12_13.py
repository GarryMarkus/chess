import chess.pgn
import io

SOURCE = r'resources/pgn/Artur Yusupov Books PGN/Yusupov_Artur_The_Fundamentals_1_Build_Up_Your_Chess_Chessable_2019.pgn'
with open(SOURCE, 'r', encoding='utf-8', errors='ignore') as f:
    text = f.read()

pgn_io = io.StringIO(text)
ch12_games = []
ch13_games = []

while True:
    g = chess.pgn.read_game(pgn_io)
    if not g:
        break
    w = g.headers.get('White', '')
    if 'double attack' in w.lower():
        ch12_games.append(g)
    elif 'material advantage' in w.lower():
        ch13_games.append(g)

print(f"Total Chapter 12 games: {len(ch12_games)}")
for idx, g in enumerate(ch12_games):
    print(f"Ch12 [{idx}]: White={g.headers.get('White')} | Black={g.headers.get('Black')} | FEN={g.headers.get('FEN')}")

print(f"\nTotal Chapter 13 games: {len(ch13_games)}")
for idx, g in enumerate(ch13_games):
    print(f"Ch13 [{idx}]: White={g.headers.get('White')} | Black={g.headers.get('Black')} | FEN={g.headers.get('FEN')}")
