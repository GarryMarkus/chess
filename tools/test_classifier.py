from PIL import Image
import os, glob

BG_LIGHT = (218, 249, 241)
BG_DARK = (80, 122, 121)

def get_mask(img):
    r0, g0, b0 = img.getpixel((10, 10))
    is_dark = (abs(r0 - BG_DARK[0]) + abs(g0 - BG_DARK[1]) + abs(b0 - BG_DARK[2])) < (abs(r0 - BG_LIGHT[0]) + abs(g0 - BG_LIGHT[1]) + abs(b0 - BG_LIGHT[2]))
    bg = BG_DARK if is_dark else BG_LIGHT
    
    w, h = img.size
    cx, cy = w // 2, h // 2
    box = img.convert('RGB').crop((cx - 45, cy - 45, cx + 45, cy + 45))
    bw, bh = box.size
    mask = []
    lums = []
    for y in range(bh):
        for x in range(bw):
            r, g, b = box.getpixel((x, y))
            dist = abs(r - bg[0]) + abs(g - bg[1]) + abs(b - bg[2])
            if dist > 35:
                mask.append(1)
                lums.append(int(0.299*r + 0.587*g + 0.114*b))
            else:
                mask.append(0)
    avg_lum = (sum(lums) / len(lums)) if lums else 128
    return mask, avg_lum

templates = {}
for p in sorted(glob.glob('tools/pieces_cb/*.png')):
    name = os.path.splitext(os.path.basename(p))[0]
    img = Image.open(p)
    mask, lum = get_mask(img)
    templates[name] = (mask, lum, name[0]) # name[0] is 'w' or 'b'

def classify(sq_img):
    sq_mask, sq_lum = get_mask(sq_img)
    if sum(sq_mask) < 800:
        return None, 1.0 # Empty square
    
    best_name = None
    best_dist = float('inf')
    for tname, (tmask, tlum, tcolor) in templates.items():
        # Match mask distance
        diff = sum(1 for m1, m2 in zip(sq_mask, tmask) if m1 != m2) / len(sq_mask)
        # Check piece color match (White pieces have much higher luminance in center fill)
        lum_diff = abs(sq_lum - tlum) / 255.0
        total_score = diff + 0.3 * lum_diff
        if total_score < best_dist:
            best_dist = total_score
            best_name = tname
    return best_name, best_dist

# Test classifying all occupied squares in diagrams 1, 2, 3, 4, 5
img_dir = 'chapters/basic_endings/Basic_Endings_For_Beginners/build/source_images'
for i in range(1, 6):
    img = Image.open(os.path.join(img_dir, f'diagram_{i}.png'))
    w, h = img.size
    sq_w = (w - 4) / 8.0
    sq_h = (h - 4) / 8.0
    print(f'=== Diagram {i} ===')
    for r in range(8):
        for c in range(8):
            x0 = int(round(2 + c * sq_w))
            y0 = int(round(2 + r * sq_h))
            x1 = int(round(2 + (c + 1) * sq_w))
            y1 = int(round(2 + (r + 1) * sq_h))
            crop = img.crop((x0, y0, x1, y1))
            pname, dist = classify(crop)
            if pname:
                sq_name = f"{chr(ord('a') + c)}{8 - r}"
                print(f'  {sq_name}: {pname} (score={dist:.3f})')
