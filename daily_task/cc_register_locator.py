import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        print("Connecting to Edge CDP...")
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[0] if context.pages else await context.new_page()
        
        print("Navigating...")
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/userManagement/userQuery", timeout=60000)
        await asyncio.sleep(15)
        
        print(f"URL: {page.url}")
        
        # Try using locator to find elements
        print("Trying locator for 用户管理...")
        
        try:
            # Try to find by text content
            user_mgmt = page.get_by_text("用户管理", exact=True).first
            if await user_mgmt.is_visible():
                print(f"Found 用户管理, clicking...")
                await user_mgmt.click()
            else:
                print("用户管理 not visible")
        except Exception as e:
            print(f"Locator error: {e}")
        
        await asyncio.sleep(3)
        
        try:
            user_query = page.get_by_text("用户查询", exact=True).first
            if await user_query.is_visible():
                print(f"Found 用户查询, clicking...")
                await user_query.click()
            else:
                print("用户查询 not visible")
        except Exception as e:
            print(f"Locator error: {e}")
        
        await asyncio.sleep(6)
        
        # Try to fill phone
        print("Trying to fill phone...")
        try:
            phone_input = page.locator('input').first
            if await phone_input.is_visible():
                await phone_input.fill("52931866")
                print("Phone filled!")
        except Exception as e:
            print(f"Phone input error: {e}")
        
        await asyncio.sleep(2)
        
        # Click search
        print("Clicking search...")
        try:
            search_btn = page.get_by_text("查询", exact=True).first
            if await search_btn.is_visible():
                await search_btn.click()
                print("Search clicked!")
        except Exception as e:
            print(f"Search button error: {e}")
        
        await asyncio.sleep(6)
        
        # Get result
        text = await page.inner_text('body')
        print(f"Page text contains 3026799009: {'3026799009' in text}")
        
        import re
        m = re.search(r'平台用户id[:\s]*(\d+)', text)
        if m:
            print(f"*** SUCCESS! User ID: {m.group(1)} ***")
        else:
            await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/result.png")
            print("Screenshot saved")
        
        print("=== COMPLETE ===")

asyncio.run(main())
