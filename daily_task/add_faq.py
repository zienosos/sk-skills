#!/usr/bin/env python3
"""Add 2 FAQ slides at the end (will reorder later)"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
import sys
sys.stdout.reconfigure(encoding='utf-8')
O=r'C:\Users\wangzengzeng\Desktop\out.pptx'
op=Presentation(O); bl=op.slide_layouts[6]
def C(r,g,b): return RGBColor(r,g,b)
BL=C(0x1F,0x73,0xB9); RD=C(0xC0,0,0); OR=C(0xE6,0x7E,0x22)
GR=C(0,0x70,0); DK=C(0x1A,0x1A,0x1A); WH=C(0xFF,0xFF,0xFF); YL=C(0xFF,0xF0,0); PU=C(0x6B,0x38,0x8B)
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
def c4(sh,lx,ty,w,h,co,ti,items):
    R(sh,lx,ty,w,0.38,fi=co); T(sh,ti,lx+0.1,ty+0.05,w-0.15,0.3,sz=12,b=True,c=WH)
    R(sh,lx,ty+0.38,w,h-0.38,fi=WH,li=co); L(sh,items,lx+0.12,ty+0.45,w-0.2,ds=10)
def NS(): return op.slides.add_slide(bl)
s=NS(); R(s,0,0,10,5.7,fi=WH); SN(s,"02")
T(s,"銷售實戰FAQ處理案例",1.1,0.18,8.5,0.55,sz=20,b=True,c=DK)
T(s,"異議處理是成交的關鍵一步",1.1,0.72,8.5,0.35,sz=11,c=RGBColor(0x60,0x60,0x60))
R(s,0.3,1.08,9.4,0.05,fi=BL)
c4(s,0.3,1.2,4.4,1.5,BL,"案例① 家長要求送多兩堂",["理解：三種情況——壓價/著數/試多","對症：塑造價值 + 給台階 + 時間壓迫","底層：讓家長覺得自己贏了"])
c4(s,5.1,1.2,4.6,1.5,OR,"案例② 家長話要比較其他課程",["核心：引導正確比較維度","維度：師資/互動性/升學成果","話術：「你比較邊幾間？我幫你分析」"])
c4(s,0.3,2.85,4.4,1.35,PU,"案例③ 面對「豆包都比你好用」",["輕鬆化解，笑住回應","用案例說話：「你試下問下豆包」","底層：持續用實際能力建立信任"])
c4(s,5.1,2.85,4.6,1.35,GR,"處理任何異議的核心框架",["① 先理解：顧慮背後反映咗乜？","② 再認同：肯定顧慮係合理嘅","③ 後給方案：對應處理 + 封殺退路"])
print('FAQ1 done')
s=NS(); R(s,0,0,10,5.7,fi=WH); SN(s,"02")
T(s,"銷售實戰FAQ處理案例（續）",1.1,0.18,8.5,0.55,sz=20,b=True,c=DK)
R(s,0.3,1.08,9.4,0.05,fi=BL)
c4(s,0.3,1.2,4.4,1.7,BL,"案例④ 家長話要同爸爸商量",["原因：真正商量/借口拖延/無決策權","策略：讚賞負責 + 給資訊 + 問時間","教練話術：「先生最關心咩嘢？」","跟進：當日或次日，唔好等幾日"])
c4(s,5.1,1.2,4.6,1.7,RD,"案例⑤ 家長話價格太貴",["先了解：拆解「貴」背後的擔憂","價值拆解：師資+教材+服務","經濟方案：分期/小課包/特殊優惠","底層：價格異議背後係價值認知"])
R(s,0.3,3.1,9.4,0.48,fi=YL)
L(s,[("核心原則：每一個異議背後都有一個未解決的問題",True,DK,12),("TOP sales唔係答問題答得最多，係幫家長做決定做得最好",False,DK,11)],0.45,3.15,9.1,ds=11)
c4(s,0.3,3.75,4.4,1.25,PU,"決策人判斷三步",["第一步：「今日媽咪定爹哋陪上課？」","第二步：「爹哋主要關心效果/時間/價格？」","第三步：「我可以今晚打電話俾爹哋介紹」"])
c4(s,5.1,3.75,4.6,1.25,OR,"死單破解五步",["① 真誠問：「問題能解決，會考慮嗎？」","② 舉例子：「有家長解答後當場報了」","③ 低風險：「4節課鑑賞期，唔滿意可退」","④ 封殺退路：「今日鎖定優惠名額」"])
print('FAQ2 done')
op.save(O); print(f'Saved {len(op.slides)} slides')
