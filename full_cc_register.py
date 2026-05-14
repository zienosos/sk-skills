import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        # Step 1: Go to Feishu spreadsheet
        print('Opening Feishu spreadsheet...')
        await page.goto('https://my.feishu.cn/wiki/AFIfwiufJiKqijk40SsciVVhnEb')
        await asyncio.sleep(5)
        
        # Step 2: Find A column and fill the user ID
        print('Looking for A2 cell...')
        await page.click('body')  # Focus
        await asyncio.sleep(1)
        
        # Navigate to A2
        await page.keyboard.press('Control+Home')
        await asyncio.sleep(0.5)
        await page.keyboard.press('ArrowDown')
        await asyncio.sleep(0.5)
        
        # Type the user ID
        await page.keyboard.type('3033217367')
        print('Filled A2 with user ID!')
        
        await asyncio.sleep(2)
        await page.screenshot(path='feishu_filled.png')
        
        # Step 3: Click B2 link
        print('Looking for B2 link...')
        try:
            link = page.get_by_text('market-h5.61info.cn').first
            await link.click()
            print('Clicked link!')
            await asyncio.sleep(5)
        except Exception as e:
            print(f'Error clicking link: {e}')
        
        await page.screenshot(path='registration_page.png')
        print(f'URL: {page.url}')
        
        await browser.close()

asyncio.run(main())
