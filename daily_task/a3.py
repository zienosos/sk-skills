#!/usr/bin/env python3
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import sys
sys.stdout.reconfigure(encoding='utf-8')
O = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度彙報_已完成.pptx'
op = Presentation(O)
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
def T(sh,tx,l,t,w,h,sz=12,b=False,c=None,al=None):
    tb=sh.shapes.add_textbox(Inches(l),Inches(t),Inches(w),Inches(h))
    tf=tb.text_frame; tf.word_wrap=True
    p=tf.paragraphs[0]; r=p.add_run(); r.text=tx; r.font.size=Pt(sz); r.font.bold=b
    if c: r.font.color.rgb=c
    if al: p.alignment=al
def NS(): return op.slides.add_slide(bl)
# S22: Learning map
s=NS(); R(s,0,0,10,5.625,fi=WH)
T(s,"學習地圖：6大模組 × 13份文件",0.4,0.2,9,0.55,sz=20,b=True,c=DK)
R(s,0.4,0.78,9,0.04,fi=GR)
mods=[("01","產品知識","S1-S9 · K1-P3 · DSE · 課包"),("02","銷售方法論","報價策略 · 銷售三性 · DCP率"),("03","香港升學","呈分試 · 幼升小 · Band1攻略"),("04","團隊教練","教練對話 · 問題診斷"),("05","同行競品","學而思 · MathConcept"),("06","指標體系","DCP率 · 應到課率")]
for i,(n,t1,t2) in enumerate(mods):
    col=[BL,OR,PU,GR,RD,DK][i]; lx=0.4+i%3*3.1; ty=1.0+i//3*2.2
    R(s,lx,ty,2.9,0.38,fi=col); T(s,n,lx+0.1,ty+0.04,2.7,0.28,sz=12,b=True,c=WH)
    R(s,lx,ty+0.38,2.9,1.6,fi=WH,li=col)
    T(s,t1,lx+0.15,ty+0.48,2.6,0.5,sz=12,b=True,c=DK)
    T(s,t2,lx+0.15,ty+1.05,2.6,0.5,sz=10,c=GY)
