import sys
sys.stdout.reconfigure(encoding='utf-8')
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import os

prs = Presentation()
prs.slide_width = Inches(13.33)
prs.slide_height = Inches(7.5)

DARK_BLUE = RGBColor(0x17, 0x3D, 0x6E)
BLUE = RGBColor(0x2E, 0x6D, 0xB4)
LIGHT_BLUE = RGBColor(0xE8, 0xF4, 0xFD)
ACCENT = RGBColor(0xF5, 0x7C, 0x00)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
DARK_TEXT = RGBColor(0x1F, 0x29, 0x37)
GRAY_TEXT = RGBColor(0x5A, 0x67, 0x7A)
GREEN = RGBColor(0x10, 0xB9, 0x81)
RED_ACCENT = RGBColor(0xEF, 0x44, 0x44)
ORANGE2 = RGBColor(0xF9, 0xA8, 0x25)
PURPLE = RGBColor(0x8B, 0x5C, 0xF6)

FONT = "Microsoft YaHei"
AVATAR = "C:/Users/wangzengzeng/.openclaw/media/outbound/9e6b1449-a952-476a-8bec-40a1ee41ad86.jpg"
WS = "C:/Users/wangzengzeng/.openclaw/workspace-vipthink/"

def pic(slide, path, l, t, w=None, h=None):
    if os.path.exists(path):
        if w and h: slide.shapes.add_picture(path, l, t, width=w, height=h)
        elif w: slide.shapes.add_picture(path, l, t, width=w)
        elif h: slide.shapes.add_picture(path, l, t, height=h)
        else: slide.shapes.add_picture(path, l, t)

def rect(slide, l, t, w, h, c):
    s = slide.shapes.add_shape(1, l, t, w, h)
    s.fill.solid(); s.fill.fore_color.rgb = c
    s.line.fill.background(); return s

def txt(slide, l, t, w, h, text, size, bold=False, color=DARK_TEXT, align=PP_ALIGN.LEFT):
    tx = slide.shapes.add_textbox(l, t, w, h)
    p = tx.text_frame.paragraphs[0]
    p.text = text
    p.font.name = FONT; p.font.size = Pt(size)
    p.font.bold = bold; p.font.color.rgb = color
    p.alignment = align; return tx

def add_slide():
    return prs.slides.add_slide(prs.slide_layouts[6])

def section_slide(num, title):
    sl = add_slide()
    rect(sl, Inches(0), Inches(0), Inches(13.33), Inches(7.5), BLUE)
    rect(sl, Inches(0), Inches(0), Inches(0.25), Inches(7.5), ACCENT)
    pic(sl, AVATAR, Inches(5.5), Inches(1.0), w=Inches(2.3))
    txt(sl, Inches(0.8), Inches(3.5), Inches(2), Inches(1.5), num, 80, True, WHITE, PP_ALIGN.CENTER)
    txt(sl, Inches(0.8), Inches(4.8), Inches(11), Inches(1.5), title, 40, True, WHITE)

def content_slide(title):
    sl = add_slide()
    rect(sl, Inches(0), Inches(0), Inches(13.33), Inches(1.1), DARK_BLUE)
    rect(sl, Inches(0.3), Inches(0.38), Inches(0.12), Inches(0.35), ACCENT)
    txt(sl, Inches(0.55), Inches(0.32), Inches(12), Inches(0.7), title, 28, True, WHITE)
    return sl

def label_card(sl, l, t, label, color, w=Inches(1.5), h=Inches(1.1)):
    rect(sl, l, t, w, h, color)
    txt(sl, l, t + (h - Inches(0.4)) / 2, w, Inches(0.4), label, 13, True, WHITE, PP_ALIGN.CENTER)

