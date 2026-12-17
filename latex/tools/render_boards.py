import os
import json
import argparse
from PIL import Image, ImageDraw, ImageFont, ImageOps

_board_cache = {}
_pieces_cache = {}
_font_cache = {}

def get_cached_assets(config):
    is_grayscale = bool(config.get('grayscale', False))
    if is_grayscale and (not config.get('board_image') or 'board_dark_bordered.png' in config.get('board_image')):
        board_path = 'resources/boards/board_grayscale_bordered.png'
    else:
        board_path = config.get('board_image', 'resources/boards/board_bordered.png')

    pieces_dir = config.get('pieces_dir', 'resources/assets/pieces/bases')
    piece_map = config.get('piece_mapping', {
        'P': 'wp.png', 'N': 'wn.png', 'B': 'wb.png', 'R': 'wr.png', 'Q': 'wq.png', 'K': 'wk.png',
        'p': 'bp.png', 'n': 'bn.png', 'b': 'bb.png', 'r': 'br.png', 'q': 'bq.png', 'k': 'bk.png'
    })
    font_path = config.get('font_path', 'resources/assets/fonts/lmroman10-bold.otf')

    # Resolve board path relative to repo root if needed
    repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    for attr_val in ("board",):
        if not os.path.isabs(board_path):
            resolved_board_path = os.path.join(repo_root, board_path)
            if os.path.exists(resolved_board_path):
                board_path = resolved_board_path
    if not os.path.isabs(pieces_dir):
        resolved_pieces_dir = os.path.join(repo_root, pieces_dir)
        if os.path.exists(resolved_pieces_dir):
            pieces_dir = resolved_pieces_dir
    if not os.path.isabs(font_path):
        resolved_font_path = os.path.join(repo_root, font_path)
        if os.path.exists(resolved_font_path):
            font_path = resolved_font_path

    if board_path not in _board_cache:
        _board_cache[board_path] = Image.open(board_path).convert('RGBA')

    base_board = _board_cache[board_path]
    default_border = 35 if base_board.width <= 1000 else 70
    border_offset_px = int(config.get('border_offset_px', default_border))
    b_w = base_board.width
    square_size = (b_w - 2 * border_offset_px) // 8 if border_offset_px > 0 else b_w // 8
    piece_size = int(square_size * 0.95)

    cache_key = (pieces_dir, piece_size, is_grayscale, str(sorted(piece_map.items())))
    if cache_key not in _pieces_cache:
        pieces = {}
        for char, filename in piece_map.items():
            filepath = os.path.join(pieces_dir, filename)
            if not os.path.exists(filepath):
                # Fallback to alternate casing if needed
                prefix = 'w' if char.isupper() else 'b'
                alt_name = f"{prefix}{char.lower()}.png" if filename.endswith(f"{char.upper()}.png") else f"{prefix}{char.upper()}.png"
                alt_path = os.path.join(pieces_dir, alt_name)
                if os.path.exists(alt_path):
                    filepath = alt_path

            if os.path.exists(filepath):
                p_img = Image.open(filepath).convert('RGBA')
                if is_grayscale:
                    r, g, b, a = p_img.split()
                    gray = ImageOps.grayscale(p_img.convert('RGB'))
                    p_img = Image.merge('RGBA', (gray, gray, gray, a))
                pieces[char] = p_img.resize((piece_size, piece_size), Image.Resampling.LANCZOS)
        _pieces_cache[cache_key] = pieces

    if font_path not in _font_cache:
        try:
            _font_cache[font_path] = ImageFont.truetype(font_path, 60)
        except Exception:
            _font_cache[font_path] = ImageFont.load_default()

    return _board_cache[board_path], _pieces_cache[cache_key], _font_cache[font_path]


def sq_to_col_row(sq_str):
    """Convert square notation (e.g. 'e4') to (col, row) 0-indexed from top-left."""
    col = ord(sq_str[0].lower()) - ord('a')
    row = 8 - int(sq_str[1])
    return col, row


