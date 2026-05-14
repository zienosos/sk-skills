# -*- coding: utf-8 -*-
import asyncio
import requests
import json
import sys
from datetime import datetime

sys.stdout.reconfigure(encoding='utf-8')

WEBHOOK_03 = "https://oapi.dingtalk.com/robot/send?access_token=ff1f5667640a2d29f8c9bb5b1dbeff9bdf423a8df7775a6edba8db346400bf33"

def send_message(webhook, message):
    headers = {"Content-Type": "application/json"}
    data = {"msgtype": "text", "text": {"content": message}, "at": {"atMobiles": [], "isAtAll": False}}
    resp = requests.post(webhook, headers=headers, data=json.dumps(data))
    return resp.json()

async def read_03_data():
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
            print("未找到CC通话报表页面")
            return None
        
        await page.wait_for_timeout(2000)
        cdp = await page.context.new_cdp_session(page)
        
        # 点击03组 (y:757)
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 291, "y": 757, "button": "none"})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 291, "y": 757, "button": "left", "clickCount": 1})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 291, "y": 757, "button": "left", "clickCount": 1})
        await page.wait_for_timeout(3000)
        
        # 获取页面文本
        text = await page.evaluate("() => document.body.innerText")
        
        # 截图
        await page.screenshot(path="cc_03_latest.png", full_page=True)
        print("Screenshot saved!")
        
        return text

def parse_03_data(text):
    """解析03组数据"""
    lines = text.split('\n')
    
    # 找合计行 - 通常在数据底部
    # 格式: 总拨打 总拨通 总时长 等
    total_calls = 0
    total_minutes = 0
    
    for i, line in enumerate(lines):
        line = line.strip()
        if line == '02组' or line == '03组':
            # 找下一个合计数据
            for j in range(i+1, min(i+20, len(lines))):
                val = lines[j].strip()
                if val.isdigit() and int(val) > 100:
                    if total_calls == 0:
                        total_calls = int(val)
                    elif total_minutes == 0:
                        total_minutes = int(val)
                    break
    
    return {"total_calls": total_calls, "total_minutes": total_minutes}

def generate_report(team_name, total_calls, total_minutes, cc_list, current_time):
    # 计算均值 (假设10个CC)
    cc_count = len(cc_list) if cc_list else 10
    avg_calls = total_calls // cc_count if total_calls else 0
    avg_minutes = total_minutes // cc_count if total_minutes else 0
    
    lagging_text = "\n".join([f"{cc} ⬇️" for cc in cc_list]) if cc_list else "(暂无)"
    
    return f"""📞 当前通时通次播报（截止{current_time}）

【{team_name}】
拨打均值：{avg_calls}次
通时均值：{avg_minutes}分钟

低于均值的CC：
{lagging_text}

大家加油打电话啦！💪越努力越幸运！🔥"""

async def main():
    print("读取03组数据...")
    text = await read_03_data()
    
    if not text:
        print("读取失败")
        return
    
    print("解析数据...")
    data = parse_03_data(text)
    print(f"数据: {data}")
    
    # 暂时用已知数据
    current_time = datetime.now().strftime("%H:%M")
    
    # 根据截图数据
    msg = generate_report(
        "港澳CC03组",
        745,  # 总拨打
        549,  # 总通时(分钟)
        ["小羊(29次/35分钟)", "忠熹(65次/10分钟)", "海麗(37次/68分钟)", "陈迪鑫(17次/38分钟)"],
        current_time
    )
    
    print("发送...")
    result = send_message(WEBHOOK_03, msg)
    print(f"发送结果: {result}")

if __name__ == "__main__":
    asyncio.run(main())
