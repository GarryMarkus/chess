import os
import json
from render_boards import create_board

def main():
    config_path = 'templates/config.json'
    with open(config_path, 'r', encoding='utf-8') as f:
        config = json.load(f)

    out_dir = 'chapters/yusupov_fundamentals_1/Chapter09_Mate_in_two_moves/build/diagrams'
    os.makedirs(out_dir, exist_ok=True)

    # 1. Render book diagrams
    diag_path = 'chapters/yusupov_fundamentals_1/Chapter09_Mate_in_two_moves/diagrams.json'
    with open(diag_path, 'r', encoding='utf-8') as f:
        diagrams = json.load(f)

    for name, data in diagrams.items():
        fen = data['fen'] if isinstance(data, dict) else data
        dest = os.path.join(out_dir, f'{name}.png')
        create_board(fen, dest, config)
        print(f'Rendered {name} -> {dest}')

    # 2. Render lichess exercises
    lic_path = 'chapters/yusupov_fundamentals_1/Chapter09_Mate_in_two_moves/lichess_exercises.json'
    with open(lic_path, 'r', encoding='utf-8') as f:
        lichess = json.load(f)

    for idx, p in enumerate(lichess, 1):
        fen = p['fen']
        name = f'lic-{idx}'
        dest = os.path.join(out_dir, f'{name}.png')
        create_board(fen, dest, config)
        print(f'Rendered {name} -> {dest}')

    print(f'\nSuccessfully rendered {len(diagrams) + len(lichess)} boards into {out_dir}')

if __name__ == '__main__':
    main()
