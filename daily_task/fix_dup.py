#!/usr/bin/env python3
# Remove duplicate slides 24-30 via ZIP manipulation
import zipfile, re, sys, os
sys.stdout.reconfigure(encoding='utf-8')
SRC = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度工作彙報_美化版.pptx'
TMP = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度工作彙報_美化_v3.pptx'

with zipfile.ZipFile(SRC, 'r') as z:
    all_files = {name: z.read(name) for name in z.namelist()}
print(f'Files in zip: {len(all_files)}')

slide_files = sorted([n for n in all_files.keys() 
                     if re.match(r'ppt/slides/slide\d+\.xml$', n)
                     and '_rels' not in n],
                    key=lambda x: int(re.search(r'slide(\d+)', x).group(1)))
print(f'Total slide XMLs: {len(slide_files)}')

new_files = {}
for name, data in all_files.items():
    m = re.match(r'ppt/slides/slide(\d+)\.xml$', name)
    if m and int(m.group(1)) >= 24:
        print(f'  REMOVE: {name}')
        continue
    if 'ppt/slides/_rels/slide' in name:
        n_m = re.search(r'slide(\d+)', name)
        if n_m and int(n_m.group(1)) >= 24:
            print(f'  REMOVE: {name}')
            continue
    # Also fix presentation.xml.rels if it references removed slides
    new_files[name] = data

print(f'Files after removal: {len(new_files)}')

with zipfile.ZipFile(TMP, 'w', zipfile.ZIP_DEFLATED) as zout:
    for name, data in new_files.items():
        zout.writestr(name, data)

print(f'Written: {os.path.getsize(TMP):,} bytes')

from pptx import Presentation
p = Presentation(TMP)
print(f'\nVerified: {len(p.slides)} slides')
ok = True
for i, sl in enumerate(p.slides):
    overflows = sum(1 for sh in sl.shapes 
                   if hasattr(sh,'top') and hasattr(sh,'height')
                   and (sh.top+sh.height)/914400 > 7.6)
    texts = [sh.text.strip() for sh in sl.shapes if hasattr(sh,'text') and sh.text.strip()]
    title = texts[0][:45] if texts else '(no text)'
    status = 'OK' if overflows==0 else f'OVERFLOW({overflows})'
    if overflows > 0: ok = False
    print(f'  S{i+1:2d}: {status} {title}')
print('\n✅ 全部OK!' if ok else '\n⚠️ 有overflow!')
