import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        print("Starting browser - PLEASE SCAN QR CODE NOW!")
        browser = await p.chromium.launch(
            headless=False,
            args=['--disable-blink-features=AutomationControlled']
        )
        page = await browser.new_page()
        
        await page.goto('https://bizcenter-h5-cms.61info.cn/#/')
        print("Please SCAN the QR code and LOGIN!")
        print("Waiting for login...")
        
        # Wait for login to complete - check URL change
        login_success = False
        for i in range(60):  # 60 * 5 = 300 seconds
            await asyncio.sleep(5)
            current_url = page.url
            print(f"Checking... URL: {current_url}")
            if "login" not in current_url.lower():
                print("LOGIN DETECTED!")
                login_success = True
                break
        
        if login_success:
            await page.screenshot(path='after_login.png')
            print(f"Logged in! URL: {page.url}")
            
            # Now click on 平台中心
            print("Looking for 平台中心 button...")
            await asyncio.sleep(2)
            
            # Find all buttons/links
            try:
                # Try clicking by text
                platform_link = page.locator("text=平台中心")
                if await platform_link.count() > 0:
                    await platform_link.first.click()
                    print("Clicked 平台中心")
                    await asyncio.sleep(3)
                    await page.screenshot(path='platform_center.png')
                    print(f"URL: {page.url}")
            except Exception as e:
                print(f"Error: {e}")
        
        print("Keeping browser open. Press Ctrl+C to exit when done.")
        await asyncio.sleep(3600)

asyncio.run(main())
