"""
Chapter 13: Realizing a Material Advantage - Complete PGN Generator (v2.1 Guideline Compliant)
Course: Build Up Your Chess 1: The Fundamentals
Course ID: yusupov_fundamentals_1
"""

import os
import sys
import io
import re
import json
import chess
import chess.pgn

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pgn_utils import (
    create_game,
    add_san_move,
    process_lichess_exercises,
    save_pgn_file,
    check_unparsed_moves_in_comments
)

SOURCE_PGN = r"resources/pgn/Artur Yusupov Books PGN/Yusupov_Artur_The_Fundamentals_1_Build_Up_Your_Chess_Chessable_2019.pgn"

def load_source_games():
    with open(SOURCE_PGN, "r", encoding="utf-8", errors="ignore") as f:
        text = f.read()
    pgn_io = io.StringIO(text)
    games = []
    while True:
        g = chess.pgn.read_game(pgn_io)
        if not g:
            break
        w = g.headers.get("White", "")
        if "material advantage" in w.lower():
            games.append(g)
    return games

def clean_comment(text):
    if not text:
        return ""
    text = re.sub(r'A\.\s*Yusupov', 'White', text)
    text = re.sub(r'Artur\s+Yusupov', 'White', text)
    text = re.sub(r'\bYusupov\b', 'White', text)
    text = re.sub(r'\bour\b', 'the', text, flags=re.IGNORECASE)
    text = re.sub(r'\bmy\b', 'the', text, flags=re.IGNORECASE)
    text = re.sub(r'\bI\b', 'one', text)
    text = re.sub(r'\b\d+\s*\.{1,3}\s*', '', text)
    text = re.sub(r'@@(Start|End)BlockQuote@@', '', text)
    return text.strip()

