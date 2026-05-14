import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        print("1. Go to CRM homepage...")
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/", timeout=60000)
        await asyncio.sleep(20)
        
        cdp = await page.context.new_cdp_session(page)
        
        # Take screenshot to see what's there
        print("2. Taking screenshot...")
        await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/screenshot2.png")
        print("   Screenshot saved!")
        
        # Check what's on page
        print("3. Checking page content...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var text = document.body.innerText; return text.substring(0, 300); })()",
            "returnByValue": True
        })
        print(f"   Text: {result}")
        
        # Try to use keyboard - press Tab to focus on sidebar, Enter to expand
        print("4. Using keyboard to navigate...")
        await page.keyboard.press("Tab")
        await asyncio.sleep(0.5)
        await page.keyboard.press("Tab")
        await asyncio.sleep(0.5)
        await page.keyboard.press("ArrowDown")
        await asyncio.sleep(1)
        
        # Try Enter on the 用户管理 button
        print("5. Trying Enter on 用户管理...")
        await page.keyboard.press("Enter")
        await asyncio.sleep(3)
        
        await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/screenshot3.png")
        
        print("=== DONE ===")

asyncio.run(main())
