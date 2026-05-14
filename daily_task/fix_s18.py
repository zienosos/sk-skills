import zipfile, re, sys, os, shutil
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
sys.stdout.reconfigure(encoding='utf-8')
desktop = os.path.join(os.environ['USERPROFILE'], 'Desktop')
SRC = os.path.join(desktop, '瑞瑞月度工作彙報_美化版.pptx')
TMP = os.path.join(desktop, '_s18_fixed.pptx')
OUT = SRC  # overwrite
prs = Presentation(SRC)
bl = prs.slide_layouts[6]
NAVY=RGBColor(0x17,0x3D,0x6E); ORG=RGBColor(0xF5,0x7C,0x00)
WHT=RGBColor(0xFF,0xFF,0xFF); GRN=RGBColor(0x10,0xB9,0x81)
DK=RGBColor(0x1F,0x29,0x37); GRY=RGBColor(0x5A,0x67,0x7A)
BLK=RGBColor(0x33,0x33,0x33)
def R(sh,l,t,w,h,fi=None,li=None):
    s=sh.shapes.add_shape(1,Inches(l),Inches(t),Inches(w),Inches(h))
    if fi: s.fill.solid(); s.fill.fore_color.rgb=fi
    else: s.fill.background()
    if li: s.line.color.rgb=li; s.line.width=Pt(1)
    else: s.line.fill.background()
def T(sh,tx,l,t,w,h,sz=11,b=False,c=None,al=PP_ALIGN.LEFT):
    if c is None: c=DK
    tb=sh.shapes.add_textbox(Inches(l),Inches(t),Inches(w),Inches(h))
    tf=tb.text_frame; tf.word_wrap=True
    p=tf.paragraphs[0]; p.alignment=al
    r=p.add_run(); r.text=tx; r.font.size=Pt(sz)
    r.font.bold=b; r.font.color.rgb=c; r.font.name='Microsoft YaHei'
def T2(sh,tx,l,t,w,h,sz=10,c=None):
    """Multi-line text box"""
    if c is None: c=DK
    tb=sh.shapes.add_textbox(Inches(l),Inches(t),Inches(w),Inches(h))
    tf=tb.text_frame; tf.word_wrap=True
    lines = tx.split('\n')
    for i, line in enumerate(lines):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        r = p.add_run(); r.text = line
        r.font.size = Pt(sz); r.font.color.rgb = c
        r.font.name = 'Microsoft YaHei'
def pg(sh,n):
    T(sh,str(n),12.9,7.1,0.4,0.3,9,False,GRY,al=PP_ALIGN.RIGHT)
