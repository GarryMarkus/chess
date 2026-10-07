import cv2
import numpy as np
import os
import glob
import json
import fitz

def extract_boards_and_squares(pdf_path, output_dir):
    doc = fitz.open(pdf_path)
    os.makedirs(output_dir, exist_ok=True)
    
    boards = []
    
    # Process pages 8 to 14 (0-indexed)
    for page_num in range(8, 15):
        page = doc[page_num]
        pix = page.get_pixmap(dpi=300)
        img_data = pix.tobytes("png")
        nparr = np.frombuffer(img_data, np.uint8)
        color_img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        gray_img = cv2.cvtColor(color_img, cv2.COLOR_BGR2GRAY)
        
        _, thresh = cv2.threshold(gray_img, 200, 255, cv2.THRESH_BINARY_INV)
        contours, _ = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
        
        page_boards = []
        for cnt in contours:
            x, y, w, h = cv2.boundingRect(cnt)
            if w > 400 and h > 400 and 0.95 < w/h < 1.05:
                page_boards.append((x, y, w, h))
        
        # Filter nested/duplicates
        filtered = []
        for b in page_boards:
            dup = False
            for fb in filtered:
                if abs(b[0] + b[2]/2 - (fb[0] + fb[2]/2)) < 50 and abs(b[1] + b[3]/2 - (fb[1] + fb[3]/2)) < 50:
                    if b[2]*b[3] > fb[2]*fb[3]:
                        filtered.remove(fb)
                        filtered.append(b)
                    dup = True
                    break
            if not dup:
                filtered.append(b)
                
        filtered.sort(key=lambda b: b[1])
        
        for i, (x, y, w, h) in enumerate(filtered):
            board_crop = color_img[y:y+h, x:x+w]
            boards.append({
                "page": page_num + 1, # 1-based page
                "board_idx": i,
                "image": board_crop
            })
            
    print(f"Extracted {len(boards)} boards.")
    
    squares = []
    for b in boards:
        img = b["image"]
        h, w = img.shape[:2]
        sq_h, sq_w = h / 8.0, w / 8.0
        
        board_name = f"page_{b['page']}_board_{b['board_idx']}"
        
        for row in range(8):
            for col in range(8):
                y1, y2 = int(row * sq_h), int((row + 1) * sq_h)
                x1, x2 = int(col * sq_w), int((col + 1) * sq_w)
                sq_img = img[y1:y2, x1:x2]
                sq_img = cv2.resize(sq_img, (70, 70))
                
                squares.append({
                    "board": board_name,
                    "row": row,
                    "col": col,
                    "image": cv2.cvtColor(sq_img, cv2.COLOR_BGR2GRAY)
                })
                
    print(f"Extracted {len(squares)} squares.")
    return squares

def cluster_squares(squares, templates_dir):
    os.makedirs(templates_dir, exist_ok=True)
    clusters = []
    template_imgs = []
    
    for i, sq in enumerate(squares):
        img = sq["image"]
        
        best_match_score = -1
        best_cluster_idx = -1
        
        for j, template_img in enumerate(template_imgs):
            res = cv2.matchTemplate(img, template_img, cv2.TM_CCOEFF_NORMED)
            score = np.max(res)
            if score > best_match_score:
                best_match_score = score
                best_cluster_idx = j
                
        if best_match_score > 0.85:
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
            
    print(f"Found {len(clusters)} unique piece/square templates.")
    with open(f"{templates_dir}/clusters.json", "w") as f:
        json.dump(clusters, f, indent=4)
        
    return clusters

if __name__ == "__main__":
    pdf = "sources/Build up your Chess with Artur Yusupov Volume I The Fundamentals (Artur Yusupov).pdf"
    squares = extract_boards_and_squares(pdf, "tools/boards")
    cluster_squares(squares, "tools/piece_templates")
