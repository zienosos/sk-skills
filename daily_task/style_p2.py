#!/usr/bin/env python3
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import sys, os, shutil
sys.stdout.reconfigure(encoding='utf-8')
OUT = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度工作彙報_美化版.pptx'
TMP = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度工作彙報_美化版_v2.pptx'
if os.path.exists(TMP): os.remove(TMP)
if os.path.exists(OUT) and os.path.getsize(OUT) > 100000:
    shutil.copy(OUT, TMP)
    prs = Presentation(TMP)
else:
    prs = Presentation()
    prs.slide_width = Inches(13.33)
    prs.slide_height = Inches(7.5)
bl = prs.slide_layouts[6]
NAVY=RGBColor(0x17,0x3D,0x6E); ORANGE=RGBColor(0xF5,0x7C,0x00)
WHITE=RGBColor(0xFF,0xFF,0xFF); BLUE=RGBColor(0x2E,0x6D,0xB4)
GREEN=RGBColor(0x10,0xB9,0x81); RED=RGBColor(0xEF,0x44,0x44)
DARK=RGBColor(0x1F,0x29,0x37); GREY=RGBColor(0x5A,0x67,0x7A)
PURP=RGBColor(0x8B,0x5C,0xF6); TEAL=RGBColor(0x0F,0x9B,0x8A)
YELLOW=RGBColor(0xFF,0xD0,0x00); LBLUE=RGBColor(0xE8,0xF4,0xFF)

def add_slide(prs, layout=None):
    prs.slides.add_slide(layout or bl)
    return prs.slides[-1]
def rect(slide, l, t, w, h, fill=None, line=None, lw=Pt(1)):
    s=slide.shapes.add_shape(1,Inches(l),Inches(t),Inches(w),Inches(h))
    if fill: s.fill.solid(); s.fill.fore_color.rgb=fill
    else: s.fill.background()
    if line: s.line.color.rgb=line; s.line.width=lw
    else: s.line.fill.background()
def txt(slide, text, l, t, w, h, size=12, bold=False, color=None,
        align=PP_ALIGN.LEFT, font='Microsoft YaHei'):
    if color is None: color=DARK
    tb=slide.shapes.add_textbox(Inches(l),Inches(t),Inches(w),Inches(h))
    tf=tb.text_frame; tf.word_wrap=True
    p=tf.paragraphs[0]; p.alignment=align
    r=p.add_run(); r.text=text; r.font.size=Pt(size)
    r.font.bold=bold; r.font.color.rgb=color; r.font.name=font

def section_slide(num, title, subtitle=None, bg=NAVY):
    s=add_slide(prs)
    rect(s,0,0,13.33,7.5,bg)
    rect(s,0,0,0.18,7.5,ORANGE)
    txt(s,num,0.5,0.8,4,4,160,True,WHITE,align=PP_ALIGN.LEFT)
    txt(s,title,0.5,4.2,12,1.5,40,True,WHITE,align=PP_ALIGN.LEFT)
    if subtitle:
        txt(s,subtitle,0.5,5.7,12,0.5,16,False,
            RGBColor(0xB0,0xD4,0xF0),align=PP_ALIGN.LEFT)

# SLIDE 9: HK Education
s=add_slide(prs)
rect(s,0,0,13.33,7.5,WHITE); rect(s,0,0,13.33,0.9,NAVY); rect(s,0,0.9,13.33,0.06,ORANGE)
txt(s,'1.4 香港升學情報體系',0.4,0.15,12.5,0.6,22,True,WHITE)
txt(s,'呈分試制度 · 幼升小攻略 · Band1差異化 · DSE升學路徑',0.4,0.72,12.5,0.28,10,False,GREY)
rect(s,0.5,1.1,12.3,0.52,LBLUE,NAVY)
txt(s,'對銷售核心價值：塑造家長緊迫感，強調「Band1中學與Band3中學的差距」決定了數學思維培養的必要性。',0.65,1.17,12,0.38,12,False,DARK)
# Left: 呈分試
rect(s,0.5,1.75,5.8,0.42,NAVY); txt(s,'呈分試制度（重點）',0.65,1.82,5.5,0.28,12,True,WHITE)
rect(s,0.5,2.17,5.8,2.8,WHITE,NAVY)
txt(s,'定義：教育局通過3次標准化考試將學生分為Band 1/2/3，直接決定升中派位結果',0.65,2.27,5.5,0.4,10,False,DARK)
txt(s,'三次呈分試時間：',0.65,2.68,5.5,0.3,11,True,NAVY)
for i,line in enumerate(['① 小五下學期（5-6月）= 自行分配學位核心依據',
    '② 小六上學期（11-12月）= 補錄Band 1名額',
    '③ 小六下學期（2-3月）= 最終確認派位組別']):
    rect(s,0.5,3.05+i*0.52,0.1,0.1,ORANGE)
    txt(s,line,0.72,3.05+i*0.52,5.4,0.45,10,False,DARK)
