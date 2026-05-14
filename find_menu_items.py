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
            print("Clicked 销售统计")
            await page.wait_for_timeout(2000)
        
        # Find all SPAN elements that might be menu items
        items = await page.evaluate('''() => {
            const result = [];
            // Look for any element containing specific text
            const texts = ["CC通话报表", "CC通话", "通话报表", "通话统计"];
            const allSpans = document.querySelectorAll("span");
            for (let span of allSpans) {
                const text = span.textContent.trim();
                if (text && (text.includes("通话") || text.includes("报表"))) {
                    const rect = span.getBoundingClientRect();
                    if (rect.width > 0 && rect.height > 0) {
                        result.push({tag: "SPAN", text: text, x: rect.x, y: rect.y});
                    }
                }
            }
            // Also check divs
            const allDivs = document.querySelectorAll("div");
            for (let div of allDivs) {
                const text = div.textContent.trim();
                if (text && (text.includes("CC通话报表") || text === "CC通话报表")) {
                    const rect = div.getBoundingClientRect();
                    if (rect.width > 0 && rect.height > 0) {
                        result.push({tag: "DIV", text: text, x: rect.x, y: rect.y});
                    }
                }
            }
            return result;
        }''')
        
        print(f"Found menu items: {len(items)}")
        for item in items:
            print(f"  {item}")
        
        # Also screenshot to see current state
        await page.screenshot(path="cc_menu_state.png")
        print("Screenshot saved!")

asyncio.run(main())
