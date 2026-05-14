import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        print("Connecting to Edge CDP...")
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        print(f"Browser connected!Contexts: {len(browser.contexts)}")
        
        context = browser.contexts[0]
        print(f"Context pages: {len(context.pages)}")
        
        if context.pages:
            page = context.pages[0]
            print(f"Page title: {await page.title()}")
            print(f"Page URL: {page.url}")
            
            # Check what's on the page
            print("\nChecking page content...")
            body_text = await page.inner_text('body')
            print(f"Body text (first 500 chars): {body_text[:500]}")
        else:
            print("No pages found!")
        
        print("=== DEBUG COMPLETE ===")

asyncio.run(main())
