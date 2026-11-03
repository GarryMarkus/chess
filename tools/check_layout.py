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
            if "Contents" in text or "Table of Contents" in text: continue

            # Check for orphaned under-filled pages in theory sections
            if fill_ratio < 0.58:
                if "Solutions" not in text and "Lichess" not in text and "Exercises" not in text:
                    print(f"ERROR: Page {i+1} is under-filled (Fill ratio: {fill_ratio:.2f} < 0.58). Theory pages must be balanced across 2 or 3 diagrams.")
                    passed = False

            # 3. Detect extreme vertical gap stretching on theory intro pages
            # Exclude cover, TOC, exercises, and pages with tables/quotes
            if i == 2 and "Exercises" not in text and "Table" not in text:
                raw_blocks = page.get_text("blocks")
                # Collect all text blocks on the page before diagrams (y < 320)
                intro_blocks = [b for b in raw_blocks if b[1] < 320 and b[4].strip()]
                intro_blocks.sort(key=lambda b: b[1])
                # Check gaps between body paragraphs/items (skip the gap directly after main chapter title)
                for idx in range(len(intro_blocks) - 1):
                    b1, b2 = intro_blocks[idx], intro_blocks[idx+1]
                    if "Chapter" in b1[4]: continue
                    # Check vertical distance if b2 is below b1
                    if b2[1] > b1[3]:
                        gap = b2[1] - b1[3]
                        # Normal paragraph gap is 8-15pt. Gaps > 45pt indicate severe stretching.
                        if gap > 45.0:
                            b1_txt = b1[4].strip().replace('\n', ' ')[:30]
                            b2_txt = b2[4].strip().replace('\n', ' ')[:30]
                            print(f"ERROR: Page {i+1} exhibits severe vertical gap stretching ({gap:.1f}pt > 45pt) between '{b1_txt}' and '{b2_txt}'.")
                            passed = False
                    
    except Exception as e:
        print(f"Error reading PDF: {e}")
        passed = False
                
    if passed:
        print("\nRESULT: PASS")
    else:
        print("\nRESULT: FAIL")
    return passed

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python check_layout.py <pdf_path> <log_path>")
        sys.exit(1)
    ok = check_layout(sys.argv[1], sys.argv[2])
    sys.exit(0 if ok else 1)
