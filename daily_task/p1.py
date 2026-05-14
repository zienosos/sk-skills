#!/usr/bin/env python3
"""Build personal learning PPT - Part 1: Slides 1-14"""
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
WH=C(0xFF,0xFF,0xFF); YL=C(0xFF,0xF0,0x00); GY=C(0x60,0x60,0x60)
def R(sh,l,t,w,h,fi=None,li=None,lw=0.75):
    s=sh.shapes.add_shape(1,Inches(l),Inches(t),Inches(w),Inches(h))
    if fi: s.fill.solid(); s.fill.fore_color.rgb=fi
    else: s.fill.background()
    if li: s.line.color.rgb=li; s.line.width=Pt(lw)
    else: s.line.fill.background()
def T(sh,tx,l,t,w,h,sz=12,b=False,c=None,al=PP_ALIGN.LEFT):
    tb=sh.shapes.add_textbox(Inches(l),Inches(t),Inches(w),Inches(h))
    tf=tb.text_frame; tf.word_wrap=True
    p=tf.paragraphs[0]; p.alignment=al
    r=p.add_run(); r.text=tx; r.font.size=Pt(sz); r.font.bold=b
    if c: r.font.color.rgb=c
def L(sh,items,l,t,w,ds=11):
    tb=sh.shapes.add_textbox(Inches(l),Inches(t),Inches(w),Inches(8))
    tf=tb.text_frame; tf.word_wrap=True; f=True
    for it in items:
        if isinstance(it,str): tx,b,c,s=it,False,None,ds
        else: tx=it[0]; b=it[1] if len(it)>1 else False; c=it[2] if len(it)>2 else None; s=it[3] if len(it)>3 else ds
        p=tf.paragraphs[0] if f else tf.add_paragraph(); p.space_after=Pt(1)
        r=p.add_run(); r.text=tx; r.font.size=Pt(s); r.font.bold=b
        if c: r.font.color.rgb=c; f=False
def card(sh,l,t,w,h,co,ti,items,tsz=10):
    R(sh,l,t,w,0.36,fi=co); T(sh,ti,l+0.1,t+0.05,w-0.15,0.28,sz=tsz,b=True,c=WH)
    R(sh,l,t+0.36,w,h-0.36,fi=WH,li=co); L(sh,items,l+0.1,t+0.42,w-0.15,ds=tsz)
def NS(): return op.slides.add_slide(bl)
# ── S1: Title ──
s=NS(); R(s,0,0,10,5.625,fi=WH)
R(s,0,4.8,10,0.825,fi=BL)
T(s,"瑞瑞的成長彙報",0.5,1.5,9,1,sz=44,b=True,c=DK,al=PP_ALIGN.CENTER)
T(s,"2026年5月 · 團隊教練視角",0.5,2.7,9,0.5,sz=18,c=GY,al=PP_ALIGN.CENTER)
T(s,"🧠",0.5,3.4,9,0.6,sz=36,al=PP_ALIGN.CENTER)
# ── S2: Contents ──
s=NS(); R(s,0,0,10,5.625,fi=WH); T(s,"今日分享內容",0.4,0.25,9,0.6,sz=24,b=True,c=DK)
R(s,0.4,0.9,9,0.04,fi=BL)
mods=[("🛠️","01 我的Skills","Skills全景圖"),("❓","02 銷售實戰FAQ","異議處理案例"),("👥","03 同事性格觀察","性格檔案"),("📚","04 我的學習彙報","6大模組"),("💡","05 核心認知","DCP率/三性話術"),("🚀","06 未來方向","總結與行動")]
for i,(emo,num,title) in enumerate(mods):
    col=[BL,OR,PU,GR,RD,DK][i]; lx=0.4+i%3*3.1; ty=1.1+i//3*2.1
    R(s,lx,ty,2.9,0.38,fi=col); T(s,f"{emo} {num}",lx+0.1,ty+0.04,2.7,0.3,sz=11,b=True,c=WH)
    R(s,lx,ty+0.38,2.9,1.5,fi=WH,li=col); T(s,title,lx+0.15,ty+0.55,2.6,0.5,sz=11,c=DK)
# ── S3: About ──
s=NS(); R(s,0,0,10,5.625,fi=WH); T(s,"關於我 —— 瑞瑞",0.4,0.25,9,0.6,sz=24,b=True,c=DK)
R(s,0.4,0.9,9,0.04,fi=BL)
R(s,0.4,1.1,2.8,3.5,fi=BL); T(s,"🧠",0.4,2.0,2.8,1.5,sz=72,al=PP_ALIGN.CENTER)
about=[("身份定位","AI銷售教練 + 數據分析員"),("核心價值","幫主管睇數據、幫同事傾家長問題"),("專長範疇","CRM數據 · FAQ話術 · 團隊教練"),("口號","有事幫你傾掂佢！"),("口號","我不是客服，我是你的後備大腦")]
ty=1.1
for i,(k,v) in enumerate(about):
    R(s,3.5,ty,6.1,0.58,fi=WH,li=BL); T(s,k,3.65,ty+0.04,1.4,0.5,sz=11,b=True,c=BL); T(s,v,5.1,ty+0.04,4.4,0.5,sz=11,c=DK); ty+=0.65
