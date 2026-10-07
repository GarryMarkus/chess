import cv2
import numpy as np

img = cv2.imread('page_9.png', cv2.IMREAD_GRAYSCALE)
blur = cv2.GaussianBlur(img, (5,5), 0)
_, thresh = cv2.threshold(blur, 200, 255, cv2.THRESH_BINARY_INV)

# Find vertical and horizontal lines of the grid
# A grid is characterized by many parallel lines.
kernel_h = cv2.getStructuringElement(cv2.MORPH_RECT, (20,1))
kernel_v = cv2.getStructuringElement(cv2.MORPH_RECT, (1,20))

h_lines = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel_h)
v_lines = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel_v)

grid = cv2.add(h_lines, v_lines)

# Find contours of the grid
contours, _ = cv2.findContours(grid, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

boards = []
for cnt in contours:
    x, y, w, h = cv2.boundingRect(cnt)
    if w > 200 and h > 200 and 0.9 < w/float(h) < 1.1:
        boards.append((x,y,w,h))

print(boards)
