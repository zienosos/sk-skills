import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        await asyncio.sleep(3)
        
        # Get all inputs with their values
        result = await page.evaluate("""
            () => {
                const inputs = document.querySelectorAll('input');
                return Array.from(inputs).map((inp, i) => ({
                    index: i,
                    value: inp.value,
                    placeholder: inp.placeholder,
                    readonly: inp.readOnly
                }));
            }
        """)
        print(f"Inputs: {result}")
        
        # Get page URL
        print(f"URL: {page.url}")
        
        # Get all button texts
        buttons = await page.evaluate("""
            () => {
                const btns = document.querySelectorAll('button');
                return Array.from(btns).map(b => b.textContent.trim());
            }
        """)
        print(f"Buttons: {buttons}")
        
        print("=== DONE ===")

asyncio.run(main())
