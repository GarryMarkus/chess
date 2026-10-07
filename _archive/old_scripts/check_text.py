import pymupdf
pdf_path = 'sources/Build up your Chess with Artur Yusupov Volume I The Fundamentals (Artur Yusupov).pdf'
doc = pymupdf.open(pdf_path)
for i in range(15, 30):
    text = doc[i].get_text('text')
    if text.strip():
        print(f'Page {i} has text: {text[:100]}')
        break
else:
    print('No text found in pages 15-29')
