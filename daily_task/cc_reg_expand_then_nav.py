import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        cdp = await page.context.new_cdp_session(page)
        
        print("1. Go to homepage and expand sidebar...")
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/", timeout=60000)
        await asyncio.sleep(20)
        
        # Expand sidebar
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 101, "y": 108, "button": "none"})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 101, "y": 108, "button": "left", "clickCount": 1})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 101, "y": 108, "button": "left", "clickCount": 1})
        await asyncio.sleep(3)
        
        print("2. Navigate to userQuery...")
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/userManagement/userQuery", timeout=60000)
        
        print("3. Waiting for form...")
        for i in range(20):
            await asyncio.sleep(2)
            result = await cdp.send("Runtime.evaluate", {
                "expression": "(function() { return {selects: document.querySelectorAll('.el-select').length, inputs: document.querySelectorAll('input').length, buttons: document.querySelectorAll('button').length}; })()",
                "returnByValue": True
            })
            vals = result.get('result', {}).get('value', {})
            print(f"  {i+1}: selects={vals.get('selects',0)}, inputs={vals.get('inputs',0)}, buttons={vals.get('buttons',0)}")
            if vals.get('buttons', 0) >= 1 and vals.get('selects', 0) >= 2:
                print("Form ready!")
                break
        
        print("=== DONE ===")

asyncio.run(main())
