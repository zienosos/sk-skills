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
        
        print(f"CC page URL: {cc_page.url}")
        
        # Navigate to main page first
        await cc_page.goto("https://cc.vipthink.cn/#/main_page")
        await cc_page.wait_for_load_state("networkidle", timeout=15000)
        await cc_page.wait_for_timeout(3000)
        
        print(f"After navigation: {cc_page.url}")
        
        # Try to find and click 销售统计
        try:
            # Get all text content to find the element
            content = await cc_page.content()
            print(f"Page content length: {len(content)}")
            
            # Look for 销售统计 in the page
            if "销售统计" in content:
                print("Found 销售统计 in page!")
            
            # Try clicking
            await cc_page.click('text="销售统计"', timeout=5000)
            print("Clicked 销售统计")
            await cc_page.wait_for_timeout(2000)
            
        except Exception as e:
            print(f"Error: {e}")
        
        # Take screenshot
        try:
            await cc_page.screenshot(path="cc_menu.png", timeout=10000)
            print("Screenshot saved!")
        except Exception as e:
            print(f"Screenshot error: {e}")

asyncio.run(main())
