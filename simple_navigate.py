import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(
            headless=False,
            args=['--disable-blink-features=AutomationControlled']
        )
        page = await browser.new_page()
        
        print("Going to user query page...")
        try:
            await page.goto('https://bizcenter-h5-cms.61info.cn/#/userManagement/userQuery', timeout=60000)
            await asyncio.sleep(5)
            
            print(f"URL: {page.url}")
            await page.screenshot(path='user_query_result.png')
            print("Screenshot saved")
        except Exception as e:
            print(f"Error: {e}")
        
        print("Keeping browser open...")
        await asyncio.sleep(3600)
        await browser.close()

asyncio.run(main())
