import pymupdf

def audit(pdf_path):
    print(f"=== AUDIT: {pdf_path} ===")
    doc = pymupdf.open(pdf_path)
    print(f"Total pages: {len(doc)}")
    for i, page in enumerate(doc):
        lines = [l.strip() for l in page.get_text().splitlines() if l.strip()]
        first_line = lines[0] if lines else "EMPTY"
        last_line = lines[-1] if lines else "EMPTY"
        print(f"Page {i+1:2d} ({len(lines):2d} lines): First='{first_line[:40]}' | Last='{last_line[:50]}'")

if __name__ == "__main__":
    audit("chapters/yusupov_fundamentals_1/Chapter02_Mating_motifs_2/Chapter02_Mating_motifs_2.pdf")
    audit("chapters/yusupov_fundamentals_1/Chapter02_Mating_motifs_2/Chapter02_Mating_motifs_2_grayscale.pdf")
