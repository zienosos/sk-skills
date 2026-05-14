import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        # Navigate to Feishu spreadsheet
        print('Opening Feishu spreadsheet...')
        await page.goto('https://my.feishu.cn/wiki/AFIfwiufJiKqijk40SsciVVhnEb')
        await asyncio.sleep(5)
        
        print(f'URL: {page.url}')
        await page.screenshot(path='feishu_sheet.png')
        
        await browser.close()

asyncio.run(main())
