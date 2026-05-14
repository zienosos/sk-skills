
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