def build_ch13_theory():
    theory_games = []

    # 13.01: Simplification (13-1)
    # FEN: 1r2r1k1/p4pp1/2p4p/2R1P3/4N2q/7P/P5P1/1B3QK1 w - - 0 1
    h1 = {
        "Event": "Chapter 13: Realizing a Material Advantage - Simplification (Example 1)",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "13.01",
        "White": "Theory Example", "Black": "Theory Example", "Result": "1-0",
        "FEN": "1r2r1k1/p4pp1/2p4p/2R1P3/4N2q/7P/P5P1/1B3QK1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "13", "Section": "Theory",
        "Topic": "Simplification (Example 1)"
    }
    c1 = "With a material advantage, the simplest route to victory is systematic simplification."
    g1 = create_game(h1, fen=h1["FEN"], comment=c1)
    b1 = g1.board()
    n1, _ = add_san_move(g1, b1, "Nd6", "White creates a fork against f7 and e8 while threatening the queen.")
    n1, _ = add_san_move(n1, b1, "Qd4+")
    n1, _ = add_san_move(n1, b1, "Qf2", "Offering queen trade.")
    n1, _ = add_san_move(n1, b1, "Qxf2+")
    n1, _ = add_san_move(n1, b1, "Kxf2")
    n1, _ = add_san_move(n1, b1, "Rxb1")
    n1, _ = add_san_move(n1, b1, "Nxe8", "White captures the rook and secures a trivial technical win.")
    theory_games.append(g1)

    # 13.02: Capablanca -- Ragozin, Moscow 1936 (13-2)
    # FEN: r3r1k1/Bbp2ppn/3b3p/7q/Q3P3/P1N2N1P/1P3PP1/R3R1K1 w - - 0 1
    h2 = {
        "Event": "Chapter 13: Realizing a Material Advantage - Trading Queens (Part 1)",
        "Site": "Moscow 1936", "Date": "2008.??.??", "Round": "13.02",
        "White": "J. Capablanca -- V. Ragozin", "Black": "Theory Example", "Result": "1-0",
        "FEN": "r3r1k1/Bbp2ppn/3b3p/7q/Q3P3/P1N2N1P/1P3PP1/R3R1K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "13", "Section": "Theory",
        "Topic": "Trading Queens (Part 1)"
    }
    c2 = "Capablanca demonstrates the principle: with two extra pawns, White aims for total simplification."
    g2 = create_game(h2, fen=h2["FEN"], comment=c2)
    b2 = g2.board()
    n2, _ = add_san_move(g2, b2, "Qb5", "Offering a queen exchange that eliminates Black's active chances.")
    n2, _ = add_san_move(n2, b2, "Qxb5")
    n2, _ = add_san_move(n2, b2, "Nxb5")
    n2, _ = add_san_move(n2, b2, "Bf4")
    n2, _ = add_san_move(n2, b2, "Be3", "Neutralizing the bishop pair.")
    n2, _ = add_san_move(n2, b2, "Bxe3")
    n2, _ = add_san_move(n2, b2, "Rxe3", "White's central pawns are completely secure.")
    theory_games.append(g2)

    # 13.03: Capablanca -- Ragozin, Moscow 1936 (13-3)
    # FEN: 5k2/r1p2pp1/4b2p/8/8/P4N1P/1P3PP1/2R3K1 w - - 0 1
    h3 = {
        "Event": "Chapter 13: Realizing a Material Advantage - Restricting Counterplay (Part 2)",
        "Site": "Moscow 1936", "Date": "2008.??.??", "Round": "13.03",
        "White": "J. Capablanca -- V. Ragozin", "Black": "Theory Example", "Result": "1-0",
        "FEN": "5k2/r1p2pp1/4b2p/8/8/P4N1P/1P3PP1/2R3K1 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "13", "Section": "Theory",
        "Topic": "Restricting Counterplay (Part 2)"
    }
    c3 = "White's plan consists of preventing the activation of Black's pieces."
    g3 = create_game(h3, fen=h3["FEN"], comment=c3)
    b3 = g3.board()
    n3, _ = add_san_move(g3, b3, "Nd4", "Centralizing the knight and taking away active squares.")
    n3, _ = add_san_move(n3, b3, "Bd7")
    n3, _ = add_san_move(n3, b3, "Rc3")
    n3, _ = add_san_move(n3, b3, "Ke7")
    n3, _ = add_san_move(n3, b3, "b4", "Expanding on the queenside to fix Black's backward c-pawn.")
    n3, _ = add_san_move(n3, b3, "Kd6")
    n3, _ = add_san_move(n3, b3, "f4", "Solidifying central control.")
    theory_games.append(g3)

    # 13.04: Theoretical Endgame (13-4)
    # FEN: 8/2R2pk1/6p1/8/2B1K1P1/8/5r2/8 w - - 0 1
    h4 = {
        "Event": "Chapter 13: Realizing a Material Advantage - Retaining Pawns in Endgames",
        "Site": "Analysis", "Date": "2008.??.??", "Round": "13.04",
        "White": "Theoretical Endgame", "Black": "Theory Example", "Result": "1-0",
        "FEN": "8/2R2pk1/6p1/8/2B1K1P1/8/5r2/8 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "13", "Section": "Theory",
        "Topic": "Retaining Pawns in Endgames"
    }
    c4 = "Exchange pieces, but avoid exchanging pawns! Retaining pawns guarantees winning chances."
    g4 = create_game(h4, fen=h4["FEN"], comment=c4)
    b4 = g4.board()
    n4, _ = add_san_move(g4, b4, "g5", "Fixing Black's pawns on dark squares.")
    n4, _ = add_san_move(n4, b4, "Rf5")
    n4, _ = add_san_move(n4, b4, "Rxf7+", "Trading into a known winning pawn ending.")
    n4, _ = add_san_move(n4, b4, "Rxf7")
    n4, _ = add_san_move(n4, b4, "Bxf7")
    n4, _ = add_san_move(n4, b4, "Kxf7")
    n4, _ = add_san_move(n4, b4, "Kd5", "White seizes the opposition and wins trivially.")
    theory_games.append(g4)

    # 13.05: Yusupov -- Shirov, Moscow 1992 (13-5)
    # FEN: 4Q3/5p1k/p2p2pb/5r1N/2P1B3/7P/P3RPK1/1r2n3 w - - 0 1
    h5 = {
        "Event": "Chapter 13: Realizing a Material Advantage - Returning Material to Defuse Threats",
        "Site": "Moscow 1992", "Date": "2008.??.??", "Round": "13.05",
        "White": "A. Yusupov -- A. Shirov", "Black": "Theory Example", "Result": "1-0",
        "FEN": "4Q3/5p1k/p2p2pb/5r1N/2P1B3/7P/P3RPK1/1r2n3 w - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "13", "Section": "Theory",
        "Topic": "Returning Material to Defuse Threats"
    }
    c5 = "Returning a portion of extra material can extinguish all enemy counterplay."
    g5 = create_game(h5, fen=h5["FEN"], comment=c5)
    b5 = g5.board()
    n5, _ = add_san_move(g5, b5, "Rxe1", "Eliminating Black's dangerous passed knight.")
    n5, _ = add_san_move(n5, b5, "Rxe1")
    n5, _ = add_san_move(n5, b5, "Bxf5", "Winning the exchange.")
    n5, _ = add_san_move(n5, b5, "Rxe8")
    n5, _ = add_san_move(n5, b5, "Nf6+")
    n5, _ = add_san_move(n5, b5, "Kg7")
    n5, _ = add_san_move(n5, b5, "Nxe8+")
    n5, _ = add_san_move(n5, b5, "Kf8")
    n5, _ = add_san_move(n5, b5, "Bd7", "Black resigned due to decisive material deficit.")
    theory_games.append(g5)

    # 13.06: Gligoric -- Smyslov, Zurich 1953 (13-6)
    # FEN: 2r2rk1/p4ppp/1p2pn2/4p3/2P1P3/1PN3P1/P2R1PK1/R7 b - - 0 1
    h6 = {
        "Event": "Chapter 13: Realizing a Material Advantage - Smyslov's Technique (Part 1)",
        "Site": "Zurich 1953", "Date": "2008.??.??", "Round": "13.06",
        "White": "S. Gligoric -- V. Smyslov", "Black": "Theory Example", "Result": "0-1",
        "FEN": "2r2rk1/p4ppp/1p2pn2/4p3/2P1P3/1PN3P1/P2R1PK1/R7 b - - 0 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "13", "Section": "Theory",
        "Topic": "Smyslov's Technique (Part 1)"
    }
    c6 = "Smyslov demonstrates how methodical trading limits counter-chances."
    g6 = create_game(h6, fen=h6["FEN"], comment=c6)
    b6 = g6.board()
    n6, _ = add_san_move(g6, b6, "Rfd8", "Contesting the open d-file.")
    n6, _ = add_san_move(n6, b6, "Rad1")
    n6, _ = add_san_move(n6, b6, "Rxd2", "White has fewer chances with one pair of rooks exchanged.")
    n6, _ = add_san_move(n6, b6, "Rxd2")
    n6, _ = add_san_move(n6, b6, "Kf8", "Centralizing the king in the endgame.")
    n6, _ = add_san_move(n6, b6, "f3")
    n6, _ = add_san_move(n6, b6, "Ke7")
    theory_games.append(g6)

    # 13.07: Gligoric -- Smyslov, Zurich 1953 (13-7)
    # FEN: 2r5/p3kppp/1p2pn2/4p3/2P1P3/1PN2PP1/P2R1K2/8 b - - 2 1
    h7 = {
        "Event": "Chapter 13: Realizing a Material Advantage - Smyslov's Technique (Part 2)",
        "Site": "Zurich 1953", "Date": "2008.??.??", "Round": "13.07",
        "White": "S. Gligoric -- V. Smyslov", "Black": "Theory Example", "Result": "0-1",
        "FEN": "2r5/p3kppp/1p2pn2/4p3/2P1P3/1PN2PP1/P2R1K2/8 b - - 2 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "13", "Section": "Theory",
        "Topic": "Smyslov's Technique (Part 2)"
    }
    c7 = "Black advances on the kingside while keeping White contained on the queenside."
    g7 = create_game(h7, fen=h7["FEN"], comment=c7)
    b7 = g7.board()
    n7, _ = add_san_move(g7, b7, "h5")
    n7, _ = add_san_move(n7, b7, "Ke3")
    n7, _ = add_san_move(n7, b7, "g5")
    n7, _ = add_san_move(n7, b7, "Rh2")
    n7, _ = add_san_move(n7, b7, "Rd8", "Black methodically improves his position without haste.")
    n7, _ = add_san_move(n7, b7, "Rh1")
    n7, _ = add_san_move(n7, b7, "g4", "Fixing White's kingside pawn structure.")
    theory_games.append(g7)

    # 13.08: Gligoric -- Smyslov, Zurich 1953 (13-8)
    # FEN: 8/p3kp2/1p2p3/4p2p/2PrP1n1/1PN3P1/P3K3/5R2 b - - 7 1
    h8 = {
        "Event": "Chapter 13: Realizing a Material Advantage - Smyslov's Technique (Part 3)",
        "Site": "Zurich 1953", "Date": "2008.??.??", "Round": "13.08",
        "White": "S. Gligoric -- V. Smyslov", "Black": "Theory Example", "Result": "0-1",
        "FEN": "8/p3kp2/1p2p3/4p2p/2PrP1n1/1PN3P1/P3K3/5R2 b - - 7 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "13", "Section": "Theory",
        "Topic": "Smyslov's Technique (Part 3)"
    }
    c8 = "Black transfers the king to safety to unburden his pieces."
    g8 = create_game(h8, fen=h8["FEN"], comment=c8)
    b8 = g8.board()
    n8, _ = add_san_move(g8, b8, "Kf8", "Heading toward g7 and f6.")
    n8, _ = add_san_move(n8, b8, "Rd1")
    n8, _ = add_san_move(n8, b8, "Ke7")
    n8, _ = add_san_move(n8, b8, "Rxd4")
    n8, _ = add_san_move(n8, b8, "exd4")
    n8, _ = add_san_move(n8, b8, "Nb5")
    n8, _ = add_san_move(n8, b8, "a6")
    theory_games.append(g8)

    # 13.09: Gligoric -- Smyslov, Zurich 1953 (13-9)
    # FEN: 8/p4pk1/1p2p3/4p2p/2PrP1n1/1PNR2P1/P3K3/8 b - - 11 1
    h9 = {
        "Event": "Chapter 13: Realizing a Material Advantage - Smyslov's Technique (Part 4)",
        "Site": "Zurich 1953", "Date": "2008.??.??", "Round": "13.09",
        "White": "S. Gligoric -- V. Smyslov", "Black": "Theory Example", "Result": "0-1",
        "FEN": "8/p4pk1/1p2p3/4p2p/2PrP1n1/1PNR2P1/P3K3/8 b - - 11 1", "SetUp": "1",
        "Annotator": "Chess Analysis", "Chapter": "13", "Section": "Theory",
        "Topic": "Smyslov's Technique (Part 4)"
    }
    c9 = "The final technical stage: trading off White's active rook."
    g9 = create_game(h9, fen=h9["FEN"], comment=c9)
    b9 = g9.board()
    n9, _ = add_san_move(g9, b9, "Kf6", "Protecting the pawn and driving away White's pieces.")
    n9, _ = add_san_move(n9, b9, "Nb5")
    n9, _ = add_san_move(n9, b9, "Rxd3")
    n9, _ = add_san_move(n9, b9, "Kxd3")
    n9, _ = add_san_move(n9, b9, "a5", "Fixing the queenside pawns and winning with outside pawn advances.")
    theory_games.append(g9)

    return theory_games

