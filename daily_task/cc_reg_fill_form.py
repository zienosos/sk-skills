import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        await asyncio.sleep(3)
        
        print("Taking screenshot...")
        await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/form_state.png")
        
        # Get all inputs
        inputs = await page.evaluate("""
            () => {
                const inputs = document.querySelectorAll('input');
                return Array.from(inputs).map((inp, i) => ({
                    index: i,
                    placeholder: inp.placeholder,
                    value: inp.value
                }));
            }
        """)
        print(f"Inputs: {inputs}")
        
        # Fill the phone input with 94198222
        print("Filling phone 94198222...")
        await page.evaluate("""
            () => {
                const inputs = document.querySelectorAll('input');
                for (let inp of inputs) {
                    if (inp.value.length > 0 && inp.value.length < 20) {
                        inp.value = '94198222';
                        inp.dispatchEvent(new Event('input', { bubbles: true }));
                        break;
                    }
                }
            }
        """)
        await asyncio.sleep(2)
        
        await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/form_filled.png")
        
        # Find and click submit button
        print("Clicking submit button...")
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
        
        await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/submit_result.png")
        
        print("=== DONE ===")

asyncio.run(main())
