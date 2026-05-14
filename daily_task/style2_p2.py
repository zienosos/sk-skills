#!/usr/bin/env python3
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import sys, os, shutil
sys.stdout.reconfigure(encoding='utf-8')
OUT = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度工作彙報_美化版.pptx'
TMP = r'C:\Users\wangzengzeng\Desktop\_美化_tmp.pptx'
if os.path.exists(TMP): os.remove(TMP)
shutil.copy(OUT, TMP)
prs = Presentation(TMP)
bl = prs.slide_layouts[6]

NAVY=RGBColor(0x17,0x3D,0x6E); ORG=RGBColor(0xF5,0x7C,0x00)
WHT=RGBColor(0xFF,0xFF,0xFF); BLU=RGBColor(0x2E,0x6D,0xB4)
GRN=RGBColor(0x10,0xB9,0x81); RED=RGBColor(0xEF,0x44,0x44)
DK=RGBColor(0x1F,0x29,0x37); GRY=RGBColor(0x5A,0x67,0x7A)
PRP=RGBColor(0x8B,0x5C,0xF6); TEL=RGBColor(0x0F,0x9B,0x8A)
YLW=RGBColor(0xFF,0xD0,0x00); LBL=RGBColor(0xE8,0xF4,0xFF)

SLIDE_NUM = 6

def new_slide():
    global SLIDE_NUM
    prs.slides.add_slide(bl)
    SLIDE_NUM += 1
    return prs.slides[-1], SLIDE_NUM

def R(sh,l,t,w,h,fi=None,li=None,lw=Pt(1.5)):
    s=sh.shapes.add_shape(1,Inches(l),Inches(t),Inches(w),Inches(h))
    if fi: s.fill.solid(); s.fill.fore_color.rgb=fi
    else: s.fill.background()
    if li: s.line.color.rgb=li; s.line.width=lw
    else: s.line.fill.background()

def T(sh,tx,l,t,w,h,sz=12,b=False,c=None,al=PP_ALIGN.LEFT,font='Microsoft YaHei'):
    if c is None: c=DK
    tb=sh.shapes.add_textbox(Inches(l),Inches(t),Inches(w),Inches(h))
    tf=tb.text_frame; tf.word_wrap=True
    p=tf.paragraphs[0]; p.alignment=al
    r=p.add_run(); r.text=tx; r.font.size=Pt(sz)
    r.font.bold=b; r.font.color.rgb=c; r.font.name=font

def page_num(sh, num):
    T(sh, f'{num}', 12.9, 7.1, 0.4, 0.3, 9, False, GRY, al=PP_ALIGN.RIGHT)

def std_header(sh, title, sub=None, pg=1):
    R(sh, 0, 0, 13.33, 7.5, WHT)
    R(sh, 0, 0, 13.33, 0.95, NAVY)
    R(sh, 0, 0.95, 13.33, 0.07, ORG)
    T(sh, title, 0.4, 0.18, 12.5, 0.6, 22, True, WHT)
    if sub: T(sh, sub, 0.4, 0.72, 12.5, 0.3, 10, False, RGBColor(0xB0,0xD4,0xF0))
    page_num(sh, pg)

def sec_slide(num, title, sub=None, bg=NAVY):
    sh, n = new_slide()
    R(sh, 0, 0, 13.33, 7.5, bg)
    R(sh, 0, 0, 0.2, 7.5, ORG)
    T(sh, num, 0.5, 0.6, 5, 5, 160, True, WHT, al=PP_ALIGN.LEFT)
    T(sh, title, 0.5, 4.4, 12, 1.5, 42, True, WHT, al=PP_ALIGN.LEFT)
    if sub: T(sh, sub, 0.5, 5.9, 12, 0.6, 16, False, RGBColor(0xB0,0xD4,0xF0), al=PP_ALIGN.LEFT)
    page_num(sh, n)

