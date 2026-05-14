import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        
        page = await context.new_page()
        reg_url = "https://market-h5.61info.cn/maliang/popularize-46338.html?business_Type=invite&courseBelong=WANDOU&courseSubjectType=1&page_source=shoutui&popularizeId=46338&invite_userID=3026799009"
        await page.goto(reg_url, timeout=60000)
        await asyncio.sleep(10)
        
        print("Taking screenshot...")
        await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/reg_page.png")
        print("Screenshot saved")
        
        # Get page text
        text = await page.inner_text('body')
        print(f"Page text (first 500): {text[:500]}")
        
        print("=== DONE ===")

asyncio.run(main())
