import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(
            headless=False,
            args=['--disable-blink-features=AutomationControlled']
        )
        page = await browser.new_page()
        
        # Go directly to user query - this assumes you're already logged in
        # If not logged in, it will redirect to login
        print("Going to user query page...")
        await page.goto('https://bizcenter-h5-cms.61info.cn/#/userManagement/userQuery')
        await page.wait_for_load_state('networkidle')
        await asyncio.sleep(3)
        
        print(f"URL: {page.url}")
        await page.screenshot(path='direct_user_query.png')
        print("Screenshot saved")
        
        print("Browser will stay open...")
        await asyncio.sleep(3600)
        await browser.close()

asyncio.run(main())
