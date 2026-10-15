import chess
import json
import os

diagrams = {
    '7-1': {
        'fen': 'r2qkbnr/pp1b1ppp/2n1p3/1BppP3/3P4/2P2N2/PP3PPP/RNBQK2R b KQkq - 0 6',
        'to_move': 'Black',
        'title': 'Example 1',
        'lines': [
            ['Nxe5', 'Bxd7+', 'Nxd7'],
            ['Nxe5', 'Nxe5', 'Bxb5']
        ]
    },
    '7-2': {
        'fen': 'r1b1kb1r/pp1n1ppp/2p1p3/q2p2N1/2PP4/2NBP3/PPQ2PPP/R3K2R b KQkq - 0 9',
        'to_move': 'Black',
        'title': 'Karff – Graf-Stivenson, Moscow 1955',
        'lines': [
            ['dxc4', 'Bxc4', 'Qxg5']
        ]
    },
    '7-3': {
        'fen': 'r1b1kbnr/pp3ppp/1qn1p3/3pP3/3P4/3B1N2/PP3PPP/RNBQK2R b KQkq - 0 7',
        'to_move': 'Black',
        'title': 'Milner-Barry Gambit',
        'lines': [
            ['Nxd4', 'Nxd4', 'Qxd4', 'Bb5+']
        ]
    },
    '7-4': {
        'fen': 'r1bqr1k1/p1p2ppp/3b1n2/2p3B1/3P4/2NQ1N2/PP3PPP/R4RK1 w - - 0 14',
        'to_move': 'White',
        'title': 'T.Ghitescu – R.Fischer, Leipzig Olympiad 1960',
        'lines': [
            ['dxc5', 'Bxh2+']
        ]
    },
    '7-5': {
        'fen': '5k2/pb2q3/1p6/2rPB3/4Q3/1P2R3/P1r3PP/6K1 w - - 0 1',
        'to_move': 'White',
        'title': 'J.Zukertort – J.Blackburne, London 1883',
        'lines': [
            ['Bg7+', 'Kg8', 'Qxe7'],
            ['Bg7+', 'Qxg7', 'Qe8#'],
            ['Bg7+', 'Kxg7', 'Qxe7+']
        ]
    },
    '7-6': {
        'fen': '6rk/p5bp/1p1Q4/2p1B3/2P5/1P2R2P/q5PK/8 b - - 0 1',
        'to_move': 'Black',
        'title': 'S.Reshevsky – R.Byrne, USA Ch, Chicago 1973',
        'lines': [
            ['Qxg2+', 'Kxg2', 'Bxe5+'],
            ['Bxe5', 'Qxe5+', 'Rg7', 'Rg3']
        ]
    },
    '7-7': {
        'fen': 'rn2kb1r/ppq2ppp/4pn2/4N3/3p1B2/8/PPP2PPP/RN1Q1RK1 w kq - 0 10',
        'to_move': 'White',
        'title': 'F.Ferraro – T.Navarro, Pan American Ch, Cascavel 1996',
        'lines': [
            ['Ng6']
        ]
    },
    '7-8': {
        'fen': 'r1br2kb/pp2pp1p/3p1npB/q7/2P1P3/2N5/PP1QBPPP/R4RK1 w - - 0 13',
        'to_move': 'White',
        'title': 'Medor – Zunker, 1973',
        'lines': [
            ['Nd5']
        ]
    },
    '7-9': {
        'fen': '7k/1b1r2p1/p6p/1p2qN2/3bP3/3Q4/P5PP/1B1R3K b - - 0 1',
        'to_move': 'Black',
        'title': 'I.Von Popiel – G.Marco, Monte Carlo 1902',
        'lines': [
            ['Bg1']
        ]
    },
    '7-10': {
        'fen': 'rn1q1rk1/pb2bppp/1p1pp3/2p5/2PP4/5NP1/PPQ1PPBP/R1B2RK1 w - - 0 11',
        'to_move': 'White',
        'title': 'V.Kanzaveli – J.Running, California 1993',
        'lines': [
            ['Ng5', 'Bxg5', 'Bxb7', 'Bxc1', 'Raxc1', 'Nd7', 'Bxa8', 'Qxa8', 'Rfd1']
        ]
    },
    'ex7-1': {
        'fen': '1r4k1/3nppbp/p2p2p1/q7/2b5/2N3P1/P2QPPBP/2RR2K1 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 7-1: R.Fischer – B.Spassky, World Ch, Reykjavik (8) 1972',
        'lines': [
            ['Nd5', 'Qxd2', 'Nxe7+', 'Kf8', 'Rxd2', 'Kxe7', 'Rxc4', 'Rb1+', 'Bf1']
        ]
    },
    'ex7-2': {
        'fen': '3kr1r1/ppp2p1p/2bp4/2nNPB2/2P2P2/1P6/P1QB1qPP/R6K w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 7-2: Urdis – Laiwa, Correspondence 1959',
        'lines': [
            ['Ba5', 'Bxd5', 'Qxf2', 'Bxg2+', 'Qxg2', 'Rxg2', 'Kxg2'],
            ['Ba5', 'Qxc2', 'Bxc7#']
        ]
    },
    'ex7-3': {
        'fen': '8/2p1kp2/1p6/2r5/4r1PK/P2R3P/4n3/4Q3 b - - 0 1',
        'to_move': 'Black',
        'title': 'Ex. 7-3: Ravinsch – Tamm, Tartu 1979',
        'lines': [
            ['Rh5+', 'Kxh5', 'Nf4+', 'Kg5', 'Ne6+', 'Kf5', 'Rxe1']
        ]
    },
    'ex7-4': {
        'fen': 'r3k2r/pp1n1ppp/2p1b3/3pP3/3P1N2/q2BQ3/P1P3PP/R4RK1 w kq - 0 1',
        'to_move': 'White',
        'title': 'Ex. 7-4: P.Morphy – J.Loewenthal, London (12) 1858',
        'lines': [
            ['Nxe6', 'fxe6', 'Bg6+']
        ]
    },
    'ex7-5': {
        'fen': '3rn2k/ppb2rpp/2ppqp2/5N2/2P1P3/1P5Q/PB3PPP/3RR1K1 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 7-5: S.Tarrasch – J.Blackburne, Manchester 1890',
        'lines': [
            ['Nh6', 'Qxh3', 'Nxf7+', 'Kg8', 'gxh3', 'Kxf7', 'f4'],
            ['Nh6', 'gxh6', 'Qxe6'],
            ['Nh6', 'Re7', 'Qxe6', 'Rxe6', 'Nf7+', 'Kg8', 'Nxd8']
        ]
    },
    'ex7-6': {
        'fen': 'r1b2rk1/ppp2ppp/1b1p1q2/3P4/BPPp4/8/PB1PQPPP/R4RK1 b - - 0 1',
        'to_move': 'Black',
        'title': 'Ex. 7-6: S.Tarrasch',
        'lines': [
            ['d3', 'Bxf6', 'dxe2'],
            ['d3', 'Qxd3', 'Qxb2']
        ]
    },
    'ex7-7': {
        'fen': 'r1b2rk1/2q2ppp/p1pppn2/8/Q1P5/B1PB4/P4PPP/R2R2K1 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 7-7: Domuls – Kazhoks, Daugavpils 1980',
        'lines': [
            ['Bxd6', 'Qxd6', 'Bxh7+', 'Kxh7', 'Rxd6']
        ]
    },
    'ex7-8': {
        'fen': 'Q1bk4/p5p1/6r1/3p4/8/2P5/2PK1P1P/R4B1q w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 7-8: Bansdorf – Lipola, Helsinki 1957',
        'lines': [
            ['Qxc8+', 'Kxc8', 'Bh3+']
        ]
    },
    'ex7-9': {
        'fen': '4r1k1/pb4p1/1pq2nQp/8/2PB1P1R/3R4/P5PP/6K1 b - - 0 1',
        'to_move': 'Black',
        'title': 'Ex. 7-9: A.Tolush – V.Antoshin, Leningrad 1956',
        'lines': [
            ['Re1+', 'Kf2', 'Ne4+', 'Kxe1', 'Qxg6']
        ]
    },
    'ex7-10': {
        'fen': 'r4rk1/ppqn1pbp/2n1b1p1/3pN3/N2P1B2/P7/1P2BPPP/R2Q1RK1 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 7-10: P.Votruba – A.Josephson, Stockholm 1980',
        'lines': [
            ['Nxg6']
        ]
    },
    'ex7-11': {
        'fen': '2rr2k1/1b3ppp/ppqppb2/2n5/2P1P1Q1/1PN3P1/PB3PBP/3RR1K1 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 7-11: Biesbardis – Borisov, Correspondence 1982',
        'lines': [
            ['Nd5', 'Bxb2', 'Ne7+', 'Kf8', 'Nxc6'],
            ['Nd5', 'exd5', 'Bxf6', 'g6', 'exd5']
        ]
    },
    'ex7-12': {
        'fen': '3r1q1k/p5b1/1r3p1p/1ppBpQpP/4P3/2P3P1/PP1R1PK1/3R4 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 7-12: P.Trifunovic – M.Aaron, Hoogovens Beverwijk 1962',
        'lines': [
            ['Bg8', 'Rxd2', 'Qh7#'],
            ['Bg8', 'Qxg8', 'Rxd8'],
            ['Bg8', 'Kxg8', 'Rxd8']
        ]
    }
}

def validate_all():
    print(f"Validating {len(diagrams)} Chapter 7 diagrams...")
    errors = 0
    for name, data in diagrams.items():
        fen = data['fen']
        expected_turn = chess.WHITE if data['to_move'] == 'White' else chess.BLACK
        b = chess.Board(fen)
        if b.turn != expected_turn:
            print(f"[{name}] Turn mismatch: FEN has {b.turn}, expected {expected_turn}")
            errors += 1
            
        for line_idx, line in enumerate(data['lines']):
            board_copy = b.copy()
            for move_san in line:
                try:
                    move = board_copy.parse_san(move_san)
                    board_copy.push(move)
                except Exception as e:
                    print(f"[{name}] Line {line_idx} error on move '{move_san}': {e}")
                    errors += 1
                    break
    if errors == 0:
        print("All 22 FENs and variations validated successfully with python-chess!")
    else:
        print(f"Validation finished with {errors} errors.")
        
    out_dir = 'chapters/yusupov_fundamentals_1/Chapter07_The_discovered_attack'
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, 'diagrams.json'), 'w', encoding='utf-8') as f:
        json.dump(diagrams, f, indent=2)
    print(f"Saved diagrams.json to {out_dir}")

if __name__ == '__main__':
    validate_all()
