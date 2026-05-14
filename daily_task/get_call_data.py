import asyncio
import sys
sys.stdout.reconfigure(encoding='utf-8')
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        print('Current URL:', page.url)
        
        await page.goto('https://cc.vipthink.cn/#/tongji/cc_call_phone')
        await asyncio.sleep(5)
        print('After navigation:', page.url)
        
        text = await page.inner_text('body')
        print('Page text length:', len(text))
        print('Page text:', text[:3000])
        
        await page.screenshot(path='cc_call.png', full_page=True)
        print('Screenshot saved')

asyncio.run(main())