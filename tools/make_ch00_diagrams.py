import os
import json
import chess
from render_boards import create_board

def build_london_ch00():
    diagrams = {}

    # 0-1: London System Setup
    b = chess.Board()
    for m in '1.d4 d5 2.Bf4 Nf6 3.e3 e6 4.Nbd2 Be7 5.Bd3 O-O 6.c3 b6 7.Qe2 Bb7 8.Ngf3'.split():
        if '.' in m: m = m.split('.')[-1]
        if m: b.push_san(m)
    diagrams['0-1'] = {
        'title': 'The London System Setup (after 8.Ngf3)',
        'fen': b.fen(),
        'to_move': 'Black',
        'source': 'Theory Overview',
        'caption': 'The classical London pyramid (c3-d4-e3) with Bf4 mobilized before closing the pawn structure.'
    }

    # 0-2: Blackburne - Harmonist after 10.Qh3! Re8
    b = chess.Board()
    game_moves = '1.Nf3 d5 2.d4 Nf6 3.Bf4 e6 4.e3 Be7 5.Bd3 O-O 6.Nbd2 b6 7.Ne5 Bb7 8.Qf3 c5 9.c3 Nbd7 10.Qh3 Re8'.split()
    for m in game_moves:
        if '.' in m: m = m.split('.')[-1]
        if m: b.push_san(m)
    diagrams['0-2'] = {
        'title': 'Blackburne - Harmonist (after 10...Re8)',
        'fen': b.fen(),
        'to_move': 'White',
        'source': 'Model Game 1: Blackburne - Harmonist',
        'caption': 'White launches the thematic kingside queen battery, aiming at h7 and preparing the knight leap.'
    }

    # 0-3: Blackburne - Harmonist after 18.Nxf7!
    b = chess.Board()
    moves_up_to_18 = ('1.Nf3 d5 2.d4 Nf6 3.Bf4 e6 4.e3 Be7 5.Bd3 O-O 6.Nbd2 b6 7.Ne5 Bb7 8.Qf3 c5 9.c3 Nbd7 '
                      '10.Qh3 Re8 11.Ndf3 Ne4 12.Nxd7 Qxd7 13.Ne5 Qd8 14.f3 Nf6 15.Ng4 g6 16.Bb5 Nd7 '
                      '17.Nh6+ Kg7 18.Nxf7').split()
    for m in moves_up_to_18:
        if '.' in m: m = m.split('.')[-1]
        if m: b.push_san(m)
    diagrams['0-3'] = {
        'title': 'Blackburne - Harmonist (after 18.Nxf7!)',
        'fen': b.fen(),
        'to_move': 'Black',
        'source': 'Model Game 1: Blackburne - Harmonist',
        'caption': '18.Nxf7! shatters Black\'s king defenses. If 18...Kxf7 19.Qxh7+ leads to a forced mate.'
    }

    # 0-4: Blackburne - Harmonist after 41...b5
    b = chess.Board()
    all_moves = ('1.Nf3 d5 2.d4 Nf6 3.Bf4 e6 4.e3 Be7 5.Bd3 O-O 6.Nbd2 b6 7.Ne5 Bb7 8.Qf3 c5 9.c3 Nbd7 '
                 '10.Qh3 Re8 11.Ndf3 Ne4 12.Nxd7 Qxd7 13.Ne5 Qd8 14.f3 Nf6 15.Ng4 g6 16.Bb5 Nd7 '
                 '17.Nh6+ Kg7 18.Nxf7 Bh4+ 19.Bg3 Kxf7 20.Bxh4 Qc8 21.Bg3 Kg8 22.O-O a6 23.Bd3 e5 '
                 '24.Rae1 Qc6 25.e4 cxd4 26.exd5 Qc8 27.cxd4 Bxd5 28.dxe5 Qc5+ 29.Bf2 Qe7 30.f4 Bxa2 '
                 '31.Bh4 Qg7 32.Bc2 Rac8 33.Bb3+ Bxb3 34.Qxb3+ Kh8 35.Rd1 h6 36.Qh3 Rc7 37.Rd6 Kh7 '
                 '38.Rfd1 Nf8 39.Bf6 Qf7 40.R6d3 Qe6 41.g4 b5').split()
    for m in all_moves:
        if '.' in m: m = m.split('.')[-1]
        if m: b.push_san(m)
    diagrams['0-4'] = {
        'title': 'Blackburne - Harmonist (after 41...b5)',
        'fen': b.fen(),
        'to_move': 'White',
        'source': 'Model Game 1: Blackburne - Harmonist',
        'caption': 'White uncorks the final sacrifice 42.Qxh6+!, forcing mate next move after 42...Kxh6 43.Rh3#.'
    }

    # Checkpoints
    b_ex1 = chess.Board()
    for m in '1.Nf3 d5 2.d4 Nf6 3.Bf4 e6 4.e3 Be7 5.Bd3 O-O 6.Nbd2 b6 7.Ne5 Bb7 8.Qf3 c5 9.c3 Nbd7'.split():
        if '.' in m: m = m.split('.')[-1]
        b_ex1.push_san(m)
    diagrams['ex0-1'] = {
        'title': 'Exercise 0-1: Blackburne - Harmonist (Move 10)',
        'fen': b_ex1.fen(),
        'to_move': 'White',
        'source': 'Model Game 1: Blackburne - Harmonist',
        'caption': 'White to play. Deploy the aggressive queen maneuver that targets h7 and fixes Black\'s defenses.'
    }

    b_ex2 = b_ex1.copy()
    b_ex2.push_san('Qh3')
    b_ex2.push_san('Re8')
    diagrams['ex0-2'] = {
        'title': 'Exercise 0-2: Blackburne - Harmonist (Move 11)',
        'fen': b_ex2.fen(),
        'to_move': 'White',
        'source': 'Model Game 1: Blackburne - Harmonist',
        'caption': 'White to play. Find the key knight mobilization that prepares destructive leaps into f7 and g5.'
    }

    b_ex3 = chess.Board()
    for m in moves_up_to_18[:-1]:
        if '.' in m: m = m.split('.')[-1]
        b_ex3.push_san(m)
    diagrams['ex0-3'] = {
        'title': 'Exercise 0-3: Blackburne - Harmonist (Move 18)',
        'fen': b_ex3.fen(),
        'to_move': 'White',
        'source': 'Model Game 1: Blackburne - Harmonist',
        'caption': 'White to play. Deliver the tactical knight sacrifice that blows open Black\'s king shelter.'
    }

    diagrams['ex0-4'] = {
        'title': 'Exercise 0-4: Blackburne - Harmonist (Move 42)',
        'fen': b.fen(),
        'to_move': 'White',
        'source': 'Model Game 1: Blackburne - Harmonist',
        'caption': 'White to play. Conclude the attack with a spectacular queen sacrifice forcing checkmate.'
    }

    lic_path = 'chapters/lakdawala_london_system/Chapter00_Introduction_and_Blackburne_Attack/lichess_exercises.json'
    with open(lic_path, 'r', encoding='utf-8') as f:
        lic = json.load(f)
    for i, ex in enumerate(lic, 1):
        diagrams[f'lic-{i}'] = {
            'title': f'Lichess Drill #{i} ({ex["to_move"]} to play)',
            'fen': ex['fen'],
            'to_move': ex['to_move'],
            'rating': ex['rating'],
            'source': f'Lichess Tactical Drill #{ex["id"]}',
            'caption': f'Rating: {ex["rating"]} | {ex["to_move"]} to play.'
        }

    out_json = 'chapters/lakdawala_london_system/Chapter00_Introduction_and_Blackburne_Attack/diagrams.json'
    with open(out_json, 'w', encoding='utf-8') as f:
        json.dump(diagrams, f, indent=2)
    print(f'Wrote {len(diagrams)} London diagrams to {out_json}')

    out_dir = 'chapters/lakdawala_london_system/Chapter00_Introduction_and_Blackburne_Attack/build/diagrams'
    with open('templates/config.json', 'r') as f:
        config = json.load(f)
    for name, data in diagrams.items():
        fen = data['fen']
        create_board(fen, os.path.join(out_dir, f'{name}.png'), config)
    print(f'Rendered all London diagrams to {out_dir}')


