#!/usr/bin/env python3
"""
tools/generate_ch03_pgn.py - Build exact Chapter 03 ("Basic opening principles") PGN
with interactive AST variations, Move 1 starting fidelity, and zero moves in comments.
"""

import os
import sys
import chess
import chess.pgn

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TOOLS_DIR = os.path.join(REPO_ROOT, "tools")
if TOOLS_DIR not in sys.path:
    sys.path.insert(0, TOOLS_DIR)

from pgn_utils import save_pgn_file

OUTPUT_PGN = os.path.join(
    REPO_ROOT, "My Courses PGN Database", "yusupov_fundamentals_1", "Chapter03_Basic_opening_principles.pgn"
)


def create_game(headers, fen=None, root_comment=""):
    game = chess.pgn.Game()
    if fen and fen != chess.STARTING_FEN:
        game.setup(chess.Board(fen))
    for k, v in headers.items():
        game.headers[k] = str(v)
    game.headers["Annotator"] = "Chess Analysis"
    if root_comment:
        game.comment = root_comment
    return game


def add_line(parent_node, san_list, comments=None, nags_map=None):
    """Add a sequence of SAN moves starting as a variation off parent_node."""
    curr = parent_node
    b = curr.board()
    nodes = []
    for idx, san in enumerate(san_list):
        mv = b.parse_san(san)
        cmt = comments.get(idx, "") if comments else ""
        if idx == 0:
            existing = next((v for v in curr.variations if v.move == mv), None)
            if existing is not None:
                node = existing
                if cmt:
                    node.comment = cmt
            else:
                node = curr.add_variation(mv, comment=cmt)
        else:
            node = curr.add_main_variation(mv, comment=cmt)
        if nags_map and idx in nags_map:
            for nag in nags_map[idx]:
                node.nags.add(nag)
        b.push(mv)
        curr = node
        nodes.append(node)
    return nodes


def add_main(parent_node, san_list, comments=None, nags_map=None):
    """Add a sequence of SAN moves as mainline off parent_node."""
    curr = parent_node
    b = curr.board()
    nodes = []
    for idx, san in enumerate(san_list):
        mv = b.parse_san(san)
        cmt = comments.get(idx, "") if comments else ""
        node = curr.add_main_variation(mv, comment=cmt)
        if nags_map and idx in nags_map:
            for nag in nags_map[idx]:
                node.nags.add(nag)
        b.push(mv)
        curr = node
        nodes.append(node)
    return nodes


