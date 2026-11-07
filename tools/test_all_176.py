import os, glob, re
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
templates = {}
for p in sorted(glob.glob('tools/pieces_cb/*.png')):
    name = os.path.splitext(os.path.basename(p))[0]
    img = Image.open(p)
    mask, color = get_mask_and_color(img)
    templates[name] = (mask, color)

def classify_square(sq_img):
    mask, color = get_mask_and_color(sq_img)
    if mask is None:
        return None
        
    best_name = None
    best_dist = float('inf')
    for tname, (tmask, tcolor) in templates.items():
        if tcolor != color:
            continue
        diff = sum(1 for m1, m2 in zip(mask, tmask) if m1 != m2)
        if diff < best_dist:
            best_dist = diff
            best_name = tname
    return best_name

def get_fen(img_path, to_move='w'):
    img = Image.open(img_path)
    w, h = img.size
    sq_w = (w - 4) / 8.0
    sq_h = (h - 4) / 8.0
    
    fen_rows = []
    piece_symbols = {
        'wK': 'K', 'wQ': 'Q', 'wR': 'R', 'wB': 'B', 'wN': 'N', 'wP': 'P',
        'bK': 'k', 'bQ': 'q', 'bR': 'r', 'bB': 'b', 'bN': 'n', 'bP': 'p'
    }
    
    for r in range(8):
        empty_count = 0
        row_str = ""
        for c in range(8):
            x0 = int(round(2 + c * sq_w))
            y0 = int(round(2 + r * sq_h))
            x1 = int(round(2 + (c + 1) * sq_w))
            y1 = int(round(2 + (r + 1) * sq_h))
            sq_crop = img.crop((x0, y0, x1, y1))
            pname = classify_square(sq_crop)
            if pname is None:
                empty_count += 1
            else:
                if empty_count > 0:
                    row_str += str(empty_count)
                    empty_count = 0
                row_str += piece_symbols[pname]
        if empty_count > 0:
            row_str += str(empty_count)
        fen_rows.append(row_str)
        
    return "/".join(fen_rows) + f" {to_move} - - 0 1"

if __name__ == '__main__':
    img_dir = 'chapters/basic_endings/Basic_Endings_For_Beginners/build/source_images'
    valid_count = 0
    invalid_list = []
    
    for i in range(1, 177):
        img_path = os.path.join(img_dir, f'diagram_{i}.png')
        fen_w = get_fen(img_path, 'w')
        fen_b = get_fen(img_path, 'b')
        b_w = chess.Board(fen_w)
        b_b = chess.Board(fen_b)
        if b_w.is_valid():
            valid_count += 1
        elif b_b.is_valid():
            valid_count += 1
        else:
            invalid_list.append((i, fen_w))
            
    print(f"Result: {valid_count} / 176 diagrams produced valid chess boards on the very first pass!")
    if invalid_list:
        print(f"Invalid count: {len(invalid_list)}")
        print("Sample invalid diagrams:", [x[0] for x in invalid_list[:15]])
