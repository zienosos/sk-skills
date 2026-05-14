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
        
        # Click +86 dropdown (DIV at 797, 374)
        print("2. Click +86 dropdown...")
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 821, "y": 383, "button": "none"})
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 821, "y": 383, "button": "left", "clickCount": 1})
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 821, "y": 383, "button": "left", "clickCount": 1})
        await asyncio.sleep(2)
        
        # Select +852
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
        
        # Type phone into input[0]
        print(f"4. Type phone {PHONE_B}...")
        await cdp2.send("Runtime.evaluate", {
            "expression": "(function() { var inputs = document.querySelectorAll('input'); if (inputs[0]) inputs[0].focus(); })()",
            "returnByValue": True
        })
        await asyncio.sleep(0.5)
        await page2.keyboard.type(PHONE_B, delay=0.1)
        await asyncio.sleep(1)
        
        # Find and click submit button
        print("5. Find submit button...")
        result = await cdp2.send("Runtime.evaluate", {
            "expression": "(function() { var all = document.querySelectorAll('*'); var info = []; for (var i = 0; i < all.length; i++) { var t = all[i].textContent.trim(); if (t.includes('0元') && t.includes('立即') && t.includes('免费')) { var r = all[i].getBoundingClientRect(); info.push({tag: all[i].tagName, text: t.substring(0, 50), x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}); } } return info; })()",
            "returnByValue": True
        })
        print(f"   Submit buttons: {result}")
        
        if result.get('result', {}).get('value') and len(result['result']['value']) > 0:
            c = result['result']['value'][0]
            x, y = c['x'] + c['w']//2, c['y'] + c['h']//2
            print(f"   Clicking at ({x}, {y})")
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": x, "y": y, "button": "none"})
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": x, "y": y, "button": "left", "clickCount": 1})
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": x, "y": y, "button": "left", "clickCount": 1})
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
