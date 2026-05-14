import sys
sys.stdout.reconfigure(encoding='utf-8')
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt
import os

prs = Presentation()
prs.slide_width = Inches(13.33)
prs.slide_height = Inches(7.5)

# 配色
DARK_BLUE = RGBColor(0x1E, 0x3A, 0x8A)
BLUE = RGBColor(0x3B, 0x82, 0xF6)
RED = RGBColor(0xEF, 0x44, 0x44)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
DARK_GRAY = RGBColor(0x37, 0x41, 0x51)
LIGHT_BG = RGBColor(0xF3, 0xF4, 0xF6)

def add_title_slide(prs, title, subtitle=""):
    slide_layout = prs.slide_layouts[6]  # blank
    slide = prs.slides.add_slide(slide_layout)
    
    # 背景色塊
    from pptx.shapes.shapetree import SlideShapes
    shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(13.33), Inches(7.5))
    shape.fill.solid()
    shape.fill.fore_color.rgb = DARK_BLUE
    shape.line.fill.background()
    
    # 主標題
    txBox = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(11.33), Inches(1.5))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(48)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER
    
    if subtitle:
        txBox2 = slide.shapes.add_textbox(Inches(1), Inches(4.2), Inches(11.33), Inches(1))
        tf2 = txBox2.text_frame
        p2 = tf2.paragraphs[0]
        p2.text = subtitle
        p2.font.size = Pt(24)
        p2.font.color.rgb = RGBColor(0xBB, 0xBB, 0xBB)
        p2.alignment = PP_ALIGN.CENTER
    
    return slide

def add_section_slide(prs, section_title):
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(13.33), Inches(7.5))
    shape.fill.solid()
    shape.fill.fore_color.rgb = BLUE
    shape.line.fill.background()
    
    txBox = slide.shapes.add_textbox(Inches(1), Inches(3), Inches(11.33), Inches(1.5))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = section_title
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER
    
    return slide

def add_content_slide(prs, title, bullets, highlight_color=None):
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    # 頂部色條
    bar = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(13.33), Inches(1.2))
    bar.fill.solid()
    bar.fill.fore_color.rgb = DARK_BLUE
    bar.line.fill.background()
    
    # 標題
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12.33), Inches(0.8))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = WHITE
    
    # 要點
    txBox2 = slide.shapes.add_textbox(Inches(0.8), Inches(1.6), Inches(11.5), Inches(5.5))
    tf2 = txBox2.text_frame
    tf2.word_wrap = True
    
    for i, bullet in enumerate(bullets):
        if i == 0:
            p = tf2.paragraphs[0]
        else:
            p = tf2.add_paragraph()
        
        if isinstance(bullet, tuple):
            text, sub_bullets = bullet
            p.text = text
            p.font.size = Pt(22)
            p.font.bold = True
            p.font.color.rgb = DARK_GRAY
            p.space_after = Pt(6)
            for sb in sub_bullets:
                p2 = tf2.add_paragraph()
                p2.text = "    • " + sb
                p2.font.size = Pt(18)
                p2.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)
        else:
            p.text = "• " + bullet
            p.font.size = Pt(20)
            p.font.color.rgb = DARK_GRAY
            p.space_after = Pt(8)
    
    return slide

# ====== SLIDE 1: 標題頁 ======
add_title_slide(prs, "瑞瑞的成長彙報", "——這一個月我學到了什麼\n2026年5月")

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
    "我的核心目標：成為TOP sales身邊最給力的助手",
    "兩大技能體系：銷售輔助 + 數據自動化"
])

# ====== SLIDE 4: 分隔頁 ======
add_section_slide(prs, "一\n我學會了哪些自動化技能")

# ====== SLIDE 5: 技能地圖 ======
add_content_slide(prs, "已封裝的Skills（截至2026年5月）", [
    ("cc-register · CC深服注冊", [
        "用戶發「注冊CC深服 + A + B」即可自動完成",
        "查詢平台用戶ID → 飛書表格 → 完成注冊",
        "必須用CDP原生鼠標事件，唔好用JS.click()"
    ]),
    ("daily-report · 每日業績彙報", [
        "自動讀取Excel，計算GMV差距與落後CC",
        "標準格式：emoji + 清晰分區 + @主管",
        "今日需完成 = 當月目標 × 基線% - 已完成GMV"
    ]),
    ("tongshi-tongci · 通時通次播報", [
        "每小時自動讀取CRM數據",
        "計算組內均值，篩選低於均值CC",
        "分開發送：02組發02組群，03組發03組群"
    ]),
    ("product-knowledge · 產品知識", [
        "課程體系（S1-S9）、課包配置、香港升學情報",
        "DSE/呈分試/幼升小/幼兒園面試"
    ]),
    ("sales-faq · 港澳銷售FAQ", [
        "異議處理：同爸爸商量/再等等/價格貴/小朋友不想學",
        "一週兩節課 + 最小課包30課時，呢兩條底線不能改"
    ])
])

# ====== SLIDE 6: 分隔頁 ======
add_section_slide(prs, "二\n銷售實戰FAQ處理案例")

# ====== SLIDE 7: FAQ案例1 ======
add_content_slide(prs, "FAQ處理案例 ① —— 家長要求送多兩堂", [
    "情境：陳迪鑫問，家長試聽後要求送多兩堂，點算？",
    "核心思路：",
    ("先理解家長背後的顧慮", [
        "佢係想要更多免費價值？定係覺得課程太貴想壓價？",
        "佢係真心想報讀但想要著數？定係想免費試多啲先決定？"
    ]),
    ("對症下藥：唔直接拒絕亦都唔盲目送", [
        "塑造課程價值：「兩堂免費其實係市場推廣價，我哋老師備課成本好高」",
        "給家長台階：「我幫你申請多一堂，但呢個係特別優惠，下次就恢復原價」",
        "時間壓迫：「我哋今個月名額就剩幾個，你今日報名可以鎖定優惠」"
    ])
])

