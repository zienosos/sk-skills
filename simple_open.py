import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(
            headless=False,
            executable_path=r'C:\Users\wangzengzeng\AppData\Local\Google\Chrome\Application\chrome.exe'
        )
        page = await browser.new_page()
        
        print("Going to URL...")
        await page.goto('https://bizcenter-h5-cms.61info.cn/#/', timeout=0)
        
        print("Browser should be open now!")
        print("Scan the QR code!")
        
        # Wait forever
        await asyncio.sleep(3600)

asyncio.run(main())