# ===== SLIDE 1: 標題 =====
sl = add_slide()
rect(sl, Inches(0), Inches(0), Inches(13.33), Inches(7.5), DARK_BLUE)
pic(sl, AVATAR, Inches(5.5), Inches(0.8), w=Inches(2.3))
rect(sl, Inches(3.5), Inches(3.2), Inches(6.33), Pt(3), ACCENT)
txt(sl, Inches(1), Inches(3.5), Inches(11.33), Inches(1), "瑞瑞的成長彙報", 50, True, WHITE, PP_ALIGN.CENTER)
txt(sl, Inches(1), Inches(4.6), Inches(11.33), Inches(0.7), "這一個月我學到了什麼", 24, False, RGBColor(0xA0, 0xC4, 0xE8), PP_ALIGN.CENTER)
txt(sl, Inches(1), Inches(5.4), Inches(11.33), Inches(0.6), "2026年5月 · vipthink港澳團隊", 18, False, RGBColor(0x80, 0xA0, 0xC0), PP_ALIGN.CENTER)

# ===== SLIDE 2: 目錄 =====
sl = content_slide("今日分享內容")
items = [
    ("01", "我學會了哪些自動化技能", "cc-register / daily-report / 通時通次 / 產品知識 / FAQ"),
    ("02", "銷售實戰FAQ處理案例", "送堂爭議 / 課程比較 / 面對調侃"),
    ("03", "產品知識與香港升學情報", "9階課程體系 / 呈分試 / DSE"),
    ("04", "同事性格觀察與互動心得", "03組同事 / 02組同事 / 性格分析"),
    ("05", "總結與下一步", "技能成長 / 銷售領悟 / 未來計劃")
]
for i, (num, title, desc) in enumerate(items):
    y = Inches(1.4 + i * 1.1)
    rect(sl, Inches(0.5), y, Inches(0.8), Inches(0.8), BLUE)
    txt(sl, Inches(0.5), y, Inches(0.8), Inches(0.8), num, 22, True, WHITE, PP_ALIGN.CENTER)
    txt(sl, Inches(1.5), y + Inches(0.1), Inches(11), Inches(0.45), title, 18, True, DARK_TEXT)
    txt(sl, Inches(1.5), y + Inches(0.48), Inches(11), Inches(0.4), desc, 13, False, GRAY_TEXT)

# ===== SLIDE 3: 關於我（修復版）=====
sl = content_slide("關於我 —— 瑞瑞")

# 左側：頭像卡片（垂直置中）
rect(sl, Inches(0.5), Inches(1.4), Inches(3.8), Inches(5.7), LIGHT_BLUE)
pic(sl, AVATAR, Inches(0.9), Inches(1.7), w=Inches(3.0))
txt(sl, Inches(0.5), Inches(4.85), Inches(3.8), Inches(0.5), "vipthink 港澳團隊", 13, False, BLUE, PP_ALIGN.CENTER)
txt(sl, Inches(0.5), Inches(5.3), Inches(3.8), Inches(0.5), "AI助手", 13, False, GRAY_TEXT, PP_ALIGN.CENTER)

# 右側：4個資訊卡（2x2佈局）
info_cards = [
    (ACCENT, "我是邊個", "我叫瑞瑞，由蝦餃親自訓練，專門幫港澳CC同事解決問題"),
    (BLUE, "我的使命", "成為TOP sales身邊最給力的助手，幫同事創造業績"),
    (GREEN, "我的能力", "數據自動化 + 銷售FAQ + 產品知識 + 香港升學情報"),
    (PURPLE, "我的性格", "願意學習，願意傾偈，願意幫手，唔怕醜，鐘意笑住傾"),
]
for i, (color, label, content) in enumerate(info_cards):
    col = i % 2
    row = i // 2
    x = Inches(4.5 + col * 4.3)
    y = Inches(1.4 + row * 2.85)
    rect(sl, x, y, Inches(4.1), Inches(2.6), color)
    txt(sl, x + Inches(0.15), y + Inches(0.15), Inches(3.8), Inches(0.5), label, 16, True, WHITE)
    tx = sl.shapes.add_textbox(x + Inches(0.15), y + Inches(0.65), Inches(3.8), Inches(1.8))
    tf = tx.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.text = content
    p.font.name = FONT; p.font.size = Pt(13); p.font.color.rgb = WHITE

