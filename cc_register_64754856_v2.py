import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        print(f'Current URL: {page.url}')
        await asyncio.sleep(2)
        
        # Wait for page to load
        await page.screenshot(path='check_page.png')
        print('Page loaded')
        
        # Find the phone input and query
        try:
            # Look for the input field
            phone_input = page.locator('input[placeholder*="无需"]').first
            await phone_input.fill('64754856')
            print('Filled phone number!')
            
            # Click query button
            query_btn = page.locator('button:has-text("查询")').first
            await query_btn.click()
            print('Clicked query!')
            
            await asyncio.sleep(3)
            await page.screenshot(path='query_result.png')
            print(f'URL: {page.url}')
        except Exception as e:
            print(f'Error: {e}')
        
        await browser.close()

asyncio.run(main())