# Right: DSE
rect(s,6.5,1.75,6.3,0.42,BLUE); txt(s,'DSE升學路徑',6.65,1.82,6.0,0.28,12,True,WHITE)
rect(s,6.5,2.17,6.3,2.8,WHITE,BLUE)
txt(s,'香港高考，全球認可',0.65,2.27,6.0,0.35,11,True,BLUE)
txt(s,'考試科目：4+2模式（必修：中文/英文/數學/公民與社會發展 + 2門選修）',6.65,2.62,6.0,0.4,10,False,DARK)
txt(s,'升學方向：① 香港22所高等院校（8大） ② 海外290所知名大學 ③ 內地132所重點高校',6.65,3.05,6.0,0.55,10,False,DARK)
txt(s,'與內地高考對比：內容重合度約70%，可用簡體字答題，英語難度接近雅思6分',6.65,3.6,6.0,0.4,9,False,GREY)
# Bottom banner
rect(s,0.5,5.1,12.3,0.5,YELLOW,DARK)
txt(s,'對教練工作意義：當CC面對「考慮下」的家長時，可結合呈分試時間節點塑造緊迫性，提升DCP率。',0.65,5.17,12,0.38,11,False,DARK)
# Band1 table
rect(s,0.5,5.75,12.3,0.38,RED); txt(s,'Band1 vs Band3 差異（影響家長決策的核心數據）',0.65,5.81,12,0.28,11,True,WHITE)
band=[('Band1A中學','一屆20+學生考入港大醫科','港三大醫科/法律/環球金融'),
      ('Band3中學','一屆可能冇一個學生考入港八大','升學出路有限')]
lx=0.5
for name,desc1,desc2 in band:
    rect(s,lx,6.13,6.0,0.38,RED if 'Band1' in name else GREY)
    txt(s,name,lx+0.1,6.19,5.7,0.28,11,True,WHITE)
    rect(s,lx,6.51,6.0,0.8,WHITE,RED if 'Band1' in name else GREY)
    txt(s,desc1,lx+0.15,6.57,5.7,0.3,10,False,DARK)
    txt(s,desc2,lx+0.15,6.9,5.7,0.3,10,False,DARK)
    lx+=6.15

# SLIDE 10: Competitor Analysis
s=add_slide(prs)
rect(s,0,0,13.33,7.5,WHITE); rect(s,0,0,13.33,0.9,NAVY); rect(s,0,0.9,13.33,0.06,ORANGE)
txt(s,'1.5 同行競品差異化分析',0.4,0.15,12.5,0.6,22,True,WHITE)
txt(s,'學而思 · MathConcept · 學林教育 · 智趣小博士 — 知己知彼，精准切入',0.4,0.72,12.5,0.28,10,False,GREY)
rect(s,0.5,1.1,12.3,0.5,YELLOW,DARK)
txt(s,'核心差異化口徑：「我哋不是普通補習，而是培養思維能力和學習習慣。」',0.65,1.17,12,0.38,12,True,DARK)
# Table header
hdrs=[('競品',2.5),('規模/特點',4.5),('我們的切入點',5.3)]
tx=0.5; ty=1.75
for h,w in hdrs:
    rect(s,tx,ty,w,0.42,NAVY); txt(s,h,tx+0.1,ty+0.08,w-0.2,0.28,11,True,WHITE); tx+=w
