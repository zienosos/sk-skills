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

def generate_report():
    today = datetime.now()
    today_str = today.strftime("%Yy%m%d")
    day = min(today.day, 31)
    
    actual_volume_rate = 22.9
    actual_gmv_rate = 23.2
    current_volume = 78
    current_gmv = 410616
    monthly_volume_target = 341
    monthly_gmv_target = 1773200
    
    expected_baseline = get_baseline(day)
    gap = expected_baseline - actual_volume_rate
    
    if gap < 0:
        status = "OK"
        status_msg = f"超标完成！领先时间进度 {abs(gap):.1f}%"
    elif gap < 3:
        status = "WARNING"
        status_msg = f"略低于预期，差 {gap:.1f}%，需加快进度"
    else:
        status = "ALERT"
        status_msg = f"落后时间进度 {gap:.1f}%，需加强跟进"
    
    current_gmv_str = f"RMB {current_gmv:,}"
    monthly_gmv_str = f"RMB {monthly_gmv_target:,}"
    
    report = f"""[港澳CC每日业绩汇报]
{today_str}

5月整体进度
目标进度: {expected_baseline}%
实际达成: {actual_volume_rate}% (单量) / {actual_gmv_rate}% (GMV)
差距: {gap:+.1f}%

今日数据
当月累计单量: {current_volume}单 / {monthly_volume_target}单
当月累计GMV: {current_gmv_str} / {monthly_gmv_str}

状态: {status_msg}

@陈嘉辉 @周春华 请知悉"""
    
    return report

def send_dingtalk_message(message):
    headers = {"Content-Type": "application/json"}
    data = {
        "msgtype": "text",
        "text": {
            "content": message
        },
        "at": {
            "atMobiles": [],
            "isAtAll": False
        }
    }
    
    response = requests.post(WEBHOOK_URL, headers=headers, data=json.dumps(data))
    return response.json()

def main():
    message = generate_report()
    
    result = send_dingtalk_message(message)
    print(result)
    
    if result.get("errcode") == 0:
        print("Message sent successfully!")
    else:
        print(f"Failed: {result}")

if __name__ == "__main__":
    main()