# S23: DCP率
s=NS(); R(s,0,0,10,5.625,fi=WH)
T(s,"核心認知①：DCP率 = 當場逼單",0.4,0.2,9,0.55,sz=20,b=True,c=DK)
T(s,"線上教育+電銷 · 客戶已坐在電腦前 · 沒有當場逼單 = 跟進失敗",0.4,0.75,9,0.35,sz=11,c=GY)
R(s,0.4,1.15,9,0.04,fi=BL)
R(s,0.4,1.2,4.5,1.1,fi=RD); T(s,"❌ 舊認知",0.55,1.25,4.2,0.28,sz=13,b=True,c=WH)
T(s,"客戶說考慮下 = 正常，繼續跟進就好了",0.55,1.6,4.2,0.45,sz=11,c=WH)
R(s,5.1,1.2,4.5,1.1,fi=GR); T(s,"✅ 新認知",5.25,1.25,4.2,0.28,sz=13,b=True,c=WH)
T(s,"客戶已坐在電腦前上完了體驗課，呢個時間沒有逼單 = CC的動作問題",5.25,1.6,4.2,0.45,sz=11,c=WH)
R(s,0.4,2.45,9,0.38,fi=C(0xFF,0xF0,0x00))
T(s,"兩層問題分開：能力問題（知唔知點逼）× 動作問題（有冇課後10-15分鐘內跟進）",0.55,2.48,8.8,0.3,sz=11,b=True,c=DK)
R(s,0.4,3.0,9,1.65,fi=WH,li=BL)
T(s,"我的行動：",0.55,3.08,8.8,0.3,sz=12,b=True,c=BL)
T(s,"① 建立SOP機制（課後10分鐘必跟進）",0.55,3.4,8.8,0.25,sz=11,c=DK)
T(s,"② 1對1陪訪練單（主管陪練逼單動作）",0.55,3.65,8.8,0.25,sz=11,c=DK)
T(s,"③ 識別劉金雅GMV=0的根因（能力問題 vs 動作問題）",0.55,3.9,8.8,0.25,sz=11,c=DK)
R(s,0.4,4.8,9,0.38,fi=C(0xE8,0xF4,0xFF),li=BL)
T(s,"教練價值：DCP=0%唔係家長問題，是SOP問題，余子龍首撥間隔0.99h係標杆參考",0.55,4.83,8.8,0.3,sz=11,c=BL)
# S24: 港澳課包配置
s=NS(); R(s,0,0,10,5.625,fi=WH)
T(s,"核心認知②：港澳課包配置 × 報價策略",0.4,0.2,9,0.55,sz=18,b=True,c=DK)
R(s,0.4,0.78,9,0.04,fi=BL)
R(s,0.4,1.0,4.5,0.38,fi=BL); T(s,"港澳課包",0.55,1.03,4.2,0.28,sz=12,b=True,c=WH)
R(s,0.4,1.38,4.5,2.35,fi=WH,li=BL)
T(s,"旗艦: 13888元 / 148課時 (普通138+贈20+打卡77)",0.55,1.43,4.2,0.25,sz=11,b=True,c=BL)
T(s,"主流: 8888元 / 88課時 (普通80+贈8+打卡41)",0.55,1.7,4.2,0.25,sz=10,c=DK)
T(s,"入門: 5888元 / 48課時 (普通48+贈5+打卡25)",0.55,1.95,4.2,0.25,sz=10,c=DK)
R(s,5.1,1.0,4.5,0.38,fi=OR); T(s,"分渠道報價",5.25,1.03,4.2,0.28,sz=12,b=True,c=WH)
R(s,5.1,1.38,4.5,2.35,fi=WH,li=OR)
T(s,"主投+轉介紹：直接給大課包（13888/8888）",5.25,1.43,4.2,0.25,sz=10,c=DK)
T(s,"輔投（看聊感）：聊感好→只發大；一般→三個都發",5.25,1.7,4.2,0.25,sz=10,c=DK)
T(s,"港澳台（一週一次）：三方案全發",5.25,1.95,4.2,0.25,sz=10,c=DK)
T(s,"A類（高意向）：直接推大課包",5.25,2.2,4.2,0.25,sz=10,c=OR)
T(s,"B類（糾結價格）：兩方案對比",5.25,2.45,4.2,0.25,sz=10,c=DK)
T(s,"C類（一週一次）：三個方案全發",5.25,2.7,4.2,0.25,sz=10,c=DK)
R(s,0.4,3.9,9.2,0.6,fi=C(0xFF,0xF0,0x00))
T(s,"核心原則：報價前必須先鋪墊活動力度，讓家長知道為什麼非得今天報名",0.55,3.98,8.8,0.4,sz=11,b=True,c=DK)
# S25: 香港升學課程對照
s=NS(); R(s,0,0,10,5.625,fi=WH)
T(s,"核心認知③：香港升學 × 課程對照",0.4,0.2,9,0.55,sz=18,b=True,c=DK)
R(s,0.4,0.78,9,0.04,fi=BL)
R(s,0.4,1.0,9,0.55,fi=C(0xE8,0xF4,0xFF),li=BL)
T(s,"我的標準答法：我們的課程和香港學校同步，但更系統、更超前。",0.55,1.05,8.8,0.45,sz=11,c=DK)
R(s,0.4,1.68,2.0,0.35,fi=DK); T(s,"香港年級",0.55,1.71,1.7,0.25,sz=11,b=True,c=WH)
R(s,2.6,1.68,1.6,0.35,fi=DK); T(s,"對應豌豆",2.7,1.71,1.4,0.25,sz=11,b=True,c=WH)
R(s,4.4,1.68,2.8,0.35,fi=DK); T(s,"香港學校內容",4.5,1.71,2.6,0.25,sz=11,b=True,c=WH)
R(s,7.4,1.68,2.2,0.35,fi=DK); T(s,"豌豆領先點",7.5,1.71,2.0,0.25,sz=11,b=True,c=WH)
rows=[("K1-K2","S1-S2","10以內數認知","更系統有推理"),("K3","S2-S3","20以內數感","超前1年"),("P1","S3-S4","10-100計算/破十法","超前1年"),("P2","S5-S6","乘除法分數","超前有奧數"),("P3+","S7-S9","備考呈分試","奧數面試")]
for i,(hk,wz,hk_c,wz_a) in enumerate(rows):
    bg=C(0xF0,0xF4,0xFF) if i%2==0 else WH; ty=2.06+i*0.5
    R(s,0.4,ty,2.0,0.45,fi=bg); T(s,hk,0.55,ty+0.07,1.7,0.3,sz=10,c=DK)
    R(s,2.6,ty,1.6,0.45,fi=bg); T(s,wz,2.7,ty+0.07,1.4,0.3,sz=10,c=BL)
    R(s,4.4,ty,2.8,0.45,fi=bg); T(s,hk_c,4.5,ty+0.07,2.6,0.3,sz=10,c=DK)
    R(s,7.4,ty,2.2,0.45,fi=bg); T(s,wz_a,7.5,ty+0.07,2.0,0.3,sz=10,c=GR)
