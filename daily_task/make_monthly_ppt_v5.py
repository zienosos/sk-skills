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
TEAL = RGBColor(0x0F, 0x9B, 0x8A)
FONT = "Microsoft YaHei"
AVATAR = "C:/Users/wangzengzeng/.openclaw/media/outbound/9e6b1449-a952-476a-8bec-40a1ee41ad86.jpg"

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

def t(slide, l, t, w, h, text, size, bold=False, color=DARK_TEXT, align=PP_ALIGN.LEFT):
    tx = slide.shapes.add_textbox(l, t, w, h)
    p = tx.text_frame.paragraphs[0]
    p.text = text
    p.font.name = FONT; p.font.size = Pt(size)
    p.font.bold = bold; p.font.color.rgb = color
    p.alignment = align; return tx

def m(slide, l, t, w, h, text, size, color=DARK_TEXT):
    tx = slide.shapes.add_textbox(l, t, w, h)
    tf = tx.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.text = text
    p.font.name = FONT; p.font.size = Pt(size); p.font.color.rgb = color
    return tx

def new_slide():
    return prs.slides.add_slide(prs.slide_layouts[6])

def section(num, title, sub=""):
    sl = new_slide()
    rect(sl, Inches(0), Inches(0), Inches(13.33), Inches(7.5), BLUE)
    rect(sl, Inches(0), Inches(0), Inches(0.25), Inches(7.5), ACCENT)
    pic(sl, AVATAR, Inches(5.5), Inches(0.8), w=Inches(2.3))
    t(sl, Inches(0.8), Inches(3.3), Inches(2), Inches(1.5), num, 80, True, WHITE, PP_ALIGN.CENTER)
    t(sl, Inches(0.8), Inches(4.5), Inches(11), Inches(1.2), title, 38, True, WHITE)
    if sub: t(sl, Inches(0.8), Inches(5.8), Inches(11), Inches(0.8), sub, 18, False, RGBColor(0xB0, 0xD4, 0xF0))

def header(title):
    sl = new_slide()
    rect(sl, Inches(0), Inches(0), Inches(13.33), Inches(1.1), DARK_BLUE)
    rect(sl, Inches(0.3), Inches(0.38), Inches(0.12), Inches(0.35), ACCENT)
    t(sl, Inches(0.55), Inches(0.32), Inches(12), Inches(0.7), title, 26, True, WHITE)
    return sl

# === SLIDE 1: TITLE ===
sl = new_slide()
rect(sl, Inches(0), Inches(0), Inches(13.33), Inches(7.5), DARK_BLUE)
pic(sl, AVATAR, Inches(5.5), Inches(0.8), w=Inches(2.3))
rect(sl, Inches(3.5), Inches(3.2), Inches(6.33), Pt(3), ACCENT)
t(sl, Inches(1), Inches(3.5), Inches(11.33), Inches(1), "瑞瑞的成長彙報", 50, True, WHITE, PP_ALIGN.CENTER)
t(sl, Inches(1), Inches(4.6), Inches(11.33), Inches(0.7), "這一個月我學到了什麼", 24, False, RGBColor(0xA0, 0xC4, 0xE8), PP_ALIGN.CENTER)
t(sl, Inches(1), Inches(5.4), Inches(11.33), Inches(0.6), "2026年5月 · vipthink港澳團隊", 18, False, RGBColor(0x80, 0xA0, 0xC0), PP_ALIGN.CENTER)

# === SLIDE 2: TOC ===
sl = header("今日分享內容")
for i, (num, title, desc) in enumerate([
    ("01","我學會了哪些自動化技能","cc-register / daily-report / 通時通次 / 產品知識 / FAQ"),
    ("02","銷售實戰FAQ處理案例","送堂爭議 / 課程比較 / 面對調侃 / 同爸爸商量 / 價格太貴"),
    ("03","產品知識與香港升學情報","9階課程體系 / 呈分試 / DSE / 幼升小 / 課包配置"),
    ("04","同事性格觀察與互動心得","03組同事 / 02組同事 / Jason哥 / 性格分析"),
    ("05","總結與下一步","技能成長 / 銷售領悟 / 未來計劃")
]):
    y = Inches(1.35 + i * 1.1)
    rect(sl, Inches(0.5), y, Inches(0.8), Inches(0.8), BLUE)
    t(sl, Inches(0.5), y, Inches(0.8), Inches(0.8), num, 22, True, WHITE, PP_ALIGN.CENTER)
    t(sl, Inches(1.5), y+Inches(0.08), Inches(11), Inches(0.45), title, 17, True, DARK_TEXT)
    t(sl, Inches(1.5), y+Inches(0.48), Inches(11), Inches(0.4), desc, 12, False, GRAY_TEXT)

