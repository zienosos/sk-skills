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
        print("1. Click 用户管理...")
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 101, "y": 108, "button": "none"})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 101, "y": 108, "button": "left", "clickCount": 1})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 101, "y": 108, "button": "left", "clickCount": 1})
        await asyncio.sleep(3)
        
        # Click 用户查询
        print("2. Click 用户查询...")
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 121, "y": 161, "button": "none"})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 121, "y": 161, "button": "left", "clickCount": 1})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 121, "y": 161, "button": "left", "clickCount": 1})
        
        # Wait for form to fully load
        print("3. Waiting for form to load...")
        for i in range(10):
            await asyncio.sleep(2)
            result = await cdp.send("Runtime.evaluate", {
                "expression": "(function() { return {selects: document.querySelectorAll('.el-select').length, inputs: document.querySelectorAll('input').length, buttons: document.querySelectorAll('button').length, url: window.location.href}; })()",
                "returnByValue": True
            })
            print(f"   Check {i+1}: {result}")
            if result.get('result', {}).get('value', {}).get('buttons', 0) >= 1:
                print("   Form loaded!")
                break
        
        print("=== DONE ===")

asyncio.run(main())
