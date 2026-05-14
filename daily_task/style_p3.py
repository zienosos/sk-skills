#!/usr/bin/env python3
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import sys, os, shutil
sys.stdout.reconfigure(encoding='utf-8')
OUT = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度工作彙報_美化版.pptx'
TMP = r'C:\Users\wangzengzeng\Desktop\美化版_tmp2.pptx'
if os.path.exists(TMP): os.remove(TMP)
shutil.copy(OUT, TMP)
prs = Presentation(TMP)
bl = prs.slide_layouts[6]
NAVY=RGBColor(0x17,0x3D,0x6E); ORANGE=RGBColor(0xF5,0x7C,0x00)
WHITE=RGBColor(0xFF,0xFF,0xFF); BLUE=RGBColor(0x2E,0x6D,0xB4)
GREEN=RGBColor(0x10,0xB9,0x81); RED=RGBColor(0xEF,0x44,0x44)
DARK=RGBColor(0x1F,0x29,0x37); GREY=RGBColor(0x5A,0x67,0x7A)
PURP=RGBColor(0x8B,0x5C,0xF6); TEAL=RGBColor(0x0F,0x9B,0x8A)
YELLOW=RGBColor(0xFF,0xD0,0x00); LBLUE=RGBColor(0xE8,0xF4,0xFF)

def add_slide(prs): prs.slides.add_slide(bl); return prs.slides[-1]
def rect(slide,l,t,w,h,fill=None,line=None,lw=Pt(1)):
    s=slide.shapes.add_shape(1,Inches(l),Inches(t),Inches(w),Inches(h))
    if fill: s.fill.solid(); s.fill.fore_color.rgb=fill
    else: s.fill.background()
    if line: s.line.color.rgb=line; s.line.width=lw
    else: s.line.fill.background()
def txt(slide,text,l,t,w,h,size=12,bold=False,color=None,
        align=PP_ALIGN.LEFT,font='Microsoft YaHei'):
    if color is None: color=DARK
    tb=slide.shapes.add_textbox(Inches(l),Inches(t),Inches(w),Inches(h))
    tf=tb.text_frame; tf.word_wrap=True
    p=tf.paragraphs[0]; p.alignment=align
    r=p.add_run(); r.text=text; r.font.size=Pt(size)
    r.font.bold=bold; r.font.color.rgb=color; r.font.name=font

def section_slide(num,title,subtitle=None,bg=PURP):
    s=add_slide(prs)
    rect(s,0,0,13.33,7.5,bg); rect(s,0,0,0.18,7.5,ORANGE)
    txt(s,num,0.5,0.8,4,4,160,True,WHITE,align=PP_ALIGN.LEFT)
    txt(s,title,0.5,4.2,12,1.5,40,True,WHITE,align=PP_ALIGN.LEFT)
    if subtitle: txt(s,subtitle,0.5,5.7,12,0.5,16,False,RGBColor(0xB0,0xD4,0xF0),align=PP_ALIGN.LEFT)

# SLIDE 17: Section 04
section_slide('04','團隊觀察與認知',subtitle='同事工作風格 · 客戶問題診斷邏輯 · DCP率深度理解',bg=PURP)

# SLIDE 18: Team Observation (full month table)
s=add_slide(prs)
rect(s,0,0,13.33,7.5,WHITE); rect(s,0,0,13.33,0.9,NAVY); rect(s,0,0.9,13.33,0.06,ORANGE)
txt(s,'四、團隊觀察（全月積累）',0.4,0.15,12.5,0.6,22,True,WHITE)
txt(s,'截至2026年5月13日｜基於全月工作接觸實際觀察',0.4,0.72,12.5,0.28,10,False,GREY)
# Table header
hdrs=[('姓名',2.0),('組',0.8),('崗位',0.9),('工作風格',3.2),('常見問題',2.7),('教練重點',3.2)]
tx=0.5; ty=1.1
for h,w in hdrs:
    rect(s,tx,ty,w,0.42,NAVY); txt(s,h,tx+0.1,ty+0.08,w-0.2,0.28,11,True,WHITE); tx+=w