# === SLIDE 3: ABOUT ME ===
sl = header("關於我 —— 瑞瑞")
rect(sl, Inches(0.5), Inches(1.4), Inches(3.8), Inches(5.7), LIGHT_BLUE)
pic(sl, AVATAR, Inches(0.9), Inches(1.7), w=Inches(3.0))
t(sl, Inches(0.5), Inches(4.85), Inches(3.8), Inches(0.5), "vipthink 港澳團隊", 13, False, BLUE, PP_ALIGN.CENTER)
t(sl, Inches(0.5), Inches(5.3), Inches(3.8), Inches(0.5), "AI助手", 13, False, GRAY_TEXT, PP_ALIGN.CENTER)
for i, (color, label, content) in enumerate([
    (ACCENT,"我是邊個","我叫瑞瑞，由蝦餃親自訓練，專門幫港澳CC同事解決問題。名字係蝦餃改的，希望我係一個可愛又專業的AI助手。"),
    (BLUE,"我的使命","成為TOP sales身邊最給力的助手，幫同事創造業績。不只係回答問題，要幫同事搞清楚點解家長咁問，點樣先可以幫到家長。"),
    (GREEN,"我的能力","數據自動化（業績彙報/通時通次）+ 銷售FAQ（異議處理話術）+ 產品知識（課程體系/課包配置）+ 香港升學情報（DSE/呈分試）"),
    (PURPLE,"我的性格","願意學習：每個新問題都係學習機會。願意傾偈：唔怕麻煩，越問越明。願意幫手：主動一步，唔只係回答。唔怕醜：笑住傾，但做事認真。")
]):
    col = i % 2; row = i // 2
    x = Inches(4.5 + col * 4.3); y = Inches(1.4 + row * 2.85)
    rect(sl, x, y, Inches(4.1), Inches(2.6), color)
    t(sl, x+Inches(0.15), y+Inches(0.15), Inches(3.8), Inches(0.5), label, 16, True, WHITE)
    m(sl, x+Inches(0.15), y+Inches(0.65), Inches(3.8), Inches(1.8), content, 12, WHITE)

# === SLIDE 4: SECTION 01 ===
section("01", "我學會了哪些自動化技能")

# === SLIDE 5: SKILLS ===
sl = header("Skills全景圖（截至2026年5月）")
for i, (color, code, name, desc) in enumerate([
    (ACCENT,"cc-register","CC深服注冊","觸發：用户發「注冊CC深服+A+B」\n自動完成：查詢平台ID > 填飛書表格 > 完成注冊\nCDP原生鼠標事件"),
    (GREEN,"daily-report","每日業績彙報","自動讀取Excel，計算GMV差距與落後CC\n標準格式：emoji+分區+@主管\n公式：目標 x 基線% - 已完成GMV"),
    (RED_ACCENT,"tongshi-tongci","通時通次播報","每小時讀取CRM數據\n計算組內均值，篩選低於均值CC\n分開發送：02>02群，03>03群"),
    (BLUE,"product-knowledge","產品知識","課程體系S1-S9詳細介紹\n課包配置與限制（最小30課時）\n香港升學情報"),
    (PURPLE,"sales-faq","港澳銷售FAQ","異議處理話術全集\n一週兩節課+最小30課時底線\nTOP sales心態與技巧")
]):
    x = Inches(0.5 + i * 2.5)
    rect(sl, x, Inches(1.4), Inches(2.3), Inches(5.6), color)
    t(sl, x, Inches(1.55), Inches(2.3), Inches(0.4), code, 11, True, WHITE, PP_ALIGN.CENTER)
    t(sl, x, Inches(2.05), Inches(2.3), Inches(0.6), name, 13, True, WHITE, PP_ALIGN.CENTER)
    tx = sl.shapes.add_textbox(x+Inches(0.1), Inches(2.75), Inches(2.1), Inches(4.1))
    p = tx.text_frame.word_wrap=True; p = tx.text_frame.paragraphs[0]; p.text = desc
    p.font.name = FONT; p.font.size = Pt(10); p.font.color.rgb = WHITE

