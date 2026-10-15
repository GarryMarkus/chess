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
    site = g.headers.get("Site", "")
    full_hdr = (w + " " + e + " " + site).lower()
    if "combinations" in full_hdr:
        games.append(("ch15", g))
    elif "queen against pawn" in full_hdr:
        games.append(("ch16", g))

print(f"Total Ch15: {sum(1 for t, g in games if t == 'ch15')}")
print(f"Total Ch16: {sum(1 for t, g in games if t == 'ch16')}")

with open("tools/ch15_raw_dump.txt", "w", encoding="utf-8") as out:
    for t, g in games:
        if t == "ch15":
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

with open("tools/ch16_raw_dump.txt", "w", encoding="utf-8") as out:
    for t, g in games:
        if t == "ch16":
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

print("Dumped ch15_raw_dump.txt and ch16_raw_dump.txt")