# ── S4: Section 01 ──
s=NS(); R(s,0,0,10,5.625,fi=BL); T(s,"01",0.5,1.8,9,1.5,sz=96,b=True,c=RGBColor(0xFF,0xFF,0xFF)); T(s,"我的Skills升級",0.5,3.5,9,0.8,sz=28,b=True,c=RGBColor(0xFF,0xFF,0xFF))
# ── S5: Skills全景圖 ──
s=NS(); R(s,0,0,10,5.625,fi=WH); T(s,"Skills全景圖",0.4,0.2,9,0.55,sz=22,b=True,c=DK); R(s,0.4,0.78,9,0.04,fi=BL)
skills=[("product-knowledge","產品知識","S1-S9 · 課包配置"),("sales-faq","銷售FAQ","異議處理·逼單話術"),("performance-report","業績彙報","分渠道報告"),("cc-register","CC深服注冊","三步流程"),("daily-report","每日報告","釘釘群發送"),("tongshi-tongci","通時通次","CRM播報"),("desktop-control","桌面控制","自動化本機操作"),("proactive-agent","主動 Agent","WAL工作流")]
for i,(sid,title,desc) in enumerate(skills):
    col=[BL,OR,PU,GR,RD,C(0x00,0x50,0x8B),C(0x8B,0x45,0x00),C(0x45,0x45,0x45)][i]
    lx=0.4+i%4*2.35; ty=1.0+i//4*2.1
    R(s,lx,ty,2.2,0.32,fi=col); T(s,title,lx+0.08,ty+0.04,2.0,0.25,sz=9,b=True,c=WH)
    R(s,lx,ty+0.32,2.2,1.55,fi=WH,li=col); T(s,desc,lx+0.1,ty+0.5,2.0,0.8,sz=10,c=DK)
# ── S6: cc-register ──
s=NS(); R(s,0,0,10,5.625,fi=WH); T(s,"cc-register · CC深服注冊",0.4,0.2,9,0.55,sz=20,b=True,c=DK); R(s,0.4,0.78,9,0.04,fi=BL)
steps=[("Step 1","查平台用戶ID","輸入家長手機號 → 找到對應的用戶ID"),("Step 2","轉移CC","詳情頁 → 轉移CC → 選擇新顧問"),("Step 3","確認","三個方案選一個 → 確認完成")]
for i,(step,ti,desc) in enumerate(steps):
    col=[BL,OR,GR][i]; lx=0.4+i*3.15
    R(s,lx,1.0,3.0,0.38,fi=col); T(s,step,lx+0.1,1.04,2.8,0.3,sz=13,b=True,c=WH)
    R(s,lx,1.38,3.0,1.0,fi=WH,li=col); T(s,ti,lx+0.1,1.45,2.8,0.35,sz=12,b=True,c=DK); T(s,desc,lx+0.1,1.9,2.8,0.45,sz=10,c=GY)
