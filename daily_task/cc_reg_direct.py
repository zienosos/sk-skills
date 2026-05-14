import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[0]
        
        # Page is already on 用户查询 - just wait a bit
        await asyncio.sleep(3)
        
        print("1. Click 手机号 dropdown...")
        await page.locator(".el-select").first.click()
        await asyncio.sleep(2)
        
        print("2. Select 手机号 from dropdown...")
        await page.locator(".el-select-dropdown__item:has-text('手机号')").click()
        await asyncio.sleep(2)
        
        print("3. Type phone 52931866...")
        await page.locator("input").nth(1).fill("52931866")
        await asyncio.sleep(2)
        
        print("4. Click 查询...")
        await page.locator("button:has-text('查询')").click()
        await asyncio.sleep(5)
        
        print("5. Check result...")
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