# ==================================================================
# SLIDE 7: DCP Rate
# ==================================================================
sh, n = new_slide()
std_header(sh, '1.2 銷售方法論：DCP率深度理解', '線上教育+電銷模式：客戶已坐在電腦前——此時未逼單=跟進失敗', n)
# Wrong vs Right
R(sh, 0.5, 1.15, 5.8, 0.42, RED); T(sh, '錯誤認知', 0.65, 1.22, 5.5, 0.28, 13, True, WHT)
R(sh, 0.5, 1.57, 5.8, 1.15, WHT, RED)
T(sh, '客戶說「考慮下」= 正常，慢慢跟進即可。', 0.65, 1.67, 5.5, 0.9, 12, False, DK)
R(sh, 6.5, 1.15, 6.3, 0.42, GRN); T(sh, '正確認知', 6.65, 1.22, 6.0, 0.28, 13, True, WHT)
R(sh, 6.5, 1.57, 6.3, 1.15, WHT, GRN)
T(sh, '客戶已坐在電腦前上完體驗課，此時未逼單 = CC的動作問題，不是客戶問題。', 6.65, 1.67, 6.0, 0.9, 12, False, DK)
# Banner
R(sh, 0.5, 2.85, 12.3, 0.52, YLW, DK)
T(sh, '問題分層：能力問題（是否知曉逼單方法）× 動作問題（課後10-15分鐘內是否有跟進動作）', 0.65, 2.92, 12, 0.38, 12, True, DK)
# Cases
R(sh, 0.5, 3.5, 12.3, 0.38, NAVY); T(sh, '本月實際應用案例', 0.65, 3.56, 12, 0.28, 12, True, WHT)
cases=['① 建立SOP機制（課後10分鐘必跟進）的認知基礎',
       '② 識別劉金雅GMV=0的根因（能力問題 vs 動作問題）的分析框架',
       '③ 余子龍TMK首撥間隔0.99h作為標杆參考']
ty=4.02
for c in cases:
    R(sh, 0.5, ty, 0.1, 0.1, ORG)
    T(sh, c, 0.72, ty, 12, 0.38, 11, False, DK); ty+=0.46
# Coach value
R(sh, 0.5, 5.55, 12.3, 1.3, LBL, BLU)
T(sh, '教練價值', 0.65, 5.62, 12, 0.38, 12, True, BLU)
T(sh, 'DCP=0%本質是SOP問題，而非家長問題。團隊教練介入點在於建立課後跟進動作的標准化流程。', 0.65, 6.05, 12, 0.7, 12, False, DK)

# ==================================================================
# SLIDE 8: Pricing Strategy
# ==================================================================
sh, n = new_slide()
std_header(sh, '1.3 分渠道分客戶報價策略', '不是所有客戶適用同一套報價，需根據渠道來源與客戶類型差異化對待', n)
# Channel
R(sh, 0.5, 1.15, 5.8, 0.42, NAVY); T(sh, '分渠道策略', 0.65, 1.22, 5.5, 0.28, 13, True, WHT)
R(sh, 0.5, 1.57, 5.8, 2.2, WHT, NAVY)
ch=[('主投+轉介紹','直接給大課包（13,888/8,688）'),('輔投（聊感好）','只發大課包'),
    ('輔投（聊感一般）','三個方案都發'),('港澳台（一週一次）','三方案全發')]
ty=1.72
for nm,dt in ch:
    R(sh, 0.5, ty, 0.1, 0.1, NAVY)
    T(sh, nm+':', 0.72, ty, 1.9, 0.35, 10, True, NAVY)
    T(sh, dt, 2.65, ty, 3.5, 0.35, 10, False, DK); ty+=0.5
# Customer
R(sh, 6.5, 1.15, 6.3, 0.42, ORG); T(sh, '分客戶策略', 6.65, 1.22, 6.0, 0.28, 13, True, WHT)
R(sh, 6.5, 1.57, 6.3, 2.2, WHT, ORG)
cl=[('A類（高意向）','直接推大課包'),('B類（糾結價格）','兩方案對比側重性價比'),('C類（一週一次）','三個方案全發')]
ty=1.72
for nm,dt in cl:
    R(sh, 6.5, ty, 0.1, 0.1, ORG)
    T(sh, nm+':', 6.72, ty, 2.3, 0.35, 10, True, ORG)
    T(sh, dt, 9.05, ty, 3.6, 0.35, 10, False, DK); ty+=0.55