data=[
    ('陳嘉輝 (Jason哥)','02組','主管','直接犀利、主管範','異議處理、逼單話術','提供標准化話術庫\n定期1對1陪訪',NAVY),
    ('楊浩文 (浩文)','02組','CC','幽默執行力強\n學習意願高','話術參考\n逼單時機','持續話術案例支持\n樹立團隊標杆',BLUE),
    ('林佳海','02組','CC','客氣有禮\n耐心細致','家長問題\n跟進節奏','分享家長識別方法\n協助制定策略',GREY),
    ('楊禮萍 (阿萍)','02組','CC','直接犀利\n務實穩健','話術優化\n效果評估','提供話術對比參考\n協助分析拒絕原因',TEAL),
    ('詹敏玲','02組','CC','認真跟單\n責任感強','家長跟進\n促成時機','分享高效跟單話術\n識別促單信號',GREEN),
    ('羅智權 (阿權)','02組','CC','待全月觀察','待積累','持續接觸後補充',GREY),
    ('劉金雅','02組','CC','GMV=0落後\n重點關注','待接觸','優先教練介入\n區分能力/動作問題',RED),
    ('周春華 (吉柚哥)','03組','主管','主管','待全月接觸','持續接觸建立認知',NAVY),
    ('楊溥 (小羊)','03組','CC','待觀察','待積累','持續接觸後補充',GREY),
    ('李忠熹 (亦龍)','03組','CC','待觀察\n5月預收待查','待積累','持續接觸後補充',GREY),
]
for ri,(name,grp,role,style,q,a,col) in enumerate(data):
    ty2=ty+0.42*(ri+1); bg=LBLUE if ri%2==0 else WHITE
    tx=0.5
    for ci,(cell,w) in enumerate(zip([name,grp,role,style,q,a],[2.0,0.8,0.9,3.2,2.7,3.2])):
        rect(s,tx,ty2,w,0.52,bg,RGBColor(0xE0,0xE8,0xF0))
        bld=(ci==0); clr=col if ci==0 else DARK
        txt(s,cell,tx+0.1,ty2+0.02,w-0.2,0.48,9,bld,clr)
        tx+=w

# SLIDE 19: DCP Coach Framework
s=add_slide(prs)
rect(s,0,0,13.33,7.5,WHITE); rect(s,0,0,13.33,0.9,NAVY); rect(s,0,0.9,13.33,0.06,ORANGE)
txt(s,'四、教練框架：DCP率理解升級',0.4,0.15,12.5,0.6,22,True,WHITE)
txt(s,'對DCP=0%的問題分析框架重構｜區分能力問題 vs 動作問題',0.4,0.72,12.5,0.28,10,False,GREY)
rect(s,0.5,1.1,12.3,0.52,RGBColor(0xFF,0xF0,0xE0),RED)
txt(s,'對劉金雅GMV=0的問題分析框架：先判斷能力問題還是動作問題，再針對性干預。',0.65,1.17,12,0.38,12,True,RED)
# Two columns
rect(s,0.5,1.75,5.8,0.42,NAVY); txt(s,'能力問題',0.65,1.82,5.5,0.28,14,True,WHITE)
rect(s,0.5,2.17,5.8,2.5,WHITE,NAVY)
txt(s,'表現癥狀',0.65,2.27,5.5,0.3,11,True,NAVY)
txt(s,'知道要逼單，但不知道什麼時機、什麼方式最有效',0.65,2.58,5.5,0.45,10,False,DARK)
txt(s,'干預方式',0.65,3.1,5.5,0.3,11,True,NAVY)
for i,line in enumerate(['① 標准化逼單話術庫（根據家長類型分類）',
    '② 1對1陪訪練單（即時反饋）','③ 典型成交案例拆解學習']):
    rect(s,0.5,3.42+i*0.4,0.1,0.1,NAVY)
    txt(s,line,0.72,3.42+i*0.4,5.5,0.35,10,False,DARK)
