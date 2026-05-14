=DK,11); T(s,GY="gray"; R(s,0.3,1.08,9.4,0.05,fill=BL)
summaries=[(BL,"A  今日掌握",["DCP率核心邏輯（動作 > 能力）","分渠道分客戶報價策略","香港課程對照表（S1-S9 × K1-P3）","銷售三性話術框架","死單破解五步","港澳四大競品差異化切入點","指標體系（DCP/應到課/轉化率）"]),(OR,"B  待深化",["真實成交案例積累（需主管提供）","教練對話框架（skill安裝中）","不同客戶類型的逼單節奏把控","二三次跟進的電話術演練","港澳家長決策鏈深度認知"]),(GR,"C  團隊教練方向",["劉金雅GMV=0：問題診斷 + 教練對話","DCP率全線提升：SOP建立 + 陪訪練單","指標落後CC：橫比分析 + 針對性干預","每月業績差距：根因分析 + 行動清單"])]
x=0.3
for color,title,items in summaries:
    R(s,x,1.2,3.0,0.38,fill=color); T(s,title,x+0.1,1.23,2.8,0.3,sz=12,bold=True,color=WH); R(s,x,1.58,3.0,3.15,fill=WH,line=color,lw=0.5); y=1.65
    for item in items: T(s,"• "+item,x+0.12,y,2.75,0.28,sz=10,color=DK); y+=0.38
    x+=3.25
print('S21 done'); out_prs.save(OUTPUT); print(f'Saved to {OUTPUT}'); print(f'Total slides: {len(out_prs.slides)}')
