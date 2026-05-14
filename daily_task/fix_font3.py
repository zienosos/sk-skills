#!/usr/bin/env python3
# Fix fonts + check layout via ZIP manipulation
import zipfile, shutil, re, sys, os
sys.stdout.reconfigure(encoding='utf-8')

SRC = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度工作彙報.pptx'
DST = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度工作彙報_字體優化版.pptx'

with zipfile.ZipFile(SRC, 'r') as zin:
    all_files = {name: zin.read(name) for name in zin.namelist()}

# Step 1: Replace fonts with Microsoft YaHei
font_replacements = [
    (b'Arial', b'Microsoft YaHei'),
    (b'Calibri', b'Microsoft YaHei'),
    (b'Times New Roman', b'Microsoft YaHei'),
    (b'SimSun', b'Microsoft YaHei'),
    (b'SimHei', b'Microsoft YaHei'),
]
for fname in list(all_files.keys()):
    if fname.startswith('ppt/slides/') or fname.startswith('ppt/slideLayouts/') or fname.startswith('ppt/slideMasters/'):
        content = all_files[fname]
        for old, new in font_replacements:
            content = content.replace(old, new)
        all_files[fname] = content

# Step 2: Check each slide for potential layout issues
slide_files = sorted([n for n in all_files.keys() if re.match(r'ppt/slides/slide\d+\.xml$', n)])
print(f'Checking {len(slide_files)} slides for layout issues...')

for sf in slide_files:
    content = all_files[sf].decode('utf-8')
    slide_num = re.search(r'slide(\d+)\.xml', sf).group(1)
    
    # Find all text boxes and their positions
    text_boxes = re.findall(r'<p:sp>(.*?)</p:sp>', content, re.DOTALL)
    issues = []
    for tb in text_boxes:
        off = re.search(r'<a:off x="(\d+)" y="(\d+)"', tb)
        ext = re.search(r'<a:ext cx="(\d+)" cy="(\d+)"', tb)
        if off and ext:
            x, y = int(off.group(1)), int(off.group(2))
            w, h = int(ext.group(1)), int(ext.group(2))
            # Convert to inches (1 inch = 914400 EMUs)
            x_in, y_in = x/914400, y/914400
            w_in, h_in = w/914400, h/914400
            # Check for overflow (slide is 13.33 x 7.5 inches)
            if x_in + w_in > 13.5:
                issues.append(f'Slide {slide_num}: shape at x={x_in:.2f} overflows width (right={x_in+w_in:.2f})')
            if y_in + h_in > 7.7:
                issues.append(f'Slide {slide_num}: shape at y={y_in:.2f} overflows height (bottom={y_in+h_in:.2f})')
    
    if issues:
        for issue in issues:
            print(f'  WARNING: {issue}')
    else:
        print(f'  Slide {slide_num}: OK')

# Step 3: Write output
with zipfile.ZipFile(DST, 'w', zipfile.ZIP_DEFLATED) as zout:
    for name, data in all_files.items():
        zout.writestr(name, data)

print(f'\nSaved: {DST}')
print(f'Size: {os.path.getsize(DST):,} bytes')