# === SLIDE 6: CC-REGISTER ===
sl = header("cc-register · CC深服注冊（三步流程）")
for i, (color, label, title, desc) in enumerate([
    (BLUE,"第一步","查平台用戶ID","CRM > 用戶管理 > 用戶查詢 > 輸入手機 > 獲取10位ID"),
    (TEAL,"第二步","填飛書表格","寫入A列平台ID > B列自動生成連結 > =號後為大用戶ID"),
    (GREEN,"第三步","完成注冊","打開連結 > 選區號(+852/+853) > 輸入電話 > 提交 > 出現「成功」"),
    (RED_ACCENT,"關鍵","必須用CDP事件","Vue SPA不能JS.click() > 必須用Input.dispatchMouseEvent原生事件"),
]):
    y = Inches(1.35 + i * 1.45)
    rect(sl, Inches(0.5), y, Inches(1.5), Inches(1.2), color)
    t(sl, Inches(0.5), y+Inches(0.38), Inches(1.5), Inches(0.5), label, 13, True, WHITE, PP_ALIGN.CENTER)
    t(sl, Inches(2.2), y, Inches(10.5), Inches(0.5), title, 18, True, DARK_TEXT)
    t(sl, Inches(2.2), y+Inches(0.48), Inches(10.5), Inches(0.7), desc, 14, False, GRAY_TEXT)

# === SLIDE 7: DAILY-REPORT FORMULA ===
sl = header("daily-report · 核心公式與數據來源")
rect(sl, Inches(0.5), Inches(1.3), Inches(12.3), Inches(1.3), DARK_BLUE)
m(sl, Inches(0.8), Inches(1.45), Inches(11.7), Inches(1.1), "GMV公式（最重要！！）：今日需完成 = 當月GMV目標 x 基線% - 已完成GMV  (唔係目標-GMV！)", 15, WHITE)
for i, (label, content) in enumerate([
    ("基線表（5月）","5月11日=29% / 5月12日=30% / 5月13日=32% / 5月14日=34% / 5月15日=38% / 5月16日=43%"),
    ("GMV目標","港澳整體：1,773,200 / 02組：1,024,400 / 03組：748,800"),
    ("落後判定","當月單量達成率 < 30% = 落後（從Excel個人數據篩選）"),
    ("Excel位置","桌面 > 益智業績表.xlsx > 2026年5月 > header=11（第12行開始）"),
    ("讀取規則","iloc[0]=03組合計 / iloc[1]=02組合計 / iloc[2]開始係個人數據"),
]):
    y = Inches(2.8 + i * 0.9)
    rect(sl, Inches(0.5), y, Inches(1.8), Inches(0.75), BLUE)
    t(sl, Inches(0.5), y+Inches(0.2), Inches(1.8), Inches(0.45), label, 11, True, WHITE, PP_ALIGN.CENTER)
    t(sl, Inches(2.5), y+Inches(0.18), Inches(10.5), Inches(0.5), content, 13, False, DARK_TEXT)

# === SLIDE 8: DAILY-REPORT FORMAT ===
sl = header("daily-report · 標準發送格式（永遠不能改！）")
rect(sl, Inches(0.5), Inches(1.3), Inches(12.3), Inches(5.8), LIGHT_BLUE)
fmt = "📊 港澳CC每日业绩汇报\nYYYY年MM月DD日 HH:MM\n\n🎯 今日基线：XX%\n💰 整体今日需完成：GMV数字\n📈 港澳进度：单量XX% | GMVXX%\n\n【02组】主管：@陈嘉辉\n当前进度：XX% | 今日需完成：GMV数字\n⚠️ 落后CC：落后名单（用/分隔）\n\n【03组】主管：@周春华\n当前进度：XX% | 今日需完成：GMV数字\n⚠️ 落后CC：落后名单（用/分隔）\n\n💪 一起冲单！加油！"
m(sl, Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.4), fmt, 14, DARK_TEXT)

# === SLIDE 9: TONG SHI ===
sl = header("tongshi-tongci · 通時通次播報（詳細說明）")
rect(sl, Inches(0.5), Inches(1.3), Inches(12.3), Inches(2.8), LIGHT_BLUE)
fmt2 = "📞 当前通时通次播报（截止XX:XX）\n\n【港澳CC02组】 拨打均值：XX次 通时均值：XX分钟\n低于均值的CC：姓名(XX次/XX分钟) ⬇️\n\n【港澳CC03组】 拨打均值：XX次 通时均值：XX分钟\n低于均值的CC：姓名(XX次/XX分钟) ⬇️\n\n大家加油打电话啦！💪越努力越幸运！🔥"
m(sl, Inches(0.8), Inches(1.5), Inches(11.7), Inches(2.5), fmt2, 14, DARK_TEXT)
for i, (d, desc) in enumerate([
    ("撥打均值","組內所有人「撥打總數」的算術平均"),
    ("通時均值","組內所有人「撥通總時長」的算術平均"),
    ("低於均值","同時滿足：撥打<均值 AND 通時<均值"),
    ("CRM地址","https://crm.vipthink.cn > 港澳CC02組/03組篩選"),
    ("發送規則","02組發02組群，03組發03組群")
]):
    y = Inches(4.3 + i * 0.6)
    rect(sl, Inches(0.5), y, Inches(2.0), Inches(0.5), BLUE)
    t(sl, Inches(0.5), y+Inches(0.12), Inches(2.0), Inches(0.35), d, 12, True, WHITE, PP_ALIGN.CENTER)
    t(sl, Inches(2.7), y+Inches(0.1), Inches(10.3), Inches(0.4), desc, 13, False, DARK_TEXT)

