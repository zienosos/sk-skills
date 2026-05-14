#!/usr/bin/env python3
"""Add new slides S12-S16 (batch 1 of 3)"""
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
def c4(sh,lx,ty,w,h,co,ti,items):
    R(sh,lx,ty,w,0.38,fi=co); T(sh,ti,lx+0.1,ty+0.05,w-0.15,0.3,sz=12,b=True,c=WH)
    R(sh,lx,ty+0.38,w,h-0.38,fi=WH,li=co); L(sh,items,lx+0.12,ty+0.45,w-0.2,ds=10)
def NS(): return op.slides.add_slide(bl)
# S12: FAQ案例①③
s=NS(); R(s,0,0,10,5.7,fi=WH); SN(s,"02")
T(s,"銷售實戰FAQ處理案例",1.1,0.18,8.5,0.55,sz=20,b=True,c=DK)
T(s,"異議處理是成交的關鍵一步",1.1,0.72,8.5,0.35,sz=11,c=GY)
R(s,0.3,1.08,9.4,0.05,fi=BL)
c4(s,0.3,1.2,4.4,1.5,BL,"案例① 家長要求送多兩堂",["理解：三種情況——壓價/著數/試多","對症：塑造價值 + 給台階 + 時間壓迫","底層：讓家長覺得自己贏了"])
c4(s,5.1,1.2,4.6,1.5,OR,"案例② 家長話要比較其他課程",["核心：引導正確比較維度","維度：師資/互動性/升學成果","話術：「你比較邊幾間？我幫你分析」"])
c4(s,0.3,2.85,4.4,1.35,PU,"案例③ 面對「豆包都比你好用」",["輕鬆化解，笑住回應","用案例說話：「你試下問下豆包」","底層：持續用實際能力建立信任"])
c4(s,5.1,2.85,4.6,1.35,GR,"處理任何異議的核心框架",["① 先理解：顧慮背後反映咗乜？","② 再認同：肯定顧慮係合理嘅","③ 後給方案：對應處理 + 封殺退路"])
print('S12 done')
# S13: FAQ案例④⑤+決策人+死單破解
s=NS(); R(s,0,0,10,5.7,fi=WH); SN(s,"02")
T(s,"銷售實戰FAQ處理案例（續）",1.1,0.18,8.5,0.55,sz=20,b=True,c=DK)
R(s,0.3,1.08,9.4,0.05,fi=BL)
c4(s,0.3,1.2,4.4,1.7,BL,"案例④ 家長話要同爸爸商量",["原因：真正商量/借口拖延/無決策權","策略：讚賞負責 + 給資訊 + 問時間","教練話術：「先生最關心咩嘢？」","跟進：當日或次日，唔好等幾日"])
c4(s,5.1,1.2,4.6,1.7,RD,"案例⑤ 家長話價格太貴",["先了解：拆解「貴」背後的擔憂","價值拆解：師資+教材+服務","經濟方案：分期/小課包/特殊優惠","底層：價格異議背後係價值認知"])
R(s,0.3,3.1,9.4,0.48,fi=YL)
L(s,[("核心原則：每一個異議背後都有一個未解決的問題",True,DK,12),("TOP sales唔係答問題答得最多，係幫家長做決定做得最好",False,DK,11)],0.45,3.15,9.1,ds=11)
c4(s,0.3,3.75,4.4,1.25,PU,"決策人判斷三步",["第一步：「今日媽咪定爹哋陪上課？」","第二步：「爹哋主要關心效果/時間/價格？」","第三步：「我可以今晚打電話俾爹哋介紹」"])
c4(s,5.1,3.75,4.6,1.25,OR,"死單破解五步",["① 真誠問：「問題能解決，會考慮嗎？」","② 舉例子：「有家長解答後當場報了」","③ 低風險：「4節課鑑賞期，唔滿意可退」","④ 封殺退路：「今日鎖定優惠名額」"])
print('S13 done')
# S14: 學習彙報
s=NS(); R(s,0,0,10,5.7,fi=WH); SN(s,"03",0.3,0.5)
T(s,"學習彙報",1.1,0.52,8.5,0.7,sz=28,b=True,c=DK)
T(s,"今日所学 x 我的认知升级",1.1,1.18,8.5,0.4,sz=13,c=GY)
R(s,0.3,1.72,2.5,0.06,fi=BL)
T(s,"6大模組 · 13份文件",0.3,1.92,8.5,0.4,sz=12,c=GY)
mods=[(BL,"01","產品知識","S1-S9 × K1-P3 × DSE × 課包"),(OR,"02","銷售方法論","報價策略 × 銷售三性 × DCP率"),(PU,"03","香港升學","呈分試 × 幼升小 × Band1攻略"),(GR,"04","團隊教練","教練對話 × 問題診斷 × 干預"),(RD,"05","同行競品","學而思 × MathConcept × 學林"),(DK,"06","指標體系","DCP率 × 應到課率 × 轉化率")]
for (lx,ly),(co,nm,ti,de) in zip([(0.3,2.3),(3.45,2.3),(6.6,2.3),(0.3,3.95),(3.45,3.95),(6.6,3.95)],mods):
    R(s,lx,ly,2.95,0.38,fi=co); T(s,nm,lx+0.08,ly+0.04,0.4,0.3,sz=14,b=True,c=WH)
    T(s,ti,lx+0.5,ly+0.04,2.35,0.3,sz=12,b=True,c=WH)
    R(s,lx,ly+0.38,2.95,0.65,fi=WH,li=co); T(s,de,lx+0.12,ly+0.44,2.7,0.55,sz=10,c=GY)
