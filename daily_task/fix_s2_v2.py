#!/usr/bin/env python3
# Fix slide 2 layout - move bottom row up properly
import zipfile, re, sys, os
sys.stdout.reconfigure(encoding='utf-8')

SRC = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度工作彙報_字體優化版.pptx'
TMP = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度工作彙報_tmp.pptx'
OUT = SRC

with zipfile.ZipFile(SRC, 'r') as z:
    all_files = {name: z.read(name) for name in z.namelist()}

s2 = all_files['ppt/slides/slide2.xml'].decode('utf-8')

# Slide 2 layout analysis:
# Row 1 (y=1.15-1.65): 01 學習體系, 02 工具開發 (items 4-13)
# Row 2 (y=4.05-4.55): 03 Skills優化, 04 團隊觀察 (items 14-23)  
# Row 3 (y=6.95-7.45): 05 不足與規劃 (items 24-28) <- OVERFLOW

# The 5th item row (05) needs to fit between y=6.95 and y=7.5
# Current: title at y=6.95, box at y=7.45, text at y=7.55 - all overflow
# Fix: move everything up by ~1.1 inches (y - 1000000 EMUs)

# But the bottom row's boxes need to be redesigned to fit in available space
# Available height from y=6.95 to y=7.5 = 0.55 inches
# We need: title bar (0.5h) + content box (2.2h) but that's too tall

# Solution: move the bottom row to y=5.5, compressed
# Current row 3 starts at y=6.95, move to y=5.5 (delta = -1325000 EMUs = -1.45 inches)

# But row 2 content boxes go to y=6.75, so row 3 can start at y=6.85
# delta needed: from y=6.95 to y=6.85 = -91440 EMUs = -0.1 inches

# Wait, looking at the data again:
# Row 2: items 14-23, boxes go to y=6.75 (items 16, 21 have h=2.2, ty=4.55, bot=6.75)
# So there's space from y=6.85 to y=7.5

# Bottom row: items 24-28
# Item 24: RECT at y=6.95, h=0.50 (bot=7.45) OK
# Item 25: RECT at y=7.00, h=0.40 (bot=7.40) OK
# Item 26: RECT at y=7.45, h=2.20 (bot=9.65) OVERFLOW
# Item 27: RECT at y=7.55, h=0.50 (bot=8.05) OVERFLOW
# Item 28: RECT at y=8.10, h=1.20 (bot=9.30) OVERFLOW

# The overflowed shapes are the boxes and text for item 05
# Move items 26, 27, 28 up by 1.0 inches (914400 EMUs)

delta = 914400  # 1.0 inch

def move_shape_up(xml, y_val, delta_emu):
    """Move a shape's y coordinate up by delta_emu"""
    old_y_str = f'y="{y_val}"'
    new_y_str = f'y="{y_val - delta_emu}"'
    if old_y_str in xml:
        return xml.replace(old_y_str, new_y_str, 1)
    return xml

# Move shapes at y=7449000 (y=7.45) -> y=6534900
# Move shapes at y=7558100 (y=7.55) -> y=6643700  
# Move shapes at y=8107800 (y=8.10) -> y=7193400

fixes = [
    (7449000, delta),  # y=7.45 -> y=6.45
    (7558100, delta),  # y=7.55 -> y=6.55  
    (8107800, delta),  # y=8.10 -> y=7.10
]

for old_y, d in fixes:
    s2 = move_shape_up(s2, old_y, d)
    print(f'Moved y={old_y/914400:.2f} -> y={(old_y-d)/914400:.2f}')

all_files['ppt/slides/slide2.xml'] = s2.encode('utf-8')

# Verify
s2v = s2
shapes = re.findall(r'<p:sp>(.*?)</p:sp>', s2v, re.DOTALL)
print('\nAfter fix:')
for i, tb in enumerate(shapes):
    off = re.search(r'<a:off x="(\d+)" y="(\d+)"', tb)
    ext = re.search(r'<a:ext cx="(\d+)" cy="(\d+)"', tb)
    if off and ext:
        x, y = int(off.group(1)), int(off.group(2))
        w, h = int(ext.group(1)), int(ext.group(2))
        y_in, h_in = y/914400, h/914400
        bottom = y_in + h_in
        flag = ' <<< OVERFLOW' if bottom > 7.6 else ''
        texts = re.findall(r'<a:t>([^<]+)</a:t>', tb)
        text_sample = ' | '.join(t[:15] for t in texts if t.strip())[:30]
        print(f'  Shape {i}: y={y_in:.2f}h={h_in:.2f} bot={bottom:.2f} {text_sample}{flag}')

with zipfile.ZipFile(TMP, 'w', zipfile.ZIP_DEFLATED) as zout:
    for name, data in all_files.items():
        zout.writestr(name, data)
os.replace(TMP, OUT)
print(f'\nFixed. Size: {os.path.getsize(OUT):,} bytes')
