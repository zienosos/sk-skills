#!/usr/bin/env python3
# Full rebuild - beautified with page numbers + unified style
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import sys, os, shutil
sys.stdout.reconfigure(encoding='utf-8')
OUT = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度工作彙報_美化版.pptx'
TMP = r'C:\Users\wangzengzeng\Desktop\_美化_tmp.pptx'
if os.path.exists(TMP): os.remove(TMP)

prs = Presentation()
prs.slide_width = Inches(13.33)
prs.slide_height = Inches(7.5)
bl = prs.slide_layouts[6]

# Colors
NAVY=RGBColor(0x17,0x3D,0x6E); ORG=RGBColor(0xF5,0x7C,0x00)
WHT=RGBColor(0xFF,0xFF,0xFF); BLU=RGBColor(0x2E,0x6D,0xB4)
GRN=RGBColor(0x10,0xB9,0x81); RED=RGBColor(0xEF,0x44,0x44)
DK=RGBColor(0x1F,0x29,0x37); GRY=RGBColor(0x5A,0x67,0x7A)
PRP=RGBColor(0x8B,0x5C,0xF6); TEL=RGBColor(0x0F,0x9B,0x8A)
YLW=RGBColor(0xFF,0xD0,0x00); LBL=RGBColor(0xE8,0xF4,0xFF)
LGR=RGBColor(0xF0,0xF8,0xF8)

SLIDE_NUM = 0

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
    return tb

def page_num(sh, num):
    """Add page number bottom right"""
    T(sh, f'{num}', 12.9, 7.1, 0.4, 0.3, 9, False, GRY, al=PP_ALIGN.RIGHT)

def std_header(sh, title, sub=None, pg=1):
    """Standard slide header with nav bar + accent line"""
    R(sh, 0, 0, 13.33, 7.5, WHT)
    R(sh, 0, 0, 13.33, 0.95, NAVY)       # navy top bar
    R(sh, 0, 0.95, 13.33, 0.07, ORG)       # orange accent line
    T(sh, title, 0.4, 0.18, 12.5, 0.6, 22, True, WHT)
    if sub: T(sh, sub, 0.4, 0.72, 12.5, 0.3, 10, False, RGBColor(0xB0,0xD4,0xF0))
    page_num(sh, pg)

def sec_slide(num, title, sub=None, bg=NAVY):
    """Section divider with big number"""
    sh, n = new_slide()
    R(sh, 0, 0, 13.33, 7.5, bg)
    R(sh, 0, 0, 0.2, 7.5, ORG)              # left accent bar
    R(sh, 0.4, 0.8, 5, 5, RGBColor(0xFF,0xFF,0xFF) if False else bg)  # transparent area for number
    T(sh, num, 0.5, 0.6, 5, 5, 160, True, WHT, al=PP_ALIGN.LEFT)
    T(sh, title, 0.5, 4.4, 12, 1.5, 42, True, WHT, al=PP_ALIGN.LEFT)
    if sub: T(sh, sub, 0.5, 5.9, 12, 0.6, 16, False, RGBColor(0xB0,0xD4,0xF0), al=PP_ALIGN.LEFT)
    page_num(sh, n)

def bullet_list(sh, items, lx, ty, w, color=NAVY, spacing=0.42):
    """Colored bullet list"""
    for item in items:
        R(sh, lx, ty+0.1, 0.12, 0.12, color)
        T(sh, item, lx+0.22, ty, w-0.3, 0.38, 11, False, DK)
        ty += spacing
    return ty

def info_card(sh, lx, ty, w, title, lines, col=NAVY):
    """Header-colored info card"""
    R(sh, lx, ty, w, 0.42, col)
    T(sh, title, lx+0.15, ty+0.07, w-0.25, 0.3, 12, True, WHT)
    R(sh, lx, ty+0.42, w, 0.03, col)  # thin divider
    ty2 = ty + 0.52
    for line in lines:
        T(sh, line, lx+0.15, ty2, w-0.25, 0.35, 10, False, DK)
        ty2 += 0.36
    return ty2

def two_col_shapes(sh, lx, ty, w, h, lhdr, rhdr, litems, ritems, lcol, rcol):
    """Two column with colored headers"""
    mw = w - 0.1
    lw = mw/2 - 0.05
    rw = mw/2 - 0.05
    # Left
    R(sh, lx, ty, lw, 0.42, lcol)
    T(sh, lhdr, lx+0.15, ty+0.07, lw-0.25, 0.3, 12, True, WHT)
    R(sh, lx, ty+0.42, lw, h-0.42, WHT, lcol)
    ty2 = ty + 0.55
    for item in litems:
        T(sh, item, lx+0.15, ty2, lw-0.25, 0.38, 10, False, DK); ty2 += 0.42
    # Right
    rl = lx + lw + 0.1
    R(sh, rl, ty, rw, 0.42, rcol)
    T(sh, rhdr, rl+0.15, ty+0.07, rw-0.25, 0.3, 12, True, WHT)
    R(sh, rl, ty+0.42, rw, h-0.42, WHT, rcol)
    ty2 = ty + 0.55
    for item in ritems:
        T(sh, item, rl+0.15, ty2, rw-0.25, 0.38, 10, False, DK); ty2 += 0.42

