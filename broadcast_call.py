# -*- coding: utf-8 -*-
"""
通时通次播报 - 一键读取CRM并发送
"""
import asyncio
import requests
import json
import sys
from datetime import datetime

sys.stdout.reconfigure(encoding='utf-8')

WEBHOOK_02 = "https://oapi.dingtalk.com/robot/send?access_token=f82e421d2a6c26e551b00bd54aff4a4049d0ba7b8b8f1415e45e47c7937e869b"
WEBHOOK_03 = "https://oapi.dingtalk.com/robot/send?access_token=ff1f5667640a2d29f8c9bb5b1dbeff9bdf423a8df7775a6edba8db346400bf33"

def send_message(webhook, message):
    headers = {"Content-Type": "application/json"}
    data = {"msgtype": "text", "text": {"content": message}, "at": {"atMobiles": [], "isAtAll": False}}
    resp = requests.post(webhook, headers=headers, data=json.dumps(data))
    return resp.json()

async def read_and_broadcast():
    """读取CRM数据并发送播报"""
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
            print("未找到CC通话报表页面，请先在浏览器登录CRM并打开该页面")
            return
        
        await page.wait_for_timeout(2000)
        cdp = await page.context.new_cdp_session(page)
        
        current_time = datetime.now().strftime("%H:%M")
        
        # ========== 02组 ==========
        print("读取02组数据...")
        # 点击02组
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 291, "y": 240, "button": "none"})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 291, "y": 240, "button": "left", "clickCount": 1})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 291, "y": 240, "button": "left", "clickCount": 1})
        await page.wait_for_timeout(2000)
        
        text_02 = await page.evaluate("() => document.body.innerText")
        
        # 解析02组数据
        data_02 = parse_data(text_02)
        msg_02 = generate_report("港澳CC02组", data_02, current_time)
        print(f"02组数据: {data_02}")
        
        # ========== 03组 ==========
        print("读取03组数据...")
        # 点击03组
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 291, "y": 757, "button": "none"})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 291, "y": 757, "button": "left", "clickCount": 1})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 291, "y": 757, "button": "left", "clickCount": 1})
        await page.wait_for_timeout(2000)
        
        text_03 = await page.evaluate("() => document.body.innerText")
        
        # 解析03组数据
        data_03 = parse_data(text_03)
        msg_03 = generate_report("港澳CC03组", data_03, current_time)
        print(f"03组数据: {data_03}")
        
        # ========== 发送 ==========
        print("发送播报...")
        result_02 = send_message(WEBHOOK_02, msg_02)
        print(f"02组发送结果: {result_02}")
        
        result_03 = send_message(WEBHOOK_03, msg_03)
        print(f"03组发送结果: {result_03}")

def parse_data(text):
    """解析页面数据 - 需要根据实际页面结构调整 """
    # 这里需要根据实际页面内容解析数据
    # 目前返回占位数据
    return {
        "total_calls": 0,
        "total_minutes": 0,
        "avg_calls": 0,
        "avg_minutes": 0,
        "lagging": []
    }

def generate_report(team_name, data, current_time):
    lagging_text = "\n".join([f"{cc} ⬇️" for cc in data.get("lagging", [])]) if data.get("lagging") else "(暂无)"
    
    return f"""📞 当前通时通次播报（截止{current_time}）

【{team_name}】
拨打均值：{data.get('avg_calls', 0)}次
通时均值：{data.get('avg_minutes', 0)}分钟

低于均值的CC：
{lagging_text}

大家加油打电话啦！💪越努力越幸运！🔥"""

if __name__ == "__main__":
    asyncio.run(read_and_broadcast())
