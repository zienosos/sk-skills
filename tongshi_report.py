# -*- coding: utf-8 -*-
"""
通时通次播报脚本 - 每小时自动执行
"""
import requests
import json
import sys
from datetime import datetime

# Webhook配置
WEBHOOK_02 = "https://oapi.dingtalk.com/robot/send?access_token=f82e421d2a6c26e551b00bd54aff4a4049d0ba7b8b8f1415e45e47c7937e869b"
WEBHOOK_03 = "https://oapi.dingtalk.com/robot/send?access_token=ff1f5667640a2d29f8c9bb5b1dbeff9bdf423a8df7775a6edba8db346400bf33"

def send_message(webhook, message):
    """发送消息到钉钉群"""
    headers = {"Content-Type": "application/json"}
    data = {
        "msgtype": "text",
        "text": {"content": message},
        "at": {"atMobiles": [], "isAtAll": False}
    }
    resp = requests.post(webhook, headers=headers, data=json.dumps(data))
    return resp.json()

def generate_report(team_name, avg_calls, avg_minutes, lagging_cc_list, current_time):
    """生成播报消息"""
    lagging_text = "\n".join([f"{cc} ⬇️" for cc in lagging_cc_list]) if lagging_cc_list else "(暂无)"
    
    message = f"""📞 当前通时通次播报（截止{current_time}）

【{team_name}】
拨打均值：{avg_calls}次
通时均值：{avg_minutes}分钟

低于均值的CC：
{lagging_text}

大家加油打电话啦！💪越努力越幸运！🔥"""
    
    return message

def main():
    today = datetime.now()
    current_time = today.strftime("%H:%M")
    
    # TODO: 这里需要读取CRM数据
    # 目前是占位数据，等用户确认数据格式后再更新
    
    # 02组数据 (占位)
    report_02 = generate_report(
        "港澳CC02组",
        65,
        72,
        ["敏玲(53次/79分钟)", "子龙(80次/63分钟)", "礼萍(91次/69分钟)", "金雅(62次/39分钟)"],
        current_time
    )
    
    # 03组数据 (占位)
    report_03 = generate_report(
        "港澳CC03组",
        83,
        61,
        ["小羊(29次/35分钟)", "忠熹(65次/10分钟)", "海麗(37次/68分钟)", "陈迪鑫(17次/38分钟)"],
        current_time
    )
    
    # 发送消息
    print(f"[{current_time}] 发送02组播报...")
    result_02 = send_message(WEBHOOK_02, report_02)
    print(f"02组发送结果: {result_02}")
    
    print(f"[{current_time}] 发送03组播报...")
    result_03 = send_message(WEBHOOK_03, report_03)
    print(f"03组发送结果: {result_03}")

if __name__ == "__main__":
    main()
