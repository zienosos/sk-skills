import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        print('Taking screenshot to see current state...')
        await page.screenshot(path='current_state.png')
        
        # Try to double-click on B2 cell to open the link
        print('Looking for the link cell...')
        
        # Get all cells with the market link
        try:
            # Try finding by partial text match
            cell_with_link = page.get_by_text('market-h5.61info.cn')
            if cell_with_link:
                print('Found cell with link!')
                await cell_with_link.dblclick()
                print('Double-clicked!')
        except Exception as e:
            print(f'Error: {e}')
        
        await asyncio.sleep(5)
        await page.screenshot(path='after_dblclick.png')
        print(f'URL: {page.url}')
        
        await browser.close()

asyncio.run(main())