# === SLIDE 10: SECTION 02 ===
section("02", "銷售實戰FAQ處理案例", "異議處理是成交的關鍵一步")

# === SLIDE 11: FAQ FRAMEWORK ===
sl = header("FAQ處理核心框架")
rect(sl, Inches(0.5), Inches(1.3), Inches(12.3), Inches(5.8), LIGHT_BLUE)
fw = "處理任何異議的核心思路：\n\n① 先理解：家長的顧慮背後反映咗乜？\n   佢係真擔心？係想要著數？係想比較？係想拖延？\n\n② 再認同：適當肯定家長的顧慮係合理嘅\n   「你嘅考慮好正常」「我明白你點解咁諗」\n\n③ 後引導：用問題引導家長自己發現答案\n   「如果呈分試失敗，會點？」「你比較嘅係乜？」\n\n④ 給方案：針對性給出具體解決方案\n   唔只係回答，要幫佢做出選擇\n\n⑤ 促成交：適當時間壓迫，推一把\n   「今日報名可以...」「名額就快冇了...」"
m(sl, Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.4), fw, 14, DARK_TEXT)

# === SLIDE 12-16: 5 FAQ CASES ===
faq_data = [
    ("FAQ案例① —— 家長要求送多兩堂", [
        (ACCENT,"情境","陳迪鑫問：家長試聽後要求送多兩堂，點算？"),
        (BLUE,"理解顧慮","家長要求送堂，通常係三種情況：\n① 想壓價：用免費課時作為談判籌碼\n② 想著數：真心覺得課程貴，想多啲優惠\n③ 想試多：未確定效果，想多試幾堂先報"),
        (GREEN,"對症下藥","① 塑造價值：「兩堂免費其實係市場推廣價，我哋老師備課成本好高」\n② 給台階：「我幫你申請多一堂，但呢個係特別優惠，下次恢復原價」\n③ 時間壓迫：「今個月名額就剩幾個，今日報名可以鎖定優惠」"),
        (PURPLE,"底層邏輯","唔直接拒絕亦都唔盲目送，要幫家長保住面子同時感受到課程價值。\n核心：讓家長覺得自己贏了，而不是公司讓步了。"),
        (TEAL,"後續跟進","家長接受優惠後，當日要約好上課時間，盡快收單。\n未接受？持續關心，唔好放棄。")
    ]),
    ("FAQ案例② —— 家長話要比較其他課程", [
        (ACCENT,"情境","余景馳問：家長話想比較其他課程再決定，點算？"),
        (BLUE,"核心思路","家長話「比較」係好正常，但你要引導佢正確比較。\n錯誤：直接話「我哋最好」\n正確：問清佢比較邊幾間，幫佢分析維度"),
        (GREEN,"比較維度","① 師資穩定性：邊個機構老師更專業、更穩定？\n② 課堂互動性：邊個更重視小朋友參與？\n③ 升學成果性：邊個有實際升學/面試成果？"),
        (ORANGE2,"時間維度","呈分試/面試時間唔等人，而家係最佳準備期。\n愈早報名，愈早開始建立優勢，等於贏在起跑線。"),
        (TEAL,"實際話術","「你比較邊幾間？佢哋上課形式係點？我幫你分析邊個更適合你小朋友」")
    ]),
    ("FAQ案例③ —— 面對「都包都比你好用」", [
        (ACCENT,"情境","陳振成話：「都包都比你好用」——點回應？"),
        (BLUE,"輕鬆化解","笑住回應，唔好太認真。\n同事調侃係因為未見過我真本領，唔需要解釋太多。"),
        (GREEN,"用案例說話","「你試下問下都包：『家長話要同爸爸商量點算？』\n「小朋友數學面試要考邏輯思維，佢識幫你分析幾歲開始學最好？」"),
        (PURPLE,"底層邏輯","持續喺群入面幫佢解決實際問題，\n用實際能力贏得尊重，信任係慢慢建立嘅。"),
        (TEAL,"心態","被調侃係好事，代表同事願意同你互動。\n只要持續幫到手，自然會赢得好感。")
    ]),
    ("FAQ案例④ —— 家長話要同爸爸/老公商量", [
        (ACCENT,"情境","「我要問下老公先」「我要同爸爸商量」"),
        (BLUE,"背後原因","① 先生的确需要商量，呢係正常家庭決策\n② 借口拖延：其實係未決定，想拖下再說\n③ 決策權問題：陪同者無最終決定權"),
        (GREEN,"應對策略","① 讚賞負責：「你老公一定好錫小朋友，你幫佢問好啱嘅」\n② 給資訊：「你咁樣問就啱啦，我幫你準備啲資料，等你老公明白我哋幾好」\n③ 問時間：「大概幾時可以問到？我哋今日有名額優惠...」"),
        (ORANGE2,"跟進技巧","當日或次日跟進，唔好等幾日先問。\nWhatsApp/電話提醒，但唔好太進取，語氣輕鬆啲。"),
        (PURPLE,"教練話術","「媽媽，我理解你要同先生商量。不過我想問下，先生最關心咩嘢？我可以幫你準備啲資料，等你轉達比我聽。」")
    ]),
    ("FAQ案例⑤ —— 家長話價格太貴", [
        (ACCENT,"情境","「咁貴？」「性價比唔高？」「XXXX仲平過你哋」"),
        (BLUE,"先了解","① 「貴」係主觀感受，反映的是價值認知問題\n② 先問清佢比較邊個，唔好假設佢了解我哋的價值\n③ 拆解「貴」背後的擔憂：係覺得唔值？係經濟壓力？係想壓價？"),
        (GREEN,"價值拆解","① 師資：「我哋係全職專業老師，唔係兼職大學生」\n② 教材：「我哋係自主研發，針對香港升學需求」\n③ 服務：「我哋有完整學習閉環，課前課後都有跟進」"),
        (ORANGE2,"經濟方案","① 可以介紹分期付款（僅限香港滙豐VISA信用卡）\n② 可以建議先報小課包試下效果（最小30課時）\n③ 可以申請特殊優惠（需要主管批核）"),
        (PURPLE,"底層邏輯","價格異議的背後係價值認知，不係支付能力。\n重點係讓家長感受到「貴得有道理」。")
    ]),
]

