summaries = [
    (CB,   "A  今日掌握", [
        "DCP率核心邏輯（動作 > 能力）",
        "分渠道分客戶報價策略",
        "香港課程對照表（S1-S9 x K1-P3）",
        "銷售三性話術框架",
        "死單破解四步",
        "港澳四大競品差異化切入點",
        "指標體系（DCP/應到課/轉化率）",
    ]),
    (CO,   "B  待深化", [
        "真實成交案例積累（需主管提供）",
        "教練對話框架（skill安裝中）",
        "不同客戶類型的逼單節奏把控",
        "二三次跟進的話術演練",
        "港澳家長決策鏈深度認知",
    ]),
    (CV,   "C  團隊教練方向", [
        "劉金雅GMV=0：問題診斷 + 教練對話",
        "DCP率全線提升：SOP建立 + 陪訪練單",
        "指標落後CC：橫比分析 + 針對性干預",
        "每月業績差距：根因分析 + 行動清單",
    ]),
]
x = 0.3
for color, title, items in summaries:
    R(s25, x, 1.1, 3.0, 0.38, fill=color)
    T(s25, title, x+0.1, 1.13, 2.8, 0.3, sz=12, bold=True, color=CW)
    R(s25, x, 1.48, 3.0, 3.0, fill=CFB, line=color)
    y = 1.55
    for item in items:
        T(s25, "* " + item, x+0.12, y, 2.75, 0.3, sz=10, color=CD)
        y += 0.36
    x += 3.2

prs.save(OUTPUT)
print("Done. Total slides:", len(prs.slides))
