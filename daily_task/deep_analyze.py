#!/usr/bin/env python3
import zipfile, re, sys, os
sys.stdout.reconfigure(encoding='utf-8')

# Find in.pptx
desk = r'C:\Users\wangzengzeng\Desktop'
in_pptx = None
for f in os.listdir(desk):
    if 'in' in f.lower() and f.endswith('.pptx'):
        in_pptx = os.path.join(desk, f)
        print(f'Found: {f}')
        break

if in_pptx is None:
    # Try to find by size (237KB)
    for f in os.listdir(desk):
        if f.endswith('.pptx') and os.path.getsize(os.path.join(desk, f)) > 230000:
            in_pptx = os.path.join(desk, f)
            print(f'Found by size: {f}')
            break

print(f'File: {in_pptx}')

with zipfile.ZipFile(in_pptx) as z:
    # Presentation size
    pres = z.read('ppt/presentation.xml').decode('utf-8')
    w = re.search(r'<p:sldSz cx="(\d+)"', pres)
    h = re.search(r'<p:sldSz cy="(\d+)"', pres)
    print(f'Slide size: {int(w.group(1))/914400:.2f} x {int(h.group(1))/914400:.2f} inches' if w and h else '')
    
    # Analyze each key slide
    for slide_num in [1, 2, 3, 5, 7, 9]:
        name = f'ppt/slides/slide{slide_num}.xml'
        if name not in z.namelist():
            print(f'Slide {slide_num} not found')
            continue
        content = z.read(name).decode('utf-8')
        shapes = re.findall(r'<p:sp>(.*?)</p:sp>', content, re.DOTALL)
        print(f'\n=== Slide {slide_num} ({len(shapes)} shapes) ===')
        for i, sh in enumerate(shapes):
            off = re.search(r'<a:off x="(\d+)" y="(\d+)"', sh)
            ext = re.search(r'<a:ext cx="(\d+)" cy="(\d+)"', sh)
            texts = re.findall(r'<a:t>([^<]+)</a:t>', sh)
            fills = re.findall(r'<a:srgbClr val="([A-Fa-f0-9]{6})"', sh)
            if off and ext:
                x = round(int(off.group(1))/914400, 2)
                y = round(int(off.group(2))/914400, 2)
                w2 = round(int(ext.group(1))/914400, 2)
                h2 = round(int(ext.group(2))/914400, 2)
                text = ' | '.join(t[:20] for t in texts if t.strip())[:50]
                fill = fills[0].upper() if fills else 'NONE'
                print(f'  S{i}: x={x:5.2f} y={y:5.2f} w={w2:5.2f} h={h2:5.2f} #{fill} "{text}"')
    
    # Check media
    media = [n for n in z.namelist() if 'media' in n]
    print(f'\nMedia: {media}')
    
    # Check slide backgrounds
    slide1_bg = z.read('ppt/slides/slide1.xml').decode('utf-8')
    bg_fills = re.findall(r'<a:srgbClr val="([A-Fa-f0-9]{6})"', slide1_bg)
    print(f'\nSlide 1 colors: {bg_fills}')
