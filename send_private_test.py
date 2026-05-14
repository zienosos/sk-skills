# -*- coding: utf-8 -*-
import requests
import json
from datetime import datetime

WEBHOOK_URL = "https://oapi.dingtalk.com/robot/send?access_token=93b759980ae566ac2131777f6de2b50441a9ab122dfcbe3801588ab0538b8c4c"

def get_baseline(day):
    baseline = {
        1: 0, 2: 1, 3: 2, 4: 4, 5: 6, 6: 9, 7: 12, 8: 16, 9: 21, 10: 26,
        11: 29, 12: 30, 13: 32, 14: 34, 15: 38, 16: 43, 17: 48, 18: 51,
        19: 52, 20: 54, 21: 57, 22: 61, 23: 66, 24: 71, 25: 74, 26: 76,
        27: 79, 28: 82, 29: 86, 30: 92, 31: 100
    }
    return baseline.get(day, 0)

def calc_rate(current, target):
    return round(current / target * 100, 1) if target > 0 else 0

def calc_gap(current, target):
    return target - current

def generate_report():
    today = datetime.now()
    today_str = today.strftime("%Y年%m月%d日")
    day = min(today.day, 31)
    today_baseline = get_baseline(day)
    
    # ===== 数据 =====
    # 整体
    total_target_orders, total_target_gmv = 341, 1773200
    total_current_orders, total_current_gmv = 78, 410616
    
    # 02组 (估算 - 待修正)
    team02_target_orders, team02_target_gmv = 172, 886600
    team02_current_orders, team02_current_gmv = 45, 236000
    
    # 03组 (估算 - 待修正)
    team03_target_orders, team03_target_gmv = 169, 886600
    team03_current_orders, team03_current_gmv = 33, 174616
    
    # ===== 计算 =====
    total_order_rate = calc_rate(total_current_orders, total_target_orders)
    total_gmv_rate = calc_rate(total_current_gmv, total_target_gmv)
    
    team02_order_rate = calc_rate(team02_current_orders, team02_target_orders)
    team02_gmv_rate = calc_rate(team02_current_gmv, team02_target_gmv)
    team02_order_gap = calc_gap(team02_current_orders, team02_target_orders)
    team02_gmv_gap = calc_gap(team02_current_gmv, team02_target_gmv)
    
    team03_order_rate = calc_rate(team03_current_orders, team03_target_orders)
    team03_gmv_rate = calc_rate(team03_current_gmv, team03_target_gmv)
    team03_order_gap = calc_gap(team03_current_orders, team03_target_orders)
    team03_gmv_gap = calc_gap(team03_current_gmv, team03_target_gmv)
    
    # ===== 消息 =====
    msg = f"""[港澳CC每日业绩汇报]
{today_str} 10:30

====================================
今日基线进度

整体进度: {today_baseline}%
02组进度: {team02_order_rate}% | 差 {team02_order_gap}单 / RMB {team02_gmv_gap:,}
03组进度: {team03_order_rate}% | 差 {team03_order_gap}单 / RMB {team03_gmv_gap:,}

====================================
5月累计数据

【整体】
单量: {total_current_orders}单 / {total_target_orders}单 ({total_order_rate}%)
GMV: RMB {total_current_gmv:,} / {total_target_gmv:,} ({total_gmv_rate}%)

【02组 - 主管: @陈嘉辉】
单量: {team02_current_orders}单 / {team02_target_orders}单 ({team02_order_rate}%)
GMV: RMB {team02_current_gmv:,} / {team02_target_gmv:,} ({team02_gmv_rate}%)

【03组 - 主管: @周春华】
单量: {team03_current_orders}单 / {team03_target_orders}单 ({team03_order_rate}%)
GMV: RMB {team03_current_gmv:,} / {team03_target_gmv:,} ({team03_gmv_rate}%)

====================================
落后CC提醒

【02组】需追赶:
- 杨礼萍 - 0单 / 0 GMV
- 金雅 - 0单 / 0 GMV

【03组】
- (暂无落后)

===================================="""
    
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
    with open("report_output.txt", "w", encoding="utf-8") as f:
        f.write(msg)
    result = send_dingtalk(msg)
    print(result)
