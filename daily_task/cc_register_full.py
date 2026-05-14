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
        await page.wait_for_load_state("networkidle")
        await asyncio.sleep(5)
        await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/step1.png")
        
        print("=== Step 2: Click user management menu ===")
        await page.evaluate("""
            () => {
                const items = document.querySelectorAll('.sub-menu-name');
                for (let item of items) {
                    if (item.textContent.includes('用户管理')) {
                        item.click();
                        break;
                    }
                }
            }
        """)
        await asyncio.sleep(2)
        
        print("=== Step 3: Click user query ===")
        await page.evaluate("""
            () => {
                const items = document.querySelectorAll('.sub-menu-name');
                for (let item of items) {
                    if (item.textContent.includes('用户查询')) {
                        item.click();
                        break;
                    }
                }
            }
        """)
        await asyncio.sleep(5)
        await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/step2.png")
        
        print("=== Step 4: Fill phone number using JS ===")
        # Use JavaScript to set the value
        await page.evaluate("""
            () => {
                const inputs = document.querySelectorAll('input');
                for (let inp of inputs) {
                    // Check if it's the phone input (placeholder or type)
                    const placeholder = inp.getAttribute('placeholder') || '';
                    if (placeholder.includes('手机') || placeholder.includes('phone')) {
                        inp.value = '52931866';
                        inp.dispatchEvent(new Event('input', { bubbles: true }));
                        inp.dispatchEvent(new Event('change', { bubbles: true }));
                        break;
                    }
                }
                // Also try first input if no phone input found
                if (inputs.length > 0) {
                    inputs[0].value = '52931866';
                    inputs[0].dispatchEvent(new Event('input', { bubbles: true }));
                }
            }
        """)
        await asyncio.sleep(2)
        await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/step3.png")
        
        print("=== Step 5: Click search button ===")
        await page.evaluate("""
            () => {
                const buttons = document.querySelectorAll('button');
                for (let btn of buttons) {
                    const text = btn.textContent || '';
                    if (text.includes('查询') || text.includes('搜索')) {
                        btn.click();
                        break;
                    }
                }
            }
        """)
        await asyncio.sleep(3)
        await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/step4.png")
        
        print("=== Step 6: Get platform user ID ===")
        page_text = await page.locator('body').text_content()
        print(f"Page text preview: {page_text[:2000]}")

asyncio.run(main())
