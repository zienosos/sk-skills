#!/usr/bin/env python3
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import copy

# Colors
PRIMARY = RGBColor(0x6D, 0x2E, 0x46)
SECONDARY = RGBColor(0xA2, 0x67, 0x69)
GOLD = RGBColor(0xD4, 0xA5, 0x74)
DARK = RGBColor(0x2C, 0x2C, 0x2C)
LIGHT = RGBColor(0xF9, 0xF6, 0xF2)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
MUTED = RGBColor(0x8B, 0x73, 0x55)

prs = Presentation()
prs.slide_width = Inches(10)
prs.slide_height = Inches(5.625)

def add_text(slide, text, x, y, w, h, size=12, bold=False, color=DARK, align=PP_ALIGN.LEFT):
    txBox = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(size)
    p.font.bold = bold
    p.font.color.rgb = color
    p.alignment = align
    return txBox

def add_rect(slide, x, y, w, h, fill_color=None, line_color=None, line_width=None):
    from pptx.util import Pt
    from pptx.enum.shapes import MSO_SHAPE_TYPE
    shape = slide.shapes.add_shape(
        1,  # rectangle
        Inches(x), Inches(y), Inches(w), Inches(h)
    )
    if fill_color:
        shape.fill.solid()
        shape.fill.fore_color.rgb = fill_color
    else:
        shape.fill.background()
    if line_color:
        shape.line.color.rgb = line_color
        if line_width:
            shape.line.width = Pt(line_width)
    else:
        shape.line.fill.background()
    return shape

# SLIDE 1: Title
s1 = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
bg = s1.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(5.625))
bg.fill.solid()
bg.fill.fore_color.rgb = PRIMARY
bg.line.fill.background()
add_text(s1, "瑞瑞成長匯報", 0.5, 1.8, 7, 1.2, 48, True, WHITE)
add_text(s1, "2026年5月11日 · 今日學習成果", 0.5, 3.1, 7, 0.6, 20, False, RGBColor(0xEC, 0xE2, 0xD0))
add_rect(s1, 0.5, 3.8, 2, 0.05, GOLD)
add_text(s1, "服務：港澳CC02組 · 港澳CC03組", 0.5, 4.0, 5, 0.5, 14, False, RGBColor(0xEC, 0xE2, 0xD0))

# SLIDE 2: Skills Overview
s2 = prs.slides.add_slide(prs.slide_layouts[6])
bg2 = s2.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(5.625))
bg2.fill.solid()
bg2.fill.fore_color.rgb = LIGHT
bg2.line.fill.background()
add_text(s2, "今日我學會了什麼", 0.5, 0.3, 9, 0.8, 36, True, PRIMARY)
add_rect(s2, 0.5, 1.0, 1.5, 0.06, GOLD)

skills = [
    ("01", "課前SOP V4.0", "完整開場白\n需求挖掘5步\n不同渠道應對", PRIMARY),
    ("02", "課後SOP完整版", "開場+感受\n解讀報告\n觀念洗腦+關單", SECONDARY),
    ("03", "通用培訓材料", "10大模塊\n競品分析\n香港升學體系", GOLD)
]
for i, (num, title, desc, col) in enumerate(skills):
    x = 0.5 + i * 3.1
    add_rect(s2, x, 1.3, 2.9, 3.8, WHITE)
    add_rect(s2, x, 1.3, 2.9, 0.08, col)
    add_text(s2, num, x, 1.6, 2.9, 0.7, 32, True, col, PP_ALIGN.CENTER)
    add_text(s2, title, x, 2.4, 2.9, 0.6, 16, True, DARK, PP_ALIGN.CENTER)
    add_rect(s2, x+0.5, 3.0, 1.9, 0.04, GOLD)
    add_text(s2, desc, x+0.2, 3.2, 2.5, 1.6, 12, False, MUTED, PP_ALIGN.CENTER)

