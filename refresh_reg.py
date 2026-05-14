import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        print(f'Current URL: {page.url}')
        
        # Reload the page
        await page.reload()
        await asyncio.sleep(5)
        
        print(f'After reload URL: {page.url}')
        
        try:
            # Click 0元领取 button
            print('Looking for 0元领取 button...')
            btn = page.locator('text=0元领取').first
            await btn.click()
            print('Clicked 0元领取!')
            await asyncio.sleep(3)
            
            # Now look for the area code
            print('Looking for area code selector...')
            # Get all inputs to find the right one
            inputs = await page.locator('input').all()
            print(f'Found {len(inputs)} inputs')
            
            for i, inp in enumerate(inputs):
                try:
                    placeholder = await inp.get_attribute('placeholder')
                    print(f'  Input {i}: {placeholder}')
                except:
                    pass
            
            # Click the first input (should be the phone input)
            await inputs[0].click()
            await asyncio.sleep(1)
            
            # Type the phone number directly
            await inputs[0].fill('98712336')
            print('Filled phone!')
            
            # Try to click submit
            submit = page.locator('text=0元立即免费领').first
            await submit.click()
            print('Clicked submit!')
            await asyncio.sleep(5)
            
            print(f'Final URL: {page.url}')
        except Exception as e:
            print(f'Error: {e}')
        
        await browser.close()

asyncio.run(main())
