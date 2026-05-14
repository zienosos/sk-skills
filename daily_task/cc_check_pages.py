import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        
        print(f"Total pages: {len(context.pages)}")
        for i, pg in enumerate(context.pages):
            try:
                print(f"Page {i}: URL={pg.url}")
            except:
                print(f"Page {i}: (error reading)")
        
        print("=== DONE ===")

asyncio.run(main())
