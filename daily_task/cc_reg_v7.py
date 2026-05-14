import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        
        USER_ID = "3026799009"
        PHONE_B = "94198222"
        
        reg_url = f"https://market-h5.61info.cn/maliang/popularize-46338.html?business_Type=invite&courseBelong=WANDOU&courseSubjectType=1&page_source=shoutui&popularizeId=46338&invite_userID={USER_ID}"
        
        page2 = await context.new_page()
        await page2.goto(reg_url, timeout=60000)
        await asyncio.sleep(10)
        
        cdp2 = await page2.context.new_cdp_session(page2)
        
        # Click 0元领取
        print("1. Click 0元领取...")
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
        
        # Click +86 dropdown at (835, 380)
        print("2. Click +86 dropdown...")
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 835, "y": 380, "button": "none"})
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 835, "y": 380, "button": "left", "clickCount": 1})
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 835, "y": 380, "button": "left", "clickCount": 1})
        await asyncio.sleep(3)
        
        # +852 is typically the 2nd option after +86 in Hong Kong country code dropdown
        # The dropdown list appears below the input. Let's click at (820, 420) which should be around +852 position
        print("3. Click +852 area...")
        # Find the +852 option by looking for divs that contain the HK area code
        result = await cdp2.send("Runtime.evaluate", {
            "expression": "(function() { var divs = document.querySelectorAll('.van-pull-refresh, .van-list, [class*=list], [class*=dropdown]'); var info = []; for (var i = 0; i < divs.length; i++) { var r = divs[i].getBoundingClientRect(); if (r.width > 0) info.push({cls: divs[i].className.substring(0, 30), text: divs[i].textContent.trim().substring(0, 30), x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}); } return info; })()",
            "returnByValue": True
        })
        print(f"List divs: {result}")
        
        # Try to find +852 by text content search
        result = await cdp2.send("Runtime.evaluate", {
            "expression": "(function() { var all = document.querySelectorAll('*'); var found = []; for (var i = 0; i < all.length; i++) { var t = all[i].textContent || ''; if (t.trim().startsWith('+852')) { var r = all[i].getBoundingClientRect(); if (r.width > 0 && r.height > 0) found.push({tag: all[i].tagName, x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}); } } return found; })()",
            "returnByValue": True
        })
        print(f"+852 elements: {result}")
        
        if result.get('result', {}).get('value') and len(result['result']['value']) > 0:
            c = result['result']['value'][0]
            print(f"Clicking +852 at ({c['x']}, {c['y']})")
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        else:
            # Try clicking at estimated position for +852 in dropdown list
            print("+852 not found, trying coordinate (820, 430)...")
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 820, "y": 430, "button": "none"})
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 820, "y": 430, "button": "left", "clickCount": 1})
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 820, "y": 430, "button": "left", "clickCount": 1})
        await asyncio.sleep(2)
        
        # Type phone using Playwright
        print(f"4. Type phone {PHONE_B}...")
        try:
            phone_input = page2.locator('input[type="text"]').first
            await phone_input.click(timeout=5000)
            await phone_input.fill(PHONE_B, timeout=5000)
            print("   Playwright fill OK")
        except:
            await page2.keyboard.type(PHONE_B, delay=0.1)
            print("   Keyboard type OK")
        await asyncio.sleep(1)
        
        # Click submit at (955, 777)
        print("5. Click submit...")
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 955, "y": 777, "button": "none"})
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 955, "y": 777, "button": "left", "clickCount": 1})
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 955, "y": 777, "button": "left", "clickCount": 1})
        await asyncio.sleep(8)
        
        print("\n=== RESULT ===")
        try:
            text = await page2.inner_text('body', timeout=5000)
            print(f"Text: {text[:300]}")
            for kw in ['成功', '已领取', '恭喜', '感谢', '完成']:
                if kw in text:
                    print(f"FOUND: {kw}")
            if '已购买' in text or '您已购买' in text:
                print("Already purchased")
        except Exception as e:
            print(f"Error: {e}")
        print("=== DONE ===")

asyncio.run(main())
