#!/usr/bin/env python3
# Fix slide 2 layout overflow
import zipfile, re, sys, os
sys.stdout.reconfigure(encoding='utf-8')

SRC = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度工作彙報_字體優化版.pptx'
DST = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度工作彙報_字體優化版.pptx'
TMP = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度工作彙報_tmp.pptx'

with zipfile.ZipFile(SRC, 'r') as zin:
    all_files = {name: zin.read(name) for name in zin.namelist()}

s2 = all_files['ppt/slides/slide2.xml'].decode('utf-8')

# Find overflowing shapes
# The slide is 13.33 x 7.5 inches = 12192000 x 6858000 EMUs
# Overflowing shapes: y=7.45 (bottom=9.65), y=7.55 (bottom=8.05), y=8.10 (bottom=9.30)
# These are the items at bottom of slide 2

# Find all shapes in slide 2 with their positions
text_boxes = re.findall(r'<p:sp>(.*?)</p:sp>', s2, re.DOTALL)
print(f'Total shapes in slide 2: {len(text_boxes)}')
for i, tb in enumerate(text_boxes):
    off = re.search(r'<a:off x="(\d+)" y="(\d+)"', tb)
    ext = re.search(r'<a:ext cx="(\d+)" cy="(\d+)"', tb)
    if off and ext:
        x, y = int(off.group(1)), int(off.group(2))
        w, h = int(ext.group(1)), int(ext.group(2))
        texts = re.findall(r'<a:t>([^<]+)</a:t>', tb)
        text_sample = ' | '.join(t[:20] for t in texts if t.strip())[:50]
        y_in, h_in = y/914400, h/914400
        bottom = y_in + h_in
        flag = ' <<< OVERFLOW' if bottom > 7.6 else ''
        print(f'  Shape {i}: y={y_in:.2f}h={h_in:.2f} bot={bottom:.2f} {text_sample}{flag}')

# Fix: reduce top (y) of overflowing shapes and/or reduce height
# Overflowing shapes have y ~7.45, 7.55, 8.10 - they're in the second row of the contents grid
# The slide height is 7.5 inches
# Fix by moving these shapes up

# Shape indices that overflow:
# Let's adjust: for shapes at y > 7.4, move them up
def fix_shape_y(xml, old_y, new_y):
    """Fix shape y coordinate"""
    return xml.replace(f'y="{old_y}"', f'y="{new_y}"')

# From the output, the overflowing shapes have:
# y=7.45 -> move to y=6.7 (top of shape at y=7.45, height ~2.2, so new top = 6.7)
# But we need to find the exact values
# Let's just move all shapes with y > 6700000 (7.3 inches) up

SLIDE_H = 6858000  # 7.5 inches in EMUs
OVERFLOW_THRESHOLD = 6700000  # shapes with y above this need adjustment

# Find shapes at y positions that overflow
for y_val in [6806100, 6902400, 7405200]:  # approximate EMU values
    y_in = y_val/914400
    print(f'Looking for y={y_in:.2f}...')
    
# Let's just fix all shapes with y > 6700000 by reducing their y by 800000 EMUs (~0.875 inches)
import copy
s2_fixed = s2
over_y = 6700000
delta = 800000

shapes = re.findall(r'<p:sp>(.*?)</p:sp>', s2, re.DOTALL)
for i, tb in enumerate(shapes):
    off_m = re.search(r'<a:off x="(\d+)" y="(\d+)"', tb)
    if off_m:
        y = int(off_m.group(2))
        if y > over_y:
            y_new = y - delta
            old_y_str = f'y="{y}"'
            new_y_str = f'y="{y_new}"'
            # Count how many times this appears in s2
            count = s2_fixed.count(old_y_str)
            print(f'  Fixing shape with y={y/914400:.2f} -> {y_new/914400:.2f} (count={count})')
            s2_fixed = s2_fixed.replace(old_y_str, new_y_str, 1)  # replace once per shape

all_files['ppt/slides/slide2.xml'] = s2_fixed.encode('utf-8')

# Write output
with zipfile.ZipFile(TMP, 'w', zipfile.ZIP_DEFLATED) as zout:
    for name, data in all_files.items():
        zout.writestr(name, data)

os.replace(TMP, DST)
print(f'Fixed slide 2. Size: {os.path.getsize(DST):,} bytes')

# Verify
with zipfile.ZipFile(DST, 'r') as z:
    s2v = z.read('ppt/slides/slide2.xml').decode('utf-8')
shapes_v = re.findall(r'<p:sp>(.*?)</p:sp>', s2v, re.DOTALL)
print('After fix:')
for i, tb in enumerate(shapes_v):
    off = re.search(r'<a:off x="(\d+)" y="(\d+)"', tb)
    ext = re.search(r'<a:ext cx="(\d+)" cy="(\d+)"', tb)
    if off and ext:
        x, y = int(off.group(1)), int(off.group(2))
        w, h = int(ext.group(1)), int(ext.group(2))
        y_in, h_in = y/914400, h/914400
        bottom = y_in + h_in
        flag = ' <<< OVERFLOW' if bottom > 7.6 else ''
        print(f'  Shape {i}: y={y_in:.2f}h={h_in:.2f} bot={bottom:.2f}{flag}')
