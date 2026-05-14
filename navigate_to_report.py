import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        
        # Find CC page
        cc_page = None
        for ctx in browser.contexts:
            for pg in ctx.pages:
                if "cc.vipthink" in pg.url:
                    cc_page = pg
                    break
        
        if not cc_page:
            print("CC page not found")
            return
        
        print(f"Current URL: {cc_page.url}")
        
        # Navigate directly to the report page
        report_url = "https://cc.vipthink.cn/#/tongji/cc_call"
        await cc_page.goto(report_url)
        await cc_page.wait_for_load_state("networkidle", timeout=15000)
        await cc_page.wait_for_timeout(3000)
        
        print(f"New URL: {cc_page.url}")
        
        # Take screenshot
        await cc_page.screenshot(path="cc_report.png")
        print("Screenshot saved!")

asyncio.run(main())
