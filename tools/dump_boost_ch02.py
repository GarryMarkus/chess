import chess.pgn
import io
import pypdf

# Dump Chessable PGN
src = 'resources/pgn/Artur Yusupov Books PGN/Yusupov_Artur_The_Fundamentals_2_Boost_Your_Chess_Chessable_2019.pgn'
with open(src, 'r', encoding='utf-8', errors='ignore') as f, open('tools/boost_ch02_raw_dump.txt', 'w', encoding='utf-8') as out:
    while True:
        g = chess.pgn.read_game(f)
        if not g:
            break
        if g.headers.get('White') == 'Pawn weaknesses':
            out.write('='*70 + '\n')
            out.write(f"Black: {g.headers.get('Black')} | FEN: {g.headers.get('FEN')}\n")
            out.write(f"Root comment: {g.comment}\n")
            def dump_node(node, depth=0):
                for child in node.variations:
                    san = node.board().san(child.move)
                    cmt = f" {{{child.comment}}}" if child.comment else ""
                    out.write("  "*depth + f"{san}{cmt}\n")
                    dump_node(child, depth+1)
            dump_node(g)

# Dump QC 2010 PGN for 02.*
src_qc = 'resources/pgn/Artur Yusupov Books PGN/Yusupov A. - Boost Your Chess 1 - Quality Chess 2010.pgn'
with open(src_qc, 'r', encoding='utf-8', errors='ignore') as f, open('tools/boost_ch02_qc_dump.txt', 'w', encoding='utf-8') as out:
    while True:
        g = chess.pgn.read_game(f)
        if not g:
            break
        if g.headers.get('White', '').startswith('02.'):
            out.write('='*70 + '\n')
            out.write(f"White: {g.headers.get('White')} | Black: {g.headers.get('Black')} | FEN: {g.headers.get('FEN')}\n")
            out.write(f"Root comment: {g.comment}\n")
            def dump_node(node, depth=0):
                for child in node.variations:
                    san = node.board().san(child.move)
                    cmt = f" {{{child.comment}}}" if child.comment else ""
                    out.write("  "*depth + f"{san}{cmt}\n")
                    dump_node(child, depth+1)
            dump_node(g)

# Extract PDF pages for Chapter 2
pdf_path = 'resources/books/Boost your Chess 1 - The Fundamentals (Artur Yusupov).pdf'
reader = pypdf.PdfReader(pdf_path)
print(f"Total PDF pages: {len(reader.pages)}")

# Let's search pages for Chapter 2
with open('tools/boost_ch02_pdf_text.txt', 'w', encoding='utf-8') as out:
    for idx, page in enumerate(reader.pages):
        text = page.extract_text() or ''
        if 'Pawn weaknesses' in text or 'CHAPTER 2' in text.upper() or 'Chapter 2' in text:
            out.write(f"--- PAGE {idx+1} ---\n")
            out.write(text)
            out.write("\n\n")

print("Dumping complete!")
