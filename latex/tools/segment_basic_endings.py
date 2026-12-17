import pymupdf
import re
import json

def parse_all_positions(pdf_path):
    doc = pymupdf.open(pdf_path)
    print(f"Loaded {pdf_path}: {len(doc)} pages.")

    # Piece symbol mapping from ChessBase private use area
    symbol_map = {
        '\ue024': 'K',
        '\ue025': 'Q',
        '\ue026': 'R',
        '\ue027': 'B',
        '\ue028': 'N',
        '\ue029': 'P'
    }

    # Extract all text page by page with delimiters
    pages_text = []
    for pno in range(len(doc)):
        t = doc[pno].get_text()
        for k, v in symbol_map.items():
            t = t.replace(k, v)
        pages_text.append((pno + 1, t))

    # Combine text
    full_text = ""
    for pno, t in pages_text:
        full_text += f"\n<<<PAGE_{pno}>>>\n" + t

    # Regex for diagram header
    # Pattern: 'a \n b ... h \n 8 ... 1 \n <ID>' OR '(Diagram <ID>)'
    diag_pattern = re.compile(
        r'(?:a\s*\n\s*b\s*\n\s*c\s*\n\s*d\s*\n\s*e\s*\n\s*f\s*\n\s*g\s*\n\s*h\s*\n\s*8\s*\n\s*7\s*\n\s*6\s*\n\s*5\s*\n\s*4\s*\n\s*3\s*\n\s*2\s*\n\s*1\s*\n\s*(\d+)|\(Diagram\s*(\d+)\))'
    )

    matches = list(diag_pattern.finditer(full_text))
    print(f"Found {len(matches)} diagram markers in text.")

    # Match each marker to diagram ID
    found_ids = []
    for m in matches:
        diag_id = int(m.group(1) if m.group(1) is not None else m.group(2))
        found_ids.append((diag_id, m.start(), m.end()))

    print(f"Total diagram IDs identified: {len(found_ids)}")
    return found_ids

if __name__ == "__main__":
    parse_all_positions("resources/books/Basic Endings.pdf")
