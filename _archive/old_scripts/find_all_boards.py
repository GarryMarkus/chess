import cv2
import glob

def get_boards(page):
    img = cv2.imread(page, cv2.IMREAD_GRAYSCALE)
    if img is None: return []
    blur = cv2.GaussianBlur(img, (5,5), 0)
    _, thresh = cv2.threshold(blur, 200, 255, cv2.THRESH_BINARY_INV)
    kernel_h = cv2.getStructuringElement(cv2.MORPH_RECT, (20,1))
    kernel_v = cv2.getStructuringElement(cv2.MORPH_RECT, (1,20))
    h_lines = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel_h)
    v_lines = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel_v)
    grid = cv2.add(h_lines, v_lines)
    contours, _ = cv2.findContours(grid, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    boards = []
    for cnt in contours:
        x, y, w, h = cv2.boundingRect(cnt)
        if w > 200 and h > 200 and 0.9 < w/float(h) < 1.1:
            boards.append((x,y,w,h))
    boards.sort(key=lambda b: b[1]) # Sort by Y
    return boards

for p in sorted(glob.glob("page_*.png")):
    print(p, get_boards(p))
