import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/userManagement/userQuery", timeout=60000)
        await asyncio.sleep(20)
        
        cdp = await page.context.new_cdp_session(page)
        
        print("1. Try JS click on 用户管理...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var spans = document.querySelectorAll('span'); for (var i = 0; i < spans.length; i++) { if (spans[i].textContent.trim() === '用户管理') { var p = spans[i].parentElement; while (p) { if (p.click) { p.click(); return 'clicked ' + p.tagName; } p = p.parentElement; } return 'no clickable parent'; } } return 'not found'; })()",
            "returnByValue": True
        })
        print(f"   Result: {result}")
        await asyncio.sleep(5)
        
        # Check what expanded
        print("2. Check expanded menu...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var text = document.body.innerText; return text.substring(0, 800); })()",
            "returnByValue": True
        })
        print(f"   Page text: {result}")
        
        # Check for 用户查询
        print("3. Looking for 用户查询...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": "(function() { var spans = document.querySelectorAll('span'); var found = []; for (var i = 0; i < spans.length; i++) { if (spans[i].textContent.trim() === '用户查询') found.push({text: spans[i].textContent.trim()}); } return found; })()",
            "returnByValue": True
        })
        print(f"   Found: {result}")
        
        print("=== DONE ===")

asyncio.run(main())
