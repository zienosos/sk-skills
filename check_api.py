import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        
        # Find the CC page
        page = None
        for ctx in browser.contexts:
            for pg in ctx.pages:
                if "cc.vipthink" in pg.url and "404" not in pg.url:
                    page = pg
                    break
        
        if not page:
            print("CC page not found")
            return
        
        # Get all API requests from the page
        api_calls = await page.evaluate('''() => {
            // Get XHR/fetch requests from performance entries
            const entries = performance.getEntriesByType('resource');
            const apis = entries.filter(e => 
                e.name.includes('/api/') || 
                e.name.includes('.json') ||
                e.name.includes('data')
            ).map(e => e.name);
            return apis;
        }''')
        
        print(f"Found {len(api_calls)} potential API calls:")
        for api in api_calls[:20]:
            print(f"  {api}")
        
        # Also try to get the page URL
        print(f"\nPage URL: {page.url}")
        
        # Check if there are any fetch/ajax patterns in the HTML
        html = await page.content()
        if 'api' in html.lower():
            print("Page contains 'api' references")
        
        # Try to intercept network requests
        print("\nTo view API in browser:")
        print("1. Press F12 to open DevTools")
        print("2. Go to Network tab")
        print("3. Filter by 'XHR' or 'Fetch'")
        print("4. Look for requests to '/api/'")

asyncio.run(main())
