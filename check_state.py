import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        
        # Get all pages and their URLs
        print("All pages:")
        for ctx in browser.contexts:
            for pg in ctx.pages:
                print(f"  {pg.url}")
        
        # Try to find the right page
        for ctx in browser.contexts:
            for pg in ctx.pages:
                if "cc.vipthink" in pg.url and "404" not in pg.url:
                    print(f"\nFound non-404 page: {pg.url}")
                    await pg.screenshot(path="cc_valid.png")
                    print("Screenshot saved!")
                    return

asyncio.run(main())
