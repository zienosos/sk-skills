#!/usr/bin/env python3
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import sys, os
sys.stdout.reconfigure(encoding='utf-8')
OUT = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度工作彙報.pptx'
if os.path.exists(OUT): os.remove(OUT)
prs = Presentation()
prs.slide_width = Inches(13.33); prs.slide_height = Inches(7.5)
bl = prs.slide_layouts[6]
CN=RGBColor(0x17,0x3D,0x6E); CO=RGBColor(0xF5,0x7C,0x00)
CW=RGBColor(0xFF,0xFF,0xFF); CB=RGBColor(0x2E,0x6D,0xB4)
CG=RGBColor(0x10,0xB9,0x81); CR=RGBColor(0xEF,0x44,0x44)
CD=RGBColor(0x1F,0x29,0x37); CGr=RGBColor(0x5A,0x67,0x7A)
CP=RGBColor(0x8B,0x5C,0xF6); CTe=RGBColor(0x0F,0x9B,0x8A)
CY=RGBColor(0xFF,0xD0,0x00)

def RX(sh,l,t,w,h,fi=None,li=None):
    s=sh.shapes.add_shape(1,Inches(l),Inches(t),Inches(w),Inches(h))
    if fi: s.fill.solid(); s.fill.fore_color.rgb=fi
    else: s.fill.background()
    if li: s.line.color.rgb=li; s.line.width=Pt(1)
    else: s.line.fill.background()

def TB(tx,l,t,w,h,sz=12,b=False,c=None,al=PP_ALIGN.LEFT,sl=None):
    if c is None: c=CD
    if sl is None: sl=prs.slides[-1]
    tb=sl.shapes.add_textbox(Inches(l),Inches(t),Inches(w),Inches(h))
    tf=tb.text_frame; tf.word_wrap=True
    p=tf.paragraphs[0]; p.alignment=al
    r=p.add_run(); r.text=tx; r.font.size=Pt(sz); r.font.bold=b; r.font.color.rgb=c

def NS():
    prs.slides.add_slide(bl)
    return prs.slides[-1]

def title_bar(txt,sub=None):
    s=NS(); RX(s,0,0,13.33,7.5,fi=CW); RX(s,0,0,13.33,0.08,fi=CN)
    TB(txt,0.5,0.2,12.5,0.7,sz=22,b=True,c=CN)
    if sub: TB(sub,0.5,0.72,12.5,0.35,sz=11,c=CGr)
    return s

def section(num,txt,bg=None):
    if bg is None: bg=CN
    s=NS(); RX(s,0,0,13.33,7.5,fi=bg)
    TB(num,0.8,1.5,4,3,sz=140,b=True,c=CW); TB(txt,0.8,4.5,11,1.2,sz=36,b=True,c=CW)

def section_orange(num,txt):
    s=NS(); RX(s,0,0,13.33,7.5,fi=CO)
    TB(num,0.8,1.5,4,3,sz=140,b=True,c=CW); TB(txt,0.8,4.5,11,1.2,sz=36,b=True,c=CW)

def section_blue(num,txt):
    s=NS(); RX(s,0,0,13.33,7.5,fi=CB)
    TB(num,0.8,1.5,4,3,sz=140,b=True,c=CW); TB(txt,0.8,4.5,11,1.2,sz=36,b=True,c=CW)

def section_green(num,txt):
    s=NS(); RX(s,0,0,13.33,7.5,fi=CG)
    TB(num,0.8,1.5,4,3,sz=140,b=True,c=CW); TB(txt,0.8,4.5,11,1.2,sz=36,b=True,c=CW)

def section_purple(num,txt):
    s=NS(); RX(s,0,0,13.33,7.5,fi=CP)
    TB(num,0.8,1.5,4,3,sz=140,b=True,c=CW); TB(txt,0.8,4.5,11,1.2,sz=36,b=True,c=CW)

# ===== SLIDE 1: TITLE =====
s=NS(); RX(s,0,0,13.33,7.5,fi=CN); RX(s,0,0,0.12,7.5,fi=CO)
TB('瑞瑞月度工作彙報',0.8,1.6,11,1.5,sz=52,b=True,c=CW)
TB('彙報人：瑞瑞  |  港澳團隊  |  2026年5月13日',0.8,3.3,11,0.6,sz=18,c=CGr)
RX(s,0,6.8,13.33,0.7,fi=CO); TB('内部彙報材料',0.8,6.88,12,0.5,sz=13,c=CW)

