"""
Universal utilities for generating chess PGN databases with rich commentary,
evaluations, annotations, and visual board arrows/highlights.
"""

import json
import os
import re
import chess
import chess.pgn


def format_arrows_comment(text, csl=None, cal=None):
    """
    Format commentary text with [%csl ...] and [%cal ...] tags.
    csl: list of square highlights, e.g. ['Ge4', 'Rd5', 'Yf7']
    cal: list of directional arrows, e.g. ['Ge2e4', 'Rf6e4', 'Yd1h5']
    """
    annotations = []
    if csl:
        annotations.append(f"[%csl {','.join(csl)}]")
    if cal:
        annotations.append(f"[%cal {','.join(cal)}]")
    
    ann_str = "".join(annotations)
    text = (text or "").strip()
    if text and ann_str:
        return f"{text} {ann_str}"
    elif ann_str:
        return ann_str
    return text


def create_game(headers, fen=None, comment=None, csl=None, cal=None):
    """
    Initialize a chess.pgn.Game with specified headers, starting FEN,
    and root commentary with arrows.
    """
    game = chess.pgn.Game()
    if fen and fen != chess.STARTING_FEN:
        game.setup(chess.Board(fen))
    
    for k, v in headers.items():
        game.headers[k] = str(v)
    
    if comment or csl or cal:
        game.comment = format_arrows_comment(comment, csl, cal)
        
    return game


def add_san_move(parent_node, board, san_str, comment=None, csl=None, cal=None, nags=None):
    """
    Parse a SAN move against board, push to board, add variation to parent_node,
    and attach comment/arrows/nags.
    Returns (new_node, move).
    """
    # Clean up SAN string (remove trailing punctuation and evaluations that confuse parser)
    san_clean = re.sub(r'(\+\-|\-\+|\=\+|\+\=|\=|\?|\!|~)+$', '', san_str).strip()
    san_clean = san_clean.replace("?", "").replace("!", "").replace("~", "").replace("=", "").replace("\\#", "#").strip()
    # Try direct parse or fuzzy parse
    try:
        move = board.parse_san(san_str.replace("~", ""))
    except Exception:
        move = board.parse_san(san_clean)
        
    node = parent_node.add_variation(move)
    board.push(move)
    
    if comment or csl or cal:
        node.comment = format_arrows_comment(comment, csl, cal)
        
    if nags:
        for nag in nags:
            node.nags.add(nag)
            
    return node, move


def add_uci_move(parent_node, board, uci_str, comment=None, csl=None, cal=None, nags=None):
    """
    Parse a UCI move string against board, push to board, add variation to parent_node.
    Returns (new_node, move).
    """
    move = chess.Move.from_uci(uci_str)
    node = parent_node.add_variation(move)
    board.push(move)
    
    if comment or csl or cal:
        node.comment = format_arrows_comment(comment, csl, cal)
        
    if nags:
        for nag in nags:
            node.nags.add(nag)
            
    return node, move


def deduce_lichess_arrows(fen, solution_moves, themes):
    """
    Derive smart initial board arrows and square highlights based on
    puzzle themes and solution moves.
    """
    board = chess.Board(fen)
    if not solution_moves:
        return [], []
        
    first_uci = solution_moves[0]
    first_move = chess.Move.from_uci(first_uci)
    from_sq = chess.square_name(first_move.from_square)
    to_sq = chess.square_name(first_move.to_square)
    
    turn = board.turn
    opp_king_sq = chess.square_name(board.king(not turn)) if board.king(not turn) is not None else None
    
    csl = []
    cal = []
    
    # Primary attacking move arrow
    cal.append(f"G{from_sq}{to_sq}")
    csl.append(f"G{from_sq}")
    csl.append(f"G{to_sq}")
    
    # Target enemy king or weakness
    if opp_king_sq and ("mate" in themes or "backRankMate" in themes or "attackingF2F7" in themes):
        csl.append(f"R{opp_king_sq}")
        
    if "backRankMate" in themes:
        rank = "8" if turn == chess.WHITE else "1"
        for f in ["e", "f", "g", "h"]:
            sq = f"{f}{rank}"
            if sq != to_sq and sq != opp_king_sq and sq not in [c[1:] for c in csl]:
                csl.append(f"R{sq}")
                
    if "fork" in themes and len(solution_moves) >= 2:
        # Highlight attacked piece
        try:
            temp_b = board.copy()
            temp_b.push(first_move)
            # Find what pieces are attacked
            attacks = [chess.square_name(sq) for sq in temp_b.attacks(first_move.to_square) if temp_b.piece_at(sq)]
            for att in attacks[:2]:
                if f"R{att}" not in csl:
                    csl.append(f"R{att}")
                    cal.append(f"R{to_sq}{att}")
        except Exception:
            pass
            
    return csl, cal