comps=[
    ('學而思','粵語+普通話，12-15人面授/線上','課程涵蓋校內+思維+奧數'),
    ('MathConcept','粵語6人小班，1900-2900港幣/期','完整測評，三對一服務'),
    ('學林教育','粵語面授，700-950港幣/月','趣味性強，超級飛俠IP'),
    ('智趣小博士','粵語4人小班，5980-6580港幣/月','上課時間更靈活'),
]
for ri,(nm,ft,sc) in enumerate(comps):
    ty+=0.42; bg=LBLUE if ri%2==0 else WHITE
    for ci,(cell,w) in enumerate(zip([nm,ft,sc],[2.5,4.5,5.3])):
        lx=[0.5,3.0,7.5][ci]
        rect(s,lx,ty,w,0.72,bg,RGBColor(0xE0,0xE8,0xF0))
        clr=BLUE if ci==0 else DARK; bld=(ci==0)
        txt(s,cell,lx+0.12,ty+0.12,w-0.2,0.5,10,bld,clr)
rect(s,0.5,5.3,12.3,0.6,LBLUE,BLUE)
txt(s,'教練工作應用：當CC反饋家長「話貴/話考慮」時，先問清比較的競品對象，針對性輸出差異化價值話術。',0.65,5.37,12,0.45,11,False,BLUE)

# SLIDE 11: Section 02
section_slide('02','工具開發成果',subtitle='桌面彙報APP · CRM自動化 · Quota報表',bg=ORANGE)

# SLIDE 12: Desktop APP
s=add_slide(prs)
rect(s,0,0,13.33,7.5,WHITE); rect(s,0,0,13.33,0.9,NAVY); rect(s,0,0.9,13.33,0.06,ORANGE)
txt(s,'二、工具開發成果（一）：桌面彙報APP',0.4,0.15,12.5,0.6,22,True,WHITE)
txt(s,'圖形界面，一鍵發送至對應釘釘群，替代手動操作流程',0.4,0.72,12.5,0.28,10,False,GREY)
rect(s,0.5,1.1,12.3,0.52,LBLUE,NAVY)
txt(s,'開發背景：此前業績彙報需手動打開Excel、複製數據、粘貼到文檔、發送釘釘，每人次需15-20分鐘。',0.65,1.17,12,0.38,12,False,DARK)
# Features
rect(s,0.5,1.75,5.8,0.42,NAVY); txt(s,'功能說明',0.65,1.82,5.5,0.28,13,True,WHITE)
rect(s,0.5,2.17,5.8,3.0,WHITE,NAVY)
fns=[('[1] 發送02组分渠道報告 → 02組釘釘群','02組成員業績數據'),
     ('[2] 發送03组分渠道報告 → 03組釘釘群','03組成員業績數據'),
     ('[3] 發送每日業績彙報 → 港澳5月馬到成功群','T+2未約課/T+1曠課取消/超7未跟進'),
     ('[4] 發送全部報告 → 按順序執行以上全部報告','一鍵完成所有報告')]
ty=2.3
for fn,desc in fns:
    txt(s,fn,0.65,ty,2.5,0.35,11,True,NAVY); txt(s,desc,3.15,ty,3.2,0.35,10,False,DARK); ty+=0.7
rect(s,6.5,1.75,6.3,0.42,GREEN); txt(s,'實際效果',6.65,1.82,6.0,0.28,13,True,WHITE)
rect(s,6.5,2.17,6.3,3.0,WHITE,GREEN)
effs=[('省時效率','每報告節省15-20分鐘'),
      ('操作簡化','從4步手動操作壓縮為1步點擊'),
      ('覆蓋範圍','02組分渠道/03組分渠道/港澳每日業績'),
      ('報告流程','飛書文檔預覽 → 用户確認 → 釘釘群發送'),
      ('使用位置','桌面/瑞瑞彙報工具.bat')]
ty=2.3
for label,detail in effs:
    txt(s,label+':',6.65,ty,1.8,0.35,11,True,GREEN); txt(s,detail,8.45,ty,4.2,0.35,10,False,DARK); ty+=0.58
rect(s,0.5,5.3,12.3,0.6,LBLUE,BLUE)
txt(s,'後續優化方向：加入自動填寫GMV數據、落後CC識別邏輯，實現真正意義上的「一鍵彙報」。',0.65,5.37,12,0.45,11,False,BLUE)