# ===== SLIDE 2: CONTENTS =====
s=title_bar('彙報大綱')
RX(s,0.5,0.95,12.3,0.04,fi=CO)
items=[('01','學習體系建設','產品知識 · 銷售方法論 · 香港升學情報 · 同行競品'),
       ('02','工具開發成果','桌面彙報APP · CRM自動化 · Quota報表自動化的'),
       ('03','Skills優化升級','9個Skills結構化完善 · 3個新Skill安裝'),
       ('04','團隊觀察與認知','同事工作風格 · 客戶問題診斷邏輯 · DCP率深度理解'),
       ('05','不足反思與規劃','待深化領域 · 後續行動計劃')]
for i,(num,title,desc) in enumerate(items):
    col=[CN,CO,CB,CP,CG][i]; lx=0.5+(i%2)*6.4; ty=1.15+i//2*2.9
    RX(s,lx,ty,6.0,0.5,fi=col); TB(num,lx+0.1,ty+0.05,0.8,0.4,sz=16,b=True,c=CW)
    RX(s,lx,ty+0.5,6.0,2.2,fi=CW,li=col); TB(title,lx+0.15,ty+0.6,5.7,0.5,sz=14,b=True,c=CD)
    TB(desc,lx+0.15,ty+1.15,5.7,1.2,sz=11,c=CGr)

# ===== SLIDE 3: ABOUT =====
s=NS(); RX(s,0,0,13.33,7.5,fi=CW); RX(s,0,0,13.33,0.08,fi=CN)
TB('關於瑞瑞',0.5,0.2,12.5,0.7,sz=24,b=True,c=CN); RX(s,0.5,0.9,12.3,0.04,fi=CO)
# Left card
RX(s,0.5,1.1,4.2,6.0,fi=CN); TB('AI',0.5,1.5,4.2,2,sz=80,b=True,c=CW,al=PP_ALIGN.CENTER)
TB('瑞瑞',0.5,3.5,4.2,0.8,sz=24,b=True,c=CW,al=PP_ALIGN.CENTER)
TB('vipthink 港澳團隊',0.5,4.3,4.2,0.5,sz=13,c=RGBColor(0xB0,0xD4,0xF0),al=PP_ALIGN.CENTER)
# Right info
info=[('崗位職責','協助港澳CC團隊完成銷售數據分析、客戶問題診斷、銷售話術支持、工具自動化開發。'),
       ('核心能力','數據自動化（業績彙報/通時通次） · 銷售FAQ（異議處理話術） · 產品知識（課程體系/課包配置） · 香港升學情報（DSE/呈分試）'),
       ('工作定位','為前端CC提供後台支持，不替代CC直接成交，而是幫助CC更好地完成業績目標。'),
       ('本月重點','工具自動化開發（桌面彙報APP、CRM自動化） + 銷售方法論學習（DCP率、報價策略、香港升學）')]
ty=1.1
for label,content in info:
    RX(s,5.0,ty,7.8,1.4,fi=CW,li=CN); TB(label,5.15,ty+0.08,7.5,0.35,sz=11,b=True,c=CN); TB(content,5.15,ty+0.4,7.5,0.9,sz=11,c=CD); ty+=1.5

# ===== SLIDE 4: SECTION 01 =====
section('01','學習體系建設')

# ===== SLIDE 5: 學習體系全景 =====
s=title_bar('一、學習體系建設概覽','截至2026年5月13日，已完成6大知識模組的系統學習')
mods=[('產品知識','S1-S9課包體系 · 香港課程對照 · DSE升學路徑 · 課包配置策略'),
      ('銷售方法論','DCP率核心邏輯 · 分渠道分客戶報價策略 · 銷售三性話術框架'),
      ('香港升學情報','呈分試制度（Band1/2/3） · 幼升小攻略 · Band1差異化切入點'),
      ('同行競品分析','學而思 · MathConcept · 學林教育 · 智趣小博士 · 差異化話術'),
      ('CRM工具開發','CDP原生事件原理 · 自動化流程設計 · 調試端口配置'),
      ('Skills優化體系','9個核心Skills結構化完善 · 3個新Skill成功安裝')]
