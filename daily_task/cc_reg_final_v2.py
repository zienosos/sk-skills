import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        
        USER_ID = "3026799009"
        PHONE_B = "94198222"
        
        print("=== Step 1: Navigate to user query form ===")
        page = context.pages[-1]
        cdp = await page.context.new_cdp_session(page)
        
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/", timeout=60000)
        await asyncio.sleep(15)
        
        # Search jump
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var inputs = document.querySelectorAll('input'); for (var i = 0; i < inputs.length; i++) { if (inputs[i].placeholder && inputs[i].placeholder.includes('搜索')) { inputs[i].click(); return 'ok'; } } return 'not found'; })()",
            "returnByValue": True
        })
        print(f"Search: {result}")
        await asyncio.sleep(1)
        await page.keyboard.type("用户查询", delay=0.1)
        await asyncio.sleep(2)
        await page.keyboard.press("ArrowDown")
        await asyncio.sleep(0.5)
        await page.keyboard.press("Enter")
        await asyncio.sleep(8)
        
        print(f"URL: {page.url}")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { return {selects: document.querySelectorAll('.el-select').length, inputs: document.querySelectorAll('input').length, buttons: document.querySelectorAll('button').length}; })()",
            "returnByValue": True
        })
        print(f"Form loaded: {result}")
        
        print("\n=== Step 2: Registration ===")
        reg_url = f"https://market-h5.61info.cn/maliang/popularize-46338.html?business_Type=invite&courseBelong=WANDOU&courseSubjectType=1&page_source=shoutui&popularizeId=46338&invite_userID={USER_ID}"
        
        page2 = await context.new_page()
        await page2.goto(reg_url, timeout=60000)
        await asyncio.sleep(10)
        
        # Create CDP for page2
        cdp2 = await page2.context.new_cdp_session(page2)
        
        # Click 0元领取 button
        print("Clicking 0元领取 button...")
        result = await cdp2.send("Runtime.evaluate", {
            "expression": "(function() { var all = document.querySelectorAll('*'); for (var i = 0; i < all.length; i++) { var el = all[i]; if (el.textContent.includes('0元') && el.textContent.includes('领取') && el.textContent.includes('思维') && el.textContent.includes('礼包')) { var r = el.getBoundingClientRect(); if (r.width > 100 && r.height > 20) return {x: r.x + r.width/2, y: r.y + r.height/2}; } } return null; })()",
            "returnByValue": True
        })
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            print(f"Button at ({c['x']}, {c['y']})")
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        else:
            print("ERROR: Button not found!")
        await asyncio.sleep(4)
        
        # Check form appeared
        print("Checking form fields...")
        result = await cdp2.send("Runtime.evaluate", {
            "expression": "(function() { return {selects: document.querySelectorAll('.el-select').length, inputs: document.querySelectorAll('input').length}; })()",
            "returnByValue": True
        })
        print(f"Form fields: {result}")
        
        # Click +86 area code dropdown
        print("Clicking +86 area code...")
        result = await cdp2.send("Runtime.evaluate", {
            "expression": "(function() { var spans = document.querySelectorAll('span'); for (var i = 0; i < spans.length; i++) { if (spans[i].textContent.trim() === '+86') { var r = spans[i].getBoundingClientRect(); if (r.width > 0 && r.height > 0) return {x: r.x + r.width/2, y: r.y + r.height/2}; } } return null; })()",
            "returnByValue": True
        })
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            print(f"+86 at ({c['x']}, {c['y']})")
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(2)
        
        # Select +852 from dropdown
        print("Selecting +852...")
        result = await cdp2.send("Runtime.evaluate", {
            "expression": "(function() { var items = document.querySelectorAll('.el-select-dropdown__item'); for (var i = 0; i < items.length; i++) { if (items[i].textContent.includes('852')) { var r = items[i].getBoundingClientRect(); return {x: r.x + r.width/2, y: r.y + r.height/2}; } } return null; })()",
            "returnByValue": True
        })
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            print(f"+852 at ({c['x']}, {c['y']})")
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(2)
        
        # Type phone number
        print(f"Typing phone: {PHONE_B}...")
        await page2.keyboard.type(PHONE_B, delay=0.1)
        await asyncio.sleep(1)
        
        # Click submit button
        print("Clicking submit...")
        result = await cdp2.send("Runtime.evaluate", {
            "expression": "(function() { var btns = document.querySelectorAll('button'); for (var i = 0; i < btns.length; i++) { if (btns[i].textContent.includes('0元') && btns[i].textContent.includes('免费') && btns[i].textContent.includes('领')) { var r = btns[i].getBoundingClientRect(); return {x: r.x + r.width/2, y: r.y + r.height/2}; } } return null; })()",
            "returnByValue": True
        })
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            print(f"Submit at ({c['x']}, {c['y']})")
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(8)
        
        # Check result
        print("\n=== RESULT ===")
        text = await page2.inner_text('body')
        print(f"Page text: {text[:300]}")
        
        success = False
        for kw in ['成功', '已领取', '恭喜', '感谢', '完成']:
            if kw in text:
                print(f"FOUND keyword: {kw}")
                success = True
        
        if '已购买' in text or '您已购买' in text:
            print("Already purchased - may need different user ID or already registered")
            success = False
        
        if success:
            print("\n*** REGISTRATION SUCCESS! ***")
        else:
            print("\n*** RESULT UNCLEAR - Manual check needed ***")
        
        print("=== DONE ===")

asyncio.run(main())
