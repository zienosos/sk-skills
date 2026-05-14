import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        
        # Find the CC page
        page = None
        for ctx in browser.contexts:
            for pg in ctx.pages:
                if "cc.vipthink" in pg.url and "404" not in pg.url:
                    page = pg
                    break
        
        if not page:
            print("CC page not found")
            return
        
        print(f"Current URL: {page.url}")
        
        # Wait for page to load
        await page.wait_for_timeout(3000)
        
        # Try to click on 销售统计
        try:
            # Find and click the element containing "销售统计"
            elements = await page.query_selector_all('span, div, li')
            for elem in elements:
                try:
                    text = await elem.inner_text()
                    if "销售统计" in text:
                        print(f"Found 销售统计 element")
                        await elem.click()
                        await page.wait_for_timeout(2000)
                        break
                except:
                    continue
        except Exception as e:
            print(f"Click error: {e}")
        
        # Screenshot
        await page.screenshot(path="cc_sales_expanded.png")
        print("Screenshot saved!")

asyncio.run(main())
