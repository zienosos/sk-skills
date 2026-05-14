import asyncio
from playwright.async_api import async_playwright
import os

chrome_path = r"C:\Users\wangzengzeng\AppData\Local\Google\Chrome\Application\chrome.exe"
user_data_dir = r"C:\Users\wangzengzeng\AppData\Local\Google\Chrome\User Data"

async def main():
    async with async_playwright() as p:
        print("Launching browser with fresh context...")
        browser = await p.chromium.launch(
            headless=False,
            executable_path=chrome_path,
            args=[
                '--no-first-run',
                '--no-default-browser-check', 
                '--disable-extensions',
                '--disable-popup-blocking',
                '--disable-translate',
                '--new-window'
            ]
        )
        
        print("Creating new context (like a fresh profile)...")
        context = await browser.new_context(
            accept_downloads=True,
            viewport={'width': 1280, 'height': 720}
        )
        
        page = await context.new_page()
        
        print("Going to URL...")
        await page.goto('https://bizcenter-h5-cms.61info.cn/#/', timeout=30000)
        
        print(f"Current URL: {page.url}")
        print(f"Page title: {await page.title()}")
        
        # Wait for user to scan QR
        print("Please scan the QR code NOW. Waiting up to 3 minutes...")
        await page.wait_for_timeout(180)  # 3 minutes
        
        print(f"Final URL: {page.url}")
        await page.screenshot(path='after_login_attempt.png')
        print("Screenshot saved")
        
        await browser.close()

asyncio.run(main())