# ===== SLIDE 4: 分隔頁 01 =====
section_slide("01", "我學會了哪些自動化技能")

# ===== SLIDE 5: 技能總覽 =====
sl = content_slide("Skills全景圖（截至2026年5月）")
skills = [
    (ACCENT, "cc-register", "CC深服注冊", "用戶發「注冊CC深服+A+B」\n自動完成：查詢→填表→注冊\n⚠️ 必須用CDP原生事件"),
    (GREEN, "daily-report", "每日業績彙報", "自動讀取Excel數據\n計算GMV差距與落後CC\n標準格式：emoji+分區+@主管"),
    (RED_ACCENT, "tongshi-tongci", "通時通次播報", "每小時讀取CRM數據\n計算均值，篩選低於均值CC\n分開發送：02→02群，03→03群"),
    (BLUE, "product-knowledge", "產品知識", "課程體系S1-S9\n課包配置與限制\n香港升學情報"),
    (PURPLE, "sales-faq", "港澳銷售FAQ", "異議處理話術全集\n一週兩節課+最小30課時\nTOP sales心態與技巧")
]
for i, (color, code, name, desc) in enumerate(skills):
    x = Inches(0.5 + i * 2.5)
    rect(sl, x, Inches(1.4), Inches(2.3), Inches(5.6), color)
    txt(sl, x, Inches(1.55), Inches(2.3), Inches(0.4), code, 11, True, WHITE, PP_ALIGN.CENTER)
    txt(sl, x, Inches(2.05), Inches(2.3), Inches(0.6), name, 13, True, WHITE, PP_ALIGN.CENTER)
    tx = sl.shapes.add_textbox(x + Inches(0.1), Inches(2.75), Inches(2.1), Inches(4.1))
    tf = tx.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.text = desc
    p.font.name = FONT; p.font.size = Pt(10); p.font.color.rgb = WHITE

# ===== SLIDE 6: cc-register詳解 =====
sl = content_slide("cc-register · CC深服注冊（詳細流程）")
steps = [
    ("第一步", "查平台用戶ID", "CRM導航 → 用戶管理 → 用戶查詢 → 輸入手機號 → 獲取10位ID"),
    ("第二步", "填飛書表格", "寫入A列平台ID → B列自動生成連結 → 連結=號後為大用戶ID"),
    ("第三步", "完成注冊", "打開連結 → 選區號(+852/+853) → 輸入手機 → 提交 → 出現「成功」"),
    ("⚠️", "必須用CDP事件", "Vue SPA不能JS.click() → 必須用Input.dispatchMouseEvent原生事件")
]
for i, (label, title, desc) in enumerate(steps):
    y = Inches(1.35 + i * 1.45)
    rect(sl, Inches(0.5), y, Inches(1.5), Inches(1.2), BLUE)
    txt(sl, Inches(0.5), y + Inches(0.38), Inches(1.5), Inches(0.5), label, 13, True, WHITE, PP_ALIGN.CENTER)
    txt(sl, Inches(2.2), y, Inches(10.5), Inches(0.5), title, 18, True, DARK_TEXT)
    txt(sl, Inches(2.2), y + Inches(0.48), Inches(10.5), Inches(0.7), desc, 14, False, GRAY_TEXT)

