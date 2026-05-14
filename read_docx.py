from docx import Document
import sys

files = [
    'C:/Users/wangzengzeng/.openclaw/media/outbound/eea4e520-6aed-49ce-8520-2208c7aeebe6.docx',
    'C:/Users/wangzengzeng/.openclaw/media/outbound/0da5515d-8a8f-4724-b67c-798a84008e09.docx'
]

for f in files:
    fname = f.split('/')[-1]
    print(f'=== {fname} ===')
    try:
        doc = Document(f)
        for para in doc.paragraphs:
            if para.text.strip():
                print(para.text)
        print()
    except Exception as e:
        print(f'Error: {e}')
    print()
