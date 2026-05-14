import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        print("=== Step 1: Initialize SPA ===")
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/", timeout=60000)
        await asyncio.sleep(25)
        
        print("=== Step 2: Expand sidebar ===")
        # Use Playwright's locator click with wait
        try:
            await page.locator('.sub-menu-name', has_text='用户管理').click(timeout=5000)
            print("   Clicked via Playwright")
        except Exception as e:
            print(f"   Playwright click failed: {e}")
            # Fallback to CDP
            cdp = await page.context.new_cdp_session(page)
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 101, "y": 108, "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 101, "y": 108, "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 101, "y": 108, "button": "left", "clickCount": 1})
            print("   Clicked via CDP")
        await asyncio.sleep(3)
        
        print("=== Step 3: Click 用户查询 ===")
        try:
            await page.locator('.sub-menu-name', has_text='用户查询').click(timeout=5000)
            print("   Clicked 用户查询 via Playwright")
        except Exception as e:
            print(f"   Playwright click failed: {e}")
            cdp = await page.context.new_cdp_session(page)
            result = await cdp.send("Runtime.evaluate", {
                "expression": "(function() { var spans = document.querySelectorAll('span'); for (var i = 0; i < spans.length; i++) { if (spans[i].textContent.trim() === '用户查询') { var r = spans[i].getBoundingClientRect(); if (r.width > 0) return {x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2)}; } } return null; })()",
                "returnByValue": True
            })
            if result.get('result', {}).get('value'):
                c = result['result']['value']
                await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
                await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
                await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
                print(f"   Clicked 用户查询 via CDP at ({c['x']}, {c['y']})")
        await asyncio.sleep(5)
        
        print("=== Step 4: Check URL ===")
        print(f"   URL: {page.url}")
        
        print("=== Step 5: Wait for form ===")
        cdp = await page.context.new_cdp_session(page)
        for i in range(15):
            await asyncio.sleep(2)
            result = await cdp.send("Runtime.evaluate", {
                "expression": "(function() { return {selects: document.querySelectorAll('.el-select').length, buttons: document.querySelectorAll('button').length}; })()",
                "returnByValue": True
            })
            vals = result.get('result', {}).get('value', {})
            print(f"   {i+1}: selects={vals.get('selects',0)}, buttons={vals.get('buttons',0)}")
            if vals.get('buttons', 0) >= 1 and vals.get('selects', 0) >= 2:
                print("   Form ready!")
                break
        
        print("=== DONE ===")

asyncio.run(main())
