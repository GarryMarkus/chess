import pymupdf

pdf_path = 'sources/Build up your Chess with Artur Yusupov Volume I The Fundamentals (Artur Yusupov).pdf'
doc = pymupdf.open(pdf_path)

for i in range(20):
    text = doc[i].get_text('text')
    if 'Mating motif' in text or 'Mating Motif' in text or 'mating motif' in text.lower():
        print(f'Found in page {i}')
        print(text[:200])
        print('-'*20)
