import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        await asyncio.sleep(5)
        
        print("Taking screenshot...")
        await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/reg_state.png")
        print(f"Current URL: {page.url}")
        
        # Try native click on button containing "0元" and "领取"
        print("Clicking button...")
        try:
            buttons = await page.locator('button').all()
            for btn in buttons:
                text = await btn.inner_text()
                if '0元' in text or '领取' in text:
                    print(f"Found button: {text}")
                    await btn.click()
                    print("Clicked!")
                    break
        except Exception as e:
            print(f"Error: {e}")
        
        await asyncio.sleep(3)
        
        await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/reg_state2.png")
        
        print("=== DONE ===")

asyncio.run(main())
