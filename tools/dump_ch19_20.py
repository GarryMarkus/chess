import chess.pgn
import io

source = r"resources/pgn/Artur Yusupov Books PGN/Yusupov_Artur_The_Fundamentals_1_Build_Up_Your_Chess_Chessable_2019.pgn"
with open(source, "r", encoding="utf-8", errors="ignore") as f:
    text = f.read()

pgn_io = io.StringIO(text)
games = []
while True:
    g = chess.pgn.read_game(pgn_io)
    if not g:
        break
    w = g.headers.get("White", "")
    e = g.headers.get("Event", "")
    full = (w + " " + e).lower()
    if "combinations involving promotion" in full:
        games.append(("ch19", g))
    elif "weak points" in full:
        games.append(("ch20", g))

print(f"Total Ch19 games: {sum(1 for t, g in games if t == 'ch19')}")
print(f"Total Ch20 games: {sum(1 for t, g in games if t == 'ch20')}")

with open("tools/ch19_raw_dump.txt", "w", encoding="utf-8") as out:
    for t, g in games:
        if t == "ch19":
            out.write("="*60 + "\n")
            out.write(f"Annotator: {g.headers.get('Annotator')} | Round: {g.headers.get('Round')} | White: {g.headers.get('White')} | Black: {g.headers.get('Black')}\n")
            out.write(f"FEN: {g.headers.get('FEN')}\n")
            out.write(f"Root comment: {g.comment}\n")
            def dump_node(node, depth=0):
                for child in node.variations:
                    san = node.board().san(child.move)
                    cmt = f" {{{child.comment}}}" if child.comment else ""
                    out.write("  "*depth + f"{san}{cmt}\n")
                    dump_node(child, depth+1)
            dump_node(g)

with open("tools/ch20_raw_dump.txt", "w", encoding="utf-8") as out:
    for t, g in games:
        if t == "ch20":
            out.write("="*60 + "\n")
            out.write(f"Annotator: {g.headers.get('Annotator')} | Round: {g.headers.get('Round')} | White: {g.headers.get('White')} | Black: {g.headers.get('Black')}\n")
            out.write(f"FEN: {g.headers.get('FEN')}\n")
            out.write(f"Root comment: {g.comment}\n")
            def dump_node(node, depth=0):
                for child in node.variations:
                    san = node.board().san(child.move)
                    cmt = f" {{{child.comment}}}" if child.comment else ""
                    out.write("  "*depth + f"{san}{cmt}\n")
                    dump_node(child, depth+1)
            dump_node(g)

print("Dumped ch19_raw_dump.txt and ch20_raw_dump.txt")
