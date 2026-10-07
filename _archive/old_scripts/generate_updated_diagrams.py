import os
from PIL import Image, ImageDraw, ImageFont

def fen_to_image(fen, output_path):
    board_img = Image.open('assests/yellow.png').convert('RGBA')
    piece_map = {
        'P': 'wP.png', 'N': 'wN.png', 'B': 'wB.png', 'R': 'wR.png', 'Q': 'wQ.png', 'K': 'wK.png',
        'p': 'bP.png', 'n': 'bN.png', 'b': 'bB.png', 'r': 'bR.png', 'q': 'bQ.png', 'k': 'bK.png'
    }
    fen_board = fen.split(' ')[0]
    rows = fen_board.split('/')
    square_size = 200
    piece_size = 190  # Increased piece size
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
                    board_img.paste(piece_img, (col_idx * square_size + offset, row_idx * square_size + offset), piece_img)
                col_idx += 1
                
    margin = 80
    new_size = 1600 + 2 * margin
    final_img = Image.new('RGB', (new_size, new_size), 'white')
    final_img.paste(board_img, (margin, margin))
    
    draw = ImageDraw.Draw(final_img)
    # Draw black border
    border_width = 10
    draw.rectangle(
        [margin - border_width, margin - border_width, margin + 1600 + border_width - 1, margin + 1600 + border_width - 1],
        outline='black', width=border_width
    )
    
    # Try to load a font, fallback to default
    try:
        font = ImageFont.truetype('arial.ttf', 50)
    except:
        font = ImageFont.load_default()
        
    # Draw coordinates
    letters = 'abcdefgh'
    for i, letter in enumerate(letters):
        x = margin + i * square_size + square_size // 2 - 15
        # Top
        draw.text((x, 15), letter, fill='black', font=font)
        # Bottom
        draw.text((x, margin + 1600 + 15), letter, fill='black', font=font)
        
    for i in range(8):
        y = margin + i * square_size + square_size // 2 - 25
        num = str(8 - i)
        # Left
        draw.text((25, y), num, fill='black', font=font)
        # Right
        draw.text((margin + 1600 + 25, y), num, fill='black', font=font)
        
    final_img = final_img.resize((800, 800), Image.Resampling.LANCZOS)
    final_img.save(output_path)

os.makedirs('Module 1 - Mating Motifs/diagrams', exist_ok=True)

fens = {
    '1-1': '6k1/8/p7/r1r1P1p1/3R2Pp/1p6/1P4P1/3R2K1 w - - 0 1',
    '1-2': 'r2r2k1/pb6/1p2pq2/n1QP4/2P5/8/P4PPP/2R1R1K1 w - - 0 1',
    '1-3': '1q4rk/6pp/8/3P4/1r3n2/R3N3/2B2PPP/5RK1 b - - 0 1',
    '1-4': '6k1/p4ppp/3p1p2/2p1r3/2Pn1qN1/P6P/1P1Q1PP1/2R1R1K1 b - - 0 1',
    '1-5': '6k1/5pp1/7p/5P2/r6P/1p3N1P/2r1nR1K/8 b - - 0 1',
    '1-11': 'r4rk1/pp1bn1pp/1q2pp2/3p4/3P4/P1NQN3/1PP2PPP/1R2R1K1 w - - 0 1',
    '1-12': '2kr3r/pp1n2p1/2p1pb2/8/4QB2/2P5/PP3PPP/2R1K2R w K - 0 1',
    'ex1-1': '3r1rk1/pp3ppp/3pn3/1qpN4/5PP1/P6Q/1PP5/1K1R4 w - - 0 1',
    'ex1-2': '6R1/2q1rR1k/1p1p1r1p/p3p3/2PP4/2P3Q1/PP3P2/2K3R1 w - - 0 1',
    'ex1-3': '2kr1bnr/pp1n1ppp/2p1p3/8/2BP1B2/2N2Q1P/PPP2PP1/R3K2R w KQ - 0 1',
    'ex1-4': '5rk1/p4Qnp/1p3Np1/2p5/3q4/6P1/PP3R1P/4R1K1 w - - 0 1',
    'ex1-5': 'r1b2rk1/ppb2ppp/2q5/8/1PN2n1Q/P7/1B3PPP/R4RK1 b - - 0 1',
    'ex1-6': '6rk/6p1/p4pRp/1pBpq2Q/8/P1P5/1P4P1/6K1 w - - 0 1',
    'ex1-7': 'r1n3k1/ppp2q1p/2ppr1pQ/5p2/8/2N4R/PPP3PP/5RK1 w - - 0 1',
    'ex1-8': '6rr/p5pk/6Rp/1p1q4/3p4/3P2R1/PP1Q2PP/7K w - - 0 1',
    'ex1-9': 'r4rk1/pppn3p/1q1p4/4NP2/1pP5/7R/PPP3PP/5R1K w - - 0 1',
    'ex1-10': 'k1r5/1p4pQ/p7/5n2/3nQ3/P7/1RPP1PPP/2B2RK1 b - - 0 1',
    'ex1-11': '5rk1/1p1br1p1/pqn1pp1p/3p4/3P4/P1NQN3/1PP2PPP/1R2R1K1 w - - 0 1',
    'ex1-12': '2kr3r/pp1n2p1/2p1pb2/8/4QB2/2P5/PP3PPP/2R1K2R w K - 0 1'
}

for name, fen in fens.items():
    fen_to_image(fen, f'Module 1 - Mating Motifs/diagrams/{name}.png')

print('Diagrams updated.')
