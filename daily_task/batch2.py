#!/usr/bin/env python3
"""Add new slides S17-S19 (batch 2 of 3)"""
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
LB=C(0xE8,0xF4,0xFF); LR=C(0xFF,0xF5,0xF5); LO=C(0xFF,0xF8,0xF0)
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
def c3(sh,lx,ty,w,h,co,ti,items):
    R(sh,lx,ty,w,0.35,fi=co); T(sh,ti,lx+0.1,ty+0.04,w-0.15,0.28,sz=11,b=True,c=WH)
    R(sh,lx,ty+0.35,w,h-0.35,fi=WH,li=co); L(sh,items,lx+0.1,ty+0.4,w-0.15,ds=9.5)
def NS(): return op.slides.add_slide(bl)
# S17: DCP率
s=NS(); R(s,0,0,10,5.7,fi=WH); SN(s,"03")
T(s,"核心認知①：DCP率 = 當場逼單",1.1,0.18,8.5,0.55,sz=20,b=True,c=DK)
T(s,"線上教育+電銷 · 客戶已坐在電腦前 · 沒有當場逼單 = 跟進失敗",1.1,0.7,8.5,0.35,sz=11,c=GY)
R(s,0.3,1.08,9.4,0.05,fi=BL)
R(s,0.3,1.2,9.4,1.25,fi=LR,li=RD)
L(s,[("❌ 舊認知：",True,RD,13),("客戶說考慮下 = 正常，繼續跟進就好了",False,DK,11),"",("✅ 新認知：",True,GR,13),("「客戶已經坐在電腦前上完了體驗課，這個時間沒有逼單 = CC的動作問題」",False,DK,11),("（能力問題：知不知點逼）×（動作問題：有無課後10-15分鐘內跟進）」",False,DK,11)],0.45,1.25,9.1,ds=11)
c3(s,0.3,2.58,4.5,1.8,BL,"對團隊的教練價值",["DCP=0% → 不是家長問題，是SOP問題","建立「課後10分鐘必跟進」動作固化","1對1陪訪練單，拆解逼單動作細節","余子龍首撥間隔0.99h → 標杆參考","DCP率×應到課率×轉化率 = 指標鐵三角"])
R(s,5.1,2.58,4.6,0.35,fi=OR); T(s,"指標關聯鏈",5.25,2.61,4.3,0.28,sz=12,b=True,c=WH)
R(s,5.1,2.93,4.6,1.45,fi=LO,li=OR)
L(s,["約課數 → 到課數 → 轉化數 → 報名數","  (CC控)      (DCP率)    (跟進)      (GMV)","",("「劉金雅GMV=0：能力問題 vs 動作問題」",True,RD,11)],5.25,3.0,4.4,ds=11)
x=0.3
for nm,std in[("DCP率","≥20%"),("應到課率","≥75%"),("到課轉化率","≥25%"),("首撥間隔","<2h"),("T+0/T+1/T+2","≥30%")]:
    R(s,x,4.92,1.8,0.28,fi=WH,li=BL); T(s,nm,x+0.05,4.94,1.0,0.24,sz=10,b=True,c=BL)
    T(s,std,x+1.0,4.94,0.75,0.24,sz=10,b=True,c=DK); x+=1.9
R(s,0.3,4.55,9.4,0.32,fi=DK); T(s,"核心指標達標標準",0.45,4.58,9.1,0.26,sz=12,b=True,c=WH)
print('S17 done')
# S18: 銷售三性+死單破解
s=NS(); R(s,0,0,10,5.7,fi=WH); SN(s,"03")
T(s,"核心認知②：銷售方法論",1.1,0.18,8.5,0.55,sz=20,b=True,c=DK)
T(s,"三性話術 x 決策人判斷 x 死單破解",1.1,0.7,8.5,0.35,sz=11,c=GY)
R(s,0.3,1.08,9.4,0.05,fi=BL)
R(s,0.3,1.2,9.4,0.38,fi=LR)
L(s,[("三性核心：「家長為什麼要現在報名？為什麼一定要報你們？」",True,RD,12)],0.45,1.25,9.1,ds=12)
x=0.3
for co,ti,items in[(RD,"① 重要性",["「Band 1和Band 3差距有多大？Band 1」","一屆20幾人考上港大，Band 3可能冇一個」","3-6歲大腦黃金期，投資效果將來3-5倍」"]),(OR,"② 緊迫性",["「K3面試：圖形推理、排序題現在就要準備」","「呈分試小五下學期開始，數學權重最高」","「現在不學，到時臨急抱佛腳就太遲了」"]),(GR,"③ 有效性",["「50萬付費學員驗證效果，靠的是口碑」","「我們不是普通補習，而是培養思維能力」","「見到陌生題目唔會驚，呢個先係最值錢的」"])]:
    R(s,x,1.68,3.0,0.35,fi=co); T(s,ti,x+0.1,1.71,2.8,0.28,sz=12,b=True,c=WH)
    R(s,x,2.03,3.0,0.92,fi=WH,li=co); L(s,items,x+0.1,2.08,2.8,ds=10); x+=3.2
