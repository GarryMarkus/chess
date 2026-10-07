import cv2
import json
import os

boards_info = [
    ("page_9.png", ["1-1", "1-2"]),
    ("page_10.png", ["1-3", "1-4", "1-5"]),
    ("page_11.png", ["1-6", "1-7", "1-8"]),
    ("page_12.png", ["1-9", "1-10", "1-11"]),
    ("page_13.png", ["1-12", "1-13"]),
    ("page_14.png", ["ex1-1", "ex1-2", "ex1-3", "ex1-4", "ex1-5", "ex1-6"]),
    ("page_15.png", ["ex1-7", "ex1-8", "ex1-9", "ex1-10", "ex1-11", "ex1-12"])
]

def get_boards(page):
    img = cv2.imread(page, cv2.IMREAD_GRAYSCALE)
    blur = cv2.GaussianBlur(img, (5,5), 0)
    _, thresh = cv2.threshold(blur, 200, 255, cv2.THRESH_BINARY_INV)
    h_lines = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (20,1)))
    v_lines = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (1,20)))
    grid = cv2.add(h_lines, v_lines)
    contours, _ = cv2.findContours(grid, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    boards = []
    for cnt in contours:
        x, y, w, h = cv2.boundingRect(cnt)
        if w > 200 and h > 200 and 0.9 < w/float(h) < 1.1:
            boards.append((x,y,w,h))
    # Sort: top to bottom, left to right
    boards.sort(key=lambda b: (b[1]//100, b[0]))
    return boards, img

with open("diagrams.json", "r") as f:
    fens = json.load(f)

for page, ids in boards_info:
    boards, img = get_boards(page)
    for i, b in enumerate(boards):
        if i >= len(ids): break
        dia_id = ids[i]
        fen = fens[dia_id]["fen"].split()[0]
        
        # Parse fen to 8x8 array
        rows = fen.split('/')
        board_array = []
        for r in rows:
            row_arr = []
            for char in r:
                if char.isdigit():
                    row_arr.extend(['empty'] * int(char))
                else:
                    color = "white" if char.isupper() else "black"
                    piece = char.lower()
                    row_arr.append(f"{color}_{piece}")
            board_array.append(row_arr)
            
        x, y, w, h = b
        sq_w, sq_h = w / 8.0, h / 8.0
        
        for row in range(8):
            for col in range(8):
                sx = int(x + col * sq_w)
                sy = int(y + row * sq_h)
                ex = int(x + (col+1) * sq_w)
                ey = int(y + (row+1) * sq_h)
                
                sq_img = img[sy:ey, sx:ex]
                
                # Check square color
                is_light = (row + col) % 2 == 0
                sq_color = "light" if is_light else "dark"
                
                piece_label = board_array[row][col]
                name = f"{piece_label}_{sq_color}"
                
                save_path = f"tools/piece_templates/{name}.png"
                if not os.path.exists(save_path):
                    cv2.imwrite(save_path, sq_img)
                    
print("Templates generated.")
