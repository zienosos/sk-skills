#!/usr/bin/env python3
# Full rebuild with in.pptx visual style
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import sys, os
sys.stdout.reconfigure(encoding='utf-8')
OUT = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度工作彙報_美化版.pptx'
if os.path.exists(OUT): os.remove(OUT)

prs = Presentation()
prs.slide_width = Inches(13.33)
prs.slide_height = Inches(7.5)
bl = prs.slide_layouts[6]

# Color palette (from in.pptx)
NAVY  = RGBColor(0x17,0x3D,0x6E)
ORANGE= RGBColor(0xF5,0x7C,0x00)
WHITE = RGBColor(0xFF,0xFF,0xFF)
BLUE  = RGBColor(0x2E,0x6D,0xB4)
GREEN = RGBColor(0x10,0xB9,0x81)
RED   = RGBColor(0xEF,0x44,0x44)
DARK  = RGBColor(0x1F,0x29,0x37)
GREY  = RGBColor(0x5A,0x67,0x7A)
PURP  = RGBColor(0x8B,0x5C,0xF6)
TEAL  = RGBColor(0x0F,0x9B,0x8A)
YELLOW= RGBColor(0xFF,0xD0,0x00)
LBLUE = RGBColor(0xE8,0xF4,0xFF)
LGREY = RGBColor(0xF8,0xF8,0xF8)

def add_slide(prs, layout=None):
    layout = layout or bl
    prs.slides.add_slide(layout)
    return prs.slides[-1]

def rect(slide, l, t, w, h, fill=None, line=None, lw=Pt(1)):
    s = slide.shapes.add_shape(1, Inches(l), Inches(t), Inches(w), Inches(h))
    if fill:
        s.fill.solid(); s.fill.fore_color.rgb = fill
    else:
        s.fill.background()
    if line:
        s.line.color.rgb = line; s.line.width = lw
    else:
        s.line.fill.background()
    return s

def txt(slide, text, l, t, w, h, size=12, bold=False, color=None,
        align=PP_ALIGN.LEFT, wrap=True, font='Microsoft YaHei'):
    if color is None: color = DARK
    tb = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = wrap
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = text
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = color
    r.font.name = font
    return tb

def header(slide, title, subtitle=None):
    """Standard slide header: navy top bar + title"""
    rect(slide, 0, 0, 13.33, 7.5, WHITE)          # white bg
    rect(slide, 0, 0, 13.33, 0.9, NAVY)             # navy header
    rect(slide, 0, 0.9, 13.33, 0.06, ORANGE)        # orange accent line
    txt(slide, title, 0.4, 0.15, 12.5, 0.6, 22, True, WHITE)
    if subtitle:
        txt(slide, subtitle, 0.4, 0.72, 12.5, 0.28, 10, False, GREY)

def section_slide(num, title, subtitle=None, bg=NAVY):
    """Section divider slide"""
    s = add_slide(prs)
    rect(s, 0, 0, 13.33, 7.5, bg)
    # Left accent bar
    rect(s, 0, 0, 0.18, 7.5, ORANGE)
    # Big section number
    txt(s, num, 0.5, 0.8, 4, 4, 160, True, WHITE, align=PP_ALIGN.LEFT)
    # Title
    txt(s, title, 0.5, 4.2, 12, 1.5, 40, True, WHITE, align=PP_ALIGN.LEFT)
    if subtitle:
        txt(s, subtitle, 0.5, 5.7, 12, 0.5, 16, False,
            RGBColor(0xB0,0xD4,0xF0), align=PP_ALIGN.LEFT)
    return s

