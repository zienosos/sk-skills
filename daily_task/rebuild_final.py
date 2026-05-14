import sys
sys.stdout.reconfigure(encoding='utf-8')
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import os
desktop = os.path.join(os.environ['USERPROFILE'], 'Desktop')
SRC = os.path.join(desktop, '__slide19_removed.pptx')
OUT = os.path.join(desktop, '瑞瑞月度工作彙報_美化版.pptx')
TMP = os.path.join(desktop, '__rebuilt.pptx')
NAVY=RGBColor(0x17,0x3D,0x6E); ORG=RGBColor(0xF5,0x7C,0x00)
WHT=RGBColor(0xFF,0xFF,0xFF); GRN=RGBColor(0x10,0xB9,0x81)
DK=RGBColor(0x1F,0x29,0x37); GRY=RGBColor(0x5A,0x67,0x7A)
BLU=RGBColor(0x2E,0x6D,0xB4); PRP=RGBColor(0x8B,0x5C,0xF6)
RED=RGBColor(0xDC,0x26,0x26)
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
def TL(sh,lines,l,t,w,h,sz=9,c=None):
    if c is None: c=GRY
    tb=sh.shapes.add_textbox(Inches(l),Inches(t),Inches(w),Inches(h))
    tf=tb.text_frame; tf.word_wrap=True
    for i,ln in enumerate(lines):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph()
        p.alignment=PP_ALIGN.LEFT
        r=p.add_run(); r.text=ln; r.font.size=Pt(sz)
        r.font.color.rgb=c; r.font.name='Microsoft YaHei'
def pg(sh,n):
    T(sh,str(n),12.9,7.1,0.4,0.3,9,False,GRY,al=PP_ALIGN.RIGHT)
prs = Presentation(SRC)
bl = prs.slide_layouts[6]
# Add TWO new slides at the end: slide 18 (團隊觀察) and slide 19 (教練框架)
# SLIDE 18: 團隊觀察
prs.slides.add_slide(bl)
s18 = prs.slides[-1]
R(s18,0,0,13.33,7.5,WHT)
R(s18,0,0,13.33,0.95,NAVY)
R(s18,0,0.95,13.33,0.07,ORG)
T(s18,'四、團隊觀察與性格分析',0.4,0.18,12.5,0.6,22,True,WHT)
T(s18,'基於全月工作接觸實際觀察',0.4,0.72,12.5,0.3,10,False,GRY)
pg(s18,18)
R(s18,0.4,1.15,5.8,0.38,NAVY)
T(s18,'港澳CC02組',0.5,1.2,5.6,0.28,12,True,WHT)
R(s18,6.8,1.15,6.1,0.38,ORG)
T(s18,'港澳CC03組',6.9,1.2,5.9,0.28,12,True,WHT)
c02=[
    ('陳嘉輝 (Jason哥)  主管',NAVY,['做事快狠準，唔拖泥帶水','直接俾方向，唔嘥時間','簡潔匯報，唔好長篇大論','→ 重點清晰 + 結論先行']),
    ('楊浩文 (浩文)  CC',GRN,['幽默執行力強，學習意願高','話術參考、逼單時機','→ 持續話術案例支持']),
    ('林佳海  CC',BLU,['客氣有禮，耐心細致','家長問題、跟進節奏','→ 分享家長識別方法']),
    ('楊禮萍 (阿萍)  CC',PRP,['直接犀利，務實穩健','話術優化、效果評估','→ 提供話術對比參考']),
    ('詹敏玲  CC',ORG,['認真跟單，責任感強','家長跟進、促成時機','→ 分享高效跟單話術']),
]
y=1.62
for nm,col,lines in c02:
    R(s18,0.4,y,5.8,0.26,col)
    T(s18,nm,0.5,y+0.03,5.6,0.22,10,True,WHT); y+=0.28
    TL(s18,lines,0.5,y,5.6,0.18,9); y+=len(lines)*0.18+0.08
