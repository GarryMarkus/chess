"""
EndgameBuilder for endgame study courses (basic_endings).
Partitions endgame positions by their [Section] theme (Elementary Checkmates, Pawn Endgames, etc.).
"""

import re
from typing import Dict, List
import chess.pgn

from builders.base import BaseBuilder
from pgn_utils import consolidate_intra_module_games


class EndgameBuilder(BaseBuilder):
    """
    Builder archetype for endgame courses (e.g. basic_endings).
    """

    SECTION_ORDER = {
        "Elementary Checkmates": "01_Elementary_Checkmates",
        "Pawn Endgames": "02_Pawn_Endgames",
        "Knight Endgames": "03_Knight_Endgames",
        "Bishop Endgames": "04_Bishop_Endgames",
        "Rook Endgames": "05_Rook_Endgames",
        "Queen Endgames": "06_Queen_Endgames",
    }

    def partition_games(self, games: List[chess.pgn.Game]) -> Dict[str, List[chess.pgn.Game]]:
        """
        Partition endgame games by their [Section] header into ordered thematic modules.
        """
        buckets: Dict[str, List[chess.pgn.Game]] = {}
        for g in games:
            sec = (g.headers.get("Section") or "General_Endgames").strip()
            key = self.SECTION_ORDER.get(sec)
            if not key:
                key = re.sub(r"[^A-Za-z0-9]+", "_", sec).strip("_") or "General_Endgames"
            buckets.setdefault(key, []).append(g)

        consolidated: Dict[str, List[chess.pgn.Game]] = {}
        for key, sec_games in buckets.items():
            merged, logs = consolidate_intra_module_games(sec_games, dedup_siblings=True, respect_sections=True)
            for line in logs:
                print(f"  [EndgameBuilder AST Guard] ({key}) {line}")
            consolidated[key] = merged
        return consolidated
