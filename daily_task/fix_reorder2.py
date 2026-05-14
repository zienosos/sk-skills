s22 = new_slides[-1] if new_slides else None
R(s22, 0, 0, 10, 5.7, fill=WHITE)
SecNum(s22, "03")
T(s22, "核心認知②：銷售方法論", 1.1, 0.18, 8.5, 0.55, sz=20, bold=True, color=DARK)
T(s22, "三性話術 x 決策人判斷 x 死單破解", 1.1, 0.7, 8.5, 0.35, sz=11, color=GRAY)
R(s22, 0.3, 1.08, 9.4, 0.05, fill=BLUE)
R(s22, 0.3, 1.2, 9.4, 0.38, fill=LTRED)
L(s22, [("三性核心：「家長為什麼要現在報名？為什麼一定要報你們？」",True,RED,12)], 0.45, 1.25, 9.1, ds=12)
xs=[(RED,"① 重要性",["「Band 1和Band 3差距有多大？Band 1","一屆20幾人考上港大，Band 3可能冇一個」","「3-6歲大腦黃金期，投資效果將來3-5倍」"]),(ORANGE,"② 緊迫性",["「K3面試：圖形推理、排序題現在就要準備」","「呈分試小五下學期開始，數學權重最高」","「現在不學，到時臨急抱佛腳就太遲了」"]),(GREEN,"③ 有效性",["「50萬付費學員驗證效果，靠的是口碑」","「我們不是普通補習，而是培養思維能力」","「見到陌生題目唔會驚，呢個先係最值錢的」"])]
x=0.3
for color,title,items in xs:
    R(s22, x, 1.68, 3.0, 0.35, fill=color)
    T(s22, title, x+0.1, 1.71, 2.8, 0.28, sz=12, bold=True, color=WHITE)
    R(s22, x, 2.03, 3.0, 0.92, fill=WHITE, line=color, lw=0.5)
    L(s22, items, x+0.1, 2.08, 2.8, ds=10)
    x+=3.2
card3(s22, 0.3, 3.08, 4.5, 1.85, BLUE, "決策人判斷三步", [("第一步：開場判斷",True,BLUE,10),"「今日媽咪定爹哋陪小朋友上課？」",("第二步：協調評估",True,BLUE,10),"「爹哋主要關心效果/時間/價格？」",("第三步：主動跟進",True,BLUE,10),"「我可以今晚打電話俾爹哋介紹課程」"])
card3(s22, 5.1, 3.08, 4.6, 1.85, RED, "「考慮下」死單破解五步", [("① 真誠問",True,RED,10),"「如果問題能解決，你會考慮嗎？」",("② 舉例子",True,RED,10),"「有家長解答三個問題後當場報了」",("③ 低風險鎖定",True,RED,10),"「先報短期，4節課鑑賞期，唔滿意可退」",("④ 封殺退路",True,RED,10),"「今日報名可鎖定今個月優惠名額」",("⑤ 鎖定時間",True,RED,10),"「今晚發總結，明晚我再打俾你」"])
print(f'New slide 22 added. Total: {len(prs.slides)}')

# NEW 23: 香港升學課程對照表
s23 = prs.slides.add_slide(blank); new_slides.append(s23)
R(s23, 0, 0, 10, 5.7, fill=WHITE)
SecNum(s23, "03")
T(s23, "核心認知③：香港升學 x 課程對照", 1.1, 0.18, 8.5, 0.55, sz=20, bold=True, color=DARK)
T(s23, "家長高頻問題：「你哋和學校學的一樣嗎？」", 1.1, 0.7, 8.5, 0.35, sz=11, color=GRAY)
R(s23, 0.3, 1.08, 9.4, 0.05, fill=BLUE)
R(s23, 0.3, 1.15, 9.4, 0.48, fill=LTBLUE)
L(s23, [("標準答法：「我們的課程和香港學校同步，但更系統、更超前。」",False,DARK,11),("香港學校教什麼我們都有，而且我們教的是方法，不只是計算。比如P1，我們S4已經學破十法。」",False,DARK,11)], 0.45, 1.2, 9.1, ds=11)
for hdr,lx,w in [("香港年級",0.3,2.3),("豌豆級別",2.65,1.8),("香港學校內容",4.5,2.8),("豌豆領先點",7.35,2.35)]:
    R(s23, lx, 1.78, w, 0.38, fill=BLUE)
    T(s23, hdr, lx+0.08, 1.81, w-0.12, 0.3, sz=11, bold=True, color=WHITE)
