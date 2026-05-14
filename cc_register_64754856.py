import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        print(f'Current URL: {page.url}')
        
        # Navigate to platform
        await page.goto('https://bizcenter-h5-cms.61info.cn/#/')
        await asyncio.sleep(3)
        
        # Click 用户管理 first to expand menu
        print('Clicking 用户管理...')
        try:
            user_mgmt = page.locator('text=用户管理').first
            await user_mgmt.click()
            print('Clicked 用户管理')
            await asyncio.sleep(2)
        except Exception as e:
            print(f'Error: {e}')
        
        await page.screenshot(path='step1_user_mgmt.png')
        
        # Now click 用户查询
        print('Clicking 用户查询...')
        try:
            user_query = page.locator('text=用户查询').first
            await user_query.click()
            print('Clicked 用户查询')
            await asyncio.sleep(3)
        except Exception as e:
            print(f'Error: {e}')
        
        await page.screenshot(path='step2_user_query.png')
        print(f'URL: {page.url}')
        
        await browser.close()

asyncio.run(main())
