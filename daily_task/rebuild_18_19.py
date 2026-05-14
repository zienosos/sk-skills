#!/usr/bin/env python3
# Rebuild slides 18 and 19 with full month observations + fixed layout
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import sys, os, shutil
sys.stdout.reconfigure(encoding='utf-8')
SRC = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度工作彙報_最終版.pptx'
OUT = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度工作彙報_v2.pptx'
if os.path.exists(OUT): os.remove(OUT)

prs = Presentation(SRC)
bl = prs.slide_layouts[6]
CN=RGBColor(0x17,0x3D,0x6E); CO=RGBColor(0xF5,0x7C,0x00)
CW=RGBColor(0xFF,0xFF,0xFF); CB=RGBColor(0x2E,0x6D,0xB4)
CG=RGBColor(0x10,0xB9,0x81); CR=RGBColor(0xEF,0x44,0x44)
CD=RGBColor(0x1F,0x29,0x37); CGr=RGBColor(0x5A,0x67,0x7A)
CP=RGBColor(0x8B,0x5C,0xF6)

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
    r.font.name='Microsoft YaHei'
def NS():
    prs.slides.add_slide(bl)
    return prs.slides[-1]
def tb(title,sub=None):
    s=NS(); R(s,0,0,13.33,7.5,fi=CW); R(s,0,0,13.33,0.08,fi=CN)
    T(s,title,0.5,0.2,12.5,0.7,sz=22,b=True,c=CN)
    if sub: T(s,sub,0.5,0.72,12.5,0.35,sz=11,c=CGr)
    return s

# ============================================================
# SLIDE 18: 團隊觀察（全月積累）
# ============================================================
s18 = tb('四、團隊觀察（全月積累）','截至2026年5月13日｜基於全月工作接觸實際觀察')

# Header row
R(s18,0.5,1.1,12.3,0.45,fi=CN)
T(s18,'姓名',0.7,1.15,1.6,0.35,sz=12,b=True,c=CW)
T(s18,'組別',2.4,1.15,1.0,0.35,sz=12,b=True,c=CW)
T(s18,'崗位',3.5,1.15,1.2,0.35,sz=12,b=True,c=CW)
T(s18,'工作風格',4.8,1.15,2.0,0.35,sz=12,b=True,c=CW)
T(s18,'常見問題',6.9,1.15,2.5,0.35,sz=12,b=True,c=CW)
T(s18,'教練重點',9.5,1.15,3.3,0.35,sz=12,b=True,c=CW)

col_data = [
    ('陳嘉輝\n(Jason哥)','02組','主管','直接犀利\n主管範','異議處理\n逼單話術','提供標准化話術庫\n定期1對1陪訪'),
    ('楊浩文\n(浩文)','02組','CC','幽默執行力強\n學習意願高','話術參考\n逼單時機','持續話術案例支持\n樹立團隊標杆'),
    ('林佳海','02組','CC','客氣有禮\n耐心細致','家長問題\n跟進節奏','分享家長識別方法\n協助制定策略'),
    ('楊禮萍\n(阿萍)','02組','CC','直接犀利\n務實穩健','話術優化\n效果評估','提供話術對比參考\n協助分析拒絕原因'),
    ('詹敏玲','02組','CC','認真跟單\n責任感強','家長跟進\n促成時機','分享高效跟單話術\n識別促單信號'),
    ('羅智權\n(阿權)','02組','CC','待全月觀察','待積累','持續接觸後補充'),
    ('劉金雅','02組','CC','GMV=0落後\n重點關注','待接觸','優先教練介入\n區分能力/動作問題'),
    ('周春華\n(吉柚哥)','03組','主管','主管','待全月接觸','持續接觸建立認知'),
    ('楊溥\n(小羊)','03組','CC','待觀察','待積累','持續接觸後補充'),
    ('李忠熹\n(亦龍)','03組','CC','待觀察','待積累','持續接觸後補充'),
]

row_h = 0.56
ty_start = 1.58
for i,(name,group,role,style,question,coach) in enumerate(col_data):
    ty = ty_start + i*row_h
    bg = RGBColor(0xF0,0xF4,0xFF) if i%2==0 else CW
    R(s18,0.5,ty,12.3,row_h-0.03,fi=bg,li=RGBColor(0xE0,0xE8,0xF0))
    name_col = CN if role=='主管' else (CR if 'GMV=0' in name else CB)
    T(s18,name,0.7,ty+0.04,1.65,row_h-0.06,sz=10,b=True,c=name_col)
    T(s18,group,2.4,ty+0.04,1.0,row_h-0.06,sz=10,c=CGr)
    T(s18,role,3.5,ty+0.04,1.2,row_h-0.06,sz=10,c=CGr)
    T(s18,style,4.8,ty+0.02,2.0,row_h-0.04,sz=9,c=CD)
    T(s18,question,6.9,ty+0.02,2.5,row_h-0.04,sz=9,c=CGr)
    T(s18,coach,9.5,ty+0.02,3.3,row_h-0.04,sz=9,c=CG if '優先' in coach or '持續' in coach else CD)