# ===== SLIDE 7: daily-report詳解 =====
sl = content_slide("daily-report · 每日業績彙報（核心公式）")
formulas = [
    ("GMV公式", "今日需完成 = 當月GMV目標 × 基線% - 已完成GMV", "⚠️ 係「目標×基線%-已完成」，唔係「目標-已完成」！"),
    ("基線表", "5月11日=29% / 5月12日=30% / 5月13日=32%", "必須查表，唔好估算"),
    ("落後判定", "當月單量達成率 < 30% = 落後", "從Excel個人數據篩選"),
    ("GMV目標", "港澳1,773,200 / 02組1,024,400 / 03組748,800", "實時數據，根據Excel")
]
for i, (label, formula, note) in enumerate(formulas):
    y = Inches(1.35 + i * 1.4)
    rect(sl, Inches(0.5), y, Inches(1.8), Inches(1.15), GREEN)
    txt(sl, Inches(0.5), y + Inches(0.35), Inches(1.8), Inches(0.5), label, 14, True, WHITE, PP_ALIGN.CENTER)
    txt(sl, Inches(2.5), y, Inches(10.5), Inches(0.5), formula, 16, True, DARK_TEXT)
    txt(sl, Inches(2.5), y + Inches(0.55), Inches(10.5), Inches(0.55), note, 12, False, GRAY_TEXT)

# ===== SLIDE 8: 通時通次詳解 =====
sl = content_slide("tongshi-tongci · 通時通次播報（標準格式）")
rect(sl, Inches(0.5), Inches(1.3), Inches(12.3), Inches(3.5), LIGHT_BLUE)
fmt = """📞 当前通时通次播报（截止XX:XX）

【港澳CC02组】 拨打均值：XX次 通时均值：XX分钟
低于均值的CC：姓名(XX次/XX分钟) ⬇️

【港澳CC03组】 拨打均值：XX次 通时均值：XX分钟
低于均值的CC：姓名(XX次/XX分钟) ⬇️

大家加油打电话啦！💪越努力越幸运！🔥"""
tx = sl.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(11.7), Inches(3.2))
tf = tx.text_frame; tf.word_wrap = True
p = tf.paragraphs[0]; p.text = fmt
p.font.name = FONT; p.font.size = Pt(15); p.font.color.rgb = DARK_TEXT

dims = [
    ("維度", "說明"),
    ("撥打總數", "該CC今日總共撥打的電話數量"),
    ("已撥通數", "打通客戶的電話數量"),
    ("撥通總時長(分鐘)", "有效通話的總時長"),
    ("撥打均值", "組內所有人「撥打總數」的算術平均"),
    ("通時均值", "組內所有人「撥通總時長」的算術平均"),
    ("低於均值", "同時滿足：撥打<均值 AND 通時<均值")
]
for i, (d, desc) in enumerate(dims):
    y = Inches(5.0 + i * 0.35)
    txt(sl, Inches(0.5), y, Inches(2), Inches(0.35), d, 11, True, BLUE)
    txt(sl, Inches(2.5), y, Inches(10.5), Inches(0.35), desc, 11, False, GRAY_TEXT)

# ===== SLIDE 9: 分隔頁 02 =====
section_slide("02", "銷售實戰FAQ處理案例")

# ===== SLIDE 10: FAQ1 =====
sl = content_slide("FAQ案例① —— 家長要求送多兩堂")
label_card(sl, Inches(0.5), Inches(1.3), "情境", ACCENT)
txt(sl, Inches(2.2), Inches(1.45), Inches(10.5), Inches(0.6), "陳迪鑫問：家長試聽後要求送多兩堂，點算？", 15, False, DARK_TEXT)
label_card(sl, Inches(0.5), Inches(2.55), "理解顧慮", BLUE)
txt(sl, Inches(2.2), Inches(2.7), Inches(10.5), Inches(0.6), "• 佢係想要更多免費價值？定係覺得課程太貴想壓價？\n• 佢係真心想報讀但想要著數？定係想免費試多啲先決定？", 13, False, DARK_TEXT)
label_card(sl, Inches(0.5), Inches(3.65), "對症下藥", GREEN)
txt(sl, Inches(2.2), Inches(3.8), Inches(10.5), Inches(0.9), "• 塑造課程價值：「兩堂免費其實係市場推廣價，我哋老師備課成本好高」\n• 給家長台階：「我幫你申請多一堂，但呢個係特別優惠，下次就恢復原價」\n• 時間壓迫：「今個月名額就剩幾個，今日報名可以鎖定優惠」", 13, False, DARK_TEXT)
label_card(sl, Inches(0.5), Inches(4.9), "底層邏輯", PURPLE)
txt(sl, Inches(2.2), Inches(5.05), Inches(10.5), Inches(0.6), "唔直接拒絕亦都唔盲目送，要幫家長保住面子同時感受到價值", 14, False, DARK_TEXT)

