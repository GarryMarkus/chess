import pymupdf

pdf_path = 'sources/Build up your Chess with Artur Yusupov Volume I The Fundamentals (Artur Yusupov).pdf'
doc = pymupdf.open(pdf_path)
with open('first_pages.txt', 'w', encoding='utf-8') as f:
    for i in range(15):
        f.write(f'--- PAGE {i} ---\n')
        f.write(doc[i].get_text('text'))
