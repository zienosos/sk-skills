import asyncio
from playwright.async_api import async_playwright

chrome_path = r"C:\Users\wangzengzeng\AppData\Local\Google\Chrome\Application\chrome.exe"

async def main():
    async with async_playwright() as p:
        print("Launching Chrome...")
        browser = await p.chromium.launch(
            headless=False,
            executable_path=chrome_path
        )
        
        page = await browser.new_page()
        await page.goto('https://bizcenter-h5-cms.61info.cn/#/')
        await page.wait_for_load_state('networkidle')
        
        print("Chrome is now open! Please SCAN the QR code now.")
        print(f"Page URL: {page.url}")
        
        # Wait indefinitely - user will tell me when done
        print("Waiting up to 5 minutes for you to scan...")
        print("When you see 'Login Success', tell me and I'll continue!")
        
        # Wait for up to 5 minutes
        await page.wait_for_timeout(300)
        
        await page.screenshot(path='after_scan.png')
        print("Screenshot saved")
        
        await browser.close()
        print("Done")

asyncio.run(main())
