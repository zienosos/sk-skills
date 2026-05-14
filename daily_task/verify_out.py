#!/usr/bin/env python3
"""Verify the output PPTX"""
from pptx import Presentation
import sys
sys.stdout.reconfigure(encoding='utf-8')
try:
    prs = Presentation(r'C:\Users\wangzengzeng\Desktop\out.pptx')
    print(f'OK! Total: {len(prs.slides)} slides\n')
    for i, slide in enumerate(prs.slides):
        first = ''
        for shape in slide.shapes:
            if hasattr(shape, 'text') and shape.text.strip():
                first = shape.text.strip()[:60]
                break
        print(f'Slide {i+1:2d}: {first}')
except Exception as e:
    print(f'ERROR: {e}')
