#!/usr/bin/env python3
"""
tools/audit_pgn_duplicates.py - Read-only intra-module PGN duplicate & transposition auditor.

Parses every .pgn file under chapters/ and My Courses PGN Database/ using python-chess.
Within each individual file (enforcing strict cross-module isolation), detects:
  1. Identical normalized starting positions ([FEN "..."] stripped of halfmove/fullmove clocks,
     for non-standard diagram setups).
  2. Shared board positions (board.epd() / polyglot Zobrist hash) reached along mainline or
     variation trees across two or more game entries in the same file (transpositions / splits).
  3. Matching non-generic player/event metadata across multiple game entries in the same file.

Outputs a structured discrepancy report:
  [Course] -> [Chapter/Module] -> [Duplicate Game Indices & Shared FEN/Move]
"""

import argparse
import os
import pathlib
import re
import sys
from collections import defaultdict
from typing import Any, Dict, List, Set, Tuple

import chess
import chess.pgn
import chess.polyglot

STD_EPD = chess.Board().epd()
GENERIC_NAMES = {"", "?", "white", "black", "white to move", "black to move", "unknown", "student", "n.n.", "nn"}


def normalize_name(val: str) -> str:
    s = re.sub(r"\s+", " ", (val or "").strip().lower())
    s = re.sub(r"[^a-z0-9 ]", "", s).strip()
    return s


def normalize_event_stem(event: str) -> str:
    s = (event or "").strip().lower()
    s = re.sub(r"\b(?:part|var|variation|line|continuation|alt|alternative|move\s*order)\s*\d*\b", "", s)
    s = re.sub(r"\([^)]*\)$", "", s)
    s = re.sub(r"[\s\-_:]+", " ", s).strip()
    return s


def collect_ast_positions(game: chess.pgn.Game) -> List[Tuple[str, int, int, str]]:
    """
    Traverse entire AST (mainline + all variations) of a chess.pgn.Game.
    Returns list of (epd, zobrist_hash, ply_from_root, san_path).
    """
    results: List[Tuple[str, int, int, str]] = []
    root_board = game.board()
    results.append((root_board.epd(), chess.polyglot.zobrist_hash(root_board), 0, "root"))

    def walk(node: chess.pgn.GameNode, board: chess.Board, ply: int, path: str) -> None:
        for var in node.variations:
            san = board.san(var.move)
            next_board = board.copy(stack=False)
            next_board.push(var.move)
            next_path = f"{path} -> {san}" if path != "root" else san
            results.append((next_board.epd(), chess.polyglot.zobrist_hash(next_board), ply + 1, next_path))
            walk(var, next_board, ply + 1, next_path)

    walk(game, root_board, 0, "root")
    return results


def parse_pgn_games(pgn_path: pathlib.Path) -> List[chess.pgn.Game]:
    games: List[chess.pgn.Game] = []
    with open(pgn_path, "r", encoding="utf-8", errors="replace") as f:
        while True:
            g = chess.pgn.read_game(f)
            if g is None:
                break
            games.append(g)
    return games


def classify_path(pgn_path: pathlib.Path, repo_root: pathlib.Path) -> Tuple[str, str]:
    rel = pgn_path.resolve().relative_to(repo_root.resolve())
    parts = rel.parts
    if len(parts) >= 3 and parts[0] in ("My Courses PGN Database", "chapters"):
        course = parts[1]
        module = "/".join(parts[2:])
    elif len(parts) >= 2:
        course = parts[0]
        module = "/".join(parts[1:])
    else:
        course = "root"
        module = str(rel)
    return course, module