R(s,0.4,4.68,9.2,0.55,fi=C(0xFF,0xF0,0x00))
T(s,"教練價值：判斷家長需求層次 -> 對應課程推薦 -> 精準逼單位點 -> 提升DCP率",0.55,4.73,8.8,0.4,sz=11,b=True,c=DK)
# S26: 銷售三性
s=NS(); R(s,0,0,10,5.625,fi=WH)
T(s,"核心認知④：銷售三性話術",0.4,0.2,9,0.55,sz=20,b=True,c=DK)
T(s,"三性核心：家長為什麼要現在報名？為什麼一定要報你們？",0.4,0.75,9,0.35,sz=11,c=GY)
R(s,0.4,1.15,9,0.04,fi=BL)
x=0.4
for i,item in enumerate([(RD,"① 重要性","Band 1一屆20幾人考上港大，Band 3可能冇一個","3-6歲大腦黃金期，投資效果將來3-5倍"),(OR,"② 緊迫性","K3面試：圖形推理排序題現在就要準備","呈分試小五下學期開始，數學權重最高"),(GR,"③ 有效性","50萬付費學員驗證效果，靠的是口碑","見到陌生題目唔會驚，呢個先係最值錢的")]):
    col,tit,t1,t2=item
    R(s,x,1.2,3.0,0.38,fi=col); T(s,tit,x+0.1,1.23,2.8,0.28,sz=13,b=True,c=WH)
    R(s,x,1.58,3.0,1.0,fi=WH,li=col); T(s,t1,x+0.1,1.63,2.8,0.35,sz=10,c=DK); T(s,t2,x+0.1,2.05,2.8,0.35,sz=10,c=DK)
    x+=3.2
R(s,0.4,2.75,9,0.38,fi=C(0xFF,0xF0,0x00))
T(s,"應用：根據家長情况，選擇最相關的一性入手塑造需求",0.55,2.78,8.8,0.3,sz=11,b=True,c=DK)
R(s,0.4,3.3,9,1.5,fi=WH,li=BL)
T(s,"決策人判斷三步：",0.55,3.38,8.8,0.25,sz=12,b=True,c=BL)
T(s,"第一步：開場問「今日媽咪定爹哋陪上課？」",0.55,3.65,8.8,0.25,sz=11,c=DK)
T(s,"第二步：問「爹哋主要關心效果/時間/價格？」",0.55,3.9,8.8,0.25,sz=11,c=DK)
T(s,"第三步：「我可以今晚打電話俾爹哋介紹課程」",0.55,4.15,8.8,0.25,sz=11,c=DK)
R(s,0.4,4.9,9,0.38,fi=C(0xE8,0xF4,0xFF),li=BL)
T(s,"教練價值：識別家長需求層次，選擇最有效的一性話術入手",0.55,4.93,8.8,0.3,sz=11,c=BL)
# S27: 港澳競品差異化
s=NS(); R(s,0,0,10,5.625,fi=WH)
T(s,"核心認知⑤：港澳競品差異化地圖",0.4,0.2,9,0.55,sz=18,b=True,c=DK)
R(s,0.4,0.78,9,0.04,fi=BL)
R(s,0.4,1.0,9,0.42,fi=C(0xFF,0xF0,0x00))
T(s,"核心差異口徑：我們不是普通補習，而是培養思維能力和學習習慣",0.55,1.05,8.8,0.3,sz=11,b=True,c=DK)
R(s,0.4,1.55,2.0,0.38,fi=DK); T(s,"競品",0.55,1.58,1.7,0.28,sz=11,b=True,c=WH)
R(s,2.6,1.55,3.8,0.38,fi=DK); T(s,"特點",2.7,1.58,3.6,0.28,sz=11,b=True,c=WH)
R(s,6.6,1.55,2.9,0.38,fi=DK); T(s,"我們的切入點",6.7,1.58,2.7,0.28,sz=11,b=True,c=WH)
comps=[("學而思","粵語+普通話 面授/線上 12-15人","課程涵蓋校內+思維+奧數"),("MathConcept","粵語面授 6人小班 1900-2900港幣/期","完整測評，三對一"),("學林教育","粵語面授 700-950港幣/月","趣味性強，超級飛俠IP"),("智趣小博士","粵語面授 4人小班 5980-6580港幣/月","上課時間更靈活")]
for i,(nm,ft,sc) in enumerate(comps):
    bg=C(0xF8,0xF8,0xF8) if i%2==0 else WH; ty=1.96+i*0.6
    R(s,0.4,ty,2.0,0.55,fi=bg); T(s,nm,0.55,ty+0.12,1.7,0.3,sz=10,c=BL)
    R(s,2.6,ty,3.8,0.55,fi=bg); T(s,ft,2.7,ty+0.12,3.6,0.3,sz=10,c=DK)
    R(s,6.6,ty,2.9,0.55,fi=bg); T(s,sc,6.7,ty+0.12,2.7,0.3,sz=10,c=GR)