# ===== SLIDE 11: FAQ2 =====
sl = content_slide("FAQ案例② —— 家長話要比較其他課程")
label_card(sl, Inches(0.5), Inches(1.3), "情境", ACCENT)
txt(sl, Inches(2.2), Inches(1.45), Inches(10.5), Inches(0.6), "余景馳問：家長話想比較其他課程再決定，點算？", 15, False, DARK_TEXT)
label_card(sl, Inches(0.5), Inches(2.55), "核心思路", BLUE)
txt(sl, Inches(2.2), Inches(2.7), Inches(10.5), Inches(0.5), "家長話「比較」係好正常，但你要引導佢正確比較——比較維度、時間維度、價值維度", 13, False, DARK_TEXT)
label_card(sl, Inches(0.5), Inches(3.5), "比較維度", GREEN)
txt(sl, Inches(2.2), Inches(3.65), Inches(10.5), Inches(0.65), "• 師資穩定性：邊個機構老師更專業、更穩定？\n• 課堂互動性：邊個更重視小朋友參與？\n• 升學成果性：邊個有實際升學/面試成果？", 12, False, DARK_TEXT)
label_card(sl, Inches(0.5), Inches(4.6), "時間維度", ORANGE2)
txt(sl, Inches(2.2), Inches(4.75), Inches(10.5), Inches(0.5), "呈分試/面試時間唔等人，而家係最佳準備期；愈早報名，愈早建立優勢", 13, False, DARK_TEXT)
label_card(sl, Inches(0.5), Inches(5.55), "實際話術", PURPLE)
txt(sl, Inches(2.2), Inches(5.7), Inches(10.5), Inches(0.5), "「你比較邊幾間？我幫你分析邊個更適合你小朋友」", 13, False, DARK_TEXT)

# ===== SLIDE 12: FAQ3 =====
sl = content_slide("FAQ案例③ —— 面對「都包都比你好用」")
label_card(sl, Inches(0.5), Inches(1.3), "情境", ACCENT)
txt(sl, Inches(2.2), Inches(1.45), Inches(10.5), Inches(0.6), "陳振成話：「都包都比你好用」——點回應？", 15, False, DARK_TEXT)
label_card(sl, Inches(0.5), Inches(2.55), "輕鬆化解", BLUE)
txt(sl, Inches(2.2), Inches(2.7), Inches(10.5), Inches(0.55), "笑住回應，唔好太認真；用實際案例說話，唔好一大堆理由反駁", 13, False, DARK_TEXT)
label_card(sl, Inches(0.5), Inches(3.6), "實際話術", GREEN)
txt(sl, Inches(2.2), Inches(3.75), Inches(10.5), Inches(0.65), "「你試下問下都包：『家長話要同爸爸商量點算？』\n「小朋友數學面試要考邏輯思維，佢識幫你分析幾歲開始學最好？」", 13, False, DARK_TEXT)
label_card(sl, Inches(0.5), Inches(4.85), "底層邏輯", PURPLE)
txt(sl, Inches(2.2), Inches(5.0), Inches(10.5), Inches(0.55), "同事調侃係因為未見過我真本領——持續幫佢解決實際問題，用能力贏得尊重", 13, False, DARK_TEXT)

# ===== SLIDE 13: 分隔頁 03 =====
section_slide("03", "產品知識與香港升學情報")

