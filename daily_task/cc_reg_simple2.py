import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[0]
        
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/userManagement/userQuery", timeout=60000)
        await asyncio.sleep(12)
        
        # Click sidebar 用户管理 (the span with class sub-menu-name)
        print("1. Click sidebar 用户管理...")
        await page.locator(".sub-menu-name:has-text('用户管理')").click()
        await asyncio.sleep(3)
        
        # Click sidebar 用户查询 
        print("2. Click sidebar 用户查询...")
        await page.locator(".sub-menu-name:has-text('用户查询')").click()
        await asyncio.sleep(6)
        
        # Now we should be on the form page
        # Click 手机号 dropdown
        print("3. Click 手机号 dropdown...")
        await page.locator(".el-select").first.click()
        await asyncio.sleep(2)
        
        # Select 手机号 from dropdown
        print("4. Select 手机号...")
        await page.locator("li.el-select-dropdown__item:has-text('手机号')").click()
        await asyncio.sleep(2)
        
        # Type phone number in the input that appears
        print("5. Type phone 52931866...")
        await page.locator("input").nth(1).fill("52931866")
        await asyncio.sleep(1)
        
        # Click 查询 button
        print("6. Click 查询...")
        await page.locator("button:has-text('查询')").click()
        await asyncio.sleep(6)
        
        # Get result
        text = await page.inner_text('body')
        if "3026799009" in text:
            print("*** SUCCESS: 3026799009 ***")
        else:
            import re
            m = re.search(r'平台用户id[:\s]*(\d+)', text)
            if m:
                print(f"*** SUCCESS: {m.group(1)} ***")
        
        print("=== DONE ===")

asyncio.run(main())
