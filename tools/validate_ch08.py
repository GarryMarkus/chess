import chess
import json
import os

diagrams = {
    '8-1': {
        'fen': '3r4/1r3kp1/b4p2/p2p4/3b1P2/3P1BP1/P1R2NK1/3R4 b - - 0 1',
        'to_move': 'Black',
        'title': 'S.Tarrasch – A.Rubinstein, San Sebastian 1912',
        'lines': [
            ['Rb2', 'Rxb2', 'Bxb2', 'Rd2', 'Bd4', 'Nh3', 'Ke6', 'Rc2', 'Kd6', 'f5', 'Rc8', 'Bd1', 'Rxc2+', 'Bxc2', 'Ke5', 'g4', 'Be3', 'Kf3', 'Kd4']
        ]
    },
    '8-2': {
        'fen': '8/6p1/b4p2/p2p1P2/3k2P1/3PbK1N/P1B5/8 w - - 0 11',
        'to_move': 'White',
        'title': 'S.Tarrasch – A.Rubinstein, San Sebastian 1912',
        'lines': [
            ['Ke2', 'Bc1', 'Kd1', 'Bb2']
        ]
    },
    '8-3': {
        'fen': '8/p2B3k/1p6/1P6/7K/6Q1/6p1/5q2 w - - 0 1',
        'to_move': 'White',
        'title': 'P.Keres – R.Fischer, Curacao 1962',
        'lines': [
            ['Qe5', 'Qh1+', 'Bh3', 'Qxh3+', 'Kxh3', 'g1=Q', 'Qe7+', 'Kh8', 'Qf8+', 'Kh7', 'Qf7+'],
            ['Qe5', 'Qf2+', 'Kh3', 'g1=Q', 'Bf5+', 'Kh6', 'Qf6+', 'Kh5', 'Bg6+', 'Qxg6', 'Qg5+', 'Kxg5']
        ]
    },
    '8-4': {
        'fen': '4r2k/7p/2q5/2p1pQ2/8/P7/6PP/2R4K w - - 0 1',
        'to_move': 'White',
        'title': 'A.Nimzowitsch – V.Vukovic, Kecskemet 1927',
        'lines': [
            ['Qh5', 'Re7', 'Rd1', 'Qg6', 'Qf3', 'Kg7', 'Qd5']
        ]
    },
    '8-5': {
        'fen': '8/4r1kp/6q1/2pQp3/8/P7/6PP/3R3K b - - 0 4',
        'to_move': 'Black',
        'title': 'A.Nimzowitsch – V.Vukovic, Kecskemet 1927',
        'lines': [
            ['Qh5', 'Rd3', 'Qf7', 'Rg3+', 'Kh8', 'Qxc5', 'Qf1+', 'Qg1', 'Rf7', 'h3', 'e4', 'Kh2']
        ]
    },
    '8-6': {
        'fen': 'rn1q1rk1/pbp1bppp/1p3n2/3pN1B1/3P4/2NBP3/PP3PPP/R2QK2R b KQ - 0 9',
        'to_move': 'Black',
        'title': 'H.Pillsbury – G.Marco, Paris 1900',
        'lines': [
            ['Nbd7', 'f4', 'c5', 'O-O', 'c4', 'Bc2', 'a6', 'Qf3', 'b5', 'Qh3', 'g6']
        ]
    },
    '8-7': {
        'fen': 'r2q1rk1/1b1nbp1p/p4np1/1p1pN1B1/2pP1P2/2N1P2Q/PPB3PP/R4RK1 w - - 0 15',
        'to_move': 'White',
        'title': 'H.Pillsbury – G.Marco, Paris 1900',
        'lines': [
            ['f5', 'b4', 'fxg6', 'hxg6', 'Qh4', 'bxc3', 'Nxd7', 'Qxd7', 'Rxf6', 'a5', 'Raf1', 'Ra6']
        ]
    },
    '8-8': {
        'fen': '5rk1/1b1qbp2/r4Rp1/p2p2B1/2pP3Q/2p1P3/PPB3PP/5RK1 w - - 2 21',
        'to_move': 'White',
        'title': 'H.Pillsbury – G.Marco, Paris 1900',
        'lines': [
            ['Bxg6', 'fxg6', 'Rxf8+', 'Bxf8', 'Rxf8+', 'Kxf8', 'Qh8+', 'Kf7', 'Qh7+', 'Ke8', 'Qxd7+']
        ]
    },
    'ex8-1': {
        'fen': '5r1k/pp2b1rp/8/6q1/3QR3/2pN4/P1P2RP1/6K1 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 8-1: B.Spassky – R.Fischer, Mar del Plata 1960',
        'lines': [
            ['Re5', 'Rd8', 'Qe4', 'Qh4', 'Rf4']
        ]
    },
    'ex8-2': {
        'fen': '1k1r3r/pp2b1p1/1q2p1p1/3pP3/bP6/8/P1NQ1PPP/R1B2RK1 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 8-2: A.Nimzowitsch – O.Duras, San Sebastian 1912',
        'lines': [
            ['Nd4', 'Rh5', 'Qd3', 'Rdh8', 'h3', 'g5', 'Be3', 'g4', 'Nf5', 'Bb5', 'Qa3', 'Qa6', 'Qxa6', 'Bxa6', 'Nxe7', 'Bxf1', 'Rxf1']
        ]
    },
    'ex8-3': {
        'fen': 'r1b1kb1r/4p2p/pqp1pnp1/3pB3/3N4/5N2/PPP2PPP/R2Q1RK1 w kq - 0 1',
        'to_move': 'White',
        'title': 'Ex. 8-3: R.Fischer – F.Olafsson, Belgrade 1959',
        'lines': [
            ['Ng5', 'Bh6', 'Ndxe6', 'Bxg5', 'Nxg5', 'O-O', 'Qd2', 'Bf5', 'Rae1']
        ]
    },
    'ex8-4': {
        'fen': 'r2q1rk1/pb1nbppp/1pp3n1/3pN3/3P4/2NBP1B1/PP3PPP/R2Q1RK1 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 8-4: A.Rubinstein – B.Nikolaev, Russian Ch, Kiev 1903',
        'lines': [
            ['f4', 'Ndxe5', 'fxe5', 'Bc8', 'Qh5', 'Be6', 'Ne2', 'Qd7', 'h3', 'Bd8', 'Nf4', 'Be7', 'Rac1', 'c5', 'Rf3', 'c4', 'Bb1', 'Rae8', 'Rcf1', 'Bd8', 'Nxe6', 'Qxe6', 'Bf5', 'Qe7', 'h4', 'a5', 'e4', 'Qb7', 'Qg4', 'dxe4', 'Bxe4', 'Qe7', 'Bd5', 'Nh8', 'Bxc4', 'Qb4', 'b3', 'b5', 'Be1', 'Qa3', 'Bxb5', 'Re7', 'Bc4', 'Bb6', 'Kh1', 'Qxa2', 'e6', 'f6', 'd5', 'Bc5', 'Bc3', 'Ng6', 'h5']
        ]
    },
    'ex8-5': {
        'fen': '4rbk1/1R3pp1/2Q5/6p1/3rn3/q2N2P1/5PBP/5RK1 b - - 0 1',
        'to_move': 'Black',
        'title': 'Ex. 8-5: A.Anastasian – A.Yusupov, Aeroflot Open, Moscow 2003',
        'lines': [
            ['Re6', 'Qc8', 'Nd6']
        ]
    },
    'ex8-6': {
        'fen': '1n1r1rk1/R5p1/5q1p/4p3/8/4P1P1/4Q1BP/R5K1 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 8-6: A.Rubinstein – S.Tarrasch, Karlsbad 1923',
        'lines': [
            ['Be4', 'Rd7', 'Ra8', 'Rdd8', 'Rf1', 'Qd6', 'Rxf8+', 'Rxf8', 'Kg2', 'Qb4', 'Qd3', 'Kh8', 'Ra7', 'Qb2+', 'Kh3', 'Qb6', 'Ra8', 'Rd8', 'Qc4', 'Nd7', 'Qc6', 'Rxa8', 'Qxa8+', 'Nb8', 'Qd5', 'Qc7', 'Bf5', 'Nc6', 'Qc4', 'Qd6', 'Qf7', 'Qd8', 'Qg6']
        ]
    },
    'ex8-7': {
        'fen': 'r2b1rk1/2pn3p/1p1pq3/5pp1/1PP5/4NPP1/2Q1PB1P/2RR2K1 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 8-7: A.Rubinstein – F.Sämisch, Marienbad 1925',
        'lines': [
            ['b5', 'Ne5', 'Nd5', 'h6', 'Ra1', 'Rxa1', 'Rxa1', 'g4', 'f4', 'Ng6', 'Ra7', 'Rf7', 'Bd4', 'Kh7', 'Ra8', 'Rd7', 'Bb2', 'h5', 'Qc3', 'Qf7']
        ]
    },
    'ex8-8': {
        'fen': 'R2b4/2pr1q1k/1p1p2n1/1P1N1p1p/2P2Pp1/2Q3P1/1B2P2P/6K1 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 8-8: A.Rubinstein – F.Sämisch, Marienbad 1925',
        'lines': [
            ['Ne3', 'Qf8', 'Nxf5', 'd5', 'cxd5', 'Qxf5', 'Rxd8', 'Re7', 'Re8', 'Rd7', 'e4', 'Qf7', 'Rh8+', 'Nxh8', 'Qxh8+', 'Kg6', 'f5+', 'Kg5', 'Bc1#']
        ]
    },
    'ex8-9': {
        'fen': '2rq1rk1/4bppp/pn1p4/1p2p1P1/4P2P/2N1BP1R/PPPQ4/1K1R4 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 8-9: R.Fischer – J.Bolbochan, Stockholm 1962',
        'lines': [
            ['Bxb6', 'Qxb6', 'Nd5', 'Qd8', 'f4', 'exf4', 'Qxf4', 'Qd7', 'Qf5']
        ]
    },
    'ex8-10': {
        'fen': '2kr1b1r/pp3pp1/2p1pn1p/8/2PPnq1P/2B2NN1/PPQ2PP1/1K1R3R w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 8-10: R.Fischer – R.Steinmeyer, USA Ch, New York 1963',
        'lines': [
            ['Ne5', 'Nxf2', 'Rdf1']
        ]
    },
    'ex8-11': {
        'fen': '3r3r/kpp3pp/p1pqbpn1/2N5/Q2PP3/5NPP/PP4P1/2R2RK1 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 8-11: R.Fischer – S.Gligoric, Havana 1966',
        'lines': [
            ['Nxa6', 'Bxh3', 'e5', 'Nxe5', 'dxe5', 'fxe5', 'Nc5+', 'Kb8', 'gxh3', 'e4', 'Nxe4', 'Qe7', 'Rc3', 'b5', 'Qc2']
        ]
    },
    'ex8-12': {
        'fen': 'r3k3/1b4pp/p3B3/2b1p1B1/2p5/3q4/P5PP/4QR1K b - - 0 1',
        'to_move': 'Black',
        'title': 'Ex. 8-12: R.Fischer – E.Geller, Monte Carlo 1967',
        'lines': [
            ['Be4', 'Bg4', 'Rb8', 'Bd1', 'Kd7', 'Rf7+', 'Ke6']
        ]
    }
}


