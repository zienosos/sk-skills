import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        print("Connecting to Edge CDP...")
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[0]
        
        print(f"Page URL: {page.url}")
        
        # Navigate to user management
        print("Navigating to userManagement/userQuery...")
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/userManagement/userQuery")
        await asyncio.sleep(8)
        
        print(f"After navigation URL: {page.url}")
        
        # Get all text content to understand page structure
        print("\n=== All text on page ===")
        text = await page.inner_text('body')
        print(text[:2000])
        
        # Get all spans that contain 用户
        print("\n=== Spans with '用户' ===")
        cdp = await page.context.new_cdp_session(page)
        spans_result = await cdp.send("Runtime.evaluate", {
            "expression": """
                () => {
                    const results = [];
                    const spans = document.querySelectorAll('span, div');
                    for (let s of spans) {
                        if (s.textContent.includes('用户') || s.textContent.includes('管理')) {
                            results.push({tag: s.tagName, text: s.textContent.trim(), hasParent: !!s.parentElement});
                        }
                    }
                    return results.slice(0, 20);
                }
            """,
            "returnByValue": True
        })
        print(spans_result)
        
        print("=== DONE ===")

asyncio.run(main())