c3(s,0.3,3.08,4.5,1.85,BL,"決策人判斷三步",[("第一步：開場判斷",True,BL,10),"「今日媽咪定爹哋陪小朋友上課？」",("第二步：協調評估",True,BL,10),"「爹哋主要關心效果/時間/價格？」",("第三步：主動跟進",True,BL,10),"「我可以今晚打電話俾爹哋介紹課程」"])
c3(s,5.1,3.08,4.6,1.85,RD,"死單破解五步",[("① 真誠問",True,RD,10),"「如果問題能解決，你會考慮嗎？」",("② 舉例子",True,RD,10),"「有家長解答三個問題後當場報了」",("③ 低風險鎖定",True,RD,10),"「先報短期，4節課鑑賞期，唔滿意可退」",("④ 封殺退路",True,RD,10),"「今日報名可鎖定今個月優惠名額」",("⑤ 鎖定時間",True,RD,10),"「今晚發總結，明晚我再打俾你」"])
print('S18 done')
# S19: 香港升學課程對照表
s=NS(); R(s,0,0,10,5.7,fi=WH); SN(s,"03")
T(s,"核心認知③：香港升學 x 課程對照",1.1,0.18,8.5,0.55,sz=20,b=True,c=DK)
T(s,"家長高頻問題：「你哋和學校學的一樣嗎？」",1.1,0.7,8.5,0.35,sz=11,c=GY)
R(s,0.3,1.08,9.4,0.05,fi=BL)
R(s,0.3,1.15,9.4,0.48,fi=LB)
L(s,[("標準答法：「我們的課程和香港學校同步，但更系統、更超前。」",False,DK,11),("香港學校教什麼我們都有，而且我們教的是方法，不只是計算。比如P1，我們S4已經學破十法。」",False,DK,11)],0.45,1.2,9.1,ds=11)
for hdr,lx,w in[("香港年級",0.3,2.3),("豌豆級別",2.65,1.8),("香港學校內容",4.5,2.8),("豌豆領先點",7.35,2.35)]:
    R(s,lx,1.78,w,0.38,fi=BL); T(s,hdr,lx+0.08,1.81,w-0.12,0.3,sz=11,b=True,c=WH)
y=2.21
for i,(hk,wz,hk_c,wz_a) in enumerate([("K1-K2","S1-S2","10以內數認知、比較大小/長短","更系統，有推理維度"),("K3","S2-S3","20以內數感、基本加減","超前1年"),("P1","S3-S4","10-100以內計算、破十法","超前1年，學方法"),("P2","S5-S6","乘除法、分數初步","超前且有奧數維度"),("P3+","S7-S9","備考呈分試/港澳盃/華夏盃","奧數/面試準備")]):
    bg=C(0xF0,0xF5,0xFF) if i%2==0 else WH
    for lx,w,tx,lc in[(0.3,2.3,hk,DK),(2.65,1.8,wz,BL),(4.5,2.8,hk_c,DK),(7.35,2.35,wz_a,GR)]:
        R(s,lx,y,w,0.42,fi=bg); T(s,tx,lx+0.08,y+0.06,w-0.12,0.32,sz=10,c=lc)
    y+=0.44
R(s,0.3,4.45,9.4,0.55,fi=YL)
L(s,[("教練工作價值：判斷家長需求層次 -> 對應課程推薦 -> 精準逼單位點 -> 提升DCP率",True,DK,12)],0.45,4.5,9.1,ds=12)
print('S19 done')
op.save(O); print(f'Saved {len(op.slides)} slides')
