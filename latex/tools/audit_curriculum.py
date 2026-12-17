#!/usr/bin/env python3
"""
tools/audit_curriculum.py - Repository-Wide Quality and Regression Auditor.

Audits all populated chapters/modules across all courses in courses.json for:
1. AST Integrity: python-chess legality, SetUp/FEN validity.
2. Comment Purity (Standard A): No naked moves, move numbers, or unbranched lines.
3. Anonymization (Standard E): Author names, publisher names, first-person voice.
4. TeX Geometry & Syntax: Unescaped '#' symbols, missing diagram images, titlepage author.

Compiles complete findings into reports/curriculum_audit_report.md.
"""

import os
import sys
import re
import json
import io
from typing import Dict, List, Any, Tuple
import chess
import chess.pgn

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TOOLS_DIR = os.path.join(REPO_ROOT, "tools")
sys.path.insert(0, REPO_ROOT)
if TOOLS_DIR not in sys.path:
    sys.path.insert(0, TOOLS_DIR)

from standards import (
    AUTHOR_CREDIT,
    RE_FORBIDDEN_AUTHORS as FORBIDDEN_AUTHORS,
    RE_FORBIDDEN_PUBLISHERS as FORBIDDEN_PUBLISHERS,
    RE_FORBIDDEN_BOOK_TITLES as FORBIDDEN_BOOK_TITLES,
)

RE_PGN_DIRECTIVE = re.compile(r'\[%(?:cal|csl)\s+[^\]]+\]')
RE_FEN = re.compile(r'[rnbqkpRNBQKP1-8/]{15,}')

# Forbidden Patterns
FORBIDDEN_PRONOUNS_STRICT = re.compile(r'\b(I|my|mine|myself)\b')
FORBIDDEN_PRONOUNS_PLURAL = re.compile(r'\b(we|our|ours)\b', re.IGNORECASE)
FORBIDDEN_BOOK_REFS = re.compile(r'\b(see diagram|in diagram|diagram \d+|on page \d+|page \d+|in chapter \d+|see exercise \d+)\b', re.IGNORECASE)

# Real chess move patterns (excluding English words like 'Neglecting', 'Black')
PAT_NUM_MOVE = re.compile(r'(?:[a-dA-D]\)\s*)?\b\d+\s*(?:\.{1,3})\s*(?:[KQRBN][a-h1-8]?x?[a-h][1-8]|[a-h]x[a-h][1-8]|O-O-O|O-O|[a-h][1-8](?:=[QRBN])?)[+#]?(?:[\?!]{1,2})?\b')
PAT_CASTLE = re.compile(r'\b(?:O-O-O|O-O)[\+#]?\b')
PAT_PIECE_MOVE = re.compile(r'\b[KQRBN][a-h1-8]?x?[a-h][1-8](?:=[QRBN])?[\+#]?(?:[\?!]{1,2})?\b')
PAT_PAWN_CAPTURE = re.compile(r'\b[a-h]x[a-h][1-8](?:=[QRBN])?[\+#]?(?:[\?!]{1,2})?\b')
PAT_PAWN_PROMOTION = re.compile(r'\b[a-h][1-8]=[QRBN][\+#]?(?:[\?!]{1,2})?\b')
PAT_UNBRANCHED_REFUTATION = re.compile(r'(?:resigned|account of|in view of|better is|instead of|only move is)\s+[:\w\s\.\+#\-=]+', re.IGNORECASE)


def clean_comment(comment: str) -> str:
    """Strip visual annotations and quoted FENs from comment text."""
    c = RE_PGN_DIRECTIVE.sub('', comment)
    c = RE_FEN.sub('', c)
    return c.strip()


