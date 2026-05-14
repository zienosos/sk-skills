import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        
        # Get the page
        page = browser.contexts[0].pages[0] if browser.contexts[0].pages else await browser.contexts[0].new_page()
        
        await page.wait_for_load_state("networkidle", timeout=30000)
        
        print(f"URL: {page.url}")
        print(f"Title: {await page.title()}")
        
        await page.screenshot(path="cc_home.png")
        print("Screenshot saved!")

asyncio.run(main())
