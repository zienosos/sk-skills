import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        # First save current page to get context
        print(f'Current URL: {page.url}')
        
        # Try to click directly on the link in B2
        try:
            # Find all links
            links = await page.locator('a[href*="market-h5"]').all()
            print(f'Found {len(links)} links')
            
            if links:
                await links[0].click()
                print('Clicked link!')
        except Exception as e:
            print(f'Error clicking link: {e}')
        
        await asyncio.sleep(5)
        await page.screenshot(path='after_link.png')
        print(f'Current URL after click: {page.url}')
        
        await browser.close()

asyncio.run(main())
