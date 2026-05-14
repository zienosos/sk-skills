import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        print("Starting automation...")
        
        browser = await p.chromium.launch(
            headless=False,
            args=['--disable-blink-features=AutomationControlled']
        )
        page = await browser.new_page()
        
        # Step 1: Go to the login page
        await page.goto('https://bizcenter-h5-cms.61info.cn/#/')
        print("Step 1: Opened login page")
        
        print("PLEASE SCAN QR CODE AND LOGIN!")
        print("Waiting for login...")
        
        # Wait for login - up to 5 minutes
        login_detected = False
        for i in range(60):
            await asyncio.sleep(5)
            current_url = page.url
            print(f"Checking... URL: {current_url}")
            if "login" not in current_url.lower() and "login.61info" not in current_url:
                print(f"Login detected! URL: {current_url}")
                login_detected = True
                break
        
        if not login_detected:
            print("Login timeout - please login manually")
            await asyncio.sleep(3600)
        
        # Step 2: Click 平台中心
        print("Step 2: Clicking 平台中心...")
        await asyncio.sleep(2)
        try:
            # Find and click 平台中心
            platform = page.locator("text=平台中心").first
            await platform.click()
            print("Clicked on 平台中心")
        except Exception as e:
            print(f"Error: {e}")
        
        await asyncio.sleep(3)
        await page.screenshot(path='after_platform.png')
        print(f"URL after platform: {page.url}")
        
        # Step 3: Navigate to 用户查询
        print("Step 3: Navigating to 用户查询...")
        await page.goto('https://bizcenter-h5-cms.61info.cn/#/userManagement/userQuery')
        await asyncio.sleep(3)
        await page.screenshot(path='user_query.png')
        print(f"URL: {page.url}")
        
        print("Automation complete! Browser will stay open.")
        print("You can now interact with the page manually.")
        
        # Keep browser open
        await asyncio.sleep(3600)
        await browser.close()

asyncio.run(main())
