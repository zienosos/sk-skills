#!/usr/bin/env python3
"""
Final rebuild of 瑞瑞月度彙報.pptx
Structure:
  1-11:  Original Skills + FAQ intro (kept)
  12-13: FAQ merged (new)
  14-17:  Original slides 14-17 (kept)
  18-25:  New learning section (new, 8 slides)
  26-27:  同事性格观察 (updated from memory)
  28-32:  Original 未來規劃+多謝 (kept)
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

# Colors
BLUE   = RGBColor(0x1F, 0x73, 0xB9)
RED    = RGBColor(0xC0, 0x00, 0x00)
ORANGE = RGBColor(0xE6, 0x7E, 0x22)
GREEN  = RGBColor(0x00, 0x70, 0x00)
DARK   = RGBColor(0x1A, 0x1A, 0x1A)
GRAY   = RGBColor(0x60, 0x60, 0x60)
WHITE  = RGBColor(0xFF, 0xFF, 0xFF)
YELLOW = RGBColor(0xFF, 0xF0, 0x00)
PURPLE = RGBColor(0x6B, 0x38, 0x8B)
LTBLUE = RGBColor(0xE8, 0xF4, 0xFF)

def R(sl, l, t, w, h, fill=None, line=None, lw=0.75):
    sh = sl.shapes.add_shape(1, Inches(l), Inches(t), Inches(w), Inches(h))
    if fill: sh.fill.solid(); sh.fill.fore_color.rgb = fill
    else: sh.fill.background()
    if line: sh.line.color.rgb = line; sh.line.width = Pt(lw)
    else: sh.line.fill.background()
    return sh

def T(sl, text, l, t, w, h, sz=12, bold=False, color=None,
      align=PP_ALIGN.LEFT, wrap=True, italic=False):
    tb = sl.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = wrap
    p = tf.paragraphs[0]; p.alignment = align
    r = p.add_run(); r.text = text
    r.font.size = Pt(sz); r.font.bold = bold; r.font.italic = italic
    if color: r.font.color.rgb = color
    return tb

def L(sl, items, l, t, w, ds=11, db=False, dc=None):
    tb = sl.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(8))
    tf = tb.text_frame; tf.word_wrap = True
    first = True
    for item in items:
        if isinstance(item, str): tx, b, c, s = item, db, dc, ds
        else:
            tx = item[0]; b = item[1] if len(item)>1 else db
            c = item[2] if len(item)>2 else dc; s = item[3] if len(item)>3 else ds
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        p.space_after = Pt(2)
        r = p.add_run(); r.text = tx
        r.font.size = Pt(s); r.font.bold = b
        if c: r.font.color.rgb = c
        first = False
    return tb

def SecNum(sl, num, lx=0.3, ty=0.15):
    T(sl, num, lx, ty, 0.8, 0.7, sz=32, bold=True, color=BLUE)

# ═══════════════════════════════════════════════════════════════
# SLIDE 12: FAQ 前3個案例
# ═══════════════════════════════════════════════════════════════
s12 = prs.slides.add_slide(blank)
R(s12, 0, 0, 10, 5.7, fill=WHITE)
SecNum(s12, "02")
T(s12, "銷售實戰FAQ處理案例", 1.1, 0.18, 8.5, 0.55, sz=20, bold=True, color=DARK)
T(s12, "異議處理是成交的關鍵一步", 1.1, 0.72, 8.5, 0.35, sz=11, color=GRAY)
R(s12, 0.3, 1.08, 9.4, 0.05, fill=BLUE)

def card(sl, lx, ty, w, h, color, title, items):
    R(sl, lx, ty, w, 0.38, fill=color)
    T(sl, title, lx+0.1, ty+0.05, w-0.15, 0.3, sz=12, bold=True, color=WHITE)
    R(sl, lx, ty+0.38, w, h-0.38, fill=WHITE, line=color, lw=0.5)
    L(sl, items, lx+0.12, ty+0.45, w-0.2, ds=10)

card(s12, 0.3, 1.2, 4.4, 1.55, BLUE, "案例① 家長要求送多兩堂", [
    "理解：三種情況——壓價/著數/試多",
    "對症：塑造價值 + 給台階 + 時間壓迫",
    "底層：讓家長覺得自己贏了",
])
card(s12, 5.1, 1.2, 4.6, 1.55, ORANGE, "案例② 家長話要比較其他課程", [
    "核心：引導正確比較維度",
    "維度：師資/互動性/升學成果",
    "話術：「你比較邊幾間？我幫你分析」",
])
card(s12, 0.3, 2.95, 4.4, 1.35, PURPLE, "案例③ 面對「豆包都比你好用」", [
    "輕鬆化解，笑住回應",
    "用案例說話：「你試下問下豆包」",
    "底層：持續用實際能力建立信任",
])
card(s12, 5.1, 2.95, 4.6, 1.35, GREEN, "處理任何異議的核心框架", [
    "① 先理解：顧慮背後反映咗乜？",
    "② 再認同：肯定顧慮係合理嘅",
    "③ 後給方案：對應處理 + 封殺退路",
])

# ═══════════════════════════════════════════════════════════════
# SLIDE 13: FAQ 後2個案例 + 決策人 + 死單破解
# ═══════════════════════════════════════════════════════════════
s13 = prs.slides.add_slide(blank)
R(s13, 0, 0, 10, 5.7, fill=WHITE)
SecNum(s13, "02")
T(s13, "銷售實戰FAQ處理案例（續）", 1.1, 0.18, 8.5, 0.55, sz=20, bold=True, color=DARK)
R(s13, 0.3, 1.08, 9.4, 0.05, fill=BLUE)

card(s13, 0.3, 1.2, 4.4, 1.75, BLUE, "案例④ 家長話要同爸爸/老公商量", [
    "原因：真正商量/借口拖延/無決策權",
    "策略：讚賞負責 + 給資訊 + 問時間",
    "教練話術：「先生最關心咩嘢？」",
    "跟進：當日或次日，唔好等幾日",
])
card(s13, 5.1, 1.2, 4.6, 1.75, RED, "案例⑤ 家長話價格太貴", [
    "先了解：拆解「貴」背後的擔憂",
    "價值拆解：師資+教材+服務",
    "經濟方案：分期/小課包/特殊優惠",
    "底層：價格異議背後係價值認知",
])

R(s13, 0.3, 3.15, 9.4, 0.5, fill=YELLOW)
L(s13, [
    ("核心原則：每一個異議背後都有一個未解決的問題", True, DARK, 12),
    ("TOP sales唔係答問題答得最多，係幫家長做決定做得最好", False, DARK, 11),
], 0.45, 3.2, 9.1, ds=11)

card(s13, 0.3, 3.85, 4.4, 1.3, PURPLE, "決策人判斷三步", [
    "第一步：「今日媽咪定爹哋陪上課？」",
    "第二步：「爹哋主要關心效果/時間/價格？」",
    "第三步：「我可以今晚打電話俾爹哋介紹」",
])
card(s13, 5.1, 3.85, 4.6, 1.3, ORANGE, "死單破解五步", [
    "① 真誠問：「問題能解決，會考慮嗎？」",
    "② 舉例子：「有家長解答後當場報了」",
    "③ 低風險：「4節課鑑賞期，唔滿意可退」",
    "④ 封殺退路：「今日鎖定優惠名額」",
    "⑤ 鎖定時間：「今晚發總結，明晚再打」",
])

# ═══════════════════════════════════════════════════════════════
# SLIDE 18: 學習彙報 Section Header
# ═══════════════════════════════════════════════════════════════
s18 = prs.slides.add_slide(blank)
R(s18, 0, 0, 10, 5.7, fill=WHITE)
SecNum(s18, "03", 0.3, 0.5)
T(s18, "學習彙報", 1.1, 0.52, 8.5, 0.7, sz=28, bold=True, color=DARK)
T(s18, "今日所学 x 我的认知升级", 1.1, 1.18, 8.5, 0.4, sz=13, color=GRAY)
R(s18, 0.3, 1.72, 2.5, 0.06, fill=BLUE)
T(s18, "6大模組 · 13份文件", 0.3, 1.92, 8.5, 0.4, sz=12, color=GRAY)

modules = [
    (BLUE,   "01", "產品知識",     "S1-S9 × K1-P3 × DSE × 課包"),
    (ORANGE, "02", "銷售方法論",  "報價策略 × 銷售三性 × DCP率"),
    (PURPLE, "03", "香港升學",    "呈分試 × 幼升小 × Band1攻略"),
    (GREEN,  "04", "團隊教練",    "教練對話 × 問題診斷 × 干預"),
    (RED,    "05", "同行競品",    "學而思 × MathConcept × 學林"),
    (DARK,   "06", "指標體系",    "DCP率 × 應到課率 × 轉化率"),
]
positions = [(0.3,2.3),(3.45,2.3),(6.6,2.3),(0.3,3.95),(3.45,3.95),(6.6,3.95)]
for (lx,ly),(color,num,title,desc) in zip(positions, modules):
    R(s18, lx, ly, 2.95, 0.38, fill=color)
    T(s18, num, lx+0.08, ly+0.04, 0.4, 0.3, sz=14, bold=True, color=WHITE)
    T(s18, title, lx+0.5, ly+0.04, 2.35, 0.3, sz=12, bold=True, color=WHITE)
    R(s18, lx, ly+0.38, 2.95, 0.65, fill=WHITE, line=color, lw=0.5)
    T(s18, desc, lx+0.12, ly+0.44, 2.7, 0.55, sz=10, color=GRAY)

# ═══════════════════════════════════════════════════════════════
# SLIDE 19: 課程體系
# ═══════════════════════════════════════════════════════════════
s19 = prs.slides.add_slide(blank)
R(s19, 0, 0, 10, 5.7, fill=WHITE)
SecNum(s19, "03")
T(s19, "課程體系（S1-S9）· 香港升學對照", 1.1, 0.18, 8.5, 0.55, sz=18, bold=True, color=DARK)
T(s19, "年齡 x 級別 x 核心內容 x 升學價值", 1.1, 0.7, 8.5, 0.35, sz=11, color=GRAY)
R(s19, 0.3, 1.08, 9.4, 0.05, fill=BLUE)

cards19 = [
    (BLUE, "S1-S3  思維啟蒙（3-6歲）", 0.3, [
        "K1-K2（S1）：10以內數認知、比較大小",
        "K3（S2）：20以內數感、基本加減",
        "P1上（S3）：破十法、兩位數加減",
        "→ 幼升小面試：圖形/排序/邏輯",
        "→ 超前香港學校1年",
    ]),
    (ORANGE, "S4-S6  夯實能力（6-9歲）", 3.4, [
        "P1下（S4）：破十法、20以內乘除",
        "P2上（S5）：千以內乘除、分數初步",
        "P2下-P3（S6）：分數運算、面積周長",
        "→ 呈分試數學權重最高",
        "→ 港澳盃/華夏盃奧數起步",
    ]),
    (PURPLE, "S7-S9  呈分試衝刺（9-12歲）", 6.5, [
        "P4+（S7-S9）：備考呈分試",
        "中一入學試準備",
        "港澳盃/華夏盃/奧數集訓",
        "→ Band 1中學衝刺",
        "→ DSE數學搶分",
    ]),
]
for color, title, lx, items in cards19:
    R(s19, lx, 1.2, 2.9, 0.38, fill=color)
    T(s19, title, lx+0.1, 1.23, 2.7, 0.3, sz=11, bold=True, color=WHITE)
    R(s19, lx, 1.58, 2.9, 1.25, fill=WHITE, line=color, lw=0.5)
    L(s19, items, lx+0.1, 1.63, 2.7, ds=10)

R(s19, 0.3, 3.0, 9.4, 0.35, fill=DARK)
T(s19, "香港升學時間線", 0.45, 3.03, 9.1, 0.28, sz=12, bold=True, color=WHITE)
hk = [("K3（5-6歲)","幼升小面試","圖形推理/排序/邏輯題",BLUE),("P3（8-9歲)","奧數起步","港澳盃/華夏盃報名",ORANGE),("P5下（11歲)","首次呈分試","數學權重最高",GREEN),("P6（12歲)","升中派位","Band 1/2/3決定命運",PURPLE)]
x = 0.3
for stage,event,detail,color in hk:
    R(s19, x, 3.42, 2.25, 0.35, fill=color)
    T(s19, event, x+0.1, 3.45, 2.05, 0.28, sz=10, bold=True, color=WHITE)
    R(s19, x, 3.77, 2.25, 0.7, fill=WHITE, line=color, lw=0.5)
    L(s19, [stage, detail], x+0.1, 3.82, 2.05, ds=9)
    x += 2.4

R(s19, 0.3, 4.62, 9.4, 0.6, fill=LTBLUE, line=BLUE, lw=0.5)
L(s19, [
    ("DSE（香港高考）升學利器：", True, BLUE, 12),
    ("可申請香港22所高等院校 + 英澳加290所 + 內地132所重點高校（985/211）", False, DARK, 11),
], 0.45, 4.67, 9.1, ds=11)

# ═══════════════════════════════════════════════════════════════
# SLIDE 20: 港澳課包配置
# ═══════════════════════════════════════════════════════════════
s20 = prs.slides.add_slide(blank)
R(s20, 0, 0, 10, 5.7, fill=WHITE)
SecNum(s20, "03")
T(s20, "港澳課包配置 · 報價策略", 1.1, 0.18, 8.5, 0.55, sz=20, bold=True, color=DARK)
T(s20, "分渠道 x 分客戶 x 核心原則", 1.1, 0.7, 8.5, 0.35, sz=11, color=GRAY)
R(s20, 0.3, 1.08, 9.4, 0.05, fill=BLUE)

R(s20, 0.3, 1.2, 4.5, 0.38, fill=BLUE)
T(s20, "港澳課包（最新）", 0.45, 1.23, 4.2, 0.3, sz=12, bold=True, color=WHITE)
R(s20, 0.3, 1.58, 4.5, 2.4, fill=WHITE, line=BLUE, lw=0.5)
L(s20, [
    ("13888元 · 148課時    （旗艦）", True, BLUE, 11),
    "普通課138 + 贈課20 + 打卡獎勵77 | 有效16個月，休學2次，試學4節",
    "",
    ("8888元 · 88課時      （主流）", True, BLUE, 11),
    "普通課80 + 贈課8 + 打卡獎勵41 | 有效12個月，休學1次，試學4節",
    "",
    ("5888元 · 48課時      （入門）", True, BLUE, 11),
    "普通課48 + 贈課5 + 打卡獎勵25 | 有效9個月，休學1次，試學4節",
], 0.45, 1.63, 4.2, ds=10)

R(s20, 5.1, 1.2, 4.6, 0.38, fill=ORANGE)
T(s20, "分渠道報價", 5.25, 1.23, 4.3, 0.3, sz=12, bold=True, color=WHITE)
R(s20, 5.1, 1.58, 4.6, 1.55, fill=WHITE, line=ORANGE, lw=0.5)
L(s20, [
    ("主投+轉介紹：", True, ORANGE, 11),
    "直接給大課包（13888/8888），不發小課包",
    ("輔投（看聊感）：", True, ORANGE, 11),
    "聊感好→只發大；聊感一般→三個都發",
    ("港澳台（一週一次）：", True, ORANGE, 11),
    "三方案：9688/6648/4158，試聽當天再減",
], 5.25, 1.63, 4.4, ds=10)

R(s20, 5.1, 3.25, 4.6, 0.38, fill=PURPLE)
T(s20, "A/B/C 客戶分類", 5.25, 3.28, 4.3, 0.3, sz=12, bold=True, color=WHITE)
R(s20, 5.1, 3.63, 4.6, 1.15, fill=WHITE, line=PURPLE, lw=0.5)
L(s20, [
    ("A類（高意向）：", True, PURPLE, 11), "直接推大課包，鎖定今日優惠",
    ("B類（糾結價）：", True, PURPLE, 11), "兩個方案對比，突出今日限定",
    ("C類（港澳一週一次）：", True, PURPLE, 11), "三個方案全發，強調時間靈活性",
], 5.25, 3.68, 4.4, ds=10)

R(s20, 0.3, 4.95, 9.4, 0.55, fill=YELLOW)
L(s20, [("核心原則：報價前必須先鋪墊活動力度，讓家長知道「為什麼非得今天報名」", True, DARK, 12)], 0.45, 5.0, 9.1, ds=12)

# ═══════════════════════════════════════════════════════════════
# SLIDE 21: DCP率
# ═══════════════════════════════════════════════════════════════
s21 = prs.slides.add_slide(blank)
R(s21, 0, 0, 10, 5.7, fill=WHITE)
SecNum(s21, "03")
T(s21, "核心認知①：DCP率 = 當場逼單", 1.1, 0.18, 8.5, 0.55, sz=20, bold=True, color=DARK)
T(s21, "線上教育+電銷 · 客戶已坐在電腦前 · 沒有當場逼單 = 跟進失敗", 1.1, 0.7, 8.5, 0.35, sz=11, color=GRAY)
R(s21, 0.3, 1.08, 9.4, 0.05, fill=BLUE)

R(s21, 0.3, 1.2, 9.4, 1.32, fill=RGBColor(0xFF,0xF5,0xF5), line=RED, lw=0.75)
L(s21, [
    ("❌ 舊認知：", True, RED, 13),
    ("客戶說考慮下 = 正常，繼續跟進就好了", False, DARK, 11),
    "",
    ("✅ 新認知：", True, GREEN, 13),
    ("「客戶已經坐在電腦前上完了體驗課，這個時間沒有逼單 = CC的動作問題，", False, DARK, 11),
    ("  不是客戶問題。（能力問題：知不知點逼）×（動作問題：有無課後10-15分鐘內跟進）」", False, DARK, 11),
], 0.45, 1.25, 9.1, ds=11)

R(s21, 0.3, 2.65, 4.5, 0.38, fill=BLUE)
T(s21, "對團隊的教練價值", 0.45, 2.68, 4.2, 0.3, sz=12, bold=True, color=WHITE)
R(s21, 0.3, 3.03, 4.5, 1.82, fill=WHITE, line=BLUE, lw=0.5)
L(s21, [
    "• DCP=0% → 不是家長問題，是SOP問題",
    "• 建立「課後10分鐘必跟進」動作固化",
    "• 1對1陪訪練單，拆解逼單動作細節",
    "• 余子龍首撥間隔0.99h → 標杆參考",
    "• DCP率×應到課率×轉化率 = 指標鐵三角",
], 0.45, 3.08, 4.2, ds=10)

R(s21, 5.1, 2.65, 4.6, 0.38, fill=ORANGE)
T(s21, "指標關聯鏈", 5.25, 2.68, 4.3, 0.3, sz=12, bold=True, color=WHITE)
R(s21, 5.1, 3.03, 4.6, 1.82, fill=RGBColor(0xFF,0xF8,0xF0), line=ORANGE, lw=0.5)
L(s21, [
    "約課數 → 到課數 → 轉化數 → 報名數",
    "  (CC控)      (DCP率)    (跟進)      (GMV)",
], 5.25, 3.15, 4.4, ds=11)

metrics = [("DCP率","≥20%"),("應到課率","≥75%"),("到課轉化率","≥25%"),("首撥間隔","<2h"),("T+0/T+1/T+2","≥30%")]
R(s21, 0.3, 5.0, 9.4, 0.35, fill=DARK)
T(s21, "核心指標達標標準", 0.45, 5.03, 9.1, 0.28, sz=12, bold=True, color=WHITE)
x = 0.3
for name, std in metrics:
    R(s21, x, 5.4, 1.8, 0.3, fill=WHITE, line=BLUE, lw=0.5)
    T(s21, name, x+0.05, 5.42, 1.0, 0.25, sz=10, bold=True, color=BLUE)
    T(s21, std, x+1.0, 5.42, 0.75, 0.25, sz=10, bold=True, color=DARK)
    x += 1.9

# ═══════════════════════════════════════════════════════════════
# SLIDE 22: 銷售三性 + 死單破解
# ═══════════════════════════════════════════════════════════════
s22 = prs.slides.add_slide(blank)
R(s22, 0, 0, 10, 5.7, fill=WHITE)
SecNum(s22, "03")
T(s22, "核心認知②：銷售方法論", 1.1, 0.18, 8.5, 0.55, sz=20, bold=True, color=DARK)
T(s22, "三性話術 x 決策人判斷 x 死單破解", 1.1, 0.7, 8.5, 0.35, sz=11, color=GRAY)
R(s22, 0.3, 1.08, 9.4, 0.05, fill=BLUE)

R(s22, 0.3, 1.2, 9.4, 0.38, fill=RGBColor(0xFF,0xF5,0xF5))
L(s22, [("三性核心：「家長為什麼要現在報名？為什麼一定要報你們？」", True, RED, 12)], 0.45, 1.25, 9.1, ds=12)

xs = [
    (RED, "① 重要性", ["「Band 1和Band 3差距有多大？Band 1", "一屆20幾人考上港大，Band 3可能冇一個」", "「3-6歲大腦黃金期，投資效果將來3-5倍」"]),
    (ORANGE, "② 緊迫性", ["「K3面試：圖形推理、排序題現在就要準備」", "「呈分試小五下學期開始，數學權重最高」", "「現在不學，到時臨急抱佛腳就太遲了」"]),
    (GREEN, "③ 有效性", ["「50萬付費學員驗證效果，靠的是口碑」", "「我們不是普通補習，而是培養思維能力」", "「見到陌生題目唔會驚，呢個先係最值錢的」"]),
]
x = 0.3
for color, title, items in xs:
    R(s22, x, 1.68, 3.0, 0.35, fill=color)
    T(s22, title, x+0.1, 1.71, 2.8, 0.28, sz=12, bold=True, color=WHITE)
    R(s22, x, 2.03, 3.0, 0.95, fill=WHITE, line=color, lw=0.5)
    L(s22, items, x+0.1, 2.08, 2.8, ds=10)
    x += 3.2

R(s22, 0.3, 3.15, 4.5, 0.38, fill=BLUE)
T(s22, "決策人判斷三步", 0.45, 3.18, 4.2, 0.3, sz=12, bold=True, color=WHITE)
dm = [
    ("第一步：開場判斷", "「今日媽咪定爹哋陪小朋友上課？」判斷誰是決策者"),
    ("第二步：協調評估", "「爹哋主要關心效果/時間/價格？」"),
    ("第三步：主動跟進", "「我可以今晚打電話俾爹哋介紹課程」"),
]
R(s22, 0.3, 3.53, 4.5, 1.42, fill=WHITE, line=BLUE, lw=0.5)
y = 3.58
for title, content in dm:
    T(s22, title, 0.45, y, 4.2, 0.25, sz=10, bold=True, color=BLUE)
    T(s22, content, 0.45, y+0.22, 4.2, 0.22, sz=10, color=DARK)
    y += 0.47

R(s22, 5.1, 3.15, 4.6, 0.38, fill=RED)
T(s22, "「考慮下」死單破解五步", 5.25, 3.18, 4.3, 0.3, sz=12, bold=True, color=WHITE)
dl = [
    ("① 真誠問",   "「如果呢個問題能解決，你會考慮報名嗎？」"),
    ("② 舉例子",   "「有家長話考慮，我解答三個問題後當場報了」"),
    ("③ 低風險鎖定", "「建議先報短期，4節課鑑賞期，唔滿意可以退」"),
    ("④ 封殺退路", "「今日報名可以鎖定今個月優惠名額」"),
    ("⑤ 鎖定時間", "「今晚發課程總結，聽晚我再打俾你」"),
]
R(s22, 5.1, 3.53, 4.6, 1.42, fill=WHITE, line=RED, lw=0.5)
y = 3.58
for title, content in dl:
    T(s22, title, 5.25, y, 4.3, 0.22, sz=10, bold=True, color=RED)
    T(s22, content, 5.25, y+0.21, 4.3, 0.22, sz=10, color=DARK)
    y += 0.29

# ═══════════════════════════════════════════════════════════════
# SLIDE 23: 香港升學課程對照
# ═══════════════════════════════════════════════════════════════
s23 = prs.slides.add_slide(blank)
R(s23, 0, 0, 10, 5.7, fill=WHITE)
SecNum(s23, "03")
T(s23, "核心認知③：香港升學 x 課程對照", 1.1, 0.18, 8.5, 0.55, sz=20, bold=True, color=DARK)
T(s23, "家長高頻問題：「你哋和學校學的一樣嗎？」", 1.1, 0.7, 8.5, 0.35, sz=11, color=GRAY)
R(s23, 0.3, 1.08, 9.4, 0.05, fill=BLUE)

R(s23, 0.3, 1.2, 9.4, 0.5, fill=LTBLUE)
L(s23, [
    ("標準答法：「我們的課程和香港學校同步，但更系統、更超前。", False, DARK, 11),
    ("香港學校教什麼我們都有，而且我們教的是方法，不只是計算。比如P1，我們S4已經學破十法。」", False, DARK, 11),
], 0.45, 1.25, 9.1, ds=11)

for hdr,lx,w in [("香港年級",0.3,2.3),("豌豆級別",2.65,1.8),("香港學校內容",4.5,2.8),("豌豆領先點",7.35,2.35)]:
    R(s23, lx, 1.85, w, 0.38, fill=BLUE)
    T(s23, hdr, lx+0.08, 1.88, w-0.12, 0.3, sz=11, bold=True, color=WHITE)

rows=[("K1-K2","S1-S2","10以內數認知、比較大小","更系統，有推理維度"),("K3","S2-S3","20以內數感、基本加減","超前1年"),("P1","S3-S4","10-100以內計算","破十法、超前1年"),("P2","S5-S6","乘除法、分數初步","超前且有奧數維度"),("P3+","S7-S9","備考呈分試/港澳盃/華夏盃","奧數/面試準備")]
y=2.28
for i,(hk,wz,hk_c,wz_a) in enumerate(rows):
    bg=RGBColor(0xF0,0xF5,0xFF) if i%2==0 else WHITE
    for lx,w,text,lc in [(0.3,2.3,hk,DARK),(2.65,1.8,wz,BLUE),(4.5,2.8,hk_c,DARK),(7.35,2.35,wz_a,GREEN)]:
        R(s23, lx, y, w, 0.42, fill=bg)
        T(s23, text, lx+0.08, y+0.06, w-0.12, 0.32, sz=10, color=lc)
    y+=0.44

R(s23, 0.3, 4.55, 9.4, 0.55, fill=YELLOW)
L(s23, [("教練工作價值：判斷家長需求層次 -> 對應課程推薦 -> 精準逼單位點 -> 提升DCP率", True, DARK, 12)], 0.45, 4.6, 9.1, ds=12)

# ═══════════════════════════════════════════════════════════════
# SLIDE 24: 港澳競品差異化
# ═══════════════════════════════════════════════════════════════
s24 = prs.slides.add_slide(blank)
R(s24, 0, 0, 10, 5.7, fill=WHITE)
SecNum(s24, "03")
T(s24, "核心認知④：港澳競品差異化地圖", 1.1, 0.18, 8.5, 0.55, sz=20, bold=True, color=DARK)
T(s24, "了解同行 -> 知道我們的獨特價值 -> 教練時精準切入", 1.1, 0.7, 8.5, 0.35, sz=11, color=GRAY)
R(s24, 0.3, 1.08, 9.4, 0.05, fill=BLUE)
R(s24, 0.3, 1.2, 9.4, 0.42, fill=YELLOW)
L(s24, [("核心差異口徑：「我們不是普通補習，而是培養思維能力和學習習慣。」", True, DARK, 12)], 0.45, 1.25, 9.1, ds=12)

for lx,w,hdr in [(0.3,1.8,"競品"),(2.2,3.6,"特點"),(5.9,3.8,"我們的切入點")]:
    R(s24, lx, 1.72, w, 0.38, fill=DARK)
    T(s24, hdr, lx+0.1, 1.75, w-0.15, 0.3, sz=11, bold=True, color=WHITE)

competitors=[("學而思","粵語+普通話、面授/線上、12-15人、9200-11500港幣/期","課程涵蓋校內+思維+奧數，師資收費統一"),("MathConcept","粵語面授、6人小班、8節/期、1900-2900港幣","完整測評體系，三對一專屬服務"),("學林教育","粵語面授、700-950港幣/月","趣味性更強，超級飛俠IP寓教於樂"),("智趣小博士","粵語面授、4人小班、12節/月、5980-6580港幣","上課時間更靈活，三對一服務")]
y=2.15
for i,(name,features,script) in enumerate(competitors):
    bg=RGBColor(0xF8,0xF8,0xF8) if i%2==0 else WHITE
    for lx,w,text,lc in [(0.3,1.8,name,BLUE),(2.2,3.6,features,DARK),(5.9,3.8,script,GREEN)]:
        R(s24, lx, y, w, 0.6, fill=bg)
        T(s24, text, lx+0.08, y+0.05, w-0.12, 0.52, sz=10, color=lc)
    y+=0.62

R(s24, 0.3, 4.72, 9.4, 0.55, fill=LTBLUE, line=BLUE, lw=0.5)
L(s24, [("教練工作意義：當CC說「家長說貴/說考慮」時 -> 先問清家長比較的是哪個同行 -> 對應我們的獨特價值話術", False, DARK, 11)], 0.45, 4.77, 9.1, ds=11)

# ═══════════════════════════════════════════════════════════════
# SLIDE 25: 我的總結
# ═══════════════════════════════════════════════════════════════
s25 = prs.slides.add_slide(blank)
R(s25, 0, 0, 10, 5.7, fill=WHITE)
SecNum(s25, "03")
T(s25, "我的總結與未來行動方向", 1.1, 0.18, 8.5, 0.55, sz=20, bold=True, color=DARK)
T(s25, "瑞瑞 · 2026-05-13", 1.1, 0.7, 8.5, 0.35, sz=11, color=GRAY)
R(s25, 0.3, 1.08, 9.4, 0.05, fill=BLUE)

summaries=[
    (BLUE,"A  今日掌握",["DCP率核心邏輯（動作 > 能力）","分渠道分客戶報價策略","香港課程對照表（S1-S9 × K1-P3）","銷售三性話術框架","死單破解五步","港澳四大競品差異化切入點","指標體系（DCP/應到課/轉化率）"]),
    (ORANGE,"B  待深化",["真實成交案例積累（需主管提供）","教練對話框架（skill安裝中）","不同客戶類型的逼單節奏把控","二三次跟進的電話術演練","港澳家長決策鏈深度認知"]),
    (GREEN,"C  團隊教練方向",["劉金雅GMV=0：問題診斷 + 教練對話","DCP率全線提升：SOP建立 + 陪訪練單","指標落後CC：橫比分析 + 針對性干預","每月業績差距：根因分析 + 行動清單"]),
]
x=0.3
for color,title,items in summaries:
    R(s25, x, 1.2, 3.0, 0.38, fill=color)
    T(s25, title, x+0.1, 1.23, 2.8, 0.3, sz=12, bold=True, color=WHITE)
    R(s25, x, 1.58, 3.0, 3.2, fill=WHITE, line=color, lw=0.5)
    y=1.65
    for item in items:
        T(s25, "• "+item, x+0.12, y, 2.75, 0.28, sz=10, color=DARK)
        y+=0.38
    x+=3.25

print(f'After adding slides: {len(prs.slides)}')

# ═══════════════════════════════════════════════════════════════
# XML REORDER
# Original: 31 slides (indices 0-30)
# New slides added: 14 (slides 12-25 in new content)
# Total before reorder: 45
# Target order:
#   0-10:   original slides 1-11 (Skills + FAQ intro)
#   11-12:  new FAQ merged (slides 12-13)
#   13-16:  original slides 14-17 (Skills detail)
#   17-24:  new learning slides (18-25)
#   25-26:  同事性格 (updated)
#   27-31:  original slides 28-32 (未來規劃+多謝)
# ═══════════════════════════════════════════════════════════════
NS_P = 'http://schemas.openxmlformats.org/presentationml/2006/main'
NS_R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
sldIdLst = prs.part._element.find('.//{%s}sldIdLst' % NS_P)
all_ids = list(sldIdLst)
print(f'XML count before reorder: {len(all_ids)}')
# all_ids[0-10]:   original slides 1-11
# all_ids[11-16]:  original slides 12-17 (old FAQ cases) -> DELETE
# all_ids[17-23]:  original slides 18-24 (old course content) -> DELETE
# all_ids[24-30]:  original slides 25-31 (同事+未來) -> KEEP
# all_ids[31-44]:  new slides (14 slides)

new_order = list(all_ids[:11])  # 0-10: original 1-11
# 11-12: new FAQ merged
new_order.append(all_ids[31])  # FAQ slide 1
new_order.append(all_ids[32])  # FAQ slide 2
# 13-16: original slides 14-17 (keep)
for i in range(13, 17):
    new_order.append(all_ids[i])
# 17-24: new learning (18-25 in new content = indices 33-40 in all_ids)
for i in range(33, 41):
    new_order.append(all_ids[i])
# 25-26: original 同事 (slides 25-26 = indices 24-25 in all_ids)
for i in range(24, 26):
    new_order.append(all_ids[i])
# 27-31: original 未來規劃+多謝 (slides 27-31 = indices 26-30)
for i in range(26, 31):
    new_order.append(all_ids[i])

print(f'New order count: {len(new_order)}')

for sldId in list(sldIdLst):
    sldIdLst.remove(sldId)
for sldId in new_order:
    sldIdLst.append(sldId)

# Fix section header texts
D_NS = 'http://schemas.openxmlformats.org/drawingml/2006/main'
def fix_text(sldId_elem, old_str, new_str):
    try:
        r = sldId_elem.get('{%s}id' % NS_R)
        sp = prs.part.related_part(r)._element
        for t in sp.iter('{%s}t' % D_NS):
            if t.text and old_str in t.text:
                t.text = t.text.replace(old_str, new_str)
                return True
    except: pass
    return False

fix_text(new_order[15], '04', '04 同事性格觀察')
fix_text(new_order[19], '05', '05 未來規劃')

prs.save(OUTPUT)
print(f'Saved. Final: {len(prs.slides)} slides')
