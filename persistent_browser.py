import asyncio
from playwright.async_api import async_playwright

chrome_path = r"C:\Users\wangzengzeng\AppData\Local\Google\Chrome\Application\chrome.exe"

async def main():
    async with async_playwright() as p:
        print("Starting browser...")
        browser = await p.chromium.launch(
            headless=False,
            executable_path=chrome_path
        )
        
        page = await browser.new_page()
        await page.goto('https://bizcenter-h5-cms.61info.cn/#/')
        
        print("=" * 50)
        print("BROWSER IS NOW OPEN!")
        print("PLEASE SCAN THE QR CODE WITH DINGTALK!")
        print("=" * 50)
        print(f"Page URL: {page.url}")
        
        # Keep checking URL and take screenshot when it changes
        while True:
            await asyncio.sleep(5)
            current_url = page.url
            print(f"Current URL (checking...): {current_url}")
            
            # If URL changed from login page, user has logged in
            if "login" not in current_url.lower():
                print("Detected login success!")
                await page.screenshot(path='login_success.png')
                print("Login success screenshot saved!")
                break
        
        print("Keeping browser open for 60 more seconds...")
        await asyncio.sleep(60)
        
        await browser.close()
        print("Done!")

asyncio.run(main())
