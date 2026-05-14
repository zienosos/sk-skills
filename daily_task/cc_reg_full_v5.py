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
        
        # Step 1: Expand menu via JS
        print("1. Expand menu...")
        await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var spans = document.querySelectorAll('span'); for (var i = 0; i < spans.length; i++) { if (spans[i].textContent.trim() === '用户管理') { var p = spans[i].parentElement; while (p) { if (p.click) { p.click(); return true; } p = p.parentElement; } } } return false; })()",
            "returnByValue": True
        })
        await asyncio.sleep(3)
        
        # Step 2: Click first visible 用户查询
        print("2. Click 用户查询...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var spans = document.querySelectorAll('span'); for (var i = 0; i < spans.length; i++) { if (spans[i].textContent.trim() === '用户查询' && spans[i].offsetParent !== null) { var r = spans[i].getBoundingClientRect(); if (r.width > 0 && r.height > 0) return {x: r.x + r.width/2, y: r.y + r.height/2}; } } return null; })()",
            "returnByValue": True
        })
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            print(f"   at ({c['x']}, {c['y']})")
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(6)
        
        # Step 3: Check form loaded
        print("3. Checking form...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { return {selects: document.querySelectorAll('.el-select').length, inputs: document.querySelectorAll('input').length, buttons: document.querySelectorAll('button').length}; })()",
            "returnByValue": True
        })
        print(f"   Elements: {result}")
        
        # Step 4: Click first dropdown
        print("4. Click first dropdown...")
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
        
        # Step 5: Get all dropdown options
        print("5. Checking dropdown options...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var items = document.querySelectorAll('.el-select-dropdown__item'); var texts = []; for (var i = 0; i < items.length; i++) texts.push(items[i].textContent.trim()); return texts; })()",
            "returnByValue": True
        })
        print(f"   Options: {result}")
        
        # Step 6: Select 手机号 (or whatever the phone option is)
        print("6. Select phone option...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var items = document.querySelectorAll('.el-select-dropdown__item'); for (var i = 0; i < items.length; i++) { if (items[i].textContent.includes('手机') || items[i].textContent.includes('Phone') || items[i].textContent.includes('phone')) { var r = items[i].getBoundingClientRect(); return {x: r.x + r.width/2, y: r.y + r.height/2, text: items[i].textContent.trim()}; } } return null; })()",
            "returnByValue": True
        })
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            print(f"   Selecting: {c['text']} at ({c['x']}, {c['y']})")
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        else:
            print("   手机 option not found, checking all...")
            result2 = await cdp.send("Runtime.evaluate", {
                "expression": "(function() { var items = document.querySelectorAll('.el-select-dropdown__item'); for (var i = 0; i < items.length; i++) { var r = items[i].getBoundingClientRect(); if (r.width > 0) return {text: items[i].textContent.trim(), x: r.x + r.width/2, y: r.y + r.height/2}; } return null; })()",
                "returnByValue": True
            })
            if result2.get('result', {}).get('value'):
                c = result2['result']['value']
                print(f"   Selecting first: {c['text']} at ({c['x']}, {c['y']})")
                await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
                await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
                await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(2)
        
        # Step 7: Type phone
        print("7. Type phone 52931866...")
        await page.keyboard.type("52931866", delay=0.1)
        await asyncio.sleep(1)
        
        # Step 8: Click search
        print("8. Click 查询...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var btns = document.querySelectorAll('button'); for (var i = 0; i < btns.length; i++) { if (btns[i].textContent.trim() === '查询') { var r = btns[i].getBoundingClientRect(); return {x: r.x + r.width/2, y: r.y + r.height/2}; } } return null; })()",
            "returnByValue": True
        })
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(8)
        
        # Step 9: Get user ID
        print("9. Getting user ID...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var text = document.body.innerText; var match = text.match(/平台用户id[：:\\s]*(\\d{10,})/); return match ? match[1] : 'not found'; })()",
            "returnByValue": True
        })
        user_id = result.get('result', {}).get('value')
        print(f"   User ID: {user_id}")
        
        print("=== DONE ===")

asyncio.run(main())
