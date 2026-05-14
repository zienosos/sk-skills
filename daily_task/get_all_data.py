import asyncio
import sys
sys.stdout.reconfigure(encoding='utf-8')
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        # Get full page text with all rows
        text = await page.inner_text('body')
        print(text)
        
        await page.screenshot(path='cc_full.png', full_page=True)
        print('Screenshot saved')

asyncio.run(main())