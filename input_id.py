import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        # Focus on the page first
        await page.click('body')
        
        # Use keyboard to navigate to A2
        print('Navigating to A2...')
        await page.keyboard.press('Control+g')  # Go to dialog
        await asyncio.sleep(0.5)
        
        # Try Ctrl+Home then down
        await page.keyboard.press('Control+Home')
        await asyncio.sleep(0.5)
        await page.keyboard.press('ArrowDown')
        await asyncio.sleep(0.5)
        
        # Type the ID
        print('Typing the platform user ID...')
        await page.keyboard.type('3026796299')
        
        await asyncio.sleep(2)
        await page.screenshot(path='after_typing.png')
        print('Screenshot saved')
        
        await browser.close()

asyncio.run(main())
