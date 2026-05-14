import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/userManagement/userQuery", timeout=60000)
        await asyncio.sleep(25)
        
        # Take screenshot
        print("Taking screenshot...")
        await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/screenshot_crm.png")
        print("Screenshot saved!")
        
        # Get all text on page
        cdp = await page.context.new_cdp_session(page)
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var text = document.body.innerText; return text.substring(0, 500); })()",
            "returnByValue": True
        })
        print(f"Page text: {result}")
        
        print("=== DONE ===")

asyncio.run(main())