def process_lichess_exercises(json_path, chapter_num, chapter_title, annotator="Chess Analysis"):
    """
    Read lichess_exercises.json and convert all 24 puzzles into rich PGN games.
    """
    with open(json_path, "r", encoding="utf-8") as f:
        puzzles = json.load(f)
        
    games = []
    for idx, p in enumerate(puzzles, 1):
        fen = p["fen"]
        uci_moves = p["solution"].split()
        themes = p.get("themes", "")
        rating = p.get("rating", 1500)
        stars = p.get("stars", "").replace("\\(", "").replace("\\)", "").replace("\\star", "★").strip()
        puzzle_id = p.get("id", f"lic_{idx}")
        to_move = p.get("to_move", "White")
        
        # Deduce initial tactical arrows
        init_csl, init_cal = deduce_lichess_arrows(fen, uci_moves, themes)
        
        headers = {
            "Event": f"{chapter_title} - Practice {idx:02d}",
            "Site": "https://lichess.org/training/" + puzzle_id,
            "Date": "2026.10.11",
            "Round": f"{chapter_num}.{idx + 50:02d}",
            "White": f"{to_move} to move",
            "Black": f"Puzzle #{puzzle_id}",
            "Result": "*",
            "FEN": fen,
            "SetUp": "1",
            "Annotator": annotator,
            "Section": "Practice",
            "PuzzleId": puzzle_id,
            "PuzzleRating": str(rating),
            "Difficulty": stars,
            "Themes": themes
        }
        
        root_comment = (
            f"PRACTICE EXERCISE #{idx:02d}\n"
            f"Position given as a starting diagram.\n\n"
            f"{to_move} to move and win.\n\n"
            f"Puzzle ID: {puzzle_id}\n"
            f"Difficulty Rating: {rating} ({stars})\n"
            f"Themes: {themes}\n"
            f"Objective: Find the forced tactical sequence!"
        )
        
        game = create_game(headers, fen=fen, comment=root_comment, csl=init_csl, cal=init_cal)
        board = game.board()
        node = game
        
        for move_idx, uci_str in enumerate(uci_moves, 1):
            move = chess.Move.from_uci(uci_str)
            san_str = board.san(move)
            is_check = board.gives_check(move)
            
            # Step commentary
            from_sq = chess.square_name(move.from_square)
            to_sq = chess.square_name(move.to_square)
            move_cal = [f"G{from_sq}{to_sq}"]
            move_csl = [f"G{to_sq}"]
            
            comment = ""
            if move_idx == len(uci_moves):
                if "#" in san_str:
                    comment = "Checkmate! The king has no escape."
                    move_csl.append(f"R{to_sq}")
                elif is_check:
                    comment = "Decisive check winning overwhelming material!"
                else:
                    comment = "Winning material and securing a winning position."
            elif is_check:
                comment = "Forcing check!"
                
            node, _ = add_uci_move(node, board, uci_str, comment=comment, csl=move_csl, cal=move_cal)
            
        games.append(game)
        
    return games


