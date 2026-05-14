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
        
        await page.wait_for_timeout(2000)
        
        # Get CDP session
        cdp = await page.context.new_cdp_session(page)
        
        # Find CC通话报表
        box = await page.evaluate('''() => {
            const allElements = document.querySelectorAll("*");
            for (let el of allElements) {
                if (el.children.length === 0 && el.textContent && el.textContent.trim() === "CC通话报表") {
                    const rect = el.getBoundingClientRect();
                    return {x: rect.x, y: rect.y, width: rect.width, height: rect.height};
                }
            }
            return null;
        }''')
        
        if box:
            print(f"Found CC通话报表 at x:{box['x']}, y:{box['y']}")
            x = box['x'] + box['width'] / 2
            y = box['y'] + box['height'] / 2
            
            # Native mouse click
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": x, "y": y, "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": x, "y": y, "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": x, "y": y, "button": "left", "clickCount": 1})
            print(f"Native click at x:{x}, y:{y}")
            
            await page.wait_for_timeout(3000)
            await page.screenshot(path="cc_call_report.png")
            print(f"URL: {page.url}")
            print("Screenshot saved!")
        else:
            print("CC通话报表 not found!")

asyncio.run(main())
