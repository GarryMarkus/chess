import os
import pymupdf

gdir = "chapters/giannatos_workbook"
for c in sorted(os.listdir(gdir)):
    pdir = os.path.join(gdir, c)
    if not os.path.isdir(pdir): continue
    pdfs = [f for f in os.listdir(pdir) if f.endswith(".pdf") and not f.endswith("_grayscale.pdf")]
    if not pdfs: continue
    doc = pymupdf.open(os.path.join(pdir, pdfs[0]))
    for pno in range(1, len(doc)+1):
        p = doc[pno-1]
        imgs = [round(p.get_image_rects(im[0])[0].width, 1) for im in p.get_images() if p.get_image_rects(im[0])]
        blocks = [b for b in p.get_text("blocks") if b[1] < 790]
        bottom_y = max((b[3] for b in blocks), default=0)
        fill = bottom_y / p.rect.height
        txt = p.get_text().strip().replace("\n", " ")
        if fill < 0.60 and pno > 2:
            print(f"{c} P{pno}: {len(imgs)} imgs | fill={fill:.2f} ({bottom_y:.1f}pt) | {txt[:50]}")
