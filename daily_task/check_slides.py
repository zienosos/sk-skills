#!/usr/bin/env python3
import zipfile, re, sys, os
sys.stdout.reconfigure(encoding='utf-8')
f = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度工作彙報_最終版.pptx'
with zipfile.ZipFile(f) as z:
    names = z.namelist()
    for sn in [18, 19]:
        name = f'ppt/slides/slide{sn}.xml'
        content = z.read(name).decode('utf-8')
        print(f'=== Slide {sn} ===')
        shapes = re.findall(r'<p:sp>(.*?)</p:sp>', content, re.DOTALL)
        for i, sh in enumerate(shapes):
            off = re.search(r'<a:off x="(\d+)" y="(\d+)"', sh)
            ext = re.search(r'<a:ext cx="(\d+)" cy="(\d+)"', sh)
            texts = re.findall(r'<a:t>([^<]+)</a:t>', sh)
            if off and ext:
                y = round(int(off.group(2))/914400, 2)
                h = round(int(ext.group(2))/914400, 2)
                bot = round(y+h, 2)
                flag = ' <<< OVERFLOW' if bot > 7.6 else ''
                text = ' | '.join(t[:20] for t in texts if t.strip())[:50]
                print(f'  S{i}: y={y}h={h}bot={bot}{flag} {text}')
        print()
