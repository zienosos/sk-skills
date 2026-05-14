import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()
        
        # Open the website
        print('Opening website...')
        await page.goto('https://bizcenter-h5-cms.61info.cn/#/', timeout=30000)
        print('Page loaded, URL:', page.url)
        
        # Wait a bit for JS to execute
        await page.wait_for_timeout(2000)
        
        # Take screenshot
        await page.screenshot(path='screenshot_login.png')
        print('Screenshot saved to screenshot_login.png')
        
        await browser.close()
        print('Done!')

asyncio.run(main())