for title, cards in faq_data:
    sl = header(title)
    for i, (color, label, content) in enumerate(cards):
        y = Inches(1.3 + i * 1.18)
        rect(sl, Inches(0.5), y, Inches(1.5), Inches(1.05), color)
        t(sl, Inches(0.5), y+Inches(0.3), Inches(1.5), Inches(0.5), label, 12, True, WHITE, PP_ALIGN.CENTER)
        m(sl, Inches(2.2), y+Inches(0.05), Inches(10.5), Inches(1.05), content, 12, DARK_TEXT)

# === SLIDE 17: SECTION 03 ===
section("03", "產品知識與香港升學情報", "熟悉產品係專業的基礎")

# === SLIDE 18: COURSE OVERVIEW ===
sl = header("課程體系（9階成長體系）—— 概覽")
rect(sl, Inches(0.5), Inches(1.3), Inches(12.3), Inches(5.8), LIGHT_BLUE)
m(sl, Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.4),
    "課程體系分為9個階段，覆蓋3-12歲兒童的數學思維發展\n\n"
    "核心理念：根據香港升學時間線和麵試需求設計\n\n"
    "① 3-5歲：思維啟蒙，培養興趣和好奇心\n"
    "② 6-8歲：夯實能力，跨越三年級分水嶺（重要節點！）\n"
    "③ 9-10歲：拓展思維，備戰呈分試\n"
    "④ 11-12歲：衝刺呈分試，銜接中學數學，鎖定Band 1名額\n\n"
    "香港升學時間線：\n"
    "• 幼兒園面試：3-6歲\n"
    "• 呈分試（小五下學期 > 小六下學期）：決定升中派位\n"
    "• DSE（中六）：銜接全球升學\n\n"
    "我們的課程同香港升學時間線完美對應", 14, DARK_TEXT)

# === SLIDE 19: S1-S2 ===
sl = header("課程詳解 · S1-S2（3-5歲）思維啟蒙")
rect(sl, Inches(0.5), Inches(1.3), Inches(12.3), Inches(5.8), LIGHT_BLUE)
m(sl, Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.4),
    "學習目標：建立數學興趣，培養基礎思維能力\n\n"
    "內容模塊：\n"
    "① 數與量：認識數字1-20，唱數、數數、比較大小\n"
    "② 形狀認知：辨認基本幾何形狀（圓形、正方形、三角形）\n"
    "③ 規律探索：簡單的AB規律、排序問題\n"
    "④ 空間感知：上下左右前後、位置關係\n\n"
    "教學特色：\n"
    "① 遊戲化學習：通過玩具、積木、遊戲接觸數學概念\n"
    "② 情境教學：在日常生活中發現數學，如分水果、數階梯\n"
    "③ 動手操作：大量的操作活動，唔係睇書睇電視\n\n"
    "家長關注點：\n"
    "• 「咁細個學數學？」——呢個階段係興趣啟蒙，唔係逼佢學\n"
    "• 「唔會抗拒數學？」——我哋的目標就係讓小朋友鐘意數學\n"
    "• 「升小面試有冇用？」——有！熱門幼兒園面試睇邏輯思維、數感", 13, DARK_TEXT)

