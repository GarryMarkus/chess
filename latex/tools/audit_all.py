import os
import re
import chess.pgn
import io

print("=== STARTING FULL CODEBASE AUDIT ===")

tex_files = []
for root, dirs, files in os.walk('chapters'):
    for f in files:
        if f.endswith('.tex'):
            tex_files.append(os.path.join(root, f))

print(f"Total .tex files found: {len(tex_files)}")

# 1. Check Cover page and author names in .tex files
print("\n--- 1. Checking Cover Pages & Author Mentions in .tex files ---")
for tf in tex_files:
    with open(tf, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    # Cover page author check
    has_garry = "Garry Markus" in content
    # Check if author name is on cover
    if not has_garry:
        print(f"[COVER ERROR] {tf} missing 'Garry Markus'!")
    
    # Check for forbidden filler text
    if "Test your understanding of the strategic concepts" in content:
        print(f"[FILLER ERROR] {tf} contains forbidden filler sentence in Book Exercises!")

    # Check for Yusupov or Lakdawala in titlepage or section headings
    # (Allow in historical game headers like "A. Yusupov -- M. Holzhauer" or model games)
    titlepage_match = re.search(r'\\begin\{titlepage\}(.*?)\\end\{titlepage\}', content, re.DOTALL)
    if titlepage_match:
        tp_text = titlepage_match.group(1)
        if "Yusupov" in tp_text:
            print(f"[AUTHOR ERROR] {tf} has 'Yusupov' on titlepage!")
        if "Lakdawala" in tp_text:
            print(f"[AUTHOR ERROR] {tf} has 'Lakdawala' on titlepage!")

    # Check for unescaped '#' in solutions
    # Look for '#}' without preceding '\' or '#' in text
    # In LaTeX, '#1', '#2' might be macro args, but in chess notation like 'Qxf7#'
    raw_mates = re.findall(r'[a-zA-Z0-9]+#(?![#a-zA-Z0-9])', content)
    # filter out escaped \#
    lines = content.split('\n')
    for line_idx, line in enumerate(lines, 1):
        # find # not preceded by \
        # regex for unescaped #
        unescaped = [m.start() for m in re.finditer(r'(?<!\\)#', line)]
        if unescaped:
            # check if it's a macro or comment
            # line with % is comment
            comment_pos = line.find('%')
            bad = False
            for pos in unescaped:
                if comment_pos != -1 and pos > comment_pos:
                    continue
                # check if it's part of macro definition like #1, #2
                if pos + 1 < len(line) and line[pos+1].isdigit():
                    continue
                print(f"[LATEX ESCAPE ERROR] {tf}:{line_idx}: Unescaped '#' found in line: {line.strip()[:60]}")
                bad = True
                break

import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pgn_utils import check_unparsed_moves_in_comments

print("\n--- 2. Checking PGN Files for Linter Warnings ---")
pgn_files = []
seen_realpaths = set()
for scan_dir in ['chapters', 'My Courses PGN Database', 'PGN Database']:
    if os.path.exists(scan_dir):
        for root, dirs, files in os.walk(scan_dir):
            for f in files:
                if f.endswith('.pgn'):
                    p = os.path.join(root, f)
                    rp = os.path.realpath(p)
                    if rp not in seen_realpaths:
                        seen_realpaths.add(rp)
                        pgn_files.append(p)

print(f"Total .pgn files in chapters/ and PGN Database/: {len(pgn_files)}")

total_warnings = 0
for pf in pgn_files:
    with open(pf, 'r', encoding='utf-8', errors='ignore') as f:
        text = f.read()
    pgn_io = io.StringIO(text)
    game_idx = 0
    file_warnings = 0
    while True:
        try:
            g = chess.pgn.read_game(pgn_io)
        except Exception as e:
            print(f"[PGN SYNTAX ERROR] {pf}: {e}")
            break
        if not g:
            break
        game_idx += 1
        w = check_unparsed_moves_in_comments(g)
        if w:
            total_warnings += len(w)
            file_warnings += len(w)
            if file_warnings <= 2:
                print(f"[PGN WARNING] {pf} (Game #{game_idx} {g.headers.get('Event')}): {w[0]['matches']} in snippet: {w[0]['snippet'][:50]}")
    if file_warnings > 2:
        print(f"[PGN WARNING] {pf}: total {file_warnings} warnings!")

print(f"\nTotal PGN linter warnings across all files: {total_warnings}")
