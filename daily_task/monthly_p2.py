#!/usr/bin/env python3
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import sys, os
sys.stdout.reconfigure(encoding='utf-8')
OUT = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度工作彙報.pptx'
prs = Presentation(OUT)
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
    if bg is None: bg=CO
    s=NS(); RX(s,0,0,13.33,7.5,fi=bg)
    TB(num,0.8,1.5,4,3,sz=140,b=True,c=CW); TB(txt,0.8,4.5,11,1.2,sz=36,b=True,c=CW)

# ===== SLIDE 11: SECTION 02 =====
section('02','工具開發成果',bg=CO)

# ===== SLIDE 12: 桌面彙報APP =====
s=title_bar('二、工具開發成果（一）：桌面彙報APP','圖形界面，一鍵發送至對應釘釘群，替代手動操作流程')
RX(s,0.5,1.1,12.3,0.55,fi=RGBColor(0xE8,0xF4,0xFF),li=CN)
TB('開發背景：此前業績彙報需手動打開Excel、複製數據、粘貼到文檔、發送釘釘，每人次需15-20分鐘。',0.7,1.17,12,0.4,sz=12,c=CD)
RX(s,0.5,1.8,6.0,0.45,fi=CN); TB('功能說明',0.7,1.83,5.7,0.35,sz=13,b=True,c=CW)
RX(s,0.5,2.25,6.0,3.0,fi=CW,li=CN)
TB('[1] 發送02组分渠道報告 → 02組釘釘群',0.7,2.35,5.7,0.4,sz=12,c=CD)
TB('[2] 發送03组分渠道報告 → 03組釘釘群',0.7,2.75,5.7,0.4,sz=12,c=CD)
TB('[3] 發送每日業績彙報 → 港澳5月馬到成功群',0.7,3.15,5.7,0.4,sz=12,c=CD)
TB('[4] 發送全部報告 → 按順序執行以上全部報告',0.7,3.55,5.7,0.4,sz=12,c=CD)
TB('使用位置：桌面/瑞瑞彙報工具.bat',0.7,4.05,5.7,0.4,sz=12,b=True,c=CN)
RX(s,6.7,1.8,6.1,0.45,fi=CG); TB('實際效果',6.9,1.83,5.7,0.35,sz=13,b=True,c=CW)
RX(s,6.7,2.25,6.1,3.0,fi=CW,li=CG)
TB('省時效率：每報告節省15-20分鐘（每月約20次報告 = 省約5-7小時）',6.9,2.35,5.7,0.5,sz=12,c=CD)
TB('操作簡化：從4步手動操作（打開Excel→複製→粘貼→發送）壓縮為1步點擊',6.9,2.85,5.7,0.5,sz=12,c=CD)
TB('覆蓋範圍：02組分渠道、03組分渠道、港澳每日業績三大核心報告',6.9,3.35,5.7,0.5,sz=12,c=CD)
TB('報告流程：飛書文檔預覽 → 用户確認 → 釘釘群發送',6.9,3.85,5.7,0.5,sz=12,c=CD)
RX(s,0.5,5.4,12.3,0.6,fi=RGBColor(0xF0,0xF8,0xFF),li=CB)
TB('後續優化方向：加入自動填寫GMV數據、落後CC識別邏輯，實現真正意義上的「一鍵彙報」。',0.7,5.47,12,0.45,sz=11,c=CB)

