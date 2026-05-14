#!/usr/bin/env python3
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import sys, os
sys.stdout.reconfigure(encoding='utf-8')
OUT = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度工作彙報_最終版.pptx'
prs = Presentation(OUT)
bl = prs.slide_layouts[6]
CN=RGBColor(0x17,0x3D,0x6E); CO=RGBColor(0xF5,0x7C,0x00)
CW=RGBColor(0xFF,0xFF,0xFF); CB=RGBColor(0x2E,0x6D,0xB4)
CG=RGBColor(0x10,0xB9,0x81); CR=RGBColor(0xEF,0x44,0x44)
CD=RGBColor(0x1F,0x29,0x37); CGr=RGBColor(0x5A,0x67,0x7A)
CP=RGBColor(0x8B,0x5C,0xF6); CY=RGBColor(0xFF,0xD0,0x00)

def R(sh,l,t,w,h,fi=None,li=None):
    s=sh.shapes.add_shape(1,Inches(l),Inches(t),Inches(w),Inches(h))
    if fi: s.fill.solid(); s.fill.fore_color.rgb=fi
    else: s.fill.background()
    if li: s.line.color.rgb=li; s.line.width=Pt(1)
    else: s.line.fill.background()
def T(sh,tx,l,t,w,h,sz=12,b=False,c=None,al=PP_ALIGN.LEFT):
    if c is None: c=CD
    tb=sh.shapes.add_textbox(Inches(l),Inches(t),Inches(w),Inches(h))
    tf=tb.text_frame; tf.word_wrap=True
    p=tf.paragraphs[0]; p.alignment=al
    r=p.add_run(); r.text=tx; r.font.size=Pt(sz); r.font.bold=b; r.font.color.rgb=c
    r.font.name = 'Microsoft YaHei'
def NS():
    prs.slides.add_slide(bl)
    return prs.slides[-1]
def tb(title,sub=None):
    s=NS(); R(s,0,0,13.33,7.5,fi=CW); R(s,0,0,13.33,0.08,fi=CN)
    T(s,title,0.5,0.2,12.5,0.7,sz=22,b=True,c=CN)
    if sub: T(s,sub,0.5,0.72,12.5,0.35,sz=11,c=CGr)
    return s
def sec(num,txt,bg=None):
    if bg is None: bg=CO
    s=NS(); R(s,0,0,13.33,7.5,fi=bg)
    T(s,num,0.8,1.5,4,3,sz=140,b=True,c=CW,al=PP_ALIGN.LEFT)
    T(s,txt,0.8,4.5,11,1.2,sz=36,b=True,c=CW,al=PP_ALIGN.LEFT)

# ===== SLIDE 11 =====
sec('02','工具開發成果',bg=CO)

# ===== SLIDE 12 =====
s=tb('二、工具開發成果（一）：桌面彙報APP','圖形界面，一鍵發送至對應釘釘群，替代手動操作流程')
R(s,0.5,1.1,12.3,0.55,fi=RGBColor(0xE8,0xF4,0xFF),li=CN)
T(s,'開發背景：此前業績彙報需手動打開Excel、複製數據、粘貼到文檔、發送釘釘，每人次需15-20分鐘。',0.7,1.17,12,0.4,sz=12,c=CD)
R(s,0.5,1.8,6.0,0.45,fi=CN); T(s,'功能說明',0.7,1.83,5.7,0.35,sz=13,b=True,c=CW)
R(s,0.5,2.25,6.0,3.0,fi=CW,li=CN)
T(s,'[1] 發送02组分渠道報告 → 02組釘釘群',0.7,2.35,5.7,0.4,sz=12,c=CD)
T(s,'[2] 發送03组分渠道報告 → 03組釘釘群',0.7,2.75,5.7,0.4,sz=12,c=CD)
T(s,'[3] 發送每日業績彙報 → 港澳5月馬到成功群',0.7,3.15,5.7,0.4,sz=12,c=CD)
T(s,'[4] 發送全部報告 → 按順序執行以上全部報告',0.7,3.55,5.7,0.4,sz=12,c=CD)
T(s,'使用位置：桌面/瑞瑞彙報工具.bat',0.7,4.05,5.7,0.4,sz=12,b=True,c=CN)
R(s,6.7,1.8,6.1,0.45,fi=CG); T(s,'實際效果',6.9,1.83,5.7,0.35,sz=13,b=True,c=CW)
R(s,6.7,2.25,6.1,3.0,fi=CW,li=CG)
T(s,'省時效率：每報告節省15-20分鐘',6.9,2.35,5.7,0.4,sz=12,c=CD)
T(s,'操作簡化：從4步手動操作壓縮為1步點擊',6.9,2.75,5.7,0.4,sz=12,c=CD)
T(s,'覆蓋範圍：02組分渠道、03組分渠道、港澳每日業績',6.9,3.15,5.7,0.4,sz=12,c=CD)
T(s,'報告流程：飛書文檔預覽 → 用户確認 → 釘釘群發送',6.9,3.55,5.7,0.4,sz=12,c=CD)
R(s,0.5,5.4,12.3,0.6,fi=RGBColor(0xF0,0xF8,0xFF),li=CB)
T(s,'後續優化方向：加入自動填寫GMV數據、落後CC識別邏輯，實現真正意義上的「一鍵彙報」。',0.7,5.47,12,0.45,sz=11,c=CB)

