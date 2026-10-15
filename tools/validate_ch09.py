import chess
import json

diagrams = {
    '9-1': {
        'fen': '2brrb2/p7/p7/7Q/1p1kpPp1/1P1pN1P1/3K4/8 w - - 0 1',
        'to_move': 'White',
        'title': 'S.Loyd 1859',
        'lines': [
            ['Qa5', 'Bd7', 'Qd5#'],
            ['Qa5', 'Be6', 'Qe5#'],
            ['Qa5', 'Bf5', 'Nxf5#'],
            ['Qa5', 'Bb7', 'Nf5#'],
            ['Qa5', 'Be7', 'Qe5#'],
            ['Qa5', 'Bd6', 'Qd5#'],
            ['Qa5', 'Bc5', 'Qa1#'],
            ['Qa5', 'Bg7', 'Qxb4#'],
            ['Qa5', 'Bh6', 'Qxb4#'],
            ['Qa5', 'Rd7', 'Nf5#'],
            ['Qa5', 'Rd6', 'Qxb4#'],
            ['Qa5', 'Rd5', 'Qxd5#'],
            ['Qa5', 'Re7', 'Qxb4#'],
            ['Qa5', 'Re6', 'Nf5#'],
            ['Qa5', 'Re5', 'Qxe5#']
        ]
    },
    '9-2': {
        'fen': '8/7B/5Q2/6p1/6k1/8/5K2/8 w - - 0 1',
        'to_move': 'White',
        'title': 'J.Abbott 1902',
        'lines': [
            ['Qh8', 'Kf4', 'Qd4#'],
            ['Qh8', 'Kh5', 'Bf5#'],
            ['Qh8', 'Kh3', 'Bf5#'],
            ['Qh8', 'Kh4', 'Bf5#']
        ]
    },
    '9-3': {
        'fen': '8/8/8/4Q3/8/6R1/2n1pkBK/8 w - - 0 1',
        'to_move': 'White',
        'title': 'Y.Afek 1978',
        'lines': [
            ['Rd3', 'Ke1', 'Qg3#'],
            ['Rd3', 'Ne3', 'Qg3#'],
            ['Rd3', 'e1=Q', 'Rf3#'],
            ['Rd3', 'e1=R', 'Rf3#'],
            ['Rd3', 'e1=B', 'Rf3#'],
            ['Rd3', 'e1=N', 'Rd2#']
        ]
    },
    '9-4': {
        'fen': '7R/K7/8/k7/Pp6/1r6/8/8 w - - 0 1',
        'to_move': 'White',
        'title': 'A.Gurvitch 1959',
        'lines': [
            ['Ra8', 'Kxa4', 'Kb6#'],
            ['Ra8', 'Rb1', 'Kb7#'],
            ['Ra8', 'Rb2', 'Kb7#']
        ]
    },
    '9-5': {
        'fen': '8/8/8/8/8/3n1N2/8/3Q1K1k w - - 0 1',
        'to_move': 'White',
        'title': 'V.Chepizhny 1987',
        'lines': [
            ['Qb1', 'Nf4', 'Kf2#'],
            ['Qb1', 'Ne5', 'Kf2#'],
            ['Qb1', 'Nc5', 'Kf2#'],
            ['Qb1', 'Nb4', 'Kf2#'],
            ['Qb1', 'Nf2', 'Kf2#'],
            ['Qb1', 'Nb2', 'Qh7#'],
            ['Qb1', 'Nc1', 'Qh7#'],
            ['Qb1', 'Ne1', 'Qh7#']
        ]
    },
    '9-6': {
        'fen': '8/8/7p/4K1kb/8/7R/7Q/8 w - - 0 1',
        'to_move': 'White',
        'title': 'S.Loyd 1881',
        'lines': [
            ['Qa2', 'Bg4', 'Qg8#'],
            ['Qa2', 'Bf3', 'Qg8#'],
            ['Qa2', 'Be2', 'Qg8#'],
            ['Qa2', 'Bd1', 'Qg8#'],
            ['Qa2', 'Bg6', 'Qg2#'],
            ['Qa2', 'Bf7', 'Qg2#'],
            ['Qa2', 'Be8', 'Qg2#'],
            ['Qa2', 'Kg4', 'Qg2#']
        ]
    },
    '9-7': {
        'fen': '8/1Q6/8/1p6/Np6/Nk6/8/1K6 w - - 0 1',
        'to_move': 'White',
        'title': 'S.Schett 1881',
        'lines': [
            ['Qa6', 'Kxa3', 'Nc5#'],
            ['Qa6', 'bxa3', 'Qxb5#'],
            ['Qa6', 'bxa4', 'Qd3#']
        ]
    },
    '9-8': {
        'fen': '8/8/8/k1P5/N6Q/8/2n1B3/7K w - - 0 1',
        'to_move': 'White',
        'title': 'M.Lokker 1967',
        'lines': [
            ['Nb2', 'Nb4', 'Qd8#'],
            ['Nb2', 'Nd4', 'Qe1#'],
            ['Nb2', 'Ne3', 'Qa4#'],
            ['Nb2', 'Na3', 'Qa4#'],
            ['Nb2', 'Ne1', 'Qa4#'],
            ['Nb2', 'Na1', 'Qa4#']
        ]
    },
    'ex9-1': {
        'fen': '7Q/1b5P/8/8/6R1/8/8/K6k w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 9-1: A.Grin 1964',
        'lines': [
            ['Qa8', 'Bg2', 'Qxg2#'],
            ['Qa8', 'Bxa8', 'h8=Q#'],
            ['Qa8', 'Bc6', 'h8=Q#'],
            ['Qa8', 'Kh2', 'h8=Q#']
        ]
    },
    'ex9-2': {
        'fen': '8/8/3B4/8/8/3Pk1p1/2K3Q1/8 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 9-2: L.Talaber 1932',
        'lines': [
            ['Be7', 'Kf4', 'Qe4#'],
            ['Be7', 'Kd4', 'Qe4#']
        ]
    },
    'ex9-3': {
        'fen': '8/8/8/8/8/2N1p1K1/6B1/2B1r1k1 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 9-3: E.Szentgyörgyi 1928',
        'lines': [
            ['Ba3', 'e2', 'Bc5#'],
            ['Ba3', 'Rxc1', 'Ne2#'],
            ['Ba3', 'Re2', 'Nxe2#'],
            ['Ba3', 'Rd1', 'Ne2#']
        ]
    },
    'ex9-4': {
        'fen': '8/8/8/8/8/5K2/1QBk4/8 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 9-4: T.Schönberger 1925',
        'lines': [
            ['Ba4', 'Kd3', 'Bb5#'],
            ['Ba4', 'Ke1', 'Qe2#']
        ]
    },
    'ex9-5': {
        'fen': 'B1n5/5RK1/4k3/4p3/8/8/8/3R4 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 9-5: A.Lebedev 1929',
        'lines': [
            ['Be4', 'Ne7', 'Rf6#'],
            ['Be4', 'Nd6', 'Bd5#'],
            ['Be4', 'Nb6', 'Bf5#'],
            ['Be4', 'Na7', 'Bf5#']
        ]
    },
    'ex9-6': {
        'fen': '2nR4/Q3b3/8/1Pppk3/8/2P2K1B/8/8 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 9-6: D.Uljanov 1909',
        'lines': [
            ['Rd6', 'Nxa7', 'Re6#'],
            ['Rd6', 'Nb6', 'Qxe7#'],
            ['Rd6', 'Nxd6', 'Qxe7#'],
            ['Rd6', 'Kxd6', 'Qb8#'],
            ['Rd6', 'Bxd6', 'Qg7#'],
            ['Rd6', 'Bf6', 'Re6#'],
            ['Rd6', 'c4', 'Re6#'],
            ['Rd6', 'd4', 'Qxc5#']
        ]
    },
    'ex9-7': {
        'fen': 'k7/P7/1P1NpP2/1p2q3/4NR2/5B2/4K3/8 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 9-7: A.Bottachi 1921',
        'lines': [
            ['Rg4', 'b4', 'Rg8#'],
            ['Rg4', 'Qd5', 'Rg8#'],
            ['Rg4', 'Qc5', 'Nxc5#'],
            ['Rg4', 'Qf5', 'Rg8#'],
            ['Rg4', 'Qg5', 'Nxg5#'],
            ['Rg4', 'Qh5', 'Ng5#'],
            ['Rg4', 'Qxd6', 'Nxd6#'],
            ['Rg4', 'Qxf6', 'Nxf6#'],
            ['Rg4', 'Qf4', 'Rg8#'],
            ['Rg4', 'Qg3', 'Nxg3#'],
            ['Rg4', 'Qh2+', 'Nf2#'],
            ['Rg4', 'Qxe4+', 'Bxe4#'],
            ['Rg4', 'Qd4', 'Rg8#'],
            ['Rg4', 'Qc3', 'Nxc3#'],
            ['Rg4', 'Qb2+', 'Nd2#'],
            ['Rg4', 'Qa1', 'Rg8#']
        ]
    },
    'ex9-8': {
        'fen': 'br1n4/BkP2n2/2R5/3R4/8/K2B4/8/8 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 9-8: H.Bettman 1923',
        'lines': [
            ['Rd7', 'Kxc6', 'cxb8=N#'],
            ['Rd7', 'Kc8', 'cxd8=Q#'],
            ['Rd7', 'Kxa7', 'c8=N#'],
            ['Rd7', 'Rc8', 'cxd8=N#'],
            ['Rd7', 'Nxc6', 'cxb8=Q#'],
            ['Rd7', 'Ne6', 'c8=Q#']
        ]
    },
    'ex9-9': {
        'fen': '5Q2/3N4/2K1k2r/7b/4P3/8/8/8 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 9-9: G.Wennik 1918',
        'lines': [
            ['Kc7', 'Bg4', 'Qe8#'],
            ['Kc7', 'Bf3', 'Qe8#'],
            ['Kc7', 'Be2', 'Qe8#'],
            ['Kc7', 'Bd1', 'Qe8#'],
            ['Kc7', 'Be8', 'Qxe8#'],
            ['Kc7', 'Bg6', 'Qf6#'],
            ['Kc7', 'Bf7', 'Qd6#'],
            ['Kc7', 'Rg6', 'Qe8#'],
            ['Kc7', 'Rf6+', 'Qxf6#'],
            ['Kc7', 'Rh7', 'Qf6#'],
            ['Kc7', 'Rh8', 'Qf6#']
        ]
    },
    'ex9-10': {
        'fen': '4Q3/8/8/6rR/4N1k1/4K1p1/8/8 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 9-10: W.Speckmann',
        'lines': [
            ['Qg8', 'Kf5', 'Rxg5#'],
            ['Qg8', 'Kxh5', 'Qxg5#'],
            ['Qg8', 'Rxg8', 'Nf6#'],
            ['Qg8', 'Rg6', 'Nf6#'],
            ['Qg8', 'Rg7', 'Nf6#'],
            ['Qg8', 'g2', 'Qxg5#']
        ]
    },
    'ex9-11': {
        'fen': '5Q2/5B1k/6r1/6p1/6N1/6K1/8/8 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 9-11: S.Loyd 1885',
        'lines': [
            ['Qa8', 'Rg7', 'Qh1#'],
            ['Qa8', 'Rf6', 'Qg8#'],
            ['Qa8', 'Re6', 'Qg8#'],
            ['Qa8', 'Rd6', 'Qg8#'],
            ['Qa8', 'Rc6', 'Qg8#'],
            ['Qa8', 'Rb6', 'Qg8#'],
            ['Qa8', 'Ra6', 'Qg8#'],
            ['Qa8', 'Rh6', 'Qg8#'],
            ['Qa8', 'Rg8', 'Qxg8#'],
            ['Qa8', 'Kg7', 'Qg8#']
        ]
    },
    'ex9-12': {
        'fen': '2K4Q/8/2N5/1k6/3B4/8/P6P/8 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 9-12: N.Kosolapov 1963',
        'lines': [
            ['Qh3', 'Kxc6', 'Qd7#'],
            ['Qh3', 'Ka4', 'Qb3#'],
            ['Qh3', 'Ka6', 'Qd3#'],
            ['Qh3', 'Kc4', 'Qb3#']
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
        print('\nALL 20 CHAPTER 9 DIAGRAMS AND VARIATIONS VALIDATED WITH 100% LEGALITY!')
        with open('chapters/yusupov_fundamentals_1/Chapter09_Mate_in_two_moves/diagrams.json', 'w', encoding='utf-8') as f:
            json.dump(diagrams, f, indent=2)
        print('Wrote chapters/yusupov_fundamentals_1/Chapter09_Mate_in_two_moves/diagrams.json successfully!')
