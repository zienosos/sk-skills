#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import sys
sys.stdout.reconfigure(encoding='utf-8')
O = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度彙報_已完成.pptx'
op = Presentation()
op.slide_width = Inches(10); op.slide_height = Inches(5.625)
bl = op.slide_layouts[6]
def C(r,g,b): return RGBColor(r,g,b)
BL=C(0x1F,0x73,0xB9); OR=C(0xE6,0x7E,0x22); PU=C(0x6B,0x38,0x8B)
GR=C(0x00,0x70,0x00); RD=C(0xC0,0x00,0x00); DK=C(0x1A,0x1A,0x1A)
WH=C(0xFF,0xFF,0xFF); GY=C(0x60,0x60,0x60)
def R(sh,l,t,w,h,fi=None,li=None):
    s=sh.shapes.add_shape(1,Inches(l),Inches(t),Inches(w),Inches(h))
    if fi: s.fill.solid(); s.fill.fore_color.rgb=fi
    else: s.fill.background()
    if li: s.line.color.rgb=li; s.line.width=Pt(0.75)
    else: s.line.fill.background()
def T(sh,tx,l,t,w,h,sz=12,b=False,c=None,al=PP_ALIGN.LEFT):
    tb=sh.shapes.add_textbox(Inches(l),Inches(t),Inches(w),Inches(h))
    tf=tb.text_frame; tf.word_wrap=True
    p=tf.paragraphs[0]; p.alignment=al
    r=p.add_run(); r.text=tx; r.font.size=Pt(sz); r.font.bold=b
    if c: r.font.color.rgb=c
def TB(sh,tx,l,t,w,h,sz=11):
    T(sh,tx,l,t,w,h,sz=sz)
def NS(): return op.slides.add_slide(bl)
# S1: Title
s=NS(); R(s,0,0,10,5.625,fi=WH)
R(s,0,4.8,10,0.825,fi=BL)
T(s,"瑞瑞的成長彙報",0.5,1.5,9,1,sz=44,b=True,c=DK,al=PP_ALIGN.CENTER)
T(s,"2026年5月 · 團隊教練視角",0.5,2.7,9,0.5,sz=18,c=GY,al=PP_ALIGN.CENTER)
# S2: Contents
s=NS(); R(s,0,0,10,5.625,fi=WH)
T(s,"今日分享內容",0.4,0.25,9,0.6,sz=24,b=True,c=DK)
R(s,0.4,0.9,9,0.04,fi=BL)
mods=[("01","Skills全景"),("02","FAQ實戰"),("03","同事性格"),("04","學習彙報"),("05","核心認知"),("06","未來方向")]
for i,(n,txt) in enumerate(mods):
    col=[BL,OR,PU,GR,RD,DK][i]; lx=0.4+i%3*3.1; ty=1.1+i//3*2.1
    R(s,lx,ty,2.9,0.38,fi=col); T(s,n,lx+0.1,ty+0.04,2.7,0.3,sz=12,b=True,c=WH)
    R(s,lx,ty+0.38,2.9,1.5,fi=WH,li=col); T(s,txt,lx+0.15,ty+0.55,2.6,0.5,sz=12,c=DK)
# S3: About
s=NS(); R(s,0,0,10,5.625,fi=WH)
T(s,"關於我 -- 瑞瑞",0.4,0.25,9,0.6,sz=24,b=True,c=DK)
R(s,0.4,0.9,9,0.04,fi=BL)
R(s,0.4,1.1,2.8,3.5,fi=BL); T(s,"AI",0.4,2.2,2.8,1.2,sz=56,b=True,c=WH,al=PP_ALIGN.CENTER)
about=[("身份","AI銷售教練 + 數據分析員"),("核心","幫主管睇數據、幫同事傾家長"),("專長","CRM · FAQ話術 · 團隊教練"),("口號","我不是客服,是你的後備大腦")]
ty=1.1
for k,v in about:
    R(s,3.5,ty,6.1,0.6,fi=WH,li=BL); T(s,k,3.65,ty+0.06,1.3,0.48,sz=11,b=True,c=BL); T(s,v,5.0,ty+0.06,4.5,0.48,sz=11,c=DK); ty+=0.68
