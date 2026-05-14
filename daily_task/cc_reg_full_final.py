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
        
        print("=== Step 1: Find platform user ID ===")
        
        # Initialize SPA
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/", timeout=60000)
        await asyncio.sleep(25)
        
        # Click 用户管理 via Playwright locator
        try:
            await page.locator('.sub-menu-name', has_text='用户管理').click(timeout=5000)
            print("Clicked 用户管理")
        except:
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 101, "y": 108, "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 101, "y": 108, "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 101, "y": 108, "button": "left", "clickCount": 1})
            print("Clicked 用户管理 via CDP")
        await asyncio.sleep(3)
        
        # Click 用户查询 via CDP
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var spans = document.querySelectorAll('span'); for (var i = 0; i < spans.length; i++) { if (spans[i].textContent.trim() === '用户查询') { var r = spans[i].getBoundingClientRect(); if (r.width > 0) return {x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2)}; } } return null; })()",
            "returnByValue": True
        })
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            print(f"Clicked 用户查询 at ({c['x']}, {c['y']})")
        await asyncio.sleep(5)
        
        # Wait for form
        for i in range(10):
            result = await cdp.send("Runtime.evaluate", {
                "expression": "(function() { return {selects: document.querySelectorAll('.el-select').length, buttons: document.querySelectorAll('button').length}; })()",
                "returnByValue": True
            })
            vals = result.get('result', {}).get('value', {})
            if vals.get('buttons', 0) >= 1 and vals.get('selects', 0) >= 2:
                print(f"Form ready at check {i+1}")
                break
            await asyncio.sleep(2)
        
        # Click 2nd dropdown (query type)
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var els = document.querySelectorAll('.el-select'); if (els[1]) { var r = els[1].getBoundingClientRect(); return {x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2)}; } return null; })()",
            "returnByValue": True
        })
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            print(f"Clicked dropdown at ({c['x']}, {c['y']})")
        await asyncio.sleep(2)
        
        # Select 手机号
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var items = document.querySelectorAll('.el-select-dropdown__item'); for (var i = 0; i < items.length; i++) { if (items[i].textContent.includes('手机号')) { var r = items[i].getBoundingClientRect(); return {x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2)}; } } return null; })()",
            "returnByValue": True
        })
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            print(f"Selected 手机号 at ({c['x']}, {c['y']})")
        await asyncio.sleep(2)
        
        # Type phone
        print(f"Typing phone {PHONE_A}...")
        await page.keyboard.type(PHONE_A, delay=0.1)
        await asyncio.sleep(1)
        
        # Click 查询
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var btns = document.querySelectorAll('button'); for (var i = 0; i < btns.length; i++) { if (btns[i].textContent.trim() === '查询') { var r = btns[i].getBoundingClientRect(); return {x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2)}; } } return null; })()",
            "returnByValue": True
        })
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            print(f"Clicked 查询 at ({c['x']}, {c['y']})")
        await asyncio.sleep(8)
        
        # Get user ID
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var text = document.body.innerText; var match = text.match(/平台用户id[：:\\s]*(\\d{10,})/); return match ? match[1] : 'not found'; })()",
            "returnByValue": True
        })
        user_id = result.get('result', {}).get('value')
        print(f"Platform User ID: {user_id}")
        
        if not user_id or user_id == 'not found':
            print("ERROR: Could not find user ID")
            return
        
        print(f"\n*** Step 2: Register CC for HK phone {PHONE_B} with User ID {user_id} ***")
        
        # Navigate to registration
        reg_url = f"https://market-h5.61info.cn/maliang/popularize-46338.html?business_Type=invite&courseBelong=WANDOU&courseSubjectType=1&page_source=shoutui&popularizeId=46338&invite_userID={user_id}"
        page2 = await context.new_page()
        await page2.goto(reg_url, timeout=60000)
        await asyncio.sleep(10)
        
        cdp2 = await page2.context.new_cdp_session(page2)
        
        # Click 0元领取 button
        print("Clicking 0元领取 button...")
        result = await cdp2.send("Runtime.evaluate", {
            "expression": "(function() { var ps = document.querySelectorAll('p'); for (var i = 0; i < ps.length; i++) { if (ps[i].textContent.includes('0元') && ps[i].textContent.includes('领取') && ps[i].textContent.includes('思维')) { var r = ps[i].getBoundingClientRect(); if (r.width > 100) return {x: r.x + r.width/2, y: r.y + r.height/2}; } } return null; })()",
            "returnByValue": True
        })
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            print(f"Clicked at ({c['x']}, {c['y']})")
        await asyncio.sleep(4)
        
        # Click +86 dropdown
        print("Clicking +86 dropdown...")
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
            print(f"+852 at ({c['x']}, {c['y']})")
        await asyncio.sleep(2)
        
        # Fill phone
        print(f"Typing phone {PHONE_B}...")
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
        print("\n=== REGISTRATION RESULT ===")
        try:
            text = await page2.inner_text('body', timeout=5000)
            print(f"Page text: {text[:400]}")
            
            if any(kw in text for kw in ['成功', '已领取', '恭喜', '感谢', '完成']):
                print("\n*** REGISTRATION SUCCESS! ***")
            elif '重复' in text or '已购买' in text or '已注册' in text or '下架' in text or '售罄' in text:
                print("\n*** REGISTRATION STATUS UNCLEAR - Check manually ***")
            else:
                print("\n*** Check manually ***")
        except Exception as e:
            print(f"Error: {e}")
        
        print("=== ALL DONE ===")

asyncio.run(main())
