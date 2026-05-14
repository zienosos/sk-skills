#!/usr/bin/env python3
"""Copy good slides from in.pptx to out.pptx"""
from pptx import Presentation
from pptx.util import Inches
from copy import deepcopy
import copy, sys
sys.stdout.reconfigure(encoding='utf-8')
I=r'C:\Users\wangzengzeng\Desktop\in.pptx'
O=r'C:\Users\wangzengzeng\Desktop\out.pptx'
ip=Presentation(I); op=Presentation()
op.slide_width=ip.slide_width; op.slide_height=ip.slide_height
bl=op.slide_layouts[6]
def cp(src):
    ns=op.slides.add_slide(bl)
    for sh in src.shapes:
        el=copy.deepcopy(sh.element)
        ns.shapes._spTree.insert_element_before(el,'p:extLst')
# Slides to keep: 1-11 (0-10) and 15-20 (14-19)
keep = list(range(0,11)) + list(range(14,20))
for i, idx in enumerate(keep):
    cp(ip.slides[idx])
    v = ''
    for sh in ip.slides[idx].shapes:
        if hasattr(sh, 'text') and sh.text.strip():
            v = sh.text.strip()[:40]; break
    print(f'Copied {i+1}/17: idx={idx} -> {v}')
op.save(O)
print(f'Done: {len(op.slides)} slides saved to {O}')
