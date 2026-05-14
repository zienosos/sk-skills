#!/usr/bin/env python3
"""Fix the PPTX rebuild by copying file to ASCII path first"""
import shutil, os, sys, glob

# Find the actual PPTX on desktop
desktop = r'C:\Users\wangzengzeng\Desktop'
pptx_files = []
for f in os.listdir(desktop):
    if f.endswith('.pptx') and not f.startswith('~$'):
        full = os.path.join(desktop, f)
        sz = os.path.getsize(full)
        pptx_files.append((sz, full, f))
        print(f'PPTX: {sz} bytes - {f}')

if pptx_files:
    # Use the largest PPTX as the source (usually the most complete)
    pptx_files.sort(key=lambda x: -x[0])
    src = pptx_files[0][1]
    dst_src = r'C:\Users\wangzengzeng\Desktop\in.pptx'
    shutil.copy2(src, dst_src)
    print(f'\nCopied source to: {dst_src}')
    print(f'Source was: {pptx_files[0][2]} ({pptx_files[0][0]} bytes)')
else:
    print('No PPTX found!')
    sys.exit(1)