# ==================================================================
# SLIDE 1: Title
# ==================================================================
sh, n = new_slide()
R(sh, 0, 0, 13.33, 7.5, NAVY)
R(sh, 0, 0, 0.18, 7.5, ORG)
T(sh, '瑞瑞月度工作彙報', 0.5, 1.4, 12, 1.8, 54, True, WHT)
R(sh, 0.5, 3.4, 10, 0.04, ORG)
T(sh, '2026年5月13日', 0.5, 3.6, 12, 0.6, 22, False, RGBColor(0xB0,0xD4,0xF0))
T(sh, '彙報人：瑞瑞  ·  vipthink港澳團隊', 0.5, 4.4, 12, 0.5, 15, False, GRY)
T(sh, '內部彙報材料', 0.5, 5.1, 12, 0.4, 12, False, GRY)
page_num(sh, n)

# ==================================================================
# SLIDE 2: Contents - CLEAN REDESIGN
# ==================================================================
sh, n = new_slide()
std_header(sh, '彙報大綱', '01-05 五大章節一覽', n)
# Row 1: 01 + 02
items_r1 = [
    ('01', '學習體系建設', '產品知識 · 銷售方法論 · 香港升學情報 · 同行競品', NAVY),
    ('02', '工具開發成果', '桌面彙報APP · CRM自動化 · Quota報表自動化的', ORG),
]
lx = 0.5; ty = 1.18
for num, title, desc, col in items_r1:
    R(sh, lx, ty, 6.0, 0.48, col)
    T(sh, num, lx+0.12, ty+0.08, 0.8, 0.32, 14, True, WHT)
    R(sh, lx, ty+0.48, 6.0, 1.55, WHT, col)
    T(sh, title, lx+0.18, ty+0.58, 5.7, 0.38, 13, True, col)
    T(sh, desc, lx+0.18, ty+1.0, 5.7, 0.9, 10, False, GRY)
    lx += 6.33
# Row 2: 03 + 04
lx = 0.5; ty = 3.38
items_r2 = [
    ('03', 'Skills優化升級', '9個Skills結構化完善 · 3個新Skill成功安裝', BLU),
    ('04', '團隊觀察與認知', '同事工作風格 · 客戶問題診斷邏輯 · DCP率深度理解', PRP),
]
for num, title, desc, col in items_r2:
    R(sh, lx, ty, 6.0, 0.48, col)
    T(sh, num, lx+0.12, ty+0.08, 0.8, 0.32, 14, True, WHT)
    R(sh, lx, ty+0.48, 6.0, 1.55, WHT, col)
    T(sh, title, lx+0.18, ty+0.58, 5.7, 0.38, 13, True, col)
    T(sh, desc, lx+0.18, ty+1.0, 5.7, 0.9, 10, False, GRY)
    lx += 6.33
# Row 3: 05 (full width centered)
R(sh, 0.5, 5.6, 12.3, 0.48, GRN)
T(sh, '05', 0.62, 5.68, 0.8, 0.32, 14, True, WHT)
R(sh, 0.5, 6.08, 12.3, 0.85, WHT, GRN)
T(sh, '不足反思與規劃', 0.65, 6.15, 12.0, 0.38, 13, True, GRN)
T(sh, '待深化領域 · 後續行動計劃', 0.65, 6.55, 12.0, 0.35, 10, False, GRY)

# ==================================================================
# SLIDE 3: About + Avatar
# ==================================================================
sh, n = new_slide()
std_header(sh, '關於瑞瑞', None, n)
# Left navy panel
R(sh, 0.5, 1.1, 4.2, 6.0, NAVY)
T(sh, 'AI', 0.5, 1.3, 4.2, 2.5, 90, True, WHT, al=PP_ALIGN.CENTER)
T(sh, '瑞瑞', 0.5, 3.8, 4.2, 0.7, 26, True, WHT, al=PP_ALIGN.CENTER)
T(sh, 'vipthink 港澳團隊', 0.5, 4.55, 4.2, 0.5, 12, False, RGBColor(0xB0,0xD4,0xF0), al=PP_ALIGN.CENTER)
# Avatar
avatar = r'C:\Users\wangzengzeng\Desktop\ruirui_avatar.jpg'
if os.path.exists(avatar):
    sh.shapes.add_picture(avatar, Inches(0.9), Inches(1.6), Inches(3.0))
# Right info cards
info = [
    ('崗位職責','協助港澳CC團隊完成銷售數據分析、客戶問題診斷、銷售話術支持、工具自動化開發。',NAVY),
    ('核心能力','數據自動化（業績彙報/通時通次） · 銷售FAQ · 產品知識 · 香港升學情報',BLU),
    ('工作定位','為前端CC提供後台支持，不替代CC直接成交，而是幫助CC更好地完成業績目標。',PRP),
    ('本月重點','工具自動化開發（桌面彙報APP、CRM自動化） + 銷售方法論學習',GRN),
]
ty = 1.1
for label, content, col in info:
    R(sh, 5.0, ty, 7.8, 0.42, col)
    T(sh, label, 5.15, ty+0.07, 7.5, 0.3, 11, True, WHT)
    R(sh, 5.0, ty+0.42, 7.8, 1.0, WHT, col)
    T(sh, content, 5.15, ty+0.52, 7.5, 0.85, 11, False, DK)
    ty += 1.55