def card(slide, l, t, w, h, title, lines, title_color=NAVY, border_color=None, title_size=13):
    """Colored header card"""
    rect(slide, l, t, w, 0.42, title_color)
    txt(slide, title, l+0.12, t+0.06, w-0.2, 0.3, title_size, True, WHITE)
    rect(slide, l, t+0.42, w, h-0.42, WHITE, border_color or title_color)
    ty = t + 0.52
    for line in lines:
        if isinstance(line, tuple):
            lbl, val = line
            txt(slide, lbl, l+0.12, ty, 1.8, 0.32, 10, True, title_color)
            txt(slide, val, l+1.9, ty, w-2.0, 0.32, 10, False, DARK)
        else:
            txt(slide, line, l+0.12, ty, w-0.2, 0.32, 10, False, DARK)
        ty += 0.36
    return ty

def table_view(slide, headers, rows, l, t, col_widths, row_h=0.55, hdr_fill=NAVY):
    """Simple table with header row"""
    tx = l
    # Header
    for i,(h,w) in enumerate(zip(headers,col_widths)):
        rect(slide, tx, t, w, row_h, hdr_fill)
        txt(slide, h, tx+0.1, t+0.1, w-0.2, row_h-0.15, 11, True, WHITE)
        tx += w
    # Rows
    for ri, row in enumerate(rows):
        ty = t + row_h*(ri+1)
        bg = LBLUE if ri%2==0 else WHITE
        tx = l
        for ci,(cell,w) in enumerate(zip(row,col_widths)):
            rect(slide, tx, ty, w, row_h, bg, RGBColor(0xE0,0xE8,0xF0))
            clr = hdr_fill if ci==0 else DARK
            bld = (ci==0)
            txt(slide, str(cell), tx+0.1, ty+0.1, w-0.2, row_h-0.15, 10, bld, clr)
            tx += w

def two_col(slide, l, t, w, h, left_data, right_data, left_color=NAVY, right_color=ORANGE):
    """Two column layout with colored headers"""
    mw = w - 0.15
    lw = mw/2 - 0.07
    rw = mw/2 - 0.07
    # Left
    rect(slide, l, t, lw, 0.42, left_color)
    txt(slide, left_data[0], l+0.12, t+0.06, lw-0.2, 0.3, 13, True, WHITE)
    rect(slide, l, t+0.42, lw, h-0.42, WHITE, left_color)
    ty = t + 0.55
    for item in left_data[1]:
        txt(slide, item, l+0.12, ty, lw-0.2, 0.35, 11, False, DARK)
        ty += 0.4
    # Right
    rl = l + lw + 0.15
    rect(slide, rl, t, rw, 0.42, right_color)
    txt(slide, right_data[0], rl+0.12, t+0.06, rw-0.2, 0.3, 13, True, WHITE)
    rect(slide, rl, t+0.42, rw, h-0.42, WHITE, right_color)
    ty = t + 0.55
    for item in right_data[1]:
        txt(slide, item, rl+0.12, ty, rw-0.2, 0.35, 11, False, DARK)
        ty += 0.4

def bullet_block(slide, items, l, t, w, color=NAVY, start_y=None):
    """Bullet list with colored marker"""
    if start_y is None: start_y = t
    ty = start_y
    for item in items:
        # Colored bullet dot
        rect(slide, l, ty+0.08, 0.12, 0.12, color)
        txt(slide, item, l+0.22, ty, w-0.3, 0.35, 11, False, DARK)
        ty += 0.4
    return ty

# ================================================================
# BUILD 23 SLIDES
# ================================================================

# SLIDE 1: Title
s = add_slide(prs)
rect(s, 0, 0, 13.33, 7.5, NAVY)
rect(s, 0, 0, 0.15, 7.5, ORANGE)
txt(s, '瑞瑞月度工作彙報', 0.5, 1.5, 12, 1.8, 52, True, WHITE)
txt(s, '2026年5月13日', 0.5, 3.5, 12, 0.7, 22, False, RGBColor(0xB0,0xD4,0xF0))
txt(s, '彙報人：瑞瑞  |  vipthink港澳團隊', 0.5, 4.4, 12, 0.5, 15, False, GREY)
rect(s, 0.5, 5.2, 12.3, 0.04, ORANGE)
txt(s, '內部彙報材料', 0.5, 5.35, 12, 0.5, 13, False, GREY)

