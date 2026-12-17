import os
import pymupdf

cdir = 'chapters/chernev_logical_chess'
for c in sorted(os.listdir(cdir)):
    pdir = os.path.join(cdir, c)
    if not os.path.isdir(pdir):
        continue
    pdfs = [f for f in os.listdir(pdir) if f.endswith('.pdf') and not f.endswith('_grayscale.pdf')]
    if not pdfs:
        continue
    doc = pymupdf.open(os.path.join(pdir, pdfs[0]))
    print(f"\n=== {c}: {len(doc)} pages ===")
    for pno in range(1, len(doc) + 1):
        page = doc[pno - 1]
        text = page.get_text().strip()
        blocks = page.get_text("dict")["blocks"]
        # compute actual text/image bounds
        rects = [b["bbox"] for b in blocks if "bbox" in b]
        bottom_y = max((r[3] for r in rects), default=0)
        top_y = min((r[1] for r in rects), default=0)
        actual_height = bottom_y - top_y
        page_height = page.rect.height
        coverage = actual_height / (page_height - 100) # minus margins
        imgs = page.get_images()
        lines = [l for l in text.split('\n') if l.strip()]
        first = lines[0] if lines else ""
        last = lines[-1] if lines else ""
        print(f"  P{pno}: span={actual_height:.1f}pt ({coverage:.2f}), {len(imgs)} imgs, top='{first[:35]}' btm='{last[:35]}'")
