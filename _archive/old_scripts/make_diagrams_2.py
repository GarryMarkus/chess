from PIL import Image, ImageDraw, ImageFont
import os

def create_board(fen, output_path, flip=False):
    # Same drawing logic as previous session
    board_img = Image.open('assests/yellow.png').convert('RGBA')
    piece_map = {
        'P': 'wP.png', 'N': 'wN.png', 'B': 'wB.png', 'R': 'wR.png', 'Q': 'wQ.png', 'K': 'wK.png',
        'p': 'bP.png', 'n': 'bN.png', 'b': 'bB.png', 'r': 'bR.png', 'q': 'bQ.png', 'k': 'bK.png'
    }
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
                piece_file = os.path.join('assests', 'pieces', piece_map[char])
                if os.path.exists(piece_file):
                    piece_img = Image.open(piece_file).convert('RGBA')
                    piece_img = piece_img.resize((piece_size, piece_size), Image.Resampling.LANCZOS)
                    # Paste with transparency
                    board_img.paste(piece_img, (col_idx * square_size + offset, row_idx * square_size + offset), piece_img)
                col_idx += 1
                
    margin = 140
    new_size = 1600 + 2 * margin
    final_img = Image.new('RGB', (new_size, new_size), 'white')
    final_img.paste(board_img, (margin, margin))
    
    draw = ImageDraw.Draw(final_img)
    border_width = 10
    draw.rectangle(
        [margin - border_width, margin - border_width, margin + 1600 + border_width - 1, margin + 1600 + border_width - 1],
        outline='black', width=border_width
    )
    
    try:
        font = ImageFont.truetype('georgia.ttf', 90)
    except:
        font = ImageFont.load_default()
            
    letters = 'abcdefgh'
    for i, letter in enumerate(letters):
        x = margin + i * square_size + square_size // 2 - 25
        draw.text((x, 15), letter, fill='black', font=font)
        draw.text((x, margin + 1600 + 20), letter, fill='black', font=font)
        
    for i in range(8):
        y = margin + i * square_size + square_size // 2 - 45
        num = str(8 - i)
        draw.text((40, y), num, fill='black', font=font)
        draw.text((margin + 1600 + 40, y), num, fill='black', font=font)
        
    final_img = final_img.convert('L')
    final_img = final_img.resize((800, 800), Image.Resampling.LANCZOS)
    final_img.save(output_path)

fens = {
    '1-11': '5rk1/q1p1r1pp/bpnpp2B/pnP1pP1Q/P1P1P3/2N4P/1P3P1K/1R4R1 w - - 0 1', # Fixed R on e7 instead of empty
    '1-12': '2kr3r/ppp3pp/1n1q4/5b2/2B1P3/1P1Q4/PP1N1P1P/2KR3R b - - 0 1',
    '1-13': '1kR1bnr1/ppp1nppp/1p1b4/4P3/3B4/1N3N1P/PPP1Q1P1/1K1R1B1R w - - 0 1', # Fixed R on c8
}

for name, fen in fens.items():
    create_board(fen, f'Module 1 - Mating Motifs/diagrams/{name}.png')

