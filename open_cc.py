import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        
        # Create new context and page
        context = await browser.new_context()
        page = await context.new_page()
        
        await page.goto("https://cc.vipthink.cn")
        await page.wait_for_load_state("networkidle", timeout=30000)
        
        print(f"URL: {page.url}")
        print(f"Title: {await page.title()}")
        
        await page.screenshot(path="cc_page.png")
        print("Screenshot saved: cc_page.png")

asyncio.run(main())
