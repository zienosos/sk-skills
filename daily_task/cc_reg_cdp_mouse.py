import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        cdp = await page.context.new_cdp_session(page)
        
        print("Waiting for page...")
        await asyncio.sleep(20)  # Wait for full Vue load
        
        # Get all text on page to understand structure
        result = await cdp.send("Runtime.evaluate", {
            "expression": """() => {
                const result = [];
                const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
                let node;
                while (node = walker.nextNode()) {
                    const text = node.textContent.trim();
                    if (text && text.length < 50) result.push(text);
                }
                return [...new Set(result)].slice(0, 50);
            }""",
            "returnByValue": True
        })
        print(f"Page text elements: {result}")
        
        print("=== DONE ===")

asyncio.run(main())
