import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        
        print(f"Pages count: {len(context.pages)}")
        for i, pg in enumerate(context.pages):
            print(f"Page {i}: {pg.url}")
        
        # Use the last page (most recent)
        page = context.pages[-1]
        print(f"\nUsing page: {page.url}")
        
        # Refresh the page to ensure we're on the right one
        if 'bizcenter' not in page.url:
            print("Navigating to bizcenter...")
            await page.goto("https://bizcenter-h5-cms.61info.cn/#/userManagement/userQuery", timeout=60000)
            await asyncio.sleep(15)
        
        cdp = await page.context.new_cdp_session(page)
        
        # Get all spans text
        result = await cdp.send("Runtime.evaluate", {
            "expression": """() => {
                const spans = document.querySelectorAll('span');
                const texts = [];
                spans.forEach(s => { if (s.textContent.trim()) texts.push(s.textContent.trim()); });
                return texts.slice(0, 30);
            }""",
            "returnByValue": True
        })
        print(f"Spans: {result}")
        
        print("=== DONE ===")

asyncio.run(main())
