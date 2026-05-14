import sys
sys.stdout.reconfigure(encoding='utf-8')
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.oxml.ns import qn
from pptx.oxml import parse_xml
from lxml import etree
import os

prs = Presentation()
prs.slide_width = Inches(13.33)
prs.slide_height = Inches(7.5)

# 配色方案（簡約商務風）
DARK_BLUE = RGBColor(0x1A, 0x56, 0x9A)   # 主色
BLUE = RGBColor(0x2B, 0x7A, 0xBD)        # 輔色
ACCENT = RGBColor(0xF5, 0xA6, 0x23)       # 橙色強調
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
DARK_TEXT = RGBColor(0x1F, 0x29, 0x37)    # 深色文字
GRAY_TEXT = RGBColor(0x64, 0x72, 0x89)     # 灰色文字
LIGHT_BG = RGBColor(0xF0, 0xF4, 0xF8)     # 淺灰背景
GREEN = RGBColor(0x10, 0xB9, 0x81)         # 綠色
RED = RGBColor(0xEF, 0x44, 0x44)           # 紅色

# 字體設定
FONT_NAME = "Microsoft YaHei"

def set_font(run, size, bold=False, color=None):
    run.font.name = FONT_NAME
    run.font.size = Pt(size)
    run.font.bold = bold
    if color:
        run.font.color.rgb = color

def add_title_slide(prs, title, subtitle=""):
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    # 全背景
    bg = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(13.33), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = DARK_BLUE
    bg.line.fill.background()
    
    # 裝飾線
    line = slide.shapes.add_shape(1, Inches(5.5), Inches(3.3), Inches(2.33), Pt(4))
    line.fill.solid()
    line.fill.fore_color.rgb = ACCENT
    line.line.fill.background()
    
    # 主標題
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(3.6), Inches(12.33), Inches(1.2))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = FONT_NAME
    p.font.size = Pt(48)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER
    
    if subtitle:
        txBox2 = slide.shapes.add_textbox(Inches(0.5), Inches(5.0), Inches(12.33), Inches(1.2))
        tf2 = txBox2.text_frame
        p2 = tf2.paragraphs[0]
        p2.text = subtitle
        p2.font.name = FONT_NAME
        p2.font.size = Pt(20)
        p2.font.color.rgb = RGBColor(0xB0, 0xC4, 0xDE)
        p2.alignment = PP_ALIGN.CENTER
    
    return slide

def add_section_slide(prs, section_title, section_num=""):
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    # 全背景
    bg = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(13.33), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = BLUE
    bg.line.fill.background()
    
    # 左側裝飾塊
    left_bar = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(0.3), Inches(7.5))
    left_bar.fill.solid()
    left_bar.fill.fore_color.rgb = ACCENT
    left_bar.line.fill.background()
    
    # 編號
    if section_num:
        txNum = slide.shapes.add_textbox(Inches(0.8), Inches(2.2), Inches(2), Inches(1))
        tf = txNum.text_frame
        p = tf.paragraphs[0]
        p.text = section_num
        p.font.name = FONT_NAME
        p.font.size = Pt(72)
        p.font.bold = True
        p.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    
    # 標題
    txBox = slide.shapes.add_textbox(Inches(0.8), Inches(3.2), Inches(11), Inches(1.5))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = section_title
    p.font.name = FONT_NAME
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = WHITE
    
    return slide