# Principle
R(sh, 0.5, 3.9, 12.3, 0.5, YLW, DK)
T(sh, '核心原則：報價前必須先鋪墊活動力度，讓家長理解「為什麼今天報名」的必要性。', 0.65, 3.97, 12, 0.38, 12, True, DK)
# 3 properties
R(sh, 0.5, 4.55, 12.3, 0.38, PRP); T(sh, '銷售三性話術框架', 0.65, 4.61, 12, 0.28, 12, True, WHT)
props=[('重要性','「Band 1一屆20幾人考上港大，Band 3可能冇一個」',NAVY),
       ('緊迫性','「K3面試圖形推理現在就要準備」',ORG),
       ('有效性','「50萬付費學員驗證效果，見到陌生題目唔會驚」',BLU)]
lx=0.5
for nm,dt,col in props:
    R(sh, lx, 5.05, 4.0, 0.38, col); T(sh, nm, lx+0.15, 5.11, 3.7, 0.28, 12, True, WHT)
    R(sh, lx, 5.43, 4.0, 1.15, WHT, col)
    T(sh, dt, lx+0.15, 5.53, 3.7, 0.95, 11, False, DK); lx+=4.15

# ==================================================================
# SLIDE 9: HK Education
# ==================================================================
sh, n = new_slide()
std_header(sh, '1.4 香港升學情報體系', '呈分試制度 · Band1差異化 · DSE升學路徑', n)
R(sh, 0.5, 1.15, 12.3, 0.5, LBL, NAVY)
T(sh, '對銷售核心價值：塑造家長緊迫感，強調「Band1中學與Band3中學的差距」決定了數學思維培養的必要性。', 0.65, 1.22, 12, 0.38, 12, False, DK)
# Left: 呈分試
R(sh, 0.5, 1.8, 5.8, 0.42, NAVY); T(sh, '呈分試制度（重點）', 0.65, 1.87, 5.5, 0.28, 12, True, WHT)
R(sh, 0.5, 2.22, 5.8, 2.65, WHT, NAVY)
T(sh, '定義：教育局通過3次標准化考試將學生分為Band 1/2/3，直接決定升中派位結果', 0.65, 2.32, 5.5, 0.4, 10, False, DK)
T(sh, '三次呈分試時間：', 0.65, 2.73, 5.5, 0.3, 11, True, NAVY)
for i,ln in enumerate(['① 小五下學期（5-6月）= 自行分配學位核心依據',
    '② 小六上學期（11-12月）= 補錄Band 1名額','③ 小六下學期（2-3月）= 最終確認派位組別']):
    R(sh, 0.5, 3.08+i*0.5, 0.1, 0.1, ORG)
    T(sh, ln, 0.72, 3.08+i*0.5, 5.4, 0.42, 10, False, DK)
# Right: DSE
R(sh, 6.5, 1.8, 6.3, 0.42, BLU); T(sh, 'DSE升學路徑', 6.65, 1.87, 6.0, 0.28, 12, True, WHT)
R(sh, 6.5, 2.22, 6.3, 2.65, WHT, BLU)
T(sh, '香港高考，全球認可', 6.65, 2.32, 6.0, 0.35, 11, True, BLU)
T(sh, '考試科目：4+2模式（必修：中文/英文/數學/公民與社會發展 + 2門選修）', 6.65, 2.68, 6.0, 0.4, 10, False, DK)
T(sh, '升學方向：① 香港22所高等院校（8大） ② 海外290所知名大學 ③ 內地132所重點高校', 6.65, 3.1, 6.0, 0.55, 10, False, DK)
T(sh, '與內地高考對比：內容重合度約70%，可用簡體字答題，英語難度接近雅思6分', 6.65, 3.65, 6.0, 0.35, 9, False, GRY)
# Band table
R(sh, 0.5, 5.0, 12.3, 0.38, RED); T(sh, 'Band1 vs Band3 差異（影響家長決策的核心數據）', 0.65, 5.06, 12, 0.28, 11, True, WHT)
band=[('Band1A中學','一屆20+學生考入港大醫科','港三大醫科/法律/環球金融'),
      ('Band3中學','一屆可能冇一個學生考入港八大','升學出路有限')]
lx=0.5
for nm,d1,d2 in band:
    col=RED if 'Band1' in nm else GRY
    R(sh, lx, 5.42, 6.0, 0.38, col); T(sh, nm, lx+0.1, 5.48, 5.7, 0.28, 11, True, WHT)
    R(sh, lx, 5.8, 6.0, 0.78, WHT, col)
    T(sh, d1, lx+0.15, 5.86, 5.7, 0.3, 10, False, DK); T(sh, d2, lx+0.15, 6.18, 5.7, 0.3, 10, False, DK); lx+=6.15

