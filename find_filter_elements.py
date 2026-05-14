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
            
            # Find all clickable elements in the sidebar/filter area
            elements = await page.evaluate('''() => {
                const result = [];
                const allElements = document.querySelectorAll("*");
                for (let el of allElements) {
                    if (el.children.length === 0 && el.textContent) {
                        const text = el.textContent.trim();
                        if (text.includes("��0�") || text.includes("CC0")) {
                            const rect = el.getBoundingClientRect();
                            if (rect.width > 0 && rect.height > 0) {
                                result.push({text: text.substring(0, 20), x: Math.round(rect.x), y: Math.round(rect.y), w: Math.round(rect.width), h: Math.round(rect.height)});
                            }
                        }
                    }
                }
                return result;
            }''')
            
            print(f"Found {len(elements)} elements:")
            for e in elements:
                print(f"  x:{e['x']}, y:{e['y']} - '{e['text']}'")
            
            # Click directly on 港澳CC03组 option
            # It should be around x:241, y:281
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 241, "y": 281, "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": 241, "y": 281, "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": 241, "y": 281, "button": "left", "clickCount": 1})
            print("Clicked at 241, 281")
            await page.wait_for_timeout(3000)
            
            await page.screenshot(path="cc_team03_v2.png", full_page=True)
            print("Screenshot saved!")

asyncio.run(main())
