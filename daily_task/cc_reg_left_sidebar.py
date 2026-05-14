import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        cdp = await page.context.new_cdp_session(page)
        
        print("1. Go to CRM homepage...")
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/", timeout=60000)
        await asyncio.sleep(20)
        
        # Find all spans with text 用户管理
        print("2. Finding all 用户管理 spans...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var spans = document.querySelectorAll('span'); var found = []; for (var i = 0; i < spans.length; i++) { if (spans[i].textContent.trim() === '用户管理') { var r = spans[i].getBoundingClientRect(); found.push({x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height), visible: r.width > 0 && r.height > 0}); } } return found; })()",
            "returnByValue": True
        })
        print(f"   用户管理 positions: {result}")
        
        # Find all 用户查询 spans
        print("3. Finding all 用户查询 spans...")
        result2 = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var spans = document.querySelectorAll('span'); var found = []; for (var i = 0; i < spans.length; i++) { if (spans[i].textContent.trim() === '用户查询') { var r = spans[i].getBoundingClientRect(); found.push({x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height), visible: r.width > 0 && r.height > 0}); } } return found; })()",
            "returnByValue": True
        })
        print(f"   用户查询 positions: {result2}")
        
        # Take screenshot
        print("4. Taking screenshot...")
        await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/screenshot_sidebar.png")
        print("   Screenshot saved!")
        
        print("=== DONE ===")

asyncio.run(main())
