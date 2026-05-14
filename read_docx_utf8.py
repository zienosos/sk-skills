import zipfile
import xml.etree.ElementTree as ET
import sys

def extract_text_from_docx(docx_path):
    """Extract text from docx by reading the XML directly"""
    with zipfile.ZipFile(docx_path, 'r') as z:
        xml_content = z.read('word/document.xml')
    
    # Parse XML
    tree = ET.fromstring(xml_content)
    
    # Namespace
    ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
    
    # Extract all text
    texts = []
    for elem in tree.iter():
        if elem.text and elem.text.strip():
            texts.append(elem.text.strip())
    
    return ' '.join(texts)

files = [
    'C:/Users/wangzengzeng/.openclaw/media/outbound/eea4e520-6aed-49ce-8520-2208c7aeebe6.docx',
    'C:/Users/wangzengzeng/.openclaw/media/outbound/0da5515d-8a8f-4724-b67c-798a84008e09.docx'
]

for f in files:
    fname = f.split('/')[-1]
    output_fname = fname.replace('.docx', '.txt')
    try:
        text = extract_text_from_docx(f)
        with open(f'C:/Users/wangzengzeng/.openclaw/workspace-vipthink/{output_fname}', 'w', encoding='utf-8') as out:
            out.write(text)
        print(f'Saved to {output_fname}')
    except Exception as e:
        print(f'Error: {e}')
