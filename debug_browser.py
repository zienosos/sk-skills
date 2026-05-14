import asyncio
from playwright.async_api import async_playwright
import sys

chrome_path = r"C:\Users\wangzengzeng\AppData\Local\Google\Chrome\Application\chrome.exe"

async def main():
    try:
        async with async_playwright() as p:
            print("Step 1: Starting browser...", flush=True)
            sys.stdout.flush()
            
            browser = await p.chromium.launch(
                headless=False,
                executable_path=chrome_path
            )
            
            print("Step 2: Browser launched!", flush=True)
            sys.stdout.flush()
            
            page = await browser.new_page()
            print("Step 3: Page created!", flush=True)
            sys.stdout.flush()
            
            await page.goto('https://bizcenter-h5-cms.61info.cn/#/')
            print("Step 4: Navigated!", flush=True)
            sys.stdout.flush()
            
            print("=" * 50, flush=True)
            print("BROWSER IS NOW OPEN!", flush=True)
            print("PLEASE SCAN THE QR CODE WITH DINGTALK!", flush=True)
            print("=" * 50, flush=True)
            
            await asyncio.sleep(180)  # Wait 3 minutes
            
            await browser.close()
            print("Done!", flush=True)
            
    except Exception as e:
        print(f"Error: {e}", flush=True)
        import traceback
        traceback.print_exc()

asyncio.run(main())
