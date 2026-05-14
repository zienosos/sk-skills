import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/userManagement/userQuery", timeout=60000)
        await asyncio.sleep(20)
        
        cdp = await page.context.new_cdp_session(page)
        
        # Expand menu via JS
        print("1. Expand menu via JS...")
        await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var spans = document.querySelectorAll('span'); for (var i = 0; i < spans.length; i++) { if (spans[i].textContent.trim() === '用户管理') { var p = spans[i].parentElement; while (p) { if (p.click) { p.click(); return true; } p = p.parentElement; } } } return false; })()",
            "returnByValue": True
        })
        await asyncio.sleep(3)
        
        # Find ALL 用户查询 with their coordinates
        print("2. Finding ALL 用户查询 with coords...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var spans = document.querySelectorAll('span'); var found = []; for (var i = 0; i < spans.length; i++) { if (spans[i].textContent.trim() === '用户查询') { var r = spans[i].getBoundingClientRect(); found.push({idx: found.length, text: spans[i].textContent.trim(), x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height), visible: r.width > 0 && r.height > 0}); } } return found; })()",
            "returnByValue": True
        })
        print(f"   Found: {result}")
        
        # Click the FIRST 用户查询 (the one in the expanded sidebar)
        print("3. Click first 用户查询 at sidebar...")
        if result.get('result', {}).get('value') and len(result['result']['value']) > 0:
            first = result['result']['value'][0]
            x, y = first['x'] + first['w']//2, first['y'] + first['h']//2
            print(f"   Clicking at ({x}, {y})")
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": x, "y": y, "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": x, "y": y, "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": x, "y": y, "button": "left", "clickCount": 1})
        await asyncio.sleep(8)
        
        # Check what's on the page now
        print("4. Checking page after click...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { return {selects: document.querySelectorAll('.el-select').length, inputs: document.querySelectorAll('input').length, buttons: document.querySelectorAll('button').length, text: document.body.innerText.substring(0, 300)}; })()",
            "returnByValue": True
        })
        print(f"   Elements: {result}")
        
        print("=== DONE ===")

asyncio.run(main())
