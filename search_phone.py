import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        print('Current URL:', page.url)
        await asyncio.sleep(2)
        
        # Find all inputs and their properties
        print('Looking for editable input field...')
        
        inputs = await page.locator('input').all()
        print(f'Found {len(inputs)} inputs')
        
        for i, inp in enumerate(inputs):
            try:
                placeholder = await inp.get_attribute('placeholder')
                readonly = await inp.get_attribute('readonly')
                print(f'  Input {i}: placeholder="{placeholder}", readonly={readonly}')
            except:
                pass
        
        # Try to click on the dropdown first to select phone number
        try:
            # Click on the dropdown (should be "手机号")
            dropdown = page.locator('.el-input__inner').first
            await dropdown.click()
            print('Clicked dropdown')
            await asyncio.sleep(1)
            
            # Try to type or select
            await page.keyboard.type('手机号')
            await asyncio.sleep(1)
            
            # Find the input field with placeholder "无需填写区号"
            phone_input = page.locator('input[placeholder*="无需"]').first
            if await phone_input.count() > 0:
                print('Found phone input!')
                await phone_input.fill('95048998')
                print('Filled phone number')
                
                # Click query button
                query_btn = page.locator('button:has-text("查询")').first
                await query_btn.click()
                print('Clicked 查询!')
                
                await asyncio.sleep(3)
                await page.screenshot(path='search_result.png')
                print(f'URL: {page.url}')
            else:
                print('Could not find phone input')
        except Exception as e:
            print(f'Error: {e}')
        
        await browser.close()

asyncio.run(main())