rect(s,6.5,1.75,6.3,0.42,ORANGE); txt(s,'動作問題',6.65,1.82,6.0,0.28,14,True,WHITE)
rect(s,6.5,2.17,6.3,2.5,WHITE,ORANGE)
txt(s,'表現癥狀',6.65,2.27,6.0,0.3,11,True,ORANGE)
txt(s,'知道什麼時候該逼單，但課後沒有執行跟進動作',6.65,2.58,6.0,0.45,10,False,DARK)
txt(s,'干預方式',6.65,3.1,6.0,0.3,11,True,ORANGE)
for i,line in enumerate(['① 建立SOP機制（課後10分鐘必跟進）',
    '② CRM操作自動化（降低時間成本）','③ 主管提醒機制（每日播報落後CC名單）']):
    rect(s,6.5,3.42+i*0.4,0.1,0.1,ORANGE)
    txt(s,line,6.72,3.42+i*0.4,5.9,0.35,10,False,DARK)
rect(s,0.5,4.82,12.3,1.5,LBLUE,PURP)
txt(s,'教練介入框架',0.65,4.89,12,0.38,12,True,PURP)
steps='Step 1 發現DCP=0%或GMV落後 → Step 2 區分能力/動作問題 → Step 3 針對性干預 → Step 4 跟蹤2周驗證 → Step 5 無改善升級主管'
txt(s,steps,0.65,5.3,12,0.9,11,False,DARK)

# SLIDE 20: Section 05
section_slide('05','不足反思與後續規劃',subtitle='待深化領域 · 後續行動計劃',bg=GREEN)

# SLIDE 21: Deficiencies
s=add_slide(prs)
rect(s,0,0,13.33,7.5,WHITE); rect(s,0,0,13.33,0.9,NAVY); rect(s,0,0.9,13.33,0.06,ORANGE)
txt(s,'五、不足反思',0.4,0.15,12.5,0.6,22,True,WHITE)
txt(s,'客觀審視本月工作存在的不足，明確改進方向',0.4,0.72,12.5,0.28,10,False,GREY)
rect(s,0.5,1.1,12.3,0.52,RGBColor(0xFF,0xF0,0xE0),RED)
txt(s,'核心不足：學習內容與實際輸出之間存在Gap，工具開發耗費了大量時間，影響了對同事的直接支持效率。',0.65,1.17,12,0.38,12,True,RED)
# Left: 待深化
rect(s,0.5,1.75,5.8,0.42,NAVY); txt(s,'待深化領域',0.65,1.82,5.5,0.28,13,True,WHITE)
rect(s,0.5,2.17,5.8,2.8,WHITE,NAVY)
items1=[
    ('真實成交案例積累','需主管提供真實對話錄音或文字記錄'),
    ('教練對話框架','MR. Fossil教練方法論尚未完整學習'),
    ('二三次跟進電話術','需要實際案例演練'),
    ('港澳家長決策鏈認知','需要更多實際接觸案例'),
]
ty=2.3
for item,detail in items1:
    txt(s,'• '+item+':',0.65,ty,2.0,0.35,11,True,NAVY); txt(s,detail,2.65,ty,3.5,0.55,10,False,DARK); ty+=0.65
# Right: 工作方法反思
rect(s,6.5,1.75,6.3,0.42,ORANGE); txt(s,'工作方法反思',6.65,1.82,6.0,0.28,13,True,WHITE)
rect(s,6.5,2.17,6.3,2.8,WHITE,ORANGE)
items2=[
    ('工具開發Vs直接支持','本月工具開發時間較多，直接問題解決支持相對不足'),
    ('被動響應Vs主動識別','主要被動響應請求，主動識別團隊問題能力尚待建立'),
    ('CRM錄音分析停滯','5月13日錄音分析任務因用户停止而未完成'),
]
ty=2.3
for item,detail in items2:
    txt(s,'• '+item+':',6.65,ty,2.0,0.35,11,True,ORANGE); txt(s,detail,8.65,ty,4.0,0.7,10,False,DARK); ty+=0.75
rect(s,0.5,5.1,12.3,0.6,LBLUE,BLUE)
txt(s,'對主管的價值定位反思：成為主管最信賴的數據分析和工具後盾，而非替代團隊教練角色。',0.65,5.17,12,0.45,11,False,BLUE)

