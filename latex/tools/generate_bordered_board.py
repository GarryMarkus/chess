"""
tools/generate_bordered_board.py - Programmatically generate authentic ChessBase-style bordered chessboard assets with coordinates.
Supports color (warm walnut #422617 frame, authentic wood grain texture from bases.png) and calibrated high-contrast grayscale (#1E1E1E frame, #F0F0F0/#A8A8A8 squares) for laser printing.
Calibrated for publication-grade 300 DPI resolution (800x800 base playing field + 35px border = 870x870 px total canvas).
"""

import os
import json
import argparse
from typing import Tuple, Optional
from PIL import Image, ImageDraw, ImageFont

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def load_font(font_size: int) -> ImageFont.ImageFont:
    """Load crisp bold sans-serif font (Segoe UI Bold, Arial Bold, DejaVuSans-Bold)."""
    candidate_fonts = [
        "segoeuib.ttf",
        "arialbd.ttf",
        "DejaVuSans-Bold.ttf",
        "segoeui.ttf",
        "arial.ttf",
        "DejaVuSans.ttf",
        os.path.join(REPO_ROOT, "resources", "assets", "fonts", "lmroman10-bold.otf"),
    ]
    for font_name in candidate_fonts:
        try:
            return ImageFont.truetype(font_name, font_size)
        except Exception:
            continue
    return ImageFont.load_default()


