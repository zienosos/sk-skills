import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        await asyncio.sleep(3)
        
        # Click the area code dropdown first
        print("1. Click area code dropdown...")
        result = await page.evaluate("""
            () => {
                // Find the dropdown that shows +86 or area code
                const all = document.querySelectorAll('*');
                for (let el of all) {
                    if (el.textContent && el.textContent.trim() === '+86') {
                        el.click();
                        return 'clicked +86';
                    }
                }
                return 'not found';
            }
        """)
        print(f"Result: {result}")
        await asyncio.sleep(2)
        
        # Select +852 from dropdown
        print("2. Select +852...")
        await page.evaluate("""
            () => {
                const items = document.querySelectorAll('.el-select-dropdown__item, li');
                for (let item of items) {
                    if (item.textContent.includes('852') || item.textContent.includes('香港')) {
                        item.click();
                        return;
                    }
                }
            }
        """)
        await asyncio.sleep(2)
        
        # Clear and fill phone number
        print("3. Fill phone 94198222...")
        await page.evaluate("""
            () => {
                const inputs = document.querySelectorAll('input');
                for (let inp of inputs) {
                    if (inp.value.length > 0 && inp.value.length < 20) {
                        inp.value = '94198222';
                        inp.dispatchEvent(new Event('input', { bubbles: true }));
                        return;
                    }
                }
            }
        """)
        await asyncio.sleep(2)
        
        # Click submit
        print("4. Click submit button...")
        await page.evaluate("""
            () => {
                const btns = document.querySelectorAll('button');
                for (let btn of btns) {
                    if (btn.textContent.includes('0元') && btn.textContent.includes('免费')) {
                        btn.click();
                        return;
                    }
                }
            }
        """)
        await asyncio.sleep(5)
        
        await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/reg_result.png")
        print("=== DONE ===")

asyncio.run(main())
