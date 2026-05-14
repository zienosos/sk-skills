import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        # Check current state
        print(f'Current URL: {page.url}')
        
        # Try to click on cell A2
        print('Trying to click on A2...')
        try:
            # Find the cell A2
            cell = page.locator('text=A2').first
            await cell.click()
            print('Clicked on A2')
            await asyncio.sleep(2)
            await page.screenshot(path='after_a2_click.png')
        except Exception as e:
            print(f'Error clicking A2: {e}')
        
        await browser.close()

asyncio.run(main())
