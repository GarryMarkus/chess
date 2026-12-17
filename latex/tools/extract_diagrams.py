import cv2
import numpy as np
import os
import glob
import json
import fitz

def extract_boards_from_pdf(pdf_path, output_dir):
    doc = fitz.open(pdf_path)
    os.makedirs(output_dir, exist_ok=True)
    board_images = []
    
    # Process pages 8 to 14 (0-indexed, so 9 to 15 in book)
    for page_num in range(8, 15):
        page = doc[page_num]
        pix = page.get_pixmap(dpi=300)
        img_path = f"{output_dir}/page_{page_num}.png"
        pix.save(img_path)
        
        img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
        _, thresh = cv2.threshold(img, 200, 255, cv2.THRESH_BINARY_INV)
        contours, _ = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
        
        boards = []
        for cnt in contours:
            x, y, w, h = cv2.boundingRect(cnt)
            if w > 400 and h > 400 and 0.95 < w/h < 1.05:
                boards.append((x, y, w, h))
        
        # Filter nested/duplicates
        filtered = []
        for b in boards:
            dup = False
            for fb in filtered:
                # If centers are close, it's a duplicate
                if abs(b[0] + b[2]/2 - (fb[0] + fb[2]/2)) < 50 and abs(b[1] + b[3]/2 - (fb[1] + fb[3]/2)) < 50:
                    # Keep the larger one
                    if b[2]*b[3] > fb[2]*fb[3]:
                        filtered.remove(fb)
                        filtered.append(b)
                    dup = True
                    break
            if not dup:
                filtered.append(b)
                
        filtered.sort(key=lambda b: b[1])
        
        color_img = cv2.imread(img_path)
        for i, (x, y, w, h) in enumerate(filtered):
            board_crop = color_img[y:y+h, x:x+w]
            board_name = f"page_{page_num}_board_{i}"
            board_path = f"{output_dir}/{board_name}.png"
            cv2.imwrite(board_path, board_crop)
            board_images.append(board_path)
            
    return board_images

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
    
    for sq in squares:
        img = cv2.imread(sq["path"], cv2.IMREAD_GRAYSCALE)
        
        best_match_score = -1
        best_cluster_idx = -1
        
        for i, cluster in enumerate(clusters):
            template_img = cv2.imread(cluster["template_path"], cv2.IMREAD_GRAYSCALE)
            res = cv2.matchTemplate(img, template_img, cv2.TM_CCOEFF_NORMED)
            score = np.max(res)
            if score > best_match_score:
                best_match_score = score
                best_cluster_idx = i
                
        # If very similar to an existing cluster, add to it
        if best_match_score > 0.85:
            clusters[best_cluster_idx]["squares"].append(sq)
        else:
            # Create new cluster
            cluster_idx = len(clusters)
            template_path = f"{templates_dir}/template_{cluster_idx}.png"
            cv2.imwrite(template_path, img)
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
    pdf = "sources/Build up your Chess with Artur Yusupov Volume I The Fundamentals (Artur Yusupov).pdf"
    print("Extracting boards...")
    boards = extract_boards_from_pdf(pdf, "tools/boards")
    print(f"Extracted {len(boards)} boards.")
    
    print("Extracting squares...")
    squares = extract_squares(boards, "tools/squares")
    print(f"Extracted {len(squares)} squares.")
    
    print("Clustering squares...")
    cluster_squares(squares, "tools/piece_templates")
    print("Done.")
