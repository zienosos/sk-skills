#!/usr/bin/env python3
# Rebuild slide 2 completely using python-pptx
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import sys, os
sys.stdout.reconfigure(encoding='utf-8')

SRC = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度工作彙報_字體優化版.pptx'
OUT = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度工作彙報_字體優化版.pptx'

prs = Presentation(SRC)
bl = prs.slide_layouts[6]

# Colors
CN=RGBColor(0x17,0x3D,0x6E); CO=RGBColor(0xF5,0x7C,0x00)
CW=RGBColor(0xFF,0xFF,0xFF); CB=RGBColor(0x2E,0x6D,0xB4)
CG=RGBColor(0x10,0xB9,0x81); CR=RGBColor(0xEF,0x44,0x44)
CD=RGBColor(0x1F,0x29,0x37); CGr=RGBColor(0x5A,0x67,0x7A)
CP=RGBColor(0x8B,0x5C,0xF6)

def R(sh,l,t,w,h,fi=None,li=None):
    s=sh.shapes.add_shape(1,Inches(l),Inches(t),Inches(w),Inches(h))
    if fi: s.fill.solid(); s.fill.fore_color.rgb=fi
    else: s.fill.background()
    if li: s.line.color.rgb=li; s.line.width=Pt(1)
    else: s.line.fill.background()

def T(sh,tx,l,t,w,h,sz=12,b=False,c=None,al=PP_ALIGN.LEFT):
    if c is None: c=CD
    tb=sh.shapes.add_textbox(Inches(l),Inches(t),Inches(w),Inches(h))
    tf=tb.text_frame; tf.word_wrap=True
    p=tf.paragraphs[0]; p.alignment=al
    r=p.add_run(); r.text=tx; r.font.size=Pt(sz); r.font.bold=b; r.font.color.rgb=c

# Delete old slide 2 and recreate
slide_id = prs.slides._sldIdLst[1]  # second slide (0-indexed)
rId = slide_id.rId
prs.part.drop_rel(rId)
del prs.slides._sldIdLst[1]

# Create new slide 2
new_slide = prs.slides.add_slide(bl)

# SLIDE 2: Contents - properly laid out
# Layout: Title bar + orange line + 5 content cards
# Card layout: 2 columns, rows at y=1.15, y=3.55, y=5.95
# Each card: title bar (0.45h) + content box (1.6h) total 2.05 per row

R(new_slide,0,0,13.33,7.5,fi=CW)  # white bg
R(new_slide,0,0,13.33,0.08,fi=CN)  # navy top bar
T(new_slide,'彙報大綱',0.5,0.2,12.5,0.7,sz=22,b=True,c=CN)
R(new_slide,0.5,0.9,12.3,0.04,fi=CO)  # orange divider

# 5 items in 2-column grid
# Row 1: items 1-2 (y=1.15)
# Row 2: items 3-4 (y=3.55)
# Row 3: item 5 (y=5.95, centered)
items = [
    ('01','學習體系建設','產品知識 · 銷售方法論 · 香港升學情報 · 同行競品',CN,0.5),
    ('02','工具開發成果','桌面彙報APP · CRM自動化 · Quota報表自動化的',CO,6.83),
    ('03','Skills優化升級','9個Skills結構化完善 · 3個新Skill安裝',CB,0.5),
    ('04','團隊觀察與認知','同事工作風格 · 客戶問題診斷邏輯 · DCP率深度理解',CP,6.83),
    ('05','不足反思與規劃','待深化領域 · 後續行動計劃',CG,0.5),
]

# Row 1 (y=1.15)
R(new_slide,0.5,1.15,6.0,0.45,fi=CN)
T(new_slide,'01',0.65,1.17,0.8,0.4,sz=16,b=True,c=CW)
R(new_slide,0.5,1.60,6.0,1.5,fi=CW,li=CN)
T(new_slide,'學習體系建設',0.7,1.65,5.7,0.4,sz=14,b=True,c=CD)
T(new_slide,'產品知識 · 銷售方法論 ·\n香港升學情報 · 同行競品',0.7,2.1,5.7,0.9,sz=11,c=CGr)

R(new_slide,6.83,1.15,6.0,0.45,fi=CO)
T(new_slide,'02',6.98,1.17,0.8,0.4,sz=16,b=True,c=CW)
R(new_slide,6.83,1.60,6.0,1.5,fi=CW,li=CO)
T(new_slide,'工具開發成果',7.0,1.65,5.7,0.4,sz=14,b=True,c=CD)
T(new_slide,'桌面彙報APP · CRM自動化 ·\nQuota報表自動化的',7.0,2.1,5.7,0.9,sz=11,c=CGr)

# Row 2 (y=3.55)
R(new_slide,0.5,3.55,6.0,0.45,fi=CB)
T(new_slide,'03',0.65,3.57,0.8,0.4,sz=16,b=True,c=CW)
R(new_slide,0.5,4.00,6.0,1.5,fi=CW,li=CB)
T(new_slide,'Skills優化升級',0.7,4.05,5.7,0.4,sz=14,b=True,c=CD)
T(new_slide,'9個Skills結構化完善 ·\n3個新Skill成功安裝',0.7,4.5,5.7,0.9,sz=11,c=CGr)

R(new_slide,6.83,3.55,6.0,0.45,fi=CP)
T(new_slide,'04',6.98,3.57,0.8,0.4,sz=16,b=True,c=CW)
R(new_slide,6.83,4.00,6.0,1.5,fi=CW,li=CP)
T(new_slide,'團隊觀察與認知',7.0,4.05,5.7,0.4,sz=14,b=True,c=CD)
T(new_slide,'同事工作風格 · 客戶問題\n診斷邏輯 · DCP率深度理解',7.0,4.5,5.7,0.9,sz=11,c=CGr)

# Row 3 (y=5.95) - single centered card
R(new_slide,0.5,5.95,12.3,0.45,fi=CG)
T(new_slide,'05',0.65,5.97,0.8,0.4,sz=16,b=True,c=CW)
R(new_slide,0.5,6.40,12.3,1.0,fi=CW,li=CG)
T(new_slide,'不足反思與規劃',0.7,6.45,12.0,0.4,sz=14,b=True,c=CD)
T(new_slide,'待深化領域 · 後續行動計劃',0.7,6.9,12.0,0.4,sz=11,c=CGr)

prs.save(OUT)
print(f'Slide 2 rebuilt. Total: {len(prs.slides)} slides, {os.path.getsize(OUT):,} bytes')

# Verify layout
from pptx import Presentation as PP
p2 = PP(OUT)
s2 = p2.slides[1]
print('\nLayout check:')
for i, sh in enumerate(s2.shapes):
    if hasattr(sh,'text') and sh.text.strip():
        y_in = sh.top/914400
        h_in = sh.height/914400
        bottom = y_in + h_in
        flag = ' <<< OVERFLOW' if bottom > 7.6 else ''
        print(f'  {i}: y={y_in:.2f}h={h_in:.2f}bot={bottom:.2f} {sh.text[:30]}{flag}')
