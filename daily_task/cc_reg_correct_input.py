import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        cdp = await page.context.new_cdp_session(page)
        
        PHONE_A = "52931866"
        PHONE_B = "94198222"
        
        print("=== Step 1: Initialize ===")
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/", timeout=60000)
        await asyncio.sleep(25)
        
        print("=== Step 2: Expand sidebar ===")
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 101, "y": 108, "button": "none"})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 101, "y": 108, "button": "left", "clickCount": 1})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 101, "y": 108, "button": "left", "clickCount": 1})
        await asyncio.sleep(3)
        
        print("=== Step 3: Click 用户查询 ===")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var spans = document.querySelectorAll('span'); for (var i = 0; i < spans.length; i++) { if (spans[i].textContent.trim() === '用户查询') { var r = spans[i].getBoundingClientRect(); if (r.width > 0) return {x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2)}; } } return null; })()",
            "returnByValue": True
        })
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(8)
        
        print("=== Step 4: Click query type dropdown ===")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var els = document.querySelectorAll('.el-select'); if (els[1]) { var r = els[1].getBoundingClientRect(); return {x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2)}; } return null; })()",
            "returnByValue": True
        })
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(2)
        
        print("=== Step 5: Select 手机号 ===")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var items = document.querySelectorAll('.el-select-dropdown__item'); for (var i = 0; i < items.length; i++) { if (items[i].textContent.includes('手机号')) { var r = items[i].getBoundingClientRect(); return {x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2)}; } } return null; })()",
            "returnByValue": True
        })
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(2)
        
        print(f"=== Step 6: Type phone {PHONE_A} in input[2] ===")
        # input[2] is at (476, 101) with placeholder "请填写内容"
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 500, "y": 101, "button": "none"})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 500, "y": 101, "button": "left", "clickCount": 1})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 500, "y": 101, "button": "left", "clickCount": 1})
        await asyncio.sleep(0.5)
        await page.keyboard.type(PHONE_A, delay=0.1)
        await asyncio.sleep(1)
        
        print("=== Step 7: Click 查询 ===")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var btns = document.querySelectorAll('button'); for (var i = 0; i < btns.length; i++) { if (btns[i].textContent.trim() === '查询') { var r = btns[i].getBoundingClientRect(); return {x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2)}; } } return null; })()",
            "returnByValue": True
        })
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
        user_id = result.get('result', {}).get('value')
        print(f"Platform User ID: {user_id}")
        
        if not user_id or user_id == 'not found':
            # Debug: show page text
            result = await cdp.send("Runtime.evaluate", {
                "expression": "(function() { return document.body.innerText.substring(0, 500); })()",
                "returnByValue": True
            })
            print(f"Page text: {result}")
            print("ERROR: User ID not found")
            return
        
        print(f"\n*** SUCCESS! User ID: {user_id} ***")
        
        print(f"\n=== Step 9: Register CC for {PHONE_B} ===")
        reg_url = f"https://market-h5.61info.cn/maliang/popularize-46338.html?business_Type=invite&courseBelong=WANDOU&courseSubjectType=1&page_source=shoutui&popularizeId=46338&invite_userID={user_id}"
        page2 = await context.new_page()
        await page2.goto(reg_url, timeout=60000)
        await asyncio.sleep(10)
        
        cdp2 = await page2.context.new_cdp_session(page2)
        
        # Click 0元领取
        print("Clicking 0元领取...")
        result = await cdp2.send("Runtime.evaluate", {
            "expression": "(function() { var ps = document.querySelectorAll('p'); for (var i = 0; i < ps.length; i++) { if (ps[i].textContent.includes('0元') && ps[i].textContent.includes('领取') && ps[i].textContent.includes('思维')) { var r = ps[i].getBoundingClientRect(); if (r.width > 100) return {x: r.x + r.width/2, y: r.y + r.height/2}; } } return null; })()",
            "returnByValue": True
        })
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(4)
        
        # Click +86
        print("Clicking +86...")
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 835, "y": 380, "button": "none"})
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 835, "y": 380, "button": "left", "clickCount": 1})
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 835, "y": 380, "button": "left", "clickCount": 1})
        await asyncio.sleep(3)
        
        # Select +852
        print("Selecting +852...")
        result = await cdp2.send("Runtime.evaluate", {
            "expression": "(function() { var divs = document.querySelectorAll('div'); for (var i = 0; i < divs.length; i++) { var t = divs[i].textContent.trim(); if (t.startsWith('+852')) { var r = divs[i].getBoundingClientRect(); if (r.width > 0) return {x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2)}; } } return null; })()",
            "returnByValue": True
        })
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(2)
        
        # Fill phone
        print(f"Typing {PHONE_B}...")
        try:
            await page2.locator('input[type="text"]').first.click(timeout=3000)
            await page2.locator('input[type="text"]').first.fill(PHONE_B, timeout=3000)
        except:
            await page2.mouse.click(976, 383)
            await asyncio.sleep(0.5)
            await page2.keyboard.type(PHONE_B, delay=0.1)
        await asyncio.sleep(1)
        
        # Click submit
        print("Clicking submit...")
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 955, "y": 777, "button": "none"})
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 955, "y": 777, "button": "left", "clickCount": 1})
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 955, "y": 777, "button": "left", "clickCount": 1})
        await asyncio.sleep(8)
        
        # Check result
        print("\n=== RESULT ===")
        try:
            text = await page2.inner_text('body', timeout=5000)
            print(f"Text: {text[:400]}")
            if any(kw in text for kw in ['成功', '已领取', '恭喜', '感谢', '完成']):
                print("\n*** REGISTRATION SUCCESS! ***")
            elif any(kw in text for kw in ['重复', '已购买', '已注册', '下架', '售罄']):
                print("\n*** CHECK MANUALLY ***")
            else:
                print("\n*** Check manually ***")
        except Exception as e:
            print(f"Error: {e}")
        
        print("=== ALL DONE ===")

asyncio.run(main())
