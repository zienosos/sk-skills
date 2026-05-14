#!/usr/bin/env python3
"""Add new slides S20-S21 (batch 3 of 3)"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
import sys
sys.stdout.reconfigure(encoding='utf-8')
O=r'C:\Users\wangzengzeng\Desktop\out.pptx'
op=Presentation(O); bl=op.slide_layouts[6]
def C(r,g,b): return RGBColor(r,g,b)
BL=C(0x1F,0x73,0xB9); RD=C(0xC0,0,0); OR=C(0xE6,0x7E,0x22)
GR=C(0,0x70,0); DK=C(0x1A,0x1A,0x1A); GY=C(0x60,0x60,0x60)
WH=C(0xFF,0xFF,0xFF); YL=C(0xFF,0xF0,0); PU=C(0x6B,0x38,0x8B)
LB=C(0xE8,0xF4,0xFF)
def R(sh,l,t,w,h,fi=None,li=None):
    s=sh.shapes.add_shape(1,Inches(l),Inches(t),Inches(w),Inches(h))
    if fi: s.fill.solid(); s.fill.fore_color.rgb=fi
    else: s.fill.background()
    if li: s.line.color.rgb=li; s.line.width=Pt(0.75)
    else: s.line.fill.background()
def T(sh,tx,l,t,w,h,sz=12,b=False,c=None):
    tb=sh.shapes.add_textbox(Inches(l),Inches(t),Inches(w),Inches(h))
    tf=tb.text_frame; tf.word_wrap=True
    p=tf.paragraphs[0]; r=p.add_run(); r.text=tx; r.font.size=Pt(sz); r.font.bold=b
    if c: r.font.color.rgb=c
def L(sh,items,l,t,w,ds=11):
    tb=sh.shapes.add_textbox(Inches(l),Inches(t),Inches(w),Inches(8))
    tf=tb.text_frame; tf.word_wrap=True; f=True
    for it in items:
        if isinstance(it,str): tx,b,c,s=it,False,None,ds
        else: tx=it[0]; b=it[1] if len(it)>1 else False; c=it[2] if len(it)>2 else None; s=it[3] if len(it)>3 else ds
        p=tf.paragraphs[0] if f else tf.add_paragraph(); p.space_after=Pt(2)
        r=p.add_run(); r.text=tx; r.font.size=Pt(s); r.font.bold=b
        if c: r.font.color.rgb=c; f=False
def SN(sh,n,lx=0.3,ty=0.15): T(sh,n,lx,ty,0.8,0.7,sz=32,b=True,c=BL)
def NS(): return op.slides.add_slide(bl)
# S20: 港澳競品差異化
s=NS(); R(s,0,0,10,5.7,fi=WH); SN(s,"03")
T(s,"核心認知④：港澳競品差異化地圖",1.1,0.18,8.5,0.55,sz=20,b=True,c=DK)
T(s,"了解同行 -> 知道我們的獨特價值 -> 教練時精準切入",1.1,0.7,8.5,0.35,sz=11,c=GY)
R(s,0.3,1.08,9.4,0.05,fi=BL)
R(s,0.3,1.15,9.4,0.42,fi=YL)
L(s,[("核心差異口徑：「我們不是普通補習，而是培養思維能力和學習習慣。」",True,DK,12)],0.45,1.2,9.1,ds=12)
for lx,w,hdr in[(0.3,1.8,"競品"),(2.2,3.6,"特點"),(5.9,3.8,"我們的切入點")]:
    R(s,lx,1.68,w,0.38,fi=DK); T(s,hdr,lx+0.1,1.71,w-0.15,0.3,sz=11,b=True,c=WH)
y=2.11
for i,(nm,ft,sc) in enumerate([("學而思","粵語+普通話、面授/線上、12-15人、9200-11500港幣/期","課程涵蓋校內+思維+奧數，師資收費統一"),("MathConcept","粵語面授、6人小班、8節/期、1900-2900港幣","完整測評體系，三對一專屬服務"),("學林教育","粵語面授、700-950港幣/月","趣味性更強，超級飛俠IP寓教於樂"),("智趣小博士","粵語面授、4人小班、12節/月、5980-6580港幣","上課時間更靈活，三對一服務")]):
    bg=C(0xF8,0xF8,0xF8) if i%2==0 else WH
    for lx,w,tx,lc in[(0.3,1.8,nm,BL),(2.2,3.6,ft,DK),(5.9,3.8,sc,GR)]:
        R(s,lx,y,w,0.6,fi=bg); T(s,tx,lx+0.08,y+0.05,w-0.12,0.52,sz=10,c=lc)
    y+=0.62
R(s,0.3,4.62,9.4,0.55,fi=LB,li=BL)
L(s,[("教練工作意義：當CC說「家長話貴/話考慮」時 -> 先問清比較的是哪個同行 -> 對應我們的獨特價值話術",False,DK,11)],0.45,4.67,9.1,ds=11)
print('S20 done')
# S21: 我的總結
s=NS(); R(s,0,0,10,5.7,fi=WH); SN(s,"03")
T(s,"我的總結與未來行動方向",1.1,0.18,8.5,0.55,sz=20,b=True,c=DK)
T(s,"瑞瑞 · 2026-05-13",1.1,0.7,8.5,0.35,sz=11,c=GY)
R(s,0.3,1.08,9.4,0.05,fi=BL)
summaries=[(BL,"A  今日掌握",["DCP率核心邏輯（動作 > 能力）","分渠道分客戶報價策略","香港課程對照表（S1-S9 × K1-P3）","銷售三性話術框架","死單破解五步","港澳四大競品差異化切入點","指標體系（DCP/應到課/轉化率）"]),(OR,"B  待深化",["真實成交案例積累（需主管提供）","教練對話框架（skill安裝中）","不同客戶類型的逼單節奏把控","二三次跟進的電話術演練","港澳家長決策鏈深度認知"]),(GR,"C  團隊教練方向",["劉金雅GMV=0：問題診斷 + 教練對話","DCP率全線提升：SOP建立 + 陪訪練單","指標落後CC：橫比分析 + 針對性干預","每月業績差距：根因分析 + 行動清單"])]
x=0.3
for color,title,items in summaries:
    R(s,x,1.2,3.0,0.38,fi=color); T(s,title,x+0.1,1.23,2.8,0.3,sz=12,b=True,c=WH)
    R(s,x,1.58,3.0,3.15,fi=WH,li=color); y=1.65
    for item in items: T(s,"• "+item,x+0.12,y,2.75,0.28,sz=10,c=DK); y+=0.38
    x+=3.25
print('S21 done')
op.save(O); print(f'Saved {len(op.slides)} slides')
