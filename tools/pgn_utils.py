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
    # Clean up SAN string (remove trailing punctuation that might confuse parser, or let chess parse)
    san_clean = san_str.replace("~", "").replace("\\#", "#").replace("?", "").replace("!", "").strip()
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


def process_lichess_exercises(json_path, chapter_num, chapter_title):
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
            "Event": f"Chapter {chapter_num:02d}: {chapter_title} - Lichess Exercise {idx:02d}",
            "Site": "https://lichess.org/training/" + puzzle_id,
            "Date": "2026.10.11",
            "Round": f"{chapter_num}.{idx + 50}",
            "White": f"{to_move} to move",
            "Black": f"Puzzle #{puzzle_id}",
            "Result": "*",
            "FEN": fen,
            "SetUp": "1",
            "Annotator": "Artur Yusupov / Garry Markus",
            "Chapter": str(chapter_num),
            "Section": "Lichess Exercises",
            "PuzzleId": puzzle_id,
            "PuzzleRating": str(rating),
            "Difficulty": stars,
            "Themes": themes
        }
        
        root_comment = (
            f"Lichess Tactical Exercise #{idx}\n\n"
            f"Puzzle ID: {puzzle_id}\n"
            f"Difficulty Rating: {rating} ({stars})\n"
            f"Themes: {themes}\n"
            f"To Move: {to_move}\n\n"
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


def save_pgn_file(games, output_path):
    """
    Write a list of chess.pgn.Game objects to output_path.
    Verifies that the generated file can be parsed back with zero errors.
    """
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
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
