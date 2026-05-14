import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        await asyncio.sleep(3)
        
        # Get full page text to check for actual success message
        text = await page.inner_text('body')
        print("=== Page text ===")
        print(text)
        print("================")
        
        # Check for success indicators
        if '成功' in text:
            print("✓ Found '成功'")
        if '已领取' in text:
            print("✓ Found '已领取'")
        if '恭喜' in text:
            print("✓ Found '恭喜'")
        if '感谢' in text:
            print("✓ Found '感谢'")
            
        # Also check for error messages
        if '已购买' in text:
            print("✗ Already purchased - registration failed")
        if '错误' in text:
            print("✗ Error found")
        
        print("=== DONE ===")

asyncio.run(main())
