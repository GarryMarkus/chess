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
