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
        
        # Click 销售统计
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
            print(f"Clicked 销售统计")
            await page.wait_for_timeout(2000)
        
        # Get all text containing 通话 or CC
        items = await page.evaluate('''() => {
            const result = [];
            const allElements = document.querySelectorAll("*");
            for (let el of allElements) {
                if (el.children.length === 0 && el.textContent) {
                    const text = el.textContent.trim();
                    if (text.includes("通话") || text.includes("CC通话")) {
                        const rect = el.getBoundingClientRect();
                        if (rect.width > 0 && rect.height > 0 && rect.y > 200) {
                            result.push({text: text.substring(0, 50), x: Math.round(rect.x), y: Math.round(rect.y)});
                        }
                    }
                }
            }
            return result;
        }''')
        
        print(f"Found {len(items)} elements with 通话/CC通话:")
        for item in items:
            print(f"  x:{item['x']}, y:{item['y']} - '{item['text']}'")
        
        # Try clicking at each position
        for item in items:
            x = item['x'] + 50
            y = item['y'] + 5
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": x, "y": y, "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": x, "y": y, "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": x, "y": y, "button": "left", "clickCount": 1})
            print(f"Clicked at x:{x}, y:{y} - '{item['text']}'")
            await page.wait_for_timeout(2000)
            
            if "tongji" in page.url or "call" in page.url:
                print(f"Success! URL changed to {page.url}")
                break
        
        await page.screenshot(path="cc_final.png")
        print(f"Final URL: {page.url}")

asyncio.run(main())