def build_ch13_exercises(source_games):
    exercise_meta = [
        ("13.E01", "ex13-1", "Exercise 13-1", "J. Capablanca -- V. Ragozin", "Moscow 1936", "8/2pb1p2/r2k2pp/8/1P1K1P2/P3R2P/4N1P1/8 w - - 0 1", "1-0", "2 points", r"\(\star\star\)"),
        ("13.E02", "ex13-2", "Exercise 13-2", "M. Glienke -- A. Yusupov", "Bremen 1998", "8/8/6p1/pp1k1p1p/3p3P/1P4P1/P1R1KP2/3r4 b - - 0 1", "0-1", "2 points", r"\(\star\star\)"),
        ("13.E03", "ex13-3", "Exercise 13-3", "A. Yusupov -- N. Short", "Linares 1992", "7k/6p1/7p/4RN1r/5K2/6P1/8/8 w - - 0 1", "1-0", "2 points", r"\(\star\star\)"),
        ("13.E04", "ex13-4", "Exercise 13-4", "A. Yusupov -- N. Short", "Dubai 1986", "3r3k/7p/1pr2b2/p2p4/8/P6Q/1P5P/5R1K w - - 0 1", "1-0", "1 point", r"\(\star\)"),
        ("13.E05", "ex13-5", "Exercise 13-5", "Zhuravlev", "Analysis", "7k/1b5p/2q3p1/5p2/2P4P/8/1P3Q2/2R3K1 w - - 0 1", "1-0", "2 points", r"\(\star\star\)"),
        ("13.E06", "ex13-6", "Exercise 13-6", "J. Capablanca -- V. Ragozin", "Moscow 1936", "r5b1/8/2k3pp/1N3p2/1K3P2/P3R2P/6P1/8 w - - 0 1", "1-0", "2 points", r"\(\star\star\)"),
        ("13.E07", "ex13-7", "Exercise 13-7", "A. Yusupov -- G. Timoschenko", "Ashkhabad 1978", "8/k1q2p1p/8/1QN5/8/8/P4PPP/4b1K1 w - - 0 1", "1-0", "1 point", r"\(\star\)"),
        ("13.E08", "ex13-8", "Exercise 13-8", "B. Smith -- A. Yusupov", "Cherry Hill 2002", "8/5p2/4p1p1/3nP1Nk/pr3P2/R2K2P1/8/8 b - - 0 1", "0-1", "2 points", r"\(\star\star\)"),
        ("13.E09", "ex13-9", "Exercise 13-9", "D. Pirrot -- A. Yusupov", "Saarbrücken 2002", "8/5Rbk/4p3/3pP2P/1P5p/3r4/3n4/6RK b - - 0 1", "0-1", "2 points", r"\(\star\star\)"),
        ("13.E10", "ex13-10", "Exercise 13-10", "A. Yusupov -- I. Nemet", "Swiss Team Ch 2001", "4Q3/4p1k1/4Pb2/5Pp1/8/5qNK/5P2/8 w - - 0 1", "1-0", "2 points", r"\(\star\star\)"),
        ("13.E11", "ex13-11", "Exercise 13-11", "A. Yusupov -- E. Lobron", "Stockholm 2003", "4b1k1/1p3p1p/2r1pp2/p7/1P6/P7/B1n2PPP/2R1R1K1 w - - 0 1", "1-0", "1 point", r"\(\star\)"),
        ("13.E12", "ex13-12", "Exercise 13-12", "S. Djuric -- A. Yusupov", "Sarajevo 1984", "8/8/8/8/1R1P4/2P2kb1/7r/6K1 b - - 0 1", "0-1", "2 points", r"\(\star\star\)"),
    ]

    exercises = []
    # source_games indices 12 to 23 correspond to exercises 13-1 to 13-12
    for idx, (rnd, diag_id, title, white_hdr, site_hdr, fen, res, pts, stars) in enumerate(exercise_meta, 12):
        src_g = source_games[idx]
        headers = {
            "Event": f"{title}: {white_hdr}",
            "Site": site_hdr,
            "Date": "2008.??.??",
            "Round": rnd,
            "White": white_hdr,
            "Black": f"Exercise ({pts})",
            "Result": res,
            "FEN": fen,
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Chapter": "13",
            "Section": "Book Exercises",
            "Topic": title
        }
        g = create_game(headers, fen=fen, comment=clean_comment(src_g.comment))
        b = g.board()
        n = g
        src_node = src_g
        while src_node.variations:
            nxt = src_node.variation(0)
            san = src_node.board().san(nxt.move)
            cmt = clean_comment(nxt.comment)
            n, _ = add_san_move(n, b, san, cmt)
            src_node = nxt
        exercises.append((g, diag_id, title, white_hdr, fen, stars))
    return exercises

