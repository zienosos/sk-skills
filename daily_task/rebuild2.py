
R(s22, 5.1, 3.53, 4.6, 1.42, fill=WHITE, line=RED, lw=0.5)
y = 3.58
for title, content in dl:
    T(s22, title, 5.25, y, 4.3, 0.22, sz=10, bold=True, color=RED)
    T(s22, content, 5.25, y+0.21, 4.3, 0.22, sz=10, color=DARK)
    y += 0.29

# ═══════════════════════════════════════════
# SLIDE 23: 香港升學課程對照
# ═══════════════════════════════════════════
s23 = prs.slides.add_slide(blank)
R(s23, 0, 0, 10, 5.7, fill=WHITE)
SecNum(s23, "03", 0.3, 0.12)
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

# ═══════════════════════════════════════════
# SLIDE 24: 港澳競品差異化
# ═══════════════════════════════════════════
s24 = prs.slides.add_slide(blank)
R(s24, 0, 0, 10, 5.7, fill=WHITE)
SecNum(s24, "03", 0.3, 0.12)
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

# ═══════════════════════════════════════════
# SLIDE 25: 我的總結
# ═══════════════════════════════════════════
s25 = prs.slides.add_slide(blank)
R(s25, 0, 0, 10, 5.7, fill=WHITE)
SecNum(s25, "03", 0.3, 0.12)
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

print(f'After adding new slides: {len(prs.slides)}')

# ═══════════════════════════════════════════
# XML REORDER
# Original: 31 slides (indices 0-30)
# We added 2 FAQ slides (replacing old 12-13)
# We added 8 new learning slides (at end, indices 31-38)
# Target: keep 0-11, insert new FAQ at 12-13, keep old 14-17,
#        insert new 03 section at 18, new learning at 19-25,
#        keep old 26-31
# ═══════════════════════════════════════════
NS_P = 'http://schemas.openxmlformats.org/presentationml/2006/main'
NS_R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
sldIdLst = prs.part._element.find('.//{%s}sldIdLst' % NS_P)
all_ids = list(sldIdLst)
print(f'XML count: {len(all_ids)}')

# Original breakdown:
# 0-10:   slides 1-11 (Skills/FAQ intro)           -> KEEP
# 11:     old slide 12 (FAQ case 1)                  -> DELETE (we added new s12)
# 12:     old slide 13 (FAQ case 2)                  -> DELETE (we added new s13)
# 13:     old slide 14 (FAQ case 3)                  -> DELETE
# 14:     old slide 15 (FAQ case 4)                  -> DELETE
# 15:     old slide 16 (FAQ case 5)                  -> DELETE
# 16:     old slide 17 (old 03 section header)        -> DELETE
# 17-23:  old slides 18-24 (old course content)     -> DELETE
# 24:     old slide 25 (old 04 header)              -> KEEP (同事)
# 25:     old slide 26 (03組同事)                  -> KEEP
# 26:     old slide 27 (02組同事)                  -> KEEP
# 27:     old slide 28 (old 05 header)              -> KEEP (未來)
# 28:     old slide 29 (成長)                       -> KEEP
# 29:     old slide 30 (下一步)                    -> KEEP
# 30:     old slide 31 (多謝)                     -> KEEP

# New slides:
# all_ids[31]:  new slide 12 (FAQ merge page 1)
# all_ids[32]:  new slide 13 (FAQ merge page 2)
# all_ids[33]:  new slide 18 (03 section header)
# all_ids[34]:  new slide 19 (課程體系)
# all_ids[35]:  new slide 20 (課包配置)
# all_ids[36]:  new slide 21 (DCP率)
# all_ids[37]:  new slide 22 (銷售三性)
# all_ids[38]:  new slide 23 (香港升學)
# all_ids[39]:  new slide 24 (競品)
# all_ids[40]:  new slide 25 (總結)
# Wait - we added 2+8 = 10 new slides
# 31 original + 10 new = 41 total

new_order = []

# Part A: 0-10 (original 1-11) -> keep
for i in range(0, 11):
    new_order.append(all_ids[i])

# Part B: new FAQ slides (indices 31-32) -> insert at pos 11-12
new_order.append(all_ids[31])  # FAQ merge page 1
new_order.append(all_ids[32])  # FAQ merge page 2

# Part C: original 14-16 (old 03 header + old course slides 18-24 = indices 16-23) -> DELETE
# Keep original 17-23 (old slides 25-31 = indices 24-30) -> keep
for i in range(24, 31):   # indices 24-30 = old slides 25-31 (同事+未來)
    new_order.append(all_ids[i])

# Part D: new 03 section header at position 18
new_order.append(all_ids[33])  # new slide 18 (03 section header)

# Part E: new learning slides (indices 34-40)
for i in range(34, 41):
    new_order.append(all_ids[i])

print(f'New order count: {len(new_order)}')

# Rebuild sldIdLst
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
                print(f'Fixed: {old_str}')
                return True
    except Exception as e:
        print(f'Error: {e}')
    return False

# Old "04" (同事性格觀察) is now at new position 16
fix_text(new_order[15], '04', '04 同事性格觀察')
# Old "05" (未來規劃) is now at new position 20
fix_text(new_order[19], '05', '05 未來規劃')

prs.save(OUTPUT)
print(f'Saved. Final: {len(prs.slides)} slides')
