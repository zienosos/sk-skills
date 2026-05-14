line=BLUE,lw=0.5)
L(s24,[("教練工作意義：當CC說「家長話貴/話考慮」時 -> 先問清比較的是哪個同行 -> 對應我們的獨特價值話術",False,DARK,11)],0.45,4.67,9.1,ds=11)
print(f'Slide 24 done. Count: {len(prs.slides)}')

# Slide 25: 我的總結與未來行動方向
s25=add_slide()
R(s25,0,0,10,5.7,fill=WHITE); SecNum(s25,"03")
T(s25,"我的總結與未來行動方向",1.1,0.18,8.5,0.55,sz=20,bold=True,color=DARK)
T(s25,"瑞瑞 · 2026-05-13",1.1,0.7,8.5,0.35,sz=11,color=GRAY)
R(s25,0.3,1.08,9.4,0.05,fill=BLUE)
summaries=[(BLUE,"A  今日掌握",["DCP率核心邏輯（動作 > 能力）","分渠道分客戶報價策略","香港課程對照表（S1-S9 × K1-P3）","銷售三性話術框架","死單破解五步","港澳四大競品差異化切入點","指標體系（DCP/應到課/轉化率）"]),(ORANGE,"B  待深化",["真實成交案例積累（需主管提供）","教練對話框架（skill安裝中）","不同客戶類型的逼單節奏把控","二三次跟進的電話術演練","港澳家長決策鏈深度認知"]),(GREEN,"C  團隊教練方向",["劉金雅GMV=0：問題診斷 + 教練對話","DCP率全線提升：SOP建立 + 陪訪練單","指標落後CC：橫比分析 + 針對性干預","每月業績差距：根因分析 + 行動清單"])]
x=0.3
for color,title,items in summaries:
    R(s25,x,1.2,3.0,0.38,fill=color); T(s25,title,x+0.1,1.23,2.8,0.3,sz=12,bold=True,color=WHITE)
    R(s25,x,1.58,3.0,3.15,fill=WHITE,line=color,lw=0.5); y=1.65
    for item in items:
        T(s25,"• "+item,x+0.12,y,2.75,0.28,sz=10,color=DARK); y+=0.38
    x+=3.25
print(f'Slide 25 done. Count: {len(prs.slides)}')
print(f'\nAll new slides added. Total slides in prs.slides: {len(prs.slides)}')

# ── Step 2: XML Reorder ──────────────────────────────────────
# Current state:
# - prs.slides has 38 slides (28 original + 10 new)
# - XML sldIdLst has 38 IDs
# XML indices:
#   0-10: original slides 1-11 (KEEP)
#  11-14: old corrupted FAQ slides (DELETE - wrong content)
#  15-16: old 同事性格 (KEEP but content needs update)
#  17-20: old 未來規劃+多謝 (KEEP)
#  21-27: old learning slides (DELETE - wrong content)
#  28-37: NEW slides (10 slides)

# KEEP from original: 0-10, 13-16, 17-20 = 11 + 4 + 4 = 19
# NEW: 28-37 = 10 slides
# Total: 29 slides

NS_P='http://schemas.openxmlformats.org/presentationml/2006/main'
NS_R='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
sldIdLst=prs.part._element.find('.//{%s}sldIdLst' % NS_P)
all_ids=list(sldIdLst)
print(f'XML IDs: {len(all_ids)}')

# keep_original: indices 0-10, 13-16, 17-20
keep_idx = list(range(0,11)) + list(range(13,17)) + list(range(17,21))
# new_slide_idx: indices 28-37 (the 10 new slides we added)
new_idx = list(range(28,38))

new_order = [all_ids[i] for i in keep_idx] + [all_ids[i] for i in new_idx]
print(f'New order: {len(new_order)} slides')
print(f'  keep_original: {len(keep_idx)}, new: {len(new_idx)}')

for sldId in list(sldIdLst):
    sldIdLst.remove(sldId)
for sldId in new_order:
    sldIdLst.append(sldId)

prs.save(OUTPUT)
print(f'\nSaved to: {OUTPUT}')
print(f'Final slides: {len(prs.slides)}')