# ==================================================================
# SLIDE 10: Competitor Analysis
# ==================================================================
sh, n = new_slide()
std_header(sh, '1.5 同行競品差異化分析', '學而思 · MathConcept · 學林教育 · 智趣小博士', n)
R(sh, 0.5, 1.15, 12.3, 0.5, YLW, DK)
T(sh, '核心差異化口徑：「我哋不是普通補習，而是培養思維能力和學習習慣。」', 0.65, 1.22, 12, 0.38, 12, True, DK)
# Table
hdrs=[('競品',2.5),('規模/特點',4.5),('我們的切入點',5.3)]
tx=0.5; ty=1.8
for h,w in hdrs:
    R(sh, tx, ty, w, 0.42, NAVY); T(sh, h, tx+0.1, ty+0.08, w-0.2, 0.28, 11, True, WHT); tx+=w
comps=[('學而思','粵語+普通話，12-15人面授/線上','課程涵蓋校內+思維+奧數'),
       ('MathConcept','粵語6人小班，1900-2900港幣/期','完整測評，三對一服務'),
       ('學林教育','粵語面授，700-950港幣/月','趣味性強，超級飛俠IP'),
       ('智趣小博士','粵語4人小班，5980-6580港幣/月','上課時間更靈活')]
for ri,(nm,ft,sc) in enumerate(comps):
    ty+=0.42; bg=LBL if ri%2==0 else WHT
    tx=0.5
    for ci,(cell,w) in enumerate(zip([nm,ft,sc],[2.5,4.5,5.3])):
        R(sh, tx, ty, w, 0.72, bg, RGBColor(0xE0,0xE8,0xF0))
        clr=BLU if ci==0 else DK; bld=(ci==0)
        T(sh, cell, tx+0.12, ty+0.12, w-0.2, 0.5, 10, bld, clr); tx+=w
R(sh, 0.5, 4.75, 12.3, 0.6, LBL, BLU)
T(sh, '教練工作應用：當CC反饋家長「話貴/話考慮」時，先問清比較的競品對象，針對性輸出差異化價值話術。', 0.65, 4.81, 12, 0.45, 11, False, BLU)

# ==================================================================
# SLIDE 11: Section 02
# ==================================================================
sec_slide('02', '工具開發成果', '桌面彙報APP · CRM自動化 · Quota報表自動下發', bg=ORG)

# ==================================================================
# SLIDE 12: Desktop APP
# ==================================================================
sh, n = new_slide()
std_header(sh, '二、工具開發成果（一）：桌面彙報APP', '圖形界面，一鍵發送至對應釘釘群', n)
R(sh, 0.5, 1.15, 12.3, 0.5, LBL, NAVY)
T(sh, '開發背景：此前業績彙報需手動打開Excel、複製數據、粘貼到文檔、發送釘釘，每人次需15-20分鐘。', 0.65, 1.22, 12, 0.38, 12, False, DK)
R(sh, 0.5, 1.78, 5.8, 0.42, NAVY); T(sh, '功能說明', 0.65, 1.85, 5.5, 0.28, 13, True, WHT)
R(sh, 0.5, 2.2, 5.8, 2.85, WHT, NAVY)
fns=[('[1] 02组分渠道報告 → 02組釘釘群','02組成員業績數據'),
     ('[2] 03组分渠道報告 → 03組釘釘群','03組成員業績數據'),
     ('[3] 每日業績彙報 → 港澳5月馬到成功群','T+2未約課/T+1曠課取消/超7未跟進'),
     ('[4] 全部報告 → 按順序執行全部報告','一鍵完成所有報告')]
ty=2.35
for fn,desc in fns:
    T(sh, fn, 0.65, ty, 2.5, 0.35, 11, True, NAVY); T(sh, desc, 3.15, ty, 3.2, 0.35, 10, False, DK); ty+=0.65
R(sh, 6.5, 1.78, 6.3, 0.42, GRN); T(sh, '實際效果', 6.65, 1.85, 6.0, 0.28, 13, True, WHT)
R(sh, 6.5, 2.2, 6.3, 2.85, WHT, GRN)
effs=[('省時效率','每報告節省15-20分鐘'),('操作簡化','從4步手動操作壓縮為1步點擊'),
      ('覆蓋範圍','02組/03組分渠道+港澳每日業績'),('報告流程','飛書文檔 → 用户確認 → 釘釘群'),
      ('使用位置','桌面/瑞瑞彙報工具.bat')]
