#!/usr/bin/env python3
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import sys, os
sys.stdout.reconfigure(encoding='utf-8')
OUT = r'C:\Users\wangzengzeng\Desktop\瑞瑞本週學習彙報_新.pptx'
if os.path.exists(OUT): os.remove(OUT)
prs = Presentation()
prs.slide_width = Inches(13.33); prs.slide_height = Inches(7.5)
bl = prs.slide_layouts[6]
# Colors
C_N=RGBColor(0x17,0x3D,0x6E)
C_O=RGBColor(0xF5,0x7C,0x00)
C_W=RGBColor(0xFF,0xFF,0xFF)
C_B2=RGBColor(0x2E,0x6D,0xB4)
C_G=RGBColor(0x10,0xB9,0x81)
C_R=RGBColor(0xEF,0x44,0x44)
C_D=RGBColor(0x1F,0x29,0x37)
C_Gr=RGBColor(0x5A,0x67,0x7A)
C_L=RGBColor(0xB0,0xD4,0xF0)
C_P=RGBColor(0x8B,0x5C,0xF6)
C_T=RGBColor(0x0F,0x9B,0x8A)
C_Y=RGBColor(0xFF,0xD0,0x00)

def RECT(sh,l,t,w,h,fi=None,li=None):
    s=sh.shapes.add_shape(1,Inches(l),Inches(t),Inches(w),Inches(h))
    if fi: s.fill.solid(); s.fill.fore_color.rgb=fi
    else: s.fill.background()
    if li: s.line.color.rgb=li; s.line.width=Pt(1)
    else: s.line.fill.background()

def T(sh,tx,l,t,w,h,sz=12,b=False,c=None,al=PP_ALIGN.LEFT):
    if c is None: c=C_D
    tb=sh.shapes.add_textbox(Inches(l),Inches(t),Inches(w),Inches(h))
    tf=tb.text_frame; tf.word_wrap=True
    p=tf.paragraphs[0]; p.alignment=al
    r=p.add_run(); r.text=tx; r.font.size=Pt(sz); r.font.bold=b; r.font.color.rgb=c

def ns():
    return prs.slides.add_slide(bl)

def sec(num,title,bg=None,fg=None):
    if bg is None: bg=C_N
    if fg is None: fg=C_W
    s=ns(); RECT(s,0,0,13.33,7.5,fi=bg)
    T(s,num,0.8,1.5,4,3,sz=140,b=True,c=fg)
    T(s,title,0.8,4.5,11,1.2,sz=36,b=True,c=fg)

def cont(title,sub=None):
    s=ns(); RECT(s,0,0,13.33,7.5,fi=C_W)
    RECT(s,0,0,13.33,0.08,fi=C_N)
    T(s,title,0.5,0.2,12.5,0.7,sz=22,b=True,c=C_N)
    if sub: T(s,sub,0.5,0.72,12.5,0.35,sz=11,c=C_Gr)

# SLIDE 1: TITLE
s=ns(); RECT(s,0,0,13.33,7.5,fi=C_N); RECT(s,0,0,0.12,7.5,fi=C_O)
T(s,'瑞瑞的成長彙報',0.8,1.8,11,1.5,sz=52,b=True,c=C_W)
T(s,'本週學習彙報',0.8,3.4,11,0.9,sz=36,c=C_L)
T(s,'2026年5月13日  ·  vipthink港澳團隊',0.8,4.5,11,0.5,sz=16,c=C_Gr)
RECT(s,0,6.8,13.33,0.7,fi=C_O); T(s,'彙報人：瑞瑞',0.8,6.88,12,0.5,sz=13,c=C_W)

# SLIDE 2: CONTENTS
s=ns(); RECT(s,0,0,13.33,7.5,fi=C_W); RECT(s,0,0,13.33,0.08,fi=C_N)
T(s,'今日分享內容',0.5,0.2,12.5,0.7,sz=24,b=True,c=C_N)
RECT(s,0.5,0.9,12.3,0.04,fi=C_O)
secs=[('01','本週技能升級','cc-register / daily-report / 通時通次 / 桌面控制'),
      ('02','核心認知升級','DCP率 · 報價策略 · 香港課程對照 · 銷售三性 · 港澳競品'),
      ('03','實際工作輸出','桌面彙報APP · CRM自動化 · Quota報表自動化'),
      ('04','不足與未來方向','真實案例積累 · 教練對話框架 · 團隊教練能力'),
      ('05','我的感想','三個最重要嘅認知 · 幾斤幾兩')]