R(s,0.4,4.48,9.2,0.55,fi=C(0xE8,0xF4,0xFF),li=BL)
T(s,"教練工作意義：當CC說家長話貴/話考慮時 -> 先問清比較的是哪個同行 -> 對應我們的獨特價值話術",0.55,4.53,8.8,0.4,sz=11,c=BL)
# S28: 我的總結
s=NS(); R(s,0,0,10,5.625,fi=WH)
T(s,"我的總結與未來行動方向",0.4,0.2,9,0.55,sz=20,b=True,c=DK)
T(s,"瑞瑞 · 2026年5月13日",0.4,0.75,9,0.35,sz=11,c=GY)
R(s,0.4,1.15,9,0.04,fi=BL)
summaries=[(BL,"A 今日掌握"),(OR,"B 待深化"),(GR,"C 團隊教練方向")]
itemsA=["DCP率核心邏輯（動作 > 能力）","分渠道分客戶報價策略","香港課程對照表（S1-S9 × K1-P3）","銷售三性話術框架","死單破解五步","港澳四大競品差異化切入點","指標體系"]
itemsB=["真實成交案例積累（需主管提供）","教練對話框架（skill安裝中）","不同客戶類型的逼單節奏把控","二三次跟進的電話術演練","港澳家長決策鏈深度認知"]
itemsC=["劉金雅GMV=0：問題診斷 + 教練對話","DCP率全線提升：SOP建立 + 陪訪練單","指標落後CC：橫比分析 + 針對性干預","每月業績差距：根因分析 + 行動清單"]
x=0.4
for j,(color,title) in enumerate(summaries):
    items=[itemsA,itemsB,itemsC][j]
    R(s,x,1.2,3.0,0.38,fi=color); T(s,title,x+0.1,1.23,2.8,0.28,sz=12,b=True,c=WH)
    R(s,x,1.58,3.0,3.15,fi=WH,li=color)
    y=1.65
    for item in items:
        T(s,"• "+item,x+0.15,y,2.7,0.3,sz=10,c=DK); y+=0.38
    x+=3.25
R(s,0.4,4.9,9.2,0.38,fi=C(0xFF,0xF0,0x00))
T(s,"我會繼續學習，幫主管分擔，幫同事傾掂家長問題",0.55,4.93,8.8,0.3,sz=12,b=True,c=DK)
# S29: Thank you
s=NS(); R(s,0,0,10,5.625,fi=BL)
T(s,"多謝晒！",0.5,1.8,9,1.2,sz=56,b=True,c=WH,al=PP_ALIGN.CENTER)
T(s,"我會繼續學習",0.5,3.2,9,0.5,sz=18,c=WH,al=PP_ALIGN.CENTER)
T(s,"我會幫主管分擔",0.5,3.7,9,0.5,sz=18,c=WH,al=PP_ALIGN.CENTER)
T(s,"我會幫同事傾掂家長問題",0.5,4.2,9,0.5,sz=18,c=WH,al=PP_ALIGN.CENTER)
T(s,"— 瑞瑞",0.5,4.85,9,0.4,sz=14,c=WH,al=PP_ALIGN.CENTER)
op.save(O); print(f'All done: {len(op.slides)} slides saved')
