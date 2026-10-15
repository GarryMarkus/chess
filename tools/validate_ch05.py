import chess
import json

diagrams = {
    '5-1': {
        'fen': 'rn1qkbnr/ppp2ppp/8/8/4Np2/5b2/PPPPQ1PP/R1B1KB1R w KQkq - 0 7',
        'to_move': 'White',
        'title': 'A.Meek – N.N., USA 1855',
        'lines': [
            ['Nf6#']
        ]
    },
    '5-2': {
        'fen': 'r1b1q1kr/ppNnb1pp/5n2/8/3P4/8/PPP2PPP/R1BQKB1R b KQ - 0 10',
        'to_move': 'Black',
        'title': 'H.Lohmann – R.Teschner, West German Ch 1950',
        'lines': [
            ['Bb4#']
        ]
    },
    '5-3': {
        'fen': 'r1b1k2r/ppp2ppp/2p5/8/3Qn1q1/8/PPPB2PP/2KR1B1R w kq - 0 1',
        'to_move': 'White',
        'title': 'Maczuski – Kolisch, Paris 1864',
        'lines': [
            ['Qd8+', 'Kxd8', 'Bg5+', 'Ke8', 'Rd8#']
        ]
    },
    '5-4': {
        'fen': 'r3q2k/pp3rp1/1np4p/3pBb2/3P4/4PP1P/PPQ4K/1B2R1R1 w - - 0 1',
        'to_move': 'White',
        'title': 'P.Frydman – V.Vukovic, Podjebrad 1936',
        'lines': [
            ['Rxg7', 'Bxc2', 'Rg6+', 'Kh7', 'Bxc2', 'Nc4', 'Rg7+', 'Kh8', 'Rh7+', 'Kg8', 'Rh8#'],
            ['Rxg7', 'Rxg7', 'Qxf5'],
            ['Rxg7', 'Bxc2', 'Rg6+', 'Kh7', 'Bxc2', 'h5', 'Reg1'],
            ['Rxg7', 'Bxc2', 'Rg6+', 'Rf6', 'Bxf6+', 'Kh7', 'Bxc2']
        ]
    },
    '5-5': {
        'fen': '2r1b1k1/p1q1brp1/1p2p1QB/4p3/4N3/2PBR3/P5PP/6K1 w - - 0 1',
        'to_move': 'White',
        'title': 'L.Engels – R.Cardoso, Ribeirao Pre 1949',
        'lines': [
            ['Qh7+', 'Kxh7', 'Nf6+', 'Kh8', 'Bxg7+', 'Kxg7', 'Rg3+', 'Kxf6', 'Rg6#'],
            ['Qh7+', 'Kf8', 'Qh8#'],
            ['Qh7+', 'Kxh7', 'Nf6+', 'Kxh6', 'Rh3+', 'Kg5', 'Rg3+', 'Kxf6', 'Rg6#'],
            ['Qh7+', 'Kxh7', 'Nf6+', 'Kh8', 'Bxg7+', 'Rxg7', 'Rh3+', 'Rh7', 'Rxh7#']
        ]
    },
    '5-6': {
        'fen': '8/5k2/2R1bnpp/2q2p2/5P2/4PB2/3R1KPP/8 b - - 0 1',
        'to_move': 'Black',
        'title': 'Sugar – Vegh, Hungary 1979',
        'lines': [
            ['Ng4+', 'Kg3', 'Qxe3', 'Re2', 'Qxf4+', 'Kxf4', 'g5+', 'Kg3', 'f4+', 'Kh3', 'Nf2#'],
            ['Ng4+', 'Bxg4', 'Qxc6']
        ]
    },
    '5-7': {
        'fen': 'r4r1k/1bp4p/p3Pp1B/1pb2P1Q/7N/1P2p1PK/P6P/q7 w - - 0 1',
        'to_move': 'White',
        'title': 'Friendly game',
        'lines': [
            ['Ng6+', 'hxg6', 'fxg6', 'Qf1+', 'Kh4', 'Qf3', 'Bg7+', 'Kxg7', 'Qh7#'],
            ['Ng6+', 'hxg6', 'Bg7+', 'Kxg7', 'Qxg6+', 'Kh8', 'Qh6+', 'Kg8', 'Qg6+']
        ]
    },
    '5-8': {
        'fen': 'r1b1kb1r/pp2nppp/2pQ4/6B1/2B1P3/2N5/PqP2PPP/R3K2R w KQkq - 0 1',
        'to_move': 'White',
        'title': 'Disti – Rozsypal, Paris 1900',
        'lines': [
            ['Rd1', 'Qxc3+', 'Bd2', 'Qxc4', 'Qd8+', 'Kxd8', 'Ba5+', 'Ke8', 'Rd8#'],
            ['Rd1', 'Bg4'],
            ['Rd1', 'Qxc3+', 'Bd2', 'Nd5', 'Bxc3', 'Bxd6', 'exd5']
        ]
    },
    '5-9': {
        'fen': '2r4k/4Q1pp/3P4/8/3q4/1B6/P4nPP/5RK1 w - - 0 1',
        'to_move': 'White',
        'title': 'A.Dreev – A.Yusupov, Aeroflot Open, Moscow 2003',
        'lines': [
            ['g3', 'Nh3+', 'Kg2'],
            ['g3', 'Ne4+', 'Kh1', 'Nf6', 'Kg2'],
            ['h3', 'Ne4+', 'Kh2', 'Qxd6+', 'Qxd6', 'Nxd6'],
            ['d7', 'Nh3+', 'Kh1', 'Qg1+', 'Rxg1', 'Nf2#']
        ]
    },
    '5-10': {
        'fen': 'r5k1/pb1p2pp/1p2p3/1N1nn3/P2N4/5qP1/1P3P1P/R2Q1RK1 b - - 0 1',
        'to_move': 'Black',
        'title': 'Chandler 1998',
        'lines': [
            ['Qg2+', 'Kxg2', 'Nf4+', 'Kg1', 'Nh3#']
        ]
    },
    'ex5-1': {
        'fen': '3r1n1k/3P3p/pp3q2/2pQp3/P1P3B1/3b2R1/1P5P/6K1 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 5-1: I.Nei – T.Petrosian, USSR 1960',
        'lines': [
            ['Qg8+', 'Kxg8', 'Be6+', 'Kh8', 'Rg8#']
        ]
    },
    'ex5-2': {
        'fen': 'r4rk1/8/p5n1/1p3b2/2q5/P1N1B1Q1/1PPR2PP/5RK1 b - - 0 1',
        'to_move': 'Black',
        'title': 'Ex. 5-2: Kondrakov – Gluhouski, USSR 1965',
        'lines': [
            ['Qxf1+', 'Kxf1', 'Bd3+', 'Ke1', 'Rf1#'],
            ['Qxf1+', 'Kxf1', 'Bd3+', 'Kg1', 'Rf1#']
        ]
    },
    'ex5-3': {
        'fen': 'r4nkr/p3b2p/1pp1p1qB/5Q2/2BP4/2P4P/P5P1/4R1K1 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 5-3: M.Djurkovic – L.Cserna, Wolfsberg 1986',
        'lines': [
            ['Rxe6', 'Qxf5', 'Rg6#'],
            ['Rxe6', 'Qf7', 'Rg6+', 'hxg6', 'Qxf7#'],
            ['Rxe6', 'Nxe6', 'Bxe6+']
        ]
    },
    'ex5-4': {
        'fen': '6r1/p4rkp/3RQ1n1/1pp1p1B1/2p1P3/2P3R1/P4qPK/8 w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 5-4: S.Witkowski – Blaschack, Poland 1953',
        'lines': [
            ['Qxe5+', 'Nxe5', 'Bf6+', 'Kh6', 'Bg7+', 'Kh5', 'Rh6#'],
            ['Rd7', 'Rgf8', 'Rf3'],
            ['Rd7', 'Rxd7', 'Qxd7+', 'Qf7', 'Bh6+'],
            ['Qxe5+', 'Kf8', 'Rd8#'],
            ['Qxe5+', 'Rf6', 'Bxf6+']
        ]
    },
    'ex5-5': {
        'fen': 'rnb1k2r/pp2ppbp/2p5/3Q4/8/5N2/P1qB1PPP/3RKB1R w Kkq - 0 11',
        'to_move': 'White',
        'title': 'Ex. 5-5: O.Linder – A.Kruglikov, Moscow 1965',
        'lines': [
            ['Qd8+', 'Kxd8', 'Ba5+', 'Ke8', 'Rd8#']
        ]
    },
    'ex5-6': {
        'fen': 'r2r2k1/5p2/3p2p1/1N2p1q1/2P2n1p/4N1n1/5RPP/3RQBK1 b - - 0 1',
        'to_move': 'Black',
        'title': 'Ex. 5-6: R.Ponomarev – Pugacev, USSR 1989',
        'lines': [
            ['Nh3+', 'gxh3', 'Ne2+', 'Kh1', 'Qg1#']
        ]
    },
    'ex5-7': {
        'fen': 'r1b2r1k/pp3p1p/2n2NpB/q2pQ3/8/7P/PPP3P1/2K4R w - - 0 1',
        'to_move': 'White',
        'title': 'Ex. 5-7: Mabs – Alexander, London 1961',
        'lines': [
            ['Bg7+', 'Kxg7', 'Ne8+', 'Kh6', 'Qf4+', 'g5', 'Qf6+', 'Kh5', 'Ng7+', 'Kh4', 'Qf2#'],
            ['Bg7+', 'Kxg7', 'Ne8+', 'Kg8', 'Qg7#'],
            ['Bg7+', 'Kxg7', 'Ne8+', 'Kh6', 'Qf4+', 'Kh5', 'Nf6#']
        ]
    },
    'ex5-8': {
        'fen': 'rnb1kb1r/pp3ppp/2p5/4q3/4n3/3Q4/PPPB1PPP/2KR1BNR w kq - 0 9',
        'to_move': 'White',
        'title': 'Ex. 5-8: R.Reti – S.Tartakower, Vienna – Paris 1910',
        'lines': [
            ['Qd8+', 'Kxd8', 'Bg5+', 'Kc7', 'Bd8#'],
            ['Qd8+', 'Kxd8', 'Bg5+', 'Ke8', 'Rd8#']
        ]
    },
    'ex5-9': {
        'fen': 'r1b1k2r/ppp3pp/1qp5/2b1Pp2/3Qn3/5N2/PPPBNPPP/3RK2R w Kkq - 0 1',
        'to_move': 'White',
        'title': 'Ex. 5-9: V.Vukovic – Deutsch, Zagreb 1920',
        'lines': [
            ['Qd8+', 'Kxd8', 'Bg5+', 'Ke8', 'Rd8+', 'Kf7', 'e6+', 'Kxe6', 'Nf4+', 'Kf7', 'Ne5#'],
            ['Qd8+', 'Kxd8', 'Bg5+', 'Ke8', 'Rd8+', 'Kf7', 'e6+', 'Kg6', 'Nf4#'],
            ['Qd8+', 'Kxd8', 'Bg5+', 'Ke8', 'Rd8+', 'Kf7', 'e6+', 'Bxe6', 'Ne5#'],
            ['Qd8+', 'Kf7', 'e6+', 'Kxe6', 'Nf4+', 'Kf7', 'Ne5#'],
            ['Qd8+', 'Kf7', 'e6+', 'Bxe6', 'Ne5#'],
            ['Qd8+', 'Kf7', 'e6+', 'Kg6', 'Nf4+', 'Kh6', 'Qh4#']
        ]
    },
    'ex5-10': {
        'fen': '3rk2r/pp3p1p/6n1/2Qnp3/8/P1Pq4/R3NPPP/2B1K2R b Kk - 0 1',
        'to_move': 'Black',
        'title': 'Ex. 5-10: A.Chistiakov – W.Kogan, Moscow – Zagreb 1933',
        'lines': [
            ['Qd1+', 'Kxd1', 'Ne3+', 'Ke1', 'Rxd1#']
        ]
    },
    'ex5-11': {
        'fen': 'r2q1rk1/pb3pbp/np4pQ/3p4/1P1N4/P2BP3/1B3PPP/R3K2R w KQ - 0 1',
        'to_move': 'White',
        'title': 'Ex. 5-11: A.Cramer – P.Zilverberg, Leeuwarden 1992',
        'lines': [
            ['Qxg7+', 'Kxg7', 'Nf5+', 'Kg8', 'Nh6#']
        ]
    },
    'ex5-12': {
        'fen': '3r3k/6p1/3b4/2pb2qp/8/1P2Pr1P/PB1pQPP1/R2N1NK1 b - - 0 1',
        'to_move': 'Black',
        'title': 'Ex. 5-12: Based on S.Tarrasch – A.Alekhine, Bad Pistyan 1922',
        'lines': [
            ['Qxg2+', 'Kxg2', 'Rg3+', 'Kh2', 'Rg2+', 'Kh1', 'Rh2+', 'Kg1', 'Rh1#']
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
        print('\nALL 22 DIAGRAMS AND VARIATIONS VALIDATED WITH 100% LEGALITY!')
        with open('chapters/yusupov_fundamentals_1/Chapter05_Double_check/diagrams.json', 'w', encoding='utf-8') as f:
            json.dump(diagrams, f, indent=2)
        print('Wrote chapters/yusupov_fundamentals_1/Chapter05_Double_check/diagrams.json successfully!')
