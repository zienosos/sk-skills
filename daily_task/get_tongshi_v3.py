import asyncio
import sys
sys.stdout.reconfigure(encoding='utf-8')
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        url = page.url
        print('URL:', url)
        
        # Take screenshot
        await page.screenshot(path='daily_task/crm_check.png')
        print('Screenshot saved')
        
        # Get text content
        text = await page.evaluate('''() => document.body.innerText''')
        print('Text length:', len(text))
        print('First 1000:', text[:1000])
        
        # Check if login required
        if '登录' in text or 'login' in text.lower():
            print('LOGIN REQUIRED')
        
        # Check URL
        if 'crm' not in url:
            print('Not on CRM page')
            print('Need to navigate to CRM')

asyncio.run(main())