def build_meek_morphy():
    g = create_game(
        {
            "Event": "Basic Opening Principles - Meek vs Morphy",
            "Site": "Mobile",
            "Date": "1855.??.??",
            "Round": "3.01",
            "White": "A. Meek",
            "Black": "P. Morphy",
            "Result": "0-1",
            "Section": "Theory",
            "Topic": "Rapid development and struggle for the centre",
        },
        root_comment=(
            "Three fundamental opening principles guide every strong player: "
            "(1) rapid development of all pieces, (2) the struggle for central control, and "
            "(3) hindering the opponent's development and central plans. "
            "This classic game illustrates the dangers of moving an already developed piece twice and falling behind in development. "
            "[%csl Ge4,Gd4,Ge5,Gd5]"
        ),
    )

    m = add_main(
        g,
        ["e4", "e5", "Nf3", "Nc6", "d4", "exd4", "Bc4"],
        comments={
            6: "White plays a gambit line, sacrificing a pawn for rapid development rather than recapturing immediately on d4. [%csl Gd4,Gc4][%cal Gf1c4]"
        },
    )
    # 4.Nxd4 sideline
    add_line(
        m[5],
        ["Nxd4"],
        comments={0: "Recapturing immediately leads into the standard Scotch Game."},
    )
    # 4.c3 sideline
    add_line(
        m[5],
        ["c3"],
        comments={0: "An alternative gambit in which White also strives to develop pieces rapidly."},
    )

    # 4...Bc5
    m_bc5 = add_main(m[6], ["Bc5"])
    # 4...Nf6 sideline
    add_line(
        m[6],
        ["Nf6", "e5", "d5", "exf6", "dxc4"],
        comments={
            0: "Developing the king's knight immediately is also good.",
            4: "Equal play after capturing the bishop on c4. [%csl Gc4]",
        },
    )

    # 5.Ng5?! (Diagram 3-1)
    m_ng5 = add_main(
        m_bc5[0],
        ["Ng5"],
        comments={
            0: (
                "Critical position: A mistake for two reasons (R. Reti). First, White moves an already developed piece a second time, "
                "losing tempo and conceding the development lead. Second, White surrenders central superiority. "
                "[%csl Rg5,Rf7][%cal Gg8h6]"
            )
        },
        nags_map={0: [chess.pgn.NAG_DUBIOUS_MOVE]},
    )
    # 5.c3 better alternative
    v_c3 = add_line(
        m_bc5[0],
        ["c3", "Nf6"],
        comments={0: "A better continuation, transposing to the Giuoco Piano."},
    )
    add_line(
        v_c3[0],
        ["dxc3", "Bxf7+", "Kxf7", "Qd5+", "Kf8", "Qxc5+"],
        comments={
            0: "Capturing on c3 is dangerous for Black because White strikes immediately on f7.",
            5: "White wins the c5-bishop with a clear advantage.",
        },
    )

    # 5...Nh6! (Diagram 3-2 context)
    m_nh6 = add_main(
        m_ng5[0],
        ["Nh6"],
        comments={
            0: (
                "Black defends f7 with a developing move rather than moving the c6-knight twice, "
                "which would repeat White's error. [%csl Gh6,Gf7]"
            )
        },
        nags_map={0: [chess.pgn.NAG_GOOD_MOVE]},
    )
    # 5...Ne5? (Diagram 3-2)
    add_line(
        m_ng5[0],
        ["Ne5", "Nxf7", "Nxf7", "Bxf7+", "Kxf7", "Qh5+", "g6", "Qxc5"],
        comments={
            0: "Moving the already developed knight allows an immediate tactical refutation.",
            7: "Analysis position: White regains the piece with an extra pawn and a safer position than in the game, as Black's remaining knight still stands passively on g8.",
        },
        nags_map={0: [chess.pgn.NAG_MISTAKE], 1: [chess.pgn.NAG_GOOD_MOVE]},
    )

    # 6.Nxf7?
    m_nxf7 = add_main(
        m_nh6[0],
        ["Nxf7"],
        comments={0: "White carries out the sacrifice anyway, opening lines to Black's pieces."},
        nags_map={0: [chess.pgn.NAG_MISTAKE]},
    )
    # 6.Qh5 alternatives
    v_qh5 = add_line(
        m_nh6[0],
        ["Qh5"],
        comments={0: "A better alternative, putting unpleasant pressure on the sensitive f7-square while preparing to bring Black's queen out."},
    )
    v_qh5_ne5 = add_line(
        v_qh5[0],
        ["Ne5", "Ne6", "dxe6", "Qxe5", "Bf8", "Bxh6"],
        comments={
            0: "Trying to defend with the knight runs into a strong tactical strike.",
            1: "Striking at both c5 and g7.",
            5: "White achieves a clearly winning position.",
        },
        nags_map={0: [chess.pgn.NAG_MISTAKE], 1: [chess.pgn.NAG_BRILLIANT_MOVE]},
    )
    add_line(
        v_qh5_ne5[0],
        ["Bb3", "d6"],
        comments={1: "Black already threatens an unpleasant pin along the g4-d1 diagonal."},
    )
    add_line(
        v_qh5[0],
        ["O-O", "Bxf7+", "Rxf7", "Nxf7", "Bb4+", "c3"],
        comments={0: "Castling leads to sharp, unclear complications."},
    )
    v_qh5_qf6 = add_line(
        v_qh5[0],
        ["Qf6", "Nxf7", "Bb4+"],
        comments={
            0: "Bringing the queen into play is much better, securing a slight edge.",
            2: "Black answers with an intermediate check before recapturing on f7.",
        },
    )
    v_qh5_qe7 = add_line(
        v_qh5[0],
        ["Qe7", "Nxf7", "Bb4+"],
        comments={0: "Also strong, meeting the capture on f7 with an intermediate check."},
    )
    add_line(
        v_qh5_qe7[0],
        ["O-O", "d6"],
        comments={1: "Black stands better after fortifying the position."},
    )

    # 6...Nxf7 7.Bxf7+ Kxf7 8.Qh5+ g6 9.Qxc5 (Diagram 3-3)
    m_after_qxc5 = add_main(
        m_nxf7[0],
        ["Nxf7", "Bxf7+", "Kxf7", "Qh5+", "g6", "Qxc5"],
        comments={
            5: (
                "Critical position: Compared with the analysis after an earlier move by the b8-knight, "
                "Black's knight is already actively posted on c6, allowing Black to seize the initiative. "
                "[%csl Gc6,Rf7][%cal Gd7d6]"
            )
        },
    )

    # 9...d6
    m_d6 = add_main(
        m_after_qxc5[-1],
        ["d6"],
        comments={0: "With tempo-gaining attacks against White's queen, Black rapidly develops the remaining pieces."},
    )
    # 9...d5!? (Shumov)
    v_d5 = add_line(
        m_after_qxc5[-1],
        ["d5"],
        comments={0: "An energetic thrust to open lines immediately, showing the danger of falling behind in development."},
    )
    add_line(
        v_d5[0],
        ["exd5", "Re8+", "Kf1", "b6", "Qxc6", "Ba6+", "c4", "dxc3+", "Kg1", "Re1#"],
        comments={
            0: "Accepting the pawn opens the e-file fatally.",
            3: "Taking the knight on c6 runs into a deadly bishop check.",
            9: "Checkmate on the back rank.",
        },
        nags_map={0: [chess.pgn.NAG_MISTAKE], 4: [chess.pgn.NAG_MISTAKE]},
    )
    v_d5_e5 = add_line(
        v_d5[0],
        ["e5", "Re8", "f4"],
        comments={0: "Declining the pawn still leaves White's king trapped in the center."},
    )
    add_line(
        v_d5_e5[1],
        ["O-O"],
        comments={0: "Castling was clearly better than pushing the f-pawn."},
    )
    add_line(
        v_d5_e5[2],
        ["Nxe5", "fxe5", "Qh4+", "Kf1", "Rxe5", "Qxc7+", "Ke6", "Bd2", "Bd7", "Qc5", "Bb5+"],
        comments={10: "Black launches a crushing attack against the exposed kingside."},
    )
    v_d5_qxd5 = add_line(
        v_d5[0],
        ["Qxd5+", "Qxd5", "exd5", "Nb4", "Na3", "Nxd5"],
        comments={0: "Trading queens offers White the best survival chances, leaving only a slight edge for Black."},
    )
    add_line(v_d5_qxd5[4], ["Re8+", "Kd1", "Bd7"], comments={2: "Black retains a slight endgame advantage."})

    # 10.Qb5
    m_qb5 = add_main(m_d6[0], ["Qb5"])
    # 10.Qd5+? (Greville - Harrwitz)
    v_qd5 = add_line(
        m_d6[0],
        ["Qd5+", "Be6", "Qb5", "Ne5", "f4", "Bc4", "Qb4", "Qh4+", "g3", "Qg4", "Qd2", "Nf3+"],
        comments={
            0: "An even worse continuation, driving Black's pieces into active squares.",
            5: "Seizing the a6-f1 diagonal.",
            11: "Winning decisively (as in Greville vs. Harrwitz, Paris 1845).",
        },
    )
    add_line(v_qd5[5], ["Qxb7", "Qh4+"], comments={1: "Grabbing the b7-pawn only accelerates Black's kingside attack."})
    add_line(v_qd5[9], ["Kf2", "Qe2+", "Kg1", "Qf1#"], comments={3: "Checkmate on f1."})

    # 10...Re8! 11.Qb3+? (Diagram 3-4)
    m_qb3 = add_main(
        m_qb5[0],
        ["Re8", "Qb3+"],
        comments={
            0: "Black develops rapidly and exerts pressure on the center.",
            1: "Critical position: Moving the queen again wastes more time; White should certainly have castled (R. Reti). [%csl Rb3,Ge8][%cal Gd6d5]",
        },
        nags_map={0: [chess.pgn.NAG_GOOD_MOVE], 1: [chess.pgn.NAG_DUBIOUS_MOVE]},
    )

    # 11...d5
    m_11d5 = add_main(m_qb3[-1], ["d5"], comments={0: "Black fights directly for the center."})
    add_line(
        m_qb3[-1],
        ["Be6", "Qxb7", "Qd7"],
        comments={0: "Another good alternative, gaining a powerful initiative."},
    )

    # 12.f3
    m_f3 = add_main(m_11d5[0], ["f3"])
    add_line(m_11d5[0], ["O-O", "Rxe4"], comments={0: "Getting the king to safety would be much better, even after conceding a pawn."})

    # 12...Na5 13.Qd3? (Diagram 3-5)
    m_qd3 = add_main(
        m_f3[0],
        ["Na5", "Qd3"],
        comments={
            1: (
                "Critical position: Retreating the queen to the third-rank flank was the only chance to resist. "
                "Black now has an open path to keep White's king stranded in the center. "
                "[%csl Re1,Gd4][%cal Gd5e4]"
            )
        },
        nags_map={1: [chess.pgn.NAG_MISTAKE]},
    )
    # 13.Qa3 alternative
    v_qa3 = add_line(
        m_qd3[0],
        ["Qa3", "dxe4", "O-O"],
        comments={0: "The only practical chance for resistance, preparing to castle."},
    )
    add_line(
        v_qa3[1],
        ["Qxa5", "exf3+", "Kf2", "Qh4+", "g3", "Re2+", "Kg1", "f2+", "Kf1", "Bh3+", "Kxe2", "Qe4+", "Kxf2", "Qg2+", "Ke1", "Re8+"],
        comments={0: "Accepting the knight sacrifice leads to a crushing mating attack."},
    )
    add_line(v_qa3[2], ["Nc6", "fxe4+", "Kg7"], comments={2: "Sharp play with equal chances."})

    # 13...dxe4 14.fxe4 Qh4+
    m_qh4 = add_main(
        m_qd3[-1],
        ["dxe4", "fxe4", "Qh4+"],
        comments={2: "Black prevents White from castling and disrupts development."},
    )
    # 13...Nc4 sideline under 13.Qa3
    add_line(v_qa3[0], ["Nc4", "Qd3", "Qh4+", "g3"], comments={0: "Less clear than opening the center immediately."})
    # 13...Qh4+!? sideline under 13.Qa3
    v_13qh4 = add_line(
        v_qa3[0],
        ["Qh4+", "g3", "Qh3", "Qxa5", "dxe4"],
        comments={0: "Keeping the white king in the center immediately yields a decisive attack."},
    )
    v_13qh4_a = add_line(
        v_13qh4[4],
        ["Qxc7+", "Kg8", "Qc4+", "Be6", "Qf1", "exf3", "Kd1", "f2", "Qxf2", "Bg4+", "Kd2", "Re2+"],
        comments={11: "Black wins the queen and the game."},
    )
    add_line(
        v_13qh4_a[5],
        ["Qxh3", "Bxh3+", "Kf2", "Bg2", "Rd1", "Re2+", "Kg1", "Bh3", "Nd2", "f2+", "Kh1", "Re1+"],
        comments={11: "Forced mate follows immediately."},
    )
    v_13qh4_b = add_line(
        v_13qh4[4],
        ["fxe4", "Rxe4+", "Kf2", "Bf5", "Nd2", "Re2+", "Kxe2", "Qg2+", "Ke1", "Re8+"],
        comments={9: "Black delivers a rapid checkmate."},
    )
    add_line(
        v_13qh4_b[3],
        ["Qxc7+", "Kg8", "Bf4", "Rae8", "Qc4+", "Be6", "Qd3", "Bd5"],
        comments={7: "White has no defense against the twin threats along the e-file and the long diagonal."},
    )

    # 15.g3 Rxe4+ 16.Kf2
    m_kf2 = add_main(m_qh4[2], ["g3", "Rxe4+", "Kf2"])
    add_line(
        m_qh4[2],
        ["g3", "Qxe4+"],
        comments={1: "Winning the endgame cleanly, though Black prefers to maintain the direct attack."},
    )
    v_be3 = add_line(
        m_kf2[1],
        ["Be3", "Qg4", "O-O+", "Bf5", "Bd2", "Nc6", "Qb3+", "Re6", "Qxb7", "Rae8"],
        comments={
            0: "Sacrificing a piece to castle was White's only chance.",
            9: "Black retains strong attacking prospects.",
        },
        nags_map={0: [chess.pgn.NAG_BRILLIANT_MOVE]},
    )
    add_line(v_be3[0], ["Rxe3+", "Qxe3", "dxe3", "gxh4"], comments={3: "White eliminates the queen and stays afloat."})

    # 16...Qe7 17.Nd2?! Re3! 18.Qb5
    m_18qb5 = add_main(
        m_kf2[2],
        ["Qe7", "Nd2", "Re3", "Qb5"],
        comments={2: "The white queen must guard the critical e2-square."},
        nags_map={1: [chess.pgn.NAG_DUBIOUS_MOVE], 2: [chess.pgn.NAG_GOOD_MOVE]},
    )
    add_line(
        m_18qb5[0],
        ["Bd2", "Bf5", "Bxa5", "Rf4+", "gxf4", "Bxd3", "cxd3", "Qe3+", "Kg2", "Qe2+"],
        comments={0: "Slightly better than moving the knight, yet still losing."},
    )
    add_line(m_18qb5[2], ["Qxd4", "Re2+", "Kg1", "Bh3"], comments={3: "Decisive attack for Black."})

    # 18...c6! 19.Qf1 (Diagram 3-6)
    m_qf1 = add_main(
        m_18qb5[3],
        ["c6", "Qf1"],
        comments={
            1: (
                "Critical position: Black finishes the game with a tactical combination while almost all of White's pieces remain on their starting squares. "
                "[%csl Rf2,Ge3][%cal Gc8h3]"
            )
        },
        nags_map={0: [chess.pgn.NAG_GOOD_MOVE]},
    )
    v_19qxa5 = add_line(m_qf1[0], ["Qxa5", "Re2+"], comments={0: "Captures the knight into a forced mate."})
    add_line(v_19qxa5[1], ["Kf3", "Qe3"], comments={1: "Immediate checkmate."})
    add_line(v_19qxa5[1], ["Kg1", "Qe3+", "Kf1", "Qf2"], comments={3: "Checkmate on f2."})
    add_line(v_19qxa5[1], ["Kf1", "Re1+", "Kg2", "Qe2#"], comments={3: "Checkmate."})

    # 19...Bh3! 20.Qd1 Rf8 21.Nf3 Ke8
    m_end = add_main(
        m_qf1[1],
        ["Bh3", "Qd1", "Rf8", "Nf3", "Ke8"],
        comments={
            0: "Sealing in the white king and preparing the final reserve rook.",
            2: "R. Reti noted that beginners often forget to bring their reserves into the decisive phase of an attack.",
            4: "White resigned, unable to parry the rook capture on f3 on the next move.",
        },
        nags_map={0: [chess.pgn.NAG_GOOD_MOVE]},
    )
    v_qxh3 = add_line(m_end[0], ["Qxh3", "Re2+", "Kf1", "Re1+", "Kg2", "Qe2#"])
    add_line(v_qxh3[1], ["Kg1", "Qe3+"], comments={1: "Black wins immediately."})
    add_line(v_qxh3[1], ["Kf3", "Qe3+", "Kg4", "h5+", "Kh4", "Qe7#"])
    add_line(m_end[3], ["Kg8"], comments={0: "King moves to g8 lead to the exact same winning result."})

    return g


