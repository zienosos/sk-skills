import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/userManagement/userQuery", timeout=60000)
        await asyncio.sleep(25)
        
        cdp = await page.context.new_cdp_session(page)
        
        # Click dropdown to see ALL options
        print("1. Click first dropdown...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var els = document.querySelectorAll('.el-select'); if (els[0]) { var r = els[0].getBoundingClientRect(); return {x: r.x + r.width/2, y: r.y + r.height/2}; } return null; })()",
            "returnByValue": True
        })
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(2)
        
        # Get all dropdown options
        print("2. Getting all options...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var items = document.querySelectorAll('.el-select-dropdown__item'); var texts = []; for (var i = 0; i < items.length; i++) texts.push(items[i].textContent.trim()); return texts; })()",
            "returnByValue": True
        })
        print(f"   All options: {result}")
        
        # Also check if there are multiple selects
        print("3. Checking all selects...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var els = document.querySelectorAll('.el-select'); var info = []; for (var i = 0; i < els.length; i++) { var r = els[i].getBoundingClientRect(); info.push({i: i, text: els[i].textContent.trim().substring(0, 50), x: r.x, y: r.y, w: r.width, h: r.height}); } return info; })()",
            "returnByValue": True
        })
        print(f"   Selects: {result}")
        
        print("=== DONE ===")

asyncio.run(main())