def audit_single_pgn_file(
    pgn_path: pathlib.Path,
    repo_root: pathlib.Path,
    min_shared_ply: int = 4,
    include_incidental: bool = False,
) -> Dict[str, Any]:
    """
    Audit a single PGN file for intra-file duplicates and transpositions.
    """
    course, module = classify_path(pgn_path, repo_root)
    games = parse_pgn_games(pgn_path)

    # Structures per file
    start_epd_map: Dict[str, List[int]] = defaultdict(list)
    epd_hits: Dict[str, List[Tuple[int, int, int, str]]] = defaultdict(list)  # epd -> [(game_idx, zobrist, ply, path)]
    player_pair_map: Dict[Tuple[str, str], List[int]] = defaultdict(list)
    event_stem_map: Dict[str, List[int]] = defaultdict(list)

    game_summaries: List[Dict[str, Any]] = []
    game_epd_sets: Dict[int, Set[str]] = {}

    for idx, g in enumerate(games, 1):
        root_b = g.board()
        start_epd = root_b.epd()
        is_custom_fen = start_epd != STD_EPD
        w = g.headers.get("White", "")
        b = g.headers.get("Black", "")
        ev = g.headers.get("Event", "")
        rnd = g.headers.get("Round", "")

        game_summaries.append({
            "index": idx,
            "event": ev,
            "round": rnd,
            "white": w,
            "black": b,
            "start_epd": start_epd,
            "is_custom_fen": is_custom_fen,
        })

        if is_custom_fen:
            start_epd_map[start_epd].append(idx)

        wn = normalize_name(w)
        bn = normalize_name(b)
        if wn not in GENERIC_NAMES and bn not in GENERIC_NAMES:
            player_pair_map[(wn, bn)].append(idx)

        stem = normalize_event_stem(ev)
        if stem and len(stem) >= 4:
            event_stem_map[stem].append(idx)

        # Collect reached board positions (deduplicate within same game, keep earliest ply/path)
        seen_in_game: Dict[str, Tuple[int, int, str]] = {}
        for epd, zhash, ply, path in collect_ast_positions(g):
            if epd not in seen_in_game or ply < seen_in_game[epd][1]:
                seen_in_game[epd] = (zhash, ply, path)
        game_epd_sets[idx] = set(seen_in_game.keys())

        for epd, (zhash, ply, path) in seen_in_game.items():
            # Include any position from custom FEN games, or ply >= min_shared_ply from standard games
            if is_custom_fen or ply >= min_shared_ply:
                epd_hits[epd].append((idx, zhash, ply, path))

    def _is_mergeable_cluster(indices: Tuple[int, ...]) -> bool:
        """
        True if at least two games in indices share an ancestor-descendant root relationship
        (one's starting EPD is reachable inside another's AST) or both share standard start EPD.
        Mutually unreachable custom-start studies intersecting only inside a deep variation
        are non-mergeable incidental crossovers.
        """
        idx_list = list(indices)
        for a_i in range(len(idx_list)):
            for b_i in range(a_i + 1, len(idx_list)):
                ga = idx_list[a_i]
                gb = idx_list[b_i]
                sa = game_summaries[ga - 1]["start_epd"]
                sb = game_summaries[gb - 1]["start_epd"]
                if sa == sb:
                    return True
                if sa in game_epd_sets[gb] or sb in game_epd_sets[ga]:
                    return True
        return False

    discrepancies: List[Dict[str, Any]] = []
    incidental: List[Dict[str, Any]] = []

    # 1. Identical non-standard starting FENs
    for epd, indices in sorted(start_epd_map.items(), key=lambda kv: kv[1]):
        if len(indices) > 1:
            discrepancies.append({
                "kind": "IDENTICAL_START_FEN",
                "game_indices": indices,
                "shared_epd": epd,
                "details": [
                    f"#{i} [Event={game_summaries[i-1]['event']!r}, Round={game_summaries[i-1]['round']!r}]"
                    for i in indices
                ],
            })

    # 2. Shared board positions reached during play (excluding ones already solely root-identical custom FEN at ply 0)
    pair_clusters: Dict[Tuple[int, ...], List[Dict[str, Any]]] = defaultdict(list)
    for epd, occurrences in epd_hits.items():
        unique_games = sorted({occ[0] for occ in occurrences})
        if len(unique_games) > 1:
            # Filter out trivial root-0 if all occurrences are ply==0 and already caught above
            if all(occ[2] == 0 for occ in occurrences) and tuple(unique_games) in [
                tuple(sorted(v)) for v in start_epd_map.values() if len(v) > 1
            ]:
                continue
            max_ply = max(occ[2] for occ in occurrences)
            pair_clusters[tuple(unique_games)].append({
                "epd": epd,
                "zobrist": occurrences[0][1],
                "max_ply": max_ply,
                "occurrences": occurrences,
            })

    for g_tuple, pos_list in sorted(pair_clusters.items()):
        pos_list.sort(key=lambda x: (-x["max_ply"], x["epd"]))
        deepest = pos_list[0]
        entry = {
            "kind": "SHARED_POSITION_TRANSPOSITION",
            "game_indices": list(g_tuple),
            "shared_epd": deepest["epd"],
            "zobrist": hex(deepest["zobrist"]),
            "shared_count": len(pos_list),
            "max_ply": deepest["max_ply"],
            "sample_paths": [
                f"#{occ[0]} (ply {occ[2]}: {occ[3]})" for occ in deepest["occurrences"]
            ],
            "details": [
                f"#{i} [Event={game_summaries[i-1]['event']!r}, White={game_summaries[i-1]['white']!r}, Black={game_summaries[i-1]['black']!r}]"
                for i in g_tuple
            ],
        }
        if _is_mergeable_cluster(g_tuple):
            discrepancies.append(entry)
        else:
            entry["kind"] = "INCIDENTAL_DISTINCT_FEN_CROSSOVER"
            incidental.append(entry)

    # 3. Matching non-generic player pairs in same file
    for pair, indices in sorted(player_pair_map.items(), key=lambda kv: kv[1]):
        if len(indices) > 1:
            discrepancies.append({
                "kind": "MATCHING_PLAYERS_METADATA",
                "game_indices": indices,
                "players": f"{pair[0]} vs {pair[1]}",
                "details": [
                    f"#{i} [Event={game_summaries[i-1]['event']!r}, Round={game_summaries[i-1]['round']!r}]"
                    for i in indices
                ],
            })

    if include_incidental:
        discrepancies.extend(incidental)

    return {
        "path": str(pgn_path),
        "course": course,
        "module": module,
        "total_games": len(games),
        "discrepancies": discrepancies,
        "incidental_count": len(incidental),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Read-only audit for intra-module PGN duplicates and transpositions.")
    parser.add_argument(
        "--min-ply",
        type=int,
        default=4,
        help="Minimum ply depth for reporting shared positions in standard-start games (default: 4).",
    )
    parser.add_argument(
        "--roots",
        nargs="+",
        default=["chapters", "My Courses PGN Database"],
        help="Directories to scan recursively for .pgn files.",
    )
    parser.add_argument(
        "--include-incidental",
        action="store_true",
        help="Also print mutually-unreachable distinct-FEN sideline crossovers.",
    )
    args = parser.parse_args()

    repo_root = pathlib.Path(__file__).resolve().parent.parent
    pgn_files: List[pathlib.Path] = []
    for r in args.roots:
        p = (repo_root / r).resolve()
        if p.exists():
            pgn_files.extend(sorted(p.rglob("*.pgn")))

    print(f"=== Intra-Module PGN Duplicate & Transposition Audit ({len(pgn_files)} files, min_ply={args.min_ply}) ===")
    total_flagged_files = 0
    total_discrepancies = 0
    total_incidental = 0

    for pgn_path in pgn_files:
        res = audit_single_pgn_file(
            pgn_path,
            repo_root,
            min_shared_ply=args.min_ply,
            include_incidental=args.include_incidental,
        )
        total_incidental += res.get("incidental_count", 0)
        if res["discrepancies"]:
            total_flagged_files += 1
            for d in res["discrepancies"]:
                total_discrepancies += 1
                indices_str = ", ".join(str(i) for i in d["game_indices"])
                if d["kind"] == "IDENTICAL_START_FEN":
                    print(
                        f"[{res['course']}] -> [{res['module']}] -> "
                        f"[Games {indices_str} | IDENTICAL_START_FEN: {d['shared_epd']}]"
                    )
                elif d["kind"] in ("SHARED_POSITION_TRANSPOSITION", "INCIDENTAL_DISTINCT_FEN_CROSSOVER"):
                    print(
                        f"[{res['course']}] -> [{res['module']}] -> "
                        f"[Games {indices_str} | {d['kind']} ({d['shared_count']} pos, max ply {d['max_ply']}, zobrist={d['zobrist']}): {d['shared_epd']}]"
                    )
                    for sp in d["sample_paths"]:
                        print(f"    path: {sp}")
                elif d["kind"] == "MATCHING_PLAYERS_METADATA":
                    print(
                        f"[{res['course']}] -> [{res['module']}] -> "
                        f"[Games {indices_str} | MATCHING_PLAYERS: {d['players']}]"
                    )
                for det in d["details"]:
                    print(f"    game: {det}")

    print("=" * 72)
    print(
        f"Scanned {len(pgn_files)} PGN file(s). Mergeable flagged files: {total_flagged_files}, "
        f"discrepancies: {total_discrepancies} (non-mergeable distinct-FEN sideline crossovers: {total_incidental})."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