# ===== SLIDE 13: CRM自動化 =====
s=title_bar('二、工具開發成果（二）：CRM深服轉移自動化','成功破解CRM系統Vue SPA的技術限制，實現全流程自動化')
RX(s,0.5,1.1,12.3,0.55,fi=RGBColor(0xFF,0xF0,0xE0),li=CR)
TB('技術攻關：CRM為Vue單頁應用，JS eval中的.click()對CDP協議連接的瀏覽器不生效，必須使用CDP原生Input.dispatchMouseEvent坐標點擊。',0.7,1.17,12,0.4,sz=12,b=True,c=CR)
RX(s,0.5,1.8,6.0,0.45,fi=CN); TB('操作流程（4步）',0.7,1.83,5.7,0.35,sz=13,b=True,c=CW)
RX(s,0.5,2.25,6.0,2.8,fi=CW,li=CN)
TB('Step 1 搜索學員',0.7,2.35,5.7,0.35,sz=12,b=True,c=CN)
TB('右上角搜索框輸入「豌豆ID或大賬戶ID」→ 回車等待1-2秒下拉',0.7,2.7,5.7,0.4,sz=11,c=CD)
TB('Step 2 點擊轉移CC',0.7,3.15,5.7,0.35,sz=12,b=True,c=CN)
TB('詳情頁右側跟進人信息板 → 點擊藍色「[轉移CC]」按鈕',0.7,3.5,5.7,0.4,sz=11,c=CD)
TB('Step 3 選擇顧問',0.7,3.95,5.7,0.35,sz=12,b=True,c=CN)
TB('彈出對話框 → 級聯選擇器輸入顧問人名 → 點擊搜索建議項',0.7,4.3,5.7,0.4,sz=11,c=CD)
TB('Step 4 確認',0.7,4.75,5.7,0.35,sz=12,b=True,c=CN)
TB('點擊右下角綠色「確認」按鈕',0.7,5.1,5.7,0.4,sz=11,c=CD)
RX(s,6.7,1.8,6.1,0.45,fi=CG); TB('驗證結果',6.9,1.83,5.7,0.35,sz=13,b=True,c=CW)
RX(s,6.7,2.25,6.1,2.8,fi=CW,li=CG)
TB('2026-05-13成功完成2次轉移操作：',6.9,2.35,5.7,0.4,sz=12,b=True,c=CG)
TB('學員ID 28205617 → 潘海麗',6.9,2.75,5.7,0.35,sz=11,c=CD)
TB('學員ID 28238870 → 潘海麗',6.9,3.1,5.7,0.35,sz=11,c=CD)
TB('驗證結論：全流程無需分步確認，實現一鍵自動執行完畢。',6.9,3.5,5.7,0.4,sz=11,c=CD)
TB('腳本位置：daily_task/crm_transfer_28238870.py',6.9,3.95,5.7,0.35,sz=11,c=CGr)
RX(s,0.5,5.2,12.3,0.6,fi=RGBColor(0xF0,0xF4,0xFF),li=CB)
TB('關鍵規則（永久記住）：CRM CDP操作必須用原生坐標點擊，嚴禁使用JS eval內的.click()。',0.7,5.27,12,0.45,sz=11,b=True,c=CB)

# ===== SLIDE 14: Quota自動化 =====
s=title_bar('二、工具開發成果（三）：Quota報表自動下發','從騰訊企業郵箱自動下載ZIP附件 → 解壓 → 生成PNG → 發送至對應釘釘群')
RX(s,0.5,1.1,12.3,0.55,fi=RGBColor(0xF0,0xF8,0xFF),li=CB)
TB('觸發條件：用户發送「發送Quota報表」指令',0.7,1.17,12,0.4,sz=12,c=CB)
RX(s,0.5,1.8,12.3,0.4,fi=CN); TB('完整流程',0.7,1.83,12,0.3,sz=13,b=True,c=CW)
RX(s,0.5,2.2,12.3,2.8,fi=CW,li=CN)
steps=[('Step 1','連接騰訊企業郵箱IMAP','郵箱：wangzengzeng@hltn.com，IMAP：imap.exmail.qq.com'),
       ('Step 2','搜索主題包含「分渠道配額策略」的郵件','下載ZIP格式附件'),
       ('Step 3','解壓ZIP文件','讀取裡面的Excel配額數據'),
       ('Step 4','按渠道（海外投放/KOL）分別計算','按CC分TL組別（港澳CC02組/港澳CC03組）篩選'),
       ('Step 5','生成PNG高清圖表','海外投放_final.png / KOL_final.png'),
       ('Step 6','發送至對應釘釘群','海外投放→對應群組，KOL→對應群組')]
ty=2.3
for step,desc,detail in steps:
    TB(step,0.7,ty,1.4,0.35,sz=11,b=True,c=CN); TB(desc,2.2,ty,4.0,0.35,sz=11,c=CD); TB(detail,6.2,ty,6.3,0.35,sz=11,c=CGr); ty+=0.45
RX(s,0.5,5.15,12.3,0.6,fi=RGBColor(0xF0,0xF4,0xFF),li=CG)
TB('腳本位置：daily_task/download_zip_v3.py（郵件下載） + daily_task/generate_final_charts.py（圖表生成）',0.7,5.22,12,0.45,sz=11,c=CG)