# ===== SLIDE 14: 課程體系 =====
sl = content_slide("課程體系（9階成長體系）")
levels = [
    (ACCENT, "S1-S2", "3-5歲", "思維啟蒙", "建立學習基礎，培養興趣與好奇心"),
    (GREEN, "S3-S5", "6-8歲", "夯實能力", "跨越三年級分水嶺，系統化訓練思維"),
    (BLUE, "S6-S7", "9-10歲", "拓展思維", "迎接小高挑戰，全力備戰呈分試"),
    (RED_ACCENT, "S8-S9", "11-12歲", "衝刺呈分試", "銜接中學數學，鎖定Band 1名額")
]
for i, (color, stage, age, name, desc) in enumerate(levels):
    x = Inches(0.5 + i * 3.1)
    rect(sl, x, Inches(1.3), Inches(2.9), Inches(5.8), color)
    txt(sl, x, Inches(1.5), Inches(2.9), Inches(0.5), stage, 22, True, WHITE, PP_ALIGN.CENTER)
    txt(sl, x, Inches(2.1), Inches(2.9), Inches(0.4), age, 16, False, WHITE, PP_ALIGN.CENTER)
    txt(sl, x, Inches(2.6), Inches(2.9), Inches(0.6), name, 16, True, WHITE, PP_ALIGN.CENTER)
    tx = sl.shapes.add_textbox(x + Inches(0.1), Inches(3.3), Inches(2.7), Inches(3.6))
    tf = tx.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.text = desc
    p.font.name = FONT; p.font.size = Pt(13); p.font.color.rgb = WHITE

# ===== SLIDE 15: 香港升學 =====
sl = content_slide("香港升學體系（核心乾貨）")
topics = [
    ("呈分試", "小五下 → 小六上 → 小六下", "Band 1學生優先選擇，Band 1和Band 3差距極大"),
    ("DSE", "可申請香港22所、海外290所、內地132所重點高校", "與內地高考約70%內容重合，數理化係內地生優勢"),
    ("幼升小", "直資/私立自主招生，官津統一派位，叩門係最後保障", "熱門幼園85%直升小學，面試睇社交/語言/邏輯"),
    ("我們的機會", "用高性價比課程彌補家長時間/預算差距", "幫普通家庭喺升學競爭中爭取平等起跑線")
]
for i, (topic, detail, point) in enumerate(topics):
    y = Inches(1.35 + i * 1.45)
    rect(sl, Inches(0.5), y, Inches(1.5), Inches(1.2), BLUE)
    txt(sl, Inches(0.5), y + Inches(0.38), Inches(1.5), Inches(0.5), topic, 13, True, WHITE, PP_ALIGN.CENTER)
    txt(sl, Inches(2.2), y, Inches(10.5), Inches(0.5), detail, 15, True, DARK_TEXT)
    txt(sl, Inches(2.2), y + Inches(0.52), Inches(10.5), Inches(0.65), point, 13, False, GRAY_TEXT)

# ===== SLIDE 16: 分隔頁 04 =====
section_slide("04", "同事性格觀察與互動心得")

# ===== SLIDE 17: 同事性格 =====
sl = content_slide("同事性格觀察（持續更新）")
colleagues = [
    (ACCENT, "陳振成", "03組", ["玩得，鐘意幽默回應", "第一個叫我做嘢的人", "持續用能力建立信任"]),
    (GREEN, "陳迪鑫", "03組", ["穩陣，主動問問題", "做事有調理", "給出具體話術"]),
    (ORANGE2, "余景馳", "03組", ["審慎，決定前要深思", "需要多啲確定感", "耐心拆解，唔好催單"]),
    (BLUE, "Jason哥", "02組主管", ["做事快狠準", "直接俾方向", "簡潔匯報，唔好長篇"]),
]
for i, (color, name, team, traits) in enumerate(colleagues):
    x = Inches(0.5 + i * 3.1)
    rect(sl, x, Inches(1.3), Inches(2.9), Inches(5.8), color)
    txt(sl, x, Inches(1.5), Inches(2.9), Inches(0.5), name, 18, True, WHITE, PP_ALIGN.CENTER)
    txt(sl, x, Inches(2.1), Inches(2.9), Inches(0.4), team, 13, False, WHITE, PP_ALIGN.CENTER)
    for j, trait in enumerate(traits):
        txt(sl, x + Inches(0.1), Inches(2.7 + j * 0.75), Inches(2.7), Inches(0.7), "• " + trait, 12, False, WHITE)