def check_unparsed_moves_in_comments(game):
    """
    Scans a chess.pgn.Game node tree for comments containing unparsed chess moves,
    bare SAN sequences, trapped resignation refutations, or encoding corruptions.
    Returns a list of warnings with (path, event, round, matches, snippet, type).
    """
    warnings = []
    
    # 1. Numbered moves e.g. '1.e4', '1...Rd7', 'a) 1...Rf8', '2.Rg5+'
    pat_num_move = re.compile(r'(?:[a-dA-D]\)\s*)?\b\d+\s*(?:\.{1,3})\s*[a-hKQRNB][a-zA-Z0-9\+#=]*')
    # 2. Standalone SAN moves
    pat_san_token = re.compile(r'\b(?:\d+\s*\.{1,3}\s*)?(?:[KQRNB][a-h1-8]?[a-h][1-8]|[KQRNB]x[a-h][1-8]|[a-h]x[a-h][1-8]|O-O-O|O-O|[a-h][1-8](?:=[QRNB])?)[+#]?(?:[\?!]{1,2})?\b')
    # 3. Resignation lines and refutations in comments
    pat_resigned_view = re.compile(r'(?:resigned|account of|in view of|better is|instead of|only move is)\s+[:\w\s\.\+#\-=]+', re.IGNORECASE)

    def scan_node(node, path="root"):
        if node.comment:
            clean_comm = re.sub(r'\[%(?:csl|cal)[^\]]*\]', '', node.comment).strip()

            # Check encoding corruption
            if '\ufffd' in clean_comm:
                warnings.append({
                    "path": path,
                    "event": node.game().headers.get("Event", "Unknown"),
                    "round": node.game().headers.get("Round", ""),
                    "type": "ENCODING_ERROR",
                    "matches": ["\\ufffd"],
                    "snippet": clean_comm[:120].strip()
                })

            # Check numbered moves (excluding 4-digit years like 1956. or points like 4.5)
            num_matches = pat_num_move.findall(clean_comm)
            num_real = [m for m in num_matches if not re.match(r'^\d{4}\.$', m) and not re.match(r'^\d+\.\d+$', m)]
            if num_real:
                warnings.append({
                    "path": path,
                    "event": node.game().headers.get("Event", "Unknown"),
                    "round": node.game().headers.get("Round", ""),
                    "type": "NUMBERED_MOVE_IN_COMMENT",
                    "matches": num_real,
                    "snippet": clean_comm[:120].strip()
                })

            # Check resignation / unbranched variations
            for r_match in pat_resigned_view.findall(clean_comm):
                sans = pat_san_token.findall(r_match)
                if len(sans) >= 1:
                    warnings.append({
                        "path": path,
                        "event": node.game().headers.get("Event", "Unknown"),
                        "round": node.game().headers.get("Round", ""),
                        "type": "UNBRANCHED_VARIATION_IN_COMMENT",
                        "matches": sans,
                        "snippet": r_match[:120].strip()
                    })

            # Check bare multi-SAN lines (indicating a stripped variation)
            all_sans = pat_san_token.findall(clean_comm)
            if len(all_sans) >= 3 and not num_real:
                warnings.append({
                    "path": path,
                    "event": node.game().headers.get("Event", "Unknown"),
                    "round": node.game().headers.get("Round", ""),
                    "type": "BARE_SAN_SEQUENCE_IN_COMMENT",
                    "matches": all_sans,
                    "snippet": clean_comm[:120].strip()
                })

        for var in node.variations:
            san = node.board().san(var.move) if hasattr(node, 'board') else str(var.move)
            scan_node(var, f"{path} -> {san}" if path != "root" else san)
            
    scan_node(game)
    return warnings


def add_branched_variation(parent_node, base_board, moves_with_comments):
    """
    Add a branch (Recursive Annotation Variation) off parent_node using an independent board copy.
    moves_with_comments: list of tuples (san_str, comment, csl, cal, nags) or (san_str, comment)
    Returns the leaf node of the newly created variation branch.
    """
    branch_board = base_board.copy()
    curr_node = parent_node
    
    for item in moves_with_comments:
        san_str = item[0]
        comment = item[1] if len(item) > 1 else None
        csl = item[2] if len(item) > 2 else None
        cal = item[3] if len(item) > 3 else None
        nags = item[4] if len(item) > 4 else None
        
        curr_node, _ = add_san_move(curr_node, branch_board, san_str, comment=comment, csl=csl, cal=cal, nags=nags)
        
    return curr_node


