import os
import json
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_boards import create_board

def main():
    config_path = 'templates/config.json'
    with open(config_path, 'r', encoding='utf-8') as f:
        config = json.load(f)

    # 1. Render theory and book exercises from diagrams.json
    with open('chapters/yusupov_fundamentals_1/Chapter10_The_opposition/diagrams.json', 'r', encoding='utf-8') as f:
        diagrams = json.load(f)

    out_dir = 'chapters/yusupov_fundamentals_1/Chapter10_The_opposition/build/diagrams'
    os.makedirs(out_dir, exist_ok=True)

    for name, data in diagrams.items():
        fen = data['fen']
        out_file = os.path.join(out_dir, f'{name}.png')
        print(f'Rendering {name} -> {out_file}')
        create_board(fen, out_file, config)

    # 2. Render lichess exercises
    with open('chapters/yusupov_fundamentals_1/Chapter10_The_opposition/lichess_exercises.json', 'r', encoding='utf-8') as f:
        lichess = json.load(f)

    for idx, p in enumerate(lichess, 1):
        fen = p['fen']
        out_file = os.path.join(out_dir, f'lic-{idx}.png')
        print(f'Rendering lic-{idx} -> {out_file}')
        create_board(fen, out_file, config)

    print(f'Successfully rendered all {len(diagrams) + len(lichess)} boards into {out_dir}')

if __name__ == '__main__':
    main()