# ============================================================
# SLIDE 19: DCP教練框架（版面修復）
# ============================================================
s19 = tb('四、教練框架：DCP率理解升級','對DCP=0%的問題分析框架重構')

R(s19,0.5,1.1,12.3,0.55,fi=RGBColor(0xFF,0xF0,0xE0),li=CR)
T(s19,'對劉金雅GMV=0的問題分析框架：先判斷能力問題還是動作問題，再針對性干預。',0.7,1.17,12,0.4,sz=12,b=True,c=CR)

# Left: 能力問題
R(s19,0.5,1.8,5.8,0.45,fi=CN); T(s19,'能力問題',0.7,1.83,5.5,0.35,sz=14,b=True,c=CW)
R(s19,0.5,2.25,5.8,2.6,fi=CW,li=CN)
T(s19,'表現癥狀',0.7,2.35,5.5,0.35,sz=12,b=True,c=CN)
T(s19,'知道要逼單，但不知道什麼時機、什麼方式最有效',0.7,2.7,5.5,0.45,sz=11,c=CD)
T(s19,'干預方式',0.7,3.2,5.5,0.35,sz=12,b=True,c=CN)
T(s19,'① 標准化逼單話術庫（根據家長類型分類）',0.7,3.55,5.5,0.35,sz=11,c=CD)
T(s19,'② 1對1陪訪練單（即時反饋）',0.7,3.9,5.5,0.35,sz=11,c=CD)
T(s19,'③ 典型成交案例拆解學習',0.7,4.25,5.5,0.35,sz=11,c=CD)

# Right: 動作問題
R(s19,6.7,1.8,6.1,0.45,fi=CO); T(s19,'動作問題',6.9,1.83,5.7,0.35,sz=14,b=True,c=CW)
R(s19,6.7,2.25,6.1,2.6,fi=CW,li=CO)
T(s19,'表現癥狀',6.9,2.35,5.7,0.35,sz=12,b=True,c=CO)
T(s19,'知道什麼時候該逼單，但課後沒有執行跟進動作',6.9,2.7,5.7,0.45,sz=11,c=CD)
T(s19,'干預方式',6.9,3.2,5.7,0.35,sz=12,b=True,c=CO)
T(s19,'① 建立SOP機制（課後10分鐘必跟進）',6.9,3.55,5.7,0.35,sz=11,c=CD)
T(s19,'② CRM操作自動化（降低時間成本）',6.9,3.9,5.7,0.35,sz=11,c=CD)
T(s19,'③ 主管提醒機制（每日播報落後CC名單）',6.9,4.25,5.7,0.35,sz=11,c=CD)

# Bottom
R(s19,0.5,5.0,12.3,1.5,fi=RGBColor(0xE8,0xF4,0xFF),li=CP)
T(s19,'教練介入框架',0.7,5.07,12,0.4,sz=12,b=True,c=CP)
T(s19,'Step 1 發現DCP=0%或GMV落後 → Step 2 區分能力/動作問題 → Step 3 針對性干預 → Step 4 跟蹤2周驗證 → Step 5 無改善升級主管',0.7,5.5,12,0.9,sz=11,c=CD)

# ============================================================
# REPLACE old slides 18 and 19 (indices 17 and 18)
# ============================================================
old_s18_rid = prs.slides._sldIdLst[17].rId
old_s19_rid = prs.slides._sldIdLst[18].rId
prs.part.drop_rel(old_s18_rid)
prs.part.drop_rel(old_s19_rid)
del prs.slides._sldIdLst[18]
del prs.slides._sldIdLst[17]

total = len(prs.slides)
s18_id = prs.slides._sldIdLst[total-2]
s19_id = prs.slides._sldIdLst[total-1]
del prs.slides._sldIdLst[total-1]
del prs.slides._sldIdLst[total-2]
prs.slides._sldIdLst.insert(17, s18_id)
prs.slides._sldIdLst.insert(18, s19_id)

prs.save(OUT)
print(f'Saved to: {OUT}')
print(f'Total slides: {len(prs.slides)}')
print(f'Size: {os.path.getsize(OUT):,} bytes')

# Verify
prs2 = Presentation(OUT)
print('\nLayout check for slides 18-19:')
for i in [17, 18]:
    sl = prs2.slides[i]
    overflows = sum(1 for sh in sl.shapes
                   if hasattr(sh,'top') and hasattr(sh,'height')
                   and (sh.top+sh.height)/914400 > 7.6)
    texts = [sh.text.strip() for sh in sl.shapes if hasattr(sh,'text') and sh.text.strip()]
    title = texts[0][:40] if texts else '(no text)'
    status = 'OK' if overflows==0 else f'OVERFLOW({overflows})'
    print(f'  S{i+1}: {status} - {title}')