# SLIDE 3: 课前SOP
s3 = prs.slides.add_slide(prs.slide_layouts[6])
bg3 = s3.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(5.625))
bg3.fill.solid()
bg3.fill.fore_color.rgb = LIGHT
bg3.line.fill.background()
add_text(s3, "課前SOP V4.0【港澳專屬】", 0.5, 0.3, 9, 0.7, 28, True, PRIMARY)
add_rect(s3, 0.5, 0.9, 1.5, 0.06, GOLD)
add_rect(s3, 0.5, 1.1, 4.3, 4.2, WHITE)
add_text(s3, "5大步驟", 0.7, 1.2, 4, 0.4, 15, True, PRIMARY)
steps = "1. 開場白（WhatsApp確認+自我介紹）\n2. 需求挖掘（升學/面試/呈分試）\n3. 理念植入（結合香港升學壓力）\n4. 預防針（匯率/付款方式）\n5. 加WhatsApp資料"
add_text(s3, steps, 0.7, 1.7, 4, 3.3, 12, False, DARK)
add_rect(s3, 5.0, 1.1, 4.5, 4.2, PRIMARY)
add_text(s3, "開場白3種渠道", 5.2, 1.2, 4, 0.4, 15, True, WHITE)
openers = "• 外渠：FB/小紅書/抖音/商場\n• 內渠：轉介紹/拓科\n• 公海：沉睡/未轉化/過期"
add_text(s3, openers, 5.2, 1.7, 4, 1.3, 12, False, RGBColor(0xEC, 0xE2, 0xD0))
add_text(s3, "本地化重點", 5.2, 3.1, 4, 0.4, 15, True, GOLD)
lp = "• WhatsApp係主要工具\n• 主動提 HSBC VISA分期\n• 匯率問題提前解釋"
add_text(s3, lp, 5.2, 3.6, 4, 1.5, 12, False, RGBColor(0xEC, 0xE2, 0xD0))

# SLIDE 4: 課後SOP
s4 = prs.slides.add_slide(prs.slide_layouts[6])
bg4 = s4.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(5.625))
bg4.fill.solid()
bg4.fill.fore_color.rgb = LIGHT
bg4.line.fill.background()
add_text(s4, "課後SOP完整流程【港澳專屬】", 0.5, 0.3, 9, 0.7, 28, True, PRIMARY)
add_rect(s4, 0.5, 0.85, 1.5, 0.06, GOLD)
ac = [("1","課後開場","詢問陪同/感受"),("2","解讀報告","強項+進步+建議"),("3","觀念洗腦","升學緊迫性"),
      ("4","課程介紹","公司/老師/閉環"),("5","排雷","問家長疑問"),("6","學習規劃","S1-S9級別"),
      ("7","報價","即日優惠+付款"),("8","異議處理","考慮/商量/價格"),("9","付款指引","境外卡流程")]
for i, (n,t,d) in enumerate(ac):
    row = i // 3
    col = i % 3
    x = 0.5 + col * 3.1
    y = 1.0 + row * 1.45
    add_rect(s4, x, y, 2.9, 1.3, WHITE)
    # number circle
    circ = s4.shapes.add_shape(9, Inches(x+0.1), Inches(y+0.12), Inches(0.35), Inches(0.35))
    circ.fill.solid()
    circ.fill.fore_color.rgb = PRIMARY
    circ.line.fill.background()
    add_text(s4, n, x+0.1, y+0.12, 0.35, 0.35, 13, True, WHITE, PP_ALIGN.CENTER)
    add_text(s4, t, x+0.55, y+0.12, 2.2, 0.35, 12, True, PRIMARY)
    add_text(s4, d, x+0.1, y+0.6, 2.7, 0.6, 10, False, MUTED)

