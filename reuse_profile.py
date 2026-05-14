import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        print("Launching with your profile - if Chrome is already open with login, this might fail...")
        
        # First try to connect via CDP to see if there's a debuggable Chrome
        try:
            browser = await p.chromium.connect_over_cdp('http://localhost:9222')
            print("Connected to existing Chrome!")
            page = browser.contexts[0].pages[0]
            print(f"URL: {page.url}")
            await browser.close()
        except Exception as e:
            print(f"Could not connect: {e}")
            print("Trying to launch new browser...")
            
            # Launch new browser - this will open a login window
            browser = await p.chromium.launch(
                headless=False,
                args=['--disable-blink-features=AutomationControlled']
            )
            page = await browser.new_page()
            await page.goto('https://bizcenter-h5-cms.61info.cn/#/')
            
            print(f"Browser opened! URL: {page.url}")
            print("PLEASE SCAN QR CODE AND LOGIN!")
            print("This browser WILL stay open!")
            
            # Wait forever
            await asyncio.sleep(3600)

asyncio.run(main())
