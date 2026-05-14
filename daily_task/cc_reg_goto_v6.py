import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        cdp = await page.context.new_cdp_session(page)
        
        print("1. Navigate to base page...")
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/", timeout=60000)
        await asyncio.sleep(15)
        
        print("2. Expand menu...")
        await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var spans = document.querySelectorAll('span'); for (var i = 0; i < spans.length; i++) { if (spans[i].textContent.trim() === '用户管理') { var p = spans[i].parentElement; while (p) { if (p.click) { p.click(); return true; } p = p.parentElement; } } } return false; })()",
            "returnByValue": True
        })
        await asyncio.sleep(2)
        
        print("3. Navigate to userQuery...")
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/userManagement/userQuery", timeout=60000)
        await asyncio.sleep(20)
        
        print("4. Checking form...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { return {selects: document.querySelectorAll('.el-select').length, inputs: document.querySelectorAll('input').length, buttons: document.querySelectorAll('button').length, text: document.body.innerText.substring(0, 500)}; })()",
            "returnByValue": True
        })
        print(f"   Elements: {result}")
        
        print("5. Click first dropdown...")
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
        
        print("6. Getting options...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var items = document.querySelectorAll('.el-select-dropdown__item'); var texts = []; for (var i = 0; i < items.length; i++) texts.push(items[i].textContent.trim()); return texts; })()",
            "returnByValue": True
        })
        print(f"   Options: {result}")
        
        print("7. Select 手机号...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var items = document.querySelectorAll('.el-select-dropdown__item'); for (var i = 0; i < items.length; i++) { if (items[i].textContent.includes('手机')) { var r = items[i].getBoundingClientRect(); return {x: r.x + r.width/2, y: r.y + r.height/2}; } } return null; })()",
            "returnByValue": True
        })
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        else:
            print("   手机 not found, selecting first...")
            result2 = await cdp.send("Runtime.evaluate", {
                "expression": "(function() { var items = document.querySelectorAll('.el-select-dropdown__item'); if (items[0]) { var r = items[0].getBoundingClientRect(); return {x: r.x + r.width/2, y: r.y + r.height/2}; } return null; })()",
                "returnByValue": True
            })
            if result2.get('result', {}).get('value'):
                c = result2['result']['value']
                await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
                await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
                await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(2)
        
        print("8. Type 52931866...")
        await page.keyboard.type("52931866", delay=0.1)
        await asyncio.sleep(1)
        
        print("9. Click 查询...")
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
        
        print("10. Get user ID...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var text = document.body.innerText; var match = text.match(/平台用户id[：:\\s]*(\\d{10,})/); return match ? match[1] : 'not found'; })()",
            "returnByValue": True
        })
        print(f"   User ID: {result}")
        
        print("=== DONE ===")

asyncio.run(main())
