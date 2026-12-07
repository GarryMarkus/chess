"""
Schema definition and normalization for diagrams.json.
Enforces strictly typed and consistent fields across Workbook and Repertoire archetypes.
"""

from typing import Dict, List, Optional, Any
import dataclasses
import json
import os
import chess


@dataclasses.dataclass
class DiagramEntry:
    id: str
    fen: str
    to_move: str  # "White" or "Black"
    title: Optional[str] = None
    caption: Optional[str] = None
    source: Optional[str] = None
    lines: Optional[List[List[str]]] = None
    points: Optional[int] = None
    stars: Optional[str] = None
    rating: Optional[int] = None

    def validate(self) -> None:
        """Validate FEN legality, side to move, source citation, and move lines."""
        try:
            board = chess.Board(self.fen)
        except ValueError as e:
            raise ValueError(f"Invalid FEN in diagram '{self.id}': {self.fen} ({e})")
        
        expected_to_move = "White" if board.turn == chess.WHITE else "Black"
        if self.to_move not in ("White", "Black"):
            raise ValueError(f"Invalid to_move '{self.to_move}' in diagram '{self.id}'")
        if self.to_move != expected_to_move:
            raise ValueError(
                f"Side-to-move mismatch in diagram '{self.id}': "
                f"to_move='{self.to_move}' but FEN indicates '{expected_to_move}'."
            )

        # Zero-hallucination invariant: every diagram must cite its source
        if not self.source or not str(self.source).strip():
            raise ValueError(f"Diagram '{self.id}' is missing required 'source' book citation.")

        # Validate that all defined move variations are 100% legal chess moves
        if self.lines:
            for line_idx, line in enumerate(self.lines):
                b = board.copy()
                for san in line:
                    try:
                        mv = b.parse_san(san)
                        b.push(mv)
                    except Exception as e:
                        raise ValueError(f"Diagram '{self.id}' line {line_idx+1} contains illegal move '{san}': {e}")

    def to_dict(self) -> Dict[str, Any]:
        """Convert entry to clean dictionary preserving schema order."""
        d: Dict[str, Any] = {
            "fen": self.fen,
            "to_move": self.to_move,
        }
        if self.title is not None:
            d["title"] = self.title
        if self.caption is not None:
            d["caption"] = self.caption
        if self.source is not None:
            d["source"] = self.source
        if self.lines is not None:
            d["lines"] = self.lines
        if self.points is not None:
            d["points"] = self.points
        if self.stars is not None:
            d["stars"] = self.stars
        if self.rating is not None:
            d["rating"] = self.rating
        return d


def normalize_diagram_dict(diag_id: str, raw: Dict[str, Any]) -> DiagramEntry:
    """Normalize a raw diagram dict into a validated DiagramEntry."""
    fen = raw.get("fen", "").strip()
    if not fen:
        raise ValueError(f"Diagram '{diag_id}' is missing required 'fen' field.")
    
    # Resolve to_move vs side_to_move
    to_move = raw.get("to_move") or raw.get("side_to_move")
    if not to_move:
        try:
            b = chess.Board(fen)
            to_move = "White" if b.turn == chess.WHITE else "Black"
        except Exception:
            to_move = "White"
    to_move = to_move.capitalize()

    title = raw.get("title")
    caption = raw.get("caption")
    source = raw.get("source") or raw.get("game")
    lines = raw.get("lines")
    points = raw.get("points")
    stars = raw.get("stars")
    rating = raw.get("rating")

    entry = DiagramEntry(
        id=str(diag_id),
        fen=fen,
        to_move=to_move,
        title=title,
        caption=caption,
        source=source,
        lines=lines,
        points=points,
        stars=stars,
        rating=rating,
    )
    entry.validate()
    return entry


def load_and_standardize_diagrams(filepath: str, write_back: bool = False) -> Dict[str, DiagramEntry]:
    """
    Load a diagrams.json file, normalize all entries into DiagramEntry objects.
    If write_back is True, overwrites the file with standardized JSON formatting.
    """
    if not os.path.exists(filepath):
        return {}

    with open(filepath, "r", encoding="utf-8") as f:
        raw_data = json.load(f)

    standardized: Dict[str, DiagramEntry] = {}
    output_dict: Dict[str, Any] = {}

    for diag_id, raw_val in raw_data.items():
        # Preserve top-level metadata blocks like "scoring", "metadata", etc.
        if diag_id in ("scoring", "meta", "metadata") or (isinstance(raw_val, dict) and "fen" not in raw_val):
            output_dict[diag_id] = raw_val
            continue

        if isinstance(raw_val, dict):
            entry = normalize_diagram_dict(diag_id, raw_val)
        else:
            # Fallback for bare FEN strings
            entry = normalize_diagram_dict(diag_id, {"fen": str(raw_val)})
        standardized[diag_id] = entry
        output_dict[diag_id] = entry.to_dict()

    if write_back:
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(output_dict, f, indent=2, ensure_ascii=False)
            f.write("\n")

    return standardized
