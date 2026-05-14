import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        await asyncio.sleep(3)
        
        text = await page.inner_text('body')
        print(f"Page text: {text[:500]}")
        
        print("=== DONE ===")

asyncio.run(main())
