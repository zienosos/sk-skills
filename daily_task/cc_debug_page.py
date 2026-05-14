import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[0]
        
        print(f"Page URL: {page.url}")
        print(f"Page title: {await page.title()}")
        
        cdp = await page.context.new_cdp_session(page)
        
        # Check what's on the page
        result = await cdp.send("Runtime.evaluate", {
            "expression": """() => {
                return {
                    bodyText: document.body.innerText.substring(0, 500),
                    url: window.location.href
                };
            }""",
            "returnByValue": True
        })
        print(f"Body text: {result}")
        
        # Check if Vue app is mounted
        result2 = await cdp.send("Runtime.evaluate", {
            "expression": """() => {
                return {
                    hasSubMenu: !!document.querySelector('.sub-menu-name'),
                    hasAnySpan: document.querySelectorAll('span').length,
                    bodyChildren: document.body.children.length
                };
            }""",
            "returnByValue": True
        })
        print(f"Vue elements: {result2}")
        
        print("=== DONE ===")

asyncio.run(main())