def save_pgn_file(games, output_path, lint=True):
    """
    Write a list of chess.pgn.Game objects to output_path.
    Verifies that the generated file can be parsed back with zero errors.
    Optionally runs the interactive move linter to warn of moves trapped in text.
    """
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    
    if lint:
        total_warnings = 0
        for g in games:
            warns = check_unparsed_moves_in_comments(g)
            if warns:
                for w in warns:
                    total_warnings += 1
                    print(f"[PGN LINTER WARNING] Round {w['round']} ({w['event']}): Moves trapped in comment at {w['path']}: {w['matches']}")
        if total_warnings > 0:
            print(f"[PGN LINTER] Found {total_warnings} instances of moves trapped in comments. Every move must be a playable PGN variation!")

    with open(output_path, "w", encoding="utf-8") as f:
        for i, game in enumerate(games):
            exporter = chess.pgn.FileExporter(f)
            game.accept(exporter)
            f.write("\n\n")
            
    # Verification
    with open(output_path, "r", encoding="utf-8") as f:
        verified_count = 0
        while True:
            g = chess.pgn.read_game(f)
            if g is None:
                break
            verified_count += 1
            
    assert verified_count == len(games), f"Verification mismatch: expected {len(games)}, got {verified_count}"
    print(f"Successfully saved and verified {verified_count} games to {output_path}")


# ==============================================================================
# Intra-Module AST Consolidation & Transposition Merging Engine
# ==============================================================================

_STD_EPD = chess.Board().epd()
_GENERIC_PLAYER_NAMES = {
    "", "?", "white", "black", "white to move", "black to move",
    "unknown", "student", "n.n.", "nn", "analysis", "theory",
}
_BOILERPLATE_START_DIAGRAM_RE = re.compile(
    r"^\s*Position given as a starting diagram\.?\s*",
    re.IGNORECASE,
)
_BOILERPLATE_POSITION_HEADER_RE = re.compile(
    r"^\s*Position\s+\d+\s*:[^\n\[]*\[[^\]]+\]\s*",
    re.IGNORECASE,
)
_RE_CSL = re.compile(r"\[%csl\s+([^\]]+)\]")
_RE_CAL = re.compile(r"\[%cal\s+([^\]]+)\]")
_RE_DIRECTIVES = re.compile(r"\[%(?:csl|cal)\s+[^\]]+\]")


def extract_csl_cal(comment: str):
    """Extract plain prose, unique [%csl ...] tokens, and unique [%cal ...] tokens."""
    if not comment:
        return "", [], []
    csl_tokens = []
    cal_tokens = []
    seen_csl = set()
    seen_cal = set()
    for m in _RE_CSL.findall(comment):
        for tok in m.split(","):
            t = tok.strip()
            if t and t not in seen_csl:
                seen_csl.add(t)
                csl_tokens.append(t)
    for m in _RE_CAL.findall(comment):
        for tok in m.split(","):
            t = tok.strip()
            if t and t not in seen_cal:
                seen_cal.add(t)
                cal_tokens.append(t)
    prose = _RE_DIRECTIVES.sub("", comment).strip()
    return prose, csl_tokens, cal_tokens


def _normalize_prose_unit(s: str) -> str:
    return re.sub(r"\s+", " ", s.strip().rstrip(".!?").lower())


def _clean_mid_comment(prose: str) -> str:
    """Clean standalone-diagram boilerplate when grafting a fragment root onto a mid-tree move node."""
    cleaned = _BOILERPLATE_START_DIAGRAM_RE.sub("", prose).strip()
    cleaned = _BOILERPLATE_POSITION_HEADER_RE.sub("", cleaned).strip()
    # Fix punctuation artifacts like ". However, ..."
    cleaned = re.sub(r"^\.\s+", "", cleaned).strip()
    return cleaned


