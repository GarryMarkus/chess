"""
GameCollectionBuilder for Chernev-style game collection courses (chernev_logical_chess).
Handles complete annotated games, master game collections, and modular game partitions.
"""

import os
from typing import List, Dict, Optional, Any
import chess
import chess.pgn

from builders.base import BaseBuilder


class GameCollectionBuilder(BaseBuilder):
    """
    Builder archetype for game collection courses (e.g. chernev_logical_chess).
    """

    def partition_games(self, games: List[chess.pgn.Game]) -> Dict[str, List[chess.pgn.Game]]:
        """
        Partition games into balanced modules of up to 4 games each.
        e.g., Part1_Games_01_to_04, Part2_Games_05_to_08, etc.
        """
        n = len(games)
        parts: Dict[str, List[chess.pgn.Game]] = {}
        chunk_size = 4
        part_idx = 1
        for i in range(0, n, chunk_size):
            chunk = games[i : i + chunk_size]
            start_num = i + 1
            end_num = min(i + chunk_size, n)
            part_name = f"Part{part_idx}_Games_{start_num:02d}_to_{end_num:02d}"
            parts[part_name] = chunk
            part_idx += 1

        return parts
