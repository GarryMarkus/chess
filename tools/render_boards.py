import os
import json
import argparse
from PIL import Image, ImageDraw, ImageFont

def create_board(fen, output_path, config):
    board_path = config.get('board_image', 'resources/assets/custom_yellow/yellow.png')
    board_img = Image.open(board_path).convert('RGBA')
    piece_map = config.get('piece_mapping', {})
    pieces_dir = config.get('pieces_dir', 'resources/assets/custom_yellow/pieces')
    
    fen_board = fen.split(' ')[0]
    rows = fen_board.split('/')
    square_size = 200
    piece_size = 190
    offset = (square_size - piece_size) // 2
    
    for row_idx, row_str in enumerate(rows):
        col_idx = 0
        for char in row_str:
            if char.isdigit():
                col_idx += int(char)
            else:
                if char in piece_map:
                    piece_file = os.path.join(pieces_dir, piece_map[char])
                    if os.path.exists(piece_file):
                        piece_img = Image.open(piece_file).convert('RGBA')
                        piece_img = piece_img.resize((piece_size, piece_size), Image.Resampling.LANCZOS)
                        board_img.paste(piece_img, (col_idx * square_size + offset, row_idx * square_size + offset), piece_img)
                col_idx += 1
                
    margin_top = 10
    margin_right = 10
    margin_bottom = 90
    margin_left = 90
    
    width = 1600 + margin_left + margin_right
    height = 1600 + margin_top + margin_bottom
    
    final_img = Image.new('RGBA', (width, height), (260, 260, 260, 260))
    final_img.paste(board_img, (margin_left, margin_top))
    
    draw = ImageDraw.Draw(final_img)
    # Add thin, crisp black border just around the 8x8 squares
    draw.rectangle([margin_left-2, margin_top-2, margin_left+1600+1, margin_top+1600+1], outline='black', width=4)
    
    # Add coordinates
    try:
        font = ImageFont.truetype('resources/assets/custom_yellow/lmroman10-bold.otf', 60)
    except:
        font = ImageFont.load_default()
        
    files = ['a','b','c','d','e','f','g','h']
    ranks = ['8','7','6','5','4','3','2','1']
    
    text_color = '#000000'
    
    # Draw ranks (left side only)
    for i, r in enumerate(ranks):
        bbox = font.getbbox(r)
        w = bbox[2] - bbox[0]
        h = bbox[3] - bbox[1]
        y_center = margin_top + i * square_size + square_size // 2
        x_center = margin_left // 2
        draw.text((x_center - w//2, y_center - h//2 - bbox[1]), r, fill=text_color, font=font)
        
    # Draw files (bottom side only)
    for i, f_char in enumerate(files):
        bbox = font.getbbox(f_char)
        w = bbox[2] - bbox[0]
        h = bbox[3] - bbox[1]
        x_center = margin_left + i * square_size + square_size // 2
        y_center = margin_top + 1600 + margin_bottom // 2
        draw.text((x_center - w//2, y_center - h//2 - bbox[1]), f_char, fill=text_color, font=font)
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    final_img.save(output_path)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--config', default='templates/config.json')
    parser.add_argument('--fens', required=True, help='JSON file containing dict of id -> FEN')
    parser.add_argument('--outdir', default='diagrams')
    args = parser.parse_args()
    
    with open(args.config, 'r') as f:
        config = json.load(f)
        
    with open(args.fens, 'r') as f:
        fens = json.load(f)
        
    for name, fen_data in fens.items():
        fen_str = fen_data['fen'] if isinstance(fen_data, dict) else fen_data
        create_board(fen_str, os.path.normpath(os.path.join(args.outdir, f'{name}.png')), config)
    print(f'Rendered {len(fens)} boards into {args.outdir}')
