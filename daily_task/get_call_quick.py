import asyncio
import sys
sys.stdout.reconfigure(encoding='utf-8')
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        try:
            browser = await p.chromium.connect_over_cdp('http://localhost:9222')
            page = browser.contexts[0].pages[0]
            url = page.url
            print('Current URL:', url)

            # If not on CRM, navigate
            if 'crm' not in url:
                print('Not on CRM, skipping navigation for safety')
                # Get whatever is on page
                title = await page.title()
                print('Page title:', title)
            else:
                # Get the call data table
                cdp = await page.context.new_cdp_session(page)
                data = await page.evaluate('''
                    () => {
                        // Try to find the call data
                        const allText = document.body.innerText;
                        return allText.substring(0, 5000);
                    }
                ''')
                print('Page data:', data)
        except Exception as e:
            print('Error:', e)

asyncio.run(main())
