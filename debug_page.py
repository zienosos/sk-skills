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
        
        print(f"Current URL: {page.url}")
        await page.wait_for_timeout(2000)
        
        # Get all elements that might contain the menu
        menu_items = await page.query_selector_all('[class*="menu"], [class*="nav"], [class*="sidebar"]')
        print(f"Found {len(menu_items)} menu elements")
        
        # Try JavaScript to get all text content
        menu_text = await page.evaluate('''() => {
            const items = document.querySelectorAll("*");
            const result = [];
            for (let item of items) {
                if (item.children.length === 0 && item.textContent.trim()) {
                    const text = item.textContent.trim();
                    if (text.includes("销售") || text.includes("CC") || text.includes("通话")) {
                        result.push({tag: item.tagName, text: text.substring(0, 50), class: item.className});
                    }
                }
            }
            return result.slice(0, 30);
        }''')
        
        print("Menu items with 销售/CC/通话:")
        for item in menu_text:
            print(f"  {item}")
        
        await page.screenshot(path="cc_debug.png")
        print("Screenshot saved!")

asyncio.run(main())
