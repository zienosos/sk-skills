import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        
        USER_ID = "3026799009"
        reg_url = f"https://market-h5.61info.cn/maliang/popularize-46338.html?business_Type=invite&courseBelong=WANDOU&courseSubjectType=1&page_source=shoutui&popularizeId=46338&invite_userID={USER_ID}"
        
        print("Opening registration page...")
        page2 = await context.new_page()
        await page2.goto(reg_url, timeout=60000)
        await asyncio.sleep(10)
        
        cdp2 = await page2.context.new_cdp_session(page2)
        
        # Take screenshot
        print("Taking screenshot...")
        await page2.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/screenshot_reg.png")
        print("Screenshot saved!")
        
        # Check elements
        result = await cdp2.send("Runtime.evaluate", {
            "expression": "(function() { return {selects: document.querySelectorAll('.el-select').length, inputs: document.querySelectorAll('input').length, buttons: document.querySelectorAll('button').length, text: document.body.innerText.substring(0, 300)}; })()",
            "returnByValue": True
        })
        print(f"Elements: {result}")
        
        # Try to find the 0元领取 button
        print("Finding button...")
        result = await cdp2.send("Runtime.evaluate", {
            "expression": "(function() { var all = document.querySelectorAll('*'); var found = []; for (var i = 0; i < all.length; i++) { var el = all[i]; if (el.textContent.includes('0元') && el.textContent.includes('领取') && el.textContent.includes('思维')) { var r = el.getBoundingClientRect(); found.push({tag: el.tagName, text: el.textContent.trim().substring(0, 50), x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}); } } return found; })()",
            "returnByValue": True
        })
        print(f"Buttons found: {result}")
        
        print("=== DONE ===")

asyncio.run(main())