# ===== SLIDE 15: SECTION 03 =====
section('03','Skills優化升級',bg=CB)

# ===== SLIDE 16: Skills全景 =====
s=title_bar('三、Skills優化升級成果','本月優化了9個核心Skills，結構化內容平均提升約40%；成功安裝3個新Skill')
RX(s,0.5,1.1,12.3,0.55,fi=RGBColor(0xE8,0xF4,0xFF),li=CN)
TB('優化原則：從不減少內容，僅增加結構化表達。每個Skill都包含觸發條件、核心規則、實際案例、注意事項。',0.7,1.17,12,0.4,sz=12,c=CD)
skills=[('product-knowledge','產品知識','S1-S9 · 香港課程對照 · DSE升學路徑','48分→72分'),
        ('sales-faq','銷售FAQ','5個實戰案例 · 決策人處理 · 死單破解','55分→70分'),
        ('performance-report','業績報告','分渠道思維 · 落後CC識別','68分→78分'),
        ('tongshi-tongci','通時通次播報','標准格式 · 均值計算邏輯','70分→82分'),
        ('cc-register','CC深服注冊','CDP必須用原生鼠標事件（核心規則）','65分→80分'),
        ('daily-report','每日報告','GMV公式強化 · 落後CC提醒邏輯','68分→81分'),
        ('desktop-control','桌面控制','Edge調試模式 · 遠程自動化流程','82分→85分'),
        ('imap-smtp-email','郵件自動化','Quota報表自動下載完整流程','80分→84分'),
        ('proactive-agent','主動Agent','WAL Protocol · Working Buffer','85分→90分')]
for i,(name,title,desc,score) in enumerate(skills):
    col=[CN,CO,CB,CG,CP,CGr,CTe,CR,RGBColor(0x5A,0x67,0x7A)][i]
    lx=0.5+(i%3)*4.2; ty=1.8+i//3*1.7
    RX(s,lx,ty,3.9,0.4,fi=col); TB(name,lx+0.1,ty+0.05,3.7,0.3,sz=10,b=True,c=CW)
    RX(s,lx,ty+0.4,3.9,1.15,fi=CW,li=col); TB(title,lx+0.12,ty+0.47,3.65,0.35,sz=11,b=True,c=CD)
    TB(desc,lx+0.12,ty+0.85,3.65,0.35,sz=9,c=CGr); TB(score,lx+0.12,ty+1.15,3.65,0.3,sz=10,b=True,c=col)
RX(s,0.5,5.55,12.3,0.6,fi=RGBColor(0xF0,0xF8,0xFF),li=CG)
TB('新安裝Skill：sales-leader（銷售管理框架） + memory-management（記憶管理） + vipthink-crm-recording（CRM錄音分析）',0.7,5.62,12,0.45,sz=11,c=CG)

# ===== SLIDE 17: SECTION 04 =====
section('04','團隊觀察與認知',bg=CP)

# ===== SLIDE 18: 同事工作風格觀察 =====
s=title_bar('四、團隊觀察（截至2026年5月13日20:00）','基於本月與港澳CC團隊的工作接觸，對02組和03組同事的工作風格進行系統觀察')
RX(s,0.5,1.1,12.3,0.55,fi=RGBColor(0xE8,0xF4,0xFF),li=CP)
TB('說明：以下觀察基於本月工作接觸中的實際互動積累，僅供團隊教練參考。',0.7,1.17,12,0.4,sz=11,c=CGr)
RX(s,0.5,1.75,6.0,0.4,fi=CN); TB('港澳CC02組',0.7,1.78,5.7,0.3,sz=12,b=True,c=CW)
RX(s,6.7,1.75,6.1,0.4,fi=CO); TB('港澳CC03組',6.9,1.78,5.7,0.3,sz=12,b=True,c=CW)
RX(s,0.5,2.15,6.0,3.0,fi=CW,li=CN)
people02=[('陳嘉輝 (Jason哥)','直接犀利，主管範','常問異議處理、逼單話術','目標導向，關注結果'),
          ('楊浩文','幽默會開玩笑','常問題術參考','氛圍活躍，肯學新知'),
          ('林佳海','客氣有禮','會問家長問題','穩健型，願意請教'),
          ('楊禮萍 (阿萍)','直接犀利','會提出不同意見','要求高，推動共同進步'),
          ('詹敏玲','認真跟單','常問家長跟進問題','負責盡職')]