def validate():
    print("Validating 20 Chapter 8 diagrams...")
    for key, data in diagrams.items():
        fen = data['fen']
        to_move = data['to_move']
        title = data['title']
        board = chess.Board(fen)
        
        # Verify side to move
        expected_color = chess.WHITE if to_move.lower() == 'white' else chess.BLACK
        assert board.turn == expected_color, f"Diagram {key}: turn mismatch! Expected {to_move}, got {board.turn}"
        
        # Verify all lines
        for line in data.get('lines', []):
            test_board = board.copy()
            for san in line:
                try:
                    move = test_board.parse_san(san)
                    test_board.push(move)
                except Exception as e:
                    raise AssertionError(f"Diagram {key} ({title}): failed move '{san}' in line {line}: {e}")

    print("All 20 FENs and variations validated successfully with python-chess!")
    
    # Save diagrams.json to chapter folder
    out_dir = os.path.join(os.path.dirname(__file__), '..', 'chapters', 'Chapter08_Centralizing_the_pieces')
    os.makedirs(out_dir, exist_ok=True)
    out_file = os.path.join(out_dir, 'diagrams.json')
    
    # Preserve star ratings if present in existing file
    existing = {}
    if os.path.exists(out_file):
        with open(out_file, 'r', encoding='utf-8') as f:
            existing = json.load(f)
            
    save_data = {}
    for key, val in diagrams.items():
        item = {
            'fen': val['fen'],
            'to_move': val['to_move'],
            'title': val['title']
        }
        if key in existing and 'stars' in existing[key]:
            item['stars'] = existing[key]['stars']
        save_data[key] = item
        
    with open(out_file, 'w', encoding='utf-8') as f:
        json.dump(save_data, f, indent=2)
    print(f"Saved diagrams.json to {out_dir}")


if __name__ == '__main__':
    validate()
