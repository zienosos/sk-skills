#!/usr/bin/env python3
from pptx import Presentation
import sys
sys.stdout.reconfigure(encoding='utf-8')
prs = Presentation(r'C:\Users\wangzengzeng\Desktop\瑞瑞月度彙報.pptx')
for i in range(25, 29):  # Slides 26-29
    slide = prs.slides[i]
    print(f'=== Slide {i+1} ===')
    for shape in slide.shapes:
        if hasattr(shape, 'text') and shape.text.strip():
            print(f'  {shape.text.strip()[:200]}')
    print()
