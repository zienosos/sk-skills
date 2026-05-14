import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        print(f"Current URL: {page.url}")
        
        # Wait longer for Vue to fully render
        await asyncio.sleep(20)
        
        cdp = await page.context.new_cdp_session(page)
        
        # Get page body text
        result = await cdp.send("Runtime.evaluate", {
            "expression": """() => document.body.innerText""",
            "returnByValue": True
        })
        print(f"Body text: {result['result']['value'][:500] if result['result']['value'] else 'empty'}")
        
        # Count elements
        result2 = await cdp.send("Runtime.evaluate", {
            "expression": """() => ({
                spans: document.querySelectorAll('span').length,
                divs: document.querySelectorAll('div').length,
                buttons: document.querySelectorAll('button').length
            })""",
            "returnByValue": True
        })
        print(f"Elements: {result2}")
        
        print("=== DONE ===")

asyncio.run(main())