def merge_comments(
    comment_a: str,
    comment_b: str,
    target_is_root: bool = False,
    source_is_root: bool = False,
) -> str:
    """
    Combine commentary and [%csl]/[%cal] markup from two AST nodes without duplicating
    identical prose blocks or visual annotations.
    """
    prose_a, csl_a, cal_a = extract_csl_cal(comment_a or "")
    prose_b, csl_b, cal_b = extract_csl_cal(comment_b or "")

    merged_csl = list(csl_a)
    for tok in csl_b:
        if tok not in merged_csl:
            merged_csl.append(tok)

    merged_cal = list(cal_a)
    for tok in cal_b:
        if tok not in merged_cal:
            merged_cal.append(tok)

    if source_is_root and not target_is_root:
        prose_b = _clean_mid_comment(prose_b)
    if not target_is_root:
        prose_a = re.sub(r"^\.\s+", "", prose_a).strip()

    # Split into paragraphs and deduplicate normalized blocks
    paragraphs = []
    seen_norm = set()

    def add_paragraphs(text: str, filter_start_diag: bool = False):
        if not text:
            return
        for raw_p in re.split(r"\n\s*\n", text):
            p = raw_p.strip()
            if not p:
                continue
            p = re.sub(r"^\.\s+", "", p).strip()
            if not p:
                continue
            norm = _normalize_prose_unit(p)
            if filter_start_diag and norm == "position given as a starting diagram":
                continue
            if norm not in seen_norm:
                seen_norm.add(norm)
                paragraphs.append(p)

    add_paragraphs(prose_a, filter_start_diag=not target_is_root)
    add_paragraphs(prose_b, filter_start_diag=not target_is_root)

    # Guarantee "Position given as a starting diagram." appears first if present on root
    if target_is_root:
        diag_idx = next(
            (i for i, p in enumerate(paragraphs) if _normalize_prose_unit(p) == "position given as a starting diagram"),
            None,
        )
        if diag_idx is not None and diag_idx > 0:
            diag_p = paragraphs.pop(diag_idx)
            paragraphs.insert(0, diag_p)

    merged_prose = "\n\n".join(paragraphs)
    return format_arrows_comment(merged_prose, merged_csl or None, merged_cal or None)


def _node_subtree_size(node: chess.pgn.GameNode) -> int:
    total = 1
    for child in node.variations:
        total += _node_subtree_size(child)
    return total


def deduplicate_node_variations(node: chess.pgn.GameNode) -> int:
    """
    Recursively collapse duplicate sibling variations (identical child move) under a single node,
    merging comments, NAGs, and child subtrees into the first occurrence.
    """
    collapsed = 0
    seen_moves = {}
    unique_vars = []
    for var in list(node.variations):
        if var.move in seen_moves:
            primary = seen_moves[var.move]
            merge_subtrees(primary, var, target_is_root=False, source_is_root=False)
            collapsed += 1
        else:
            seen_moves[var.move] = var
            unique_vars.append(var)

    if len(unique_vars) != len(node.variations):
        # Rebuild node.variations preserving primary order without losing python-chess parent links
        for var in list(node.variations):
            if var not in unique_vars:
                node.remove_variation(var)

    for var in list(node.variations):
        collapsed += deduplicate_node_variations(var)

    return collapsed


def merge_subtrees(
    target_node: chess.pgn.GameNode,
    source_node: chess.pgn.GameNode,
    target_is_root: bool = False,
    source_is_root: bool = False,
) -> None:
    """
    Recursively graft source_node onto target_node in place.
    Preserves target_node's mainline ordering (variations[0]) and appends new variations cleanly.
    """
    deduplicate_node_variations(target_node)
    deduplicate_node_variations(source_node)

    target_node.comment = merge_comments(
        target_node.comment,
        source_node.comment,
        target_is_root=target_is_root,
        source_is_root=source_is_root,
    )
    for nag in source_node.nags:
        target_node.nags.add(nag)

    for src_var in list(source_node.variations):
        existing = target_node.variation(src_var.move) if target_node.has_variation(src_var.move) else None
        if existing is not None:
            merge_subtrees(existing, src_var, target_is_root=False, source_is_root=False)
        else:
            new_var = target_node.add_variation(src_var.move)
            merge_subtrees(new_var, src_var, target_is_root=False, source_is_root=False)