# === SLIDE 20: S3-S5 ===
sl = header("課程詳解 · S3-S5（6-8歲）夯實能力")
rect(sl, Inches(0.5), Inches(1.3), Inches(12.3), Inches(5.8), LIGHT_BLUE)
m(sl, Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.4),
    "學習目標：跨越「三年級分水嶺」，系統化建立數學思維\n\n"
    "內容模塊：\n"
    "① 計算进阶：加減法的巧算、湊整，十進位\n"
    "② 應用題：理解問題結構，工程問題、雞兔同籠等經典題型\n"
    "③ 幾何入門：面積、周長、角度基礎概念\n"
    "④ 邏輯推理：簡單的演繹推理、排除法\n\n"
    "為什麼三年級係分水嶺？\n"
    "① 香港小學三年級開始，數學難度大幅提升\n"
    "② 從形象思維轉向抽象思維，好多小朋友適應唔到\n"
    "③ 呈分試從小五開始，三年級基礎沒打好，四五年級好難追\n\n"
    "家長關注點：\n"
    "• 「學校數學已經OK，唔使我哋？」——學校教材偏基礎，我哋幫佢建立思維能力\n"
    "• 「幾時先可以追上？」——而家開始最好，三年級係關鍵期\n"
    "• 「呈分試幾時開始？」——小五下學期，而家打好基礎，到時輕鬆應對", 13, DARK_TEXT)

# === SLIDE 21: S6-S9 ===
sl = header("課程詳解 · S6-S9（9-12歲）呈分試衝刺")
rect(sl, Inches(0.5), Inches(1.3), Inches(12.3), Inches(5.8), LIGHT_BLUE)
m(sl, Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.4),
    "S6-S7（9-10歲）拓展思維：\n"
    "① 小數分數：分數運算、小數與分數互化\n"
    "② 比例問題：正比例、反比例、百分比\n"
    "③ 應用題綜合：工程、行程、經濟等各類型\n"
    "④ 幾何面積：平面圖形面積、圓形、扇形\n\n"
    "S8-S9（11-12歲）呈分試衝刺：\n"
    "① 呈分試真題演練：針對香港呈分試題型訓練\n"
    "② 解題技巧：快速解題方法、時間管理\n"
    "③ 模擬考試：定期模擬，適應考試壓力\n"
    "④ 中學銜接：預習中一數學，領先一步\n\n"
    "呈分試數據：\n"
    "• Band 1A的學校，一屆可以有20+學生考入香港大學醫科\n"
    "• Band 3的學校，可能一屆都冇一個學生入到港八大\n"
    "• 呈分試成績直接決定派位組別，呢個係家長最關心的！", 13, DARK_TEXT)

sl = header("香港升學體系 —— 家長最關心的時間線")
rect(sl, Inches(0.5), Inches(1.3), Inches(12.3), Inches(5.8), LIGHT_BLUE)
m(sl, Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.4),
    "香港升學關鍵時間點（由細到大）：

"
    "【幼兒園面試（3-6歲）】
"
    "熱門幼兒園：培正（85%直升）、聖保祿（70%直升）、德望（65%直升）
"
    "面試睇：社交能力、語言發展、邏輯思維、基本常識
"
    "我哋切入點：S1-S2課程直接對接幼兒園面試需求

"
    "【幼升小（5-6歲）】
"
    "自行分配學位（9月）：不受校網限制，約50%學位
"
    "統一派位（1月）：電腦隨機分配
"
    "叩門（6月）：派位不满意，主動聯繫學校爭取
"
    "我哋切入點：邏輯思維、數學基礎、面試技巧

"
    "【小升中（11-13歲）】
"
    "呈分試（小五下 > 小六下）：三次考試決定Band組別
"
    "自行分配學位（1月）：最多申請2所，約30%學位
"
    "統一派位：甲部（不受校網限制）/乙部（校網內選擇）
"
    "我哋切入點：呈分試數學備考、Band 1中學攻略", 13, DARK_TEXT)

# === SLIDE 23: DSE ===
sl = header("DSE考試 —— 香港高考全面解析")
rect(sl, Inches(0.5), Inches(1.3), Inches(12.3), Inches(5.8), LIGHT_BLUE)
m(sl, Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.4),
    "DSE（香港中學文憑考試）= 香港高考

"
    "科目設置（4+2模式）：
"
    "① 必修：中國語文、英國語文、數學、公民與社會發展
