#!/usr/bin/env python3
"""Find and verify the ORIGINAL uncorrupted PPTX"""
import os, glob

# Search everywhere for potential backup/original PPTX
paths_to_check = [
    r'C:\Users\wangzengzeng\Desktop',
    r'C:\Users\wangzengzeng\Documents',
    r'C:\Users\wangzengzeng\Downloads',
    r'C:\Users\wangzengzeng\Desktop\瑞瑞月度彙報_backup.pptx',
]

for path in paths_to_check:
    if os.path.isfile(path):
        sz = os.path.getsize(path)
        print(f'FILE: {path} ({sz} bytes)')

# List ALL pptx on desktop with sizes
print('\nDesktop PPTX files:')
for f in os.listdir(r'C:\Users\wangzengzeng\Desktop'):
    if f.endswith('.pptx') and not f.startswith('~$'):
        fp = os.path.join(r'C:\Users\wangzengzeng\Desktop', f)
        print(f'  {f} ({os.path.getsize(fp)} bytes)')

# Check if there's an original backup
# The backup should have been created before any rebuilds
# Let's check by reading slide count
from pptx import Presentation

# Try to find a clean version
for f in os.listdir(r'C:\Users\wangzengzeng\Desktop'):
    if f.endswith('.pptx') and not f.startswith('~$'):
        fp = os.path.join(r'C:\wangzengzeng\Desktop', f)
        try:
            prs = Presentation(fp)
            print(f'\n{f}: {len(prs.slides)} slides')
            for i, slide in enumerate(prs.slides):
                for shape in slide.shapes:
                    if hasattr(shape, 'text') and shape.text.strip():
                        print(f'  {i+1}: {shape.text.strip()[:50]}')
                        break
        except Exception as e:
            print(f'\n{f}: ERROR - {e}')
