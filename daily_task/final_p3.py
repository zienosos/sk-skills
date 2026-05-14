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

# ===== SLIDE 21 =====
s=tb('五、不足反思','客觀審視本月工作存在的不足，明確改進方向')
R(s,0.5,1.1,12.3,0.55,fi=RGBColor(0xFF,0xF0,0xE0),li=CR)
T(s,'核心不足：學習內容與實際輸出之間存在Gap，工具開發耗費了大量時間，影響了對同事的直接支持效率。',0.7,1.17,12,0.4,sz=12,b=True,c=CR)
R(s,0.5,1.8,6.0,0.45,fi=CN); T(s,'待深化領域',0.7,1.83,5.7,0.35,sz=13,b=True,c=CW)
R(s,0.5,2.25,6.0,2.6,fi=CW,li=CN)
items1=[('真實成交案例積累','需主管提供真實對話錄音或文字記錄'),
        ('教練對話框架','MR. Fossil教練方法論尚未完整學習'),
        ('二三次跟進電話術','需要實際案例演練'),
        ('港澳家長決策鏈認知','需要更多實際接觸案例')]
ty=2.4
for item,detail in items1:
    T(s,'• '+item+':',0.7,ty,2.0,0.35,sz=11,b=True,c=CN); T(s,detail,2.7,ty,3.5,0.55,sz=10,c=CD); ty+=0.65
R(s,6.7,1.8,6.1,0.45,fi=CO); T(s,'工作方法反思',6.9,1.83,5.7,0.35,sz=13,b=True,c=CW)
R(s,6.7,2.25,6.1,2.6,fi=CW,li=CO)
items2=[('工具開發Vs直接支持','本月工具開發時間較多，直接問題解決支持相對不足'),
        ('被動響應Vs主動識別','主要被動響應請求，主動識別團隊問題能力尚待建立'),
        ('CRM錄音分析停滯','5月13日錄音分析任務因用户停止而未完成')]
ty=2.4
for item,detail in items2:
    T(s,'• '+item+':',6.9,ty,2.0,0.35,sz=11,b=True,c=CO); T(s,detail,8.9,ty,3.6,0.7,sz=10,c=CD); ty+=0.8
R(s,0.5,5.05,12.3,0.55,fi=RGBColor(0xF0,0xF8,0xFF),li=CB)
T(s,'對主管的價值定位反思：，成為主管最信賴的數據分析和工具後盾，而非替代團隊教練角色。',0.7,5.12,12,0.4,sz=11,c=CB)

# ===== SLIDE 22 =====
s=tb('六、後續行動規劃','基於不足反思，制定具體的後續行動計劃')
R(s,0.5,1.1,12.3,0.55,fi=CY,li=CD)
T(s,'規劃原則：工具開發與同事支持並重，逐步建立從被動響應到主動識別的服務模式。',0.7,1.17,12,0.4,sz=12,c=CD)
R(s,0.5,1.8,12.3,0.4,fi=CN); T(s,'近一個月行動計劃',0.7,1.83,12,0.3,sz=13,b=True,c=CW)
R(s,0.5,2.2,12.3,3.2,fi=CW,li=CN)
plans=[('工具自動化','完善桌面彙報APP的GMV自動填寫功能，實現真正的「一鍵彙報」'),
        ('CRM錄音分析','重新建立CRM錄音分析模組，實現對已完成通話的結構化點評輸出'),
        ('教練框架','學習MR. Fossil教練方法論，建立標准化的團隊教練對話流程'),
        ('案例積累','請求主管支持獲取真實成交案例，建立案例庫用於團隊學習'),
        ('同事觀察','持續觀察03組同事工作風格，補充對吉柚哥團隊的認知空白')]
ty=2.35
for phase,todo in plans:
    T(s,phase+':',0.7,ty,2.0,0.35,sz=12,b=True,c=CN); T(s,todo,2.7,ty,9.8,0.55,sz=11,c=CD); ty+=0.62
R(s,0.5,5.55,12.3,0.65,fi=RGBColor(0xF0,0xF8,0xFF),li=CG)
T(s,'長期目標：建立「瑞瑞助手」的標准化服務模式——數據支持（每日業績/通時通次）+ 工具自動化（CRM/Quota/桌面彙報）+ 銷售顧問（FAQ話術/教練對話）。',0.7,5.62,12,0.5,sz=11,c=CG)

# ===== SLIDE 23 =====
s=NS(); R(s,0,0,13.33,7.5,fi=CN)
T(s,'感謝各位同事的支持與信任',0.8,2.0,11.5,1.0,sz=36,b=True,c=CW,al=PP_ALIGN.CENTER)
T(s,'我會繼續學習，幫主管分擔，幫同事傾掂家長問題',0.8,3.2,11.5,0.8,sz=18,c=RGBColor(0xB0,0xD4,0xF0),al=PP_ALIGN.CENTER)
R(s,0,6.0,13.33,0.08,fi=CO)
T(s,'瑞瑞  ·  vipthink港澳團隊  ·  2026年5月13日',0.8,6.3,11.5,0.5,sz=14,c=CGr,al=PP_ALIGN.CENTER)

prs.save(OUT)
print(f'Final done: {len(prs.slides)} slides, {os.path.getsize(OUT)} bytes')

# ===== ADD AVATAR TO SLIDE 3 =====
prs2 = Presentation(OUT)
slide3 = prs2.slides[2]
avatar = r'C:\Users\wangzengzeng\Desktop\ruirui_avatar.jpg'
if os.path.exists(avatar):
    slide3.shapes.add_picture(avatar, Inches(0.9), Inches(1.7), Inches(3.0))
    prs2.save(OUT)
    print(f'Avatar added to slide 3')

# ===== LAYOUT CHECK =====
prs3 = Presentation(OUT)
print('\nLayout check:')
import re
for i, sl in enumerate(prs3.slides):
    shapes = re.findall(r'<p:sp>(.*?)</p:sp>', sl.part.blob.decode('utf-8') if hasattr(sl.part,'blob') else '')
    # Use alternative method
    overflows = 0
    for sh in sl.shapes:
        if hasattr(sh,'top') and hasattr(sh,'height'):
            bot = sh.top/914400 + sh.height/914400
            if bot > 7.6: overflows += 1
    status = 'OK' if overflows == 0 else f'OVERFLOW({overflows})'
    texts = [sh.text.strip() for sh in sl.shapes if hasattr(sh,'text') and sh.text.strip()]
    title = texts[0][:40] if texts else '(no text)'
    print(f'  S{i+1:2d}: {status} - {title}')
