import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        
        # List all pages
        print("All pages:")
        for ctx in browser.contexts:
            for pg in ctx.pages:
                print(f"  URL: {pg.url}")
        
        # Navigate to cc.vipthink.cn
        page = await browser.contexts[0].new_page() if browser.contexts else await browser.new_page()
        await page.goto("https://cc.vipthink.cn")
        await page.wait_for_load_state("networkidle", timeout=30000)
        
        print(f"\nCurrent URL: {page.url}")
        print(f"Title: {await page.title()}")
        
        await page.screenshot(path="cc_current.png")
        print("Screenshot saved!")

asyncio.run(main())
