import pymupdf
import sys

def analyze(pdf_path):
    print(f"\nAnalyzing {pdf_path}")
    doc = pymupdf.open(pdf_path)
    
    for i, page in enumerate(doc):
        if i > 5: break
        print(f"Page {i+1} size: {page.rect.width} x {page.rect.height} pt")
        
        blocks = page.get_text("dict")["blocks"]
        fonts = {}
        for b in blocks:
            if "lines" in b:
                for l in b["lines"]:
                    for s in l["spans"]:
                        font_id = f"{s['font']} {s['size']:.1f}pt"
                        if font_id not in fonts:
                            fonts[font_id] = s['text']
        print(f"Page {i+1} fonts:")
        for k, v in fonts.items():
            print(f"  {k} : '{v[:30]}'")

analyze("chapters/Chapter01_Mating_motifs/Chapter01_Mating_motifs.pdf")
analyze("chapters/Chapter02_Mating_motifs_2/Chapter02_Mating_motifs_2.pdf")
