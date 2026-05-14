import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        
        page = None
        for ctx in browser.contexts:
            for pg in ctx.pages:
                if "cc.vipthink" in pg.url and "404" not in pg.url:
                    page = pg
                    break
        
        if not page:
            print("Page not found")
            return
        
        await page.wait_for_timeout(3000)
        
        # Get CDP session for native mouse events
        cdp = await page.context.new_cdp_session(page)
        
        # Find all elements and their positions
        elements = await page.query_selector_all('li, div[class*="menu"], span')
        
        target_text = "销售统计"
        for elem in elements:
            try:
                text = await elem.inner_text()
                if target_text in text:
                    box = await elem.bounding_box()
                    if box:
                        print(f"Found '{text}' at x:{box['x']}, y:{box['y']}")
                        
                        # Native mouse click
                        x = box['x'] + box['width'] / 2
                        y = box['y'] + box['height'] / 2
                        
                        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": x, "y": y, "button": "none"})
                        await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": x, "y": y, "button": "left", "clickCount": 1})
                        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": x, "y": y, "button": "left", "clickCount": 1})
                        print(f"Clicked at x:{x}, y:{y}")
                        
                        await page.wait_for_timeout(3000)
                        await page.screenshot(path="cc_after_native_click.png")
                        print("Screenshot saved!")
                        return
            except Exception as e:
                continue
        
        print("Element not found")

asyncio.run(main())
