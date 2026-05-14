#!/usr/bin/env python3
import zipfile, re, sys, os, shutil
sys.stdout.reconfigure(encoding='utf-8')
SRC = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度工作彙報_美化版.pptx'
TMP = r'C:\Users\wangzengzeng\Desktop\美化_s2fix.pptx'

with zipfile.ZipFile(SRC) as z:
    all_files = {name: z.read(name) for name in z.namelist()}

s2 = all_files['ppt/slides/slide2.xml'].decode('utf-8')

# Analyze shapes
shapes = re.findall(r'<p:sp>(.*?)</p:sp>', s2, re.DOTALL)
print(f'Total shapes in slide 2: {len(shapes)}')
overflow_shapes = []
for i, sh in enumerate(shapes):
    off = re.search(r'<a:off x="(\d+)" y="(\d+)"', sh)
    ext = re.search(r'<a:ext cx="(\d+)" cy="(\d+)"', sh)
    if off and ext:
        y = int(off.group(2))
        h = int(ext.group(2))
        bot = (y + h) / 914400
        texts = re.findall(r'<a:t>([^<]+)</a:t>', sh)
        text = ' | '.join(t[:20] for t in texts if t.strip())[:40]
        if bot > 7.6:
            overflow_shapes.append((i, y, h, bot, text))
            print(f'  OVERFLOW S{i}: y={y/914400:.2f} h={h/914400:.2f} bot={bot:.2f} "{text}"')

# Fix: row 3 items at y=6.1 need to move up
# The 05 card: title at y=6.1, box at y=6.6, text at y=6.8
# Current row 3: title bar y=6.1, content box y=6.6 - these overflow
# Move everything from y=6.1 row up by 0.5 inches = 457200 EMUs

delta = 457200  # 0.5 inch
for shape_idx, y, h, bot, text in overflow_shapes:
    new_y = y - delta
    old_str = f'y="{y}"'
    new_str = f'y="{new_y}"'
    if old_str in s2:
        s2 = s2.replace(old_str, new_str, 1)
        print(f'  Fixed S{shape_idx}: y={y/914400:.2f} -> y={new_y/914400:.2f}')

all_files['ppt/slides/slide2.xml'] = s2.encode('utf-8')

with zipfile.ZipFile(TMP, 'w', zipfile.ZIP_DEFLATED) as zout:
    for name, data in all_files.items():
        zout.writestr(name, data)

os.remove(SRC)
os.rename(TMP, SRC)
print(f'Fixed. Size: {os.path.getsize(SRC):,} bytes')

# Verify
with zipfile.ZipFile(SRC) as z:
    s2v = z.read('ppt/slides/slide2.xml').decode('utf-8')
shapes2 = re.findall(r'<p:sp>(.*?)</p:sp>', s2v, re.DOTALL)
print('\nVerification:')
for i, sh in enumerate(shapes2):
    off = re.search(r'<a:off x="(\d+)" y="(\d+)"', sh)
    ext = re.search(r'<a:ext cx="(\d+)" cy="(\d+)"', sh)
    if off and ext:
        y, h = int(off.group(2)), int(ext.group(2))
        bot = (y+h)/914400
        texts = re.findall(r'<a:t>([^<]+)</a:t>', sh)
        text = ' | '.join(t[:20] for t in texts if t.strip())[:35]
        flag = ' <<< OVERFLOW' if bot > 7.6 else ''
        print(f'  S{i}: y={y/914400:.2f}h={h/914400:.2f}bot={bot:.2f} "{text[:35]}"{flag}')