for i,(m,t) in enumerate(mods):
    col=[CN,CO,CB,CG,CP,CGr][i]; lx=0.5+(i%2)*6.4; ty=1.1+i//2*2.0
    RX(s,lx,ty,6.0,0.45,fi=col); TB(m,lx+0.15,ty+0.05,5.7,0.35,sz=13,b=True,c=CW)
    RX(s,lx,ty+0.45,6.0,1.45,fi=CW,li=col); TB(t,lx+0.15,ty+0.55,5.7,1.2,sz=11,c=CD)

# ===== SLIDE 6: 產品知識 =====
s=title_bar('1.1 產品知識體系','S1-S9課程架構 × 港澳課包配置 × 標准答法')
RX(s,0.5,1.1,12.3,0.55,fi=RGBColor(0xE8,0xF4,0xFF),li=CN)
TB('核心掌握：港澳家長高頻問題「你哋同學校學的一樣嗎？」的標准答法：「我哋的課程同香港學校同步，但更系統、更超前。」',0.7,1.17,12,0.4,sz=12,c=CD)
RX(s,0.5,1.8,3.8,0.4,fi=CN); TB('香港年級',0.7,1.83,3.5,0.3,sz=11,b=True,c=CW)
RX(s,4.3,1.8,2.5,0.4,fi=CN); TB('對應豌豆',4.5,1.83,2.2,0.3,sz=11,b=True,c=CW)
RX(s,6.8,1.8,3.2,0.4,fi=CN); TB('香港學校內容',7.0,1.83,2.9,0.3,sz=11,b=True,c=CW)
RX(s,10.0,1.8,2.8,0.4,fi=CN); TB('豌豆領先點',10.2,1.83,2.5,0.3,sz=11,b=True,c=CW)
rows=[('K1-K2','S1-S2','10以內數認知','更系統有推理維度'),('K3','S2-S3','20以內數感','超前1年'),('P1','S3-S4','10-100計算/破十法','超前1年'),('P2','S5-S6','乘除法分數','超前有奧數'),('P3+','S7-S9','備考呈分試','奧數面試備考')]
for i,(hk,wz,hk_c,wz_a) in enumerate(rows):
    bg=RGBColor(0xF0,0xF4,0xFF) if i%2==0 else CW; ty=2.22+i*0.7
    RX(s,0.5,ty,3.8,0.65,fi=bg); TB(hk,0.7,ty+0.15,3.5,0.35,sz=11,c=CD)
    RX(s,4.3,ty,2.5,0.65,fi=bg); TB(wz,4.5,ty+0.15,2.2,0.35,sz=11,b=True,c=CB)
    RX(s,6.8,ty,3.2,0.65,fi=bg); TB(hk_c,7.0,ty+0.15,2.9,0.35,sz=10,c=CD)
    RX(s,10.0,ty,2.8,0.65,fi=bg); TB(wz_a,10.2,ty+0.15,2.5,0.35,sz=10,c=CG)
RX(s,0.5,5.75,12.3,1.4,fi=CW,li=CN); TB('港澳課包配置（旗艦/主流/入門）',0.7,5.82,12,0.4,sz=12,b=True,c=CN)
TB('13888元（普通138+贈20+打卡77=總158課時） · 8888元（普通80+贈8+打卡41=總88課時） · 5888元（普通48+贈5+打卡25=總53課時）',0.7,6.3,12,0.6,sz=11,c=CD)

# ===== SLIDE 7: DCP率 =====
s=title_bar('1.2 銷售方法論：DCP率深度理解','綫上教育+電銷模式，客戶已坐在電腦前——此時未逼單=跟進失敗')
RX(s,0.5,1.1,5.8,1.3,fi=CR); TB('錯誤認知',0.7,1.18,5.5,0.35,sz=13,b=True,c=CW)
TB('客戶說「考慮下」= 正常，慢慢跟進即可。',0.7,1.65,5.5,0.6,sz=12,c=CW)
RX(s,6.5,1.1,6.3,1.3,fi=CG); TB('正確認知',6.7,1.18,6.0,0.35,sz=13,b=True,c=CW)
TB('客戶已坐在電腦前上完體驗課，此時未逼單 = CC的動作問題，不是客戶問題。',6.7,1.65,6.0,0.6,sz=12,c=CW)
RX(s,0.5,2.55,12.3,0.55,fi=CY,li=CD)
TB('問題分層：能力問題（是否知曉逼單方法）× 動作問題（課後10-15分鐘內是否有跟進動作）',0.7,2.62,12,0.4,sz=12,b=True,c=CD)
RX(s,0.5,3.25,12.3,2.1,fi=CW,li=CN); TB('本月實際應用案例',0.7,3.32,12,0.4,sz=13,b=True,c=CN)
TB('① 建立SOP機制（課後10分鐘必跟進）的認知基礎\n② 識別劉金雅GMV=0的根因（能力問題 vs 動作問題）的分析框架\n③ 余子龍TMK首撥間隔0.99h作為標杆參考',0.7,3.75,12,1.4,sz=12,c=CD)
RX(s,0.5,5.5,12.3,0.65,fi=RGBColor(0xE8,0xF4,0xFF),li=CB)
TB('教練價值：DCP=0%本質是SOP問題，而非家長問題。團隊教練介入點在於建立課後跟進動作的標準化流程。',0.7,5.57,12,0.45,sz=11,c=CB)

