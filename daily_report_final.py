# -*- coding: utf-8 -*-
import pandas as pd
import requests
import json
import sys
from datetime import datetime

sys.stdout.reconfigure(encoding='utf-8')

WEBHOOK_URL = "https://oapi.dingtalk.com/robot/send?access_token=93b759980ae566ac2131777f6de2b50441a9ab122dfcbe3801588ab0538b8c4c"

def get_baseline(day):
    baseline = {
        1: 0, 2: 1, 3: 2, 4: 4, 5: 6, 6: 9, 7: 12, 8: 16, 9: 21, 10: 26,
        11: 29, 12: 30, 13: 32, 14: 34, 15: 38, 16: 43, 17: 48, 18: 51,
        19: 52, 20: 54, 21: 57, 22: 61, 23: 66, 24: 71, 25: 74, 26: 76,
        27: 79, 28: 82, 29: 86, 30: 92, 31: 100
    }
    return baseline.get(day, 0)

def read_excel():
    file_path = r"C:\Users\wangzengzeng\Desktop\益智业绩表.xlsx"
    df = pd.read_excel(file_path, sheet_name='2026年5月', engine='openpyxl', header=None)
    return df

def generate_report():
    today = datetime.now()
    today_str = today.strftime("%Y年%m月%d日")
    day = min(today.day, 31)
    today_baseline = get_baseline(day)
    
    df = read_excel()
    
    team03 = df.iloc[2]
    team02 = df.iloc[3]
    total = df.iloc[4]
    
    # 整体数据
    total_order_target = int(total[8])
    total_order_current = int(total[9])
    total_order_rate = float(total[10]) * 100
    total_gmv_target = int(total[12])
    total_gmv_current = int(total[13])
    total_gmv_rate = float(total[14]) * 100
    total_today_need = int(total_gmv_target * today_baseline / 100) - total_gmv_current
    
    # 02组数据
    team02_gmv_target = int(team02[12])
    team02_gmv_current = int(team02[13])
    team02_gmv_rate = float(team02[14]) * 100
    team02_today_need = int(team02_gmv_target * today_baseline / 100) - team02_gmv_current
    
    # 03组数据
    team03_gmv_target = int(team03[12])
    team03_gmv_current = int(team03[13])
    team03_gmv_rate = float(team03[14]) * 100
    team03_today_need = int(team03_gmv_target * today_baseline / 100) - team03_gmv_current
    
    # 落后CC
    lagging_02 = []
    lagging_03 = []
    for i in range(14, 32):
        row = df.iloc[i]
        name = str(row[1])
        team = str(row[2])
        rate = float(row[6]) * 100 if pd.notna(row[6]) else 0
        
        if '02组' in team and rate < today_baseline:
            lagging_02.append(name)
        elif '03组' in team and rate < today_baseline:
            lagging_03.append(name)
    
    msg = f"""📊 港澳CC每日业绩汇报
{today_str} 10:30

🎯 今日基线：{today_baseline}%
💰 整体今日需完成：{total_today_need:,}
📈 港澳进度：单量{total_order_rate:.1f}% | GMV{total_gmv_rate:.1f}%

【02组】主管：@陈嘉辉
当前进度：{team02_gmv_rate:.2f}% | 今日需完成：{team02_today_need:,}
⚠️ 落后CC：{' / '.join(lagging_02) if lagging_02 else '(暂无落后)'}

【03组】主管：@周春华
当前进度：{team03_gmv_rate:.2f}% | 今日需完成：{team03_today_need:,}
⚠️ 落后CC：{' / '.join(lagging_03) if lagging_03 else '(暂无落后)'}

💪 一起冲单！加油！"""

    return msg

def send_dingtalk(message):
    headers = {"Content-Type": "application/json"}
    data = {
        "msgtype": "text",
        "text": {"content": message},
        "at": {"atMobiles": [], "isAtAll": False}
    }
    resp = requests.post(WEBHOOK_URL, headers=headers, data=json.dumps(data))
    return resp.json()

if __name__ == "__main__":
    msg = generate_report()
    print(msg)
    result = send_dingtalk(msg)
    print(f"\nSend result: {result}")