rows=[("K1-K2","S1-S2","10以內數認知、比較大小/長短","更系統，有推理維度"),("K3","S2-S3","20以內數感、基本加減","超前1年"),("P1","S3-S4","10-100以內計算、破十法","超前1年，學方法"),("P2","S5-S6","乘除法、分數初步","超前且有奧數維度"),("P3+","S7-S9","備考呈分試/港澳盃/華夏盃","奧數/面試準備")]
y=2.21
for i,(hk,wz,hk_c,wz_a) in enumerate(rows):
    bg=RGBColor(0xF0,0xF5,0xFF) if i%2==0 else WHITE
    for lx,w,text,lc in [(0.3,2.3,hk,DARK),(2.65,1.8,wz,BLUE),(4.5,2.8,hk_c,DARK),(7.35,2.35,wz_a,GREEN)]:
        R(s23, lx, y, w, 0.42, fill=bg)
        T(s23, text, lx+0.08, y+0.06, w-0.12, 0.32, sz=10, color=lc)
    y+=0.44
R(s23, 0.3, 4.45, 9.4, 0.55, fill=YELLOW)
L(s23, [("教練工作價值：判斷家長需求層次 -> 對應課程推薦 -> 精準逼單位點 -> 提升DCP率",True,DARK,12)], 0.45, 4.5, 9.1, ds=12)
print(f'New slide 23 added. Total: {len(prs.slides)}')

# NEW 24: 港澳競品差異化
s24 = prs.slides.add_slide(blank); new_slides.append(s24)
R(s24, 0, 0, 10, 5.7, fill=WHITE)
SecNum(s24, "03")
T(s24, "核心認知④：港澳競品差異化地圖", 1.1, 0.18, 8.5, 0.55, sz=20, bold=True, color=DARK)
T(s24, "了解同行 -> 知道我們的獨特價值 -> 教練時精準切入", 1.1, 0.7, 8.5, 0.35, sz=11, color=GRAY)
R(s24, 0.3, 1.08, 9.4, 0.05, fill=BLUE)
R(s24, 0.3, 1.15, 9.4, 0.42, fill=YELLOW)
L(s24, [("核心差異口徑：「我們不是普通補習，而是培養思維能力和學習習慣。」",True,DARK,12)], 0.45, 1.2, 9.1, ds=12)
for lx,w,hdr in [(0.3,1.8,"競品"),(2.2,3.6,"特點"),(5.9,3.8,"我們的切入點")]:
    R(s24, lx, 1.68, w, 0.38, fill=DARK)
    T(s24, hdr, lx+0.1, 1.71, w-0.15, 0.3, sz=11, bold=True, color=WHITE)
competitors=[("學而思","粵語+普通話、面授/線上、12-15人、9200-11500港幣/期","課程涵蓋校內+思維+奧數，師資收費統一"),("MathConcept","粵語面授、6人小班、8節/期、1900-2900港幣","完整測評體系，三對一專屬服務"),("學林教育","粵語面授、700-950港幣/月","趣味性更強，超級飛俠IP寓教於樂"),("智趣小博士","粵語面授、4人小班、12節/月、5980-6580港幣","上課時間更靈活，三對一服務")]
y=2.11
for i,(name,features,script) in enumerate(competitors):
    bg=RGBColor(0xF8,0xF8,0xF8) if i%2==0 else WHITE
    for lx,w,text,lc in [(0.3,1.8,name,BLUE),(2.2,3.6,features,DARK),(5.9,3.8,script,GREEN)]:
        R(s24, lx, y, w, 0.6, fill=bg)
        T(s24, text, lx+0.08, y+0.05, w-0.12, 0.52, sz=10, color=lc)
    y+=0.62
R(s24, 0.3, 4.62, 9.4, 0.55, fill=LTBLUE, line=BLUE, lw=0.5)
L(s24, [("教練工作意義：當CC說「家長話貴/話考慮」時 -> 先問清比較的是哪個同行 -> 對應我們的獨特價值話術",False,DARK,11)], 0.45, 4.67, 9.1, ds=11)
print(f'New slide 24 added. Total: {len(prs.slides)}')