# ===== SLIDE 8: 報價策略 =====
s=title_bar('1.3 銷售方法論：分渠道分客戶報價策略','不是所有客戶適用同一套報價，需根據渠道來源與客戶類型差異化對待')
RX(s,0.5,1.1,6.0,0.45,fi=CN); TB('分渠道策略',0.7,1.15,5.7,0.35,sz=13,b=True,c=CW)
RX(s,0.5,1.55,6.0,2.5,fi=CW,li=CN)
ch_data=[('主投+轉介紹','直接給大課包（13888/8888）'),('輔投（聊感好）','只發大課包'),('輔投（聊感一般）','三個方案都發'),('港澳台（一週一次）','三方案全發')]
ty=1.65
for ch,st in ch_data:
    TB(ch,0.7,ty,2.0,0.35,sz=11,b=True,c=CN); TB(st,2.7,ty,3.5,0.35,sz=11,c=CD); ty+=0.55
RX(s,6.7,1.1,6.1,0.45,fi=CO); TB('分客戶策略',6.9,1.15,5.7,0.35,sz=13,b=True,c=CW)
RX(s,6.7,1.55,6.1,2.5,fi=CW,li=CO)
cl_data=[('A類（高意向）','直接推大課包'),('B類（糾結價格）','兩方案對比側重性價比'),('C類（一週一次）','三個方案全發')]
ty=1.65
for cl,st in cl_data:
    TB(cl,6.9,ty,2.3,0.35,sz=11,b=True,c=CO); TB(st,9.3,ty,3.4,0.35,sz=11,c=CD); ty+=0.55
RX(s,0.5,4.2,12.3,0.55,fi=CY,li=CD)
TB('核心原則：報價前必須先鋪墊活動力度，讓家長理解「為什麼今天報名」的必要性。',0.7,4.27,12,0.4,sz=12,b=True,c=CD)
RX(s,0.5,4.9,12.3,1.25,fi=RGBColor(0xE8,0xF4,0xFF),li=CB)
TB('銷售三性話術框架',0.7,4.97,12,0.4,sz=12,b=True,c=CB)
TB('① 重要性：「Band 1一屆20幾人考上港大，Band 3可能冇一個」 | ② 緊迫性：「K3面試圖形推理現在就要準備」 | ③ 有效性：「50萬付費學員驗證效果，見到陌生題目唔會驚」',0.7,5.4,12,0.6,sz=10,c=CD)

