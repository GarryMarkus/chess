import cv2
import numpy as np
import json
import os

def classify_templates(templates_dir):
    with open(f"{templates_dir}/clusters.json", "r") as f:
        clusters = json.load(f)
        
    for c in clusters:
        img_path = c["template_path"]
        if not os.path.exists(img_path): continue
        img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
        
        # Crop the center to avoid borders
        h, w = img.shape
        center = img[10:h-10, 10:w-10]
        
        # Threshold to get dark pixels
        _, dark_pixels = cv2.threshold(center, 150, 255, cv2.THRESH_BINARY_INV)
        dark_ratio = np.sum(dark_pixels > 0) / (center.size)
        
        # White pieces have black outlines. The center of a white piece is white.
        # Black pieces are mostly solid black.
        # Empty squares are either hatched (dark sq) or pure white (light sq).
        
        c["dark_ratio"] = float(dark_ratio)
        
        # We can also detect edges to distinguish outline (white) from solid (black)
        edges = cv2.Canny(center, 50, 150)
        edge_ratio = np.sum(edges > 0) / (center.size)
        c["edge_ratio"] = float(edge_ratio)
        
    with open(f"{templates_dir}/clusters_stats.json", "w") as f:
        json.dump(clusters, f, indent=4)

if __name__ == "__main__":
    classify_templates("tools/piece_templates")
