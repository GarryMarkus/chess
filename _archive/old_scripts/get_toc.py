import pymupdf

pdf_path = 'sources/Build up your Chess with Artur Yusupov Volume I The Fundamentals (Artur Yusupov).pdf'
doc = pymupdf.open(pdf_path)

print('Total pages:', doc.page_count)
toc = doc.get_toc()
for item in toc:
    print(item)