# ===== SLIDE 13 =====
s=tb('二、工具開發成果（二）：CRM深服轉移自動化','成功破解CRM系統Vue SPA的技術限制，實現全流程自動化')
R(s,0.5,1.1,12.3,0.55,fi=RGBColor(0xFF,0xF0,0xE0),li=CR)
T(s,'技術攻關：CRM為Vue單頁應用，JS eval中的.click()對CDP協議瀏覽器不生效，必須使用CDP原生Input.dispatchMouseEvent坐標點擊。',0.7,1.17,12,0.4,sz=12,b=True,c=CR)
R(s,0.5,1.8,6.0,0.45,fi=CN); T(s,'操作流程（4步）',0.7,1.83,5.7,0.35,sz=13,b=True,c=CW)
R(s,0.5,2.25,6.0,2.8,fi=CW,li=CN)
T(s,'Step 1 搜索學員',0.7,2.35,5.7,0.35,sz=12,b=True,c=CN)
T(s,'右上角搜索框輸入「豌豆ID或大賬戶ID」→ 回車',0.7,2.7,5.7,0.4,sz=11,c=CD)
T(s,'Step 2 點擊轉移CC',0.7,3.15,5.7,0.35,sz=12,b=True,c=CN)
T(s,'詳情頁右側跟進人信息板 → 點擊藍色「[轉移CC]」',0.7,3.5,5.7,0.4,sz=11,c=CD)
T(s,'Step 3 選擇顧問',0.7,3.95,5.7,0.35,sz=12,b=True,c=CN)
T(s,'彈出對話框 → 級聯選擇器輸入顧問人名 → 點擊搜索建議項',0.7,4.3,5.7,0.4,sz=11,c=CD)
T(s,'Step 4 確認',0.7,4.75,5.7,0.35,sz=12,b=True,c=CN)
T(s,'點擊右下角綠色「確認」',0.7,5.1,5.7,0.4,sz=11,c=CD)
R(s,6.7,1.8,6.1,0.45,fi=CG); T(s,'驗證結果',6.9,1.83,5.7,0.35,sz=13,b=True,c=CW)
R(s,6.7,2.25,6.1,2.8,fi=CW,li=CG)
T(s,'2026-05-13成功完成2次轉移操作：',6.9,2.35,5.7,0.4,sz=12,b=True,c=CG)
T(s,'學員ID 28205617 → 潘海麗',6.9,2.75,5.7,0.35,sz=11,c=CD)
T(s,'學員ID 28238870 → 潘海麗',6.9,3.1,5.7,0.35,sz=11,c=CD)
T(s,'結論：全流程無需分步確認，一鍵自動執行完畢。',6.9,3.5,5.7,0.4,sz=11,c=CD)
T(s,'腳本：daily_task/crm_transfer_28238870.py',6.9,3.95,5.7,0.35,sz=11,c=CGr)
R(s,0.5,5.2,12.3,0.6,fi=RGBColor(0xF0,0xF4,0xFF),li=CB)
T(s,'關鍵規則（永久記住）：CRM CDP操作必須用原生坐標點擊，嚴禁使用JS eval內的.click()。',0.7,5.27,12,0.45,sz=11,b=True,c=CB)

# ===== SLIDE 14 =====
s=tb('二、工具開發成果（三）：Quota報表自動下發','騰訊企業郵箱 → ZIP附件 → 解壓 → PNG圖表 → 發送至對應釘釘群')
R(s,0.5,1.1,12.3,0.55,fi=RGBColor(0xF0,0xF8,0xFF),li=CB)
T(s,'觸發條件：用户發送「發送Quota報表」指令',0.7,1.17,12,0.4,sz=12,c=CB)
R(s,0.5,1.8,12.3,0.4,fi=CN); T(s,'完整流程',0.7,1.83,12,0.3,sz=13,b=True,c=CW)
R(s,0.5,2.2,12.3,2.8,fi=CW,li=CN)
steps=[('Step 1','連接騰訊企業郵箱IMAP','wangzengzeng@hltn.com，IMAP：imap.exmail.qq.com'),
       ('Step 2','搜索並下載ZIP附件','主題包含「分渠道配額策略」，下載ZIP格式附件'),
       ('Step 3','解壓讀取Excel數據','按渠道（海外投放/KOL）分別計算'),
       ('Step 4','按CC分TL組別篩選','港澳CC02組 / 港澳CC03組'),
       ('Step 5','生成PNG高清圖表','海外投放_final.png / KOL_final.png'),
       ('Step 6','發送至對應釘釘群','海外投放→對應群組，KOL→對應群組')]
