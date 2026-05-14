import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        cdp = await page.context.new_cdp_session(page)
        
        await asyncio.sleep(20)
        
        # Simple test
        print("Testing CDP...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "1 + 1",
            "returnByValue": True
        })
        print(f"Simple calc: {result}")
        
        # Try to get document title
        result2 = await cdp.send("Runtime.evaluate", {
            "expression": "document.title",
            "returnByValue": True
        })
        print(f"Title: {result2}")
        
        # Try body
        result3 = await cdp.send("Runtime.evaluate", {
            "expression": "document.body ? 'body exists' : 'no body'",
            "returnByValue": True
        })
        print(f"Body: {result3}")
        
        # Try getting elements by tagName
        result4 = await cdp.send("Runtime.evaluate", {
            "expression": "document.getElementsByTagName('div').length",
            "returnByValue": True
        })
        print(f"Divs count: {result4}")
        
        print("=== DONE ===")

asyncio.run(main())
