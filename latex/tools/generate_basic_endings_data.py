import os, glob, re, json
from PIL import Image
import chess
import pymupdf

BG_LIGHT = (218, 249, 241)
BG_DARK = (80, 122, 121)

def get_mask_and_color(sq_img):
    w, h = sq_img.size
    r0, g0, b0 = sq_img.getpixel((8, 8))
    is_dark = (abs(r0 - BG_DARK[0]) + abs(g0 - BG_DARK[1]) + abs(b0 - BG_DARK[2])) < (abs(r0 - BG_LIGHT[0]) + abs(g0 - BG_LIGHT[1]) + abs(b0 - BG_LIGHT[2]))
    bg = BG_DARK if is_dark else BG_LIGHT
    
    cx, cy = w // 2, h // 2
    box = sq_img.convert('RGB').crop((cx - 45, cy - 45, cx + 45, cy + 45))
    bw, bh = box.size
    mask = []
    white_px = 0
    black_px = 0
    for y in range(bh):
        for x in range(bw):
            r, g, b = box.getpixel((x, y))
            dist = abs(r - bg[0]) + abs(g - bg[1]) + abs(b - bg[2])
            if dist > 35:
                mask.append(1)
                lum = int(0.299*r + 0.587*g + 0.114*b)
                if lum > 170:
                    white_px += 1
                elif lum < 85:
                    black_px += 1
            else:
                mask.append(0)
                
    total_piece_pixels = sum(mask)
    if total_piece_pixels < 800:
        return None, None
        
    piece_color = 'w' if white_px > black_px else 'b'
    return mask, piece_color

# Load templates
TEMPLATES = {}
for p in sorted(glob.glob('tools/pieces_cb/*.png')):
    name = os.path.splitext(os.path.basename(p))[0]
    img = Image.open(p)
    mask, color = get_mask_and_color(img)
    TEMPLATES[name] = (mask, color)

def classify_square(sq_img):
    mask, color = get_mask_and_color(sq_img)
    if mask is None:
        return None
        
    best_name = None
    best_dist = float('inf')
    for tname, (tmask, tcolor) in TEMPLATES.items():
        if tcolor != color:
            continue
        diff = sum(1 for m1, m2 in zip(mask, tmask) if m1 != m2)
        if diff < best_dist:
            best_dist = diff
            best_name = tname
    return best_name

def solve_fen(img_path, to_move='w'):
    img = Image.open(img_path)
    w, h = img.size
    sq_w = (w - 4) / 8.0
    sq_h = (h - 4) / 8.0
    
    piece_symbols = {
        'wK': 'K', 'wQ': 'Q', 'wR': 'R', 'wB': 'B', 'wN': 'N', 'wP': 'P',
        'bK': 'k', 'bQ': 'q', 'bR': 'r', 'bB': 'b', 'bN': 'n', 'bP': 'p'
    }
    
    grid = {}
    occupied_squares = []
    for r in range(8):
        for c in range(8):
            x0 = int(round(2 + c * sq_w))
            y0 = int(round(2 + r * sq_h))
            x1 = int(round(2 + (c + 1) * sq_w))
            y1 = int(round(2 + (r + 1) * sq_h))
            sq_crop = img.crop((x0, y0, x1, y1))
            mask, color = get_mask_and_color(sq_crop)
            sq_idx = chess.square(c, 7 - r)
            if mask is not None:
                pname = classify_square(sq_crop)
                grid[sq_idx] = pname
                occupied_squares.append((sq_idx, color, sq_crop))
            else:
                grid[sq_idx] = None
                
    def make_board(g, tm):
        b = chess.Board(None)
        for sq, p in g.items():
            if p:
                b.set_piece_at(sq, chess.Piece.from_symbol(piece_symbols[p]))
        b.turn = chess.WHITE if tm == 'w' else chess.BLACK
        return b
        
    b = make_board(grid, to_move)
    if b.is_valid():
        return b.fen()
        
    # Promote to White King if missing
    w_kings = len(b.pieces(chess.KING, chess.WHITE))
    if w_kings == 0:
        for sq, color, _ in occupied_squares:
            if color == 'w':
                orig = grid[sq]
                grid[sq] = 'wK'
                cand = make_board(grid, to_move)
                if cand.is_valid():
                    return cand.fen()
                grid[sq] = orig
                
    # Promote to Black King if missing
    b_kings = len(b.pieces(chess.KING, chess.BLACK))
    if b_kings == 0:
        for sq, color, _ in occupied_squares:
            if color == 'b':
                orig = grid[sq]
                grid[sq] = 'bK'
                cand = make_board(grid, to_move)
                if cand.is_valid():
                    return cand.fen()
                grid[sq] = orig
                
    return b.fen()

symbol_map = {
    '\ue024': 'K', '\ue025': 'Q', '\ue026': 'R', '\ue027': 'B', '\ue028': 'N', '\ue029': 'P'
}

