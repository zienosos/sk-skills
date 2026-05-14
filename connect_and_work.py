import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        print("Launching Chrome with debug port...")
        # Use launch_persistent_context for user data dir
        context = await p.chromium.launch_persistent_context(
            headless=False,
            user_data_dir=r'C:\Users\wangzengzeng\AppData\Local\Google\Chrome\User Data',
            args=[
                '--remote-debugging-port=9222',
                '--no-first-run',
                '--no-default-browser-check'
            ]
        )
        print("Chrome launched!")
        
        page = context.pages[0] if context.pages else await context.new_page()
        await page.goto('https://bizcenter-h5-cms.61info.cn/#/')
        await page.wait_for_load_state('networkidle')
        
        print(f"URL: {page.url}")
        print("Browser is open! Scan QR code and login.")
        print("I'll wait for 3 minutes...")
        
        # Wait for user to scan and login
        await page.wait_for_timeout(180)
        
        print(f"Final URL: {page.url}")
        await page.screenshot(path='after_login.png')
        print("Screenshot saved!")
        
        await context.close()

asyncio.run(main())