# SLIDE 2: Contents
s = add_slide(prs)
rect(s, 0, 0, 13.33, 7.5, WHITE)
rect(s, 0, 0, 13.33, 0.9, NAVY)
rect(s, 0, 0.9, 13.33, 0.06, ORANGE)
txt(s, '彙報大綱', 0.4, 0.15, 12.5, 0.6, 22, True, WHITE)
# 5 items in 2-column grid
items = [
    ('01','學習體系建設','產品知識 · 銷售方法論 · 香港升學情報 · 同行競品',NAVY,0.5,1.1),
    ('02','工具開發成果','桌面彙報APP · CRM自動化 · Quota報表自動化的',ORANGE,6.83,1.1),
    ('03','Skills優化升級','9個Skills結構化完善 · 3個新Skill成功安裝',BLUE,0.5,3.6),
    ('04','團隊觀察與認知','同事工作風格 · 客戶問題診斷邏輯 · DCP率深度理解',PURP,6.83,3.6),
    ('05','不足反思與規劃','待深化領域 · 後續行動計劃',GREEN,0.5,6.1),
]
for num,title,desc,col,lx,ty in items:
    rect(s, lx, ty, 6.0, 0.5, col)
    txt(s, num, lx+0.12, ty+0.07, 0.8, 0.36, 15, True, WHITE)
    rect(s, lx, ty+0.5, 6.0, 1.45, WHITE, col)
    txt(s, title, lx+0.15, ty+0.58, 5.7, 0.36, 13, True, col)
    txt(s, desc, lx+0.15, ty+0.98, 5.7, 0.85, 10, False, GREY)

# SLIDE 3: About with Avatar
s = add_slide(prs)
rect(s, 0, 0, 13.33, 7.5, WHITE)
rect(s, 0, 0, 13.33, 0.9, NAVY)
rect(s, 0, 0.9, 13.33, 0.06, ORANGE)
txt(s, '關於瑞瑞', 0.4, 0.15, 12.5, 0.6, 22, True, WHITE)
# Left panel
rect(s, 0.5, 1.1, 4.3, 6.0, NAVY)
txt(s, 'AI', 0.5, 1.4, 4.3, 2.5, 90, True, WHITE, align=PP_ALIGN.CENTER)
txt(s, '瑞瑞', 0.5, 3.9, 4.3, 0.7, 26, True, WHITE, align=PP_ALIGN.CENTER)
txt(s, 'vipthink 港澳團隊', 0.5, 4.65, 4.3, 0.5, 12, False,
    RGBColor(0xB0,0xD4,0xF0), align=PP_ALIGN.CENTER)
# Avatar
avatar = r'C:\Users\wangzengzeng\Desktop\ruirui_avatar.jpg'
if os.path.exists(avatar):
    s.shapes.add_picture(avatar, Inches(1.0), Inches(1.8), Inches(3.0))
# Right info cards
info = [
    ('崗位職責','協助港澳CC團隊完成銷售數據分析、客戶問題診斷、銷售話術支持、工具自動化開發。',NAVY),
    ('核心能力','數據自動化（業績彙報/通時通次） · 銷售FAQ · 產品知識 · 香港升學情報',BLUE),
    ('工作定位','為前端CC提供後台支持，不替代CC直接成交，而是幫助CC更好地完成業績目標。',PURP),
    ('本月重點','工具自動化開發（桌面彙報APP、CRM自動化） + 銷售方法論學習（DCP率、報價策略）',GREEN),
]
ty = 1.1
for label, content, col in info:
    rect(s, 5.1, ty, 7.7, 0.4, col)
    txt(s, label, 5.25, ty+0.06, 7.4, 0.28, 11, True, WHITE)
    rect(s, 5.1, ty+0.4, 7.7, 1.05, WHITE, col)
    txt(s, content, 5.25, ty+0.48, 7.4, 0.9, 11, False, DARK)
    ty += 1.6

# SLIDE 4: Section 01
section_slide('01','學習體系建設')

