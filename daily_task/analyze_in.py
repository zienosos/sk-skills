#!/usr/bin/env python3
import zipfile, re, sys, os
sys.stdout.reconfigure(encoding='utf-8')
f = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度彙報.pptx'
with zipfile.ZipFile(f) as z:
    pres = z.read('ppt/presentation.xml').decode('utf-8')
    w = re.search(r'<p:sldSz cx="(\d+)"', pres)
    h = re.search(r'<p:sldSz cy="(\d+)"', pres)
    if w and h:
        print(f'Slide size: {int(w.group(1))/914400:.2f} x {int(h.group(1))/914400:.2f} inches')
    
    slides = [n for n in z.namelist() if re.match(r'ppt/slides/slide\d+\.xml$', n)]
    print(f'Total slides: {len(slides)}')
    
    # Check slide 1 structure
    s1 = z.read('ppt/slides/slide1.xml').decode('utf-8')
    shapes = re.findall(r'<p:sp>(.*?)</p:sp>', s1, re.DOTALL)
    print(f'\nSlide 1 ({len(shapes)} shapes):')
    for i, sh in enumerate(shapes):
        off = re.search(r'<a:off x="(\d+)" y="(\d+)"', sh)
        ext = re.search(r'<a:ext cx="(\d+)" cy="(\d+)"', sh)
        texts = re.findall(r'<a:t>([^<]+)</a:t>', sh)
        fills = re.findall(r'<a:srgbClr val="([A-F0-9]{6})"', sh)
        if off and ext:
            x = int(off.group(1))/914400
            y = int(off.group(2))/914400
            w2 = int(ext.group(1))/914400
            h2 = int(ext.group(2))/914400
            text = ' | '.join(t[:25] for t in texts if t.strip())[:60]
            color = fills[0] if fills else 'none'
            print(f'  S{i}: x={x:.2f} y={y:.2f} w={w2:.2f} h={h2:.2f} fill=#{color} "{text}"')
    
    # Check slide 3 (about) 
    s3 = z.read('ppt/slides/slide3.xml').decode('utf-8')
    shapes3 = re.findall(r'<p:sp>(.*?)</p:sp>', s3, re.DOTALL)
    print(f'\nSlide 3 ({len(shapes3)} shapes):')
    for i, sh in enumerate(shapes3):
        off = re.search(r'<a:off x="(\d+)" y="(\d+)"', sh)
        ext = re.search(r'<a:ext cx="(\d+)" cy="(\d+)"', sh)
        texts = re.findall(r'<a:t>([^<]+)</a:t>', sh)
        fills = re.findall(r'<a:srgbClr val="([A-F0-9]{6})"', sh)
        if off and ext:
            x = int(off.group(1))/914400
            y = int(off.group(2))/914400
            w2 = int(ext.group(1))/914400
            h2 = int(ext.group(2))/914400
            text = ' | '.join(t[:25] for t in texts if t.strip())[:60]
            color = fills[0] if fills else 'none'
            print(f'  S{i}: x={x:.2f} y={y:.2f} w={w2:.2f} h={h2:.2f} fill=#{color} "{text}"')
    
    # Check slide 5 (section)
    s5 = z.read('ppt/slides/slide5.xml').decode('utf-8')
    shapes5 = re.findall(r'<p:sp>(.*?)</p:sp>', s5, re.DOTALL)
    print(f'\nSlide 5 ({len(shapes5)} shapes):')
    for i, sh in enumerate(shapes5):
        off = re.search(r'<a:off x="(\d+)" y="(\d+)"', sh)
        ext = re.search(r'<a:ext cx="(\d+)" cy="(\d+)"', sh)
        texts = re.findall(r'<a:t>([^<]+)</a:t>', sh)
        fills = re.findall(r'<a:srgbClr val="([A-F0-9]{6})"', sh)
        if off and ext:
            x = int(off.group(1))/914400
            y = int(off.group(2))/914400
            w2 = int(ext.group(1))/914400
            h2 = int(ext.group(2))/914400
            text = ' | '.join(t[:25] for t in texts if t.strip())[:60]
            color = fills[0] if fills else 'none'
            print(f'  S{i}: x={x:.2f} y={y:.2f} w={w2:.2f} h={h2:.2f} fill=#{color} "{text}"')
    
    # Theme colors
    try:
        theme = z.read('ppt/theme/theme1.xml').decode('utf-8')
        colors = re.findall(r'<a:srgbClr val="([A-F0-9]{6})"', theme)
        print(f'\nTheme colors: {colors[:20]}')
    except:
        pass
    
    # Media
    media = [n for n in z.namelist() if 'media' in n]
    print(f'Media files: {media}')
