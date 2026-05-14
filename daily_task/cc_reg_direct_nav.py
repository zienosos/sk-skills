import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        cdp = await page.context.new_cdp_session(page)
        
        print("=== Step 1: Expand sidebar menu ===")
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/", timeout=60000)
        await asyncio.sleep(20)
        
        # Click 用户管理 to expand
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 101, "y": 108, "button": "none"})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 101, "y": 108, "button": "left", "clickCount": 1})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 101, "y": 108, "button": "left", "clickCount": 1})
        await asyncio.sleep(3)
        
        print("=== Step 2: Navigate directly to userQuery URL ===")
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/userManagement/userQuery", timeout=60000)
        await asyncio.sleep(25)
        
        # Check URL
        result = await cdp.send("Runtime.evaluate", {
            "expression": "window.location.href",
            "returnByValue": True
        })
        print(f"URL: {result}")
        
        # Check form elements
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { return {selects: document.querySelectorAll('.el-select').length, inputs: document.querySelectorAll('input').length, buttons: document.querySelectorAll('button').length}; })()",
            "returnByValue": True
        })
        print(f"Form elements: {result}")
        
        # Wait for form to load
        if result.get('result', {}).get('value', {}).get('buttons', 0) < 1:
            print("Waiting for form...")
            for i in range(10):
                await asyncio.sleep(3)
                result = await cdp.send("Runtime.evaluate", {
                    "expression": "(function() { return {selects: document.querySelectorAll('.el-select').length, inputs: document.querySelectorAll('input').length, buttons: document.querySelectorAll('button').length}; })()",
                    "returnByValue": True
                })
                vals = result.get('result', {}).get('value', {})
                print(f"  Check {i+1}: {vals}")
                if vals.get('buttons', 0) >= 1:
                    break
        
        print("=== Step 3: Click dropdown ===")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var els = document.querySelectorAll('.el-select'); if (els[0]) { var r = els[0].getBoundingClientRect(); return {x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2)}; } return null; })()",
            "returnByValue": True
        })
        print(f"Dropdown: {result}")
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(2)
        
        print("=== Step 4: Select 手机号 ===")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var items = document.querySelectorAll('.el-select-dropdown__item'); for (var i = 0; i < items.length; i++) { if (items[i].textContent.includes('手机号')) { var r = items[i].getBoundingClientRect(); return {x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2)}; } } return null; })()",
            "returnByValue": True
        })
        print(f"手机号: {result}")
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        else:
            print("Options:")
            result2 = await cdp.send("Runtime.evaluate", {
                "expression": "(function() { var items = document.querySelectorAll('.el-select-dropdown__item'); var t = []; for (var i = 0; i < items.length; i++) t.push(items[i].textContent.trim()); return t; })()",
                "returnByValue": True
            })
            print(f"  {result2}")
        await asyncio.sleep(2)
        
        print("=== Step 5: Type phone ===")
        await page.keyboard.type("52931866", delay=0.1)
        await asyncio.sleep(1)
        
        print("=== Step 6: Click 查询 ===")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var btns = document.querySelectorAll('button'); for (var i = 0; i < btns.length; i++) { if (btns[i].textContent.trim() === '查询') { var r = btns[i].getBoundingClientRect(); return {x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2)}; } } return null; })()",
            "returnByValue": True
        })
        print(f"查询: {result}")
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(8)
        
        print("=== Step 7: Get user ID ===")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var text = document.body.innerText; var match = text.match(/平台用户id[：:\\s]*(\\d{10,})/); return match ? match[1] : 'not found'; })()",
            "returnByValue": True
        })
        print(f"User ID: {result}")
        
        print("=== DONE ===")

asyncio.run(main())
