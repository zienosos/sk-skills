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
        
        # Find the 销售统计 element using JavaScript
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
            print(f"Found 销售统计 at x:{box['x']}, y:{box['y']}")
            x = box['x'] + box['width'] / 2
            y = box['y'] + box['height'] / 2
            
            # Native mouse click
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": x, "y": y, "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": x, "y": y, "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": x, "y": y, "button": "left", "clickCount": 1})
            print(f"Native click at x:{x}, y:{y}")
            
            await page.wait_for_timeout(3000)
            await page.screenshot(path="cc_sales_clicked.png")
            print("Screenshot saved!")
        else:
            print("销售统计 not found!")

asyncio.run(main())
