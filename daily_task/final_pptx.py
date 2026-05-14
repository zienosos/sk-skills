#!/usr/bin/env python3
"""
瑞瑞月度彙報PPT - 最終版
策略：保留現有內容 + 壓縮產品知識部分 + 追加學習彙報
"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import copy

INPUT  = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度彙報_备份.pptx'
OUTPUT = r'C:\Users\wangzengzeng\Desktop\瑞瑞月度彙報.pptx'

prs = Presentation(INPUT)
blank = prs.slide_layouts[6]

# ── 顏色 ───────────────────────────────
CB = RGBColor(0x1F, 0x73, 0xB9)   # Blue
CD = RGBColor(0x1A, 0x1A, 0x2E)   # Dark
CW = RGBColor(0xFF, 0xFF, 0xFF)   # White
CL = RGBColor(0xF0, 0xF5, 0xFF)   # Light blue bg
CG = RGBColor(0x60, 0x60, 0x60)   # Gray
CR = RGBColor(0xC0, 0x00, 0x00)   # Red
CO = RGBColor(0xE6, 0x7E, 0x22)   # Orange
CV = RGBColor(0x00, 0x70, 0x00)   # Green
CY = RGBColor(0xFF, 0xF0, 0x00)   # Yellow highlight
CP = RGBColor(0x6B, 0x38, 0x8D)   # Purple
CFB = RGBColor(0xFA, 0xFB, 0xFF)  # Card bg

# ── 工具 ───────────────────────────────
def R(slide, l, t, w, h, fill=None, line=None):
    sh = slide.shapes.add_shape(1, Inches(l), Inches(t), Inches(w), Inches(h))
    if fill: sh.fill.solid(); sh.fill.fore_color.rgb = fill
    else: sh.fill.background()
    if line: sh.line.color.rgb = line
    else: sh.line.fill.background()
    return sh

def T(slide, text, l, t, w, h, sz=12, bold=False, color=None,
      align=PP_ALIGN.LEFT, wrap=True):
    tb = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = wrap
    p = tf.paragraphs[0]; p.alignment = align
    r = p.add_run(); r.text = text
    r.font.size = Pt(sz); r.font.bold = bold
    if color: r.font.color.rgb = color
    return tb

def Lines(slide, items, l, t, w, ds=11, db=False, dc=None):
    """items = [str] or [(str, bold, color, sz)]"""
    tb = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(8))
    tf = tb.text_frame; tf.word_wrap = True
    first = True
    for item in items:
        if isinstance(item, str): tx, b, c, s = item, db, dc, ds
        else:
            tx = item[0]; b = item[1] if len(item) > 1 else db
            c = item[2] if len(item) > 2 else dc; s = item[3] if len(item) > 3 else ds
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        p.space_after = Pt(2)
        r = p.add_run(); r.text = tx
        r.font.size = Pt(s); r.font.bold = b
        if c: r.font.color.rgb = c
        first = False
    return tb

def SectionHdr(slide, num, title, subtitle=None):
    """藍色大標題欄"""
    R(slide, 0, 0, 10, 0.88, fill=CB)
    T(slide, f'0{num}' if num < 10 else str(num), 0.2, 0.08, 0.6, 0.5, sz=28, bold=True, color=CW)
    T(slide, title, 0.85, 0.12, 8.8, 0.5, sz=20, bold=True, color=CW)
    if subtitle: T(slide, subtitle, 0.85, 0.58, 8.8, 0.28, sz=10, color=RGBColor(0xCC, 0xDD, 0xFF))
    R(slide, 0, 0.88, 10, 5.12, fill=CL)

def SlideTitle(slide, title, subtitle=None):
    """藍色頂欄標題"""
    R(slide, 0, 0, 10, 0.88, fill=CB)
    T(slide, title, 0.3, 0.12, 9.4, 0.52, sz=20, bold=True, color=CW)
    if subtitle: T(slide, subtitle, 0.3, 0.6, 9.4, 0.28, sz=10, color=RGBColor(0xCC, 0xDD, 0xFF))
    R(slide, 0, 0.88, 10, 5.12, fill=CL)

def Card(slide, l, t, w, h, color, title, items, icon=''):
    """統一卡片"""
    R(slide, l, t, w, 0.38, fill=color)
    T(slide, (icon+'  ' if icon else '')+title, l+0.1, t+0.05, w-0.15, 0.3, sz=12, bold=True, color=CW)
    R(slide, l, t+0.38, w, h-0.38, fill=CFB, line=color)
    Lines(slide, items, l+0.12, t+0.45, w-0.2, ds=10)

# ═══════════════════════════════════════════════════════
# SLIDE 18 (NEW)：課程體系一頁過
# 取代舊的6頁課程詳解（18-21）
# ═══════════════════════════════════════════════════════
s18 = prs.slides.add_slide(blank)
SlideTitle(s18, "課程體系（S1-S9）· 香港升學對照", "年齡 × 級別 × 核心內容 × 升學價值")

# S1-S3
R(s18, 0.3, 1.0, 2.9, 0.35, fill=CB)
T(s18, "S1-S3  思維啟蒙（3-6歲）", 0.4, 1.03, 2.7, 0.28, sz=11, bold=True, color=CW)
R(s18, 0.3, 1.35, 2.9, 1.25, fill=CFB, line=CB)
Lines(s18, [
    "K1-K2（S1）：10以內數認知、比較大小",
    "K3（S2）：20以內數感、基本加減",
    "P1上（S3）：破十法、兩位數加減",
    "→ 應對幼升小面試：圖形/排序/邏輯",
    "→ 超前香港學校1年",
], 0.4, 1.4, 2.7, 1.15, ds=10)

# S4-S6
R(s18, 3.4, 1.0, 2.9, 0.35, fill=CO)
T(s18, "S4-S6  夯實能力（6-9歲）", 0.4, 1.03, 2.7, 0.28, sz=11, bold=True, color=CW)
R(s18, 3.4, 1.35, 2.9, 1.25, fill=CFB, line=CO)
Lines(s18, [
    "P1下（S4）：破十法、20以內乘除",
    "P2上（S5）：千以內乘除、分數初步",
    "P2下-P3（S6）：分數運算、面積周長",
    "→ 應對呈分試：數學權重最高",
    "→ 港澳盃/華夏盃奧數起步",
], 0.4+3.1, 1.4, 2.7, 1.15, ds=10)

# S7-S9
R(s18, 6.5, 1.0, 3.2, 0.35, fill=CP)
T(s18, "S7-S9  呈分試衝刺（9-12歲）", 0.4, 1.03, 2.7, 0.28, sz=11, bold=True, color=CW)
R(s18, 6.5, 1.35, 3.2, 1.25, fill=CFB, line=CP)
Lines(s18, [
    "P4+（S7-S9）：備考呈分試",
    "中一入學試準備",
    "港澳盃/華夏盃/奧數集訓",
    "→ Band 1中學冲刺",
    "→ DSE數學搶分",
], 0.4+6.1, 1.4, 3.0, 1.15, ds=10)

# HK education timeline
R(s18, 0.3, 2.8, 9.4, 0.35, fill=CD)
T(s18, "香港升學時間線", 0.45, 2.83, 9.1, 0.28, sz=12, bold=True, color=CW)
hk_events = [
    ("K3（5-6歲)", "幼升小面試", "圖形推理/排序/邏輯題", CB),
    ("P3（8-9歲)", "奧數起步", "港澳盃/華夏盃報名", CO),
    ("P5下（11歲)", "首次呈分試", "數學權重最高，拉分最勁", CV),
    ("P6（12歲)", "升中派位", "Band 1/2/3決定命運", CP),
]
x = 0.3
for stage, event, detail, color in hk_events:
    R(s18, x, 3.2, 2.25, 0.35, fill=color)
    T(s18, event, x+0.1, 3.23, 2.05, 0.28, sz=10, bold=True, color=CW)
    R(s18, x, 3.55, 2.25, 0.7, fill=CFB, line=color)
    Lines(s18, [stage, detail], x+0.1, 3.6, 2.05, ds=9)
    x += 2.4

# DSE
R(s18, 0.3, 4.4, 9.4, 0.55, fill=RGBColor(0xF5, 0xF0, 0xFF), line=CP)
Lines(s18, [
    ("DSE（香港高考）· 升學利器：", True, CP, 12),
    ("可申請香港22所高等院校 + 英澳加290所 + 內地132所重點高校（985/211）", False, CD, 11),
], 0.45, 4.45, 9.1, 0.45, ds=11)

# ═══════════════════════════════════════════════════════
# SLIDE 19 (NEW)：課包配置
# 取代舊的1頁（24）
# ═══════════════════════════════════════════════════════
s19 = prs.slides.add_slide(blank)
SlideTitle(s19, "港澳課包配置 · 報價策略", "分渠道 × 分客戶 × 核心原則")

# Left: packages
R(s19, 0.3, 1.0, 4.5, 0.35, fill=CB)
T(s19, "港澳課包（最新）", 0.45, 1.03, 4.2, 0.28, sz=12, bold=True, color=CW)
R(s19, 0.3, 1.35, 4.5, 2.6, fill=CFB, line=CB)
Lines(s19, [
    ("13888元 · 148課時    （旗艦）", True, CB, 11),
    "普通課時138 + 贈課20 + 打卡獎勵77",
    "有效16個月，休學2次，試學4節",
    "",
    ("8888元 · 88課時      （主流）", True, CB, 11),
    "普通課時80 + 贈課8 + 打卡獎勵41",
    "有效12個月，休學1次，試學4節",
    "",
    ("5888元 · 48課時      （入門）", True, CB, 11),
    "普通課時48 + 贈課5 + 打卡獎勵25",
    "有效9個月，休學1次，試學4節",
], 0.4, 1.4, 4.3, 2.5, ds=10)

# Right top: channel strategy
R(s19, 5.1, 1.0, 4.6, 0.35, fill=CO)
T(s19, "分渠道報價", 5.25, 1.03, 4.3, 0.28, sz=12, bold=True, color=CW)
R(s19, 5.1, 1.35, 4.6, 1.55, fill=CFB, line=CO)
Lines(s19, [
    ("主投+轉介紹：", True, CO, 11),
    "直接給大課包（13888/8888），不發小課包",
    "",
    ("輔投（看聊感）：", True, CO, 11),
    "聊感好→只發大；聊感一般→三個都發",
    "",
    ("港澳台（一週一次）：", True, CO, 11),
    "三方案：9688/6648/4158，試聽當天再減",
], 5.2, 1.4, 4.4, 1.45, ds=10)

# Right bottom: ABC
R(s19, 5.1, 3.0, 4.6, 0.35, fill=CP)
T(s19, "A/B/C 客戶分類", 5.25, 3.03, 4.3, 0.28, sz=12, bold=True, color=CW)
R(s19, 5.1, 3.35, 4.6, 1.0, fill=CFB, line=CP)
Lines(s19, [
    ("A類（高意向）：", True, CP, 11),
    "直接推大課包，鎖定今日優惠",
    ("B類（糾結價）：", True, CP, 11),
    "兩個方案對比，突出今日限定",
    ("C類（港澳一週一次）：", True, CP, 11),
    "三個方案全發，強調時間靈活性",
], 5.2, 3.4, 4.4, 0.9, ds=10)

# Bottom reminder
R(s19, 0.3, 4.5, 9.4, 0.55, fill=CY)
Lines(s19, [
    ("⚠ 核心原則：報價前必須先鋪墊活動力度，讓家長知道「為什麼非得今天報名」", True, CD, 12),
], 0.45, 4.55, 9.1, 0.45, ds=12)

# ═══════════════════════════════════════════════════════
# SLIDE 20 (NEW)：學習地圖 —— 今日所學模組
# ═══════════════════════════════════════════════════════
s20 = prs.slides.add_slide(blank)
SlideTitle(s20, "今日所學 · 我的學習地圖", "13份文件 × 6大模組 × 認知升級")

modules = [
    (CB, "01", "產品知識",       "S1-S9 × K1-P3 × DSE × 課包"),
    (CO, "02", "銷售方法論",     "報價策略 × 銷售三性 × DCP率"),
    (CP, "03", "香港升學",       "呈分試 × 幼升小 × Band1攻略"),
    (CV, "04", "團隊教練",       "教練對話框架 × 問題診斷 × 干預"),
    (CR, "05", "同行競品",       "學而思 × MathConcept × 學林 × 智趣"),
    (CD, "06", "指標體系",       "DCP率 × 應到課率 × 轉化率 × 達成基準"),
]
positions = [(0.3, 1.1), (3.45, 1.1), (6.6, 1.1),
             (0.3, 3.3), (3.45, 3.3), (6.6, 3.3)]
for (lx, ly), (color, num, title, desc) in zip(positions, modules):
    R(s20, lx, ly, 2.95, 0.4, fill=color)
    T(s20, num, lx+0.08, ly+0.04, 0.4, 0.32, sz=14, bold=True, color=CW)
    T(s20, title, lx+0.5, ly+0.04, 2.35, 0.32, sz=12, bold=True, color=CW)
    R(s20, lx, ly+0.4, 2.95, 0.7, fill=CFB, line=color)
    T(s20, desc, lx+0.12, ly+0.45, 2.7, 0.58, sz=10, color=CG)

# ═══════════════════════════════════════════════════════
# SLIDE 21 (NEW)：核心認知① —— DCP率
# ═══════════════════════════════════════════════════════
s21 = prs.slides.add_slide(blank)
SlideTitle(s21, "核心認知①：DCP率 = 當場逼單", "線上教育+電銷 · 客戶已坐在電腦前 · 沒有當場逼單 = 跟進失敗")

# Old vs New
R(s21, 0.3, 1.05, 9.4, 1.35, fill=RGBColor(0xFF, 0xF5, 0xF5), line=CR)
Lines(s21, [
    ("❌ 舊認知：", True, CR, 13),
    ("「客戶說考慮下 = 正常，繼續跟進就好了」", False, CD, 11),
    "",
    ("✅ 新認知：", True, CV, 13),
    ("「客戶已經坐在電腦前上完了體驗課，這個時間沒有逼單 = CC的動作問題，", False, CD, 11),
    ("  不是客戶問題。（能力問題：知不知點逼）×（動作問題：有無課後10-15分鐘內跟進）」", False, CD, 11),
], 0.45, 1.1, 9.1, 1.25, ds=11)

# Left: coaching value
Card(s21, 0.3, 2.6, 4.5, 2.2, CB, "對團隊的教練價值", [
    "• DCP=0% → 不是家長問題，是SOP問題",
    "• 建立「課後10分鐘必跟進」動作固化",
    "• 1對1陪訪練單，拆解逼單動作細節",
    "• 余子龍首撥間隔0.99h → 標杆參考",
    "• DCP率×應到課率×轉化率 = 指標鐵三角",
], icon="💡")

# Right: metric chain
R(s21, 5.1, 2.6, 4.6, 0.38, fill=CO)
T(s21, "指標關聯鏈", 5.25, 2.63, 4.3, 0.3, sz=12, bold=True, color=CW)
R(s21, 5.1, 2.98, 4.6, 1.82, fill=RGBColor(0xFF, 0xF8, 0xF0), line=CO)
flow = [
    ("約課數", "→", "到課數", "→", "轉化數", "→", "報名數"),
    ("(CC控)", "", "(DCP率)", "", "(跟進)", "", "(GMV)"),
]
fy = 3.05
for row in flow:
    fx = 5.25
    for cell in row:
        is_arrow = cell in ("→", "")
        sz = 16 if cell == "→" else 11
        c = CG if is_arrow else (CR if row[0] == "約課數" and not is_arrow else CD)
        T(s21, cell, fx, fy, 0.5, 0.35, sz=sz, bold=not is_arrow, color=c, align=PP_ALIGN.CENTER)
        fx += 0.52
    fy += 0.5

# ═══════════════════════════════════════════════════════
# SLIDE 22 (NEW)：核心認知② —— 銷售三性 + 死單破解
# ═══════════════════════════════════════════════════════
s22 = prs.slides.add_slide(blank)
SlideTitle(s22, "核心認知②：銷售方法論", "三性話術 × 決策人判斷 × 「考慮下」破解")

# 3xing
R(s22, 0.3, 1.05, 9.4, 0.42, fill=RGBColor(0xFF, 0xF5, 0xF5))
Lines(s22, [
    ("三性核心：「家長為什麼要現在報名？為什麼一定要報你們？」", True, CR, 12),
], 0.45, 1.1, 9.1, 0.35, ds=12)

xs = [
    (CR,    "① 重要性", ["「Band 1和Band 3差距有多大？Band 1", "一屆20幾人考上港大，Band 3可能冇一個」", "「3-6歲大腦黃金期，投資效果將來3-5倍」"]),
    (CO,    "② 緊迫性", ["「K3面試：圖形推理、排序題現在就要準備」", "「呈分試小五下學期開始，數學權重最高」", "「宜家唔學，到時臨急抱佛腳就太遲了」"]),
    (CV,    "③ 有效性", ["「50萬付費學員驗證效果，靠的是口碑」", "「我哋唔系普通補習，而是培養思維能力」", "「見到陌生題目唔會驚，呢個先係最值錢的」"]),
]
x = 0.3
for color, title, items in xs:
    R(s22, x, 1.58, 3.0, 0.35, fill=color)
    T(s22, title, x+0.1, 1.61, 2.8, 0.28, sz=12, bold=True, color=CW)
    R(s22, x, 1.93, 3.0, 1.0, fill=CFB, line=color)
    Lines(s22, items, x+0.1, 1.98, 2.8, 0.9, ds=10)
    x += 3.2

# Bottom two
Card(s22, 0.3, 3.1, 4.5, 1.75, CB, "決策人判斷三步", [
    "第一步：開場判斷「今日媽咪定爹哋陪小朋友上課？」",
    "第二步：協調評估「爹哋主要關心效果/時間/價格？」",
    "第三步：主動跟進「我可以今晚打電話俾爹哋介紹」",
], icon="👥")

Card(s22, 5.1, 3.1, 4.6, 1.75, CR, "「考慮下」死單破解四步", [
    "① 真誠問：「如果問題能解決，你會考慮嗎？」",
    "② 舉例子：「有家長話考慮，解答後當場報了」",
    "③ 低風險鎖定：「先報短期，4節課鑑賞期可退」",
    "④ 鎖定時間：「今晚發總結，聽晚我再打俾你」",
], icon="🔓")

# ═══════════════════════════════════════════════════════
# SLIDE 23 (NEW)：核心認知③ —— 香港升學課程對照
# ═══════════════════════════════════════════════════════
s23 = prs.slides.add_slide(blank)
SlideTitle(s23, "核心認知③：香港升學 × 課程對照", "家長高頻問題：「你哋和學校學的一樣嗎？」")

# Standard answer
R(s23, 0.3, 1.05, 9.4, 0.5, fill=RGBColor(0xE8, 0xF4, 0xFF))
Lines(s23, [
    ("💬 標準答法：「我們的課程和香港學校同步，但更系統、更超前。", False, CD, 11),
    ("    香港學校教什麼我們都有，而且我們教的是方法，不只是計算。比如P1，我們S4已經學破十法。」", False, CD, 11),
], 0.45, 1.1, 9.1, 0.42, ds=11)

# Table
hdrs = [("香港年級", 0.3, 1.7), ("豌豆級別", 2.65, 1.7),
         ("香港學校內容", 4.5, 1.7), ("豌豆領先點", 7.35, 1.7)]
for hdr, lx, ty in hdrs:
    w = 2.3 if lx == 0.3 else (1.8 if lx == 2.65 else (2.8 if lx == 4.5 else 2.35))
    R(s23, lx, ty, w, 0.38, fill=CB)
    T(s23, hdr, lx+0.08, ty+0.05, w-0.12, 0.3, sz=11, bold=True, color=CW)

rows = [
    ("K1-K2", "S1-S2", "10以內數認知、比較大小",     "更系統，有推理維度"),
    ("K3",    "S2-S3", "20以內數感、基本加減",       "超前1年"),
    ("P1",    "S3-S4", "10-100以內計算",            "破十法、超前1年"),
    ("P2",    "S5-S6", "乘除法、分數初步",           "超前且有奧數維度"),
    ("P3+",   "S7-S9", "備考呈分試/港澳盃/華夏盃",  "奧數/面試準備"),
]
y = 2.13
for i, (hk, wz, hk_c, wz_a) in enumerate(rows):
    bg = RGBColor(0xF0, 0xF5, 0xFF) if i % 2 == 0 else RGBColor(0xFF, 0xFF, 0xFF)
    for lx, w, text, lc in [(0.3, 2.3, hk, CD), (2.65, 1.8, wz, CB), (4.5, 2.8, hk_c, CD), (7.35, 2.35, wz_a, CV)]:
        R(s23, lx, y, w, 0.42, fill=bg)
        T(s23, text, lx+0.08, y+0.06, w-0.12, 0.32, sz=10, color=lc)
    y += 0.44

# Key takeaway
R(s23, 0.3, 4.5, 9.4, 0.55, fill=CY)
Lines(s23, [
    ("🎯 對教練工作價值：", True, CD, 12),
    ("判斷家長需求層次 → 對應課程推薦 → 精準逼單位點 → 提升DCP率", False, CD, 11),
], 0.45, 4.55, 9.1, 0.45, ds=11)

# ═══════════════════════════════════════════════════════
# SLIDE 24 (NEW)：核心認知④ —— 港澳競品差異化
# ═══════════════════════════════════════════════════════
s24 = prs.slides.add_slide(blank)
SlideTitle(s24, "核心認知④：港澳競品差異化地圖", "了解同行 → 知道我們的獨特價值 → 教練時精準切入")

R(s24, 0.3, 1.05, 9.4, 0.42, fill=CY)
Lines(s24, [
    ("核心差異口徑：「我哋唔系普通補習，而系培養思維能力和學習習慣。」", True, CD, 12),
], 0.45, 1.1, 9.1, 0.35, ds=12)

for lx, w, hdr in [(0.3, 1.8, "競品"), (2.2, 3.6, "特點"), (5.9, 3.8, "我們的切入點")]:
    R(s24, lx, 1.58, w, 0.38, fill=CD)
    T(s24, hdr, lx+0.1, 1.61, w-0.15, 0.3, sz=11, bold=True, color=CW)

competitors = [
    ("學而思",        "粵語+普通話、面授/線上、12-15人、9200-11500港幣/期",  "課程涵蓋校內+思維+奧數，師資收費統一"),
    ("MathConcept",  "粵語面授、6人小班、8節/期、1900-2900港幣",             "完整測評體系，三對一專屬服務"),
    ("學林教育",     "粵語面授、700-950港幣/月",                              "趣味性更強，超級飛俠IP寓教於樂"),
    ("智趣小博士",   "粵語面授、4人小班、12節/月、5980-6580港幣",            "上課時間更靈活，三對一服務"),
]
y = 2.02
for i, (name, features, script) in enumerate(competitors):
    bg = RGBColor(0xF8, 0xF8, 0xF8) if i % 2 == 0 else RGBColor(0xFF, 0xFF, 0xFF)
    for lx, w, text, lc in [(0.3, 1.8, name, CB), (2.2, 3.6, features, CD), (5.9, 3.8, script, CV)]:
        R(s24, lx, y, w, 0.6, fill=bg)
        T(s24, text, lx+0.08, y+0.05, w-0.12, 0.52, sz=10, color=lc)
    y += 0.62

R(s24, 0.3, 4.65, 9.4, 0.55, fill=RGBColor(0xF0, 0xF5, 0xFF), line=CB)
Lines(s24, [
    ("教練工作意義：", True, CB, 12),
    ("當CC說「家長說貴/說考慮」時 → 先問清家長比較的是哪個同行 → 對應我們的獨特價值話術", False, CD, 11),
], 0.45, 4.7, 9.1, 0.45, ds=11)

# ═══════════════════════════════════════════════════════
# SLIDE 25 (NEW)：我的總結與未來行動方向
# ═══════════════════════════════════════════════════════
s25 = prs.slides.add_slide(blank)
SlideTitle(s25, "我的總結與未來行動方向", "瑞瑞 · 2026-05-13")

summaries = [
    (CB,   "✅ 今日掌握", [
        "DCP率核心邏輯（動作 > 能力）",
        "分渠道分客戶報價策略",
        "香港課程對照表（S1-S9 × K1-P3）",
        "銷售三性話術框架",
        "「考慮下」死單破解四步",
        "港澳四大競品差異化切入點",
        "指標體系（DCP/應到課/轉化率）",
    ]),
    (CO,   "🔄 待深化", [
        "真實成交案例積累（需主管提供