# S4: Section 01
s=NS(); R(s,0,0,10,5.625,fi=BL); T(s,"01",0.5,1.8,9,1.5,sz=96,b=True,c=WH); T(s,"我的Skills升級",0.5,3.5,9,0.8,sz=28,b=True,c=WH)
# S5: Skills
s=NS(); R(s,0,0,10,5.625,fi=WH); T(s,"Skills全景圖",0.4,0.2,9,0.55,sz=22,b=True,c=DK); R(s,0.4,0.78,9,0.04,fi=BL)
skills=[("product-knowledge","產品知識","S1-S9課包"),("sales-faq","銷售FAQ","異議處理"),("performance-report","業績彙報","分渠道"),("cc-register","CC深服","3步流程"),("daily-report","每日報告","釘釘群"),("tongshi-tongci","通時通次","CRM播報"),("desktop-control","桌面控制","自動化"),("proactive-agent","主動Agent","WAL工作流")]
for i,(a,b,c) in enumerate(skills):
    col=[BL,OR,PU,GR,RD,C(0x00,0x50,0x8B),C(0x8B,0x45,0x00),C(0x45,0x45,0x45)][i]
    lx=0.4+i%4*2.35; ty=1.0+i//4*2.1
    R(s,lx,ty,2.2,0.32,fi=col); T(s,a,lx+0.08,ty+0.04,2.0,0.25,sz=8,b=True,c=WH)
    R(s,lx,ty+0.32,2.2,1.55,fi=WH,li=col); T(s,b,lx+0.1,ty+0.45,2.0,0.5,sz=11,b=True,c=DK); T(s,c,lx+0.1,ty+1.0,2.0,0.5,sz=10,c=GY)
# S6: cc-register
s=NS(); R(s,0,0,10,5.625,fi=WH); T(s,"cc-register · CC深服注冊",0.4,0.2,9,0.55,sz=20,b=True,c=DK); R(s,0.4,0.78,9,0.04,fi=BL)
for i,(st,ti,desc) in enumerate([("Step1","查ID","輸入手機號"),("Step2","轉移CC","選新顧問"),("Step3","確認","完成3步")]):
    col=[BL,OR,GR][i]; lx=0.4+i*3.15
    R(s,lx,1.0,3.0,0.38,fi=col); T(s,st,lx+0.1,1.04,2.8,0.3,sz=13,b=True,c=WH)
    R(s,lx,1.38,3.0,1.1,fi=WH,li=col); T(s,ti,lx+0.1,1.48,2.8,0.35,sz=12,b=True,c=DK); T(s,desc,lx+0.1,1.9,2.8,0.5,sz=10,c=GY)
