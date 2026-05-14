import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        print("1. Go to CRM homepage...")
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/", timeout=60000)
        await asyncio.sleep(20)
        
        cdp = await page.context.new_cdp_session(page)
        
        # Step 1: Click the search/quick-jump input
        print("2. Click search input...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var inputs = document.querySelectorAll('input'); for (var i = 0; i < inputs.length; i++) { if (inputs[i].placeholder && inputs[i].placeholder.includes('搜索')) { var r = inputs[i].getBoundingClientRect(); return {x: r.x + r.width/2, y: r.y + r.height/2}; } } return null; })()",
            "returnByValue": True
        })
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            print(f"   Search input at ({c['x']}, {c['y']})")
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(2)
        
        # Step 2: Type 用户查询
        print("3. Type 用户查询...")
        await page.keyboard.type("用户查询", delay=0.1)
        await asyncio.sleep(2)
        
        # Step 3: Check dropdown
        print("4. Checking dropdown...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var items = document.querySelectorAll('.suggest-item, .el-autocomplete-suggestion li, .el-select-dropdown__item'); var texts = []; for (var i = 0; i < items.length; i++) texts.push(items[i].textContent.trim().substring(0, 30)); return texts.slice(0, 10); })()",
            "returnByValue": True
        })
        print(f"   Dropdown items: {result}")
        
        # Step 4: Press Enter
        print("5. Press Enter...")
        await page.keyboard.press("Enter")
        await asyncio.sleep(8)
        
        # Step 5: Check what's on page
        print("6. Checking page after navigation...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { return {selects: document.querySelectorAll('.el-select').length, inputs: document.querySelectorAll('input').length, buttons: document.querySelectorAll('button').length, text: document.body.innerText.substring(0, 400)}; })()",
            "returnByValue": True
        })
        print(f"   Elements: {result}")
        
        print("=== DONE ===")

asyncio.run(main())
