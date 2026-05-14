import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        cdp = await page.context.new_cdp_session(page)
        
        print("=== Step 1: Navigate to CRM homepage ===")
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/", timeout=60000)
        await asyncio.sleep(20)
        
        # Step 2: Click 用户管理 in LEFT sidebar to expand menu
        print("=== Step 2: Click 用户管理 in left sidebar ===")
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 101, "y": 108, "button": "none"})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 101, "y": 108, "button": "left", "clickCount": 1})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 101, "y": 108, "button": "left", "clickCount": 1})
        await asyncio.sleep(3)
        
        # Check if menu expanded
        print("Checking if menu expanded...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var spans = document.querySelectorAll('span'); var found = []; for (var i = 0; i < spans.length; i++) { if (spans[i].textContent.trim() === '用户查询') { var r = spans[i].getBoundingClientRect(); found.push({x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height), visible: r.width > 0}); } } return found; })()",
            "returnByValue": True
        })
        print(f"用户查询 positions after expand: {result}")
        
        # Step 3: Click 用户查询 (the first visible one)
        print("=== Step 3: Click 用户查询 ===")
        if result.get('result', {}).get('value') and len(result['result']['value']) > 0:
            for item in result['result']['value']:
                if item['visible']:
                    x, y = item['x'] + item['w']//2, item['y'] + item['h']//2
                    print(f"Clicking 用户查询 at ({x}, {y})")
                    await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": x, "y": y, "button": "none"})
                    await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": x, "y": y, "button": "left", "clickCount": 1})
                    await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": x, "y": y, "button": "left", "clickCount": 1})
                    break
        else:
            print("用户查询 not visible yet, trying with coordinates...")
            # Try at coordinates where submenu items typically appear
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 101, "y": 164, "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 101, "y": 164, "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 101, "y": 164, "button": "left", "clickCount": 1})
        
        await asyncio.sleep(6)
        
        # Step 4: Check if form loaded
        print("=== Step 4: Check form ===")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { return {selects: document.querySelectorAll('.el-select').length, inputs: document.querySelectorAll('input').length, buttons: document.querySelectorAll('button').length, url: window.location.href}; })()",
            "returnByValue": True
        })
        print(f"Form state: {result}")
        
        # Take screenshot
        await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/screenshot_form.png")
        print("Screenshot saved!")
        
        # Step 5: Click 手机号 dropdown
        print("=== Step 5: Click 手机号 dropdown ===")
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
        
        # Step 6: Select 手机号
        print("=== Step 6: Select 手机号 ===")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var items = document.querySelectorAll('.el-select-dropdown__item'); for (var i = 0; i < items.length; i++) { if (items[i].textContent.includes('手机号')) { var r = items[i].getBoundingClientRect(); return {x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2)}; } } return null; })()",
            "returnByValue": True
        })
        print(f"手机号 option: {result}")
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(2)
        
        # Step 7: Type phone
        print("=== Step 7: Type phone 52931866 ===")
        await page.keyboard.type("52931866", delay=0.1)
        await asyncio.sleep(1)
        
        # Step 8: Click 查询
        print("=== Step 8: Click 查询 ===")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var btns = document.querySelectorAll('button'); for (var i = 0; i < btns.length; i++) { if (btns[i].textContent.trim() === '查询') { var r = btns[i].getBoundingClientRect(); return {x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2)}; } } return null; })()",
            "returnByValue": True
        })
        print(f"查询 button: {result}")
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(8)
        
        # Step 9: Get user ID
        print("=== Step 9: Get user ID ===")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var text = document.body.innerText; var match = text.match(/平台用户id[：:\\s]*(\\d+)/); return match ? match[1] : 'not found'; })()",
            "returnByValue": True
        })
        print(f"User ID: {result}")
        
        print("=== DONE ===")

asyncio.run(main())
