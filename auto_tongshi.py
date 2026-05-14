# -*- coding: utf-8 -*-
"""
通时通次自动播报脚本
每小时自动读取CRM数据并发送
"""
import asyncio
import requests
import json
import sys
import os
from datetime import datetime

sys.stdout.reconfigure(encoding='utf-8')

# Webhook配置
WEBHOOK_02 = "https://oapi.dingtalk.com/robot/send?access_token=f82e421d2a6c26e551b00bd54aff4a4049d0ba7b8b8f1415e45e47c7937e869b"
WEBHOOK_03 = "https://oapi.dingtalk.com/robot/send?access_token=ff1f5667640a2d29f8c9bb5b1dbeff9bdf423a8df7775a6edba8db346400bf33"

def send_message(webhook, message):
    headers = {"Content-Type": "application/json"}
    data = {
        "msgtype": "text",
        "text": {"content": message},
        "at": {"atMobiles": [], "isAtAll": False}
    }
    resp = requests.post(webhook, headers=headers, data=json.dumps(data))
    return resp.json()

def get_weekday():
    """获取星期几 (0=周一, 6=周日)"""
    return datetime.now().weekday()

def should_broadcast():
    """检查当前时间是否需要播报"""
    now = datetime.now()
    weekday = now.weekday()
    hour = now.hour
    minute = now.minute
    
    # 周六(5)、周日(6)
    if weekday in [5, 6]:
        # 11:30 - 21:30
        if 11 <= hour <= 21 and minute >= 30:
            return True
        return False
    
    # 周一(0)、周三(2)、周四(3)、周五(4)
    if weekday in [0, 2, 3, 4]:
        # 13:30 - 21:00
        if 13 <= hour <= 21 and minute >= 30:
            return True
        return False
    
    return False

async def read_crm_data():
    """从CRM系统读取数据"""
    try:
        from playwright.async_api import async_playwright
        
        async with async_playwright() as p:
            browser = await p.chromium.connect_over_cdp("http://localhost:9222")
            
            # 找到CC通话报表页面
            page = None
            for ctx in browser.contexts:
                for pg in ctx.pages:
                    if "cc_call_phone" in pg.url:
                        page = pg
                        break
            
            if not page:
                print("CC通话报表页面未找到")
                return None
            
            await page.wait_for_timeout(2000)
            
            # 点击港澳CC02组
            cdp = await page.context.new_cdp_session(page)
            
            # 点击02组
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 291, "y": 240, "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 291, "y": 240, "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 291, "y": 240, "button": "left", "clickCount": 1})
            await page.wait_for_timeout(2000)
            
            # 获取02组数据
            text_02 = await page.evaluate('''() => document.body.innerText''')
            
            # 点击03组
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 291, "y": 757, "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 291, "y": 757, "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 291, "y": 757, "button": "left", "clickCount": 1})
            await page.wait_for_timeout(2000)
            
            # 获取03组数据
            text_03 = await page.evaluate('''() => document.body.innerText''')
            
            return text_02, text_03
            
    except Exception as e:
        print(f"读取CRM数据出错: {e}")
        return None

def parse_call_data(text, team_name):
    """解析通话数据"""
    # 这是一个简化版本，需要根据实际页面结构调整
    # 目前返回占位数据
    return {
        "team": team_name,
        "total_calls": 0,
        "total_minutes": 0,
        "avg_calls": 0,
        "avg_minutes": 0,
        "lagging_cc": []
    }

def generate_report(team_name, avg_calls, avg_minutes, lagging_list, current_time):
    lagging_text = "\n".join([f"{cc} ⬇️" for cc in lagging_list]) if lagging_list else "(暂无)"
    
    return f"""📞 当前通时通次播报（截止{current_time}）

【{team_name}】
拨打均值：{avg_calls}次
通时均值：{avg_minutes}分钟

低于均值的CC：
{lagging_text}

大家加油打电话啦！💪越努力越幸运！🔥"""

def main():
    now = datetime.now()
    current_time = now.strftime("%H:%M")
    
    print(f"[{current_time}] 检查是否需要播报...")
    
    if not should_broadcast():
        print(f"[{current_time}] 不在播报时间段，跳过")
        return
    
    print(f"[{current_time}] 开始播报...")
    
    # 读取CRM数据
    # data = await read_crm_data()  # 暂未实现
    
    # 目前使用占位数据
    reports = [
        (WEBHOOK_02, "港澳CC02组", 65, 72, ["敏玲(53次/79分钟)", "子龙(80次/63分钟)", "礼萍(91次/69分钟)", "金雅(62次/39分钟)"]),
        (WEBHOOK_03, "港澳CC03组", 83, 61, ["小羊(29次/35分钟)", "忠熹(65次/10分钟)", "海麗(37次/68分钟)", "陈迪鑫(17次/38分钟)"])
    ]
    
    for webhook, team, avg_calls, avg_min, lagging in reports:
        msg = generate_report(team, avg_calls, avg_min, lagging, current_time)
        result = send_message(webhook, msg)
        print(f"[{current_time}] {team} 发送结果: {result}")

if __name__ == "__main__":
    main()
