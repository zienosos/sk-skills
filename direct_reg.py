import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        # Navigate directly to registration URL with user ID
        url = 'https://market-h5.61info.cn/maliang/popularize-46338.html?business_Type=invite&courseBelong=WANDOU&courseSubjectType=1&page_source=shoutui&popularizeId=46338&invite_userId=3033217367'
        print(f'Navigating to: {url}')
        await page.goto(url)
        await asyncio.sleep(5)
        
        print(f'URL: {page.url}')
        
        try:
            # Click 0元领取 button
            btn = page.locator('text=0元领取').first
            await btn.click()
            print('Clicked 0元领取!')
            await asyncio.sleep(3)
            
            # Select +852 area code
            area_code = page.locator('text=+86').first
            await area_code.click()
            print('Clicked +86!')
            await asyncio.sleep(2)
            
            # Select +852 from dropdown
            hk = page.locator('text=852').first
            await hk.click()
            print('Selected +852!')
            await asyncio.sleep(2)
            
            # Fill phone number
            phone_input = page.locator('input').first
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