def build_buecker_black():
    g = create_game(
        {
            "Event": "Basic Opening Principles - Buecker vs Black",
            "Site": "Bundesliga",
            "Date": "1993.??.??",
            "Round": "3.02",
            "White": "S. Buecker",
            "Black": "Black",
            "Result": "0-1",
            "Section": "Theory",
            "Topic": "Development lead and central control",
        },
        root_comment=(
            "This model game illustrates how neglecting piece development and weakening the kingside pawns "
            "allows the opponent to seize the center and launch an irresistible attack against an uncastled king. "
            "[%csl Ge4,Gd5]"
        ),
    )

    m = add_main(
        g,
        ["f4", "d5", "b3", "Bg4", "h3", "Bh5", "g4"],
        comments={
            2: "Preparing a fianchetto, though moving a knight is sounder.",
            3: "Black hinders White's natural knight development and prepares to double White's f-pawns if allowed.",
            4: "Creating serious weaknesses on the kingside.",
            6: "Critical position: Black seizes the opportunity to strike directly in the center. [%csl Rg4,Re1][%cal Ge7e5]",
        },
        nags_map={2: [chess.pgn.NAG_DUBIOUS_MOVE], 4: [chess.pgn.NAG_DUBIOUS_MOVE]},
    )
    add_line(m[1], ["Nf3"], comments={0: "Developing the knight is clearly better."})
    add_line(m[3], ["g3"], comments={0: "Better than weakening the kingside with the h-pawn."})
    add_line(m[3], ["Bb2"], comments={0: "Developing the bishop immediately is preferable."})

    # 4...e5! 5.Nf3
    m_e5 = add_main(
        m[6],
        ["e5", "Nf3"],
        comments={0: "Black grabs space and seizes the center immediately."},
        nags_map={0: [chess.pgn.NAG_GOOD_MOVE]},
    )
    add_line(m[6], ["e6", "Nf3", "Qf6", "d4"], comments={3: "White equalizes in this less energetic setup."})
    add_line(m_e5[0], ["gxh5", "Qh4#"], comments={0: "Accepting the bishop walks into immediate checkmate."})

    # 5...e4! 6.e3 Bg6 7.Ne5 Bd6 8.Nxg6 hxg6 9.Qe2 g5! 10.Qb5+?! (Diagram 3-8)
    m_qb5 = add_main(
        m_e5[1],
        ["e4", "e3", "Bg6", "Ne5", "Bd6", "Nxg6", "hxg6", "Qe2", "g5", "Qb5+"],
        comments={
            0: "White loses further time because the knight must move again.",
            8: "Black attacks the weakened kingside dark squares.",
            9: "Critical position: Already poorly placed, White goes pawn-hunting and hands Black a decisive lead in development. [%csl Rb5,Gd6][%cal Gb8c6]",
        },
        nags_map={0: [chess.pgn.NAG_GOOD_MOVE], 8: [chess.pgn.NAG_GOOD_MOVE], 9: [chess.pgn.NAG_DUBIOUS_MOVE]},
    )
    add_line(
        m_qb5[1],
        ["exf3", "Qxf3", "Bg6", "f5", "Qf6", "Nc3"],
        comments={0: "Recapturing on f3 immediately is less clear."},
    )
    add_line(m_qb5[3], ["Qh4+", "Ke2", "Bd6", "Qe1"], comments={3: "White manages to survive without clear disadvantage."})

    # 10...Nc6! 11.Qxd5 gxf4 12.Bb2 fxe3 13.Qxe4+ Kf8 14.Bd3 Qh4+! 15.Kd1 Re8 16.Qg2 Ne5 17.Be2 Nf6 (Diagram 3-9)
    m_nf6 = add_main(
        m_qb5[9],
        [
            "Nc6", "Qxd5", "gxf4", "Bb2", "fxe3", "Qxe4+", "Kf8",
            "Bd3", "Qh4+", "Kd1", "Re8", "Qg2", "Ne5", "Be2", "Nf6",
        ],
        comments={
            0: "Sacrificing a pawn to complete development rapidly.",
            6: "Black's king is completely safe on f8.",
            8: "Black brings pieces into play with tempo.",
            14: (
                "Critical position: Black has mobilized every piece while White's rooks and queenside knight sit undeveloped "
                "and the king remains stuck in the center. [%csl Rg4,Rd1][%cal Ge5g4]"
            ),
        },
        nags_map={0: [chess.pgn.NAG_GOOD_MOVE], 8: [chess.pgn.NAG_GOOD_MOVE]},
    )
    add_line(
        m_nf6[0],
        ["Qxb7", "Nge7", "Bb5", "O-O", "Bxc6", "Rb8", "Qa6", "Rb6"],
        comments={7: "Black achieves an overwhelming lead in development."},
    )
    add_line(
        m_nf6[10],
        ["Bxg7+", "Kxg7", "Qxe8", "Nge7", "Qd7", "Rd8"],
        comments={5: "White loses the queen."},
    )

    # 18.Nc3 Nexg4 19.Rg1 Nf2+ 20.Kc1 exd2+ 21.Kb1 Qh7! 22.Qd5
    m_end = add_main(
        m_nf6[14],
        ["Nc3", "Nexg4", "Rg1", "Nf2+", "Kc1", "exd2+", "Kb1", "Rh7", "Nd5"],
        comments={
            7: "Repulsing White's premature counter-play while intensifying the attack.",
            8: "White resigned in view of Black's decisive tactical capture on d5.",
        },
        nags_map={7: [chess.pgn.NAG_GOOD_MOVE]},
    )
    add_line(
        m_end[5],
        ["Kxd2", "Bf4+", "Ke1", "N2g4+", "Kd1", "Ne3+"],
        comments={5: "Forking king and queen."},
    )
    # Resignation refutation branched directly off 22.Qd5
    add_line(
        m_end[8],
        ["Nxd5", "Bxg7+", "Rxg7", "Qxg7+", "Ke7", "Rf1", "Kd8", "Qxf7", "Nc3+", "Kb2", "Qd4"],
        comments={
            0: "Removing the active white queen and clearing the board for the final discovered attack.",
            10: "Followed by an unstoppable discovered check and checkmate.",
        },
        nags_map={0: [chess.pgn.NAG_GOOD_MOVE]},
    )

    return g


