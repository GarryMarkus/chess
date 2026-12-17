import json
import os
import pymupdf

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def audit_course(cdir, course_name):
    print("\n=======================================================")
    print(f"AUDITING COURSE: {course_name} ({cdir})")
    print("=======================================================")
    if not os.path.isdir(cdir):
        print(f"Directory not found: {cdir}")
        return

    for chap in sorted(os.listdir(cdir)):
        chap_path = os.path.join(cdir, chap)
        if not os.path.isdir(chap_path):
            continue
        pdfs = [f for f in os.listdir(chap_path) if f.endswith(".pdf") and not f.endswith("_grayscale.pdf")]
        for p in pdfs:
            pdf_path = os.path.join(chap_path, p)
            doc = pymupdf.open(pdf_path)
            print(f"\n--- {chap} / {p} ({len(doc)} pages) ---")
            for i, page in enumerate(doc):
                rect = page.rect
                blocks = page.get_text("dict")["blocks"]
                bottom_y = max((b["bbox"][3] for b in blocks if "bbox" in b), default=0)
                fill_ratio = bottom_y / rect.height

                imgs = []
                for img_info in page.get_images():
                    rects = page.get_image_rects(img_info[0])
                    for r in rects:
                        w, h = round(r.width, 1), round(r.height, 1)
                        if w > 50:
                            imgs.append((w, h))

                text = page.get_text().strip()
                first_line = text.split("\n")[0] if text else "[EMPTY]"
                last_line = text.split("\n")[-1] if text else "[EMPTY]"

                status = "OK"
                if i > 0 and fill_ratio < 0.60:
                    status = "UNDERFILLED"

                print(f"  Page {i+1:02d}: fill={fill_ratio:.2f} [{status}] | {len(imgs)} imgs {imgs} | top: {first_line[:35]} | btm: {last_line[:30]}")


if __name__ == "__main__":
    courses_file = os.path.join(REPO_ROOT, "courses.json")
    with open(courses_file, "r", encoding="utf-8") as f:
        catalog = json.load(f).get("courses", {})

    for cid, cdata in catalog.items():
        cdir = os.path.join(REPO_ROOT, cdata.get("chapters_dir", f"chapters/{cid}"))
        if os.path.isdir(cdir):
            audit_course(cdir, cid)