def draw_highlights_and_arrows(draw, csl, cal, border_offset_px, square_size, is_grayscale=False):
    """Draw [%csl] highlights and [%cal] arrows with border offset applied."""
    if is_grayscale:
        color_map = {
            'G': (120, 120, 120, 140),
            'R': (40, 40, 40, 160),
            'Y': (210, 210, 210, 140),
            'B': (150, 150, 150, 140),
        }
        arrow_color = (40, 40, 40, 220)
    else:
        color_map = {
            'G': (76, 175, 80, 160),    # Green
            'R': (244, 67, 54, 160),    # Red
            'Y': (255, 235, 59, 160),   # Yellow
            'B': (33, 150, 243, 160),   # Blue
        }
        arrow_color = None

    # Draw highlights ([%csl])
    if csl:
        for mark in csl:
            color_code = mark[0].upper()
            sq_str = mark[1:]
            fill_rgba = color_map.get(color_code, (120, 120, 120, 140) if is_grayscale else (76, 175, 80, 160))
            col, row = sq_to_col_row(sq_str)
            x1 = border_offset_px + (col * square_size)
            y1 = border_offset_px + (row * square_size)
            x2 = x1 + square_size
            y2 = y1 + square_size
            draw.rectangle([x1, y1, x2, y2], fill=fill_rgba)

    # Draw arrows ([%cal])
    if cal:
        for arrow in cal:
            color_code = arrow[0].upper()
            from_sq = arrow[1:3]
            to_sq = arrow[3:5]
            fill_rgba = arrow_color or color_map.get(color_code, (76, 175, 80, 200))
            fc, fr = sq_to_col_row(from_sq)
            tc, tr = sq_to_col_row(to_sq)

            fx = border_offset_px + (fc * square_size) + (square_size // 2)
            fy = border_offset_px + (fr * square_size) + (square_size // 2)
            tx = border_offset_px + (tc * square_size) + (square_size // 2)
            ty = border_offset_px + (tr * square_size) + (square_size // 2)

            draw.line([(fx, fy), (tx, ty)], fill=fill_rgba, width=max(4, square_size // 25))


def create_board(fen, output_path, config, csl=None, cal=None):
    is_grayscale = bool(config.get('grayscale', False))
    base_board_img, piece_images, font = get_cached_assets(config)
    board_img = base_board_img.copy()

    default_border = 35 if base_board_img.width <= 1000 else 70
    border_offset_px = int(config.get('border_offset_px', default_border))
    b_w = base_board_img.width
    square_size = (b_w - 2 * border_offset_px) // 8 if border_offset_px > 0 else b_w // 8
    piece_size = int(square_size * 0.95)
    offset = (square_size - piece_size) // 2

    # Draw optional square highlights underneath pieces
    if csl or cal:
        overlay = Image.new('RGBA', board_img.size, (0, 0, 0, 0))
        overlay_draw = ImageDraw.Draw(overlay)
        draw_highlights_and_arrows(overlay_draw, csl, cal, border_offset_px, square_size, is_grayscale=is_grayscale)
        board_img = Image.alpha_composite(board_img, overlay)

    fen_board = fen.split(' ')[0]
    rows = fen_board.split('/')

    # Place pieces with border offset applied
    for row_idx, row_str in enumerate(rows):
        col_idx = 0
        for char in row_str:
            if char.isdigit():
                col_idx += int(char)
            else:
                if char in piece_images:
                    piece_img = piece_images[char]
                    x = border_offset_px + (col_idx * square_size) + offset
                    y = border_offset_px + (row_idx * square_size) + offset
                    board_img.paste(piece_img, (x, y), piece_img)
                col_idx += 1

    if border_offset_px > 0:
        # Board asset already has borders and coordinates built-in
        final_img = board_img
    else:
        # Legacy fallback for borderless boards: draw margins and coordinates
        margin_top = 10
        margin_right = 10
        margin_bottom = 90
        margin_left = 90

        width = 1600 + margin_left + margin_right
        height = 1600 + margin_top + margin_bottom

        final_img = Image.new('RGBA', (width, height), (255, 255, 255, 255))
        final_img.paste(board_img, (margin_left, margin_top))

        draw = ImageDraw.Draw(final_img)
        draw.rectangle([margin_left - 2, margin_top - 2, margin_left + 1600 + 1, margin_top + 1600 + 1], outline='black', width=4)

        files = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']
        ranks = ['8', '7', '6', '5', '4', '3', '2', '1']
        text_color = '#000000'

        for i, r in enumerate(ranks):
            bbox = font.getbbox(r)
            w = bbox[2] - bbox[0]
            h = bbox[3] - bbox[1]
            y_center = margin_top + i * square_size + square_size // 2
            x_center = margin_left // 2
            draw.text((x_center - w // 2, y_center - h // 2 - bbox[1]), r, fill=text_color, font=font)

        for i, f_char in enumerate(files):
            bbox = font.getbbox(f_char)
            w = bbox[2] - bbox[0]
            h = bbox[3] - bbox[1]
            x_center = margin_left + i * square_size + square_size // 2
            y_center = margin_top + 1600 + margin_bottom // 2
            draw.text((x_center - w // 2, y_center - h // 2 - bbox[1]), f_char, fill=text_color, font=font)

    final_rgb = final_img.convert('RGB')
    final_pal = final_rgb.quantize(colors=256, method=Image.Quantize.MEDIANCUT)
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    final_pal.save(output_path, format='PNG', optimize=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--config', default='templates/config.json')
    parser.add_argument('--fens', required=True, help='JSON file containing dict of id -> FEN')
    parser.add_argument('--outdir', default='diagrams')
    args = parser.parse_args()

    with open(args.config, 'r', encoding='utf-8') as f:
        config = json.load(f)

    with open(args.fens, 'r', encoding='utf-8') as f:
        fens = json.load(f)

    for name, fen_data in fens.items():
        if isinstance(fen_data, dict) and 'fen' not in fen_data:
            continue
        fen_str = fen_data['fen'] if isinstance(fen_data, dict) else fen_data
        create_board(fen_str, os.path.normpath(os.path.join(args.outdir, f'{name}.png')), config)
    print(f'Rendered boards into {args.outdir}')
