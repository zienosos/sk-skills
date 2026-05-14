import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        
        # Create a new page
        page = await browser.contexts[0].new_page()
        
        await page.goto("https://cc.vipthink.cn")
        await page.wait_for_load_state("networkidle", timeout=20000)
        await page.wait_for_timeout(5000)
        
        print(f"URL: {page.url}")
        print(f"Title: {await page.title()}")
        
        # Get visible text
        text = await page.inner_text('body')
        print(f"Body (first 800): {text[:800]}")
        
        await page.screenshot(path="cc_new.png")
        print("Screenshot saved!")

asyncio.run(main())
