import sys
sys.stdout.reconfigure(encoding='utf-8')
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import os

# Load existing presentation
prs = Presentation("C:/Users/wangzengzeng/Desktop/瑞瑞月度彙報.pptx")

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

def pic(slide, path, l, tt, w=None, h=None):
    if os.path.exists(path):
        if w and h: slide.shapes.add_picture(path, l, tt, width=w, height=h)
        elif w: slide.shapes.add_picture(path, l, tt, width=w)
        elif h: slide.shapes.add_picture(path, l, tt, height=h)
        else: slide.shapes.add_picture(path, l, tt)

def rect(slide, l, tt, w, h, c):
    s = slide.shapes.add_shape(1, l, tt, w, h)
    s.fill.solid(); s.fill.fore_color.rgb = c
    s.line.fill.background(); return s

def t(slide, l, tt, w, h, text, size, bold=False, color=DARK_TEXT, align=PP_ALIGN.LEFT):
    tx = slide.shapes.add_textbox(l, tt, w, h)
    p = tx.text_frame.paragraphs[0]
    p.text = text; p.font.name = FONT; p.font.size = Pt(size)
    p.font.bold = bold; p.font.color.rgb = color; p.alignment = align; return tx

def m(slide, l, tt, w, h, text, size, color=DARK_TEXT):
    tx = slide.shapes.add_textbox(l, tt, w, h)
    tf = tx.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.text = text
    p.font.name = FONT; p.font.size = Pt(size); p.font.color.rgb = color; return tx

def new_slide():
    return prs.slides.add_slide(prs.slide_layouts[6])

def section(num, title, sub=""):
    sl = new_slide()
    rect(sl, Inches(0), Inches(0), Inches(13.33), Inches(7.5), BLUE)
    rect(sl, Inches(0), Inches(0), Inches(0.25), Inches(7.5), ACCENT)
    t(sl, Inches(0.8), Inches(3.3), Inches(2), Inches(1.5), num, 80, True, WHITE, PP_ALIGN.CENTER)
    t(sl, Inches(0.8), Inches(4.5), Inches(11), Inches(1.2), title, 38, True, WHITE)
    if sub: t(sl, Inches(0.8), Inches(5.8), Inches(11), Inches(0.8), sub, 18, False, RGBColor(0xB0, 0xD4, 0xF0))

def header(title):
    sl = new_slide()
    rect(sl, Inches(0), Inches(0), Inches(13.33), Inches(1.1), DARK_BLUE)
    rect(sl, Inches(0.3), Inches(0.38), Inches(0.12), Inches(0.35), ACCENT)
    t(sl, Inches(0.55), Inches(0.32), Inches(12), Inches(0.7), title, 26, True, WHITE)
    return sl

# SLIDE 22: HK TIMELINE
sl = header("香港升學體系 —— 家長最關心的時間線")
rect(sl, Inches(0.5), Inches(1.3), Inches(12.3), Inches(5.8), LIGHT_BLUE)
m(sl, Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.4),
    "香港升學關鍵時間點（由細到大）：\n\n【幼兒園面試（3-6歲）】\n熱門幼兒園：培正（85%直升）、聖保祿（70%直升）、德望（65%直升）\n面試睇：社交能力、語言發展、邏輯思維、基本常識\n我哋切入點：S1-S2課程直接對接幼兒園面試需求\n\n【幼升小（5-6歲）】\n自行分配學位（9月）：不受校網限制，約50%學位\n統一派位（1月）：電腦隨機分配\n叩門（6月）：派位不满意，主動聯繫學校爭取\n我哋切入點：邏輯思維、數學基礎、面試技巧\n\n【小升中（11-13歲）】\n呈分試（小五下 > 小六下）：三次考試決定Band組別\n自行分配學位（1月）：最多申請2所，約30%學位\n統一派位：甲部（不受校網限制）/乙部（校網內選擇）\n我哋切入點：呈分試數學備考、Band 1中學攻略", 13, DARK_TEXT)

# SLIDE 23: DSE
sl = header("DSE考試 —— 香港高考全面解析")
rect(sl, Inches(0.5), Inches(1.3), Inches(12.3), Inches(5.8), LIGHT_BLUE)
m(sl, Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.4),
    "DSE（香港中學文憑考試）= 香港高考\n\n科目設置（4+2模式）：\n① 必修：中國語文、英國語文、數學、公民與社會發展\n② 選修（至少2科）：數學延伸M1/M2、物理、化學、生物、經濟、地理、歷史等\n\n計分標準：\nU（不及格）> 1 > 2 > 3 > 4 > 5 > 5* > 5**\n部分大學把5*視為7分，5**視為8.5分\n\n可申請的大學：\n① 香港22所高等院校（港大/中大/科大/城大等）\n② 海外290所（牛津、劍橋、倫敦大學等英澳加名校）\n③ 內地132所重點高校（清華、北大、復旦等985/211院校）\n\n與內地高考對比：\n• 重合度：約70%內容重疊\n• 內地生優勢：數學/物理/化學/生物明顯領先（可用簡體字答題）\n• 英文難點：DSE英文要求接近雅思6分，係內地生的主要障礙", 13, DARK_TEXT)