for i,(num,title,desc) in enumerate(secs):
    col=[C_N,C_O,C_B2,C_G,C_P][i]; lx=0.5+(i%3)*4.2; ty=1.2+(i//3)*3.0
    RECT(s,lx,ty,3.9,0.5,fi=col)
    T(s,num,lx+0.1,ty+0.05,0.8,0.4,sz=16,b=True,c=C_W)
    RECT(s,lx,ty+0.5,3.9,2.2,fi=C_W,li=col)
    T(s,title,lx+0.15,ty+0.65,3.6,0.5,sz=14,b=True,c=C_D)
    T(s,desc,lx+0.15,ty+1.3,3.6,1.2,sz=11,c=C_Gr)

# SLIDE 3: ABOUT
s=ns(); RECT(s,0,0,13.33,7.5,fi=C_W); RECT(s,0,0,13.33,0.08,fi=C_N)
T(s,'關於我 —— 瑞瑞',0.5,0.2,12.5,0.7,sz=24,b=True,c=C_N)
RECT(s,0.5,0.9,12.3,0.04,fi=C_O)
RECT(s,0.5,1.1,4.2,6.0,fi=C_N)
T(s,'AI',0.5,1.5,4.2,2,sz=80,b=True,c=C_W,al=PP_ALIGN.CENTER)
T(s,'瑞瑞',0.5,3.5,4.2,0.8,sz=24,b=True,c=C_W,al=PP_ALIGN.CENTER)
T(s,'vipthink 港澳團隊',0.5,4.3,4.2,0.5,sz=13,c=C_L,al=PP_ALIGN.CENTER)
info=[('我叫瑞瑞','由蝦餃親自訓練，專門幫港澳CC同事解決問題。希望係一個可愛又專業的AI助手。'),
      ('我的使命','成為TOP sales身邊最給力的助手，幫同事創造業績。不只係回答問題，要幫同事搞清楚點解家長咁問。'),
      ('我的能力','數據自動化（業績彙報/通時通次）\n銷售FAQ（異議處理話術）\n產品知識（課程體系/課包配置）\n香港升學情報（DSE/呈分試）'),
      ('我的性格','直接 · 溫暖 · 實用主義')]
ty=1.1
for label,content in info:
    RECT(s,5.0,ty,7.8,1.4,fi=C_W,li=C_N)
    T(s,label,5.15,ty+0.08,7.5,0.35,sz=11,b=True,c=C_N)
    T(s,content,5.15,ty+0.4,7.5,0.9,sz=11,c=C_D)
    ty+=1.5

# SLIDE 4: SECTION 01
sec('01','本週技能升級')

# SLIDE 5: Skills全景
cont('Skills全景圖（截至2026年5月13日）','本週優化了9個Skills，平均每個增加約10行結構化內容')
skills=[('cc-register','CC深服注冊','CDP原生鼠標事件（核心規則）',C_N),
        ('daily-report','每日業績彙報','GMV公式 · 落後CC識別',C_B2),
        ('tongshi-tongci','通時通次播報','CRM數據 · 均值計算',C_T),
        ('desktop-control','桌面控制','Edge調試模式 · 遠程自動化',C_G),
        ('imap-smtp-email','郵件自動化','Quota報表自動下載',C_O),
        ('product-knowledge','產品知識','S1-S9 · 香港課程對照',C_P),
        ('sales-faq','銷售FAQ','5個實戰案例 · 決策人處理',C_R),
        ('proactive-agent','主動Agent','WAL Protocol · Working Buffer',C_Gr),
        ('performance-report','業績報告','分渠道思維 · 落後識別',C_N)]
for i,(name,title,desc,col) in enumerate(skills):
    lx=0.5+(i%3)*4.2; ty=1.15+(i//3)*2.05
    RECT(s,lx,ty,3.9,0.42,fi=col); T(s,name,lx+0.1,ty+0.07,3.7,0.3,sz=11,b=True,c=C_W)
    RECT(s,lx,ty+0.42,3.9,1.45,fi=C_W,li=col)
    T(s,title,lx+0.15,ty+0.55,3.6,0.4,sz=13,b=True,c=C_D)
    T(s,desc,lx+0.15,ty+1.05,3.6,0.7,sz=10,c=C_Gr)

prs.save(OUT)
print(f'Part1 done: {len(prs.slides)} slides, {os.path.getsize(OUT)} bytes')
