import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        print(f'Current URL: {page.url}')
        
        try:
            # Find and click the area code dropdown
            # Look for the element containing +86
            area_code = page.locator('.el-input__inner').first
            await area_code.click()
            print('Clicked area code dropdown!')
            await asyncio.sleep(2)
            
            # Type to search for +852
            await page.keyboard.type('852')
            await asyncio.sleep(1)
            
            # Find and click 852
            option = page.locator('text=香港').first
            await option.click()
            print('Selected +852!')
            await asyncio.sleep(2)
            
            # Fill phone number
            phone_input = page.locator('input[placeholder*="填写"]').first
            await phone_input.fill('98712336')
            print('Filled phone number!')
            await asyncio.sleep(1)
            
            # Click submit
            submit = page.locator('text=0元立即免费领').first
            await submit.click()
            print('Clicked submit!')
            await asyncio.sleep(5)
            
            print(f'Final URL: {page.url}')
            print('Registration complete!')
        except Exception as e:
            print(f'Error: {e}')
        
        await browser.close()

asyncio.run(main())
