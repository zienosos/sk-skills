#!/usr/bin/env python3
"""Check current PPT slide structure"""
from pptx import Presentation
import sys
sys.stdout.reconfigure(encoding='utf-8')
prs = Presentation(r'C:\Users\wangzengzeng\Desktop\瑞瑞月度彙報.pptx')
print(f'Total: {len(prs.slides)} slides\n')
for i, slide in enumerate(prs.slides):
    first = ''
    for shape in slide.shapes:
        if hasattr(shape, 'text') and shape.text.strip():
            first = shape.text.strip()[:60]
            break
    print(f'Slide {i+1:2d}: {first}')