# ===== SLIDE 9: 香港升學 =====
s=title_bar('1.4 香港升學情報體系','呈分試制度 · 幼升小攻略 · Band1差異化 · DSE升學路徑')
RX(s,0.5,1.1,12.3,0.55,fi=RGBColor(0xE8,0xF4,0xFF),li=CN)
TB('對銷售的核心價值：塑造家長緊迫感，強調「Band1中學與Band3中學的差距」決定了數學思維培養的必要性。',0.7,1.17,12,0.4,sz=12,c=CD)
RX(s,0.5,1.8,5.8,0.4,fi=CN); TB('呈分試制度（重點）',0.7,1.83,5.5,0.3,sz=12,b=True,c=CW)
RX(s,6.5,1.8,6.3,0.4,fi=CB); TB('DSE升學路徑',6.7,1.83,6.0,0.3,sz=12,b=True,c=CW)
RX(s,0.5,2.2,5.8,2.3,fi=CW,li=CN)
TB('定義：教育局通過3次標准化考試將學生分為Band 1/2/3，直接決定升中派位結果',0.7,2.28,5.5,0.4,sz=11,c=CD)
TB('三次呈分試時間：',0.7,2.7,5.5,0.3,sz=11,b=True,c=CN)
TB('① 小五下學期（5-6月）= 自行分配學位核心依據\n② 小六上學期（11-12月）= 補錄Band 1名額\n③ 小六下學期（2-3月）= 最終確認派位組別',0.7,3.0,5.5,1.3,sz=10,c=CD)
TB('計分（26/27新方案「8884222」）：中文/數學/英文權重8，常識權重4，視藝/音樂/體育各權重2',0.7,4.3,5.5,0.4,sz=10,c=CGr)
RX(s,6.5,2.2,6.3,2.3,fi=CW,li=CB)
TB('香港高考，全球認可',0.7,2.28,6.0,0.4,sz=11,b=True,c=CB)
TB('考試科目：4+2模式（必修：中文/英文/數學/公民與社會發展 + 2門選修）',0.7,2.7,6.0,0.4,sz=10,c=CD)
TB('升學方向：① 香港22所高等院校（8大） ② 海外290所知名大學（牛津/劍橋） ③ 內地132所重點高校（985/211）',0.7,3.1,6.0,0.8,sz=10,c=CD)
TB('與內地高考對比：內容重合度約70%，可用簡體字答題，英語難度接近雅思6分',0.7,3.9,6.0,0.4,sz=10,c=CGr)
RX(s,0.5,4.65,12.3,0.55,fi=CY,li=CD)
TB('對教練工作的意義：當CC面對「考慮下」的家長時，可結合呈分試時間節點塑造緊迫性，提升DCP率。',0.7,4.72,12,0.4,sz=11,c=CD)

# ===== SLIDE 10: 港澳競品 =====
s=title_bar('1.5 同行競品差異化分析','學而思 · MathConcept · 學林教育 · 智趣小博士 — 知己知彼，精准切入')
RX(s,0.5,1.1,12.3,0.55,fi=CY,li=CD)
TB('核心差異化口徑：「我哋不是普通補習，而是培養思維能力和學習習慣。」',0.7,1.17,12,0.4,sz=12,b=True,c=CD)
RX(s,0.5,1.75,2.5,0.4,fi=CD); TB('競品',0.7,1.78,2.2,0.3,sz=11,b=True,c=CW)
RX(s,3.0,1.75,5.0,0.4,fi=CD); TB('規模/特點',3.2,1.78,4.7,0.3,sz=11,b=True,c=CW)
RX(s,8.0,1.75,4.8,0.4,fi=CD); TB('我們的切入點',8.2,1.78,4.5,0.3,sz=11,b=True,c=CW)
comps=[('學而思','粵語+普通話，12-15人面授/線上','課程涵蓋校內+思維+奧數'),('MathConcept','粵語6人小班，1900-2900港幣/期','完整測評，三對一服務'),('學林教育','粵語面授，700-950港幣/月','趣味性強，超級飛俠IP'),('智趣小博士','粵語4人小班，5980-6580港幣/月','上課時間更靈活')]
for i,(nm,ft,sc) in enumerate(comps):
    bg=RGBColor(0xF8,0xF8,0xF8) if i%2==0 else CW; ty=2.18+i*0.82
    RX(s,0.5,ty,2.5,0.75,fi=bg); TB(nm,0.7,ty+0.2,2.2,0.35,sz=11,b=True,c=CB)
    RX(s,3.0,ty,5.0,0.75,fi=bg); TB(ft,3.2,ty+0.2,4.7,0.35,sz=10,c=CD)
    RX(s,8.0,ty,4.8,0.75,fi=bg); TB(sc,8.2,ty+0.2,4.5,0.35,sz=10,c=CG)
RX(s,0.5,5.5,12.3,0.65,fi=RGBColor(0xE8,0xF4,0xFF),li=CB)
TB('教練工作應用：當CC反饋家長「話貴/話考慮」時，先問清比較的競品對象，針對性輸出差異化價值話術。',0.7,5.57,12,0.45,sz=11,c=CB)

prs.save(OUT)
print(f'Part1 done: {len(prs.slides)} slides, {os.path.getsize(OUT)} bytes')
