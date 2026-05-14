#!/usr/bin/env python3
"""Compact rebuild: copy good slides + add all new slides"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from copy import deepcopy
import copy, sys
sys.stdout.reconfigure(encoding='utf-8')

INPUT=r'C:\Users\wangzengzeng\Desktop\in.pptx'; OUTPUT=r'C:\Users\wangzengzeng\Desktop\out.pptx'
in_prs=Presentation(INPUT); out_prs=Presentation()
out_prs.slide_width=in_prs.slide_width; out_prs.slide_height=in_prs.slide_height
blank=out_prs.slide_layouts[6]
# Colors
BL=RGBColor(0x1F,0x73,0xB9); RD=RGBColor(0xC0,0x00,0x00); OR=RGBColor(0xE6,0x7E,0x22)
GR=RGBColor(0x00,0x70,0x00); DK=RGBColor(0x1A,0x1A,0x1A); GY=RGBColor(0x60,0x60,0x60)
WH=RGBColor(0xFF,0xFF,0xFF); YL=RGBColor(0xFF,0xF0,0x00); PU=RGBColor(0x6B,0x38,0x8B)
LB=RGBColor(0xE8,0xF4,0xFF); LR=RGBColor(0xFF,0xF5,0xF5); LO=RGBColor(0xFF,0xF8,0xF0)
def R(sh,l,t,w,h,fill=None,line=None,lw=0.75):
    s=sh.shapes.add_shape(1,Inches(l),Inches(t),Inches(w),Inches(h))
    if fill: s.fill.solid(); s.fill.fore_color.rgb=fill
    else: s.fill.background()
    if line: s.line.color.rgb=line; s.line.width=Pt(lw)
    else: s.line.fill.background()
def T(sh,text,l,t,w,h,sz=12,bold=False,color=None):
    tb=sh.shapes.add_textbox(Inches(l),Inches(t),Inches(w),Inches(h))
    tf=tb.text_frame; tf.word_wrap=True
    p=tf.paragraphs[0]; r=p.add_run(); r.text=text; r.font.size=Pt(sz); r.font.bold=bold
    if color: r.font.color.rgb=color
def L(sh,items,l,t,w,ds=11,db=False,dc=None):
    tb=sh.shapes.add_textbox(Inches(l),Inches(t),Inches(w),Inches(8))
    tf=tb.text_frame; tf.word_wrap=True; first=True
    for item in items:
        if isinstance(item,str): tx,b,c,s=item,db,dc,ds
        else: tx=item[0]; b=item[1] if len(item)>1 else db; c=item[2] if len(item)>2 else dc; s=item[3] if len(item)>3 else ds
        p=tf.paragraphs[0] if first else tf.add_paragraph(); p.space_after=Pt(2)
        r=p.add_run(); r.text=tx; r.font.size=Pt(s); r.font.bold=b
        if c: r.font.color.rgb=c; first=False
def SN(sh,num,lx=0.3,ty=0.15): T(sh,num,lx,ty,0.8,0.7,sz=32,bold=True,color=BL)
def c4(sh,lx,ty,w,h,color,title,items):
    R(sh,lx,ty,w,0.38,fill=color); T(sh,title,lx+0.1,ty+0.05,w-0.15,0.3,sz=12,bold=True,color=WH)
    R(sh,lx,ty+0.38,w,h-0.38,fill=WH,line=color,lw=0.5); L(sh,items,lx+0.12,ty+0.45,w-0.2,ds=10)
def c3(sh,lx,ty,w,h,color,title,items):
    R(sh,lx,ty,w,0.35,fill=color); T(sh,title,lx+0.1,ty+0.04,w-0.15,0.28,sz=11,bold=True,color=WH)
    R(sh,lx,ty+0.35,w,h-0.35,fill=WH,line=color,lw=0.5); L(sh,items,lx+0.1,ty+0.4,w-0.15,ds=9.5)
def cp(src):
    ns=out_prs.slides.add_slide(blank)
    for sh in src.shapes:
        el=copy.deepcopy(sh.element); ns.shapes._spTree.insert_element_before(el,'p:extLst')
# Copy good slides: indices 0-10 (slides 1-11) and 14-19 (slides 15-20)
keep=list(range(0,11))+list(range(14,20))
for i,idx in enumerate(keep):
    cp(in_prs.slides[idx]); v=''
    for sh in in_prs.slides[idx].shapes:
        if hasattr(sh,'text') and sh.text.strip(): v=sh.text.strip()[:45]; break
    print(f'Copied {i+1}: idx={idx} {v}')
def NS(): return out_prs.slides.add_slide(blank)
# S12: FAQ 前3案例
s=NS(); R(s,0,0,10,5.7,fill=WH); SN(s,"02"); T(s,"銷售實戰FAQ處理案例",1.1,0.18,8.5,0.55,sz=20,bold=True,color=DK); T(s,"異議處理是成交的關鍵一步",1.1,0.72,8.5,0.35,sz=11,color=GY); R(s,0.3,1.08,9.4,0.05,fill=BL)
c4(s,0.3,1.2,4.4,1.5,BL,"案例① 家長要求送多兩堂",["理解：三種情況——壓價/著數/試多","對症：塑造價值 + 給台階 + 時間壓迫","底層：讓家長覺得自己贏了"])
c4(s,5.1,1.2,4.6,1.5,OR,"案例② 家長話要比較其他課程",["核心：引導正確比較維度","維度：師資/互動性/升學成果","話術：「你比較邊幾間？我幫你分析」"])
c4(s,0.3,2.85,4.4,1.35,PU,"案例③ 面對「豆包都比你好用」",["輕鬆化解，笑住回應","用案例說話：「你試下問下豆包」","底層：持續用實際能力建立信任"])
c4(s,5.1,2.85,4.6,1.35,GR,"處理任何異議的核心框架",["① 先理解：顧慮背後反映咗乜？","② 再認同：肯定顧慮係合理嘅","③ 後給方案：對應處理 + 封殺退路"])
print('S12 done'); s=NS(); R(s,0,0,10,5.7,fill=WH); SN(s,"02"); T(s,"銷售實戰FAQ處理案例（續）",1.1,0.18,8.5,0.55,sz=20,bold=True,color=DK); R(s,0.3,1.08,9.4,0.05,fill=BL)
c4(s,0.3,1.2,4.4,1.7,BL,"案例④ 家長話要同爸爸商量",["原因：真正商量/借口拖延/無決策權","策略：讚賞負責 + 給資訊 + 問時間","教練話術：「先生最關心咩嘢？」","跟進：當日或次日，唔好等幾日"])
c4(s,5.1,1.2,4.6,1.7,RD,"案例⑤ 家長話價格太貴",["先了解：拆解「貴」背後的擔憂","價值拆解：師資+教材+服務","經濟方案：分期/小課包/特殊優惠","底層：價格異議背後係價值認知"])
R(s,0.3,3.1,9.4,0.48,fill=YL); L(s,[("核心原則：每一個異議背後都有一個未解決的問題",True,DK,12),("TOP sales唔係答問題答得最多，係幫家長做決定做得最好",False,DK,11)],0.45,3.15,9.1,ds=11)
c4(s,0.3,3.75,4.4,1.25,PU,"決策人判斷三步",["第一步：「今日媽咪定爹哋陪上課？」","第二步：「爹哋主要關心效果/時間/價格？」","第三步：「我可以今晚打電話俾爹哋介紹」"])
c4(s,5.1,3.75,4.6,1.25,OR,"死單破解五步",["① 真誠問：「問題能解決，會考慮嗎？」","② 舉例子：「有家長解答後當場報了」","③ 低風險：「4節課鑑賞期，唔滿意可退」","④ 封殺退路：「今日鎖定優惠名額」"])
print('S13 done'); s=NS(); R(s,0,0,10,5.7,fill=WH); SN(s,"03",0.3,0.5); T(s,"學習彙報",1.1,0.52,8.5,0.7,sz=28,bold=True,color=DK); T(s,"今日所学 x 我的认知升级",1.1,1.18,8.5,0.4,sz=13,color=GY); R(s,0.3,1.72,2.5,0.06,fill=BL); T(s,"6大模組 · 13份文件",0.3,1.92,8.5,0.4,sz=12,color=GY)
mods=[(BL,"01","產品知識","S1-S9 × K1-P3 × DSE × 課包"),(OR,"02","銷售方法論","報價策略 × 銷售三性 × DCP率"),(PU,"03","香港升學","呈分試 × 幼升小 × Band1攻略"),(GR,"04","團隊教練","教練對話 × 問題診斷 × 干預"),(RD,"05","同行競品","學而思 × MathConcept × 學林"),(DK,"06","指標體系","DCP率 × 應到課率 × 轉化率")]
pos=[(0.3,2.3),(3.45,2.3),(6.6,2.3),(0.3,3.95),(3.45,3.95),(6.6,3.95)]
for(lx,ly),(color,num,title,desc) in zip(pos,mods):
    R(s,lx,ly,2.95,0.38,fill=color); T(s,num,lx+0.08,ly+0.04,0.4,0.3,sz=14,bold=True,color=WH); T(s,title,lx+0.5,ly+0.04,2.35,0.3,sz=12,bold=True,color=WH); R(s,lx,ly+0.38,2.95,0.65,fill=WH,line=color,lw=0.5); T(s,desc,lx+0.12,ly+0.44,2.7,0.55,sz=10,color=GY)
print('S14 done'); s=NS(); R(s,0,0,10,5.7,fill=WH); SN(s,"03"); T(s,"課程體系（S1-S9）· 香港升學對照",1.1,0.18,8.5,0.55,sz=18,bold=True,color=DK); T(s,"年齡 x 級別 x 核心內容 x 升學價值",1.1,0.7,8.5,0.35,sz=11,color=GY); R(s,0.3,1.08,9.4,0.05,fill=BL)
for color,title,lx,items in[(BL,"S1-S3  思維啟蒙（3-6歲）",0.3,["K1-K2（S1）：10以內數認知、比較大小","K3（S2）：20以內數感、基本加減","P1上（S3）：破十法、兩位數加減","幼升小面試：圖形/排序/邏輯","超前香港學校1年"]),(OR,"S4-S6  夯實能力（6-9歲）",3.4,["P1下（S4）：破十法、20以內乘除","P2上（S5）：千以內乘除、分數初步","P2下-P3（S6）：分數運算、面積周長","呈分試數學權重最高","港澳盃/華夏盃奧數起步"]),(PU,"S7-S9  呈分試衝刺（9-12歲）",6.5,["P4+（S7-S9）：備考呈分試","中一入學試準備","港澳盃/華夏盃/奧數集訓","Band 1中學衝刺","DSE數學搶分"])]:
    R(s,lx,1.2,2.9,0.38,fill=color); T(s,title,lx+0.1,1.23,2.7,0.3,sz=11,bold=True,color=WH); R(s,lx,1.58,2.9,1.2,fill=WH,line=color,lw=0.5); L(s,items,lx+0.1,1.63,2.7,ds=10)
R(s,0.3,2.95,9.4,0.35,fill=DK); T(s,"香港升學時間線",0.45,2.98,9.1,0.28,sz=12,bold=True,color=WH)
hk=[("K3（5-6歲)","幼升小面試","圖形推理/排序/邏輯題",BL),("P3（8-9歲)","奧數起步","港澳盃/華夏盃報名",OR),("P5下（11歲)","首次呈分試","數學權重最高",GR),("P6（12歲)","升中派位","Band 1/2/3決定命運",PU)]
x=0.3
for stage,event,detail,color in hk:
    R(s,x,3.37,2.25,0.35,fill=color); T(s,event,x+0.1,3.4,2.05,0.28,sz=10,bold=True,color=WH); R(s,x,3.72,2.25,0.65,fill=WH,line=color,lw=0.5); L(s,[stage,detail],x+0.1,3.77,2.05,ds=9); x+=2.4
R(s,0.3,4.52,9.4,0.6,fill=LB,line=BL,lw=0.5); L(s,[("DSE（香港高考）升學利器：",True,BL,12),("可申請香港22所高等院校 + 英澳加290所 + 內地132所重點高校（985/211）",False,DK,11)],0.45,4.57,9.1,ds=11)
print('S15 done'); s=NS(); R(s,0,0,10,5.7,fill=WH); SN(s,"03"); T(s,"港澳課包配置 · 報價策略",1.1,0.18,8.5,0.55,sz=20,bold=True,color=DK); T(s,"分渠道 x 分客戶 x 核心原則",1.1,0.7,8.5,0.35,sz=11,color=GY); R(s,0.3,1.08,9.4,0.05,fill=BL)
R(s,0.3,1.2,4.5,0.38,fill=BL); T(s,"港澳課包（最新）",0.45,1.23,4.2,0.3,sz=12,bold=True,color=WH); R(s,0.3,1.58,4.5,2.35,fill=WH,line=BL,lw=0.5)
L(s,[("13888元 · 148課時    （旗艦）",True,BL,11),"普通課138+贈課20+打卡獎勵77 | 有效16個月，休學2次，試學4節","",("8888元 · 88課時      （主流）",True,BL,11),"普通課80+贈課8+打卡獎勵41 | 有效12個月，休學1次，試學4節","",("5888元 · 48課時      （入門）",True,BL,11),"普通課48+贈課5+打卡獎勵25 | 有效9個月，休學1次，試學4節"],0.45,1.63,4.2,ds=10)
R(s,5.1,1.2,4.6,0.38,fill=OR); T(s,"分渠道報價",5.25,1.23,4.3,0.3,sz=12,bold=True,color=WH); R(s,5.1,1.58,4.6,1.5,fill=WH,line=OR,lw=0.5)
L(s,[("主投+轉介紹：",True,OR,11),"直接給大課包（13888/8888），不發小課包",("輔投（看聊感）：",True,OR,11),"聊感好→只發大；聊感一般→三個都發",("港澳台（一週一次）：",True,OR,11),"三方案：9688/6648/4158，試聽當天再減"],5.25,1.63,4.4,ds=10)
R(s,5.1,3.2,4.6,0.38,fill=PU); T(s,"A/B/C 客戶分類",5.25,3.23,4.3,0.3,sz=12,bold=True,color=WH); R(s,5.1,3.58,4.6,1.1,fill=WH,line=PU,lw=0.5)
L(s,[("A類（高意向）：",True,PU,11),"直接推大課包，鎖定今日優惠",("B類（糾結價）：",True,PU,11),"兩個方案對比，突出今日限定",("C類（港澳一週一次）：",True,PU,11),"三個方案全發，強調時間靈活性"],5.25,3.63,4.4,ds=10)
R(s,0.3,4.85,9.4,0.55,fill=YL); L(s,[("核心原則：報價前必須先鋪墊活動力度，讓家長知道「為什麼非得今天報名」",True,DK,12)],0.45,4.9,9.1,ds=12)
print('S16 done'); s=NS(); R(s,0,0,10,5.7,fill=WH); SN(s,"03"); T(s,"核心認知①：DCP率 = 當場逼單",1.1,0.18,8.5,0.55,sz=20,bold=True,color=DK); T(s,"線上教育+電銷 · 客戶已坐在電腦前 · 沒有當場逼單 = 跟進失敗",1.1,0.7,8.5,0.35,sz=11,color=GY); R(s,0.3,1.08,9.4,0.05,fill=BL); R(s,0.3,1.2,9.4,1.25,fill=LR,line=RD,lw=0.75)
L(s,[("❌ 舊認知：",True,RD,13),("客戶說考慮下 = 正常，繼續跟進就好了",False,DK,11),"",("✅ 新認知：",True,GR,13),("「客戶已經坐在電腦前上完了體驗課，這個時間沒有逼單 = CC的動作問題」",False,DK,11),("（能力問題：知不知點逼）×（動作問題：有無課後10-15分鐘內跟進）」",False,DK,11)],0.45,1.25,9.1,ds=11)
c3(s,0.3,2.58,4.5,1.8,BL,"對團隊的教練價值",["DCP=0% → 不是家長問題，是SOP問題","建立「課後10分鐘必跟進」動作固化","1對1陪訪練單，拆解逼單動作細節","余子龍首撥間隔0.99h → 標杆參考","DCP率×應到課率×轉化率 = 指標鐵三角"])
R(s,5.1,2.58,4.6,0.35,fill=OR); T(s,"指標關聯鏈",5.25,2.61,4.3,0.28,sz=12,bold=True,color=WH); R(s,5.1,2.93,4.6,1.45,fill=LO,line=OR,lw=0.5)
L(s,["約課數 → 到課數 → 轉化數 → 報名數","  (CC控)      (DCP率)    (跟進)      (GMV)","",("「劉金雅GMV=0：能力問題 vs 動作問題」",True,RD,11)],5.25,3.0,4.4,ds=11)
metrics=[("DCP率","≥20%"),("應到課率","≥75%"),("到課轉化率","≥25%"),("首撥間隔","<2h"),("T+0/T+1/T+2","≥30%")]
R(s,0.3,4.55,9.4,0.32,fill=DK); T(s,"核心指標達標標準",0.45,4.58,9.1,0.26,sz=12,bold=True,color=WH); x=0.3
for name,std in metrics:
    R(s,x,4.92,1.8,0.28,fill=WH,line=BL,lw=0.5); T(s,name,x+0.05,4.94,1.0,0.24,sz=10,bold=True,color=BL); T(s,std,x+1.0,4.94,0.75,0.24,sz=10,bold=True,color=DK); x+=1.9
print('S17 done'); s=NS(); R(s,0,0,10,5.7,fill=WH); SN(s,"03"); T(s,"核心認知②：銷售方法論",1.1,0.18,8.5,0.55,sz=20,bold=True,color=DK); T(s,"三性話術 x 決策人判斷 x 死單破解",1.1,0.7,8.5,0.35,sz=11,color=GY); R(s,0.3,1.08,9.4,0.05,fill=BL); R(s,0.3,1.2,9.4,0.38,fill=LR); L(s,[("三性核心：「家長為什麼要現在報名？為什麼一定要報你們？」",True,RD,12)],0.45,1.25,9.1,ds=12)
xs=[(RD,"① 重要性",["「Band 1和Band 3差距有多大？Band 1","一屆20幾人考上港大，Band 3可能冇一個」","「3-6歲大腦黃金期，投資效果將來3-5倍」"]),(OR,"② 緊迫性",["「K3面試：圖形推理、排序題現在就要準備」","「呈分試小五下學期開始，數學權重最高」","「現在不學，到時臨急抱佛腳就太遲了」"]),(GR,"③ 有效性",["「50萬付費學員驗證效果，靠的是口碑」","「我們不是普通補習，而是培養思維能力」","「見到陌生題目唔會驚，呢個先係最值錢的」"])]
x=0.3
for color,title,items in xs:
    R(s,x,1.68,3.0,0.35,fill=color); T(s,title,x+0.1,1.71,2.8,0.28,sz=12,bold=True,color=WH); R(s,x,2.03,3.0,0.92,fill=WH,line=color,lw=0.5); L(s,items,x+0.1,2.08,2.8,ds=10); x+=3.2
c3(s,0.3,3.08,4.5,1.85,BL,"決策人判斷三步",[("第一步：開場判斷",True,BL,10),"「今日媽咪定爹哋陪小朋友上課？」",("第二步：協調評估",True,BL,10),"「爹哋主要關心效果/時間/價格？」",("第三步：主動跟進",True,BL,10),"「我可以今晚打電話俾爹哋介紹課程」"])
c3(s,5.1,3.08,4.6,1.85,RD,"死單破解五步",[("① 真誠問",True,RD,10),"「如果問題能解決，你會考慮嗎？」",("② 舉例子",True,RD,10),"「有家長解答三個問題後當場報了」",("③ 低風險鎖定",True,RD,10),"「先報短期，4節課鑑賞期，唔滿意可退」",("④ 封殺退路",True,RD,10),"「今日報名可鎖定今個月優惠名額」",("⑤ 鎖定時間",True,RD,10),"「今晚發總結，明晚我再打俾你」"])
print('S18 done'); s=NS(); R(s,0,0,10,5.7,fill=WH); SN(s,"03"); T(s,"核心認知③：香港升學 x 課程對照",1.1,0.18,8.5,0.55,sz=20,bold=True,color=DK); T(s,"家長高頻問題：「你哋和學校學的一樣嗎？」",1.1,0.7,8.5,0.35,sz=11,color=GY); R(s,0.3,1.08,9.4,0.05,fill=BL); R(s,0.3,1.15,9.4,0.48,fill=LB)
L(s,[("標準答法：「我們的課程和香港學校同步，但更系統、更超前。」",False,DK,11),("香港學校教什麼我們都有，而且我們教的是方法，不只是計算。比如P1，我們S4已經學破十法。」",False,DK,11)],0.45,1.2,9.1,ds=11)
for hdr,lx,w in[("香港年級",0.3,2.3),("豌豆級別",2.65,1.8),("香港學校內容",4.5,2.8),("豌豆領先點",7.35,2.35)]: R(s,lx,1.78,w,0.38,fill=BL); T(s,hdr,lx+0.08,1.81,w-0.12,0.3,sz=11,bold=True,color=WH)
rows=[("K1-K2","S1-S2","10以內數認知、比較大小/長短","更系統，有推理維度"),("K3","S2-S3","20以內數感、基本加減","超前1年"),("P1","S3-S4","10-100以內計算、破十法","超前1年，學方法"),("P2","S5-S6","乘除法、分數初步","超前且有奧數維度"),("P3+","S7-S9","備考呈分試/港澳盃/華夏盃","奧數/面試準備")]
y=2.21
for i,(hk,wz,hk_c,wz_a) in enumerate(rows):
    bg=RGBColor(0xF0,0xF5,0xFF) if i%2==0 else WH
    for lx,w,text,lc in[(0.3,2.3,hk,DK),(2.65,1.8,wz,BL),(4.5,2.8,hk_c,DK),(7.35,2.35,wz_a,GR)]: R(s,lx,y,w,0.42,fill=bg); T(s,text,lx+0.08,y+0.06,w-0.12,0.32,sz=10,color=lc)
    y+=0.44
R(s,0.3,4.45,9.4,0.55,fill=YL); L(s,[("教練工作價值：判斷家長需求層次 -> 對應課程推薦 -> 精準逼單位點 -> 提升DCP率",True,DK,12)],0.45,4.5,9.1,ds=12)
print('S19 done'); s=NS(); R(s,0,0,10,5.7,fill=WH); SN(s,"03"); T(s,"核心認知④：港澳競品差異化地圖",1.1,0.18,8.5,0.55,sz=20,bold=True,color=DK); T(s,"了解同行 -> 知道我們的獨特價值 -> 教練時精準切入",1.1,0.7,8.5,0.35,sz=11,color=GY); R(s,0.3,1.08,9.4,0.05,fill=BL); R(s,0.3,1.15,9.4,0.42,fill=YL); L(s,[("核心差異口徑：「我們不是普通補習，而是培養思維能力和學習習慣。」",True,DK,12)],0.45,1.2,9.1,ds=12)
for lx,w,hdr in[(0.3,1.8,"競品"),(2.2,3.6,"特點"),(5.9,3.8,"我們的切入點")]: R(s,lx,1.68,w,0.38,fill=DK); T(s,hdr,lx+0.1,1.71,w-0.15,0.3,sz=11,bold=True,color=WH)
competitors=[("學而思","粵語+普通話、面授/線上、12-15人、9200-11500港幣/期","課程涵蓋校內+思維+奧數，師資收費統一"),("MathConcept","粵語面授、6人小班、8節/期、1900-2900港幣","完整測評體系，三對一專屬服務"),("學林教育","粵語面授、700-950港幣/月","趣味性更強，超級飛俠IP寓教於樂"),("智趣小博士","粵語面授、4人小班、12節/月、5980-6580港幣","上課時間更靈活，三對一服務")]
y=2.11
for i,(name,features,script) in enumerate(competitors):
    bg=RGBColor(0xF8,0xF8,0xF8) if i%2==0 else WH
    for lx,w,text,lc in[(0.3,1.8,name,BL),(2.2,3.6,features,DK),(5.9,3.8,script,GR)]: R(s,lx,y,w,0.6,fill=bg); T(s,text,lx+0.08,y+0.05,w-0.12,0.52,sz=10,color=lc)
    y+=0.62
R(s,0.3,4.62,9.4,0.55,fill=LB,line=BL,lw=0.5); L(s,[("教練工作意義：當CC說「家長話貴/話考慮」時 -> 先問清比較的是哪個同行 -> 對應我們的獨特價值話術",False,DK,11)],0.45,4.67,9.1,ds=11)
print('S20 done'); s=NS(); R(s,0,0,10,5.7,fill=WH); SN(s,"03"); T(s,"我的總結與未來行動方向",1.1,0.18,8.5,0.55,sz=20,bold=True,color=DK); T(s,"瑞瑞 · 2026-05-13",1.1,0.7,8.5,0.35,sz=11,color
=DK,11); T(s,GY="gray"; R(s,0.3,1.08,9.4,0.05,fill=BL)
summaries=[(BL,"A  今日掌握",["DCP率核心邏輯（動作 > 能力）","分渠道分客戶報價策略","香港課程對照表（S1-S9 × K1-P3）","銷售三性話術框架","死單破解五步","港澳四大競品差異化切入點","指標體系（DCP/應到課/轉化率）"]),(OR,"B  待深化",["真實成交案例積累（需主管提供）","教練對話框架（skill安裝中）","不同客戶類型的逼單節奏把控","二三次跟進的電話術演練","港澳家長決策鏈深度認知"]),(GR,"C  團隊教練方向",["劉金雅GMV=0：問題診斷 + 教練對話","DCP率全線提升：SOP建立 + 陪訪練單","指標落後CC：橫比分析 + 針對性干預","每月業績差距：根因分析 + 行動清單"])]
x=0.3
for color,title,items in summaries:
    R(s,x,1.2,3.0,0.38,fill=color); T(s,title,x+0.1,1.23,2.8,0.3,sz=12,bold=True,color=WH); R(s,x,1.58,3.0,3.15,fill=WH,line=color,lw=0.5); y=1.65
    for item in items: T(s,"• "+item,x+0.12,y,2.75,0.28,sz=10,color=DK); y+=0.38
    x+=3.25
print('S21 done'); out_prs.save(OUTPUT); print(f'Saved to {OUTPUT}'); print(f'Total slides: {len(out_prs.slides)}')