def find_matching_node_by_epd(game: chess.pgn.Game, target_epd: str):
    """
    Search a game AST (breadth-first so mainline/shallowest path wins) for a node whose
    board().epd() matches target_epd. Returns the first matching GameNode or None.
    """
    from collections import deque

    queue = deque([game])
    while queue:
        node = queue.popleft()
        if node.board().epd() == target_epd:
            return node
        for var in node.variations:
            queue.append(var)
    return None


def _norm_player_pair(game: chess.pgn.Game):
    def norm(v: str) -> str:
        s = re.sub(r"\s+", " ", (v or "").strip().lower())
        return re.sub(r"[^a-z0-9 ]", "", s).strip()

    return norm(game.headers.get("White", "")), norm(game.headers.get("Black", ""))


def _canonical_section_bucket(game: chess.pgn.Game) -> str:
    sec = (game.headers.get("Section", "") or "").strip().lower()
    ev = (game.headers.get("Event", "") or "").strip().lower()
    if sec in ("repertoire tree", "repertoire"):
        return "repertoire_tree"
    if sec in ("model games",):
        return "model_games"
    if sec in ("book exercises", "exercises", "lichess exercises", "practice") or "exercise" in ev:
        return "exercises"
    if sec == "theory":
        return "theory"
    return sec or "default"


def _can_merge_identical_std_start(game_a: chess.pgn.Game, game_b: chess.pgn.Game) -> bool:
    """
    Determine whether two games starting at chess.STARTING_FEN should merge into one AST:
    - Always merge within a Repertoire Tree (consolidates opening variations / transpositions).
    - Always merge if both carry the exact same non-generic player pair (split game duplicate).
    - Keep distinct named historical master games separate (e.g., different pairings in Model Games).
    - For generic/unnamed entries (e.g., Theory opening trees), merge when they share at least 2 ply
      or have an identical/overlapping opening stem.
    """
    bucket_a = _canonical_section_bucket(game_a)
    bucket_b = _canonical_section_bucket(game_b)
    if bucket_a != bucket_b:
        return False

    if bucket_a == "repertoire_tree":
        return True

    wa, ba = _norm_player_pair(game_a)
    wb, bb = _norm_player_pair(game_b)
    pair_a_named = wa not in _GENERIC_PLAYER_NAMES and ba not in _GENERIC_PLAYER_NAMES
    pair_b_named = wb not in _GENERIC_PLAYER_NAMES and bb not in _GENERIC_PLAYER_NAMES

    if pair_a_named and pair_b_named:
        return (wa, ba) == (wb, bb)
    if pair_a_named != pair_b_named:
        return False

    # Generic players at standard start: merge only if at least one position after ply 0 is shared (or zero moves in one)
    epds_a = {node.board().epd() for node in _iter_ast_nodes(game_a) if node is not game_a}
    epds_b = {node.board().epd() for node in _iter_ast_nodes(game_b) if node is not game_b}
    return bool(epds_a & epds_b)


def _iter_ast_nodes(node: chess.pgn.GameNode):
    yield node
    for var in node.variations:
        yield from _iter_ast_nodes(var)


def _choose_result(res_a: str, res_b: str) -> str:
    decisive = {"1-0", "0-1", "1/2-1/2"}
    if res_a in decisive:
        return res_a
    if res_b in decisive:
        return res_b
    return res_a or res_b or "*"


