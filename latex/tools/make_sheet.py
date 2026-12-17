import cv2
import numpy as np
import os
import glob
import json

def create_contact_sheet():
    templates_dir = "tools/piece_templates"
    with open(f"{templates_dir}/clusters.json", "r") as f:
        clusters = json.load(f)
        
    # Sort clusters by number of squares (most frequent first)
    clusters.sort(key=lambda c: len(c["squares"]), reverse=True)
    
    # 249 templates. Let's make a grid of 15 x 17
    cols = 15
    rows = int(np.ceil(len(clusters) / cols))
    
    cell_size = 90
    img_h = rows * cell_size
    img_w = cols * cell_size
    
    # White background
    sheet = np.ones((img_h, img_w, 3), dtype=np.uint8) * 255
    
    for idx, c in enumerate(clusters):
        t_path = c["template_path"]
        if not os.path.exists(t_path): continue
        t_img = cv2.imread(t_path)
        if t_img is None: continue
        t_img = cv2.resize(t_img, (70, 70))
        
        row = idx // cols
        col = idx % cols
        
        y = row * cell_size
        x = col * cell_size
        
        # Paste template in center of cell
        sheet[y+10:y+80, x+10:x+80] = t_img
        
        # Draw ID text at top left of cell
        # Red text
        cv2.putText(sheet, str(c["id"]), (x+2, y+12), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 0, 255), 1)
        
        # Draw count at bottom right
        count = len(c["squares"])
        cv2.putText(sheet, f"n={count}", (x+50, y+85), cv2.FONT_HERSHEY_SIMPLEX, 0.3, (255, 0, 0), 1)
        
    cv2.imwrite(f"{templates_dir}/contact_sheet.png", sheet)
    print(f"Created contact sheet with {len(clusters)} templates.")

if __name__ == "__main__":
    create_contact_sheet()
