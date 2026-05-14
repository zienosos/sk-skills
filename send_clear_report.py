# -*- coding: utf-8 -*-
import pandas as pd
import sys
sys.stdout.reconfigure(encoding='utf-8')

file_path = r"C:\Users\wangzengzeng\Desktop\益智业绩表.xlsx"
df = pd.read_excel(file_path, sheet_name='2026年5月', engine='openpyxl', header=None)

# 团队数据
team03 = df.iloc[2]
team02 = df.iloc[3]
total = df.iloc[4]

today_baseline = 26

# 03组
team03_order_target = int(team03[8])
team03_order_current = int(team03[9])
team03_rate = float(team03[10]) * 100
team03_order_gap = int(team03[11])
team03_gmv_target = int(team03[12])
team03_gmv_current = int(team03[13])
team03_gmv_rate = float(team03[14]) * 100
team03_gmv_gap = int(team03[15])

# 02组
team02_order_target = int(team02[8])
team02_order_current = int(team02[9])
team02_rate = float(team02[10]) * 100
team02_order_gap = int(team02[11])
team02_gmv_target = int(team02[12])
team02_gmv_current = int(team02[13])
team02_gmv_rate = float(team02[14]) * 100
team02_gmv_gap = int(team02[15])

# 整体
total_order_target = int(total[8])
total_order_current = int(total[9])
total_rate = float(total[10]) * 100
total_gmv_target = int(total[12])
total_gmv_current = int(total[13])
total_gmv_rate = float(total[14]) * 100

# 落后CC (达成率 < 26%)
lagging_02 = []
lagging_03 = []
for i in range(14, 32):
    row = df.iloc[i]
    name = str(row[1])
    team = str(row[2])
    rate = float(row[6]) * 100 if pd.notna(row[6]) else 0
    orders = int(row[5]) if pd.notna(row[5]) else 0
    
    if '02组' in team and rate < 26:
        lagging_02.append((name, rate, orders))
    elif '03组' in team and rate < 26:
        lagging_03.append((name, rate, orders))

msg = f"""[港澳CC每日业绩汇报]
2026年05月10日 10:30

━━━━━━━━━━━━━━━━━━━━━━━
今日基线：{today_baseline}%

整体进度：{total_rate:.1f}% | 单量 {total_order_current}/{total_order_target} | GMV {total_gmv_current:,}/{total_gmv_target:,}

02组进度：{team02_rate:.1f}%（差 {team02_order_gap}单 / RMB {team02_gmv_gap:,}）
03组进度：{team03_rate:.1f}%（差 {team03_order_gap}单 / RMB {team03_gmv_gap:,}）

━━━━━━━━━━━━━━━━━━━━━━━
【02组】主管：@陈嘉辉
单量：{team02_order_current}单 / {team02_order_target}单（{team02_rate:.1f}%）
GMV：RMB {team02_gmv_current:,} / {team02_gmv_target:,}（{team02_gmv_rate:.1f}%）

落后CC（低于基线{today_baseline}%）：
"""

for name, rate, orders in lagging_02:
    msg += f"  - {name} {rate:.1f}% ({orders}单)\n"

msg += f"""
━━━━━━━━━━━━━━━━━━━━━━━
【03组】主管：@周春华
单量：{team03_order_current}单 / {team03_order_target}单（{team03_rate:.1f}%）
GMV：RMB {team03_gmv_current:,} / {team03_gmv_target:,}（{team03_gmv_rate:.1f}%）

落后CC（低于基线{today_baseline}%）：
"""

for name, rate, orders in lagging_03:
    msg += f"  - {name} {rate:.1f}% ({orders}单)\n"

msg += """━━━━━━━━━━━━━━━━━━━━━━━"""

print(msg)
