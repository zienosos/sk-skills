#!/usr/bin/env python3
"""List all slides in in.pptx with index"""
from pptx import Presentation
import sys
sys.stdout.reconfigure(encoding='utf-8')
ip=Presentation(r'C:\Users\wangzengzeng\Desktop\in.pptx')
print(f'Total: {len(ip.slides)} slides\n')
for i,slide in enumerate(ip.slides):
    first=''
    for shape in slide.shapes:
        if hasattr(shape,'text') and shape.text.strip():
            first=shape.text.strip()[:60]; break
    print(f'{i:2d}: {first}')
