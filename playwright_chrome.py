import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        # Use playwright's bundled chromium
        print("Launching Chromium...")
        browser = await p.chromium.launch(
            headless=False,
            args=['--disable-blink-features=AutomationControlled']
        )
        page = await browser.new_page()
        
        await page.goto('https://bizcenter-h5-cms.61info.cn/#/')
        await page.wait_for_load_state('networkidle')
        
        print(f"URL: {page.url}")
        print("Browser is open!")
        await page.screenshot(path='pw_chrome.png')
        print("Screenshot saved")
        
        # Wait for user to login
        await page.wait_for_timeout(180)
        
        print(f"Final URL: {page.url}")
        await page.screenshot(path='pw_final.png')
        print("Final screenshot saved")
        
        await browser.close()

asyncio.run(main())