# Find and replace slide 18 (index 17)
old_slide = prs.slides[17]
rId = prs.slides._sldIdLst[17].rId
prs.part.drop_rel(rId)
del prs.slides._sldIdLst[17]
# Add new slide
prs.slides.add_slide(bl)
new_slide = prs.slides[-1]
# Wait - can't insert at specific position with python-pptx easily
# Let me just work with the last slide and move it
# Actually the slide is already at position 17 (we deleted old, added at end)
# Move it to correct position
sldIdLst = prs.slides._sldIdLst
total = len(sldIdLst)
last_id = sldIdLst[total-1]
del sldIdLst[total-1]
sldIdLst.insert(17, last_id)
# Now build slide 18 content
R(new_slide,0,0,13.33,7.5,WHT)
R(new_slide,0,0,13.33,0.95,NAVY)
R(new_slide,0,0.95,13.33,0.07,ORG)
T(new_slide,'四、團隊觀察與性格分析',0.4,0.18,12.5,0.6,22,True,WHT)
T(new_slide,'基於全月工作接觸實際觀察',0.4,0.72,12.5,0.3,10,False,GRY)
pg(new_slide,18)
# ========== LEFT COLUMN: 02組 ==========
R(new_slide,0.4,1.15,5.8,0.38,NAVY)
T(new_slide,'港澳CC02組',0.5,1.2,5.6,0.28,12,True,WHT)
# 02組成員卡片
col02 = [
    ('陳嘉輝 (Jason哥)', '主管', 'ORG', [
        '• 做事快狠準，唔拖泥帶水',
        '• 直接俾方向，唔嘥時間',
        '• 簡潔匯報，唔好長篇大論',
        '→ 適合：重點清晰 + 結論先行'
    ]),
    ('楊浩文 (浩文)', 'CC', GRN, [
        '• 幽默執行力強，學習意願高',
        '• 話術參考、逼單時機',
        '→ 適合：持續話術案例支持'
    ]),
    ('林佳海', 'CC', RGBColor(0x2E,0x6D,0xB4), [
        '• 客氣有禮，耐心細致',
        '• 家長問題、跟進節奏',
        '→ 適合：分享家長識別方法'
    ]),
    ('楊禮萍 (阿萍)', 'CC', RGBColor(0x8B,0x5C,0xF6), [
        '• 直接犀利，務實穩健',
        '• 話術優化、效果評估',
        '→ 適合：提供話術對比參考'
    ]),
    ('詹敏玲', 'CC', RGBColor(0xE5,0x7C,0x20), [
        '• 認真跟單，責任感強',
        '• 家長跟進、促成時機',
        '→ 適合：分享高效跟單話術'
    ]),
]
y = 1.62
for name, role, col, bullets in col02:
    R(new_slide,0.4,y,5.8,0.28,col)
    T(new_slide,f'{name}  {role}',0.5,y+0.04,5.6,0.22,10,True,WHT)
    y += 0.30
    for bul in bullets:
        T2(new_slide,bul,0.5,y,5.6,0.22,9,GRY)
        y += 0.20
    y += 0.06
# ========== RIGHT COLUMN: 03組 ==========
R(new_slide,6.8,1.15,6.1,0.38,ORG)
T(new_slide,'港澳CC03組',6.9,1.2,5.9,0.28,12,True,WHT)
col03 = [
    ('周春華 (吉柚哥)', '主管', ORG, [
        '• 主管作風，待全月接觸建立認知',
        '→ 持續接觸建立信任'
    ]),
    ('楊溥 (小羊)', 'CC', RGBColor(0xF5,0x7C,0x00), [
        '• 待全月觀察',
        '→ 持續接觸後補充'
    ]),
    ('李忠熹 (亦龍)', 'CC', GRN, [
        '• 5月預收待查',
        '• 預計有實際成交案例',
        '→ 持續追蹤其成交情況'
    ]),
    ('羅智權 (阿權)', 'CC', RGBColor(0x2E,0x6D,0xB4), [
        '• 待全月觀察',
        '→ 持續接觸後補充'
    ]),
    ('劉金雅', 'CC', RGBColor(0xDC,0x26,0x26), [
        '⚠️ GMV=0，落後，需重點關注',
        '→ 優先教練介入'
    ]),
]
y = 1.62
for name, role, col, bullets in col03:
    R(new_slide,6.8,y,6.1,0.28,col)
    T(new_slide,f'{name}  {role}',6.9,y+0.04,5.9,0.22,10,True,WHT)
    y += 0.30
    for bul in bullets:
        T2(new_slide,bul,6.9,y,5.9,0.22,9,GRY)
        y += 0.20
    y += 0.06
prs.save(TMP)
print('Saved:', os.path.getsize(TMP))
shutil.copy2(TMP, OUT)
print('Copied to OUT')
# Verify
p2 = Presentation(OUT)
print('Slides:', len(p2.slides))
ok = True
for i, s in enumerate(p2.slides):
    of = sum(1 for sh in s.shapes if hasattr(sh,'top') and hasattr(sh,'height') and (sh.top+sh.height)/914400 > 7.6)
    t = [sh.text.strip() for sh in s.shapes if hasattr(sh,'text') and sh.text.strip()]
    title = t[0][:50] if t else ''
    st = 'OK' if of==0 else 'OVF'
    if of > 0: ok = False
    print(i+1, st, title)
print('ALL OK!' if ok else 'HAS OVF!')
