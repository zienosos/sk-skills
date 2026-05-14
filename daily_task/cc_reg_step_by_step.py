import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        await asyncio.sleep(3)
        
        # Step 1: Click the +86 dropdown to open it
        print("1. Open dropdown...")
        await page.evaluate("""
            () => {
                const items = document.querySelectorAll('.el-select-dropdown__item, li');
                for (let item of items) {
                    if (item.textContent.trim() === '+86') {
                        item.click();
                        return;
                    }
                }
            }
        """)
        await asyncio.sleep(2)
        
        # Step 2: Click +852 from the dropdown list
        print("2. Select +852...")
        await page.evaluate("""
            () => {
                const items = document.querySelectorAll('.el-select-dropdown__item, li');
                for (let item of items) {
                    if (item.textContent.includes('852')) {
                        item.click();
                        return;
                    }
                }
            }
        """)
        await asyncio.sleep(2)
        
        # Step 3: Verify the phone input and fill
        print("3. Fill phone...")
        result = await page.evaluate("""
            () => {
                const inputs = document.querySelectorAll('input');
                let phoneInput = null;
                for (let inp of inputs) {
                    if (!inp.readOnly && !inp.disabled) {
                        phoneInput = inp;
                        break;
                    }
                }
                if (phoneInput) {
                    phoneInput.value = '94198222';
                    phoneInput.dispatchEvent(new Event('input', { bubbles: true }));
                    return 'filled';
                }
                return 'not found';
            }
        """)
        print(f"Fill result: {result}")
        await asyncio.sleep(1)
        
        # Step 4: Click submit
        print("4. Submit...")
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
        
        # Check result
        text = await page.inner_text('body')
        print(f"Contains '成功': {'成功' in text}")
        print(f"Contains '领取': {'领取' in text}")
        print(f"Contains '已领取': {'已领取' in text}")
        
        print("=== DONE ===")

asyncio.run(main())
