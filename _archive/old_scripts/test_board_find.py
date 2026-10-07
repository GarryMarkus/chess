import cv2
import numpy as np
import json
import glob
import os

def find_boards(img_path):
    img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
    if img is None: return []
    
    # Threshold to get black regions
    _, thresh = cv2.threshold(img, 128, 255, cv2.THRESH_BINARY_INV)
    
    # Find contours
    contours, _ = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    
    boards = []
    for cnt in contours:
        x, y, w, h = cv2.boundingRect(cnt)
        aspect = w / float(h)
        # Boards are large squares, approx 300-600 pixels, aspect ratio ~ 1.0
        if 0.95 < aspect < 1.05 and 300 < w < 700:
            # Verify it's a board by checking if it has a lot of internal edges
            # A board should have a grid inside.
            roi = thresh[y:y+h, x:x+w]
            edges = cv2.Canny(roi, 50, 150)
            if np.sum(edges) > 50000: # arbitrary threshold for a complex grid
                boards.append((x, y, w, h))
                
    # Filter overlapping bounding boxes
    final_boards = []
    for b in boards:
        keep = True
        for fb in final_boards:
            # if b is inside fb or fb is inside b
            if (b[0] >= fb[0] and b[1] >= fb[1] and b[0]+b[2] <= fb[0]+fb[2] and b[1]+b[3] <= fb[1]+fb[3]):
                keep = False
            elif (fb[0] >= b[0] and fb[1] >= b[1] and fb[0]+fb[2] <= b[0]+b[2] and fb[1]+fb[3] <= b[1]+b[3]):
                final_boards.remove(fb)
        if keep:
            final_boards.append(b)
            
    # Sort by Y (top to bottom) then X (left to right)
    final_boards.sort(key=lambda b: (b[1], b[0]))
    return final_boards

pages = sorted(glob.glob("page_*.png"))
for p in pages:
    b = find_boards(p)
    print(f"{p}: found {len(b)} boards: {b}")
