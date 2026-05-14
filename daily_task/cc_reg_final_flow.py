import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        cdp = await page.context.new_cdp_session(page)
        
        print("=== Step 1: Navigate and expand menu ===")
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/", timeout=60000)
        await asyncio.sleep(20)
        
        # Click 用户管理 at center
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 101, "y": 108, "button": "none"})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 101, "y": 108, "button": "left", "clickCount": 1})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 101, "y": 108, "button": "left", "clickCount": 1})
        await asyncio.sleep(3)
        
        # Click 用户查询 at center
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 121, "y": 161, "button": "none"})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 121, "y": 161, "button": "left", "clickCount": 1})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 121, "y": 161, "button": "left", "clickCount": 1})
        
        print("=== Step 2: Wait for form to fully load ===")
        form_loaded = False
        for i in range(15):
            await asyncio.sleep(2)
            result = await cdp.send("Runtime.evaluate", {
                "expression": "(function() { return {selects: document.querySelectorAll('.el-select').length, inputs: document.querySelectorAll('input').length, buttons: document.querySelectorAll('button').length}; })()",
                "returnByValue": True
            })
            vals = result.get('result', {}).get('value', {})
            print(f"   Check {i+1}: selects={vals.get('selects',0)}, inputs={vals.get('inputs',0)}, buttons={vals.get('buttons',0)}")
            if vals.get('buttons', 0) >= 1 and vals.get('selects', 0) >= 1:
                print("   Form loaded!")
                form_loaded = True
                break
        
        if not form_loaded:
            print("WARNING: Form may not be fully loaded")
        
        print("=== Step 3: Click 手机号 dropdown ===")
        # Wait for dropdown options to appear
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
            print("   手机号 not found, listing all options...")
            result2 = await cdp.send("Runtime.evaluate", {
                "expression": "(function() { var items = document.querySelectorAll('.el-select-dropdown__item'); var texts = []; for (var i = 0; i < items.length; i++) texts.push(items[i].textContent.trim()); return texts; })()",
                "returnByValue": True
            })
            print(f"   All options: {result2}")
        await asyncio.sleep(2)
        
        print("=== Step 5: Type phone 52931866 ===")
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
        user_id = result.get('result', {}).get('value')
        print(f"User ID: {user_id}")
        
        if user_id and user_id != 'not found':
            print(f"\n*** SUCCESS! User ID: {user_id} ***")
        else:
            print("\n*** User ID not found ***")
        
        print("=== DONE ===")

asyncio.run(main())
