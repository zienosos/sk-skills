#!/usr/bin/env python3
"""Inspect the current in.pptx slide structure"""
from pptx import Presentation
import sys
sys.stdout.reconfigure(encoding='utf-8')

prs = Presentation(r'C:\Users\wangzengzeng\Desktop\in.pptx')
print(f'Total slides: {len(prs.slides)}\n')
for i, slide in enumerate(prs.slides):
    first = ''
    for shape in slide.shapes:
        if hasattr(shape, 'text') and shape.text.strip():
            first = shape.text.strip()[:60]
            break
    print(f'Slide {i+1:2d}: {first}')