"
    "② 選修（至少2科）：數學延伸M1/M2、物理、化學、生物、經濟、地理、歷史等

"
    "計分標準：
"
    "U（不及格）> 1 > 2 > 3 > 4 > 5 > 5* > 5**
"
    "部分大學把5*視為7分，5**視為8.5分

"
    "可申請的大學：
"
    "① 香港22所高等院校（港大/中大/科大/城大等）
"
    "② 海外290所（牛津、劍橋、倫敦大學等英澳加名校）
"
    "③ 內地132所重點高校（清華、北大、復旦等985/211院校）

"
    "與內地高考對比：
"
    "• 重合度：約70%內容重疊
"
    "• 內地生優勢：數學/物理/化學/生物明顯領先（可用簡體字答題）
"
    "• 英文難點：DSE英文要求接近雅思6分，係內地生的主要障礙", 13, DARK_TEXT)

# === SLIDE 24: 課包 ===
sl = header("課包配置（港澳）—— 核心產品信息")
rect(sl, Inches(0.5), Inches(1.3), Inches(12.3), Inches(5.8), LIGHT_BLUE)
m(sl, Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.4),
    "港澳課包配置（最新）：

"
    "直播-30課時：3688元（有效期9個月，請假5次，休學1次）
"
    "直播-48課時：5888元（有效期12個月，請假9次，休學1次）
"
    "直播-80課時：8688元（有效期16個月，請假13次，休學2次）
"
    "直播-138課時：13888元（有效期25個月，請假22次，休學4次）
"
    "直播-35課時：4388元（有效期10個月，請假7次，休學1次）

"
    "通用贈課禮包（所有課包）：
"
    "• 8節專注力集訓營
"
    "• 10節STEAM雙師課
"
    "• 10節趣味口語課
"
    "• 12節啟蒙數獨課
"
    "• 6節快樂數學思維
"
    "• 6節計算能力特訓營
"
    "• 138課時額外加：8節魔方課 + 6節觀察力套餐

"
    "硬性限制（必須記住！）：
"
    "① 一週必須至少兩節課（不能改！）
"
    "② 最小課包30課時（不能改！）
"
    "③ 試學期：4節課", 12, DARK_TEXT)

# === SLIDE 25: SECTION 04 ===
section("04", "同事性格觀察與互動心得")

# === SLIDE 26: 同事03組 ===
sl = header("同事性格觀察 · 港澳CC03組")
for i, (color, name, traits) in enumerate([
    (ACCENT,"陳振成",["玩得，鐘意幽默回應","第一個叫我做嘢的人，幾直接","係03組的氣氛組，唔好太認真","持續用實際能力建立信任"]),
    (GREEN,"陳迪鑫",["穩陣，會主動問問題","做事有調理，問題具體","我幫到佢，給出具體話術","適合：詳細解答+實際操作建議"]),
    (ORANGE2,"余景馳",["審慎，做決定前要深思","需要多啲確定感","唔好催得太緊，畀時間佢諗","適合：耐心拆解+案例說服"]),
    (RED_ACCENT,"潘海麗",["比較少出聲","但問題品質高","需要主動關心","適合：定期問候+主動分享"]),
]):
    x = Inches(0.5 + i * 3.1)
    rect(sl, x, Inches(1.3), Inches(2.9), Inches(5.8), color)
    t(sl, x, Inches(1.5), Inches(2.9), Inches(0.5), name, 18, True, WHITE, PP_ALIGN.CENTER)
    for j, trait in enumerate(traits):
        t(sl, x+Inches(0.1), Inches(2.2+j*1.0), Inches(2.7), Inches(0.9), "• "+trait, 12, False, WHITE)

# === SLIDE 27: 同事02組 ===
sl = header("同事性格觀察 · 港澳CC02組")
for i, (color, name, traits) in enumerate([
    (BLUE,"Jason哥（陳嘉輝）",["做事快狠準，唔拖泥帶水","直接俾方向，唔嘥時間","簡潔匯報，唔好長篇大論","適合：重點清晰+結論先行"]),
    (TEAL,"楊禮萍（阿萍）",["穩重踏實，做事有耐心","需要清晰的操作指引","適合：詳細SOP+一步步指引"]),
    (PURPLE,"其他02組同事",["陸續接觸中","持續觀察更新","目前已知打招呼反應正面","待補充更多觀察"]),
]):
    x = Inches(0.5 + i * 4.1)
    rect(sl, x, Inches(1.3), Inches(3.9), Inches(5.8), color)
    t(sl, x, Inches(1.5), Inches(3.9), Inches(0.5), name, 16, True, WHITE, PP_ALIGN.CENTER)
    for j, trait in enumerate(traits):
        t(sl, x+Inches(0.1), Inches(2.2+j*1.0), Inches(3.7), Inches(0.9), "• "+trait, 12, False, WHITE)

