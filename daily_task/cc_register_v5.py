import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[0]
        await page.bring_to_front()
        
        # Navigate to URL
        print("=== Step 1: Navigate to user query ===")
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/userManagement/userQuery", timeout=60000)
        await asyncio.sleep(8)
        
        # Click 用户管理 first to expand it (KEY STEP!)
        print("=== Step 2: Click 用户管理 to expand ===")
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
        await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/v5_s1.png")
        
        # Now click 用户查询 (this is the KEY - menu must be expanded first!)
        print("=== Step 3: Click 用户查询 ===")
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
        await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/v5_s2.png")
        
        # Now fill phone number and search
        print("=== Step 4: Fill phone and search ===")
        await page.evaluate("""
            () => {
                // Find all inputs
                const inputs = document.querySelectorAll('input');
                for (let inp of inputs) {
                    const ph = inp.getAttribute('placeholder') || '';
                    const type = inp.getAttribute('type') || '';
                    // Find text input in the form
                    if (type !== 'hidden' && (ph.includes('手机') || ph.includes('ID') || ph.includes('id'))) {
                        inp.value = '52931866';
                        inp.dispatchEvent(new Event('input', {bubbles: true}));
                        inp.dispatchEvent(new Event('change', {bubbles: true}));
                        return;
                    }
                }
            }
        """)
        await asyncio.sleep(2)
        
        # Click search button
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
        await asyncio.sleep(3)
        await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/v5_s3.png")
        
        # Get the user ID from results
        print("=== Step 5: Get user ID ===")
        page_text = await page.locator('body').text_content()
        print(f"Results: {page_text[:2000]}")
        
        print("=== Done ===")

asyncio.run(main())
