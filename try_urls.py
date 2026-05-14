import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        
        page = browser.contexts[0].pages[0]
        
        # Try different URLs
        urls = [
            "https://cc.vipthink.cn/#/main_page",
            "https://cc.vipthink.cn/#/tongji/cc_call",
            "https://cc.vipthink.cn/#/sale/cc_call_report",
        ]
        
        for url in urls:
            print(f"\nTrying: {url}")
            await page.goto(url)
            await page.wait_for_timeout(3000)
            print(f"URL: {page.url}")
            
            # Check if we see the right content
            try:
                text = await page.inner_text('body')
                if "销售统计" in text or "CC通话" in text or "通话报表" in text:
                    print("Found relevant content!")
                    await page.screenshot(path="cc_found.png")
                    break
            except:
                pass

asyncio.run(main())
