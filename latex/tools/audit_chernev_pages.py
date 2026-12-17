import os
import pymupdf

cdir = 'chapters/chernev_logical_chess'
for chap in sorted(os.listdir(cdir)):
    chap_path = os.path.join(cdir, chap)
    if not os.path.isdir(chap_path):
        continue
    for p in os.listdir(chap_path):
        if p.endswith('.pdf') and not p.endswith('_grayscale.pdf'):
            doc = pymupdf.open(os.path.join(chap_path, p))
            print(f"\n=======================================================")
            print(f"{p} ({len(doc)} pages)")
            print(f"=======================================================")
            for i, page in enumerate(doc):
                text = page.get_text()
                lines = [l.strip() for l in text.split('\n') if l.strip()]
                blocks = page.get_text('dict')['blocks']
                bottom_y = max((b['bbox'][3] for b in blocks if 'bbox' in b), default=0)
                fill = bottom_y / page.rect.height
                
                # Check diagrams
                imgs = []
                for img_info in page.get_images():
                    rects = page.get_image_rects(img_info[0])
                    for r in rects:
                        w = round(r.width, 1)
                        if w > 50:
                            imgs.append(w)
                
                first = lines[0] if lines else ""
                last = lines[-1] if lines else ""
                print(f"  Page {i+1}: fill={fill:.2f} | imgs={imgs} | text_lines={len(lines)} | top: '{first[:40]}' | btm: '{last[:40]}'")
