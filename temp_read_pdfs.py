import PyPDF2, sys
sys.stdout.reconfigure(encoding='utf-8')

files = [
    'C:/Users/wangzengzeng/.openclaw/media/outbound/747acb1c-76be-450b-8670-0f5d5770f55b.pdf',
    'C:/Users/wangzengzeng/.openclaw/media/outbound/5611fc32-a662-4d0e-990d-c39709bacf3f.pdf'
]

for fname in files:
    print('=== ' + fname.split('/')[-1] + ' ===')
    try:
        with open(fname, 'rb') as f:
            reader = PyPDF2.PdfReader(f)
            print('Pages: ' + str(len(reader.pages)))
            text = ''
            for page in reader.pages:
                text += page.extract_text() or ''
            print(text)
    except Exception as e:
        print('Error: ' + str(e))
    print('\n' + '='*50 + '\n')