# ==================================================================
# SLIDE 4: Section 01
# ==================================================================
sec_slide('01', '學習體系建設', '產品知識 · 銷售方法論 · 香港升學情報 · 同行競品 · CRM開發 · Skills體系')

# ==================================================================
# SLIDE 5: Learning Overview
# ==================================================================
sh, n = new_slide()
std_header(sh, '一、學習體系建設概覽', '截至2026年5月13日｜已完成6大知識模組', n)
# Decorative left bar
R(sh, 0.4, 1.15, 0.08, 5.8, ORG)
mods = [
    ('產品知識','S1-S9 · 香港課程對照\nDSE升學路徑',NAVY),
    ('銷售方法論','DCP率核心邏輯\n分渠道分客戶報價',ORG),
    ('香港升學情報','呈分試制度\nBand1差異化切入',BLU),
    ('同行競品','學而思 · MathConcept\n學林 · 智趣小博士',GRN),
    ('CRM開發','CDP原理 · 自動化流程\n調試端口配置',PRP),
    ('Skills體系','9個核心Skill完善\n3個新Skill安裝',TEL),
]
lx = 0.55
for i,(m,d,col) in enumerate(mods):
    col_lx = lx + (i%3)*4.27
    row_ty = 1.15 + (i//3)*2.9
    R(sh, col_lx, row_ty, 4.0, 0.45, col)
    T(sh, m, col_lx+0.15, row_ty+0.08, 3.7, 0.32, 13, True, WHT)
    R(sh, col_lx, row_ty+0.45, 4.0, 2.3, WHT, col)
    T(sh, d, col_lx+0.15, row_ty+0.6, 3.7, 2.0, 11, False, DK)

# ==================================================================
# SLIDE 6: Product + Price Table
# ==================================================================
sh, n = new_slide()
std_header(sh, '1.1 產品知識體系', 'S1-S9課程架構 × 港澳5月課包配置', n)
# Course table
hdr = [('香港年級',2.8),('對應豌豆',2.5),('香港學校內容',4.0),('豌豆領先點',3.5)]
tx = 0.5; ty = 1.12
for h,w in hdr:
    R(sh, tx, ty, w, 0.42, NAVY); T(sh, h, tx+0.12, ty+0.08, w-0.2, 0.28, 11, True, WHT); tx+=w
rows = [
    ('K1-K2','S1-S2','10以內數認知','更系統有推理維度'),
    ('K3','S2-S3','20以內數感','超前1年'),
    ('P1','S3-S4','10-100計算/破十法','超前1年'),
    ('P2','S5-S6','乘除法分數','超前有奧數維度'),
    ('P3+','S7-S9','備考呈分試/港澳盃','奧數面試備考'),
]
for ri,row in enumerate(rows):
    ty+=0.42; bg=LBL if ri%2==0 else WHT
    tx=0.5
    for ci,(cell,w) in enumerate(zip(row,[2.8,2.5,4.0,3.5])):
        R(sh, tx, ty, w, 0.52, bg, RGBColor(0xE0,0xE8,0xF0))
        clr=NAVY if ci==1 else DK; bld=(ci==1)
        T(sh, cell, tx+0.12, ty+0.1, w-0.2, 0.34, 10, bld, clr); tx+=w
# Price table
ty=4.28
R(sh, 0.5, ty, 12.3, 0.42, ORG); T(sh, '港澳5月課包配置（2026年5月）', 0.65, ty+0.08, 12, 0.28, 12, True, WHT)
pkgs=[('直播-30課時','3,688元','普通30+贈2+打卡13=32課時','試學期4節'),
      ('直播-48課時','5,888元','普通48+贈5+打卡25=53課時','有效9個月'),
      ('直播-80課時','8,688元','普通80+贈8+打卡41=88課時','有效12個月'),
      ('直播-138課時','13,888元','普通138+贈20+打卡77=158課時','有效16個月')]
ty+=0.42
for i,(name,price,detail,valid) in enumerate(pkgs):
    lx=0.5+i*3.15
    R(sh, lx, ty, 3.0, 0.42, NAVY); T(sh, name, lx+0.1, ty+0.08, 2.8, 0.28, 10, True, WHT)
    R(sh, lx, ty+0.42, 3.0, 0.65, WHT, NAVY)
    T(sh, price, lx+0.1, ty+0.5, 2.8, 0.28, 13, True, RED)
    T(sh, detail, lx+0.1, ty+0.78, 2.8, 0.28, 8, False, GRY)
    R(sh, lx, ty+1.07, 3.0, 0.38, LBL, RGBColor(0xE0,0xE8,0xF0))
    T(sh, valid, lx+0.1, ty+1.13, 2.8, 0.28, 9, False, DK)

prs.save(TMP)
print(f'S1 done: {SLIDE_NUM} slides')
