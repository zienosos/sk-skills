import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        # Launch Chromium (not Edge) - more reliable
        print("Launching browser...")
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        page = await context.new_page()
        
        # Step 1: Go to user query
        print("Step 1: Navigating to user query...")
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/userManagement/userQuery")
        await page.wait_for_load_state("networkidle")
        await asyncio.sleep(5)
        
        # Click 用户管理 to expand
        print("Step 2: Clicking 用户管理...")
        await page.evaluate("""
            () => {
                const items = document.querySelectorAll('.sub-menu-name');
                for (let item of items) {
                    if (item.textContent.includes('用户管理')) {
                        item.click();
                        return;
                    }
                }
            }
        """)
        await asyncio.sleep(2)
        
        # Click 用户查询
        print("Step 3: Clicking 用户查询...")
        await page.evaluate("""
            () => {
                const items = document.querySelectorAll('.sub-menu-name');
                for (let item of items) {
                    if (item.textContent.includes('用户查询') && !item.textContent.includes('用户管理')) {
                        item.click();
                        return;
                    }
                }
            }
        """)
        await asyncio.sleep(5)
        
        # Wait for form to appear
        print("Step 4: Waiting for form...")
        await page.wait_for_selector('input', timeout=15000)
        await asyncio.sleep(2)
        
        # Fill phone number using locator
        print("Step 5: Filling phone number...")
        try:
            # Find the phone input (it's next to the phone dropdown)
            phone_input = page.locator('input').first
            await phone_input.fill("52931866")
        except:
            # Alternative: use keyboard
            await page.keyboard.press("Tab")
            await page.keyboard.press("Tab")
            await page.keyboard.type("52931866")
        
        await asyncio.sleep(1)
        
        # Click search button
        print("Step 6: Clicking search...")
        await page.evaluate("""
            () => {
                const buttons = document.querySelectorAll('button');
                for (let btn of buttons) {
                    if (btn.textContent.includes('查询')) {
                        btn.click();
                        return;
                    }
                }
            }
        """)
        await asyncio.sleep(5)
        
        # Get user ID from results
        print("Step 7: Getting user ID...")
        page_text = await page.content()
        
        # Look for 平台用户id in the page
        import re
        match = re.search(r'平台用户id[^\d]*(\d+)', page_text)
        if match:
            user_id = match.group(1)
            print(f"Found user ID: {user_id}")
        else:
            print("User ID not found, taking screenshot...")
            await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/result.png")
            print("Screenshot saved")
        
        print("=== Phase 1 Complete ===")
        await browser.close()

asyncio.run(main())
