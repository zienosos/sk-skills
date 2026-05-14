import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        print("Starting browser - please SCAN QR and LOGIN!")
        browser = await p.chromium.launch(
            headless=False,
            args=['--disable-blink-features=AutomationControlled']
        )
        page = await browser.new_page()
        
        await page.goto('https://bizcenter-h5-cms.61info.cn/#/')
        print("Please login NOW!")
        
        # Wait for login - check for user name
        login_detected = False
        for i in range(60):
            await asyncio.sleep(5)
            try:
                # Check if logged in by looking for user name
                page_content = await page.content()
                if "王" in page_content or "登录成功" in page_content or "选择进入系统" in page_content:
                    print(f"Login detected at iteration {i}!")
                    login_detected = True
                    break
                # Also check URL
                if "login" not in page.url.lower():
                    print(f"URL changed, login detected!")
                    login_detected = True
                    break
            except:
                pass
            print(f"Waiting... iteration {i}")
        
        if login_detected:
            print(f"Logged in! URL: {page.url}")
            await page.screenshot(path='logged_in.png')
            
            # Click on 平台中心
            print("Looking for 平台中心...")
            await asyncio.sleep(2)
            
            try:
                # Try to find and click 平台中心
                buttons = await page.locator("text=平台中心").all()
                print(f"Found {len(buttons)} elements")
                for btn in buttons:
                    try:
                        text = await btn.text_content()
                        print(f"Button text: {text}")
                    except:
                        pass
                
                # Click the one that looks like a system option
                platform = page.locator("text=平台中心").first
                await platform.click()
                print("Clicked on 平台中心")
                
                await asyncio.sleep(5)
                print(f"URL after click: {page.url}")
                await page.screenshot(path='after_platform.png')
            except Exception as e:
                print(f"Error clicking: {e}")
        else:
            print("Login not detected within timeout")
        
        print("Done! Keeping browser open...")
        await asyncio.sleep(3600)

asyncio.run(main())
