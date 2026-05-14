import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        await asyncio.sleep(5)
        
        # Take screenshot first to see current state
        print("Taking screenshot...")
        await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/reg_state.png")
        
        # Try clicking using Playwright's native click instead of JS
        print("Trying native click on button...")
        try:
            btn = page.locator("button:has-text('0元'), button:has-text('领取'), text=0元")
            if await btn.count() > 0:
                print(f"Found {await btn.count()} buttons")
                await btn.first.click(timeout=5000)
                print("Button clicked!")
            else:
                print("Button not found")
        except Exception as e:
            print(f"Click error: {e}")
        
        await asyncio.sleep(3)
        
        await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/reg_state2.png")
        
        print("=== DONE ===")

asyncio.run(main())