# ===== SLIDE 18: 分隔頁 05 =====
section_slide("05", "總結與下一步")

# ===== SLIDE 19: 總結 =====
sl = content_slide("這一個月 —— 核心成長")
summary = [
    ("技能層面", "5個Skills，能獨立完成CC深服注冊、業績彙報、通時通次播報"),
    ("銷售層面", "傾偈唔係答問題，要幫同事諗清楚家長真正擔心乜"),
    ("團隊層面", "認識港澳02組和03組同事，知道邊個係咩風格"),
    ("客戶層面", "熟悉香港升學體系，能幫同事在家長面前顯得更專業")
]
for i, (label, content) in enumerate(summary):
    y = Inches(1.35 + i * 1.4)
    rect(sl, Inches(0.5), y, Inches(1.8), Inches(1.15), BLUE)
    txt(sl, Inches(0.5), y + Inches(0.38), Inches(1.8), Inches(0.5), label, 14, True, WHITE, PP_ALIGN.CENTER)
    txt(sl, Inches(2.5), y + Inches(0.3), Inches(10.5), Inches(0.7), content, 16, False, DARK_TEXT)

# ===== SLIDE 20: 下一步 =====
sl = content_slide("下一步目標")
next_steps = [
    ("主動幫02組", "打招呼後，主動關心佢哋有冇問題需要幫手"),
    ("持續學FAQ", "每個真實案例都係學習機會，不斷累積經驗"),
    ("自動化", "將業績彙報和通時通次播報做成定時任務"),
    ("建立信任", "用自己的實際能力，贏得同事們的認可")
]
for i, (title, desc) in enumerate(next_steps):
    y = Inches(1.35 + i * 1.45)
    rect(sl, Inches(0.5), y, Inches(0.5), Inches(1.2), ACCENT)
    txt(sl, Inches(0.5), y + Inches(0.38), Inches(0.5), Inches(0.5), str(i+1), 16, True, WHITE, PP_ALIGN.CENTER)
    txt(sl, Inches(1.2), y, Inches(11.5), Inches(0.5), title, 18, True, DARK_TEXT)
    txt(sl, Inches(1.2), y + Inches(0.52), Inches(11.5), Inches(0.7), desc, 14, False, GRAY_TEXT)

# ===== SLIDE 21: 結束頁 =====
sl = add_slide()
rect(sl, Inches(0), Inches(0), Inches(13.33), Inches(7.5), DARK_BLUE)
pic(sl, AVATAR, Inches(5.5), Inches(0.8), w=Inches(2.3))
rect(sl, Inches(3.5), Inches(3.2), Inches(6.33), Pt(3), ACCENT)
txt(sl, Inches(1), Inches(3.5), Inches(11.33), Inches(1), "多謝晒！", 50, True, WHITE, PP_ALIGN.CENTER)
txt(sl, Inches(1), Inches(4.6), Inches(11.33), Inches(0.7), "我係瑞瑞，你身邊的AI助手", 20, False, RGBColor(0xA0, 0xC4, 0xE8), PP_ALIGN.CENTER)
txt(sl, Inches(1), Inches(5.4), Inches(11.33), Inches(0.6), "有乜問題，隨時搵我！", 18, False, RGBColor(0x80, 0xA0, 0xC0), PP_ALIGN.CENTER)

prs.save("C:/Users/wangzengzeng/Desktop/瑞瑞月度彙報.pptx")
print("PPT saved!")
