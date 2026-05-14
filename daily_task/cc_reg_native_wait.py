import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        print(f"Page URL: {page.url}")
        
        # Navigate to userManagement/userQuery
        print("Navigating to user query page...")
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/userManagement/userQuery", timeout=60000)
        
        # Wait for Vue to load - wait for a known element
        print("Waiting for page to load...")
        try:
            await page.wait_for_selector('.sub-menu-name', timeout=20000)
            print("Page loaded!")
        except:
            print("Timeout waiting for page load")
        
        await asyncio.sleep(5)
        
        # Now try to click using Playwright's native click
        print("1. Click 用户管理...")
        try:
            await page.locator('.sub-menu-name', has_text='用户管理').click(timeout=5000)
        except Exception as e:
            print(f"Click error: {e}")
        
        await asyncio.sleep(3)
        
        print("2. Click 用户查询...")
        try:
            await page.locator('.sub-menu-name', has_text='用户查询').click(timeout=5000)
        except Exception as e:
            print(f"Click error: {e}")
        
        await asyncio.sleep(6)
        
        print("3. Click 手机号 dropdown...")
        try:
            await page.locator('.el-select').first.click(timeout=5000)
        except Exception as e:
            print(f"Click error: {e}")
        
        await asyncio.sleep(2)
        
        print("4. Select 手机号...")
        try:
            await page.locator('.el-select-dropdown__item', has_text='手机号').click(timeout=5000)
        except Exception as e:
            print(f"Click error: {e}")
        
        await asyncio.sleep(2)
        
        print("5. Fill phone 52931866...")
        try:
            await page.locator('input').nth(2).fill("52931866", timeout=5000)
        except Exception as e:
            print(f"Fill error: {e}")
        
        await asyncio.sleep(1)
        
        print("6. Click 查询...")
        try:
            await page.locator('button', has_text='查询').click(timeout=5000)
        except Exception as e:
            print(f"Click error: {e}")
        
        await asyncio.sleep(6)
        
        # Get result
        text = await page.inner_text('body')
        import re
        match = re.search(r'平台用户id[:\s]*(\d{10})', text)
        user_id = match.group(1) if match else None
        print(f"User ID: {user_id}")
        
        print("=== DONE ===")

asyncio.run(main())
