import cv2
import numpy as np

def find_boards_hough(img_path):
    img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
    if img is None: return []
    
    edges = cv2.Canny(img, 50, 150, apertureSize=3)
    lines = cv2.HoughLinesP(edges, 1, np.pi/180, threshold=150, minLineLength=200, maxLineGap=20)
    
    if lines is None: return []
    
    horizontal_lines = []
    vertical_lines = []
    for line in lines:
        x1, y1, x2, y2 = line.flatten()
        if abs(y1 - y2) < 15:
            horizontal_lines.append(line.flatten())
        elif abs(x1 - x2) < 15:
            vertical_lines.append(line.flatten())
            
    print(f"{img_path}: {len(horizontal_lines)} H-lines, {len(vertical_lines)} V-lines")
    return []

find_boards_hough('page_9.png')
