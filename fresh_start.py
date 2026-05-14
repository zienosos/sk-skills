import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        
        # Get all pages
        pages = []
        for ctx in browser.contexts:
            pages.extend(ctx.pages)
        
        print(f"Total pages: {len(pages)}")
        
        # Close all pages except the first one
        for pg in pages[1:]:
            await pg.close()
        
        # Use first page
        page = pages[0]
        
        # Navigate to cc.vipthink.cn
        await page.goto("https://cc.vipthink.cn/#/main_page")
        await page.wait_for_load_state("networkidle", timeout=20000)
        await page.wait_for_timeout(5000)
        
        print(f"URL after load: {page.url}")
        print(f"Title: {await page.title()}")
        
        # Get visible text to understand page structure
        try:
            # Check if logged in
            content = await page.inner_text('body')
            print(f"Body text (first 500): {content[:500]}")
        except Exception as e:
            print(f"Error getting text: {e}")
        
        # Screenshot
        await page.screenshot(path="cc_main.png")
        print("Screenshot saved!")

asyncio.run(main())
