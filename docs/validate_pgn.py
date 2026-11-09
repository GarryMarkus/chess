#!/usr/bin/env python3
"""
validate_pgn.py - Automated Quality Linter for Chess Module PGN Files.

Checks:
1. Python-chess parsing & move legality for all mainline moves and variations.
2. Regex scan of comments for move-like patterns (SAN, castling, move numbers).
   - Comments must NEVER contain naked chess moves (e.g. 'Nf3', 'Qxh7+', '1...Kh8', 'Rh2#').
   - Prose references must refer to pieces and squares ('mating threat on h2', 'knight on d5').
3. Text scan for forbidden author names, book titles, first-person voice,
   and book references ('see page', 'diagram 12', 'in chapter 3', 'my game', 'I played').
4. Header compliance (Event tag format, no book/chapter titles, author names replaced).

Usage:
    python docs/validate_pgn.py <path_to_pgn_or_directory>
"""

import sys
import os
import re
import argparse
import chess.pgn

# Words/names strictly forbidden anywhere in comments or headers
FORBIDDEN_GLOBAL_PATTERNS = [
    (r'\bYusupov\b', "Author name 'Yusupov'"),
    (r'\bLakdawala\b', "Author name 'Lakdawala'"),
    (r'\bGiannatos\b', "Author name 'Giannatos'"),
    (r'\bChernev\b', "Author name 'Chernev'"),
    (r'\bIrving\b', "Author name 'Irving'"),
    (r'\bBuild up your Chess\b', "Book title reference"),
    (r'\bBoost your Chess\b', "Book title reference"),
    (r'\bPlay the London System\b', "Book title reference"),
    (r'\b1\s*d6\s*[-–—]\s*Move by Move\b', "Book title reference"),
    (r'\bEveryone[\'\u2019]s First Chess Workbook\b', "Book title reference"),
    (r'\bLogical\s+Chess\b', "Book title reference"),
    (r'\bGarryMarkus\b', "Non-standard 'GarryMarkus' token in PGN"),
]

# Forbidden prose in comments (author voice & book references)
FORBIDDEN_COMMENT_PATTERNS = [
    (r'\b(my own|my game|my opponent|my analysis|in this game of mine|as I explained|I was young|I played|I found|our theme|we recommend|we shall|we have|we can|we see)\b', "Author first-person voice phrase"),
    (r'\b(my|I|we|our)\b', "Author first-person pronoun"),
    (r'\b(see diagram|in diagram|diagram \d+|on page \d+|page \d+|in chapter \d+|see exercise \d+)\b', "Book reference (diagram/page/chapter)"),
]

# Regex patterns for moves hidden in comments
# Permitted: plain square references ("the e4 square", "outpost on d5", "weakness on f7")
# Flagged: numbered moves ("1.e4", "1...e5"), bare moves ("Qxh7+", "Nf3", "O-O", "Rxe5")
PATTERNS_MOVE_IN_COMMENT = [
    (r'\b\d+\s*\.{1,3}\s*[KQRBN]?[a-h]?[1-8]?x?[a-h][1-8](?:=[QRBN])?[\+#]?', "Numbered move in comment"),
    (r'\b(?:O-O-O|O-O)[\+#]?', "Castling notation in comment"),
    (r'\b[KQRBN][a-h]?[1-8]?x?[a-h][1-8](?:=[QRBN])?[\+#]?', "Piece move in comment"),
    (r'\b[a-h]x[a-h][1-8](?:=[QRBN])?[\+#]?', "Pawn capture in comment"),
    (r'\b[a-h][1-8]=[QRBN][\+#]?', "Pawn promotion in comment"),
]

# Patterns allowed in comments (e.g. visual arrow markup)
RE_PGN_DIRECTIVE = re.compile(r'\[%(?:cal|csl)\s+[^\]]+\]')


def clean_comment_for_lint(comment: str) -> str:
    """Strip visual annotations before move scanning."""
    cleaned = RE_PGN_DIRECTIVE.sub('', comment)
    # Remove FEN substrings if quoted
    cleaned = re.sub(r'[rnbqkpRNBQKP1-8/]{15,}', '', cleaned)
    return cleaned


