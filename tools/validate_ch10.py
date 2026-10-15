import chess
import json
import os

diagrams = {
    '10-1': {
        'fen': '8/1k6/1p6/1K6/2P5/8/P7/8 w - - 0 1',
        'to_move': 'White',
        'title': 'Diagram 10-1: Example 1 (+-)',
        'lines': [
            ['a3', 'Kc7', 'Ka6', 'Kc6', 'a4', 'Kc7', 'Ka7', 'Kc6', 'Kb8', 'Kd6', 'Kb7', 'Kc5', 'Kc7', 'Kxc4', 'Kxb6'],
            ['a3', 'Kc7', 'Ka6', 'Kc6', 'a4', 'Kc7', 'Ka7', 'Kc6', 'Kb8', 'Kc5', 'Kb7'],
            ['a3', 'Ka7', 'Kc6', 'Ka6', 'a4', 'Ka7', 'Kc7', 'Ka6', 'Kb8', 'Ka5', 'Kb7'],
            ['a4', 'Kc7', 'Ka6', 'Kc6', 'Ka7', 'Kc7'],
            ['a4', 'Ka7', 'a5', 'bxa5', 'Kxa5']
        ]
    },
    '10-2': {
        'fen': '8/K1k5/1p6/8/P1P5/8/8/8 w - - 0 4',
        'to_move': 'White',
        'title': 'Diagram 10-2: Example 1 continued',
        'lines': [
            ['Ka8', 'Kc8'],
            ['Ka8', 'Kc6', 'Kb8', 'Kc5', 'Kb7']
        ]
    },
    '10-3': {
        'fen': '8/8/Kpk5/8/P1P5/8/8/8 b - - 0 3',
        'to_move': 'Black',
        'title': 'Diagram 10-3: Example 1 continued',
        'lines': [
            ['Kc7', 'Ka7', 'Kc6', 'Kb8', 'Kd6', 'Kb7', 'Kc5', 'Kc7', 'Kxc4', 'Kxb6'],
            ['Kc7', 'Ka7', 'Kc6', 'Kb8', 'Kc5', 'Kb7']
        ]
    },
    '10-4': {
        'fen': '4k3/8/8/1p5p/1P5P/8/8/4K3 w - - 0 1',
        'to_move': 'White',
        'title': 'Diagram 10-4: Example 2 (+-), J. Capablanca 1921',
        'lines': [
            ['Ke2', 'Ke7', 'Ke3', 'Ke6', 'Ke4'],
            ['Ke2', 'Kd7', 'Kd3', 'Kc6', 'Ke4'],
            ['Ke2', 'Kd8', 'Kf3', 'Ke7', 'Ke3', 'Ke6', 'Ke4'],
            ['Ke2', 'Kd8', 'Kf3', 'Ke7', 'Ke3', 'Kd6', 'Kd4']
        ]
    },
    '10-5': {
        'fen': '8/8/4k3/1p5p/1P2K2P/8/8/8 b - - 0 3',
        'to_move': 'Black',
        'title': 'Diagram 10-5: Example 2 continued',
        'lines': [
            # Variation A
            ['Kf6', 'Kf4', 'Kg6', 'Ke5', 'Kg7', 'Kf5', 'Kh6', 'Kf6', 'Kh7', 'Kg5'],
            ['Kf6', 'Kf4', 'Ke6', 'Kg5', 'Kd5', 'Kxh5', 'Kc4', 'Kg5', 'Kxb4', 'h5', 'Kc4', 'h6', 'b4', 'h7', 'b3', 'h8=Q'],
            ['Kf6', 'Kd5', 'Kf5', 'Kc5', 'Kg4', 'Kxb5', 'Kxh4', 'Kc5', 'Kg4', 'b5', 'h4', 'b6', 'h3', 'b7', 'h2', 'b8=Q', 'h1=Q'],
            # Variation B
            ['Kd6', 'Kd4', 'Kc6', 'Ke5', 'Kb6', 'Kd5', 'Kb7', 'Kc5', 'Ka6', 'Kc6', 'Ka7', 'Kxb5', 'Kb7', 'Kc5', 'Kc7', 'Kd5', 'Kb6', 'Ke5', 'Kb5', 'Kf5', 'Kxb4', 'Kg5', 'Kc5', 'Kxh5', 'Kd6', 'Kg6', 'Ke7', 'Kg7']
        ]
    },
    '10-6': {
        'fen': '8/8/8/4p1p1/8/5P2/6K1/3k4 w - - 0 1',
        'to_move': 'White',
        'title': 'Diagram 10-6: Example 3 (=), H. Neustadtl 1890',
        'lines': [
            ['Kh1', 'Ke1', 'Kg1', 'Ke2', 'Kg2', 'Ke3', 'Kg3', 'Kd2', 'Kh2', 'Kd3', 'Kh3'],
            ['Kh1', 'Ke1', 'Kg1', 'Ke2', 'Kg2', 'Ke3', 'Kg3', 'Kd4', 'Kg4'],
            ['Kh1', 'g4', 'Kg2', 'Kd2', 'fxg4', 'e4', 'g5', 'e3', 'g6', 'e2', 'g7', 'e1=Q', 'g8=Q'],
            ['Kf1', 'Kd2', 'Kf2', 'Kd3', 'Kg1', 'Ke3', 'Kg2', 'Ke2'],
            ['Kg3', 'Ke1', 'Kg2', 'Ke2', 'Kg3', 'Kf1', 'Kg4', 'Kf2']
        ]
    },
    '10-7': {
        'fen': '8/8/3k4/8/Pp6/1P6/6K1/8 w - - 0 1',
        'to_move': 'White',
        'title': 'Diagram 10-7: Example 4 (=)',
        'lines': [
            ['Kf3', 'Kd5', 'Kg3', 'Ke5', 'Kh3', 'Kd5', 'Kh4', 'Kd4', 'Kh5', 'Kd5', 'Kh6', 'Kd6', 'Kh7', 'Kd7', 'Kh8', 'Kd8', 'Kg7', 'Ke7', 'Kg6', 'Ke6', 'Kg5', 'Ke5', 'Kg4', 'Ke4', 'Kg3', 'Ke5', 'Kf3', 'Kd5', 'Ke3', 'Ke5', 'Kd3', 'Kd5', 'Ke3', 'Ke5', 'a5', 'Kd5', 'a6', 'Kc6', 'Kd4', 'Kb6', 'Kc4', 'Kxa6', 'Kxb4', 'Kb6'],
            ['Kf3', 'Kd5', 'Ke3', 'Ke5', 'Kd3', 'Kd5', 'Ke3', 'Ke5']
        ]
    },
    'ex10-1': {
        'fen': '8/3k2p1/8/5P2/8/8/8/1K6 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 10-1: J. Moravec 1952',
        'lines': [
            ['Kc2', 'Kd6', 'f6', 'gxf6', 'Kd2', 'Ke6', 'Ke2', 'Kf5', 'Kf3'],
            ['Kc2', 'Ke7', 'Kd3', 'Kf6', 'Ke4'],
            ['f6', 'gxf6', 'Kc2', 'Ke6', 'Kd3', 'Kf5'],
            ['Kc2', 'Kd6', 'Kd3', 'Ke5', 'Ke3', 'Kxf5', 'Kf3', 'Kg5', 'Kg3', 'g6']
        ]
    },
    'ex10-2': {
        'fen': '8/5p2/8/6Pk/5P2/8/8/7K w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 10-2: H. Mattison 1918',
        'lines': [
            ['g6', 'fxg6', 'f5', 'gxf5', 'Kg1', 'Kg5', 'Kf1', 'Kf4', 'Kf2'],
            ['Kg2', 'Kg4', 'Kf2', 'Kxf4', 'Kg2', 'Kxg5', 'Kg3', 'f6', 'Kf3', 'f5']
        ]
    },
    'ex10-3': {
        'fen': '8/5k2/3p4/3P4/2P5/6K1/8/8 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 10-3: I. Dritina 1907',
        'lines': [
            ['Kf3', 'Ke7', 'Kg4', 'Kf6', 'Kf4', 'Ke7', 'Kg5', 'Kf7', 'Kf5', 'Ke7', 'Kg6', 'Ke8', 'Kf6', 'Kd7', 'Kf7', 'Kd8', 'Ke6', 'Kc7', 'Ke7'],
            ['Kf3', 'Ke7', 'Kg4', 'Kf6', 'Kf4', 'Kg6', 'Ke4', 'Kf6', 'Kd4', 'Ke7', 'Kc3', 'Kd7', 'Kb4', 'Kc7', 'Ka5', 'Kb7', 'Kb5'],
            ['Kf4', 'Kf6', 'Ke4', 'Ke7', 'Kd4', 'Kd7', 'Kc3', 'Kc7', 'Kb4', 'Kb6']
        ]
    },
    'ex10-4': {
        'fen': '8/6k1/3K1p2/4p1p1/4P1P1/5P2/8/8 b - - 0 1',
        'to_move': 'Black',
        'title': 'Ex. 10-4: Theoretical pawn ending',
        'lines': [
            ['Kh6', 'Ke7', 'Kg7', 'Ke8', 'Kg8', 'Kd7', 'Kh7'],
            ['Kf7', 'Kd7', 'Kg6', 'Ke6', 'Kg7', 'Ke7', 'Kg6', 'Kf8', 'Kh6', 'Kf7'],
            ['Kg6', 'Ke6', 'Kg7', 'Ke7'],
            ['Kh7', 'Kd7', 'Kh6', 'Ke8', 'Kg7', 'Ke7', 'Kg6', 'Kf8']
        ]
    },
    'ex10-5': {
        'fen': '8/3k4/6p1/5pPp/3K1P1P/8/8/8 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 10-5: Theoretical pawn ending',
        'lines': [
            ['Kd5', 'Ke7', 'Ke5', 'Kf7', 'Kd6', 'Kf8', 'Ke6', 'Kg7', 'Ke7', 'Kg8', 'Kf6', 'Kh7', 'Kf7'],
            ['Kd5', 'Ke7', 'Ke5']
        ]
    },
    'ex10-6': {
        'fen': '8/2K3k1/6p1/5p1p/5P1P/6P1/8/8 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 10-6: Theoretical pawn ending',
        'lines': [
            ['Kc6', 'Kf6', 'Kd6', 'Kf7', 'Kd7', 'Kf6', 'Ke8', 'Kg7', 'Ke7', 'Kg8', 'Kf6', 'Kh7', 'Kf7', 'Kh6', 'Kg8', 'g5', 'fxg5+', 'Kg6', 'Kf8'],
            ['Kc6', 'Kf7', 'Kd7'],
            ['Kd6', 'Kf6', 'Kd7', 'Kf7']
        ]
    },
    'ex10-7': {
        'fen': '8/3k4/4p3/4K3/3P1P2/8/8/8 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 10-7: Theoretical pawn ending',
        'lines': [
            ['d5', 'exd5', 'Kxd5', 'Ke7', 'Ke5', 'Kf7', 'Kf5'],
            ['Kf6', 'Kd6', 'Kf7', 'Kd7']
        ]
    },
    'ex10-8': {
        'fen': '8/8/5Kpk/5p2/5P2/6P1/8/8 b - - 0 1',
        'to_move': 'Black',
        'title': 'Ex. 10-8: Theoretical pawn ending',
        'lines': [
            ['Kh7', 'Kf7', 'Kh6', 'Kg8', 'g5', 'Kf7', 'gxf4', 'gxf4', 'Kh7', 'Kf6', 'Kg8', 'Kxf5', 'Kf7'],
            ['Kh5', 'Kg7', 'g5', 'Kf6', 'gxf4', 'gxf4', 'Kg4', 'Ke5']
        ]
    },
    'ex10-9': {
        'fen': '8/8/8/1p6/1Pk5/1p6/1K6/8 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 10-9: F. Yates – S. Tartakower, Homburg 1927',
        'lines': [
            ['Ka3', 'b2', 'Ka2', 'b1=Q+', 'Kxb1', 'Kxb4', 'Kb2'],
            ['Kb1', 'Kxb4', 'Kb2', 'Ka4', 'Kb1', 'Ka3', 'Ka1', 'b2+', 'Kb1', 'b4']
        ]
    },
    'ex10-10': {
        'fen': '5k2/8/3P4/8/6K1/8/8/8 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 10-10: J. Ban 1949',
        'lines': [
            ['Kf5', 'Kf7', 'Ke5', 'Kf8', 'Kf6', 'Ke8', 'Ke6', 'Kd8', 'd7'],
            ['Kf5', 'Kf7', 'Ke5', 'Ke8', 'Ke6', 'Kd8', 'd7'],
            ['Kf4', 'Ke8', 'Ke5', 'Kd7']
        ]
    },
    'ex10-11': {
        'fen': '8/8/8/3p2k1/6q1/3R4/8/7K w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 10-11: H. Cohn 1927',
        'lines': [
            ['Rg3', 'd4', 'Kg2', 'd3', 'Kf1', 'Qxg3'],
            ['Rg3', 'Kf4', 'Rxg4+', 'Kxg4', 'Kg2', 'Kf4', 'Kf2', 'Ke4', 'Ke2', 'Kd4', 'Kd2'],
            ['Rg3', 'd4', 'Kg2', 'd3', 'Kf1', 'd2', 'Rxg4+', 'Kxg4', 'Ke2'],
            ['Rg3', 'd4', 'Kg2', 'd3', 'Kf1', 'Kf4', 'Rxg4+', 'Kxg4', 'Ke1'],
            ['Rg3', 'd4', 'Rxg4+', 'Kxg4', 'Kg2', 'd3', 'Kf2', 'Kf4', 'Kf1', 'Kf3', 'Ke1', 'Ke3', 'Kd1', 'd2']
        ]
    },
    'ex10-12': {
        'fen': '8/k1K5/p7/8/1P6/8/8/8 b - - 0 1',
        'to_move': 'Black',
        'title': 'Ex. 10-12: C. Salvioli 1887',
        'lines': [
            ['Ka8', 'Kb6', 'a5', 'Kxa5', 'Ka7', 'Kb5', 'Kb7'],
            ['Ka8', 'Kb6', 'a5', 'bxa5', 'Kb8'],
            ['Ka8', 'Kb6', 'a5', 'b5', 'Kb8', 'Kxa5', 'Kb7'],
            ['a5', 'b5', 'a4', 'b6+', 'Ka6', 'b7', 'a3', 'b8=Q', 'a2', 'Qb6#'],
            ['Ka8', 'Kb6', 'Kb8', 'Kxa6']
        ]
    }
}

if __name__ == '__main__':
    all_ok = True
    for name, d in diagrams.items():
        b = chess.Board(d['fen'])
        title = d['title']
        print(f'Checking {name} ({title})...')
        for line in d['lines']:
            b_test = b.copy()
            for san in line:
                try:
                    move = b_test.parse_san(san)
                    b_test.push(move)
                except Exception as e:
                    print(f'  ERROR in {name} move {san}: {e}')
                    all_ok = False

    if all_ok:
        print('\nALL 19 DIAGRAMS AND VARIATIONS VALIDATED WITH 100% LEGALITY!')
        out_dir = 'chapters/yusupov_fundamentals_1/Chapter10_The_opposition'
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, 'diagrams.json'), 'w', encoding='utf-8') as f:
            json.dump(diagrams, f, indent=2)
        print(f'Wrote {out_dir}/diagrams.json successfully!')
