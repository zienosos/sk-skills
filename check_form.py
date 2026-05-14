import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        await page.screenshot(path='form_state.png')
        print('Screenshot saved')
        
        content = await page.content()
        if '同类商品' in content or '已购买' in content:
            print('Result: Already purchased!')
        elif '成功' in content or '已领取' in content:
            print('Result: Success!')
        else:
            print('Result: Unknown - check screenshot')
        
        await browser.close()

asyncio.run(main())