# SLIDE 5: Learning Overview
s = add_slide(prs)
rect(s, 0, 0, 13.33, 7.5, WHITE)
rect(s, 0, 0, 13.33, 0.9, NAVY)
rect(s, 0, 0.9, 13.33, 0.06, ORANGE)
txt(s, '一、學習體系建設概覽', 0.4, 0.15, 12.5, 0.6, 22, True, WHITE)
txt(s, '截至2026年5月13日｜已完成6大知識模組系統學習', 0.4, 0.72, 12.5, 0.28, 10, False, GREY)
# 6 module cards
mods = [
    ('產品知識','S1-S9課包體系\n香港課程對照\nDSE升學路徑',NAVY),
    ('銷售方法論','DCP率核心邏輯\n分渠道分客戶報價\n銷售三性話術框架',ORANGE),
    ('香港升學情報','呈分試制度\n幼升小攻略\nBand1差異化切入',BLUE),
    ('同行競品分析','學而思\nMathConcept\n學林/智趣小博士',GREEN),
    ('CRM工具開發','CDP原生事件原理\n自動化流程設計\n調試端口配置',PURP),
    ('Skills優化體系','9個核心Skill完善\n3個新Skill安裝\n結構化文本輸出',TEAL),
]
for i,(m,t,col) in enumerate(mods):
    lx = 0.5 + (i%3)*4.27
    ty = 1.1 + (i//3)*3.1
    rect(s, lx, ty, 4.0, 0.5, col)
    txt(s, m, lx+0.15, ty+0.08, 3.7, 0.35, 13, True, WHITE)
    rect(s, lx, ty+0.5, 4.0, 2.45, WHITE, col)
    txt(s, t, lx+0.15, ty+0.62, 3.7, 2.2, 11, False, DARK)

# SLIDE 6: Product Knowledge + Price Table
s = add_slide(prs)
rect(s, 0, 0, 13.33, 7.5, WHITE)
rect(s, 0, 0, 13.33, 0.9, NAVY)
rect(s, 0, 0.9, 13.33, 0.06, ORANGE)
txt(s, '1.1 產品知識體系', 0.4, 0.15, 12.5, 0.6, 22, True, WHITE)
txt(s, 'S1-S9課程架構 × 港澳5月課包配置', 0.4, 0.72, 12.5, 0.28, 10, False, GREY)
# Course comparison table
hdr = [('香港年級',2.8),('對應豌豆',2.5),('香港學校內容',4.0),('豌豆領先點',3.5)]
tx = 0.5; ty = 1.1
for h,w in hdr:
    rect(s, tx, ty, w, 0.42, NAVY)
    txt(s, h, tx+0.1, ty+0.08, w-0.2, 0.28, 11, True, WHITE)
    tx += w
rows = [
    ('K1-K2','S1-S2','10以內數認知','更系統有推理維度'),
    ('K3','S2-S3','20以內數感','超前1年'),
    ('P1','S3-S4','10-100計算/破十法','超前1年'),
    ('P2','S5-S6','乘除法分數','超前有奧數'),
    ('P3+','S7-S9','備考呈分試/港澳盃','奧數面試備考'),
]
for ri,row in enumerate(rows):
    ty += 0.42; bg = LBLUE if ri%2==0 else WHITE
    tx = 0.5
    for ci,(cell,w) in enumerate(zip(row,[2.8,2.5,4.0,3.5])):
        rect(s, tx, ty, w, 0.52, bg, RGBColor(0xE0,0xE8,0xF0))
        clr = NAVY if ci==1 else DARK
        bld = (ci==1)
        txt(s, cell, tx+0.1, ty+0.1, w-0.2, 0.34, 10, bld, clr)
        tx += w
# Price table
ty = 4.4
rect(s, 0.5, ty, 12.3, 0.42, ORANGE)
txt(s, '港澳5月課包配置（2026年5月）', 0.65, ty+0.08, 12, 0.28, 12, True, WHITE)
pkgs = [
    ('直播-30課時','3,688元','普通30+贈2+打卡13=32課時','試學期4節課'),
    ('直播-48課時','5,888元','普通48+贈5+打卡25=53課時','有效9個月'),
    ('直播-80課時','8,688元','普通80+贈8+打卡41=88課時','有效12個月'),
    ('直播-138課時','13,888元','普通138+贈20+打卡77=158課時','有效16個月'),
]
ty += 0.42
for i,(name,price,detail,valid) in enumerate(pkgs):
    lx = 0.5 + i*3.15
    rect(s, lx, ty, 3.0, 0.42, NAVY)
    txt(s, name, lx+0.1, ty+0.08, 2.8, 0.28, 10, True, WHITE)
    rect(s, lx, ty+0.42, 3.0, 0.7, WHITE, NAVY)
    txt(s, price, lx+0.1, ty+0.48, 2.8, 0.28, 12, True, RED)
    txt(s, detail, lx+0.1, ty+0.78, 2.8, 0.3, 8, False, GREY)
    rect(s, lx, ty+1.12, 3.0, 0.4, LBLUE, RGBColor(0xE0,0xE8,0xF0))
    txt(s, valid, lx+0.1, ty+1.18, 2.8, 0.28, 9, False, DARK)

# SLIDE 7: DCP Rate
s = add_slide(prs)
rect(s, 0, 0, 13.33, 7.5, WHITE)
rect(s, 0, 0, 13.33, 0.9, NAVY)
rect(s, 0, 0.9, 13.33, 0.06, ORANGE)
txt(s, '1.2 銷售方法論：DCP率深度理解', 0.4, 0.15, 12.5, 0.6, 22, True, WHITE)
txt(s, '線上教育+電銷模式：客戶已坐在電腦前——此時未逼單=跟進失敗', 0.4, 0.72, 12.5, 0.28, 10, False, GREY)
# Wrong vs Right
rect(s, 0.5, 1.1, 5.8, 0.42, RED)
txt(s, '錯誤認知', 0.65, 1.17, 5.5, 0.28, 13, True, WHITE)
rect(s, 0.5, 1.52, 5.8, 1.2, WHITE, RED)
txt(s, '客戶說「考慮下」= 正常，慢慢跟進即可。', 0.65, 1.62, 5.5, 0.9, 12, False, DARK)
rect(s, 6.5, 1.1, 6.3, 0.42, GREEN)
txt(s, '正確認知', 6.65, 1.17, 6.0, 0.28, 13, True, WHITE)
rect(s, 6.5, 1.52, 6.3, 1.2, WHITE, GREEN)
txt(s, '客戶已坐在電腦前上完體驗課，此時未逼單 = CC的動作問題，不是客戶問題。', 6.65, 1.62, 6.0, 0.9, 12, False, DARK)
# Banner
rect(s, 0.5, 2.85, 12.3, 0.52, YELLOW, DARK)
txt(s, '問題分層：能力問題（是否知曉逼單方法）× 動作問題（課後10-15分鐘內是否有跟進動作）', 0.65, 2.92, 12, 0.38, 12, True, DARK)
# Cases
rect(s, 0.5, 3.5, 12.3, 0.38, NAVY)
txt(s, '本月實際應用案例', 0.65, 3.56, 12, 0.28, 12, True, WHITE)
cases = [
    '① 建立SOP機制（課後10分鐘必跟進）的認知基礎',
    '② 識別劉金雅GMV=0的根因（能力問題 vs 動作問題）的分析框架',
    '③ 余子龍TMK首撥間隔0.99h作為標杆參考',
]
ty = 4.0
for c in cases:
    rect(s, 0.5, ty, 0.1, 0.1, ORANGE)
    txt(s, c, 0.72, ty, 12, 0.38, 11, False, DARK)
    ty += 0.46
# Coach value
rect(s, 0.5, 5.55, 12.3, 1.5, LBLUE, BLUE)
txt(s, '教練價值', 0.65, 5.62, 12, 0.38, 12, True, BLUE)
txt(s, 'DCP=0%本質是SOP問題，而非家長問題。團隊教練介入點在於建立課後跟進動作的標准化流程。', 0.65, 6.05, 12, 0.9, 12, False, DARK)

# SLIDE 8: Pricing Strategy
s = add_slide(prs)
rect(s, 0, 0, 13.33, 7.5, WHITE)
rect(s, 0, 0, 13.33, 0.9, NAVY)
rect(s, 0, 0.9, 13.33, 0.06, ORANGE)
txt(s, '1.3 分渠道分客戶報價策略', 0.4, 0.15, 12.5, 0.6, 22, True, WHITE)
txt(s, '不是所有客戶適用同一套報價，需根據渠道來源與客戶類型差異化對待', 0.4, 0.72, 12.5, 0.28, 10, False, GREY)
# Channel strategy
rect(s, 0.5, 1.1, 6.0, 0.42, NAVY)
txt(s, '分渠道策略', 0.65, 1.17, 5.7, 0.28, 13, True, WHITE)
rect(s, 0.5, 1.52, 6.0, 2.2, WHITE, NAVY)
ch = [('主投+轉介紹','直接給大課包（13,888/8,688）'),
      ('輔投（聊感好）','只發大課包'),
      ('輔投（聊感一般）','三個方案都發'),
      ('港澳台（一週一次）','三方案全發')]
ty = 1.65; 
for name,detail in ch:
    rect(s, 0.5, ty, 0.1, 0.1, NAVY)
    txt(s, name+':', 0.7, ty, 1.9, 0.35, 10, True, NAVY)
    txt(s, detail, 2.65, ty, 3.7, 0.35, 10, False, DARK)
    ty += 0.5
# Customer strategy
rect(s, 6.7, 1.1, 6.1, 0.42, ORANGE)
txt(s, '分客戶策略', 6.85, 1.17, 5.7, 0.28, 13, True, WHITE)
rect(s, 6.7, 1.52, 6.1, 2.2, WHITE, ORANGE)
cl = [('A類（高意向）','直接推大課包'),
      ('B類（糾結價格）','兩方案對比側重性價比'),
      ('C類（一週一次）','三個方案全發')]
ty = 1.65
for name,detail in cl:
    rect(s, 6.7, ty, 0.1, 0.1, ORANGE)
    txt(s, name+':', 6.9, ty, 2.3, 0.35, 10, True, ORANGE)
    txt(s, detail, 9.2, ty, 3.4, 0.35, 10, False, DARK)
    ty += 0.55
# Principle banner
rect(s, 0.5, 3.85, 12.3, 0.5, YELLOW, DARK)
txt(s, '核心原則：報價前必須先鋪墊活動力度，讓家長理解「為什麼今天報名」的必要性。', 0.65, 3.92, 12, 0.36, 12, True, DARK)
# 3 properties
rect(s, 0.5, 4.5, 12.3, 0.38, PURP)
txt(s, '銷售三性話術框架', 0.65, 4.56, 12, 0.28, 12, True, WHITE)
props = [
    ('重要性','「Band 1一屆20幾人考上港大，Band 3可能冇一個」',NAVY),
    ('緊迫性','「K3面試圖形推理現在就要準備」',ORANGE),
    ('有效性','「50萬付費學員驗證效果，見到陌生題目唔會驚」',BLUE),
]
lx = 0.5
for name,desc,col in props:
    rect(s, lx, 5.0, 4.0, 0.38, col)
    txt(s, name, lx+0.15, 5.06, 3.7, 0.28, 12, True, WHITE)
    rect(s, lx, 5.38, 4.0, 1.2, WHITE, col)
    txt(s, desc, lx+0.15, 5.48, 3.7, 1.0, 11, False, DARK)
    lx += 4.15

prs.save(OUT)
print(f'Part 1 done: {len(prs.slides)} slides, {os.path.getsize(OUT):,} bytes')