def main():
    print("Loading source games for Chapter 13...")
    source_games = load_source_games()
    print(f"Found {len(source_games)} source games.")

    theory_games = build_ch13_theory()
    print(f"Built {len(theory_games)} theory games.")

    book_ex_tuples = build_ch13_exercises(source_games)
    book_ex_games = [t[0] for t in book_ex_tuples]
    print(f"Built {len(book_ex_games)} book exercise games.")

    lic_json = "chapters/yusupov_fundamentals_1/Chapter13_Realizing_a_material_advantage/lichess_exercises.json"
    lichess_games = process_lichess_exercises(lic_json, 13, "Realizing a Material Advantage")
    print(f"Built {len(lichess_games)} lichess exercise games.")

    all_games = theory_games + book_ex_games + lichess_games
    print(f"Total Chapter 13 games: {len(all_games)}")

    for g in all_games:
        warnings = check_unparsed_moves_in_comments(g)
        if warnings:
            print(f"Warning in {g.headers.get('Event')}: {warnings}")

    ch_dir = "chapters/yusupov_fundamentals_1/Chapter13_Realizing_a_material_advantage"
    pgn_db = "PGN Database/yusupov_fundamentals_1"
    mod_db = os.path.join(pgn_db, "modules")

    os.makedirs(ch_dir, exist_ok=True)
    os.makedirs(mod_db, exist_ok=True)

    ch_pgn_path = os.path.join(ch_dir, "Chapter13_Realizing_a_material_advantage.pgn")
    save_pgn_file(all_games, ch_pgn_path)
    print(f"Saved: {ch_pgn_path}")

    db_pgn_path = os.path.join(pgn_db, "Chapter13_Realizing_a_material_advantage.pgn")
    save_pgn_file(all_games, db_pgn_path)
    print(f"Saved: {db_pgn_path}")

    th_path = os.path.join(mod_db, "Chapter13_Theory.pgn")
    save_pgn_file(theory_games, th_path)
    print(f"Saved: {th_path}")

    bk_path = os.path.join(mod_db, "Chapter13_Book_Exercises.pgn")
    save_pgn_file(book_ex_games, bk_path)
    print(f"Saved: {bk_path}")

    lic_path = os.path.join(mod_db, "Chapter13_Lichess_Exercises.pgn")
    save_pgn_file(lichess_games, lic_path)
    print(f"Saved: {lic_path}")

    ini_path = os.path.join(pgn_db, "Chapter13_Realizing_a_material_advantage.ini")
    with open(ini_path, "w", encoding="utf-8") as f:
        f.write("[InternetShortcut]\n")
        f.write(f"URL=file:///{os.path.abspath(db_pgn_path).replace(os.sep, '/')}\n")
    print(f"Saved: {ini_path}")

    diagrams = {}
    theory_diagrams_meta = [
        ("13-1", "Chapter 13: Realizing a Material Advantage - Simplification (Example 1)", "1r2r1k1/p4pp1/2p4p/2R1P3/4N2q/7P/P5P1/1B3QK1 w - - 0 1", "White", "Theory Example", "Simplification (Example 1)"),
        ("13-2", "Chapter 13: Realizing a Material Advantage - Trading Queens (Part 1)", "r3r1k1/Bbp2ppn/3b3p/7q/Q3P3/P1N2N1P/1P3PP1/R3R1K1 w - - 0 1", "White", "J. Capablanca -- V. Ragozin", "Trading Queens (Part 1)"),
        ("13-3", "Chapter 13: Realizing a Material Advantage - Restricting Counterplay (Part 2)", "5k2/r1p2pp1/4b2p/8/8/P4N1P/1P3PP1/2R3K1 w - - 0 1", "White", "J. Capablanca -- V. Ragozin", "Restricting Counterplay (Part 2)"),
        ("13-4", "Chapter 13: Realizing a Material Advantage - Retaining Pawns in Endgames", "8/2R2pk1/6p1/8/2B1K1P1/8/5r2/8 w - - 0 1", "White", "Theoretical Endgame", "Retaining Pawns in Endgames"),
        ("13-5", "Chapter 13: Realizing a Material Advantage - Returning Material to Defuse Threats", "4Q3/5p1k/p2p2pb/5r1N/2P1B3/7P/P3RPK1/1r2n3 w - - 0 1", "White", "A. Yusupov -- A. Shirov", "Returning Material to Defuse Threats"),
        ("13-6", "Chapter 13: Realizing a Material Advantage - Smyslov's Technique (Part 1)", "2r2rk1/p4ppp/1p2pn2/4p3/2P1P3/1PN3P1/P2R1PK1/R7 b - - 0 1", "Black", "S. Gligoric -- V. Smyslov", "Smyslov's Technique (Part 1)"),
        ("13-7", "Chapter 13: Realizing a Material Advantage - Smyslov's Technique (Part 2)", "2r5/p3kppp/1p2pn2/4p3/2P1P3/1PN2PP1/P2R1K2/8 b - - 2 1", "Black", "S. Gligoric -- V. Smyslov", "Smyslov's Technique (Part 2)"),
        ("13-8", "Chapter 13: Realizing a Material Advantage - Smyslov's Technique (Part 3)", "8/p3kp2/1p2p3/4p2p/2PrP1n1/1PN3P1/P3K3/5R2 b - - 7 1", "Black", "S. Gligoric -- V. Smyslov", "Smyslov's Technique (Part 3)"),
        ("13-9", "Chapter 13: Realizing a Material Advantage - Smyslov's Technique (Part 4)", "8/p4pk1/1p2p3/4p2p/2PrP1n1/1PNR2P1/P3K3/8 b - - 11 1", "Black", "S. Gligoric -- V. Smyslov", "Smyslov's Technique (Part 4)"),
    ]
    for diag_id, title, fen, to_move, src, cap in theory_diagrams_meta:
        diagrams[diag_id] = {
            "title": title,
            "fen": fen,
            "to_move": to_move,
            "source": src,
            "caption": cap
        }

    for g, diag_id, title, white_hdr, fen, stars in book_ex_tuples:
        board = chess.Board(fen)
        to_move = "White" if board.turn == chess.WHITE else "Black"
        diagrams[diag_id] = {
            "title": f"Chapter 13: Realizing a Material Advantage - {title}",
            "fen": fen,
            "to_move": to_move,
            "source": white_hdr,
            "caption": title
        }

    with open(lic_json, "r", encoding="utf-8") as f:
        lic_data = json.load(f)
    for idx, p in enumerate(lic_data, 1):
        diagrams[f"lic-{idx}"] = {
            "title": f"Chapter 13: Realizing a Material Advantage - Lichess Exercise {idx:02d}",
            "fen": p["fen"],
            "to_move": p["to_move"],
            "source": f"Rating {p['rating']}",
            "caption": f"Lichess #{p['id']} ({p['rating']})"
        }

    diag_json_path = os.path.join(ch_dir, "diagrams.json")
    with open(diag_json_path, "w", encoding="utf-8") as f:
        json.dump(diagrams, f, indent=2)
    print(f"Saved: {diag_json_path} ({len(diagrams)} diagrams)")

if __name__ == "__main__":
    main()
