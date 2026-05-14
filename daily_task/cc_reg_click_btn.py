import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        
        # Get existing page - should be on registration page already
        page = context.pages[-1]  # Use the last page
        
        await asyncio.sleep(5)
        
        print("Clicking 0元领取思维美术大礼包 button...")
        await page.evaluate("""
            () => {
                const buttons = document.querySelectorAll('button, div[role="button"], a');
                for (let btn of buttons) {
                    if (btn.textContent.includes('0元') && btn.textContent.includes('领取')) {
                        btn.click();
                        return;
                    }
                }
            }
        """)
        await asyncio.sleep(3)
        
        # Now find and fill the form
        print("Finding form inputs...")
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
        print(f"Found inputs: {inputs}")
        
        print("=== DONE ===")

asyncio.run(main())
