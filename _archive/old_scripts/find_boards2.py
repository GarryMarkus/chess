import cv2
import numpy as np

img = cv2.imread('page_9.png', cv2.IMREAD_GRAYSCALE)
blur = cv2.GaussianBlur(img, (5,5), 0)
thresh = cv2.adaptiveThreshold(blur, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV, 11, 2)

# Find horizontal lines
horizontal_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (40,1))
detect_horizontal = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, horizontal_kernel, iterations=2)
cnts_h, _ = cv2.findContours(detect_horizontal, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

# Find vertical lines
vertical_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (1,40))
detect_vertical = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, vertical_kernel, iterations=2)
cnts_v, _ = cv2.findContours(detect_vertical, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

print(f"H lines: {len(cnts_h)}, V lines: {len(cnts_v)}")

# Intersection of lines
intersect = cv2.bitwise_and(detect_horizontal, detect_vertical)
cnts_i, _ = cv2.findContours(intersect, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
print(f"Intersections: {len(cnts_i)}")

# Try to find the bounding box of all intersections
points = []
for c in cnts_i:
    M = cv2.moments(c)
    if M["m00"] != 0:
        cX = int(M["m10"] / M["m00"])
        cY = int(M["m01"] / M["m00"])
        points.append((cX, cY))

if points:
    points = np.array(points)
    from sklearn.cluster import DBSCAN
    clustering = DBSCAN(eps=50, min_samples=10).fit(points)
    labels = clustering.labels_
    
    unique_labels = set(labels)
    for k in unique_labels:
        if k == -1: continue
        class_member_mask = (labels == k)
        xy = points[class_member_mask]
        x, y, w, h = cv2.boundingRect(xy)
        print(f"Board candidate: {x, y, w, h}")
