import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        cdp = await page.context.new_cdp_session(page)
        
        await asyncio.sleep(20)
        
        # Find .sub-menu-name elements
        print("Finding .sub-menu-name...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var els = document.querySelectorAll('.sub-menu-name'); return Array.from(els).map(function(e) { return {text: e.textContent, rect: e.getBoundingClientRect()}; }); })()",
            "returnByValue": True
        })
        print(f"sub-menu-name elements: {result}")
        
        # Find all spans with specific text
        print("Finding spans with 用户管理/用户查询...")
        result2 = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var spans = document.querySelectorAll('span'); var found = []; spans.forEach(function(s) { var t = s.textContent.trim(); if (t === '用户管理' || t === '用户查询') found.push({text: t, rect: s.getBoundingClientRect()}); }); return found; })()",
            "returnByValue": True
        })
        print(f"Found spans: {result2}")
        
        print("=== DONE ===")

asyncio.run(main())
