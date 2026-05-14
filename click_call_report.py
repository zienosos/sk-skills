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
        cdp = await page.context.new_cdp_session(page)
        
        # Click 销售统计 first
        box = await page.evaluate('''() => {
            const allElements = document.querySelectorAll("*");
            for (let el of allElements) {
                if (el.children.length === 0 && el.textContent && el.textContent.trim() === "销售统计") {
                    const rect = el.getBoundingClientRect();
                    return {x: rect.x, y: rect.y, width: rect.width, height: rect.height};
                }
            }
            return null;
        }''')
        
        if box:
            x = box['x'] + box['width'] / 2
            y = box['y'] + box['height'] / 2
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": x, "y": y, "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": x, "y": y, "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": x, "y": y, "button": "left", "clickCount": 1})
            print("Clicked 销售统计")
            await page.wait_for_timeout(2000)
        
        # Now click CC通话报表
        x, y = 122, 444.0625  # Half of 72 + 50, and y + ~8
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": x, "y": y, "button": "none"})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": x, "y": y, "button": "left", "clickCount": 1})
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": x, "y": y, "button": "left", "clickCount": 1})
        print(f"Clicked CC通话报表 at x:{x}, y:{y}")
        
        await page.wait_for_timeout(3000)
        await page.screenshot(path="cc_final_report.png")
        print(f"URL: {page.url}")
        print("Screenshot saved!")

asyncio.run(main())
