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

SLIDE_NUM = 16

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
# SLIDE 17: Section 04
# ==================================================================
sec_slide('04', '團隊觀察與認知', '同事工作風格 · 客戶問題診斷邏輯 · DCP率深度理解', bg=PRP)

# ==================================================================
# SLIDE 18: Team Observation (Full Month)
# Based on actual chat history and conversation records
# ==================================================================
sh, n = new_slide()
std_header(sh, '四、團隊觀察（全月積累）', '截至2026年5月13日｜基於全月實際對話記錄', n)
# TABLE HEADER
hdrs=[('姓名',1.9),('組',0.75),('崗位',0.85),('工作風格',3.3),('常見問題',2.8),('教練重點',3.15)]
tx=0.5; ty=1.12
for h,w in hdrs:
    R(sh, tx, ty, w, 0.38, NAVY); T(sh, h, tx+0.1, ty+0.06, w-0.2, 0.28, 11, True, WHT); tx+=w

# DATA ROWS
# row_h = 0.55 to fit everything in slide height 7.5
row_h = 0.55

# 02组 header
R(sh, 0.5, 1.58, 12.3, 0.35, BLU)
T(sh, '港澳CC02組', 0.65, 1.62, 12, 0.28, 11, True, WHT)

data02 = [
    ('陳嘉輝 (Jason哥)','02組','主管','直接犀利主管範','異議處理逼單話術','提供標准化話術庫定期1對1陪訪',NAVY),
    ('楊浩文 (浩文)','02組','CC','幽默執行力強','話術參考逼單時機','持續話術案例支持樹立團隊標杆',BLU),
    ('林佳海','02組','CC','客氣有禮耐心','家長問題跟進節奏','分享家長識別方法協助制定策略',GRY),
    ('楊禮萍 (阿萍)','02組','CC','直接犀利務實','話術優化效果評估','提供話術對比參考協助分析原因',TEL),
    ('詹敏玲','02組','CC','認真跟單責任感','家長跟進促成時機','分享高效跟單話術識別促單信號',GRN),
    ('羅智權 (阿權)','02組','CC','低調踏實少提問','待接觸','持續接觸後補充',RGBColor(0x5A,0x67,0x7A)),
    ('劉金雅','02組','CC','GMV=0落後重點關注','待接觸','優先教練介入區分能力/動作問題',RED),
]
ty = 1.96
for ri,(Name,grp,role,style,q,a,col) in enumerate(data02):
    bg = LBL if ri%2==0 else WHT
    tx=0.5
    for ci,(cell,w) in enumerate(zip([Name,grp,role,style,q,a],[1.9,0.75,0.85,3.3,2.8,3.15])):
        R(sh, tx, ty, w, row_h, bg, RGBColor(0xE0,0xE8,0xF0))
        bld=(ci==0); clr=col if ci==0 else DK
        T(sh, cell, tx+0.1, ty+0.05, w-0.2, row_h-0.08, 9, bld, clr)
        tx+=w
    ty+=row_h

# 03组 header
R(sh, 0.5, ty+0.06, 12.3, 0.35, PRP)
T(sh, '港澳CC03組', 0.65, ty+0.1, 12, 0.28, 11, True, WHT)
ty+=0.47

data03 = [
    ('周春華 (吉柚哥)','03組','主管','直接務實目標導向','團隊管理數據追蹤','定期團隊激勵落後CC跟進',NAVY),
    ('楊溥 (小羊)','03組','CC','踏實低調服從安排','執行層面家長跟進','持續接觸後補充',GRY),
    ('李忠熹 (亦龍)','03組','CC','積極進取有成交能力','5月預收$5,888單筆較高','肯定成交表現持續跟進輔助',ORG),
]
for ri,(Name,grp,role,style,q,a,col) in enumerate(data03):
    bg = LBL if ri%2==0 else WHT
    tx=0.5
    for ci,(cell,w) in enumerate(zip([Name,grp,role,style,q,a],[1.9,0.75,0.85,3.3,2.8,3.15])):
        R(sh, tx, ty, w, row_h, bg, RGBColor(0xE0,0xE8,0xF0))
        bld=(ci==0); clr=col if ci==0 else DK
        T(sh, cell, tx+0.1, ty+0.05, w-0.2, row_h-0.08, 9, bld, clr)
        tx+=w
    ty+=row_h

