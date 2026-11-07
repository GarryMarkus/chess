import os, glob, re
from PIL import Image
import chess
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from tools.test_all_176 import get_fen, classify_square, get_mask_and_color

img_dir = 'chapters/basic_endings/Basic_Endings_For_Beginners/build/source_images'

# Load templates
templates = {}
for p in sorted(glob.glob('tools/pieces_cb/*.png')):
    name = os.path.splitext(os.path.basename(p))[0]
    img = Image.open(p)
    mask, color = get_mask_and_color(img)
    templates[name] = (mask, color)

def solve_fen(img_path, to_move='w'):
    img = Image.open(img_path)
    w, h = img.size
    sq_w = (w - 4) / 8.0
    sq_h = (h - 4) / 8.0
    
    # 1. First pass: classify each square
    grid = {}
    piece_symbols = {
        'wK': 'K', 'wQ': 'Q', 'wR': 'R', 'wB': 'B', 'wN': 'N', 'wP': 'P',
        'bK': 'k', 'bQ': 'q', 'bR': 'r', 'bB': 'b', 'bN': 'n', 'bP': 'p'
    }
    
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
                
    # Function to build board from grid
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
        
    # If no white king, try promoting each white non-king piece to White King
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
                
    # If no black king, try promoting each black non-king piece to Black King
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

print("Testing FEN solver on all 176 diagrams...")
valid = 0
invalid = []
for i in range(1, 177):
    img_path = f"{img_dir}/diagram_{i}.png"
    fen_w = solve_fen(img_path, 'w')
    fen_b = solve_fen(img_path, 'b')
    b_w = chess.Board(fen_w)
    b_b = chess.Board(fen_b)
    if b_w.is_valid():
        valid += 1
    elif b_b.is_valid():
        valid += 1
    else:
        invalid.append((i, fen_w))

print(f"Solver Result: {valid} / 176 valid boards!")
if invalid:
    print(f"Remaining invalid ({len(invalid)}):", [x[0] for x in invalid])
