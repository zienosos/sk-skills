import asyncio
from playwright.async_api import async_playwright

chrome_path = r"C:\Users\wangzengzeng\AppData\Local\Google\Chrome\Application\chrome.exe"

async def main():
    async with async_playwright() as p:
        print("Launching Chrome...")
        browser = await p.chromium.launch(
            headless=False,  # Visible mode
            executable_path=chrome_path
        )
        
        print("Creating page...")
        page = await browser.new_page()
        
        print("Navigating to URL...")
        await page.goto('https://bizcenter-h5-cms.61info.cn/#/')
        
        print("Waiting for page to load...")
        await page.wait_for_load_state('networkidle')
        await page.wait_for_timeout(5000)
        
        print(f"Page URL: {page.url}")
        print(f"Page title: {await page.title()}")
        
        await page.screenshot(path='chrome_visible.png')
        print("Screenshot saved")
        
        print("Browser is now open! You should see it.")
        
        # Keep browser open
        await browser.close()

asyncio.run(main())
