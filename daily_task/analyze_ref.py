#!/usr/bin/env python3
import zipfile, re, sys
sys.stdout.reconfigure(encoding='utf-8')

f = r'C:\Users\wangzengzeng\.openclaw\media\outbound\35291d8a-38b2-48a9-87ce-464f0d5e8441.pptx'
with zipfile.ZipFile(f) as z:
    names = [n for n in z.namelist() if n.startswith('ppt/slides/slide') and n.endswith('.xml')]
    print(f'Total slides: {len(names)}')

    # Read slide 1 text
    s1 = z.read('ppt/slides/slide1.xml').decode('utf-8')
    texts = re.findall(r'<a:t>([^<]+)</a:t>', s1)
    print('S1 texts:', texts[:10])

    # Read slide 2 text
    s2 = z.read('ppt/slides/slide2.xml').decode('utf-8')
    texts2 = re.findall(r'<a:t>([^<]+)</a:t>', s2)
    print('S2 texts:', texts2[:10])

    # Read slide 3
    s3 = z.read('ppt/slides/slide3.xml').decode('utf-8')
    texts3 = re.findall(r'<a:t>([^<]+)</a:t>', s3)
    print('S3 texts:', texts3[:10])

    # Check slide 4 (section page)
    s4 = z.read('ppt/slides/slide4.xml').decode('utf-8')
    texts4 = re.findall(r'<a:t>([^<]+)</a:t>', s4)
    print('S4 texts:', texts4[:10])

    # Check slide dimensions from layout
    for layout_name in ['ppt/slideLayouts/slideLayout1.xml',
                         'ppt/slideLayouts/slideLayout2.xml']:
        try:
            lay = z.read(layout_name).decode('utf-8')
            w = re.search(r'<p:sldSz cx=\"(\d+)\"', lay)
            h = re.search(r'<p:sldSz cy=\"(\d+)\"', lay)
            if w and h:
                print(f'{layout_name}: {int(w.group(1))/914400:.2f} x {int(h.group(1))/914400:.2f} inches')
        except:
            pass

    # Count slides by checking how many slide XMLs exist
    slide_files = sorted([n for n in z.namelist() if re.match(r'ppt/slides/slide\d+\.xml', n)])
    print(f'Slide files count: {len(slide_files)}')
    print('Last 5:', [re.search(r'slide(\d+)', n).group(1) for n in slide_files[-5:]])
