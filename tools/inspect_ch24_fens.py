import chess
import chess.pgn
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open('resources/pgn/Artur Yusupov Books PGN/Yusupov_Artur_The_Fundamentals_1_Build_Up_Your_Chess_Chessable_2019.pgn', 'r', encoding='utf-8', errors='ignore') as f:
    while True:
        g = chess.pgn.read_game(f)
        if g is None:
            break
        if g.headers.get('White') == 'Gambits':
            b_name = g.headers.get('Black', '')
            if 'Exercise' in b_name:
                found = []
                def find_diagram(node):
                    if node.comment and 'Diagram Ex' in node.comment:
                        found.append((node.board().fen(), node.comment))
                    for child in node.variations:
                        find_diagram(child)
                find_diagram(g)
                if found:
                    print(f'{b_name}: Diagram FEN = {found[0][0]}')
                else:
                    print(f'{b_name}: Header FEN = {g.headers.get("FEN")}')