def check_comment_violations(comment: str) -> List[Tuple[str, str, str]]:
    """
    Scan comment for:
    - Numbered moves
    - Piece moves / captures / castling
    - Unbranched refutations
    - Forbidden author/publisher names
    - First-person pronouns
    - Forbidden book references
    Returns list of (ViolationType, MatchSnippet, Severity).
    """
    violations = []
    clean = clean_comment(comment)
    if not clean:
        return violations

    # Check author names
    for m in FORBIDDEN_AUTHORS.finditer(clean):
        violations.append(("AUTHOR_NAME", m.group(0), "HIGH"))

    # Check publisher names
    for m in FORBIDDEN_PUBLISHERS.finditer(clean):
        violations.append(("PUBLISHER_NAME", m.group(0), "HIGH"))

    # Check singular first-person pronouns (I, my, mine)
    for m in FORBIDDEN_PRONOUNS_STRICT.finditer(clean):
        word = m.group(0)
        start = m.start()
        end = m.end()
        pre_ctx = clean[max(0, start - 15):start].lower()
        post_ctx = clean[end:min(len(clean), end + 5)]

        # Filter initials like "I. Boleslavsky", "I. Ivanov"
        if word == "I" and post_ctx.startswith('.'):
            continue
        # Filter Roman numerals like "Volume I", "Part I", "Table I", etc.
        if word == "I" and any(k in pre_ctx for k in ("volume", "part", "group", "table", "step", "rule", "section", "phase", "ch.")):
            continue
        violations.append(("FIRST_PERSON_SINGULAR", word, "HIGH"))

    # Check plural pedagogical pronouns (we, our, ours)
    for m in FORBIDDEN_PRONOUNS_PLURAL.finditer(clean):
        violations.append(("FIRST_PERSON_PLURAL", m.group(0), "LOW"))

    # Check book titles and references
    for m in FORBIDDEN_BOOK_TITLES.finditer(clean):
        violations.append(("BOOK_TITLE_REF", m.group(0), "HIGH"))
    for m in FORBIDDEN_BOOK_REFS.finditer(clean):
        violations.append(("BOOK_PAGE_REF", m.group(0), "MEDIUM"))

    # Check numbered moves
    for m in PAT_NUM_MOVE.findall(clean):
        violations.append(("NUMBERED_MOVE_IN_COMMENT", m, "HIGH"))

    # Check unbranched refutations
    for m in PAT_UNBRANCHED_REFUTATION.findall(clean):
        piece_moves = PAT_PIECE_MOVE.findall(m) or PAT_CASTLE.findall(m)
        if piece_moves:
            violations.append(("UNBRANCHED_VARIATION_IN_COMMENT", m[:60], "HIGH"))

    return violations


def audit_game(game: chess.pgn.Game, game_idx: int) -> List[Dict[str, Any]]:
    """Audit a single chess.pgn.Game AST."""
    issues = []
    headers = game.headers
    round_id = headers.get("Round", f"#{game_idx}")
    event = headers.get("Event", "Unknown")

    # 1. Header checks
    white = headers.get("White", "")
    black = headers.get("Black", "")
    for auth in FORBIDDEN_AUTHORS.findall(white):
        issues.append({"type": "AUTHOR_IN_WHITE_TAG", "snippet": f"White: {white}", "severity": "HIGH", "round": round_id, "event": event})
    for auth in FORBIDDEN_AUTHORS.findall(black):
        issues.append({"type": "AUTHOR_IN_BLACK_TAG", "snippet": f"Black: {black}", "severity": "HIGH", "round": round_id, "event": event})
    if re.search(r'\bChapter\s*\d+:', event, re.IGNORECASE):
        issues.append({"type": "CHAPTER_PREFIX_IN_EVENT", "snippet": f"Event: {event}", "severity": "MEDIUM", "round": round_id, "event": event})
    if "Chapter" in headers:
        issues.append({"type": "FORBIDDEN_CHAPTER_TAG", "snippet": f"[Chapter \"{headers['Chapter']}\"]", "severity": "MEDIUM", "round": round_id, "event": event})

    # 2. Starting position & SetUp check
    is_setup = headers.get("SetUp") == "1"
    fen = headers.get("FEN")
    if is_setup:
        if not fen:
            issues.append({"type": "MISSING_FEN_WITH_SETUP", "snippet": "SetUp=1 but no FEN", "severity": "CRITICAL", "round": round_id, "event": event})
        else:
            try:
                board = chess.Board(fen)
            except Exception as e:
                issues.append({"type": "INVALID_STARTING_FEN", "snippet": f"FEN {fen}: {e}", "severity": "CRITICAL", "round": round_id, "event": event})

    # 3. Game root comment check
    if game.comment:
        comm_issues = check_comment_violations(game.comment)
        for v_type, snippet, sev in comm_issues:
            issues.append({"type": v_type, "snippet": snippet, "severity": sev, "round": round_id, "event": event, "node": "root"})

    # 4. AST node traversal (move legality + comment checks)
    def traverse_node(node, board, path=""):
        # Check node comment
        if node.comment:
            comm_issues = check_comment_violations(node.comment)
            for v_type, snippet, sev in comm_issues:
                issues.append({"type": v_type, "snippet": snippet, "severity": sev, "round": round_id, "event": event, "node": path or "move"})

        for var in node.variations:
            # Check move legality
            if var.move not in board.legal_moves:
                issues.append({"type": "ILLEGAL_MOVE", "snippet": f"Move {var.move} illegal at {path}", "severity": "CRITICAL", "round": round_id, "event": event})
                continue

            child_board = board.copy()
            san = board.san(var.move)
            child_board.push(var.move)
            next_path = f"{path} -> {san}" if path else san
            traverse_node(var, child_board, next_path)

    start_board = game.board()
    traverse_node(game, start_board, "")

    return issues


