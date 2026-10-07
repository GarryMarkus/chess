import cv2
import numpy as np
import os

img = cv2.imread('page_9.png', cv2.IMREAD_GRAYSCALE)
edges = cv2.Canny(img, 50, 150)
contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

boards = []
for cnt in contours:
    x, y, w, h = cv2.boundingRect(cnt)
    aspect_ratio = w / float(h)
    # The board is square, but might include coordinate labels, so aspect ratio approx 1.0
    if 0.9 < aspect_ratio < 1.1 and w > 400 and h > 400: # Typical board size in a hi-res scan
        boards.append((x, y, w, h))

print(f"Found {len(boards)} potential boards on page_9.")
for b in boards:
    print(b)
