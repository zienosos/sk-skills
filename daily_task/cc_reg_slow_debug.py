import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        cdp = await page.context.new_cdp_session(page)
        
        print("1. Initialize CRM...")
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/", timeout=60000)
        await asyncio.sleep(25)
        
        print("2. Click 用户管理...")
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 101, "y": 108, "button": "none"})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 101, "y": 108, "button": "left", "clickCount": 1})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 101, "y": 108, "button": "left", "clickCount": 1})
        await asyncio.sleep(3)
        
        print("3. Click 用户查询...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var spans = document.querySelectorAll('span'); for (var i = 0; i < spans.length; i++) { if (spans[i].textContent.trim() === '用户查询') { var r = spans[i].getBoundingClientRect(); if (r.width > 0) return {x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2)}; } } return null; })()",
            "returnByValue": True
        })
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(10)
        
        print("4. Check URL...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "window.location.href",
            "returnByValue": True
        })
        print(f"   URL: {result}")
        
        print("5. Inspect form...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var els = document.querySelectorAll('.el-select'); var info = []; for (var i = 0; i < els.length; i++) { var r = els[i].getBoundingClientRect(); info.push({i: i, x: r.x, y: r.y, text: els[i].textContent.trim().substring(0, 20)}); } return info; })()",
            "returnByValue": True
        })
        print(f"   Selects: {result}")
        
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var inputs = document.querySelectorAll('input'); var info = []; for (var i = 0; i < inputs.length; i++) { var r = inputs[i].getBoundingClientRect(); info.push({i: i, x: r.x, y: r.y, placeholder: inputs[i].placeholder.substring(0, 20)}); } return info; })()",
            "returnByValue": True
        })
        print(f"   Inputs: {result}")
        
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var btns = document.querySelectorAll('button'); var info = []; for (var i = 0; i < btns.length; i++) { var r = btns[i].getBoundingClientRect(); info.push({i: i, x: r.x, y: r.y, text: btns[i].textContent.trim()}); } return info; })()",
            "returnByValue": True
        })
        print(f"   Buttons: {result}")
        
        print("6. Click 2nd dropdown...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var els = document.querySelectorAll('.el-select'); if (els[1]) { var r = els[1].getBoundingClientRect(); return {x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2)}; } return null; })()",
            "returnByValue": True
        })
        print(f"   2nd dropdown: {result}")
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(3)
        
        print("7. Check dropdown options...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var items = document.querySelectorAll('.el-select-dropdown__item'); var t = []; for (var i = 0; i < items.length; i++) t.push(items[i].textContent.trim()); return t; })()",
            "returnByValue": True
        })
        print(f"   Options: {result}")
        
        print("8. Select 手机号...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var items = document.querySelectorAll('.el-select-dropdown__item'); for (var i = 0; i < items.length; i++) { if (items[i].textContent.includes('手机号')) { var r = items[i].getBoundingClientRect(); return {x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2)}; } } return null; })()",
            "returnByValue": True
        })
        print(f"   手机号: {result}")
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(3)
        
        print("9. Inspect after selection...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var inputs = document.querySelectorAll('input'); var info = []; for (var i = 0; i < inputs.length; i++) { var r = inputs[i].getBoundingClientRect(); info.push({i: i, x: r.x, y: r.y, placeholder: inputs[i].placeholder.substring(0, 20)}); } return info; })()",
            "returnByValue": True
        })
        print(f"   Inputs after: {result}")
        
        print("10. Type phone 52931866...")
        # Click the input field first
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var inputs = document.querySelectorAll('input'); for (var i = 0; i < inputs.length; i++) { var r = inputs[i].getBoundingClientRect(); if (r.y > 100 && r.y < 200) { inputs[i].focus(); return {i: i, x: r.x, y: r.y}; } } return null; })()",
            "returnByValue": True
        })
        print(f"   Input for phone: {result}")
        await page.keyboard.type("52931866", delay=0.1)
        await asyncio.sleep(2)
        
        print("11. Click 查询...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var btns = document.querySelectorAll('button'); for (var i = 0; i < btns.length; i++) { if (btns[i].textContent.trim() === '查询') { var r = btns[i].getBoundingClientRect(); return {x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2)}; } } return null; })()",
            "returnByValue": True
        })
        print(f"   查询: {result}")
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(10)
        
        print("12. Check result...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { return {url: window.location.href, text: document.body.innerText.substring(0, 500)}; })()",
            "returnByValue": True
        })
        print(f"   {result}")
        
        print("=== DONE ===")

asyncio.run(main())