ty=2.35
for lb,dt in effs:
    T(sh, lb+':', 6.65, ty, 1.8, 0.35, 11, True, GRN); T(sh, dt, 8.45, ty, 4.2, 0.35, 10, False, DK); ty+=0.55
R(sh, 0.5, 5.18, 12.3, 0.6, LBL, BLU)
T(sh, '後續優化方向：加入自動填寫GMV數據、落後CC識別邏輯，實現真正意義上的「一鍵彙報」。', 0.65, 5.24, 12, 0.45, 11, False, BLU)

# ==================================================================
# SLIDE 13: CRM Automation
# ==================================================================
sh, n = new_slide()
std_header(sh, '二、工具開發成果（二）：CRM深服轉移自動化', '成功破解CRM系統Vue SPA的技術限制', n)
R(sh, 0.5, 1.15, 12.3, 0.5, RGBColor(0xFF,0xF0,0xE0), RED)
T(sh, '技術攻關：CRM為Vue單頁應用，JS eval中的.click()對CDP協議瀏覽器不生效，必須使用CDP原生Input.dispatchMouseEvent坐標點擊。', 0.65, 1.22, 12, 0.38, 12, True, RED)
R(sh, 0.5, 1.78, 12.3, 0.38, NAVY); T(sh, '操作流程（4步）', 0.65, 1.84, 12, 0.28, 12, True, WHT)
steps=[('Step 1','搜索學員','右上角搜索框輸入「豌豆ID或大賬戶ID」→ 回車'),
       ('Step 2','轉移CC','詳情頁右側跟進人信息板 → 點擊藍色「[轉移CC]」'),
       ('Step 3','選擇顧問','彈出對話框 → 級聯選擇器輸入顧問人名 → 點擊搜索建議項'),
       ('Step 4','確認轉移','點擊右下角綠色「確認」按鈕')]
ty=2.22
for step,nm,dt in steps:
    col=NAVY if 'Step 1' in step else (ORG if 'Step 3' in step else BLU)
    R(sh, 0.5, ty, 1.2, 0.5, col); T(sh, step, 0.55, ty+0.1, 1.1, 0.3, 11, True, WHT)
    R(sh, 1.7, ty, 2.0, 0.5, WHT, col); T(sh, nm, 1.8, ty+0.1, 1.8, 0.3, 11, True, col)
    R(sh, 3.7, ty, 9.1, 0.5, WHT, RGBColor(0xE0,0xE8,0xF0)); T(sh, dt, 3.85, ty+0.1, 8.8, 0.3, 11, False, DK); ty+=0.6
R(sh, 0.5, 4.7, 12.3, 0.38, GRN); T(sh, '驗證結果', 0.65, 4.76, 12, 0.28, 12, True, WHT)
R(sh, 0.5, 5.08, 12.3, 1.55, WHT, GRN)
T(sh, '2026-05-13成功完成2次轉移操作：', 0.65, 5.18, 12, 0.35, 11, True, GRN)
T(sh, '學員ID 28205617 → 潘海麗  |  學員ID 28238870 → 潘海麗', 0.65, 5.53, 12, 0.35, 11, False, DK)
T(sh, '結論：全流程無需分步確認，一鍵自動執行完畢。腳本：daily_task/crm_transfer_28238870.py', 0.65, 5.9, 12, 0.35, 10, False, GRY)
R(sh, 0.5, 6.75, 12.3, 0.5, LBL, BLU)
T(sh, '關鍵規則（永久記住）：CRM CDP操作必須用原生坐標點擊，嚴禁使用JS eval內的.click()。', 0.65, 6.81, 12, 0.38, 11, True, BLU)