# NEW 25: 我的總結與未來行動方向
s25 = prs.slides.add_slide(blank); new_slides.append(s25)
R(s25, 0, 0, 10, 5.7, fill=WHITE)
SecNum(s25, "03")
T(s25, "我的總結與未來行動方向", 1.1, 0.18, 8.5, 0.55, sz=20, bold=True, color=DARK)
T(s25, "瑞瑞 · 2026-05-13", 1.1, 0.7, 8.5, 0.35, sz=11, color=GRAY)
R(s25, 0.3, 1.08, 9.4, 0.05, fill=BLUE)
summaries=[(BLUE,"A  今日掌握",["DCP率核心邏輯（動作 > 能力）","分渠道分客戶報價策略","香港課程對照表（S1-S9 × K1-P3）","銷售三性話術框架","死單破解五步","港澳四大競品差異化切入點","指標體系（DCP/應到課/轉化率）"]),(ORANGE,"B  待深化",["真實成交案例積累（需主管提供）","教練對話框架（skill安裝中）","不同客戶類型的逼單節奏把控","二三次跟進的電話術演練","港澳家長決策鏈深度認知"]),(GREEN,"C  團隊教練方向",["劉金雅GMV=0：問題診斷 + 教練對話","DCP率全線提升：SOP建立 + 陪訪練單","指標落後CC：橫比分析 + 針對性干預","每月業績差距：根因分析 + 行動清單"])]
x=0.3
for color,title,items in summaries:
    R(s25, x, 1.2, 3.0, 0.38, fill=color)
    T(s25, title, x+0.1, 1.23, 2.8, 0.3, sz=12, bold=True, color=WHITE)
    R(s25, x, 1.58, 3.0, 3.15, fill=WHITE, line=color, lw=0.5)
    y=1.65
    for item in items:
        T(s25, "• "+item, x+0.12, y, 2.75, 0.28, sz=10, color=DARK)
        y+=0.38
    x+=3.25
print(f'New slide 25 added. Total: {len(prs.slides)}')
print(f'\nTotal new slides created: {len(new_slides)}')

# ── Step 2: XML Reorder ──────────────────────────────────────
# Current XML IDs (28 total, 0-27):
#  0-10: original slides 1-11 (KEEP)
# 11-14: old corrupted FAQ slides (DELETE - content wrong)
# 15-16: old 同事性格 (KEEP - but we want to update content)
# 17-20: old 未來規劃/多謝 (KEEP - but these slides exist)
# 21-27: old learning "03" slides (DELETE - content wrong)
# After add_slide: we now have 38 slides in prs.slides but need to check XML

NS_P = 'http://schemas.openxmlformats.org/presentationml/2006/main'
NS_R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
sldIdLst = prs.part._element.find('.//{%s}sldIdLst' % NS_P)
all_ids = list(sldIdLst)
print(f'\nXML IDs: {len(all_ids)} total')

# Target new order:
#  0-10: all_ids[0-10]  (original slides 1-11)
# 11-12: all_ids[28-29] (new slides: FAQ merged)
# 13-16: all_ids[13-16] (original slides 14-17 - Skills detail)
# 17-24: all_ids[29-36] (new learning slides)
# 25-26: all_ids[17-18] (old 同事性格)  
# 27-31: all_ids[19-23] (old 未來規劃+多謝)
# Total: 32

# Actually - let's just delete the bad slides and use prs.slides order directly
# python-pptx uses sldIdLst order for prs.slides
# Let's delete XML entries 11-27 (old bad content) and replace with correct ones

# The slides we want to KEEP from original (by XML index):
keep_original = list(range(0, 11))    # 0-10: original 1-11
keep_original += list(range(13, 19))  # 13-18: original 14-19 (Skills detail + old 同事性格)
keep_original += list(range(19, 24))  # 19-23: original 20-24 (未來規劃+多謝)

# New slides are at the END of the XML (indices 28-37, 10 slides)
new_slide_ids = list(range(28, 38))

new_order = [all_ids[i] for i in keep_original] + [all_ids[i] for i in new_slide_ids]
print(f'New order: {len(new_order)} slides')
print(f'  Keep original: {len([all_ids[i] for i in keep_original])}')
print(f'  New slides: {len([all_ids[i] for i in new_slide_ids])}')

for sldId in list(sldIdLst):
    sldIdLst.remove(sldId)
for sldId in new_order:
    sldIdLst.append(sldId)

prs.save(OUTPUT)
print(f'\n✅ Saved to: {OUTPUT}')
print(f'Final slide count: {len(prs.slides)}')
