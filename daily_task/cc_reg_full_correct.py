import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        await asyncio.sleep(3)
        
        # First check current state
        print(f"Current URL: {page.url}")
        
        # Click the area code dropdown (should show +86 currently)
        print("1. Click +86 dropdown...")
        await page.evaluate("""
            () => {
                // Find the span with +86 and click its parent
                const spans = document.querySelectorAll('span');
                for (let span of spans) {
                    if (span.textContent.trim() === '+86') {
                        span.click();
                        return;
                    }
                }
            }
        """)
        await asyncio.sleep(2)
        
        # Now find and click +852 in the dropdown
        print("2. Click +852...")
        await page.evaluate("""
            () => {
                const items = document.querySelectorAll('.el-select-dropdown__item');
                for (let item of items) {
                    if (item.textContent.includes('852')) {
                        item.click();
                        return;
                    }
                }
            }
        """)
        await asyncio.sleep(2)
        
        # Verify the area code changed
        area_code = await page.evaluate("""
            () => {
                const spans = document.querySelectorAll('span');
                for (let span of spans) {
                    if (span.textContent.trim() === '+852') {
                        return 'correct';
                    }
                }
                return 'still +86 or other';
            }
        """)
        print(f"Area code status: {area_code}")
        
        # Fill phone number
        print("3. Fill phone 94198222...")
        await page.evaluate("""
            () => {
                const inputs = document.querySelectorAll('input');
                for (let inp of inputs) {
                    if (!inp.readOnly && !inp.disabled && inp.placeholder && inp.placeholder.includes('填写')) {
                        inp.value = '94198222';
                        inp.dispatchEvent(new Event('input', { bubbles: true }));
                        return;
                    }
                }
            }
        """)
        await asyncio.sleep(1)
        
        # Click the main submit button
        print("4. Click submit...")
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
        print(f"Success: {'成功' in text or '已领取' in text or '恭喜' in text}")
        
        print("=== DONE ===")

asyncio.run(main())