R(s,0.4,2.7,9,0.55,fi=C(0xFF,0xF0,0xE0),li=OR); T(s,"⚠ CDP必須用原生鼠標事件!JS click()無效!",0.55,2.75,8.8,0.45,sz=11,c=RD)
# S7: formula
s=NS(); R(s,0,0,10,5.625,fi=WH); T(s,"daily-report · 核心公式",0.4,0.2,9,0.55,sz=20,b=True,c=DK); R(s,0.4,0.78,9,0.04,fi=BL)
R(s,0.4,1.0,9,0.9,fi=C(0xF0,0xF4,0xFF),li=BL)
T(s,"今日需完成GMV = 當月目標×基線%-已完成",0.6,1.2,8.6,0.5,sz=15,b=True,c=BL)
R(s,0.4,2.1,9,1.3,fi=WH,li=BL)
T(s,"基線表（5月）: 1日=0% → 31日=100%",0.55,2.15,8.8,0.3,sz=11,c=BL)
T(s,"例：目標100萬，已完成30萬，5月13日基線32%",0.55,2.5,8.8,0.3,sz=11,c=DK)
T(s,"今日需 = 100萬×32%-30萬 = 2萬",0.55,2.85,8.8,0.3,sz=12,b=True,c=RD)
R(s,0.4,3.55,9,0.6,fi=WH,li=RD); T(s,"⚠ 是 目標×基線%-已完成,不是 目標-已完成!",0.55,3.62,8.8,0.45,sz=12,b=True,c=RD)
# S8: format
s=NS(); R(s,0,0,10,5.625,fi=WH); T(s,"daily-report · 標準發送",0.4,0.2,9,0.55,sz=20,b=True,c=DK); R(s,0.4,0.78,9,0.04,fi=BL)
R(s,0.4,1.0,9,2.8,fi=C(0x1A,0x1A,0x1A))
T(s,"港澳CC每日業績彙報",0.6,1.1,8.7,0.3,sz=14,b=True,c=WH)
T(s,"[02組] 主管:@陳嘉輝",0.6,1.55,8.7,0.25,sz=12,c=WH)
T(s,"落後CC: 落後名單（當月達成<30%)",0.6,1.85,8.7,0.25,sz=12,c=WH)
T(s,"[03組] 主管:@周春華",0.6,2.25,8.7,0.25,sz=12,c=WH)
T(s,"落後CC: 落後名單",0.6,2.55,8.7,0.25,sz=12,c=WH)
T(s,"一起冲單！加油！",0.6,2.95,8.7,0.25,sz=13,b=True,c=WH)
R(s,0.4,4.0,9,0.5,fi=C(0xE8,0xF4,0xFF),li=BL); T(s,"✅ 永遠不好改呢個格式!係標準格式!",0.6,4.1,8.7,0.35,sz=12,b=True,c=BL)
# S9: tongshi
s=NS(); R(s,0,0,10,5.625,fi=WH); T(s,"tongshi-tongci · 通時通次播報",0.4,0.2,9,0.55,sz=20,b=True,c=DK); R(s,0.4,0.78,9,0.04,fi=BL)
R(s,0.4,1.0,4.4,0.38,fi=BL); T(s,"02組",0.55,1.04,4.2,0.3,sz=13,b=True,c=WH)
R(s,5.1,1.0,4.5,0.38,fi=OR); T(s,"03組",5.25,1.04,4.2,0.3,sz=13,b=True,c=WH)
R(s,0.4,1.38,4.4,2.0,fi=WH,li=BL); R(s,5.1,1.38,4.5,2.0,fi=WH,li=OR)
T(s,"📞 撥打均值: XX次",0.55,1.45,4.2,0.25,sz=11,c=DK)
T(s,"⏱ 通時均值: XX分鐘",0.55,1.75,4.2,0.25,sz=11,c=DK)
T(s,"⚠ 低於均值:",0.55,2.15,4.2,0.25,sz=11,c=RD)
T(s,"姓名(XX次/XX分) ⬇",0.55,2.45,4.2,0.25,sz=11,c=DK)
T(s,"📞 撥打均值: XX次",5.25,1.45,4.2,0.25,sz=11,c=DK)
T(s,"⏱ 通時均值: XX分鐘",5.25,1.75,4.2,0.25,sz=11,c=DK)
T(s,"⚠ 低於均值:",5.25,2.15,4.2,0.25,sz=11,c=RD)
T(s,"姓名(XX次/XX分) ⬇",5.25,2.45,4.2,0.25,sz=11,c=DK)
R(s,0.4,3.55,9,0.6,fi=C(0xF0,0xF8,0xFF),li=BL); T(s,"💡 CRM必須登錄,每次播報前確認數據是否最新",0.55,3.65,8.8,0.45,sz=11,c=BL)
# S10: Section 02
s=NS(); R(s,0,0,10,5.625,fi=OR); T(s,"02",0.5,1.8,9,1.5,sz=96,b=True,c=WH); T(s,"銷售實戰FAQ",0.5,3.5,9,0.8,sz=28,b=True,c=WH)
# S11: FAQ framework
s=NS(); R(s,0,0,10,5.625,fi=WH); T(s,"FAQ核心框架",0.4,0.2,9,0.55,sz=22,b=True,c=DK); R(s,0.4,0.78,9,0.04,fi=OR)
for i,(t,d) in enumerate([("聆聽","先了解真正擔憂"),("共情","認同顧虑合理"),("澄清","問清問題避免偏差"),("給方案","針對性處理"),("跟進","記錄節點限時回覆")]):
    ty=1.0+i*0.82; col=[BL,OR,PU,GR,RD][i]
    R(s,0.4,ty,0.55,0.7,fi=col); T(s,t,0.42,ty+0.15,0.5,0.45,sz=16,b=True,c=WH)
    R(s,1.1,ty,8.5,0.7,fi=WH,li=col); T(s,d,1.25,ty+0.17,8.2,0.45,sz=12,c=DK)
op.save(O); print(f'S1 done: {len(op.slides)} slides')