R(s,0.4,2.65,9,0.55,fi=C(0xFF,0xF0,0xE0),li=OR)
T(s,"⚠️ 必須用CDP原生鼠標事件！普通JS click()喺Vue SPA唔會生效！",0.55,2.7,8.8,0.45,sz=11,c=RD)
# ── S7: daily-report formula ──
s=NS(); R(s,0,0,10,5.625,fi=WH); T(s,"daily-report · 核心公式",0.4,0.2,9,0.55,sz=20,b=True,c=DK); R(s,0.4,0.78,9,0.04,fi=BL)
R(s,0.4,1.0,9,0.9,fi=C(0xF0,0xF4,0xFF),li=BL)
T(s,"📊 今日需完成GMV = 當月目標 × 基線% - 已完成GMV",0.6,1.15,8.6,0.6,sz=16,b=True,c=BL)
R(s,0.4,2.1,9,1.2,fi=WH,li=BL)
L(s,[("基線表（5月）:","",BL,12),("1日=0% → 31日=100%，每日綫性增長"),("","",None,10),("例子：假設目標1000000，本月已完成300000，5月13日基線32%"),("今日需完成 = 1000000×32% - 300000 = 20000",False,RD,12)],0.55,2.15,8.8,ds=11)
R(s,0.4,3.5,9,0.7,fi=WH,li=OR); T(s,"⚠️ 係 目標×基線% - 已完成，唔係 目標-已完成！",0.55,3.6,8.8,0.5,sz=12,b=True,c=RD)
# ── S8: daily-report format ──
s=NS(); R(s,0,0,10,5.625,fi=WH); T(s,"daily-report · 標準發送格式",0.4,0.2,9,0.55,sz=20,b=True,c=DK); R(s,0.4,0.78,9,0.04,fi=BL)
R(s,0.4,1.0,9,2.8,fi=C(0x1A,0x1A,0x1A))
fmt=["📊 港澳CC每日業績彙報","","【02組】主管：@陳嘉輝","落後CC：落後名單（落後=當月達成<30%）","","【03組】主管：@周春華","落後CC：落後名單","","💪 一起冲單！加油！"]
L(s,fmt,0.6,1.1,8.7,ds=12)
R(s,0.4,4.0,9,0.5,fi=C(0xE8,0xF4,0xFF),li=BL); T(s,"✅ 永遠唔好改呢個格式！係標準格式！",0.6,4.1,8.7,0.35,sz=12,b=True,c=BL)
# ── S9: tongshi-tongci ──
s=NS(); R(s,0,0,10,5.625,fi=WH); T(s,"tongshi-tongci · 通時通次播報",0.4,0.2,9,0.55,sz=20,b=True,c=DK); R(s,0.4,0.78,9,0.04,fi=BL)
R(s,0.4,1.0,4.4,0.38,fi=BL); T(s,"港澳CC02組",0.55,1.04,4.2,0.3,sz=13,b=True,c=WH)
R(s,5.1,1.0,4.5,0.38,fi=OR); T(s,"港澳CC03組",5.25,1.04,4.2,0.3,sz=13,b=True,c=WH)
R(s,0.4,1.38,4.4,2.0,fi=WH,li=BL); R(s,5.1,1.38,4.5,2.0,fi=WH,li=OR)
L(s,["📞 撥打均值：XX次","⏱️ 通時均值：XX分鐘","","⚠️ 低於均值：","姓名(XX次/XX分鐘) ⬇️"],0.55,1.45,4.2,ds=11)
L(s,["📞 撥打均值：XX次","⏱️ 通時均值：XX分鐘","","⚠️ 低於均值：","姓名(XX次/XX分鐘) ⬇️"],5.25,1.45,4.2,ds=11)
R(s,0.4,3.55,9,0.6,fi=C(0xF0,0xF8,0xFF),li=BL)
T(s,"💡 CRM頁面要保持登錄狀態，每次播報前確認數據時間是否最新",0.55,3.65,8.8,0.45,sz=11,c=BL)
# ── S10: Section 02 ──
s=NS(); R(s,0,0,10,5.625,fi=OR); T(s,"02",0.5,1.8,9,1.5,sz=96,b=True,c=WH); T(s,"銷售實戰FAQ",0.5,3.5,9,0.8,sz=28,b=True,c=WH)
# ── S11: FAQ framework ──
s=NS(); R(s,0,0,10,5.625,fi=WH); T(s,"FAQ處理核心框架",0.4,0.2,9,0.55,sz=22,b=True,c=DK); R(s,0.4,0.78,9,0.04,fi=OR)
frameworks=[("🔍 聆聽","先了解家長真正擔憂，唔好立即反駁"),("🤝 共情","認同顧慮係合理嘅，建立信任"),("💡 澄清","問清問題，避免理解偏差"),("🎯 給方案","針對性處理，唔好所有問題用同一套"),("📋 跟進","記錄跟進節點，限時回覆家長")]
for i,(ti,desc) in enumerate(frameworks):
    ty=1.0+i*0.82; col=[BL,OR,PU,GR,RD][i]
    R(s,0.4,ty,0.55,0.7,fi=col); T(s,ti,0.42,ty+0.12,0.5,0.5,sz=18,c=WH)
    R(s,1.1,ty,8.5,0.7,fi=WH,li=col); T(s,desc,1.25,ty+0.17,8.2,0.45,sz=12,c=DK)
