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
        
        # Find ALL elements that contain "CC" or "通话"
        items = await page.evaluate('''() => {
            const result = [];
            const allElements = document.querySelectorAll("*");
            for (let el of allElements) {
                if (el.children.length === 0 && el.textContent) {
                    const text = el.textContent.trim();
                    if (text.includes("CC") || text.includes("通话") || text.includes("报表")) {
                        const rect = el.getBoundingClientRect();
                        if (rect.width > 0 && rect.height > 0) {
                            result.push({text: text.substring(0, 30), x: Math.round(rect.x), y: Math.round(rect.y), w: Math.round(rect.width), h: Math.round(rect.height)});
                        }
                    }
                }
            }
            return result;
        }''')
        
        print(f"Found {len(items)} elements:")
        for item in items[:20]:
            print(f"  x:{item['x']}, y:{item['y']} - '{item['text']}'")
        
        # Click on the element that looks like CC通话报表 (around y:430-440)
        target = None
        for item in items:
            if "CC" in item['text'] and "通话" in item['text']:
                target = item
                break
        
        if target:
            x = target['x'] + 60
            y = target['y'] + target['h'] // 2
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": x, "y": y, "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": x, "y": y, "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": x, "y": y, "button": "left", "clickCount": 1})
            print(f"Clicked at x:{x}, y:{y}")
            await page.wait_for_timeout(3000)
        
        await page.screenshot(path="cc_result.png")
        print(f"URL: {page.url}")

asyncio.run(main())