# SLIDE 13: CRM Automation
s=add_slide(prs)
rect(s,0,0,13.33,7.5,WHITE); rect(s,0,0,13.33,0.9,NAVY); rect(s,0,0.9,13.33,0.06,ORANGE)
txt(s,'二、工具開發成果（二）：CRM深服轉移自動化',0.4,0.15,12.5,0.6,22,True,WHITE)
txt(s,'成功破解CRM系統Vue SPA的技術限制，實現全流程自動化',0.4,0.72,12.5,0.28,10,False,GREY)
rect(s,0.5,1.1,12.3,0.52,RGBColor(0xFF,0xF0,0xE0),RED)
txt(s,'技術攻關：CRM為Vue單頁應用，JS eval中的.click()對CDP協議瀏覽器不生效，必須使用CDP原生Input.dispatchMouseEvent坐標點擊。',0.65,1.17,12,0.38,12,True,RED)
# Steps
rect(s,0.5,1.75,12.3,0.42,NAVY); txt(s,'操作流程（4步）',0.65,1.82,12,0.28,13,True,WHITE)
steps=[
    ('Step 1','搜索學員','右上角搜索框輸入「豌豆ID或大賬戶ID」→ 回車'),
    ('Step 2','點擊轉移CC','詳情頁右側跟進人信息板 → 點擊藍色「[轉移CC]」'),
    ('Step 3','選擇顧問','彈出對話框 → 級聯選擇器輸入顧問人名 → 點擊搜索建議項'),
    ('Step 4','確認轉移','點擊右下角綠色「確認」按鈕'),
]
ty=2.22
for step,name,detail in steps:
    rect(s,0.5,ty,1.3,0.52,NAVY if 'Step 1' in step else (ORANGE if 'Step 3' in step else BLUE))
    txt(s,step,0.6,ty+0.1,1.2,0.35,11,True,WHITE)
    rect(s,1.8,ty,2.2,0.52,WHITE,NAVY)
    txt(s,name,1.9,ty+0.1,2.0,0.35,11,True,NAVY)
    rect(s,4.0,ty,8.8,0.52,WHITE,RGBColor(0xE0,0xE8,0xF0))
    txt(s,detail,4.15,ty+0.1,8.5,0.35,11,False,DARK)
    ty+=0.62
# Result
rect(s,0.5,4.85,12.3,0.38,GREEN); txt(s,'驗證結果',0.65,4.91,12,0.28,12,True,WHITE)
rect(s,0.5,5.23,12.3,1.5,WHITE,GREEN)
txt(s,'2026-05-13成功完成2次轉移操作：',0.65,5.33,12,0.35,11,True,GREEN)
txt(s,'學員ID 28205617 → 潘海麗  |  學員ID 28238870 → 潘海麗',0.65,5.68,12,0.35,11,False,DARK)
txt(s,'結論：全流程無需分步確認，一鍵自動執行完畢。腳本：daily_task/crm_transfer_28238870.py',0.65,6.05,12,0.35,10,False,GREY)
rect(s,0.5,6.85,12.3,0.5,LBLUE,BLUE)
txt(s,'關鍵規則（永久記住）：CRM CDP操作必須用原生坐標點擊，嚴禁使用JS eval內的.click()。',0.65,6.91,12,0.38,11,True,BLUE)

