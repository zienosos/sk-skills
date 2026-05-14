import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        
        page = await context.new_page()
        reg_url = "https://market-h5.61info.cn/maliang/popularize-46338.html?business_Type=invite&courseBelong=WANDOU&courseSubjectType=1&page_source=shoutui&popularizeId=46338&invite_userID=3026799009"
        await page.goto(reg_url, timeout=60000)
        await asyncio.sleep(8)
        
        # Debug: list all inputs
        print("Debug: listing all inputs...")
        inputs_info = await page.evaluate("""
            () => {
                const inputs = document.querySelectorAll('input');
                return Array.from(inputs).map((inp, i) => ({
                    index: i,
                    type: inp.type,
                    readonly: inp.readOnly,
                    placeholder: inp.placeholder,
                    value: inp.value
                }));
            }
        """)
        for inp in inputs_info:
            print(inp)
        
        print("=== DONE ===")

asyncio.run(main())
