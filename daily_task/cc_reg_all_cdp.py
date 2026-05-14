import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        PHONE_A = "52931866"
        PHONE_B = "94198222"
        
        # Get CDP session
        cdp = await page.context.new_cdp_session(page)
        
        print("1. Initialize CRM...")
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/", timeout=60000)
        await asyncio.sleep(25)
        
        print("2. Click 用户管理...")
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 101, "y": 108, "button": "none"})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 101, "y": 108, "button": "left", "clickCount": 1})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 101, "y": 108, "button": "left", "clickCount": 1})
        await asyncio.sleep(3)
        
        print("3. Check sidebar expanded...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var text = document.body.innerText; return text.includes('用户查询') ? 'yes' : 'no'; })()",
            "returnByValue": True
        })
        print(f"   Expanded: {result}")
        
        print("4. Click 用户查询...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var spans = document.querySelectorAll('span'); for (var i = 0; i < spans.length; i++) { if (spans[i].textContent.trim() === '用户查询') { var r = spans[i].getBoundingClientRect(); if (r.width > 0) return {x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2)}; } } return null; })()",
            "returnByValue": True
        })
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            print(f"   Clicked at ({c['x']}, {c['y']})")
        await asyncio.sleep(8)
        
        print("5. Check URL and form...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { return {url: window.location.href, selects: document.querySelectorAll('.el-select').length, buttons: document.querySelectorAll('button').length}; })()",
            "returnByValue": True
        })
        print(f"   {result}")
        
        # Wait for form if not ready
        vals = result.get('result', {}).get('value', {})
        if vals.get('buttons', 0) < 1 or vals.get('selects', 0) < 2:
            print("   Waiting for form...")
            for i in range(10):
                await asyncio.sleep(2)
                result = await cdp.send("Runtime.evaluate", {
                    "expression": "(function() { return {selects: document.querySelectorAll('.el-select').length, buttons: document.querySelectorAll('button').length}; })()",
                    "returnByValue": True
                })
                vals = result.get('result', {}).get('value', {})
                print(f"   Check {i+1}: selects={vals.get('selects',0)}, buttons={vals.get('buttons',0)}")
                if vals.get('buttons', 0) >= 1 and vals.get('selects', 0) >= 2:
                    break
        
        print("6. Click 2nd dropdown...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var els = document.querySelectorAll('.el-select'); if (els[1]) { var r = els[1].getBoundingClientRect(); return {x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2)}; } return null; })()",
            "returnByValue": True
        })
        print(f"   {result}")
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(2)
        
        print("7. Select 手机号...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var items = document.querySelectorAll('.el-select-dropdown__item'); for (var i = 0; i < items.length; i++) { if (items[i].textContent.includes('手机号')) { var r = items[i].getBoundingClientRect(); return {x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2)}; } } return null; })()",
            "returnByValue": True
        })
        print(f"   {result}")
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(2)
        
        print("8. Type phone...")
        await page.keyboard.type(PHONE_A, delay=0.1)
        await asyncio.sleep(1)
        
        print("9. Click 查询...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var btns = document.querySelectorAll('button'); for (var i = 0; i < btns.length; i++) { if (btns[i].textContent.trim() === '查询') { var r = btns[i].getBoundingClientRect(); return {x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2)}; } } return null; })()",
            "returnByValue": True
        })
        print(f"   {result}")
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(8)
        
        print("10. Get user ID...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var text = document.body.innerText; var match = text.match(/平台用户id[：:\\s]*(\\d{10,})/); return match ? match[1] : 'not found'; })()",
            "returnByValue": True
        })
        user_id = result.get('result', {}).get('value')
        print(f"   User ID: {user_id}")
        
        print("=== DONE ===")

asyncio.run(main())
