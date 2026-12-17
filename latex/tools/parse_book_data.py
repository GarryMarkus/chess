import pymupdf
import re
import json

symbol_map = {
    '\ue024': 'K',
    '\ue025': 'Q',
    '\ue026': 'R',
    '\ue027': 'B',
    '\ue028': 'N',
    '\ue029': 'P'
}

def extract_all_text(pdf_path):
    doc = pymupdf.open(pdf_path)
    full_text = ""
    for pno in range(len(doc)):
        t = doc[pno].get_text()
        for k, v in symbol_map.items():
            t = t.replace(k, v)
        full_text += f"\n<<<PAGE_{pno+1}>>>\n" + t
    return full_text

def split_into_176_positions(full_text):
    # Regex to find diagram coordinate markers:
    # 'a \n b ... \n 1 \n <num>'
    diag_re = re.compile(
        r'a\s*\n\s*b\s*\n\s*c\s*\n\s*d\s*\n\s*e\s*\n\s*f\s*\n\s*g\s*\n\s*h\s*\n\s*8\s*\n\s*7\s*\n\s*6\s*\n\s*5\s*\n\s*4\s*\n\s*3\s*\n\s*2\s*\n\s*1\s*\n\s*(\d+)'
    )
    
    matches = list(diag_re.finditer(full_text))
    print(f"Total diagram coordinate markers found: {len(matches)}")
    
    positions = []
    for idx, m in enumerate(matches):
        diag_id = int(m.group(1))
        # Start of this position's block is after the previous diagram's coordinate block (or start of text)
        start_pos = matches[idx - 1].end() if idx > 0 else 0
        coord_start = m.start()
        coord_end = m.end()
        # End of this position's moves is the start of the next diagram's coordinate block (or end of text)
        end_pos = matches[idx + 1].start() if idx + 1 < len(matches) else len(full_text)
        
        pre_text = full_text[start_pos:coord_start].strip()
        post_text = full_text[coord_end:end_pos].strip()
        
        positions.append({
            "id": diag_id,
            "pre_text": pre_text,
            "post_text": post_text
        })
        
    return positions

if __name__ == '__main__':
    text = extract_all_text("resources/books/Basic Endings.pdf")
    positions = split_into_176_positions(text)
    print(f"Parsed {len(positions)} raw positions.")
    for p in positions[:5]:
        print(f"--- ID {p['id']} ---")
        print("PRE:", p['pre_text'][:150])
        print("POST:", p['post_text'][:150])
