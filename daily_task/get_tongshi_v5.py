import asyncio
import sys
sys.stdout.reconfigure(encoding='utf-8')
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        # Navigate to CC call report page
        await page.goto('https://cc.vipthink.cn/#/callRecord/callDetails')
        await asyncio.sleep(3)
        
        text = await page.evaluate('''() => document.body.innerText''')
        print('Text length:', len(text))
        print('First 2000:', text[:2000])
        
        await page.screenshot(path='daily_task/crm_call2.png')
        print('Screenshot saved')

asyncio.run(main())