def consolidate_intra_module_games(
    games,
    dedup_siblings: bool = True,
    respect_sections: bool = True,
):
    """
    Merge duplicate starting positions, continuation fragments, and intra-module
    transpositions into single unified chess.pgn.Game AST variation trees.

    Rules:
    - Enforces sub-module isolation via canonical Section buckets when respect_sections=True.
    - Same starting EPD (for diagram setups, repertoire trees, matching players, or
      overlapping theory lines): merge B directly into A's root AST.
    - B's starting EPD matches an interior/leaf node inside A's AST: graft B cleanly
      onto that exact node via merge_subtrees().
    - Two distinct named historical master games starting from standard chess in a
      Model Games list remain separate unless they share identical non-generic player pairs.
    - Also supports reverse containment (A starts inside B): promotes B as outer tree
      or grafts accordingly.

    Returns (consolidated_games, merge_logs).
    """
    working = list(games)
    merge_logs = []

    changed = True
    while changed:
        changed = False
        i = 0
        while i < len(working):
            target = working[i]
            target_epd = target.board().epd()
            j = i + 1
            while j < len(working):
                candidate = working[j]
                if respect_sections and _canonical_section_bucket(target) != _canonical_section_bucket(candidate):
                    j += 1
                    continue

                cand_epd = candidate.board().epd()

                # Case 1: Identical starting position
                if target_epd == cand_epd:
                    if target_epd == _STD_EPD and not _can_merge_identical_std_start(target, candidate):
                        j += 1
                        continue
                    # Preserve canonical mainline: if target has no moves while candidate has moves
                    # and target is a "Result" static snapshot, promote candidate as primary root.
                    if not target.variations and candidate.variations and (
                        "Result" in target.headers.get("Event", "")
                        or target.headers.get("Result", "*") == "*"
                    ):
                        merge_subtrees(candidate, target, target_is_root=True, source_is_root=True)
                        candidate.headers["Result"] = _choose_result(candidate.headers.get("Result", "*"), target.headers.get("Result", "*"))
                        working[i] = candidate
                        target = candidate
                    else:
                        merge_subtrees(target, candidate, target_is_root=True, source_is_root=True)
                        target.headers["Result"] = _choose_result(target.headers.get("Result", "*"), candidate.headers.get("Result", "*"))
                    merge_logs.append(
                        f"Merged identical-start '{candidate.headers.get('Event', '')}' (Round {candidate.headers.get('Round', '?')}) "
                        f"into '{target.headers.get('Event', '')}' (Round {target.headers.get('Round', '?')})"
                    )
                    working.pop(j)
                    changed = True
                    continue

                # Case 2: Candidate's starting position is reached inside target's AST
                match_node = find_matching_node_by_epd(target, cand_epd)
                if match_node is not None:
                    is_root_match = match_node is target
                    merge_subtrees(match_node, candidate, target_is_root=is_root_match, source_is_root=True)
                    target.headers["Result"] = _choose_result(target.headers.get("Result", "*"), candidate.headers.get("Result", "*"))
                    merge_logs.append(
                        f"Grafted continuation '{candidate.headers.get('Event', '')}' (Round {candidate.headers.get('Round', '?')}) "
                        f"onto matching node (ply {match_node.ply()}) in '{target.headers.get('Event', '')}' (Round {target.headers.get('Round', '?')})"
                    )
                    working.pop(j)
                    changed = True
                    continue

                # Case 3: Target's starting position is reached inside candidate's AST (out-of-order opener)
                rev_node = find_matching_node_by_epd(candidate, target_epd)
                if rev_node is not None:
                    is_root_match = rev_node is candidate
                    merge_subtrees(rev_node, target, target_is_root=is_root_match, source_is_root=True)
                    candidate.headers["Result"] = _choose_result(candidate.headers.get("Result", "*"), target.headers.get("Result", "*"))
                    merge_logs.append(
                        f"Merged '{target.headers.get('Event', '')}' (Round {target.headers.get('Round', '?')}) "
                        f"into parent line '{candidate.headers.get('Event', '')}' (Round {candidate.headers.get('Round', '?')}, ply {rev_node.ply()})"
                    )
                    working[i] = candidate
                    working.pop(j)
                    target = candidate
                    target_epd = target.board().epd()
                    changed = True
                    continue

                j += 1
            i += 1

    if dedup_siblings:
        for g in working:
            c = deduplicate_node_variations(g)
            if c > 0:
                merge_logs.append(
                    f"Collapsed {c} duplicate sibling variation(s) inside '{g.headers.get('Event', '')}' (Round {g.headers.get('Round', '?')})"
                )

    return working, merge_logs

