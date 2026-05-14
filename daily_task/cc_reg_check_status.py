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
        
        print("=== REGISTRATION FLOW ===")
        
        # Step 1: Click 0元领取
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
        
        # Step 2: Click +86 dropdown
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 835, "y": 380, "button": "none"})
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 835, "y": 380, "button": "left", "clickCount": 1})
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 835, "y": 380, "button": "left", "clickCount": 1})
        await asyncio.sleep(3)
        
        # Step 3: Click +852 (at 1075, 336 from previous run)
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 1075, "y": 336, "button": "none"})
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 1075, "y": 336, "button": "left", "clickCount": 1})
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 1075, "y": 336, "button": "left", "clickCount": 1})
        await asyncio.sleep(2)
        
        # Step 4: Fill phone
        try:
            phone_input = page2.locator('input[type="text"]').first
            await phone_input.click(timeout=5000)
            await phone_input.fill(PHONE_B, timeout=5000)
        except:
            await page2.keyboard.type(PHONE_B, delay=0.1)
        await asyncio.sleep(1)
        
        # Step 5: Click submit
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 955, "y": 777, "button": "none"})
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 955, "y": 777, "button": "left", "clickCount": 1})
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 955, "y": 777, "button": "left", "clickCount": 1})
        await asyncio.sleep(8)
        
        # Check all pages
        print("\n=== PAGES AFTER SUBMIT ===")
        for i, pg in enumerate(context.pages):
            try:
                text = await pg.inner_text('body', timeout=3000)
                print(f"\nPage {i}: {pg.url}")
                print(f"Text: {text[:300]}")
            except:
                print(f"\nPage {i}: Error reading")
        
        print("\n=== DONE ===")

asyncio.run(main())