# ==================================================================
# SLIDE 19: DCP Coach Framework
# ==================================================================
sh, n = new_slide()
std_header(sh, '四、教練框架：DCP率理解升級', '對DCP=0%的問題分析框架重構', n)
R(sh, 0.5, 1.15, 12.3, 0.52, RGBColor(0xFF,0xF0,0xE0), RED)
T(sh, '對劉金雅GMV=0的問題分析框架：先判斷能力問題還是動作問題，再針對性干預。', 0.65, 1.22, 12, 0.38, 12, True, RED)
# Left
R(sh, 0.5, 1.8, 5.8, 0.42, NAVY); T(sh, '能力問題', 0.65, 1.87, 5.5, 0.28, 14, True, WHT)
R(sh, 0.5, 2.22, 5.8, 2.45, WHT, NAVY)
T(sh, '表現癥狀', 0.65, 2.32, 5.5, 0.3, 11, True, NAVY)
T(sh, '知道要逼單，但不知道什麼時機、什麼方式最有效', 0.65, 2.63, 5.5, 0.45, 10, False, DK)
T(sh, '干預方式', 0.65, 3.1, 5.5, 0.3, 11, True, NAVY)
for i,ln in enumerate(['① 標准化逼單話術庫（根據家長類型分類）',
    '② 1對1陪訪練單（即時反饋）','③ 典型成交案例拆解學習']):
    R(sh, 0.5, 3.45+i*0.4, 0.1, 0.1, NAVY)
    T(sh, ln, 0.72, 3.45+i*0.4, 5.5, 0.35, 10, False, DK)
# Right
R(sh, 6.5, 1.8, 6.3, 0.42, ORG); T(sh, '動作問題', 6.65, 1.87, 6.0, 0.28, 14, True, WHT)
R(sh, 6.5, 2.22, 6.3, 2.45, WHT, ORG)
T(sh, '表現癥狀', 6.65, 2.32, 6.0, 0.3, 11, True, ORG)
T(sh, '知道什麼時候該逼單，但課後沒有執行跟進動作', 6.65, 2.63, 6.0, 0.45, 10, False, DK)
T(sh, '干預方式', 6.65, 3.1, 6.0, 0.3, 11, True, ORG)
for i,ln in enumerate(['① 建立SOP機制（課後10分鐘必跟進）',
    '② CRM操作自動化（降低時間成本）','③ 主管提醒機制（每日播報落後CC名單）']):
    R(sh, 6.5, 3.45+i*0.4, 0.1, 0.1, ORG)
    T(sh, ln, 6.72, 3.45+i*0.4, 5.9, 0.35, 10, False, DK)
# Coach framework
R(sh, 0.5, 4.82, 12.3, 1.35, LBL, PRP)
T(sh, '教練介入框架', 0.65, 4.89, 12, 0.38, 12, True, PRP)
T(sh, 'Step 1 發現DCP=0%或GMV落後 → Step 2 區分能力/動作問題 → Step 3 針對性干預 → Step 4 跟蹤2周驗證 → Step 5 無改善升級主管', 0.65, 5.3, 12, 0.75, 11, False, DK)

# ==================================================================
# SLIDE 20: Section 05
# ==================================================================
sec_slide('05', '不足反思與後續規劃', '待深化領域 · 後續行動計劃', bg=GRN)

# ==================================================================
# SLIDE 21: Deficiencies
# ==================================================================
sh, n = new_slide()
std_header(sh, '五、不足反思', '客觀審視本月工作，明確改進方向', n)
R(sh, 0.5, 1.15, 12.3, 0.52, RGBColor(0xFF,0xF0,0xE0), RED)
T(sh, '核心不足：學習內容與實際輸出之間存在Gap，工具開發耗費了大量時間，影響了對同事的直接支持效率。', 0.65, 1.22, 12, 0.38, 12, True, RED)
# Left
R(sh, 0.5, 1.8, 5.8, 0.42, NAVY); T(sh, '待深化領域', 0.65, 1.87, 5.5, 0.28, 13, True, WHT)
R(sh, 0.5, 2.22, 5.8, 2.8, WHT, NAVY)
items1=[('真實成交案例積累','需主管提供真實對話錄音或文字記錄'),
        ('教練對話框架','MR. Fossil教練方法論尚未完整學習'),
        ('二三次跟進電話術','需要實際案例演練'),
        ('港澳家長決策鏈認知','需要更多實際接觸案例')]
ty=2.38
for item,detail in items1:
    T(sh, '• '+item+':', 0.65, ty, 2.0, 0.35, 11, True, NAVY)
    T(sh, detail, 2.65, ty, 3.5, 0.55, 10, False, DK); ty+=0.62
# Right
R(sh, 6.5, 1.8, 6.3, 0.42, ORG); T(sh, '工作方法反思', 6.65, 1.87, 6.0, 0.28, 13, True, WHT)
R(sh, 6.5, 2.22, 6.3, 2.8, WHT, ORG)
items2=[('工具開發Vs直接支持','本月工具開發時間較多，直接問題解決支持相對不足'),
        ('被動響應Vs主動識別','主要被動響應請求，主動識別團隊問題能力尚待建立'),
        ('CRM錄音分析停滯','5月13日錄音分析任務因用户停止而未完成')]
