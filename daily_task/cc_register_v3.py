import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        print("Connecting to Edge CDP...")
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[0]
        
        print("Navigating...")
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/userManagement/userQuery", timeout=60000)
        await asyncio.sleep(15)
        
        print("Step 1: Click 用户管理...")
        try:
            await page.get_by_text("用户管理", exact=True).first.click()
            await asyncio.sleep(2)
        except Exception as e:
            print(f"Error: {e}")
        
        print("Step 2: Click 用户查询...")
        try:
            await page.get_by_text("用户查询", exact=True).first.click()
            await asyncio.sleep(6)
        except Exception as e:
            print(f"Error: {e}")
        
        print("Step 3: Select 手机号 dropdown...")
        try:
            # The dropdown should have "手机号" option
            dropdown = page.locator('.el-select').first
            await dropdown.click()
            await asyncio.sleep(1)
            
            # Select 手机号 from dropdown options
            await page.get_by_text("手机号", exact=False).first.click()
            await asyncio.sleep(1)
        except Exception as e:
            print(f"Dropdown error: {e}")
        
        print("Step 4: Type phone number...")
        try:
            # Find the input that's NOT the dropdown (should be the text input next to it)
            inputs = page.locator('input:not([type="hidden"]):not([readonly])')
            count = await inputs.count()
            print(f"Found {count} editable inputs")
            
            for i in range(count):
                inp = inputs.nth(i)
                placeholder = await inp.get_attribute('placeholder')
                inp_type = await inp.get_attribute('type')
                print(f"  Input {i}: type={inp_type}, placeholder={placeholder}")
            
            # Type in the first editable text input
            await inputs.first.fill("52931866")
            print("Phone filled!")
        except Exception as e:
            print(f"Phone input error: {e}")
        
        await asyncio.sleep(2)
        
        print("Step 5: Click 查询...")
        try:
            await page.get_by_text("查询", exact=True).first.click()
            print("Search clicked!")
        except Exception as e:
            print(f"Search error: {e}")
        
        await asyncio.sleep(6)
        
        print("Step 6: Get result...")
        text = await page.inner_text('body')
        print(f"Contains 3026799009: {'3026799009' in text}")
        
        import re
        m = re.search(r'平台用户id[:\s]*(\d+)', text)
        if m:
            print(f"*** SUCCESS! User ID: {m.group(1)} ***")
        else:
            print("Result not found")
        
        print("=== COMPLETE ===")

asyncio.run(main())