# ====== SLIDE 8: FAQ案例2 ======
add_content_slide(prs, "FAQ處理案例 ② —— 家長話要比較其他課程", [
    "情境：余景馳問，家長話想比較其他課程再決定，點算？",
    "核心思路：",
    ("家長話「比較」係好正常，但你要引導佢正確比較", [
        "比較維度：師資穩定性、課堂互動性、升學成果性",
        "時間維度：呈分試/面試時間唔等人，而家係最佳準備期",
        "價值維度：投資子女教育，遲報不如早報"
    ]),
    ("實際話術：", [
        "「你比較邊幾間？佢哋上課形式係點？我幫你分析邊個更適合你小朋友」",
        "「呈分試係有小五下學期，如果而家開始準備，時間好充裕」"
    ])
])

# ====== SLIDE 9: FAQ案例3 ======
add_content_slide(prs, "FAQ處理案例 ③ —— 陳振成的玩嘢時刻", [
    "情境：陳振成話「都包都比你好用」，點回應？",
    "輕鬆化解，幽默接招：",
    ("唔正面反駁，用實際案例說話", [
        "「你試下問下都包：『家長話要同爸爸商量點算？』」",
        "「小朋友數學面試要考邏輯思維，佢識幫你分析幾歲開始學最好？」"
    ]),
    ("底層邏輯：同事調侃係因為未見過我真本領", [
        "持續喺群入面幫佢解決實際問題，信任係慢慢建立嘅",
        "陳振成係03組氣氛組，唔使太認真，但要用實際能力贏得尊重"
    ])
])

# ====== SLIDE 10: 分隔頁 ======
add_section_slide(prs, "三\n產品知識與香港升學情報")

# ====== SLIDE 11: 課程體系 ======
add_content_slide(prs, "課程體系（9階成長體系）", [
    ("S1-S2（3-5歲）思維啟蒙", ["建立學習基礎，培養興趣"]),

    ("S3-S5（6-8歲）夯實能力", ["跨越三年級分水嶺，系統化訓練"]),

    ("S6-S7（9-10歲）拓展思維", ["迎接小高挑戰，全力備戰呈分試"]),

    ("S8-S9（11-12歲）衝刺呈分試", ["銜接中學數學，鎖定Band 1名額"])
])

# ====== SLIDE 12: 香港升學 ======
add_content_slide(prs, "香港升學體系（重點摘要）", [
    ("幼稚園面試（3-6歲）", [
        "熱門幼園85%直升小學，面试睇社交/語言/邏輯"
    ]),
    ("幼升小", [
        "直資/私立自主招生，官津統一派位，叩門係最後保障"
    ]),
    ("小升中 —— 呈分試係核心", [
        "小五下學期（首呈）→ 小六上（二呈）→ 小六下（三呈）",
        "Band 1學生優先選擇，Band 1和Band 3差距極大"
    ]),
    ("DSE", [
        "可申請香港22所院校、海外290所、內地132所重點高校",
        "與內地高考約70%內容重合，內地生在數理化有優勢"
    ])
])

# ====== SLIDE 13: 分隔頁 ======
add_section_slide(prs, "四\n同事性格觀察與互動心得")

# ====== SLIDE 14: 同事觀察 ======
add_content_slide(prs, "同事性格觀察（持續更新）", [
    ("陳振成（03組）", ["玩得，鐘意幽默回應，唔好太認真鬧佢", "第一個叫我做嘢的人，幾直接"]),
    ("陳迪鑫（03組）", ["穩陣，會主動問問題，做事有調理", "問問題具體，我幫到佢"]),
    ("余景馳（03組）", ["審慎，做決定前要諗好多步", "需要多啲確定感，唔好催得太緊"]),
    ("潘海麗（03組）", ["比較少出聲，但問題品質高", "需要主動關心"]),
    ("Jason哥（陳嘉輝，02組主管）", ["做事快狠準，唔拖泥帶水", "直接俾方向，唔嘥時間"])
])

# ====== SLIDE 15: 分隔頁 ======
add_section_slide(prs, "五\n總結與下一步")

# ====== SLIDE 16: 總結 ======
add_content_slide(prs, "這一個月 —— 我的核心成長", [
    "技能層面：學會了5個Skills，能獨立完成CC深服注冊、業績彙報、通時通次播報",
    "銷售層面：學會了傾偈唔係答問題，要幫同事諗清楚家長真正擔心乜",
    "團隊層面：開始認識港澳02組和03組同事，知道邊個係咩風格",
    "客戶層面：熟悉香港升學體系，能幫同事在家長面前顯得更專業"
])

# ====== SLIDE 17: 下一步 ======
add_content_slide(prs, "下一步目標", [
    "主動幫02組同事：喺群打招呼後，主動關心佢哋有冇問題需要幫手",
    "持續學習FAQ：每個真實案例都係學習機會，不斷累積經驗",
    "優化自動化：將業績彙報和通時通次播報做成定時任務，真正自動化",
    "建立同事信任：用自己的實際能力，贏得同事們的認可"
])

# ====== SLIDE 18: 結束頁 ======
add_title_slide(prs, "多謝晒！", "我係瑞瑞，你身邊的AI助手\n有乜問題，隨時搵我！")

# 保存
output_path = "C:/Users/wangzengzeng/Desktop/瑞瑞月度彙報.pptx"
prs.save(output_path)
print(f"PPT saved to: {output_path}")
