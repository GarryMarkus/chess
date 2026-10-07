import fitz

pdf_path = "sources/Build up your Chess with Artur Yusupov Volume I The Fundamentals (Artur Yusupov).pdf"
doc = fitz.open(pdf_path)
page = doc[8] # 0-indexed, so this is page 9

# Check for text (A)
text_dict = page.get_text("rawdict")
fonts_used = set()
for block in text_dict.get("blocks", []):
    if block.get("type") == 0: # text block
        for line in block.get("lines", []):
            for span in line.get("spans", []):
                fonts_used.add(span["font"])

# Check for drawings (B)
drawings = page.get_drawings()

# Check for images (C)
images = page.get_images(full=True)

print("Fonts found:", fonts_used)
print("Number of vector drawing paths:", len(drawings))
print("Number of raster images:", len(images))