def build_1d6_ch00():
    diagrams = {}

    # 0-1: 1...d6 Tabiya after 1.e4 d6 2.d4 Nf6 3.Nc3 c6
    b = chess.Board()
    for m in '1.e4 d6 2.d4 Nf6 3.Nc3 c6'.split():
        if '.' in m: m = m.split('.')[-1]
        b.push_san(m)
    diagrams['0-1'] = {
        'title': 'The Universal 1...d6 Starting Tabiya (after 3...c6)',
        'fen': b.fen(),
        'to_move': 'White',
        'source': 'Theory Overview',
        'caption': 'The fluid starting position of the 1...d6 complex. Black prepares either 4...Bg4! or central counter-strikes.'
    }

    # 0-2: Vasiukov - Pribyl after 12.Rab1 (before 12...Qa6!)
    b = chess.Board()
    moves_to_12 = ('1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.Nf3 Bg4 5.Be2 e6 6.O-O Be7 7.Ng5 Bxe2 8.Qxe2 h6 '
                   '9.Nf3 d5 10.e5 Nfd7 11.Bf4 Qb6 12.Rab1').split()
    for m in moves_to_12:
        if '.' in m: m = m.split('.')[-1]
        b.push_san(m)
    diagrams['0-2'] = {
        'title': 'Vasiukov - Pribyl (after 12.Rab1)',
        'fen': b.fen(),
        'to_move': 'Black',
        'source': 'Model Game 1: Vasiukov - Pribyl',
        'caption': 'Black uncoils the thematic queen maneuver 12...Qa6!, offering a favorable queen exchange.'
    }

    # 0-3: Vasiukov - Pribyl after 16...Qa5!? (before 17.Nxd5!)
    b = chess.Board()
    moves_to_16 = ('1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.Nf3 Bg4 5.Be2 e6 6.O-O Be7 7.Ng5 Bxe2 8.Qxe2 h6 '
                   '9.Nf3 d5 10.e5 Nfd7 11.Bf4 Qb6 12.Rab1 Qa6 13.Qd1 c5 14.dxc5 Bxc5 15.b4 Be7 '
                   '16.b5 Qa5').split()
    for m in moves_to_16:
        if '.' in m: m = m.split('.')[-1]
        b.push_san(m)
    diagrams['0-3'] = {
        'title': 'Vasiukov - Pribyl (after 16...Qa5)',
        'fen': b.fen(),
        'to_move': 'White',
        'source': 'Model Game 1: Vasiukov - Pribyl',
        'caption': 'Critical moment: White must choose between calm consolidation and the wild sacrifice 17.Nxd5!.'
    }

    # 0-4: Vasiukov - Pribyl after 35.Kg3 (before 35...Nb7!)
    b = chess.Board()
    moves_to_35 = ('1.e4 d6 2.d4 Nf6 3.Nc3 c6 4.Nf3 Bg4 5.Be2 e6 6.O-O Be7 7.Ng5 Bxe2 8.Qxe2 h6 '
                   '9.Nf3 d5 10.e5 Nfd7 11.Bf4 Qb6 12.Rab1 Qa6 13.Qd1 c5 14.dxc5 Bxc5 15.b4 Be7 '
                   '16.b5 Qa5 17.Nxd5 exd5 18.e6 fxe6 19.Nd4 O-O 20.Nxe6 Nf6 21.Nxf8 Bxf8 22.c4 Qxa2 '
                   '23.cxd5 Qxd5 24.Qc2 Nbd7 25.Rfd1 Qf7 26.Bd6 Nb6 27.Bxf8 Rxf8 28.Qb3 Ne4 '
                   '29.f3 Qxb3 30.Rxb3 Nc5 31.Rb4 Rf5 32.Ra1 Nc8 33.h4 Rd5 34.Kh2 b6 35.Kg3').split()
    for m in moves_to_35:
        if '.' in m: m = m.split('.')[-1]
        b.push_san(m)
    diagrams['0-4'] = {
        'title': 'Vasiukov - Pribyl (after 35.Kg3)',
        'fen': b.fen(),
        'to_move': 'Black',
        'source': 'Model Game 1: Vasiukov - Pribyl',
        'caption': 'Black initiates the decisive knight regrouping 35...Nb7! targeting White\'s isolated b5 pawn.'
    }

    # Checkpoints
    b_ex1 = chess.Board()
    for m in moves_to_12:
        if '.' in m: m = m.split('.')[-1]
        b_ex1.push_san(m)
    diagrams['ex0-1'] = {
        'title': 'Exercise 0-1: Vasiukov - Pribyl (Move 12)',
        'fen': b_ex1.fen(),
        'to_move': 'Black',
        'source': 'Model Game 1: Vasiukov - Pribyl',
        'caption': 'Black to play. Find the strategic queen maneuver that neutralizes White\'s attacking potential.'
    }

    diagrams['ex0-2'] = {
        'title': 'Exercise 0-2: Vasiukov - Pribyl (Move 17)',
        'fen': b.fen(),
        'to_move': 'White',
        'source': 'Model Game 1: Vasiukov - Pribyl',
        'caption': 'White to play. Evaluate the critical central piece sacrifice on d5.'
    }

    diagrams['ex0-3'] = {
        'title': 'Exercise 0-3: Vasiukov - Pribyl (Move 35)',
        'fen': b.fen(),
        'to_move': 'Black',
        'source': 'Model Game 1: Vasiukov - Pribyl',
        'caption': 'Black to play. Plan the winning knight route to target White\'s overextended pawn on b5.'
    }

    b_ex4 = b.copy()
    b_ex4.push_san('Nb7')
    b_ex4.push_san('Rc1')
    b_ex4.push_san('Rc5')
    b_ex4.push_san('Re1')
    b_ex4.push_san('Nbd6')
    b_ex4.push_san('Reb1')
    b_ex4.push_san('Ne7')
    b_ex4.push_san('Kh3')
    b_ex4.push_san('Nd5')
    b_ex4.push_san('R4b3')
    diagrams['ex0-4'] = {
        'title': 'Exercise 0-4: Vasiukov - Pribyl (Move 40)',
        'fen': b_ex4.fen(),
        'to_move': 'Black',
        'source': 'Model Game 1: Vasiukov - Pribyl',
        'caption': 'Black to play. Deliver the decisive tactical strike that wins the b5-pawn cleanly.'
    }

    lic_path = 'chapters/lakdawala_1_d6/Chapter00_Introduction_and_Format/lichess_exercises.json'
    with open(lic_path, 'r', encoding='utf-8') as f:
        lic = json.load(f)
    for i, ex in enumerate(lic, 1):
        diagrams[f'lic-{i}'] = {
            'title': f'Lichess Drill #{i} ({ex["to_move"]} to play)',
            'fen': ex['fen'],
            'to_move': ex['to_move'],
            'rating': ex['rating'],
            'source': f'Lichess Tactical Drill #{ex["id"]}',
            'caption': f'Rating: {ex["rating"]} | {ex["to_move"]} to play.'
        }

    out_json = 'chapters/lakdawala_1_d6/Chapter00_Introduction_and_Format/diagrams.json'
    with open(out_json, 'w', encoding='utf-8') as f:
        json.dump(diagrams, f, indent=2)
    print(f'Wrote {len(diagrams)} 1...d6 diagrams to {out_json}')

    out_dir = 'chapters/lakdawala_1_d6/Chapter00_Introduction_and_Format/build/diagrams'
    with open('templates/config.json', 'r') as f:
        config = json.load(f)
    for name, data in diagrams.items():
        fen = data['fen']
        create_board(fen, os.path.join(out_dir, f'{name}.png'), config)
    print(f'Rendered all 1...d6 diagrams to {out_dir}')


if __name__ == '__main__':
    print('Building London Chapter 00 diagrams...')
    build_london_ch00()
    print('\nBuilding 1...d6 Chapter 00 diagrams...')
    build_1d6_ch00()
    print('All diagrams built and rendered!')
