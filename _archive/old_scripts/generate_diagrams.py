import os
from PIL import Image

def fen_to_image(fen, output_path):
    board_img = Image.open('assests/yellow.png').convert('RGBA')
    piece_map = {
        'P': 'wP.png', 'N': 'wN.png', 'B': 'wB.png', 'R': 'wR.png', 'Q': 'wQ.png', 'K': 'wK.png',
        'p': 'bP.png', 'n': 'bN.png', 'b': 'bB.png', 'r': 'bR.png', 'q': 'bQ.png', 'k': 'bK.png'
    }
    
    fen_board = fen.split(' ')[0]
    rows = fen_board.split('/')
    
    square_size = 200
    offset = 25 # (200 - 150) / 2
    
    for row_idx, row_str in enumerate(rows):
        col_idx = 0
        for char in row_str:
            if char.isdigit():
                col_idx += int(char)
            else:
                piece_file = os.path.join('assests', 'pieces', piece_map[char])
                if os.path.exists(piece_file):
                    piece_img = Image.open(piece_file).convert('RGBA')
                    x = col_idx * square_size + offset
                    y = row_idx * square_size + offset
                    board_img.paste(piece_img, (x, y), piece_img)
                col_idx += 1
                
    # Resize to a reasonable size for PDF (e.g., 600x600 or 800x800)
    board_img = board_img.resize((800, 800), Image.Resampling.LANCZOS)
    board_img.save(output_path)

# Dictionary of FENs for the theory part
theory_fens = {
    'back_rank_mate': '6k1/5ppp/8/8/8/8/8/4R1K1 w - - 0 1',
    'smothered_mate': '6rk/5Npp/8/8/8/8/8/6K1 b - - 0 1',
    'anastasia_mate': '6rk/5Npp/8/8/8/8/8/6K1 b - - 0 1', # wait, this is smothered. Anastasia: 
    # Anastasia: N on e7, h-file open, R on h-file. e.g. 5r1k/4N1pp/8/8/8/8/7r/6K1 b - -
    # Let's use correct FENs.
}

correct_theory_fens = {
    'back_rank': '6k1/5ppp/8/8/8/8/8/1R4K1 w - - 0 1',
    'smothered': '6rk/6pp/8/6N1/8/8/8/6K1 w - - 0 1', # Before mate: Nf7#
    'smothered_mate': '6rk/5Npp/8/8/8/8/8/6K1 b - - 0 1',
    'anastasia': 'r6k/p3N1pp/8/8/8/8/7R/6K1 w - - 0 1', # Before mate: Rxh7+
    'arabian': '7k/R7/5N2/8/8/8/8/6K1 w - - 0 1', # Mate in 1: Rh7#
    'boden': '2kr3r/pp1n1ppp/2p5/8/3P1b2/2N1q3/PP2B1PP/1R2K2R b K - 0 1' # complex, let's use simpler
}

# Simplified theory FENs
theory = {
    'back_rank': '6k1/5ppp/8/8/8/8/8/4R1K1 w - - 0 1', # Re8#
    'smothered': '6rk/5Npp/8/8/8/8/8/7K b - - 0 1',
    'arabian': '7k/R7/5N2/8/8/8/8/7K w - - 0 1',
    'epaulette': '4k3/3R1R2/8/8/8/8/8/7K w - - 0 1'
}

for name, fen in theory.items():
    fen_to_image(fen, f'Module 1 - Mating Motifs/diagrams/theory_{name}.png')

# Puzzle FENs
puzzles = [
    {'id': 1, 'fen': '1k1r1br1/ppp5/3p1q2/4BP2/6P1/3Q1P1p/PPP5/3RR1K1 b - - 0 26', 'rating': 800},
    {'id': 2, 'fen': 'r7/7k/6qp/p2Q4/N7/P7/1B2n1PP/7K w - - 5 37', 'rating': 869},
    {'id': 3, 'fen': '3rkb1r/ppp2ppp/2n2n2/1B2p3/6b1/5N2/PPP2PPP/RNB1K2R w KQk - 0 9', 'rating': 927},
    {'id': 4, 'fen': '2k5/p1p5/r6q/3b4/8/3P4/PPP2P1P/R1B2RK1 w - - 0 31', 'rating': 981},
    {'id': 5, 'fen': '2kr3r/ppp3pp/2n3q1/1QN1nb2/8/2P4P/P1P3P1/R4R1K b - - 9 20', 'rating': 1047},
    {'id': 6, 'fen': 'r5k1/2p2ppp/1q6/2p1P3/r7/5QB1/P4PPP/R5K1 b - - 0 27', 'rating': 1118},
    {'id': 7, 'fen': '1r5r/k1p2p2/p2p4/2nQ2p1/7p/R3P3/1qP2PPP/R5KN w - - 4 27', 'rating': 1179},
    {'id': 8, 'fen': '8/p3R2p/1p3pk1/6p1/3r1nPq/1BQ4P/PP3P1K/8 w - - 2 34', 'rating': 1275},
    {'id': 9, 'fen': '2krr3/pppnQ1pp/8/3p4/8/2qP4/P1P2PPP/1RBK1B1R w - - 1 15', 'rating': 1385},
    {'id': 10, 'fen': '5bk1/1bN1ppn1/6p1/4Q1P1/2BB4/1P6/P2K4/7q b - - 5 42', 'rating': 1538}
]

for p in puzzles:
    fen_to_image(p['fen'], f"Module 1 - Mating Motifs/diagrams/puzzle_{p['id']}.png")

print('Diagrams generated successfully!')
