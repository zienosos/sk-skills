import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        page = await context.new_page()
        
        # Open the website
        print('Opening website...')
        await page.goto('https://bizcenter-h5-cms.61info.cn/#/', timeout=30000)
        await page.wait_for_load_state('networkidle')
        print('Page loaded, URL:', page.url)
        
        # Wait a bit
        await page.wait_for_timeout(3000)
        
        # Take screenshot
        await page.screenshot(path='login_status.png')
        print('Screenshot saved to login_status.png')
        
        # Print page content to understand structure
        print('Page title:', await page.title())
        
        await browser.close()

asyncio.run(main())
