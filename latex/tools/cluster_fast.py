import cv2
import numpy as np
import os
import glob
import json

def extract_squares(board_images, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    squares = []
    
    for board_path in board_images:
        img = cv2.imread(board_path)
        h, w = img.shape[:2]
        sq_h, sq_w = h / 8.0, w / 8.0
        
        board_name = os.path.basename(board_path).replace('.png', '')
        
        for row in range(8):
            for col in range(8):
                y1, y2 = int(row * sq_h), int((row + 1) * sq_h)
                x1, x2 = int(col * sq_w), int((col + 1) * sq_w)
                sq_img = img[y1:y2, x1:x2]
                
                # Resize slightly to standard size to handle minor rounding differences
                sq_img = cv2.resize(sq_img, (70, 70))
                
                sq_name = f"{board_name}_r{row}_c{col}.png"
                sq_path = f"{output_dir}/{sq_name}"
                cv2.imwrite(sq_path, sq_img)
                squares.append({
                    "path": sq_path,
                    "board": board_name,
                    "row": row,
                    "col": col
                })
                
    return squares

def cluster_squares(squares, templates_dir):
    os.makedirs(templates_dir, exist_ok=True)
    clusters = []
    
    # Preload template images to avoid disk I/O
    template_imgs = []
    
    for i, sq in enumerate(squares):
        if i % 100 == 0:
            print(f"Processed {i}/{len(squares)} squares...")
            
        img = cv2.imread(sq["path"], cv2.IMREAD_GRAYSCALE)
        
        best_match_score = -1
        best_cluster_idx = -1
        
        for j, template_img in enumerate(template_imgs):
            res = cv2.matchTemplate(img, template_img, cv2.TM_CCOEFF_NORMED)
            score = np.max(res)
            if score > best_match_score:
                best_match_score = score
                best_cluster_idx = j
                
        # If very similar to an existing cluster, add to it
        if best_match_score > 0.85:
            clusters[best_cluster_idx]["squares"].append(sq)
        else:
            # Create new cluster
            cluster_idx = len(clusters)
            template_path = f"{templates_dir}/template_{cluster_idx}.png"
            cv2.imwrite(template_path, img)
            template_imgs.append(img)
            
            clusters.append({
                "id": cluster_idx,
                "template_path": template_path,
                "squares": [sq],
                "label": None  # To be manually labeled
            })
            
    print(f"Found {len(clusters)} unique piece/square templates.")
    
    # Save cluster info
    with open(f"{templates_dir}/clusters.json", "w") as f:
        json.dump(clusters, f, indent=4)
        
    return clusters

if __name__ == "__main__":
    # We already extracted boards. Just load them.
    boards = glob.glob("tools/boards/*.png")
    boards.sort()
    
    print("Extracting squares...")
    squares = extract_squares(boards, "tools/squares")
    print(f"Extracted {len(squares)} squares.")
    
    print("Clustering squares...")
    cluster_squares(squares, "tools/piece_templates")
    print("Done.")
