#!/usr/bin/env python3
# Rebuild learning report using original 41-slide template as style reference
# Copy original -> update specific slides with fresh content
import shutil, sys, os
sys.stdout.reconfigure(encoding='utf-8')

SRC = r'C:\Users\wangzengzeng\.openclaw\media\outbound\35291d8a-38b2-48a9-87ce-464f0d5e8441.pptx'
DST = r'C:\Users\wangzengzeng\Desktop\瑞瑞本週學習彙報_新.pptx'

shutil.copy2(SRC, DST)
print(f'Copied to {DST}')

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

prs = Presentation(DST)
print(f'Slides: {len(prs.slides)}')
print(f'Width: {prs.slide_width.inches:.2f} Height: {prs.slide_height.inches:.2f}')

# Color constants matching original
NAVY = RGBColor(0x17, 0x3D, 0x6E)
ORANGE = RGBColor(0xF5, 0x7C, 0x00)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BLUE = RGBColor(0x2E, 0x6D, 0xB4)
GREEN = RGBColor(0x10, 0xB9, 0x81)
RED = RGBColor(0xEF, 0x44, 0x44)
DARK = RGBColor(0x1F, 0x29, 0x37)

# Helper: replace text in a shape if placeholder found
def replace_shape_text(shapes, old, new):
    for sh in shapes:
        if hasattr(sh, 'text_frame'):
            for para in sh.text_frame.paragraphs:
                for run in para.runs:
                    if old in run.text:
                        run.text = run.text.replace(old, new)
                        print(f'  Replaced: {old[:30]} -> {new[:30]}')

# Slide 1: Title - update date
shapes = prs.slides[0].shapes
replace_shape_text(shapes, '2026年5月', '2026年5月13日')
replace_shape_text(shapes, '這一個月我學到了什麼', '本週學習彙報')

# Slide 3: About - update date
shapes = prs.slides[2].shapes
replace_shape_text(shapes, '截至2026年5月', '截至2026年5月13日')

prs.save(DST)
print(f'\nSaved! {len(prs.slides)} slides')
