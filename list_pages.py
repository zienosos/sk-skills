import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        
        print("All pages:")
        for i, ctx in enumerate(browser.contexts):
            print(f"Context {i}:")
            for j, pg in enumerate(ctx.pages):
                print(f"  Page {j}: {pg.url}")
        
        # Try to get cc page
        for ctx in browser.contexts:
            for pg in ctx.pages:
                if "cc.vipthink" in pg.url:
                    print(f"\nFound CC page: {pg.url}")
                    await pg.wait_for_load_state("networkidle", timeout=30000)
                    await pg.screenshot(path="cc_home.png")
                    print("Screenshot saved!")
                    return
        
        print("CC page not found, trying to navigate...")
        page = await browser.contexts[0].new_page()
        await page.goto("https://cc.vipthink.cn")
        await page.wait_for_load_state("networkidle", timeout=30000)
        print(f"URL: {page.url}")
        await page.screenshot(path="cc_home.png")
        print("Screenshot saved!")

asyncio.run(main())
