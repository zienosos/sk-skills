import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        
        # Open new tab for registration
        print("1. Opening registration page...")
        page = await context.new_page()
        reg_url = "https://market-h5.61info.cn/maliang/popularize-46338.html?business_Type=invite&courseBelong=WANDOU&courseSubjectType=1&page_source=shoutui&popularizeId=46338&invite_userID=3026799009"
        await page.goto(reg_url, timeout=60000)
        await asyncio.sleep(8)
        
        print("2. Clicking 0元领取 button...")
        # Click the main CTA button
        await page.evaluate("""
            () => {
                const buttons = document.querySelectorAll('button');
                for (let btn of buttons) {
                    if (btn.textContent.includes('0元') && btn.textContent.includes('领取')) {
                        btn.click();
                        return;
                    }
                }
            }
        """)
        await asyncio.sleep(3)
        
        print("3. Selecting +852 region...")
        # Click region dropdown and select +852
        await page.evaluate("""
            () => {
                // Find the dropdown trigger and click it
                const inputs = document.querySelectorAll('input');
                for (let inp of inputs) {
                    if (inp.placeholder && inp.placeholder.includes('区号')) {
                        inp.click();
                        return;
                    }
                }
            }
        """)
        await asyncio.sleep(2)
        
        # Select +852
        await page.evaluate("""
            () => {
                const items = document.querySelectorAll('.el-select-dropdown__item, li');
                for (let item of items) {
                    if (item.textContent.includes('852') || item.textContent.includes('+852')) {
                        item.click();
                        return;
                    }
                }
            }
        """)
        await asyncio.sleep(2)
        
        print("4. Entering phone number 94198222...")
        # Fill phone number
        await page.evaluate("""
            () => {
                const inputs = document.querySelectorAll('input');
                for (let inp of inputs) {
                    if (!inp.readOnly && !inp.disabled && inp.placeholder !== '区号') {
                        inp.value = '94198222';
                        inp.dispatchEvent(new Event('input', { bubbles: true }));
                        inp.dispatchEvent(new Event('change', { bubbles: true }));
                        return;
                    }
                }
            }
        """)
        await asyncio.sleep(2)
        
        print("5. Submitting...")
        await page.evaluate("""
            () => {
                const buttons = document.querySelectorAll('button');
                for (let btn of buttons) {
                    if (btn.textContent.includes('0元') && btn.textContent.includes('免费')) {
                        btn.click();
                        return;
                    }
                }
            }
        """)
        await asyncio.sleep(5)
        
        text = await page.inner_text('body')
        print(f"Page contains '成功': {'成功' in text}")
        print(f"Page contains '领取': {'领取' in text}")
        
        print("=== REGISTRATION COMPLETE ===")

asyncio.run(main())