# SLIDE 22: Future Plans
s=add_slide(prs)
rect(s,0,0,13.33,7.5,WHITE); rect(s,0,0,13.33,0.9,NAVY); rect(s,0,0.9,13.33,0.06,ORANGE)
txt(s,'六、後續行動規劃',0.4,0.15,12.5,0.6,22,True,WHITE)
txt(s,'基於不足反思，制定具體的後續行動計劃',0.4,0.72,12.5,0.28,10,False,GREY)
rect(s,0.5,1.1,12.3,0.52,YELLOW,DARK)
txt(s,'規劃原則：工具開發與同事支持並重，逐步建立從被動響應到主動識別的服務模式。',0.65,1.17,12,0.38,12,True,DARK)
rect(s,0.5,1.75,12.3,0.38,NAVY); txt(s,'近一個月行動計劃',0.65,1.81,12,0.28,12,True,WHITE)
plans=[
    ('工具自動化','完善桌面彙報APP的GMV自動填寫功能，實現真正的「一鍵彙報」'),
    ('CRM錄音分析','重新建立CRM錄音分析模組，實現對已完成通話的結構化點評輸出'),
    ('教練框架','學習MR. Fossil教練方法論，建立標准化的團隊教練對話流程'),
    ('案例積累','請求主管支持獲取真實成交案例，建立案例庫用於團隊學習'),
    ('同事觀察','持續觀察03組同事工作風格，補充對吉柚哥團隊的認知空白'),
]
ty=2.22
for phase,todo in plans:
    rect(s,0.5,ty,0.1,0.1,NAVY)
    txt(s,phase+':',0.7,ty,2.0,0.5,12,True,NAVY); txt(s,todo,2.7,ty,10,0.5,11,False,DARK); ty+=0.62
rect(s,0.5,5.55,12.3,0.8,LBLUE,GREEN)
txt(s,'長期目標：建立「瑞瑞助手」的標准化服務模式——數據支持（每日業績/通時通次）+ 工具自動化（CRM/Quota/桌面彙報）+ 銷售顧問（FAQ話術/教練對話）',0.65,5.61,12,0.65,11,False,GREEN)

# SLIDE 23: Thank You
s=add_slide(prs)
rect(s,0,0,13.33,7.5,NAVY); rect(s,0,0,0.18,7.5,ORANGE)
txt(s,'感謝各位同事的支持與信任',0.8,1.8,11.5,1.2,40,True,WHITE,align=PP_ALIGN.CENTER)
txt(s,'我會繼續學習，幫主管分擔，幫同事傾掂家長問題',0.8,3.2,11.5,0.8,18,False,RGBColor(0xB0,0xD4,0xF0),align=PP_ALIGN.CENTER)
rect(s,0.8,4.3,11.7,0.04,ORANGE)
txt(s,'瑞瑞  ·  vipthink港澳團隊  ·  2026年5月13日',0.8,4.5,11.5,0.5,14,False,GREY,align=PP_ALIGN.CENTER)
# Avatar
avatar = r'C:\Users\wangzengzeng\Desktop\ruirui_avatar.jpg'
if os.path.exists(avatar):
    s.shapes.add_picture(avatar, Inches(5.5), Inches(5.0), Inches(2.5))

prs.save(TMP)
if os.path.exists(OUT): os.remove(OUT)
os.rename(TMP, OUT)
print(f'All done: {len(prs.slides)} slides, {os.path.getsize(OUT):,} bytes')

# Layout check
prs2 = Presentation(OUT)
print('\nLayout check:')
ok = True
for i, sl in enumerate(prs2.slides):
    overflows = sum(1 for sh in sl.shapes
                   if hasattr(sh,'top') and hasattr(sh,'height')
                   and (sh.top+sh.height)/914400 > 7.6)
    texts = [sh.text.strip() for sh in sl.shapes if hasattr(sh,'text') and sh.text.strip()]
    title = texts[0][:40] if texts else '(no text)'
    status = 'OK' if overflows==0 else f'OVERFLOW({overflows})'
    if overflows > 0: ok = False
    print(f'  S{i+1:2d}: {status} - {title}')
print('\n✅ 全部OK!' if ok else '\n⚠️ 有overflow!')
