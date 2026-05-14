import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[0]
        
        await asyncio.sleep(3)
        
        print("1. Click 手机号 dropdown...")
        await page.locator(".el-select").first.click()
        await asyncio.sleep(2)
        
        print("2. Click 手机号 option via JS...")
        # Use JS to click the option since it's not visible to Playwright
        await page.evaluate("""
            () => {
                const items = document.querySelectorAll('.el-select-dropdown__item');
                for (let item of items) {
                    if (item.textContent.includes('手机号')) {
                        item.click();
                        return;
                    }
                }
            }
        """)
        await asyncio.sleep(2)
        
        print("3. Type phone...")
        await page.locator("input").nth(1).fill("52931866")
        await asyncio.sleep(2)
        
        print("4. Click 查询...")
        await page.locator("button:has-text('查询')").click()
        await asyncio.sleep(5)
        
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