print('S14 done')
# S15: 課程體系
s=NS(); R(s,0,0,10,5.7,fi=WH); SN(s,"03")
T(s,"課程體系（S1-S9）· 香港升學對照",1.1,0.18,8.5,0.55,sz=18,b=True,c=DK)
T(s,"年齡 x 級別 x 核心內容 x 升學價值",1.1,0.7,8.5,0.35,sz=11,c=GY)
R(s,0.3,1.08,9.4,0.05,fi=BL)
for co,ti,lx,items in[(BL,"S1-S3  思維啟蒙（3-6歲）",0.3,["K1-K2（S1）：10以內數認知、比較大小","K3（S2）：20以內數感、基本加減","P1上（S3）：破十法、兩位數加減","幼升小面試：圖形/排序/邏輯","超前香港學校1年"]),(OR,"S4-S6  夯實能力（6-9歲）",3.4,["P1下（S4）：破十法、20以內乘除","P2上（S5）：千以內乘除、分數初步","P2下-P3（S6）：分數運算、面積周長","呈分試數學權重最高","港澳盃/華夏盃奧數起步"]),(PU,"S7-S9  呈分試衝刺（9-12歲）",6.5,["P4+（S7-S9）：備考呈分試","中一入學試準備","港澳盃/華夏盃/奧數集訓","Band 1中學衝刺","DSE數學搶分"])]:
    R(s,lx,1.2,2.9,0.38,fi=co); T(s,ti,lx+0.1,1.23,2.7,0.3,sz=11,b=True,c=WH)
    R(s,lx,1.58,2.9,1.2,fi=WH,li=co); L(s,items,lx+0.1,1.63,2.7,ds=10)
R(s,0.3,2.95,9.4,0.35,fi=DK); T(s,"香港升學時間線",0.45,2.98,9.1,0.28,sz=12,b=True,c=WH)
x=0.3
for st,ev,de,co in[("K3（5-6歲)","幼升小面試","圖形推理/排序/邏輯題",BL),("P3（8-9歲)","奧數起步","港澳盃/華夏盃報名",OR),("P5下（11歲)","首次呈分試","數學權重最高",GR),("P6（12歲)","升中派位","Band 1/2/3決定命運",PU)]:
    R(s,x,3.37,2.25,0.35,fi=co); T(s,ev,x+0.1,3.4,2.05,0.28,sz=10,b=True,c=WH)
    R(s,x,3.72,2.25,0.65,fi=WH,li=co); L(s,[st,de],x+0.1,3.77,2.05,ds=9); x+=2.4
R(s,0.3,4.52,9.4,0.6,fi=LB,li=BL)
L(s,[("DSE（香港高考）升學利器：",True,BL,12),("可申請香港22所高等院校 + 英澳加290所 + 內地132所重點高校（985/211）",False,DK,11)],0.45,4.57,9.1,ds=11)
print('S15 done')
# S16: 港澳課包配置
s=NS(); R(s,0,0,10,5.7,fi=WH); SN(s,"03")
T(s,"港澳課包配置 · 報價策略",1.1,0.18,8.5,0.55,sz=20,b=True,c=DK)
T(s,"分渠道 x 分客戶 x 核心原則",1.1,0.7,8.5,0.35,sz=11,c=GY)
R(s,0.3,1.08,9.4,0.05,fi=BL)
R(s,0.3,1.2,4.5,0.38,fi=BL); T(s,"港澳課包（最新）",0.45,1.23,4.2,0.3,sz=12,b=True,c=WH)
R(s,0.3,1.58,4.5,2.35,fi=WH,li=BL)
L(s,[("13888元 · 148課時    （旗艦）",True,BL,11),"普通課138+贈課20+打卡獎勵77 | 有效16個月，休學2次，試學4節","",("8888元 · 88課時      （主流）",True,BL,11),"普通課80+贈課8+打卡獎勵41 | 有效12個月，休學1次，試學4節","",("5888元 · 48課時      （入門）",True,BL,11),"普通課48+贈課5+打卡獎勵25 | 有效9個月，休學1次，試學4節"],0.45,1.63,4.2,ds=10)
R(s,5.1,1.2,4.6,0.38,fi=OR); T(s,"分渠道報價",5.25,1.23,4.3,0.3,sz=12,b=True,c=WH)
R(s,5.1,1.58,4.6,1.5,fi=WH,li=OR)
L(s,[("主投+轉介紹：",True,OR,11),"直接給大課包（13888/8888），不發小課包",("輔投（看聊感）：",True,OR,11),"聊感好→只發大；聊感一般→三個都發",("港澳台（一週一次）：",True,OR,11),"三方案：9688/6648/4158，試聽當天再減"],5.25,1.63,4.4,ds=10)
R(s,5.1,3.2,4.6,0.38,fi=PU); T(s,"A/B/C 客戶分類",5.25,3.23,4.3,0.3,sz=12,b=True,c=WH)
R(s,5.1,3.58,4.6,1.1,fi=WH,li=PU)
L(s,[("A類（高意向）：",True,PU,11),"直接推大課包，鎖定今日優惠",("B類（糾結價）：",True,PU,11),"兩個方案對比，突出今日限定",("C類（港澳一週一次）：",True,PU,11),"三個方案全發，強調時間靈活性"],5.25,3.63,4.4,ds=10)
R(s,0.3,4.85,9.4,0.55,fi=YL)
L(s,[("核心原則：報價前必須先鋪墊活動力度，讓家長知道「為什麼非得今天報名」",True,DK,12)],0.45,4.9,9.1,ds=12)
print('S16 done')
op.save(O); print(f'Saved {len(op.slides)} slides')
