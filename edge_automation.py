import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0] if browser.contexts[0].pages else await browser.contexts[0].new_page()
        
        # If not at login page, go to it
        if "login" not in page.url:
            await page.goto('https://bizcenter-h5-cms.61info.cn/#/')
        
        print(f"Current URL: {page.url}")
        print("PLEASE SCAN QR CODE AND LOGIN!")
        print("I will check for login success...")
        
        # Wait for login - check every 5 seconds for up to 5 minutes
        for i in range(60):
            await asyncio.sleep(5)
            try:
                url = page.url
                print(f"Checking... URL: {url}")
                if "login" not in url.lower():
                    print("LOGIN DETECTED!")
                    await page.screenshot(path='logged_in.png')
                    break
            except:
                break
        
        print("Keeping browser open for further automation...")
        # Keep running
        await asyncio.sleep(3600)
        await browser.close()

asyncio.run(main())