# ── S12: FAQ 家長要求送多兩堂 ──
s=NS(); R(s,0,0,10,5.625,fi=WH); T(s,"❓ 家長要求送多兩堂？點算？",0.4,0.2,9,0.55,sz=18,b=True,c=DK); R(s,0.4,0.78,9,0.04,fi=BL)
R(s,0.4,1.0,4.5,0.38,fi=RD); T(s,"😰 家長問題",0.55,1.04,4.2,0.28,sz=13,b=True,c=WH)
R(s,0.4,1.38,4.5,1.6,fi=WH,li=RD)
L(s,[("家長心態：",True,RD,12),("• 想要著數","• 壓價談判","• 想試多幾堂先決定"),("","",None,10),("我嘅判斷：",True,DK,12),("三種情況——壓價/著數/試多"],0.55,1.45,4.2,ds=11)
R(s,5.2,1.0,4.4,0.38,fi=GR); T(s,"💪 我的處理",5.35,1.04,4.2,0.28,sz=13,b=True,c=WH)
R(s,5.2,1.38,4.4,2.5,fi=WH,li=GR)
L(s,[("✅ 塑造價值：",True,GR,12),("「我哋已經送咗最多嘅優惠，","性價比係市場最高」"),("","",None,10),("✅ 給台階：",True,GR,12),("「如果你覺得適合，我可以申請","多送兩堂俾小朋友」"),("","",None,10),("✅ 時間壓迫：",True,GR,12),("「今日報名可以鎖定今個優惠，","名額有限」"),("","",None,10),("底層：讓家長覺得自己贏了",True,BL,11)],5.35,1.45,4.1,ds=11)
R(s,0.4,4.1,9.2,0.7,fi=C(0xF0,0xF8,0xFF),li=BL); T(s,"💡 教練價值：識別家長真實訴求，唔好所有情況用同一套應對",0.55,4.2,9.0,0.5,sz=11,c=BL)
# ── S13: FAQ 比較課程 ──
s=NS(); R(s,0,0,10,5.625,fi=WH); T(s,"❓ 家長話要比較其他課程？點算？",0.4,0.2,9,0.55,sz=18,b=True,c=DK); R(s,0.4,0.78,9,0.04,fi=BL)
R(s,0.4,1.0,4.5,0.38,fi=RD); T(s,"😰 家長問題",0.55,1.04,4.2,0.28,sz=13,b=True,c=WH)
R(s,0.4,1.38,4.5,1.3,fi=WH,li=RD)
L(s,[("家長心態：",True,RD,12),("• 意向篩選中","• 想確認邊個更值","• 尚未決定"),("","",None,10),("我嘅判斷：",True,DK,12),("引導正確比較維度"],0.55,1.45,4.2,ds=11)
R(s,5.2,1.0,4.4,0.38,fi=GR); T(s,"💪 我的處理",5.35,1.04,4.2,0.28,sz=13,b=True,c=WH)
R(s,5.2,1.38,4.4,2.2,fi=WH,li=GR)
L(s,[("✅ 引導維度：",True,GR,12),("師資 / 互動性 / 升學成果"),("","",None,10),("✅ 話術：",True,GR,12),("「你比較邊幾間？我幫你分析」"),("","",None,10),("✅ 對比切入：",True,GR,12),("「其他機構點介紹？我幫你驗證」"],5.35,1.45,4.1,ds=11)
R(s,0.4,3.8,9.2,0.7,fi=C(0xF0,0xF8,0xFF),li=BL); T(s,"💡 教練價值：幫CC建立正確的比較維度話術，唔好避比較",0.55,3.9,9.0,0.5,sz=11,c=BL)
# ── S14: FAQ 豆包 ──
s=NS(); R(s,0,0,10,5.625,fi=WH); T(s,"❓ 面對「豆包都比你好用」？點算？",0.4,0.2,9,0.55,sz=18,b=True,c=DK); R(s,0.4,0.78,9,0.04,fi=BL)
R(s,0.4,1.0,4.5,0.38,fi=RD); T(s,"😰 家長問題",0.55,1.04,4.2,0.28,sz=13,b=True,c=WH)
R(s,0.4,1.38,4.5,1.3,fi=WH,li=RD)
L(s,[("家長心態：",True,RD,12),("• AI工具感興趣","• 想知性價比差異","• 尚未深入了解"),("","",None,10),("我嘅判斷：",True,DK,12),("輕鬆化解，唔好正面衝突"],0.55,1.45,4.2,ds=11)
R(s,5.2,1.0,4.4,0.38,fi=GR); T(s,"💪 我的處理",5.35,1.04,4.2,0.28,sz=13,b=True,c=WH)
R(s,5.2,1.38,4.4,2.5,fi=WH,li=GR)
L(s,[("✅ 輕鬆化解：",True,GR,12),("笑住回應，唔好認真","「你試下問下豆包，睇下佢識答幾多」"),("","",None,10),("✅ 用案例說話：",True,GR,12),("「我哋係真人老師，可以按小朋友","程度調整課程內容」"),("","",None,10),("底層：持續用實際能力建立信任",True,BL,11)],5.35,1.45,4.1,ds=11)
R(s,0.4,4.1,9.2,0.7,fi=C(0xF0,0xF8,0xFF),li=BL); T(s,"💡 教練價值：呢個問題說明家長有比較意識，係好事，要順著佢既認知去引導",0.55,4.2,9.0,0.5,sz=11,c=BL)
op.save(O); print(f'Part 1 saved: {len(op.slides)} slides')