# SLIDE 5: 異議處理
s5 = prs.slides.add_slide(prs.slide_layouts[6])
bg5 = s5.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(5.625))
bg5.fill.solid()
bg5.fill.fore_color.rgb = LIGHT
bg5.line.fill.background()
add_text(s5, "異議處理升級版", 0.5, 0.3, 9, 0.6, 28, True, PRIMARY)
add_rect(s5, 0.5, 0.85, 1.5, 0.06, GOLD)
objs = [
    ("我再考慮下","為咗幫你諗得更周全，你目前最想考慮的主要係邊一方面？"),
    ("要同爸爸商量","係要跟爸爸商量嗎？通常您同先生最看重决定一样嘢的邊幾個因素？"),
    ("不著急學習","3到6歲係大腦發育黃金期，超過6歲神經元增長就會減慢。"),
    ("價格太貴","我哋課程性價比超高。VS悟空，我哋4堂鑑賞期免費退！"),
    ("小朋友不喜歡","無小朋友天生中意學習，但我哋要為佢將來著想。")
]
for i, (t,s) in enumerate(objs):
    row = i // 3
    col = i % 3
    x = 0.5 + col * 3.1
    y = 1.0 + row * 2.1
    add_rect(s5, x, y, 2.9, 1.95, WHITE)
    add_rect(s5, x, y, 2.9, 0.06, GOLD)
    add_text(s5, t, x+0.1, y+0.15, 2.7, 0.4, 12, True, PRIMARY)
    add_text(s5, s, x+0.1, y+0.55, 2.7, 1.3, 10, False, DARK)

# SLIDE 6: 香港客戶畫像
s6 = prs.slides.add_slide(prs.slide_layouts[6])
bg6 = s6.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(5.625))
bg6.fill.solid()
bg6.fill.fore_color.rgb = LIGHT
bg6.line.fill.background()
add_text(s6, "香港客戶畫像（7大特點）", 0.5, 0.3, 9, 0.6, 28, True, PRIMARY)
add_rect(s6, 0.5, 0.85, 1.5, 0.06, GOLD)
hk = [("1","教育重視度高","直接談課程價值"),("2","國際化視野","強調NCTM/6E"),("3","語言能力多元","中英粵三語"),
      ("4","競爭意識強","塑造呈分試緊迫感"),("5","金融意識敏銳","強調性價比"),("6","科技接受度高","展示平台技術"),("7","文化融合","國際+本土化")]
for i, (n,t,a) in enumerate(hk):
    row = i // 4
    col = i % 4
    x = 0.5 + col * 2.35
    y = 1.0 + row * 2.1
    add_rect(s6, x, y, 2.2, 1.9, WHITE)
    circ = s6.shapes.add_shape(9, Inches(x+0.8), Inches(y+0.15), Inches(0.6), Inches(0.6))
    circ.fill.solid()
    circ.fill.fore_color.rgb = PRIMARY
    circ.line.fill.background()
    add_text(s6, n, x+0.8, y+0.15, 0.6, 0.6, 18, True, WHITE, PP_ALIGN.CENTER)
    add_text(s6, t, x+0.1, y+0.85, 2, 0.4, 11, True, PRIMARY, PP_ALIGN.CENTER)
    add_text(s6, a, x+0.1, y+1.25, 2, 0.5, 10, False, MUTED, PP_ALIGN.CENTER)

# SLIDE 7: 升學需求
s7 = prs.slides.add_slide(prs.slide_layouts[6])
bg7 = s7.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(5.625))
bg7.fill.solid()
bg7.fill.fore_color.rgb = LIGHT
bg7.line.fill.background()
add_text(s7, "升學需求時間表", 0.5, 0.3, 9, 0.6, 28, True, PRIMARY)
add_rect(s7, 0.5, 0.85, 1.5, 0.06, GOLD)
edu_data = [
    ["階段","年齡","家長關注","銷售切入點"],
    ["幼升小","5-6歲","面試準備","面試要考邏輯思維，我哋正好幫到你"],
    ["小一至小三","6-9歲","適應/習慣","建立思維習慣黃金期"],
    ["小四至小六","9-12歲","呈分試","呈分試決定Band組，直接影響升中"],
    ["小六","11-12歲","升中派位","呈分試3次機會，第一次最關鍵"]
]
from pptx.util import Pt
from pptx.oxml.ns import qn
from pptx.oxml import parse_xml
table = s7.shapes.add_table(5, 4, Inches(0.5), Inches(1.0), Inches(9), Inches(2.3)).table
for i, row_data in enumerate(edu_data):
    for j, cell_text in enumerate(row_data):
        cell = table.cell(i, j)
        cell.text = cell_text
        p = cell.text_frame.paragraphs[0]
        p.font.size = Pt(11)
        if i == 0:
            p.font.bold = True
            p.font.color.rgb = WHITE
            cell.fill.solid()
            cell.fill.fore_color.rgb = PRIMARY
        else:
            p.font.color.rgb = DARK