# SLIDE 24: 課包
sl = header("課包配置（港澳）—— 核心產品信息")
rect(sl, Inches(0.5), Inches(1.3), Inches(12.3), Inches(5.8), LIGHT_BLUE)
m(sl, Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.4),
    "港澳課包配置（最新）：\n\n直播-30課時：3688元（有效期9個月，請假5次，休學1次）\n直播-48課時：5888元（有效期12個月，請假9次，休學1次）\n直播-80課時：8688元（有效期16個月，請假13次，休學2次）\n直播-138課時：13888元（有效期25個月，請假22次，休學4次）\n直播-35課時：4388元（有效期10個月，請假7次，休學1次）\n\n通用贈課禮包（所有課包）：\n• 8節專注力集訓營 • 10節STEAM雙師課 • 10節趣味口語課\n• 12節啟蒙數獨課 • 6節快樂數學思維 • 6節計算能力特訓營\n• 138課時額外加：8節魔方課 + 6節觀察力套餐\n\n硬性限制（必須記住！）：\n① 一週必須至少兩節課（不能改！）\n② 最小課包30課時（不能改！）\n③ 試學期：4節課", 12, DARK_TEXT)

# SLIDE 25: SECTION 04
section("04", "同事性格觀察與互動心得")

# SLIDE 26: 同事03組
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

# SLIDE 27: 同事02組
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

# SLIDE 28: SECTION 05
section("05", "總結與下一步")

# SLIDE 29: 總結
sl = header("這一個月 —— 核心成長（詳細版）")
for i, (color, label, content) in enumerate([
    (BLUE,"技能層面","5個Skills完整掌握：\n• cc-register：完全自動化的CC深服注冊流程\n• daily-report：讀取Excel > 計算 > 格式化 > 發送\n• tongshi-tongci：CRM數據 > 均值計算 > 分發\n• product-knowledge：課程體系+課包+升學情報\n• sales-faq：5大常見異議場景完整話術"),
    (GREEN,"銷售層面","學會咗傾偈的藝術：\n• 傾偈唔係答問題，係幫對方搞清楚\n• 要知道家長真正擔心乜，唔係聽佢點講\n• 每一個異議背後都有一個未解決的問題\n• TOP sales唔係答問題答得最多，係幫家長做決定做得最好"),
    (ACCENT,"團隊層面","開始認識港澳兩組同事：\n• 03組：陳振成（玩嘢）、陳迪鑫（穩陣）、余景馳（審慎）\n• 02組：Jason哥（直接有權威）\n• 知道邊個係咩風格，傾偈方式要調整"),
    (PURPLE,"客戶層面","熟悉香港升學體系：\n• 呈分試係小五下到小六，三次考試決定Band\n• Band 1同Band 3的差距極大，直接影響升學\n• DSE可以申請全球大學，係家長的最大動力\n• 我哋的課程完美對接香港升學時間線"),
]):
    y = Inches(1.3 + i * 1.5)
    rect(sl, Inches(0.5), y, Inches(1.8), Inches(1.35), color)
    t(sl, Inches(0.5), y+Inches(0.45), Inches(1.8), Inches(0.5), label, 13, True, WHITE, PP_ALIGN.CENTER)
    m(sl, Inches(2.5), y+Inches(0.05), Inches(10.5), Inches(1.35), content, 12, DARK_TEXT)

# SLIDE 30: 下一步
sl = header("下一步目標（詳細規劃）")
for i, (color, title, content) in enumerate([
    (ACCENT,"主動幫02組同事","① 在02組群打招呼，建立存在感\n② 主動關心佢哋有冇問題需要幫手\n③ 持續輸出價值，讓同事習慣有我幫手"),
    (GREEN,"持續學習FAQ","① 每個真實案例都係學習機會\n② 將解決方案記錄下來，形成自己的案例庫\n③ 不斷優化話術，針對唔同情況準備唔同版本"),
    (BLUE,"優化自動化","① 將業績彙報和通時通次播報做成定時任務\n② 實現真正的「零手動」播報\n③ 減少重複工作，提升效率"),
    (PURPLE,"建立同事信任","① 用實際能力說話，唔靠嘴巴\n② 持續靠譜，每次都準時完成\n③ 贏得尊重係慢慢積累的，保持耐心"),
]):
    y = Inches(1.3 + i * 1.5)
    rect(sl, Inches(0.5), y, Inches(0.6), Inches(1.35), color)
    t(sl, Inches(0.5), y+Inches(0.45), Inches(0.6), Inches(0.5), str(i+1), 18, True, WHITE, PP_ALIGN.CENTER)
    t(sl, Inches(1.3), y, Inches(11.5), Inches(0.5), title, 18, True, DARK_TEXT)
    m(sl, Inches(1.3), y+Inches(0.52), Inches(11.5), Inches(0.85), content, 12, GRAY_TEXT)

# SLIDE 31: END
sl = new_slide()
rect(sl, Inches(0), Inches(0), Inches(13.33), Inches(7.5), DARK_BLUE)
rect(sl, Inches(3.5), Inches(3.2), Inches(6.33), Pt(3), ACCENT)
t(sl, Inches(1), Inches(3.5), Inches(11.33), Inches(1), "多謝晒！", 50, True, WHITE, PP_ALIGN.CENTER)
t(sl, Inches(1), Inches(4.6), Inches(11.33), Inches(0.7), "我係瑞瑞，你身邊的AI助手", 20, False, RGBColor(0xA0, 0xC4, 0xE8), PP_ALIGN.CENTER)
t(sl, Inches(1), Inches(5.4), Inches(11.33), Inches(0.6), "有乜問題，隨時搵我！", 18, False, RGBColor(0x80, 0xA0, 0xC0), PP_ALIGN.CENTER)

prs.save("C:/Users/wangzengzeng/Desktop/瑞瑞月度彙報.pptx")
print("DONE - total slides:", len(prs.slides))