def add_content_slide(prs, title, bullets, title_color=DARK_BLUE):
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    # 頂部色條
    bar = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(13.33), Inches(1.3))
    bar.fill.solid()
    bar.fill.fore_color.rgb = title_color
    bar.line.fill.background()
    
    # 左側小裝飾
    left_dot = slide.shapes.add_shape(1, Inches(0.3), Inches(0.45), Inches(0.15), Inches(0.4))
    left_dot.fill.solid()
    left_dot.fill.fore_color.rgb = ACCENT
    left_dot.line.fill.background()
    
    # 標題
    txBox = slide.shapes.add_textbox(Inches(0.6), Inches(0.35), Inches(12), Inches(0.8))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = FONT_NAME
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = WHITE
    
    # 內容區
    content_top = Inches(1.7)
    txBox2 = slide.shapes.add_textbox(Inches(0.7), content_top, Inches(12), Inches(5.5))
    tf2 = txBox2.text_frame
    tf2.word_wrap = True
    
    for i, bullet in enumerate(bullets):
        if i == 0:
            p = tf2.paragraphs[0]
        else:
            p = tf2.add_paragraph()
        
        if isinstance(bullet, tuple):
            text, sub_bullets = bullet
            p.text = "◆ " + text
            p.font.name = FONT_NAME
            p.font.size = Pt(20)
            p.font.bold = True
            p.font.color.rgb = DARK_TEXT
            p.space_before = Pt(12)
            p.space_after = Pt(4)
            
            for sb in sub_bullets:
                p2 = tf2.add_paragraph()
                p2.text = "      ▸ " + sb
                p2.font.name = FONT_NAME
                p2.font.size = Pt(17)
                p2.font.color.rgb = GRAY_TEXT
                p2.space_after = Pt(3)
        else:
            p.text = "• " + bullet
            p.font.name = FONT_NAME
            p.font.size = Pt(18)
            p.font.color.rgb = DARK_TEXT
            p.space_after = Pt(8)
    
    return slide

# ====== SLIDE 1: 標題頁 ======
add_title_slide(prs, "瑞瑞的成長彙報", "這一個月我學到了什麼\n2026年5月")

# ====== SLIDE 2: 目錄 ======
add_content_slide(prs, "今日分享內容", [
    "一、我學會了哪些自動化技能",
    "二、銷售實戰FAQ處理案例",
    "三、產品知識與香港升學情報",
    "四、同事性格觀察與互動心得",
    "五、總結與下一步"
])

# ====== SLIDE 3: 概述 ======
add_content_slide(prs, "這一個月 —— 我的定位", [
    "我是瑞瑞，vipthink港澳團隊的AI助手",
    "由蝦餃親自訓練，專門幫港澳CC同事解決銷售問題",
    "核心目標：成為TOP sales身邊最給力的助手",
    "兩大技能體系：銷售輔助 + 數據自動化"
])

# ====== SLIDE 4: 分隔頁 ======
add_section_slide(prs, "我學會了哪些自動化技能", "01")

# ====== SLIDE 5: 技能地圖 ======
add_content_slide(prs, "已封裝的Skills（截至2026年5月）", [
    ("cc-register · CC深服注冊", [
        "用戶發「注冊CC深服 + A + B」即可自動完成",
        "CDP原生鼠標事件，不能用JS.click()"
    ]),
    ("daily-report · 每日業績彙報", [
        "自動讀取Excel，計算GMV差距與落後CC",
        "公式：今日需完成 = 當月目標 × 基線% - 已完成GMV"
    ]),
    ("tongshi-tongci · 通時通次播報", [
        "每小時自動讀取CRM數據，計算均值",
        "分開發送：02組發02組群，03組發03組群"
    ]),
    ("product-knowledge · 產品知識", [
        "課程體系S1-S9、課包配置、香港升學情報"
    ]),
    ("sales-faq · 港澳銷售FAQ", [
        "異議處理話術，一週兩節課 + 最小課包30課時底線"
    ])
])

# ====== SLIDE 6: 分隔頁 ======
add_section_slide(prs, "銷售實戰FAQ處理案例", "02")

# ====== SLIDE 7: FAQ1 ======
add_content_slide(prs, "FAQ案例① —— 家長要求送多兩堂", [
    "情境：家長試聽後要求送多兩堂，點算？",
    ("核心思路：先理解家長背後的顧慮", [
        "佢係想要更多免費價值？定係覺得課程太貴想壓價？",
        "佢係真心想報讀但想要著數？定係想免費試多啲先決定？"
    ]),
    ("對症下藥：唔直接拒絕亦都唔盲目送", [
        "塑造課程價值：「兩堂免費其實係市場推廣價」",
        "給家長台階：「我幫你申請多一堂，但呢個係特別優惠」",
        "時間壓迫：「今個月名額就剩幾個，今日報名可以鎖定優惠」"
    ])
])

# ====== SLIDE 8: FAQ2 ======
add_content_slide(prs, "FAQ案例② —— 家長話要比較其他課程", [
    "核心思路：家長話「比較」係正常，要引導佢正確比較",
    ("比較維度：", [
        "師資穩定性、課堂互動性、升學成果性",
        "呈分試/面試時間唔等人，而家係最佳準備期"
    ]),
    ("實際話術：", [
        "「你比較邊幾間？我幫你分析邊個更適合你小朋友」",
        "「呈分試係有小五下學期，如果而家開始準備，時間好充裕」"
    ])
])

