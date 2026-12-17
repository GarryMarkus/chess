import cv2
import numpy as np
import os
import glob
import json

def cluster_squares(squares_dir, templates_dir):
    os.makedirs(templates_dir, exist_ok=True)
    clusters = []
    template_imgs = []
    
    # Load all squares
    squares = []
    for file in glob.glob(f"{squares_dir}/*.png"):
        filename = os.path.basename(file)
        # Format: page_9_board_0_r0_c0.png
        parts = filename.replace('.png', '').split('_')
        board_name = "_".join(parts[:3])
        r = int(parts[3][1:])
        c = int(parts[4][1:])
        
        img = cv2.imread(file, cv2.IMREAD_GRAYSCALE)
        squares.append({
            "path": file,
            "board": board_name,
            "row": r,
            "col": c,
            "img": img
        })
        
    for i, sq in enumerate(squares):
        img = sq["img"]
        
        best_match_score = float('inf')
        best_cluster_idx = -1
        
        for j, template_img in enumerate(template_imgs):
            # MSE
            err = np.sum((img.astype("float") - template_img.astype("float")) ** 2) / float(img.shape[0] * img.shape[1])
            if err < best_match_score:
                best_match_score = err
                best_cluster_idx = j
                
        # MSE threshold for similarity (0-255 scale squared).
        # Say, average pixel difference < 15. So MSE < 225.
        if best_match_score < 300:
            clusters[best_cluster_idx]["squares"].append({
                "board": sq["board"],
                "row": sq["row"],
                "col": sq["col"]
            })
        else:
            cluster_idx = len(clusters)
            template_path = f"{templates_dir}/template_{cluster_idx}.png"
            cv2.imwrite(template_path, img)
            template_imgs.append(img)
            
            clusters.append({
                "id": cluster_idx,
                "template_path": template_path,
                "squares": [{
                    "board": sq["board"],
                    "row": sq["row"],
                    "col": sq["col"]
                }],
                "label": None
            })
            
    print(f"Found {len(clusters)} unique piece/square templates using MSE.")
    
    # Save cluster info
    with open(f"{templates_dir}/clusters.json", "w") as f:
        json.dump(clusters, f, indent=4)
        
    return clusters

if __name__ == "__main__":
    cluster_squares("tools/squares", "tools/piece_templates")
