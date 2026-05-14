#!/usr/bin/env python3
import zipfile, re, sys
sys.stdout.reconfigure(encoding='utf-8')

f = r'C:\Users\wangzengzeng\.openclaw\media\outbound\35291d8a-38b2-48a9-87ce-464f0d5e8441.pptx'
with zipfile.ZipFile(f) as z:
    # Look at slide 5 (first content slide after section)
    for slide_num in [5, 6, 7, 10, 11, 12]:
        name = f'ppt/slides/slide{slide_num}.xml'
        if name not in z.namelist():
            continue
        s = z.read(name).decode('utf-8')
        texts = re.findall(r'<a:t>([^<]+)</a:t>', s)
        # Find colors used
        colors = re.findall(r'<a:srgbClr val="([^"]+)"/>', s)
        unique_colors = list(dict.fromkeys(colors))[:10]
        # Find font sizes
        font_sizes = re.findall(r'<a:sz val="([^"]+)"', s)
        unique_sizes = list(dict.fromkeys(font_sizes))[:5]
        print(f'\n=== Slide {slide_num} ===')
        print(f'Colors: {unique_colors}')
        print(f'Font sizes (hundredths of pt): {unique_sizes}')
        print(f'Texts: {texts[:8]}')