# SLIDE 14: Quota Report
s=add_slide(prs)
rect(s,0,0,13.33,7.5,WHITE); rect(s,0,0,13.33,0.9,NAVY); rect(s,0,0.9,13.33,0.06,ORANGE)
txt(s,'二、工具開發成果（三）：Quota報表自動下發',0.4,0.15,12.5,0.6,22,True,WHITE)
txt(s,'騰訊企業郵箱 → ZIP附件 → 解壓 → PNG圖表 → 發送至對應釘釘群',0.4,0.72,12.5,0.28,10,False,GREY)
rect(s,0.5,1.1,12.3,0.45,LBLUE,BLUE)
txt(s,'觸發條件：用户發送「發送Quota報表」指令',0.65,1.17,12,0.32,11,False,BLUE)
rect(s,0.5,1.7,12.3,0.38,NAVY); txt(s,'完整流程',0.65,1.76,12,0.28,12,True,WHITE)
flow=[
    ('Step 1','連接騰訊企業郵箱IMAP','wangzengzeng@hltn.com，IMAP：imap.exmail.qq.com'),
    ('Step 2','搜索並下載ZIP附件','主題包含「分渠道配額策略」，下載ZIP格式附件'),
    ('Step 3','解壓讀取Excel數據','按渠道（海外投放/KOL）分別計算'),
    ('Step 4','按CC分TL組別篩選','港澳CC02組 / 港澳CC03組'),
    ('Step 5','生成PNG高清圖表','海外投放_final.png / KOL_final.png'),
    ('Step 6','發送至對應釘釘群','海外投放→對應群組，KOL→對應群組'),
]
ty=2.13
for step,name,detail in flow:
    rect(s,0.5,ty,1.2,0.45,BLUE); txt(s,step,0.55,ty+0.08,1.1,0.3,10,True,WHITE)
    rect(s,1.7,ty,2.0,0.45,WHITE,BLUE); txt(s,name,1.8,ty+0.08,1.8,0.3,10,True,BLUE)
    rect(s,3.7,ty,9.1,0.45,WHITE,RGBColor(0xE0,0xE8,0xF0)); txt(s,detail,3.85,ty+0.08,8.8,0.3,10,False,DARK)
    ty+=0.55
rect(s,0.5,5.6,12.3,0.5,LBLUE,GREEN)
txt(s,'腳本位置：daily_task/download_zip_v3.py + daily_task/generate_final_charts.py',0.65,5.66,12,0.38,11,False,GREEN)

# SLIDE 15: Section 03
section_slide('03','Skills優化升級',subtitle='9個核心Skills結構化完善 · 3個新Skill成功安裝',bg=BLUE)

# SLIDE 16: Skills Overview
s=add_slide(prs)
rect(s,0,0,13.33,7.5,WHITE); rect(s,0,0,13.33,0.9,NAVY); rect(s,0,0.9,13.33,0.06,ORANGE)
txt(s,'三、Skills優化升級成果',0.4,0.15,12.5,0.6,22,True,WHITE)
txt(s,'本月優化了9個核心Skills，平均提升約40%；成功安裝3個新Skill',0.4,0.72,12.5,0.28,10,False,GREY)
skills=[
    ('product-knowledge','產品知識','S1-S9 · 香港課程對照 · DSE','48→72分',NAVY),
    ('sales-faq','銷售FAQ','5個實戰案例 · 決策人處理','55→70分',ORANGE),
    ('performance-report','業績報告','分渠道思維 · 落後CC識別','68→78分',BLUE),
    ('tongshi-tongci','通時通次播報','標准格式 · 均值計算邏輯','70→82分',GREEN),
    ('cc-register','CC深服注冊','CDP必須用原生鼠標事件','65→80分',PURP),
    ('daily-report','每日報告','GMV公式強化','68→81分',TEAL),
    ('desktop-control','桌面控制','Edge調試模式','82→85分',RGBColor(0x0F,0x9B,0x8A)),
    ('imap-smtp-email','郵件自動化','Quota報表自動下載流程','80→84分',GREY),
    ('proactive-agent','主動Agent','WAL Protocol · Working Buffer','85→90分',RED),
]
for i,(name,title,desc,score,col) in enumerate(skills):
    lx=0.5+(i%3)*4.27; ty=1.1+i//3*2.05
    rect(s,lx,ty,4.0,0.4,col); txt(s,name,lx+0.12,ty+0.06,3.8,0.28,9,True,WHITE)
    rect(s,lx,ty+0.4,4.0,1.5,WHITE,col)
    txt(s,title,lx+0.15,ty+0.5,3.7,0.35,12,True,col)
    txt(s,desc,lx+0.15,ty+0.9,3.7,0.55,9,False,GREY)
    txt(s,score,lx+0.15,ty+1.5,3.7,0.3,11,True,col)
rect(s,0.5,6.55,12.3,0.5,LBLUE,GREEN)
txt(s,'新安裝Skill：sales-leader（銷售管理框架） + memory-management（記憶管理） + vipthink-crm-recording（CRM錄音分析）',0.65,6.61,12,0.38,11,False,GREEN)

prs.save(TMP)
if os.path.exists(OUT): os.remove(OUT)
os.rename(TMP, OUT)
print(f'Part 2 done: {len(prs.slides)} slides, {os.path.getsize(OUT):,} bytes')
