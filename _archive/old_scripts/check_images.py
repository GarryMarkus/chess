import pymupdf

pdf_path = 'sources/Build up your Chess with Artur Yusupov Volume I The Fundamentals (Artur Yusupov).pdf'
doc = pymupdf.open(pdf_path)
page = doc[5]
print('Images in page 5:', len(page.get_images()))
