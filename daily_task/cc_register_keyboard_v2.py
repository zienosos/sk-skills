import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        print("Launching browser...")
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        page = await context.new_page()
        
        # Step 1: Navigate
        print("Step 1: Navigating to user query...")
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/userManagement/userQuery")
        await page.wait_for_load_state("networkidle")
        await asyncio.sleep(8)
        
        # Step 2: Use keyboard to navigate - Tab to focus on sidebar
        print("Step 2: Keyboard navigation...")
        await page.click('body')  # Focus on page
        await asyncio.sleep(0.5)
        
        # Press Tab to navigate to sidebar menu
        for _ in range(5):
            await page.keyboard.press('Tab')
            await asyncio.sleep(0.3)
        
        # Press ArrowDown to select 用户管理
        await page.keyboard.press('ArrowDown')
        await asyncio.sleep(0.3)
        await page.keyboard.press('Enter')  # Expand it
        await asyncio.sleep(2)
        
        # Press ArrowDown to go to 用户查询
        await page.keyboard.press('ArrowDown')
        await asyncio.sleep(0.3)
        await page.keyboard.press('ArrowDown')  # Move to sub-item
        await asyncio.sleep(0.3)
        await page.keyboard.press('Enter')  # Select
        await asyncio.sleep(6)
        
        # Step 3: Now we should be on the form page - fill the phone input
        print("Step 3: Filling phone number...")
        
        # Use Tab to navigate to the input field
        for _ in range(6):
            await page.keyboard.press('Tab')
            await asyncio.sleep(0.2)
        
        # Type the phone number
        await page.keyboard.type("52931866", delay=0.1)
        await asyncio.sleep(2)
        
        # Press Enter to search
        print("Step 4: Searching...")
        await page.keyboard.press('Enter')
        await asyncio.sleep(6)
        
        # Step 5: Get results
        print("Step 5: Getting results...")
        page_text = await page.content()
        
        import re
        match = re.search(r'平台用户id[^\d]*(\d+)', page_text)
        if match:
            user_id = match.group(1)
            print(f"*** SUCCESS! User ID: {user_id} ***")
        
        print("=== DONE ===")
        await asyncio.sleep(3)
        await browser.close()

asyncio.run(main())
