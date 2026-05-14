#!/usr/bin/env python3
"""Copy ALL slides from in.pptx to out_full.pptx (no deletions)"""
from pptx import Presentation
from pptx.util import Inches
from copy import deepcopy
import copy, sys
sys.stdout.reconfigure(encoding='utf-8')
I=r'C:\Users\wangzengzeng\Desktop\in.pptx'
O=r'C:\Users\wangzengzeng\Desktop\out_full.pptx'
ip=Presentation(I); op=Presentation()
op.slide_width=ip.slide_width; op.slide_height=ip.slide_height
bl=op.slide_layouts[6]
def cp(src):
    ns=op.slides.add_slide(bl)
    for sh in src.shapes:
        el=copy.deepcopy(sh.element)
        ns.shapes._spTree.insert_element_before(el,'p:extLst')
# Copy ALL 28 slides from in.pptx
for i in range(len(ip.slides)):
    cp(ip.slides[i])
    v=''
    for sh in ip.slides[i].shapes:
        if hasattr(sh,'text') and sh.text.strip(): v=sh.text.strip()[:40]; break
    print(f'{i+1}: {v}')
op.save(O)
print(f'Saved all {len(op.slides)} slides to {O}')