ty=2.3
for n,typ,obs1,obs2 in people02:
    TB(n,0.7,ty,2.0,0.35,sz=11,b=True,c=CN); TB(typ,2.7,ty,1.5,0.35,sz=10,c=CO); TB(obs1,4.2,ty,2.0,0.35,sz=9,c=CD); ty+=0.55
RX(s,6.7,2.15,6.1,3.0,fi=CW,li=CO)
people03=[('周春華 (吉柚哥)','主管','待接觸積累','-'),
          ('楊溥','待觀察','待接觸積累','-'),
          ('李忠熹','待觀察','待接觸積累','-')]
ty=2.3
for n,typ,obs1,obs2 in people03:
    TB(n,6.9,ty,2.0,0.35,sz=11,b=True,c=CN); TB(typ,8.9,ty,1.5,0.35,sz=10,c=CO); TB(obs1,10.4,ty,2.0,0.35,sz=9,c=CGr); ty+=0.7
RX(s,0.5,5.3,12.3,0.65,fi=RGBColor(0xE8,0xF4,0xFF),li=CP)
TB('備註：03組觀察相對較少，待後續接觸機會持續補充。同事工作風格為動態認知，需持續積累更新。',0.7,5.37,12,0.45,sz=11,c=CP)

# ===== SLIDE 19: 核心認知升級 =====
s=title_bar('四、團隊認知（二）：DCP率理解帶來的教練框架升級','對DCP率=0%的分析框架重構')
RX(s,0.5,1.1,12.3,0.55,fi=CY,li=CD)
TB('對劉金雅GMV=0的問題分析框架：先判斷能力問題還是動作問題，再針對性干預。',0.7,1.17,12,0.4,sz=12,b=True,c=CD)
RX(s,0.5,1.8,5.8,0.4,fi=CN); TB('能力問題',0.7,1.83,5.5,0.3,sz=13,b=True,c=CW)
RX(s,6.5,1.8,6.3,0.4,fi=CO); TB('動作問題',6.7,1.83,6.0,0.3,sz=13,b=True,c=CW)
RX(s,0.5,2.2,5.8,2.2,fi=CW,li=CN)
TB('表現：知道要逼單，但不知道什麼時機、什麼方式最有效',0.7,2.3,5.5,0.4,sz=11,c=CD)
TB('干預方式：',0.7,2.7,5.5,0.35,sz=11,b=True,c=CN)
TB('① 標准化逼單話術庫（根據家長類型分類）',0.7,3.05,5.5,0.35,sz=11,c=CD)
TB('② 1對1陪訪練單（主管/教練觀看並即時反饋）',0.7,3.4,5.5,0.35,sz=11,c=CD)
TB('③ 典型成交案例拆解學習',0.7,3.75,5.5,0.35,sz=11,c=CD)
RX(s,6.5,2.2,6.3,2.2,fi=CW,li=CO)
TB('表現：知道什麼時候該逼單，但課後沒有執行跟進動作',0.7,2.3,6.0,0.4,sz=11,c=CD)
TB('干預方式：',0.7,2.7,6.0,0.35,sz=11,b=True,c=CO)
TB('① 建立SOP機制（課後10分鐘必跟進時間節點）',0.7,3.05,6.0,0.35,sz=11,c=CD)
TB('② CRM操作自動化（降低跟進動作的時間成本）',0.7,3.4,6.0,0.35,sz=11,c=CD)
TB('③ 主管提醒機制（每日播報落後CC名單）',0.7,3.75,6.0,0.35,sz=11,c=CD)
RX(s,0.5,4.55,12.3,1.5,fi=RGBColor(0xE8,0xF4,0xFF),li=CP)
TB('教練介入框架',0.7,4.62,12,0.4,sz=12,b=True,c=CP)
TB('發現DCP=0% → 區分能力/動作問題 → 針對性干預 → 跟踪2周驗證改善效果 → 無改善則升级主管介入',0.7,5.05,12,0.8,sz=11,c=CD)

# ===== SLIDE 20: SECTION 05 =====
section('05','不足反思與後續規劃',bg=CG)

prs.save(OUT)
print(f'Part2 done: {len(prs.slides)} slides, {os.path.getsize(OUT)} bytes')