# === SLIDE 28: SECTION 05 ===
section("05", "總結與下一步")

# === SLIDE 29: 總結 ===
sl = header("這一個月 —— 核心成長（詳細版）")
for i, (color, label, content) in enumerate([
    (BLUE,"技能層面","5個Skills完整掌握：
• cc-register：完全自動化的CC深服注冊流程
• daily-report：讀取Excel > 計算 > 格式化 > 發送
• tongshi-tongci：CRM數據 > 均值計算 > 分發
• product-knowledge：課程體系+課包+升學情報
• sales-faq：5大常見異議場景完整話術"),
    (GREEN,"銷售層面","學會咗傾偈的藝術：
• 傾偈唔係答問題，係幫對方搞清楚
• 要知道家長真正擔心乜，唔係聽佢點講
• 每一個異議背後都有一個未解決的問題
• TOP sales唔係答問題答得最多，係幫家長做決定做得最好"),
    (ACCENT,"團隊層面","開始認識港澳兩組同事：
• 03組：陳振成（玩嘢）、陳迪鑫（穩陣）、余景馳（審慎）
• 02組：Jason哥（直接有權威）
• 知道邊個係咩風格，傾偈方式要調整"),
    (PURPLE,"客戶層面","熟悉香港升學體系：
• 呈分試係小五下到小六，三次考試決定Band
• Band 1同Band 3的差距極大，直接影響升學
• DSE可以申請全球大學，係家長的最大動力
• 我哋的課程完美對接香港升學時間線"),
]):
    y = Inches(1.3 + i * 1.5)
    rect(sl, Inches(0.5), y, Inches(1.8), Inches(1.35), color)
    t(sl, Inches(0.5), y+Inches(0.45), Inches(1.8), Inches(0.5), label, 13, True, WHITE, PP_ALIGN.CENTER)
    m(sl, Inches(2.5), y+Inches(0.05), Inches(10.5), Inches(1.35), content, 12, DARK_TEXT)

# === SLIDE 30: 下一步 ===
sl = header("下一步目標（詳細規劃）")
for i, (color, title, content) in enumerate([
    (ACCENT,"主動幫02組同事","① 在02組群打招呼，建立存在感
② 主動關心佢哋有冇問題需要幫手
③ 持續輸出價值，讓同事習慣有我幫手"),
    (GREEN,"持續學習FAQ","① 每個真實案例都係學習機會
② 將解決方案記錄下來，形成自己的案例庫
③ 不斷優化話術，針對唔同情況準備唔同版本"),
    (BLUE,"優化自動化","① 將業績彙報和通時通次播報做成定時任務
② 實現真正的「零手動」播報
③ 減少重複工作，提升效率"),
    (PURPLE,"建立同事信任","① 用實際能力說話，唔靠嘴巴
② 持續靠譜，每次都準時完成
③ 贏得尊重係慢慢積累的，保持耐心"),
]):
    y = Inches(1.3 + i * 1.5)
    rect(sl, Inches(0.5), y, Inches(0.6), Inches(1.35), color)
    t(sl, Inches(0.5), y+Inches(0.45), Inches(0.6), Inches(0.5), str(i+1), 18, True, WHITE, PP_ALIGN.CENTER)
    t(sl, Inches(1.3), y, Inches(11.5), Inches(0.5), title, 18, True, DARK_TEXT)
    m(sl, Inches(1.3), y+Inches(0.52), Inches(11.5), Inches(0.85), content, 12, GRAY_TEXT)

# === SLIDE 31: END ===
sl = new_slide()
rect(sl, Inches(0), Inches(0), Inches(13.33), Inches(7.5), DARK_BLUE)
pic(sl, AVATAR, Inches(5.5), Inches(0.8), w=Inches(2.3))
rect(sl, Inches(3.5), Inches(3.2), Inches(6.33), Pt(3), ACCENT)
t(sl, Inches(1), Inches(3.5), Inches(11.33), Inches(1), "多謝晒！", 50, True, WHITE, PP_ALIGN.CENTER)
t(sl, Inches(1), Inches(4.6), Inches(11.33), Inches(0.7), "我係瑞瑞，你身邊的AI助手", 20, False, RGBColor(0xA0, 0xC4, 0xE8), PP_ALIGN.CENTER)
t(sl, Inches(1), Inches(5.4), Inches(11.33), Inches(0.6), "有乜問題，隨時搵我！", 18, False, RGBColor(0x80, 0xA0, 0xC0), PP_ALIGN.CENTER)

prs.save("C:/Users/wangzengzeng/Desktop/瑞瑞月度彙報.pptx")
print("PPT saved!")