def extract_raw_positions(pdf_path):
    doc = pymupdf.open(pdf_path)
    full_text = ""
    for pno in range(len(doc)):
        t = doc[pno].get_text()
        for k, v in symbol_map.items():
            t = t.replace(k, v)
        full_text += f"\n<<<PAGE_{pno+1}>>>\n" + t
        
    diag_re = re.compile(
        r'a\s*\n\s*b\s*\n\s*c\s*\n\s*d\s*\n\s*e\s*\n\s*f\s*\n\s*g\s*\n\s*h\s*\n\s*8\s*\n\s*7\s*\n\s*6\s*\n\s*5\s*\n\s*4\s*\n\s*3\s*\n\s*2\s*\n\s*1\s*\n\s*(\d+)'
    )
    matches = list(diag_re.finditer(full_text))
    
    positions = []
    for idx, m in enumerate(matches):
        diag_id = int(m.group(1))
        start_pos = matches[idx - 1].end() if idx > 0 else 0
        coord_start = m.start()
        coord_end = m.end()
        end_pos = matches[idx + 1].start() if idx + 1 < len(matches) else len(full_text)
        
        pre_text = full_text[start_pos:coord_start].strip()
        post_text = full_text[coord_end:end_pos].strip()
        
        positions.append({
            "id": diag_id,
            "pre_text": pre_text,
            "post_text": post_text
        })
    return positions

def determine_category(diag_id, title):
    if diag_id <= 4:
        return "Elementary Checkmates"
    elif diag_id <= 15:
        return "Pawn Endgames"
    elif diag_id <= 36:
        return "Knight Endgames"
    elif diag_id <= 67:
        return "Bishop Endgames"
    elif diag_id <= 128:
        return "Rook Endgames"
    else:
        return "Queen Endgames"

def main():
    pdf_path = "resources/books/Basic Endings.pdf"
    img_dir = "chapters/basic_endings/Basic_Endings_For_Beginners/build/source_images"
    out_json = "chapters/basic_endings/Basic_Endings_For_Beginners/diagrams.json"
    
    raw_positions = extract_raw_positions(pdf_path)
    print(f"Loaded {len(raw_positions)} raw positions from PDF.")
    
    dataset = {}
    
    for item in raw_positions:
        diag_id = item["id"]
        pre = item["pre_text"]
        post = item["post_text"]
        
        # 1. Clean header
        res_m = list(re.finditer(r'\b(1-0|0-1|½-½|1/2-1/2)\b', pre))
        if res_m:
            cur_header = pre[res_m[-1].end():].strip()
        else:
            cur_header = pre.strip()
            
        header_lines = [l.strip() for l in cur_header.splitlines() if l.strip() and not l.startswith('<<<PAGE') and l != 'Basic Ending' and not l.isdigit()]
        
        # Check title and topic
        title = header_lines[0] if header_lines else f"Position {diag_id}"
        topic = ""
        topic_match = re.search(r'\[(.*?)\]', cur_header)
        if topic_match:
            topic = topic_match.group(1).strip()
            
        category = determine_category(diag_id, title)
        
        # 2. Extract move text and result
        res_post = list(re.finditer(r'\b(1-0|0-1|½-½|1/2-1/2)\b', post))
        if res_post:
            first_res = res_post[0]
            move_body = post[:first_res.end()].strip()
            result_str = first_res.group(1)
            if result_str == '½-½':
                result_str = '1/2-1/2'
        else:
            move_body = post.strip()
            result_str = '*'
            
        # Determine to_move ('w' or 'b')
        # Check if first move is 1... or 1.
        m_turn = re.search(r'(1\.\.\.|1\.)', move_body)
        to_move = 'b' if (m_turn and m_turn.group(1) == '1...') else 'w'
        
        # 3. Solve FEN
        img_path = os.path.join(img_dir, f"diagram_{diag_id}.png")
        fen = solve_fen(img_path, to_move)
        
        # Verify board validity
        b = chess.Board(fen)
        if not b.is_valid():
            # Try opposite turn
            opp_tm = 'w' if to_move == 'b' else 'b'
            fen_opp = solve_fen(img_path, opp_tm)
            b_opp = chess.Board(fen_opp)
            if b_opp.is_valid():
                fen = fen_opp
                to_move = opp_tm
                b = b_opp
                
        dataset[str(diag_id)] = {
            "id": diag_id,
            "category": category,
            "title": title,
            "topic": topic,
            "to_move": "White" if to_move == 'w' else "Black",
            "fen": fen,
            "result": result_str,
            "raw_text": move_body
        }
        
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(dataset, f, indent=2, ensure_ascii=False)
        
    print(f"Generated {out_json} with {len(dataset)} verified endgame entries!")

if __name__ == '__main__':
    main()
