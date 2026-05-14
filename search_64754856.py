import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        print(f'Current URL: {page.url}')
        await asyncio.sleep(2)
        
        # Get all inputs
        inputs = await page.locator('input').all()
        print(f'Found {len(inputs)} inputs')
        
        for i, inp in enumerate(inputs):
            try:
                placeholder = await inp.get_attribute('placeholder')
                readonly = await inp.get_attribute('readonly')
                print(f'  Input {i}: placeholder="{placeholder}", readonly={readonly}')
            except:
                pass
        
        # Try to find and fill the phone input
        try:
            # Find the main input (should be the one with placeholder containing Chinese text about phone)
            phone_input = None
            for inp in inputs:
                placeholder = await inp.get_attribute('placeholder')
                if placeholder and '填写' in placeholder:
                    phone_input = inp
                    break
            
            if phone_input:
                await phone_input.fill('64754856')
                print('Filled phone number!')
            else:
                # Try clicking on the dropdown first
                print('Looking for dropdown...')
                dropdown = page.locator('.el-input__inner').nth(1)
                await dropdown.click()
                await asyncio.sleep(1)
                
                # Type to search
                await page.keyboard.type('手机号')
                await asyncio.sleep(1)
                
                # Select from dropdown
                option = page.locator('text=手机号').first
                await option.click()
                await asyncio.sleep(1)
                
                # Now find and fill the phone input
                phone_input = page.locator('input').nth(2)
                await phone_input.fill('64754856')
                print('Filled phone number via dropdown!')
            
            # Click query
            query_btn = page.locator('button:has-text("查询")').first
            await query_btn.click()
            print('Clicked query!')
            
            await asyncio.sleep(3)
            await page.screenshot(path='search_result.png')
        except Exception as e:
            print(f'Error: {e}')
        
        await browser.close()

asyncio.run(main())
