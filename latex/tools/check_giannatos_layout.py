import os
import pymupdf

gdir = 'chapters/giannatos_workbook'
for c in sorted(os.listdir(gdir)):
    pdir = os.path.join(gdir, c)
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
        imgs = page.get_images()
        img_sizes = []
        for img in imgs:
            r = page.get_image_rects(img[0])
            if r:
                w = round(r[0].width, 1)
                if w > 50:
                    img_sizes.append(w)
        
        # calculate bounding box of content
        blocks = page.get_text("dict")["blocks"]
        rects = [b["bbox"] for b in blocks if "bbox" in b]
        bottom_y = max((r[3] for r in rects), default=0)
        top_y = min((r[1] for r in rects), default=0)
        span = bottom_y - top_y
        first = text.split('\n')[0] if text else ""
        print(f"  P{pno}: {len(img_sizes)} imgs {img_sizes[:3]} | span={span:.1f}pt | top='{first[:35]}'")
