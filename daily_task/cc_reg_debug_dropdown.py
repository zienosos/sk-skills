import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        
        USER_ID = "3026799009"
        reg_url = f"https://market-h5.61info.cn/maliang/popularize-46338.html?business_Type=invite&courseBelong=WANDOU&courseSubjectType=1&page_source=shoutui&popularizeId=46338&invite_userID={USER_ID}"
        
        page2 = await context.new_page()
        await page2.goto(reg_url, timeout=60000)
        await asyncio.sleep(10)
        
        cdp2 = await page2.context.new_cdp_session(page2)
        
        # Click 0元领取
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
        
        # Inspect form
        print("2. Inspecting form...")
        result = await cdp2.send("Runtime.evaluate", {
            "expression": "(function() { var divs = document.querySelectorAll('div'); var info = []; for (var i = 0; i < divs.length; i++) { var r = divs[i].getBoundingClientRect(); var t = divs[i].textContent.trim(); if (r.width > 0 && r.height > 0 && (t.startsWith('+') || t.startsWith('0') || t.includes('手机') || t.includes('填写') || t.includes('免费'))) { info.push({text: t.substring(0, 30), x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}); } } return info; })()",
            "returnByValue": True
        })
        print(f"Form divs: {result}")
        
        # Get inputs
        result = await cdp2.send("Runtime.evaluate", {
            "expression": "(function() { var inputs = document.querySelectorAll('input'); var info = []; for (var i = 0; i < inputs.length; i++) { var r = inputs[i].getBoundingClientRect(); info.push({i: i, placeholder: inputs[i].placeholder, x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}); } return info; })()",
            "returnByValue": True
        })
        print(f"Inputs: {result}")
        
        # Click +86 dropdown area (slightly to the right of the left edge)
        print("3. Click +86 dropdown at (835, 380)...")
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 835, "y": 380, "button": "none"})
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 835, "y": 380, "button": "left", "clickCount": 1})
        await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 835, "y": 380, "button": "left", "clickCount": 1})
        await asyncio.sleep(3)
        
        # Check what dropdown items appeared
        print("4. Checking dropdown items...")
        result = await cdp2.send("Runtime.evaluate", {
            "expression": "(function() { var divs = document.querySelectorAll('div'); var info = []; for (var i = 0; i < divs.length; i++) { var r = divs[i].getBoundingClientRect(); var t = divs[i].textContent.trim(); if (r.width > 0 && r.height > 0 && t.startsWith('+')) { info.push({text: t, x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}); } } return info; })()",
            "returnByValue": True
        })
        print(f"Dropdown items (+): {result}")
        
        # Select +852
        print("5. Select +852...")
        result = await cdp2.send("Runtime.evaluate", {
            "expression": "(function() { var divs = document.querySelectorAll('div'); for (var i = 0; i < divs.length; i++) { var t = divs[i].textContent.trim(); if (t === '+852') { var r = divs[i].getBoundingClientRect(); if (r.width > 0) return {x: r.x + r.width/2, y: r.y + r.height/2}; } } return null; })()",
            "returnByValue": True
        })
        if result.get('result', {}).get('value'):
            c = result['result']['value']
            print(f"   +852 at ({c['x']}, {c['y']})")
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp2.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(2)
        
        # Check form state after selection
        print("6. Checking form after +852 selection...")
        result = await cdp2.send("Runtime.evaluate", {
            "expression": "(function() { return document.body.innerText.substring(0, 300); })()",
            "returnByValue": True
        })
        print(f"Form text: {result}")
        
        print("=== DONE ===")

asyncio.run(main())
