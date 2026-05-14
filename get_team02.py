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
            
            # Click 港澳CC02组
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 291, "y": 240, "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 291, "y": 240, "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 291, "y": 240, "button": "left", "clickCount": 1})
            print("Clicked 港澳CC02组")
            await page.wait_for_timeout(3000)
            
            await page.screenshot(path="cc_team02.png", full_page=True)
            print(f"URL: {page.url}")
            print("Screenshot saved!")
            
            # Get data
            data = await page.evaluate('''() => {
                // Try to extract the table data
                const allText = document.body.innerText;
                return allText;
            }''')
            print(f"Data: {data[500:2000]}")

asyncio.run(main())