# ==================================================================
# SLIDE 14: Quota Report
# ==================================================================
sh, n = new_slide()
std_header(sh, '二、工具開發成果（三）：Quota報表自動下發', '騰訊企業郵箱 → ZIP → PNG圖表 → 釘釘群', n)
R(sh, 0.5, 1.15, 12.3, 0.45, LBL, BLU)
T(sh, '觸發條件：用户發送「發送Quota報表」指令', 0.65, 1.22, 12, 0.32, 11, False, BLU)
R(sh, 0.5, 1.72, 12.3, 0.38, NAVY); T(sh, '完整流程', 0.65, 1.78, 12, 0.28, 12, True, WHT)
flow=[('Step 1','連接騰訊企業郵箱IMAP','wangzengzeng@hltn.com，IMAP：imap.exmail.qq.com'),
      ('Step 2','下載ZIP附件','主題包含「分渠道配額策略」'),
      ('Step 3','解壓讀取Excel','按渠道（海外投放/KOL）分別計算'),
      ('Step 4','按CC分TL篩選','港澳CC02組 / 港澳CC03組'),
      ('Step 5','生成PNG圖表','海外投放_final.png / KOL_final.png'),
      ('Step 6','發送至釘釘群','海外投放→對應群組，KOL→對應群組')]
ty=2.15
for st,nm,dt in flow:
    R(sh, 0.5, ty, 1.2, 0.45, BLU); T(sh, st, 0.55, ty+0.08, 1.1, 0.3, 10, True, WHT)
    R(sh, 1.7, ty, 2.0, 0.45, WHT, BLU); T(sh, nm, 1.8, ty+0.08, 1.8, 0.3, 10, True, BLU)
    R(sh, 3.7, ty, 9.1, 0.45, WHT, RGBColor(0xE0,0xE8,0xF0)); T(sh, dt, 3.85, ty+0.08, 8.8, 0.3, 10, False, DK); ty+=0.55
R(sh, 0.5, 5.5, 12.3, 0.5, LBL, GRN)
T(sh, '腳本位置：daily_task/download_zip_v3.py + daily_task/generate_final_charts.py', 0.65, 5.56, 12, 0.38, 11, False, GRN)

# ==================================================================
# SLIDE 15: Section 03
# ==================================================================
sec_slide('03', 'Skills優化升級', '9個核心Skills結構化完善 · 3個新Skill成功安裝', bg=BLU)

# ==================================================================
# SLIDE 16: Skills
# ==================================================================
sh, n = new_slide()
std_header(sh, '三、Skills優化升級成果', '本月優化了9個核心Skills，平均提升約40%', n)
skills=[('product-knowledge','產品知識','S1-S9 · 香港課程對照 · DSE','48→72分',NAVY),
        ('sales-faq','銷售FAQ','5個實戰案例 · 決策人處理','55→70分',ORG),
        ('performance-report','業績報告','分渠道思維 · 落後CC識別','68→78分',BLU),
        ('tongshi-tongci','通時通次播報','標准格式 · 均值計算邏輯','70→82分',GRN),
        ('cc-register','CC深服注冊','CDP必須用原生鼠標事件','65→80分',PRP),
        ('daily-report','每日報告','GMV公式強化','68→81分',TEL),
        ('desktop-control','桌面控制','Edge調試模式','82→85分',RGBColor(0x0F,0x9B,0x8A)),
        ('imap-smtp-email','郵件自動化','Quota報表自動下載流程','80→84分',GRY),
        ('proactive-agent','主動Agent','WAL Protocol · Working Buffer','85→90分',RED)]
for i,(name,title,desc,score,col) in enumerate(skills):
    lx=0.5+(i%3)*4.27; ty=1.1+i//3*2.05
    R(sh, lx, ty, 4.0, 0.38, col); T(sh, name, lx+0.12, ty+0.05, 3.8, 0.28, 9, True, WHT)
    R(sh, lx, ty+0.38, 4.0, 1.52, WHT, col)
    T(sh, title, lx+0.15, ty+0.48, 3.7, 0.35, 12, True, col)
    T(sh, desc, lx+0.15, ty+0.88, 3.7, 0.55, 9, False, GRY)
    T(sh, score, lx+0.15, ty+1.5, 3.7, 0.3, 11, True, col)
R(sh, 0.5, 6.58, 12.3, 0.5, LBL, GRN)
T(sh, '新安裝：sales-leader（銷售管理框架）+ memory-management（記憶管理）+ vipthink-crm-recording（CRM錄音分析）', 0.65, 6.64, 12, 0.38, 11, False, GRN)

prs.save(TMP)
print(f'S2 done: {SLIDE_NUM} slides')