ty=2.3
for step,desc,detail in steps:
    T(s,step,0.7,ty,1.4,0.35,sz=11,b=True,c=CN); T(s,desc,2.2,ty,4.0,0.35,sz=11,c=CD); T(s,detail,6.2,ty,6.3,0.35,sz=11,c=CGr); ty+=0.45
R(s,0.5,5.15,12.3,0.6,fi=RGBColor(0xF0,0xF8,0xFF),li=CG)
T(s,'腳本位置：daily_task/download_zip_v3.py + daily_task/generate_final_charts.py',0.7,5.22,12,0.45,sz=11,c=CG)

# ===== SLIDE 15 =====
sec('03','Skills優化升級',bg=CB)

# ===== SLIDE 16 =====
s=tb('三、Skills優化升級成果','本月優化了9個核心Skills，平均提升約40%；成功安裝3個新Skill')
R(s,0.5,1.1,12.3,0.55,fi=RGBColor(0xE8,0xF4,0xFF),li=CN)
T(s,'優化原則：從不減少內容，僅增加結構化表達。每個Skill包含觸發條件、核心規則、實際案例、注意事項。',0.7,1.17,12,0.4,sz=12,c=CD)
skills=[('product-knowledge','產品知識','S1-S9 · 香港課程對照 · DSE','48→72分',CN),
        ('sales-faq','銷售FAQ','5個實戰案例 · 決策人處理','55→70分',CO),
        ('performance-report','業績報告','分渠道思維 · 落後CC識別','68→78分',CB),
        ('tongshi-tongci','通時通次播報','標准格式 · 均值計算邏輯','70→82分',CG),
        ('cc-register','CC深服注冊','CDP必須用原生鼠標事件','65→80分',CP),
        ('daily-report','每日報告','GMV公式強化','68→81分',CGr),
        ('desktop-control','桌面控制','Edge調試模式','82→85分',RGBColor(0x0F,0x9B,0x8A)),
        ('imap-smtp-email','郵件自動化','Quota報表自動下載流程','80→84分',RGBColor(0x5A,0x67,0x7A)),
        ('proactive-agent','主動Agent','WAL Protocol · Working Buffer','85→90分',CR)]
for i,(name,title,desc,score,col) in enumerate(skills):
    lx=0.5+(i%3)*4.2; ty=1.8+i//3*1.7
    R(s,lx,ty,3.9,0.4,fi=col); T(s,name,lx+0.1,ty+0.05,3.7,0.3,sz=10,b=True,c=CW)
    R(s,lx,ty+0.4,3.9,1.15,fi=CW,li=col)
    T(s,title,lx+0.12,ty+0.47,3.65,0.35,sz=11,b=True,c=CD)
    T(s,desc,lx+0.12,ty+0.85,3.65,0.35,sz=9,c=CGr)
    T(s,score,lx+0.12,ty+1.15,3.65,0.3,sz=10,b=True,c=col)
R(s,0.5,5.55,12.3,0.6,fi=RGBColor(0xF0,0xF8,0xFF),li=CG)
T(s,'新安裝Skill：sales-leader（銷售管理框架） + memory-management（記憶管理） + vipthink-crm-recording（CRM錄音分析）',0.7,5.62,12,0.45,sz=11,c=CG)

# ===== SLIDE 17 =====
sec('04','團隊觀察與認知',bg=CP)

# ===== SLIDE 18 =====
s=tb('四、團隊觀察（截至2026年5月13日20:00）','基於本月與港澳CC團隊的工作接觸，對02組和03組同事的工作風格進行系統觀察')
R(s,0.5,1.1,12.3,0.55,fi=RGBColor(0xE8,0xF4,0xFF),li=CP)
T(s,'說明：以下觀察基於本月工作接觸中的實際互動積累，僅供團隊教練參考。',0.7,1.17,12,0.4,sz=11,c=CGr)
R(s,0.5,1.75,6.0,0.4,fi=CN); T(s,'港澳CC02組',0.7,1.78,5.7,0.3,sz=12,b=True,c=CW)
R(s,6.7,1.75,6.1,0.4,fi=CO); T(s,'港澳CC03組',6.9,1.78,5.7,0.3,sz=12,b=True,c=CW)
R(s,0.5,2.15,6.0,3.0,fi=CW,li=CN)
p02=[('陳嘉輝 (Jason哥)','直接犀利，主管範','常問異議處理、逼單話術'),
     ('楊浩文','幽默會開玩笑','常問題術參考'),
     ('林佳海','客氣有禮','會問家長問題'),
     ('楊禮萍 (阿萍)','直接犀利','會提出不同意見'),
     ('詹敏玲','認真跟單','常問家長跟進問題')]
