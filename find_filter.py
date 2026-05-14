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
            
            # Find elements containing 港澳CC
            items = await page.evaluate('''() => {
                const result = [];
                const allElements = document.querySelectorAll("*");
                for (let el of allElements) {
                    if (el.children.length === 0 && el.textContent) {
                        const text = el.textContent.trim();
                        if (text.includes("港澳CC") || text.includes("CC01") || text.includes("CC02") || text.includes("CC03")) {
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
            for item in items[:15]:
                print(f"  x:{item['x']}, y:{item['y']} - '{item['text']}'")
            
            await page.screenshot(path="cc_filter.png")
            print("Screenshot saved!")

asyncio.run(main())