c03=[
    ('周春華 (吉柚哥)  主管',ORG,['主管作風','持續接觸建立信任']),
    ('楊溥 (小羊)  CC',GRN,['待全月觀察','持續接觸後補充']),
    ('李忠熹 (亦龍)  CC',BLU,['5月預收待查','持續追蹤成交情況']),
    ('羅智權 (阿權)  CC',PRP,['待全月觀察','持續接觸後補充']),
    ('劉金雅  CC',RED,['⚠️ GMV=0，落後，需重點關注','→ 優先教練介入區分能力/動作問題']),
]
y=1.62
for nm,col,lines in c03:
    R(s18,6.8,y,6.1,0.26,col)
    T(s18,nm,6.9,y+0.03,5.9,0.22,10,True,WHT); y+=0.28
    TL(s18,lines,6.9,y,5.9,0.18,9); y+=len(lines)*0.18+0.08
# SLIDE 19: 教練框架
prs.slides.add_slide(bl)
s19 = prs.slides[-1]
R(s19,0,0,13.33,7.5,WHT)
R(s19,0,0,13.33,0.95,NAVY)
R(s19,0,0.95,13.33,0.07,ORG)
T(s19,'四、教練框架：DCP率理解升級',0.4,0.18,12.5,0.6,22,True,WHT)
T(s19,'教練價值：區分能力問題 vs 動作問題',0.4,0.72,12.5,0.3,10,False,GRY)
pg(s19,19)
# Left box
R(s19,0.4,1.15,5.8,2.2,NAVY)
T(s19,'能力問題',0.5,1.2,5.6,0.4,14,True,WHT)
TL(s19,['客戶有需求但不懂得如何做','','','','教練方向：','','','','① 示範標准話術','','','','② 陪練並即時反饋','','','','③ 制定標准化流程'],0.5,1.65,5.6,1.5,10,WHT)
# Right box
R(s19,6.8,1.15,5.8,2.2,ORG)
T(s19,'動作問題',6.9,1.2,5.6,0.4,14,True,WHT)
TL(s19,['客戶知道但不做，態度和習慣問題','','','','教練方向：','','','','① 確認意願和決心','','','','② 設定明確動作要求','','','','③ 跟進並追究責任'],6.9,1.65,5.6,1.5,10,WHT)
# Bottom insight
R(s19,0.4,3.55,12.9,0.5,RGBColor(0xF0,0xF4,0xFF))
T(s19,'核心教練原則：DCP率 = 成交筆數 ÷ 到課人數。線上教育場景中，客戶已坐在電腦前，沒有當場逼單 = 跟進失敗。',0.5,3.62,12.7,0.38,10,False,DK)
# Coach note
R(s19,0.4,4.2,12.9,2.5,WHT,NAVY)
T(s19,'教練介入觸發條件',0.5,4.28,12.7,0.35,12,True,NAVY)
TL(s19,['① CC連續3天未出單','','','','② 客戶反覆拖單超過3次','','','','③ DCP率低於團隊均值50%','','','','④ 客訴或家長情緒較大'],0.5,4.68,12.7,1.8,10,DK)
# Move slides to correct positions
sldIdLst = prs.slides._sldIdLst
total = len(sldIdLst)
# We have 21+2=23 slides. The two new slides are at positions 21 and 22 (0-indexed)
# We need them at positions 17 and 18 (0-indexed)
# That means: take last 2, delete them, insert at position 17
last1 = sldIdLst[total-1]
last2 = sldIdLst[total-2]
del sldIdLst[total-1]
del sldIdLst[total-2]
sldIdLst.insert(17, last2)
sldIdLst.insert(18, last1)
prs.save(TMP)
print('Saved:', os.path.getsize(TMP))
import shutil
shutil.copy2(TMP, OUT)
print('Copied to OUT')
from pptx import Presentation as P2
p2 = P2(OUT)
print('Slides:', len(p2.slides))
ok = True
for i,s in enumerate(p2.slides):
    try:
        of=sum(1 for sh in s.shapes if hasattr(sh,'top') and hasattr(sh,'height') and (sh.top+sh.height)/914400>7.6)
        t=[sh.text.strip() for sh in s.shapes if hasattr(sh,'text') and sh.text.strip()]
        title=t[0][:50] if t else '[no text]'
    except:
        title='[CORRUPT]'; of=1
    st='OK' if of==0 else 'OVF'
    if of>0: ok=False
    print(f'{i+1:2d}. {st}  {title}')
print('ALL OK!' if ok else 'HAS OVF!')