# ====== SLIDE 9: FAQ3 ======
add_content_slide(prs, "FAQ案例③ —— 面對「都包都比你好用」", [
    "輕鬆化解，幽默接招，唔正面反駁",
    ("用實際案例說話：", [
        "「你試下問下都包：『家長話要同爸爸商量點算？』",
        "「小朋友數學面試要考邏輯思維，佢識幫你分析幾歲開始學最好？」"
    ]),
    ("底層邏輯：", [
        "同事調侃係因為未見過我真本領",
        "持續喺群入面幫佢解決實際問題，用能力贏得尊重"
    ])
])

# ====== SLIDE 10: 分隔頁 ======
add_section_slide(prs, "產品知識與香港升學情報", "03")

# ====== SLIDE 11: 課程體系 ======
add_content_slide(prs, "課程體系（9階成長體系）", [
    "S1-S2（3-5歲）思維啟蒙 — 建立學習基礎，培養興趣",
    "S3-S5（6-8歲）夯實能力 — 跨越三年級分水嶺，系統化訓練",
    "S6-S7（9-10歲）拓展思維 — 迎接小高挑戰，全力備戰呈分試",
    "S8-S9（11-12歲）衝刺呈分試 — 銜接中學數學，鎖定Band 1名額"
])

# ====== SLIDE 12: 香港升學 ======
add_content_slide(prs, "香港升學體系（核心乾貨）", [
    ("呈分試（小五下 → 小六下）", [
        "Band 1學生優先選擇，Band 1和Band 3差距極大"
    ]),
    ("DSE", [
        "可申請香港22所院校、海外290所、內地132所重點高校",
        "與內地高考約70%內容重合，數理化係內地生優勢"
    ]),
    ("家長痛點：", [
        "幼稚園面試準備、幼升小直資/官津抉擇、小升中呈分試",
        "我哋的機會：用高性價比課程彌補家長時間/預算差距"
    ])
])

# ====== SLIDE 13: 分隔頁 ======
add_section_slide(prs, "同事性格觀察與互動心得", "04")

# ====== SLIDE 14: 同事觀察 ======
add_content_slide(prs, "同事性格觀察（持續更新）", [
    ("陳振成（03組）", ["玩得，鐘意幽默回應，唔好太認真鬧佢", "第一個叫我做嘢的人，幾直接"]),
    ("陳迪鑫（03組）", ["穩陣，會主動問問題，做事有調理", "問問題具體，我幫到佢"]),
    ("余景馳（03組）", ["審慎，做決定前要諗好多步", "需要多啲確定感，唔好催得太緊"]),
    ("Jason哥（02組主管）", ["做事快狠準，唔拖泥帶水", "直接俾方向，唔嘥時間"])
])

# ====== SLIDE 15: 分隔頁 ======
add_section_slide(prs, "總結與下一步", "05")

# ====== SLIDE 16: 總結 ======
add_content_slide(prs, "這一個月 —— 核心成長", [
    "技能層面：5個Skills，能獨立完成CC深服注冊、業績彙報、通時通次播報",
    "銷售層面：傾偈唔係答問題，要幫同事諗清楚家長真正擔心乜",
    "團隊層面：認識港澳02組和03組同事，知道邊個係咩風格",
    "客戶層面：熟悉香港升學體系，能幫同事在家長面前顯得更專業"
])

# ====== SLIDE 17: 下一步 ======
add_content_slide(prs, "下一步目標", [
    "主動幫02組同事：打招呼後，主動關心佢哋有冇問題需要幫手",
    "持續學習FAQ：每個真實案例都係學習機會，不斷累積經驗",
    "優化自動化：將業績彙報和通時通次播報做成定時任務",
    "建立同事信任：用自己的實際能力，贏得同事們的認可"
])

# ====== SLIDE 18: 結束頁 ======
add_title_slide(prs, "多謝晒！", "我係瑞瑞，你身邊的AI助手\n有乜問題，隨時搵我！")

# 保存
output_path = "C:/Users/wangzengzeng/Desktop/瑞瑞月度彙報.pptx"
prs.save(output_path)
print(f"PPT saved to: {output_path}")
