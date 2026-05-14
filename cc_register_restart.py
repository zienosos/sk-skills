import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        
        # Get all pages
        pages = browser.contexts[0].pages
        print(f'Found {len(pages)} pages')
        
        # Use the first page (should be the logged in one)
        page = pages[0]
        print(f'Current URL: {page.url}')
        
        # Navigate to platform
        await page.goto('https://bizcenter-h5-cms.61info.cn/#/')
        await asyncio.sleep(3)
        
        await page.screenshot(path='restart_page.png')
        
        # Check if we're at the right place
        print(f'URL after goto: {page.url}')
        
        await browser.close()

asyncio.run(main())
