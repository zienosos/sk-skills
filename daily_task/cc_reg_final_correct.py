import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        cdp = await page.context.new_cdp_session(page)
        
        print("=== Step 1: Navigate to userQuery ===")
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/userManagement/userQuery", timeout=60000)
        
        # Wait for form to load (2 selects, 3 inputs, 1 button)
        print("Waiting for form...")
        for i in range(20):
            await asyncio.sleep(2)
            result = await cdp.send("Runtime.evaluate", {
                "expression": "(function() { return {selects: document.querySelectorAll('.el-select').length, inputs: document.querySelectorAll('input').length, buttons: document.querySelectorAll('button').length}; })()",
                "returnByValue": True
            })
            vals = result.get('result', {}).get('value', {})
            print(f"  {i+1}: selects={vals.get('selects',0)}, inputs={vals.get('inputs',0)}, buttons={vals.get('buttons',0)}")
            if vals.get('buttons', 0) >= 1 and vals.get('selects', 0) >= 2:
                print("Form ready!")
                break
        
        print("=== Step 2: Inspect form elements ===")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var els = document.querySelectorAll('.el-select'); var info = []; for (var i = 0; i < els.length; i++) { var r = els[i].getBoundingClientRect(); info.push({i: i, x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}); } return info; })()",
            "returnByValue": True
        })
        print(f"el-select positions: {result}")
        
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var inputs = document.querySelectorAll('input'); var info = []; for (var i = 0; i < inputs.length; i++) { var r = inputs[i].getBoundingClientRect(); info.push({i: i, x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height), placeholder: inputs[i].placeholder}); } return info; })()",
            "returnByValue": True
        })
        print(f"input positions: {result}")
        
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var btns = document.querySelectorAll('button'); var info = []; for (var i = 0; i < btns.length; i++) { var r = btns[i].getBoundingClientRect(); info.push({i: i, text: btns[i].textContent.trim(), x: Math.round(r.x), y: Math.round(r.y)}); } return info; })()",
            "returnByValue": True
        })
        print(f"button positions: {result}")
        
        print("=== Step 3: Click 2nd dropdown (form query type) ===")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var els = document.querySelectorAll('.el-select'); if (els[1]) { var r = els[1].getBoundingClientRect(); return {x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2)}; } return null; })()",
            "returnByValue": True
        })
        print(f"2nd dropdown: {result}")
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(2)
        
        print("=== Step 4: Check dropdown options ===")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var items = document.querySelectorAll('.el-select-dropdown__item'); var t = []; for (var i = 0; i < items.length; i++) t.push(items[i].textContent.trim()); return t; })()",
            "returnByValue": True
        })
        print(f"Options: {result}")
        
        print("=== Step 5: Select 手机号 ===")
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
        await asyncio.sleep(2)
        
        print("=== Step 6: Type phone 52931866 ===")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var inputs = document.querySelectorAll('input'); for (var i = 0; i < inputs.length; i++) { var r = inputs[i].getBoundingClientRect(); if (r.y > 50 && r.y < 200) { inputs[i].focus(); return {i: i, x: r.x, y: r.y}; } } return null; })()",
            "returnByValue": True
        })
        print(f"Phone input: {result}")
        await page.keyboard.type("52931866", delay=0.1)
        await asyncio.sleep(1)
        
        print("=== Step 7: Click 查询 ===")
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
        
        print("=== Step 8: Get user ID ===")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var text = document.body.innerText; var match = text.match(/平台用户id[：:\\s]*(\\d{10,})/); return match ? match[1] : 'not found'; })()",
            "returnByValue": True
        })
        print(f"User ID: {result}")
        
        print("=== DONE ===")

asyncio.run(main())
