import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        
        USER_ID = "3026799009"
        PHONE_B = "94198222"
        
        reg_url = f"https://market-h5.61info.cn/maliang/popularize-46338.html?business_Type=invite&courseBelong=WANDOU&courseSubjectType=1&page_source=shoutui&popularizeId=46338&invite_userID={USER_ID}"
        
        print("Opening registration page...")
        page2 = await context.new_page()
        await page2.goto(reg_url, timeout=60000)
        await asyncio.sleep(10)
        
        cdp2 = await page2.context.new_cdp_session(page2)
        
        # Click 0元领取 button
        print("1. Click 0元领取 button...")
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
        
        # Click +86 dropdown (at 821, 383 based on form inspection)
        print("2. Click +86 dropdown...")
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 821, "y": 383, "button": "none"})
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 821, "y": 383, "button": "left", "clickCount": 1})
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 821, "y": 383, "button": "left", "clickCount": 1})
        await asyncio.sleep(2)
        
        # Select +852 from dropdown
        print("3. Select +852...")
        result = await cdp2.send("Runtime.evaluate", {
            "expression": "(function() { var divs = document.querySelectorAll('div'); for (var i = 0; i < divs.length; i++) { var t = divs[i].textContent.trim(); if (t === '+852') { var r = divs[i].getBoundingClientRect(); if (r.width > 0) return {x: r.x + r.width/2, y: r.y + r.height/2}; } } return null; })()",
            "returnByValue": True
        })
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(2)
        
        # Type phone
        print(f"4. Type phone {PHONE_B}...")
        result = await cdp2.send("Runtime.evaluate", {
            "expression": "(function() { var inputs = document.querySelectorAll('input'); for (var i = 0; i < inputs.length; i++) { var r = inputs[i].getBoundingClientRect(); if (r.width === 240 && r.height === 48) { inputs[i].focus(); return {i: i, x: r.x, y: r.y}; } } return null; })()",
            "returnByValue": True
        })
        if result.get('result', {}).get('value'):
            print(f"   Focusing input at ({result['result']['value']['x']}, {result['result']['value']['y']})")
        await page2.keyboard.type(PHONE_B, delay=0.1)
        await asyncio.sleep(1)
        
        # Click submit at known position (955, 777)
        print("5. Click submit button at (955, 777)...")
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 955, "y": 777, "button": "none"})
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 955, "y": 777, "button": "left", "clickCount": 1})
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 955, "y": 777, "button": "left", "clickCount": 1})
        await asyncio.sleep(8)
        
        # Check result
        print("\n=== RESULT ===")
        text = await page2.inner_text('body')
        print(f"Page text: {text[:400]}")
        
        success = False
        for kw in ['成功', '已领取', '恭喜', '感谢', '完成']:
            if kw in text:
                print(f"FOUND: {kw}")
                success = True
        
        if '已购买' in text or '您已购买' in text:
            print("Already purchased")
        
        if success:
            print("\n*** REGISTRATION SUCCESS! ***")
        else:
            print("\n*** Check manually ***")
        
        print("=== DONE ===")

asyncio.run(main())
