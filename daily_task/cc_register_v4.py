import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[0]
        await page.bring_to_front()
        
        print("=== Step 1: Navigate to user query ===")
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/userManagement/userQuery", timeout=60000)
        await asyncio.sleep(10)
        await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/v4_s1.png")
        
        print("=== Step 2: Click 用户管理 via keyboard ===")
        # Focus on the page first
        await page.click('body')
        await asyncio.sleep(0.5)
        
        # Press Tab to focus on sidebar, then navigate
        await page.keyboard.press('Tab')
        await asyncio.sleep(0.5)
        
        # Press ArrowDown to navigate to 用户管理
        await page.keyboard.press('ArrowDown')
        await asyncio.sleep(0.5)
        
        # If 用户管理 is focused, press Enter to expand
        await page.keyboard.press('Enter')
        await asyncio.sleep(2)
        await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/v4_s2.png")
        
        print("=== Step 3: Navigate to 用户查询 ===")
        # Press ArrowDown to go to 用户查询
        await page.keyboard.press('ArrowDown')
        await asyncio.sleep(0.5)
        await page.keyboard.press('ArrowDown')  # Go to sub-item
        await asyncio.sleep(0.5)
        await page.keyboard.press('Enter')
        await asyncio.sleep(5)
        await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/v4_s3.png")
        
        # Check inputs
        inputs = await page.query_selector_all('input')
        print(f"Total inputs after navigation: {len(inputs)}")
        
        print("=== Done ===")

asyncio.run(main())
