import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        
        page = None
        for ctx in browser.contexts:
            for pg in ctx.pages:
                if "cc_call_phone" in pg.url:
                    page = pg
                    break
        
        if page:
            await page.wait_for_timeout(2000)
            cdp = await page.context.new_cdp_session(page)
            
            # Click 港澳CC03组 (y:751)
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 291, "y": 757, "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 291, "y": 757, "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 291, "y": 757, "button": "left", "clickCount": 1})
            print("Clicked 港澳CC03组 at 291, 757")
            await page.wait_for_timeout(3000)
            
            await page.screenshot(path="cc_team03_final.png", full_page=True)
            print("Screenshot saved!")
            
            # Get data
            data = await page.evaluate('''() => {
                return document.body.innerText;
            }''')
            # Look for the summary row
            print(f"Data snippet: {data[0:3000]}")

asyncio.run(main())
