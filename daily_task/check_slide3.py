#!/usr/bin/env python3
import zipfile, re, sys
sys.stdout.reconfigure(encoding='utf-8')
f = r'C:\Users\wangzengzeng\Desktop\in.pptx'
with zipfile.ZipFile(f) as z:
    # Read slide 3 XML
    s3 = z.read('ppt/slides/slide3.xml').decode('utf-8')
    # Find all shape types and positions
    sp_tree = re.findall(r'<p:sp>(.*?)</p:sp>', s3, re.DOTALL)
    print(f'Shapes in slide 3: {len(sp_tree)}')
    for i, sp in enumerate(sp_tree):
        # Get shape name
        name = re.search(r'<p:nvSpPr><p:nvPr><p:ph type="([^"]+)"', sp)
        if not name:
            name = re.search(r'<p:cNvPr name="([^"]+)"', sp)
            name = name.group(1) if name else 'shape'
        # Get text content
        texts = re.findall(r'<a:t>([^<]+)</a:t>', sp)
        text_content = ' | '.join(t[:30] for t in texts if t.strip())
        # Get position
        off = re.search(r'<a:off x="(\d+)" y="(\d+)"', sp)
        ext = re.search(r'<a:ext cx="(\d+)" cy="(\d+)"', sp)
        if off and ext:
            x = int(off.group(1))/914400
            y = int(off.group(2))/914400
            w = int(ext.group(1))/914400
            h = int(ext.group(2))/914400
            print(f'  {i+1}. [{name}] at ({x:.2f},{y:.2f}) size ({w:.2f}x{h:.2f})')
            if text_content:
                print(f'      Text: {text_content[:60]}')
        else:
            print(f'  {i+1}. [{name}]: {text_content[:40]}')

    # Also check for images/pictures
    pic_tree = re.findall(r'<p:pic>(.*?)</p:pic>', s3, re.DOTALL)
    print(f'Pictures in slide 3: {len(pic_tree)}')
    for i, pic in enumerate(pic_tree):
        name = re.search(r'<p:cNvPr name="([^"]+)"', pic)
        name = name.group(1) if name else 'pic'
        print(f'  {i+1}. Picture: {name}')
        # Check for blip (image reference)
        blip = re.search(r'<a:blip r:embed="([^"]+)"', pic)
        if blip:
            print(f'     Blip: {blip.group(1)}')