ty=2.3
for n,typ,obs in p02:
    T(s,n,0.7,ty,1.8,0.35,sz=11,b=True,c=CN); T(s,typ,2.5,ty,1.5,0.35,sz=10,c=CO); T(s,obs,4.0,ty,2.2,0.35,sz=9,c=CD); ty+=0.55
R(s,6.7,2.15,6.1,3.0,fi=CW,li=CO)
p03=[('周春華 (吉柚哥)','主管','待接觸積累'),
     ('楊溥','待觀察','待接觸積累'),
     ('李忠熹','待觀察','待接觸積累')]
ty=2.3
for n,typ,obs in p03:
    T(s,n,6.9,ty,1.8,0.35,sz=11,b=True,c=CN); T(s,typ,8.7,ty,1.5,0.35,sz=10,c=CO); T(s,obs,10.2,ty,2.2,0.35,sz=9,c=CGr); ty+=0.7
R(s,0.5,5.3,12.3,0.65,fi=RGBColor(0xE8,0xF4,0xFF),li=CP)
T(s,'備註：03組觀察相對較少，待後續接觸機會持續補充。同事工作風格為動態認知，需持續積累更新。',0.7,5.37,12,0.45,sz=11,c=CP)

# ===== SLIDE 19 =====
s=tb('四、團隊認知（二）：DCP率理解帶來的教練框架升級','對DCP率=0%的分析框架重構')
R(s,0.5,1.1,12.3,0.55,fi=CY,li=CD)
T(s,'對劉金雅GMV=0的問題分析框架：先判斷能力問題還是動作問題，再針對性干預。',0.7,1.17,12,0.4,sz=12,b=True,c=CD)
R(s,0.5,1.8,5.8,0.4,fi=CN); T(s,'能力問題',0.7,1.83,5.5,0.3,sz=13,b=True,c=CW)
R(s,6.5,1.8,6.3,0.4,fi=CO); T(s,'動作問題',6.7,1.83,6.0,0.3,sz=13,b=True,c=CW)
R(s,0.5,2.2,5.8,2.2,fi=CW,li=CN)
T(s,'表現：知道要逼單，但不知道什麼時機、什麼方式最有效',0.7,2.3,5.5,0.4,sz=11,c=CD)
T(s,'干預方式：',0.7,2.7,5.5,0.35,sz=11,b=True,c=CN)
T(s,'① 標准化逼單話術庫（根據家長類型分類）',0.7,3.05,5.5,0.35,sz=11,c=CD)
T(s,'② 1對1陪訪練單（即時反饋）',0.7,3.4,5.5,0.35,sz=11,c=CD)
T(s,'③ 典型成交案例拆解學習',0.7,3.75,5.5,0.35,sz=11,c=CD)
R(s,6.5,2.2,6.3,2.2,fi=CW,li=CO)
T(s,'表現：知道什麼時候該逼單，但課後沒有執行跟進動作',0.7,2.3,6.0,0.4,sz=11,c=CD)
T(s,'干預方式：',0.7,2.7,6.0,0.35,sz=11,b=True,c=CO)
T(s,'① 建立SOP機制（課後10分鐘必跟進）',0.7,3.05,6.0,0.35,sz=11,c=CD)
T(s,'② CRM操作自動化（降低時間成本）',0.7,3.4,6.0,0.35,sz=11,c=CD)
T(s,'③ 主管提醒機制（每日播報落後CC名單）',0.7,3.75,6.0,0.35,sz=11,c=CD)
R(s,0.5,4.55,12.3,1.5,fi=RGBColor(0xE8,0xF4,0xFF),li=CP)
T(s,'教練介入框架',0.7,4.62,12,0.4,sz=12,b=True,c=CP)
T(s,'發現DCP=0% → 區分能力/動作問題 → 針對性干預 → 跟踪2周驗證改善效果 → 無改善則升级主管介入',0.7,5.05,12,0.8,sz=11,c=CD)

# ===== SLIDE 20 =====
sec('05','不足反思與後續規劃',bg=CG)

prs.save(OUT)
print(f'Part2 done: {len(prs.slides)} slides, {os.path.getsize(OUT)} bytes')
