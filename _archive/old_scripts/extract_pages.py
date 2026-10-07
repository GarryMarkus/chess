import fitz
doc = fitz.open('sources/Build up your Chess with Artur Yusupov Volume I The Fundamentals (Artur Yusupov).pdf')
for i in range(7, 16): # Pages 8 to 16
    page = doc[i]
    pix = page.get_pixmap(dpi=150)
    pix.save(f'page_{i+1}.png')
print('Extracted pages 8 to 16 as images.')