def generate_bordered_board(
    config_path: str = "templates/config.json",
    base_board_path: Optional[str] = None,
    output_path: Optional[str] = None,
    base_size: int = 800,
    border_px: Optional[int] = None,
    border_ratio: float = 0.35,
    bg_color: Optional[str] = None,
    rim_color: Optional[str] = None,
    text_color: Optional[str] = None,
    font_ratio: float = 0.58,
    grayscale: bool = False,
    light_square: Optional[str] = None,
    dark_square: Optional[str] = None,
) -> Tuple[str, int]:
    """
    Generate an authentic ChessBase-style bordered chessboard asset with coordinates.
    - Outer margin: seamless, uniform solid band without picture-frame joints.
    - Dividing rim: crisp 1px boundary stroke precisely along the outer edge of 64 squares.
    - Coordinates: bold sans-serif (Segoe UI Bold / Arial Bold), ~58% of border width, centered via anchor='mm'.
    - Grayscale mode: calibrated for b&w laser print (light #F0F0F0, dark #A8A8A8, frame #1E1E1E, text #FFFFFF).
    - Color mode: authentic wood grain texture from bases.png with warm walnut frame (#422617), rim (#26140A), text (#FAF3E0).
    Returns:
        Tuple of (output_path, border_px)
    """
    if grayscale:
        output_path = output_path or "resources/boards/board_grayscale_bordered.png"
        bg_color = bg_color or "#1E1E1E"
        rim_color = rim_color or "#303030"
        text_color = text_color or "#FFFFFF"
        light_sq = light_square or "#F0F0F0"
        dark_sq = dark_square or "#A8A8A8"
    else:
        output_path = output_path or "resources/boards/board_dark_bordered.png"
        bg_color = bg_color or "#422617"
        rim_color = rim_color or "#26140A"
        text_color = text_color or "#FAF3E0"

    full_config_path = os.path.abspath(os.path.join(REPO_ROOT, config_path)) if not os.path.isabs(config_path) else config_path
    config = {}
    if os.path.exists(full_config_path):
        with open(full_config_path, "r", encoding="utf-8") as f:
            config = json.load(f)

    # Base dimensions (default 800x800 for 300 DPI calibration)
    b_w = base_size
    b_h = base_size

    if not base_board_path:
        base_board_path = config.get("base_board_image")
        if not base_board_path:
            board_img_conf = config.get("board_image", "resources/assets/boards/bases.png")
            if "bordered" in os.path.basename(board_img_conf):
                base_board_path = "resources/assets/boards/bases.png"
            else:
                base_board_path = board_img_conf

    full_base_board_path = os.path.abspath(os.path.join(REPO_ROOT, base_board_path)) if not os.path.isabs(base_board_path) else base_board_path

    sq_size = b_w // 8
    if border_px is None:
        border_px = round(sq_size * border_ratio)

    total_w = b_w + 2 * border_px
    total_h = b_h + 2 * border_px

    # Create active 8x8 playing field
    if grayscale:
        # High-contrast calibrated squares for b&w laser print
        board = Image.new("RGBA", (b_w, b_h), (255, 255, 255, 255))
        b_draw = ImageDraw.Draw(board)
        for r_idx in range(8):
            for c_idx in range(8):
                sq_color = light_sq if (r_idx + c_idx) % 2 == 0 else dark_sq
                b_draw.rectangle(
                    [c_idx * sq_size, r_idx * sq_size, (c_idx + 1) * sq_size, (r_idx + 1) * sq_size],
                    fill=sq_color
                )
    else:
        # Authentic wood grain texture from bases.png
        if not os.path.exists(full_base_board_path):
            raise FileNotFoundError(f"Source base board image not found: {full_base_board_path}")
        board = Image.open(full_base_board_path).convert("RGBA")
        if board.size != (b_w, b_h):
            board = board.resize((b_w, b_h), Image.Resampling.LANCZOS)

    # Create uniform, seamless solid canvas (RGB)
    canvas = Image.new("RGB", (total_w, total_h), bg_color)

    # Paste active 8x8 playing field
    canvas.paste(board, (border_px, border_px))

    draw = ImageDraw.Draw(canvas)

    # Grid separation rim: crisp 1px dividing stroke precisely along the outer perimeter of the 64 squares
    draw.rectangle([border_px - 1, border_px - 1, border_px + b_w, border_px + b_h], outline=rim_color, width=1)

    # Coordinates typography: Segoe UI Bold / Arial Bold, ~58% of border_px (20px for 35px border)
    font_size = round(border_px * font_ratio)
    font = load_font(font_size)

    files = ["a", "b", "c", "d", "e", "f", "g", "h"]
    ranks = ["8", "7", "6", "5", "4", "3", "2", "1"]

    # Files along bottom border (horizontally centered under each column's midpoint)
    for col, f_char in enumerate(files):
        x = border_px + (col * sq_size) + (sq_size // 2)
        y = total_h - (border_px // 2)
        draw.text((x, y), f_char, fill=text_color, font=font, anchor="mm")

    # Ranks along left border (vertically centered opposite each row's midpoint)
    for row, r_char in enumerate(ranks):
        x = border_px // 2
        y = border_px + (row * sq_size) + (sq_size // 2)
        draw.text((x, y), r_char, fill=text_color, font=font, anchor="mm")

    full_output_path = os.path.abspath(os.path.join(REPO_ROOT, output_path)) if not os.path.isabs(output_path) else output_path
    os.makedirs(os.path.dirname(full_output_path), exist_ok=True)
    canvas.save(full_output_path, format="PNG", optimize=True)

    mode_str = "High-contrast grayscale" if grayscale else "Warm walnut (wood textured)"
    print(f"{mode_str} bordered board generated: {full_output_path}")
    print(f"Dimensions: {total_w}x{total_h} px (Base: {b_w}x{b_h}, Border: {border_px} px, Square: {sq_size} px)")
    print(f"Style: frame={bg_color}, rim={rim_color}, font_size={font_size}px, text={text_color}")
    return output_path, border_px


def main():
    parser = argparse.ArgumentParser(description="Generate ChessBase-style bordered chessboard asset.")
    parser.add_argument("--config", default="templates/config.json", help="Path to config.json")
    parser.add_argument("--base-board", default=None, help="Explicit path to base 8x8 unbordered board image")
    parser.add_argument("--output", default=None, help="Path for bordered board asset")
    parser.add_argument("--base-size", type=int, default=800, help="Base 8x8 playing field size in pixels (default 800)")
    parser.add_argument("--border-px", type=int, default=35, help="Border margin in pixels (default 35)")
    parser.add_argument("--border-ratio", type=float, default=0.35, help="Border thickness as ratio of square size")
    parser.add_argument("--bg-color", default=None, help="Border background color")
    parser.add_argument("--rim-color", default=None, help="Grid separation rim 1px stroke color")
    parser.add_argument("--text-color", default=None, help="Coordinates typography color")
    parser.add_argument("--font-ratio", type=float, default=0.58, help="Font size as ratio of border_px")
    parser.add_argument("--grayscale", action="store_true", help="Generate calibrated high-contrast grayscale board for b&w printing")
    parser.add_argument("--light-square", default=None, help="Light square color for grayscale mode (default #F0F0F0)")
    parser.add_argument("--dark-square", default=None, help="Dark square color for grayscale mode (default #A8A8A8)")
    parser.add_argument("--all", action="store_true", help="Generate all standard board assets (color and grayscale)")
    args = parser.parse_args()

    if args.all:
        generate_bordered_board(
            config_path=args.config,
            output_path="resources/boards/board_dark_bordered.png",
            base_size=args.base_size,
            border_px=args.border_px,
            border_ratio=args.border_ratio,
            font_ratio=args.font_ratio,
            grayscale=False,
        )
        generate_bordered_board(
            config_path=args.config,
            output_path="resources/boards/board_bordered.png",
            base_size=args.base_size,
            border_px=args.border_px,
            border_ratio=args.border_ratio,
            font_ratio=args.font_ratio,
            grayscale=False,
        )
        generate_bordered_board(
            config_path=args.config,
            output_path="resources/boards/board_grayscale_bordered.png",
            base_size=args.base_size,
            border_px=args.border_px,
            border_ratio=args.border_ratio,
            font_ratio=args.font_ratio,
            grayscale=True,
        )
    else:
        generate_bordered_board(
            config_path=args.config,
            base_board_path=args.base_board,
            output_path=args.output,
            base_size=args.base_size,
            border_px=args.border_px,
            border_ratio=args.border_ratio,
            bg_color=args.bg_color,
            rim_color=args.rim_color,
            text_color=args.text_color,
            font_ratio=args.font_ratio,
            grayscale=args.grayscale,
            light_square=args.light_square,
            dark_square=args.dark_square,
        )


if __name__ == "__main__":
    main()