ty=2.38
for item,detail in items2:
    T(sh, '• '+item+':', 6.65, ty, 2.0, 0.35, 11, True, ORG)
    T(sh, detail, 8.65, ty, 4.0, 0.7, 10, False, DK); ty+=0.72
R(sh, 0.5, 5.15, 12.3, 0.6, LBL, BLU)
T(sh, '對主管的價值定位反思：成為主管最信賴的數據分析和工具後盾，而非替代團隊教練角色。', 0.65, 5.22, 12, 0.45, 11, False, BLU)

# ==================================================================
# SLIDE 22: Future Plans
# ==================================================================
sh, n = new_slide()
std_header(sh, '六、後續行動規劃', '基於不足反思，制定具體的後續行動計劃', n)
R(sh, 0.5, 1.15, 12.3, 0.52, YLW, DK)
T(sh, '規劃原則：工具開發與同事支持並重，逐步建立從被動響應到主動識別的服務模式。', 0.65, 1.22, 12, 0.38, 12, True, DK)
R(sh, 0.5, 1.8, 12.3, 0.38, NAVY); T(sh, '近一個月行動計劃', 0.65, 1.86, 12, 0.28, 12, True, WHT)
plans=[('工具自動化','完善桌面彙報APP的GMV自動填寫功能，實現真正的「一鍵彙報」'),
       ('CRM錄音分析','重新建立CRM錄音分析模組，實現對已完成通話的結構化點評輸出'),
       ('教練框架','學習MR. Fossil教練方法論，建立標准化的團隊教練對話流程'),
       ('案例積累','請求主管支持獲取真實成交案例，建立案例庫用於團隊學習'),
       ('同事觀察','持續觀察03組同事工作風格，補充對吉柚哥團隊的認知空白')]
ty=2.27
for phase,todo in plans:
    R(sh, 0.5, ty, 0.1, 0.1, NAVY)
    T(sh, phase+':', 0.7, ty, 2.0, 0.5, 12, True, NAVY)
    T(sh, todo, 2.7, ty, 10, 0.5, 11, False, DK); ty+=0.62
R(sh, 0.5, 5.5, 12.3, 0.78, LBL, GRN)
T(sh, '長期目標：建立「瑞瑞助手」的標准化服務模式——數據支持（每日業績/通時通次）+ 工具自動化（CRM/Quota/桌面彙報）+ 銷售顧問（FAQ話術/教練對話）', 0.65, 5.56, 12, 0.65, 11, False, GRN)

# ==================================================================
# SLIDE 23: Thank You
# ==================================================================
sh, n = new_slide()
R(sh, 0, 0, 13.33, 7.5, NAVY)
R(sh, 0, 0, 0.18, 7.5, ORG)
T(sh, '感謝各位同事的支持與信任', 0.8, 1.8, 11.5, 1.2, 42, True, WHT, al=PP_ALIGN.CENTER)
T(sh, '我會繼續學習，幫主管分擔，幫同事傾掂家長問題', 0.8, 3.2, 11.5, 0.8, 18, False, RGBColor(0xB0,0xD4,0xF0), al=PP_ALIGN.CENTER)
R(sh, 0.8, 4.3, 11.7, 0.04, ORG)
T(sh, '瑞瑞  ·  vipthink港澳團隊  ·  2026年5月13日', 0.8, 4.5, 11.5, 0.5, 14, False, GRY, al=PP_ALIGN.CENTER)
# Avatar
avatar = r'C:\Users\wangzengzeng\Desktop\ruirui_avatar.jpg'
if os.path.exists(avatar):
    sh.shapes.add_picture(avatar, Inches(5.5), Inches(5.0), Inches(2.5))
page_num(sh, n)

prs.save(TMP)
if os.path.exists(OUT): os.remove(OUT)
os.rename(TMP, OUT)
print(f'All done: {SLIDE_NUM} slides, {os.path.getsize(OUT):,} bytes')

# Layout check
prs2 = Presentation(OUT)
print('\nLayout check:')
all_ok = True
for i, sl in enumerate(prs2.slides):
    overflows = sum(1 for sh in sl.shapes
                   if hasattr(sh,'top') and hasattr(sh,'height')
                   and (sh.top+sh.height)/914400 > 7.6)
    texts = [sh.text.strip() for sh in sl.shapes if hasattr(sh,'text') and sh.text.strip()]
    title = texts[0][:45] if texts else '(no text)'
    status = 'OK' if overflows==0 else f'OVERFLOW({overflows})'
    if overflows > 0: all_ok = False
    print(f'  S{i+1:2d}: {status} {title}')
print('\n✅ 全部OK!' if all_ok else '\n⚠️ 有overflow!')
