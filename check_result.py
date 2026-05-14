import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        print(f'Current URL: {page.url}')
        
        # Take screenshot
        await page.screenshot(path='reg_result.png')
        print('Screenshot saved')
        
        # Check page content
        content = await page.content()
        if '成功' in content or '已领取' in content or '已购买' in content:
            print('Registration appears successful!')
        elif '同类商品' in content:
            print('Already registered for this product!')
        else:
            print('Status unclear')
        
        await browser.close()

asyncio.run(main())
