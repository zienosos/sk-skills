#!/usr/bin/env python3
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import sys, os
sys.stdout.reconfigure(encoding='utf-8')
OUT = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度工作彙報.pptx'
AVATAR = r'C:\Users\wangzengzeng\Desktop\ruirui_avatar.jpg'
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

# ===== SLIDE 21: 不足反思 =====
s=title_bar('五、不足反思','客觀審視本月工作存在的不足，明確改進方向')
RX(s,0.5,1.1,12.3,0.55,fi=RGBColor(0xFF,0xF0,0xE0),li=CR)
TB('核心不足：學習內容與實際輸出之間存在Gap，工具開發耗費了大量時間，影響了對同事的直接支持效率。',0.7,1.17,12,0.4,sz=12,b=True,c=CR)
RX(s,0.5,1.8,6.0,0.45,fi=CN); TB('待深化領域',0.7,1.83,5.7,0.35,sz=13,b=True,c=CW)
RX(s,0.5,2.25,6.0,2.6,fi=CW,li=CN)
items1=[('真實成交案例積累','需主管提供真實對話錄音或文字記錄，用於學習逼單節奏和異議處理話術'),
          ('教練對話框架','MR. Fossil教練方法論尚未完整學習，計劃本月內完成基礎框架建立'),
          ('二三次跟進電話術','需要實際案例演練，目前缺乏這類數據'),
          ('港澳家長決策鏈深度認知','需要更多實際接觸案例，逐步建立對不同家庭決策模式的理解')]
ty=2.4
for item,detail in items1:
    TB('• '+item+':',0.7,ty,1.8,0.35,sz=11,b=True,c=CN); TB(detail,2.5,ty,3.7,0.55,sz=10,c=CD); ty+=0.65
RX(s,6.7,1.8,6.1,0.45,fi=CO); TB('工作方法反思',6.9,1.83,5.7,0.35,sz=13,b=True,c=CW)
RX(s,6.7,2.25,6.1,2.6,fi=CW,li=CO)
items2=[('工具開發Vs直接支持','本月花在工具開發上的時間較多，對同事的直接問題解決支持相對不足'),
          ('被動響應Vs主動識別','目前主要被動響應同事請求，主動識別團隊問題的能力尚待建立'),
          ('CRM錄音分析停滯','5月13日錄音分析任務因用户停止而未完成，需重新建立這一模塊能力')]
ty=2.4
for item,detail in items2:
    TB('• '+item+':',6.9,ty,1.8,0.35,sz=11,b=True,c=CO); TB(detail,8.7,ty,3.8,0.55,sz=10,c=CD); ty+=0.8
RX(s,0.5,5.05,12.3,0.55,fi=RGBColor(0xF0,0xF8,0xFF),li=CB)
TB('對主管的價值定位反思：我暫時唔能夠替代團隊教練，但係我可以成為主管最信賴的數據分析和工具後盾。',0.7,5.12,12,0.4,sz=11,c=CB)

# ===== SLIDE 22: 後續規劃 =====
s=title_bar('六、後續行動規劃','基於不足反思，制定具體的後續行動計劃')
RX(s,0.5,1.1,12.3,0.55,fi=CY,li=CD)
TB('規劃原則：工具開發與同事支持並重，逐步建立從被動響應到主動識別的服務模式。',0.7,1.17,12,0.4,sz=12,c=CD)
RX(s,0.5,1.8,12.3,0.4,fi=CN); TB('近一個月行動計劃',0.7,1.83,12,0.3,sz=13,b=True,c=CW)
RX(s,0.5,2.2,12.3,3.2,fi=CW,li=CN)
plans=[('工具自動化','完善桌面彙報APP的GMV自動填寫功能，實現真正的「一鍵彙報」'),
        ('CRM錄音分析','重新建立CRM錄音分析模組，實現對已完成通話的結構化點評輸出'),
        ('教練框架','學習MR. Fossil教練方法論，建立標准化的團隊教練對話流程'),
        ('案例積累','請求主管支持獲取真實成交案例，建立案例庫用於團隊學習'),
        ('同事觀察','持續觀察03組同事工作風格，補充對吉柚哥團隊的認知空白')]
ty=2.35
for phase,todo in plans:
    TB(phase+':',0.7,ty,2.0,0.35,sz=12,b=True,c=CN); TB(todo,2.7,ty,9.8,0.55,sz=11,c=CD); ty+=0.62
RX(s,0.5,5.55,12.3,0.65,fi=RGBColor(0xF0,0xF8,0xFF),li=CG)
TB('長期目標：建立「瑞瑞助手」的標准化服務模式——數據支持（每日業績/通時通次）+ 工具自動化（CRM/Quota/桌面彙報）+ 銷售顧問（FAQ話術/教練對話）。',0.7,5.62,12,0.5,sz=11,c=CG)

# ===== SLIDE 23: THANK YOU =====
s=NS(); RX(s,0,0,13.33,7.5,fi=CN)
TB('感謝各位同事的支持與信任',0.8,2.0,11.5,1.0,sz=36,b=True,c=CW,al=PP_ALIGN.CENTER)
TB('我會繼續學習，幫主管分擔，幫同事傾掂家長問題',0.8,3.2,11.5,0.8,sz=18,c=RGBColor(0xB0,0xD4,0xF0),al=PP_ALIGN.CENTER)
RX(s,0,6.0,13.33,0.08,fi=CO)
TB('瑞瑞  ·  vipthink港澳團隊  ·  2026年5月13日',0.8,6.3,11.5,0.5,sz=14,c=CGr,al=PP_ALIGN.CENTER)

# ===== ADD AVATAR TO SLIDE 3 (About) =====
slide3 = prs.slides[2]  # 0-indexed
slide3.shapes.add_picture(AVATAR, Inches(0.9), Inches(1.7), Inches(3.0))

prs.save(OUT)
print(f'Part3 done. Final: {len(prs.slides)} slides, {os.path.getsize(OUT)} bytes')
