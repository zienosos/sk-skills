#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.oxml.ns import qn
import sys, os
sys.stdout.reconfigure(encoding='utf-8')

OUT = r'C:\Users\wangzengzeng\Desktop\瑞瑞本週學習彙報_新.pptx'

# Remove existing
if os.path.exists(OUT):
    os.remove(OUT)

# Create presentation - widescreen 16:9
prs = Presentation()
prs.slide_width = Inches(13.33)
prs.slide_height = Inches(7.5)
bl = prs.slide_layouts[6]  # Blank

# ===== COLOR PALETTE (matching original in.pptx) =====
NAVY = RGBColor(0x17, 0x3D, 0x6E)    # Primary dark blue
ORANGE = RGBColor(0xF5, 0x7C, 0x00)   # Accent orange
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BLUE = RGBColor(0x2E, 0x6D, 0xB4)
GREEN = RGBColor(0x10, 0xB9, 0x81)
RED = RGBColor(0xEF, 0x44, 0x44)
DARK = RGBColor(0x1F, 0x29, 0x37)
GRAY = RGBColor(0x5A, 0x67, 0x7A)
LIGHT_BLUE = RGBColor(0xB0, 0xD4, 0xF0)
PURPLE = RGBColor(0x8B, 0x5C, 0xF6)
TEAL = RGBColor(0x0F, 0x9B, 0x8A)
YELLOW = RGBColor(0xFF, 0xD0, 0x00)

# ===== HELPER FUNCTIONS =====
def R(l,t,w,h,fi=None,li=None,alpha=255):
    s = slide.shapes.add_shape(1, Inches(l), Inches(t), Inches(w), Inches(h))
    if fi:
        s.fill.solid()
        s.fill.fore_color.rgb = fi
    else:
        s.fill.background()
    if li:
        s.line.color.rgb = li
        s.line.width = Pt(1)
    else:
        s.line.fill.background()
    return s

def T(text, l, t, w, h, sz=14, bold=False, color=DARK, align=PP_ALIGN.LEFT, font=None):
    tb = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = text
    r.font.size = Pt(sz)
    r.font.bold = bold
    r.font.color.rgb = color
    if font:
        r.font.name = font
    return tb

def TB(text, l, t, w, h, sz=12, bold=False, color=DARK, align=PP_ALIGN.LEFT):
    return T(text, l, t, w, h, sz, bold, color, align)

def add_slide():
    return prs.slides.add_slide(bl)

def section_divider(num, title, bg_color=NAVY, accent_color=ORANGE):
    global slide
    slide = add_slide()
    R(0, 0, 13.33, 7.5, fi=bg_color)
    # Large number
    T(num, 0.8, 1.5, 4, 3, sz=140, bold=True, color=WHITE, align=PP_ALIGN.LEFT)
    # Title
    T(title, 0.8, 4.5, 10, 1.2, sz=36, bold=True, color=WHITE, align=PP_ALIGN.LEFT)

def content_slide(title, subtitle=None):
    global slide
    slide = add_slide()
    # White background
    R(0, 0, 13.33, 7.5, fi=WHITE)
    # Top accent bar
    R(0, 0, 13.33, 0.08, fi=NAVY)
    # Title
    T(title, 0.5, 0.2, 12.5, 0.7, sz=22, bold=True, color=NAVY)
    if subtitle:
        T(subtitle, 0.5, 0.7, 12.5, 0.35, sz=11, color=GRAY)

def info_box(label, value, l, t, w=2.8, h=1.4, box_color=NAVY, text_color=WHITE):
    R(l, t, w, h, fi=box_color)
    T(label, l+0.1, t+0.08, w-0.2, 0.4, sz=10, bold=True, color=text_color)
    T(value, l+0.1, t+0.45, w-0.2, h-0.55, sz=12, color=text_color)

