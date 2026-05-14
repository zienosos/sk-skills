#!/usr/bin/env python3
import sys
sys.stdout.reconfigure(encoding='utf-8')
from pptx import Presentation
p = Presentation(r'C:\Users\wangzengzeng\Desktop\out.pptx')
print(f'Total: {len(p.slides)} slides')
for i, sl in enumerate(p.slides):
    for sh in sl.shapes:
        if hasattr(sh,'text') and sh.text.strip():
            print(f'  {i+1:2d}: {sh.text.strip()[:45]}'); break
