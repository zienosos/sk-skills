import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[0]
        
        await asyncio.sleep(3)
        
        # Debug: list all inputs
        print("Debug: listing all inputs...")
        inputs_info = await page.evaluate("""
            () => {
                const inputs = document.querySelectorAll('input');
                return Array.from(inputs).map((inp, i) => ({
                    index: i,
                    type: inp.type,
                    readonly: inp.readOnly,
                    disabled: inp.disabled,
                    placeholder: inp.placeholder,
                    id: inp.id,
                    className: inp.className
                }));
            }
        """)
        for inp in inputs_info:
            print(inp)
        
        print("=== DONE ===")

asyncio.run(main())
