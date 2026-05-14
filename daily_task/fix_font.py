#!/usr/bin/env python3
# Phase 1: Change all fonts to Microsoft YaHei
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.oxml.ns import qn
import sys, os, re
sys.stdout.reconfigure(encoding='utf-8')

SRC = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度工作彙報.pptx'
DST = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度工作彙報_字體優化版.pptx'
AVATAR = r'C:\Users\wangzengzeng\Desktop\ruirui_avatar.jpg'

prs = Presentation(SRC)

# Change font for all text in all slides
for slide in prs.slides:
    for shape in slide.shapes:
        if hasattr(shape, 'text_frame'):
            for para in shape.text_frame.paragraphs:
                for run in para.runs:
                    run.font.name = 'Microsoft YaHei'
                    # Also set east asian font
                    run._element.attrib[qn('xml:lang')] = 'zh-CN'
        if hasattr(shape, 'text_frame'):
            pass

prs.save(DST)
print(f'Font change done: {os.path.getsize(DST):,} bytes')
print(f'Total slides: {len(prs.slides)}')
