import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        print('Looking for 用户查询 to click...')
        
        # Find element containing "用户查询"
        try:
            # Try by partial match
            user_query = page.locator('text=用户查询').first
            await user_query.click()
            print('Clicked on 用户查询!')
            await asyncio.sleep(3)
            await page.screenshot(path='user_query_result.png')
            print(f'URL: {page.url}')
        except Exception as e:
            print(f'Error: {e}')
        
        await browser.close()

asyncio.run(main())