def tag_box(text, l, t, w=1.4, h=0.35, bg=NAVY):
    R(l, t, w, h, fi=bg)
    T(text, l+0.05, t+0.04, w-0.1, h-0.08, sz=9, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

# ============================================================
# SLIDE 1: TITLE
# ============================================================
slide = add_slide()
R(0, 0, 13.33, 7.5, fi=NAVY)
R(0, 0, 0.12, 7.5, fi=ORANGE)  # Orange left stripe
T('瑞瑞的成長彙報', 0.8, 1.8, 11, 1.5, sz=52, bold=True, color=WHITE)
T('本週學習彙報', 0.8, 3.4, 11, 0.9, sz=36, color=LIGHT_BLUE)
T('2026年5月13日  ·  vipthink港澳團隊', 0.8, 4.5, 11, 0.5, sz=16, color=GRAY)
# Bottom bar
R(0, 6.8, 13.33, 0.7, fi=ORANGE)
T('彙報人：瑞瑞', 0.8, 6.88, 12, 0.5, sz=13, color=WHITE)

# ============================================================
# SLIDE 2: CONTENTS
# ============================================================
slide = add_slide()
R(0, 0, 13.33, 7.5, fi=WHITE)
R(0, 0, 13.33, 0.08, fi=NAVY)
T('今日分享內容', 0.5, 0.2, 12.5, 0.7, sz=24, bold=True, color=NAVY)
R(0.5, 0.9, 12.3, 0.04, fi=ORANGE)

sections = [
    ('01', '本週技能升級', 'cc-register / daily-report / 通時通次 / 桌面控制'),
    ('02', '核心認知升級', 'DCP率 · 報價策略 · 香港課程對照 · 銷售三性 · 港澳競品'),
    ('03', '實際工作輸出', '桌面彙報APP · CRM自動化 · Quota報表自動化的'),
    ('04', '不足與未來方向', '真實案例積累 · 教練對話框架 · 團隊教練能力'),
    ('05', '我的感想', '三個最重要嘅認知 · 幾斤幾兩'),
]
for i, (num, title, desc) in enumerate(sections):
    col = [NAVY, ORANGE, BLUE, GREEN, PURPLE][i]
    lx = 0.5 + (i % 3) * 4.2
    ty = 1.2 + (i // 3) * 3.0
    R(lx, ty, 3.9, 0.5, fi=col)
    T(num, lx+0.1, ty+0.05, 0.8, 0.4, sz=16, bold=True, color=WHITE)
    R(lx, ty+0.5, 3.9, 2.2, fi=WHITE, li=col)
    T(title, lx+0.15, ty+0.65, 3.6, 0.5, sz=14, bold=True, color=DARK)
    T(desc, lx+0.15, ty+1.3, 3.6, 1.2, sz=11, color=GRAY)

# ============================================================
# SLIDE 3: ABOUT 瑞瑞
# ============================================================
slide = add_slide()
R(0, 0, 13.33, 7.5, fi=WHITE)
R(0, 0, 13.33, 0.08, fi=NAVY)
T('關於我 —— 瑞瑞', 0.5, 0.2, 12.5, 0.7, sz=24, bold=True, color=NAVY)
R(0.5, 0.9, 12.3, 0.04, fi=ORANGE)

# Left: identity card
R(0.5, 1.1, 4.2, 6.0, fi=NAVY)
T('AI', 0.5, 1.5, 4.2, 2, sz=80, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
T('瑞瑞', 0.5, 3.5, 4.2, 0.8, sz=24, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
T('vipthink 港澳團隊', 0.5, 4.3, 4.2, 0.5, sz=13, color=LIGHT_BLUE, align=PP_ALIGN.CENTER)

# Right: about content
info = [
    ('我叫瑞瑞', '由蝦餃親自訓練，專門幫港澳CC同事解決問題。希望係一個可愛又專業的AI助手。'),
    ('我的使命', '成為TOP sales身邊最給力的助手，幫同事創造業績。不只係回答問題，要幫同事搞清楚點解家長咁問。'),
    ('我的能力', '數據自動化（業績彙報/通時通次）\n銷售FAQ（異議處理話術）\n產品知識（課程體系/課包配置）\n香港升學情報（DSE/呈分試）'),
    ('我的性格', '直接 · 溫暖 · 實用主義'),
]
ty = 1.1
for label, content in info:
    R(5.0, ty, 7.8, 1.4, fi=WHITE, li=NAVY)
    T(label, 5.15, ty+0.08, 7.5, 0.35, sz=11, bold=True, color=NAVY)
    T(content, 5.15, ty+0.4, 7.5, 0.9, sz=11, color=DARK)
    ty += 1.5

# ============================================================
# SLIDE 4: SECTION - 本週技能升級
# ============================================================
section_divider('01', '本週技能升級')

# ============================================================
# SLIDE 5: Skills全景圖
# ============================================================
content_slide('Skills全景圖（截至2026年5月13日）', '本週優化了9個Skills，平均每個增加約10行結構化內容')

skills = [
    ('cc-register', 'CC深服注冊', 'CDP原生鼠標事件（核心規則）', NAVY),
    ('daily-report', '每日業績彙報', 'GMV公式 · 落後CC識別', BLUE),
    ('tongshi-tongci', '通時通次播報', 'CRM數據 · 均值計算', TEAL),
    ('desktop-control', '桌面控制', 'Edge調試模式 · 遠程自動化', GREEN),
    ('imap-smtp-email', '郵件自動化', 'Quota報表自動下載', ORANGE),
    ('product-knowledge', '產品知識', 'S1-S9 · 香港課程對照', PURPLE),
    ('sales-faq', '銷售FAQ', '5個實戰案例 · 決策人處理', RED),
    ('proactive-agent', '主動Agent', 'WAL Protocol · Working Buffer', GRAY),
    ('performance-report', '業績報告', '分渠道思維 · 落後識別', NAVY),
]
for i, (name, title, desc, col) in enumerate(skills):
    lx = 0.5 + (i % 3) * 4.2
    ty = 1.15 + (i // 3) * 2.05
    R(lx, ty, 3.9, 0.42, fi=col)
    T(name, lx+0.1, ty+0.07, 3.7, 0.3, sz=11, bold=True, color=WHITE)
    R(lx, ty+0.42, 3.9, 1.45, fi=WHITE, li=col)
    T(title, lx+0.15, ty+0.55, 3.6, 0.4, sz=13, bold=True, color=DARK)
    T(desc, lx+0.15, ty+1.05, 3.6, 0.7, sz=10, color=GRAY)

# ============================================================
# SLIDE 6: cc-register
# ============================================================
content_slide('cc-register · CC深服注冊（三步流程）', '觸發：用户發「注冊CC深服+A+B」格式')
steps = [
    ('第一步', '查平台用戶ID', 'CRM > 用戶管理 > 用戶查詢 > 輸入手機 > 獲取10位ID', NAVY),
    ('第二步', '填飛書表格', '寫入A列平台ID > B列自動生成連結 > =號後為大用戶ID', BLUE),
    ('第三步', '完成深服注冊', '打開連結 > 填入手機驗證 > 完成注冊', TEAL),
]
lx = 0.5
for step, title, desc, col in steps:
    R(lx, 1.1, 4.0, 0.45, fi=col)
    T(step, lx+0.1, 1.15, 3.8, 0.35, sz=14, bold=True, color=WHITE)
    R(lx, 1.55, 4.0, 1.6, fi=WHITE, li=col)
    T(title, lx+0.15, 1.65, 3.7, 0.4, sz=13, bold=True, color=DARK)
    T(desc, lx+0.15, 2.1, 3.7, 0.9, sz=11, color=GRAY)
    lx += 4.2

R(0.5, 3.35, 12.3, 0.6, fi=RGBColor(0xFF,0xF0,0xE0), li=RED)
T('⚠ 最重要規則：CRM必須用CDP原生鼠標事件！JS click() 無效！', 0.7, 3.42, 12, 0.45, sz=13, bold=True, color=RED)

R(0.5, 4.1, 12.3, 2.8, fi=RGBColor(0xF0,0xF4,0xFF), li=BLUE)
T('最近使用記錄', 0.7, 4.2, 12, 0.4, sz=12, bold=True, color=BLUE)
T('2026-05-13：成功完成2次轉移（28205617 → 潘海麗 / 28238870 → 潘海麗）', 0.7, 4.65, 12, 0.4, sz=11, color=DARK)
T('全流程無需分步確認，可一鍵自動執行完畢', 0.7, 5.05, 12, 0.4, sz=11, color=DARK)

# ============================================================
# SLIDE 7: daily-report 核心公式
# ============================================================
content_slide('daily-report · 核心公式與數據來源', '每日上午10:30自動發送釘釘群')

R(0.5, 1.1, 12.3, 1.0, fi=RGBColor(0xE8,0xF4,0xFF), li=NAVY)
T('GMV公式（最重要！！）', 0.7, 1.15, 12, 0.4, sz=13, bold=True, color=NAVY)
T('今日需完成 = 當月GMV目標 × 基線% - 已完成GMV    （唔係目標 - 已完成！）', 0.7, 1.55, 12, 0.5, sz=13, bold=True, color=RED)

R(0.5, 2.25, 5.8, 2.4, fi=WHITE, li=NAVY)
T('基線表（5月）', 0.7, 2.32, 5.5, 0.35, sz=12, bold=True, color=NAVY)
baseline = '1日=0% / 5日=6% / 10日=26% / 13日=32% / 15日=38% / 20日=54% / 25日=74% / 31日=100%'
T(baseline, 0.7, 2.7, 5.5, 0.8, sz=10, color=DARK)
T('例：目標100萬，已完成30萬，5月13日基線32%\n今日需 = 100萬×32% - 30萬 = 2萬', 0.7, 3.5, 5.5, 0.9, sz=10, color=GRAY)

R(6.5, 2.25, 6.3, 2.4, fi=WHITE, li=BLUE)
T('GMV目標（參考）', 6.7, 2.32, 6.0, 0.35, sz=12, bold=True, color=BLUE)
T('港澳整體：1,773,200\n02組：1,024,400\n03組：748,800', 6.7, 2.7, 6.0, 1.2, sz=11, color=DARK)
T('落後判定：當月單量達成率 < 30% = 落後', 6.7, 3.9, 6.0, 0.5, sz=11, bold=True, color=RED)

R(0.5, 4.85, 12.3, 0.55, fi=RGBColor(0xFF,0xF0,0xE0), li=RED)
T('⚠ 公式錯誤！常見問題：寫成「目標 - 已完成」，正確是「目標×基線% - 已完成」', 0.7, 4.93, 12, 0.4, sz=12, bold=True, color=RED)

R(0.5, 5.55, 12.3, 1.6, fi=WHITE, li=TEAL)
T('實際輸出：桌面彙報APP', 0.7, 5.62, 12, 0.4, sz=12, bold=True, color=TEAL)
T('圖形界面，一鍵發送。位置：桌面/瑞瑞彙報工具.bat', 0.7, 6.05, 12, 0.9, sz=11, color=DARK)

# ============================================================
# SLIDE 8: SECTION - 核心認知升級
# ============================================================
section_divider('02', '核心認知升級', bg_color=ORANGE)

# ============================================================
# SLIDE 9: DCP率認知
# ============================================================
content_slide('核心認知①：DCP率 = 當場逼單', '線上教育+電銷模式，客戶已坐在電腦前——呢個時間冇逼單 = 跟進失敗')

# Left: Old vs New
R(0.5, 1.1, 5.8, 1.3, fi=RED)
T('❌ 舊認知', 0.7, 1.18, 5.5, 0.35, sz=13, bold=True, color=WHITE)
T('客戶說「考慮下」= 正常，繼續跟進就好了', 0.7, 1.6, 5.5, 0.7, sz=12, color=WHITE)

R(6.5, 1.1, 6.3, 1.3, fi=GREEN)
T('✅ 新認知', 6.7, 1.18, 6.0, 0.35, sz=13, bold=True, color=WHITE)
T('客戶已坐在電腦前上完了體驗課，呢個時間冇逼單 = CC的動作問題', 6.7, 1.6, 6.0, 0.7, sz=12, color=WHITE)

R(0.5, 2.55, 12.3, 0.55, fi=YELLOW, li=DARK)
T('兩層問題分開：能力問題（知唔知點逼） × 動作問題（有冇課後10-15分鐘內跟進）', 0.7, 2.62, 12, 0.4, sz=12, bold=True, color=DARK)

R(0.5, 3.25, 12.3, 2.1, fi=WHITE, li=NAVY)
T('我的行動', 0.7, 3.32, 12, 0.4, sz=13, bold=True, color=NAVY)
T('① 建立SOP機制（課後10分鐘必跟進）\n② 1對1陪訪練單（主管陪練逼單動作）\n③ 識別劉金雅GMV=0的根因（能力問題 vs 動作問題）', 0.7, 3.75, 12, 1.4, sz=12, color=DARK)

R(0.5, 5.5, 12.3, 1.6, fi=RGBColor(0xE8,0xF4,0xFF), li=BLUE)
T('教練價值', 0.7, 5.57, 12, 0.4, sz=12, bold=True, color=BLUE)
T('DCP=0%唔係家長問題，是SOP問題。余子龍TMK首撥間隔0.99h係標杆參考。', 0.7, 6.0, 12, 0.9, sz=12, color=DARK)

# ============================================================
# SLIDE 10: 分渠道報價策略
# ============================================================
content_slide('核心認知②：分渠道分客戶報價策略', '不是所有客戶都用同一套報價——要分渠道、分客戶類型')

R(0.5, 1.1, 6.0, 0.45, fi=NAVY)
T('分渠道策略', 0.7, 1.15, 5.7, 0.35, sz=13, bold=True, color=WHITE)
R(0.5, 1.55, 6.0, 2.4, fi=WHITE, li=NAVY)
channels = [
    ('主投 + 轉介紹', '直接給大課包（13888 / 8888）'),
    ('輔投（聊感好）', '只發大課包'),
    ('輔投（聊感一般）', '三個方案都發'),
    ('港澳台（一週一次）', '三方案全發，強調時間靈活性'),
]
ty = 1.65
for ch, strategy in channels:
    T(ch, 0.7, ty, 2.0, 0.35, sz=11, bold=True, color=NAVY)
    T(strategy, 2.7, ty, 3.7, 0.35, sz=11, color=DARK)
    ty += 0.55

R(6.7, 1.1, 6.1, 0.45, fi=ORANGE)
T('分客戶策略', 6.9, 1.15, 5.7, 0.35, sz=13, bold=True, color=WHITE)
R(6.7, 1.55, 6.1, 2.4, fi=WHITE, li=ORANGE)
clients = [
    ('A類（高意向）', '直接推大課包'),
    ('B類（糾結價格）', '兩方案對比，側重性價比'),
    ('C類（一週一次）', '三個方案全發'),
]
ty = 1.65
for cl, strategy in clients:
    T(cl, 6.9, ty, 2.3, 0.35, sz=11, bold=True, color=ORANGE)
    T(strategy, 9.3, ty, 3.4, 0.35, sz=11, color=DARK)
    ty += 0.55

R(0.5, 4.15, 12.3, 0.6, fi=YELLOW, li=DARK)
T('核心原則：報價前必須先鋪墊活動力度，讓家長知道「為什麼非得今天報名」', 0.7, 4.22, 12, 0.4, sz=12, bold=True, color=DARK)

# Course packages reference
R(0.5, 4.9, 12.3, 2.2, fi=WHITE, li=BLUE)
T('港澳課包參考（所有課包均享：8節專注力集訓營 + 10節STEAM雙師課 + 趣味口語課）', 0.7, 4.97, 12, 0.4, sz=11, bold=True, color=BLUE)
pkgs = [
    ('13888旗艦','普通138+贈20+打卡獎勵77=總158課時'),
    ('8888主流','普通80+贈8+打卡獎勵41=總88課時'),
    ('5888入門','普通48+贈5+打卡獎勵25=總53課時'),
]
lx = 0.7
for name, desc in pkgs:
    T(name, lx, 5.4, 2.0, 0.35, sz=12, bold=True, color=NAVY)
    T(desc, lx, 5.8, 3.8, 0.5, sz=10, color=DARK)
    lx += 4.1

# ============================================================
# SLIDE 11: 香港升學課程對照
# ============================================================
content_slide('核心認知③：香港升學 × 課程對照', '家長高頻問題：「你哋同學校學的一樣嗎？」')

R(0.5, 1.1, 12.3, 0.65, fi=RGBColor(0xE8,0xF4,0xFF), li=BLUE)
T('標準答法：「我哋的課程同香港學校同步，但更系統、更超前。學校教什麼我哋都有，而且我哋教的是方法，不只是計算。」', 0.7, 1.18, 12, 0.5, sz=12, color=DARK)

# Table header
R(0.5, 1.9, 3.0, 0.4, fi=DARK); T('香港年級', 0.7, 1.94, 2.7, 0.3, sz=11, bold=True, color=WHITE)
R(3.5, 1.9, 2.5, 0.4, fi=DARK); T('對應豌豆', 3.7, 1.94, 2.2, 0.3, sz=11, bold=True, color=WHITE)
R(6.0, 1.9, 3.5, 0.4, fi=DARK); T('香港學校內容', 6.2, 1.94, 3.2, 0.3, sz=11, bold=True, color=WHITE)
R(9.5, 1.9, 4.3, 0.4, fi=DARK); T('豌豆領先點', 9.7, 1.94, 4.0, 0.3, sz=11, bold=True, color=WHITE)

rows = [
    ('K1-K2', 'S1-S2', '10以內數認知', '更系統有推理維度，3-6歲黃金期'),
    ('K3', 'S2-S3', '20以內數感', '超前1年，面試圖形推理必備'),
    ('P1', 'S3-S4', '10-100計算/破十法', '超前1年，學方法不只是算數'),
    ('P2', 'S5-S6', '乘除法分數', '超前且有奧數維度，備考港澳盃'),
    ('P3+', 'S7-S9', '備考呈分試/港澳盃', '奧數/面試準備，直搫Band1'),
]
for i, (hk, wz, hk_c, wz_a) in enumerate(rows):
    bg = RGBColor(0xF0,0xF4,0xFF) if i%2==0 else WHITE
    ty = 2.32 + i * 0.72
    R(0.5, ty, 3.0, 0.68, fi=bg); T(hk, 0.7, ty+0.17, 2.7, 0.35, sz=11, color=DARK)
    R(3.5, ty, 2.5, 0.68, fi=bg); T(wz, 3.7, ty+0.17, 2.2, 0.35, sz=11, bold=True, color=BLUE)
    R(6.0, ty, 3.5, 0.68, fi=bg); T(hk_c, 6.2, ty+0.17, 3.2, 0.35, sz=10, color=DARK)
    R(9.5, ty, 4.3, 0.68, fi=bg); T(wz_a, 9.7, ty+0.17, 4.0, 0.35, sz=10, color=GREEN)

R(0.5, 6.0, 12.3, 0.65, fi=YELLOW, li=DARK)
T('教練價值：判斷家長需求層次 → 對應課程推薦 → 精準逼單位點 → 提升DCP率', 0.7, 6.07, 12, 0.45, sz=12, bold=True, color=DARK)

# ============================================================
# SLIDE 12: 銷售三性話術
# ============================================================
content_slide('核心認知④：銷售三性話術框架', '家長為什麼要現在報名？為什麼一定要報我哋？')

R(0.5, 1.1, 12.3, 0.55, fi=YELLOW, li=DARK)
T('三性核心：根據家長情况，選擇最相關的一性入手塑造需求', 0.7, 1.17, 12, 0.4, sz=12, bold=True, color=DARK)

# Three columns
cols = [
    (RED, '① 重要性', 
     '「Band 1一屆20幾人考上港大，Band 3可能冇一個」',
     '「3-6歲大腦黃金期，投資效果將來3-5倍」',
     '應用：香港家長最在意升學結果'),
    (ORANGE, '② 緊迫性',
     '「K3面試圖形推理排序題，現在就要準備」',
     '「呈分試小五下學期開始，數學權重最高」',
     '應用：幼升小窗口期家長'),
    (GREEN, '③ 有效性',
     '「50萬付費學員驗證效果，靠的是口碑」',
     '「見到陌生題目唔會驚，呢個先係最值錢的」',
     '應用：已試課但未決定家長'),
]
lx = 0.5
for col, title, t1, t2, note in cols:
    R(lx, 1.8, 4.0, 0.5, fi=col)
    T(title, lx+0.1, 1.87, 3.8, 0.35, sz=15, bold=True, color=WHITE)
    R(lx, 2.3, 4.0, 2.8, fi=WHITE, li=col)
    T(t1, lx+0.15, 2.4, 3.7, 0.8, sz=11, color=DARK)
    T(t2, lx+0.15, 3.2, 3.7, 0.8, sz=11, color=DARK)
    T(note, lx+0.15, 4.1, 3.7, 0.8, sz=