def build_exercises():
    games = []

    # Ex 3-1: Sample game (Move 1)
    g1 = create_game(
        {
            "Event": "Basic Opening Principles - Exercise 01",
            "Site": "Training Course",
            "Date": "2008.??.??",
            "Round": "3.01",
            "White": "White",
            "Black": "Black",
            "Result": "0-1",
            "Section": "Book Exercises",
            "Topic": "Rapid development and king safety",
        },
        root_comment="Exercise 3-1 (1 point). Black to move after White neglects king safety in the opening.",
    )
    m = add_main(
        g1,
        ["f4", "e5", "fxe5", "d6", "exd6", "Bxd6", "Nc3"],
        comments={6: "White has ignored king safety completely. Black punishes this immediately. [%csl Re1,Yg5][%cal Gd8h4]"},
        nags_map={6: [chess.pgn.NAG_BLUNDER]},
    )
    add_line(m[1], ["e4"], comments={0: "Declining the gambit pawn is an interesting alternative."})
    add_line(m[2], ["Qh4+", "g3", "Qe4", "Nf3"], comments={3: "Premature queen check gives White a clear advantage."})
    add_line(m[3], ["Nf3"], comments={0: "Developing the knight is also possible."})
    add_line(m[5], ["Nf3"], comments={0: "Developing the knight was essential to prevent mate on h4."})

    m_end = add_main(
        m[6],
        ["Qh4+", "g3", "Qxg3+", "hxg3", "Bxg3#"],
        comments={
            0: "Correct! Checks the king and initiates forced mate. Award 1 point. [%csl Gh4,Re1][%cal Gd8h4]",
            4: "Checkmate!",
        },
        nags_map={0: [chess.pgn.NAG_GOOD_MOVE], 2: [chess.pgn.NAG_GOOD_MOVE]},
    )
    add_line(m_end[1], ["Bxg3+", "hxg3", "Qxg3#"], comments={2: "Checkmate via the bishop sacrifice first."})
    games.append(g1)

    # Ex 3-2: M. Euwe - Jutte (Move 1)
    g2 = create_game(
        {
            "Event": "Basic Opening Principles - Exercise 02",
            "Site": "Amsterdam",
            "Date": "1927.??.??",
            "Round": "3.02",
            "White": "M. Euwe",
            "Black": "Jutte",
            "Result": "1-0",
            "Section": "Book Exercises",
            "Topic": "Seizing space in the centre with tempo",
        },
        root_comment="Exercise 3-2 (3 points). White to move and extend central control with tempo.",
    )
    m = add_main(
        g2,
        ["e4", "e5", "Nf3", "Nc6", "Bc4", "Bc5", "c3", "Nf6", "d4", "exd4", "cxd4", "Bb6"],
        comments={11: "Test position: White to move. Developing moves earn 1 point, but seizing the center with tempo is far stronger. [%csl Gc6,Gd4][%cal Gd4d5]"},
        nags_map={11: [chess.pgn.NAG_DUBIOUS_MOVE]},
    )
    add_line(m[10], ["Bb4+"], comments={0: "Checking on b4 is the standard theoretical reply."})
    add_line(m[11], ["Nc3"], comments={0: "Solid developing move (worth 1 point)."})
    add_line(m[11], ["O-O"], comments={0: "Castling is also sound (worth 1 point)."})
    add_line(m[11], ["Bg5"], comments={0: "Pinning the knight is another playable option (worth 1 point)."})

    v_e5 = add_line(
        m[11],
        ["e5", "d5", "exf6", "dxc4", "d5", "Nb4", "Qa4+", "c6", "O-O"],
        comments={
            0: "Also strong (worth 2 points), though Black has a typical central counter-thrust.",
            8: "White keeps a slight advantage.",
        },
        nags_map={0: [chess.pgn.NAG_SPECULATIVE_MOVE]},
    )
    add_line(v_e5[7], ["Qxb4", "Ba5"], comments={1: "Grabbing the knight runs into a deadly pin."})

    m_d5 = add_main(
        m[11],
        ["d5", "Ne7"],
        comments={0: "The strongest continuation (3 points)! White gains central space and drives the knight back with tempo. [%csl Gd5,Rc6]"},
        nags_map={0: [chess.pgn.NAG_GOOD_MOVE]},
    )
    add_line(m_d5[0], ["Nxe4", "dxc6", "Bxf2+", "Kf1"], comments={3: "White wins a piece."})
    v_na5 = add_line(
        m_d5[0],
        ["Na5", "Bd3", "c6", "b4", "Ng4", "O-O", "Nxf2", "Rxf2", "Bxf2+", "Kxf2", "Qb6+", "Kf1", "Qxb4", "Qc2"],
        comments={13: "Preparing to trap the knight with strong central play."},
    )
    add_line(m_d5[0], ["Ba5+", "Bd2"], comments={1: "White remains clearly better."})

    m_rest = add_main(
        m_d5[1],
        [
            "e5", "Ne4", "O-O", "O-O", "Qe2", "Nc5", "b4", "Na6",
            "d6", "cxd6", "exd6", "Ng6", "Bg5", "Qe8", "Be7", "Kh8",
            "Nc3", "Nxb4", "Rae1", "Nc6", "Bxf8", "Qxe2", "Rxe2", "Nxf8",
            "Re8", "Kg8", "Nd5", "g6", "Ne7+",
        ],
        comments={
            0: "Driving the second knight away as well.",
            2: "White brings the king into safety with a clear positional edge.",
            14: "Infiltrating decisively on the dark squares.",
            28: "Winning decisive material.",
        },
        nags_map={0: [chess.pgn.NAG_GOOD_MOVE], 1: [chess.pgn.NAG_DUBIOUS_MOVE], 2: [chess.pgn.NAG_GOOD_MOVE], 10: [chess.pgn.NAG_GOOD_MOVE]},
    )
    add_line(m_rest[0], ["Ng4", "O-O", "d6"], comments={0: "Black's best defensive try, though White retains an advantage."})
    add_line(m_rest[2], ["d6", "Qe2", "Nc5", "Re1", "O-O", "b4", "Nd7", "exd6"], comments={7: "White wins easily."})
    add_line(m_rest[6], ["Na4", "Bb3"], comments={1: "White retains a winning bind."})
    add_line(m_rest[13], ["Qb2"], comments={0: "Also strong for White."})
    add_line(m_rest[14], ["Nxb4", "Re1"], comments={1: "White still wins comfortably."})
    games.append(g2)

    # Ex 3-3: P. Morphy - A. Meek (Move 1)
    g3 = create_game(
        {
            "Event": "Basic Opening Principles - Exercise 03",
            "Site": "New York",
            "Date": "1857.??.??",
            "Round": "3.03",
            "White": "P. Morphy",
            "Black": "A. Meek",
            "Result": "1-0",
            "Section": "Book Exercises",
            "Topic": "Exploiting pins and opening central files",
        },
        root_comment="Exercise 3-3 (3 points). White to move and open the d-file to exploit Black's uncastled king.",
    )
    m = add_main(
        g3,
        ["e4", "e6", "d4", "c5", "d5", "e5", "f4", "d6", "Nf3", "Bg4", "fxe5", "Bxf3", "Qxf3", "dxe5", "Bb5+", "Nd7", "Nc3", "Ngf6", "Bg5", "Be7"],
        comments={19: "Test position: White to move. Castling earns 1 point, but exploiting the pins immediately by opening the d-file is decisive. [%csl Gd6,Re8][%cal Gd5d6]"},
        nags_map={17: [chess.pgn.NAG_DUBIOUS_MOVE], 19: [chess.pgn.NAG_DUBIOUS_MOVE]},
    )
    add_line(m[16], ["a6"], comments={0: "Driving the bishop back was necessary."})
    add_line(m[18], ["Bd6"], comments={0: "Slightly better than placing the bishop on e7."})
    add_line(m[19], ["O-O", "a6"], comments={0: "Castling scores 1 point, but allows Black to relieve the pin."})
    add_line(m[19], ["O-O-O", "a6"], comments={0: "Long castling scores 1 point, allowing Black time to challenge the pin."})

    m_sol = add_main(
        m[19],
        ["d6", "Bxd6", "O-O-O"],
        comments={
            0: "Correct (3 points)! Opening the d-file to bring the rooks into the attack at once. [%csl Gd6,Gd1][%cal Gd1d6]",
            2: "White is already winning across all defensive tries.",
        },
        nags_map={0: [chess.pgn.NAG_GOOD_MOVE]},
    )
    add_line(m_sol[2], ["Be7", "Bxf6", "Bxf6", "Rxd7"], comments={3: "Winning decisively."})
    add_line(m_sol[2], ["Qe7", "Bxf6", "gxf6", "Nd5", "Qe6", "Nxf6+"], comments={5: "Crushing attack."})
    v_ke7 = add_line(m_sol[2], ["Ke7", "Bxd7", "Kxd7", "Nb5"], comments={3: "Winning the pinned d6-bishop."})
    add_line(v_ke7[1], ["Qxd7", "Nd5+", "Kf8", "Nxf6", "gxf6", "Qxf6"], comments={5: "Winning attack."})
    add_line(m_sol[2], ["a6", "Bxd7+", "Qxd7", "Bxf6", "gxf6", "Qxf6"], comments={5: "Decisive material and positional advantage."})
    games.append(g3)

    # Ex 3-4: P. Morphy - A. Morphy (Diagram FEN)
    fen_3_4 = "r3k1nr/pppq1ppp/1b2b3/n7/3P4/B1NB1N2/P4PPP/R2Q1RK1 w kq - 0 1"
    g4 = create_game(
        {
            "Event": "Basic Opening Principles - Exercise 04",
            "Site": "New Orleans",
            "Date": "1849.??.??",
            "Round": "3.04",
            "White": "P. Morphy",
            "Black": "A. Morphy",
            "Result": "1-0",
            "FEN": fen_3_4,
            "SetUp": "1",
            "Section": "Book Exercises",
            "Topic": "Exploiting an uncastled king in the centre",
        },
        fen=fen_3_4,
        root_comment="Position given as a starting diagram.\n\nExercise 3-4 (3 points). White to move and exploit Black's exposed king in the center. [%csl Re8,Gd5][%cal Gd4d5]",
    )
    add_line(g4, ["Re1", "O-O-O"], comments={0: "Too slow (1 point), allowing Black to castle."})
    add_line(g4, ["Bb5", "c6", "d5", "cxb5", "Ne5"], comments={0: "Somewhat better (2 points) with an attack."})

    m4 = add_main(
        g4,
        ["d5", "Bxd5", "Nxd5", "Qxd5", "Re1+"],
        comments={
            0: "Correct (3 points)! Opening central lines immediately against the uncastled king. [%csl Gd5,Re8]",
            4: "Black resigned in view of the deadly pin along the e-file.",
        },
        nags_map={0: [chess.pgn.NAG_GOOD_MOVE]},
    )
    add_line(m4[0], ["Bg4", "Re1+", "Ne7", "Ne5"], comments={3: "Winning decisively."})
    add_line(m4[0], ["O-O-O", "Ne5", "Qe8", "dxe6", "Qxe6", "Re1"], comments={5: "White wins cleanly."})
    add_line(m4[4], ["Kd8", "Be4", "Qxd1", "Raxd1+", "Kc8", "Bf5+", "Kb8", "Rd8#"], comments={7: "Forced checkmate on the back rank."})
    add_line(m4[4], ["Kd7", "Bb5+"], comments={1: "Winning the black queen immediately."})
    games.append(g4)

    # Ex 3-5: P. Morphy - G. Lyttelton (Move 1)
    g5 = create_game(
        {
            "Event": "Basic Opening Principles - Exercise 05",
            "Site": "Birmingham",
            "Date": "1858.??.??",
            "Round": "3.05",
            "White": "P. Morphy",
            "Black": "G. Lyttelton",
            "Result": "1-0",
            "Section": "Book Exercises",
            "Topic": "Attacking the uncastled king",
        },
        root_comment="Exercise 3-5 (2 points). White to move and exploit the unsafe black king in the center.",
    )
    m = add_main(
        g5,
        ["e4", "e5", "f4", "exf4", "Nf3", "g5", "h4", "g4", "Ne5", "d6", "Nxg4", "Be7", "d4", "Bxh4+", "Nf2", "Bxf2+", "Kxf2", "Nf6", "Nc3", "Qe7", "Bxf4", "Nxe4+", "Nxe4", "Qxe4"],
        comments={23: "Test position: White to move and seize the initiative against Black's central king. [%csl Re8,Gb5][%cal Gf1b5]"},
    )
    m5 = add_main(
        m[23],
        ["Bb5+", "Kf8", "Bh6+", "Kg8", "Rh5", "Bf5", "Qd2", "Bg6", "Re1"],
        comments={
            0: "Correct (2 points)! Developing with check and preventing castling. [%csl Gb5,Re8]",
            8: "Black's position collapses under the coordinated rook and bishop attack.",
        },
        nags_map={0: [chess.pgn.NAG_GOOD_MOVE]},
    )
    add_line(m5[0], ["c6", "Re1"], comments={1: "Pinning the black queen against the king."})
    add_line(m5[0], ["Kd8", "Bg5+"], comments={1: "Winning immediately."})
    games.append(g5)

    # Ex 3-6: Armando - Black (Diagram FEN)
    fen_3_6 = "r2qkb1r/5p1p/p1n5/1p1Npb2/8/N4Q2/PPP2PPP/R3KB1R b KQkq - 0 1"
    g6 = create_game(
        {
            "Event": "Basic Opening Principles - Exercise 06",
            "Site": "World Junior Ch, Innsbruck",
            "Date": "1977.??.??",
            "Round": "3.06",
            "White": "Armando",
            "Black": "Black",
            "Result": "0-1",
            "FEN": fen_3_6,
            "SetUp": "1",
            "Section": "Book Exercises",
            "Topic": "Lead in development and tactical counter-attack",
        },
        fen=fen_3_6,
        root_comment="Position given as a starting diagram.\n\nExercise 3-6 (2 points + 1 bonus point). Black to move and seize the initiative with a central knight leap. [%csl Gd4,Rf3][%cal Gc6d4]",
    )
    m6 = add_main(
        g6,
        [
            "Nd4", "Nc7+", "Qxc7", "Qxa8+", "Ke7", "Rd1", "Nxc2+",
            "Nxc2", "Bxc2", "Qd5", "Bxd1", "Qxd1", "Bh6", "Qb1",
            "Rc8", "Be2", "Qa5+", "b4", "Rc1+", "Bd1", "Rxb1",
            "bxa5", "Ra1", "a4", "bxa4", "O-O",
        ],
        comments={
            0: "Correct (2 points)! Attacking the queen while setting up a deadly knight fork. [%csl Gd4,Rf3]",
            1: "Take 1 bonus point if this counter-check reply was calculated.",
            4: "Black holds a decisive lead in development and attacks energetically.",
            25: "Black emerges with a winning positional and material advantage in the endgame.",
        },
        nags_map={0: [chess.pgn.NAG_GOOD_MOVE], 5: [chess.pgn.NAG_DUBIOUS_MOVE], 6: [chess.pgn.NAG_GOOD_MOVE]},
    )
    add_line(m6[0], ["Nf6+", "Ke7", "Nd5+", "Ke6"], comments={3: "Black stands clearly better."})
    add_line(m6[3], ["Bc8"], comments={0: "Also possible for Black."})
    add_line(m6[4], ["c3", "b4", "cxb4", "Qb6"], comments={3: "Black retains a dangerous attack."})
    add_line(m6[5], ["b4", "Rxd4", "exd4", "Nc4", "Bg7", "Qxa6"], comments={5: "Unclear play."})
    add_line(m6[5], ["Bg7"], comments={0: "Another interesting option for Black."})
    add_line(m6[8], ["Rd2", "Bh6", "Qxh8", "Qa5"], comments={3: "Winning for Black."})
    add_line(m6[13], ["Qa5+", "b4"], comments={1: "White's b-pawn advance was insufficient."})
    games.append(g6)

    # Ex 3-7: J. Van der Wiel - Black (Diagram FEN)
    fen_3_7 = "r5k1/1b2qpbp/3p4/1B2p3/1N6/2P2P2/P5PP/3QK2R b K - 0 1"
    g7 = create_game(
        {
            "Event": "Basic Opening Principles - Exercise 07",
            "Site": "Telechess Olympiad",
            "Date": "1978.??.??",
            "Round": "3.07",
            "White": "J. Van der Wiel",
            "Black": "Black",
            "Result": "0-1",
            "FEN": fen_3_7,
            "SetUp": "1",
            "Section": "Book Exercises",
            "Topic": "Preventing castling and central breakthrough",
        },
        fen=fen_3_7,
        root_comment="Position given as a starting diagram.\n\nExercise 3-7 (3 points). Black to move and prevent White from castling while strengthening the center. [%csl Gd5,Re1][%cal Gd6d5]",
    )
    add_line(g7, ["Bxf3", "gxf3", "Qh4+", "Ke2", "e4", "Bc6"], comments={5: "Premature bishop sacrifice fails after White stabilizes."})
    add_line(g7, ["e4", "O-O", "exf3", "Bc6"], comments={0: "Scores 1 point, though White achieves safety by castling."})

    m7 = add_main(
        g7,
        ["d5", "Be2", "Qc5", "Qd2", "e4", "fxe4", "dxe4", "Bd1", "e3", "Qd3", "Qg5", "Nc2", "Bxg2", "Rg1", "Qh4+", "Ke2", "Qf2#"],
        comments={
            0: "Correct (3 points)! Black prevents castling, reinforces the center, and prepares a decisive kingside attack. [%csl Gd5,Re1]",
            16: "Checkmate!",
        },
        nags_map={0: [chess.pgn.NAG_GOOD_MOVE], 4: [chess.pgn.NAG_GOOD_MOVE]},
    )
    add_line(m7[0], ["Nxd5", "Bxd5", "Qxd5"], comments={2: "Leaves White's queen exposed in the center and drops the advantage."})
    add_line(m7[0], ["O-O", "Qc5+"], comments={1: "Winning the bishop on b5."})
    add_line(m7[4], ["f4", "d4"], comments={1: "Black pushes through decisively in the center."})
    add_line(m7[8], ["Qe2", "Rd8", "O-O", "Rd2"], comments={3: "Black penetrates decisively along the seventh rank."})
    games.append(g7)

    # Ex 3-8: M. Botvinnik - L. Schmid (Diagram FEN)
    fen_3_8 = "r2qk2r/2nbpp1p/p2p1bp1/2p1P3/P1p5/2N5/1PP1BPPP/R1BQ1RK1 w kq - 0 1"
    g8 = create_game(
        {
            "Event": "Basic Opening Principles - Exercise 08",
            "Site": "Leipzig Olympiad (Variation)",
            "Date": "1960.??.??",
            "Round": "3.08",
            "White": "M. Botvinnik",
            "Black": "L. Schmid",
            "Result": "1-0",
            "FEN": fen_3_8,
            "SetUp": "1",
            "Section": "Book Exercises",
            "Topic": "Hindering opponent castling",
        },
        fen=fen_3_8,
        root_comment="Position given as a starting diagram.\n\nExercise 3-8 (2 points). White to move and prevent Black from castling. [%csl Gh6,Re8][%cal Gc1h6]",
    )
    add_main(
        g8,
        ["Bh6"],
        comments={0: "Correct (2 points)! Preventing castling leaves the black king stranded in the center. The c4-pawn is unimportant. [%csl Gh6,Rf8]"},
        nags_map={0: [chess.pgn.NAG_GOOD_MOVE]},
    )
    add_line(
        g8,
        ["Bxc4", "O-O"],
        comments={0: "Recapturing on c4 scores only 1 point, as Black castles cleanly to safety."},
    )
    games.append(g8)

    # Ex 3-9: P. Morphy - Allies (Diagram FEN)
    fen_3_9 = "rn2kb1r/p3qppp/2p2n2/1p2p1B1/2B1P3/1QN5/PPP2PPP/R3K2R w KQkq - 0 1"
    g9 = create_game(
        {
            "Event": "Basic Opening Principles - Exercise 09",
            "Site": "Paris Opera",
            "Date": "1858.??.??",
            "Round": "3.09",
            "White": "P. Morphy",
            "Black": "Allies",
            "Result": "1-0",
            "FEN": fen_3_9,
            "SetUp": "1",
            "Section": "Book Exercises",
            "Topic": "Piece sacrifice to open lines against the king",
        },
        fen=fen_3_9,
        root_comment="Position given as a starting diagram.\n\nExercise 3-9 (3 points). White to move and launch an attack with a dynamic piece sacrifice. [%csl Gb5,Re8][%cal Gc3b5]",
    )
    add_line(g9, ["Nd5", "bxc4"], comments={0: "Fails because the c4-bishop is left hanging."})
    add_line(g9, ["Be2", "Qb4"], comments={0: "Modest retreat scores only 1 point and allows Black to equalize."})

    m9 = add_main(
        g9,
        ["Nxb5", "cxb5", "Bxb5+", "Nbd7", "O-O-O", "Rd8", "Rxd7", "Rxd7", "Rd1", "Qe6", "Bxd7+", "Nxd7", "Qb8+", "Nxb8", "Rd8#"],
        comments={
            0: "Correct (3 points)! Sacrificing a knight to rip open lines against Black's uncastled king. [%csl Gb5,Re8]",
            6: "Maintaining relentless pressure without giving the opponent a single tempo of rest.",
            12: "Brilliant queen sacrifice clearing the d-file.",
            14: "Checkmate!",
        },
        nags_map={0: [chess.pgn.NAG_GOOD_MOVE], 6: [chess.pgn.NAG_GOOD_MOVE], 12: [chess.pgn.NAG_BRILLIANT_MOVE]},
    )
    add_line(m9[2], ["Kd8", "O-O-O+", "Kc8", "Rd3", "Qb4", "Rc3+", "Kb7", "Qxf7+", "Qe7", "Qc4"], comments={9: "White maintains a winning attack."})
    add_line(m9[9], ["Qxe6+", "fxe6", "Bxf6"], comments={2: "Also clearly winning for White."})
    add_line(m9[9], ["Bxf6"], comments={0: "Also winning easily."})
    games.append(g9)

    # Ex 3-10: White - Khatib (Move 1)
    g10 = create_game(
        {
            "Event": "Basic Opening Principles - Exercise 10",
            "Site": "Tunis",
            "Date": "1979.??.??",
            "Round": "3.10",
            "White": "White",
            "Black": "Khatib",
            "Result": "1-0",
            "Section": "Book Exercises",
            "Topic": "Active captures and tactical alertness",
        },
        root_comment="Exercise 3-10 (3 points). White to move and exploit Black's weakening pawn move.",
    )
    m = add_main(
        g10,
        ["d4", "f5", "Nf3", "Nf6", "g3", "e6", "Bg2", "Be7", "O-O", "d5", "c4", "c6", "Nbd2", "O-O", "Ne5", "Nbd7", "Nd3", "Bd6", "Nf3", "Qe8", "Qc2", "b6"],
        comments={21: "Test position: White to move. Check active moves first rather than quiet development. [%csl Gc4,Gd5,Rb6][%cal Gc4d5]"},
        nags_map={21: [chess.pgn.NAG_BLUNDER]},
    )
    add_line(m[21], ["Bf4"], comments={0: "Positional development scores only 1 point, missing the immediate tactic."})

    m10 = add_main(
        m[21],
        ["cxd5", "Bb7", "dxc6", "Qc8", "Ng5", "Re8", "Qa4", "Bxc6", "Bxc6", "Rb8", "Bf4", "Qc7", "Rac1", "Bxf4", "Nxf4", "Qd6", "Qb3"],
        comments={
            0: "Correct (3 points)! Winning a pawn immediately due to the tactical weakness along the long diagonal. [%csl Gd5,Gc6]",
            16: "White converts the extra material cleanly.",
        },
        nags_map={0: [chess.pgn.NAG_GOOD_MOVE]},
    )
    add_line(m10[0], ["cxd5", "Qc6"], comments={1: "White invades decisively on the light squares and wins material."})
    games.append(g10)

    # Ex 3-11: Khatib - Black (Move 1)
    g11 = create_game(
        {
            "Event": "Basic Opening Principles - Exercise 11",
            "Site": "Tunis",
            "Date": "1979.??.??",
            "Round": "3.11",
            "White": "Khatib",
            "Black": "Black",
            "Result": "0-1",
            "Section": "Book Exercises",
            "Topic": "Fighting for the central initiative",
        },
        root_comment="Exercise 3-11 (2 points). Black to move and fight energetically for the initiative.",
    )
    m = add_main(
        g11,
        ["Nf3", "Nf6", "c4", "e6", "d4", "Bb4+", "Nc3", "c5", "e3", "Nc6", "a3", "Bxc3+", "bxc3", "d6", "Bd3", "e5", "Qc2", "Qe7", "d5"],
        comments={18: "Test position: Black to move. Passive retreats concede an edge; strike immediately in the center. [%csl Ge5,Ge4][%cal Ge5e4]"},
    )
    add_line(m[18], ["Na5", "Qa4+"], comments={1: "Bad for Black, dropping the knight to a queen fork."})
    add_line(m[18], ["Nb8", "Nd2"], comments={1: "Too passive, leaving White with a slight advantage."})
    add_line(m[18], ["Nd8", "Nd2"], comments={1: "Too passive, allowing White comfortable play."})

    m11 = add_main(
        m[18],
        [
            "e4", "Bxe4", "Qxe4", "Qxe4+", "Nxe4", "dxc6", "bxc6",
            "Ng1", "Ba6", "f3", "Nxc3", "Kf2", "Na4", "e4", "Bxc4",
            "Bf4", "Ke7", "Nh3", "Rab8", "Rhd1", "Rhd8", "Rd2", "Nb2",
            "Kg1", "f6", "Bg3", "Rb3", "Rb1", "Na4", "Rc1", "d5",
            "exd5", "cxd5", "Nf4", "g5", "Nh5", "Bd3", "Re1+", "Kf7",
            "Bf2", "d4", "Ng3", "Rxa3", "Ne4", "c4", "Bg3", "Bxe4",
            "Rxe4", "Ra1+",
        ],
        comments={
            0: "Correct (2 points)! Black fights dynamically for the initiative instead of retreating passively. [%csl Ge4]",
            1: "Missing the necessary intermediate exchange.",
            48: "Black dominates the endgame and wins.",
        },
        nags_map={0: [chess.pgn.NAG_GOOD_MOVE], 1: [chess.pgn.NAG_DUBIOUS_MOVE]},
    )
    v_dxc6 = add_line(
        m11[0],
        ["dxc6", "exd3", "cxb7", "Bxb7", "Qxd3"],
        comments={4: "Although White has an extra pawn, Black is well placed against the weak c4-pawn."},
    )
    add_line(v_dxc6[0], ["exf3", "gxf3", "bxc6"], comments={2: "Equal play."})
    games.append(g11)

    # Ex 3-12: Bednarski - Sydor (Move 1)
    g12 = create_game(
        {
            "Event": "Basic Opening Principles - Exercise 12",
            "Site": "Wroclaw",
            "Date": "1972.??.??",
            "Round": "3.12",
            "White": "Bednarski",
            "Black": "Sydor",
            "Result": "1-0",
            "Section": "Book Exercises",
            "Topic": "Attacking with a lead in development",
        },
        root_comment="Exercise 3-12 (3 points). White to move and attack energetically with a huge lead in development.",
    )
    m = add_main(
        g12,
        ["e4", "e5", "Nc3", "Nf6", "Nf3", "Bb4", "Nxe5", "Qe7", "Nd3", "Bxc3", "dxc3", "Qxe4+", "Be2", "Qxg2", "Bf3+", "Qh3", "Nf4", "Qh4", "Qe2+", "Kf8"],
        comments={19: "Test position: White to move. Mobilizing rapidly is good, but an energetic queen move creates an immediate threat. [%csl Gc4,Rf8][%cal Ge2c4]"},
        nags_map={13: [chess.pgn.NAG_DUBIOUS_MOVE], 17: [chess.pgn.NAG_DUBIOUS_MOVE]},
    )
    add_line(m[6], ["O-O"], comments={0: "Castling was safer for Black."})
    add_line(m[12], ["O-O", "O-O"], comments={1: "A safer, equal continuation."})
    add_line(m[14], ["Qg6", "Qe2+", "Kd8", "Ne5", "Qf5"], comments={4: "White gains a clear advantage."})
    add_line(m[16], ["Qf5"], comments={0: "Better than returning to h4."})

    add_line(m[19], ["Be3"], comments={0: "Rapid mobilization of all pieces (preparing queenside castling) scores 2 points, though a stronger move exists."})

    m12 = add_main(
        m[19],
        ["Qc4", "g5", "Qxc7", "Na6", "Qd6+", "Kg7", "Be3", "Re8", "O-O-O"],
        comments={
            0: "Correct (3 points)! Energetic attack threatening a decisive knight check on e6. [%csl Gc4,Ge6]",
            8: "Black resigned in view of White's unstoppable mating attack.",
        },
        nags_map={0: [chess.pgn.NAG_GOOD_MOVE]},
    )
    add_line(m12[0], ["Ng4", "Bxg4", "Qxg4", "Qxc7", "Nc6", "Qd6+", "Kg8", "Be3"], comments={7: "White retains a clear advantage."})
    v_qd4 = add_line(m12[1], ["Qd4", "gxf4", "Bxf4", "Qh3", "O-O-O"], comments={4: "Also very strong for White."})
    add_line(v_qd4[3], ["Qxf6", "Qe6+", "Qxe6+", "fxe6"], comments={0: "Winning for White."})
    add_line(m12[6], ["gxf4", "Rg1+"], comments={1: "White wins immediately."})
    # Resignation refutation off 15.O-O-O
    add_line(
        m12[8],
        ["gxf4", "Rhg1+", "Kh8", "Bd4", "Re6", "Qf8#"],
        comments={5: "Checkmate on f8!"},
    )
    games.append(g12)

    return games


def main():
    games = [build_meek_morphy(), build_buecker_black()] + build_exercises()
    save_pgn_file(games, OUTPUT_PGN, lint=True)


if __name__ == "__main__":
    main()
