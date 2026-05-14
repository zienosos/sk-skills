import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        cdp = await page.context.new_cdp_session(page)
        
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/", timeout=60000)
        await asyncio.sleep(20)
        
        # Click 用户管理
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 101, "y": 108, "button": "none"})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 101, "y": 108, "button": "left", "clickCount": 1})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 101, "y": 108, "button": "left", "clickCount": 1})
        await asyncio.sleep(3)
        
        # Click 用户查询
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 121, "y": 161, "button": "none"})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 121, "y": 161, "button": "left", "clickCount": 1})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 121, "y": 161, "button": "left", "clickCount": 1})
        await asyncio.sleep(6)
        
        # Inspect ALL el-select elements with positions
        print("=== el-select elements ===")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var els = document.querySelectorAll('.el-select'); var info = []; for (var i = 0; i < els.length; i++) { var r = els[i].getBoundingClientRect(); info.push({i: i, text: els[i].textContent.trim().substring(0, 50), x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}); } return info; })()",
            "returnByValue": True
        })
        print(f"el-select: {result}")
        
        # Inspect ALL input elements with positions
        print("=== input elements ===")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var els = document.querySelectorAll('input'); var info = []; for (var i = 0; i < els.length; i++) { var r = els[i].getBoundingClientRect(); info.push({i: i, type: els[i].type, placeholder: els[i].placeholder, x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}); } return info; })()",
            "returnByValue": True
        })
        print(f"inputs: {result}")
        
        # Inspect ALL button elements
        print("=== button elements ===")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var els = document.querySelectorAll('button'); var info = []; for (var i = 0; i < els.length; i++) { var r = els[i].getBoundingClientRect(); info.push({i: i, text: els[i].textContent.trim().substring(0, 30), x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}); } return info; })()",
            "returnByValue": True
        })
        print(f"buttons: {result}")
        
        print("=== DONE ===")

asyncio.run(main())
