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
        
        # First, click 销售统计 again to open dropdown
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
        
        # Now find all elements containing 通话
        items = await page.evaluate('''() => {
            const result = [];
            const allElements = document.querySelectorAll("*");
            for (let el of allElements) {
                if (el.children.length === 0 && el.textContent && el.textContent.includes("通话")) {
                    const rect = el.getBoundingClientRect();
                    if (rect.width > 0 && rect.height > 0) {
                        result.push({text: el.textContent.trim(), x: rect.x, y: rect.y});
                    }
                }
            }
            return result;
        }''')
        
        print(f"Found {len(items)} elements with 通话:")
        for item in items:
            print(f"  {item}")
        
        if items:
            # Click the first one (likely CC通话报表)
            item = items[0]
            x = item['x'] + 50
            y = item['y'] + 10
            
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": x, "y": y, "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": x, "y": y, "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": x, "y": y, "button": "left", "clickCount": 1})
            print(f"Clicked at x:{x}, y:{y}")
            
            await page.wait_for_timeout(3000)
            await page.screenshot(path="cc_call_report.png")
            print(f"URL: {page.url}")
            print("Screenshot saved!")

asyncio.run(main())
