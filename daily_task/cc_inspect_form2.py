import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        
        USER_ID = "3026799009"
        reg_url = f"https://market-h5.61info.cn/maliang/popularize-46338.html?business_Type=invite&courseBelong=WANDOU&courseSubjectType=1&page_source=shoutui&popularizeId=46338&invite_userID={USER_ID}"
        
        # Use existing page if it's already at registration URL, otherwise create new
        existing = None
        for pg in context.pages:
            if 'market-h5' in pg.url:
                existing = pg
        
        if existing:
            print(f"Using existing page: {existing.url}")
            page2 = existing
        else:
            print("Creating new page...")
            page2 = await context.new_page()
            await page2.goto(reg_url, timeout=60000)
            await asyncio.sleep(10)
        
        cdp2 = await page2.context.new_cdp_session(page2)
        
        # Click button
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
        
        print("=== FORM INSPECTION ===")
        
        # Get inputs
        result = await cdp2.send("Runtime.evaluate", {
            "expression": "(function() { var inputs = document.querySelectorAll('input'); var info = []; for (var i = 0; i < inputs.length; i++) { var r = inputs[i].getBoundingClientRect(); info.push({i: i, type: inputs[i].type, placeholder: inputs[i].placeholder, x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}); } return info; })()",
            "returnByValue": True
        })
        print(f"Inputs: {result}")
        
        # Get +86 elements
        result = await cdp2.send("Runtime.evaluate", {
            "expression": "(function() { var els = document.querySelectorAll('*'); var info = []; for (var i = 0; i < els.length; i++) { var t = els[i].textContent.trim(); if (t === '+86' || t === '+852') { var r = els[i].getBoundingClientRect(); if (r.width > 0) info.push({tag: els[i].tagName, text: t, cls: els[i].className.substring(0, 30), x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}); } } return info; })()",
            "returnByValue": True
        })
        print(f"Area codes: {result}")
        
        # Get buttons
        result = await cdp2.send("Runtime.evaluate", {
            "expression": "(function() { var btns = document.querySelectorAll('button'); var info = []; for (var i = 0; i < btns.length; i++) { var r = btns[i].getBoundingClientRect(); info.push({i: i, text: btns[i].textContent.trim().substring(0, 30), x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}); } return info; })()",
            "returnByValue": True
        })
        print(f"Buttons: {result}")
        
        print("=== DONE ===")

asyncio.run(main())
