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
        
        # Navigate keyboard to user query
        await page.click('body')
        await page.keyboard.press('Tab')
        await page.keyboard.press('ArrowDown')
        await page.keyboard.press('Enter')
        await asyncio.sleep(2)
        await page.keyboard.press('ArrowDown')
        await page.keyboard.press('ArrowDown')
        await page.keyboard.press('Enter')
        await asyncio.sleep(5)
        await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/complete_s1.png")
        
        print("=== Step 2: Find the search form ===")
        # Check dropdown options
        dropdowns = await page.query_selector_all('.el-select, [class*="select"]')
        print(f"Found {len(dropdowns)} dropdown elements")
        
        # Click the dropdown to see options
        await page.evaluate("""
            () => {
                const selects = document.querySelectorAll('.el-input__wrapper, .el-select__wrapper');
                for (let s of selects) {
                    if (s.textContent.includes('平台用户ID') || s.textContent.includes('手机')) {
                        s.click();
                        return;
                    }
                }
                // Try clicking the visible select
                const allSelects = document.querySelectorAll('[class*="select"]');
                for (let sel of allSelects) {
                    const style = window.getComputedStyle(sel);
                    if (style.display !== 'none') {
                        sel.click();
                        return;
                    }
                }
            }
        """)
        await asyncio.sleep(2)
        await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/complete_s2.png")
        
        print("=== Step 3: Type phone number and search ===")
        # Type phone number
        await page.keyboard.type('52931866', delay=100)
        await asyncio.sleep(1)
        
        # Press Enter to search
        await page.keyboard.press('Enter')
        await asyncio.sleep(3)
        await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/complete_s3.png")
        
        # Get page content to find user ID
        page_text = await page.locator('body').text_content()
        print(f"Page content: {page_text[:3000]}")
        
        print("=== Done ===")

asyncio.run(main())
