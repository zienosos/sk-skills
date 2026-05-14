#!/usr/bin/env python3
# Redesign slide 2 to fix all overflows
import zipfile, re, sys, os
sys.stdout.reconfigure(encoding='utf-8')

SRC = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度工作彙報_字體優化版.pptx'
TMP = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度工作彙報_tmp.pptx'
OUT = SRC

with zipfile.ZipFile(SRC, 'r') as z:
    all_files = {name: z.read(name) for name in z.namelist()}

s2 = all_files['ppt/slides/slide2.xml'].decode('utf-8')

# The slide has 5 items in a 2-column grid:
# Row 1: items 01(y=1.15), 02(y=1.15) 
# Row 2: items 03(y=4.05), 04(y=4.05)
# Row 3: items 05(y=6.95) <- OVERFLOW

# Fix strategy:
# 1. Move row 2 content boxes up (from y=4.55 to y=3.8, height reduced to 1.7)
# 2. Move row 2 titles up (from y=4.05 to y=3.55)
# 3. Move row 3 title to y=5.45 (from y=6.95)
# 4. Row 3 content box: y=5.95, h=1.4 (bottom=7.35 fits!)

# Actually simpler approach: 
# Row 1: titles at y=1.15, boxes at y=1.65 (h=2.2, bot=3.85)
# Row 2: titles at y=3.95, boxes at y=4.45 (h=2.0, bot=6.45) <- reduce height
# Row 3: title at y=6.55, box at y=7.05 (h=0.45, bot=7.5) <- moves up, box needs redesign

# Let me just redesign row 3 content:
# Title "05" bar at y=6.55, h=0.45 (OK)
# Number "05" at y=6.60, h=0.35 (OK)
# Content box at y=7.05, h=0.45 (bottom=7.50) <- needs to fit in 0.45 height

# Better: make row 3 a single row at y=5.8 without overlapping boxes
# Title bar: y=5.8, h=0.45
# Content box: y=5.8 (transparent background, just text below)

# Simplest fix: reduce heights of shapes 26 and 28
# Shape 26: y=6.58, h=2.20 -> h=0.95 (bot=7.53) or h=0.90 (bot=7.48)
# Shape 28: y=7.23, h=1.20 -> h=0.20 (bot=7.43) - text only needs small height

# OR: delete shapes 26, 27, 28 and replace with properly positioned ones
# Let's adjust: move shape 26 from h=2.20 to h=0.95, y from 6.58 to 6.55
# Move shape 28 from h=1.20 to h=0.25, y from 7.23 to 6.55 (same start as 26's text area)

# Do precise replacements:
replacements = [
    # Shape 26: content box, reduce height from 2.20 to 0.90
    # Shape 26: y="6534900" h="2011680" -> y="5989000" h="822960"
    # Shape 27: y="6643700" h="457200" stays
    # Shape 28: y="7235400" h="1097280" -> y="5989000" h="228600"
    # Actually let's just find exact values and fix

    # Shape 26 original (after v2 fix): y=6.58 (6016920), h=2.20 (2011680)
    # New: y=5.8 (5302080), h=0.9 (822960)
    ('y="6016920"', 'y="5302080"'),
    ('cy="2011680"', 'cy="822960"'),
    # Shape 28: y=7.23 (6608940), h=1.20 (1097280)  
    # New: y=6.60 (6032400), h=0.20 (182880)
    ('y="6608940"', 'y="6032400"'),
    ('cy="1097280"', 'cy="182880"'),
]

for old, new in replacements:
    if old in s2:
        count = s2.count(old)
        s2 = s2.replace(old, new, 1)
        print(f'Fixed: {old[:30]} -> {new[:30]} (count={count})')
    else:
        print(f'NOT FOUND: {old[:30]}')

all_files['ppt/slides/slide2.xml'] = s2.encode('utf-8')

# Verify
shapes = re.findall(r'<p:sp>(.*?)</p:sp>', s2, re.DOTALL)
print('\nVerification:')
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
        text_sample = ' | '.join(t[:15] for t in texts if t.strip())[:25]
        print(f'  S{i}: y={y_in:.2f}h={h_in:.2f}bot={bottom:.2f} {text_sample}{flag}')

overflow_count = sum(1 for tb in re.findall(r'<p:sp>(.*?)</p:sp>', s2, re.DOTALL) 
                     for m in [re.search(r'<a:off[^>]+y="(\d+)"[^>]+>.*?<a:ext[^>]+cy="(\d+)"', tb, re.DOTALL)]
                     if m and (int(m.group(1))+int(m.group(2)))/914400 > 7.6)
print(f'\nTotal overflow shapes: {overflow_count}')

with zipfile.ZipFile(TMP, 'w', zipfile.ZIP_DEFLATED) as zout:
    for name, data in all_files.items():
        zout.writestr(name, data)
os.replace(TMP, OUT)
print(f'Done. Size: {os.path.getsize(OUT):,} bytes')
