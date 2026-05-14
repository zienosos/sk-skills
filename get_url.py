import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        # Get the URL from the cell content
        print('Getting URL from page...')
        
        # Get all cell contents
        try:
            # Try to get the text content of the page to find the URL
            content = await page.content()
            # Look for the URL pattern
            import re
            urls = re.findall(r'https://market-h5\.61info\.cn[^\s<>"]+', content)
            if urls:
                print(f'Found URL: {urls[0]}')
        except Exception as e:
            print(f'Error: {e}')
        
        await browser.close()

asyncio.run(main())
