import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        cdp = await page.context.new_cdp_session(page)
        
        # Navigate fresh
        print("1. Navigate to homepage...")
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/", timeout=60000)
        await asyncio.sleep(20)
        
        # Find 用户管理 position
        print("2. Finding 用户管理...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var spans = document.querySelectorAll('span'); for (var i = 0; i < spans.length; i++) { if (spans[i].textContent.trim() === '用户管理') { var r = spans[i].getBoundingClientRect(); return {x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height), visible: r.width > 0}; } } return null; })()",
            "returnByValue": True
        })
        print(f"用户管理: {result}")
        
        # Click 用户管理 at center
        if result.get('result', {}).get('value'):
            r = result['result']['value']
            x, y = r['x'] + r['w']//2, r['y'] + r['h']//2
            print(f"3. Clicking at ({x}, {y})...")
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": x, "y": y, "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": x, "y": y, "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": x, "y": y, "button": "left", "clickCount": 1})
        
        await asyncio.sleep(3)
        
        # Check if menu expanded
        print("4. Checking expanded menu...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var text = document.body.innerText; return text.substring(0, 500); })()",
            "returnByValue": True
        })
        print(f"Page text: {result}")
        
        # Find visible 用户查询
        print("5. Finding visible 用户查询...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var spans = document.querySelectorAll('span'); var found = []; for (var i = 0; i < spans.length; i++) { if (spans[i].textContent.trim() === '用户查询') { var r = spans[i].getBoundingClientRect(); if (r.width > 0 && r.height > 0) found.push({x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}); } } return found; })()",
            "returnByValue": True
        })
        print(f"Visible 用户查询: {result}")
        
        # Take screenshot
        await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/screenshot_menu.png")
        print("Screenshot saved!")
        
        print("=== DONE ===")

asyncio.run(main())
