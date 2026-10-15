import chess
import json
import os

diagrams = {
    '6-1': {
        'fen': '6b1/5p2/2B2K2/7k/8/6P1/8/8 w - - 0 1',
        'to_move': 'White',
        'title': 'B.Horwitz 1880',
        'lines': [
            ['Bf3+', 'Kh6', 'g4', 'Kh7', 'g5', 'Kh8', 'Be4', 'Bh7', 'Bxh7', 'Kxh7', 'Kxf7', 'Kh8', 'Kg6', 'Kg8', 'Kh6', 'Kh8', 'g6'],
            ['Bf3+', 'Kh6', 'g4', 'Bh7', 'g5#']
        ]
    },
    '6-2': {
        'fen': 'n1r1n1k1/1pr1q1pp/p3p3/P1NpNp2/3P1P2/1QR1P3/1P3P1P/2R3K1 w - - 0 1',
        'to_move': 'White',
        'title': 'M.Taimanov – G.Lisitsin, USSR Ch semifinal, Leningrad 1949',
        'lines': [
            ['Nxb7', 'Rxb7', 'Qxb7', 'Qxb7', 'Rxc8', 'Kf8', 'Rb8', 'Qe7', 'Rxa8', 'g6', 'Rcc8', 'Kg7', 'Rxe8', 'Qc7', 'Rec8', 'Qb7', 'Rab8', 'Qa7', 'Rh8', 'Qe7', 'Rbg8+', 'Kh6', 'Rxg6+', 'Kh5', 'Rg3', 'Kh4', 'Nf3+', 'Kh5', 'Rhg8'],
            ['Nxb7', 'Rxb7', 'Qxb7', 'Qxb7', 'Rxc8', 'Kf8', 'Rb8', 'Qxb8', 'Nd7+'],
            ['Nxb7', 'Rxb7', 'Qxb7', 'Qxb7', 'Rxc8', 'Kf8', 'Rb8', 'Qa7', 'Rxe8+', 'Kxe8', 'Rc8+', 'Ke7', 'Nc6+']
        ]
    },
    '6-3': {
        'fen': '8/pp6/2p2q2/6k1/3bQ2p/3B4/PP4PP/7K w - - 0 1',
        'to_move': 'White',
        'title': 'Mantefel – Presnjakov, Penza 1950',
        'lines': [
            ['g3', 'hxg3', 'hxg3', 'Kh6', 'Qh7+', 'Kg5', 'Qh4#'],
            ['g3', 'hxg3', 'hxg3', 'Kh5', 'Qh7+', 'Kg4', 'Be2+', 'Kg5', 'Qh5#'],
            ['g3', 'hxg3', 'hxg3', 'Kh5', 'Qh7+', 'Qh6', 'Qf5+', 'Qg5', 'Qh3#'],
            ['g3', 'hxg3', 'hxg3', 'Kh5', 'Qh7+', 'Kg4', 'Be2+', 'Kxg3', 'Qh2#'],
            ['g3', 'hxg3', 'hxg3', 'Qh6+', 'Kg2', 'c5', 'Qf5#']
        ]
    },
    '6-4': {
        'fen': '4r1k1/4bpp1/1r2qn1p/p4N2/1pp1PQ2/1P3N1P/P4PP1/R3R1K1 w - - 0 1',
        'to_move': 'White',
        'title': 'R.Nezhmetdinov – Y.Estrin, USSR Ch semifinal, Baku 1951',
        'lines': [
            ['Nxg7', 'Kxg7', 'Nd4', 'Qc8', 'Nf5+', 'Kg8', 'Qg3+', 'Ng4', 'Qxg4+'],
            ['Nxg7', 'Kxg7', 'Nd4', 'Qc8', 'Nf5+', 'Kg8', 'Qg3+', 'Ng4', 'Qxg4+', 'Bg5', 'Ne7+'],
            ['Nxg7', 'Kxg7', 'Nd4', 'Qc8', 'Nf5+', 'Kg8', 'Qg3+', 'Ng4', 'Qxg4+', 'Rg6', 'Nxe7+']
        ]
    },
    '6-5': {
        'fen': '8/4r1k1/6r1/5Q1K/4p3/4P3/8/8 b - - 0 1',
        'to_move': 'Black',
        'title': 'Cousigne – A.Yusupov, France 2002',
        'lines': [
            ['Ree6', 'Qd5', 'Rh6+', 'Kg4', 'Reg6+', 'Kf4', 'Rh4+', 'Kf5', 'Rh5+', 'Kf4', 'Rxd5']
        ]
    },
    '6-6': {
        'fen': '8/5pp1/4n1k1/5r1p/8/3Q4/5P1K/8 b - - 0 1',
        'to_move': 'Black',
        'title': 'J.Nunn – A.Yusupov, Linares 1988',
        'lines': [
            ['Ng5', 'Kg3', 'Nf3', 'Qe4', 'Ne5', 'Qc2', 'Ng4', 'f3', 'Ne5', 'f4', 'Ng4', 'Qd3', 'Nh6', 'Qd6+', 'Kh7', 'Qd3', 'g6', 'Qd7', 'Ng4', 'Qa7', 'Kg7', 'Qd4+', 'Nf6', 'Qb2', 'Kh7', 'Qb7', 'Nd5', 'Qa7', 'Nxf4', 'Qd7', 'Ne6', 'Qb7', 'Rf4', 'Qb5', 'h4+', 'Kh3', 'g5', 'Qb7', 'Nf8', 'Qd5', 'Kh6', 'Qd6+', 'Ng6', 'Qd2', 'g4+', 'Kg2', 'Kh5', 'Qd5+', 'f5', 'Qd7', 'h3+', 'Kg1', 'g3', 'Qh7+', 'Kg5', 'Qxh3', 'Nh4'],
            ['Ng5', 'Kg3', 'Nf3', 'Qe4', 'Ne5', 'Qc2', 'Ng4', 'f3', 'Ne5', 'f4', 'Ng4', 'Qd3', 'Nh6', 'Qd6+', 'Kh7', 'Qe7', 'g6', 'Qf8', 'Ng4', 'Kf3', 'Ne5+'],
            ['Ng5', 'Kg3', 'Nf3', 'Qe4', 'Ne5', 'Qc2', 'Ng4', 'f3', 'Ne5', 'f4', 'Ng4', 'Qd3', 'Nh6', 'Qd6+', 'Kh7', 'Qd3', 'g6', 'Qd7', 'Ng4', 'Qa7', 'Kg7', 'Qd4+', 'Nf6', 'Qb2', 'Kh7', 'Qb7', 'Nd5', 'Qa7', 'Nxf4', 'Qd7', 'Ne6', 'Qb7', 'Rf4', 'Qb5', 'h4+', 'Kh3', 'g5', 'Qd3+', 'Kg7', 'Qc3+', 'Nd4'],
            ['Ng5', 'Kg3', 'Nf3', 'Qe4', 'Ne5', 'Qc2', 'Ng4', 'f3', 'Ne5', 'f4', 'Ng4', 'Qd3', 'Nh6', 'Qd6+', 'Kh7', 'Qd3', 'g6', 'Qd7', 'Ng4', 'Qa7', 'Kg7', 'Qd4+', 'Nf6', 'Qb2', 'Kh7', 'Qb7', 'Nd5', 'Qa7', 'Nxf4', 'Qd7', 'Ne6', 'Qb7', 'Rf4', 'Qb5', 'h4+', 'Kh3', 'g5', 'Qb7', 'Nf8', 'Qe7', 'g4+', 'Kg2', 'Ng6']
        ]
    },
    '6-7': {
        'fen': '2bbr3/6kp/1p1q1pp1/r1p5/2BpPN2/3N4/2Q3PP/4RRK1 w - - 0 1',
        'to_move': 'White',
        'title': 'M.Petursson – J.Nunn, Reykjavik 1990',
        'lines': [
            ['Qf2', 'Ra7', 'e5', 'fxe5', 'Nxe5', 'Rae7', 'Nf7', 'Rxf7', 'Rxe8'],
            ['Qf2', 'b5', 'e5', 'fxe5', 'Nxe5', 'bxc4', 'Nh5+', 'gxh5', 'Qf7+'],
            ['Qf2', 'b5', 'e5', 'fxe5', 'Nxe5', 'Rxe5', 'Rxe5', 'Qxe5', 'Ne6', 'Bxe6', 'Qf8#'],
            ['Qf2', 'Ra7', 'e5', 'fxe5', 'Nxe5', 'Rxe5', 'Rxe5', 'Qxe5', 'Ne6+', 'Kh6', 'Qf8+', 'Kh5', 'Be2+', 'Qxe2', 'Nf4+'],
            ['Qf2', 'Ra7', 'e5', 'fxe5', 'Nxe5', 'Bg5', 'Nf7', 'Rxf7', 'Nh5+', 'Kh6', 'Qxf7', 'Rxe1', 'Rxe1', 'gxh5', 'Bd3', 'Be3+', 'Rxe3', 'dxe3', 'Qxh7+', 'Kg5', 'Qg7+', 'Kh4', 'g3+', 'Kh3', 'Bf1#'],
            ['Qf2', 'Ra7', 'e5', 'fxe5', 'Nxe5', 'Rae7', 'Nf7', 'Qc6', 'Nxd8'],
            ['Qf2', 'Ra7', 'e5', 'fxe5', 'Nxe5', 'Rae7', 'Nf7', 'Qc7', 'Nh5+', 'gxh5', 'Qf6+']
        ]
    },
    '6-8': {
        'fen': '4rrk1/ppp2pq1/7p/2P3p1/8/P4PPB/2QB2KP/4R3 w - - 0 1',
        'to_move': 'White',
        'title': 'V.Babula – M.Kaminski, Lazne Bohdanec 1996',
        'lines': [
            ['Bc3', 'f6', 'Be6+', 'Kh8', 'Qf5', 'c6', 'Rd1', 'Re7', 'Rd6', 'h5', 'Bc4'],
            ['Bc3', 'Rxe1', 'Bxg7', 'Kxg7', 'Qc3+'],
            ['Bc3', 'Rxe1', 'Bxg7', 'Rfe8', 'Kf2'],
            ['Bc3', 'Qg6', 'Bf5', 'Qc6', 'Bh7#']
        ]
    },
    'ex6-1': {
        'fen': '8/4bkp1/8/2r2p2/Kp4p1/1P1Q4/8/8 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 6-1: S.Kindermann – A.Yusupov, Bundesliga 1996',
        'lines': [
            ['Qxf5+', 'Rxf5']
        ]
    },
    'ex6-2': {
        'fen': '2r5/p3qrk1/4pp1p/np1p2p1/2pP2NP/1PP2NP1/P4P2/R1BQ2K1 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 6-2: L.Portisch – O.Panno, Madrid 1973',
        'lines': [
            ['Nxh6', 'Kxh6', 'Nxg5', 'Kg7', 'Nxf7', 'Qxf7', 'b4', 'Nb7', 'Bf4', 'a5', 'bxa5', 'Ra8', 'a4', 'bxa4', 'Rxa4', 'Rxa5', 'Rb4', 'Ra8', 'Rb6', 'Nd8', 'Qb1', 'Ra7', 'Kg2', 'Rb7', 'Rxb7', 'Nxb7', 'Qb6', 'Qd7', 'Qc7'],
            ['b4', 'Nc6', 'Nxh6'],
            ['Nxh6', 'Kxh6', 'Nxg5', 'Rff8', 'Nxe6+'],
            ['Nxh6', 'Kxh6', 'Nxg5', 'fxg5', 'Bxg5+']
        ]
    },
    'ex6-3': {
        'fen': '7k/p1p2r1p/bpn1ppRQ/8/3P4/q1P1PP2/P1PK3P/R7 b - - 0 1',
        'to_move': 'Black',
        'title': 'Ex. 6-3: J.Hodgson – A.Yermolinsky, Hastings 1996',
        'lines': [
            ['Ne5', 'dxe5', 'Rd7+', 'Ke1', 'Qxc3+', 'Kf2', 'Rd2+', 'Kg3', 'Qxe5+', 'Qf4', 'Qxf4+', 'exf4', 'hxg6'],
            ['Ne5', 'Rag1', 'Nxf3+', 'Kd1', 'Nxg1'],
            ['Ne5', 'Rxf6', 'Nxf3+', 'Kd1', 'Qxc3'],
            ['Ne7', 'Rg2', 'Nd5', 'Rag1']
        ]
    },
    'ex6-4': {
        'fen': 'r2q1r2/p4pkp/1p2p1p1/2p3N1/2BP4/2N1P3/PP4PP/3R1RK1 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 6-4: H.Kmoch – Prinz, Amsterdam 1940',
        'lines': [
            ['Rxf7+', 'Rxf7', 'Nxe6+'],
            ['Rxf7+', 'Kg8', 'Nxe6'],
            ['Rxf7+', 'Kh6', 'Rxh7+', 'Kxg5', 'h4+', 'Kf6', 'Rf1#'],
            ['Rxf7+', 'Kh6', 'Rxh7+', 'Kxg5', 'h4+', 'Kg4', 'Be2+', 'Rf3', 'Bxf3+', 'Kf5', 'Rf7+', 'Qf6', 'g4#'],
            ['Rxf7+', 'Kh6', 'Rxh7+', 'Kxg5', 'h4+', 'Kg4', 'Be2+', 'Kg3', 'Ne4#'],
            ['Rxf7+', 'Kh6', 'Rxh7+', 'Kxg5', 'h4+', 'Kf5', 'Rf1+', 'Kg4', 'Be2+', 'Rf3', 'Bxf3+', 'Kf5', 'Be2#'],
            ['Rxf7+', 'Kh6', 'Rxh7+', 'Kxg5', 'h4+', 'Kf5', 'Rf1+', 'Kg4', 'Be2+', 'Rf3', 'Bxf3+', 'Kg3', 'Ne4#']
        ]
    },
    'ex6-5': {
        'fen': '8/8/8/1Q6/5pkp/4pr2/8/6K1 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 6-5: J.Kling 1851',
        'lines': [
            ['Qe2', 'h3', 'Kh2'],
            ['Qe2', 'Kg3', 'Qg2#']
        ]
    },
    'ex6-6': {
        'fen': '8/8/5Nb1/3p4/3k4/3P4/2PK4/8 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 6-6: E.Pogosiants 1964',
        'lines': [
            ['Nd7', 'Bxd3', 'c3+', 'Kc4', 'Ne5+'],
            ['Nd7', 'Be8', 'c3#'],
            ['Nd7', 'Bxd3', 'c3+', 'Ke4', 'Nc5+']
        ]
    },
    'ex6-7': {
        'fen': '7r/P1pq4/2p5/1k5p/5p2/3P1P2/Q5PK/8 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 6-7: L.Kubbel 1935',
        'lines': [
            ['Qb2+', 'Ka6', 'Qb8', 'Rxb8', 'axb8=N+'],
            ['Qb2+', 'Ka6', 'Qxh8', 'Kxa7', 'Qxh5', 'Qxd3', 'Qa5+', 'Kb7', 'Qb4+', 'Ka6', 'Qxf4', 'c5']
        ]
    },
    'ex6-8': {
        'fen': '8/8/8/8/7p/1b3N1P/8/Qqk3K1 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 6-8: F.Bondarenko 1940',
        'lines': [
            ['Nd2', 'Qxa1', 'Nxb3+', 'Kb1', 'Nxa1', 'Kxa1', 'Kg2', 'Kb2', 'Kf3', 'Kc3', 'Kg4', 'Kd4', 'Kxh4', 'Ke5', 'Kg5', 'Ke6', 'Kg6', 'Ke7', 'Kg7', 'Ke6', 'h4', 'Kf5', 'h5', 'Kg5', 'h6'],
            ['Qxb1+', 'Kxb1', 'Nd2+', 'Kc2', 'Nxb3', 'Kxb3', 'Kf2', 'Kc4', 'Kf3', 'Kd5', 'Kg4', 'Ke6', 'Kxh4', 'Kf7'],
            ['Qc3+', 'Qc2', 'Qe3+', 'Kb2']
        ]
    },
    'ex6-9': {
        'fen': 'k2r4/1p5q/p1n5/4p3/2Q5/P3P1P1/1P3PP1/2R1K3 b - - 0 1',
        'to_move': 'Black',
        'title': 'Ex. 6-9: B.Gulko – V.Kupreichik, Kislovodsk 1982',
        'lines': [
            ['e4', 'Ke2', 'Qh5+', 'Ke1', 'Ne5', 'Qc7', 'Nd3+'],
            ['e4', 'Qc5', 'Ne5', 'Qxe5', 'Qh1+'],
            ['Qh1+', 'Qf1']
        ]
    },
    'ex6-10': {
        'fen': '6k1/2p3pp/p7/1p1q4/3N4/1P2K3/PB1N2PP/8 b - - 0 1',
        'to_move': 'Black',
        'title': 'Ex. 6-10: L.Ljubojevic – A.Yusupov, Tilburg 1987',
        'lines': [
            ['Qe5+', 'Kd3', 'c5', 'N2f3', 'Qd6']
        ]
    },
    'ex6-11': {
        'fen': '8/2K1nk2/7P/5P2/8/8/8/8 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 6-11: P.Svidler – V.Anand, Dos Hermanas 1999',
        'lines': [
            ['h7', 'Kg7', 'f6+'],
            ['h7', 'Nd5+', 'Kd6', 'Kg7', 'Kxd5', 'Kxh7', 'Ke6']
        ]
    },
    'ex6-12': {
        'fen': '8/p2p2k1/3P2pp/2PN1p2/r4P1P/2K5/6P1/8 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 6-12: A.Yusupov – D.Shapiro, World Open, Philadelphia 2002',
        'lines': [
            ['c6', 'dxc6', 'd7', 'cxd5', 'd8=Q', 'Rc4+', 'Kd3', 'Re4', 'h5', 'gxh5', 'Qxd5', 'Kg6', 'Qg8+', 'Kf6', 'g3', 'a5', 'Qh7'],
            ['c6', 'Ra6', 'Nb4', 'Ra5', 'cxd7'],
            ['c6', 'dxc6', 'd7', 'cxd5', 'd8=Q', 'Rc4+', 'Kd3', 'Rxf4', 'Qc7+'],
            ['c6', 'dxc6', 'd7', 'cxd5', 'd8=Q', 'Rc4+', 'Kd3', 'Re4', 'h5', 'gxh5', 'Qxd5', 'Kg6', 'Qg8+', 'Kf6', 'g3', 'h4', 'gxh4', 'Rxf4', 'Qf8+', 'Ke6', 'Qxh6+']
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
        print('\nALL 20 DIAGRAMS AND VARIATIONS VALIDATED WITH 100% LEGALITY!')
        out_dir = 'chapters/yusupov_fundamentals_1/Chapter06_The_value_of_the_pieces'
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, 'diagrams.json'), 'w', encoding='utf-8') as f:
            json.dump(diagrams, f, indent=2)
        print(f'Wrote {out_dir}/diagrams.json successfully!')
