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
        
        if page:
            await page.wait_for_timeout(3000)
            await page.screenshot(path="cc_call_phone.png", full_page=True)
            print(f"URL: {page.url}")
            print("Screenshot saved!")

asyncio.run(main())
