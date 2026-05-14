import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        await asyncio.sleep(3)
        
        print("1. Click area code dropdown...")
        await page.evaluate("""
            () => {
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
        
        print("2. Use keyboard to select +852...")
        # Press key to navigate dropdown
        await page.keyboard.press("ArrowDown")
        await asyncio.sleep(0.3)
        await page.keyboard.press("ArrowDown")
        await asyncio.sleep(0.3)
        await page.keyboard.press("Enter")
        await asyncio.sleep(2)
        
        print("3. Type phone number...")
        await page.evaluate("""
            () => {
                const inputs = document.querySelectorAll('input');
                for (let inp of inputs) {
                    if (!inp.readOnly && !inp.disabled && inp.placeholder && inp.placeholder.includes('填写')) {
                        inp.focus();
                        return;
                    }
                }
            }
        """)
        await asyncio.sleep(0.5)
        await page.keyboard.type("94198222", delay=0.1)
        await asyncio.sleep(1)
        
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
        
        text = await page.inner_text('body')
        print(f"Success: {'success' in text.lower() or '领取' in text or '恭喜' in text}")
        
        print("=== DONE ===")

asyncio.run(main())
