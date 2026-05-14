#!/usr/bin/env python3
# Use ZIP to update text content in-place, preserving all original structure
import zipfile, shutil, re, sys, io
sys.stdout.reconfigure(encoding='utf-8')

SRC = r'C:\Users\wangzengzeng\.openclaw\media\outbound\35291d8a-38b2-48a9-87ce-464f0d5e8441.pptx'
DST = r'C:\Users\wangzengzeng\Desktop\瑞瑞本週學習彙報_新.pptx'

# Read all files from original ZIP
with zipfile.ZipFile(SRC, 'r') as zin:
    names = zin.namelist()
    print(f'Files in ZIP: {len(names)}')
    # Count slides
    slides = sorted([n for n in names if re.match(r'ppt/slides/slide\d+\.xml$', n)])
    print(f'Slide files: {len(slides)}')
    # Count unique slides (some may be duplicate names)
    slide_nums = []
    for s in slides:
        m = re.search(r'slide(\d+)\.xml$', s)
        if m: slide_nums.append(int(m.group(1)))
    print(f'Slide numbers: {min(slide_nums)}-{max(slide_nums)}, unique: {len(set(slide_nums))}')
    
    # Read all content
    file_data = {}
    for name in names:
        try:
            file_data[name] = zin.read(name)
        except:
            print(f'  Error reading: {name}')
    
    print('All files read successfully')

# Now modify slide XML content
# Slide 1: "這一個月我學到了什麼" -> "本週學習彙報"  
# Also update date
updates = {
    'ppt/slides/slide1.xml': [
        ('這一個月我學到了什麼', '本週學習彙報'),
        ('2026年5月', '2026年5月13日'),
    ],
    'ppt/slides/slide2.xml': [
        ('這一個月', '本週'),
    ],
}

for fname, replacements in updates.items():
    if fname in file_data:
        content = file_data[fname].decode('utf-8')
        for old, new in replacements:
            if old in content:
                content = content.replace(old, new)
                print(f'  [{fname}] Replaced: {old[:40]}')
            else:
                print(f'  [{fname}] NOT FOUND: {old[:40]}')
        file_data[fname] = content.encode('utf-8')

# Write new ZIP
with zipfile.ZipFile(DST, 'w', zipfile.ZIP_DEFLATED) as zout:
    for name in names:
        zout.writestr(name, file_data[name])

print(f'\nSaved to: {DST}')
print(f'Output size: {__import__("os").path.getsize(DST)} bytes')