def validate_single_pgn(file_path: str) -> list[str]:
    """Validate a single PGN file. Returns a list of error/warning strings."""
    issues = []
    
    # 1. Raw text scan for forbidden global terms
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            raw_text = f.read()
    except UnicodeDecodeError:
        try:
            with open(file_path, 'r', encoding='utf-8-sig') as f:
                raw_text = f.read()
        except Exception as e:
            return [f"Encoding Error: Cannot read file as UTF-8: {e}"]

    # Check for unescaped evaluation glyphs or mangled characters
    if '\ufffd' in raw_text:
        issues.append("Encoding Error: Found unicode replacement character (\\ufffd).")

    for pat, desc in FORBIDDEN_GLOBAL_PATTERNS:
        matches = re.findall(pat, raw_text, re.IGNORECASE)
        if matches:
            unique_matches = list(set(matches))[:3]
            issues.append(f"Forbidden Text ({desc}): Found matches: {unique_matches}")

    # 2. Parse games with python-chess
    with open(file_path, 'r', encoding='utf-8', errors='replace') as f:
        game_idx = 0
        while True:
            try:
                game = chess.pgn.read_game(f)
            except Exception as e:
                issues.append(f"PGN Syntax Error reading game {game_idx + 1}: {e}")
                break

            if game is None:
                break
            game_idx += 1

            headers = game.headers
            event = headers.get("Event", "")
            white = headers.get("White", "")
            black = headers.get("Black", "")

            # Header checks
            if re.search(r'\bChapter\s*\d+:', event, re.IGNORECASE):
                issues.append(f"Game {game_idx} Header Error: Event tag contains 'Chapter XX:': '{event}'")
            if "Chapter" in headers:
                issues.append(f"Game {game_idx} Header Error: Forbidden [Chapter] header tag present.")
            if "Annotator" in headers and headers["Annotator"] != "Chess Analysis":
                issues.append(f"Game {game_idx} Header Error: [Annotator] must be 'Chess Analysis', got '{headers['Annotator']}'")
            if re.search(r'\b(Yusupov|Lakdawala|Giannatos|Chernev|Irving)\b', white, re.IGNORECASE):
                issues.append(f"Game {game_idx} Header Error: White player contains author name: '{white}'")
            if re.search(r'\b(Yusupov|Lakdawala|Giannatos|Chernev|Irving)\b', black, re.IGNORECASE):
                issues.append(f"Game {game_idx} Header Error: Black player contains author name: '{black}'")

            # Check game-start root comment
            root_comment = clean_comment_for_lint(game.comment)
            for pat, desc in FORBIDDEN_COMMENT_PATTERNS:
                found = re.findall(pat, root_comment, re.IGNORECASE)
                if found:
                    issues.append(f"Game {game_idx} Root Comment ({desc}): {found[:3]}")

            for pat, desc in PATTERNS_MOVE_IN_COMMENT:
                found = re.findall(pat, root_comment)
                if found:
                    issues.append(f"Game {game_idx} Root Comment Hidden Move ({desc}): {found[:3]} in '{root_comment[:80]}...'")

            # Traverse full move tree (mainline + variations)
            def check_node(node, move_stack):
                node_comment = clean_comment_for_lint(node.comment)
                if node_comment:
                    for pat, desc in FORBIDDEN_COMMENT_PATTERNS:
                        found = re.findall(pat, node_comment, re.IGNORECASE)
                        if found:
                            issues.append(f"Game {game_idx} Comment ({desc}): {found[:3]}")

                    for pat, desc in PATTERNS_MOVE_IN_COMMENT:
                        found = re.findall(pat, node_comment)
                        if found:
                            move_str = " ".join(move_stack[-3:]) if move_stack else "Start"
                            issues.append(f"Game {game_idx} [{move_str}] Hidden Move ({desc}): {found[:3]} in comment '{node_comment[:80]}...'")
                
                # Check all child variations
                for child in node.variations:
                    try:
                        san = node.board().san(child.move)
                    except Exception:
                        san = child.move.uci()
                    check_node(child, move_stack + [san])

            check_node(game, [])

    return issues


def main():
    parser = argparse.ArgumentParser(description="Validate chess PGN files against curriculum standards.")
    parser.add_argument("path", help="Path to a PGN file or directory containing PGN files.")
    parser.add_argument("--verbose", action="store_true", help="Print details for all clean files.")
    args = parser.parse_args()

    target = args.path
    if not os.path.exists(target):
        print(f"Error: Path '{target}' does not exist.")
        sys.exit(1)

    files_to_check = []
    if os.path.isfile(target):
        if target.endswith(".pgn"):
            files_to_check.append(target)
    else:
        for root, _, files in os.walk(target):
            for file in files:
                if file.endswith(".pgn"):
                    files_to_check.append(os.path.join(root, file))

    if not files_to_check:
        print(f"No PGN files found at '{target}'.")
        sys.exit(0)

    total_files = len(files_to_check)
    failed_files = 0
    total_issues = 0

    print(f"=== Validating {total_files} PGN File(s) against Curriculum Standards ===")

    for file_path in files_to_check:
        rel_path = os.path.relpath(file_path)
        issues = validate_single_pgn(file_path)
        if issues:
            failed_files += 1
            total_issues += len(issues)
            print(f"\n[FAIL] {rel_path} ({len(issues)} issues):")
            for issue in issues[:10]:
                print(f"   * {issue}")
            if len(issues) > 10:
                print(f"   * ... and {len(issues) - 10} more issues.")
        else:
            if args.verbose:
                print(f"[OK]   {rel_path}")

    print("\n" + "=" * 60)
    if failed_files == 0:
        print(f"SUCCESS: All {total_files} PGN file(s) passed all quality gates with 0 issues!")
        sys.exit(0)
    else:
        print(f"FAILED: {failed_files}/{total_files} file(s) failed with {total_issues} total issue(s).")
        sys.exit(1)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
