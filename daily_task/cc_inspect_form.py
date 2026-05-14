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
        
        # Click the 0元领取 button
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
        
        # Now inspect the form
        print("=== FORM STRUCTURE ===")
        
        # Get all inputs
        result = await cdp2.send("Runtime.evaluate", {
            "expression": "(function() { var inputs = document.querySelectorAll('input'); var info = []; for (var i = 0; i < inputs.length; i++) { var r = inputs[i].getBoundingClientRect(); info.push({i: i, type: inputs[i].type, placeholder: inputs[i].placeholder, value: inputs[i].value, readonly: inputs[i].readOnly, disabled: inputs[i].disabled, x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}); } return info; })()",
            "returnByValue": True
        })
        print(f"Inputs: {result}")
        
        # Get all dropdown/trigger elements
        result = await cdp2.send("Runtime.evaluate", {
            "expression": "(function() { var spans = document.querySelectorAll('span'); var info = []; for (var i = 0; i < spans.length; i++) { var t = spans[i].textContent.trim(); if (t === '+86' || t === '+852' || t === '+853' || t === '+886') { var r = spans[i].getBoundingClientRect(); info.push({text: t, x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}); } } return info; })()",
            "returnByValue": True
        })
        print(f"Area codes: {result}")
        
        # Get all buttons
        result = await cdp2.send("Runtime.evaluate", {
            "expression": "(function() { var btns = document.querySelectorAll('button'); var info = []; for (var i = 0; i < btns.length; i++) { var r = btns[i].getBoundingClientRect(); info.push({i: i, text: btns[i].textContent.trim().substring(0, 30), x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}); } return info; })()",
            "returnByValue": True
        })
        print(f"Buttons: {result}")
        
        # Get divs with area code
        result = await cdp2.send("Runtime.evaluate", {
            "expression": "(function() { var divs = document.querySelectorAll('div'); var info = []; for (var i = 0; i < divs.length; i++) { var t = divs[i].textContent.trim(); if (t === '+86' || t === '+852') { var r = divs[i].getBoundingClientRect(); info.push({text: t, x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height), cls: divs[i].className.substring(0, 50)}); } } return info; })()",
            "returnByValue": True
        })
        print(f"Area code divs: {result}")
        
        print("=== DONE ===")

asyncio.run(main())
