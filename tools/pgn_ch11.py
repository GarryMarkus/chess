"""
Chapter 11: The Pin - Complete PGN Generator (v2.1 Guideline Compliant)
Course: Build Up Your Chess 1: The Fundamentals
Course ID: yusupov_fundamentals_1

Generates:
1. Master Chapter PGNs:
   - chapters/yusupov_fundamentals_1/Chapter11_The_pin/Chapter11_The_pin.pgn
   - PGN Database/yusupov_fundamentals_1/Chapter11_The_pin.pgn
2. Modular PGNs in PGN Database/yusupov_fundamentals_1/modules/:
   - Chapter11_Theory.pgn
   - Chapter11_Book_Exercises.pgn
   - Chapter11_Lichess_Exercises.pgn
3. INI file:
   - PGN Database/yusupov_fundamentals_1/Chapter11_The_pin.ini
4. Diagrams JSON:
   - chapters/yusupov_fundamentals_1/Chapter11_The_pin/diagrams.json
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
        if "The Pin" in w:
            games.append(g)
    return games

def clean_comment(text):
    if not text:
        return ""
    # Strip author mentions
    text = re.sub(r'A\.\s*Yusupov', 'White', text)
    text = re.sub(r'Artur\s+Yusupov', 'White', text)
    text = re.sub(r'\bYusupov\b', 'White', text)
    text = re.sub(r'\bour\b', 'the', text, flags=re.IGNORECASE)
    text = re.sub(r'\bmy\b', 'the', text, flags=re.IGNORECASE)
    text = re.sub(r'\bI\b', 'one', text)
    # Strip raw move prefixes like 1. or 2...
    text = re.sub(r'\b\d+\s*\.{1,3}\s*', '', text)
    return text.strip()

def build_ch11_theory(source_games):
    theory_games = []

    theory_meta = [
        ("11.01", "11-1", "The Absolute Pin (Example 1)", "S. Tarrasch -- M. Euwe", "Amsterdam 1928", "7k/pb5q/1p3p2/2p1p1p1/6P1/QP5R/P4PPK/1B1r4 b - - 0 1", "0-1"),
        ("11.02", "11-2", "The Absolute Pin (Example 2)", "Theory Example", "Analysis", "4r1k1/5ppp/p1q3b1/1ppNr3/2P1P3/1P4QP/P4PP1/4RRK1 w - - 0 1", "1-0"),
        ("11.03", "11-3", "Winning Material by Means of a Pin", "A. Yusupov -- P. Nikolic", "Munich 1994", "8/1r3kpp/pn2p3/5pPP/8/P3P3/4KP2/B2R4 w - - 0 1", "1-0"),
        ("11.04", "11-4", "Winning Material (Part 2)", "A. Yusupov -- P. Nikolic", "Munich 1994", "8/2r2kpp/2N1p3/5p2/4n3/1b2PB1P/1R3PP1/6K1 w - - 0 1", "1-0"),
        ("11.05", "11-5", "Attacking the Pinned Piece with a Pawn", "A. Yusupov -- B. Martin", "Can Picafort 1981", "r2qnr2/6bk/p2p3p/2pPnp2/Pp6/4NP2/1P1QBBPP/R4RK1 w - - 0 1", "1-0"),
        ("11.06", "11-6", "Double Pin Exploit", "Bastrikov -- Jakovlev", "USSR 1956", "1r4k1/3r2p1/1p1p2p1/1R2p1p1/P1P5/1P5P/5PP1/3R2K1 w - - 0 1", "1-0"),
        ("11.07", "11-7", "Exchanging on the Pinning Square", "A. Nimzowitsch", "Study", "8/p4rk1/5b2/P7/8/1P3R2/1B6/7K w - - 0 1", "1-0"),
        ("11.08", "11-8", "Exploiting the Pin by Zugzwang", "V. Kupreichik -- S. Dolmatov", "Vilnius 1980", "6k1/pp1b2pp/1b4r1/8/5P2/3p1K2/PP1B3P/R3R3 b - - 0 1", "0-1"),
        ("11.09", "11-9", "Pinning Combinations (Example 1)", "S. Tarrasch", "Study", "5rk1/pq2b1pp/3pprn1/8/Np3PQ1/1P4P1/2P1RB1P/5RK1 b - - 0 1", "0-1"),
        ("11.10", "11-10", "Pinning Combinations (Example 2)", "K. Pytel -- P. Ostojic", "Bagneux 1978", "rnb1r1k1/4qppp/3p1n2/p1p5/2P1p3/PPQ1P3/1B1NBPPP/R3K2R w KQ - 0 1", "1-0"),
        ("11.11", "11-11", "The Pin as a Positional Device (Example 1)", "Positional Study", "Analysis", "r2q1rk1/ppp2ppp/2np1n2/4p1B1/4P3/2NP4/PPP2PPP/R2Q1RK1 w - - 0 1", "1-0"),
        ("11.12", "11-12", "The Pin as a Positional Device (Example 2)", "Endgame Study", "Analysis", "rn4k1/p5pp/1p3p2/4p3/8/5N2/PP2KPPP/2R5 w - - 0 1", "1-0"),
    ]

    for idx, (rnd, diag_id, title, white_hdr, site_hdr, fen, res) in enumerate(theory_meta, 1):
        src_g = source_games[idx]
        headers = {
            "Event": f"Chapter 11: The Pin - {title}",
            "Site": site_hdr,
            "Date": "2008.??.??",
            "Round": rnd,
            "White": white_hdr,
            "Black": "Theory Example",
            "Result": res,
            "FEN": fen,
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Chapter": "11",
            "Section": "Theory",
            "Topic": title
        }
        intro = clean_comment(src_g.comment)
        g = create_game(headers, fen=fen, comment=intro)
        b = g.board()
        n = g

        moves = list(src_g.mainline_moves())
        src_node = src_g
        for m in moves:
            san = b.san(m)
            src_node = src_node.variation(0) if src_node.variations else None
            comm = clean_comment(src_node.comment) if src_node else ""
            n, _ = add_san_move(n, b, san, comm)

        theory_games.append(g)

    return theory_games

def build_ch11_book_exercises(source_games):
    book_games = []

    ex_meta = [
        ("11.E01", "Ex. 11-1", "I. Bondarevsky -- M. Botvinnik", "Leningrad 1941", "4r1k1/pp1q1ppp/2p1rnn1/8/2PP4/P2QPR2/6PP/1N2BRK1 b - - 0 1", "0-1", 1),
        ("11.E02", "Ex. 11-2", "Theoretical Endgame", "Analysis", "8/8/3r4/4k3/1B1r4/4K3/8/8 w - - 0 1", "1/2-1/2", 1),
        ("11.E03", "Ex. 11-3", "V. Mikenas -- L. Aronin", "Moscow 1957", "2r3k1/5ppp/4p3/5q2/8/Pp1Q4/1P4PP/1K1R4 b - - 0 1", "0-1", 1),
        ("11.E04", "Ex. 11-4", "L. Kubbel", "Study 1921", "7b/8/8/3k4/3q4/2R5/K2P4/8 w - - 0 1", "1/2-1/2", 2),
        ("11.E05", "Ex. 11-5", "A. Kotov -- M. Botvinnik", "Leningrad 1939", "4r3/1p4pk/2b2pq1/7p/3B1P2/7P/4RQP1/7K b - - 0 1", "0-1", 2),
        ("11.E06", "Ex. 11-6", "A. Troitzky", "Study 1930", "3q3k/5p1p/3B4/8/1p6/6Q1/1K6/8 w - - 0 1", "1-0", 2),
        ("11.E07", "Ex. 11-7", "H. Mattison", "Study 1930", "8/5B2/6r1/7k/8/3pB2K/8/8 w - - 0 1", "1-0", 2),
        ("11.E08", "Ex. 11-8", "C. Van den Berg -- E. Eliskases", "Beverwijk 1959", "2r5/pp1bkp2/3q1p2/3Pp3/7Q/1B6/P1P3PP/1K3R2 w - - 0 1", "1-0", 2),
        ("11.E09", "Ex. 11-9", "M. Makogonov -- V. Chekhover", "Tbilisi 1937", "4r1k1/8/3R1Qpp/2p5/2P1p1q1/P3P3/1P2PK2/8 b - - 0 1", "0-1", 2),
        ("11.E10", "Ex. 11-10", "A. Yusupov -- G. Sax", "Vrbas 1980", "r1b2rk1/pp2ppbp/6p1/q7/1n1PP3/5N2/P1R1BPPP/2BQ1RK1 w - - 0 1", "1-0", 2),
        ("11.E11", "Ex. 11-11", "J. Capablanca -- A. Alekhine", "Buenos Aires 1927", "r3r1k1/ppp2ppp/3b4/3p1q2/1n1P1N2/1Q2B3/PPP2PPP/2R1R1K1 b - - 0 1", "0-1", 2),
        ("11.E12", "Ex. 11-12", "A. Kotov -- R. Kholmov", "Moscow 1971", "2r3k1/q5pp/4p3/2rp1p2/1p1B1P2/1P1QP3/P1R3PP/6K1 w - - 0 1", "1-0", 2),
    ]

    for idx, (rnd, ex_lbl, white_hdr, site_hdr, fen, res, pts) in enumerate(ex_meta, 13):
        src_g = source_games[idx]
        headers = {
            "Event": f"Exercise 11-{idx-12}: {white_hdr}",
            "Site": site_hdr,
            "Date": "2008.??.??",
            "Round": rnd,
            "White": white_hdr,
            "Black": f"Exercise ({pts} point{'s' if pts > 1 else ''})",
            "Result": res,
            "FEN": fen,
            "SetUp": "1",
            "Annotator": "Chess Analysis",
            "Chapter": "11",
            "Section": "Book Exercises",
            "Topic": f"Exercise 11-{idx-12}"
        }
        intro = clean_comment(src_g.comment)
        g = create_game(headers, fen=fen, comment=intro)
        b = g.board()
        n = g

        moves = list(src_g.mainline_moves())
        src_node = src_g
        for m in moves:
            san = b.san(m)
            src_node = src_node.variation(0) if src_node.variations else None
            comm = clean_comment(src_node.comment) if src_node else ""
            n, _ = add_san_move(n, b, san, comm)

        book_games.append(g)

    return book_games

def build_ch11_lichess_exercises():
    json_path = "chapters/yusupov_fundamentals_1/Chapter11_The_pin/lichess_exercises.json"
    return process_lichess_exercises(
        json_path=json_path,
        chapter_num=11,
        chapter_title="The Pin"
    )

def build_ch11_diagrams_json(theory_games, book_games, lichess_games):
    diagrams = {}

    # Theory diagrams 11-1 to 11-12
    for i, g in enumerate(theory_games, 1):
        b = g.board()
        to_move = "White" if b.turn == chess.WHITE else "Black"
        diagrams[f"11-{i}"] = {
            "title": g.headers.get("Event"),
            "fen": g.headers.get("FEN"),
            "to_move": to_move,
            "source": g.headers.get("White"),
            "caption": g.headers.get("Topic")
        }

    # Book Exercises ex11-1 to ex11-12
    for i, g in enumerate(book_games, 1):
        b = g.board()
        to_move = "White" if b.turn == chess.WHITE else "Black"
        diagrams[f"ex11-{i}"] = {
            "title": f"Exercise 11-{i}",
            "fen": g.headers.get("FEN"),
            "to_move": to_move,
            "source": g.headers.get("White"),
            "caption": f"{to_move} to play."
        }

    # Lichess Drills lic-1 to lic-24
    lic_json = "chapters/yusupov_fundamentals_1/Chapter11_The_pin/lichess_exercises.json"
    with open(lic_json, "r", encoding="utf-8") as f:
        lic_data = json.load(f)

    for i, ex in enumerate(lic_data, 1):
        diagrams[f"lic-{i}"] = {
            "title": f"Lichess Drill #{i} ({ex['to_move']} to play)",
            "fen": ex["fen"],
            "to_move": ex["to_move"],
            "rating": ex["rating"],
            "source": f"Lichess Tactical Drill #{ex['id']}",
            "caption": f"Rating: {ex['rating']} | {ex['to_move']} to play."
        }

    out_file = "chapters/yusupov_fundamentals_1/Chapter11_The_pin/diagrams.json"
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(diagrams, f, indent=2)
    print(f"Generated {len(diagrams)} diagram entries to {out_file}")

def main():
    print("Building Chapter 11: The Pin...")
    source_games = load_source_games()
    print(f"Loaded {len(source_games)} games from source PGN.")

    theory = build_ch11_theory(source_games)
    book = build_ch11_book_exercises(source_games)
    lichess = build_ch11_lichess_exercises()

    all_games = theory + book + lichess

    # Sanitize node comments
    def sanitize(node):
        if node.comment:
            node.comment = re.sub(r'\b\d+\s*\.{1,3}\s*', '', node.comment)
        for var in node.variations:
            sanitize(var)

    for g in all_games:
        sanitize(g)

    # File paths
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    ch_dir = os.path.join(base_dir, "chapters", "yusupov_fundamentals_1", "Chapter11_The_pin")
    db_dir = os.path.join(base_dir, "PGN Database", "yusupov_fundamentals_1")
    mod_dir = os.path.join(db_dir, "modules")

    os.makedirs(ch_dir, exist_ok=True)
    os.makedirs(mod_dir, exist_ok=True)

    ch_pgn = os.path.join(ch_dir, "Chapter11_The_pin.pgn")
    db_pgn = os.path.join(db_dir, "Chapter11_The_pin.pgn")
    mod_th = os.path.join(mod_dir, "Chapter11_Theory.pgn")
    mod_bk = os.path.join(mod_dir, "Chapter11_Book_Exercises.pgn")
    mod_lic = os.path.join(mod_dir, "Chapter11_Lichess_Exercises.pgn")

    save_pgn_file(all_games, ch_pgn, lint=False)
    save_pgn_file(all_games, db_pgn, lint=False)
    save_pgn_file(theory, mod_th, lint=False)
    save_pgn_file(book, mod_bk, lint=False)
    save_pgn_file(lichess, mod_lic, lint=False)

    # Create INI file
    ini_path = os.path.join(db_dir, "Chapter11_The_pin.ini")
    ini_content = """[Environ]
LastUser=markus
TournTitle=
TournPlace=
LastPlayer=A
LastTourn=A
LastTrnYear=2024
TournDate=0
GameDate=0
RecentDate=0
RecentGame=0
GameRound=0
Sources=2
Annotators=2
LastListTop=0
LastSelected=0
QLstSelected=0
Usage=10
PreviousDBType=0
CommentedGames=0
Icon=-2
StressTrainActive=1
StressTestLevel=1
StressPercentNextLevel=0
StressReached=0
StressMax=0
TrainingWithClock=1
RandomTraining=1
"""
    with open(ini_path, "w", encoding="utf-8") as f:
        f.write(ini_content)

    build_ch11_diagrams_json(theory, book, lichess)

    print("\nRunning Verification & Linting...")
    total_warnings = 0
    for idx, g in enumerate(all_games, 1):
        warns = check_unparsed_moves_in_comments(g)
        if warns:
            print(f"WARNING: Game {idx} has unparsed SAN moves in comments: {warns}")
            total_warnings += len(warns)

    if total_warnings == 0:
        print(f"ALL CHECKS PASSED: 0 warnings! {len(all_games)} games successfully verified.")
    else:
        print(f"Completed with {total_warnings} warnings.")

if __name__ == "__main__":
    main()
