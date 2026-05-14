import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        print(f"Current URL: {page.url}")
        
        # Wait for network to be idle
        print("Waiting for network idle...")
        try:
            await page.wait_for_load_state("networkidle", timeout=30000)
        except:
            print("Network idle timeout, continuing...")
        
        await asyncio.sleep(10)
        
        cdp = await page.context.new_cdp_session(page)
        
        # Check if elements exist
        result = await cdp.send("Runtime.evaluate", {
            "expression": """() => {
                return {
                    readyState: document.readyState,
                    bodyLength: document.body.innerHTML.length,
                    title: document.title
                };
            }""",
            "returnByValue": True
        })
        print(f"Document state: {result}")
        
        # Try to get innerText directly
        try:
            text = await page.inner_text('body', timeout=10000)
            print(f"Inner text length: {len(text)}")
            print(f"Text preview: {text[:200]}")
        except Exception as e:
            print(f"inner_text error: {e}")
        
        print("=== DONE ===")

asyncio.run(main())
