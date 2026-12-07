import fitz
import cv2
import numpy as np
import os
import json

def extract_highres_page(pdf_path, page_num, output_path):
    doc = fitz.open(pdf_path)
    page = doc[page_num]
    # Render at 300 DPI
    pix = page.get_pixmap(dpi=300)
    pix.save(output_path)
    print(f"Saved {output_path} (shape: {pix.width}x{pix.height})")

def detect_boards(img_path):
    img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
    
    # Thresholding
    _, thresh = cv2.threshold(img, 200, 255, cv2.THRESH_BINARY_INV)
    
    # Find contours
    contours, _ = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    
    boards = []
    # We are looking for large square contours
    min_area = (img.shape[1] * 0.25) ** 2  # At least 25% of page width squared
    
    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area > min_area:
            x, y, w, h = cv2.boundingRect(cnt)
            aspect_ratio = float(w) / h
            if 0.95 < aspect_ratio < 1.05:  # Roughly square
                # Ensure it's not the whole page
                if w < img.shape[1] * 0.9:
                    boards.append((x, y, w, h))
    
    # Sort boards top to bottom
    boards.sort(key=lambda b: b[1])
    
    # Filter nested or duplicate boards
    filtered = []
    for b in boards:
        duplicate = False
        for fb in filtered:
            # Check overlap
            if abs(b[0] - fb[0]) < 50 and abs(b[1] - fb[1]) < 50:
                duplicate = True
                break
        if not duplicate:
            filtered.append(b)
            
    print(f"Found {len(filtered)} boards in {img_path}")
    return filtered

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Rasterize a PDF page and detect chessboard contours.")
    parser.add_argument(
        "--pdf",
        default=os.path.join(
            "resources",
            "books",
            "Build up your Chess with Artur Yusupov Volume I The Fundamentals (Artur Yusupov).pdf",
        ),
        help="Path to source book PDF (defaults to Yusupov Volume I in resources/books/).",
    )
    parser.add_argument("--page", type=int, default=8, help="0-based PDF page index (default: 8).")
    parser.add_argument("--outdir", default="tools", help="Directory to write extracted page and board crops.")
    args = parser.parse_args()

    os.makedirs(args.outdir, exist_ok=True)
    page_img_path = os.path.join(args.outdir, f"test_page_{args.page + 1}.png")
    extract_highres_page(args.pdf, args.page, page_img_path)

    boards = detect_boards(page_img_path)
    img = cv2.imread(page_img_path)

    for i, (x, y, w, h) in enumerate(boards):
        print(f"Board {i}: x={x}, y={y}, w={w}, h={h}")
        board_crop = img[y:y+h, x:x+w]
        cv2.imwrite(os.path.join(args.outdir, f"test_board_{args.page + 1}_{i}.png"), board_crop)