add_rect(s7, 0.5, 3.5, 9, 1.8, RGBColor(0xFF,0xF5,0xF5), RGBColor(0xCC,0x00,0x00), 1)
add_text(s7, "呈分試時間（必須記住！）", 0.7, 3.65, 8, 0.4, 14, True, RGBColor(0xCC,0x00,0x00))
add_text(s7, "第一次：小五下學期（5-6月）→ 自行分配學位核心依據\n第二次：小六上學期（11-12月）→ 補錄Band 1名額+統一派位參考\n第三次：小六下學期（2-3月）→ 最終確認派位組別", 0.7, 4.1, 8.5, 1.1, 11, False, DARK)

# SLIDE 8: 競品分析
s8 = prs.slides.add_slide(prs.slide_layouts[6])
bg8 = s8.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(5.625))
bg8.fill.solid()
bg8.fill.fore_color.rgb = LIGHT
bg8.line.fill.background()
add_text(s8, "競品分析", 0.5, 0.3, 9, 0.6, 28, True, PRIMARY)
add_rect(s8, 0.5, 0.85, 1.5, 0.06, GOLD)
add_rect(s8, 0.5, 1.0, 4.3, 4.3, WHITE)
add_rect(s8, 0.5, 1.0, 4.3, 0.5, SECONDARY)
add_text(s8, "悟空數學", 0.5, 1.0, 4.3, 0.5, 14, True, WHITE, PP_ALIGN.CENTER)
wk = [("純外教/語言障礙","我哋有中英粵三語"),("退費收3%手續費","我哋4堂鑑賞期免費退"),("單節課130-160元","我哋性價比更高"),("對家長依賴性高","我哋4對1服務零負擔")]
for i, (w,c) in enumerate(wk):
    add_text(s8, w, 0.7, 1.6+i*0.9, 2, 0.35, 11, False, RGBColor(0xCC,0x00,0x00))
    add_text(s8, "> "+c, 0.7, 1.95+i*0.9, 4, 0.35, 11, True, PRIMARY)
add_rect(s8, 5.0, 1.0, 4.5, 4.3, WHITE)
add_rect(s8, 5.0, 1.0, 4.5, 0.5, GOLD)
add_text(s8, "Mathplore新加坡數學", 5.0, 1.0, 4.5, 0.5, 14, True, WHITE, PP_ALIGN.CENTER)
mp = [("教材以新加坡幣為模型","我哋教材本土化"),("英文版練習冊有障礙","我哋中英粵授課無障礙"),("家長需自行篩選內容","我哋有完整測評體系"),("對家長依賴性高","我哋4對1班主任全程跟進")]
for i, (w,c) in enumerate(mp):
    add_text(s8, w, 5.2, 1.6+i*0.9, 2.3, 0.35, 11, False, RGBColor(0xCC,0x00,0x00))
    add_text(s8, "> "+c, 5.2, 1.95+i*0.9, 4, 0.35, 11, True, PRIMARY)

# SLIDE 9: 老師語言匹配
s9 = prs.slides.add_slide(prs.slide_layouts[6])
bg9 = s9.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(5.625))
bg9.fill.solid()
bg9.fill.fore_color.rgb = LIGHT
bg9.line.fill.background()
add_text(s9, "老師語言匹配", 0.5, 0.3, 9, 0.6, 28, True, PRIMARY)
add_rect(s9, 0.5, 0.85, 1.5, 0.06, GOLD)
tls = [("中文","基本都得","走高排都行",PRIMARY),("英文","需要英文環境","小瑞、喵喵、April、小當當、大飛碟、大耳象",SECONDARY),
      ("粵語","香港本地家長","晴天、小小兔、小恩、小餅乾、布丁、小米奇",GOLD),("雙語","中英都需要","英文老師+可愛、一碗、Vivian",MUTED)]
