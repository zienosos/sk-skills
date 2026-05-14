import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        
        # Close all existing pages
        for page in context.pages:
            await page.close()
        
        # Create a new page
        page = await context.new_page()
        
        # Navigate to the login page first
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/login")
        await page.wait_for_load_state("networkidle")
        await asyncio.sleep(3)
        await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/register_step16.png")
        print("Navigated to login page")

asyncio.run(main())