def audit_tex_file(tex_path: str, chapter_dir: str) -> List[Dict[str, Any]]:
    """Audit LaTeX source file for unescaped '#', missing images, and author."""
    issues = []
    if not os.path.exists(tex_path):
        return [{"type": "MISSING_TEX_FILE", "snippet": tex_path, "severity": "CRITICAL"}]

    with open(tex_path, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    # 1. Author check on titlepage
    titlepage_match = re.search(r'\\begin\{titlepage\}(.*?)\\end\{titlepage\}', content, re.DOTALL)
    if titlepage_match:
        tp_text = titlepage_match.group(1)
        if AUTHOR_CREDIT not in tp_text:
            issues.append({"type": "TEX_TITLEPAGE_AUTHOR_MISSING", "snippet": f"Missing '{AUTHOR_CREDIT}' on titlepage", "severity": "HIGH"})
        for forbidden_tp in ("Yusupov", "Lakdawala", "Chernev", "Irving", "Giannatos", "Ramesh", "Logical Chess", "GarryMarkus"):
            if forbidden_tp.lower() in tp_text.lower():
                issues.append({"type": "TEX_TITLEPAGE_FORBIDDEN_AUTHOR", "snippet": f"{forbidden_tp} on titlepage", "severity": "HIGH"})
    else:
        issues.append({"type": "TEX_MISSING_TITLEPAGE", "snippet": "No titlepage environment found", "severity": "MEDIUM"})

    # 2. Unescaped '#' checks
    lines = content.split('\n')
    for line_idx, line in enumerate(lines, 1):
        # find # not preceded by \
        unescaped = [m.start() for m in re.finditer(r'(?<!\\)#', line)]
        if unescaped:
            comment_pos = line.find('%')
            for pos in unescaped:
                if comment_pos != -1 and pos > comment_pos:
                    continue
                # Skip macro argument references like #1, #2
                if pos + 1 < len(line) and line[pos + 1].isdigit():
                    continue
                issues.append({
                    "type": "TEX_UNESCAPED_HASH",
                    "snippet": f"Line {line_idx}: {line.strip()[:60]}",
                    "severity": "HIGH",
                    "line": line_idx
                })

    # 3. Missing graphic files check (ignoring macro definitions like \includegraphics{#1})
    graphic_matches = re.findall(r'\\includegraphics(?:\[.*?\])?\{([^}]+)\}', content)
    for g_path in graphic_matches:
        # Skip macro placeholders like #1, #2 or ex1-#1.png
        if "#" in g_path:
            continue
        full_g_path = os.path.normpath(os.path.join(chapter_dir, g_path))
        if not os.path.exists(full_g_path):
            issues.append({
                "type": "TEX_MISSING_IMAGE",
                "snippet": f"Missing image: {g_path}",
                "severity": "CRITICAL"
            })

    return issues


def run_full_curriculum_audit() -> Dict[str, Any]:
    """Execute repository-wide audit across all courses."""
    courses_file = os.path.join(REPO_ROOT, "courses.json")
    with open(courses_file, "r", encoding="utf-8") as f:
        catalog = json.load(f).get("courses", {})

    results: Dict[str, Any] = {
        "summary": {},
        "courses": {},
        "all_violations": []
    }

    total_chapters_overall = 0
    total_games_overall = 0
    total_passing_games_overall = 0
    total_flagged_games_overall = 0

    for course_id, c_data in catalog.items():
        course_title = c_data.get("title", course_id)
        chapters_base = os.path.join(REPO_ROOT, c_data.get("chapters_dir", f"chapters/{course_id}"))
        pgn_base = os.path.join(REPO_ROOT, c_data.get("pgn_dir", f"My Courses PGN Database/{course_id}"))

        course_results = {
            "title": course_title,
            "total_chapters": 0,
            "total_games": 0,
            "passing_games": 0,
            "flagged_games": 0,
            "tex_issues": 0,
            "chapters": {}
        }

        if not os.path.exists(chapters_base):
            continue

        chapter_dirs = sorted([d for d in os.listdir(chapters_base) if os.path.isdir(os.path.join(chapters_base, d))])

        for ch_dir_name in chapter_dirs:
            ch_dir = os.path.join(chapters_base, ch_dir_name)
            direct_pgn = os.path.join(pgn_base, f"{ch_dir_name}.pgn")
            module_pgn = os.path.join(pgn_base, "modules", f"{ch_dir_name}.pgn")
            pgn_file = direct_pgn if os.path.exists(direct_pgn) else module_pgn
            tex_file = os.path.join(ch_dir, f"{ch_dir_name}.tex")

            ch_violations = []
            # Check architectural boundary: chapters/ must not contain PGN files
            improper_pgn = os.path.join(ch_dir, f"{ch_dir_name}.pgn")
            if os.path.exists(improper_pgn):
                v = {
                    "course": course_id,
                    "chapter": ch_dir_name,
                    "game_idx": 0,
                    "event": "Architectural Boundary Violation",
                    "round": "0.00",
                    "type": "IMPROPER_PGN_LOCATION",
                    "snippet": f"PGN file found in chapters directory ({os.path.relpath(improper_pgn, REPO_ROOT)}). PGNs must reside strictly in My Courses PGN Database.",
                    "severity": "CRITICAL",
                }
                ch_violations.append(v)
                results["all_violations"].append(v)

            # Audit PGN if present (section_intro modules may have 0 games)
            games = []
            if os.path.exists(pgn_file):
                with open(pgn_file, "r", encoding="utf-8", errors="replace") as f:
                    while True:
                        g = chess.pgn.read_game(f)
                        if g is None:
                            break
                        games.append(g)
            elif not os.path.exists(tex_file):
                continue

            course_results["total_chapters"] += 1
            total_chapters_overall += 1

            ch_total_games = len(games)
            ch_flagged_games = 0

            for g_idx, g in enumerate(games, 1):
                g_issues = audit_game(g, g_idx)
                if g_issues:
                    ch_flagged_games += 1
                    for iss in g_issues:
                        iss["course"] = course_id
                        iss["chapter"] = ch_dir_name
                        ch_violations.append(iss)
                        results["all_violations"].append(iss)

            ch_passing_games = ch_total_games - ch_flagged_games
            course_results["total_games"] += ch_total_games
            course_results["passing_games"] += ch_passing_games
            course_results["flagged_games"] += ch_flagged_games
            total_games_overall += ch_total_games
            total_passing_games_overall += ch_passing_games
            total_flagged_games_overall += ch_flagged_games

            # Audit TeX
            tex_issues = audit_tex_file(tex_file, ch_dir)
            if tex_issues:
                course_results["tex_issues"] += len(tex_issues)
                for t_iss in tex_issues:
                    t_iss["course"] = course_id
                    t_iss["chapter"] = ch_dir_name
                    results["all_violations"].append(t_iss)

            course_results["chapters"][ch_dir_name] = {
                "total_games": ch_total_games,
                "passing_games": ch_passing_games,
                "flagged_games": ch_flagged_games,
                "violations": ch_violations,
                "tex_issues": tex_issues
            }

        results["courses"][course_id] = course_results

    results["summary"] = {
        "total_courses": len(results["courses"]),
        "total_chapters": total_chapters_overall,
        "total_games": total_games_overall,
        "passing_games": total_passing_games_overall,
        "flagged_games": total_flagged_games_overall,
        "total_violations": len(results["all_violations"])
    }

    return results


def compile_markdown_report(results: Dict[str, Any], output_path: str):
    """Compile audit results into structured Markdown report."""
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    summary = results["summary"]

    lines = []
    lines.append("# Master Curriculum Audit & Health Report")
    lines.append("")
    lines.append(f"**Generated:** Repository-wide automated audit across {summary['total_courses']} courses, {summary['total_chapters']} chapters, and {summary['total_games']} games.")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## 📊 Executive Summary Table")
    lines.append("")
    lines.append("| Course Identifier | Title | Chapters | Total Games | Passing Games | Flagged Games | TeX Issues | Health Rate |")
    lines.append("| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |")

    for cid, cdata in results["courses"].items():
        tot = cdata["total_games"]
        pass_g = cdata["passing_games"]
        flag_g = cdata["flagged_games"]
        rate = (pass_g / tot * 100) if tot > 0 else 100.0
        lines.append(f"| `{cid}` | {cdata['title']} | {cdata['total_chapters']} | **{tot}** | {pass_g} | {flag_g} | {cdata['tex_issues']} | **{rate:.1f}%** |")

    overall_rate = (summary['passing_games'] / summary['total_games'] * 100) if summary['total_games'] > 0 else 100.0
    lines.append(f"| **TOTAL** | **All Courses** | **{summary['total_chapters']}** | **{summary['total_games']}** | **{summary['passing_games']}** | **{summary['flagged_games']}** | **-** | **{overall_rate:.1f}%** |")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## 🚨 Top Severe Violations")
    lines.append("")

    critical_violations = [v for v in results["all_violations"] if v.get("severity") in ("CRITICAL", "HIGH")]
    lines.append(f"Total High/Critical severity issues identified: **{len(critical_violations)}**")
    lines.append("")

    if critical_violations:
        for idx, cv in enumerate(critical_violations[:10], 1):
            ch = cv.get("chapter", "General")
            rnd = cv.get("round", "")
            ev = cv.get("event", "")
            lines.append(f"{idx}. **[{cv.get('severity')}] `{cv.get('type')}`** in `{ch}` ({rnd} - {ev}):")
            lines.append(f"   * *Snippet:* `{cv.get('snippet')}`")
            lines.append("")
    else:
        lines.append("No critical or high-severity violations detected.")
        lines.append("")

    lines.append("---")
    lines.append("")
    lines.append("## 🔍 Detailed Violations by Course and Chapter")
    lines.append("")

    for cid, cdata in results["courses"].items():
        lines.append(f"### Course: `{cid}` ({cdata['title']})")
        lines.append("")
        for ch_name, ch_data in cdata["chapters"].items():
            violations = ch_data["violations"]
            tex_issues = ch_data["tex_issues"]
            if not violations and not tex_issues:
                continue

            lines.append(f"#### Chapter: `{ch_name}`")
            lines.append(f"* Games Flagged: {ch_data['flagged_games']} / {ch_data['total_games']}")

            if violations:
                lines.append("* **PGN Issues:**")
                for v in violations[:15]:
                    lines.append(f"  - `[{v.get('severity')}]` **{v.get('type')}** at `{v.get('round', '')}` ({v.get('event', '')}): `{v.get('snippet')}`")
                if len(violations) > 15:
                    lines.append(f"  - *(+ {len(violations) - 15} additional minor occurrences)*")

            if tex_issues:
                lines.append("* **TeX Issues:**")
                for t in tex_issues:
                    lines.append(f"  - `[{t.get('severity')}]` **{t.get('type')}**: `{t.get('snippet')}`")

            lines.append("")

    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
        f.write("\n")

    print(f"Report written successfully to {output_path}")


def main():
    print("=" * 70)
    print("EXECUTING FULL REPOSITORY CURRICULUM AUDIT")
    print("=" * 70)

    results = run_full_curriculum_audit()
    summary = results["summary"]

    report_path = os.path.join(REPO_ROOT, "reports", "curriculum_audit_report.md")
    compile_markdown_report(results, report_path)

    print("\n" + "=" * 70)
    print("AUDIT SUMMARY:")
    print(f"Total Courses:        {summary['total_courses']}")
    print(f"Total Chapters:       {summary['total_chapters']}")
    print(f"Total Games Parsed:   {summary['total_games']}")
    print(f"Passing Games:        {summary['passing_games']}")
    print(f"Flagged Games:        {summary['flagged_games']}")
    print(f"Total Violations:     {summary['total_violations']}")
    print("=" * 70)


if __name__ == "__main__":
    main()