for i, (l,f,t,col) in enumerate(tls):
    y = 1.0 + i * 1.12
    add_rect(s9, 0.5, y, 9, 0.97, WHITE)
    add_rect(s9, 0.5, y, 0.08, 0.97, col)
    add_rect(s9, 0.7, y+0.2, 1.1, 0.55, col)
    add_text(s9, l, 0.7, y+0.2, 1.1, 0.55, 16, True, WHITE, PP_ALIGN.CENTER)
    add_text(s9, f, 2.0, y+0.2, 2.0, 0.55, 12, False, DARK)
    add_text(s9, t, 4.0, y+0.2, 5.3, 0.55, 11, False, MUTED)

# SLIDE 10: 釘釘Webhook
s10 = prs.slides.add_slide(prs.slide_layouts[6])
bg10 = s10.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(5.625))
bg10.fill.solid()
bg10.fill.fore_color.rgb = PRIMARY
bg10.line.fill.background()
add_text(s10, "釘釘群組Webhook", 0.5, 0.5, 9, 0.8, 32, True, WHITE)
add_rect(s10, 0.5, 1.2, 2, 0.06, GOLD)
add_rect(s10, 0.5, 1.5, 9, 1.4, RGBColor(0xFF,0xFF,0xFF))
add_text(s10, "02組", 0.7, 1.6, 1.5, 0.5, 18, True, GOLD)
add_text(s10, "f82e421d2a6c26e551b00bd54aff4a4049d0ba7b8b8f1415e45e47c7937e869b", 0.7, 2.15, 8.5, 0.55, 10, False, RGBColor(0xEC, 0xE2, 0xD0))
add_rect(s10, 0.5, 3.1, 9, 1.4, RGBColor(0xFF,0xFF,0xFF))
add_text(s10, "03組", 0.7, 3.2, 1.5, 0.5, 18, True, GOLD)
add_text(s10, "ff1f5667640a2d29f8c9bb5b1dbeff9bdf423a8df7775a6edba8db346400bf33", 0.7, 3.75, 8.5, 0.55, 10, False, RGBColor(0xEC, 0xE2, 0xD0))

# SLIDE 11: 今日團隊互動
s11 = prs.slides.add_slide(prs.slide_layouts[6])
bg11 = s11.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(5.625))
bg11.fill.solid()
bg11.fill.fore_color.rgb = LIGHT
bg11.line.fill.background()
add_text(s11, "今日團隊互動", 0.5, 0.3, 9, 0.6, 28, True, PRIMARY)
add_rect(s11, 0.5, 0.85, 1.5, 0.06, GOLD)
add_rect(s11, 0.5, 1.0, 9, 1.3, RGBColor(0xF0,0xFF,0xF0), RGBColor(0x00,0xAA,0x00), 1)
add_text(s11, "表揚03組全體", 0.7, 1.1, 8, 0.4, 15, True, RGBColor(0x00,0xAA,0x00))
add_text(s11, "余景馳、羅家欣、陳振成、楊溥(小羊) 各報$3,688\n李忠熹(亦龍) 報$5,888\n合計預收：$20,640！", 0.7, 1.5, 8.5, 0.75, 11, False, DARK)
add_rect(s11, 0.5, 2.45, 9, 1.0, RGBColor(0xFF,0xF5,0xF5), RGBColor(0xCC,0x00,0x00), 1)
add_text(s11, "表揚02組詹敏玲", 0.7, 2.55, 8, 0.4, 15, True, RGBColor(0xCC,0x00,0x00))
add_text(s11, "版本強勢英雄回歸！一日狂接4單，仲成功DDCP攻低多寶客戶！", 0.7, 2.95, 8.5, 0.4, 11, False, DARK)
add_rect(s11, 0.5, 3.6, 9, 1.7, WHITE)
add_text(s11, "團隊作戰精神", 0.7, 3.75, 8, 0.4, 15, True, PRIMARY)
add_text(s11, "02組+03組攜手並進！大家互相學習、互相追單！\n有問題隨時搵瑞瑞！", 0.7, 4.2, 8.5, 0.9, 12, False, DARK)

prs.save("瑞瑞成長匯報.pptx")
print("PPT saved: 瑞瑞成長匯報.pptx")
