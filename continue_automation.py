import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        print("Launching Chromium...")
        browser = await p.chromium.launch(
            headless=False,
            args=['--disable-blink-features=AutomationControlled']
        )
        page = await browser.new_page()
        
        await page.goto('https://bizcenter-h5-cms.61info.cn/#/')
        await page.wait_for_load_state('networkidle')
        
        print(f"URL: {page.url}")
        
        # Wait for user to login
        await page.wait_for_timeout(180)
        
        print(f"After login URL: {page.url}")
        await page.screenshot(path='step1.png')
        
        # Click on 平台中心
        print("Looking for 平台中心...")
        page.wait_for_timeout(2000)
        
        # Find and click 平台中心
        try:
            # Try to find by text
            elements = await page.get_by_text("平台中心").all()
            print(f"Found {len(elements)} elements with '平台中心'")
            if elements:
                await elements[0].click()
                print("Clicked on 平台中心")
        except Exception as e:
            print(f"Error finding platform: {e}")
        
        await page.wait_for_timeout(3000)
        print(f"URL after click: {page.url}")
        await page.screenshot(path='step2.png')
        
        await browser.close()
        print("Done!")

asyncio.run(main())
