import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        print("Starting browser...")
        browser = await p.chromium.launch(
            headless=False,
            executable_path=r'C:\Users\wangzengzeng\AppData\Local\Google\Chrome\Application\chrome.exe'
        )
        page = await browser.new_page()
        await page.goto('https://bizcenter-h5-cms.61info.cn/#/')
        await page.wait_for_load_state('networkidle')
        
        print("=" * 60)
        print("BROWSER IS OPEN!")
        print("PLEASE SCAN THE QR CODE NOW!")
        print("=" * 60)
        
        # Keep running and checking URL
        while True:
            await asyncio.sleep(5)
            current_url = page.url
            print(f"Current URL: {current_url}")
            
            if "login" not in current_url.lower():
                print("LOGIN DETECTED! Taking screenshot...")
                await page.screenshot(path='login_success.png')
                break
        
        print("Keeping browser open for you to continue...")
        print("Press Ctrl+C to exit when done")
        
        # Keep browser open forever
        while True:
            await asyncio.sleep(60)

asyncio.run(main())
