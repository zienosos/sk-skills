#!/usr/bin/env python3
# Change all fonts to Microsoft YaHei via ZIP/XML manipulation
import zipfile, shutil, re, sys, os
sys.stdout.reconfigure(encoding='utf-8')

SRC = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度工作彙報.pptx'
DST = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度工作彙報_字體優化版.pptx'

# Read all files from original
with zipfile.ZipFile(SRC, 'r') as zin:
    all_files = {name: zin.read(name) for name in zin.namelist()}

# Fonts to replace in XML
# Common fonts that appear in pptx: Arial, Calibri, etc.
# We want to set default font to Microsoft YaHei for all text

font_replacements = [
    (b'Arial', b'Microsoft YaHei'),
    (b'Calibri', b'Microsoft YaHei'),
    (b'Times New Roman', b'Microsoft YaHei'),
    (b'SimSun', b'Microsoft YaHei'),
    (b'SimHei', b'Microsoft YaHei'),
    (b'微软雅黑', b'Microsoft YaHei'),
]

modified_count = 0
for fname in list(all_files.keys()):
    if fname.startswith('ppt/slides/') or fname.startswith('ppt/slideLayouts/') or fname.startswith('ppt/slideMasters/'):
        content = all_files[fname]
        original = content
        for old, new in font_replacements:
            content = content.replace(old, new)
        if content != original:
            all_files[fname] = content
            modified_count += 1
            print(f'  Modified: {fname}')

print(f'Modified {modified_count} files')

# Write new ZIP
with zipfile.ZipFile(DST, 'w', zipfile.ZIP_DEFLATED) as zout:
    for name, data in all_files.items():
        zout.writestr(name, data)

print(f'Output: {DST}')
print(f'Size: {os.path.getsize(DST):,} bytes')
