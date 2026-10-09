import sys
import re
import pymupdf

def check_layout(pdf_path, log_path):
    print(f"--- Layout Check for {pdf_path} ---")
    passed = True
    
    # 1. Parse log file for overfull/underfull boxes
    overfull = 0
    underfull = 0
    with open(log_path, 'r', encoding='utf-8', errors='ignore') as f:
        for line in f:
            if "Overfull" in line:
                overfull += 1
                print(f"WARNING: {line.strip()}")
                passed = False
            elif "Underfull" in line:
                underfull += 1
                # Only fail on extremely bad underfull vboxes (badness 10000)
                # or if it's an underfull hbox.
                if "badness 10000" in line or "\\hbox" in line:
                    print(f"ERROR: {line.strip()}")
                    passed = False
                else:
                    print(f"WARNING (ignored): {line.strip()}")
    
    if overfull == 0 and underfull == 0:
        print("PASS: No overfull or underfull boxes.")
        
    # 2. Parse PDF for page fill and other issues
    try:
        doc = pymupdf.open(pdf_path)
        for i, page in enumerate(doc):
            if i == 0: continue # Exclude cover page
            
            rect = page.rect
            blocks = page.get_text("dict")["blocks"]
            if not blocks: continue
                
            bottom_y = max((b["bbox"][3] for b in blocks if "bbox" in b), default=0)
            fill_ratio = bottom_y / rect.height
            
            text = page.get_text()
            if fill_ratio < 0.6:
                if "Solutions" not in text and "Lichess" not in text and "Exercises" not in text:
                    print(f"WARNING: Page {i+1} is under-filled (Fill ratio: {fill_ratio:.2f})")
                    
    except Exception as e:
        print(f"Error reading PDF: {e}")
        passed = False
                
    if passed:
        print("\nRESULT: PASS")
        sys.exit(0)
    else:
        print("\nRESULT: FAIL")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python check_layout.py <pdf_path> <log_path>")
        sys.exit(1)
    check_layout(sys.argv[1], sys.argv[2])
