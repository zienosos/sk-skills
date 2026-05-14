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
        
        # Click 0元领取 button using CDP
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
        
        # Click +86 dropdown using CDP at (835, 380)
        print("2. Click +86 dropdown...")
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 835, "y": 380, "button": "none"})
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 835, "y": 380, "button": "left", "clickCount": 1})
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 835, "y": 380, "button": "left", "clickCount": 1})
        await asyncio.sleep(3)
        
        # Select +852 using CDP
        print("3. Select +852...")
        result = await cdp2.send("Runtime.evaluate", {
            "expression": "(function() { var divs = document.querySelectorAll('div'); for (var i = 0; i < divs.length; i++) { var t = divs[i].textContent.trim(); if (t.startsWith('+852')) { var r = divs[i].getBoundingClientRect(); if (r.width > 0 && r.height > 0) return {x: r.x + r.width/2, y: r.y + r.height/2}; } } return null; })()",
            "returnByValue": True
        })
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            print(f"   +852 at ({c['x']}, {c['y']})")
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(2)
        
        # Now use Playwright native fill for phone input
        print(f"4. Fill phone with {PHONE_B} using Playwright...")
        try:
            # Find the phone input using Playwright locator
            phone_input = page2.locator('input[type="text"]').first
            await phone_input.click(timeout=5000)
            await phone_input.fill(PHONE_B, timeout=5000)
            print(f"   Filled phone: {PHONE_B}")
        except Exception as e:
            print(f"   Playwright fill failed: {e}")
            # Fallback: use CDP evaluate
            result = await cdp2.send("Runtime.evaluate", {
                "expression": "(function() { var inputs = document.querySelectorAll('input'); for (var i = 0; i < inputs.length; i++) { var r = inputs[i].getBoundingClientRect(); if (r.width === 240 && r.height === 48) { inputs[i].focus(); return 'ok'; } } return 'not found'; })()",
                "returnByValue": True
            })
            print(f"   CDP focus: {result}")
            await asyncio.sleep(0.5)
            await page2.keyboard.type(PHONE_B, delay=0.1)
        await asyncio.sleep(1)
        
        # Click submit using CDP
        print("5. Click submit...")
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 955, "y": 777, "button": "none"})
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 955, "y": 777, "button": "left", "clickCount": 1})
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 955, "y": 777, "button": "left", "clickCount": 1})
        await asyncio.sleep(8)
        
        # Check result
        print("\n=== RESULT ===")
        try:
            text = await page2.inner_text('body', timeout=5000)
            print(f"Text: {text[:300]}")
            
            success = False
            for kw in ['成功', '已领取', '恭喜', '感谢', '完成']:
                if kw in text:
                    print(f"FOUND: {kw}")
                    success = True
            
            if '已购买' in text or '您已购买' in text:
                print("Already purchased")
                success = False
            
            if success:
                print("\n*** REGISTRATION SUCCESS! ***")
            else:
                print("\n*** Check manually ***")
        except Exception as e:
            print(f"Error: {e}")
        
        print("=== DONE ===")

asyncio.run(main())
